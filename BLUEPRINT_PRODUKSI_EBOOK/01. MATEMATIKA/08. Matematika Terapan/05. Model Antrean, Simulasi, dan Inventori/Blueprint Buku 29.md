<h1>Blueprint Buku 29: Elemen Sistem Antrean dan Notasi Kendall</h1>
<p><strong>Bidang:</strong> 01. MATEMATIKA | <strong>Cabang:</strong> 08. Matematika Terapan | <strong>Rumpun:</strong> 05. Model Antrean, Simulasi, dan Inventori | <strong>Berkas:</strong> <code>Blueprint Buku 29.md</code></p>
<p><strong>Sasaran pembaca:</strong> Mahasiswa sarjana matematika terapan, teknik industri, riset operasi, sains data, dan praktisi analisis sistem layanan yang membutuhkan landasan formal identifikasi sistem antrean serta notasi Kendall sebelum mempelajari model stasioner dan simulasi.</p>
<p><strong>Tujuan umum buku:</strong> Membangun kemampuan memetakan sistem layanan nyata ke enam elemen antrean, memformalkan proses kedatangan dan layanan, menerapkan hukum konservasi Little serta syarat kestabilan, menyusun notasi Kendall enam posisi secara konsisten, dan menyiapkan data empiris untuk pemodelan lanjutan.</p>
<p><strong>Struktur:</strong> 18 bab dan 94 subbab (variasi jumlah subbab per bab: 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 5, 5, 6, 5, 5, 6, 5, 6). Format mengikuti standar HTML murni dengan toggle terlipat interaktif, hierarki H2/H3/H4, serta delapan label Brief berurutan.</p>
<p><strong>Peta cakupan terhadap rumpun 05:</strong> Buku 29 ini fokus pada anatomi elemen sistem, proses kedatangan/layanan, disiplin antrean, hukum Little, syarat kestabilan, dan notasi Kendall. Model <em>M/M/1</em> beserta ukuran kinerjanya dibahas di Buku 30; model multi-pelayan <em>M/M/c</em> dan analisis biaya di Buku 31; sistem berkapasitas terbatas dan populasi hingga di Buku 32; simulasi peristiwa diskret di Buku 33; simulasi Monte Carlo di Buku 34; model inventori di Buku 35; serta penggantian dan pemeliharaan di Buku 36.</p>

<h2>Daftar Bab Buku 29</h2>

