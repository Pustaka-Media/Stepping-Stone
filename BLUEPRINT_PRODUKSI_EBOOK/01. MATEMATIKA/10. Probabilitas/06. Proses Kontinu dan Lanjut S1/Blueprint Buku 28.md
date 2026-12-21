<h1>Proses Brownian (Wiener): Pengantar</h1>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> proses Brownian (Wiener) tingkat pengantar S1 — sifat dasar dan konstruksi ringkas. Kalkulus stokastik formal menjadi milik jenjang lanjut S2, martingale kontinu-waktu mengikuti jenjang lanjut, proses diskret menjadi milik rumpun 05, dan persamaan Kolmogorov tingkat hitung menjadi milik Buku 30.</p>

<ul>
  <li>Bab 1: Gagasan Gerak Brown dan Sejarah Pemodelan Acak Kontinu (5 subbab)</li>
  <li>Bab 2: Definisi Formal dan Ciri Khas Proses Wiener Standar (6 subbab)</li>
  <li>Bab 3: Sebaran Posisi pada Satu Titik Waktu (5 subbab)</li>
  <li>Bab 4: Sebaran Kenaikan dan Sifat Stasioneritas (5 subbab)</li>
  <li>Bab 5: Kovariansi, Korelasi, dan Distribusi Bersama Antar Waktu (6 subbab)</li>
  <li>Bab 6: Sifat Lintasan Kontinu namun Tak Terdiferensialkan (5 subbab)</li>
  <li>Bab 7: Variasi Total Tak Hingga dan Variasi Kuadrat (5 subbab)</li>
  <li>Bab 8: Proses Wiener dengan Geseran (Drift) dan Skala (6 subbab)</li>
  <li>Bab 9: Sifat Invarian Skala, Simetri, dan Pembalikan Waktu (5 subbab)</li>
  <li>Bab 10: Gerak Brown sebagai Batas Jalan Acak Simetris (6 subbab)</li>
  <li>Bab 11: Prinsip Refleksi dan Sebaran Nilai Maksimum (5 subbab)</li>
  <li>Bab 12: Waktu Tembus Pertama (First Hitting Time) dan Peluang Batas (6 subbab)</li>
  <li>Bab 13: Jembatan Brownian (Brownian Bridge) Pengantar (5 subbab)</li>
  <li>Bab 14: Gerak Brown Geometrik dan Model Harga Aset Sederhana (6 subbab)</li>
  <li>Bab 15: Simulasi Numerik Lintasan dengan Metode Euler Diskrit (5 subbab)</li>
  <li>Bab 16: Kesalahan Konseptual dan Perangkap Pemodelan Gerak Brown (5 subbab)</li>
  <li>Bab 17: Latihan Terpadu Posisi, Kenaikan, Kovariansi, dan Batas (5 subbab)</li>
  <li>Bab 18: Kajian Kasus Getaran Partikel dalam Zat Cair dan Pelaporan (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan Gerak Brown dan Sejarah Pemodelan Acak Kontinu</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka menghubungkan pengamatan fisik partikel serbuk sari oleh Robert Brown dengan perumusan matematis oleh Einstein, Bachelier, dan Wiener. Pembaca memahami motivasi dibangunnya proses stokastik berindeks waktu kontinu sekaligus batas kajian tingkat S1 dalam buku ini.</p>

  <details>
  <summary><h3>A. Fenomena partikel tertumbuk molekul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kualitatif mengapa partikel mikroskopis dalam cairan bergerak acak tanpa henti akibat tumbukan molekul yang tidak simetris pada tiap selang singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengamatan Robert Brown tahun 1827 pada partikel serbuk sari</li>
    <li>Perbedaan sebab acak tumbukan termal dengan gerak makhluk hidup</li>
    <li>Ketidakmampuan melacak setiap molekul secara deterministik</li>
    <li>Peralihan ke deskripsi posisi acak sebagai fungsi waktu W(t)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>W(t) menyatakan posisi satu dimensi partikel pada waktu kontinu t ≥ 0, berawal dari titik referensi W(0) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan fisik ke probabilistik: (1) tetapkan sumbu posisi; (2) catat perpindahan bersih ΔW selama selang Δt sebagai jumlah banyak tumbukan kecil; (3) perlakukan arah dan besarnya sebagai peubah acak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam suspensi cair bersuhu ruang, satu partikel dapat mengalami jutaan tumbukan per detik. Alih-alih menghitung lintasan pasti, kita memodelkan simpangan kumulatif W(t) dengan rata-rata nol dan ragam tumbuh sebanding waktu t. Sebagai ilustrasi skala, untuk proses Wiener standar pada t = 1 detik simpangan baku posisi √1 = 1,00 satuan, sedangkan pada t = 4 detik simpangan bakunya √4 = 2,00 satuan (naik dua kali lipat ketika waktu bertambah empat kali). Latihan: tuliskan tiga asumsi penyederhanaan saat menganggap tumbukan dari kiri dan kanan seimbang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan hukum dinamika fluida Navier-Stokes ataupun mekanika statistik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik masuk fisik sebelum aksioma matematis pada Bab 2 dan dikaji ulang sebagai studi kasus di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira partikel bergerak acak karena pengaruh arus konveksi tunggal, bukan jutaan tumbukan termal mikroskopis.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>B. Kontribusi Bachelier, Einstein, dan Wiener</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri tonggak utama perumusan gerak Brown di bidang keuangan (1900), fisika difusi (1905), dan konstruksi teori ukuran matematis (1923).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model fluktuasi harga opsi oleh Louis Bachelier (1900)</li>
    <li>Penurunan persamaan difusi dan skala √t oleh Albert Einstein (1905)</li>
    <li>Bukti keberadaan lintasan kontinu oleh Norbert Wiener (1923)</li>
    <li>Alasan penamaan proses Wiener sebagai sinonim gerak Brown standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala simpangan khas Einstein: simpangan baku posisi √E[W(t)²] = √(2Dt), dengan D sebagai koefisien difusi fisik; untuk proses Wiener standar dipakai 2D = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan tiga sudut pandang: (1) keuangan memakai perubahan harga acak kontinu; (2) fisika memakai difusi partikel; (3) matematika memakai proses Gaussian kontinu-waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika koefisien difusi D = 0,5 satuan²/detik (setara proses Wiener standar), simpangan baku pada t = 4 detik adalah √(2×0,5×4) = 2,00 satuan, sedangkan pada t = 16 detik menjadi 4,00 satuan (naik dua kali saat waktu naik empat kali). Latihan: bandingkan faktor pertumbuhan simpangan baku jika waktu naik sembilan kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan bukti formal konstruksi ruang Wiener pada C([0, ∞)) tingkat pascasarjana.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani sejarah ke motivasi skala √t yang muncul di Bab 3, 8, dan 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan jarak simpangan khas partikel bertambah linear terhadap t alih-alih sebanding dengan √t.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>C. Peralihan dari indeks diskrit ke indeks waktu kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan barisan peubah acak berindeks bulat {Xₙ} dengan keluarga peubah acak berindeks kontinu {W(t) : t ≥ 0} dalam ruang probabilitas yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan indeks waktu diskrit n ∈ {0,1,2,…} vs waktu kontinu t ∈ [0, ∞)</li>
    <li>Pengertian lintasan sampel (sample path) t ↦ W(t, ω)</li>
    <li>Posisi relatif terhadap proses Poisson dari rumpun sebelumnya</li>
    <li>Kontras antara lintasan melompat (jump process) dan lintasan kontinu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses stokastik {W(t) : t ≥ 0} adalah keluarga peubah acak real pada ruang sampel Ω; untuk ω tetap, fungsi t ↦ W(t, ω) disebut lintasan sampel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa perbedaan jenis proses: (1) periksa himpunan indeks waktu; (2) periksa ruang keadaan (diskrit atau kontinu); (3) periksa apakah lintasan melompat atau kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proses Poisson N(t) memiliki waktu kontinu tetapi ruang keadaan diskrit {0,1,2,…} dengan lintasan tangga naik. Sebaliknya, proses Wiener W(t) memiliki waktu kontinu sekaligus ruang keadaan kontinu ℝ dengan lintasan kontinu tak berbatas. Sebagai pembanding numerik pada t = 4 satuan waktu, proses Poisson berparameter λ = 2 memiliki harapan E[N(4)] = 8 dan variansi Var(N(4)) = 8 (lintasan melompat bilangan bulat), sedangkan gerak Brown standar W(4) memiliki harapan E[W(4)] = 0 dan variansi Var(W(4)) = 4 (lintasan kontinu bernilai real). Latihan: susun tabel 2×2 yang mengelompokkan rantai Markov diskrit, jalan acak, proses Poisson, dan proses Wiener.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori filtrasi dan adaptabilitas umum pada ruang terukur dibahas pada kuliah lanjutan S2.</p>

  <h4>Keterkaitan</h4>
  <p>Berangkat dari proses diskrit di rumpun 05 sebagai landasan intuitif menuju proses kontinu.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua proses berindeks waktu kontinu pasti memiliki lintasan mulus terdiferensialkan.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>D. Posisi gerak Brown dalam peta buku probabilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan batas cakupan Buku 28 terhadap buku rujukan tetangga di bidang probabilitas dan proses stokastik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterkaitan ke belakang: sebaran normal dan teorema limit pusat</li>
    <li>Keterkaitan samping: persamaan Kolmogorov tingkat hitung di Buku 30</li>
    <li>Batas tegas: bukan buku kalkulus stokastik Itô penuh (S2)</li>
    <li>Urutan belajar dari sifat posisi hingga simulasi dan studi kasus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi baku sepanjang buku: {W(t), t ≥ 0} atau {B(t), t ≥ 0} menyatakan proses Wiener standar satu dimensi dengan W(0) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar bab di awal berkas untuk menandai bagian dasar (Bab 1–9), sifat lanjut pengantar (Bab 10–14), dan aplikasi/latihan (Bab 15–18).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap kali rumus memerlukan integral stokastik Itô atau lema Itô formal, buku ini sengaja menandainya sebagai materi lanjutan S2 dan menyajikan versi heuristik/diskrit saja. Latihan: sebutkan dua topik yang masuk cakupan Buku 28 dan dua topik yang berada di luar cakupannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup gerak Brown multidimensi (d ≥ 2) secara mendalam selain catatan ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyinkronkan ekspektasi pembaca dengan Batas Cakupan di halaman awal Buku 28.</p>

  <h4>Kesalahan umum</h4>
  <p>Berharap menemukan penurunan persamaan Black-Scholes penuh lewat kalkulus Itô di buku pengantar S1 ini.</p>

  <p><strong>Sumber:</strong> Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</p>

  </details>

  <details>
  <summary><h3>E. Notasi baku dan pemeriksaan kewajaran awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeragamkan lambang waktu s &lt; t, kenaikan W(t) − W(s), fungsi distribusi normal baku Φ(z), serta kebiasaan uji satuan fisik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan 0 ≤ s ≤ t untuk pasangan titik waktu</li>
    <li>Notasi kenaikan W(t) − W(s) dan distribusi N(0, t−s)</li>
    <li>Fungsi distribusi normal baku Φ(z) = P(Z ≤ z)</li>
    <li>Pemeriksaan dimensi satuan panjang terhadap akar waktu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Z ~ N(0,1), maka P(W(t) ≤ a) = Φ(a / √t) untuk setiap t &gt; 0 dan a ∈ ℝ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kewajaran wajib: (1) pastikan t &gt; 0 sebelum membagi dengan √t; (2) periksa tanda z untuk mengetahui apakah peluang di bawah atau di atas 0,5; (3) bulatkan hasil akhir 4 desimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk t = 9 dan a = 3, skor baku z = 3 / √9 = 1,00 sehingga P(W(9) ≤ 3) = Φ(1,00) = 0,8413. Untuk a = −3, simetri memberi Φ(−1,00) = 0,1587. Latihan: hitung skor baku untuk (t, a) = (4, 4) dan (16, 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus deret untuk menghitung nilai numerik Φ(z).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan dipakai seragam di seluruh perhitungan Bab 3 hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi batas posisi a dengan varian t alih-alih simpangan baku √t saat membakukan ke N(0,1).</p>

  <p><strong>Sumber:</strong> Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). Introduction to Probability (ed. ke-2). Athena Scientific. ISBN 978-1-886529-23-6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Definisi Formal dan Ciri Khas Proses Wiener Standar</h2></summary>

<p><strong>Catatan:</strong> Bab kedua meletakkan empat aksioma pembentuk proses Wiener standar W(t). Keempat syarat ini bekerja bersama: nilai awal nol, kenaikan saling bebas, kenaikan normal stasioner dengan varian sama dengan selisih waktu, serta kontinuitas lintasan.</p>

  <details>
  <summary><h3>A. Empat aksioma pembentuk proses Wiener standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan secara tepat keempat syarat yang harus dipenuhi oleh sebuah proses stokastik agar disebut gerak Brown standar atau proses Wiener.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 1: W(0) = 0 secara pasti (hampir pasti)</li>
    <li>Syarat 2 (kenaikan bebas): perpindahan pada selang tak beririsan saling bebas</li>
    <li>Syarat 3 (kenaikan normal stasioner): W(t) − W(s) ~ N(0, t−s) untuk 0 ≤ s &lt; t</li>
    <li>Syarat 4: lintasan t ↦ W(t) kontinu hampir pasti</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses {W(t) : t ≥ 0} adalah proses Wiener standar bila memenuhi keempat aksioma tersebut untuk semua pilihan 0 ≤ t₀ &lt; t₁ &lt; … &lt; tₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memverifikasi apakah suatu proses baru adalah proses Wiener, uji keempat aksioma satu per satu secara berurutan; kegagalan satu aksioma saja membatalkan statusnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah proses memenuhi syarat 1–3 tetapi kita sengaja menambah lompatan pada t = 2, maka syarat 4 gagal. Jika kita mendefinisikan X(t) = Z·√t dengan satu Z ~ N(0,1) tetap, maka X(t) ~ N(0,t) benar tetapi syarat 2 (kenaikan bebas) gagal! Latihan: periksa aksioma mana yang gagal pada X(t) = t·Z.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan secara ukuran-teoretis bahwa keempat aksioma tersebut konsisten (teorema Wiener).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti definisi bagi seluruh sifat posisi, kovariansi, dan variasi di Bab 3–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka cukup hanya memeriksa distribusi marjinal W(t) ~ N(0,t) untuk memastikan suatu proses adalah gerak Brown.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>B. Makna fisis dan matematis kenaikan saling bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengartikan mengapa perpindahan pada selang waktu masa depan tidak dipengaruhi oleh riwayat lintasan masa lalu selama titik awal saat ini diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang tak tumpang tindih [t₀, t₁], [t₁, t₂], …, [t_{n−1}, tₙ]</li>
    <li>Faktorisasi peluang bersama atas kenaikan ΔWᵢ = W(tᵢ) − W(t_{i−1})</li>
    <li>Perbedaan antara bebasnya kenaikan dan bebasnya posisi W(tᵢ)</li>
    <li>Implikasi langsung: gerak Brown termasuk proses Markov</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 = t₀ &lt; t₁ &lt; … &lt; tₙ, peubah W(t₁) − W(t₀), W(t₂) − W(t₁), …, W(tₙ) − W(t_{n−1}) saling bebas bersama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menghitung peluang bersama beberapa waktu: ubah pernyataan atas posisi (W(t₁), W(t₂)) ke pernyataan atas kenaikan (W(t₁), W(t₂) − W(t₁)) agar peluang dapat dikalikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung P(W(1) &gt; 0 dan W(4) &gt; W(1)). Karena W(1) dan W(4)−W(1) saling bebas serta masing-masing simetris berpusat nol, peluang bersama adalah 0,5 × 0,5 = 0,25. Latihan: hitung P(W(2) &gt; 0 dan W(5) − W(2) &lt; 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi formal σ-aljabar masa lalu (filtrasi alami F_t) cukup dikenalkan sebagai gagasan.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis distribusi bersama dan sifat Markov di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan P(W(1) &gt; 0) dengan P(W(4) &gt; 0) secara keliru padahal W(1) dan W(4) tidak saling bebas.</p>

  <p><strong>Sumber:</strong> Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</p>

  </details>

  <details>
  <summary><h3>C. Makna kenaikan stasioner dan variansi proporsional waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa distribusi perpindahan W(t+h) − W(t) hanya bergantung pada panjang selang h, bukan pada kapan pengamatan dimulai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Stasioneritas kenaikan: W(t+h) − W(t) memiliki distribusi identik dengan W(h)</li>
    <li>Mengapa varian harus linear terhadap h agar kenaikan bebas bisa konsisten</li>
    <li>Rata-rata nol sebagai ketiadaan kecenderungan arah (tanpa drift)</li>
    <li>Perbandingan terhadap proses non-stasioner bila laju berubah terhadap waktu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap t ≥ 0 dan h &gt; 0: W(t+h) − W(t) ~ N(0, h), sehingga E[W(t+h) − W(t)] = 0 dan Var(W(t+h) − W(t)) = h.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek aditivitas varian: bagi selang [0, t] menjadi [0, s] dan [s, t]; karena kenaikan bebas, Var(W(t)) = Var(W(s)) + Var(W(t)−W(s)) = s + (t−s) = t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kenaikan selama t ∈ [10, 14] memiliki distribusi sama persis dengan kenaikan selama t ∈ [0, 4], yakni N(0, 4) dengan SD = 2. Maka P(|W(14) − W(10)| ≤ 2) = Φ(1) − Φ(−1) = 0,6827. Latihan: hitung P(W(25) − W(16) &gt; 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gerak Brown fraksional (H ≠ 1/2) yang kehilangan independensi kenaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pembakuan distribusi kenaikan pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai SD = 4 (yaitu nilai h) untuk selang panjang h = 4 alih-alih √4 = 2.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>D. Pengertian lintasan kontinu hampir pasti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif peran syarat kontinuitas lintasan agar proses Wiener tidak dapat melakukan lompatan diskrit seperti proses Poisson.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kontinu di setiap t untuk hampir setiap titik sampel ω</li>
    <li>Arti kalimat 'hampir pasti' (berpeluang 1)</li>
    <li>Konsekuensi teorema nilai antara: lintasan wajib melintasi setiap titik di antara W(s) dan W(t)</li>
    <li>Mengapa syarat ini krusial untuk mendefinisikan waktu tembus pertama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P({ω ∈ Ω : t ↦ W(t, ω) kontinu pada [0, ∞)}) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat membuktikan lintasan menyentuh ambang a antara t=s dan t=t', gunakan fakta kontinuitas: jika W(s) &lt; a &lt; W(t), pasti ada τ ∈ (s,t) dengan W(τ) = a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila sebuah partikel berada di posisi −1 pada t=0 dan posisi +2 pada t=1, karena lintasan kontinu, partikel tersebut pasti pernah menyentuh posisi 0 dan +1 di antara kedua waktu tersebut. Latihan: jelaskan mengapa argumen ini tidak berlaku pada proses Poisson N(t).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti teorema kontinuitas Kolmogorov-Chentsov berada di luar cakupan pengantar S1.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat mutlak bagi prinsip refleksi di Bab 11 dan waktu tembus di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kontinuitas lintasan dengan keterdiferensialan (kemulusan kurva).</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>E. Gerak Brown sebagai proses Gaussian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa setiap vektor berhingga (W(t₁), W(t₂), …, W(tₙ)) bersebaran normal multivariat karena merupakan transformasi linear dari kenaikan normal bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan posisi sebagai jumlah parsial kenaikan bebas</li>
    <li>Sifat tertutup distribusi normal multivariat di bawah transformasi linear</li>
    <li>Penentuan lengkap proses Gaussian semata dari fungsi mean μ(t) dan kovariansi C(s,t)</li>
    <li>Nilai C(s,t) = min(s,t) sebagai penanda unik proses Wiener standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk W(t₁) = Δ₁, W(t₂) = Δ₁ + Δ₂, …, W(tₙ) = ∑ Δᵢ dengan Δᵢ normal bebas, vektor posisi bersebaran normal multivariat dengan μ(t) = 0 dan Cov(W(s), W(t)) = min(s, t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengidentifikasi gerak Brown lewat jalur Gaussian: (1) pastikan proses Gaussian; (2) periksa μ(t) = 0; (3) periksa Cov(W(s), W(t)) = min(s, t); (4) cek kontinuitas lintasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan t₁ = 1 dan t₂ = 4. Matriks kovariansi vektor (W(1), W(4)) memiliki elemen diagonal (1, 4) dan elemen luar diagonal min(1, 4) = 1. Determinannya adalah 1×4 − 1² = 3 &gt; 0 sehingga sebaran bersamanya tidak merosot. Latihan: susun matriks kovariansi 3×3 untuk (W(1), W(3), W(6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus kerapatan multivariat untuk dimensi umum n &gt; 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan landasan Bab 5 (kovariansi) dan Bab 13 (jembatan Brownian).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap proses dengan semua marjinal normal otomatis merupakan proses Gaussian.</p>

  <p><strong>Sumber:</strong> Grimmett, G. R., &amp; Stirzaker, D. R. (2020). Probability and Random Processes (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1.</p>

  </details>

  <details>
  <summary><h3>F. Verifikasi daftar uji aksioma pada proses tiruan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih identifikasi cepat terhadap tiga kandidat proses modifikasi untuk menguji mana yang tetap merupakan proses Wiener standar dan mana yang bukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji proses pencerminan X(t) = −W(t)</li>
    <li>Uji proses pergeseran waktu tak lengkap Y(t) = W(t + 1) − W(1)</li>
    <li>Uji proses tak memenuhi syarat Z(t) = W(t)² − t</li>
    <li>Rangkuman metode cek 4 langkah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>X(t) = −W(t) dan Y(t) = W(t+1) − W(1) keduanya kembali merupakan proses Wiener standar, sedangkan Z(t) = W(t)² − t bukan karena bukan Gaussian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap proses kandidat terhadap keempat aksioma: nilai awal di 0, normalitas kenaikan, independensi kenaikan, dan varian sama dengan panjang selang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X(t) = −W(t): X(0)=0; kenaikan −(W(t)−W(s)) tetap N(0, t−s) karena simetri normal; kenaikan tetap bebas; lintasan tetap kontinu. Maka X(t) adalah proses Wiener standar! Sebaliknya Z(t) = W(t)²−t memiliki distribusi chi-kuadrat tergeser, bukan normal. Latihan: periksa apakah U(t) = (1/c) W(c²t) untuk c &gt; 0 merupakan proses Wiener standar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Lévy martingale characterization (ranah S2).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan membuka jalan ke sifat simetri serta skala di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan Z(t) = W(t)² − t adalah gerak Brown hanya karena rata-ratanya 0 untuk semua t.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sebaran Posisi pada Satu Titik Waktu</h2></summary>

<p><strong>Catatan:</strong> Bab ketiga berfokus pada irisan satu waktu tetap t &gt; 0 dari proses Wiener standar. Meskipun tampak sederhana karena W(t) ~ N(0, t), pemahaman tajam terhadap densitas, pembakuan, kuantil, serta momen orde tinggi menjadi kunci seluruh perhitungan selanjutnya.</p>

  <details>
  <summary><h3>A. Fungsi kerapatan peluang (PDF) posisi W(t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan rumus PDF normal bagi posisi W(t) dan mengamati bagaimana kurva lonceng melebar sekaligus merendah seiring bertambahnya t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus f_{W(t)}(x) = (1/√(2πt)) exp(−x²/(2t))</li>
    <li>Tinggi puncak di x = 0 sebesar 1/√(2πt) yang meluruh seperti t^{−1/2}</li>
    <li>Hubungan dengan persamaan panas / difusi ∂f/∂t = ½ ∂²f/∂x²</li>
    <li>Perilaku batas saat t → 0⁺ menuju lonjakan di titik nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk t &gt; 0 dan x ∈ ℝ: f_{W(t)}(x) = (2πt)^{−1/2} exp(−x² / (2t)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi tinggi puncak dan lebar sebaran: hitung √t sebagai skala lebar 1 simpangan baku, dan 1/√(2πt) sebagai tinggi maksimum di x=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 1, tinggi puncak f(0) = 1/√(2π) = 0,3989. Pada t = 4, puncak turun separuh menjadi 0,1995 sementara lebar simpangan baku naik dua kali menjadi 2,00. Latihan: tentukan nilai t saat tinggi puncak tepat sama dengan 0,10.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan penyelesaian umum persamaan panas untuk syarat batas beragam.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aksioma Bab 2C dengan bentuk eksplisit kerapatan satu waktu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis penyebut eksponen sebagai −x²/(2t²) karena keliru menganggap t adalah simpangan baku bukan varian.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>B. Pembakuan ke normal baku dan perhitungan peluang selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan transformasi Z = W(t)/√t untuk menghitung peluang posisi berada di dalam selang tertentu, di luar batas simetris, atau melewati ambang satu sisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi baku Z = W(t)/√t ~ N(0,1)</li>
    <li>Rumus selang P(a ≤ W(t) ≤ b) = Φ(b/√t) − Φ(a/√t)</li>
    <li>Rumus pita simetris P(|W(t)| ≤ c) = 2Φ(c/√t) − 1</li>
    <li>Pemanfaatan aturan empiris 68–95–99,7 pada waktu t</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(a ≤ W(t) ≤ b) = Φ(b / √t) − Φ(a / √t), untuk setiap t &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur hitung: (1) identifikasi nilai t dan pastikan t &gt; 0; (2) bagi kedua ujung batas a dan b dengan √t; (3) baca Φ(z) dan kurangkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk t = 16 (√t = 4), hitung P(−2 ≤ W(16) ≤ 6). Batas baku adalah −0,5 dan 1,5. Maka peluang = Φ(1,5) − Φ(−0,5) = 0,6247. Sementara peluang |W(16)| ≤ 8 adalah 2Φ(2) − 1 = 0,9545. Latihan: hitung P(W(25) &gt; 7,5) dan P(|W(9)| &gt; 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekspansi deret asimtotik ekor Mills ratio secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi keterampilan dasar untuk seluruh latihan Bab 13 dan 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dengan t = 16 alih-alih √t = 4 saat melakukan pembakuan.</p>

  <p><strong>Sumber:</strong> Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). Introduction to Probability (ed. ke-2). Athena Scientific. ISBN 978-1-886529-23-6.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan pita kuantil dan batas kepercayaan posisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah kebalikan: mencari ambang posisi c sehingga peluang |W(t)| ≤ c tepat sama dengan tingkat kepercayaan α.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan nilai kritis z_{α/2} dari distribusi normal baku</li>
    <li>Pita 95%: ±1,96√t; pita 99%: ±2,58√t</li>
    <li>Pertumbuhan parabola dari lebar pita terhadap t</li>
    <li>Makna visual amplop ketidakpastian ±1,96√t pada grafik lintasan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tingkat keyakinan 1−α: P(|W(t)| ≤ z_{α/2} √t) = 1 − α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menentukan pita: (1) cari z_{α/2} sehingga Φ(z_{α/2}) = 1 − α/2; (2) kalikan dengan √t; (3) laporkan selang [−c, +c].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 9 (√t = 3), pita 95% posisi W(9) adalah ±1,96 × 3 = ±5,88. Pada t = 36 (√t = 6), pita melebar menjadi ±11,76. Latihan: tentukan waktu t sehingga batas atas pita 95% mencapai tepat 19,6 satuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengaitkan pita satu waktu dengan pita serempak seluruh lintasan (supremum di Bab 11).</p>

  <h4>Keterkaitan</h4>
  <p>Memberi intuisi geometris bentuk corong √t untuk grafik simulasi Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan pita 95% satu waktu sebagai jaminan bahwa 95% lintasan tidak pernah keluar pita di sepanjang [0, t].</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>D. Momen orde satu hingga empat dan nilai mutlak harapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung momen mentah E[W(t)ᵏ] serta harapan nilai mutlak E[|W(t)|] dengan memanfaatkan simetri normal dan fakta W(t) = √t · Z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua momen ganjil bernilai 0 akibat simetri</li>
    <li>Momen genap: E[W(t)²] = t dan E[W(t)⁴] = 3t²</li>
    <li>Rumus umum E[W(t)^{2n}] = (2n−1)!! · tⁿ</li>
    <li>Harapan jarak dari nol E[|W(t)|] = √(2t/π)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk t ≥ 0: E[W(t)] = 0, E[W(t)²] = t, E[W(t)³] = 0, E[W(t)⁴] = 3t², dan E[|W(t)|] = √(2t/π).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu faktorkan W(t) sebagai √t · Z lalu gunakan momen baku Z: E[Z²]=1, E[Z⁴]=3, E[|Z|]=√(2/π).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 4: E[W(4)²] = 4, E[W(4)⁴] = 3×16 = 48, dan harapan jarak mutlak E[|W(4)|] = √(8/π) = 1,5958. Sebagai pembanding, simpangan baku √4 = 2,00 lebih besar dari rata-rata jarak mutlak 1,60. Latihan: hitung E[W(9)⁶] menggunakan rumus faktorial ganda (2n−1)!!.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan fungsi momen eksponensial penuh sebelum Subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan rumus E[W(t)⁴] = 3t² untuk menghitung varian dari variasi kuadrat di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira E[|W(t)|] sama dengan √t padahal terdapat faktor √(2/π) ≈ 0,7979.</p>

  <p><strong>Sumber:</strong> Grimmett, G. R., &amp; Stirzaker, D. R. (2020). Probability and Random Processes (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1.</p>

  </details>

  <details>
  <summary><h3>E. Fungsi pembangkit momen (MGF) posisi W(t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan M_{W(t)}(u) = exp(½ u² t) untuk seluruh u ∈ ℝ dan memakainya sebagai sarana verifikasi cepat seluruh momen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan melalui substitusi W(t) = √t · Z ke M_Z(v) = exp(½ v²)</li>
    <li>Terdefinisi untuk semua bilangan real u</li>
    <li>Verifikasi E[W(t)] = M'(0) = 0 dan E[W(t)²] = M''(0) = t</li>
    <li>Catatan awal peran proses eksponensial exp(uW(t) − ½u²t)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_{W(t)}(u) = E[exp(u W(t))] = exp(½ u² t) untuk setiap u ∈ ℝ dan t ≥ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa nilai ekspektasi eksponensial E[exp(uW(t))], langsung substitusi u dan t ke exp(½ u² t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk u = 0,5 dan t = 8: E[exp(0,5 W(8))] = exp(0,5 × 0,25 × 8) = exp(1) = 2,7183. Bandingkan dengan exp(0,5 E[W(8)]) = exp(0) = 1 (ketaksamaan Jensen!). Latihan: hitung E[exp(−W(2))] dan E[exp(2W(0,5))].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat martingale eksponensial secara formal (jenjang S2).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan menjadi rumus kunci ketika menganalisis gerak Brown geometrik di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira E[exp(uW(t))] = exp(u E[W(t)]) = 1 dengan melupakan suku ½ u² t.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sebaran Kenaikan dan Sifat Stasioneritas</h2></summary>

<p><strong>Catatan:</strong> Bab keempat mengkhususkan diri pada selisih posisi W(t) − W(s) antara dua waktu sembarang. Karena kenaikan memegang seluruh informasi dinamis gerak Brown, kecakapan mengurai selang waktu menjadi kenaikan bebas adalah fondasi terpenting bagi soal-soal multiwaktu.</p>

  <details>
  <summary><h3>A. Distribusi kenaikan tunggal W(t) − W(s)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan sifat N(0, t−s) untuk mengevaluasi peluang besarnya perpindahan, arah gerak, maupun selisih kuadrat antar dua titik waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat urutan waktu s &lt; t agar panjang selang t−s positif</li>
    <li>Distribusi simetris berpusat nol tanpa memandang besarnya s</li>
    <li>Pembakuan Z = (W(t) − W(s)) / √(t−s)</li>
    <li>Peluang balik urutan waktu W(s) − W(t) yang berdistribusi identik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 ≤ s &lt; t: W(t) − W(s) ~ N(0, t − s). Peluang |W(t) − W(s)| &gt; c adalah 2(1 − Φ(c / √(t−s))).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) hitung Δt = |t − s|; (2) tarik akar √Δt; (3) bagi ambang perpindahan c dengan √Δt; (4) evaluasi Φ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan peluang posisi partikel naik lebih dari 3 satuan antara t = 7 dan t = 11. Selang Δt = 11 − 7 = 4, sehingga √Δt = 2. Skor z = 3/2 = 1,50, dan P(W(11) − W(7) &gt; 3) = 1 − Φ(1,50) = 0,0668. Latihan: hitung P(|W(19) − W(10)| ≤ 4,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada gerak Brown standar tanpa drift (versi dengan drift dibahas di Bab 8).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung prinsip Bab 2C ke aplikasi numerik spesifik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan t atau s secara terpisah sebagai varian alih-alih selisih t − s.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>B. Menguraikan beberapa kenaikan tak beririsan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan independensi bersama pada deret waktu 0 ≤ t₀ &lt; t₁ &lt; … &lt; tₖ untuk menghitung peluang kejadian gabungan beberapa langkah berurutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorisasi peluang irisan kenaikan berurutan</li>
    <li>Menghitung peluang semua kenaikan positif (lintasan naik bertahap)</li>
    <li>Mengatasi selang beririsan dengan memecahnya di titik potong</li>
    <li>Menghitung harapan dan varian kombinasi linear kenaikan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk partisi t₀ &lt; t₁ &lt; … &lt; tₖ, kenaikan Δᵢ = W(tᵢ) − W(t_{i−1}) saling bebas, sehingga Var(∑ cᵢ Δᵢ) = ∑ cᵢ² (tᵢ − t_{i−1}).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila dua selang tumpang tindih (misal [0,3] dan [1,4]), pecah menjadi tiga selang saling lepas: [0,1], [1,3], dan [3,4], lalu tulis ulang setiap peubah sebagai jumlah kenaikan dasar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang W(1) &gt; 0, W(3) &gt; W(1), dan W(4) &gt; W(3) serempak adalah 0,5³ = 0,125. Untuk kombinasi Y = 2(W(2)−W(0)) − (W(5)−W(2)), karena kedua kenaikan bebas maka E[Y]=0 dan Var(Y) = 4(2) + 1(3) = 11. Latihan: hitung varian dari 3W(1) + 2W(3) dengan menguraikannya ke W(1) dan W(3)−W(1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke dekomposisi matriks kovariansi Cholesky.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi teknik aljabar kunci dalam Bab 5 saat menurunkan Cov(W(s), W(t)) = min(s,t).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai rumus jumlah varian pada selang yang saling bertumpuk tanpa memecahnya di titik potong.</p>

  <p><strong>Sumber:</strong> Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). Introduction to Probability (ed. ke-2). Athena Scientific. ISBN 978-1-886529-23-6.</p>

  </details>

  <details>
  <summary><h3>C. Distribusi posisi bersyarat terhadap nilai di waktu sebelumnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung distribusi W(t) diberikan diketahui posisi pasti W(s) = x untuk s &lt; t sebagai aplikasi langsung dari kenaikan bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis ulang W(t) = W(s) + (W(t) − W(s))</li>
    <li>Saat W(s) = x diketahui, kenaikan tetap bebas bersebaran N(0, t−s)</li>
    <li>Hasil langsung: W(t) | W(s) = x ~ N(x, t−s)</li>
    <li>Interpretasi Markov: informasi sebelum s tidak menambah apa pun</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 &lt; s &lt; t dan x ∈ ℝ: W(t) | (W(s) = x) ~ N(x, t − s). Secara lebih umum, E[W(t) | W(s) = x] = x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti posisi awal 0 menjadi x dan panjang waktu menjadi t−s, lalu lakukan pembakuan Z = (W(t) − x)/√(t−s).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui W(4) = 5. Hitung P(W(13) &gt; 8 | W(4) = 5). Distribusi bersyaratnya N(5, 9) dengan SD = 3, sehingga z = (8−5)/3 = 1,00 dan peluangnya = 1 − Φ(1,00) = 0,1587. Latihan: jika W(2) = −3 dan W(1) = 7, jelaskan mengapa P(W(6) &gt; 0 | W(1)=7, W(2)=−3) hanya bergantung pada W(2)=−3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus bersyarat ke arah mundur waktu (itu milik jembatan Brownian Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat independensi kenaikan Bab 2B dengan prediksi maju waktu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung varian bersyarat sebagai t = 13 alih-alih selisih t − s = 9.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>D. Kenaikan di waktu berbeda: rasio perpindahan dan perbandingan besaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis peluang satu perpindahan lebih besar daripada perpindahan bebas lain, misalnya P(|W(3)−W(1)| &gt; |W(4)−W(3)|).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih dua kenaikan bebas tetap normal berpusat nol</li>
    <li>Perbandingan dua magnitudo melalui distribusi Cauchy/rasio normal</li>
    <li>Peluang perpindahan pada selang lebih panjang mengungguli selang lebih pendek</li>
    <li>Contoh pembanding langkah harian dan mingguan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua kenaikan bebas Δ₁ ~ N(0, h₁) dan Δ₂ ~ N(0, h₂): Δ₁ − Δ₂ ~ N(0, h₁ + h₂), sehingga P(Δ₁ &gt; Δ₂) = 0,5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan tanda selisih Δ₁ &gt; Δ₂ cukup lihat rata-rata nolnya; untuk perbandingan |Δ₁| &gt; |Δ₂| bentuk rasio normal baku atau pakai pendekatan sudut kutub.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan Δ₁ = W(2)−W(0) ~ N(0,2) dan Δ₂ = W(6)−W(2) ~ N(0,4) bebas. Peluang Δ₁ − Δ₂ &gt; 2 dihitung dari varian 2+4 = 6 (SD = √6 ≈ 2,449), sehingga z = 2/√6 = 0,816 dan peluang = 0,2071. Latihan: buktikan P(Δ₁ &gt; Δ₂) = 0,5 untuk sebarang h₁, h₂ &gt; 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan kepadatan Cauchy umum secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan kelenturan manipulasi aljabar kenaikan bebas.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangi varian (h₁ − h₂) alih-alih menjumlahkannya (h₁ + h₂) saat mencari varian selisih Δ₁ − Δ₂.</p>

  <p><strong>Sumber:</strong> Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi numerik dan perbandingan kenaikan bertumpuk vs lepas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara numerik hasil P(W(t) − W(s) &gt; a) dan korelasi antar-kenaikan ketika dua jendela waktu beririsan sebagian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Korelasi nol untuk jendela lepas [0,2] dan [2,5]</li>
    <li>Korelasi positif saat jendela tumpang tindih [0,3] dan [1,4]</li>
    <li>Rumus kovariansi dua jendela = panjang irisan kedua jendela</li>
    <li>Pengecekan kewajaran angka antara 0 dan 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov(W(b) − W(a), W(d) − W(c)) = panjang([a, b] ∩ [c, d]).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis waktu, tandai kedua interval [a,b] dan [c,d], ukur panjang tumpang tindihnya; nilai itulah kovariansi keduanya!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk jendela [0,3] (panjang 3) dan [1,4] (panjang 3), irisannya adalah [1,3] berpanjang 2. Maka Cov = 2 dan korelasi ρ = 2 / √(3×3) = 0,6667. Sebaliknya untuk [0,2] dan [2,5], irisannya hanya titik tunggal berpanjang 0 sehingga Cov = 0. Latihan: hitung korelasi antara kenaikan [1,5] dan [3,9].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan sifat integral terhadap ukuran Lebesgue umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan membuka langsung Bab 5 tentang kovariansi posisi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dua selang yang tumpang tindih di satu titik ujung tetap memiliki korelasi positif.</p>

  <p><strong>Sumber:</strong> Grimmett, G. R., &amp; Stirzaker, D. R. (2020). Probability and Random Processes (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kovariansi, Korelasi, dan Distribusi Bersama Antar Waktu</h2></summary>

<p><strong>Catatan:</strong> Bab kelima menyajikan struktur ketergantungan penuh antara posisi gerak Brown di dua titik waktu atau lebih. Bukti ringkas Cov(W(s), W(t)) = min(s, t) menjadi jantung bab ini, diikuti korelasi, distribusi bersama dua waktu, dan sifat proses Markov.</p>

  <details>
  <summary><h3>A. Bukti Cov(W(s), W(t)) = min(s, t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus kovariansi gerak Brown secara langsung dari penguraian W(t) = W(s) + (W(t) − W(s)) untuk kasus s ≤ t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena E[W(s)] = E[W(t)] = 0, maka Cov(W(s), W(t)) = E[W(s)W(t)]</li>
    <li>Penguraian W(t) menjadi W(s) ditambah kenaikan bebas W(t)−W(s)</li>
    <li>Suku silang E[W(s)(W(t)−W(s))] bernilai 0 akibat independensi</li>
    <li>Hasil akhir simetris untuk kedua urutan: min(s, t)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua s, t ≥ 0: Cov(W(s), W(t)) = E[W(s)W(t)] = min(s, t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: anggap s ≤ t, tulis E[W(s)W(t)] = E[W(s)²] + E[W(s)]E[W(t)−W(s)] = s + 0 = s; ulangi argumen simetris bila t &lt; s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi untuk beberapa pasangan: Cov(W(2), W(5)) = 2; Cov(W(7), W(3)) = 3; Cov(W(4), W(4)) = 4 = Var(W(4)). Latihan: gunakan hasil ini untuk menghitung Cov(W(1) + W(4), W(3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan fungsi kovariansi proses Ornstein-Uhlenbeck (hanya disebut sebagai pembanding).</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan penguraian Bab 4B secara langsung untuk melahirkan identitas paling terkenal proses Wiener.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kovariansi sebagai max(s, t) atau hasil kali s·t.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>B. Koefisien korelasi antar dua titik waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan korelasi ρ(s, t) = √(min(s, t) / max(s, t)) dan menafsirkan bagaimana keterkaitan dua posisi meluruh seiring menjauhnya selisih waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus korelasi dari Cov(W(s), W(t)) / √(Var(W(s))Var(W(t)))</li>
    <li>Kasus s ≤ t: ρ(s, t) = √(s / t)</li>
    <li>Sifat tak negatif: dua posisi gerak Brown selalu berkorelasi positif</li>
    <li>Perilaku saat t → ∞ dengan s tetap: korelasi menuju 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 &lt; s ≤ t: ρ(W(s), W(t)) = s / √(st) = √(s / t) ∈ (0, 1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi waktu yang lebih kecil dengan waktu yang lebih besar, lalu tarik akar kuadrat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk s = 1 dan t = 4: ρ = √(1/4) = 0,5000. Untuk s = 4 dan t = 16: ρ = √(4/16) = 0,5000 (hanya bergantung pada rasio s/t!). Untuk s = 1 dan t = 100: ρ = 0,1000. Latihan: cari nilai t sehingga korelasi antara W(3) dan W(t) tepat sama dengan 0,25.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi proses dengan drift (nilainya tetap sama karena drift deterministik!).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab A dengan ukuran ketergantungan bebas skala.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap korelasi antara W(1) dan W(2) sama dengan korelasi antara W(10) dan W(11) (padahal √0,5 ≠ √(10/11)).</p>

  <p><strong>Sumber:</strong> Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). Introduction to Probability (ed. ke-2). Athena Scientific. ISBN 978-1-886529-23-6.</p>

  </details>

  <details>
  <summary><h3>C. Distribusi bersama dua waktu (W(s), W(t))</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan PDF bersama dua posisi berurutan s &lt; t sebagai hasil kali densitas posisi awal dan densitas kenaikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan aturan perkalian densitas f(x, y) = f_{W(s)}(x) · f_{W(t)−W(s)}(y − x)</li>
    <li>Bentuk eksplisit eksponensial gabungan</li>
    <li>Kecocokan penuh dengan densitas normal bivariat berparameter ρ = √(s/t)</li>
    <li>Pengecekan integral terhadap y mengembalikan densitas marjinal f_{W(s)}(x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 &lt; s &lt; t: f_{W(s), W(t)}(x, y) = [1 / (2π√(s(t−s)))] · exp(−x²/(2s) − (y−x)²/(2(t−s))).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menulis kerapatan bersama n waktu, cukup kalikan densitas awal di t₁ dengan n−1 densitas kenaikan berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk s = 1, t = 2: f(x, y) = (1/(2π)) exp(−x²/2 − (y−x)²/2). Pada (0, 0), nilainya adalah 1/(2π) ≈ 0,1592. Latihan: substitusikan x = 1, y = 1 untuk s = 1, t = 5 dan hitung nilai kerapatannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan daerah integrasi numerik dua dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan baku utama dalam menurunkan jembatan Brownian di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan dua densitas marjinal f_{W(s)}(x)·f_{W(t)}(y) seolah kedua posisi saling bebas.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>D. Posisi bersyarat ke belakang: pengantar singkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat sekilas apa yang terjadi pada distribusi W(s) ketika posisi masa depan W(t) = y diketahui (s &lt; t), sebagai jembatan ke jembatan Brownian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan arah maju (Bab 4C) dan arah mundur (s &lt; t)</li>
    <li>Rumus harapan bersyarat E[W(s) | W(t) = y] = (s/t) y (interpolasi linear!)</li>
    <li>Rumus varian bersyarat Var(W(s) | W(t) = y) = s(t−s)/t</li>
    <li>Nilai puncak ketidakpastian berada tepat di tengah s = t/2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 &lt; s &lt; t: W(s) | (W(t) = y) ~ N( (s/t) y , s(t−s)/t ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus regresi normal bivariat: E[X|Y=y] = ρ (σ_X/σ_Y) y dan Var(X|Y=y) = σ_X² (1 − ρ²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui W(10) = 20. Pada titik tengah s = 5, posisi W(5) memiliki harapan (5/10)×20 = 10,0 dan varian 5×5/10 = 2,5 (SD = 1,581). Perhatikan varian ini lebih kecil dari varian tanpa syarat 5,0! Latihan: hitung E[W(2) | W(10) = 20] dan Var(W(2) | W(10) = 20).</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian lengkap kasus terikat W(1) = 0 disediakan khusus pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan matriks kovariansi Bab 5A–C untuk memprediksi titik antara.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira harapan W(s) diberikan W(t)=y tetap bernilai 0 seperti tanpa syarat.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>E. Sifat Markov dan intuisi martingale sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara lugas mengapa proses Wiener bersifat tanpa ingatan sejarah (Markov) sekaligus berharapan konstan ke depan (martingale).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat Markov: distribusi W(t) diberikan riwayat hingga s hanya bergantung pada W(s)</li>
    <li>Sifat martingale posisi: E[W(t) | riwayat hingga s] = W(s)</li>
    <li>Sifat martingale kuadrat: E[W(t)² − t | riwayat hingga s] = W(s)² − s</li>
    <li>Tafsiran permainan adil dalam waktu kontinu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk s &lt; t: E[W(t) | W(s)] = W(s) dan E[W(t)² − t | W(s)] = W(s)² − s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan sifat martingale kuadrat, tulis W(t)² = (W(s) + Δ)² = W(s)² + 2W(s)Δ + Δ² lalu ambil harapan bersyarat sehingga suku silang hilang dan E[Δ²] = t−s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah saham ideal dimodelkan dengan gerak Brown standar dan saat ini (t=5) bernilai 10, maka ramalan terbaik untuk t=12 adalah tetap 10 (bukan 0). Sementara harapan nilai kuadrat E[W(12)² | W(5)=10] adalah 10² + (12−5) = 107. Latihan: hitung E[W(9)² | W(4) = −3].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema penghentian opsional Doob penuh (jenjang S2).</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan kedudukan teoretis proses Wiener dalam teori stokastik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung E[W(12)² | W(5)=10] sebagai 10² + 12 = 112 alih-alih 10² + (12−5) = 107.</p>

  <p><strong>Sumber:</strong> Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</p>

  </details>

  <details>
  <summary><h3>F. Verifikasi matriks kovariansi untuk tiga titik waktu atau lebih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penyusunan dan penggunaan matriks kovariansi serta varian kombinasi linear tiga atau lebih posisi gerak Brown.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks kovariansi Σ_{ij} = min(tᵢ, tⱼ) yang simetris dan definit positif</li>
    <li>Rumus varian kombinasi linear Var(∑ aᵢ W(tᵢ)) = ∑ aᵢ² tᵢ + 2∑_{i&lt;j} aᵢaⱼ min(tᵢ, tⱼ)</li>
    <li>Contoh integral Riemann sederhana ∫₀¹ W(t) dt (pengantar singkat)</li>
    <li>Cek silang dengan penguraian kenaikan bebas Bab 4B</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(a W(s) + b W(t)) = a² s + b² t + 2ab min(s, t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung varian kombinasi linear menggunakan dua cara (rumus kovariansi dan penguraian kenaikan bebas) sebagai verifikasi mandiri bebas salah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung Var(2W(1) + 3W(4)). Via kovariansi: 4(1) + 9(4) + 2(2)(3)(1) = 4 + 36 + 12 = 52. Via kenaikan: 2W(1) + 3(W(1)+Δ) = 5W(1) + 3Δ → 25(1) + 9(3) = 52. Cocok! Latihan: hitung Var(W(2) − 2W(5) + W(8)) dengan kedua metode.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulus stokastik Itô.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan keterampilan verifikasi silang yang kokoh.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 2 pada suku kovariansi 2ab min(s, t).</p>

  <p><strong>Sumber:</strong> Grimmett, G. R., &amp; Stirzaker, D. R. (2020). Probability and Random Processes (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Sifat Lintasan Kontinu namun Tak Terdiferensialkan</h2></summary>

<p><strong>Catatan:</strong> Bab keenam mengungkap paradoks geometris paling terkenal pada proses Wiener: lintasan partikel tidak pernah putus di satu pun titik waktu, namun bergerak begitu kasar dan berliku-liku sehingga hampir pasti tidak mempunyai garis singgung (turunan) di mana pun.</p>

  <details>
  <summary><h3>A. Perilaku rasio selisih ketika h mendekati nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara langsung mengapa kuosien beda (W(t+h) − W(t)) / h gagal konvergen dan justru meledak ragamnya saat h → 0⁺.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi kuosien beda Q(h) = (W(t+h) − W(t)) / h ~ N(0, 1/h)</li>
    <li>Simpangan baku Q(h) bernilai 1/√h yang menuju +∞ saat h → 0</li>
    <li>Bukti cepat P(|Q(h)| &gt; M) → 1 untuk setiap batas berhingga M &gt; 0</li>
    <li>Kontras terhadap fungsi mulus yang kemiringannya menuju bilangan tetap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk h &gt; 0: Q(h) = (W(t+h) − W(t)) / h ~ N(0, 1/h), sehingga P(|Q(h)| ≤ M) = 2Φ(M√h) − 1 → 0 saat h → 0⁺.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas atas peluang |Q(h)| ≤ M untuk nilai h yang makin kecil (0,01; 0,0001; 0,000001) untuk menyaksikan penyusutan peluang menuju nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ambang kemiringan M = 10: pada h = 1 → P(|Q|≤10) ≈ 1,0000; pada h = 0,01 → 2Φ(1)−1 = 0,6827; pada h = 0,0001 → 2Φ(0,1)−1 = 0,0797. Latihan: hitung h agar P(|Q(h)| ≤ 100) kurang dari 0,10.</p>

  <h4>Batas Cakupan</h4>
  <p>Ini adalah bukti tak terdiferensialkan di satu titik tetap t; teorema hampir pasti di semua titik sekaligus dicatat di Subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi syarat kontinuitas Bab 2D dengan konsekuensi kekasaran lokal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka pembagian dengan h kecil memperkecil fluktuasi karena pembilang W(t+h)−W(t) juga menuju 0.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>B. Analogi fraktal dan keserupaan diri di tiap perbesaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara visual mengapa memperbesar sepotong kecil lintasan gerak Brown tidak pernah membuat garisnya tampak lurus seperti kurva kalkulus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kurva mulus, perbesaran skala 100× membuatnya tampak seperti garis lurus</li>
    <li>Pada gerak Brown, memperbesar sumbu waktu c² kali menuntut perbesaran posisi c kali</li>
    <li>Kurva tetap tampak sama bergerigi pada setiap tingkat perbesaran</li>
    <li>Gagasan awal dimensi fraktal grafik gerak Brown (1,5) sebagai pengayaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses hasil pembesaran c⁻¹ W(c² t) memiliki distribusi yang tepat sama dengan W(t) untuk setiap c &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila memperbesar potongan grafik dari [0, 1] menjadi [0, 0,01], kalikan sumbu vertikal dengan 10 (bukan 100) agar profil kekasarannya tetap tampak serupa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil potongan lintasan di jendela Δt = 0,01. Simpangan baku normalnya √0,01 = 0,10. Jika diperbesar 10× pada sumbu vertikal dan 100× pada sumbu waktu, distribusi barunya kembali persis seperti gerak Brown pada [0, 1]. Latihan: tentukan faktor pembesar sumbu vertikal bila sumbu waktu diperkecil menjadi 1/25 kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung dimensi Hausdorff secara formal (materi lanjutan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani intuisi visual ke sifat invarian skala Bab 9A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira cukup memperbesar waktu dan posisi dengan faktor sama c sehingga grafik tampak mendatar vertikal.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>C. Gagasan bukti hampir pasti tak terdiferensialkan di mana pun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum ide Paley-Wiener-Zygmund bahwa dengan peluang 1, tidak ada satu pun titik t ≥ 0 tempat lintasan W(t) memiliki turunan berhingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa argumen titik tetap (Subbab A) saja belum otomatis mencakup semua titik tak tercacah</li>
    <li>Gagasan membandingkan tiga kenaikan berurutan di sekitar titik t</li>
    <li>Konklusi: himpunan titik mulus kosong secara hampir pasti</li>
    <li>Dampak langsung: kecepatan sesaat partikel Brown tidak terdefinisi secara klasik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P({ω ∈ Ω : ada t ≥ 0 sehingga W'(t, ω) ada dan berhingga}) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami struktur logika: bila sebuah titik t punya turunan berhingga ≤ M, ketiga kenaikan kecil berurutan di dekatnya harus semuanya sangat kecil secara serempak — kejadian yang peluang totalnya menyusut ke 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk satu titik uji, peluang tiga kenaikan berturut-turut masing-masing ≤ M·h adalah [P(|Δ| ≤ Mh)]³ yang meluruh seperti h^{3/2}, cukup cepat untuk menekan jumlah gabungan atas seluruh titik kisi menuju nol. Latihan: bandingkan laju peluruhan h^{3/2} terhadap h^{1/2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap Paley-Wiener-Zygmund dicatat secara ringkas tanpa penurunan teknis panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas kalkulus klasik sehingga pembaca memahami perlunya kalkulus stokastik di S2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira karena lintasan kontinu, setidaknya sebagian besar titik pasti memiliki turunan.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>D. Keteraturan Hölder dan perbandingan dengan fungsi Lipschitz</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan ukuran kehalusan menengah antara kontinu biasa dan terdiferensialkan untuk menempatkan gerak Brown secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi Lipschitz memiliki eksponen α = 1</li>
    <li>Gerak Brown lokal bersifat α-Hölder kontinu untuk setiap α &lt; 1/2</li>
    <li>Gagal bersifat α-Hölder untuk α ≥ 1/2</li>
    <li>Hubungan langsung eksponen 1/2 dengan simpangan baku √h</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara kasar |W(t+h) − W(t)| ≈ O(h^{α}) untuk setiap α &lt; 1/2, namun tidak berlaku untuk α &gt; 1/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan eksponen 1/2 sebagai ambang kritis kehalusan gerak Brown di seluruh literatur probabilitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah kurva memenuhi |f(t+h)−f(t)| ≤ C·h^{0,4}, gerak Brown pada selang terbatas memenuhi pola ini secara lokal; namun ia gagal memenuhi batas C·h^{0,6}. Latihan: urutkan fungsi mulus C¹, fungsi Lipschitz, gerak Brown, dan fungsi tangga melompat dari paling halus ke paling kasar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan hukum logaritma terulang (LIL) secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi matematis yang mulus menuju variasi kuadrat di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan batas α &lt; 1/2 dengan α ≤ 1/2 (kasus tepat 1/2 juga gagal!).</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>E. Implikasi pemodelan bagi fisika dan keuangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menarik konsekuensi praktis dari kekasaran lintasan: tidak adanya kecepatan klasik partikel serta gagalnya kaidah rantai kalkulus biasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan kecepatan fisik partikel nyata vs model ideal Wiener</li>
    <li>Alasan model gerak Brown dipakai untuk posisi makroskopis skala waktu agak besar</li>
    <li>Mengapa dalam keuangan strategi perdagangan tak dapat bergantung pada 'turunan harga'</li>
    <li>Pengantar motivasi diperlukannya teori kalkulus stokastik di S2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada selang sangat pendek Δt → 0, laju perubahan rata-rata ΔW/Δt berskala 1/√Δt sehingga tidak mewakili kecepatan fisik sesaat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menerapkan gerak Brown ke data nyata, selalu nyatakan batas skala waktu minimum di mana asumsi tumbukan acak independen berlaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam fisika, kecepatan sesaat partikel mikroskopis memang berhingga (model Ornstein-Uhlenbeck untuk kecepatan), namun pada selang observasi lebih besar dari waktu relaksasi, posisinya terhampiri sangat baik oleh proses Wiener. Latihan: sebutkan satu alasan praktis mengapa harga saham harian sering dimodelkan dengan lintasan kasar tanpa turunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model Langevin atau Ornstein-Uhlenbeck secara analitik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 sebelum mengukur panjang total dan variasi kuadrat lintasan di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan turunan biasa dW/dt seolah merupakan peubah acak normal berhingga.</p>

  <p><strong>Sumber:</strong> Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Variasi Total Tak Hingga dan Variasi Kuadrat</h2></summary>

<p><strong>Catatan:</strong> Bab ketujuh mengukur seberapa panjang dan seberapa berfluktuasi lintasan gerak Brown pada suatu selang [0, t]. Hasil mengejutkan yang diperoleh: panjang lintasan (variasi total) hampir pasti tak hingga, sedangkan jumlah kuadrat perpindahan (variasi kuadrat) tepat konvergen ke bilangan pasti t.</p>

  <details>
  <summary><h3>A. Definisi variasi total dan mengapa panjang lintasan tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung harapan jumlah nilai mutlak perpindahan ∑ |W(tᵢ) − W(t_{i−1})| saat partisi diperhalus dan menunjukkan nilainya meledak menuju +∞.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi partisi 0 = t₀ &lt; t₁ &lt; … &lt; tₙ = t</li>
    <li>Harapan satu suku E[|ΔWᵢ|] = √(2Δtᵢ/π)</li>
    <li>Jumlah harapan untuk partisi seragam Δt = t/n bernilai √(2tn/π)</li>
    <li>Ledakan menuju +∞ saat n → ∞</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk partisi seragam n bagian di [0, t]: E[Vₙ⁽¹⁾] = ∑ᵢ₌₁ⁿ E[|ΔWᵢ|] = √(2 t / π) · √n → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi Δt = t/n ke rumus E[|W(Δt)|] = √(2Δt/π), lalu kalikan dengan jumlah potongan n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada [0, 1], perkiraan harapan panjang lintasan adalah √(2n/π): untuk n = 10 nilainya 2,52; untuk n = 100 nilainya 7,98; untuk n = 10.000 nilainya 79,79. Semakin rapat pengamatan, semakin panjang jalurnya! Latihan: hitung harapan variasi total pada [0, 4] untuk n = 400.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti hampir pasti variasi total tak hingga diringkas sebagai akibat dari variasi kuadrat positif di Subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus E[|W(t)|] dari Bab 3D secara langsung.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka karena selang [0, 1] terbatas, panjang kurva gerak Brown di dalamnya juga pasti terbatas.</p>

  <p><strong>Sumber:</strong> Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</p>

  </details>

  <details>
  <summary><h3>B. Definisi variasi kuadrat pada partisi [0, t]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan jumlah kuadrat kenaikan Qₙ = ∑ᵢ₌₁ⁿ (W(tᵢ) − W(t_{i−1}))² dan menghitung nilai harapannya yang tepat sama dengan t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Qₙ = ∑ (ΔWᵢ)²</li>
    <li>Harapan satu suku E[(ΔWᵢ)²] = Δtᵢ = tᵢ − t_{i−1}</li>
    <li>Hasil penjumlahan teleskopik E[Qₙ] = ∑ Δtᵢ = t</li>
    <li>Sifat bebas dari seberapa halus partisi n dipilih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap partisi 0 = t₀ &lt; t₁ &lt; … &lt; tₙ = t: E[Qₙ] = E[∑ᵢ₌₁ⁿ (W(tᵢ) − W(t_{i−1}))²] = t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta bahwa seluruh ΔWᵢ bersebaran N(0, Δtᵢ), sehingga E[(ΔWᵢ)²] = Var(ΔWᵢ) = Δtᵢ, lalu jumlahkan panjang semua subselang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada [0, 5], baik Anda membagi selang menjadi 5 potongan (panjang 1), 50 potongan (panjang 0,1), maupun 5.000 potongan (panjang 0,001), nilai harapan variasi kuadrat E[Qₙ] selalu tepat 5,0000. Latihan: hitung E[Qₙ] untuk partisi tak seragam {0; 0,5; 2; 3,5; 7}.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum membahas proses variasi kuadrat [W, W]_t untuk semimartingale umum.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan perbedaan tajam antara pangkat 1 (meledak) dan pangkat 2 (konstan).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira E[Qₙ] mengecil menuju 0 karena setiap suku (ΔWᵢ)² sangat kecil.</p>

  <p><strong>Sumber:</strong> Grimmett, G. R., &amp; Stirzaker, D. R. (2020). Probability and Random Processes (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1.</p>

  </details>

  <details>
  <summary><h3>C. Konvergensi kuadrat rata-rata (L²) menuju t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung varian dari Qₙ untuk membuktikan Var(Qₙ) → 0 ketika ukuran partisi maksimum menuju nol, sehingga variasi kuadrat konvergen ke bilangan pasti t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan Var((ΔWᵢ)²) = E[ΔWᵢ⁴] − (E[ΔWᵢ²])² = 3Δtᵢ² − Δtᵢ² = 2Δtᵢ²</li>
    <li>Aditivitas varian karena kenaikan saling bebas</li>
    <li>Hasil partisi seragam: Var(Qₙ) = 2 ∑ (t/n)² = 2t² / n → 0</li>
    <li>Kesimpulan: Qₙ → t dalam L² (dan dalam peluang)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk partisi seragam n bagian di [0, t]: Var(Qₙ) = 2 t² / n → 0 saat n → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta bahwa simpangan baku Qₙ adalah √(2/n) · t; untuk memperkecil ketidakpastian 10 kali, naikkan n sebanyak 100 kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada [0, 1]: untuk n = 10, Var(Q₁₀) = 0,2000 (SD = 0,447); untuk n = 200, Var(Q₂₀₀) = 0,0100 (SD = 0,100); untuk n = 20.000, Var(Q₂₀₀₀₀) = 0,0001 (SD = 0,010). Latihan: hitung nilai n minimum agar SD(Qₙ) ≤ 0,05 pada selang [0, 2].</p>

  <h4>Batas Cakupan</h4>
  <p>Konvergensi hampir pasti di sepanjang partisi diadik dicatat sebagai fakta pengayaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi puncak komputasi Bab 7 dan memakai rumus E[W(t)⁴] = 3t² dari Bab 3D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira varian (ΔWᵢ)² bernilai Δtᵢ² alih-alih 2Δtᵢ² karena lupa faktor kurtosis 3 pada distribusi normal.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>D. Aturan heuristik (dW)² = dt sebagai jembatan ke S2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara hati-hati makna aturan terkenal (dW)² ≈ dt sebagai singkatan dari konvergensi variasi kuadrat Qₙ → t, bukan persamaan aljabar titik demi titik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa (dW)² bernilai sebanding dt sementara dt² dan dW·dt lenyap lebih cepat</li>
    <li>Variasi pangkat tiga ∑ |ΔWᵢ|³ → 0 dalam L²</li>
    <li>Kegunaan heuristik ini dalam memahami mengapa muncul suku kedua ½ f''(x) dt di kalkulus lanjutan</li>
    <li>Penegasan batas: tidak dipakai untuk menurunkan teori Itô penuh di Buku 28</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variasi kubik: E[∑ |ΔWᵢ|³] = O(n^{−1/2}) → 0 saat n → ∞, sehingga pangkat ≥ 3 tidak menyumbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel skala orde: Δt → orde 1; ΔW → orde 1/2; (ΔW)² → orde 1 (selamat!); ΔW·Δt → orde 3/2 (lenyap); (Δt)² → orde 2 (lenyap).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada [0, 1] dengan n = 10.000 (Δt = 0,0001): Δt = 10⁻⁴, ΔW ≈ 10⁻², (ΔW)² ≈ 10⁻⁴ (jumlah 10.000 suku ≈ 1), sedangkan ΔW·Δt ≈ 10⁻⁶ (jumlah ≈ 0,01) dan (Δt)² = 10⁻⁸ (jumlah = 0,0001). Latihan: urutkan besar orde kelima suku tersebut untuk Δt = 10⁻⁶.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus Itô ataupun persamaan diferensial stokastik.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi bekal intuisi emas bagi mahasiswa S1 yang kelak mengambil kalkulus stokastik S2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira (dW)² = dt bermakna setiap kenaikan tunggal ΔW persis sama dengan √Δt (yang benar hanya variansi dan jumlah kuadratnya!).</p>

  <p><strong>Sumber:</strong> Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan estimasi parameter volatilitas dari variasi kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan fakta Qₙ → σ² t untuk gerak Brown berskala σW(t) dalam menaksir besarnya fluktuasi σ secara intuitif dari data diskrit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk X(t) = σW(t), variasi kuadrat konvergen ke σ² t</li>
    <li>Penaksir sederhana σ̂² = (1/t) ∑ (X(tᵢ) − X(t_{i−1}))²</li>
    <li>Mengapa frekuensi pengamatan tinggi mempertajam taksiran volatilitas (namun tidak drift!)</li>
    <li>Catatan keterbatasan: derau mikrostruktur di data keuangan nyata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X(t) = σ W(t), maka ∑ᵢ₌₁ⁿ (X(tᵢ) − X(t_{i−1}))² → σ² t saat n → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan kuadrat seluruh perubahan berurutan di selang [0, t], lalu bagi dengan total waktu t untuk memperoleh taksiran σ², dan tarik akar untuk σ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selama t = 1 hari (4 interval Δt = 0,25), perubahan posisi tercatat: +0,8; −0,6; +1,0; −0,4. Jumlah kuadrat = 0,64 + 0,36 + 1,00 + 0,16 = 2,16. Karena t = 1, taksiran σ² = 2,16 dan σ = √2,16 = 1,470. Latihan: hitung ulang taksiran σ jika keempat selisih tersebut terjadi selama t = 4 hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Inferensi statistik formal (selang kepercayaan χ²) tetap menjadi ranah Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menghubungkan teori variasi langsung ke model berskala Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaksir drift μ dengan cara serupa dan mengira akurasinya juga membaik tanpa batas saat n diperbanyak.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Proses Wiener dengan Geseran (Drift) dan Skala</h2></summary>

<p><strong>Catatan:</strong> Bab kedelapan memperluas gerak Brown standar W(t) menjadi keluarga linier X(t) = x₀ + μt + σW(t). Penambahan titik awal x₀, kecenderungan arah deterministik μ, dan faktor volatilitas σ membuka jalan luas bagi pemodelan fisika berarus maupun fluktuasi harga sederhana.</p>

  <details>
  <summary><h3>A. Definisi proses Brownian dengan drift X(t) = x₀ + μt + σW(t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun sifat distribusi satu waktu dan kenaikan dari transformasi afin gerak Brown standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti fisis ketiga parameter: titik awal x₀, drift μ, volatilitas σ &gt; 0</li>
    <li>Distribusi posisi: X(t) ~ N(x₀ + μt, σ²t)</li>
    <li>Distribusi kenaikan: X(t) − X(s) ~ N(μ(t−s), σ²(t−s))</li>
    <li>Kovariansi tetap σ² min(s, t) (drift tidak memengaruhi kovariansi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>X(t) = x₀ + μt + σW(t) memiliki E[X(t)] = x₀ + μt, Var(X(t)) = σ²t, dan Cov(X(s), X(t)) = σ² min(s, t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa soal berparameter (x₀, μ, σ), tentukan ketiga nilai tersebut terlebih dahulu dan ubah kembali ke W(t) = (X(t) − x₀ − μt)/σ saat perlu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah proses dimulai dari x₀ = 10 dengan drift μ = 2/hari dan volatilitas σ = 3/√hari. Pada t = 4 hari: E[X(4)] = 10 + 2(4) = 18, Var(X(4)) = 9×4 = 36, dan SD(X(4)) = 6. Peluang X(4) &gt; 24 adalah 1 − Φ((24−18)/6) = 1 − Φ(1) = 0,1587. Latihan: hitung E, Var, dan Cov(X(2), X(5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke drift μ(t, X(t)) yang bergantung pada posisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi seluruh rumus posisi Bab 3 dan kenaikan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira varian X(t) adalah σt alih-alih σ²t saat menskalakan gerak Brown standar dengan σ.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>B. Posisi bersyarat dan proyeksi masa depan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung distribusi posisi X(t) diberikan nilai saat ini X(s) = x untuk proses ber-drift maupun berskala.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis ulang X(t) = X(s) + μ(t−s) + σ(W(t)−W(s))</li>
    <li>Distribusi bersyarat N(x + μ(t−s), σ²(t−s))</li>
    <li>Dominasi drift μt dibanding fluktuasi σ√t saat t sangat besar</li>
    <li>Dominasi fluktuasi σ√t dibanding drift μt saat t sangat kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 &lt; s &lt; t: X(t) | (X(s) = x) ~ N(x + μ(t−s), σ²(t−s)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan μ·Δt pada nilai awal x untuk mean, dan gunakan σ√Δt sebagai simpangan baku baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X(t) = 100 + 0,5t + 2W(t), diketahui X(3) = 104. Distribusi X(7) | X(3)=104 adalah N(104 + 0,5×4, 4×4) = N(106, 16) dengan SD = 4. Peluang X(7) &lt; 100 adalah Φ((100−106)/4) = Φ(−1,5) = 0,0668. Latihan: hitung rasio |μt|/(σ√t) pada t = 0,25 dan t = 100 untuk μ=0,5 dan σ=2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus peluang tembus untuk proses ber-drift secara penuh (dikenalkan ringkas di Bab 12E).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan sifat Markov Bab 4C dan 5E pada model umum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan kembali nilai awal x₀ pada saat menghitung prediksi maju dari posisi terkini X(s) = x.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan dominasi drift versus volatilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis waktu karakteristik t* = (σ/μ)² tempat besarnya pergeseran deterministik |μt| menyamai besarnya simpangan acak σ√t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala waktu pendek (t ≪ t*): lintasan tampak hampir simetris seperti gerak Brown tanpa drift</li>
    <li>Skala waktu panjang (t ≫ t*): tren garis lurus μt mendominasi secara visual</li>
    <li>Perhitungan t* = (σ/μ)²</li>
    <li>Implikasi pada peluang X(t) tetap bernilai negatif meski μ &gt; 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio sinyal terhadap derau (signal-to-noise ratio) adalah SNR(t) = (μt) / (σ√t) = (μ/σ) √t. Nilai |SNR| = 1 dicapai saat t* = (σ/μ)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengetahui apakah tren μ sudah terlihat jelas di jangka waktu t, hitung z = (μ/σ)√t dan baca peluang P(X(t) &gt; x₀) = Φ(z).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk μ = 0,5 dan σ = 2: t* = (2/0,5)² = 16 satuan waktu. Pada t = 1, peluang rugi (X(1) &lt; x₀) masih Φ(−0,25) = 0,4013. Pada t = 64, SNR = 2,00 sehingga peluang rugi turun drastis ke Φ(−2) = 0,0228. Latihan: hitung waktu t agar peluang X(t) &gt; x₀ mencapai 95%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengaitkan dengan uji hipotesis drift statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kuantitatif mengapa pengamatan jangka pendek tampak penuh derau acak.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap drift positif kecil selalu menjamin peluang untung tinggi dalam jangka sangat pendek.</p>

  <p><strong>Sumber:</strong> Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). Introduction to Probability (ed. ke-2). Athena Scientific. ISBN 978-1-886529-23-6.</p>

  </details>

  <details>
  <summary><h3>D. Kenaikan stasioner dan variansi penjumlahan antar selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung distribusi perubahan total serta korelasi antara dua posisi X(s) dan X(t) untuk proses ber-drift.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Drift meniadakan diri dalam kovariansi: Cov(X(s), X(t)) = σ² min(s, t)</li>
    <li>Korelasi ρ(X(s), X(t)) = √(s/t) tetap sama seperti gerak Brown standar!</li>
    <li>Nilai P(X(t) − X(s) &gt; c) dengan pembakuan (c − μ(t−s))/(σ√(t−s))</li>
    <li>Evaluasi selisih dua proyeksi waktu berbeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 &lt; s ≤ t: ρ(X(s), X(t)) = √(s / t), tidak bergantung pada x₀, μ, maupun σ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menghitung korelasi posisi dua waktu, abaikan x₀, μ, dan σ lalu langsung hitung √(s/t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X(t) = 50 + 3t + 4W(t), korelasi antara X(4) dan X(9) tetap √(4/9) = 0,6667. Peluang perubahan antara t=4 dan t=9 melampaui 20 adalah 1 − Φ((20 − 3×5)/(4×√5)) = 1 − Φ(0,559) = 0,2881. Latihan: buktikan secara aljabar mengapa μ tidak masuk ke Cov(X(s), X(t)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke proses dengan korelasi eksponensial (Ornstein-Uhlenbeck).</p>

  <h4>Keterkaitan</h4>
  <p>Mengukuhkan kembali hasil Bab 5B dengan sifat invarian translasi kovariansi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung korelasi dengan memasukkan nilai μt ke pembilang atau penyebut.</p>

  <p><strong>Sumber:</strong> Grimmett, G. R., &amp; Stirzaker, D. R. (2020). Probability and Random Processes (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1.</p>

  </details>

  <details>
  <summary><h3>E. Jembatan Brownian dari proses ber-drift (catatan awal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan hasil unik bahwa ketika X(t) = μt + σW(t) dikondisikan pada nilai akhir X(T) = y, parameter drift μ hilang sama sekali dari distribusi bersyarat!</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti ringkas melalui penyederhanaan rasio densitas bersama</li>
    <li>Harapan bersyarat tetap berupa interpolasi linear (s/T)·y</li>
    <li>Varian bersyarat σ² s(T−s)/T bergantung pada σ namun bebas dari μ</li>
    <li>Intuisi: bila titik awal dan akhir dikunci, lintasan di antara hanya ditentukan volatilitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 &lt; s &lt; T: X(s) | (X(T) = y) ~ N( (s/T) y , σ² s(T−s)/T ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus interpolasi linear yang sama seperti Bab 5D namun kalikan variannya dengan σ².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X(t) = 2t + 3W(t), diketahui X(10) = 30. Di s = 4, posisi X(4) berharapan (4/10)×30 = 12,0 (bukan 8!) dan varian 9×4×6/10 = 21,6 (SD = 4,648). Latihan: hitung ulang bila μ diganti menjadi −5.</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian lengkap bentuk jembatan Brownian dibahas di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5D dan Bab 8A menuju konsep jembatan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan suku μs ke harapan bersyarat sehingga menggeser garis interpolasi dari titik awal dan akhir.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>F. Verifikasi satuan fisik dan contoh fisika/keuangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan pencantuman satuan baku pada μ dan σ agar rumus x₀ + μt + σW(t) selalu konsisten secara dimensional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan x₀ adalah [panjang] atau [Rp]</li>
    <li>Satuan drift μ adalah [satuan posisi / waktu]</li>
    <li>Satuan volatilitas σ adalah [satuan posisi / √waktu]</li>
    <li>Konversi parameter saat satuan waktu diubah dari hari ke tahun</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika waktu diubah t_tahun = t_hari / 252, maka μ_tahun = 252 · μ_hari dan σ_tahun = √252 · σ_hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mengubah skala satuan waktu sebesar faktor k, kalikan μ dengan k tetapi kalikan σ dengan √k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Harga indeks memiliki drift harian μ = 0,05 poin/hari dan volatilitas harian σ = 1,2 poin/√hari. Untuk setahun (252 hari bursa): μ_tahun = 252×0,05 = 12,60 poin/tahun dan σ_tahun = 1,2×√252 = 19,05 poin/√tahun. Latihan: konversi μ = 12/jam dan σ = 6/√jam ke satuan per menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada gerak Brown aritmetika; versi geometrik dibahas di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan mempersiapkan kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan σ dengan 252 alih-alih √252 saat mengubah volatilitas harian menjadi tahunan.</p>

  <p><strong>Sumber:</strong> Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). Introduction to Probability (ed. ke-2). Athena Scientific. ISBN 978-1-886529-23-6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sifat Invarian Skala, Simetri, dan Pembalikan Waktu</h2></summary>

<p><strong>Catatan:</strong> Bab kesembilan mengagumi simetri aljabar yang terkandung di dalam proses Wiener standar. Empat transformasi terkenal — refleksi, pergeseran waktu, penskalaan parabolik, dan inversi waktu t·W(1/t) — masing-masing menghasilkan kembali proses Wiener standar baru.</p>

  <details>
  <summary><h3>A. Penskalaan Brownian (keserupaan diri)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk sebarang konstanta c &gt; 0, proses B(t) = c⁻¹ W(c² t) tetap merupakan proses Wiener standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan nilai awal B(0) = 0</li>
    <li>Pemeriksaan varian: Var(c⁻¹ W(c²t)) = c⁻² · c²t = t</li>
    <li>Pemeriksaan kovariansi: c⁻² min(c²s, c²t) = min(s, t)</li>
    <li>Penerapan mengubah jendela [0, T] menjadi jendela baku [0, 1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap c &gt; 0: { c⁻¹ W(c² t) : t ≥ 0 } memiliki distribusi sama dengan { W(t) : t ≥ 0 }.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mereduksi masalah pada selang [0, T] ke selang satuan [0, 1], pilih c = √T sehingga W(t) = √T · B(t/T).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menganalisis nilai maksimum gerak Brown pada [0, 9], tulis M(9) = max_{0≤t≤9} W(t) = 3 · max_{0≤u≤1} B(u) = 3 M(1). Maka median M(9) tepat 3 kali median M(1)! Latihan: tunjukkan distribusi max_{0≤t≤16} W(t) / 4 sama dengan max_{0≤t≤1} W(t).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan sebaran eksplisit maksimum sebelum Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan bukti aljabar bagi intuisi fraktal Bab 6B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis transformasi skala sebagai c⁻¹ W(ct) sehingga variannya menjadi t/c (bukan t).</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>B. Refleksi tanda dan pergeseran titik awal waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan sifat invarian di bawah pencerminan tanda −W(t) dan pergeseran waktu W(t₀ + t) − W(t₀) untuk setiap t₀ ≥ 0 tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Refleksi: X(t) = −W(t) tetap N(0, t) dengan kovariansi min(s, t)</li>
    <li>Pergeseran waktu: Y(t) = W(t₀ + t) − W(t₀) bebas dari riwayat sebelum t₀</li>
    <li>Makna fisis: memulai pengamatan pada waktu berapa pun terasa sama</li>
    <li>Pemanfaatan refleksi untuk mengubah batas bawah −a menjadi batas atas +a</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(min_{0≤t≤T} W(t) ≤ −a) = P(max_{0≤t≤T} W(t) ≥ a) untuk setiap a &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali menemui masalah mencapai batas negatif −a, langsung cerminkan lintasan menjadi −W(t) dan ubah ke masalah mencapai batas positif +a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang partikel pernah menyentuh lantai −5 sebelum t = 4 tepat sama dengan peluang pernah menyentuh langit-langit +5 sebelum t = 4. Selain itu, Y(t) = W(10+t) − W(10) bebas sepenuhnya dari W(10). Latihan: gunakan pergeseran waktu untuk menghitung P(W(15) − W(10) &gt; 2 dan W(10) &lt; 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat Markov kuat (pergeseran pada waktu henti acak τ) dibahas secara intuitif di Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan kembali uji aksioma Bab 2F untuk kegunaan praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pergeseran W(t₀ + t) tanpa mengurangkan W(t₀) tetap merupakan proses Wiener standar.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>C. Inversi waktu t·W(1/t) sebagai proses Wiener baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan sifat mengejutkan bahwa X(t) = t · W(1/t) untuk t &gt; 0 dan X(0) = 0 kembali merupakan proses Wiener standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan mean 0 dan sifat proses Gaussian</li>
    <li>Perhitungan kovariansi: st · min(1/s, 1/t) = st / max(s, t) = min(s, t)</li>
    <li>Konsekuensi menakjubkan: perilaku lokal di t → 0⁺ identik dengan perilaku jangka panjang u → ∞!</li>
    <li>Implikasi: lim_{u→∞} W(u)/u = 0 hampir pasti dari kontinuitas X(t) di t = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>X(t) = t W(1/t) (t &gt; 0), X(0) = 0 memiliki Cov(X(s), X(t)) = s t min(1/s, 1/t) = min(s, t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas s·t / max(s, t) = min(s, t) sebagai cek cepat pembuktian kovariansi inversi waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena X(t) kontinu di t = 0 (dengan X(0) = 0), saat t → 0⁺ kita memperoleh lim_{t→0⁺} t W(1/t) = 0. Mengganti u = 1/t memberi hukum bilangan besar gerak Brown: lim_{u→∞} W(u)/u = 0 hampir pasti! Latihan: verifikasi Cov(X(2), X(5)) = 2 secara langsung dari rumus inversi waktu.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian detail kontinuitas tepat di titik 0 memakai sifat hukum 0-1 Blumenthal hanya dicatat ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan kovariansi min(s, t) Bab 5A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira X(t) = W(1/t) saja tanpa faktor pengali t tetap merupakan proses Wiener.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>D. Pembalikan waktu pada jendela berhingga [0, T]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis transformasi Z(t) = W(T) − W(T − t) untuk 0 ≤ t ≤ T dan membuktikan ia memiliki hukum yang sama dengan gerak Brown standar di [0, T].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan Z(0) = 0 dan Z(T) = W(T)</li>
    <li>Pemeriksaan kenaikan: Z(t) − Z(s) = W(T−s) − W(T−t) ~ N(0, t−s)</li>
    <li>Independensi kenaikan akibat urutan selang terbalik yang tetap saling lepas</li>
    <li>Kegunaan saat melihat gerak Brown dari titik akhir mundur ke awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk T &gt; 0 tetap dan 0 ≤ t ≤ T: Z(t) = W(T) − W(T − t) adalah proses Wiener standar di [0, T].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan dengan mengecek kovariansi: Cov(W(T)−W(T−s), W(T)−W(T−t)) = T − (T−t) − (T−s) + min(T−s, T−t) = min(s, t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada T = 10, hitung Cov(Z(3), Z(7)) = Cov(W(10)−W(7), W(10)−W(3)) = 10 − 3 − 7 + 3 = 3 = min(3, 7). Artinya lintasan yang dibaca mundur dari t=10 ke t=0 tetap berhukum gerak Brown standar. Latihan: hitung P(Z(4) &gt; 2) dan bandingkan dengan P(W(4) &gt; 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada horizon waktu berhingga T tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi himpunan transformasi invarian Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menganggap W(T − t) saja (tanpa dikurangkan dari W(T)) memiliki nilai awal 0.</p>

  <p><strong>Sumber:</strong> Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</p>

  </details>

  <details>
  <summary><h3>E. Hukum bilangan besar untuk gerak Brown W(t)/t → 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan perilaku jangka panjang gerak Brown dengan membandingkan pertumbuhan rata-rata terhadap waktu dan mengaitkannya ke hukum nol-satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti L²: Var(W(t)/t) = t / t² = 1/t → 0 saat t → ∞</li>
    <li>Bukti hampir pasti melalui inversi waktu Bab 9C</li>
    <li>Arti praktis: posisi jangka panjang jauh lebih kecil dibanding laju linear t</li>
    <li>Kontras terhadap proses dengan drift: X(t)/t → μ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk proses dengan drift X(t) = x₀ + μt + σW(t): lim_{t→∞} X(t)/t = μ hampir pasti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memperkirakan apakah drift rata-rata terlihat pada rentang panjang t, hitung SD(X(t)/t) = σ/√t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X(t) = 10 + 0,5t + 2W(t): rata-rata laju X(t)/t mendekati 0,50 dengan simpangan baku 2/√t. Pada t = 4, SD = 1,00 (masih kabur); pada t = 100, SD = 0,20; pada t = 10.000, SD = 0,02 (sangat tajam). Latihan: tentukan nilai t agar P(|W(t)/t| ≤ 0,1) ≥ 0,95.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan hukum logaritma terulang limsup W(t)/√(2t ln ln t) = 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dengan pemahaman menyeluruh sifat jangka panjang sebelum berpindah ke batas jalan acak di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira W(t)/√t juga menuju 0 (faktanya W(t)/√t tetap bersebaran N(0,1) untuk setiap t &gt; 0!).</p>

  <p><strong>Sumber:</strong> Grimmett, G. R., &amp; Stirzaker, D. R. (2020). Probability and Random Processes (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Gerak Brown sebagai Batas Jalan Acak Simetris</h2></summary>

<p><strong>Catatan:</strong> Bab kesepuluh membangun jembatan kokoh antara dunia diskrit (jalan acak simetris yang dikenal mahasiswa sejak awal) dengan dunia kontinu (proses Wiener). Melalui penskalaan waktu n dan ruang √n, pembaca menyaksikan langsung munculnya aksioma gerak Brown dari teorema limit pusat.</p>

  <details>
  <summary><h3>A. Jalan acak simetris dan varian langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan jalan acak simetris Sₙ = ∑ᵢ₌₁ⁿ Xᵢ dengan Xᵢ ∈ {−1, +1} berpeluang 1/2 dan menghitung momen serta kenaikan bebasnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah diskrit Xᵢ = +1 (kanan) atau −1 (kiri) berpeluang sama 0,5</li>
    <li>Harapan E[Sₙ] = 0 dan varian Var(Sₙ) = n</li>
    <li>Kenaikan pada selang indeks tak beririsan saling bebas</li>
    <li>Persamaan lintasan linear sepotong-sepotong</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S₀ = 0, Sₙ = ∑ᵢ₌₁ⁿ Xᵢ, dengan P(Xᵢ = 1) = P(Xᵢ = −1) = 1/2. Diperoleh E[Sₙ] = 0 dan Var(Sₙ) = n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah eksplorasi: hitung E[Sₙ], Var(Sₙ), dan Cov(S_m, S_n) = min(m, n) untuk mengamati kemiripannya yang mencolok dengan gerak Brown.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk jalan acak simetris, Cov(S_3, S_7) = Var(S_3) = 3 = min(3, 7). Persamaan yang tepat sama dengan Cov(W(3), W(7)) = 3! Latihan: hitung peluang S_4 = 0 dan S_4 = 2 secara kombinatorik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke jalan acak tak simetris (menuju drift di Subbab E).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali rumpun diskrit ke proses Wiener kontinu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap varian jalan acak 1 langkah bernilai 0,5 padahal nilainya adalah E[Xᵢ²] = 1.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>B. Penskalaan parabolik Wₙ(t) = S_{⌊nt⌋} / √n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana mempercepat langkah sebanyak n kali per satuan waktu sambil memperkecil panjang langkah sebesar 1/√n menjaga varian tetap tepat t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi proses terskala Wₙ(t) = S_{⌊nt⌋} / √n</li>
    <li>Harapan 0 dan varian ⌊nt⌋ / n → t saat n → ∞</li>
    <li>Mengapa pembagi harus √n bukan n (bila n, proses kolaps ke 0!)</li>
    <li>Pengamatan konvergensi distribusi di t tetap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wₙ(t) = S_{⌊nt⌋} / √n memiliki E[Wₙ(t)] = 0 dan Var(Wₙ(t)) = ⌊nt⌋ / n → t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa batas tiga pilihan pembagi: pembagi n^{1/2} → konvergen ke N(0, t); pembagi n → menuju 0; pembagi n^{1/4} → meledak tak hingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan tiap detik dilakukan n = 100 langkah kecil sebesar ±1/√100 = ±0,1. Setelah t = 4 detik (400 langkah), varian posisinya 400 × 0,01 = 4,00 (SD = 2,00). Jika langkah diperkecil ke ±1/100 (pembagi n), varian merosot ke 400 × 0,0001 = 0,04 → 0. Latihan: tentukan panjang langkah Δx untuk selang waktu Δt = 0,0025.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrik Skorohod atau topologi seragam pada C([0,1]) secara formal.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi penurunan paling intuitif dari aksioma normalitas dan varian t pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi S_{⌊nt⌋} dengan n alih-alih √n saat membentuk proses terskala.</p>

  <p><strong>Sumber:</strong> Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan teorema limit pusat pada satu dan banyak waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana teorema limit pusat membawa distribusi posisi Wₙ(t) ke N(0,t) dan membawa seluruh kenaikan berurutan ke peubah normal bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk t tetap, Wₙ(t) = (S_{⌊nt⌋}/√⌊nt⌋) · √(⌊nt⌋/n) → N(0, t)</li>
    <li>Kenaikan ΔWₙ = (S_{⌊nt⌋} − S_{⌊ns⌋}) / √n → N(0, t−s)</li>
    <li>Independensi kenaikan terwarisi langsung dari langkah Xᵢ bebas</li>
    <li>Konvergensi distribusi hingga (finite-dimensional distributions)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 ≤ t₁ &lt; t₂ &lt; … &lt; tₖ, vektor (Wₙ(t₁), …, Wₙ(tₖ)) → (W(t₁), …, W(tₖ)) dalam distribusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta independensi kenaikan diskrit: setiap selang [t_{i−1}, tᵢ] melibatkan himpunan langkah Xⱼ terpisah yang masing-masing memenuhi teorema limit pusat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 100 dan t = 1, peluang W₁₀₀(1) ≤ 1 setara P(S₁₀₀ ≤ 10) = P(banyak langkah +1 ≤ 55) untuk Bin(100; 0,5). Hampiran normal N(0,1) memberi Φ(1,0) = 0,8413. Latihan: hitung pendekatan untuk P(W₄₀₀(1) &gt; 0,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian keketatan (tightness) untuk prinsip invariansi Donsker hanya disebut sebagai nama teorema lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan teorema limit pusat dari rumpun sebelumnya secara konkret.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira konvergensi satu waktu saja otomatis membuktikan konvergensi lintasan kontinu.</p>

  <p><strong>Sumber:</strong> Grimmett, G. R., &amp; Stirzaker, D. R. (2020). Probability and Random Processes (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1.</p>

  </details>

  <details>
  <summary><h3>D. Pengenalan ringkas prinsip invariansi Donsker</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum makna praktis teorema Donsker: langkah acak Xᵢ tidak harus bernilai ±1; sembarang distribusi i.i.d. ber-mean 0 dan ber-varian 1 akan menuju gerak Brown yang sama!</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Generalisasi ke langkah Xᵢ i.i.d. dengan E[Xᵢ] = 0 dan Var(Xᵢ) = σ²</li>
    <li>Penskalaan baku S_{⌊nt⌋} / (σ √n)</li>
    <li>Makna universalitas gerak Brown sebagai batas banyak proses</li>
    <li>Catatan batas: gagal jika varian langkah tak hingga (melahirkan proses Lévy)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Xᵢ i.i.d., E[Xᵢ]=0, Var(Xᵢ)=σ² &lt; ∞, maka S_{⌊nt⌋} / (σ√n) konvergen ke gerak Brown standar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah rata-rata dan varian satu langkah berhingga sebelum menyimpulkan batasnya adalah proses Wiener.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Langkah yang terdistribusi Seragam[−√3, +√3] memiliki mean 0 dan varian 1; langkah diskrit {−1, 0, +1} berpeluang (1/6, 2/3, 1/6) memiliki mean 0 dan varian 1/3 (pakai pembagi √(n/3)). Keduanya tetap menuju gerak Brown standar yang identik! Latihan: cari faktor pembagi yang tepat bagi langkah Xᵢ ~ N(0, 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti formal teorema Donsker di ruang C([0,1]) merupakan materi S2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa gerak Brown muncul di mana-mana dalam fisika dan ilmu sosial.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira proses batas akan berubah bila langkah awal bukan koin ±1.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>E. Jalan acak bias sebagai batas gerak Brown dengan drift</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan syarat halus pada peluang langkah naik pₙ = ½(1 + (μ/σ)√Δt) agar batasnya menghasilkan drift berhingga μ yang tidak meledak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika p &gt; 0,5 tetap, rata-rata n(2p−1)/√n meledak menuju +∞!</li>
    <li>Syarat keseimbangan bias: pₙ − ½ = O(Δt^{1/2})</li>
    <li>Rumus eksak langkah ±Δx dengan Δx = σ√Δt dan p = ½(1 + (μ/σ)√Δt)</li>
    <li>Verifikasi E[ΔS] = μΔt dan Var(ΔS) = σ²Δt + o(Δt)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan Δx = σ√Δt dan p = ½(1 + (μ/σ)√Δt): E[ΔS] = (2p−1)Δx = μΔt dan Var(ΔS) = σ²Δt − μ²Δt².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan 0 ≤ p ≤ 1 dengan memilih langkah waktu Δt cukup kecil sehingga |μ/σ|·√Δt ≤ 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk μ = 1, σ = 2, dan Δt = 0,04 (√Δt = 0,2): Δx = 2×0,2 = 0,4 dan p = 0,5×(1 + 0,5×0,2) = 0,55. Verifikasi mean: (2×0,55−1)×0,4 = 0,04 = 1×0,04! Varian: 0,16 − 0,0016 = 0,1584 ≈ 4×0,04. Latihan: hitung Δx dan p untuk μ = −0,5, σ = 1, dan Δt = 0,01.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke pohon binomial opsi Black-Scholes penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun jembatan diskrit langsung menuju gerak Brown ber-drift Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan peluang p = 0,55 konstan saat Δt → 0 sehingga drift meledak tak hingga.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa ketepatan batas diskrit terhadap teori kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara numerik hasil eksak jalan acak n langkah terhadap prediksi normal kontinu W(1) pada tiga nilai n berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan P(Sₙ/√n = 0) atau P(|Sₙ/√n| ≤ 1)</li>
    <li>Pengamatan berkurangnya galat diskretisasi seiring membesarnya n</li>
    <li>Peran koreksi kontinuitas ±1/√n pada n sedang</li>
    <li>Peringatan bahwa lintasan n kecil masih tampak bergigi kasar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat hampiran distribusi pada t = 1 meluruh menurut orde O(1/√n) (Berry-Esseen).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai kumulatif eksak jalan acak terhadap Φ(z) untuk n = 16, 64, dan 256 guna mengukur laju penyusutan galat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 16, SD = 4, P(−4 ≤ S₁₆ ≤ 4) = P(6 ≤ K ≤ 10) untuk Bin(16; 0,5), nilainya 0,7899. Nilai batas kontinu 2Φ(1) − 1 = 0,6827. Selisih muncul terutama akibat efek diskrit di kedua ujung. Latihan: hitung peluang eksak P(S₄ = 0) dan bandingkan dengan hampiran koreksi kontinuitas P(−1 ≤ Z ≤ 1) bagi N(0,4).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan konstanta eksak Berry-Esseen.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan menyiapkan latihan simulasi Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan P(Sₙ = 0) dengan f_{W(1)}(0) = 0,3989 tanpa mengalikan lebar selang 2/√n.</p>

  <p><strong>Sumber:</strong> Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Prinsip Refleksi dan Sebaran Nilai Maksimum</h2></summary>

<p><strong>Catatan:</strong> Bab kesebelas memperkenalkan salah satu argumen paling indah dalam seluruh teori peluang: prinsip refleksi (reflection principle). Dengan memantulkan lintasan setelah pertama kali menyentuh batas a, kita memperoleh rumus eksak sebaran nilai maksimum M(t) = max_{0≤s≤t} W(s).</p>

  <details>
  <summary><h3>A. Gagasan pencerminan lintasan di waktu sentuh pertama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara visual cara mencerminkan bagian lintasan setelah menyentuh batas a &gt; 0 untuk menunjukkan peluang berakhir di bawah a sama dengan berakhir di atas a.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi waktu sentuh pertama T_a = inf{s ≥ 0 : W(s) = a}</li>
    <li>Lintasan yang menyentuh a sebelum t lalu berakhir di bawah a</li>
    <li>Pemantulan vertikal W̃(s) = 2a − W(s) untuk s &gt; T_a</li>
    <li>Korespondensi satu-satu dengan lintasan yang berakhir di atas a</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a &gt; 0 dan t &gt; 0: P(M(t) ≥ a, W(t) ≤ a) = P(W(t) ≥ a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis horizontal y = a. Ambil sebarang lintasan yang menyentuh garis tersebut lalu turun ke posisi b &lt; a di waktu t; pantulkan ekornya ke atas menjadi 2a − b &gt; a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika a = 3 dan lintasan menyentuh 3 pada s = 1 lalu berakhir di posisi 1 pada t = 4, lintasan hasil refleksinya tetap sama di [0, 1] namun berakhir di posisi 2(3) − 1 = 5 &gt; 3 pada t = 4. Keduanya berpeluang persis sama! Latihan: tentukan posisi akhir hasil refleksi untuk a = 4 dan posisi akhir b = −2.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti rigor sifat Markov kuat di waktu henti T_a dicatat secara intuitif tanpa teori ukuran formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung syarat kontinuitas Bab 2D dan simetri Bab 9B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencerminkan lintasan terhadap sumbu y = 0 alih-alih garis batas y = a.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>B. Rumus eksak sebaran nilai maksimum M(t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan P(M(t) ≥ a) = 2 P(W(t) ≥ a) = P(|W(t)| ≥ a) dan menuliskan fungsi kerapatan peluang bagi M(t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan dua kejadian saling lepas: {M(t) ≥ a, W(t) ≥ a} dan {M(t) ≥ a, W(t) &lt; a}</li>
    <li>Hasil terkenal: P(M(t) ≥ a) = 2(1 − Φ(a/√t))</li>
    <li>Bentuk setara: M(t) memiliki distribusi identik dengan |W(t)| (half-normal!)</li>
    <li>Turunan CDF menghasilkan PDF f_{M(t)}(a) = √(2/(πt)) exp(−a²/(2t)) untuk a ≥ 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a ≥ 0 dan t &gt; 0: P(M(t) ≥ a) = 2 P(W(t) ≥ a) = 2(1 − Φ(a / √t)), sehingga M(t) =^d |W(t)|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung peluang maksimum pernah menembus batas a sebelum t, cukup hitung peluang posisi akhir melewati a lalu kalikan 2!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 4 (√t = 2), peluang W(4) &gt; 2 adalah 1 − Φ(1) = 0,1587. Maka peluang lintasan pernah menyentuh atau melampaui 2 di suatu saat selama [0, 4] adalah tepat dua kalinya: 2 × 0,1587 = 0,3173. Latihan: hitung P(M(9) ≥ 6) dan bandingkan terhadap P(W(9) ≥ 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk gerak Brown standar tanpa drift (μ = 0).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus paling ikonik untuk menaksir peluang melewati batas di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai P(W(t) ≥ a) saja sebagai peluang menyentuh batas sehingga melupakan lintasan yang sempat melewati lalu turun kembali.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>C. Harapan, varian, dan median nilai maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rata-rata, ragam, serta median M(t) langsung dari kesetaraan distribusi M(t) =^d |W(t)|.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Harapan E[M(t)] = √(2t/π)</li>
    <li>Varian Var(M(t)) = E[W(t)²] − (E[M(t)])² = t(1 − 2/π)</li>
    <li>Simpangan baku SD(M(t)) = √(t(1 − 2/π))</li>
    <li>Median nilai maksimum dari 2(1−Φ(m/√t)) = 0,5 ⇒ m ≈ 0,6745√t</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E[M(t)] = √(2t/π) ≈ 0,7979 √t; Var(M(t)) = t(1 − 2/π) ≈ 0,3634 t; Median(M(t)) ≈ 0,6745 √t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Manfaatkan kesetaraan momen M(t) dan |W(t)| dari Bab 3D tanpa mengintegralkan ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 16 (√t = 4): E[M(16)] = 4√(2/π) = 3,192, SD(M(16)) = 4√(1−2/π) = 2,411, dan median M(16) = 0,6745 × 4 = 2,698. Latihan: hitung nilai t agar harapan nilai maksimum mencapai tepat 5 satuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung momen orde tinggi melebihi 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil Bab 3D langsung ke statistik puncak lintasan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira median maksimum bernilai 0 seperti posisi akhir W(t), padahal M(t) selalu non-negatif.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>D. Sebaran nilai minimum m(t) melalui simetri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan sifat refleksi −W(t) untuk memperoleh rumus eksak nilai terendah m(t) = min_{0≤s≤t} W(s) tanpa pembuktian ulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi m(t) = −max(−W(s)) sehingga −m(t) =^d M(t) =^d |W(t)|</li>
    <li>P(m(t) ≤ −b) = 2(1 − Φ(b/√t)) untuk b &gt; 0</li>
    <li>Harapan nilai minimum E[m(t)] = −√(2t/π)</li>
    <li>Catatan bahwa M(t) dan m(t) tidak saling bebas (saling berkaitan negatif)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk b ≥ 0: P(m(t) ≤ −b) = P(M(t) ≥ b) = 2(1 − Φ(b / √t)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap pertanyaan 'pernah jatuh ke bawah −b', balik tandanya menjadi 'pernah naik ke atas +b' lalu terapkan rumus M(t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang gerak Brown standar jatuh ke bawah −3 sebelum t = 9 (√t = 3) adalah 2(1 − Φ(1)) = 0,3173. Harapan titik terendah selama [0, 9] adalah −3√(2/π) = -2,394. Latihan: hitung peluang m(4) &gt; −1 (yakni lintasan selalu di atas −1 sepanjang [0, 4]).</p>

  <h4>Batas Cakupan</h4>
  <p>Distribusi bersama (m(t), M(t)) yang memerlukan deret tak hingga dicatat di luar cakupan inti.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan sifat refleksi Bab 9B langsung ke hasil Bab 11B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung peluang selalu berada di dalam [−a, a] dengan mengalikan P(M(t)&lt;a) dan P(m(t)&gt;−a) secara keliru.</p>

  <p><strong>Sumber:</strong> Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). Introduction to Probability (ed. ke-2). Athena Scientific. ISBN 978-1-886529-23-6.</p>

  </details>

  <details>
  <summary><h3>E. Peluang bersama (M(t), W(t)) dan aplikasi posisi akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus peluang gabungan P(M(t) ≥ a, W(t) ≤ b) untuk b ≤ a sebagai konsekuensi langsung dari prinsip refleksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Refleksi di garis y = a memetakan {W(t) ≤ b} ke {W̃(t) ≥ 2a − b}</li>
    <li>Rumus P(M(t) ≥ a, W(t) ≤ b) = P(W(t) ≥ 2a − b) untuk b ≤ a</li>
    <li>Evaluasi selisih: peluang tak pernah sentuh a sekaligus berakhir di b</li>
    <li>Penerapan sederhana pada opsi barrier (knock-out) tanpa drift</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a &gt; 0 dan b ≤ a: P(M(t) ≥ a, W(t) ≤ b) = 1 − Φ((2a − b) / √t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dulu apakah b ≤ a: bila ya, pantulkan b melintasi a menjadi 2a − b; bila b &gt; a, kejadian M(t) ≥ a otomatis terpenuhi sehingga peluangnya 1 − Φ(b/√t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 4 (√t = 2), hitung peluang lintasan menyentuh batas atas a = 3 namun akhirnya turun kembali di bawah b = 1. Nilai pantulan 2a − b = 5, sehingga P(M(4)≥3, W(4)≤1) = 1 − Φ(5/2) = 1 − Φ(2,5) = 0,0062. Latihan: hitung peluang lintasan menyentuh a = 2 dan berakhir tepat di bawah 0 pada t = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus opsi barrier pada gerak Brown geometrik ber-drift penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan mempersiapkan penentuan distribusi waktu tembus pertama di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus 1 − Φ((2a−b)/√t) pada kasus b &gt; a.</p>

  <p><strong>Sumber:</strong> Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Waktu Tembus Pertama (First Hitting Time) dan Peluang Batas</h2></summary>

<p><strong>Catatan:</strong> Bab kedua belas membalik sudut pandang dari 'berapa posisi tertinggi hingga waktu t?' menjadi 'kapan pertama kali partikel menyentuh batas a?'. Inilah salah satu peubah acak kontinu paling menarik karena ia hampir pasti berhingga, namun harapan waktu tunggunya justru tak hingga!</p>

  <details>
  <summary><h3>A. Kesetaraan kejadian {T_a ≤ t} dan {M(t) ≥ a}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan secara eksak distribusi waktu tembus pertama T_a = inf{s ≥ 0 : W(s) = a} dengan distribusi maksimum M(t) yang sudah diperoleh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa kontinuitas lintasan menjamin {T_a ≤ t} ⇔ {M(t) ≥ a}</li>
    <li>CDF eksak F_{T_a}(t) = 2(1 − Φ(|a|/√t)) untuk t &gt; 0</li>
    <li>Bukti lim_{t→∞} P(T_a ≤ t) = 2(1 − Φ(0)) = 1 (pasti tercapai!)</li>
    <li>Simetri antara target +a dan −a</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a ≠ 0 dan t &gt; 0: P(T_a ≤ t) = 2(1 − Φ(|a| / √t)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung peluang batas a disentuh paling lambat di waktu t, langsung terapkan rumus CDF maksimum Bab 11B dengan |a|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah partikel mulai dari 0. Peluang pertama kali menyentuh jarak |a| = 4 dalam 16 detik adalah 2(1 − Φ(4/4)) = 2(1−Φ(1)) = 0,3173. Dalam 64 detik (√t = 8), peluang naik ke 2(1−Φ(0,5)) = 0,6171. Latihan: hitung peluang menyentuh batas −2 dalam waktu 9 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk gerak Brown satu dimensi (pada dimensi d ≥ 3, partikel belum tentu menyentuh titik!).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung hasil Bab 11B menjadi distribusi waktu tunggu.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira untuk a &gt; 0, peluang menyentuh a dalam waktu t sama dengan P(W(t) ≥ a).</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi kerapatan peluang (PDF) waktu tembus T_a</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan densitas distribusi Lévy f_{T_a}(t) dengan mendiferensialkan CDF terhadap waktu t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan rantai pada d/dt [2(1 − Φ(a/√t))]</li>
    <li>Bentuk eksak f_{T_a}(t) = (|a| / √(2πt³)) exp(−a²/(2t)) untuk t &gt; 0</li>
    <li>Identifikasi sebagai keluarga distribusi Lévy (ekor berat)</li>
    <li>Lokasi puncak modus pada t = a² / 3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a ≠ 0 dan t &gt; 0: f_{T_a}(t) = (|a| / √(2π t³)) · exp(−a² / (2t)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mencari modus, turunkan ln f(t) terhadap t dan samakan dengan 0 sehingga −3/(2t) + a²/(2t²) = 0 ⇒ t_modus = a²/3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk target a = 3: modus berada di t = 9/3 = 3,00 detik dengan tinggi puncak f(3) = 0,0514. Bandingkan dengan posisi khas di t = a² = 9 detik. Latihan: tentukan nilai modus dan hitung f(t) di t = 1 dan t = 4 untuk a = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan fungsi karakteristik atau transformasi Laplace penuh untuk T_a.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus analitik inti untuk menganalisis sifat ekor berat di Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis pangkat t pada penyebut sebagai √(2πt) bukan √(2πt³).</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>C. Paradoks waktu tembus: pasti tercapai namun harapan tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa meskipun P(T_a &lt; ∞) = 1, integral harapan E[T_a] divergen menuju +∞ akibat ekor kanan yang meluruh sangat lambat (t^{−3/2}).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku ekor f_{T_a}(t) ~ C · t^{−3/2} saat t → ∞</li>
    <li>Integran harapan t · f_{T_a}(t) ~ C · t^{−1/2} yang integralnya divergen</li>
    <li>Mengapa partikel dapat berkelana sangat jauh ke arah berlawanan dulu</li>
    <li>Kontras terhadap median yang tetap berhingga!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(T_a &lt; ∞) = 1, tetapi E[T_a] = ∫₀^∞ t f_{T_a}(t) dt = +∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji konvergensi integral ekor ∫₁^∞ t^{−p} dt: hanya konvergen jika p &gt; 1; di sini p = 1/2 ≤ 1 sehingga E[T_a] = ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meskipun E[T_a] = ∞, median T_a sangat masuk akal: selesaikan 2(1−Φ(a/√m)) = 0,5 ⇒ a/√m ≈ 0,6745 ⇒ m ≈ 2,198 a². Untuk a = 2, mediannya hanya 8,79 detik! Latihan: cari kuantil ke-75% untuk target a = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan dengan kasus ber-drift positif (di mana harapan justru berhingga!).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara tajam perbedaan 'pasti terjadi' dan 'rata-rata waktu tunggu berhingga'.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka jika suatu kejadian berpeluang 100% terjadi maka waktu tunggunya pasti berharapan berhingga.</p>

  <p><strong>Sumber:</strong> Grimmett, G. R., &amp; Stirzaker, D. R. (2020). Probability and Random Processes (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1.</p>

  </details>

  <details>
  <summary><h3>D. Peluang menyentuh batas a sebelum batas −b (gambler's ruin kontinu)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan peluang klasik gerak Brown menyentuh batas atas a &gt; 0 terlebih dahulu sebelum menyentuh batas bawah −b &lt; 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Argumen sifat martingale posisi W(t) pada waktu keluar τ = min(T_a, T_{−b})</li>
    <li>Persamaan harapan: a · p + (−b) · (1 − p) = 0</li>
    <li>Hasil elegan: P(T_a &lt; T_{−b}) = b / (a + b)</li>
    <li>Harapan waktu keluar E[τ] = a · b dari martingale kuadrat W(t)² − t</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a &gt; 0 dan b &gt; 0: P(T_a &lt; T_{−b}) = b / (a + b), dan E[min(T_a, T_{−b})] = a · b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat pola silang: peluang menang batas atas (+a) sebanding dengan jarak ke batas bawah (b), dibagi lebar total koridor (a + b).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah partikel mulai dari 0 di dalam koridor [−2, +8] (b = 2, a = 8). Peluang menyentuh +8 terlebih dahulu adalah 2/(8+2) = 0,20, sedangkan menyentuh −2 dulu adalah 0,80. Harapan waktu sampai menyentuh salah satu dinding adalah 8 × 2 = 16 detik! Latihan: hitung peluang dan harapan waktu keluar untuk koridor [−5, +5] dengan skala σ = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti rigor syarat keterintegralan seragam teorema penghentian opsional Doob berada di jenjang S2.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat martingale kuadrat Bab 5E dengan aplikasi nyata batas dua sisi.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar menaruh nilai a di pembilang alih-alih b saat menghitung peluang mencapai +a lebih dulu.</p>

  <p><strong>Sumber:</strong> Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</p>

  </details>

  <details>
  <summary><h3>E. Catatan batas atas dan peluang tembus dengan drift (pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan rumus intuitif tanpa penurunan berat untuk peluang mencapai target a &gt; 0 lebih dulu dibanding −b &lt; 0 ketika terdapat drift μ ≠ 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk μ &gt; 0 dan target satu sisi a &gt; 0: tetap pasti tercapai dengan E[T_a] = a / μ</li>
    <li>Untuk koridor dua sisi [−b, a] dengan μ ≠ 0: rumus eksponensial</li>
    <li>Pemanfaatan perubahan skala 2μ/σ²</li>
    <li>Uji batas saat μ → 0 kembali ke b/(a+b)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X(t) = μt + σW(t) dengan μ ≠ 0 dan θ = 2μ/σ²: P(T_a &lt; T_{−b}) = (1 − e^{−θb}) / (1 − e^{−θ(a+b)}) (setara dengan e^{θa}(e^{θb} − 1) / (e^{θ(a+b)} − 1)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji rumus dengan kasus b = a dan μ &gt; 0: peluang menang atas selalu &gt; 0,5 dan mendekati 1 saat drift makin kuat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan a = 2, b = 2, σ = 2, dan μ = 0,5: parameter θ = 2μ/σ² = 1/4 = 0,25. Peluang menyentuh +2 lebih dulu = (1 − e^{−0,5}) / (1 − e^{−1,0}) = 0,39347 / 0,63212 = 0,6225 (sedangkan komplemennya 1 − 0,6225 = 0,3775 adalah peluang menyentuh batas bawah −2 lebih dulu). Tanpa drift nilainya 0,5000. Latihan: hitung harapan waktu E[T_a] untuk μ = 0,5 dan a = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan formal rumus melalui martingale eksponensial disimpan untuk S2.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab D untuk model ber-drift Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus tanpa drift b/(a+b) pada model dengan kecenderungan arah kuat μ &gt; 0.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>F. Verifikasi batas dengan kasus simetris a = b</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji konsistensi seluruh rumus Bab 12 terhadap situasi simetris dan contoh perbandingan waktu keluar σW(t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada koridor simetris [−a, a], peluang kedua sisi tepat 0,5</li>
    <li>Harapan waktu keluar pada X(t) = σW(t) menjadi a² / σ²</li>
    <li>Perbandingan waktu tembus tak terbatas (E=∞) vs dua sisi (E=a² &lt; ∞)</li>
    <li>Pengecekan dimensi satuan waktu pada a² / σ²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X(t) = σW(t) di [−a, a]: E[min(T_a, T_{−a})] = a² / σ².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dimensi: [panjang]² / ([panjang]²/[waktu]) = [waktu] — selalu konsisten!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada koridor [−6, +6] dengan σ = 2, harapan waktu keluar adalah 36/4 = 9,00 detik. Jika volatilitas σ digandakan menjadi 4, waktu keluar menyusut 4 kali menjadi 2,25 detik. Latihan: hitung E[τ] untuk koridor [−3, +9] dengan σ = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan sebaran penuh waktu keluar dua sisi (melibatkan fungsi theta).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebelum masuk ke proses terikat Jembatan Brownian di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi a² dengan σ alih-alih σ² saat mencari harapan waktu keluar proses berskala.</p>

  <p><strong>Sumber:</strong> Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). Introduction to Probability (ed. ke-2). Athena Scientific. ISBN 978-1-886529-23-6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Jembatan Brownian (Brownian Bridge) Pengantar</h2></summary>

<p><strong>Catatan:</strong> Bab ketiga belas mengkaji proses gerak Brown yang kedua ujungnya dipaku: mulai dari 0 pada t = 0 dan wajib kembali ke 0 pada t = 1 (atau t = T). Proses ini disebut jembatan Brownian dan sangat penting dalam statistika nonparametrik serta simulasi bersyarat.</p>

  <details>
  <summary><h3>A. Definisi jembatan Brownian dari konstruksi linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan jembatan Brownian standar B⁰(t) = W(t) − t·W(1) untuk 0 ≤ t ≤ 1 dan memverifikasi bahwa ia memenuhi sifat bersyarat W(t) | W(1) = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai awal B⁰(0) = 0 dan nilai akhir B⁰(1) = 0 secara pasti</li>
    <li>Sifat Gaussian dengan rata-rata E[B⁰(t)] = 0</li>
    <li>Bukti kebebasan antara B⁰(t) dan titik akhir W(1) melalui Cov(B⁰(t), W(1)) = 0</li>
    <li>Kesetaraan hukum dengan W(t) yang dikondisikan pada W(1) = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B⁰(t) = W(t) − t W(1) untuk 0 ≤ t ≤ 1. Verifikasi: Cov(B⁰(t), W(1)) = min(t,1) − t·1 = t − t = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa apakah sebuah proses adalah jembatan Brownian standar: cek Gaussian, kedua ujung 0, mean 0, dan kovariansi s(1−t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 0,5, B⁰(0,5) = W(0,5) − 0,5 W(1). Karena B⁰(0,5) dan W(1) bersama normal serta berkorelasi 0, keduanya saling bebas! Inilah alasan B⁰(t) memiliki hukum tepat sama dengan gerak Brown yang diikat di W(1)=0. Latihan: verifikasi Cov(B⁰(0,3), W(1)) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan uji Kolmogorov-Smirnov penuh (ranah Statistika Nonparametrik).</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan secara penuh hasil pengantar Bab 5D dan 8E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira B⁰(t) masih memiliki kenaikan saling bebas seperti gerak Brown biasa.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>B. Kovariansi, varian, dan titik ketidakpastian maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan Cov(B⁰(s), B⁰(t)) = s(1−t) untuk 0 ≤ s ≤ t ≤ 1 serta menunjukkan bahwa varian berbentuk parabola yang mencapai puncak di t = 0,5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aljabar Cov(W(s)−sW(1), W(t)−tW(1)) = s − st − st + st = s(1−t)</li>
    <li>Varian Var(B⁰(t)) = t(1−t) yang bernilai 0 di kedua ujung</li>
    <li>Puncak varian 0,25 (SD = 0,5) tepat di titik tengah t = 0,5</li>
    <li>Simetri penuh terhadap waktu B⁰(1−t) =^d B⁰(t)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 ≤ s ≤ t ≤ 1: Cov(B⁰(s), B⁰(t)) = s(1 − t) dan Var(B⁰(t)) = t(1 − t) ≤ 0,25.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengingat kovariansi, gunakan bentuk s(1−t) dengan s waktu lebih kecil dan t waktu lebih besar; uji pada s=t memberi t(1−t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 0,2: Var = 0,2×0,8 = 0,16 (SD = 0,40). Pada t = 0,5: Var = 0,25 (SD = 0,50). Korelasi antara B⁰(0,2) dan B⁰(0,5) adalah (0,2×0,5)/√(0,16×0,25) = 0,5000. Latihan: hitung Var(B⁰(0,25)) dan korelasi antara B⁰(0,25) dan B⁰(0,75).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekspansi Karhunen-Loève jembatan Brownian.</p>

  <h4>Keterkaitan</h4>
  <p>Menonjolkan perbedaan mencolok antara gerak Brown (varian tumbuh terus) dan jembatan (varian berbentuk lengkungan).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira korelasi dua titik pada jembatan tetap √(s/t) padahal nilai yang benar adalah √(s(1−t) / (t(1−s))).</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>C. Jembatan umum pada [0, T] dengan ujung a dan b</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas jembatan standar ke selang waktu [0, T] dengan nilai awal X(0) = a dan nilai akhir X(T) = b.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus konstruksi X(t) = a + (t/T)(b − a) + √T · B⁰(t/T)</li>
    <li>Rata-rata berupa garis lurus yang menghubungkan (0, a) ke (T, b)</li>
    <li>Varian t(T − t) / T yang mencapai puncak T/4 di tengah</li>
    <li>Penerapan interpolasi posisi acak antar dua pengamatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 ≤ t ≤ T: E[X(t)] = a + (t/T)(b−a) dan Var(X(t)) = t(T−t) / T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dulu fungsi garis lurus penghubung kedua ujung sebagai mean, lalu tambahkan lengkungan ketidakpastian dengan varian t(T−t)/T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Posisi sebuah partikel diketahui X(0) = 2 dan X(10) = 12. Pada t = 4, rata-rata posisinya adalah 2 + (4/10)(10) = 6,00 dan variannya 4×6/10 = 2,40 (SD = 1,549). Peluang X(4) &gt; 9 adalah 1 − Φ(3/1,549) = 0,0264. Latihan: hitung pita 95% posisi X(5) untuk ujung X(0)=0 dan X(4)=8.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup jembatan pada gerak Brown geometrik secara terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori jembatan dengan data pengamatan diskrit.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan varian t(1−t) untuk T ≠ 1 tanpa menyesuaikan faktor pembagi T.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>D. Kenaikan pada jembatan Brownian berkorelasi negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif dan aljabar mengapa jika jembatan naik di paruh pertama, ia cenderung turun di paruh kedua agar tetap kembali ke 0 di t = 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total seluruh kenaikan B⁰(1) − B⁰(0) = 0 secara pasti</li>
    <li>Cov(B⁰(0,5)−B⁰(0), B⁰(1)−B⁰(0,5)) = −0,25</li>
    <li>Korelasi antara paruh pertama dan kedua tepat bernilai −1!</li>
    <li>Alasan sifat ini cocok memodelkan penyimpangan terikat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov(B⁰(t) − B⁰(0), B⁰(1) − B⁰(t)) = −t(1 − t) &lt; 0 untuk semua 0 &lt; t &lt; 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis B⁰(1) − B⁰(t) = −B⁰(t), lalu ambil kovariansi dengan B⁰(t) sehingga langsung menghasilkan −Var(B⁰(t)) = −t(1−t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila di t = 0,5 posisi jembatan berada di +0,8, maka sisa perpindahan pada [0,5; 1] pasti tepat −0,8. Oleh sebab itu kedua kenaikan berkorelasi sempurna −1. Latihan: hitung kovariansi antara kenaikan [0; 0,2] dan [0,2; 0,6] pada jembatan Brownian standar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan sebaran penuh nilai maksimum jembatan (rumus e^{−2a²}) secara pembuktian panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat kontras konseptual terhadap kenaikan independen gerak Brown Bab 2B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka kenaikan pada jembatan tetap bebas satu sama lain hanya karena berasal dari proses Gaussian.</p>

  <p><strong>Sumber:</strong> Grimmett, G. R., &amp; Stirzaker, D. R. (2020). Probability and Random Processes (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1.</p>

  </details>

  <details>
  <summary><h3>E. Peluang maksimum jembatan melewati batas a (rumus ringkas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan dan mengaplikasikan rumus bersih P(max_{0≤t≤1} B⁰(t) ≥ a) = exp(−2a²) yang berguna dalam uji statistika maupun simulasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal rumus dari limit prinsip refleksi bersyarat pada b = 0</li>
    <li>Kesederhanaan rumus P = exp(−2a²) tanpa perlu tabel Φ(z)</li>
    <li>Evaluasi ambang kritis 95% (exp(−2a²) = 0,05 ⇒ a ≈ 1,2239)</li>
    <li>Perbandingan terhadap nilai maksimum gerak Brown bebas pada [0,1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a &gt; 0: P(max_{0≤t≤1} B⁰(t) ≥ a) = exp(−2 a²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menemukan ambang batas maksimum 1−α satu sisi jembatan Brownian, gunakan rumus langsung a = √(−½ ln α).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang jembatan Brownian standar naik hingga menyentuh atau melampaui a = 1 di suatu titik dalam [0, 1] adalah exp(−2) = 0,1353. Ambang agar peluang hanya 5% adalah √(−0,5 ln 0,05) = 1,2239. Latihan: hitung peluang maksimum melampaui a = 1,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi Kolmogorov penuh untuk dua sisi max |B⁰(t)|.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan jembatan menuju statistika nonparametrik dan simulasi Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan angka 2 di dalam eksponen sehingga menulis exp(−a²) alih-alih exp(−2a²).</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Gerak Brown Geometrik dan Model Harga Aset Sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab keempat belas menerapkan eksponensial dari gerak Brown ber-drift untuk mengatasi kelemahan harga negatif pada model aritmetika. Model gerak Brown geometrik (GBM) ini menjadi standar pengantar pemodelan aset keuangan pada tingkat S1 tanpa memerlukan kalkulus Itô penuh.</p>

  <details>
  <summary><h3>A. Masalah harga negatif pada gerak Brown aritmetika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keterbatasan model X(t) = x₀ + μt + σW(t) untuk kuantitas yang secara fisis atau ekonomis wajib positif seperti harga saham atau populasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada model aritmetika, P(X(t) &lt; 0) &gt; 0 selalu terjadi untuk t &gt; 0</li>
    <li>Perubahan nilai aset lazimnya bersifat persentase (proporsional), bukan absolut</li>
    <li>Motivasi mengambil eksponensial S(t) = S₀ exp(Y(t))</li>
    <li>Jaminan matematis S(t) &gt; 0 untuk semua t ≥ 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk S₀ &gt; 0: S(t) = S₀ exp(Y(t)) dengan Y(t) = αt + σW(t) selalu bernilai positif ketat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali memodelkan besaran yang tidak mungkin negatif dan tumbuh secara rasio, terapkan model pada logaritma alaminya ln(S(t)/S₀).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saham seharga Rp100 yang dimodelkan aritmetika dengan σ = 50 per √tahun memiliki peluang harga negatif dalam 1 tahun sebesar Φ(−2) = 2,28% (tidak realistis). Versi geometrik S₀ exp(Y(t)) memastikan harga selalu &gt; 0. Latihan: jelaskan satu alasan lain mengapa return persentase lebih mudah dibandingkan antar saham daripada selisih rupiah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model lonjakan (jump-diffusion) atau volatilitas stokastik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan keterbatasan praktis dari Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mengambil eksponensial dari proses normal tetap menghasilkan distribusi normal.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>B. Definisi gerak Brown geometrik dan distribusi lognormal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan S(t) = S₀ exp(νt + σW(t)) serta mengidentifikasi distribusi posisi S(t) sebagai sebaran lognormal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter pertumbuhan logaritma ν = μ − ½σ² (pengenalan bentuk buku teks)</li>
    <li>Distribusi log-return: ln(S(t)/S₀) ~ N(νt, σ²t)</li>
    <li>Peluang harga melampaui ambang K dihitung lewat logaritma</li>
    <li>Perbedaan tajam antara bentuk simetris log-return dan bentuk menceng kanan S(t)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk S₀ &gt; 0 dan K &gt; 0: P(S(t) ≥ K) = 1 − Φ( (ln(K/S₀) − νt) / (σ√t) ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung peluang harga: (1) hitung rasio K/S₀; (2) ambil logaritma alami ln(K/S₀); (3) kurangi dengan νt lalu bagi dengan σ√t; (4) evaluasi komplemen Φ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Harga awal S₀ = 100, ν = 0,08/tahun, σ = 0,20/√tahun. Hitung peluang harga melampaui 120 dalam t = 1 tahun: ln(1,2) = 0,1823; skor z = (0,1823 − 0,08)/0,20 = 0,512; peluang = 0,3045. Latihan: hitung peluang harga jatuh di bawah 90 dalam 4 tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan formal koreksi −½σ² via lema Itô dicatat sebagai materi S2.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan MGF gerak Brown dari Bab 3E untuk menghitung momen di Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai K − S₀ alih-alih ln(K/S₀) saat membakukan ke distribusi normal baku.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>C. Harapan dan varian posisi S(t) melalui MGF normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai ekspektasi E[S(t)] dan varian Var(S(t)) menggunakan rumus MGF normal E[exp(uW(t))] = exp(½u²t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi langsung E[exp(σW(t))] = exp(½σ²t)</li>
    <li>Bentuk S(t) = S₀ exp((μ − ½σ²)t + σW(t)) sehingga E[S(t)] = S₀ exp(μt)!</li>
    <li>Rumus momen kedua E[S(t)²] = S₀² exp((2μ + σ²)t)</li>
    <li>Rumus varian Var(S(t)) = S₀² exp(2μt) (exp(σ²t) − 1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan ν = μ − ½σ²: E[S(t)] = S₀ e^{μt} dan Var(S(t)) = S₀² e^{2μt} (e^{σ²t} − 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu ingat hubungan antara drift harga μ dan drift log-return ν: ν = μ − ½σ², sehingga μ = ν + ½σ².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk S₀ = 100, ν = 0,08, σ = 0,20, t = 1: μ = 0,08 + 0,5(0,04) = 0,10. Maka E[S(1)] = 100·e^{0,10} = 110,52, sedangkan mediannya hanya 100·e^{0,08} = 108,33! SD(S(1)) = 22,33. Latihan: hitung E[S(4)] dan median S(4).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus penetapan harga opsi Black-Scholes.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan paling memukau dari MGF Bab 3E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira E[S₀ exp(νt + σW(t))] tepat sama dengan S₀ exp(νt) (lupa suku ½σ²t).</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>D. Median versus mean dan efek penggerusan volatilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif mengapa rata-rata harga tumbuh sebesar μ sementara lintasan tipikal (median) hanya tumbuh sebesar μ − ½σ².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketimpangan selalu berlaku: Median(S(t)) &lt; E[S(t)] akibat menceng kanan</li>
    <li>Rasio Median/Mean = exp(−½σ²t) meluruh makin jauh seiring waktu</li>
    <li>Tafsiran 'naik 50% lalu turun 50% tidak kembali ke 100, melainkan ke 75'</li>
    <li>Mengapa volatilitas sangat tinggi dapat membuat median menyusut meski μ &gt; 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Median(S(t)) = S₀ exp((μ − ½σ²) t), sedangkan E[S(t)] = S₀ exp(μ t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek tanda dari (μ − ½σ²): bila bernilai negatif, mayoritas lintasan tipikal justru berakhir merugi meskipun rata-rata ekspektasi tetap tumbuh!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil contoh ekstrem μ = 0,10 dan σ = 0,60 (σ² = 0,36, ½σ² = 0,18). Maka ν = 0,10 − 0,18 = −0,08 &lt; 0! Setelah t = 10 tahun, rata-rata naik ke 100·e^{1,0} = 271,83, namun median jatuh ke 100·e^{−0,8} = 44,93! Latihan: cari volatilitas kritis σ sehingga median diam di S₀ meski μ = 0,08.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya analisis deskriptif satu aset tanpa optimasi portofolio Kelly.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip ketaksamaan Jensen secara hidup di kasus keuangan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai investasi hanya dari nilai harapan E[S(t)] tanpa memeriksa arah pertumbuhan median.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>E. Rasio return multi-periode yang saling bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa return berurutan S(t₂)/S(t₁) dan S(t₁)/S(t₀) saling bebas dan bersebaran lognormal identik untuk selang berpanjang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguraian S(t₂)/S(t₀) = (S(t₂)/S(t₁)) · (S(t₁)/S(t₀))</li>
    <li>Konversi perkalian menjadi penjumlahan log-return bebas</li>
    <li>Evaluasi peluang dua periode berturut-turut sama-sama untung</li>
    <li>Perbandingan ketelitian return logaritma versus return sederhana</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk t₀ &lt; t₁ &lt; t₂: rasio S(t₁)/S(t₀) dan S(t₂)/S(t₁) saling bebas dan berdistribusi lognormal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu ubah produk rasio harga ke jumlah log-return sebelum menghitung peluang majemuk antar periode.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan ν = 0,06 dan σ = 0,20, peluang harga naik dalam 1 tahun (S(1) &gt; S(0)) adalah 1 − Φ(−0,06/0,20) = Φ(0,30) = 0,6179. Peluang naik selama 2 tahun berturut-turut secara bebas adalah 0,3818. Latihan: hitung peluang harga turun di tahun 1 lalu naik di tahun 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup model deret waktu AR/GARCH yang volatilitasnya berubah.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembalikan analisis multi-periode ke independensi kenaikan Bab 4B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira return rupiah S(t₂)−S(t₁) dan S(t₁)−S(t₀) saling bebas dalam model GBM.</p>

  <p><strong>Sumber:</strong> Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). Introduction to Probability (ed. ke-2). Athena Scientific. ISBN 978-1-886529-23-6.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa batas asumsi model harga aset sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi tiga penyimpangan utama data pasar nyata terhadap asumsi GBM agar pembaca bersikap kritis dan tidak menelan model secara mentah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fakta ekor tebal (fat tails): lonjakan harga ekstrem lebih sering dari normal</li>
    <li>Volatilitas tidak konstan (munculnya pengelompokan volatilitas / clustering)</li>
    <li>Kemungkinan adanya lompatan diskrit saat rilis berita besar</li>
    <li>Keunggulan GBM tetap sebagai model dasar pembanding yang mudah dihitung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asumsi dasar GBM mensyaratkan kurtosis berlebih log-return bernilai 0 dan variansi konstan σ² di semua selang waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap melaporkan hasil prediksi berbasis GBM, cantumkan catatan kehati-hatian bahwa peluang risiko ekstrem di dunia nyata cenderung lebih besar dari keluaran kurva normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika log-return harian suatu aset menunjukkan banyak hari ekstrem melebihi ±4σ (peluang normal &lt; 0,000064), asumsi GBM murni sudah terlanggar pada ekor. Latihan: tuliskan 3 pertanyaan diagnostik sebelum memakai GBM untuk proyeksi risiko 5 tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan distribusi t-Student atau proses Lévy.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan langsung mengantar ke simulasi numerik Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai angka peluang risiko ekstrem 10⁻⁶ dari GBM secara harfiah untuk menetapkan batas modal.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Simulasi Numerik Lintasan dengan Metode Euler Diskrit</h2></summary>

<p><strong>Catatan:</strong> Bab kelima belas mengubah seluruh konsep abstrak gerak Brown menjadi algoritma simulasi yang dapat dijalankan langkah demi langkah dengan generator normal baku. Pembaca belajar membangun lintasan W(t), proses ber-drift, jembatan Brownian, serta menilai risiko galat diskretisasi.</p>

  <details>
  <summary><h3>A. Skema diskretisasi Euler untuk gerak Brown standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan langkah berulang W(t_{k+1}) = W(t_k) + √Δt · Z_k dengan Z_k ~ i.i.d. N(0,1) sebagai metode eksak pada titik kisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian selang [0, T] menjadi N langkah Δt = T / N</li>
    <li>Pembentukan kenaikan ΔW_k = √Δt · Z_k</li>
    <li>Sifat istimewa: pada titik kisi t_k, distribusi hasil simulasi 100% eksak!</li>
    <li>Contoh langkah tangan untuk 5 titik berurutan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_k = k Δt; W_0 = 0; W_{k+1} = W_k + √Δt · Z_k, dengan Z_k ~ i.i.d. N(0,1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur simulasi: (1) tetapkan T dan N sehingga Δt = T/N; (2) bangkitkan N bilangan normal baku bebas Z_k; (3) kalikan setiap Z_k dengan √Δt dan jumlahkan secara kumulatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil T = 1, N = 4 (Δt = 0,25, √Δt = 0,5) dan realisasi Z = (+0,8; −1,2; +0,4; +1,6). Maka kenaikan = (+0,4; −0,6; +0,2; +0,8) dan lintasan simulasi W = (0,0; +0,4; −0,2; 0,0; +0,8). Latihan: lakukan simulasi 4 langkah untuk T = 4 dengan barisan Z = (−0,5; +1,0; +0,5; −1,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembangkit angka acak Box-Muller secara rinci (cukup diasumsikan Z_k tersedia).</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung sifat kenaikan bebas Bab 2 dan 4 ke implementasi algoritmik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan bilangan acak normal baku Z_k dengan Δt alih-alih √Δt!</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>B. Simulasi proses ber-drift dan gerak Brown geometrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan skema diskretisasi untuk membangkitkan lintasan X(t) = x₀ + μt + σW(t) serta S(t) = S₀ exp(νt + σW(t)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skema aritmetika: X_{k+1} = X_k + μΔt + σ√Δt · Z_k</li>
    <li>Skema geometrik eksak: S_{k+1} = S_k exp((μ − ½σ²)Δt + σ√Δt · Z_k)</li>
    <li>Keunggulan skema eksponensial dibanding hampiran Euler kasar S_k(1 + μΔt + σ√Δt Z_k)</li>
    <li>Jaminan tidak pernah muncul harga negatif pada skema eksponensial</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S_{k+1} = S_k · exp((μ − ½σ²) Δt + σ √Δt · Z_k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Utamakan selalu bentuk eksponensial agar bebas galat diskretisasi di titik kisi dan terjamin positif untuk setiap ukuran Δt.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan S₀ = 100, μ = 0,10, σ = 0,20, Δt = 0,25 (√Δt = 0,5), ν = 0,08: faktor eksponen untuk Z₁ = 1,0 adalah 0,08(0,25) + 0,20(0,5)(1,0) = 0,12, sehingga S₁ = 100·e^{0,12} = 112,75. Latihan: hitung langkah kedua S₂ jika Z₂ = −0,8.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menuliskan kode spesifik bahasa pemrograman tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus Bab 8A dan Bab 14B dalam bentuk rekursif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus suku −½σ²Δt saat mensimulasikan skema eksponensial sehingga rata-rata harga meleset naik.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>C. Simulasi jembatan Brownian pada kisi diskrit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan formula B⁰(t_k) = W(t_k) − (t_k / T) W(T) untuk mengubah sembarang simulasi gerak Brown standar menjadi simulasi jembatan yang terikat di nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: simulasikan W(t_k) biasa hingga t_N = T</li>
    <li>Langkah 2: hitung kemiringan akhir m = W(T) / T</li>
    <li>Langkah 3: kurangkan garis lurus m · t_k dari setiap titik</li>
    <li>Verifikasi titik awal dan akhir otomatis bernilai 0,0000</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_k = W_k − (k / N) · W_N untuk k = 0, 1, …, N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik satu garis lurus dari titik awal ke titik akhir simulasi biasa lalu catat selisih vertikalnya di setiap titik k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh lintasan Subbab A: W = (0,0; +0,4; −0,2; 0,0; +0,8) pada k = 0..4 (N = 4, W_4 = 0,8). Kurangkan garis lurus (0,0; 0,2; 0,4; 0,6; 0,8) untuk memperoleh jembatan B⁰ = (0,0; +0,2; −0,6; −0,6; 0,0). Latihan: ubah hasil latihan Subbab A menjadi jembatan Brownian di [0, 4].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembangkitan titik tengah secara rekursif (Lévy midpoint construction).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan definisi aljabar Bab 13A langsung ke praktikum simulasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menggeser seluruh lintasan turun sebesar W_N sudah membentuk jembatan (nilai awal malah menjadi −W_N!).</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>D. Galat diskretisasi saat menaksir nilai maksimum dan waktu tembus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bias sistematis ke bawah (underestimation) ketika nilai maksimum kontinu ditaksir hanya dari puncak titik-titik kisi simulasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di antara dua titik kisi t_k dan t_{k+1}, lintasan kontinu bisa menyentuh batas lalu turun kembali</li>
    <li>Puncak diskrit M_diskrit ≤ M_kontinu selalu berlaku</li>
    <li>Cara mengurangi bias: perkecil Δt (namun biaya hitung naik linear dengan N)</li>
    <li>Pengingat agar memisahkan kejadian pada titik kisi vs kejadian di sepanjang selang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_N = max_{0≤k≤N} W(t_k) ≤ max_{0≤t≤T} W(t) = M(T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mengestimasi peluang tembus batas dengan simulasi Monte Carlo, laporkan jumlah langkah N dan sadari bahwa taksiran diskrit selalu cenderung sedikit terlalu rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah simulasi pada [0, 1] dengan N = 4 hanya mencatat nilai (0,0; +0,4; −0,2; 0,0; +0,8), kita melihat maksimum 0,8, padahal gerak Brown kontinu bisa saja menyentuh 1,1 di antara t=0,75 dan t=1,0. Latihan: jelaskan mengapa perbedaan ini menjadi lebih kecil saat N dinaikkan ke 10.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi jembatan Brownian kontinu untuk mengurangi bias hanya dicatat sebagai gagasan lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengingatkan batas validitas simulasi terhadap rumus eksak Bab 11 dan 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan simulasi Monte Carlo N = 100 sudah memberi hasil eksak untuk peluang menembus batas.</p>

  <p><strong>Sumber:</strong> Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi kualitas simulasi dengan uji momen empiris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar uji numerik sederhana atas sekumpulan M lintasan simulasi untuk memastikan tidak ada salah rumus atau salah skala.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji rata-rata akhir mendekati 0 (atau μT)</li>
    <li>Uji varian akhir mendekati T (atau σ²T)</li>
    <li>Uji korelasi empiris W(T/2) dan W(T) mendekati √0,5 ≈ 0,7071</li>
    <li>Uji variasi kuadrat rata-rata tiap lintasan mendekati T</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simpangan galat baku (standard error) taksiran rata-rata dari M lintasan adalah SE = SD / √M = √(T / M).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memperkecil galat Monte Carlo menjadi sepersepuluhnya, perbanyak jumlah replikasi lintasan M sebesar 100 kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan M = 400 lintasan pada [0, 1], galat baku rata-rata akhir adalah √(1/400) = 0,0500. Bila rata-rata empiris tercatat +0,35 (7× SE), hampir pasti ada kesalahan bias dalam skema simulasi! Untuk M = 10.000, SE = 0,0100. Latihan: hitung M minimum agar SE rata-rata pada T = 4 kurang dari 0,02.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi kualitas dasar tanpa metode reduksi varians (antithetic variates).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dengan disiplin pengecekan yang juga diterapkan di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai akurasi skema hanya dari melihat 2–3 grafik lintasan yang tampak 'bagus secara visual'.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan Konseptual dan Perangkap Pemodelan Gerak Brown</h2></summary>

<p><strong>Catatan:</strong> Bab keenam belas mengumpulkan lima kesalahan paling sering menjebak mahasiswa S1 saat mengerjakan soal maupun menerapkan gerak Brown, lengkap dengan diagnosis contoh salah dan langkah koreksi eksak.</p>

  <details>
  <summary><h3>A. Menukar varian t dengan simpangan baku √t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi kekeliruan paling mendasar berupa membagi ambang batas a dengan t alih-alih √t ketika membakukan distribusi W(t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola salah: z = a / t</li>
    <li>Pola benar: z = a / √t</li>
    <li>Cek dimensi satuan sebagai penyelamat otomatis</li>
    <li>Perbandingan dampak kesalahan pada t = 4, 9, dan 16</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(W(t) ≤ a) = Φ(a / √t), bukan Φ(a / t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali menulis pecahan pembakuan, ucapkan dalam hati 'dibagi akar waktu' dan periksa langsung tanda √ sebelum menekan kalkulator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 16 dan a = 4: jawaban benar z = 4/√16 = 1,00 sehingga P(W(16) &gt; 4) = 0,1587. Jawaban salah z = 4/16 = 0,25 memberi 0,4013 (meleset lebih dari 24 poin persentase!). Latihan: deteksi dan perbaiki kesalahan serupa pada dua soal kenaikan W(25) − W(16).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kesalahan distribusi lain.</p>

  <h4>Keterkaitan</h4>
  <p>Mengulang kewaspadaan Bab 1E dan 3B dalam bentuk diagnosis kontras.</p>

  <h4>Kesalahan umum</h4>
  <p>Terburu-buru mengira angka t di dalam N(0, t) adalah simpangan baku.</p>

  <p><strong>Sumber:</strong> Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). Introduction to Probability (ed. ke-2). Athena Scientific. ISBN 978-1-886529-23-6.</p>

  </details>

  <details>
  <summary><h3>B. Menganggap posisi pada dua waktu saling bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan kesalahan mengalikan P(W(s) &gt; 0) dengan P(W(t) &gt; 0) padahal yang saling bebas adalah kenaikannya, bukan posisinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola salah: P(W(1)&gt;0, W(4)&gt;0) = 0,5 × 0,5 = 0,25</li>
    <li>Pola benar: melibatkan korelasi ρ = √(s/t) sehingga peluang = 0,25 + arcsin(ρ)/(2π)</li>
    <li>Nilai benar untuk s=1, t=4 (ρ=0,5): 0,25 + (π/6)/(2π) = 1/3 ≈ 0,3333!</li>
    <li>Kapan perkalian sah: hanya untuk kenaikan tak beririsan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua peubah normal baku berkorelasi ρ: P(Z₁ &gt; 0, Z₂ &gt; 0) = 1/4 + (1/(2π)) arcsin(ρ) (rumus Sheppard).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum mengalikan peluang dua kejadian gerak Brown, ubah keduanya menjadi selang kenaikan; jika masih ada waktu tumpang tindih, dilarang mengalikan!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk s = 1, t = 4 (ρ = 0,5): arcsin(0,5) = π/6, sehingga P(W(1)&gt;0 dan W(4)&gt;0) = 0,25 + 1/12 = 0,3333. Jawaban keliru yang mengasumsikan bebas memberi 0,2500. Latihan: hitung P(W(1) &gt; 0 dan W(2) &gt; 0) dengan ρ = √0,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan bukti integral polar rumus Sheppard.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan perbedaan posisi vs kenaikan dari Bab 2B dan Bab 5B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira independensi kenaikan berarti posisi pada t berbeda otomatis tidak berkorelasi.</p>

  <p><strong>Sumber:</strong> Grimmett, G. R., &amp; Stirzaker, D. R. (2020). Probability and Random Processes (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1.</p>

  </details>

  <details>
  <summary><h3>C. Menyamakan peluang maksimum dengan peluang posisi akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan menjawab 'peluang melewati batas a' hanya dengan P(W(t) ≥ a) tanpa faktor 2 dari prinsip refleksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola salah: P(M(t) ≥ a) = 1 − Φ(a/√t)</li>
    <li>Pola benar: P(M(t) ≥ a) = 2(1 − Φ(a/√t))</li>
    <li>Bila posisi akhir di atas a, lintasan pasti menyentuh a; tetapi tidak sebaliknya!</li>
    <li>Uji batas a → 0⁺: rumus benar mendekati 1, rumus salah hanya 0,5!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(M(t) ≥ a) = 2 P(W(t) ≥ a) untuk semua a &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kewajaran di batas a = 0: untuk sembarang t &gt; 0, partikel hampir pasti segera melewati 0 sehingga peluang wajib mendekati 1 (bukan 0,5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 4, peluang posisi akhir melewati 1 adalah 1 − Φ(0,5) = 0,3085. Peluang pernah menyentuh atau melewati 1 adalah dua kalinya: 0,6171. Latihan: temukan kesalahan pada solusi siswa yang melaporkan peluang menyentuh −0,5 dalam 1 detik sebesar 0,3085.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk gerak Brown standar tanpa drift.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keakuratan pemakaian Bab 11B dan 12A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lintasan yang naik melampaui batas a lalu turun kembali sebelum waktu t.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>D. Salah mengartikan kontinuitas sebagai keterdiferensialan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangkal asumsi kalkulus biasa bahwa lintasan kontinu gerak Brown dapat dihitung kemiringannya, kecepatan sesaatnya, atau panjang kurvanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga akibat palsu: mengira W'(t) ada, mengira panjang kurva berhingga, mengira d(W²)=2WdW</li>
    <li>Tiga fakta benar: tak terdiferensialkan di mana pun, variasi total ∞, variasi kuadrat = t</li>
    <li>Pengecekan batas simulasi dengan memperkecil Δt</li>
    <li>Analogi dengan kurva Koch atau pantai bergerigi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada selang [0, 1], jumlah |ΔW| tumbuh seperti √n sementara jumlah (ΔW)² stabil di 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila menemui soal yang menulis integral ∫ W'(t) dt atau panjang busur ∫ √(1+(W')²) dt secara klasik, segera tandai tidak sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang analis membagi perubahan harga tiap menit ΔW dengan 1 menit lalu menganggapnya perkiraan 'kecepatan sesaat'. Ketika ia beralih ke data tiap detik, angka simpangan bakunya malah melonjak √60 ≈ 7,75 kali lebih besar! Latihan: jelaskan secara singkat mengapa fenomena lonjakan itu tidak terjadi pada kurva parabola y = t².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus Itô penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum inti konseptual Bab 6 dan 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan kaidah kalkulus Riemann biasa secara langsung ke lintasan gerak Brown.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>E. Mengira E[T_a] berhingga atau keliru dalam skala waktu GBM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki dua kekeliruan akhir: menaksir waktu tembus dengan mengira E[T_a] &lt; ∞, serta melupakan koreksi −½σ² dalam drift log-return.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekeliruan 1: mengira rata-rata waktu tembus batas a adalah a² (yang benar a² adalah waktu untuk SD = a, sedangkan E[T_a] = ∞)</li>
    <li>Kekeliruan 2: menulis S(t) = S₀ exp(μt + σW(t)) lalu mengira E[S(t)] = S₀ exp(μt)</li>
    <li>Koreksi: bedakan dengan tegas median waktu tembus (2,198 a²) dan drift log ν = μ − ½σ²</li>
    <li>Uji angka kecil untuk membuktikan kedua koreksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Median(T_a) ≈ 2,198 a² sementara E[T_a] = +∞. Untuk GBM, E[S₀ e^{νt + σW(t)}] = S₀ e^{(ν + ½σ²)t}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek silang: jika seorang rekan menulis E[S(t)] = S₀ e^{νt}, hitung nilai ekspektasi e^{σW(t)} = e^{½σ²t} &gt; 1 untuk langsung membuktikan kesalahannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan S₀ = 100, ν = 0,05, σ = 0,40, t = 1: rumus salah memberi E[S(1)] = 105,13. Rumus benar memberi E[S(1)] = 100·e^{0,05+0,08} = 113,88 (selisih lebih dari 8%). Latihan: tentukan nilai σ sehingga E[S(1)] tepat 1,2 kali median S(1).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 sebelum berlatih penuh di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat pelajaran Bab 12C dan 14C–D menjadi kebiasaan verifikasi tetap.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka E[f(X)] = f(E[X]) berlaku pada fungsi eksponensial yang cembung tegas.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu Posisi, Kenaikan, Kovariansi, dan Batas</h2></summary>

<p><strong>Catatan:</strong> Bab ketujuh belas menyajikan paket latihan bertingkat untuk menguji penguasaan seluruh rumus Bab 2–14 secara terpadu, lengkap dengan strategi verifikasi silang antar metode agar pembaca mantap sebelum memasuki kajian kasus akhir.</p>

  <details>
  <summary><h3>A. Latihan evaluasi posisi tunggal dan pita kuantil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kecepatan dan ketelitian pembakuan Z = W(t)/√t pada berbagai nilai t, batas negatif, serta pencarian ambang kuantil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima variasi pertanyaan: &lt;, &gt;, selang tak simetris, pita simetris, dan kuantil terbalik</li>
    <li>Pemeriksaan kewajaran nilai peluang relatif terhadap 0,5</li>
    <li>Uji sifat simetri P(W(t) &lt; −a) = P(W(t) &gt; a)</li>
    <li>Penerapan pada proses berskala σW(t)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X(t) = σW(t): P(|X(t)| ≤ c) = 2Φ(c / (σ√t)) − 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis nilai σ dan √t terpisah sebelum mengalikannya; hitung batas z dengan 3 desimal agar pembacaan tabel akurat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X(t) = 2W(t) pada t = 9: skala σ√t = 2×3 = 6. Peluang −3 ≤ X(9) ≤ 12 adalah Φ(2) − Φ(−0,5) = 0,6687. Batas 90% simetris adalah ±1,645 × 6 = ±9,87. Latihan: cari nilai t agar P(|2W(t)| ≤ 10) tepat sama dengan 0,95.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada gerak Brown tanpa drift.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan keterampilan inti Bab 3A–C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi hanya dengan √t sambil lupa membagi dengan faktor skala σ.</p>

  <p><strong>Sumber:</strong> Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). Introduction to Probability (ed. ke-2). Athena Scientific. ISBN 978-1-886529-23-6.</p>

  </details>

  <details>
  <summary><h3>B. Latihan penguraian kenaikan bebas dan bersyarat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengasah ketangkasan mengurai soal multiwaktu menjadi kenaikan tak beririsan serta menghitung peluang bersyarat maju waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan tiga titik waktu 0 &lt; t₁ &lt; t₂ &lt; t₃</li>
    <li>Perhitungan varian kombinasi linear dengan dua metode berbeda</li>
    <li>Peluang bersyarat W(t₂) diberikan W(t₁) = x</li>
    <li>Penggunaan sifat Markov untuk membuang data masa lalu yang tidak relevan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov(W(t), W(s)) = min(s, t); W(t₂) | W(t₁) = x ~ N(x, t₂ − t₁).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu urutkan titik waktu dari paling kecil ke paling besar sebelum mengurai kenaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui W(2) = 4 dan W(5) = 1. Hitung P(W(9) &gt; 5 | W(2)=4, W(5)=1). Hanya W(5)=1 yang relevan; Δt = 4 (SD=2), z = (5−1)/2 = 2,00, sehingga peluang = 1 − Φ(2,00) = 0,0228. Latihan: hitung Var(W(1) + 2W(4) − W(9)) dengan metode kenaikan dan metode kovariansi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kondisional waktu mundur (lihat Subbab C).</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 4 dan 5 dalam satu rangkaian.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyertakan informasi W(2) = 4 ke dalam rata-rata prediksi W(9) padahal sudah mengetahui W(5) = 1.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>C. Latihan kovariansi dan jembatan Brownian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal prediksi posisi antara dua pengamatan tetap (tengah lintasan) serta peluang maksimum jembatan Brownian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung harapan dan varian bersyarat W(s) | W(T) = y</li>
    <li>Menghitung korelasi antara dua titik pada jembatan Brownian</li>
    <li>Mengevaluasi P(max B⁰(t) ≥ a) dengan exp(−2a²)</li>
    <li>Uji konsistensi titik batas s = 0 dan s = T</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>W(s) | (W(T) = y) ~ N((s/T)y, s(T−s)/T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek silang varian di titik tengah s = T/2: nilainya wajib tepat T/4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui W(0) = 0 dan W(8) = 16. Pada s = 2: E[W(2) | W(8)=16] = 4,00 dan Var = 2×6/8 = 1,50 (SD = 1,225). Peluang W(2) berada di dalam [2, 6] adalah 2Φ(2/1,225) − 1 = 0,8975. Latihan: hitung peluang jembatan standar B⁰(t) melampaui 0,8 pada [0, 1].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk satu jembatan berujung tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 5D dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira korelasi dua titik B⁰(s) dan B⁰(t) sama dengan √(s/t).</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>D. Latihan prinsip refleksi dan peluang menembus batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang menyentuh batas satu sisi, batas dua sisi (gambler's ruin kontinu), serta harapan waktu keluar koridor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi P(M(t) ≥ a) dan P(m(t) ≤ −b)</li>
    <li>Evaluasi P(T_a &lt; T_{−b}) = b / (a+b)</li>
    <li>Evaluasi E[min(T_a, T_{−b})] = a·b / σ²</li>
    <li>Evaluasi median waktu tembus satu sisi 2,198 a² / σ²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X(t) = σW(t): P(M_X(t) ≥ a) = 2(1 − Φ(a / (σ√t))).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan membedakan apakah soal menanyakan 'batas satu sisi' (pakai refleksi 2(1−Φ)) atau 'dua sisi mana yang lebih dulu' (pakai b/(a+b)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X(t) = 2W(t), berapa peluang menyentuh +6 sebelum t = 9? Di sini σ√t = 6, sehingga a/(σ√t) = 1,00 dan peluangnya = 2(1−Φ(1)) = 0,3173. Jika ada juga batas bawah −2, peluang menyentuh +6 lebih dulu adalah 2/(6+2) = 0,25 dengan harapan waktu keluar = (6×2)/4 = 3,00. Latihan: cari peluang menyentuh batas −4 sebelum t = 16 untuk X(t) = 0,5W(t).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan rumus barrier ganda berbasis deret tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan seluruh isi Bab 11 dan 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi hasil perkalian a·b dengan σ² saat menghitung harapan waktu keluar proses berskala.</p>

  <p><strong>Sumber:</strong> Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</p>

  </details>

  <details>
  <summary><h3>E. Latihan gerak Brown dengan drift dan geometrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus distribusi normal ber-drift dan lognormal geometrik pada masalah proyeksi nilai dan rasio sinyal-ke-derau.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi P(X(t) &gt; c) untuk model aritmetika</li>
    <li>Evaluasi P(S(t) &gt; K), E[S(t)], dan Median(S(t)) untuk model geometrik</li>
    <li>Konversi parameter drift dan volatilitas saat satuan waktu diubah</li>
    <li>Uji kewajaran Median &lt; Mean</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Median(S(t)) = S₀ e^{νt} &lt; S₀ e^{(ν + ½σ²)t} = E[S(t)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan selalu kedua angka ν dan μ di awal pengerjaan soal GBM agar tidak pernah tertukar saat menghitung peluang vs menghitung rata-rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah aset bernilai S₀ = 50 mengikuti GBM dengan μ = 0,12 dan σ = 0,30 (σ² = 0,09). Maka ν = 0,12 − 0,045 = 0,075. Pada t = 4 tahun: E[S(4)] = 50·e^{0,48} = 80,80, Median = 50·e^{0,30} = 67,49, dan peluang S(4) &gt; 50 adalah 1 − Φ(−0,075×4 / (0,30×2)) = Φ(0,5) = 0,6915. Latihan: hitung peluang S(4) &gt; 100.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung harga opsi panggilan Eropa.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebelum memasuki Kajian Kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan μ = 0,12 secara langsung di dalam perhitungan peluang P(S(t) &gt; K).</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Getaran Partikel dalam Zat Cair dan Pelaporan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup merangkai seluruh teori buku ke dalam satu kajian kasus fisika terapan yang terukur: melacak satu partikel koloid satu dimensi yang berdifusi di dalam zat cair dengan koefisien difusi D tetap (sehingga σ = √(2D)). Pembaca menyusun model, mengaudit asumsi, menghitung metrik risiko keluar wadah, dan menulis laporan.</p>

  <details>
  <summary><h3>A. Deskripsi eksperimen dan penetapan parameter model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi besaran fisik eksperimen (koefisien difusi D dan arah arus ringan μ) ke dalam model gerak Brown X(t) = x₀ + μt + σW(t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterkaitan parameter difusi Einstein σ² = 2D</li>
    <li>Satuan panjang dalam mikrometer (μm) dan waktu dalam detik (s)</li>
    <li>Pemisahan skenario tanpa arus (μ = 0) dan dengan arus lemah</li>
    <li>Pencatatan asumsi suhu tetap dan bebas tumbukan antarpartikel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk koefisien difusi D = 2 μm²/s: σ = √(2D) = √4 = 2 μm/√s. Model dasar tanpa arus: X(t) = 2 W(t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu konversi nilai D ke σ = √(2D) sebelum memakai rumus buku ini agar tidak meleset sebesar faktor √2!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah partikel koloid dilepas dari titik pusat x₀ = 0 di dalam saluran mikroskopik berkoefisien difusi D = 2 μm²/s (sehingga σ = 2 μm/√s). Dalam 1 detik, variannya 2D·1 = 4 μm² (SD = 2 μm). Dalam 4 detik, variannya 16 μm² (SD = 4 μm). Latihan: hitung nilai σ bila partikel lebih besar sehingga D = 0,5 μm²/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memodelkan satu koordinat posisi x (proyeksi 1D dari gerak 3D bebas).</p>

  <h4>Keterkaitan</h4>
  <p>Mengembalikan pembaca ke fenomena Robert Brown dan Einstein di Bab 1A–B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai σ = √D alih-alih σ = √(2D) karena melupakan angka 2 dalam rumus difusi Einstein.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>B. Analisis posisi, pita keyakinan, dan kecepatan semu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sebaran posisi partikel pada t = 4 s dan t = 16 s, pita 95% keberadaan partikel, serta membandingkan variasi kuadrat terhadap variasi total.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pita 95% posisi: ±1,96 · σ√t</li>
    <li>Peluang partikel berada lebih jauh dari 6 μm di t = 9 s</li>
    <li>Perbandingan variasi kuadrat teoretis 2Dt terhadap panjang lintasan tak hingga</li>
    <li>Peringatan tidak membagi Δx/Δt kecil sebagai kecepatan sesaat klasik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X(t) = 2 W(t): P(|X(t)| ≤ 1,96 · 2√t) = 0,95.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan selalu grafik atau tabel nilai SD dan pita 95% pada tiga hingga empat waktu pengamatan berbeda untuk menonjolkan pola √t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 4 s (σ√t = 4 μm), pita 95% adalah [−7,84; +7,84] μm. Pada t = 16 s (σ√t = 8 μm), pita melebar menjadi [−15,68; +15,68] μm. Di t = 9 s (σ√t = 6 μm), peluang |X(9)| &gt; 6 μm adalah 2(1−Φ(1)) = 0,3173. Latihan: tentukan waktu t agar batas atas pita 95% mencapai tepat 19,6 μm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke gerak rotasi partikel.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan langsung Bab 3, 6, dan 7 dalam eksperimen terukur.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan 'kecepatan rata-rata partikel adalah 0 μm/s' tanpa menjelaskan bahwa jarak mutlak E[|X(t)|] justru tumbuh seperti √t.</p>

  <p><strong>Sumber:</strong> Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</p>

  </details>

  <details>
  <summary><h3>C. Peluang menyentuh dinding wadah dan waktu keluar koridor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prinsip refleksi dan rumus keluar dua sisi untuk menghitung risiko partikel menempel pada dinding penyerap wadah mikroskopik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario satu dinding di x = +8 μm dalam rentang waktu t = 16 s</li>
    <li>Skenario dua dinding di x = −4 μm dan x = +12 μm</li>
    <li>Menghitung peluang menempel dinding kanan lebih dulu dan harapan waktu keluar</li>
    <li>Evaluasi median waktu sentuh dinding satu sisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dinding di +a = 12 dan −b = −4 (σ = 2): P(T_{12} &lt; T_{−4}) = 4/16 = 0,25 dan E[τ] = (12×4)/4 = 12,00 detik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan selalu waktu observasi t terhadap E[τ] dan median T_a agar peneliti dapat memilih durasi perekaman kamera yang memadai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk satu dinding di a = 8 μm dan t = 16 s (σ√t = 8 μm): peluang partikel pernah menyentuh dinding adalah 2(1−Φ(8/8)) = 2(1−Φ(1)) = 0,3173. Median waktu menyentuh dinding adalah 2,198 × (8²/4) = 35,17 detik. Latihan: hitung harapan waktu keluar jika dinding diletakkan simetris di ±6 μm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan dinding pemantul (reflected Brownian motion).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 11 dan 12 secara utuh ke eksperimen laboratorium.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaksir peluang menyentuh dinding hanya dengan P(X(16) ≥ 8) = 0,1587 tanpa faktor refleksi 2.</p>

  <p><strong>Sumber:</strong> Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</p>

  </details>

  <details>
  <summary><h3>D. Rekonstruksi posisi antara dua bingkai kamera (jembatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan jembatan Brownian untuk memprediksi sebaran posisi partikel pada titik waktu antara dua hasil foto mikroskop yang berurutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data dua foto: X(0) = 0 μm dan X(10) = 5 μm</li>
    <li>Prediksi posisi tengah di t = 5 s beserta simpangan baku</li>
    <li>Evaluasi peluang lintasan sempat menyimpang di atas batas tertentu di antara dua foto</li>
    <li>Pengaruh ketidaktentuan jembatan terhadap pembacaan lintasan kamera berframe-rate rendah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X(t) = 2 W(t) dengan X(0) = 0 dan X(10) = 5: X(5) | X(10)=5 ~ N(2,5; σ²·5·5/10 = 10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus Bab 13C dengan mengalikan varian standar t(T−t)/T oleh faktor σ² = 2D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada titik tengah t = 5 s: harapan posisi = 2,50 μm dan varian = 4 × 2,5 = 10,00 μm² (SD = 3,162 μm). Pita 95% posisi tengah adalah 2,50 ± 6,20 μm. Tanpa pengamatan akhir X(10), variannya akan jauh lebih besar (20 μm²). Latihan: hitung ulang mean dan SD di t = 2 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke estimasi parameter difusi maksimum likelihood dari seluruh frame.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan langsung Bab 13 dalam masalah pelacakan gambar ilmiah.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan varian jembatan t(T−t)/T dengan σ² = 4.</p>

  <p><strong>Sumber:</strong> Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun laporan eksperimen berbasis bukti dan audit akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum seluruh hasil analitik kajian kasus ke dalam laporan ringkas satu halaman yang menyebutkan parameter, ketidakpastian, uji simulasi, serta keterbatasan model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur laporan: latar eksperimen, parameter model, ringkasan posisi &amp; pita 95%, analisis dinding, prediksi antar-frame, keterbatasan</li>
    <li>Pencantuman koefisien difusi D sekaligus σ = √(2D) secara eksplisit</li>
    <li>Verifikasi silang hasil analitik terhadap variasi kuadrat data simulasi (taksiran D̂)</li>
    <li>Penanda jembatan menuju Buku 29 dan persamaan Kolmogorov di Buku 30</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa akhir: (1) seluruh satuan μm dan s konsisten; (2) angka eksak dibedakan dari hampiran simulasi; (3) asumsi bebas arus dan isotropi dicatat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan satu paragraf penutup yang menjelaskan hal yang berubah apabila cairan diberi arus konveksi (drift μ ≠ 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh butir laporan: 'Pada D = 2 μm²/s (σ = 2 μm/√s), pita 95% partikel di t = 16 s adalah [−15,68; +15,68] μm. Peluang menyentuh dinding +8 μm dalam 16 s mencapai 0,3173. Pada koridor [−4, +12] μm, harapan waktu keluar adalah 12,00 s.' Latihan: tulis catatan 3 kalimat mengenai keterbatasan jika suhu cairan meningkat selama perekaman.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis laboratorium statistika nyata untuk menguji normalitas residual.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Blueprint Buku 28 dan membuka jembatan ke Buku 29–30 pada rumpun 06.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis laporan yang hanya memuat rata-rata nol tanpa mencantumkan simpangan baku, pita kuantil, dan batas model.</p>

  <p><strong>Sumber:</strong> Grimmett, G. R., &amp; Stirzaker, D. R. (2020). Probability and Random Processes (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Ross, S. M. (2023). Introduction to Probability Models (ed. ke-13). Academic Press / Elsevier. ISBN 978-0-443-18761-2.</li>
  <li>Mörters, P., &amp; Peres, Y. (2010). Brownian Motion. Cambridge University Press. ISBN 978-0-521-76018-8.</li>
  <li>Lawler, G. F. (2006). Introduction to Stochastic Processes (ed. ke-2). Chapman &amp; Hall/CRC. ISBN 978-1-58488-651-8.</li>
  <li>Grimmett, G. R., &amp; Stirzaker, D. R. (2020). Probability and Random Processes (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1.</li>
  <li>Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). Introduction to Probability (ed. ke-2). Athena Scientific. ISBN 978-1-886529-23-6.</li>
</ul>
