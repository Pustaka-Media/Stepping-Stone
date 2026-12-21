<h1>Proses Brownian (Wiener): Pengantar</h1>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> proses Brownian (Wiener) tingkat pengantar S1 — sifat dasar, aksioma, distribusi posisi dan kenaikan, kovariansi antar waktu, variasi kuadratik, gerak Brown dengan geseran dan skala, batas jalan acak, prinsip refleksi, dan simulasi lintasan. Kalkulus stokastik formal menjadi milik jenjang lanjut S2, martingale kontinu-waktu mengikuti jenjang lanjut, proses diskret menjadi milik rumpun 05, dan persamaan Kolmogorov tingkat hitung menjadi milik Buku 30.</p>

<details>
<summary><h2>Bab 1: Gagasan gerak Brown</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan gerak Brown (proses Wiener) pada tingkat pengantar S1 dari intuisi fisis partikel tersuspensi menuju gambaran matematis lintasan acak kontinu-waktu. Pembahasan menjaga batas ketat dari kalkulus stokastik formal S2, martingale kontinu-waktu lanjut, proses diskret rumpun 05, dan persamaan Kolmogorov tingkat hitung Buku 30.</p>

  <details>
  <summary><h3>A. Partikel tertumbuk molekul dan model perpindahan acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kualitatif dan kuantitatif bagaimana tumbukan molekul tak terhitung menghasilkan perpindahan bersih acak yang berdistribusi normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengamatan historis Robert Brown terhadap serbuk sari dalam air dan penjelasan Albert Einstein tahun 1905.</li>
    <li>Mengapa rata-rata perpindahan bersih bernilai nol tetapi kuadrat perpindahan tumbuh sebanding dengan waktu t.</li>
    <li>Transisi konseptual dari banyak langkah mikro menuju sebaran Gaussian lewat teorema limit pusat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerak Brown (proses Wiener) standar {B(t) : t ≥ 0} memodelkan posisi satu dimensi partikel akibat tumbukan acak isotropis yang sangat sering (Ross, 2019). Peubah B(t) menyatakan posisi pada waktu t ≥ 0 dengan nilai awal B(0) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Misalkan partikel menerima N tumbukan kecil saling bebas bermedia 0 dan variansi σ_k² dalam waktu t. 2) Jumlahkan S_N = Σ X_k sehingga E[S_N] = 0 dan Var(S_N) = N σ_k². 3) Ambil batas seiring N → ∞ dengan N σ_k² → t untuk memperoleh variansi tepat t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dalam 1 detik terjadi N = 10⁴ tumbukan saling bebas berjangka ±0,01 mm dengan peluang sama, maka E[S_N] = 0 dan Var(S_N) = 10⁴ × (0,01)² = 1 mm², sehingga simpangan baku posisi tepat 1 mm. Latihan: hitung simpangan baku untuk N = 400 tumbukan berjangka ±0,05 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan difusi Einstein-Smoluchowski atau teori kinetik gas lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada prasyarat distribusi normal dan teorema limit pusat. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Contoh skala jarak rata-rata terhadap akar waktu) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Contoh skala jarak rata-rata terhadap akar waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besaran simpangan baku perpindahan partikel Brownian pada beberapa titik waktu t yang berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan mencolok antara gerak balistik (jarak ∝ t) dan gerak difusif Brownian (jarak ∝ √t).</li>
    <li>Mengukur peluang partikel berada di dalam selang simetris [-a, a] pada waktu t.</li>
    <li>Membaca perubahan rasio simpangan saat waktu dilipatgandakan empat kali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada proses Wiener standar, simpangan baku posisi pada waktu t adalah SD(B(t)) = √t (Lawler, 2006). Faktor √t menjadi ciri khas pertumbuhan ketidakpastian difusif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung √t untuk tiap titik waktu. 2) Evaluasi P(|B(t)| ≤ a) = P(|Z| ≤ a/√t) dengan Z ~ N(0, 1). 3) Bandingkan dua nilai waktu t₁ dan t₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk t = 1: SD = 1, dan P(|B(1)| ≤ 1,96) = 0,95. Untuk t = 4: SD = 2 (hanya dua kali lipat meski waktu empat kali lipat), sehingga P(|B(4)| ≤ 1,96) = P(|Z| ≤ 0,98) ≈ 0,6730. Pada t = 16: SD = 4, P(|B(16)| ≤ 1,96) = P(|Z| ≤ 0,49) ≈ 0,3759. Latihan: hitung t agar SD(B(t)) = 5 dan tentukan P(|B(t)| ≤ 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gerak Brown fraksional dengan eksponen Hurst H ≠ 0,5.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Partikel tertumbuk molekul dan model perpindahan acak). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Memeriksa kewajaran ukuran perpindahan dalam satu selang) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa kewajaran ukuran perpindahan dalam satu selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah klaim perpindahan partikel Brownian masih wajar menurut aturan empiris tiga simpangan baku (±3√t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan aturan 68%–95%–99,7% pada posisi B(t) ~ N(0, t).</li>
    <li>Mengonversi jarak terukur x menjadi skor baku z = x/√t.</li>
    <li>Menandai kejadian ekstrem ketika |z| melampaui 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor baku posisi partikel pada waktu t didefinisikan sebagai z = B(t)/√t yang berdistribusi normal baku N(0, 1) (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung √t. 2) Hitung z = x/√t. 3) Nilai kewajaran: |z| ≤ 2 umum, 2 hingga 3 jarang, di atas 3 sangat ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah partikel Brownian standar diamati berpindah x = 6 satuan pada t = 4. Skor baku z = 6/√4 = 3,0, dengan peluang P(|B(4)| ≥ 6) = P(|Z| ≥ 3) ≈ 0,0027 (sangat jarang namun masih mungkin). Sebaliknya x = 6 pada t = 16 memberi z = 1,5 (sangat wajar). Latihan: uji kewajaran x = 4,5 pada t = 2,25 dan t = 9.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji hipotesis statistik formal terhadap deret waktu berada pada cabang Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Contoh skala jarak rata-rata terhadap akar waktu). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Menyimpulkan perbedaan gerak acak difusif dan gerak beraturan) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan perbedaan gerak acak difusif dan gerak beraturan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum ciri utama yang membedakan gerak Brown dari gerak lurus beraturan maupun gerak periodik deterministik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan ketidakpastian posisi: nol pada gerak deterministik vs tumbuh sebesar √t pada gerak Brown.</li>
    <li>Sifat tidak dapat diprediksi dari lintasan masa lalu selain posisi terakhirnya.</li>
    <li>Pentingnya menjaga notasi ekspektasi dan variansi terpisah dari nilai realisasi tunggal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu lintasan sampel t ↦ B(t, ω) hanyalah satu realisasi acak, sedangkan sifat probabilistik seperti E[B(t)] = 0 berlaku atas seluruh ruang sampel Ω (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan fungsi rata-rata μ(t) dengan simpangan baku σ(t). 2) Tunjukkan rasio σ(t)/|x₀| yang membesar seiring waktu. 3) Simpulkan sifat difusif tak berarah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk gerak lurus x(t) = 2t, posisi pada t = 9 pasti 18. Untuk gerak Brown standar, E[B(9)] = 0 dan SD = 3, sehingga selang 95% posisi adalah [-5,88, +5,88]. Latihan: tentukan selang kepercayaan 95% bagi B(25) dan B(100).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penafsiran energi mekanik mikro atau teorema fluktuasi-disipasi.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Memeriksa kewajaran ukuran perpindahan dalam satu selang). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan menelusuri perubahan posisi rata-rata kuadrat) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menelusuri perubahan posisi rata-rata kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penghitungan E[B(t)²] dan momen keempat E[B(t)⁴] dari sifat normal baku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas E[B(t)²] = t sebagai ukuran penyebaran kuadratik.</li>
    <li>Identitas E[B(t)⁴] = 3t² untuk memeriksa kurtosis sebaran normal.</li>
    <li>Mengonversi nilai pengamatan ke satuan kuadrat yang konsisten.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peubah acak normal Z ~ N(0, 1), berlaku E[Z²] = 1 dan E[Z⁴] = 3; karena B(t) memiliki sebaran sama dengan √t Z, maka E[B(t)²] = t dan E[B(t)⁴] = 3t² (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan B(t) sebagai √t Z. 2) Pangkatkan dua atau empat lalu ambil ekspektasi. 3) Substitusi momen Z yang diketahui.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 3: E[B(3)²] = 3 dan E[B(3)⁴] = 3×3² = 27. Simpangan baku kuadratnya Var(B(3)²) = E[B(3)⁴] - (E[B(3)²])² = 27 - 9 = 18. Latihan: hitung E[B(5)²], E[B(5)⁴], dan Var(B(5)²) pada t = 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian umum momen orde 2k dengan fungsi pembangkit momen diulas singkat pada Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Menyimpulkan perbedaan gerak acak difusif dan gerak beraturan). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (F. Memeriksa kenaikan posisi antar dua titik waktu) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kenaikan posisi antar dua titik waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep kenaikan ΔB = B(t) - B(s) sebagai batu loncatan menuju aksioma formal proses Wiener.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan selisih posisi pada selang [s, t] untuk 0 ≤ s ≤ t.</li>
    <li>Kesadaran bahwa ukuran sebaran kenaikan ditentukan oleh panjang selang t - s, bukan nilai s dan t terpisah.</li>
    <li>Contoh pembacaan selang waktu berurutan tanpa tumpang tindih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan (increment) proses pada selang [s, t] didefinisikan sebagai ΔB = B(t) - B(s) dengan panjang selang h = t - s ≥ 0 (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan titik awal s dan titik akhir t. 2) Hitung panjang selang h = t - s. 3) Gunakan fakta awal bahwa ΔB berdistribusi normal bervariansi h.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada selang [2, 6], panjang h = 4 sehingga B(6) - B(2) ~ N(0, 4) dengan SD = 2. Selang [10, 14] juga memiliki h = 4 sehingga B(14) - B(10) ~ N(0, 4) berdistribusi persis sama. Latihan: bandingkan sebaran B(5) - B(4) dan B(100) - B(99).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian kebebasan dua kenaikan tak tumpang tindih diperdalam pada Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (E. Latihan menelusuri perubahan posisi rata-rata kuadrat). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 2: Ciri khas proses Wiener dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Ciri khas proses Wiener</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan empat aksioma baku proses Wiener standar {B(t) : t ≥ 0} secara ringkas dan operasional, yaitu titik awal nol, kenaikan saling bebas, kenaikan stasioner normal N(0, t-s), serta kontinuitas lintasan sampel.</p>

  <details>
  <summary><h3>A. Kenaikan bebas dan stasioner normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan empat aksioma definisi proses Wiener standar dan memeriksa keterpenuhannya pada contoh kandidat proses.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksioma 1: B(0) = 0 hampir pasti.</li>
    <li>Aksioma 2 & 3: kenaikan pada selang saling lepas bersifat bebas dan B(t) - B(s) ~ N(0, t - s).</li>
    <li>Aksioma 4: fungsi t ↦ B(t) kontinu pada setiap titik t ≥ 0 hampir pasti.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu proses stokastik {B(t) : t ≥ 0} disebut gerak Brown standar jika B(0) = 0, memiliki kenaikan saling bebas, kenaikan B(t) - B(s) ~ N(0, t - s) untuk 0 ≤ s ≤ t, dan lintasannya kontinu hampir pasti (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek B(0) = 0. 2) Uji kebebasan kenaikan pada 0 ≤ t₁ ≤ t₂ ≤ t₃ ≤ t₄. 3) Cek rata-rata 0 dan variansi t - s pada tiap kenaikan. 4) Pastikan tidak ada lompatan diskret.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji proses kandidat X(t) = t·Z dengan Z ~ N(0, 1) tunggal: X(0) = 0 dan kontinu, tetapi untuk [0, 1] dan [1, 2], kenaikan X(1) - X(0) = Z dan X(2) - X(1) = Z berkorelasi +1 (gagal bebas!). Selain itu Var(X(2)) = 4 ≠ 2. Jadi X(t) bukan gerak Brown. Latihan: uji apakah Y(t) = 2 B(t/4) memenuhi seluruh aksioma gerak Brown standar.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi eksistensi teoretis penuh oleh Wiener dan Lévy dengan deret Fourier-Schauder tidak dibuktikan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 1: Gagasan gerak Brown. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Contoh verifikasi sifat penskalaan dan pembalikan waktu) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Contoh verifikasi sifat penskalaan dan pembalikan waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa transformasi penskalaan (1/√c)B(ct) dan pembalikan waktu t·B(1/t) tetap berupa gerak Brown standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti sifat self-similarity: B_c(t) = c^(-1/2) B(ct) untuk setiap c > 0.</li>
    <li>Bukti simetri refleksi: -B(t) juga merupakan gerak Brown standar.</li>
    <li>Penggunaan sifat penskalaan untuk menyederhanakan perhitungan peluang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat penskalaan Brownian menyatakan bahwa untuk setiap konstanta c positif, proses B_c(t) = c^(-1/2) B(ct) memiliki distribusi proses yang identik dengan B(t) (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek nilai awal B_c(0) = 0. 2) Hitung E[B_c(t) - B_c(s)] = 0 dan Var(B_c(t) - B_c(s)) = (1/c)(ct - cs) = t - s. 3) Periksa kebebasan kenaikan dan kontinuitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil c = 9 sehingga B_9(t) = (1/3)B(9t). Pada t = 4, Var(B_9(4)) = (1/9)Var(B(36)) = 36/9 = 4, tepat sama dengan Var(B(4)). Simetri -B(t) memberi P(B(t) ≥ a) = P(B(t) ≤ -a). Latihan: buktikan proses pergeseran W(t) = B(t + s) - B(s) (untuk s ≥ 0 tetap) adalah gerak Brown standar.</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi inversi waktu penuh pada t = 0 hanya dibahas secara intuitif tanpa bukti martingal balik.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Kenaikan bebas dan stasioner normal). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Memeriksa sifat Markov sederhana pada proses Wiener) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa sifat Markov sederhana pada proses Wiener</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa sebaran bersyarat B(t) diberikan riwayat hingga waktu s hanya bergantung pada nilai terakhir B(s).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi B(t) = B(s) + (B(t) - B(s)) dengan suku kedua bebas dari masa lalu.</li>
    <li>Menghitung ekspektasi bersyarat E[B(t) | B(s) = x] = x dan variansi bersyarat t - s.</li>
    <li>Membedakan sifat Markov dari proses yang mengingat rata-rata masa lalu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena kenaikan B(t) - B(s) bebas dari sejarah F_s = σ(B(u) : u ≤ s), maka sebaran bersyarat B(t) | B(s) = x adalah N(x, t - s) (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis B(t) = B(s) + ΔB. 2) Gunakan B(s) = x sebagai konstanta saat mengondisikan. 3) Tambahkan sebaran ΔB ~ N(0, t - s).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui B(2) = 5. Maka sebaran B(6) diberikan B(2) = 5 adalah N(5, 4), sehingga P(B(6) > 7 | B(2) = 5) = P(Z > (7-5)/2) = P(Z > 1) ≈ 0,1587. Latihan: hitung P(B(10) ≤ 4 | B(1) = 1, B(4) = 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat Markov kuat (strong Markov property) dengan waktu henti umum dibahas ringkas di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Contoh verifikasi sifat penskalaan dan pembalikan waktu). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Menyimpulkan mengapa proses Poisson bukan proses Wiener) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan mengapa proses Poisson bukan proses Wiener</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan proses Poisson dan proses Wiener menggunakan aksioma kenaikan bebas dan kontinuitas lintasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan: keduanya dimulai dari 0 dan memiliki kenaikan saling bebas serta stasioner.</li>
    <li>Perbedaan: Poisson bernilai bulat dengan lompatan +1, sedangkan Wiener bernilai real kontinu.</li>
    <li>Perbedaan sebaran kenaikan: Poisson(λh) vs Normal(0, h).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun proses Poisson {N(t)} dan proses Wiener {B(t)} sama-sama tergolong proses Lévy (kenaikan bebas dan stasioner), hanya proses Wiener yang memiliki lintasan kontinu (Norris, 1997).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan aksioma awal, kebebasan, dan stasioneritas. 2) Uji kontinuitas lintasan dan nilai rata-rata. 3) Catat perbedaan variansi dan dukungan nilai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada selang [0, 1], proses Poisson laju λ = 2 mengambil nilai {0, 1, 2, ...} dengan lompatan diskret dan rata-rata 2. Proses Wiener B(1) ~ N(0, 1) bernilai real kontinu tanpa lompatan dan rata-rata 0. Latihan: bandingkan pula dengan proses Poisson terkompensasi N(t) - λt.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan umum proses Lévy lompatan tidak termasuk cakupan pengantar S1 ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Memeriksa sifat Markov sederhana pada proses Wiener). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Memeriksa kenaikan berurutan dengan tabel uji aksioma) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kenaikan berurutan dengan tabel uji aksioma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pengecekan nilai rata-rata, variansi, dan korelasi nol pada tiga kenaikan berturutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan empat titik waktu 0 ≤ t₁ ≤ t₂ ≤ t₃ ≤ t₄.</li>
    <li>Menghitung selisih Δ₁, Δ₂, Δ₃ dan panjang selang masing-masing.</li>
    <li>Memverifikasi bahwa Cov(Δ_i, Δ_j) = 0 untuk i ≠ j.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk variabel normal bersama, ketakberkorelasian Cov(Δ_i, Δ_j) = 0 ekuivalen dengan kebebasan statistik Δ_i ⊥ Δ_j (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk Δ₁ = B(t₂) - B(t₁) dan Δ₂ = B(t₄) - B(t₃). 2) Pastikan selang tidak tumpang tindih. 3) Verifikasi E[Δ_i] = 0, Var(Δ_i) = Δt_i, dan Cov(Δ₁, Δ₂) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk titik waktu (0, 1, 3, 7): Δ₁ = B(1) - B(0) ~ N(0, 1), Δ₂ = B(3) - B(1) ~ N(0, 2), Δ₃ = B(7) - B(3) ~ N(0, 4). Ketiganya saling bebas dengan jumlah variansi 1 + 2 + 4 = 7 = Var(B(7)). Latihan: hitung variansi masing-masing kenaikan dan totalnya untuk titik (0, 0,5, 2, 5,5, 10).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian kovariansi menggunakan fungsi karakteristik bersama tidak diuraikan panjang di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Menyimpulkan mengapa proses Poisson bukan proses Wiener). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 3: Sebaran posisi pada satu waktu dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sebaran posisi pada satu waktu</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan perhitungan langsung probabilitas, kuantil, densitas, dan ekspektasi fungsi posisi B(t) pada satu waktu tetap t > 0 menggunakan transformasi ke peubah normal baku Z.</p>

  <details>
  <summary><h3>A. Contoh perhitungan peluang dan kuantil posisi B(t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang B(t) jatuh di suatu selang serta menentukan batas simetris kuantil untuk tingkat kepercayaan tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi densitas f_{B(t)}(x) = (1/√(2πt)) exp(-x²/(2t)).</li>
    <li>Standarisasi z = x/√t untuk memakai tabel normal baku Φ(z).</li>
    <li>Menghitung kuantil ke-p sebagai x_p = √t · z_p.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap t positif tetap, posisi gerak Brown standar memenuhi B(t) ~ N(0, t) dengan densitas Gaussian terpusat di nol (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan √t. 2) Ubah batas selang a, b menjadi z_a = a/√t dan z_b = b/√t. 3) Hitung Φ(z_b) - Φ(z_a).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk t = 4 (√t = 2), hitung P(-1 ≤ B(4) ≤ 3) = Φ(1,5) - Φ(-0,5) = 0,9332 - 0,3085 = 0,6247. Kuantil 90% adalah x_{0,90} = 2 × 1,2816 = 2,563. Latihan: hitung P(B(9) > 4,5) dan kuantil 95% bagi B(9).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup estimasi parameter densitas dari data empiris.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 2: Ciri khas proses Wiener. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa fungsi pembangkit momen dan ekspektasi eksponensial) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa fungsi pembangkit momen dan ekspektasi eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung MGF E[exp(θ B(t))] = exp(θ² t / 2) beserta kegunaannya dalam model keuangan dan gerak Brown geometrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan singkat MGF dari B(t) = √t Z dan E[e^(uZ)] = e^(u²/2).</li>
    <li>Menurunkan rata-rata dan variansi posisi langsung dari turunan MGF.</li>
    <li>Identitas ekspektasi E[e^(σ B(t) - σ²t/2)] = 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi pembangkit momen (MGF) posisi Brownian pada waktu t adalah M_{B(t)}(θ) = E[e^(θ B(t))] = e^(θ² t / 2) untuk seluruh θ ∈ R (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusi u = θ√t ke M_Z(u) = e^(u²/2). 2) Dapatkan e^(θ²t/2). 3) Evaluasi pada θ tertentu untuk ekspektasi eksponensial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk t = 2 dan θ = 1: E[e^(B(2))] = e^(1²×2/2) = e¹ ≈ 2,7183, sedangkan e^(E[B(2)]) = e⁰ = 1 (menunjukkan ketaksamaan Jensen E[e^X] > e^(E[X])). Untuk σ = 0,5 dan t = 4: E[e^(0,5 B(4))] = e^(0,25×4/2) = e^(0,5) ≈ 1,6487. Latihan: hitung E[e^(2 B(3))] dan Var(e^(B(1))).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemanfaatan martingale eksponensial penuh pada teorema Girsanov berada di jenjang S2.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Contoh perhitungan peluang dan kuantil posisi B(t)). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan hubungan sebaran B(t) dengan jembatan dan skala) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan hubungan sebaran B(t) dengan jembatan dan skala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan identitas distribusi B(t) =^d √t B(1) untuk mereduksi seluruh masalah satu waktu ke kasus t = 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti kesamaan dalam distribusi (=^d) dibanding kesamaan titik demi titik.</li>
    <li>Perubahan lebar kurva lonceng seiring bertambahnya t.</li>
    <li>Puncak densitas f_{B(t)}(0) = 1/√(2πt) yang terus menurun menuju nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi B(t) menyebar merata seiring t → ∞: puncak densitas di nol turun sebagai (2πt)^(-1/2) sementara ekor melebar sebesar √t (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung tinggi puncak di x = 0 untuk t₁ dan t₂. 2) Cek rasio tinggi puncak = √(t₁/t₂). 3) Konversi masalah peluang ke kasus baku t = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 1, puncak densitas 1/√(2π) ≈ 0,3989. Pada t = 4, puncak turun separuh menjadi 0,1995. Pada t = 100, puncak tinggal 0,0399. Latihan: hitung nilai t saat puncak densitas tepat bernilai 0,1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan rinci jembatan Brownian (Brownian bridge) disajikan hanya sebatas perbandingan distribusi bersyarat pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa fungsi pembangkit momen dan ekspektasi eksponensial). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil peluang satu waktu secara terstandar) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil peluang satu waktu secara terstandar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan hasil perhitungan probabilitas satu waktu beserta parameter, nilai z, pembulatan, dan interpretasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom standar: waktu t, √t, batas [a, b], skor z, nilai Φ(z), peluang akhir.</li>
    <li>Mengecek jumlah peluang komplementer P(B(t) ≤ x) + P(B(t) > x) = 1.</li>
    <li>Konsistensi 4 angka desimal pada nilai Φ(z).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencatatan akurat nilai Φ(z) menjaga ketepatan saat hasil peluang satu waktu digabungkan dengan rumus prinsip refleksi (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis t dan √t. 2) Tulis transformasi z. 3) Verifikasi 0 ≤ p ≤ 1 dan simetri Φ(-z) = 1 - Φ(z).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk t = 16, P(B(16) ≤ 6) = Φ(6/4) = Φ(1,5) = 0,9332; komplemen P(B(16) > 6) = 0,0668 (cek: 0,9332 + 0,0668 = 1,0000). Latihan: lengkapi tabel catatan untuk P(|B(4)| > 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuat skrip visualisasi kurva densitas di subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan hubungan sebaran B(t) dengan jembatan dan skala). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan menelusuri momen mutlak dan median |B(t)|) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menelusuri momen mutlak dan median |B(t)|</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ekspektasi jarak mutlak E[|B(t)|] dan median dari |B(t)| menggunakan distribusi setengah normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti E[|Z|] = √(2/π) ≈ 0,7979 sehingga E[|B(t)|] = √(2t/π).</li>
    <li>Perbandingan E[|B(t)|] ≈ 0,798√t dengan SD(B(t)) = √t.</li>
    <li>Menentukan median |B(t)| dari kuantil ke-0,75 normal baku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peubah normal baku Z, ekspektasi mutlak bernilai E[|Z|] = √(2/π), sehingga jarak rata-rata partikel Brownian dari titik asal pada waktu t adalah E[|B(t)|] = √(2t/π) (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kalikan √t dengan √(2/π) ≈ 0,7979 untuk rata-rata jarak. 2) Kalikan √t dengan z_{0,75} ≈ 0,6745 untuk median jarak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 9 (√t = 3): E[|B(9)|] = 3 × 0,7979 ≈ 2,394, sedangkan median |B(9)| = 3 × 0,6745 ≈ 2,023 (selalu lebih kecil dari rata-rata karena ekor kanan). Latihan: hitung E[|B(2π)|] secara eksak dan mediannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Distribusi maksimum M(t) = max_{0≤s≤t} B(s) dibahas khusus pada Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil peluang satu waktu secara terstandar). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 4: Sebaran kenaikan dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sebaran kenaikan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas perhitungan probabilitas gabungan beberapa kenaikan B(t) - B(s), baik yang saling lepas maupun yang saling tumpang tindih, untuk menguatkan keterampilan manipulasi aljabar linear pada variabel Gaussian.</p>

  <details>
  <summary><h3>A. Contoh peluang kenaikan pada selang saling lepas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang gabungan dua kenaikan berurutan dengan memanfaatkan kebebasan statistiknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorisasi P(Δ₁ ∈ A, Δ₂ ∈ B) = P(Δ₁ ∈ A)·P(Δ₂ ∈ B).</li>
    <li>Contoh tiga langkah naik berturut-turut.</li>
    <li>Menghindari kesalahan mengalikan peluang untuk selang tumpang tindih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan pada selang saling lepas [t₁, t₂] dan [t₃, t₄] dengan t₂ ≤ t₃ selalu memenuhi P(Δ₁ ∈ A, Δ₂ ∈ B) = P(Δ₁ ∈ A)P(Δ₂ ∈ B) (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek tidak ada tumpang tindih antar selang. 2) Hitung peluang masing-masing kenaikan secara terpisah. 3) Kalikan seluruh peluang tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang B(1) > 0, B(3) - B(1) > 0, dan B(7) - B(3) > 0 masing-masing adalah 0,5 karena simetri normal. Karena ketiga selang saling lepas, peluang ketiganya terjadi bersamaan adalah (0,5)³ = 0,125. Latihan: hitung P(B(2) > 2, B(6) - B(2) < 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan peluang bersama nilai B(s) dan B(t) yang tumpang tindih; ini dibahas di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 3: Sebaran posisi pada satu waktu. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa kombinasi linear kenaikan saling bebas) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kombinasi linear kenaikan saling bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rata-rata dan variansi kombinasi linear a·Δ₁ + b·Δ₂ dari kenaikan yang tak tumpang tindih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat penjumlahan normal bebas: a·N(0, h₁) + b·N(0, h₂) ~ N(0, a²h₁ + b²h₂).</li>
    <li>Menghitung selisih antara dua kenaikan berturutan Δ₂ - Δ₁.</li>
    <li>Menyusun ulang ekspresi seperti B(t) + B(s) menjadi kombinasi kenaikan bebas 2B(s) + (B(t) - B(s)).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dekomposisi ortogonal B(t) + B(s) = 2B(s) + (B(t) - B(s)) untuk s ≤ t mengubah jumlah dua peubah terikat menjadi jumlah dua peubah bebas (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis seluruh suku B(t_k) dalam basis kenaikan bebas Δ_k. 2) Kumpulkan koefisien c_k tiap kenaikan. 3) Hitung Var = Σ c_k² Δt_k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk s = 2, t = 5, tulis B(5) + B(2) = 2B(2) + (B(5) - B(2)). Karena B(2) ~ N(0, 2) dan B(5)-B(2) ~ N(0, 3) saling bebas, maka Var(B(5) + B(2)) = 2²×2 + 1²×3 = 8 + 3 = 11. Latihan: hitung variansi 3B(1) + B(4) dengan dekomposisi serupa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan aljabar matriks kovariansi umum pada subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Contoh peluang kenaikan pada selang saling lepas). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan peluang B(t) melebihi B(s) dengan syarat awal) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan peluang B(t) melebihi B(s) dengan syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan sifat stasioner kenaikan untuk menjawab perbandingan posisi partikel pada dua waktu berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis ulang P(B(t) > B(s)) = P(B(t) - B(s) > 0) = 0,5.</li>
    <li>Menghitung P(B(t) > B(s) + c) = 1 - Φ(c/√(t-s)).</li>
    <li>Menggabungkan kondisi awal B(s) = x saat diperlukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang posisi naik lebih dari ambang c selama selang [s, t] hanya bergantung pada panjang h = t - s dan tidak dipengaruhi oleh nilai masa lalu B(s) (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pindahkan B(s) ke ruas kiri menjadi B(t) - B(s). 2) Tentukan h = t - s. 3) Hitung peluang normal N(0, h).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang partikel naik lebih dari 3 satuan antara t = 5 dan t = 9 adalah P(B(9) - B(5) > 3) = P(Z > 3/√4) = P(Z > 1,5) = 0,0668. Nilai ini sama persis dengan P(B(4) > 3). Latihan: hitung P(B(12) - B(3) ≤ -6).</p>

  <h4>Batas Cakupan</h4>
  <p>Peluang waktu pertama mencapai level c (first hitting time) berada di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa kombinasi linear kenaikan saling bebas). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil pengujian kenaikan multi-selang) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil pengujian kenaikan multi-selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel verifikasi multi-selang yang memuat titik batas, panjang h, simpangan baku √h, dan peluang masing-masing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan jumlah panjang selang berurutan Σ h_k = t_akhir - t_awal.</li>
    <li>Mengecek tidak adanya kesalahan menggunakan t sebagai ganti t - s.</li>
    <li>Mencatat hasil peluang gabungan untuk kasus bebas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit panjang selang mencegah kesalahan paling sering pada proses Wiener, yaitu memakai variansi t bukan t - s (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar setiap selang [s_k, t_k]. 2) Hitung h_k = t_k - s_k. 3) Cek Σ h_k dan selesaikan peluang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Partisi [0, 10] menjadi [0, 1], [1, 4], [4, 10]: h = (1, 3, 6), jumlah = 10. Peluang semua kenaikan berada dalam [-√h, +√h] adalah (0,6827)³ ≈ 0,3182. Latihan: buat tabel serupa untuk partisi [0, 2], [2, 6], [6, 15].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integrasi numerik Monte Carlo untuk selang acak.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan peluang B(t) melebihi B(s) dengan syarat awal). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan menelusuri tanda kenaikan pada partisi waktu) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menelusuri tanda kenaikan pada partisi waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang terjadinya pola tanda (+, −, +) pada tiga kenaikan berturut-turut serta jumlah total kenaikan positif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan indikator tanda kenaikan sebagai peubah Bernoulli(0,5) saling bebas.</li>
    <li>Distribusi binomial bagi banyaknya kenaikan positif dari n selang.</li>
    <li>Membandingkan pola simetris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada n selang waktu saling lepas, banyaknya kenaikan positif mengikuti distribusi Binomial(n, 0,5) tanpa memandang panjang masing-masing selang (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung jumlah selang n saling lepas. 2) Gunakan P(K = k) = C(n, k) (0,5)^n. 3) Tafsirkan hasilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 4 selang saling lepas tak sama panjang [0, 1], [1, 3], [3, 10], [10, 11], peluang tepat 3 kenaikan positif tetap C(4, 3) (0,5)⁴ = 4/16 = 0,25. Latihan: hitung peluang minimal 4 dari 5 kenaikan saling lepas bernilai positif.</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum arksinus untuk proporsi waktu di atas nol berada di luar cakupan S1 ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil pengujian kenaikan multi-selang). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (F. Memeriksa kenaikan ketika dua selang saling tumpang tindih) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kenaikan ketika dua selang saling tumpang tindih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung variansi dan korelasi dua kenaikan yang beririsan pada sebagian waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis ulang selang beririsan menjadi tiga potongan saling lepas.</li>
    <li>Membuktikan bahwa Cov(ΔA, ΔB) sama dengan panjang irisan |A ∩ B|.</li>
    <li>Mengecek kasus batas saat irisan kosong (Cov = 0) dan saat sama (Cov = |A|).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kovariansi dua kenaikan B(t₂) - B(t₁) dan B(t₄) - B(t₃) tepat sama dengan panjang irisan kedua selang tersebut, yakni |[t₁, t₂] ∩ [t₃, t₄]| (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi selang irisan [u, v]. 2) Hitung panjang L = max(0, min(t₂, t₄) - max(t₁, t₃)). 3) Hitung korelasi ρ = L / √(h₁ h₂).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Δ₁ = B(4) - B(1) (h₁ = 3) dan Δ₂ = B(6) - B(2) (h₂ = 4), irisannya adalah [2, 4] berpanjang L = 2. Jadi Cov(Δ₁, Δ₂) = 2 dan korelasi ρ = 2 / √12 ≈ 0,5774. Latihan: hitung kovariansi dan korelasi B(5) - B(0) dan B(8) - B(3).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis spektral deret waktu stasioner bukan fokus bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (E. Latihan menelusuri tanda kenaikan pada partisi waktu). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 5: Kovariansi antar waktu dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kovariansi antar waktu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus fundamental Cov(B(s), B(t)) = min(s, t), korelasi antar waktu, distribusi normal bivariat (B(s), B(t)), dan distribusi bersyarat jembatan Brownian sederhana.</p>

  <details>
  <summary><h3>A. Contoh penurunan Cov(B(s), B(t)) = min(s, t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan rumus kovariansi dua waktu dari sifat kenaikan bebas dan menggunakannya untuk berbagai pasangan (s, t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi B(t) = B(s) + (B(t) - B(s)) untuk 0 ≤ s ≤ t.</li>
    <li>Sifat bilinearitas kovariansi dan fakta Cov(B(s), B(t)-B(s)) = 0.</li>
    <li>Rumus korelasi ρ(s, t) = √(min(s, t) / max(s, t)).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap s, t ≥ 0 pada proses Wiener standar berlaku Cov(B(s), B(t)) = min(s, t) dan Corr(B(s), B(t)) = √(min(s, t)/max(s, t)) (untuk s, t positif) (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Asumsikan s ≤ t tanpa mengurangi keumuman. 2) Hitung Cov(B(s), B(s) + (B(t) - B(s))) = Var(B(s)) + 0 = s. 3) Simpulkan bentuk simetris min(s, t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk s = 2 dan t = 8: Cov(B(2), B(8)) = 2, dan korelasi ρ = √(2/8) = √0,25 = 0,5. Untuk s = 1 dan t = 100: korelasi turun menjadi √0,01 = 0,1. Latihan: hitung Cov dan Corr untuk pasangan (s, t) = (3, 12) dan (9, 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan teorema karakterisasi proses Gaussian umum melalui kernel definit positif.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 4: Sebaran kenaikan. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa matriks kovariansi untuk tiga titik waktu) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa matriks kovariansi untuk tiga titik waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks kovariansi Σ bagi vektor [B(t₁), B(t₂), B(t₃)]^T dan menghitung variansi kombinasi linear.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola simetris matriks Σ_{ij} = min(t_i, t_j).</li>
    <li>Evaluasi bentuk kuadratik c^T Σ c = Var(Σ c_i B(t_i)).</li>
    <li>Verifikasi bahwa diagonal utama matriks sama dengan vektor waktu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap vektor waktu terbatas [B(t₁), ..., B(t_n)]^T berdistribusi normal multivariat N(0, Σ) dengan entri Σ_{ij} = min(t_i, t_j) (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi baris dan kolom Σ dengan min(t_i, t_j). 2) Pastikan matriks simetris. 3) Hitung Var(c^T X) = c^T Σ c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk t = (1, 3, 5), matriks Σ = [[1, 1, 1], [1, 3, 3], [1, 3, 5]]. Hitung Var(B(1) - 2B(3) + B(5)) = 1 + 4(3) + 5 + 2(-2)(1) + 2(1)(1) + 2(-2)(3) = 18 - 4 + 2 - 12 = 4. Cek lewat kenaikan bebas: -B(1) - (B(3)-B(1)) + (B(5)-B(3)) punya variansi 1 + 2 + 2 - tunggu: koefisien B(1) adalah 1-2+1=0, B(3)-B(1) adalah -2+1=-1, B(5)-B(3) adalah +1, sehingga variansi 0²×1 + (-1)²×2 + 1²×2 = 4 (cocok!). Latihan: susun Σ untuk t = (2, 4, 9) dan hitung Var(B(2) + B(4) - B(9)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian definit positif matriks Σ menggunakan integral Wiener tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Contoh penurunan Cov(B(s), B(t)) = min(s, t)). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan distribusi bersyarat jembatan Brownian) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan distribusi bersyarat jembatan Brownian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rata-rata dan variansi bersyarat B(s) ketika diketahui posisi awal B(0) = 0 dan posisi akhir B(t) = b.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus interpolasi linier rata-rata: E[B(s) | B(t) = b] = (s/t)·b untuk 0 ≤ s ≤ t.</li>
    <li>Rumus variansi parabolik: Var(B(s) | B(t) = b) = s(t - s)/t.</li>
    <li>Letak ketidakpastian maksimum tepat di titik tengah s = t/2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 ≤ s ≤ t, distribusi bersyarat B(s) diberikan B(t) = b adalah normal N((s/t)b, s(t-s)/t) (Lawler, 2006). Bila b = 0, proses ini disebut jembatan Brownian standar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan rumus normal bivariat μ_{s|t} = (Cov/Var_t)·b = (s/t)·b. 2) Hitung σ²_{s|t} = s - s²/t = s(t-s)/t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui B(4) = 8. Pada titik tengah s = 2: rata-rata bersyarat = (2/4)×8 = 4, variansi = 2×2/4 = 1, sehingga B(2) | B(4)=8 ~ N(4, 1). Pada s = 1: N(2, 0,75). Latihan: tentukan distribusi bersyarat B(3) diberikan B(12) = -4.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan jembatan Brownian dalam uji statistik Kolmogorov-Smirnov berada di cabang Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa matriks kovariansi untuk tiga titik waktu). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil kovariansi dan korelasi antar waktu) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil kovariansi dan korelasi antar waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan ringkasan pasangan waktu, nilai Cov, ρ, dan interpretasi kekuatan ketergantungan linier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: (s, t), min(s, t), max(s, t), Cov, ρ.</li>
    <li>Pengamatan bahwa makin dekat s dan t, makin mendekati 1 nilai korelasinya.</li>
    <li>Pencatatan rasio variansi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi ρ(s, t) = √(s/t) hanya bergantung pada rasio waktu s/t, bukan selisih t - s, akibat sifat penskalaan Brownian (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rasio s/t (untuk s ≤ t). 2) Ambil akar kuadratnya untuk ρ. 3) Verifikasi 0 ≤ ρ ≤ 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan (1, 2) dan (10, 20): keduanya punya selisih berbeda (1 vs 10), tetapi rasio sama (0,5) sehingga korelasinya sama persis, ρ = √0,5 ≈ 0,7071. Latihan: cari dua pasangan waktu berbeda yang keduanya memiliki korelasi 0,8.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas autokorelasi proses Ornstein-Uhlenbeck stasioner.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan distribusi bersyarat jembatan Brownian). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Memeriksa kenaikan dan korelasi tanda pada dua waktu) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kenaikan dan korelasi tanda pada dua waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang kedua titik B(s) dan B(t) bertanda sama menggunakan rumus Sheppard untuk normal bivariat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus P(B(s) > 0, B(t) > 0) = 1/4 + (1/(2π)) arcsin(ρ).</li>
    <li>Cek nilai batas saat ρ = 0 (peluang 1/4) dan ρ = 1 (peluang 1/2).</li>
    <li>Menggunakan nilai arcsin(√(s/t)) dalam radian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua peubah normal baku berkorelasi ρ, berlaku P(Z₁ > 0, Z₂ > 0) = 1/4 + arcsin(ρ)/(2π) (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ρ = √(s/t). 2) Evaluasi arcsin(ρ) dalam radian. 3) Substitusi ke rumus dan cek hasil berada di antara 0,25 dan 0,50.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk s = 1 dan t = 4, ρ = 0,5 dan arcsin(0,5) = π/6. Jadi P(B(1) > 0, B(4) > 0) = 1/4 + (π/6)/(2π) = 1/4 + 1/12 = 1/3 ≈ 0,3333. Dengan simetri, peluang bertanda sama adalah 2/3. Latihan: hitung P(B(1) > 0, B(2) > 0) dengan ρ = 1/√2.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian integral polar untuk rumus Sheppard tidak dimasukkan dalam buku pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil kovariansi dan korelasi antar waktu). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 6: Lintasan kontinu tetapi tak mulus dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Lintasan kontinu tetapi tak mulus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan sifat geometrik paling mengejutkan dari lintasan gerak Brown: kontinu di setiap titik tetapi tidak terdiferensialkan di mana pun (hampir pasti), serta memiliki variasi total tak hingga.</p>

  <details>
  <summary><h3>A. Contoh kemiringan tali busur yang meledak saat Δt → 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sebaran rasio beda (B(t + h) - B(t))/h untuk menunjukkan mengapa turunan B'(t) tidak ada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebaran rasio beda ~ N(0, 1/h) dengan simpangan baku 1/√h.</li>
    <li>Saat h → 0, simpangan baku tumbuh tanpa batas menuju ∞.</li>
    <li>Peluang |ΔB/h| > M menuju 1 untuk konstanta M sebesar apa pun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kemiringan selang [t, t+h] adalah Q_h = (B(t+h) - B(t))/h yang berdistribusi N(0, 1/h) (Lawler, 2006). Ketika h → 0, nilai mutlak |Q_h| membesar tanpa batas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan ΔB ~ N(0, h). 2) Bagi dengan h sehingga Var(ΔB/h) = h/h² = 1/h. 3) Hitung P(|Q_h| > M) = 2(1 - Φ(M√h)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil ambang M = 100. Untuk h = 10^(-4), M√h = 1 sehingga P(|Q_h| > 100) = 2(1 - Φ(1)) ≈ 0,3173. Untuk h = 10^(-6), M√h = 0,1 sehingga P(|Q_h| > 100) ≈ 0,9203. Untuk h = 10^(-8), peluangnya ≈ 0,9920. Latihan: hitung P(|Q_h| > 50) untuk h = 0,01 dan h = 0,0001.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema penuh Dvoretzky-Erdős-Kakutani tentang ketakterdiferensialan serentak di semua titik tidak dibuktikan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 5: Kovariansi antar waktu. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa pertumbuhan panjang lintasan (variasi total)) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa pertumbuhan panjang lintasan (variasi total)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ekspektasi jumlah nilai mutlak kenaikan pada partisi seragam [0, t] menjadi n bagian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi variasi total diskret V_n^{(1)} = Σ |B(t_k) - B(t_{k-1})|.</li>
    <li>Rumus ekspektasi E[V_n^{(1)}] = n · √(2(t/n)/π) = √(2tn/π).</li>
    <li>Divergensi E[V_n^{(1)}] → ∞ saat n → ∞.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variasi total (total variation) gerak Brown pada selang [0, t] bernilai tak hingga hampir pasti karena E[V_n^{(1)}] tumbuh sebesar √n (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung panjang tiap subselang h = t/n. 2) Hitung E[|ΔB_k|] = √(2h/π). 3) Kalikan dengan n dan amati ketergantungan pada √n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 1: untuk n = 100, E[V_100^{(1)}] = 10 × √(2/π) ≈ 7,98. Untuk n = 10⁴, nilainya melonjak menjadi 79,8. Untuk n = 10⁶, menjadi 798. Latihan: hitung n minimum agar E[V_n^{(1)}] > 100 pada selang [0, 4].</p>

  <h4>Batas Cakupan</h4>
  <p>Dampak variasi total tak hingga terhadap kegagalan integral Riemann-Stieltjes menjadi pengantar menuju S2.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Contoh kemiringan tali busur yang meledak saat Δt → 0). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan mengapa kecepatan partikel tak terdefinisi) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan mengapa kecepatan partikel tak terdefinisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan implikasi fisis dan matematis dari tidak adanya turunan lintasan Brownian pada model matematika ideal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontras antara perpindahan x(t) = B(t) yang terdefinisi jelas dan kecepatan B'(t) yang tak ada.</li>
    <li>Mengapa dalam fisika nyata partikel punya massa sehingga kecepatannya terhingga (model Ornstein-Uhlenbeck).</li>
    <li>Arti frasa 'kontinuitas Hölder orde kurang dari 0,5'.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model Wiener adalah aproksimasi makroskopis yang tepat pada skala waktu di atas waktu relaksasi tumbukan molekul, namun tidak memiliki turunan kecepatan sesaat (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek skala perubahan |ΔB| ≈ √h. 2) Bandingkan terhadap fungsi Lipschitz/mulus |Δf| ≈ C·h. 3) Simpulkan mengapa rasio h^(0,5)/h = h^(-0,5) divergen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika selang waktu diperkecil 100 kali (dari 1 s ke 0,01 s), perpindahan khas fungsi mulus mengecil 100 kali, tetapi perpindahan khas gerak Brown hanya mengecil √100 = 10 kali sehingga grafik tetap tampak bergerigi serupa saat diperbesar. Latihan: hitung rasio perpindahan khas untuk pengecilan selang 10⁴ kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan dimensi Hausdorff grafik gerak Brown secara formal.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa pertumbuhan panjang lintasan (variasi total)). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil perbandingan fungsi mulus dan lintasan Brownian) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil perbandingan fungsi mulus dan lintasan Brownian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum empat perbedaan kunci antara kurva kalkulus klasik dan lintasan gerak Brown dalam satu tabel ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aspek: kontinuitas, turunan, variasi total, variasi kuadratik.</li>
    <li>Penjelasan satu kalimat untuk setiap baris perbandingan.</li>
    <li>Penanda bahwa variasi kuadratik menjadi topik utama Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembandingan sistematis mencegah penerapan keliru aturan rantai kalkulus biasa pada proses Brownian (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun 4 baris sifat. 2) Isi kolom fungsi mulus C¹. 3) Isi kolom gerak Brown B(t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada [0, t], fungsi mulus f(t) = sin(t) memiliki turunan kontinu, variasi total berhingga, dan variasi kuadratik nol. Sebaliknya B(t) kontinu, tanpa turunan, variasi total ∞, dan variasi kuadratik t. Latihan: tentukan variasi total dan kuadratik dari f(t) = 3t pada [0, 2].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas aturan rantai Itô (dibahas pada jenjang S2).</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan mengapa kecepatan partikel tak terdefinisi). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan menelusuri perilaku rasio beda pada tiga skala h) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menelusuri perilaku rasio beda pada tiga skala h</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan menafsirkan simpangan baku rasio beda untuk h = 1, 0,04, dan 0,0001.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung 1/√h secara presisi.</li>
    <li>Menghitung peluang |Q_h| ≥ 10 pada setiap skala h.</li>
    <li>Menarik kesimpulan dari tren peluang yang terus mendekati 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang P(|B(t+h) - B(t)|/h ≥ K) = 2 Φ(-K√h) naik monoton menuju 1 saat h → 0 untuk setiap konstanta K positif (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung √h dan 1/√h. 2) Evaluasi K√h. 3) Cari 2(1 - Φ(K√h)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk K = 10: h = 1 → SD = 1, P ≈ 0; h = 0,04 → SD = 5, K√h = 2, P = 2(1-0,9772) = 0,0456; h = 0,0001 → SD = 100, K√h = 0,1, P = 2(1-0,5398) = 0,9204. Latihan: hitung peluang tersebut untuk K = 5 dan h = 0,01.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konstruksi fungsi Weierstrass deterministik.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil perbandingan fungsi mulus dan lintasan Brownian). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 7: Variasi kuadrat sederhana dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Variasi kuadrat sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji hasil paling ikonik dari analisis Brownian tingkat S1: jumlah kuadrat kenaikan pada partisi [0, t] konvergen dalam rata-rata kuadrat menuju nilai deterministik t.</p>

  <details>
  <summary><h3>A. Contoh perhitungan ekspektasi dan variansi Q_n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[Q_n] = t dan Var(Q_n) = 2t²/n bagi variasi kuadrat diskret Q_n = Σ (B(t_k) - B(t_{k-1}))² pada partisi seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan E[(ΔB_k)²] = h = t/n sehingga E[Q_n] = n·(t/n) = t.</li>
    <li>Menggunakan Var((ΔB_k)²) = 2h² (dari Var(Z²) = 2).</li>
    <li>Bukti Var(Q_n) = n · 2(t/n)² = 2t²/n → 0 saat n → ∞.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variasi kuadratik diskret Q_n = Σ_{k=1}^n (ΔB_k)² memenuhi E[Q_n] = t dan Var(Q_n) = 2 Σ (t_k - t_{k-1})² (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung h = t/n. 2) Jumlahkan E[Q_n] = n·h = t. 3) Jumlahkan Var(Q_n) = 2n·h² = 2t²/n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk t = 3 dan n = 100: E[Q_100] = 3, Var(Q_100) = 2×9/100 = 0,18, SD(Q_100) ≈ 0,424. Bila n ditingkatkan menjadi 10⁴, SD(Q_10000) = √(18/10⁴) ≈ 0,0424 (turun 10 kali lipat). Latihan: hitung E[Q_n] dan SD(Q_n) untuk t = 4 dan n = 500.</p>

  <h4>Batas Cakupan</h4>
  <p>Konvergensi hampir pasti melalui ketaksamaan Borel-Cantelli hanya disinggung sebagai catatan pengayaan.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 6: Lintasan kontinu tetapi tak mulus. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa konvergensi L² menggunakan ketaksamaan Chebyshev) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa konvergensi L² menggunakan ketaksamaan Chebyshev</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa peluang |Q_n - t| > ε dapat dibuat sekecil apa pun dengan memperbesar jumlah partisi n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan Chebyshev: P(|Q_n - t| > ε) ≤ Var(Q_n)/ε² = 2t²/(n ε²).</li>
    <li>Menghitung ukuran partisi n minimum agar peluang galat di bawah 5%.</li>
    <li>Perbandingan kecepatan penurunan variansi sebagai 1/n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena lim E[(Q_n - t)²] = lim 2t²/n = 0 saat n → ∞, maka Q_n konvergen dalam rata-rata kuadrat (L²) menuju konstanta t (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan batas galat ε dan tingkat kegagalan α. 2) Selesaikan 2t²/(n ε²) ≤ α untuk memperoleh n ≥ 2t²/(α ε²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada selang [0, 1], agar P(|Q_n - 1| > 0,1) ≤ 0,05, ketaksamaan Chebyshev mensyaratkan n ≥ 2(1)/(0,05×0,01) = 4.000 subselang. Latihan: hitung n minimum menurut Chebyshev agar P(|Q_n - 2| > 0,2) ≤ 0,01.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema batas pusat untuk (Q_n - t)/√(2t²/n) tidak dibuktikan di bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Contoh perhitungan ekspektasi dan variansi Q_n). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan mengapa variasi kuadratik fungsi mulus bernilai nol) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan mengapa variasi kuadratik fungsi mulus bernilai nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan variasi kuadratik fungsi C¹ dengan proses Wiener untuk menonjolkan munculnya suku (dB)² = dt.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas Q_n(f) ≤ max|f'|² · (t/n) · t → 0 saat n → ∞.</li>
    <li>Kontras antara (dt)² → 0 dan (ΔB)² → dt.</li>
    <li>Makna intuitif aturan hitung informal dB · dB = dt sebagai rangkuman variasi kuadratik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari setiap fungsi kontinu terdiferensialkan yang memiliki variasi kuadratik nol, gerak Brown selalu mengakumulasi variasi kuadratik [B, B]_t = t (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk fungsi mulus f, taksir |Δf_k| ≤ M·h. 2) Jumlahkan Σ M² h² = M² t² / n. 3) Amati limit nol saat n → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(t) = 2t pada [0, 1] dengan n subselang seragam: Q_n(f) = Σ (2/n)² = 4/n. Saat n = 1.000, Q_n(f) = 0,004 (menuju 0). Sebaliknya untuk B(t), E[Q_1000] = 1,000. Latihan: hitung Q_n(f) untuk f(t) = 5t pada [0, 2] dengan n = 100 dan n = 10.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan integral Itô ∫ B(s) dB(s) = (B(t)² - t)/2 secara penuh di jenjang S1.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa konvergensi L² menggunakan ketaksamaan Chebyshev). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil variasi kuadratik pada partisi tak seragam) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil variasi kuadratik pada partisi tak seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[Q] dan Var(Q) ketika subselang waktu memiliki panjang yang berbeda-beda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis mesh partisi ||Π|| = max(t_k - t_{k-1}).</li>
    <li>Bukti E[Q_Π] = Σ h_k = t dan Var(Q_Π) = 2 Σ h_k² ≤ 2t ||Π||.</li>
    <li>Pentingnya syarat ||Π|| → 0 (bukan sekadar n → ∞).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk partisi tak seragam Π dengan mesh ||Π|| = max_k (t_k - t_{k-1}), berlaku Var(Q_Π) = 2 Σ h_k² ≤ 2t ||Π|| (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar panjang h_k tiap subselang. 2) Pastikan Σ h_k = t. 3) Hitung 2 Σ h_k² dan bandingkan dengan batas atas 2t ||Π||.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Partisi [0, 4] menjadi [0, 0,5], [0,5, 1,5], [1,5, 4]: h = (0,5, 1,0, 2,5), ||Π|| = 2,5. E[Q] = 4, Var(Q) = 2(0,25 + 1,0 + 6,25) = 15,0 ≤ 2×4×2,5 = 20,0. Latihan: hitung Var(Q) untuk partisi [0, 1], [1, 2], [2, 4] pada [0, 4].</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan teori kuadratik variasi untuk semimartingal umum tidak masuk cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan mengapa variasi kuadratik fungsi mulus bernilai nol). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan menelusuri galat baku Q_n untuk n berbeda) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menelusuri galat baku Q_n untuk n berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penghitungan SD(Q_n) = t√(2/n) dan memverifikasi kapan galat turun di bawah 1%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan rumus langsung SD(Q_n)/t = √(2/n).</li>
    <li>Menyadari galat relatif tidak bergantung pada panjang t.</li>
    <li>Menghitung n agar galat relatif ≤ 0,05 atau 0,01.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif variasi kuadratik diskret SD(Q_n)/E[Q_n] = √(2/n) murni ditentukan oleh jumlah subselang n (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan rumus √(2/n). 2) Untuk target galat relatif r, selesaikan n ≥ 2/r².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk galat relatif r = 0,10 (10%), butuh n ≥ 2/0,01 = 200. Untuk r = 0,01 (1%), butuh n ≥ 2/0,0001 = 20.000. Latihan: hitung galat relatif pada n = 50, n = 800, dan n = 5.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi komputer penuh (simulasi dibahas pada Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil variasi kuadratik pada partisi tak seragam). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (F. Memeriksa kenaikan skala √t terhadap [B, B]_t) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kenaikan skala √t terhadap [B, B]_t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung variasi kuadratik untuk proses Wiener berskala σ B(t) dan mengaitkannya dengan estimasi volatilitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti [σ B, σ B]_t = σ² t.</li>
    <li>Cara menaksir parameter σ² dari data deret waktu diskret berfrekuensi tinggi.</li>
    <li>Catatan bahwa geseran μt tidak mengubah variasi kuadratik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan geseran linier μt memiliki variasi kuadratik nol sehingga untuk X(t) = μt + σ B(t) tetap berlaku [X, X]_t = σ² t (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Σ (ΔX_k)² pada [0, t]. 2) Bagi dengan t untuk mengestimasi σ². 3) Ambil akar kuadratnya untuk taksiran volatilitas σ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada selang [0, 1] dengan n = 100 teramati Σ (ΔX_k)² = 0,092, maka taksiran σ² ≈ 0,092 dan taksiran volatilitas σ ≈ √0,092 ≈ 0,303. Latihan: hitung taksiran σ bila pada [0, 4] diperoleh jumlah kuadrat kenaikan sebesar 0,64.</p>

  <h4>Batas Cakupan</h4>
  <p>Masalah derau mikrostruktur pasar pada estimasi volatilitas nyata berada di luar cakupan S1.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (E. Latihan menelusuri galat baku Q_n untuk n berbeda). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 8: Proses Wiener dengan geseran dan skala dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Proses Wiener dengan geseran dan skala</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas gerak Brown standar B(t) menjadi gerak Brown dengan geseran (drift) μ dan skala volatilitas σ, yaitu X(t) = x₀ + μt + σ B(t), yang menjadi model utama dalam fisika dan keuangan dasar.</p>

  <details>
  <summary><h3>A. Contoh distribusi X(t) = x₀ + μt + σ B(t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rata-rata, variansi, simpangan baku, dan peluang posisi gerak Brown berparameter (x₀, μ, σ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter x₀ (posisi awal), μ (laju geseran), dan σ > 0 (volatilitas).</li>
    <li>Distribusi X(t) ~ N(x₀ + μt, σ²t).</li>
    <li>Transformasi balik menjadi B(t) = (X(t) - x₀ - μt)/σ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses X(t) = x₀ + μt + σ B(t) disebut gerak Brown dengan drift μ dan koefisien difusi σ² (volatilitas σ > 0) (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rata-rata m(t) = x₀ + μt. 2) Hitung simpangan baku s(t) = σ√t. 3) Standarisasi z = (x - m(t))/s(t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan x₀ = 10, μ = 0,5, σ = 2. Pada t = 4: E[X(4)] = 10 + 2 = 12, SD(X(4)) = 2×√4 = 4, sehingga X(4) ~ N(12, 16). Peluang P(X(4) > 18) = P(Z > (18-12)/4) = P(Z > 1,5) = 0,0668. Latihan: hitung P(X(9) ≤ 10) untuk x₀ = 5, μ = 1, σ = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup parameter μ(t) dan σ(t) yang bergantung waktu atau keadaan (difusi Itô).</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 7: Variasi kuadrat sederhana. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa persaingan antara geseran μt dan sebaran σ√t) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa persaingan antara geseran μt dan sebaran σ√t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pada waktu berapa efek geseran μt mulai mengalahkan ketidakpastian acak σ√t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio sinyal terhadap derau (SNR) = |μ|t / (σ√t) = (|μ|/σ)√t.</li>
    <li>Waktu kritis t_c = (σ/μ)² saat rata-rata geseran tepat menyamai satu simpangan baku.</li>
    <li>Arti fisis: jangka pendek didominasi acak, jangka panjang didominasi geseran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada jangka pendek t sangat kecil, σ√t mendominasi |μ|t; namun seiring t membesar, rasio |μ|√t/σ tumbuh tanpa batas sehingga drift menguasai arah gerak (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung t_c = (σ/μ)². 2) Evaluasi peluang P(X(t) > x₀) = Φ((μ/σ)√t) pada beberapa nilai t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk μ = 0,5 dan σ = 2: t_c = (2/0,5)² = 16. Pada t = 1, P(X(1) > x₀) = Φ(0,25) = 0,5987 (hampir seperti lempar koin). Pada t = 16, peluang naik mencapai Φ(1) = 0,8413. Pada t = 64, mencapai Φ(2) = 0,9772. Latihan: hitung t_c dan P(X(t_c) > x₀) untuk μ = 0,2 dan σ = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan pada teori risiko kebangkrutan penuh berada di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Contoh distribusi X(t) = x₀ + μt + σ B(t)). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan kovariansi dan sifat kenaikan X(t)) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan kovariansi dan sifat kenaikan X(t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana penambahan μt dan σ memengaruhi rata-rata kenaikan tetapi tidak mengubah bentuk dasar kovariansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan X(t) - X(s) ~ N(μ(t-s), σ²(t-s)).</li>
    <li>Kovariansi Cov(X(s), X(t)) = σ² min(s, t) (bebas dari x₀ dan μ).</li>
    <li>Kebebasan kenaikan tetap terpelihara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan konstanta x₀ dan fungsi deterministik μt menggeser rata-rata tanpa mengubah kovariansi: Cov(X(s), X(t)) = σ² min(s, t) (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ΔX = μ(t-s) + σΔB. 2) Cek E[ΔX] = μ(t-s) dan Var(ΔX) = σ²(t-s). 3) Cek Cov(X(s), X(t)) = σ² min(s, t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x₀ = 100, μ = 3, σ = 0,5: Cov(X(4), X(10)) = 0,25 × 4 = 1,0, dan korelasi tetap √(4/10) ≈ 0,6325. Latihan: tentukan distribusi kenaikan X(7) - X(2) dan korelasi (X(2), X(7)) untuk μ = -1, σ = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup korelasi silang dua gerak Brown berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa persaingan antara geseran μt dan sebaran σ√t). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil penaksiran parameter μ dan σ dari data) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil penaksiran parameter μ dan σ dari data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan cara sederhana menaksir μ dan σ dari selang waktu berjarak sama Δt.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penaksir μ̂ = (X(T) - X(0)) / T yang hanya bergantung pada titik awal dan akhir.</li>
    <li>Penaksir σ̂² = (1/T) Σ (ΔX_k - μ̂Δt)².</li>
    <li>Menyadari mengapa μ sulit ditaksir presisi dibanding σ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketepatan penaksir drift μ̂ hanya membaik sebagai σ/√T (membutuhkan horizon panjang T), sedangkan taksiran volatilitas σ̂² membaik dengan memperkecil Δt (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung μ̂ dari selisih ujung dibagi T. 2) Hitung variasi kuadratik terkoreksi untuk σ̂². 3) Laporkan galat baku μ̂ sebesar σ/√T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lintasan pada [0, 10] mulai di 5 dan berakhir di 13 dengan σ = 2. Diperoleh μ̂ = (13-5)/10 = 0,8 dengan galat baku SE = 2/√10 ≈ 0,632 (selang 95% cukup lebar: [-0,44, +2,04]). Latihan: hitung μ̂ dan galat bakunya bila T = 40, X(0) = 0, X(40) = 20, σ = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Inferensi statistik formal MLE penuh dibahas pada cabang Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan kovariansi dan sifat kenaikan X(t)). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Memeriksa kenaikan gerak Brown geometrik (pengantar)) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kenaikan gerak Brown geometrik (pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan bentuk S(t) = S(0) exp(μ_g t + σ B(t)) sebagai jembatan ke soal cerita harga saham Bab 15.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis ln(S(t)/S(0)) = μ_g t + σ B(t) ~ N(μ_g t, σ²t).</li>
    <li>Rumus nilai harapan E[S(t)] = S(0) exp((μ_g + σ²/2)t).</li>
    <li>Mengapa return logaritmik saling bebas dan stasioner.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerak Brown geometrik S(t) = S(0) exp(μ_g t + σ B(t)) menjamin nilai S(t) selalu positif dan memiliki return logaritmik normal (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil logaritma natural ln(S(t)/S(0)). 2) Gunakan MGF B(t) untuk menghitung E[S(t)] = S(0)e^((μ_g + σ²/2)t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk S(0) = 100, μ_g = 0,04, σ = 0,2, t = 1: E[S(1)] = 100 exp(0,04 + 0,02) = 100 e^(0,06) ≈ 106,18. Nilai mediannya 100 e^(0,04) ≈ 104,08 (selalu lebih kecil dari rata-rata). Latihan: hitung rata-rata dan median S(2) untuk S(0) = 50, μ_g = 0,05, σ = 0,3.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan rumus Black-Scholes lengkap tidak termasuk cakupan buku pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil penaksiran parameter μ dan σ dari data). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 9: Gerak Brown sebagai batas jalan acak dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Gerak Brown sebagai batas jalan acak</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan proses diskret (jalan acak simetris pada rumpun 05) menuju proses kontinu gerak Brown melalui penskalaan difusif n langkah dan teorema limit pusat (prinsip invariansi Donsker).</p>

  <details>
  <summary><h3>A. Contoh penskalaan difusif jalan acak simetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun proses W_n(t) = (1/√n) S_{⌊nt⌋} dari jalan acak simetris dan memverifikasi nilai rata-rata serta variansinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah acak Y_k bernilai +1 atau -1 masing-masing berpeluang 1/2.</li>
    <li>Rata-rata E[S_k] = 0 dan variansi Var(S_k) = k.</li>
    <li>Penskalaan waktu t → nt dan ruang x → x/√n sehingga Var(W_n(t)) → t.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses jalan acak terskala W_n(t) = S_{⌊nt⌋} / √n (dengan interpolasi linier) konvergen dalam distribusi menuju gerak Brown standar B(t) saat n → ∞ (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan jumlah langkah k = ⌊nt⌋. 2) Hitung E[W_n(t)] = 0. 3) Hitung Var(W_n(t)) = ⌊nt⌋ / n dan cek limitnya saat n → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk t = 0,55 dan n = 10: k = 5 sehingga Var(W_10(0,55)) = 5/10 = 0,50 (galat 0,05). Untuk n = 100: k = 55 sehingga Var = 55/100 = 0,55 (tepat). Untuk n = 1000: k = 550, Var = 0,55. Latihan: hitung Var(W_n(0,73)) untuk n = 10, 50, dan 100.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian keketatan (tightness) ukuran ruang C[0, 1] pada teorema Donsker tidak diuraikan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 8: Proses Wiener dengan geseran dan skala. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa konvergensi peluang melalui teorema limit pusat) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa konvergensi peluang melalui teorema limit pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan peluang eksak binomial jalan acak terskala terhadap aproksimasi normal gerak Brown.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis P(W_n(1) ≤ x) = P(S_n ≤ x√n).</li>
    <li>Menghitung selisih antara peluang binomial eksak dan Φ(x).</li>
    <li>Menyadari peran koreksi kekontinuan pada n kecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut teorema limit pusat de Moivre-Laplace, untuk setiap x ∈ R berlaku lim P(S_n / √n ≤ x) = Φ(x) = P(B(1) ≤ x) saat n → ∞ (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis S_n = 2K - n dengan K ~ Binomial(n, 0,5). 2) Hitung P(K ≤ (n + x√n)/2). 3) Bandingkan dengan Φ(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 16 dan x = 0,5: x√n = 2, sehingga S_16 ≤ 2 ⇔ K ≤ 9. Peluang binomial eksak P(K ≤ 9) = 0,7728; aproksimasi normal Φ(0,5) = 0,6915 (dengan koreksi kekontinuan (9,5-8)/2 = 0,75 memberi Φ(0,75) = 0,7734, sangat akurat!). Latihan: bandingkan P(S_20 = 0) dengan aproksimasi densitas gerak Brown.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus Stirling penuh pada buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Contoh penskalaan difusif jalan acak simetris). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan mengapa penskalaan ruang harus 1/√n bukan 1/n) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan mengapa penskalaan ruang harus 1/√n bukan 1/n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kegagalan penskalaan hukum bilangan besar (1/n) dan ledakan penskalaan berlebih (1/n^(1/4)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penskalaan S_n/n → 0 hampir pasti (menghasilkan garis datar nol).</li>
    <li>Penskalaan S_n/n^(1/4) memiliki variansi √n → ∞.</li>
    <li>Hanya eksponen tepat 1/2 yang menjaga variansi berhingga tak nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksponen penskalaan difusif tepat α = 1/2 karena Var(S_n / n^α) = n^(1 - 2α), yang bernilai konstan 1 hanya jika 1 - 2α = 0 (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Var(S_n / n^α) = n / n^(2α) = n^(1-2α). 2) Evaluasi limit saat n → ∞ untuk α = 1, α = 1/2, dan α = 1/4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 10⁴: jika α = 1, SD = 0,01 (menciut ke 0); jika α = 1/2, SD = 1,00 (stabil menuju B(1)); jika α = 1/4, SD = 10,00 (meledak). Latihan: hitung SD dari S_n/n^α untuk n = 10⁶ pada ketiga nilai α tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Proses stabil Lévy dengan eksponen α selain 1/2 berada di luar cakupan S1.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa konvergensi peluang melalui teorema limit pusat). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil kecocokan momen dan variansi jalan acak) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil kecocokan momen dan variansi jalan acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan rata-rata, variansi, kovariansi, dan selisih terhadap batas Brownian untuk beberapa nilai n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memverifikasi Cov(W_n(s), W_n(t)) = min(⌊ns⌋, ⌊nt⌋)/n → min(s, t).</li>
    <li>Mengecek bahwa jumlah kuadrat kenaikan terskala tepat sama dengan ⌊nt⌋/n → t.</li>
    <li>Mencatat bahwa variasi kuadratik jalan acak langsung menjelaskan [B, B]_t = t.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap langkah jalan acak bernilai ±1, maka (Y_k/√n)² = 1/n secara pasti, sehingga variasi kuadratik W_n pada [0, t] tepat ⌊nt⌋/n (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi Σ_{k=1}^{⌊nt⌋} (Y_k/√n)². 2) Sederhanakan menjadi ⌊nt⌋/n. 3) Ambil limit n → ∞ untuk memperoleh t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 1 dengan n = 500 langkah, tidak peduli jalur acak mana pun yang terjadi, jumlah kuadrat kenaikan pasti 500 × (1/500) = 1,0000 persis. Latihan: hitung Cov(W_50(0,31), W_50(0,87)) dan bandingkan dengan nilai batas 0,31.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konstruksi pasangan Skorokhod embedding.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan mengapa penskalaan ruang harus 1/√n bukan 1/n). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan menelusuri cara mendapatkan drift μ dari jalan acak bias) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menelusuri cara mendapatkan drift μ dari jalan acak bias</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa jalan acak tak simetris dengan peluang naik p = 0,5 + (μ/2)√h menghasilkan drift μ saat h → 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung rata-rata satu langkah Δx = ±√h dengan bias p = 0,5 + c√h.</li>
    <li>Jumlahkan rata-rata selama n = t/h langkah menjadi 2ct.</li>
    <li>Pastikan variansi tetap mendekati t.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Agar rata-rata tidak meledak dan variansi tetap berhingga pada batas kontinu, bias peluang langkah p - 0,5 harus berskala O(√h) (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung E[ΔX] = (2p - 1)√h = 2c·h. 2) Hitung E[S_n] = (t/h)·(2ch) = 2ct = μt. 3) Hitung Var(S_n) = 4p(1-p)t → t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil h = 0,01 (100 langkah per detik) dan target drift μ = 1. Maka c = 0,5 sehingga p = 0,5 + 0,5×0,1 = 0,55 dan q = 0,45. Cek: E[ΔX] = (0,55 - 0,45)×0,1 = 0,01; dalam 100 langkah rata-ratanya 1,00 dan variansinya 4(0,55)(0,45)(1) = 0,99 ≈ 1. Latihan: hitung p dan q untuk h = 0,0025 dan target drift μ = -2.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan pohon binomial Cox-Ross-Rubinstein dibahas singkat hanya pada konteks soal cerita jika relevan.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil kecocokan momen dan variansi jalan acak). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 10: Contoh penerapan sederhana dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Contoh penerapan sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlihatkan pemanfaatan praktis gerak Brown standar dan berparameter di luar soal teoretis, mulai dari difusi zat terlarut, derau termal sensor, hingga pemodelan simpangan acak posisi kapal atau balon.</p>

  <details>
  <summary><h3>A. Contoh difusi zat terlarut satu dimensi dalam tabung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan penyebaran konsentrasi tinta atau partikel kecil dalam pipa kapiler sebagai sebaran Gaussian B(t) berskala √(2Dt).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan koefisien difusi D (m²/s) dengan parameter skala σ = √(2D).</li>
    <li>Simpangan baku posisi pada waktu t adalah √(2Dt).</li>
    <li>Menghitung proporsi partikel yang berada dalam jarak L dari titik tetesan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada difusi satu dimensi dengan koefisien difusi D positif, posisi partikel mengikuti X(t) = √(2D) B(t) sehingga variansi tepat Var(X(t)) = 2Dt (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung simpangan baku s(t) = √(2Dt). 2) Konversi jarak L menjadi z = L / s(t). 3) Hitung P(|X(t)| ≤ L) = 2Φ(z) - 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika D = 0,5 mm²/s dan t = 100 s, maka s(100) = √(2×0,5×100) = 10 mm. Proporsi partikel dalam [-15, 15] mm adalah 2Φ(1,5) - 1 = 2(0,9332) - 1 = 0,8664 (86,6%). Latihan: hitung waktu t agar tepat 50% partikel telah keluar dari rentang [-10, 10] mm untuk D = 0,5 mm²/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyelesaian analitik persamaan difusi parsial ∂u/∂t = D ∂²u/∂x² dengan syarat batas kompleks dibahas di cabang Persamaan Diferensial.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 9: Gerak Brown sebagai batas jalan acak. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa akumulasi galat navigasi (random drift)) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa akumulasi galat navigasi (random drift)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penyimpangan posisi giroskop atau kendaraan tanpa koreksi GPS akibat derau putih terintegrasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memodelkan galat sudut atau posisi kumulatif sebagai σ B(t).</li>
    <li>Menghitung peluang galat melewati batas toleransi operasional.</li>
    <li>Perbandingan pertumbuhan galat √t dibanding galat bias konstan μt.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Derau pengukuran berata-rata nol yang terakumulasi kontinu terhadap waktu membentuk proses Wiener berskala σ B(t) dengan variansi σ² t (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi laju derau σ (satuan per √waktu). 2) Hitung SD pada horizon T: σ√T. 3) Hitung P(|σ B(T)| > batas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sensor menghasilkan simpangan acak σ = 0,4°/√jam. Setelah T = 25 jam tanpa kalibrasi, SD = 0,4 × 5 = 2,0°, sehingga peluang galat melebihi 3° adalah 2(1 - Φ(1,5)) = 0,1336 (13,4%). Latihan: hitung waktu maksimum sebelum peluang galat melewati 2° mencapai 5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyaringan optimal Kalman Filter untuk mengoreksi derau berada di luar cakupan S1 ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Contoh difusi zat terlarut satu dimensi dalam tabung). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan kapan model gerak Brown memadai atau gagal) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan kapan model gerak Brown memadai atau gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi tiga asumsi kritis (kenaikan bebas, normalitas, dan kontinuitas) sebelum menerapkan gerak Brown pada kasus nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji apakah data menunjukkan efek memori atau kembalinya ke rata-rata.</li>
    <li>Uji keberadaan lompatan besar (heavy tails) yang melanggar normalitas.</li>
    <li>Menentukan skala waktu minimum berlakunya aproksimasi Wiener.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model gerak Brown memadai hanya bila kenaikan antar pengamatan tak saling berkorelasi, berdistribusi mendekati lonceng simetris, dan tidak memuat lompatan mendadak (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek korelasi antar kenaikan berurutan. 2) Cek kurtosis/pencilan ekstrem di luar ±4 SD. 3) Putuskan terima model Wiener atau usulkan alternatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data getaran jembatan dengan redaman kuat cenderung kembali ke posisi nol (berkorelasi negatif pada kenaikan), sehingga melanggar kenaikan bebas; model lebih tepat adalah proses kembali ke rata-rata. Latihan: nilai kecocokan gerak Brown pada data perubahan harga harian dengan banyak lonjakan ±15%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan proses Ornstein-Uhlenbeck maupun jump-diffusion secara formal.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa akumulasi galat navigasi (random drift)). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil studi aplikasi dalam format ringkas) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil studi aplikasi dalam format ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan definisi peubah, satuan parameter σ atau D, horizon waktu T, dan peluang kejadian target.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan satuan σ selalu tertulis dalam bentuk [satuan]/√[waktu].</li>
    <li>Mencatat hasil peluang bersama nilai z pembentuknya.</li>
    <li>Menyebutkan asumsi batas berlakunya model.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi satuan σ dalam [unit]/√[time] adalah syarat mutlak agar variansi σ² t memiliki dimensi [unit]² yang sah (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis parameter dan satuannya. 2) Verifikasi dimensi σ√t sama dengan dimensi peubah posisi. 3) Catat peluang akhir dan catatan asumsi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk sensor bersatuan derajat dan jam, σ = 0,4 °/√jam, T = 16 jam → σ√T = 1,6° (dimensi cocok). Latihan: periksa dimensi D = 2×10⁻⁹ m²/s dalam √(2Dt) pada t = 3600 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyusun laporan pengujian laboratorium penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan kapan model gerak Brown memadai atau gagal). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan menelusuri pengaruh peningkatan waktu 4 kali dan 9 kali) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menelusuri pengaruh peningkatan waktu 4 kali dan 9 kali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih intuisi skala √t dengan menghitung perubahan lebar pita 95% pada tiga horizon waktu berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan fakta bahwa selang 95% adalah ±1,96 σ√t.</li>
    <li>Menunjukkan waktu 4× hanya memperlebar pita 2×; waktu 9× memperlebar 3×.</li>
    <li>Menghitung waktu yang diperlukan untuk memperbesar pita sebesar k kali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lebar selang kepercayaan posisi partikel Brownian berbanding lurus dengan √t, sehingga melipatgandakan lebar sebesar k menuntut waktu k² kali lebih lama (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung lebar awal W₁ = 2 × 1,96 σ√t₁. 2) Kalikan dengan √(t₂/t₁) untuk memperoleh W₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t₁ = 1 jam, pita 95% lebarnya ±1,96 cm (σ = 1). Pada t₂ = 4 jam: ±3,92 cm. Pada t₃ = 9 jam: ±5,88 cm. Untuk mencapai ±9,8 cm (5 kali awal), butuh 25 jam. Latihan: hitung t agar pita 99% dari σ = 0,5 m/√menit menjadi ±2,576 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode Bootstrap untuk estimasi selang kepercayaan.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil studi aplikasi dalam format ringkas). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (F. Memeriksa kenaikan skala difusi pada dua medium berbeda) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kenaikan skala difusi pada dua medium berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan sebaran partikel yang bergerak dalam air (D₁) dan gliserin (D₂) pada waktu t yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio simpangan baku sama dengan √(D₁/D₂).</li>
    <li>Menghitung waktu t₂ yang dibutuhkan medium lambat agar menyamai sebaran medium cepat.</li>
    <li>Menafsirkan hambatan viskositas secara kualitatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua partikel Brownian berbeda dengan koefisien difusi D₁ dan D₂ mencapai sebaran posisi identik ketika memenuhi hubungan waktu D₁ t₁ = D₂ t₂ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rasio k = D₁/D₂. 2) Simpangan baku medium 1 adalah √k kali medium 2 pada t sama. 3) Hitung t₂ = k·t₁.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika D_air = 9 × 10⁻⁶ m²/s dan D_gliserin = 1 × 10⁻⁶ m²/s, maka k = 9. Dalam 10 s, partikel dalam air menyebar 3 kali lebih jauh daripada dalam gliserin. Gliserin butuh 90 s untuk mencapai lebar sebaran yang sama. Latihan: bandingkan dua medium dengan D₁ = 4 dan D₂ = 16 pada t = 25 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Hubungan Stokes-Einstein antara D, suhu, dan viskositas tidak diturunkan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (E. Latihan menelusuri pengaruh peningkatan waktu 4 kali dan 9 kali). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 11: Tabel sifat proses Wiener dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel sifat proses Wiener</h2></summary>