<details>
<summary><h2>Bab 1: Anatomi Sistem Antrean dan Pertanyaan Pemodelan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan komponen dasar sistem antrean (sumber kedatangan, baris tunggu, fasilitas layanan, dan keluaran) tanpa memasuki penurunan rumus stasioner M/M/1.</p>
  <details>
  <summary><h3>A. Enam elemen inti sistem antrean</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada enam elemen inti sistem antrean sebagai komponen kunci Bab 1 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi enam elemen utama pembentuk sistem antrean nyata: populasi sumber, proses kedatangan, mekanisme layanan, disiplin antrean, kapasitas sistem, dan perilaku pelanggan. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Populasi pemanggil (terbatas vs. tak terbatas). Pola kedatangan dan interval antar-kedatangan. Struktur server (tunggal, paralel, seri). Kapasitas ruang tunggu dan aturan disiplin layan.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan elemen sistem $\mathcal{Q} = (\mathcal{P}, \mathcal{A}, \mathcal{S}, \mathcal{D}, K, \mathcal{B})$ dengan $K$ kapasitas total (menunggu + dilayani).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan satu fasilitas layanan ke enam elemen secara berurutan sebelum memilih model matematis agar tidak mengabaikan batas ruang tunggu atau perilaku pergi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loket ATM bank di bandara memiliki populasi sangat besar (dianggap $\infty$), kedatangan acak $\lambda = 12$ nasabah/jam, $c = 2$ mesin paralel, disiplin FIFO, kapasitas ruang antre terbatas $K = 8$ orang (2 dilayani, 6 menunggu), dan potensi balking jika 6 orang sudah mengantre. Latihan: Petakan unit gawat darurat rumah sakit ke enam elemen yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung probabilitas stasioner atau ukuran kinerja numerik M/M/1 (diserahkan ke Blueprint Buku 30).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi seluruh Bab 2-18 pada Blueprint Buku 29.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai rumus antrean tak terbatas tanpa memeriksa apakah kapasitas ruang tunggu $K$ atau populasi sumber $N$ benar-benar besar.</p>
  </details>
  <details>
  <summary><h3>B. Sumber kedatangan, populasi terbatas, dan tak terbatas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sumber kedatangan, populasi terbatas, dan tak terbatas sebagai komponen kunci Bab 1 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sistem dengan populasi pemanggil tak terbatas (laju kedatangan tidak bergantung jumlah pelanggan di dalam sistem) dari populasi terbatas (finite source). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Definisi populasi sumber $N$. Pengaruh jumlah pelanggan aktif terhadap laju kedatangan efektif $\lambda_n$. Kriteria praktis pendekatan populasi tak terbatas ($N \ge 30$). Contoh mesin pabrik vs. pelanggan ritel.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada populasi terbatas berukuran $N$ dengan laju kedatangan per sumber bebas $\lambda_0$, laju efektif saat $n$ sumber berada di sistem adalah $\lambda_n = (N - n)\lambda_0$ untuk $0 \le n \le N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah kepergian 1 pelanggan ke antrean mengubah peluang kedatangan berikutnya secara berarti: hitung rasio perubahan $(\lambda_0 - \lambda_1)/\lambda_0 = 1/N$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bengkel memiliki $N = 5$ mesin cetak identik yang masing-masing rusak dengan laju $\lambda_0 = 0,10\,\text{jam}^{-1}$. Saat 0 mesin rusak, $\lambda_{\text{total}} = 0,50\,\text{jam}^{-1}$; saat 2 mesin sedang menunggu/diperbaiki, laju turun 40% menjadi $\lambda_2 = (5 - 2)(0,10) = 0,30\,\text{jam}^{-1}$. Latihan: Hitung laju efektif saat $n = 4$ mesin rusak dan bandingkan dengan asumsi konstan $0,50\,\text{jam}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian model perbaikan mesin (machine repairman) berbasis Markov tidak dibahas di buku ini (milik cabang Probabilitas dan Buku 32).</p>
  <h4>Keterkaitan</h4><p>Menentukan pengisian posisi keenam ($N$) pada notasi Kendall di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju kedatangan konstan pada armada kecil ($N = 4$ hingga $10$ unit) sehingga memprediksi antrean lebih panjang dari realitas.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan antrean fisik, antrean virtual, dan jaringan antrean</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan antrean fisik, antrean virtual, dan jaringan antrean sebagai komponen kunci Bab 1 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan baris tunggu kasatmata (fisik), antrean panggilan/antrean digital (virtual), serta sistem multi-stasiun (seri dan jaringan). [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Antrean fisik di lokasi (toko, tol, klinik). Antrean virtual (call center, antrean tiket daring, buffer paket). Aliran satu tahap (single-stage) vs. seri (tandem). Implikasi observabilitas data balking dan reneging.</p>
  <h4>Definisi &amp; notasi</h4><p>Node $i$ pada jaringan memiliki vektor kedatangan eksternal $\gamma_i$ dan probabilitas transisi $p_{ij}$ menuju node $j$ dengan $0 \le p_{ij} \le 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar diagram alir kotak-panah dari masuk hingga keluar untuk memastikan apakah suatu fasilitas merupakan sistem satu tahap atau seri beberapa server.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemeriksaan paspor bandara terdiri dari 2 tahap seri (pemindaian bagasi rata-rata 0,5 menit lalu imigrasi rata-rata 1,8 menit), sedangkan pusat panggilan layanan pelanggan merupakan antrean virtual tempat pelanggan tidak dapat melihat panjang baris secara langsung. Latihan: Identifikasi 2 contoh antrean fisik dan 2 antrean virtual yang menyulitkan pengamatan jumlah pelanggan yang batal (balking).</p>
  <h4>Batas Cakupan</h4><p>Analisis jaringan Jackson dan teorema Burke berada di luar ruang lingkup Blueprint Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan topologi layanan pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan antrean virtual tanpa tampilan posisi dengan antrean fisik saat memodelkan perilaku penolakan masuk (balking).</p>
  </details>
  <details>
  <summary><h3>D. Pemisahan kondisi transien dan keadaan tunak (steady state)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemisahan kondisi transien dan keadaan tunak (steady state) sebagai komponen kunci Bab 1 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan antara periode pemanasan awal (transien) ketika waktu $t$ masih kecil dengan perilaku jangka panjang (steady state). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Definisi transien: distribusi peluang $P_n(t)$ bergantung pada $t$ dan kondisi awal $n_0$. Definisi steady state: $\lim_{t \to \infty} P_n(t) = P_n$. Syarat perlu kestabilan jangka panjang $\rho \lt 1$ untuk sistem berkapasitas tak terbatas. Kasus sistem yang hanya beroperasi di jam sibuk (non-stasioner).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio utilisasi dasar $\rho = \lambda / (c\mu)$ dengan $\lambda$ laju kedatangan ($\text{pelanggan}/\text{waktu}$), $\mu$ laju layanan per server, dan $c$ jumlah server paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menggunakan asumsi steady state, periksa apakah $\rho \lt 1$ dan apakah durasi jendela pengamatan cukup panjang (umumnya puluhan kali waktu layanan rata-rata).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Restoran makan siang beroperasi selama 2 jam dengan $\lambda = 30$ pelanggan/jam dan kapasitas 2 kasir masing-masing $\mu = 16$ pelanggan/jam ($\rho = 30/32 = 0,9375$). Karena jendela sibuk hanya 2 jam ($60 \times 2 = 120$ menit vs. waktu layanan 3,75 menit) dan dimulai dari kondisi kosong, sistem masih berada dalam fase transien. Latihan: Hitung nilai $\rho$ jika $\lambda = 35$ pelanggan/jam dan jelaskan mengapa steady state tidak tercapai.</p>
  <h4>Batas Cakupan</h4><p>Analisis solusi transien eksplisit berbasis fungsi Bessel berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat wajib validitas sebelum memodelkan M/M/1 (Buku 30) dan M/M/c (Buku 31).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus antrean jangka panjang pada data jam sibuk singkat atau saat utilisasi $\rho \ge 1$.</p>
  </details>
  <details>
  <summary><h3>E. Perumusan masalah operasional dan metrik keputusan awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perumusan masalah operasional dan metrik keputusan awal sebagai komponen kunci Bab 1 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan keluhan operasional (antrean panjang, ruang penuh, server menganggur) menjadi variabel terukur sebelum pengumpulan data. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Daftar pertanyaan pemodelan: kapasitas, waktu tunggu, dan pemanfaatan. Pemilihan satuan waktu seragam (menit, jam, hari). Perbedaan metrik rata-rata ($W_q$) dan metrik kuantil/SLA ($P(W_q \le 5\text{ menit})$). Kesesuaian batas keputusan manajerial.</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik tingkat layanan (SLA): $SL(\tau) = P(W_q \le \tau)$ dengan ambang tunggu target $\tau > 0$ dalam satuan waktu yang sama dengan $W_q$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel spesifikasi model berisi: definisi satu 'pelanggan', definisi satu 'server', satuan waktu tunggal, serta satu metrik utama yang akan dioptimalkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Klinik gigi menerima keluhan ruang tunggu penuh; pertanyaan pemodelan bukan 'berapa kursi?', melainkan 'pada $\lambda = 6$ pasien/jam dan layanan 12 menit, apakah $P(W_q \le 15\text{ menit}) \ge 0,90$ jika dibuka 2 dokter?'. Latihan: Ubah keluhan 'kasir minimarket terlalu lambat' menjadi satu metrik rata-rata dan satu metrik SLA.</p>
  <h4>Batas Cakupan</h4><p>Optimasi biaya tunggu versus biaya server secara numerik dibahas di Blueprint Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 2 mengenai pengukuran waktu dan laju kedatangan.</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan data rata-rata harian untuk menjawab masalah antrean yang sebenarnya hanya terjadi selama 90 menit puncak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Proses Kedatangan: Laju, Interval, dan Homogenitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara mencatat, mengukur, dan memverifikasi pola kedatangan pelanggan dari data log waktu tanpa membuktikan sifat teorema limit Poisson.</p>
  <details>
  <summary><h3>A. Hubungan laju kedatangan dan waktu antar-kedatangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan laju kedatangan dan waktu antar-kedatangan sebagai komponen kunci Bab 2 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan timbal balik antara laju kedatangan $\lambda$ dan rata-rata waktu antar-kedatangan $E[A]$. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Definisi waktu antar-kedatangan $A_i = t_i - t_{i-1}$. Hubungan $\lambda = 1 / E[A]$. Konversi satuan waktu yang konsisten. Dampak pencilan (outlier) waktu antar-kedatangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika tercatat $m$ kedatangan dalam durasi $T$, estimator laju rata-rata $\hat{\lambda} = m / T$ dan rata-rata waktu antar-kedatangan $\bar{A} = \frac{1}{m-1}\sum_{i=2}^{m}(t_i - t_{i-1})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan seluruh stempel waktu ke satu satuan kontinu (misalnya menit desimal) sebelum menghitung selisih $A_i = t_i - t_{i-1}$ dan laju $\hat{\lambda}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam pengamatan 120 menit di apotek tercatat 30 kedatangan pelanggan; maka $\hat{\lambda} = 30 / 120 = 0,25$ pelanggan/menit (setara 15 pelanggan/jam) dan rata-rata waktu antar-kedatangan $E[A] = 1 / 0,25 = 4,0$ menit. Latihan: Jika waktu antar-kedatangan rata-rata adalah 75 detik, hitung laju kedatangan dalam pelanggan/jam.</p>
  <h4>Batas Cakupan</h4><p>Pengujian hipotesis parametrik lanjutan untuk ukuran sampel kecil diserahkan ke cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan simbol posisi pertama ($A$) pada notasi Kendall di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membagi jumlah kedatangan dengan jam kerja total termasuk jam tutup atau jeda istirahat sehingga menurunkan taksiran $\hat{\lambda}$.</p>
  </details>
  <details>
  <summary><h3>B. Ciri kedatangan Poisson dan sifat tanpa memori</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ciri kedatangan poisson dan sifat tanpa memori sebagai komponen kunci Bab 2 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali karakteristik empiris kedatangan acak Poisson (independen, stasioner, tanpa kedatangan serentak) serta konsekuensi distribusinya. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Tiga sifat inti proses Poisson homogen. Distribusi jumlah kedatangan $N(t) \sim \text{Poisson}(\lambda t)$. Distribusi waktu antar-kedatangan $A \sim \text{Eksponensial}(\lambda)$. Sifat tanpa memori: $P(A > s + t \mid A > s) = P(A > t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang tepat $n$ kedatangan dalam interval panjang $t$: $P(N(t) = n) = \frac{(\lambda t)^n e^{-\lambda t}}{n!}$ untuk $n = 0, 1, 2, \dots$, dengan $E[N(t)] = \text{Var}(N(t)) = \lambda t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat dispersi dari cacahan per blok waktu sama panjang: hitung rasio variansi terhadap rata-rata (indeks dispersi $D = s^2 / \bar{x}$); nilai dekat 1 konsisten dengan Poisson.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada laju $\lambda = 4$ nasabah/jam, peluang tidak ada nasabah datang dalam 30 menit ($t = 0,5$ jam) adalah $P(N(0,5) = 0) = e^{-4(0,5)} = e^{-2} \approx 0,1353$ (13,53%). Peluang tepat 2 nasabah datang dalam 30 menit adalah $(2^2 e^{-2})/2! = 2 e^{-2} \approx 0,2707$ (27,07%). Latihan: Hitung peluang minimal 1 kedatangan dalam interval 15 menit.</p>
  <h4>Batas Cakupan</h4><p>Bukti konstruktif sifat konvergensi binomial ke Poisson menjadi materi cabang Probabilitas.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman simbol $M$ pada posisi pertama notasi Kendall.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kedatangan terjadwal (janji temu dokter) sebagai proses Poisson sehingga membesar-besarkan variabilitas antrean.</p>
  </details>
  <details>
  <summary><h3>C. Kedatangan deterministik dan jadwal teratur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kedatangan deterministik dan jadwal teratur sebagai komponen kunci Bab 2 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi proses kedatangan berinterval tetap ($D$) seperti konveyor pabrik, bus terjadwal, dan jadwal janji temu disiplin. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Definisi variansi nol pada interval antar-kedatangan $A = 1/\lambda$. Koefisien variasi $c_a = \sigma_A / E[A] = 0$. Perbedaan sistem $D/M/1$ vs. $M/M/1$ secara kualitatif. Dampak keterlambatan kecil (jitter) terhadap jadwal deterministik.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien variasi waktu antar-kedatangan: $c_a = \frac{\sigma_A}{E[A]}$; bernilai $0$ untuk deterministik ($D$), $1$ untuk eksponensial ($M$), dan $0 \lt c_a \lt 1$ untuk lebih teratur (misalnya Erlang $E_k$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata $\bar{A}$ dan simpangan baku $s_A$ dari log kedatangan; jika $c_a \lt 0,3$, pertimbangkan klasifikasi mendekati deterministik atau Erlang orde tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Unit pengemasan menerima kotak tepat setiap 3 menit ($E[A] = 3,0$ menit, $\sigma_A = 0,0$ menit), maka $\lambda = 20$ kotak/jam dan $c_a = 0$. Jika terdapat jitter acak dengan $\sigma_A = 0,45$ menit, maka $c_a = 0,45 / 3,0 = 0,15$ (jauh lebih teratur daripada Poisson dengan $c_a = 1,0$). Latihan: Hitung $c_a$ untuk interval kedatangan dengan rata-rata 10 menit dan simpangan baku 6 menit.</p>
  <h4>Batas Cakupan</h4><p>Rumus kinerja analitik antrean $D/M/1$ dan $D/D/1$ lanjutan dibahas di literatur teori antrean lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum klasifikasi simbol $A$ bersama Poisson ($M$) dan Umum ($G$).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua kedatangan reguler memiliki $c_a = 0$ meskipun ada keterlambatan lalu lintas besar.</p>
  </details>
  <details>
  <summary><h3>D. Kedatangan berkelompok (bulk arrival) dan ukuran batch</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kedatangan berkelompok (bulk arrival) dan ukuran batch sebagai komponen kunci Bab 2 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan situasi ketika pelanggan tiba dalam rombongan ($X$ unit sekaligus), seperti penumpang bus, keluarga di restoran, atau paket data. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Perbedaan laju kedatangan kelompok $\lambda_g$ dan laju kedatangan individu $\lambda = \lambda_g E[X]$. Distribusi ukuran kelompok $X \ge 1$. Notasi $M^{[X]}$ pada sistem Kendall. Dampak ledakan (burstiness) pada puncak antrean.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju kedatangan individu efektif: $\lambda_{\text{ind}} = \lambda_g \sum_{x=1}^{\infty} x \, P(X = x) = \lambda_g E[X]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat waktu kedatangan dan ukuran rombongan $X_i$ sebagai pasangan $(t_i, X_i)$ terpisah; jangan memecah satu rombongan menjadi $X_i$ kedatangan independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Shuttle bandara tiba rata-rata $\lambda_g = 4$ kali/jam dengan ukuran rombongan $X = 3$ (peluang 0,5) atau $X = 6$ (peluang 0,5). Maka $E[X] = 0,5(3) + 0,5(6) = 4,5$ orang/shuttle dan laju individu efektif $\lambda_{\text{ind}} = 4 \times 4,5 = 18$ orang/jam. Latihan: Jika $P(X=2)=0,6$, $P(X=4)=0,3$, dan $P(X=5)=0,1$ dengan $\lambda_g = 5$/jam, hitung $\lambda_{\text{ind}}$.</p>
  <h4>Batas Cakupan</h4><p>Turunan fungsi pembangkit momen untuk antrean $M^{[X]}/M/1$ berada di luar cakupan buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perluasan notasi Kendall pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kedatangan penumpang bus sebagai kedatangan Poisson tunggal sehingga meremehkan lonjakan panjang antrean seketika.</p>
  </details>
  <details>
  <summary><h3>E. Kedatangan tak stasioner dan variasi jam sibuk</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kedatangan tak stasioner dan variasi jam sibuk sebagai komponen kunci Bab 2 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi pola laju kedatangan yang berubah menurut jam atau hari ($\lambda(t)$) dan memotong horizon pengamatan menjadi blok quasi-stasioner. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Profil beban harian (peak vs. off-peak). Metode pemotongan jendela waktu tetap (time-block piecewise constant). Pemilihan lebar jendela agar sampel cukup namun variasi kecil. Tanda bahaya jika merata-ratakan jam puncak dan jam sepi.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju kedatangan rata-rata terbobot pada $J$ blok waktu berdurasi $T_j$: $\bar{\lambda} = \frac{\sum_{j=1}^{J} \lambda_j T_j}{\sum_{j=1}^{J} T_j}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot histogram kedatangan per 30 atau 60 menit sepanjang hari kerja; jika laju puncak melebihi 1,5 kali rata-rata harian, modelkan blok puncak secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kafe mencatat 2 jam pagi sepi ($\lambda_1 = 10$/jam), 2 jam siang sibuk ($\lambda_2 = 40$/jam), dan 4 jam sore sedang ($\lambda_3 = 15$/jam). Rata-rata harian hanyalah $(20 + 80 + 60)/8 = 20$/jam, padahal di blok puncak lajunya 2 kali lipat ($40$/jam). Latihan: Hitung rata-rata harian jika blok sibuk diperpanjang menjadi 3 jam.</p>
  <h4>Batas Cakupan</h4><p>Simulasi proses Poisson tak homogen (thinning algorithm) dibahas di Blueprint Buku 33 dan Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke Bab 13 tentang verifikasi data empiris.</p>
  <h4>Kesalahan umum</h4><p>Merancang jumlah server memakai rata-rata harian sehingga memicu kemacetan berat setiap jam makan siang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Proses Layanan: Waktu Layanan, Variabilitas, dan Kapasitas Server</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pengukuran waktu layanan murni, membedakannya dari waktu tunggu, serta memahami dampak variabilitas layanan terhadap perilaku antrean.</p>
  <details>
  <summary><h3>A. Laju layanan per server dan waktu layanan rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada laju layanan per server dan waktu layanan rata-rata sebagai komponen kunci Bab 3 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi waktu layanan rata-rata $E[S]$ menjadi laju layanan per server $\mu$ dan membedakannya dari laju efektif gabungan sistem. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Definisi waktu layanan murni $S$ (mulai dilayani hingga selesai). Hubungan $\mu = 1 / E[S]$. Kapasitas maksimum sistem $c$ server paralel sebesar $c\mu$. Pemisahan waktu layanan dari waktu tunggu dan waktu berjalan pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju layanan per server: $\mu = \frac{1}{E[S]}$; kapasitas layanan total untuk $c$ server identik: $\mu_{\text{tot}} = c\mu$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur $S_i = t_{\text{selesai}, i} - t_{\text{mulai layan}, i}$ langsung pada meja server; pastikan waktu berjalan pelanggan ke loket tidak hilang atau tertumpuk ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu kasir memerlukan rata-rata $E[S] = 2,5$ menit/pelanggan, sehingga $\mu = 1/2,5 = 0,40$ pelanggan/menit ($24$ pelanggan/jam). Dengan $c = 3$ kasir identik, kapasitas gabungan menjadi $3 \times 24 = 72$ pelanggan/jam. Latihan: Jika sebuah loket melayani rata-rata 18 berkas/jam, hitung $E[S]$ dalam menit dan detik.</p>
  <h4>Batas Cakupan</h4><p>Kasus server heterogen dengan laju berbeda $\mu_1 \ne \mu_2$ dibahas pada Bab 6 sebagai variasi arsitektur.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan simbol posisi kedua ($B$) pada notasi Kendall di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membagi total pelanggan selesai dengan total waktu tutup loket saat server sempat menganggur sehingga meremehkan $\mu$ sejati.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi layanan eksponensial, Erlang, dan deterministik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada distribusi layanan eksponensial, erlang, dan deterministik sebagai komponen kunci Bab 3 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tiga profil waktu layanan paling lazim berdasarkan koefisien variasi $c_s = \sigma_S / E[S]$. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Layanan eksponensial ($M$, $c_s = 1$): variasi sangat tinggi. Layanan Erlang-$k$ ($E_k$, $c_s = 1/\sqrt{k}$): $k$ tahap eksponensial seri. Layanan deterministik ($D$, $c_s = 0$): otomatis/mesin tepat waktu. Pemilihan kandidat distribusi berdasarkan bentuk histogram.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien variasi layanan: $c_s = \frac{\sigma_S}{E[S]}$; untuk distribusi Erlang dengan parameter bentuk $k \in \mathbb{Z}^+$, berlaku $c_s^2 = \frac{1}{k}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $c_s^2$ dari data layanan; jika $c_s^2 \approx 1$ gunakan kandidat $M$, jika $c_s^2 \approx 1/k$ (bilangan bulat $k \ge 2$) gunakan kandidat $E_k$, jika $c_s^2 \lt 0,05$ gunakan kandidat $D$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proses cuci mobil otomatis berlangsung tepat 6 menit ($c_s = 0$, tipe $D$). Pemeriksaan 3 tahap identik dengan total rata-rata 6 menit (masing-masing eksponensial 2 menit) merupakan $E_3$ dengan $\sigma_S = 6/\sqrt{3} \approx 3,46$ menit dan $c_s^2 = 1/3 \approx 0,333$. Latihan: Tentukan orde Erlang $k$ yang paling mendekati data layanan dengan $E[S] = 10$ menit dan $\sigma_S = 5$ menit.</p>
  <h4>Batas Cakupan</h4><p>Penurunan rumus Pollaczek-Khinchine untuk $M/G/1$ hanya disinggung konseptual di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke pemetaan simbol $B$ pada notasi Kendall.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan asumsi eksponensial ($M$) untuk proses mesin otomatis sehingga melebih-lebihkan antrean.</p>
  </details>
  <details>
  <summary><h3>C. Dampak variabilitas layanan terhadap panjang antrean</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada dampak variabilitas layanan terhadap panjang antrean sebagai komponen kunci Bab 3 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan secara kuantitatif mengapa pengurangan simpangan baku $\sigma_S$ dapat memangkas waktu tunggu tanpa menambah server. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Peran faktor variabilitas $(c_a^2 + c_s^2)/2$ pada antrean umum. Perbandingan waktu tunggu layanan $D$ ($c_s = 0$) vs. $M$ ($c_s = 1$) pada $M/G/1$. Konsep standardisasi proses (SOP) untuk menurunkan $c_s$. Batas perbaikan bila kedatangan sendiri tetap acak.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio waktu tunggu aproksimasi Kingman antara dua profil layanan pada $\rho$ dan $c_a$ sama: $\frac{W_q(c_{s2})}{W_q(c_{s1})} \approx \frac{c_a^2 + c_{s2}^2}{c_a^2 + c_{s1}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menganalisis lonjakan waktu tunggu, bandingkan dua opsi: meningkatkan $\mu$ rata-rata vs. memangkas variabilitas $\sigma_S$ lewat SOP atau otomatisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kedatangan Poisson ($c_a = 1$) dan utilisasi sama, jika layanan diubah dari eksponensial ($c_s = 1$) menjadi deterministik ($c_s = 0$), faktor variabilitas turun dari $(1 + 1)/2 = 1,0$ menjadi $(1 + 0)/2 = 0,5$, sehingga rata-rata waktu tunggu dalam antrean terpotong tepat 50%. Latihan: Hitung persentase penurunan perkiraan $W_q$ jika $c_s$ diturunkan dari $1,2$ menjadi $0,4$ pada $c_a = 1$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi heavy-traffic Kingman penuh untuk $G/G/c$ menjadi cakupan lanjutan di luar buku pengantar.</p>
  <h4>Keterkaitan</h4><p>Memperkuat alasan pencatatan $\sigma_S$ (bukan hanya rata-rata) pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira rata-rata layanan 5 menit yang konsisten menghasilkan antrean sama dengan layanan 1 menit atau 9 menit yang rata-ratanya juga 5 menit.</p>
  </details>
  <details>
  <summary><h3>D. Waktu henti, pergantian giliran, dan waktu persiapan (setup)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada waktu henti, pergantian giliran, dan waktu persiapan (setup) sebagai komponen kunci Bab 3 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani komponen non-produktif server (istirahat, rusak, pergantian shift, setup) agar laju layanan efektif tidak terlalu optimistis. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Perbedaan laju nominal $\mu_{\text{nom}}$ dan laju efektif $\mu_{\text{ef}}$. Pemodelan fraksi ketersediaan server $A = \text{MTBF}/(\text{MTBF}+\text{MTTR})$. Penggabungan waktu setup ke waktu layanan untuk layanan per batch. Dampak server beristirahat terhadap antrean aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju layanan efektif setelah memperhitungkan ketersediaan server $A \in (0, 1]$: $\mu_{\text{ef}} = A \cdot \mu_{\text{nom}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu kurangkan waktu persiapan, pembersihan, atau kerusakan berulang untuk menghitung $\mu_{\text{ef}}$ sebelum menentukan utilisasi $\rho$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loket servis memiliki laju nominal $\mu_{\text{nom}} = 20$ unit/jam, namun tiap jam digunakan 6 menit untuk pengarsipan sehingga ketersediaan aktif $A = 54/60 = 0,90$. Maka $\mu_{\text{ef}} = 0,90 \times 20 = 18$ unit/jam. Latihan: Jika sebuah mesin bekerja 45 menit lalu butuh 5 menit setup setiap siklus, hitung rasio ketersediaan $A$ dan kapasitas efektif jika laju nominalnya 30 unit/jam.</p>
  <h4>Batas Cakupan</h4><p>Model keandalan komponen berbasis distribusi Weibull/MTBF rinci menjadi ruang lingkup Rumpun 02 (Buku 13).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemeriksaan konsistensi data input pada Bab 13 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jeda istirahat atau pergantian shift sehingga desain kapasitas terlihat aman padahal utilisasi sebenarnya $\ge 1$.</p>
  </details>
  <details>
  <summary><h3>E. Laju layanan bergantung keadaan (state-dependent service)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada laju layanan bergantung keadaan (state-dependent service) sebagai komponen kunci Bab 3 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali situasi ketika server bekerja lebih cepat (penambahan bantuan) atau lebih lambat (kelelahan/kepadatan) saat antrean memanjang. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Notasi laju layanan $\mu_n$ saat $n$ pelanggan di sistem. Contoh percepatan layanan pada kasir yang membuka kantong cepat saat baris $> 5$. Contoh perlambatan akibat kelelahan atau kepadatan ruang kerja. Indikasi empiris perubahan $\mu_n$ terhadap panjang antrean $n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata layanan bersyarat pada kelas panjang antrean: $\mu_n = \frac{1}{E[S \mid N = n]}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan catatan waktu layanan menjadi dua pita (antrean pendek vs. antrean panjang) lalu bandingkan rata-rata keduanya; selisih besar menandakan ketergantungan keadaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apotek melayani 10 resep/jam saat antrean $n \le 3$. Ketika $n \ge 4$, apoteker kedua membantu pengemasan sehingga laju melonjak menjadi $\mu_n = 15$ resep/jam. Latihan: Hitung persentase kenaikan kapasitas layanan saat $n \ge 4$ dan identifikasi satu contoh sistem yang justru melambat saat $n$ tinggi.</p>
  <h4>Batas Cakupan</h4><p>Penurunan persamaan keseimbangan detail untuk birth-death state-dependent umum dibahas di cabang Probabilitas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis asumsi parameter sebelum masuk ke disiplin antrean di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengestimasi satu $\mu$ tunggal pada data yang sebenarnya mencampur mode normal dan mode percepatan darurat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Disiplin Antrean dan Aturan Prioritas Layanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan bagaimana server memilih pelanggan berikutnya dari baris tunggu beserta dampak keadilan dan waktu tunggu relatif antar-kelas.</p>
  <details>
  <summary><h3>A. FIFO, LIFO, dan SIRO: mekanika dan pengaruh pada variansi tunggu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fifo, lifo, dan siro: mekanika dan pengaruh pada variansi tunggu sebagai komponen kunci Bab 4 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tiga disiplin non-prioritas: First-In First-Out (FIFO), Last-In First-Out (LIFO), dan Service-In Random Order (SIRO). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Mekanisme pemilihan pelanggan pada FIFO, LIFO, dan SIRO. Fakta invarian rata-rata $W_q$ untuk disiplin non-preemptif tanpa memandang waktu layanan. Perbedaan besar pada variansi waktu tunggu ($\text{Var}(W_q)$). Kesesuaian etis dan teknis tiap disiplin.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem tak berprioritas dengan layanan independen, berlaku hubungan rata-rata $E[W_q^{\text{FIFO}}] = E[W_q^{\text{LIFO}}] = E[W_q^{\text{SIRO}}]$, tetapi $\text{Var}(W_q^{\text{FIFO}}) \lt \text{Var}(W_q^{\text{SIRO}}) \lt \text{Var}(W_q^{\text{LIFO}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah server mengambil entitas dari depan antrean, puncak tumpukan, atau secara acak; catat simbol tiga-empat huruf yang tepat untuk posisi keempat Kendall.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gudang menyimpan palet semen dengan metode LIFO di satu lorong sempit. Walau rata-rata lama simpan seluruh palet bisa sama dengan gudang FIFO, palet paling belakang dapat tertahan berminggu-minggu dan rusak. Latihan: Urutkan FIFO, LIFO, dan SIRO dari risiko keluhan ketidakadilan tertinggi hingga terendah pada loket pelayanan publik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan ekspresi eksplisit transformasi Laplace untuk $\text{Var}(W_q^{\text{LIFO}})$.</p>
  <h4>Keterkaitan</h4><p>Menetapkan pengisian posisi keempat ($D$) pada notasi Kendall di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira mengubah disiplin FIFO ke LIFO akan menurunkan rata-rata waktu tunggu seluruh pelanggan.</p>
  </details>
  <details>
  <summary><h3>B. Prioritas non-preemptif dan aturan pemilihan kelas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada prioritas non-preemptif dan aturan pemilihan kelas sebagai komponen kunci Bab 4 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan sistem dengan kelas pelanggan berbeda (misalnya VIP vs. reguler) ketika layanan yang sedang berjalan tidak boleh dipotong. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Definisi non-preemptive (head-of-line priority). Penomoran kelas $1, 2, \dots, r$ dengan kelas 1 tertinggi. Laju kedatangan tiap kelas $\lambda_j$ dan total $\lambda = \sum \lambda_j$. Dampak pada waktu tunggu kelas rendah saat porsi kelas tinggi besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi kumulatif hingga kelas $k$: $\sigma_k = \sum_{j=1}^{k} \rho_j$ dengan $\rho_j = \lambda_j / \mu_j$ dan syarat kestabilan total $\sigma_r \lt 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kontribusi utilisasi masing-masing kelas secara terpisah agar dapat memeriksa apakah kelas bawah terancam mengalami antrean tak terhingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bengkel menerima layanan darurat kelas 1 ($\lambda_1 = 2$/jam, $\mu_1 = 10$/jam, $\rho_1 = 0,20$) dan servis rutin kelas 2 ($\lambda_2 = 6$/jam, $\mu_2 = 10$/jam, $\rho_2 = 0,60$). Utilisasi total $\sigma_2 = 0,20 + 0,60 = 0,80 \lt 1$ sehingga sistem stabil, namun kelas 2 hanya merasakan kapasitas sisa $1 - 0,20 = 0,80$ (80%). Latihan: Jika $\lambda_1$ naik menjadi $5$/jam, tentukan $\sigma_2$ dan status kestabilan.</p>
  <h4>Batas Cakupan</h4><p>Rumus Cobham eksplisit untuk setiap kelas dibahas dalam literatur antrean lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembedaan terhadap prioritas preemptif di subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan seluruh pelanggan tanpa batas ke kelas VIP sehingga menghapus manfaat prioritas itu sendiri.</p>
  </details>
  <details>
  <summary><h3>C. Prioritas preemptif (preemptive-resume vs. preemptive-repeat)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada prioritas preemptif (preemptive-resume vs. preemptive-repeat) sebagai komponen kunci Bab 4 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme interupsi layanan ketika pelanggan berprioritas lebih tinggi tiba dan langsung mengambil alih server. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Preemptive-resume: pekerjaan yang tertunda dilanjutkan dari titik terhenti. Preemptive-repeat: pekerjaan diulang dari awal setelah interupsi. Dampak waktu buang (overhead) akibat pengulangan. Contoh IGD rumah sakit dan penjadwalan CPU.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada preemptive-resume, total waktu kerja kelas rendah tetap $S_2$; pada preemptive-repeat dengan $m$ interupsi, waktu kerja total menjadi $S_2^{\text{tot}} = S_2 + \sum_{i=1}^{m} S_{2,\text{ulang},i}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan aturan bisnis ketika pasien/tugas berprioritas tinggi datang: apakah tugas sebelumnya disimpan (resume), dibuang (repeat), atau diselesaikan dulu (non-preemptive).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dokter IGD sedang menjahit luka ringan selama 20 menit (preemptive-resume) ketika pasien henti jantung tiba selama 12 menit. Total waktu hingga jahitan selesai terhitung sejak awal menjadi $20 + 12 = 32$ menit tanpa kerja yang terbuang; namun bila prosedur steril harus diulang dari awal setelah 8 menit awal terputus, tambahan waktu buang menjadi 8 menit. Latihan: Sebutkan 1 contoh preemptive-resume dan 1 preemptive-repeat di lingkungan kampus atau kantor.</p>
  <h4>Batas Cakupan</h4><p>Penurunan distribusi waktu penyelesaian preemptive-repeat-different berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum simbol disiplin prioritas (<code>PR</code>) pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan model non-preemptif untuk memprediksi waktu tunggu pasien darurat di IGD yang jelas bersifat preemptif.</p>
  </details>
  <details>
  <summary><h3>D. Aturan penjadwalan berbasis durasi: SPT dan LPT</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada aturan penjadwalan berbasis durasi: spt dan lpt sebagai komponen kunci Bab 4 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan peran Shortest Processing Time (SPT) dalam meminimalkan rata-rata waktu tunggu saat durasi layanan dapat diketahui atau diperkirakan. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Prinsip SPT: dahulukan pekerjaan tercepat. Prinsip LPT: dahulukan pekerjaan terlama (balancing beban paralel). Trade-off antara rata-rata $W_q$ rendah vs. kelaparan (starvation) tugas panjang. Kasir ekspres minimarket sebagai bentuk SPT parsial.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata waktu alir $m$ pekerjaan berurutan: $\bar{F} = \frac{1}{m}\sum_{i=1}^{m} C_i$ dengan $C_i = \sum_{j=1}^{i} p_{(j)}$, minimum saat $p_{(1)} \le p_{(2)} \le \dots \le p_{(m)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan satu batch pekerjaan statis menurut durasi menaik (SPT) lalu bandingkan $\bar{F}$ terhadap urutan kedatangan (FIFO) untuk menilai potensi penghematan waktu tunggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga berkas dengan durasi $15, 3, 6$ menit masuk berurutan (FIFO): waktu selesai $15, 18, 24$, rata-rata $\bar{F} = 57/3 = 19,0$ menit. Dengan SPT ($3, 6, 15$): waktu selesai $3, 9, 24$, rata-rata $\bar{F} = 36/3 = 12,0$ menit (hemat 36,8%). Latihan: Hitung $\bar{F}$ untuk urutan LPT ($15, 6, 3$).</p>
  <h4>Batas Cakupan</h4><p>Penjadwalan dinamis SRPT dan teori kompleksitas mesin paralel dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan hubungan praktis antara aturan disiplin dan pengelompokan jalur layanan di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan SPT murni di ruang publik tanpa batas waktu maksimum sehingga pelanggan bertransaksi besar menunggu selamanya.</p>
  </details>
  <details>
  <summary><h3>E. Disiplin hibrida dan batas kelaparan (aging / batas tunggu)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada disiplin hibrida dan batas kelaparan (aging / batas tunggu) sebagai komponen kunci Bab 4 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanisme gabungan seperti kuota bergantian, aging (kenaikan prioritas seiring lama tunggu), atau jalur khusus agar kelas rendah tidak terabaikan. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Masalah starvation pada prioritas ketat. Mekanisme aging: prioritas efektif meningkat menurut $W_i$. Rasio giliran (round-robin / weighted fair queueing). Kepatuhan regulasi atau etika layanan publik.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor prioritas dinamis (aging): $P_i(t) = P_{i,0} + \alpha (t - t_{i,\text{tiba}})$ dengan $\alpha > 0$ laju kenaikan prioritas per menit tunggu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur persentil ke-95 waktu tunggu kelas terendah ($W_{q,95}$); bila melampaui ambang toleransi, aktifkan aturan aging atau kuota minimum (misal 1 dari setiap 4 panggilan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loket bank memberi skor awal VIP $P_{1,0} = 10$ dan reguler $P_{2,0} = 0$, dengan aging $\alpha = 1$/menit. Pelanggan reguler yang telah menunggu 12 menit memperoleh skor $0 + 12 = 12 > 10$, sehingga berhak dilayani mendahului nasabah VIP yang baru datang. Latihan: Tentukan waktu tunggu minimum agar pelanggan reguler ($P_{2,0}=2$) menyamai nasabah prioritas ($P_{1,0}=14$) jika $\alpha = 1,5$/menit.</p>
  <h4>Batas Cakupan</h4><p>Implementasi algoritma penjadwalan sistem operasi menjadi cakupan bidang 08 Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum membahas perilaku pelanggan pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan laju aging $\alpha$ terlalu kecil sehingga tidak pernah tercapai dalam jam kerja normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kapasitas Sistem dan Perilaku Pelanggan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batasan ruang tunggu ($K$) serta reaksi manusia ketika menghadapi antrean panjang: balking, reneging, dan jockeying.</p>
  <details>
  <summary><h3>A. Kapasitas ruang tunggu terbatas ($K$) dan penolakan (blocking)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kapasitas ruang tunggu terbatas ($k$) dan penolakan (blocking) sebagai komponen kunci Bab 5 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kapasitas total sistem $K$ dari kapasitas ruang tunggu $K - c$ dan memodelkan kehilangan pelanggan akibat ruang penuh. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Arti $K$ pada notasi Kendall: pelanggan dilayani ditambah menunggu. Kapasitas antre murni $K_q = K - c$. Perbedaan laju kedatangan eksternal $\lambda$ dan laju efektif $\lambda_{\text{ef}} = \lambda(1 - P_K)$. Contoh parkir terbatas, tempat tidur RS, dan saluran telepon.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju kedatangan efektif masuk ke sistem: $\lambda_{\text{ef}} = \lambda (1 - P_K)$ dan laju kehilangan pelanggan: $\lambda_{\text{hilang}} = \lambda P_K$, dengan $P_K$ peluang sistem penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu konfirmasi apakah $K$ pada survei lapangan hanya menghitung kursi tunggu atau ikut menghitung server aktif agar posisi kelima notasi Kendall tidak meleset sebesar $c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Klinik memiliki $c = 2$ dokter dan 6 kursi tunggu; maka kapasitas total $K = 2 + 6 = 8$ pasien. Jika laju kedatangan $\lambda = 10$ pasien/jam dan peluang penuh tercatat $P_8 = 0,15$, maka laju masuk efektif hanya $\lambda_{\text{ef}} = 10(1 - 0,15) = 8,5$ pasien/jam dan $1,5$ pasien/jam tertolak. Latihan: Hitung kapasitas antre murni $K_q$ dan $\lambda_{\text{hilang}}$ jika $c = 3$, $K = 10$, $\lambda = 20$/jam, dan $P_{10} = 0,08$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan rumus peluang $P_K$ untuk $M/M/1/K$ dan $M/M/c/K$ dibahas lengkap di Blueprint Buku 32.</p>
  <h4>Keterkaitan</h4><p>Menetapkan pengisian posisi kelima ($K$) pada notasi Kendall di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jumlah kursi tunggu dengan kapasitas total sistem $K$ saat memasukkan parameter ke model.</p>
  </details>
  <details>
  <summary><h3>B. Balking: menolak bergabung saat melihat antrean panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada balking: menolak bergabung saat melihat antrean panjang sebagai komponen kunci Bab 5 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan probabilitas pelanggan pergi sebelum masuk baris tunggu berdasarkan panjang antrean yang terlihat $n$. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Definisi balking vs. blocking fisik. Peluang bergabung $b_n \in [0, 1]$ dan peluang balking $1 - b_n$. Laju kedatangan efektif saat keadaan $n$: $\lambda_n = \lambda b_n$. Kesulitan mencatat data balking secara otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi balking ambang linear sederhana: $b_n = 1$ untuk $n \le n_0$, dan $b_n = \max(0, 1 - \frac{n - n_0}{M - n_0})$ untuk $n > n_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan observasi visual di titik pintu masuk untuk menghitung rasio pelanggan yang berbalik arah dibandingkan total yang tiba pada tiap tingkat kepadatan $n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kedai kopi menerima kedatangan $\lambda = 30$/jam dengan ambang balking mulai $n_0 = 4$ dan penuh batas $M = 10$. Saat terdapat $n = 7$ orang dalam sistem, peluang bergabung adalah $b_7 = 1 - (7-4)/(10-4) = 0,50$, sehingga laju masuk efektif turun menjadi $\lambda_7 = 30 \times 0,50 = 15$/jam. Latihan: Hitung $b_8$ dan $\lambda_8$ pada parameter yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan utilitas ekonomi game-theoretic dari keputusan masuk (model Naor) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 13 tentang teknik survei lapangan untuk variabel tak tercatat.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\lambda$ hanya dari struk kasir sehingga mengabaikan pelanggan yang pergi (balking) dan meremehkan potensi permintaan sejati.</p>
  </details>
  <details>
  <summary><h3>C. Reneging (abandonment): meninggalkan antrean sebelum dilayani</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada reneging (abandonment): meninggalkan antrean sebelum dilayani sebagai komponen kunci Bab 5 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perilaku pelanggan yang sudah bergabung tetapi pergi sebelum gilirannya tiba karena melewati batas kesabaran $T_{\text{sabar}}$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Definisi reneging dan waktu kesabaran (patience time). Tingkat pengabaian (abandonment rate) per pelanggan menunggu. Laju keluar efektif dari keadaan $n > c$: $\mu_n = c\mu + (n - c)\theta$. Dampak pada call center dan layanan gawat darurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika waktu kesabaran berdistribusi eksponensial dengan rata-rata $1/\theta$, laju keluar total saat $n > c$ adalah $\mu_n = c\mu + (n - c)\theta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat selisih waktu antara pelanggan masuk antrean dan keluar tanpa dilayani pada log call center atau sistem tiket untuk menaksir rata-rata kesabaran $1/\theta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pusat panggilan memiliki $c = 4$ agen ($\mu = 10$/jam/agen) dan rata-rata kesabaran penelepon $1/\theta = 10$ menit ($\theta = 6$/jam). Saat ada $n = 7$ penelepon (4 dilayani, 3 menunggu), laju keluar total adalah $\mu_7 = 4(10) + 3(6) = 58$/jam (40 dilayani + 18 menutup telepon). Latihan: Hitung rasio laju abandono terhadap laju layanan saat $n = 9$ penelepon.</p>
  <h4>Batas Cakupan</h4><p>Analisis lengkap model Erlang-A ($M/M/c+M$) berada di luar cakupan pengantar Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perilaku pelanggan dengan bias estimasi di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan pelanggan yang batal (abandonment) ke dalam rata-rata waktu layanan server seolah-olah telah dilayani.</p>
  </details>
  <details>
  <summary><h3>D. Jockeying: berpindah jalur antar-antrean paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada jockeying: berpindah jalur antar-antrean paralel sebagai komponen kunci Bab 5 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis perilaku pelanggan yang berpindah dari jalur panjang ke jalur lebih pendek pada sistem multi-antrean terpisah. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Kondisi pemicu jockeying (selisih panjang jalur $\ge 2$). Perbandingan satu jalur bersama (pooled) vs. multi-jalur terpisah dengan jockeying. Efek pemerataan beban vs. potensi ketidakadilan jika satu jalur cepat tersendat. Rekayasa pembatas tali (serpentine queue) untuk meniadakan jockeying.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan pemicu ambang sederhana: pelanggan terakhir pada jalur $i$ berpindah ke jalur $j$ bila $n_i - n_j \ge \Delta$ (lazimnya $\Delta = 2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati apakah fasilitas memakai satu baris panjang menuju banyak loket atau satu baris per loket; gunakan model multi-server terpadu bila jockeying terjadi seketika tanpa hambatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga loket tol paralel memiliki panjang jalur $(n_1, n_2, n_3) = (5, 2, 4)$. Dengan ambang $\Delta = 2$, pengemudi terakhir di jalur 1 berpindah ke jalur 2 sehingga susunan sementara menjadi $(4, 3, 4)$. Latihan: Jelaskan mengapa menggabungkan 3 jalur terpisah menjadi 1 antrean ular (single serpentine) hampir selalu memangkas waktu tunggu maksimum.</p>
  <h4>Batas Cakupan</h4><p>Simulasi pergerakan jalur tol multi-lajur secara stokastik dibahas di Blueprint Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke arsitektur server paralel di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memodelkan 4 loket berbaris terpisah tanpa jockeying dengan rumus $M/M/4$ murni ketika sebenarnya pelanggan bebas tertahan di jalur lambat.</p>
  </details>
  <details>
  <summary><h3>E. Pelanggan berulang (retrial) dan dampak kemacetan terselubung</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pelanggan berulang (retrial) dan dampak kemacetan terselubung sebagai komponen kunci Bab 5 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali sistem ketika pelanggan yang gagal masuk atau balking akan mencoba kembali setelah jeda acak (orbit). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Perbedaan pelanggan hilang (loss system) dan pelanggan kembali (retrial). Efek bola salju (amplification) laju kedatangan efektif $\lambda_{\text{tot}} = \lambda_{\text{baru}} + \lambda_{\text{ulang}}$. Contoh panggilan sibuk, checkout situs web, dan ruang praktik penuh. Tanda peringatan lonjakan pengulangan di log transaksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika fraksi $p_r$ dari pelanggan yang ditolak ($\lambda P_K$) mencoba kembali secara berkala, laju percobaan masuk total menjadi $\lambda_{\text{tot}} = \lambda + \lambda_r$ dengan $\lambda_r \ge p_r \lambda P_K$ di kesetimbangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau rasio percobaan unik terhadap total permintaan masuk; selisih yang besar menandakan beban retrial tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Situs tiket menerima $\lambda = 100$ pengunjung baru/menit dan 40% gagal masuk ($P_K = 0,40$). Jika 75% dari yang gagal langsung menekan muat ulang (retrial), laju percobaan sementara melonjak menjadi $100 + 0,75(40) = 130$ permintaan/menit. Latihan: Hitung laju percobaan masuk bila $P_K = 0,50$ dan $p_r = 0,80$.</p>
  <h4>Batas Cakupan</h4><p>Teori antrean retrial ($M/M/c$ dengan orbit) berada di luar lingkup pengantar Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 sebelum membedah arsitektur jaringan server di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh panggilan yang sibuk hilang permanen sehingga meremehkan lonjakan lalu lintas saat pemulihan sistem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Arsitektur Jalur dan Topologi Fasilitas Layanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan susunan fisik server (tunggal, paralel, gabungan/pooling, seri/tandem, dan paralel heterogen) secara struktural.</p>
  <details>
  <summary><h3>A. Single-channel vs. multi-channel (pooling vs. dedicated queues)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada single-channel vs. multi-channel (pooling vs. dedicated queues) sebagai komponen kunci Bab 6 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi satu antrean bersama untuk $c$ server (pooled) terhadap $c$ antrean tunggal terpisah (dedicated). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Kelebihan pooling: meniadakan kondisi satu server menganggur saat jalur lain mengantre. Keunggulan dedicated: spesialisasi layanan atau pengurangan jarak fisik. Perbandingan rata-rata utilisasi dan keadilan (tidak ada antrean 'sial'). Ilustrasi bank vs. gerbang tol.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas gabungan sama ($c\mu$), tetapi untuk sistem pooling peluang server menganggur sekaligus antrean panjang bernilai nol, berbeda dengan $c$ sistem $M/M/1$ terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memilih tata letak loket, periksa apakah seluruh server memiliki keahlian identik (layak di-pool) atau membutuhkan peralatan khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua mesin cetak masing-masing melayani $\mu = 10$ dokumen/jam dengan kedatangan total $\lambda = 16$ dokumen/jam ($\rho = 0,80$). Bila dibagi kaku 2 antrean terpisah ($\lambda_1 = \lambda_2 = 8$), pelanggan dapat menunggu di mesin A saat mesin B kosong; dengan satu antrean bersama (pooled), tidak pernah ada server kosong selama masih ada antrean. Latihan: Sebutkan 1 situasi ketika dedicated queue tetap lebih baik daripada pooled queue.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan eksak $L_q$ untuk $M/M/c$ pooled dibanding $c$ buah $M/M/1$ dibahas di Buku 30 dan Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 29 ke perbandingan M/M/1 (Buku 30) vs. M/M/c (Buku 31).</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan dua loket yang sebenarnya melayani tugas berbeda ke satu antrean tanpa mengecek kompatibilitas keahlian server.</p>
  </details>
  <details>
  <summary><h3>B. Antrean seri (tandem) dan titik penyumbatan (bottleneck)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada antrean seri (tandem) dan titik penyumbatan (bottleneck) sebagai komponen kunci Bab 6 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan aliran multi-tahap berurutan (Tahap 1 -> Tahap 2 -> ...) dan mengenali stasiun penentu kapasitas keseluruhan. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Laju keluar tahap 1 menjadi laju masuk tahap 2. Kapasitas sistem seri ditentukan oleh $\min_i (c_i \mu_i)$. Identifikasi utilisasi tertinggi $\rho_{\max}$ sebagai bottleneck. Dampak buffer antar-stasiun (blocking vs. starving).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas sistem seri $m$ tahap: $\mu_{\text{sis}} = \min_{1 \le i \le m} (c_i \mu_i)$, dan stasiun bottleneck adalah $i^* = \arg\max_i \frac{\lambda}{c_i \mu_i}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel kapasitas $(c_i, \mu_i, c_i\mu_i, \rho_i)$ untuk setiap tahap; percepat stasiun bottleneck terlebih dahulu sebelum menambah kapasitas tahap non-bottleneck.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur uji kendaraan memiliki 3 tahap seri: emisi ($c_1\mu_1 = 30$/jam), rem ($c_2\mu_2 = 20$/jam), dan lampu ($c_3\mu_3 = 25$/jam). Pada laju $\lambda = 18$/jam, utilisasi masing-masing adalah $0,60$, $0,90$, dan $0,72$: bottleneck berada pada tahap rem (kapasitas total hanya 20/jam). Latihan: Jika ditambahkan 1 alat uji rem paralel ($c_2 = 2$), hitung kapasitas sistem baru dan bottleneck yang berpindah.</p>
  <h4>Batas Cakupan</h4><p>Analisis blocking antar-tahap seri tanpa buffer dibahas dalam teori jaringan antrean lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis aliran proses multi-stasiun untuk simulasi di Blueprint Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Menambah server pada tahap pertama padahal bottleneck berada di tahap kedua sehingga hanya memindahkan antrean ke tengah ruangan.</p>
  </details>
  <details>
  <summary><h3>C. Server paralel heterogen dan aturan pemilihan server</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada server paralel heterogen dan aturan pemilihan server sebagai komponen kunci Bab 6 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kasus ketika $c$ server paralel memiliki kecepatan layanan berbeda ($\mu_1 \ne \mu_2 \ne \dots \ne \mu_c$). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Kapasitas total $\sum_{i=1}^c \mu_i$. Aturan pemilihan saat banyak server kosong: server tercepat dulu vs. acak vs. bergiliran. Ketimpangan beban kerja (kelelahan operator cepat). Tantangan penulisan notasi Kendall standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio utilisasi sistem heterogen: $\rho = \frac{\lambda}{\sum_{i=1}^c \mu_i}$ dengan syarat kestabilan $\rho \lt 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan kecepatan masing-masing server secara eksplisit bila rasio $\mu_{\max}/\mu_{\min} > 1,25$ agar tidak memaksakan asumsi server identik $M/M/c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loket terdiri dari 1 staf senior ($\mu_1 = 24$/jam) dan 1 staf baru ($\mu_2 = 12$/jam), total kapasitas $36$/jam. Jika kedatangan $\lambda = 27$/jam, $\rho = 27/36 = 0,75$; menggunakan asumsi rata-rata identik $\mu = 18$/jam akan menyamarkan beban staf senior jika aturan memprioritaskan server tercepat. Latihan: Hitung utilisasi tiap staf apabila 60% pelanggan selalu diarahkan ke staf senior.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian matriks laju Markov untuk server heterogen berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas penggunaan notasi $M/M/c$ standar pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengganti server berkecepatan 30/jam dan 10/jam dengan 2 server rata-rata 20/jam tanpa menguji bias aturan penugasan.</p>
  </details>
  <details>
  <summary><h3>D. Jalur ekspres (dedicated fast lane) dan trade-off segmentasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada jalur ekspres (dedicated fast lane) dan trade-off segmentasi sebagai komponen kunci Bab 6 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pemisahan antrean berdasarkan ukuran transaksi (misalnya kasir ekspres $\le 5$ barang) dari sudut pandang struktural. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Keuntungan psikologis dan waktu tunggu pendek bagi transaksi ringan. Risiko kehilangan manfaat pooling saat satu jenis transaksi melonjak. Pemisahan proporsi kedatangan $\lambda_1 = p\lambda$ dan $\lambda_2 = (1-p)\lambda$. Evaluasi batas item optimal secara kualitatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi jalur ekspres $\rho_1 = \frac{p\lambda}{\mu_1}$ dan jalur reguler $\rho_2 = \frac{(1-p)\lambda}{\mu_2}$ dengan $0 \lt p \lt 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa kedua utilisasi $\rho_1$ dan $\rho_2$ secara terpisah; segmentasi gagal bila salah satu jalur menembus $\rho \ge 1$ padahal jalur lain lengang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Minimarket menerima $\lambda = 60$/jam dengan $p = 0,40$ transaksi cepat ($\mu_1 = 40$/jam) dan $1-p = 0,60$ transaksi besar ($\mu_2 = 24$/jam). Maka $\rho_1 = 24/40 = 0,60$ (lengang) dan $\rho_2 = 36/24 = 1,50$ (macet tak stabil). Latihan: Tentukan berapa banyak kasir reguler tambahan yang dibutuhkan agar $\rho_2 \lt 0,90$.</p>
  <h4>Batas Cakupan</h4><p>Optimasi ambang jumlah barang ekspres memakai simulasi penuh berada di Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan aturan SPT pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membuka jalur ekspres khusus untuk 20% pelanggan sambil membiarkan 80% pelanggan lain membanjiri satu kasir reguler.</p>
  </details>
  <details>
  <summary><h3>E. Umpan balik (feedback) dan pengulangan layanan internal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada umpan balik (feedback) dan pengulangan layanan internal sebagai komponen kunci Bab 6 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan sistem tempat sebagian pelanggan selesai harus kembali ke antrean yang sama untuk koreksi atau tahap lanjutan (probabilitas $q$). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Aliran eksternal $\gamma$ vs. aliran efektif masuk server $\lambda_{\text{ef}}$. Persamaan konservasi arus $\lambda_{\text{ef}} = \gamma + q\lambda_{\text{ef}}$. Peningkatan beban server sebesar faktor $1/(1-q)$. Contoh inspeksi ulang kualitas (rework) dan revisi dokumen.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju kedatangan efektif dengan probabilitas pengulangan $q \in [0, 1)$: $\lambda_{\text{ef}} = \frac{\gamma}{1 - q}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat rasio berkas/unit yang dikembalikan ke antrean untuk revisi ($q$) dan kalikan permintaan eksternal dengan $1/(1-q)$ sebelum menghitung utilisasi $\rho$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Layanan perizinan menerima $\gamma = 16$ pengajuan baru/hari dengan rata-rata $q = 0,20$ (20%) dikembalikan ke antrean karena dokumen kurang lengkap. Laju pemrosesan efektif yang membebani loket sebenarnya $\lambda_{\text{ef}} = 16 / (1 - 0,20) = 20$ pengajuan/hari (+25%). Latihan: Jika tingkat revisi $q$ naik menjadi $0,36$, hitung $\lambda_{\text{ef}}$ untuk $\gamma = 16$/hari.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian proses bukan Poisson pada sistem feedback dibahas dalam teori jaringan antrean lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta topologi sebelum memasuki Hukum Little pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kapasitas loket hanya dari pengajuan baru $\gamma$ tanpa memperhitungkan beban pengulangan revisi $q$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Hukum Little dan Konservasi Aliran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas Hukum Little ($L = \lambda W$) sebagai relasi universal bebas distribusi beserta penerapannya untuk audit konsistensi data.</p>
  <details>
  <summary><h3>A. Pernyataan Hukum Little dan syarat keberlakuan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pernyataan hukum little dan syarat keberlakuan sebagai komponen kunci Bab 7 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan relasi $L = \lambda W$ serta tiga syarat konseptual agar hubungan tersebut berlaku tepat dalam praktik. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Arti $L$ (rata-rata jumlah pelanggan), $\lambda$ (laju masuk efektif), dan $W$ (rata-rata waktu di sistem). Berlaku untuk berbagai distribusi $A, B$ dan disiplin layan. Syarat konservasi: tidak ada pelanggan yang tercipta atau hilang di dalam batas sistem. Konsistensi satuan waktu $\lambda$ dan $W$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum Little: $L = \lambda_{\text{ef}} W$, berlaku pula khusus untuk antrean ($L_q = \lambda_{\text{ef}} W_q$) dan ruang server ($L_s = \lambda_{\text{ef}} E[S]$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar kotak batas sistem tertutup terlebih dahulu, tentukan satu $\lambda_{\text{ef}}$ yang benar-benar melintas masuk dan keluar, lalu samakan satuan waktu antara $\lambda_{\text{ef}}$ dan $W$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Restoran cepat saji menerima laju masuk efektif $\lambda_{\text{ef}} = 45$ pelanggan/jam dan rata-rata waktu di dalam restoran $W = 12$ menit ($0,20$ jam). Jumlah rata-rata pelanggan di dalam restoran adalah $L = 45 \times 0,20 = 9,0$ orang. Latihan: Jika rata-rata antrean di depan kasir berisi $L_q = 4,5$ orang dengan laju sama, hitung $W_q$ dalam menit.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian matematis penuh Hukum Little (teorema Little 1961) berada di luar cakupan buku terapan ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi utama ukuran kinerja di Buku 30, 31, dan 32.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $\lambda$ dalam pelanggan/jam dengan $W$ dalam menit sehingga memperoleh $L$ meleset 60 kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Dekomposisi sistem: antrean, server, dan total</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada dekomposisi sistem: antrean, server, dan total sebagai komponen kunci Bab 7 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan total waktu di sistem menjadi waktu tunggu dan waktu layanan ($W = W_q + E[S]$) serta total populasi menjadi $L = L_q + L_s$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Hubungan aditif waktu: $W = W_q + W_s$ (dengan $W_s = E[S]$). Hubungan aditif jumlah: $L = L_q + L_s$. Identitas rata-rata server sibuk: $L_s = \lambda_{\text{ef}} E[S]$. Pemanfaatan rata-rata $\rho = L_s / c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem stabil tanpa kehilangan internal: $L_q = \lambda_{\text{ef}} W_q$, $L_s = \lambda_{\text{ef}} E[S] = c\rho$, dan $L = L_q + L_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan empat persamaan tersebut sebagai silang-cek: bila tiga besaran diukur langsung di lapangan, besaran keempat wajib cocok secara aljabar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pusat servis menerima $\lambda_{\text{ef}} = 24$ unit/jam, $c = 2$ teknisi, waktu layanan rata-rata $E[S] = 4$ menit ($1/15$ jam), dan waktu tunggu rata-rata $W_q = 6$ menit ($0,10$ jam). Maka $L_q = 24(0,10) = 2,4$ unit, $L_s = 24(1/15) = 1,6$ unit, $L = 4,0$ unit, dan utilisasi rata-rata $\rho = 1,6/2 = 0,80$ (80%). Latihan: Verifikasi $W = L / \lambda_{\text{ef}}$ dalam menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup turunan distribusi probabilitas waktu tunggu penuh.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar diagnostik ukuran kinerja di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $W$ dengan $W_q$ padahal survei pelanggan menanyakan total waktu sejak tiba hingga keluar loket.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Hukum Little pada sistem terbatas dan balking</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada aplikasi hukum little pada sistem terbatas dan balking sebagai komponen kunci Bab 7 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa $\lambda$ yang dipakai pada Hukum Little wajib berupa laju efektif masuk $\lambda_{\text{ef}}$, bukan permintaan mentah. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Perbedaan permintaan datang $\lambda$ vs. laju masuk efektif $\lambda_{\text{ef}}$. Dampak balkonisasi/penolakan pada perhitungan $L$. Kasus reneging: memisahkan batas antrean dan batas server. Contoh pengecekan inventori WIP di pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem terbatas: $L = \lambda_{\text{ef}} W = \lambda (1 - P_K) W$; untuk server saja: $L_s = \lambda_{\text{ef}} (1 - P_{\text{abandon}}) E[S]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ulang $L$ menggunakan $\lambda_{\text{ef}}$ yang diperoleh dari jumlah pelanggan yang benar-benar memasuki pintu batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gudang menerima $\lambda = 50$ truk/jam, tetapi 10% ditolak karena lahan penuh ($P_K = 0,10$). Jika rata-rata truk yang masuk berada di area selama $W = 0,5$ jam, maka rata-rata truk di area adalah $L = 45 \times 0,5 = 22,5$ truk, bukan $50 \times 0,5 = 25$ truk. Latihan: Jika 20% dari truk yang masuk pergi sebelum dibongkar (reneging), hitung laju truk yang benar-benar dilayani.</p>
  <h4>Batas Cakupan</h4><p>Persamaan balans rinci untuk model $M/M/1/K$ diselesaikan di Blueprint Buku 32.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep kapasitas terbatas Bab 5 dengan Hukum Little.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan laju kedatangan mentah ke $L = \lambda W$ pada sistem dengan banyak penolakan.</p>
  </details>
  <details>
  <summary><h3>D. Hukum Little untuk audit konsistensi data lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hukum little untuk audit konsistensi data lapangan sebagai komponen kunci Bab 7 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan selisih antara $L_{\text{ukur}}$ dan $\lambda_{\text{ukur}} W_{\text{ukur}}$ untuk mendeteksi cacat pencatatan data survei. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Protokol audit silang 3 variabel. Penyebab umum ketidakcocokan: transien, satuan, atau kebocoran batas. Ambang toleransi wajar akibat variansi sampel terbatas ($\pm 10$% hingga $\pm 15$%). Langkah tindak lanjut bila galat $> 20$%.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat konsistensi relatif Hukum Little: $\varepsilon_L = \frac{|L_{\text{ukur}} - \lambda_{\text{ukur}} W_{\text{ukur}}|}{L_{\text{ukur}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan sampling independen untuk $L$ (foto/cacah berkala) dan $(W, \lambda)$ (stempel waktu masuk-keluar), lalu hitung $\varepsilon_L$ sebagai pemeriksaan mutu data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Survei ruang tunggu mencatat rata-rata $L_{\text{ukur}} = 12$ orang, laju $\lambda = 18$ orang/jam, dan rata-rata waktu di sistem $W = 25$ menit ($5/12$ jam). Nilai $\lambda W = 18 \times (5/12) = 7,5$ orang; galat $\varepsilon_L = |12 - 7,5|/12 = 37,5\%$. Ketidakcocokan besar ini mengindikasikan kemungkinan jam pencatatan $L$ hanya dilakukan saat puncak. Latihan: Hitung $\varepsilon_L$ bila $W = 38$ menit.</p>
  <h4>Batas Cakupan</h4><p>Uji signifikansi statistik formal untuk kesesuaian Little tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan checklist verifikasi data di Bab 13 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pemodelan analitik pada data yang bahkan gagal lolos uji konservasi dasar Hukum Little.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi lintas bidang: WIP manufaktur, rumah sakit, dan jaringan data</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada aplikasi lintas bidang: wip manufaktur, rumah sakit, dan jaringan data sebagai komponen kunci Bab 7 [S2] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan $(L, \lambda, W)$ ke istilah industri lain seperti Work-In-Process (WIP) dan throughput. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Manufaktur: $WIP = TH \times CT$ (throughput kali cycle time). Rumah sakit: jumlah tempat tidur terisi = laju rawat inap $\times$ ALOS. Jaringan komputer: jumlah paket di router = throughput $\times$ latensi. Keuntungan komunikasi lintas profesi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesetaraan notasi: $L \equiv WIP \equiv \text{Okupansi}$; $\lambda_{\text{ef}} \equiv TH$; $W \equiv CT \equiv ALOS \equiv \text{Latensi}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti istilah teknis menjadi bahasa operasional pemangku kepentingan sambil menjaga kesetaraan aljabar $L = \lambda_{\text{ef}} W$ dan satuannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bangsal rumah sakit menerima rata-rata 8 pasien rawat inap/hari dengan Average Length of Stay ($ALOS$) 4,5 hari. Tanpa perlu simulasi rumit, jumlah rata-rata tempat tidur terisi yang dibutuhkan adalah $L = 8 \times 4,5 = 36$ tempat tidur (pada okupansi 80%, siapkan $36/0,80 = 45$ tempat tidur). Latihan: Hitung rata-rata WIP lini produksi dengan throughput 120 unit/shift dan cycle time 40 menit (1 shift = 480 menit).</p>
  <h4>Batas Cakupan</h4><p>Optimalisasi stok pengaman dan persediaan rinci dibahas di Blueprint Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum mendefinisikan ukuran kinerja operasional di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kapasitas tempat tidur rumah sakit hanya sebesar nilai rata-rata $L = 36$ tanpa margin okupansi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ukuran Kinerja Operasional dan Probabilitas Keadaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan daftar ukuran kinerja utama sistem antrean (probabilitas kosong, sibuk, tunggu nol, dan kuantil) sebagai bahasa bersama rumpun.</p>
  <details>
  <summary><h3>A. Probabilitas keadaan sistem $P_n$, sistem kosong $P_0$, dan sistem sibuk</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada probabilitas keadaan sistem $p_n$, sistem kosong $p_0$, dan sistem sibuk sebagai komponen kunci Bab 8 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan makna operasional distribusi peluang keadaan stasioner $P_n$ pada sistem satu atau banyak server. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Arti $P_n$: fraksi waktu jangka panjang sistem berisi tepat $n$ pelanggan. Peluang semua server kosong ($P_0$). Peluang pelanggan harus menunggu ($P(\text{tunggu}) = \sum_{n=c}^{\infty} P_n$). Syarat normalisasi $\sum_{n=0}^{\infty} P_n = 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi: $\sum_{n=0}^{K} P_n = 1$; peluang server sibuk seluruhnya (pelanggan baru harus mengantre): $P_{\text{sibuk}} = 1 - \sum_{n=0}^{c-1} P_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat membaca tabel output perangkat lunak antrean, pisahkan $P_0$ (seluruh fasilitas kosong) dari peluang pelanggan langsung dilayani tanpa antre ($\sum_{n=0}^{c-1} P_n$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem $c = 2$ loket memiliki distribusi terukur $P_0 = 0,25$, $P_1 = 0,30$, dan $\sum_{n=2}^{\infty} P_n = 0,45$. Artinya 25% waktu kedua loket kosong, 30% waktu hanya 1 loket sibuk, sehingga pelanggan baru berpeluang $0,25 + 0,30 = 0,55$ langsung dilayani dan $0,45$ harus menunggu. Latihan: Jika $P_0 = 0,10$, $P_1 = 0,20$, dan $P_2 = 0,25$ pada sistem $c = 3$, hitung peluang menunggu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus tertutup $P_n$ untuk $M/M/1$ (Buku 30) atau $M/M/c$ (Buku 31).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kosakata keluaran standar untuk seluruh buku lanjutan Rumpun 05.</p>
  <h4>Kesalahan umum</h4><p>Mengira $P_0$ adalah peluang pelanggan mengantre nol detik pada sistem multi-server padahal itu hanya saat semua server kosong.</p>
  </details>
  <details>
  <summary><h3>B. Utilisasi server $\rho$ vs. probabilitas menunggu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada utilisasi server $\rho$ vs. probabilitas menunggu sebagai komponen kunci Bab 8 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fraksi kesibukan server $\rho$ dari probabilitas seorang pelanggan harus menunggu, serta memahami perilaku non-linear saat $\rho \to 1$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Definisi utilisasi $\rho = \lambda_{\text{ef}} / (c\mu)$. Kesamaan $\rho = 1 - P_0$ khusus pada sistem $c = 1$ ($M/M/1$). Perbedaan pada $c \ge 2$: $\rho$ bisa tinggi namun peluang menunggu lebih kecil dari $c = 1$. Lonjakan tajam waktu tunggu saat $\rho > 0,85$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi waktu rata-rata setiap server sibuk: $\rho = \frac{L_s}{c} = \frac{\lambda_{\text{ef}}}{c\mu}$ (untuk sistem tanpa kehilangan internal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menargetkan utilisasi server $\rho = 95\% - 100\%$ sebagai bukti efisiensi tanpa memeriksa ledakan waktu tunggu $W_q$ yang menyertainya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua bank sama-sama memiliki utilisasi $\rho = 0,80$. Pada bank A ($c = 1$), peluang menunggu tepat 80%; pada bank B ($c = 4$), kapasitas penyangga paralel menurunkan peluang menunggu secara signifikan di bawah 80%. Latihan: Jelaskan secara operasional mengapa menambah kapasitas sebesar 10% pada utilisasi tinggi memberi dampak lebih besar daripada pada utilisasi rendah.</p>
  <h4>Batas Cakupan</h4><p>Bukti analitik kurva Erlang-C untuk $c \ge 2$ dibahas di Blueprint Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran kinerja dengan keputusan desain di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan angka utilisasi 98% sebagai KPI utama staf layanan sehingga mengorbankan seluruh pengalaman pelanggan.</p>
  </details>
  <details>
  <summary><h3>C. Rata-rata jumlah di sistem ($L$) dan dalam antrean ($L_q$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rata-rata jumlah di sistem ($l$) dan dalam antrean ($l_q$) sebagai komponen kunci Bab 8 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan $L$ serta $L_q$ sebagai dasar perancangan ruang fisik dan kapasitas kursi tunggu. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Perbedaan fisik antara $L$ (ruang tunggu + meja layanan) dan $L_q$ (ruang tunggu saja). Hubungan $L_q = \sum_{n=c+1}^{\infty} (n - c) P_n$. Mengapa ruang fisik tidak boleh dirancang hanya sebesar $L_q$ rata-rata. Keterkaitan ke kebutuhan luas ruangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah rata-rata pelanggan dalam antrean: $L_q = \sum_{n=c}^{\infty} (n - c) P_n$; pada sistem satu server berlaku $L - L_q = 1 - P_0 = \rho$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $L_q$ terhadap kapasitas kursi; jika jumlah kursi hanya sama dengan $L_q$, kira-kira separuh waktu (atau kurang) ruang tunggu akan sesak berdiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem $c = 2$ memiliki $P_0 = 0,20$, $P_1 = 0,30$, $P_2 = 0,20$, $P_3 = 0,15$, $P_4 = 0,10$, $P_5 = 0,05$. Nilai $L_q = (3-2)(0,15) + (4-2)(0,10) + (5-2)(0,05) = 0,15 + 0,20 + 0,15 = 0,50$ pelanggan menunggu. Latihan: Hitung $L_s$ dan $L$ total dari distribusi $P_n$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Estimasi persentil ruang tunggu tinggi (misal $P(N > K)$) membutuhkan model penuh di Buku 30-32.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan tata ruang fasilitas pada studi kasus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyediakan tepat 3 kursi tunggu karena rata-rata $L_q = 2,8$ pelanggan.</p>
  </details>
  <details>
  <summary><h3>D. Rata-rata waktu ($W$, $W_q$) dan waktu tunggu bersyarat ($W_q \mid W_q > 0$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rata-rata waktu ($w$, $w_q$) dan waktu tunggu bersyarat ($w_q \mid w_q > 0$) sebagai komponen kunci Bab 8 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan rata-rata waktu tunggu seluruh pelanggan ($W_q$) dari rata-rata waktu tunggu khusus bagi pelanggan yang benar-benar mengantre. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Arti $W_q$ (mencakup pelanggan yang menunggu 0 menit). Arti $W_q \mid W_q > 0$ (khusus mereka yang harus mengantre). Hubungan aljabar $W_q = P(W_q > 0) \cdot E[W_q \mid W_q > 0]$. Dampak persepsi pelanggan terhadap dua angka ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata waktu tunggu bersyarat bagi yang mengantre: $E[W_q \mid W_q > 0] = \frac{W_q}{P(W_q > 0)}$ untuk $P(W_q > 0) > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat melaporkan kualitas layanan ke manajemen, tampilkan kedua metrik ($W_q$ dan $E[W_q \mid W_q > 0]$) agar keluhan pelanggan yang sial tidak ditutupi oleh nilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Layanan mencatat rata-rata $W_q = 4,0$ menit dengan peluang harus menunggu $P(W_q > 0) = 0,40$. Maka bagi 40% pelanggan yang benar-benar mengantre, rata-rata waktu tunggunya adalah $4,0 / 0,40 = 10,0$ menit! Latihan: Jika $W_q = 3,6$ menit dan 75% pelanggan langsung dilayani tanpa antre, hitung $E[W_q \mid W_q > 0]$.</p>
  <h4>Batas Cakupan</h4><p>Fungsi distribusi kumulatif $P(W_q > t)$ untuk $M/M/1$ dan $M/M/c$ diturunkan pada Buku 30 dan Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis metrik SLA pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengatakan 'rata-rata tunggu hanya 4 menit' padahal pelanggan yang mengantre rata-rata menunggu 10 menit.</p>
  </details>
  <details>
  <summary><h3>E. Metrik persentil dan tingkat layanan (Service Level / SLA)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada metrik persentil dan tingkat layanan (service level / sla) sebagai komponen kunci Bab 8 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kualitas antrean menggunakan probabilitas target waktu tunggu (seperti 80/20 pada call center) dan kuantil ke-95. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Format standar SLA industri (contoh 80/20: 80% terjawab $\le 20$ detik). Definisi kuantil tunggu $w_{0,95}$. Perbandingan rata-rata vs. ekor distribusi (tail latency). Biaya tinggi untuk mengejar SLA 99%.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat layanan: $SL(\tau) = P(W_q \le \tau) = 1 - P(W_q > \tau)$; kuantil ke-$p$ adalah nilai $w_p$ terkecil sehingga $P(W_q \le w_p) \ge p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan target SLA berpasangan $(p, \tau)$ seperti $(0,90, 5\text{ menit})$ sejak awal proyek agar desain kapasitas tidak hanya mengejar rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 200 panggilan tercatat 156 terjawab dalam $\le 20$ detik, 30 antara 21-60 detik, dan 14 di atas 60 detik. Maka $SL(20\text{ detik}) = 156/200 = 0,78$ (78%), sedikit di bawah target 80/20. Latihan: Tentukan berapa banyak panggilan dari 200 yang harus terjawab $\le 20$ detik agar mencapai SLA 85%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus tertutup $P(W_q > t)$ untuk model eksponensial.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 sebelum masuk ke inti buku: Notasi Kendall pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan satu target SLA tanpa menyatakan jendela pengukuran (per jam sibuk vs. rata-rata bulanan).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Notasi Kendall 6-Posisi (A/B/c/K/N/D)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara sistematis standar notasi Kendall-Lee enam posisi untuk mengklasifikasikan setiap model antrean secara ringkas dan tak ambigu.</p>
  <details>
  <summary><h3>A. Asal-usul notasi Kendall tiga posisi dan perluasan enam posisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada asal-usul notasi kendall tiga posisi dan perluasan enam posisi sebagai komponen kunci Bab 9 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur historis notasi D. G. Kendall ($A/B/c$) dan perluasan Lee menjadi enam posisi ($A/B/c/K/N/D$). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Tiga posisi inti: kedatangan ($A$), layanan ($B$), jumlah server ($c$). Tiga posisi perluasan: kapasitas sistem ($K$), populasi sumber ($N$), disiplin ($D$). Konvensi nilai bawaan (default): $K = \infty$, $N = \infty$, $D = \text{FIFO}$. Peran notasi ini sebagai bahasa komunikasi universal lintas disiplin.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk baku enam posisi: $A / B / c / K / N / D$; bila tiga posisi terakhir tidak ditulis, dipahami sebagai $A / B / c / \infty / \infty / \text{FIFO}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu isi keenam posisi selama tahap pemodelan awal, lalu sederhanakan ke tiga posisi hanya bila sudah terbukti $K = \infty$, $N = \infty$, dan $D = \text{FIFO}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Notasi ringkas $M/M/2$ setara dengan $M/M/2/\infty/\infty/\text{FIFO}$ (kedatangan Poisson, layanan eksponensial, 2 server identik, ruang tunggu tak terbatas, populasi tak terbatas, disiplin FIFO). Latihan: Uraikan arti lengkap dari notasi $M/D/1/10/\infty/\text{LIFO}$.</p>
  <h4>Batas Cakupan</h4><p>Notasi jaringan antrean Jackson multi-node tidak tercakup dalam enam posisi Kendall tunggal.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti konseptual Blueprint Buku 29 dan pintu masuk Bab 10-12.</p>
  <h4>Kesalahan umum</h4><p>Menghapus posisi $K$ pada sistem ruang terbatas sehingga orang lain mengira kapasitasnya tak terbatas.</p>
  </details>
  <details>
  <summary><h3>B. Posisi 1 dan 2: kode distribusi $M$, $D$, $E_k$, $H_k$, dan $G$/$GI$</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada posisi 1 dan 2: kode distribusi $m$, $d$, $e_k$, $h_k$, dan $g$/$gi$ sebagai komponen kunci Bab 9 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali arti baku kode distribusi untuk proses antar-kedatangan ($A$) dan proses waktu layanan ($B$). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>$M$ (Markovian/Eksponensial, $c_v = 1$). $D$ (Deterministik, $c_v = 0$). $E_k$ (Erlang orde $k$, $c_v = 1/\sqrt{k}$). $H_k$ (Hiper-eksponensial, $c_v > 1$) dan $G$/$GI$ (Umum/Independen).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta koefisien variasi $c_v = \sigma / \mu_{\text{rata}}$: $D$ ($c_v = 0$), $E_k$ ($0 \lt c_v \lt 1$), $M$ ($c_v = 1$), $H_k$ ($c_v > 1$), $G$ (bebas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan simbol $G$ atau $GI$ bila distribusi empiris belum terverifikasi atau memiliki bentuk tak standar; jangan memaksakan label $M$ tanpa uji data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kedatangan acak Poisson ($M$) menuju loket layanan 4 tahap identik eksponensial ($E_4$, $c_s = 0,5$) dengan 1 server ditulis $M/E_4/1$. Jika data waktu layanan punya $c_s = 1,4$, gunakan $H_k$ atau $G$. Latihan: Tentukan kode distribusi $A$ dan $B$ untuk mesin penjual otomatis dengan waktu saji tepat 15 detik dan kedatangan acak independen.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjelaskan derivasi distribusi phase-type ($PH$) umum.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil pengukuran Bab 2 dan Bab 3 ke tata nama formal.</p>
  <h4>Kesalahan umum</h4><p>Menukar arti $M/D/1$ dengan $D/M/1$; posisi 1 selalu kedatangan dan posisi 2 selalu layanan.</p>
  </details>
  <details>
  <summary><h3>C. Posisi 3: jumlah server paralel ($c$ atau $s$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada posisi 3: jumlah server paralel ($c$ atau $s$) sebagai komponen kunci Bab 9 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan pengisian jumlah server paralel identik serta membedakan kasus $c = 1$, $c \ge 2$, dan $c = \infty$ (self-service). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Perbedaan penulisan $c$ (Hillier-Lieberman/Shortle) dan $s$ (beberapa teks). Kasus server tunggal ($c = 1$). Kasus banyak server ($c \ge 2$). Kasus layanan mandiri tanpa antrean ($c = \infty$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi kestabilan sistem $K = \infty, N = \infty$: $\rho = \frac{\lambda}{c\mu} \lt 1$ untuk $c \lt \infty$; untuk $c = \infty$ sistem selalu stabil bagi setiap $\lambda \lt \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $c$ adalah jumlah server yang dapat melayani satu antrean bersama secara identik; jangan menggabungkan dua server dari tahap seri ke angka $c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Parkir swalayan tanpa palang kasir otomatis (setiap mobil langsung mengambil tempat yang tersedia) sering dimodelkan sebagai $M/G/\infty$ selama slot belum penuh. Sebaliknya, 3 kasir terpisah tanpa jockeying adalah tiga sistem $M/G/1$, bukan $M/G/3$. Latihan: Tentukan nilai $c$ yang tepat untuk 4 bilik ATM dengan satu baris antre ular.</p>
  <h4>Batas Cakupan</h4><p>Solusi analitik $M/G/\infty$ hanya disinggung konseptual tanpa penurunan probabilitas Poisson.</p>
  <h4>Keterkaitan</h4><p>Menentukan apakah masalah nyata diarahkan ke Buku 30 ($c = 1$) atau Buku 31 ($c \ge 2$).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan staf tahap A dan staf tahap B sebagai $c = c_A + c_B$ pada antrean seri.</p>
  </details>
  <details>
  <summary><h3>D. Posisi 4: kapasitas total sistem ($K$) dan konvensi ruang tunggu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada posisi 4: kapasitas total sistem ($k$) dan konvensi ruang tunggu sebagai komponen kunci Bab 9 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pengisian $K$ sebagai jumlah maksimum pelanggan yang berada dalam sistem (sedang dilayani + menunggu). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Konvensi baku $K = c + K_q$ (bukan $K_q$ saja). Kasus sistem kerugian murni (loss system): $K = c$ ($K_q = 0$). Contoh $M/M/c/c$ (Erlang-B). Konsekuensi perbedaan konvensi antar-buku teks.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $K_q$ adalah jumlah kursi tunggu fisik dan $c$ jumlah server, maka posisi keempat ditulis $K = c + K_q$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tuliskan keterangan singkat di samping notasi (misalnya '$K = 8$: 2 dilayani + 6 kursi') untuk menghindari salah tafsir pembaca.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saluran telepon dengan $c = 4$ operator dan tidak ada fasilitas tunggu (telepon kelima langsung nada sibuk) memiliki $K_q = 0$, sehingga $K = 4$ dan ditulis $M/M/4/4$. Latihan: Tuliskan posisi keempat Kendall untuk klinik dengan 2 dokter dan 10 kursi tunggu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tabel probabilitas penolakan Erlang-B $B(c, a)$ secara mendalam (cakupan Buku 32).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan langsung menuju Blueprint Buku 32.</p>
  <h4>Kesalahan umum</h4><p>Menulis $M/M/3/5$ untuk 3 loket dan 5 kursi tunggu; bentuk yang benar adalah $M/M/3/8$.</p>
  </details>
  <details>
  <summary><h3>E. Posisi 5 dan 6: populasi sumber ($N$) dan disiplin ($D$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada posisi 5 dan 6: populasi sumber ($n$) dan disiplin ($d$) sebagai komponen kunci Bab 9 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penulisan ukuran populasi terbatas $N$ dan kode disiplin antrean $D$ agar spesifikasi model utuh. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Kode populasi terbatas $N$ (bilangan bulat positif) vs. $\infty$. Kode disiplin: <code>FIFO</code>/<code>FCFS</code>, <code>LIFO</code>/<code>LCFS</code>, <code>SIRO</code>, <code>PR</code>, <code>GD</code> (general discipline). Kapan menulis <code>GD</code> untuk disiplin tak standar. Contoh lengkap sistem bengkel mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Format lengkap 6 posisi: $M/M/1/N/N/\text{FIFO}$ adalah model klasik perbaikan $N$ mesin dengan 1 teknisi ($K = N$ karena paling banyak seluruh $N$ mesin bisa rusak bersamaan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila sistem memiliki aturan khusus seperti aging atau SPT dinamis, gunakan simbol <code>GD</code> disertai catatan teks singkat yang menjelaskan aturan aslinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bengkel memiliki 6 mesin produksi dan 2 teknisi; paling banyak 6 mesin dapat rusak bersamaan sehingga $K = 6, N = 6$ dan modelnya ditulis $M/M/2/6/6/\text{FIFO}$. Latihan: Tuliskan notasi Kendall 6-posisi untuk satu dokter IGD dengan ruang tak terbatas, populasi sangat besar, dan pasien ditangani berdasar prioritas medis.</p>
  <h4>Batas Cakupan</h4><p>Penurunan rumus untuk model sumber terbatas $M/M/c/K/N$ berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata nama Kendall sebelum masuk ke latihan translasi pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengisi $N = \infty$ pada sistem perbaikan 5 mesin pabrik sehingga melebih-lebihkan laju kerusakan saat 4 mesin sudah mati.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Translasi Kasus Nyata ke Notasi Kendall</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca mengubah deskripsi verbal sistem nyata di berbagai sektor menjadi notasi Kendall enam posisi yang akurat beserta daftar asumsinya.</p>
  <details>
  <summary><h3>A. Translasi layanan publik dan kesehatan (klinik, apotek, IGD)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada translasi layanan publik dan kesehatan (klinik, apotek, igd) sebagai komponen kunci Bab 10 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan sistem layanan kesehatan nyata ke notasi Kendall yang sesuai sambil menandai asumsi prioritas dan kapasitas. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Klinik umum dengan jadwal vs. walk-in. Apotek satu baris dengan dua apoteker. IGD berbasis triase (prioritas preemptif). Kapasitas tempat tidur rawat inap ($M/M/c/c$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan klinis: $A$ (kedatangan walk-in vs. janji temu), $B$ (durasi konsultasi), $c$ (dokter/loket aktif), $K$ (kapasitas ruang/tempat tidur), $N$ (populasi cakupan), $D$ (<code>FIFO</code> atau <code>PR</code>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi lebih dulu apakah pasien masuk berdasarkan urutan tiba atau tingkat kegawatan medis; kegawatan medis wajib ditandai <code>PR</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poliklinik walk-in memiliki 3 dokter umum, ruang tunggu 12 kursi, kedatangan acak $\lambda = 12$ pasien/jam, dan layanan rata-rata 12 menit (variasi tinggi). Notasinya adalah $M/M/3/15/\infty/\text{FIFO}$ (total $K = 3 + 12 = 15$). Latihan: Tuliskan notasi Kendall untuk bangsal isolasi dengan 8 tempat tidur dan tanpa ruang tunggu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung probabilitas kematian/kegawatan klinis atau protokol medis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan tata nama Bab 9 ke konteks layanan kesehatan.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan mekanisme triase di IGD dan menuliskannya sebagai <code>FIFO</code>.</p>
  </details>
  <details>
  <summary><h3>B. Translasi transportasi dan logistik (tol, pelabuhan, parkir)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada translasi transportasi dan logistik (tol, pelabuhan, parkir) sebagai komponen kunci Bab 10 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan sistem lalu lintas kendaraan dan bongkar muat logistik ke notasi Kendall yang tepat. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Gerbang tol elektronik ($D$ atau $E_k$ waktu transaksi). Parkir mall ($M/G/c/c$). Dermaga bongkar muat kontainer (seri/multi-channel). Ruang antre truk terbatas di depo.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi unit kendaraan: laju $\lambda$ (kendaraan/jam), kapasitas jalur $c$ (gerbang aktif), dan batas panjang antrean fisik $K_q = L_{\text{jalur}} / d_{\text{kendaraan}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kapasitas antrean fisik $K_q$ dari panjang jalan dibagi panjang rata-rata kendaraan (termasuk jarak aman) sebelum menulis posisi keempat Kendall.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Area bongkar muat gudang memiliki $c = 2$ dok paralel dan lahan tunggu sepanjang 60 meter (1 truk = 15 meter, sehingga $K_q = 4$ truk menunggu). Dengan kedatangan acak dan waktu bongkar seragam sekitar 20 menit ($E_4$), notasinya adalah $M/E_4/2/6/\infty/\text{FIFO}$. Latihan: Tuliskan notasi untuk lahan parkir 50 slot tanpa antrean menunggu di luar gerbang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi arus lalu lintas makroskopik atau teori gelombang kejut jalan raya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penerapan Bab 9 di sektor transportasi.</p>
  <h4>Kesalahan umum</h4><p>Menulis kapasitas ruang tunggu truk sebagai $\infty$ ketika lahan hanya muat 4 truk sebelum meluap ke jalan raya.</p>
  </details>
  <details>
  <summary><h3>C. Translasi sistem TI, telekomunikasi, dan pusat panggilan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada translasi sistem ti, telekomunikasi, dan pusat panggilan sebagai komponen kunci Bab 10 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan arsitektur antrean digital (router, web server, call center) ke notasi Kendall termasuk kasus buffer terbatas dan abandonment. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Call center: $M/M/c$ dengan reneging (<code>+M</code>). Router jaringan: buffer paket $K$ terbatas ($M/G/1/K$). Server aplikasi: layanan cepat hampir deterministik. Sistem telepon tanpa antrean ($M/M/c/c$).</p>
  <h4>Definisi &amp; notasi</h4><p>Perluasan umum call center dengan kesabaran eksponensial: $M/M/c+M$; sistem paket dengan kapasitas buffer $B$ paket dan 1 tautan keluar: $M/G/1/(B+1)/\infty/\text{FIFO}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah sistem digital menjatuhkan paket (packet drop) saat penuh; jika ya, posisi keempat $K$ wajib berhingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah server antrean cetak memiliki 1 printer dan memori penampung tepat 20 dokumen menunggu; kedatangan dokumen acak dan ukuran berkas sangat bervariasi ($c_s = 1,5$). Notasinya adalah $M/G/1/21/\infty/\text{FIFO}$. Latihan: Jelaskan perbedaan operasional antara $M/M/5/5$ dan $M/M/5/25$ pada layanan telepon.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi protokol TCP/IP atau kode program server.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi Kendall dengan sistem antrean virtual Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap buffer paket tidak terbatas sehingga gagal memprediksi tingkat kehilangan paket (drop rate).</p>
  </details>
  <details>
  <summary><h3>D. Translasi manufaktur dan bengkel pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada translasi manufaktur dan bengkel pemeliharaan sebagai komponen kunci Bab 10 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan stasiun kerja pabrik dan layanan perbaikan mesin (populasi terbatas) dalam notasi Kendall. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Lini produksi otomatis ($D/D/1$ atau $M/D/1$). Perbaikan mesin dengan armada kecil $N$ ($M/M/c/N/N$). Stasiun inspeksi kualitas ($M/E_k/1$). Pengelompokan batch sebelum oven/pemanggang.</p>
  <h4>Definisi &amp; notasi</h4><p>Model machine-repairman: $N$ mesin, $c$ teknisi ($c \le N$), kapasitas sistem $K = N$, populasi $N$, ditulis $M/M/c/N/N/\text{FIFO}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan kedatangan bahan baku dari luar ($N = \infty$) dengan kerusakan armada mesin internal ($N$ kecil berhingga).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bengkel internal melayani $N = 8$ mesin bubut dengan $c = 2$ teknisi, waktu antar-rusak dan waktu perbaikan diasumsikan eksponensial. Notasi lengkapnya adalah $M/M/2/8/8/\text{FIFO}$. Latihan: Tuliskan notasi Kendall untuk mesin penyegel otomatis yang bekerja tepat 12 detik per kotak dengan kedatangan kotak dari pekerja manusia ($c_a = 1$).</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian peluang stasioner model perbaikan mesin dibahas dalam buku teori antrean lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep populasi terbatas Bab 1 dengan kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $M/M/2$ standar untuk 8 mesin pabrik padahal laju kedatangan turun saat sebagian mesin sedang diperbaiki.</p>
  </details>
  <details>
  <summary><h3>E. Identifikasi kasus yang TIDAK muat pada notasi Kendall standar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada identifikasi kasus yang tidak muat pada notasi kendall standar sebagai komponen kunci Bab 10 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali sistem nyata yang memerlukan perluasan di luar enam posisi standar (jaringan multi-node, non-stasioner, server heterogen, balking kompleks). [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Laju bergantung waktu $\lambda(t)$. Perilaku balking dan reneging dinamis. Topologi seri, bercabang, atau feedback. Server paralel heterogen ($\mu_1 \ne \mu_2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Penanda perluasan: $M(t)$ untuk laju tak stasioner, $+M$ untuk reneging eksponensial, $M^{[X]}$ untuk bulk arrival, atau dekomposisi per node $i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila sebuah sistem melanggar dua atau lebih asumsi Kendall standar secara bersamaan, arahkan masalah tersebut ke simulasi peristiwa diskret (Blueprint Buku 33).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Unit Gawat Darurat memiliki kedatangan bervariasi per jam ($\lambda(t)$), 3 level prioritas triase, dokter dan perawat dengan kecepatan heterogen, serta aliran seri ke radiologi dan laboratorium. Sistem ini melampaui notasi Kendall tunggal sehingga perlu didekomposisi per node atau disimulasikan. Latihan: Sebutkan 2 ciri sistem nyata yang membuat notasi $A/B/c/K/N/D$ standar tidak cukup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuat desain algoritma simulasi lengkap (diserahkan ke Buku 33).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keputusan pemilihan pendekatan model pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu rumus $M/M/c$ pada sistem IGD multi-tahap tanpa menjelaskan keterbatasannya.</p>
  </details>
  <details>
  <summary><h3>F. Tabel audit translasi Kendall lintas empat sektor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tabel audit translasi kendall lintas empat sektor sebagai komponen kunci Bab 10 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun format dokumentasi baku satu halaman untuk memverifikasi kelengkapan enam posisi Kendall, satuan, dan asumsi sebelum perhitungan dimulai. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Kolom wajib: objek pelanggan, server, $(A, B, c, K, N, D)$, satuan waktu, status validasi. Pencatatan sumber angka ($\% $ sampel atau wawancara). Pencatatan fitur yang diabaikan (misal balking kecil). Keterlacakan bagi tim produksi maupun pengulas.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi dimensi wajib: $\lambda$ dan $\mu$ memakai satuan waktu identik; $K \ge c$; $N \ge K$ (atau $N = \infty$); jika $K = \infty$ dan $N = \infty$ wajib $\rho = \lambda/(c\mu) \lt 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi tabel enam posisi secara lengkap sebelum membuka kalkulator atau menulis kode simulasi agar seluruh tim sepakat pada objek model.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada audit klinik 2 dokter dan 8 kursi ($\lambda = 6$/jam, $E[S] = 15$ menit $= 0,25$ jam, $\mu = 4$/jam), seluruh syarat lolos: $K = 10 \ge c = 2$, $N = \infty$, dan $\rho = 6 / (2 \times 4) = 0,75 \lt 1$. Latihan: Temukan satu cacat konsistensi pada spesifikasi $M/M/3/2/\infty/\text{FIFO}$ dengan $\lambda = 12$/jam dan $E[S] = 10$ menit.</p>
  <h4>Batas Cakupan</h4><p>Format tabel bersifat umum bagi pemodelan antrean terapan, bukan standar ISO wajib.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup blok translasi sebelum masuk ke perluasan notasi pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke angka hasil perhitungan tanpa mendokumentasikan alasan pemilihan tiap kode Kendall.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Perluasan Notasi Kendall untuk Sistem Kompleks</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum ekstensi simbolik baku yang sering dijumpai di literatur modern untuk kedatangan/layanan berkelompok, kesabaran terbatas, dan non-stasioneritas.</p>
  <details>
  <summary><h3>A. Notasi kedatangan berkelompok ($M^{[X]}$) dan layanan berkelompok ($M^{[Y]}$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada notasi kedatangan berkelompok ($m^{[x]}$) dan layanan berkelompok ($m^{[y]}$) sebagai komponen kunci Bab 11 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan notasi superskrip $[X]$ dan $[Y]$ untuk membedakan kedatangan rombongan dari layanan batch. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Arti $[X]$: ukuran batch kedatangan acak. Arti $[Y]$: kapasitas maksimum batch layanan (misalnya lift atau oven). Perbedaan antara batch tetap $b$ dan batch acak $X$. Contoh lift gedung dan shuttle bandara.</p>
  <h4>Definisi &amp; notasi</h4><p>Model layanan batch: $M/M^{[b]}/1$ berarti kedatangan tunggal Poisson dengan server memproses paling banyak $b$ pelanggan sekaligus; $M^{[X]}/M/1$ berarti kedatangan kelompok ukuran $X$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah batch terjadi di pintu masuk (kedatangan) atau di mesin server (layanan) sebelum meletakkan superskrip $[X]$ pada posisi pertama atau kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Oven roti memproses tepat $b = 12$ loyang sekaligus dalam satu siklus 20 menit dengan adonan datang acak satu per satu ($M/D^{[12]}/1$). Sebaliknya, rombongan keluarga datang rata-rata 3,2 orang per meja menuju pelayan restoran ($M^{[X]}/M/c$). Latihan: Tentukan notasi untuk bus wisata berisi 20 orang yang tiba acak menuju 1 loket tiket yang melayani 1 orang per transaksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan akar persamaan karakteristik untuk model $M^{[X]}/M/1$.</p>
  <h4>Keterkaitan</h4><p>Memperluas materi kedatangan berkelompok dari Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menulis $M/M^{[X]}/1$ padahal yang datang berkelompok adalah pelanggan, bukan proses layanannya.</p>
  </details>
  <details>
  <summary><h3>B. Notasi abandonment / kesabaran terbatas ($M/M/c+M$ dan $+G$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada notasi abandonment / kesabaran terbatas ($m/m/c+m$ dan $+g$) sebagai komponen kunci Bab 11 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tambahan simbol $+M$ atau $+G$ (model Erlang-A) yang sangat lazim pada pemodelan call center dan layanan daring. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Arti $+M$: waktu kesabaran (patience) eksponensial dengan laju $\theta$. Arti $+G$: distribusi kesabaran umum. Perbedaan Erlang-C ($M/M/c$, tak pernah batal) dan Erlang-A ($M/M/c+M$). Dampak stabilisasi: sistem $+M$ selalu stabil bahkan saat $\rho \ge 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Model $M/M/c+M$ memiliki laju keluar efektif saat $n > c$: $\mu_n = c\mu + (n - c)\theta$, sehingga rantai selalu stabil untuk setiap $\lambda > 0$ selama $\theta > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan $+M$ atau $+G$ bila log data mencatat persentase pembatalan antrean (abandonment rate) di atas 2%-3%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pusat layanan pelanggan menerima 100 panggilan/jam dengan 5 agen berkecepatan 18 panggilan/jam/agen ($c\mu = 90$/jam, sehingga $\rho = 100/90 = 1,11 > 1$). Pada model $M/M/5$ biasa, antrean meledak tak terhingga; namun karena penelepon bersedia menunggu rata-rata 6 menit ($\theta = 10$/jam), pada $n = 6$ (1 menunggu) sudah ada laju keluar $90 + 10 = 100$/jam sehingga panjang antrean terbatas. Latihan: Tentukan panjang antrean rata-rata kasar $L_q$ saat laju keluar menyamai laju masuk jika $\lambda = 110$/jam.</p>
  <h4>Batas Cakupan</h4><p>Fungsi probabilitas gamma tak lengkap untuk Erlang-A penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perilaku reneging Bab 5C ke tata nama baku industri.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan abandonment pada call center sibuk sehingga model menyarankan penambahan agen berlebihan.</p>
  </details>
  <details>
  <summary><h3>C. Notasi non-stasioner ($M(t)/M(t)/c(t)$) dan penjadwalan shift</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada notasi non-stasioner ($m(t)/m(t)/c(t)$) dan penjadwalan shift sebagai komponen kunci Bab 11 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami tanda ketergantungan waktu $(t)$ pada laju kedatangan, laju layanan, dan jumlah server yang dijadwalkan menurut jam. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Arti $\lambda(t)$ dan $\mu(t)$. Arti $c(t)$ sebagai profil jadwal shift server. Pendekatan Stationary Independent Period-by-Period (SIPP). Kapan SIPP bekerja baik vs. meleset akibat efek luapan (backlog spillover).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pendekatan SIPP di blok waktu $j$, kapasitas dipilih memenuhi $\rho_j = \frac{\lambda_j}{c_j \mu_j} \lt 1$ sekaligus $SL_j(\tau) \ge p_{\text{target}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi hari kerja menjadi blok 30 atau 60 menit; periksa apakah sisa antrean akhir blok $j$ masih kecil sebelum memodelkan blok $j+1$ secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bank memiliki profil beban 09.00-11.00 ($\lambda_1 = 20$/jam), 11.00-13.00 ($\lambda_2 = 45$/jam), dan 13.00-15.00 ($\lambda_3 = 25$/jam) dengan $\mu = 12$/jam/teller. Jadwal SIPP yang masuk akal adalah $c(t) = (3, 5, 3)$ teller (utilisasi masing-masing $0,56$, $0,75$, dan $0,69$). Latihan: Hitung utilisasi pada blok 11.00-13.00 jika hanya 4 teller yang aktif.</p>
  <h4>Batas Cakupan</h4><p>Metode fluid-model atau simulasi penuh $M(t)/M/c(t)$ dibahas di Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menyambung pembahasan kedatangan tak stasioner Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan SIPP secara kaku ketika satu blok sebelumnya dibiarkan jenuh ($\rho \ge 1$) sehingga backlog tumpah ke blok berikutnya.</p>
  </details>
  <details>
  <summary><h3>D. Notasi layanan mandiri ($M/G/\infty$) dan server tak terbatas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada notasi layanan mandiri ($m/g/\infty$) dan server tak terbatas sebagai komponen kunci Bab 11 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kapan jumlah server dapat diaproksimasi tak terbatas sehingga tidak ada waktu tunggu ($W_q = 0, L_q = 0$). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Ciri sistem self-service: tidak pernah ada pelanggan mengantre. Contoh: siaran web/streaming, slot lahan sangat luas, waktu masa inap. Hasil penting: rata-rata entitas aktif $L = \lambda E[S]$. Penerapan untuk menaksir kebutuhan kapasitas puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $M/G/\infty$, berlaku $W_q = 0$, $L_q = 0$, dan $L = \lambda E[S]$; jumlah entitas aktif di keadaan tunak mengikuti distribusi $\text{Poisson}(\lambda E[S])$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $M/G/\infty$ sebagai taksiran awal 'kebutuhan kapasitas tanpa antrean' sebelum menetapkan batas $c$ berhingga pada desain nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Platform webinar menerima $\lambda = 120$ pengguna baru/jam dan rata-rata setiap pengguna menonton selama $E[S] = 45$ menit ($0,75$ jam). Tanpa batas kuota, rata-rata penonton serentak adalah $L = 120 \times 0,75 = 90$ pengguna. Untuk menjamin peluang penolakan sangat kecil, kapasitas server disiapkan jauh di atas 90 (misal $90 + 3\sqrt{90} \approx 118$ koneksi). Latihan: Hitung rata-rata jumlah mobil terparkir pada bandara dengan $\lambda = 80$ mobil/jam dan rata-rata lama parkir 2,5 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan teorema Palm-Khinchine untuk sifat insensitivitas distribusi $G$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi posisi ketiga $c = \infty$ dari Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan taksiran rata-rata $L = 90$ sebagai batas kapasitas keras tanpa cadangan fluktuasi Poisson $\sqrt{L}$.</p>
  </details>
  <details>
  <summary><h3>E. Notasi khusus antrean prioritas dan sistem retrial</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada notasi khusus antrean prioritas dan sistem retrial sebagai komponen kunci Bab 11 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal penanda tambahan yang lazim pada jurnal teknik industri dan ilmu komputer untuk prioritas multi-kelas dan orbit retrial. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Penanda <code>PR</code> dengan jumlah kelas $r$. Notasi retrial (misalnya $M/M/1/R$ atau <code>RS</code>). Penanda polling system (server melayani beberapa antrean bergilir). Pentingnya definisi eksplisit di setiap dokumen model.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila digunakan notasi tak baku di luar $A/B/c/K/N/D$, definisikan setiap simbol tambahan dalam satu kalimat tepat di bawah notasi tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu rujuk kamus simbol jurnal atau buku acuan (seperti Shortle et al. [S1]) agar pembaca tidak salah menafsirkan kode tambahan seperti <code>R</code> atau <code>RS</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah loket melayani 3 kelas prioritas non-preemptif dengan antrean tak terbatas dan ditulis $M/M/2/\infty/\infty/\text{PR}_3\text{(NP)}$. Keterangan <code>(NP)</code> secara eksplisit mencegah pembaca mengira sistem bersifat preemptif. Latihan: Tuliskan keterangan singkat yang jelas untuk membedakan <code>PR(P-resume)</code> dari <code>PR(NP)</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teori sistem polling siklik atau algoritma optimasi retrial.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum membandingkan peta keluarga model di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai singkatan notasi buatan sendiri tanpa keterangan sehingga tidak terbaca oleh rekan tim.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Peta Keluarga Model Antrean: Dari M/M/1 ke G/G/c</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan peta orientasi seluruh keluarga model utama agar pembaca tahu model mana yang masuk cakupan Buku 30, 31, 32, atau simulasi di Buku 33.</p>
  <details>
  <summary><h3>A. Keluarga Markovian dasar: M/M/1, M/M/c, dan M/M/1/K</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada keluarga markovian dasar: m/m/1, m/m/c, dan m/m/1/k sebagai komponen kunci Bab 12 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan syarat asumsi dan batas cakupan ketiga model Markovian paling terkenal sebagai penunjuk arah Rumpun 05. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>$M/M/1$: satu server, ruang tak terbatas (Buku 30). $M/M/c$: banyak server identik paralel (Buku 31). $M/M/1/K$ dan $M/M/c/K$: ruang terbatas (Buku 32). Kesamaan asumsi: kedatangan Poisson dan layanan eksponensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh keluarga $M/M/*$ mensyaratkan $c_a = 1$ dan $c_s = 1$; perbedaannya hanya pada parameter struktural $(c, K)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bagan alir: cek $K$ (terbatas -> Buku 32), jika tak terbatas cek $c$ ($c = 1$ -> Buku 30, $c \ge 2$ -> Buku 31).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kafe satu barista dengan ruang tunggu tak terbatas dan $c_a \approx 1, c_s \approx 1$ masuk Buku 30 ($M/M/1$); bank dengan 4 teller identik dan satu antrean masuk Buku 31 ($M/M/4$); parkir 20 slot masuk Buku 32 ($M/M/20/20$). Latihan: Petakan satu loket klinik dengan 1 dokter dan maksimal 5 kursi tunggu ke buku yang tepat di Rumpun 05.</p>
  <h4>Batas Cakupan</h4><p>Seluruh rumus eksak kinerja $M/M/1$, $M/M/c$, dan $M/M/c/K$ sengaja ditahan di buku masing-masing.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai jembatan navigasi eksplisit antar-buku Rumpun 05.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua model antrean harus diselesaikan dengan simulasi padahal bentuk tertutup Markovian cukup akurat.</p>
  </details>
  <details>
  <summary><h3>B. Keluarga non-Markovian satu server: M/G/1 dan peran Pollaczek-Khinchine</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada keluarga non-markovian satu server: m/g/1 dan peran pollaczek-khinchine sebagai komponen kunci Bab 12 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara konseptual mengapa $M/G/1$ penting ketika waktu layanan tidak eksponensial ($c_s \ne 1$) sementara kedatangan tetap Poisson. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Asumsi kedatangan Poisson ($c_a = 1$) tetapi layanan umum ($c_s$ bebas). Rumus Pollaczek-Khinchine sebagai jembatan $M/M/1$ ($c_s=1$) ke $M/D/1$ ($c_s=0$). Kepekaan $W_q$ hanya pada rata-rata dan variansi layanan. Kapan $M/G/1$ menggantikan $M/M/1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk terkenal Pollaczek-Khinchine untuk $M/G/1$ (disajikan sebagai peta perbandingan): $L_q = \frac{\rho^2(1 + c_s^2)}{2(1 - \rho)}$ dengan $\rho = \lambda / \mu \lt 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa nilai $c_s^2$: bila $c_s^2 \lt 0,5$ atau $c_s^2 > 1,5$, model $M/M/1$ akan meleset jauh dan wajib menggunakan keluarga $M/G/1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,80$, rumus $M/M/1$ ($c_s = 1$) memberi $L_q = 0,64(2)/0,40 = 3,20$ pelanggan. Jika layanan sebenarnya deterministik ($c_s = 0$, $M/D/1$), $L_q = 0,64(1)/0,40 = 1,60$ (separuhnya!). Jika layanan hiper-eksponensial ($c_s = 2$), $L_q = 0,64(5)/0,40 = 8,00$ (2,5 kali lipat!). Latihan: Hitung $L_q$ untuk $M/E_4/1$ ($c_s^2 = 0,25$) pada $\rho = 0,80$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian persamaan Pollaczek-Khinchine via rantai Markov terbenam berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pentingnya pengukuran simpangan baku layanan pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai $M/M/1$ untuk layanan mesin otomatis ($c_s \approx 0$) sehingga membangun ruang tunggu dua kali terlalu besar.</p>
  </details>
  <details>
  <summary><h3>C. Keluarga umum G/G/1 dan G/G/c serta aproksimasi Kingman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada keluarga umum g/g/1 dan g/g/c serta aproksimasi kingman sebagai komponen kunci Bab 12 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan pendekatan praktis untuk sistem ketika baik kedatangan maupun layanan bukan eksponensial ($c_a \ne 1, c_s \ne 1$). [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Arti notasi $G/G/1$ dan $G/G/c$. Aproksimasi heavy-traffic Kingman sebagai alat estimasi cepat. Kelebihan: hanya butuh 4 angka ($\lambda, \mu, c_a, c_s$). Batas keakuratan saat $\rho$ rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi Kingman untuk $G/G/1$: $W_q \approx \left(\frac{\rho}{1 - \rho}\right)\left(\frac{c_a^2 + c_s^2}{2}\right)\frac{1}{\mu}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus Kingman hanya sebagai penaksiran orde besaran cepat ketika data menunjukkan $c_a \ne 1$ dan $c_s \ne 1$, lalu verifikasi melalui simulasi jika keputusan bernilai tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem produksi memiliki $\lambda = 8$/jam, $\mu = 10$/jam ($\rho = 0,80$, $E[S] = 6$ menit), $c_a = 0,5$, dan $c_s = 0,5$. Aproksimasi Kingman memberi $W_q \approx (0,80/0,20) \times ((0,25+0,25)/2) \times 6 = 4 \times 0,25 \times 6 = 6,0$ menit (jauh di bawah $M/M/1$ sebesar $24,0$ menit). Latihan: Hitung perkiraan $W_q$ bila $c_a = 1,2$ dan $c_s = 0,8$ pada $\lambda, \mu$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Ekstensi aproksimasi Allen-Cunneen penuh untuk $G/G/c$ hanya dirujuk tanpa penurunan.</p>
  <h4>Keterkaitan</h4><p>Menyambung diskusi faktor variabilitas dari Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan aproksimasi Kingman sebagai angka eksak untuk merancang kontrak SLA berpenalti tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Kapan beralih dari model analitik ke simulasi peristiwa diskret</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kapan beralih dari model analitik ke simulasi peristiwa diskret sebagai komponen kunci Bab 12 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kriteria keputusan objektif kapan rumus tertutup tidak memadai sehingga memerlukan simulasi (Blueprint Buku 33). [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Kriteria pemicu simulasi: multi-tahap kompleks, aturan prioritas dinamis, non-stasioner kuat. Perbandingan biaya/waktu: analitik cepat untuk screening vs. simulasi untuk detail. Bahaya menggunakan simulasi tanpa mengerti model analitik sederhana. Strategi hibrida: validasi awal simulasi dengan kasus $M/M/c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: gunakan analitik bila error model $\le 15\%$ memadai untuk keputusan; gunakan simulasi bila interaksi aturan bisnis menyebabkan penyimpangan struktural besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun selalu model analitik sederhana ($M/M/1$, $M/M/c$, atau Kingman) terlebih dahulu sebagai pembanding kewarasan (sanity check) keluaran simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mengecek apakah 2 atau 3 loket kasir lebih masuk akal pada jam normal, model $M/M/c$ butuh waktu hitung di bawah 1 menit. Namun untuk mengevaluasi 4 dokter triase, jalur laboratorium terbagi, dan jam buka tak stasioner selama 24 jam, simulasi peristiwa diskret wajib dipilih. Latihan: Tentukan apakah kasus parkir 15 slot tanpa antrean memerlukan simulasi penuh atau cukup model analitik.</p>
  <h4>Batas Cakupan</h4><p>Pembangunan kode dan desain eksperimen simulasi dibahas lengkap di Blueprint Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari blok antrean (Buku 29-32) ke blok simulasi (Buku 33-34).</p>
  <h4>Kesalahan umum</h4><p>Langsung membangun simulasi rumit tanpa memeriksa Hukum Little dan batas analitik sederhana.</p>
  </details>
  <details>
  <summary><h3>E. Matriks perbandingan asumsi dan kebutuhan data tiap keluarga model</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada matriks perbandingan asumsi dan kebutuhan data tiap keluarga model sebagai komponen kunci Bab 12 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan ringkasan terstruktur parameter minimum yang dibutuhkan sebelum memilih satu keluarga model antrean. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>$M/M/1$: $(\lambda, \mu)$. $M/M/c$: $(\lambda, \mu, c)$. $M/G/1$: $(\lambda, \mu, \sigma_S)$. $G/G/c$: $(\lambda, \mu, \sigma_A, \sigma_S, c)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin umum distribusi ($M \to E_k \to G$), semakin banyak momen statistik (rata-rata, simpangan baku, bentuk) yang wajib diestimasi dari data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuaikan kompleksitas model dengan mutu data lapangan; bila sampel kecil ($n \lt 30$), model sederhana dengan uji sensitivitas sering lebih tangguh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika survei cepat hanya menghasilkan rata-rata $\bar{A} = 5$ menit dan $\bar{S} = 4$ menit dari 20 pengamatan tanpa data variansi, gunakan $M/M/1$ sekaligus uji skenario batas bawah ($D$: $c_s = 0$) sebagai rentang keputusan. Latihan: Sebutkan data tambahan apa yang harus dikumpulkan agar bisa berpindah dari $M/M/1$ ke $G/G/1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemilihan model statistik berbasis kriteria AIC/BIC.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebelum membahas pengumpulan dan audit data di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan ribuan baris data waktu tetapi lupa mencatat apakah dua server berbeda melayani secara paralel atau seri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengumpulan Data, Estimasi Parameter, dan Uji Asumsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prosedur praktis mengumpulkan stempel waktu di lapangan, mengestimasi $(\lambda, \mu, c_a, c_s)$, serta menguji kesesuaian distribusi secara sederhana.</p>
  <details>
  <summary><h3>A. Rancangan lembar pencatatan waktu dan titik observasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rancangan lembar pencatatan waktu dan titik observasi sebagai komponen kunci Bab 13 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun protokol pengumpulan data tiga stempel waktu: waktu tiba ($t_a$), waktu mulai dilayani ($t_b$), dan waktu selesai ($t_e$). [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Tiga kolom wajib: $(t_a, t_b, t_e)$. Kolom penanda tambahan: kelas prioritas, ID server, status batal (reneging). Penentuan durasi observasi agar mencakup minimal beberapa siklus penuh. Pemisahan pengamat kedatangan dari pengamat server bila padat.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari tiga stempel waktu per pelanggan $i$: waktu antar-kedatangan $A_i = t_{a,i} - t_{a,i-1}$, waktu tunggu $W_{q,i} = t_{b,i} - t_{a,i}$, waktu layanan $S_i = t_{e,i} - t_{b,i}$, dan total $W_i = t_{e,i} - t_{a,i}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji coba pencatatan 15 menit (pilot run) sebelum survei utama guna memastikan definisi 'tiba' dan 'selesai' seragam di seluruh pengamat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelanggan #12 tiba $t_a = 10\text{:}04$, mulai dilayani $t_b = 10\text{:}11$, dan selesai $t_e = 10\text{:}16$. Maka diperoleh $W_{q,12} = 7$ menit, $S_{12} = 5$ menit, dan $W_{12} = 12$ menit. Latihan: Tentukan ketiga nilai tersebut untuk pelanggan yang tiba pukul $09\text{:}50$, mulai $09\text{:}50$, dan selesai $09\text{:}54\text{:}30$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integrasi otomatis dengan basis data sensor IoT.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan pengukuran laju dari Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencatat waktu tiba dan waktu selesai sehingga waktu tunggu dan waktu layanan tidak dapat dipisahkan.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi titik parameter dan ukuran sampel minimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada estimasi titik parameter dan ukuran sampel minimum sebagai komponen kunci Bab 13 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi rata-rata, simpangan baku, dan galat baku ($SE$) untuk $\bar{A}$ dan $\bar{S}$ guna menilai kecukupan jumlah pengamatan. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Estimator tak bias $\bar{x}$ dan $s$. Galat baku rata-rata $SE = s / \sqrt{n}$. Dampak kesalahan estimasi $\lambda$ dan $\mu$ saat utilisasi tinggi. Target praktis $n \ge 50 - 100$ observasi per blok stasioner.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat baku relatif rata-rata: $\frac{SE}{\bar{x}} = \frac{c_v}{\sqrt{n}}$; untuk memperkecil galat setengahnya dibutuhkan sampel $4$ kali lebih banyak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $SE/\bar{x}$ segera setelah survei; bila melebihi 10%, perluas durasi observasi sebelum mengambil keputusan kapasitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari $n = 25$ waktu layanan diperoleh $\bar{S} = 4,0$ menit dan $s_S = 4,0$ menit ($c_s = 1,0$), sehingga $SE/\bar{S} = 1,0/\sqrt{25} = 0,20$ (20%, terlalu lebar). Untuk menurunkannya ke 10%, diperlukan $n = (1,0 / 0,10)^2 = 100$ observasi. Latihan: Hitung jumlah sampel minimum agar galat baku relatif $\le 5\%$ pada data deterministik-kasar dengan $c_s = 0,4$.</p>
  <h4>Batas Cakupan</h4><p>Inferensi interval kepercayaan eksak rasio $\rho = \lambda/\mu$ berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis sensitivitas parameter pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengambil kesimpulan kapasitas hanya dari 10 observasi saat satu hari sepi.</p>
  </details>
  <details>
  <summary><h3>C. Pemeriksaan visual histogram dan plot kuantil-kuantil (Q-Q)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemeriksaan visual histogram dan plot kuantil-kuantil (q-q) sebagai komponen kunci Bab 13 [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan pemeriksaan grafis cepat untuk membedakan pola eksponensial, Erlang, dan deterministik sebelum uji formal. [S3]</p>
  <h4>Poin bahasan</h4><p>Ciri histogram eksponensial: puncak tertinggi di dekat 0 dan ekor kanan panjang. Ciri Erlang/Normal-miring: puncak tunggal jauh dari 0. Ciri bimodal: indikasi campuran dua jenis transaksi berbeda. Kegunaan plot log-survival $\ln P(X > x)$ terhadap $x$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk distribusi eksponensial $P(X > x) = e^{-\lambda x}$, grafik $\ln \hat{S}(x)$ terhadap $x$ membentuk garis lurus melalui $(0, 0)$ dengan kemiringan $-\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dulu apakah histogram memiliki dua puncak (bimodal); bila ya, pisahkan data berdasarkan jenis layanan sebelum memilih distribusi tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Histogram waktu layanan bengkel menunjukkan puncak pertama di 15 menit (ganti oli) dan puncak kedua di 120 menit (turun mesin). Menggabungkan keduanya dalam satu distribusi eksponensial menghasilkan rata-rata palsu yang tidak mewakili salah satu layanan. Latihan: Tentukan bentuk kurva $\ln \hat{S}(x)$ bila data benar-benar deterministik di $x = 5$ menit.</p>
  <h4>Batas Cakupan</h4><p>Panduan detail estimasi parameter distribusi khusus dibahas di Law [S3].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data empiris ke pemilihan simbol $A$ dan $B$ Kendall di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan uji statistik tanpa melihat histogram sehingga gagal menyadari data bimodal.</p>
  </details>
  <details>
  <summary><h3>D. Uji kesesuaian (Goodness-of-Fit) Chi-square untuk distribusi Poisson/Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada uji kesesuaian (goodness-of-fit) chi-square untuk distribusi poisson/eksponensial sebagai komponen kunci Bab 13 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan uji Chi-square dasar pada data cacahan kedatangan per interval waktu untuk menguji asumsi kedatangan Poisson. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Pembentukan kelas/bin frekuensi observasi ($O_i$) dan harapan ($E_i$). Syarat praktis $E_i \ge 5$ pada setiap kelas (penggabungan ekor). Derajat kebebasan $df = k - 1 - m$ ($m = 1$ jika $\lambda$ diestimasi dari data). Aturan keputusan berdasarkan $\chi^2_{\text{hitung}}$ vs. nilai kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Statistik uji Chi-square: $\chi^2 = \sum_{i=1}^{k} \frac{(O_i - E_i)^2}{E_i}$ dengan derajat kebebasan $df = k - 1 - m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan kelas ujung kanan dengan nilai harapan $E_i \lt 5$ sebelum menjumlahkan kontribusi agar statistik $\chi^2$ tidak melambung semu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 4 kelas frekuensi cacahan kedatangan per 10 menit dengan $O = (18, 22, 12, 8)$ dan ekspektasi Poisson $E = (16, 20, 14, 10)$, nilai $\chi^2 = (4/16) + (4/20) + (4/14) + (4/10) = 0,25 + 0,20 + 0,286 + 0,40 = 1,136$. Dengan $df = 4 - 1 - 1 = 2$ dan $\chi^2_{0,05;2} = 5,991$, hipotesis Poisson tidak ditolak. Latihan: Hitung statistik $\chi^2$ bila $O = (25, 15, 10, 10)$ dengan $E$ sama.</p>
  <h4>Batas Cakupan</h4><p>Uji Kolmogorov-Smirnov dan Anderson-Darling kontinu hanya dirujuk sebagai alternatif pada Law [S3].</p>
  <h4>Keterkaitan</h4><p>Memverifikasi asumsi simbol $M$ pada posisi pertama Kendall.</p>
  <h4>Kesalahan umum</h4><p>Tidak menggabungkan kelas ekor dengan $E_i = 0,4$ sehingga menghasilkan penolakan palsu terhadap distribusi Poisson.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan independensi dan autokorelasi interval antar-kejadian</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemeriksaan independensi dan autokorelasi interval antar-kejadian sebagai komponen kunci Bab 13 [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa waktu antar-kedatangan atau waktu layanan berturutan bersifat independen (tidak membentuk gumpalan atau pola siklus). [S3]</p>
  <h4>Poin bahasan</h4><p>Scatter plot pasangan $(A_i, A_{i+1})$. Koefisien autokorelasi jeda-1 ($r_1$). Penyebab autokorelasi: kedatangan rombongan, kelelahan staf, jadwal rapat. Dampak autokorelasi positif: antrean lebih panjang dari prediksi $M/M/1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien autokorelasi sampel jeda-1: $r_1 = \frac{\sum_{i=1}^{n-1}(x_i - \bar{x})(x_{i+1} - \bar{x})}{\sum_{i=1}^{n}(x_i - \bar{x})^2}$; independensi kasar diuji dengan $|r_1| \le 2/\sqrt{n}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $r_1$ pada deret waktu layanan $S_1, S_2, \dots, S_n$ sesuai urutan asli (jangan diurutkan dari kecil ke besar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $n = 100$ data waktu antar-kedatangan, batas signifikansi kasar adalah $2/\sqrt{100} = 0,20$. Jika hasil perhitungan menunjukkan $r_1 = 0,42$, terdapat autokorelasi positif kuat (misalnya rombongan datang beruntun). Latihan: Tentukan batas signifikansi kasar $2/\sqrt{n}$ untuk $n = 64$ dan $n = 400$ observasi.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan deret waktu ARIMA lanjutan berada di luar cakupan buku antrean.</p>
  <h4>Keterkaitan</h4><p>Menjaga keabsahan notasi $GI$ (general independent) pada Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mengacak urutan data sebelum uji independensi sehingga selalu memperoleh $r_1 \approx 0$.</p>
  </details>
  <details>
  <summary><h3>F. Penanganan data terpotong (censored) dan pencatatan balking di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penanganan data terpotong (censored) dan pencatatan balking di lapangan sebagai komponen kunci Bab 13 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi data yang hilang akibat penolakan ruang penuh (blocking), balking, atau penutupan jam kerja di akhir shift. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Perbedaan data lengkap vs. data tersensor kanan. Bias estimasi $\lambda$ dari catatan kasir saja. Teknik penghitungan rasio balking terpisah di pintu masuk. Pencatatan sisa antrean saat loket ditutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimator laju permintaan total dengan koreksi balking: $\hat{\lambda}_{\text{tot}} = \frac{\hat{\lambda}_{\text{masuk}}}{1 - \hat{p}_{\text{balk}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat secara terpisah pelanggan yang pergi tanpa transaksi selama 2-3 jam sibuk untuk menghitung $\hat{p}_{\text{balk}}$ sebelum merekomendasikan pengurangan server.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kasir melayani $\hat{\lambda}_{\text{masuk}} = 36$ pelanggan/jam selama jam puncak, sementara pengamat di pintu mencatat 10% orang berbalik arah karena antrean penuh ($\hat{p}_{\text{balk}} = 0,10$). Laju permintaan sejati sebenarnya $\hat{\lambda}_{\text{tot}} = 36 / (1 - 0,10) = 40$ pelanggan/jam. Latihan: Jika kasir hanya mencatat 28 pelanggan/jam sementara 30% pelanggan pergi tanpa dilayani, hitung $\hat{\lambda}_{\text{tot}}$.</p>
  <h4>Batas Cakupan</h4><p>Metode Kaplan-Meier dan estimasi survival tersensor penuh dibahas di cabang Biostatistika dan Rumpun 02 (Buku 13).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 sebelum masuk ke prinsip perancangan sistem di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan jumlah server karena volume transaksi kasir rendah padahal penyebabnya adalah antrean terlalu lambat memicu balking.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Merancang dan Memperbaiki Sistem Antrean Secara Struktural</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tuas desain non-matematis dan struktural (mengubah $\lambda$, $\mu$, variabilitas, topologi, dan persepsi tunggu) sebelum menambah jumlah server.</p>
  <details>
  <summary><h3>A. Empat tuas utama perbaikan: permintaan, kapasitas, variabilitas, dan struktur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada empat tuas utama perbaikan: permintaan, kapasitas, variabilitas, dan struktur sebagai komponen kunci Bab 14 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan seluruh intervensi manajerial ke empat variabel utama ($\lambda, \mu, c_a/c_s$, dan topologi $c/D$). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Meratakan $\lambda(t)$ (diskon jam sepi, sistem janji temu). Menaikkan $\mu$ (otomasi, pelatihan, alat kerja). Menurunkan variabilitas $c_a, c_s$ (SOP, pre-check dokumen). Mengubah struktur (pooling, jalur ekspres, prioritas).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan dampak biaya rendah ke tinggi: (1) turunkan $c_s$ dan terapkan pooling, (2) ratakan $\lambda(t)$, (3) naikkan $\mu$, (4) tambah jumlah server $c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi minimal satu perbaikan variabilitas atau pooling sebelum mengusulkan penambahan staf atau pembangunan loket baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Klinik berencana menambah dokter ketiga berbiaya mahal untuk menekan antrean pagi. Ternyata memindahkan 30% pasien kontrol rutin terjadwal ke slot sore memangkas puncak $\lambda$ dari 15 ke 10,5 pasien/jam dan menurunkan utilisasi dari 0,94 menjadi 0,66 tanpa biaya gaji tambahan. Latihan: Klasifikasikan 'formulir pra-registrasi daring' ke dalam salah satu dari empat tuas di atas.</p>
  <h4>Batas Cakupan</h4><p>Optimasi biaya marginal staf terhadap biaya tunggu dibahas kuantitatif di Blueprint Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori elemen sistem (Bab 1-6) ke keputusan manajerial.</p>
  <h4>Kesalahan umum</h4><p>Langsung menambah server baru padahal penyebab antrean adalah variabilitas layanan tinggi atau kedatangan yang menumpuk di satu jam.</p>
  </details>
  <details>
  <summary><h3>B. Sistem janji temu (appointment scheduling) untuk memangkas $c_a$</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sistem janji temu (appointment scheduling) untuk memangkas $c_a$ sebagai komponen kunci Bab 14 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme pergeseran kedatangan acak Poisson ($c_a = 1$) menjadi kedatangan terjadwal ($c_a \ll 1$) serta dampak keterlambatan. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Peran slot janji temu dalam menurunkan variansi kedatangan. Pengelolaan tingkat ketidakhadiran (no-show rate) melalui pengingat. Kombinasi pasien terjadwal dan buffer darurat/walk-in. Risiko overbooking berlebihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika laju no-show adalah $p_{\text{ns}}$, jumlah slot efektif untuk target kedatangan $M$ orang adalah $M_{\text{pesan}} = M / (1 - p_{\text{ns}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sisihkan 10%-20% kapasitas slot per sesi untuk menyerap pasien walk-in atau keterlambatan agar jadwal tidak terus bergeser menumpuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Klinik ingin melayani 16 pasien efektif per sesi dengan rata-rata tingkat no-show $p_{\text{ns}} = 0,20$ (20%). Jumlah janji temu yang perlu dibuka adalah $16 / (1 - 0,20) = 20$ slot. Latihan: Jika tingkat no-show turun menjadi 10% berkat pesan pengingat otomatis, berapa slot yang seharusnya dibuka?</p>
  <h4>Batas Cakupan</h4><p>Optimasi aturan appointment-block (Bailey-Welch) secara penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan konsep faktor variabilitas dari Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan overbooking tanpa memantau penurunan tingkat no-show sehingga menimbulkan antrean berat mendadak.</p>
  </details>
  <details>
  <summary><h3>C. Triage dan pre-processing di luar jalur kritis (offline task shifting)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada triage dan pre-processing di luar jalur kritis (offline task shifting) sebagai komponen kunci Bab 14 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memindahkan tugas persiapan dari meja server utama ke tahap awal mandiri atau kios agar waktu layanan murni $E[S]$ menyusut. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Pemisahan tugas kritis (harus di server) vs. non-kritis (bisa di luar loket). Contoh check-in daring, kios pemesanan mandiri, pengisian formulir awal. Dampak pemangkasan $E[S]$ sebesar 20% terhadap lonjakan kapasitas $\mu$. Syarat agar tahap persiapan tidak menciptakan bottleneck baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika proporsi waktu layanan yang dipindahkan ke luar loket adalah $f \in (0, 1)$, laju layanan baru meningkat menjadi $\mu_{\text{baru}} = \frac{\mu_{\text{lama}}}{1 - f}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit rincian aktivitas server selama 1 jam; pindahkan tugas mengetik data identitas atau verifikasi awal ke formulir mandiri bila menyerap $> 20\%$ durasi layanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loket layanan kependudukan rata-rata menghabiskan $E[S] = 10$ menit/orang ($\mu = 6$/jam), di mana 2,5 menit ($f = 0,25$) hanyalah pengisian formulir dasar. Dengan memindahkan pengisian formulir ke meja tunggu luar, $E[S]$ turun ke 7,5 menit dan laju layanan melonjak menjadi $6 / 0,75 = 8$/jam (+33,3%). Latihan: Hitung persentase kenaikan $\mu$ jika $f = 0,40$.</p>
  <h4>Batas Cakupan</h4><p>Perancangan antarmuka kios digital tidak dibahas dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dekomposisi layanan Bab 3 dan konsep bottleneck Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Memindahkan tugas dari kasir tetapi lupa menyediakan meja atau petunjuk jelas sehingga pelanggan tetap menanya di loket.</p>
  </details>
  <details>
  <summary><h3>D. Pengelolaan kapasitas fleksibel (cross-training dan server cadangan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengelolaan kapasitas fleksibel (cross-training dan server cadangan) sebagai komponen kunci Bab 14 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang sistem server serba bisa yang dapat dipanggil saat antrean melewati ambang pemicu tertentu. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Staf inti tetap + staf cadangan lintas tugas (floating staff). Ambang pemicu pembukaan loket baru ($n \ge n_{\text{on}}$) dan penutupan ($n \le n_{\text{off}}$). Pencegahan osilasi buka-tutup melalui celah histeresis ($n_{\text{on}} > n_{\text{off}}$). Trade-off biaya pelatihan lintas fungsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan histeresis pembukaan server cadangan: buka loket tambahan saat $n \ge n_{\text{on}}$, tutup kembali hanya setelah $n \le n_{\text{off}}$ dengan $n_{\text{on}} - n_{\text{off}} \ge 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pasang celah histeresis minimal 2 pelanggan agar staf cadangan tidak bolak-balik berpindah meja setiap satu transaksi selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Minimarket mengaktifkan kasir kedua begitu antrean di kasir pertama mencapai $n_{\text{on}} = 4$ orang, dan baru menutupnya kembali setelah total antrean turun menjadi $n_{\text{off}} = 1$ orang. Latihan: Jelaskan gangguan operasional yang muncul bila aturan yang dipakai adalah $n_{\text{on}} = 3$ dan $n_{\text{off}} = 3$.</p>
  <h4>Batas Cakupan</h4><p>Optimasi kebijakan switching threshold berbasis Markov decision process (MDP) berada di luar lingkup pengantar.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan laju layanan bergantung keadaan pada Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Melatih staf cadangan hanya sebagian sehingga waktu layanan di loket darurat dua kali lebih lambat dan tetap macet.</p>
  </details>
  <details>
  <summary><h3>E. Psikologi waktu tunggu dan komunikasi status antrean</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada psikologi waktu tunggu dan komunikasi status antrean sebagai komponen kunci Bab 14 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dimensi non-matematis persepsi waktu tunggu (waktu tunggu terasa lebih pendek bila ada kepastian, keadilan, dan aktivitas). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Perbedaan waktu tunggu objektif ($W_q$) dan waktu tunggu yang dirasakan (perceived wait). Pengaruh tampilan estimasi tunggu dan nomor antrean. Dampak rasa ketidakadilan pada pelanggaran FIFO. Bahaya memberikan estimasi waktu yang terlalu optimistis.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip buffer komunikasi: tampilkan estimasi konservatif $T_{\text{tampil}} \approx \hat{W}_q + 0,5 \, s_{W_q}$ agar mayoritas pelanggan dilayani lebih cepat dari janji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan informasi urutan antrean dan alasan keterlambatan pada antrean virtual atau ruang tunggu tertutup guna menekan tingkat reneging.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika rata-rata tunggu layanan adalah 12 menit dengan simpangan baku 4 menit, menampilkan estimasi 14 menit membuat sebagian besar pelanggan merasa puas karena dipanggil sebelum target; sebaliknya menampilkan 10 menit memicu frustrasi saat batas terlewati. Latihan: Berikan satu perbaikan psikologi tunggu untuk antrean telepon layanan pelanggan.</p>
  <h4>Batas Cakupan</h4><p>Teori psikologi kognitif persepsi waktu secara mendalam berada di Bidang 12 Psikologi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbaikan teknis dengan faktor perilaku pelanggan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan panjang antrean pada sistem virtual tanpa memberikan nomor urut sehingga mendorong penelepon menutup sambungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Memilih Strategi Pemodelan dan Batas Validitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan panduan keputusan memilih antara model cepat (Hukum Little), model analitik ($M/M/1$, $M/M/c$, $M/M/c/K$), aproksimasi ($G/G/1$), dan simulasi.</p>
  <details>
  <summary><h3>A. Pohon keputusan pemilihan model antrean dari gejala ke solusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pohon keputusan pemilihan model antrean dari gejala ke solusi sebagai komponen kunci Bab 15 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur langkah-langkah logis mulai dari data awal hingga penentuan jenis model antrean yang tepat. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Langkah 1: cek konservasi dengan Hukum Little. Langkah 2: cek apakah sistem seri/jaringan atau satu stasiun. Langkah 3: cek kestabilan $\rho \lt 1$ dan kapasitas $K$. Langkah 4: cek koefisien variasi $c_a, c_s$ dan disiplin $D$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai keputusan: Satu stasiun + stasioner + $K=\infty$ + $c_a \approx c_s \approx 1$ -> $M/M/c$ (Buku 30/31); $K \lt \infty$ -> Buku 32; aturan kompleks -> Buku 33.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berhenti di model paling sederhana yang mampu menjawab pertanyaan keputusan dengan ketepatan memadai; jangan menambah kompleksitas tanpa kebutuhan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pertanyaan 'apakah 3 kasir cukup untuk rata-rata $\lambda = 25$/jam dan $\mu = 10$/jam ($\rho = 0,833$)?' cukup dijawab dengan $M/M/3$ pada Buku 31 tanpa perlu simulasi komputer rumit. Latihan: Telusuri pohon keputusan untuk kasus jaringan IGD 4 stasiun dengan kedatangan puncak berubah per jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup implementasi perangkat lunak pohon keputusan.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh klasifikasi Bab 1-12 menjadi satu prosedur seleksi.</p>
  <h4>Kesalahan umum</h4><p>Memilih simulasi penuh pada kasus tunggal sederhana sehingga menghabiskan waktu berminggu-minggu tanpa hasil cepat.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria toleransi aproksimasi dan uji sensitivitas asumsi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kriteria toleransi aproksimasi dan uji sensitivitas asumsi sebagai komponen kunci Bab 15 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara menguji apakah kesimpulan keputusan berubah ketika asumsi distribusi atau parameter meleset $\pm 15\%$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Skenario dasar, pesimistis ($+15\%\,\lambda$, $-10\%\,\mu$), dan optimistis. Ketahanan (robustness) pilihan kapasitas $c$. Bahaya di dekat $\rho \to 1$ ketika perubahan kecil meledakkan $W_q$. Pencatatan margin keamanan dalam rekomendasi akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pertumbuhan sensitivitas pada $\rho$: turunan relatif $\frac{\rho}{1 - \rho}$ membesar tajam; saat $\rho = 0,90$, kenaikan $\lambda$ sebesar $5\%$ menaikkan rasio $\rho/(1-\rho)$ dari $9,0$ menjadi $17,2$ (+91%!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan selalu uji sensitivitas $\lambda + 10\%$ sebelum mengunci jumlah server $c$; bila antrean meledak melampaui batas toleransi, tambahkan satu server cadangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,90$ ($\lambda = 18$/jam, $c\mu = 20$/jam), kenaikan permintaan hanya 5% ke $\lambda = 18,9$/jam membuat $\rho = 0,945$, sehingga faktor $\rho/(1-\rho)$ melonjak dari $9,0$ ke $17,18$ (hampir dua kali lipat). Latihan: Bandingkan lonjakan faktor $\rho/(1-\rho)$ untuk kenaikan $\lambda$ sebesar 5% dari $\rho = 0,60$ menjadi $\rho = 0,63$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan metode simulasi Monte Carlo penuh untuk distribusi ketidakpastian parameter (dibahas di Buku 34).</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan analisis batas utilisasi Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menyusun anggaran gedung berdasarkan satu titik angka rata-rata $\lambda$ tanpa uji lonjakan 10%.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan biaya pengumpulan data vs. risiko salah keputusan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan biaya pengumpulan data vs. risiko salah keputusan sebagai komponen kunci Bab 15 [S2] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai seberapa jauh upaya survei lapangan perlu dilakukan dengan membandingkan biaya salah desain kapasitas. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Keputusan reversibel (jadwal staf harian) vs. irreversibel (bangunan gerbang tol). Prinsip Value of Information dalam pemodelan antrean. Pendekatan bertahap: estimasi kasar dulu, survei rinci hanya bila pilihan berada di batas tipis. Alokasi sumber daya tim analis.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan investasi besar (irreversibel) memerlukan interval kepercayaan sempit ($SE/\bar{x} \le 5\%$), sedangkan keputusan operasional harian dapat memakai estimasi awal ($10\% - 15\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan dulu apakah kesalahan satu server berlebih/kurang berbiaya puluhan juta atau ratusan juta rupiah sebelum menyusun anggaran survei.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menentukan jadwal 2 vs. 3 kasir di kafe yang bisa diubah besok hanya memerlukan survei 2 hari. Sebaliknya, menentukan 4 vs. 6 jalur beton gerbang tol permanen wajib didukung survei beberapa minggu, uji distribusi, dan simulasi puncak. Latihan: Tentukan tingkat ketelitian survei yang tepat untuk penempatan 1 mesin ATM sementara di festival 3 hari.</p>
  <h4>Batas Cakupan</h4><p>Teori keputusan Bayesian penuh (EVPI) berada di Rumpun 06 (Analisis Keputusan dan Permainan).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan metodologi data Bab 13 dengan realitas proyek operasional.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan berminggu-minggu menyurvei detail distribusi untuk keputusan ringan yang dapat diuji coba langsung di lapangan.</p>
  </details>
  <details>
  <summary><h3>D. Validasi konseptual dan peninjauan bersama pemangku kepentingan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada validasi konseptual dan peninjauan bersama pemangku kepentingan sebagai komponen kunci Bab 15 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan model yang dirumuskan (enam elemen dan notasi Kendall) disepakati oleh manajer operasional dan operator lapangan. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Sesi walkthrough diagram alir dan definisi metrik. Pemeriksaan pengecualian tersembunyi (misalnya antrean VIP lisan). Kesepakatan atas metrik utama ($W_q$ vs. SLA). Dokumentasi batas validitas model.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist persetujuan 4 butir: (1) definisi pelanggan dan server, (2) aturan prioritas tertulis, (3) jendela jam puncak, (4) nilai batas kapasitas $K$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ajukan satu pertanyaan uji kepada operator: 'Apakah ada situasi ketika aturan FIFO tidak dijalankan?'; jawaban mereka sering mengungkap prioritas tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam walkthrough klinik, perawat mengingatkan bahwa pasien lansia dengan keluhan sesak langsung diprioritaskan di atas urutan tiket - fakta yang tidak terlihat pada log tiket elektronik. Latihan: Susun 3 pertanyaan walkthrough untuk pemilik bengkel motor sebelum memodelkan antrean servis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik wawancara kualitatif mendalam (cakupan Ilmu Sosial).</p>
  <h4>Keterkaitan</h4><p>Menjaga relevansi model sebelum masuk ke studi kasus penuh di Bab 17-18.</p>
  <h4>Kesalahan umum</h4><p>Mengunci asumsi model di balik meja tanpa pernah mengonfirmasinya dengan petugas garis depan.</p>
  </details>
  <details>
  <summary><h3>E. Peralihan model ke fase implementasi dan pemantauan berkala</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peralihan model ke fase implementasi dan pemantauan berkala sebagai komponen kunci Bab 15 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan indikator pemicu untuk mengevaluasi ulang model Kendall setelah kondisi lapangan berubah (pertumbuhan permintaan atau layanan baru). [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Indikator drift: utilisasi naik $> 10\%$ atau $p_{\text{abandon}}$ melewati ambang. Peninjauan ulang berkala (kuartalan/musiman). Pengarsipan model dasar sebagai tolok ukur. Keterbukaan untuk menaikkan kelas model saat kompleksitas bertambah.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pergeseran beban: $\Delta \lambda\% = \frac{\lambda_{\text{kini}} - \lambda_{\text{awal}}}{\lambda_{\text{awal}}} \times 100\%$; lakukan kalibrasi ulang jika $|\Delta \lambda\%| \ge 15\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang satu jadwal evaluasi kuartalan untuk membandingkan prediksi $W_q$ model dengan catatan aktual lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loket pembayaran pajak didesain saat $\lambda_{\text{awal}} = 40$/jam. Enam bulan kemudian kanal daring mengurangi kunjungan tatap muka ke $30$/jam ($\Delta \lambda = -25\%$), memicu evaluasi ulang pengurangan satu loket. Latihan: Hitung $\Delta \lambda\%$ jika permintaan naik dari 18 menjadi 22 pelanggan/jam dan tentukan apakah kalibrasi ulang diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup arsitektur dashboard pemantauan real-time.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 sebelum memasuki katalog anti-pola pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan desain kapasitas hasil studi 3 tahun lalu tetap berlaku meski volume layanan sudah berlipat ganda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Anti-Pola Umum dan Diagnostik Kesalahan Pemodelan Antrean</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun enam kesalahan paling sering terjadi pada pemodelan elemen sistem antrean dan notasi Kendall beserta cara mendeteksinya lebih awal.</p>
  <details>
  <summary><h3>A. Kesalahan satuan waktu antara $\lambda$, $\mu$, dan $W$</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kesalahan satuan waktu antara $\lambda$, $\mu$, dan $w$ sebagai komponen kunci Bab 16 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi dan mencegah pencampuran satuan menit, jam, dan hari saat menghitung utilisasi $\rho$ maupun Hukum Little. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Contoh klasik: $\lambda$ per jam dibagi $\mu$ per menit. Analisis dimensi $\rho = [\lambda]/[\mu]$ wajib tak berdimensi. Pengecekan kewarasan nilai $\rho \in (0, 1)$. Standarisasi satu satuan dasar di kepala setiap lembar kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Satuan wajib seragam: jika $E[S]$ dalam menit, maka $\mu_{\text{jam}} = 60 / E[S]_{\text{menit}}$; dan $L = \lambda_{\text{jam}} \times (W_{\text{menit}} / 60)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis satuan secara eksplisit di setiap sel input dan periksa apakah hasil $\rho$ berada di kisaran masuk akal ($0,2$ hingga $0,99$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kedatangan $\lambda = 12$/jam dan layanan $E[S] = 4$ menit. Kesalahan membagi $12 / 4 = 3,0$ menimbulkan kepanikan sistem tak stabil. Konversi yang benar: $\mu = 60/4 = 15$/jam sehingga $\rho = 12/15 = 0,80$ (stabil!). Latihan: Hitung $\rho$ yang benar untuk $\lambda = 0,5$ pelanggan/menit, $c = 2$, dan $E[S] = 3$ menit.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk seluruh perhitungan kuantitatif di Rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Menghindari jebakan dasar yang telah diingatkan di Bab 2, 3, dan 7.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan angka waktu layanan mentah (menit) ke posisi $\mu$ (laju) tanpa membaliknya menjadi $1/E[S]$.</p>
  </details>
  <details>
  <summary><h3>B. Merata-ratakan jam sibuk dan jam sepi (flaw of averages)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada merata-ratakan jam sibuk dan jam sepi (flaw of averages) sebagai komponen kunci Bab 16 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa memakai laju kedatangan rata-rata harian menyembunyikan kemacetan serius selama jam puncak. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Profil beban dua-puncak (pagi dan sore). Perbandingan kapasitas terhadap rata-rata vs. puncak. Akumulasi backlog selama blok jenuh ($\rho > 1$). Koreksi dengan pemotongan blok waktu quasi-stasioner.</p>
  <h4>Definisi &amp; notasi</h4><p>Akumulasi antrean selama blok jenuh berdurasi $T$ jam dengan $\lambda > c\mu$: pertumbuhan backlog kira-kira $\Delta L \approx (\lambda - c\mu) T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah utilisasi blok puncak melebihi $0,90$ meskipun utilisasi rata-rata harian tampak nyaman di angka $0,55$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Restoran buka 10 jam dengan rata-rata harian 20 pelanggan/jam dan kapasitas 2 kasir 24 pelanggan/jam ($\bar{\rho} = 0,83$). Namun selama 2 jam makan siang, $\lambda = 36$/jam ($\rho = 1,50 > 1$), sehingga antrean menumpuk sebanyak $(36 - 24) \times 2 = 24$ pelanggan! Latihan: Hitung waktu yang dibutuhkan untuk menguras backlog 24 pelanggan tersebut jika setelah makan siang $\lambda$ turun ke 12 pelanggan/jam.</p>
  <h4>Batas Cakupan</h4><p>Analisis fluida non-stasioner rinci berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Mempertegas peringatan homogenitas waktu dari Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan 'utilisasi rata-rata hanya 60%, tidak perlu tambahan kasir' saat pelanggan sebenarnya antre 40 menit setiap jam makan siang.</p>
  </details>
  <details>
  <summary><h3>C. Salah mengisi $K$ dan $N$ pada notasi Kendall</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada salah mengisi $k$ dan $n$ pada notasi kendall sebagai komponen kunci Bab 16 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kekeliruan antara kursi tunggu ($K_q$) dan kapasitas total ($K$), serta antara populasi terbatas ($N$) dan tak terbatas ($\infty$). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Kesalahan $K = K_q$ alih-alih $K = c + K_q$. Kesalahan menulis $M/M/c$ padahal ada penolakan (blocking). Kesalahan menulis $N = \infty$ pada armada kecil ($N \lt 20$). Verifikasi aturan $K \ge c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji cepat sintaks Kendall: wajib $K \ge c$ dan (jika $N$ berhingga) $N \ge K$ pada model populasi terbatas tertutup standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sertakan anotasi kurung di sebelah notasi Kendall: '(dilayani $c$ + tunggu $K_q$ = total $K$)'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bengkel 2 mekanik memiliki 4 slot parkir tunggu; penulisan salah $M/M/2/4$ seharusnya $M/M/2/6$ (2 sedang diperbaiki + 4 menunggu). Latihan: Koreksi notasi $M/M/3/2/\infty/\text{FIFO}$ bila maksud pemiliknya adalah 3 loket dan 2 kursi tunggu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan kapasitas terpisah per kelas prioritas.</p>
  <h4>Keterkaitan</h4><p>Mengaudit ulang aturan Bab 9D dan Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan antara kapasitas tunggu murni dan kapasitas total sistem saat memasukkan angka ke perangkat lunak.</p>
  </details>
  <details>
  <summary><h3>D. Mengabaikan variabilitas ($c_a, c_s$) dan menyamakan semua sistem dengan $M/M/c$</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengabaikan variabilitas ($c_a, c_s$) dan menyamakan semua sistem dengan $m/m/c$ sebagai komponen kunci Bab 16 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan besarnya bias kesalahan bila mengabaikan nilai $c_a$ atau $c_s$ yang jauh dari 1. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Perbandingan galat untuk layanan deterministik ($c_s = 0$). Perbandingan galat untuk layanan hiper-eksponensial ($c_s > 1,5$). Konsekuensi over-design (pemborosan biaya) vs. under-design (kegagalan SLA). Penggunaan cek cepat $c_s^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bias relatif faktor variabilitas jika memakai $M/M/1$ padahal sebenarnya $G/G/1$: $\text{rasio} = \frac{2}{c_a^2 + c_s^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selalu $c_a^2$ dan $c_s^2$ pada tabel ringkasan data; jika rata-rata $(c_a^2 + c_s^2)/2$ berada di luar $[0,7, 1,3]$, tandai peringatan bias $M/M/c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika data layanan menunjukkan $c_a = 0,4$ dan $c_s = 0,4$ (sangat teratur), maka $(c_a^2 + c_s^2)/2 = 0,16$. Memakai $M/M/1$ akan membesar-besarkan estimasi waktu tunggu sebesar $1 / 0,16 = 6,25$ kali lipat! Latihan: Hitung rasio bias bila $c_a = 1,0$ dan $c_s = 1,8$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup derivasi batas atas/bawah $G/G/c$ ketat.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali analisis variabilitas dari Bab 3C dan Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rumus $M/M/1$ tetap 'cukup bagus' karena kedatangan dan layanan sama-sama punya rata-rata konstan.</p>
  </details>
  <details>
  <summary><h3>E. Menyamakan sistem seri/terpisah dengan satu antrean multi-channel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menyamakan sistem seri/terpisah dengan satu antrean multi-channel sebagai komponen kunci Bab 16 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan topologi yang menganggap $c$ loket berbaris terpisah atau $m$ tahap berurutan sama dengan $M/M/c$ pooled. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Kasus $c$ jalur terpisah tanpa jockeying = $c$ buah $M/M/1$. Kasus $m$ tahap berurutan = sistem tandem dengan bottleneck $\min_i (c_i\mu_i)$. Dampak memaksakan $M/M/c$: menaksir waktu tunggu jauh lebih rendah dari kenyataan. Visualisasi diagram alir wajib sebelum menulis rumus.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $c$ antrean $M/M/1$ terpisah dengan laju terbagi rata $\lambda/c$, kapasitas total tetap sama tetapi peluang terjadinya 'satu server kosong saat server lain antre' bernilai positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan diagram fisik sebenarnya dengan skema pooling: jika ada penghalang beton antar-jalur tanpa ruang pindah (misal gerbang tol berpagar), sistem bukan $M/M/c$ murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga kasir berbaris sendiri-sendiri masing-masing melayani $\lambda_i = 8$/jam ($\mu = 10$/jam). Model yang tepat adalah tiga buah $M/M/1$, bukan satu $M/M/3$ ($\lambda = 24$/jam), karena pelanggan tidak bisa serta-merta berpindah saat salah satu jalur tertahan pembeli borongan. Latihan: Identifikasi apakah meja teller bank dengan satu tali antre ular dan 4 teller termasuk $M/M/4$ atau empat $M/M/1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung selisih kuantitatif eksak $W_q$ antara $M/M/c$ dan $c \times M/M/1$ (dibahas di Buku 31).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali arsitektur topologi Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata waktu tunggu 4 gerbang tol tertutup memakai kalkulator $M/M/4$.</p>
  </details>
  <details>
  <summary><h3>F. Checklist audit 8 butir sebelum melanjutkan ke Buku 30-32</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada checklist audit 8 butir sebelum melanjutkan ke buku 30-32 sebagai komponen kunci Bab 16 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan daftar periksa akhir satu halaman untuk menguji keabsahan spesifikasi elemen antrean dan notasi Kendall. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Satuan waktu tunggal. Status stasioner &amp; jendela jam puncak. Estimasi $\lambda_{\text{ef}}$ bebas bias balking. Keenam posisi $(A, B, c, K, N, D)$ lengkap dan konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Status lolos prasyarat: seluruh 8 butir terverifikasi 'Ya' dan selisih Hukum Little $\varepsilon_L \le 15\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan checklist ini setiap kali menerima dataset antrean baru sebelum memindahkan angka ke rumus $M/M/1$ atau $M/M/c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika 7 butir bernilai 'Ya' namun butir 'bebas bias balking' masih 'Tidak', laporkan estimasi sebagai batas bawah permintaan dan catat kebutuhan survei pintu masuk tambahan. Latihan: Terapkan checklist 8 butir ini pada satu loket layanan kampus yang pernah Anda kunjungi.</p>
  <h4>Batas Cakupan</h4><p>Checklist ini memeriksa validitas pemodelan struktural, bukan pengujian hipotesis lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kualitas data sebelum memasuki dua studi kasus penuh pada Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melompat ke optimasi biaya staf padahal satu butir checklist (seperti satuan waktu atau topologi) belum terverifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus 1: Pemodelan Antrean Apotek Rawat Jalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh langkah pemodelan elemen antrean dan notasi Kendall secara utuh pada kasus nyata apotek rawat jalan rumah sakit.</p>
  <details>
  <summary><h3>A. Profil operasional, keluhan utama, dan definisi batas sistem</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada profil operasional, keluhan utama, dan definisi batas sistem sebagai komponen kunci Bab 17 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjabarkan kondisi lapangan apotek (penerimaan resep, racik, penyerahan) serta menetapkan batas sistem yang dianalisis. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Objek pelanggan: pasien pembawa resep. Dua tahap seri: input/validasi lalu peracikan/penyerahan. Keluhan: waktu tunggu puncak siang mencapai 35 menit. Tujuan studi: memetakan elemen sistem dan memilih notasi Kendall yang sah.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas sistem mencakup sejak resep diletakkan di loket penerimaan ($t_a$) hingga obat diserahkan kepada pasien ($t_e$); kapasitas total kursi tunggu $K_q = 20$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan satu batas sistem eksplisit agar tidak mencampur waktu antre di poli dokter dengan waktu antre di apotek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apotek melayani 150 resep dalam shift 5 jam (rata-rata 30 resep/jam) namun 45% di antaranya menumpuk pada blok puncak pukul 10.00-12.00 ($\lambda_{\text{puncak}} = 33,75$ resep/jam). Latihan: Tentukan berapa banyak kursi tunggu yang perlu dihitung ke nilai $K$ jika terdapat $c = 2$ meja penyerahan aktif.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus berfokus pada klasifikasi sistem dan audit data, bukan simulasi racikan detail per jenis obat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metodologi Bab 1 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan durasi antre poli dengan durasi tunggu apotek dalam satu catatan $W_q$.</p>
  </details>
  <details>
  <summary><h3>B. Pengumpulan data tiga stempel waktu dan audit Hukum Little</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengumpulan data tiga stempel waktu dan audit hukum little sebagai komponen kunci Bab 17 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan hasil pencatatan lapangan jam sibuk beserta audit konsistensi Hukum Little terhadap rata-rata pasien di ruang tunggu. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Data blok puncak 2 jam: $\hat{\lambda} = 34$ resep/jam. Rata-rata pasien teramati di area apotek: $L_{\text{ukur}} = 14$ orang. Rata-rata total waktu dari serah resep hingga ambil obat: $W_{\text{ukur}} = 24$ menit ($0,40$ jam). Pemeriksaan galat relatif Hukum Little.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek Hukum Little: $\lambda W = 34 \times 0,40 = 13,6$ orang vs. $L_{\text{ukur}} = 14$ orang, galat $\varepsilon_L = |14 - 13,6|/14 = 2,86\%$ (sangat konsisten).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu lakukan pencatatan independen antara jumlah orang di ruangan ($L_{\text{ukur}}$) dan stempel waktu ($W_{\text{ukur}}$) agar audit tidak melingkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nilai galat $\varepsilon_L = 2,86\%$ jauh di bawah ambang 15%, mengonfirmasi bahwa tidak ada pasien yang lolos dari pencatatan atau salah satuan jam vs. menit. Latihan: Jika waktu rata-rata $W_{\text{ukur}}$ ternyata 30 menit, hitung $\lambda W$ dan $\varepsilon_L$ baru.</p>
  <h4>Batas Cakupan</h4><p>Analisis sampel kecil menggunakan interval t-Student berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan protokol audit Bab 7D dan Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap data sudah bersih tanpa pernah menghitung selisih $|L - \lambda W|$.</p>
  </details>
  <details>
  <summary><h3>C. Segmentasi resep jadi vs. resep racikan dan uji variabilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada segmentasi resep jadi vs. resep racikan dan uji variabilitas sebagai komponen kunci Bab 17 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membongkar sifat bimodal waktu layanan dengan memisahkan resep obat jadi cepat dari resep racikan lambat. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Resep jadi (70%): rata-rata $E[S_1] = 2,0$ menit, $s_1 = 0,8$ menit ($c_{s1} = 0,40$). Resep racikan (30%): rata-rata $E[S_2] = 8,0$ menit, $s_2 = 4,0$ menit ($c_{s2} = 0,50$). Rata-rata gabungan $E[S] = 0,7(2) + 0,3(8) = 3,8$ menit. Keputusan memisahkan jalur agar resep jadi tidak tertahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata tertimbang: $E[S_{\text{gab}}] = p_1 E[S_1] + p_2 E[S_2]$; pada $p_1 = 0,70$ dan $p_2 = 0,30$ diperoleh $E[S_{\text{gab}}] = 1,4 + 2,4 = 3,8$ menit ($\mu_{\text{gab}} = 15,79$/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa histogram layanan; bila muncul dua puncak berbeda lebih dari 3 kali lipat, evaluasi opsi dua jalur terpisah sebelum menyusun model gabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan laju gabungan 34 resep/jam dan 2 staf ($\mu = 15,79$/jam/staf), utilisasi mencapai $\rho = 34 / 31,58 = 1,077 > 1$ (tak stabil!). Akibatnya tidak mengherankan antrean terus membengkak selama blok puncak. Latihan: Hitung kapasitas minimal staf ($c$) agar utilisasi gabungan $\rho \lt 0,85$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuat model antrean paralel prioritas ganda secara eksak.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan deteksi bimodal Bab 13C dan jalur ekspres Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata 3,8 menit tanpa menyadari 30% resep racikan membutuhkan waktu 4 kali lebih lama.</p>
  </details>
  <details>
  <summary><h3>D. Spesifikasi notasi Kendall akhir dan identifikasi bottleneck</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada spesifikasi notasi kendall akhir dan identifikasi bottleneck sebagai komponen kunci Bab 17 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan notasi Kendall lengkap untuk kedua jalur usulan serta memeriksa tahap bottleneck di apotek. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Jalur resep jadi: $M/E_6/1/\infty/\infty/\text{FIFO}$ ($\lambda_1 = 23,8$/jam, $\mu_1 = 30$/jam, $\rho_1 = 0,79$). Jalur resep racikan: $M/E_4/2/\infty/\infty/\text{FIFO}$ ($\lambda_2 = 10,2$/jam, $\mu_2 = 7,5$/jam/staf, $\rho_2 = 0,68$). Catatan batasan: kapasitas ruang tunggu bersama $K_q = 20$. Pencatatan asumsi prioritas pasien gawat darurat (bila ada).</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi kestabilan tiap jalur: $\rho_1 = 23,8/30 = 0,793 \lt 1$ (1 staf obat jadi) dan $\rho_2 = 10,2/15 = 0,680 \lt 1$ (2 staf racikan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan setiap nilai $\lambda_i, \mu_i, c_i, c_{si}^2$ dalam satu tabel sebelum menyerahkan spesifikasi ke tim analisis M/M/c (Buku 31) atau simulasi (Buku 33).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan menambah 1 tenaga (total 3 staf) dan memisahkan obat jadi dari racikan, utilisasi kedua jalur turun di bawah 0,80 sehingga seluruh antrean stabil di jam puncak. Latihan: Cek apakah $c_s = 0,40$ lebih dekat ke $E_6$ ($1/\sqrt{6} \approx 0,408$) atau $E_4$ ($0,50$).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan eksak $W_q$ untuk $M/E_k/c$ dilakukan menggunakan kalkulator atau simulasi di Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penuh standar Bab 9 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan kembali ketiga staf dalam satu antrean FIFO sehingga pasien resep 2 menit tetap terhambat oleh resep racikan 8 menit.</p>
  </details>
  <details>
  <summary><h3>E. Rekomendasi desain struktural dan rencana evaluasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rekomendasi desain struktural dan rencana evaluasi sebagai komponen kunci Bab 17 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan paket perbaikan terurut mulai dari biaya terendah beserta indikator evaluasi 30 hari. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Langkah 1: pisahkan loket obat jadi dan racikan. Langkah 2: pasang layar nomor antrean terpisah untuk mengurangi persepsi ketidakadilan. Langkah 3: aktifkan pre-validasi resep elektronik dari poli. Target keberhasilan: $SL(15\text{ menit}) \ge 0,85$ pada jam puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator pantau: $\varepsilon_L \le 10\%$, utilisasi tiap jalur $\rho_i \in [0,60, 0,85]$, dan tingkat pengabaian resep $\le 3\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur ulang tiga stempel waktu selama 2 hari puncak setelah perubahan berjalan untuk memvalidasi penurunan $W_q$ nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika resep elektronik memangkas 0,5 menit proses input pada obat jadi ($E[S_1]$ turun ke 1,5 menit, $\mu_1 = 40$/jam), maka utilisasi jalur obat jadi langsung membaik dari $0,793$ ke $23,8/40 = 0,595$. Latihan: Tentukan ambang pemicu penambahan staf cadangan ($n_{\text{on}}, n_{\text{off}}$) yang wajar untuk jalur obat jadi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung ROI finansial penuh pembangunan fisik apotek.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perbaikan Bab 14 dengan studi kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengubah tata letak apotek tanpa menjadwalkan pengukuran ulang pasca-implementasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus 2: Gerbang Tol Elektronik dan Sintesis ke Buku 30-32</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memodelkan sistem multi-jalur gerbang tol elektronik serta merangkum jembatan konseptual menuju perhitungan analitik di Blueprint Buku 30, 31, dan 32.</p>
  <details>
  <summary><h3>A. Pemetaan elemen sistem gerbang tol dengan campuran kendaraan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemetaan elemen sistem gerbang tol dengan campuran kendaraan sebagai komponen kunci Bab 18 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan laju kedatangan, transaksi pembayaran elektronik, jumlah gerbang aktif, dan kapasitas jalur penghubung. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Populasi sumber: tak terbatas ($N = \infty$). Kedatangan: mendekati Poisson di luar konvoi ($c_a \approx 0,95$). Layanan: hampir deterministik pada kartu elektronik ($E[S] = 4,5$ detik, $c_s \approx 0,25$). Topologi: $c$ gerbang paralel terpisah dengan jockeying terbatas di dekat mulut tol.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju layanan per gerbang: $\mu = 3600 / 4,5 = 800$ kendaraan/jam; jika ada gangguan kartu gagal 5% yang butuh 30 detik, rata-rata efektif $E[S_{\text{ef}}] = 0,95(4,5) + 0,05(30) = 5,775$ detik ($\mu_{\text{ef}} = 623,4$/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu ukur fraksi kegagalan transaksi kartu elektronik karena gangguan kecil 5% saja mampu memangkas kapasitas gerbang lebih dari 20%!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Empat gerbang nominal ($4 \times 800 = 3.200$ kend/jam) tampak aman untuk arus puncak $\lambda = 2.400$ kend/jam ($\rho = 0,75$). Namun dengan gangguan kartu 5%, kapasitas efektif jatuh ke $4 \times 623,4 = 2.493,6$ kend/jam sehingga utilisasi melonjak ke $\rho = 0,962$! Latihan: Hitung kapasitas efektif bila gangguan kartu ditekan dari 5% menjadi 2%.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan gelombang kejut lalu lintas mikroskopik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pemodelan downtime/gangguan dari Bab 3D pada infrastruktur jalan.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kapasitas gerbang tol memakai kecepatan ideal brosur mesin kartu tanpa memperhitungkan saldo habis.</p>
  </details>
  <details>
  <summary><h3>B. Translasi notasi Kendall dan perbandingan jalur terpisah vs. pooled</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada translasi notasi kendall dan perbandingan jalur terpisah vs. pooled sebagai komponen kunci Bab 18 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan notasi Kendall untuk gerbang tol dan menjelaskan mengapa model $M/G/c$ murni terlalu optimistis bila jalur dipisahkan beton. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Notasi per jalur terpisah: $c$ buah sistem $M/G/1/K/\infty/\text{FIFO}$. Kapasitas ruang tunggu fisik $K_q$ dari panjang antrean maksimum sebelum keluar tol. Pendekatan $M/G/c$ sebagai batas bawah optimistis waktu tunggu. Peran gerbang bantuan otomatis saat puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika panjang lajur pendekatan 150 meter dan rata-rata jarak antar-kendaraan 7,5 meter, maka $K_q = 150/7,5 = 20$ kendaraan per lajur ($K = 21$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan selalu dua batas estimasi pada sistem jalur terpisah: batas optimistis ($M/G/c$ pooled) dan batas pesimistis ($c$ buah $M/G/1$ tanpa jockeying).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arus $\lambda = 2.200$ kend/jam pada 4 gerbang terbagi rata menjadi $550$ kend/jam per jalur. Dengan kapasitas efektif $623,4$/jam, tiap jalur memiliki $\rho = 0,882$ ($\lt 1$). Namun bila satu jalur tersumbat truk bermasalah selama 3 menit, 27 kendaraan langsung menumpuk melampaui $K_q = 20$ dan meluber ke jalur sebelah. Latihan: Tentukan berapa tambahan gerbang yang diperlukan agar $\rho \le 0,75$ saat gangguan 5%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan perhitungan peluang blocking pada jaringan tol.</p>
  <h4>Keterkaitan</h4><p>Memadukan peringatan topologi Bab 16E dengan kasus infrastruktur nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh 4 gerbang tol memiliki satu antrean bersama sempurna ketika sebenarnya dipisahkan pulau beton panjang.</p>
  </details>
  <details>
  <summary><h3>C. Uji sensitivitas gangguan pembayaran dan lonjakan libur panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada uji sensitivitas gangguan pembayaran dan lonjakan libur panjang sebagai komponen kunci Bab 18 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi ketahanan gerbang tol terhadap dua guncangan utama: lonjakan arus 20% dan kegagalan kartu naik ke 8%. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Skenario dasar: $\lambda = 2.200$/jam, gagal 5%, $\rho = 0,882$. Skenario A (arus +20%): $\lambda = 2.640$/jam pada 4 gerbang -> $\rho = 1,059 > 1$ (macet!). Skenario B (gagal naik 8%): $E[S] = 0,92(4,5) + 0,08(30) = 6,54$ detik -> $\mu = 550,5$/jam -> $\rho = 0,999$ (ambang kolaps). Kebutuhan pembukaan gerbang ke-5 dan ke-6.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan 5 gerbang pada skenario A ($\lambda = 2.640$, $\mu = 623,4$): $\rho = 2.640 / 3.117 = 0,847$; dengan 6 gerbang: $\rho = 0,706$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sajikan skenario ganda (arus puncak dan gangguan teknis) dalam satu tabel matriks keputusan bagi pengelola tol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika tingkat gagal kartu melonjak dari 5% ke 8% saja tanpa tambahan mobil, kapasitas 4 gerbang langsung menyentuh batas jenuh ($\rho = 0,999$). Menyediakan petugas penarik kartu manual di mulut gerbang secara efektif memangkas gangguan lebih murah daripada membangun jalur beton ke-5. Latihan: Hitung jumlah gerbang minimum agar $\rho \lt 0,85$ pada skenario gabungan ($\lambda = 2.640$/jam dan gagal 8%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung biaya konstruksi sipil (cakupan Bidang 10 Teknik Sipil).</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip sensitivitas $\rho \to 1$ dari Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji lonjakan volume kendaraan tanpa menguji peningkatan waktu transaksi akibat gangguan teknis.</p>
  </details>
  <details>
  <summary><h3>D. Sintesis jembatan: dari Buku 29 ke Buku 30 (M/M/1) dan Buku 31 (M/M/c)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sintesis jembatan: dari buku 29 ke buku 30 (m/m/1) dan buku 31 (m/m/c) sebagai komponen kunci Bab 18 [S1] [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan kesiapan konsep dari Blueprint Buku 29 sebagai prasyarat langsung memasuki penurunan rumus stasioner di Buku 30 dan 31. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Daftar modal dari Buku 29: $(\lambda, \mu, \rho)$, Hukum Little, $P_n$, $(L, L_q, W, W_q)$, dan Kendall. Apa yang baru di Buku 30: penurunan $P_n = (1-\rho)\rho^n$ dan ukuran kinerja $M/M/1$. Apa yang baru di Buku 31: formula Erlang-C untuk $M/M/c$ dan optimasi biaya server vs. tunggu. Pemisahan jelas agar tidak ada duplikasi materi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rangkuman notasi lintas buku: $\rho = \lambda/\mu$ (Buku 30), $\rho = \lambda/(c\mu)$ (Buku 31), dan $\lambda_{\text{ef}} = \lambda(1-P_K)$ (Buku 32).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kamus simbol di Bab 7-9 sebagai acuan baku saat membaca atau menulis modul perhitungan pada Buku 30, 31, dan 32.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembaca yang telah menguasai translasi gerbang tol atau apotek di Buku 29 dapat langsung memasukkan pasangan $(\lambda, \mu, c)$ yang terverifikasi bebas bias ke persamaan $M/M/1$ (Buku 30) atau tabel Erlang-C (Buku 31). Latihan: Cocokkan tiga kasus lapangan (1 kasir ekspres, 4 teller pooled, parkir 30 slot) ke masing-masing Buku 30, 31, atau 32.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyalin penurunan rumus keseimbangan detail dari buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup keterkaitan internal antar-buku Rumpun 05.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan ke perhitungan rumus Buku 30/31 dengan data lapangan yang belum lolos audit satuan dan Hukum Little.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis jembatan: ke Buku 32 (Kapasitas Terbatas) dan Buku 33-34 (Simulasi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sintesis jembatan: ke buku 32 (kapasitas terbatas) dan buku 33-34 (simulasi) sebagai komponen kunci Bab 18 [S1] [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kapan pembaca harus melompat dari model antrean tak terbatas ke antrean berkapasitas terbatas (Buku 32) atau simulasi (Buku 33-34). [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Buku 32: penolakan pelanggan ($P_K$) dan desain buffer $K$. Buku 33: simulasi peristiwa diskret untuk sistem kompleks non-stasioner. Buku 34: simulasi Monte Carlo dan pembangkitan acak. Ringkasan posisi Buku 29 sebagai gerbang fondasi Rumpun 05.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta eskalasi: Elemen &amp; Kendall (Buku 29) -> $M/M/1$ (30) -> $M/M/c$ (31) -> $M/M/c/K$ (32) -> Simulasi DES (33) -> Monte Carlo (34).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertahankan satu buku log spesifikasi sistem dari Buku 29 saat berpindah ke simulasi di Buku 33 agar seluruh asumsi dan parameter tetap dapat ditelusuri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada studi gerbang tol dengan $K_q = 20$ dan gangguan kartu 5%, hasil awal $M/G/1$ di Buku 29 langsung menjadi dasar pengujian blocking di Buku 32 dan pengembangan simulasi multi-lajur dinamis di Buku 33. Latihan: Tentukan satu elemen tambahan yang perlu diukur di lapangan bila model ingin dinaikkan dari $M/M/4$ (Buku 31) ke simulasi DES (Buku 33).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model inventori EOQ (Buku 35) maupun penggantian mesin (Buku 36).</p>
  <h4>Keterkaitan</h4><p>Menutup Blueprint Buku 29 secara utuh dan terarah.</p>
  <h4>Kesalahan umum</h4><p>Membangun simulasi komputer langsung dari awal tanpa membawa spesifikasi 6-posisi Kendall yang sudah diaudit.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa penutup kesiapan produksi Blueprint Buku 29</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar periksa penutup kesiapan produksi blueprint buku 29 sebagai komponen kunci Bab 18 [S1] [S2] [S3] [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh bab, subbab, sumber primer, dan batas cakupan telah memenuhi standar mutu sebelum naik ke tahap penulisan naskah. [S1] [S2] [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Verifikasi struktur 18 bab dan 94 subbab. Verifikasi 8 label Brief wajib di setiap subbab. Verifikasi keterlacakan referensi <code>[S1]</code>-<code>[S4]</code>. Verifikasi bebas overlap dengan Buku 30-36.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar kelulusan: $0$ ERROR dan $0$ WARN pada pemeriksa mesin <code>audit_blueprint.py --gerbang</code>, serta lulus tiga lensa Auditor AI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa ini sebagai gerbang akhir sebelum menandai naskah blueprint siap diproduksi menjadi buku penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemeriksaan silang memastikan rumus penurunan $P_n$ pada $M/M/1$ dan Erlang-C pada $M/M/c$ tidak pernah dibocorkan ke Buku 29 (seluruhnya diserahkan ke Buku 30 dan 31). Latihan: Verifikasi bahwa minimal 1 contoh numerik terhitung tersedia di setiap subbab utama.</p>
  <h4>Batas Cakupan</h4><p>Penulisan draf naskah lengkap berada di luar ruang lingkup blueprint.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Blueprint Buku 29.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selesainya kerangka bab sebagai izin produksi tanpa memeriksa konsistensi contoh dan rujukan sumber.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber di bawah ini terverifikasi dan dirujuk dengan penanda <code>[S1]</code> hingga <code>[S4]</code> pada subbab terkait.</p>
<ul>
  <li><strong>[S1]</strong> Shortle, J. F., Thompson, J. M., Gross, D., &amp; Harris, C. M. (2018). <em>Fundamentals of Queueing Theory</em> (ed. ke-5). John Wiley &amp; Sons. ISBN <code>978-1-118-94352-6</code>. URL: https://www.wiley.com/en-us/shop/general-introductory-statistics/fundamentals-of-queueing-theory-5th-edition-p-9781118943526</li>
  <li><strong>[S2]</strong> Hillier, F. S., &amp; Lieberman, G. J. (2021). <em>Introduction to Operations Research</em> (ed. ke-11). McGraw-Hill Education. ISBN <code>978-1-259-87299-0</code>. URL: https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf</li>
  <li><strong>[S3]</strong> Law, A. M. (2015). <em>Simulation Modeling and Analysis</em> (ed. ke-5). McGraw-Hill Education. ISBN <code>978-0-07-340132-4</code>. URL: https://www.mheducation.com/highered/product/simulation-modeling-and-analysis-law.html</li>
  <li><strong>[S4]</strong> Silver, E. A., Pyke, D. F., &amp; Thomas, D. J. (2017). <em>Inventory and Production Management in Supply Chains</em> (ed. ke-4). CRC Press / Taylor &amp; Francis. ISBN <code>978-1-4665-5861-8</code>.</li>
</ul>
</details>