<p><strong>Catatan:</strong> Bab ini membakukan tabel referensi cepat seluruh sifat inti proses Wiener standar beserta versi drift/skala agar mudah diverifikasi silang saat mengerjakan latihan dan aplikasi.</p>

  <details>
  <summary><h3>A. Kolom sifat dan domain berlaku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pengelompokan sifat proses Wiener ke dalam aksioma dasar, momen, distribusi, lintasan, dan sifat simetri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan jelas antara sifat standar (μ=0, σ=1) dan umum (μ, σ).</li>
    <li>Pencatatan syarat waktu 0 ≤ s ≤ t pada setiap baris.</li>
    <li>Pemberian kode sifat (W-01 hingga W-12).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel referensi terstruktur memastikan tidak ada syarat domain seperti t positif atau 0 ≤ s ≤ t yang terlewat saat memakai rumus (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan lima kelompok sifat. 2) Cantumkan domain parameter yang sah di setiap baris. 3) Berikan kode unik rujukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris W-04: Sifat 'Korelasi antar waktu', Domain '0 < s ≤ t', Standar '√(s/t)', Umum '√(s/t)' (tak berubah terhadap σ > 0). Latihan: tulis domain sah untuk sifat 'Kenaikan bebas' dan 'Inversi waktu t B(1/t)'.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat martingal tingkat S2 dan integral stokastik tidak dimasukkan ke tabel S1.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 10: Contoh penerapan sederhana. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Kolom pernyataan matematis dan intuisi verbal) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Kolom pernyataan matematis dan intuisi verbal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan setiap sifat dalam dua representasi paralel: rumus simbolik eksak dan penjelasan bahasa Indonesia singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan tepat antara Cov(B(s), B(t)) = min(s, t) dan kalimat 'kovariansi sebesar waktu lebih awal'.</li>
    <li>Pasangan tepat antara [B, B]_t = t dan 'akumulasi kuadrat kenaikan pasti'.</li>
    <li>Menjaga ketelitian kata 'hampir pasti' pada sifat lintasan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan istilah hampir pasti (almost surely) berarti himpunan pengecualian memiliki peluang nol (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis rumus singkat tanpa simbol tak terdefinisi. 2) Terjemahkan ke satu kalimat operasional. 3) Cantumkan kualifikasi 'hampir pasti' bila berlaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris W-08: Rumus 't ↦ B(t) tidak terdiferensialkan di t₀ (h.p.)'; Intuisi 'kemiringan tali busur meledak sebagai 1/√h saat selang waktu menyusut'. Latihan: tulis padanan rumus dan intuisi verbal untuk sifat refleksi dan penskalaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menuliskan pembuktian formal di dalam kolom tabel ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Kolom sifat dan domain berlaku). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Contoh pengisian delapan baris sifat utama) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian delapan baris sifat utama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengisi tabel lengkap delapan sifat inti gerak Brown standar untuk dipakai sebagai lembar contekan audit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencakup nilai awal, rata-rata, variansi, kovariansi, MGF, variasi kuadratik, skala, dan kontinuitas.</li>
    <li>Memasukkan pula versi drift μ dan skala σ bila berbeda.</li>
    <li>Memverifikasi bahwa setiap baris bebas dari salah tanda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Delapan sifat inti ini mencukupi untuk menyelesaikan seluruh soal hitungan pengantar pada Bab 13 hingga Bab 16 (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi baris demi baris mulai dari aksioma hingga lintasan. 2) Periksa kesamaan nilai saat μ = 0 dan σ = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan 8 baris: (1) B(0)=0; (2) E[B(t)]=0 (umum: x₀+μt); (3) Var(B(t))=t (umum: σ²t); (4) Cov(B(s),B(t))=min(s,t) (umum: σ²min(s,t)); (5) B(t)-B(s)~N(0,t-s); (6) E[e^(θB(t))]=e^(θ²t/2); (7) [B,B]_t=t (umum: σ²t); (8) kontinu namun tak terdiferensialkan (h.p.). Latihan: tambahkan baris ke-9 untuk E[|B(t)|].</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum logaritma teriterasi (LIL) tidak dimasukkan pada tabel pengantar S1.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Kolom pernyataan matematis dan intuisi verbal). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Memeriksa konsistensi antar baris tabel sifat) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa konsistensi antar baris tabel sifat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan uji silang antar baris sifat agar tidak terjadi kontradiksi saat memodifikasi parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek bahwa rumus Cov pada s = t tepat menyamai rumus Var(B(t)).</li>
    <li>Cek bahwa rumus penskalaan menjaga nilai E[B_c(t)] = 0 dan Var(B_c(t)) = t.</li>
    <li>Cek bahwa MGF menghasilkan E[B(t)] = 0 dan E[B(t)²] = t melalui turunan pertama dan kedua.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji silang antar baris menjamin rumus baru seperti B(t) + B(s) selalu konsisten dengan sifat kovariansi dasar (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Set s = t pada Cov(B(s), B(t)). 2) Turunkan MGF terhadap θ di θ = 0. 3) Cek kasus khusus σ = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Turunan pertama e^(θ²t/2) adalah θt·e^(θ²t/2) → 0 di θ = 0 (cocok E[B(t)] = 0). Turunan kedua adalah (t + θ²t²)e^(θ²t/2) → t di θ = 0 (cocok Var(B(t)) = t). Latihan: uji silang rumus jembatan Brownian saat s = 0 dan s = t.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembuktian ulang teorema eksistensi.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Contoh pengisian delapan baris sifat utama). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Memeriksa kenaikan melalui sifat stasioner tabel) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kenaikan melalui sifat stasioner tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan langsung tabel sifat untuk menentukan sebaran kenaikan dan menguji apakah dua ekspresi identik secara distribusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan B(t + h) - B(t) terhadap B(h) secara langsung.</li>
    <li>Membandingkan √c B(t/c) terhadap B(t).</li>
    <li>Menolak klaim salah seperti B(2t) =^d 2 B(t).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan antara √2 B(t) dan 2 B(t) tampak seketika pada baris variansi tabel: Var(B(2t)) = 2t = Var(√2 B(t)), bukan 4t (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek rata-rata dan variansi kedua ruas. 2) Cek pula kovariansi dua waktu bila membandingkan proses. 3) Simpulkan sama atau berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji apakah X(t) = B(t) - t·B(1) sama secara distribusi dengan B(t) pada [0, 1]: E[X(t)] = 0, tetapi Var(X(t)) = t + t² - 2t² = t(1-t) ≠ t (berbeda; ini jembatan Brownian). Latihan: uji apakah Y(t) = (B(4t) - B(0))/2 memiliki distribusi sama dengan B(t).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi tak hingga dimensi secara teoretis.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Memeriksa konsistensi antar baris tabel sifat). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 12: Kesalahan umum gerak Brown dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum gerak Brown</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah lima kekeliruan paling sering saat mempelajari proses Wiener tingkat S1 — mulai dari salah menganggap lintasan mulus hingga salah memasang variansi — disertai contoh penyangkal dan koreksinya.</p>

  <details>
  <summary><h3>A. Menganggap lintasan terdiferensialkan seperti fungsi biasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa menerapkan aturan kalkulus biasa seperti turunan B'(t) atau d(B(t)²)/dt = 2B(t)B'(t) keliru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh kegagalan rasio beda (B(t+h)-B(t))/h.</li>
    <li>Mengapa aturan rantai biasa kehilangan suku koreksi variasi kuadratik dt.</li>
    <li>Alternatif benar pada jenjang S1: bekerja dengan selisih diskret ΔB.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Turunan biasa B'(t) tidak ada di titik mana pun hampir pasti sehingga ekspresi 'kecepatan gerak Brown' tidak bermakna matematis (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti penulisan B'(t) dengan rasio beda ΔB/Δt. 2) Tunjukkan variansi 1/Δt meledak. 3) Gunakan variasi kuadratik (ΔB)² ≈ Δt saat menguraikan Δ(B²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada uraian aljabar B(t+h)² - B(t)² = 2B(t)ΔB + (ΔB)², suku kedua memiliki ekspektasi E[(ΔB)²] = h (orde sama dengan Δt!), bukan nol seperti pada kalkulus biasa (O(h²)). Latihan: hitung E[B(t+h)² - B(t)²] menggunakan uraian tersebut dan pastikan sama dengan h.</p>

  <h4>Batas Cakupan</h4>
  <p>Formalisme penuh rumus Itô dipelajari di mata kuliah kalkulus stokastik S2.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 11: Tabel sifat proses Wiener. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Salah memasang variansi dan simpangan baku) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Salah memasang variansi dan simpangan baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoreksi kesalahan klasik tertukar antara σ² = t dan σ = t saat melakukan standarisasi normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan z = x/t padahal seharusnya z = x/√t.</li>
    <li>Kesalahan menulis Var(B(t)) = √t.</li>
    <li>Kesalahan menulis SD(σ B(t)) = σ²√t.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada gerak Brown standar, variansi bernilai linear t sedangkan simpangan baku bernilai akar kuadrat √t (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selalu tulis dulu B(t) ~ N(μt, σ²t). 2) Ambil akar kuadrat dari parameter kedua untuk memperoleh SD = σ√t. 3) Baru hitung z = (x - rata-rata)/SD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menghitung P(B(9) > 6): salah jika memakai z = 6/9 = 0,67 (memberi 0,2514). Benar: SD = √9 = 3, sehingga z = 6/3 = 2,0 (memberi 0,0228 — beda lebih dari 10 kali lipat!). Latihan: temukan galat pada perhitungan P(2B(4) > 8) yang menulis z = 8/8 = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup variansi peubah acak non-Gaussian.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Menganggap lintasan terdiferensialkan seperti fungsi biasa). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Lupa skala waktu dan mengira B(2t) = 2 B(t)) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Lupa skala waktu dan mengira B(2t) = 2 B(t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa konstanta pengali c tidak dapat keluar dari argumen waktu tanpa berubah menjadi √c.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas benar B(ct) =^d √c B(t).</li>
    <li>Membandingkan variansi B(2t) = 2t vs 2B(t) = 4t.</li>
    <li>Dampak kesalahan skala terhadap perhitungan harga atau risiko.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penskalaan waktu sebesar faktor c hanya memperbesar simpangan baku sebesar √c, bukan c (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Var kedua ruas. 2) Cocokkan Var(B(ct)) = ct terhadap Var(k B(t)) = k²t. 3) Selesaikan k = √c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah klaim menyatakan risiko 4 tahun dua kali risiko 1 tahun: benar (√4 = 2). Jika dinyatakan empat kali risiko 1 tahun: salah besar karena keliru menggunakan skala linear. Latihan: perbaiki klaim 'SD(B(16)) = 16 · SD(B(1))'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses self-similar umum dengan indeks Hurst lain.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Salah memasang variansi dan simpangan baku). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Cara memperbaiki jawaban keliru secara sistematis) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki jawaban keliru secara sistematis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perbaikan langkah demi langkah pada pengerjaan contoh yang memuat dua hingga tiga kekeliruan sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menemukan baris pertama yang menyimpang dari tabel sifat.</li>
    <li>Mengganti asumsi bebas pada selang tumpang tindih dengan rumus kovariansi min(s, t).</li>
    <li>Memverifikasi ulang tanda dan satuan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit kesalahan paling efektif dimulai dengan mengecek asumsi kebebasan selang, kemudian mengecek akar kuadrat pada simpangan baku (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tandai baris kesalahan pertama. 2) Tulis rujukan sifat yang dilanggar. 3) Hitung ulang seluruh baris di bawahnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengerjaan keliru: 'Cov(B(3), B(5)) = 0 karena waktu berbeda.' Perbaikan: waktu berbeda tidak membuat B(3) dan B(5) bebas; keduanya berbagi segmen [0, 3], sehingga Cov(B(3), B(5)) = min(3, 5) = 3. Latihan: perbaiki klaim 'P(B(5) - B(2) > 3) = P(Z > 3/5)'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup debugging kode perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Lupa skala waktu dan mengira B(2t) = 2 B(t)). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Mencatat hasil koreksi dalam daftar periksa ujian) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil koreksi dalam daftar periksa ujian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun lima poin cek cepat sebelum menyerahkan solusi soal gerak Brown.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: apakah B(t) ~ N(x₀ + μt, σ²t)?</li>
    <li>Cek 2: apakah membagi dengan σ√(t-s) bukan σ(t-s)?</li>
    <li>Cek 3: apakah selang yang dikalikan benar-benar saling lepas?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima pemeriksaan cepat memangkas sebagian besar kesalahan hitung dasar pada proses Wiener pengantar (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek parameter normal. 2) Cek akar kuadrat di penyebut z. 3) Cek irisan selang. 4) Cek skala √c. 5) Cek 0 ≤ peluang ≤ 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat menerapkan daftar periksa pada soal P(B(10) - B(6) > 4): μ=0, σ=1, h=4, SD=√4=2, z=4/2=2 → P=0,0228. Semua 5 poin lulus. Latihan: terapkan 5 poin cek pada P(X(4) > 10) untuk X(t) = 2 + t + 2B(t).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti matematis formal.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Cara memperbaiki jawaban keliru secara sistematis). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 13: Latihan sebaran posisi dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan sebaran posisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi kumpulan latihan terarah mengenai sebaran posisi satu waktu, dua waktu, dan gabungan dengan parameter drift/skala lengkap beserta kunci pembahasannya.</p>

  <details>
  <summary><h3>A. Soal satu waktu pada gerak Brown standar dan berparameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal peluang selang, ekor atas/bawah, dan kuantil untuk B(t) dan X(t) = x₀ + μt + σ B(t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung peluang simetris |B(t)| ≤ a.</li>
    <li>Menghitung kuantil ke-95% dan ke-99%.</li>
    <li>Menangani parameter x₀, μ negatif, dan σ pecahan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh soal satu waktu berujung pada evaluasi fungsi distribusi kumulatif normal baku Φ(z) (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan rata-rata dan SD. 2) Hitung skor z. 3) Baca Φ(z) dan tuliskan hasil 4 desimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X(t) = 5 - 0,5t + 3B(t) pada t = 4, X(4) ~ N(3, 36) (SD = 6). Peluang P(X(4) > 9) = P(Z > 1) = 0,1587. Latihan: hitung (1) P(|B(16)| ≤ 8); (2) P(X(9) ≤ 0) untuk X(t) = 6 + 0,5t + 2B(t); (3) kuantil 95% bagi B(25).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integrasi fungsi densitas non-normal.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 12: Kesalahan umum gerak Brown. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Soal dua waktu dengan kovariansi dan syarat) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Soal dua waktu dengan kovariansi dan syarat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal peluang bersyarat B(t) | B(s) = x serta distribusi B(s) | B(t) = b (jembatan Brownian).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan pengondisian ke depan (Markov) vs ke belakang (jembatan).</li>
    <li>Menghitung ekspektasi dan variansi kombinasi linear aB(s) + bB(t).</li>
    <li>Menghitung peluang kedua waktu bertanda sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan dua waktu memanfaatkan struktur normal bivariat dengan kovariansi σ² min(s, t) (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi apakah waktu yang diketahui lebih awal atau lebih akhir. 2) Gunakan sifat kenaikan bebas atau rumus jembatan. 3) Hitung peluang normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diketahui B(9) = 6. Distribusi B(3) | B(9)=6 adalah N((3/9)×6, 3×6/9) = N(2, 2). Maka P(B(3) > 4 | B(9)=6) = P(Z > 2/√2) = P(Z > 1,414) ≈ 0,0786. Latihan: hitung (1) P(B(8) > 10 | B(4) = 6); (2) E[B(2) | B(10) = 15] dan Var(B(2) | B(10) = 15).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengondisian pada tiga atau lebih waktu tidak diulas di subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Soal satu waktu pada gerak Brown standar dan berparameter). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Soal campuran melibatkan nilai mutlak dan eksponensial) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran melibatkan nilai mutlak dan eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan identitas MGF, nilai mutlak |B(t)|, dan transformasi penskalaan dalam satu paket latihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung E[e^(a B(t))] dan Var(e^(a B(t))).</li>
    <li>Menghitung E[|B(t)|] dan P(|B(t)| > c).</li>
    <li>Menguji waktu t agar suatu ekspektasi mencapai target.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi MGF E[e^(θ B(t))] = e^(θ²t/2) dan fakta Var(Y) = E[Y²] - (E[Y])² menyelesaikan soal eksponensial secara eksak (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi E[Y] = e^(a²t/2) dan E[Y²] = E[e^(2aB(t))] = e^(2a²t). 2) Kurangkan untuk memperoleh variansi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Y = e^(0,5 B(4)): E[Y] = e^(0,5) ≈ 1,6487, E[Y²] = e^(2) ≈ 7,3891, sehingga Var(Y) = 7,3891 - 2,7183 = 4,6708. Latihan: hitung E[Y] dan Var(Y) untuk Y = e^(B(2)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integrasi stokastik fungsi eksponensial.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Soal dua waktu dengan kovariansi dan syarat). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Pembahasan terperinci setiap soal latihan posisi) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan terperinci setiap soal latihan posisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan langkah lengkap dan kunci akhir bagi seluruh soal subbab A–C untuk audit mandiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis nilai antara √t, SD, skor z, dan Φ(z).</li>
    <li>Menunjukkan cara verifikasi cepat bahwa angka akhir masuk akal.</li>
    <li>Menjelaskan sumber kesalahan umum pada tiap butir soal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kunci pembahasan terperinci membantu pembaca memeriksa ketepatan aljabar sekaligus ketepatan pembacaan tabel normal (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cocokkan parameter normal. 2) Cocokkan transformasi z. 3) Verifikasi hasil akhir hingga 4 desimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci soal A(1): P(|B(16)| ≤ 8) = P(|Z| ≤ 8/4) = P(|Z| ≤ 2) = 0,9545. Kunci soal B(1): B(8)|B(4)=6 ~ N(6, 4), P(B(8) > 10) = P(Z > 2) = 0,0228. Latihan: selesaikan dan cocokkan pula kunci soal A(2) dan B(2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyelesaian berbantuan kode Python.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Soal campuran melibatkan nilai mutlak dan eksponensial). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan menelusuri skor baku untuk peluang ekor kecil) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menelusuri skor baku untuk peluang ekor kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kepekaan membaca perbedaan antara z = 1,645 (5%), z = 1,96 (2,5%), dan z = 2,576 (0,5%) pada berbagai nilai t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung ambang batas x = z_α √t.</li>
    <li>Melihat betapa lambatnya ambang naik seiring t membesar.</li>
    <li>Membandingkan ekor satu sisi vs dua sisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang batas ekstrem ekor atas berbanding lurus dengan nilai kritis z_α dan akar waktu √t (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih α (satu sisi atau dua sisi). 2) Ambil z_α yang sesuai. 3) Kalikan dengan √t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk peluang ekor atas 1% (z = 2,326): pada t = 1 ambangnya 2,326; pada t = 4 ambangnya 4,653; pada t = 100 ambangnya 23,26. Latihan: hitung ambang ekor dua sisi 1% (z = 2,576) untuk t = 9 dan t = 36.</p>

  <h4>Batas Cakupan</h4>
  <p>Distribusi nilai ekstrem (Gumbel) tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Pembahasan terperinci setiap soal latihan posisi). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (F. Memeriksa kenaikan dari selisih dua hasil posisi) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kenaikan dari selisih dua hasil posisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan nilai ekspektasi dan variansi posisi pada dua titik waktu untuk mengecek ulang sifat kenaikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan E[B(t)] - E[B(s)] = 0 dan E[X(t)] - E[X(s)] = μ(t-s).</li>
    <li>Mengecek bahwa Var(B(t) - B(s)) = Var(B(t)) + Var(B(s)) - 2Cov(B(s), B(t)).</li>
    <li>Mencocokkan kedua hasil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus umum Var(A - B) = Var(A) + Var(B) - 2Cov(A, B) harus selalu mengembalikan nilai t - s saat A = B(t) dan B = B(s) (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusi Var(B(t))=t, Var(B(s))=s, Cov=s (untuk s ≤ t). 2) Sederhanakan t + s - 2s = t - s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada s = 5, t = 12: t + s - 2s = 12 + 5 - 10 = 7 = t - s. Untuk σ = 3: 9(12) + 9(5) - 2(9)(5) = 108 + 45 - 90 = 63 = 9×7. Latihan: verifikasi identitas yang sama untuk s = 4, t = 10, σ = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke tiga waktu berurutan.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (E. Latihan menelusuri skor baku untuk peluang ekor kecil). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 14: Latihan kenaikan dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan kenaikan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan latihan pada perhitungan probabilitas dan korelasi kenaikan pada selang pendek, selang panjang, dan selang tumpang tindih.</p>

  <details>
  <summary><h3>A. Soal selang pendek dan laju perubahan sesaat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang dan simpangan baku kenaikan pada selang kecil h = 0,01 hingga h = 0,25.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Melihat bahwa pada h = 0,01, √h = 0,1 sepuluh kali lebih besar daripada h.</li>
    <li>Menghitung P(|B(t+0,01) - B(t)| > 0,05).</li>
    <li>Membandingkan perubahan drift μh vs fluktuasi σ√h.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada selang pendek h menuju nol, simpangan baku √h selalu mengalahkan panjang selang h sehingga perubahan acak tampak sangat tajam (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung √h dengan cermat (ingat √0,01 = 0,1 bukan 0,01). 2) Hitung z = batas / √h. 3) Evaluasi peluang normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk h = 0,01 (√h = 0,1): P(|ΔB| > 0,05) = P(|Z| > 0,5) = 2(1 - 0,6915) = 0,6170 (sangat besar!). Untuk fungsi linier f(t) = t, perubahan hanya 0,01. Latihan: hitung P(|ΔB| > 0,1) pada h = 0,0025 dan h = 0,04.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diskretisasi Euler-Maruyama SDE (dibahas singkat pada simulasi Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 13: Latihan sebaran posisi. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Soal selang panjang dan dominasi tren) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Soal selang panjang dan dominasi tren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kenaikan pada horizon panjang h = 16 hingga h = 100 dengan maupun tanpa geseran μ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung peluang X(t+h) - X(t) > 0 pada horizon besar.</li>
    <li>Mengukur rasio standar deviasi terhadap rata-rata geseran (CV = σ/(|μ|√h)).</li>
    <li>Menjelaskan fenomena stabilitas tanda arah pada horizon panjang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gerak Brown bergeseran positif μ > 0, koefisien variasi kenaikan CV = σ/(μ√h) turun menuju nol saat h → ∞ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rata-rata μh dan SD = σ√h. 2) Hitung P(ΔX > 0) = Φ(μ√h/σ). 3) Hitung CV = σ/(μ√h).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk μ = 0,2 dan σ = 1: pada h = 25, μh = 5, SD = 5, CV = 1,0, P(ΔX > 0) = Φ(1) = 0,8413. Pada h = 100, μh = 20, SD = 10, CV = 0,5, P(ΔX > 0) = Φ(2) = 0,9772. Latihan: hitung h agar P(ΔX > 0) = 0,99 untuk μ = 0,25 dan σ = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji tren Mann-Kendall.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Soal selang pendek dan laju perubahan sesaat). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Soal campuran kenaikan bebas dan beririsan) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran kenaikan bebas dan beririsan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan kombinasi soal peluang gabungan bebas sekaligus kovariansi kenaikan yang tumpang tindih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji apakah dua selang beririsan sebelum mengalikan peluang.</li>
    <li>Menghitung Cov(Δ₁, Δ₂) = σ² |[t₁,t₂] ∩ [t₃,t₄]|.</li>
    <li>Menghitung korelasi ρ dan variansi selisih Δ₂ - Δ₁.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila dua selang beririsan sepanjang L > 0, maka Var(Δ₁ - Δ₂) = σ²(h₁ + h₂ - 2L) lebih kecil dari penjumlahan variansi bebas (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari panjang irisan L. 2) Hitung Cov = σ² L. 3) Gunakan Var(Δ₁ ± Δ₂) = Var(Δ₁) + Var(Δ₂) ± 2Cov.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Δ₁ = B(5) - B(1) (h₁ = 4) dan Δ₂ = B(7) - B(3) (h₂ = 4), irisannya [3, 5] berpanjang L = 2. Jadi Cov = 2, ρ = 2/4 = 0,5, Var(Δ₁ + Δ₂) = 4 + 4 + 4 = 12, dan Var(Δ₁ - Δ₂) = 4 + 4 - 4 = 4. Latihan: hitung Var(Δ₁ - Δ₂) untuk [0, 6] dan [2, 10] dengan σ = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi autokorelasi lag pada data riil.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Soal selang panjang dan dominasi tren). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Pembahasan lengkap seluruh soal kenaikan) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan lengkap seluruh soal kenaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menampilkan verifikasi langkah demi langkah untuk subbab A–C termasuk pengecekan lewat dekomposisi selang lepas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis ulang selang beririsan menjadi potongan saling lepas untuk memverifikasi hasil rumus.</li>
    <li>Memastikan tidak ada kekeliruan akar pada selang desimal.</li>
    <li>Mencantumkan ringkasan skor akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian ulang memakai dekomposisi potongan saling lepas memastikan rumus irisan bebas dari salah batas (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pecah Δ₁ dan Δ₂ atas subselang lepas. 2) Kurangkan secara aljabar. 3) Jumlahkan variansi potongan yang tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh subbab C: Δ₁ - Δ₂ = (B(3)-B(1)) - (B(7)-B(5)), karena potongan tengah B(5)-B(3) saling meniadakan. Variansi langsung = 2 + 2 = 4 (cocok persis dengan rumus irisan). Latihan: lakukan verifikasi serupa untuk latihan [0, 6] dan [2, 10].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas visualisasi diagram garis selang otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Soal campuran kenaikan bebas dan beririsan). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Memeriksa kenaikan melalui batas peluang maksimum) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kenaikan melalui batas peluang maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kewajaran hasil peluang kenaikan terhadap batas simetri dan batas Chebyshev.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengecek P(|ΔB| ≥ k√h) ≤ 1/k².</li>
    <li>Memastikan peluang kenaikan negatif sama dengan peluang kenaikan positif untuk drift nol.</li>
    <li>Mendeteksi salah tanda z pada soal drift negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan Chebyshev memberi batas atas cepat yang selalu lebih besar daripada peluang normal eksak (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung nilai k = batas / SD. 2) Bandingkan hasil normal eksak 2(1 - Φ(k)) terhadap batas Chebyshev 1/k².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada k = 2, peluang normal eksak 0,0455 jauh di bawah batas Chebyshev 1/4 = 0,25. Jika seorang siswa memperoleh 0,30, pasti ada kesalahan hitung. Latihan: cek k = 3 antara nilai normal eksak dan batas Chebyshev.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Chernoff tajam dibahas sekilas di mata kuliah probabilitas lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Pembahasan lengkap seluruh soal kenaikan). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 15: Soal cerita harga saham sederhana dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita harga saham sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah pemodelan harga aset sederhana ke dalam gerak Brown geometrik (GBM) tingkat pengantar tanpa menurunkan persamaan diferensial parsial Black-Scholes.</p>

  <details>
  <summary><h3>A. Membaca data harga awal, return, dan volatilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak parameter S(0), rata-rata log-return μ_g, volatilitas tahunan σ, dan horizon waktu T dalam satuan tahun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengonversi horizon bulan atau hari bursa ke pecahan tahun T.</li>
    <li>Membedakan drift ekspektasi μ terhadap drift logaritmik μ_g = μ - σ²/2.</li>
    <li>Mengecek satuan tahunan dari σ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada gerak Brown geometrik S(t) = S(0) exp((μ - σ²/2)t + σ B(t)), parameter σ adalah volatilitas tahunan dan μ adalah laju return ekspektasian tahunan (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah horizon waktu menjadi T tahun. 2) Hitung drift logaritmik μ_g = μ - σ²/2. 3) Tulis sebaran ln(S(T)/S(0)) ~ N(μ_g T, σ² T).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saham berharga S(0) = 1.000 dengan μ = 0,10/tahun dan σ = 0,20/tahun selama 6 bulan (T = 0,5). Maka μ_g = 0,10 - 0,04/2 = 0,08, rata-rata log-return = 0,08×0,5 = 0,04, dan SD = 0,20×√0,5 ≈ 0,1414. Latihan: hitung rata-rata dan SD log-return untuk S(0) = 500, μ = 0,12, σ = 0,30 selama 3 bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Kalibrasi volatilitas tersirat dari pasar opsi berada di luar cakupan S1.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 14: Latihan kenaikan. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Menyusun model return logaritmik dan sebaran S(T)) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun model return logaritmik dan sebaran S(T)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan bentuk distribusi lognormal bagi S(T) serta membedakan rata-rata, median, dan modus harga di masa depan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Median S(T) = S(0) exp(μ_g T).</li>
    <li>Rata-rata E[S(T)] = S(0) exp(μ T).</li>
    <li>Mengapa selang prediksi tidak simetris di sekitar S(0).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena ln(S(T)/S(0)) berdistribusi normal, maka S(T) berdistribusi lognormal yang miring ke kanan dengan rata-rata lebih besar dari median (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung median = S(0)e^(μ_g T). 2) Hitung rata-rata = S(0)e^(μT). 3) Hitung batas 95% sebagai S(0)e^(μ_g T ± 1,96 σ√T).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data subbab A (S(0)=1.000, μ=0,10, μ_g=0,08, σ=0,20, T=0,5): median = 1.000 e^(0,04) ≈ 1.040,8; rata-rata = 1.000 e^(0,05) ≈ 1.051,3; batas 95% adalah [1.000 e^(0,04 - 0,277), 1.000 e^(0,04 + 0,277)] ≈ [789,0, 1.373,0]. Latihan: hitung median, rata-rata, dan pita 95% pada T = 1 tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model volatilitas stokastik Heston atau GARCH.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Membaca data harga awal, return, dan volatilitas). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menghitung peluang harga melampaui target atau rugi) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung peluang harga melampaui target atau rugi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah pertidaksamaan harga S(T) > K menjadi pertidaksamaan log-return normal untuk memperoleh peluangnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi ln(S(T)/S(0)) > ln(K/S(0)).</li>
    <li>Menghitung peluang keuntungan di atas ambang K.</li>
    <li>Menghitung peluang rugi di bawah tingkat batas bawah L.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang S(T) melebihi ambang K positif adalah P(Z > (ln(K/S(0)) - μ_g T)/(σ√T)) (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rasio logaritmik ln(K/S(0)). 2) Kurangkan dengan μ_g T dan bagi dengan σ√T. 3) Evaluasi 1 - Φ(z).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada saham subbab A, peluang harga naik melewati K = 1.200 dalam 0,5 tahun: ln(1,2) ≈ 0,1823, z = (0,1823 - 0,04)/0,1414 ≈ 1,006, sehingga P(S(0,5) > 1.200) = 1 - Φ(1,006) ≈ 0,1572 (15,7%). Latihan: hitung peluang harga turun di bawah 900 dalam 0,5 tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung harga opsi call/put dengan formula Black-Scholes lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Menyusun model return logaritmik dan sebaran S(T)). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Menyimpulkan keterbatasan model harga Brownian) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan keterbatasan model harga Brownian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kritis mengapa gerak Brown geometrik hanya merupakan aproksimasi awal bagi harga saham nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengabaikan lompatan harga saat pengumuman berita besar.</li>
    <li>Mengasumsikan volatilitas konstan sepanjang waktu.</li>
    <li>Tidak menangkap klaster volatilitas dan ekor gemuk.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model GBM memberikan kerangka kuantitatif pertama yang bersih namun harus diperiksa kewajarannya terhadap risiko ekor ekstrem (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi tiga asumsi GBM yang diuji. 2) Catat risiko bila volatilitas sesungguhnya lebih tinggi dari asumsi. 3) Berikan peringatan kehati-hatian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika volatilitas nyata melonjak dari 20% menjadi 40% saat krisis, skor z ke bawah 900 dalam 0,5 tahun membesar separuh dan peluang rugi meningkat tajam. Latihan: hitung kembali peluang S(0,5) < 900 bila σ = 0,40 (μ tetap 0,10).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis manajemen risiko VaR dan Expected Shortfall lanjut berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menghitung peluang harga melampaui target atau rugi). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Mencatat hasil proyeksi harga saham) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil proyeksi harga saham</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum seluruh asumsi input, nilai rata-rata, median, pita 95%, dan peluang target dalam satu lembar catatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatukan angka dalam format mata uang konsisten.</li>
    <li>Memisahkan secara tegas hasil ekspektasi vs hasil median.</li>
    <li>Menambahkan catatan keterbatasan model.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencatatan lengkap mencegah salah tafsir antara nilai harapan E[S(T)] dan hasil tipikal median (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis input S(0), μ, σ, T. 2) Catat μ_g, rata-rata, median, pita 95%. 3) Cantumkan peluang target utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan saham subbab A (T = 0,5 tahun): E[S] = 1.051,3; Median = 1.040,8; Pita 95% = [789,0; 1.373,0]; P(S > 1.200) = 15,7%. Latihan: susun catatan ringkas serupa untuk saham S(0) = 2.000, μ = 0,08, σ = 0,25, T = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan merupakan rekomendasi investasi keuangan nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Menyimpulkan keterbatasan model harga Brownian). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 16: Menaksir peluang melewati batas dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir peluang melewati batas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas prinsip refleksi (reflection principle) untuk menentukan distribusi maksimum M(t) = max_{0≤s≤t} B(s), peluang menyentuh level a > 0 sebelum waktu t, dan distribusi waktu henti pertama T_a.</p>

  <details>
  <summary><h3>A. Contoh pembanding P(M(t) ≥ a) = 2 P(B(t) ≥ a)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prinsip refleksi untuk menghitung peluang gerak Brown standar pernah menyentuh ambang a > 0 dalam selang [0, t].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Intuisi cerminan lintasan setelah waktu sentuh pertama T_a.</li>
    <li>Rumus tepat P(M(t) ≥ a) = 2 P(B(t) ≥ a) = 2(1 - Φ(a/√t)).</li>
    <li>Perbandingan dengan peluang posisi akhir P(B(t) ≥ a) (selalu tepat dua kali lipatnya!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut prinsip refleksi, untuk setiap a positif dan t positif berlaku P(max_{0≤s≤t} B(s) ≥ a) = 2 P(B(t) ≥ a) = 2(1 - Φ(a/√t)) (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan a positif dan titik awal B(0) = 0. 2) Hitung z = a/√t. 3) Hitung 2(1 - Φ(z)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 2 dan t = 4 (√t = 2): z = 1,0. Peluang berakhir di atas 2 adalah P(B(4) ≥ 2) = 0,1587, sedangkan peluang pernah menyentuh 2 sepanjang [0, 4] tepat dua kali lipatnya: P(M(4) ≥ 2) = 0,3173. Latihan: hitung P(M(9) ≥ 4,5) dan bandingkan dengan P(B(9) ≥ 4,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal prinsip refleksi melalui sifat Markov kuat penuh berada di jenjang S2.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 15: Soal cerita harga saham sederhana. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa kewajaran peluang waktu henti pertama T_a) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran peluang waktu henti pertama T_a</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan kejadian {T_a ≤ t} dengan {M(t) ≥ a} untuk memahami sifat unik T_a: pasti terjadi tetapi rata-ratanya tak hingga!</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas {T_a ≤ t} = {M(t) ≥ a} sehingga F_{T_a}(t) = 2(1 - Φ(a/√t)).</li>
    <li>Bukti bahwa lim P(T_a ≤ t) = 1 saat t → ∞ (pasti menyentuh level a).</li>
    <li>Bukti kualitatif bahwa E[T_a] = ∞ karena ekor densitas turun sebagai t^(-3/2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu henti pertama T_a = inf{t ≥ 0 : B(t) = a} (a > 0) berdistribusi pasti berhingga (P(T_a berhingga) = 1) namun memiliki nilai harapan E[T_a] = ∞ (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi P(T_a ≤ t) = 2(1 - Φ(a/√t)). 2) Hitung median waktu sentuh saat 1 - Φ(a/√t) = 0,25 ⇒ z = 0,6745 ⇒ t_med ≈ (a/0,6745)².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 1: median waktu menyentuh 1 adalah t_med ≈ (1/0,6745)² ≈ 2,198. Pada t = 100, P(T_1 ≤ 100) = 2(1 - Φ(0,1)) ≈ 0,9203 (masih ada 8% peluang belum sampai 1!). Latihan: hitung median waktu menyentuh a = 2 dan peluang P(T_2 ≤ 16).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan fungsi densitas inverse Gaussian untuk kasus dengan drift μ > 0.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Contoh pembanding P(M(t) ≥ a) = 2 P(B(t) ≥ a)). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan peluang keluar dari dua batas [-a, b]) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan peluang keluar dari dua batas [-a, b]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan sifat adil (ekspektasi tetap) gerak Brown untuk menghitung peluang menyentuh batas atas b sebelum batas bawah -a.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus tepat P(T_b < T_{-a}) = a / (a + b) untuk a, b positif.</li>
    <li>Rumus ekspektasi waktu keluar E[T_{-a, b}] = a · b.</li>
    <li>Perbandingan dengan kasus batas tunggal (rata-rata tak hingga vs berhingga!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua batas -a dan b dengan a, b positif, peluang menyentuh b lebih dulu adalah a/(a+b) dan ekspektasi waktu keluar pertama adalah E[T] = ab (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan B(0) = 0 berada di dalam (-a, b). 2) Hitung P(atas dulu) = a/(a+b). 3) Hitung E[T] = ab.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil batas bawah -2 (a = 2) dan batas atas +6 (b = 6). Peluang menyentuh +6 dulu adalah 2/(2+6) = 0,25; peluang menyentuh -2 dulu adalah 0,75. Rata-rata waktu sampai salah satu batas tersentuh adalah E[T] = 2 × 6 = 12 satuan waktu. Latihan: hitung peluang dan rata-rata waktu keluar untuk selang [-3, 5].</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti menggunakan teorema henti opsional martingale kontinu diulas di jenjang S2.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa kewajaran peluang waktu henti pertama T_a). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil perbandingan batas tunggal dan dua batas) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil perbandingan batas tunggal dan dua batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan ringkasan kontras antara waktu henti satu batas (E[T] = ∞) dan dua batas (E[T] = ab).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatukan rumus peluang dan nilai harapan pada satu tabel.</li>
    <li>Mencatat nilai median t_med untuk batas tunggal.</li>
    <li>Memberi contoh numerik berdampingan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kehadiran batas penahan di kedua sisi mengubah waktu keluar dari rata-rata tak hingga menjadi berhingga tepat sebesar ab (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan P(T < ∞) = 1 di kedua kasus. 2) Catat E[T_a] = ∞ vs E[T_{-a,b}] = ab. 3) Tambahkan nilai median bila perlu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 2, b = 2: E[T_{-2, 2}] = 4 satuan waktu dan peluang atas/bawah sama (0,5). Bila batas bawah dihapus (a → ∞), rata-rata waktu ke +2 melonjak menjadi ∞ meski mediannya tetap ≈ 8,79. Latihan: buat perbandingan serupa untuk batas [-1, 4].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas bergerak yang bergantung waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan peluang keluar dari dua batas [-a, b]). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan menelusuri peluang melewati batas dengan simetri) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menelusuri peluang melewati batas dengan simetri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang menyentuh batas negatif -c dengan memanfaatkan simetri -B(t) =^d B(t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah P(min_{0≤s≤t} B(s) ≤ -c) menjadi P(max_{0≤s≤t} B(s) ≥ c).</li>
    <li>Menggabungkan titik awal B(0) = x₀ untuk ambang M > x₀.</li>
    <li>Menghitung selisih jarak a = |M - x₀|.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena sifat simetri -B(t) =^d B(t), distribusi minimum negatif gerak Brown identik dengan negatif dari distribusi maksimumnya (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung jarak a = |ambang - x₀|. 2) Hitung z = a/√t. 3) Evaluasi 2(1 - Φ(z)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dimulai dari x₀ = 10, peluang gerak Brown standar pernah turun ke level 7 dalam selang [0, 9] memiliki jarak a = |7 - 10| = 3, sehingga z = 3/3 = 1,0 dan peluang = 2(1 - Φ(1)) = 0,3173. Latihan: hitung peluang mulai dari x₀ = 5 pernah menyentuh level 11 dalam selang [0, 16].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peluang melewati batas pada gerak Brown dengan drift non-nol.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil perbandingan batas tunggal dan dua batas). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (F. Memeriksa kenaikan nilai maksimum terhadap waktu) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kenaikan nilai maksimum terhadap waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamati bagaimana median dan rata-rata maksimum E[M(t)] = √(2t/π) tumbuh seiring √t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas M(t) =^d |B(t)| sehingga E[M(t)] = √(2t/π) dan Var(M(t)) = (1 - 2/π)t.</li>
    <li>Membandingkan rata-rata maksimum terhadap rata-rata posisi akhir (0).</li>
    <li>Menjelaskan bahwa rentang M(t) - m(t) tumbuh pula sebesar √t.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi maksimum berjalan M(t) tepat sama dengan distribusi nilai mutlak |B(t)|, sehingga E[M(t)] = √(2t/π) ≈ 0,7979 √t (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung √t. 2) Kalikan 0,7979 untuk E[M(t)] dan 0,6745 untuk median M(t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 16 (√t = 4): E[M(16)] ≈ 4 × 0,7979 = 3,192, dan SD(M(16)) = 4 × √(1 - 2/π) ≈ 4 × 0,6028 = 2,411. Latihan: hitung E[M(25)] dan SD(M(25)).</p>

  <h4>Batas Cakupan</h4>
  <p>Distribusi bersama (M(t), B(t)) hanya dikutip bila dibutuhkan.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (E. Latihan menelusuri peluang melewati batas dengan simetri). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 17: Gerak Brown dan simulasi lintasan dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gerak Brown dan simulasi lintasan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan prosedur algoritma diskretisasi waktu untuk membangkitkan lintasan sampel gerak Brown secara akurat di komputer menggunakan generator bilangan acak normal baku.</p>

  <details>
  <summary><h3>A. Contoh skema langkah diskret Euler untuk B(t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun algoritma rekursif B(t_{k+1}) = B(t_k) + √Δt · Z_k pada grid seragam [0, T].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih jumlah langkah N sehingga Δt = T/N.</li>
    <li>Membangkitkan N peubah normal baku saling bebas Z_1, ..., Z_N.</li>
    <li>Menjumlahkan secara kumulatif dari B(0) = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skema eksak pada grid diskret t_k = kΔt membangkitkan kenaikan saling bebas B(t_{k+1}) - B(t_k) = √Δt · Z_k dengan Z_k ~ i.i.d. N(0, 1) (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Set B_0 = 0 dan Δt = T/N. 2) Untuk k = 0 sampai N-1, bangkitkan Z_k ~ N(0, 1). 3) Hitung B_{k+1} = B_k + √Δt · Z_k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk T = 1 dan N = 4 (Δt = 0,25, √Δt = 0,5), misal terambil Z = (+0,8, -1,2, +0,4, +1,0). Maka lintasan: B(0)=0, B(0,25)=+0,4, B(0,50)=-0,2, B(0,75)=0,0, B(1,00)=+0,5. Latihan: hitung lintasan serupa untuk T = 2, N = 4, dan Z = (-0,5, +1,5, -1,0, +0,2).</p>

  <h4>Batas Cakupan</h4>
  <p>Skema diskretisasi kuat/lemah untuk SDE nonlinear tidak dibahas di buku pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 16: Menaksir peluang melewati batas. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa galat sampel Monte Carlo dari M lintasan) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa galat sampel Monte Carlo dari M lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung galat baku rata-rata sampel dan menguji apakah hasil simulasi sesuai dengan teori E[B(T)] = 0 dan Var(B(T)) = T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat baku rata-rata sampel SE = SD / √M = √(T/M).</li>
    <li>Mengapa memperkecil SE sepuluh kali lipat butuh 100 kali lebih banyak lintasan M.</li>
    <li>Pengujian variansi sampel terhadap nilai teoretis T.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada simulasi Monte Carlo sebanyak M lintasan bebas, galat baku taksiran rata-rata menurun dengan laju 1/√M (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rata-rata sampel B̄(T) dan simpangan baku sampel s. 2) Hitung SE = s/√M. 3) Cek apakah nilai teoretis berada dalam B̄ ± 2 SE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Simulasi M = 400 lintasan B(4) (SD teori = 2) memberi galat baku SE = 2/√400 = 0,10. Jika teramati B̄(4) = 0,14, maka |0,14 - 0|/0,10 = 1,4 ≤ 2 (konsisten dengan teori!). Latihan: hitung M minimum agar galat baku taksiran E[B(9)] tidak melebihi 0,05.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik reduksi variansi lanjut seperti antithetic variates atau control variates disinggung sangat singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Contoh skema langkah diskret Euler untuk B(t)). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan kapan resolusi Δt cukup kecil) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan kapan resolusi Δt cukup kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi bias diskretisasi saat menaksir peluang melewati batas (M(T) ≥ a) hanya dari titik grid diskret.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai maksimum pada grid diskret selalu ≤ maksimum kontinu sebenarnya.</li>
    <li>Bias ke bawah pada P(M_diskret ≥ a) berkurang saat Δt diperkecil.</li>
    <li>Rekomendasi praktis menggunakan koreksi jembatan Brownian bila perlu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengamati proses hanya pada titik diskret berjarak Δt dapat melewatkan pelanggaran batas yang terjadi di antara dua titik waktu berurutan (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan peluang empiris menyentuh batas pada Δt₁ dan Δt₁/4. 2) Periksa apakah hasilnya mendekati rumus refleksi 2(1 - Φ(a/√T)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk T = 1, a = 1, nilai eksak refleksi adalah 2(1 - Φ(1)) = 0,3173. Pada N = 10 langkah diskret, hasil simulasi biasanya terlalu rendah (sekitar 0,22–0,25) karena banyak lintasan melewati 1 di antara grid lalu turun kembali. Pada N = 1.000, hasil mendekati 0,31. Latihan: jelaskan mengapa bias selalu mengarah ke bawah.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus lengkap koreksi jembatan Brownian untuk penghitungan probabilitas melewati batas berada di tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa galat sampel Monte Carlo dari M lintasan). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil simulasi dan seed reproduksibilitas) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil simulasi dan seed reproduksibilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membakukan pencatatan parameter simulasi (T, N, Δt, M, seed, ringkasan statistik) agar eksperimen dapat diulang persis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencatat nilai seed generator acak.</li>
    <li>Menyandingkan metrik simulasi vs nilai teoretis.</li>
    <li>Menyertakan persentase selisih relatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reproduksibilitas eksperimen numerik menuntut pencatatan lengkap parameter grid (T, N), jumlah ulangan M, dan seed bilangan acak (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat T, N, Δt, M, dan seed. 2) Catat E_sim, Var_sim, Q_sim. 3) Bandingkan dengan nilai eksak 0, T, dan T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh catatan: T=2, N=200 (Δt=0,01), M=1.000, hasil rata-rata 0,04 (teori 0), variansi sampel 1,96 (teori 2,00, selisih -2%), rata-rata variasi kuadratik 2,01 (teori 2,00, selisih +0,5%). Latihan: buat format catatan uji untuk simulasi X(t) = 1 + 0,5t + 2B(t).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi pemrograman paralel GPU.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan kapan resolusi Δt cukup kecil). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Memeriksa kenaikan variasi kuadratik hasil simulasi) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kenaikan variasi kuadratik hasil simulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kebenaran generator gerak Brown dengan memeriksa apakah rata-rata Σ (ΔB_k)² mendekati T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek satu lintasan acak memiliki Q_N ≈ T saat N besar.</li>
    <li>Cek deviasi SD(Q_N) = T√(2/N).</li>
    <li>Menggunakan uji ini sebagai detektor kesalahan lupa faktor √Δt.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji variasi kuadratik mendeteksi langsung bug paling fatal dalam simulasi, yaitu mengalikan Z_k dengan Δt alih-alih √Δt (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Q_N = Σ (B_{k+1} - B_k)² pada satu lintasan. 2) Jika lupa √Δt, Q_N menjadi sangat kecil (≈ Δt·T). 3) Jika benar, Q_N ≈ T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada T = 1 dan N = 1.000 (Δt = 0,001): kode benar memberi Q_N ≈ 1,00 ± 0,045; kode salah (memakai Δt) memberi Q_N ≈ 0,001 (1.000 kali terlalu kecil!). Latihan: taksir Q_N bila seseorang salah menggunakan Δt^(1/4) pada T = 1, N = 100.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan kode sumber lengkap berbagai bahasa pemrograman.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil simulasi dan seed reproduksibilitas). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 18: Kajian kasus getaran partikel dalam zat cair dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus getaran partikel dalam zat cair</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh perangkat Buku 28 dalam satu kajian kasus terpadu: membaca data pergeseran partikel koloid, menaksir difusivitas, menguji kewajaran model gerak Brown, memprediksi peluang melewati batas, dan menyusun laporan akhir.</p>

  <details>
  <summary><h3>A. Membaca data pergeseran partikel koloid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak data posisi 1D partikel tersuspensi dalam zat cair beserta selang pencatatan Δt dan satuan mikrometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan satuan posisi (µm) dan waktu (detik).</li>
    <li>Menghitung kenaikan diskret Δx_k = x(t_k) - x(t_{k-1}).</li>
    <li>Memeriksa apakah rata-rata kenaikan dekat dengan nol (tanpa aliran cairan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah pertama analisis data Brownian adalah memisahkan potensi aliran konveksi (μ ≠ 0) dari komponen difusi acak (σ) (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar posisi x(t_k) dan waktu t_k. 2) Hitung seluruh Δx_k. 3) Hitung rata-rata Δx̄ dan rata-rata kuadrat (1/n) Σ (Δx_k)².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data uji 5 selang berjarak Δt = 1 s: x = [0,0, +1,2, +0,4, +2,0, +1,1, -0,3] µm. Kenaikan Δx = [+1,2, -0,8, +1,6, -0,9, -1,4]. Rata-rata Δx̄ = -0,06 µm (sangat dekat nol, indikasi tidak ada aliran kuat). Jumlah kuadrat kenaikan Σ (Δx_k)² = 1,44 + 0,64 + 2,56 + 0,81 + 1,96 = 7,41 µm². Latihan: hitung ulang Δx dan Σ (Δx_k)² untuk data x = [0,0, -0,5, +0,7, +0,1, -1,0].</p>

  <h4>Batas Cakupan</h4>
  <p>Pengolahan citra mikroskop video otomatis berada di luar ruang lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 17: Gerak Brown dan simulasi lintasan. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Menganalisis difusivitas dan variasi kuadratik) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>B. Menganalisis difusivitas dan variasi kuadratik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir parameter skala σ dan koefisien difusi D = σ²/2 serta memeriksa kecocokannya dengan skala √t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung σ̂² = Σ (Δx_k)² / T.</li>
    <li>Menghitung D̂ = σ̂² / 2 (µm²/s).</li>
    <li>Mengecek apakah posisi kuadrat rata-rata pada waktu lebih panjang tumbuh linear terhadap t.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan langsung variasi kuadratik dan difusivitas adalah [X, X]_T = σ² T = 2 D T sehingga D̂ = [X, X]_T / (2T) (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi Σ (Δx_k)² dengan total waktu T. 2) Dapatkan σ̂² dan σ̂ = √σ̂². 3) Bagi σ̂² dengan 2 untuk memperoleh D̂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari data subbab A (T = 5 s, Σ (Δx_k)² = 7,41 µm²): σ̂² = 7,41/5 = 1,482 µm²/s, sehingga σ̂ ≈ 1,217 µm/√s dan D̂ = 1,482/2 = 0,741 µm²/s. Latihan: hitung σ̂² dan D̂ bila pada 10 s diperoleh jumlah kuadrat kenaikan sebesar 18,0 µm².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung ketidakpastian kuantil distribusi chi-kuadrat secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Membaca data pergeseran partikel koloid). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan peluang partikel keluar dari wadah sempit) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan peluang partikel keluar dari wadah sempit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan taksiran σ̂ untuk memprediksi peluang partikel menyentuh dinding batas +a sebelum waktu T dengan prinsip refleksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengonversi batas dinding a ke skor baku z = a / (σ̂ √T).</li>
    <li>Menghitung P(M(T) ≥ a) = 2(1 - Φ(z)).</li>
    <li>Menghitung rata-rata waktu menyentuh salah satu dari dua dinding [-a, +a] via (a/σ̂)².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gerak Brown berskala σ, ekspektasi waktu keluar dari selang simetris [-a, +a] tepat sama dengan E[T] = a² / σ² = a² / (2D) (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan jarak dinding a (µm). 2) Hitung P(M(T) ≥ a) = 2(1 - Φ(a/(σ̂√T))). 3) Hitung E[T_{-a, a}] = a² / σ̂².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan σ̂ = 1,217 µm/√s (σ̂² = 1,482) dan dinding di ±5 µm: dalam T = 16 s, σ̂√T = 4,869 µm, z = 5/4,869 ≈ 1,027, peluang menyentuh +5 µm adalah 2(1 - Φ(1,027)) ≈ 0,3044. Rata-rata waktu menyentuh salah satu dinding adalah 25 / 1,482 ≈ 16,87 s. Latihan: hitung E[T] bila jarak dinding diperlebar menjadi ±10 µm.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek hidrodinamika dinding dekat (wall drag) tidak dimasukkan dalam model pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Menganalisis difusivitas dan variasi kuadratik). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Menyusun laporan analisis geraknya secara utuh) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan analisis geraknya secara utuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum seluruh temuan kasus dalam format laporan satu halaman yang siap diaudit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1: data dan pengecekan drift.</li>
    <li>Bagian 2: estimasi σ̂, D̂, dan variasi kuadratik.</li>
    <li>Bagian 3: prediksi waktu keluar dinding dan asumsi berlakunya model.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan kasus Brownian yang utuh selalu menggabungkan estimasi numerik, satuan eksplisit, dan batasan asumsi fisik (Durrett, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sajikan nilai terukur dan satuannya. 2) Cantumkan peluang prinsip refleksi dan E[T]. 3) Tambahkan peringatan bahwa n = 5 hanya memberikan taksiran awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan laporan: partikel koloid pada Δt = 1 s (T = 5 s) tidak menunjukkan drift berarti (Δx̄ = -0,06 µm), memiliki σ̂ ≈ 1,22 µm/√s (D̂ ≈ 0,74 µm²/s), dan rata-rata waktu mencapai dinding ±5 µm sekitar 16,9 s. Rekomendasi: kumpulkan minimal n ≥ 100 langkah untuk memperkecil galat baku estimasi. Latihan: susun satu paragraf kesimpulan laporan untuk D̂ = 0,5 µm²/s dan dinding ±4 µm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuat berkas eksternal otomatis di luar dokumen markdown.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan peluang partikel keluar dari wadah sempit). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Mencatat hasil penutup dan jembatan ke materi lanjut) dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil penutup dan jembatan ke materi lanjut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup Buku 28 dengan daftar periksa kompetensi akhir serta peta jalan menuju Buku 29–30 dan kalkulus stokastik S2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar 5 kompetensi inti yang wajib dikuasai sebelum lanjut.</li>
    <li>Peta keterkaitan menuju Buku 30 (persamaan Kolmogorov tingkat hitung).</li>
    <li>Pratinjau topik S2: integral Itô, martingale kontinu, dan persamaan diferensial stokastik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan sifat distribusi, kovariansi, variasi kuadratik, dan prinsip refleksi menjadi bekal utama untuk mempelajari kalkulus stokastik formal di jenjang S2 (Lawler, 2006).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Centang seluruh kompetensi inti (aksioma, N(0,t), min(s,t), [B,B]_t=t, refleksi). 2) Tentukan langkah belajar berikutnya pada rumpun 06.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah menuntaskan Buku 28, pembaca siap membedakan variasi kuadratik t dari variasi total ∞ dan menghitung peluang waktu keluar E[T_{-a,b}] = ab secara mandiri sebelum melangkah ke persamaan Kolmogorov pada Buku 30. Latihan: buat satu pertanyaan refleksi yang menghubungkan [B,B]_t = t dengan simulasi diskret.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup pengantar Proses Brownian (Wiener) Buku 28; kalkulus stokastik formal dimulai pada jenjang S2.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Menyusun laporan analisis geraknya secara utuh). Ke depan, hasil analisis ini dipakai langsung pada persamaan Kolmogorov tingkat hitung (Buku 30) serta kalkulus stokastik S2 dalam rangkaian kajian proses Brownian Buku 28.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Durrett, R. (2016). <em>Essentials of Stochastic Processes</em> (3rd ed.). Springer. ISBN 978-3-319-45613-3.</li>
  <li>Lawler, G. F. (2006). <em>Introduction to Stochastic Processes</em> (2nd ed.). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</li>
  <li>Norris, J. R. (1997). <em>Markov Chains</em>. Cambridge University Press. ISBN 0-521-48181-3.</li>
  <li>Ross, S. M. (2019). <em>Introduction to Probability Models</em> (12th ed.). Academic Press / Elsevier. ISBN 978-0-12-814346-9.</li>
</ul>
