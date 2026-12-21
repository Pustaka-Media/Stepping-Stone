<h1>Sebaran Diskrit sebagai Alat Inferensi</h1>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> Gagasan sebaran diskrit sebagai alat inferensi, Binomial, Geometrik, Poisson, Hipergeometrik, Negatif Binomial, penaksiran harapan dan varians, rasio dispersi, kriteria pemilihan sebaran, uji kesesuaian khi-kuadrat cepat, tabel referensi, kesalahan umum, latihan terpadu, peluang kejadian langka, keputusan mutu lot, hingga kajian kasus cacah klaim harian. Teorema batas pusat dan aproksimasi kontinu menjadi milik Buku 06.</p>

<details>
<summary><h2>Bab 1: Gagasan sebaran diskrit sebagai alat</h2></summary>

<p><em>Konteks bab:</em> Bab pembuka ini menjelaskan kapan data cacah (jumlah cacat, klaim, kegagalan, atau waktu tunggu percobaan) harus dimodelkan dengan sebaran diskrit eksak alih-alih aproksimasi kontinu.</p>

<p><strong>Catatan:</strong> Seluruh nilai peubah acak pada buku ini berupa bilangan bulat non-negatif.</p>

  <details>
  <summary><h3>A. Model data cacah dan kejadian langka</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.A membedakan struktur data cacah berbatas n dari data cacah tanpa batas atas tetap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan data cacah ke dalam model Binomial, Geometrik, Poisson, Hipergeometrik, atau Negatif Binomial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data cacah berbatas n percobaan independen dimodelkan dengan Binomial.</li>
    <li>Data cacah kejadian langka dalam interval waktu atau ruang tetap dimodelkan dengan Poisson.</li>
    <li>Data cacah tanpa pengembalian dari populasi kecil N dimodelkan dengan Hipergeometrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peubah acak diskrit X memiliki ruang sampel terbilang dengan fungsi massa peluang p(x) = P(X = x) dan jumlah ∑p(x) = 1. (Devore, 2016, §3.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah ada batas percobaan n tetap. 2) Cek independensi (dengan/tanpa pengembalian). 3) Pilih keluarga sebaran diskrit yang sesuai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cacah sambungan las cacat pada 15 batang baja independen (p = 0,08) memakai Binomial(15, 0,08); cacah sambungan cacat per 100 meter pipa memakai Poisson(λ).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model data kontinu atau regresi count (GLM Poisson).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan contoh data cacah nyata pada Subbab 1.B.</p>
  </details>

  <details>
  <summary><h3>B. Contoh data cacah nyata</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.B memaparkan tiga dataset mini cacah dari bidang manufaktur, layanan, dan asuransi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali pola rata-rata, varians, dan kemencengan dari data cacah lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1: cacah unit cacat per sampel 20 baut (rentang 0–20).</li>
    <li>Kasus 2: cacah percobaan hingga menemukan kartu lulus pertama.</li>
    <li>Kasus 3: cacah klaim masuk per hari di kantor cabang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio dispersi sampel D = s²/x̄ membantu mendeteksi apakah data lebih dekat ke Binomial (D kurang dari 1), Poisson (D ≈ 1), atau Negatif Binomial (D lebih dari 1). (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung x̄ dan s² dari data cacah. 2) Hitung D = s²/x̄. 3) Gunakan D sebagai petunjuk awal sebelum uji formal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 10 hari pengamatan klaim menghasilkan x̄ = 3,2 dan s² = 3,36, maka D = 3,36/3,2 = 1,05 (sangat selaras dengan Poisson).</p>

  <h4>Batas Cakupan</h4>
  <p>Rasio D pada sampel kecil berfluktuasi sehingga hanya bersifat diagnostik awal.</p>

  <h4>Keterkaitan</h4>
  <p>Diperiksa kewajarannya di Subbab 1.C.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.C memastikan seluruh nilai peluang berada pada [0, 1] dan tidak ada nilai negatif atau pecahan pada domain X.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi syarat dasar fungsi massa peluang (PMF) dan dukungan (support) peubah diskrit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dukungan Binomial adalah {0, 1, …, n}; dukungan Poisson adalah {0, 1, 2, …}.</li>
    <li>Dukungan Geometrik (versi jumlah percobaan) dimulai dari x = 1, bukan 0.</li>
    <li>Total peluang seluruh dukungan harus tepat 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aksioma PMF: p(x) ≥ 0 untuk setiap x ∈ dukungan(X) dan ∑ p(x) = 1. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa batas bawah dan atas dukungan. 2) Pastikan semua suku PMF non-negatif. 3) Cek jumlah peluang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Geometrik(p = 0,25), peluang x = 1 adalah 0,25; x = 2 adalah 0,1875; x = 3 adalah 0,1406; jumlah hingga tak hingga adalah 0,25/(1−0,75) = 1,0000.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu nyatakan konvensi Geometrik (mulai dari 1 percobaan atau 0 kegagalan).</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan kesimpulan awal pada Subbab 1.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.D merumuskan keuntungan memakai sebaran eksak ketika n kecil atau kejadian langka.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan sebaran diskrit eksak memberikan kesimpulan lebih tajam daripada hampiran Normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebaran diskrit eksak menjaga batas nol secara alami tanpa peluang negatif.</li>
    <li>Mencerminkan kemencengan kanan sejati dari data cacah langka.</li>
    <li>Tidak memerlukan aturan jempol np ≥ 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inferensi eksak memakai langsung CDF F(k) = P(X ≤ k) dari distribusi diskrit asal. (Hogg, McKean, &amp; Craig, 2019, §3.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah parameter berada di luar zona Normal. 2) Pilih distribusi diskrit eksak. 3) Hitung peluang secara langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada inspeksi n = 12 unit dengan p = 0,10 (np = 1,2), Binomial eksak memberi P(X = 0) = 0,9¹² = 0,2824 secara tepat tanpa risiko bias Normal.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk n sangat besar dan p moderat, hampiran Normal (Buku 06) tetap lebih efisien.</p>

  <h4>Keterkaitan</h4>
  <p>Diperkuat latihan memilih sebaran di Subbab 1.E.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.E menyediakan tiga skenario singkat untuk mengasah ketepatan memilih keluarga sebaran diskrit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih dengan benar satu sebaran diskrit untuk setiap konteks soal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario A: memilih 5 dari 18 berkas (4 bermasalah) tanpa pengembalian.</li>
    <li>Skenario B: banyaknya telepon darurat per jam di posko.</li>
    <li>Skenario C: banyaknya lemparan dadu hingga muncul angka 6 sebanyak 3 kali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan: A → Hipergeometrik(18, 4, 5); B → Poisson(λ); C → Negatif Binomial(r = 3, p = 1/6). (Devore, 2016, §3.4–§3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi apakah n tetap atau r sukses tetap. 2) Cek pengembalian. 3) Tetapkan nama dan parameter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Skenario A, fraksi sampling f = 5/18 = 0,278 jauh di atas 0,05 sehingga Hipergeometrik wajib menggantikan Binomial.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan konseptual tanpa perlu menghitung seluruh CDF.</p>

  <h4>Keterkaitan</h4>
  <p>Ditutup dengan pemeriksaan parameter pada Subbab 1.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa parameternya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.F merangkum batas nilai sah setiap parameter sebaran diskrit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi rentang matematis yang sah bagi parameter n, p, λ, N, K, dan r.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang p selalu berada di (0, 1); laju λ selalu positif.</li>
    <li>Ukuran populasi N ≥ K ≥ 0 dan N ≥ n ≥ 0 pada Hipergeometrik.</li>
    <li>Target keberhasilan r adalah bilangan bulat positif pada Negatif Binomial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Domain parameter: p ∈ (0,1), λ positif, n dan r bilangan bulat positif, 0 ≤ K ≤ N. (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi setiap parameter terhadap domain sahnya. 2) Periksa satuan waktu untuk λ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai λ = −1,2 atau p = 1,05 tidak sah; untuk Hipergeometrik, K = 4 dan N = 18 memberi p populasi 4/18 ≈ 0,2222.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus batas p = 0 atau p = 1 menghasilkan peubah degenerat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan rinci Binomial pada Bab 2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Sebaran binomial untuk cacah keberhasilan</h2></summary>

<p><em>Konteks bab:</em> Bab ini membedah sebaran Binomial(n, p) sebagai alat pemodelan cacah keberhasilan/cacat dalam n percobaan Bernoulli independen.</p>

<p><strong>Catatan:</strong> Pastikan keempat syarat Bernoulli (B-I-N-S) selalu diperiksa sebelum memakai rumus Binomial.</p>

  <details>
  <summary><h3>A. Cacah keberhasilan dalam n percobaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.A merumuskan syarat BINS (Binary, Independent, Number fixed, Same p) dan PMF Binomial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan PMF, harapan, dan varians sebaran Binomial(n, p) secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap percobaan hanya memiliki dua hasil: sukses (cacat) atau gagal (baik).</li>
    <li>Peluang p tetap di seluruh n percobaan yang saling bebas.</li>
    <li>Harapan E(X) = np dan varians Var(X) = np(1 − p).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X = k) = C(n, k)·pᵏ·(1 − p)ⁿ⁻ᵏ untuk k = 0, 1, …, n. (Devore, 2016, §3.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi syarat BINS. 2) Substitusi n, p, k ke PMF. 3) Hitung μ = np dan σ = √(np(1−p)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X ~ Bin(n = 10, p = 0,20): μ = 2,0, Var = 1,6, σ ≈ 1,2649; peluang tepat 2 cacat P(X = 2) = C(10,2)(0,2)²(0,8)⁸ = 45(0,04)(0,16777) ≈ 0,3020.</p>

  <h4>Batas Cakupan</h4>
  <p>Gagal bila peluang p berubah antar percobaan atau sampel diambil tanpa pengembalian dari N kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan pada contoh lot di Subbab 2.B.</p>
  </details>

  <details>
  <summary><h3>B. Contoh hitung cacat per lot</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.B menghitung peluang penerimaan lot bila maksimal 1 unit cacat ditemukan dalam sampel 12 unit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang kumulatif P(X ≤ 1) dan komplemen P(X ≥ 2) untuk inspeksi mutu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>P(X ≤ 1) = P(X = 0) + P(X = 1).</li>
    <li>Gunakan p = 0,10 dan n = 12.</li>
    <li>Peluang penolakan lot adalah 1 − P(X ≤ 1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva karakteristik operasi (OC) pada titik p = 0,10 adalah P_a(0,10) = P(X ≤ c). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung P(X = 0) = (0,9)¹². 2) Hitung P(X = 1) = 12(0,1)(0,9)¹¹. 3) Jumlahkan lalu cari 1 − P(X ≤ 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X = 0) = 0,2824 dan P(X = 1) = 0,3766 sehingga P(diterima) = 0,6590 (65,90%) dan P(ditolak) = 0,3410 (34,10%).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan lot induk jauh lebih besar dari 12 (mis. N ≥ 240).</p>

  <h4>Keterkaitan</h4>
  <p>Diperiksa kembali di Subbab 2.C.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.C mengecek bahwa harapan μ = np = 1,2 selaras dengan modus dan sebaran peluang sekitar 0, 1, 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kewajaran peluang Binomial menggunakan modus dan batas ketidaksamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Modus Binomial terletak di ⌊(n + 1)p⌋.</li>
    <li>Untuk n = 12, p = 0,10: (13)(0,10) = 1,3 sehingga modus di k = 1.</li>
    <li>P(X = 1) = 0,3766 memang lebih besar daripada P(X = 0) = 0,2824 maupun P(X = 2) = 0,2301.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modus Binomial: m = ⌊(n+1)p⌋; bila (n+1)p bulat, terdapat dua modus berturut-turut m − 1 dan m. (Hogg, McKean, &amp; Craig, 2019, §3.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung (n+1)p. 2) Cek nilai PMF di sekitar m. 3) Pastikan memuncak di m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X=0)=0,2824 kurang dari P(X=1)=0,3766 lebih dari P(X=2)=0,2301 — memuncak tepat di modus k = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk 0 &lt; p &lt; 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan interpretasi mutu di Subbab 2.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.D menerjemahkan peluang penerimaan 65,9% menjadi penilaian risiko pembeli dan pemasok.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan arti praktis peluang kumulatif dalam rencana inspeksi sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rencana (n = 12, c = 1) masih menerima dua pertiga lot yang mengandung 10% cacat.</li>
    <li>Jika 10% cacat dianggap buruk, ukuran sampel n perlu diperbesar atau batas c diturunkan ke 0.</li>
    <li>Menurunkan c ke 0 memangkas peluang penerimaan dari 65,9% menjadi 28,2%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Risiko konsumen β pada tingkat cacat buruk p₁ adalah peluang menerima lot tersebut: β = P(X ≤ c | p = p₁). (Devore, 2016, §3.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan β untuk c = 1 (0,6590) dan c = 0 (0,2824). 2) Laporkan trade-off biaya inspeksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada c = 0, lot buruk (10% cacat) hanya lolos 28,24% waktu, tetapi lot baik (1% cacat) juga tertolak 1 − 0,99¹² = 11,36% waktu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merancang rencana sampling ganda atau sekuensial.</p>

  <h4>Keterkaitan</h4>
  <p>Parameter diringkas di Subbab 2.E.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa parameternya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.E memastikan konsistensi n, p, dan rasio n/N sebelum beralih ke Geometrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa varians Binomial selalu lebih kecil dari harapannya (underdispersed terhadap Poisson).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Var(X) = np(1 − p) selalu kurang dari E(X) = np untuk setiap p &gt; 0.</li>
    <li>Rasio D = Var/E tepat bernilai 1 − p.</li>
    <li>Pada contoh lot, D = 0,90.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ciri khas Binomial: D = Var(X)/E(X) = 1 − p selalu berada di (0, 1). (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Var(X) dan E(X). 2) Pastikan Var/E = 1 − p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bin(12, 0,10): E(X) = 1,20, Var(X) = 1,08; rasio 1,08/1,20 = 0,90 = 1 − 0,10.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk seluruh Binomial standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke sebaran waktu tunggu Geometrik pada Bab 3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Sebaran geometrik untuk waktu tunggu</h2></summary>

<p><em>Konteks bab:</em> Bab ini membahas sebaran Geometrik(p) untuk jumlah percobaan Bernoulli independen hingga diperoleh keberhasilan pertama.</p>

<p><strong>Catatan:</strong> Buku ini konsisten memakai konvensi X = jumlah percobaan hingga sukses pertama (dukungan 1, 2, 3, …).</p>

  <details>
  <summary><h3>A. Menunggu keberhasilan pertama</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.A menetapkan rumus PMF, harapan, varians, dan sifat tak bermemori Geometrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan rumus peluang dan sifat memoryless sebaran Geometrik(p).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk berhasil pada percobaan ke-k, diperlukan (k − 1) kegagalan berturut-turut lalu 1 sukses.</li>
    <li>E(X) = 1/p dan Var(X) = (1 − p)/p².</li>
    <li>Sifat tak bermemori: P(X &gt; s + t | X &gt; s) = P(X &gt; t).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X = k) = (1 − p)ᵏ⁻¹ · p untuk k = 1, 2, 3, …, dengan P(X lebih dari k) = (1 − p)ᵏ. (Devore, 2016, §3.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan percobaan independen dan p tetap. 2) Hitung P(X = k) atau P(X &gt; k). 3) Hitung rata-rata tunggu 1/p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika peluang menemukan produk lolos inspeksi adalah p = 0,25, rata-rata tunggu adalah 1/0,25 = 4 unit, dengan SD = √(0,75/0,0625) = √12 ≈ 3,4641.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk menunggu 1 sukses pertama; untuk r ≥ 2 gunakan Negatif Binomial (Bab 6).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada contoh antrean inspeksi di Subbab 3.B.</p>
  </details>

  <details>
  <summary><h3>B. Contoh hitung antrean inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.B menghitung peluang harus memeriksa lebih dari 5 unit untuk menemukan 1 unit cacat pertama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang ekor kanan dan peluang interval pendek pada sebaran Geometrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang sebuah unit cacat adalah p = 0,15.</li>
    <li>P(X &gt; 5) = (1 − 0,15)⁵ = 0,85⁵.</li>
    <li>P(X ≤ 3) = 1 − 0,85³.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi survival Geometrik: P(X lebih dari k) = (1 − p)ᵏ tanpa perlu menjumlahkan deret. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi 0,85⁵. 2) Evaluasi 1 − 0,85³. 3) Cek rata-rata tunggu 1/0,15.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X &gt; 5) = 0,85⁵ = 0,4437 (44,37%); P(X ≤ 3) = 1 − 0,6141 = 0,3859 (38,59%); rata-rata tunggu = 6,67 unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan proses tidak memburuk selama inspeksi berlangsung.</p>

  <h4>Keterkaitan</h4>
  <p>Diperiksa kembali lewat sifat tak bermemori pada Subbab 3.C.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.C memverifikasi hasil dengan sifat tak bermemori dan jumlah interval.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan P(X ≤ k) + P(X &gt; k) = 1 dan memeriksa arti sifat tak bermemori.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>P(X ≤ 5) = 1 − 0,4437 = 0,5563.</li>
    <li>Jika 3 unit pertama sudah baik (X &gt; 3), peluang harus menunggu lebih dari 2 unit tambahan tetap P(X &gt; 2) = 0,85² = 0,7225.</li>
    <li>Hasil ini identik dengan P(X &gt; 5)/P(X &gt; 3) = 0,4437/0,6141 = 0,7225.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji memoryless: P(X lebih dari 5)/P(X lebih dari 3) = (1 − p)² = P(X lebih dari 2). (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rasio 0,4437/0,6141. 2) Bandingkan dengan 0,85².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rasio 0,443705 / 0,614125 = 0,7225 tepat sama dengan 0,85².</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat memoryless hanya berlaku tepat bagi Geometrik (diskrit) dan Eksponensial (kontinu).</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan kegunaan waktu tunggu di Subbab 3.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.D menyoroti besarnya variasi waktu tunggu dibanding rata-ratanya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa waktu tunggu nyata sering melampaui rata-rata 1/p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien variasi Geometrik adalah √(1 − p), mendekati 1 saat p kecil.</li>
    <li>Karena distribusi sangat menceng kanan, median lebih kecil daripada rata-rata.</li>
    <li>Untuk p = 0,15, rata-rata 6,67 tetapi peluang menunggu &gt; 5 masih 44,4%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Median Geometrik ≈ ⌈ln(0,5)/ln(1−p)⌉. (Hogg, McKean, &amp; Craig, 2019, §3.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ln(0,5)/ln(0,85) = −0,6931/−0,1625 = 4,26. 2) Bulatkan ke atas menjadi median 5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Median tunggu adalah 5 unit, lebih kecil dari rata-rata 6,67 unit — bukti nyata kemencengan kanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan p tetap sepanjang pengamatan.</p>

  <h4>Keterkaitan</h4>
  <p>Dicatat pada Subbab 3.E.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.E menstandarkan pencatatan konvensi X = 1, 2, … agar tidak tertukar dengan Y = X − 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan parameter p, konvensi dukungan, E(X), Var(X), dan median.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis tegas: 'X ≥ 1 (termasuk percobaan sukses)'.</li>
    <li>Jika referensi memakai Y = kegagalan sebelum sukses, catat E(Y) = (1−p)/p = E(X) − 1.</li>
    <li>Var(Y) sama dengan Var(X).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi ganda: X = Y + 1, sehingga E(X) = E(Y) + 1 dan Var(X) = Var(Y). (Devore, 2016, §3.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat konvensi di kepala tabel. 2) Tampilkan E, SD, dan median.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Geometrik(p = 0,15), X ≥ 1: E(X) = 6,67, SD = 6,15, Median = 5, P(X &gt; 5) = 0,4437.</p>

  <h4>Batas Cakupan</h4>
  <p>Format catatan statis.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke sebaran kejadian langka Poisson pada Bab 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Sebaran Poisson untuk kejadian langka</h2></summary>

<p><em>Konteks bab:</em> Bab ini menguraikan sebaran Poisson(λ) untuk cacah kejadian acak dalam satuan waktu, luas, atau volume tetap.</p>

<p><strong>Catatan:</strong> Selalu jaga konsistensi satuan interval agar parameter λ tidak salah dikalikan atau dibagi.</p>

  <details>
  <summary><h3>A. Laju kejadian per satuan waktu</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.A merumuskan tiga asumsi proses Poisson dan PMF e⁻λλᵏ/k!.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang Poisson dan menyesuaikan laju λ saat panjang interval berubah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kejadian berlangsung independen, laju rata-rata tetap, dan peluang dua kejadian bersamaan diabaikan.</li>
    <li>Jika laju adalah r per jam, maka dalam t jam parameternya λ = rt.</li>
    <li>Keunikan Poisson: E(X) = Var(X) = λ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X = k) = e⁻λλᵏ / k! untuk k = 0, 1, 2, … dengan λ positif. (Devore, 2016, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung λ = r·t sesuai satuan target. 2) Substitusi ke e⁻λλᵏ/k!. 3) Hitung SD = √λ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rata-rata klaim masuk 1,5 per jam, untuk jendela 2 jam diperoleh λ = 3,0; peluang tepat 0 klaim adalah e⁻³ = 0,0498.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila kejadian datang berkelompok (overdispersi).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada contoh klaim harian di Subbab 4.B.</p>
  </details>

  <details>
  <summary><h3>B. Contoh hitung klaim harian</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.B menghitung peluang kumulatif P(X ≤ 2) dan P(X ≥ 5) untuk klaim harian berparameter λ = 3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang ekor kiri dan ekor kanan dari tabel suku Poisson.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku k = 0: e⁻³ = 0,0498.</li>
    <li>Suku k = 1: 3e⁻³ = 0,1494; k = 2: 4,5e⁻³ = 0,2240.</li>
    <li>Suku k = 3: 4,5e⁻³ = 0,2240; k = 4: 3,375e⁻³ = 0,1680.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekurensi Poisson: P(X = k) = (λ/k) · P(X = k − 1) mempermudah hitung manual. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.8)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung P(0) = e⁻³. 2) Kalikan berurutan dengan λ/k. 3) Jumlahkan untuk P(X ≤ 2) dan komplemen untuk P(X ≥ 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X ≤ 2) = 0,0498 + 0,1494 + 0,2240 = 0,4232 (42,32%). P(X ≤ 4) = 0,8153 sehingga P(X ≥ 5) = 1 − 0,8153 = 0,1847 (18,47%).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan hari kerja normal tanpa lonjakan bencana.</p>

  <h4>Keterkaitan</h4>
  <p>Diperiksa kembali di Subbab 4.C.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.C memverifikasi modus dan kemencengan distribusi Poisson(3).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan puncak peluang terletak pada nilai bulat di sekitar λ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika λ bilangan bulat, Poisson memiliki dua modus sama besar di λ − 1 dan λ.</li>
    <li>Untuk λ = 3, P(X = 2) = P(X = 3) = 0,2240.</li>
    <li>Kemencengan γ₁ = 1/√3 ≈ 0,5774 (menceng kanan jelas).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji kesetaraan modus bulat: P(λ − 1) / P(λ) = λ / λ = 1. (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan P(2) dan P(3). 2) Pastikan keduanya sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Benar bahwa P(2) = 4,5e⁻³ = 0,2240 dan P(3) = 4,5e⁻³ = 0,2240.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk setiap λ bulat positif.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan pemakaian praktis di Subbab 4.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.D menerjemahkan peluang P(X ≥ 5) = 18,47% ke perencanaan kapasitas petugas klaim.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan arti praktis lonjakan klaim terhadap penjadwalan petugas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan kapasitas hanya 4 klaim/hari, antrean berlebih terjadi hampir 1 dari 5 hari kerja.</li>
    <li>Menaikkan kapasitas ke 6 klaim/hari menurunkan risiko luapan menjadi sekitar 3,35%.</li>
    <li>Perhitungan eksak ini menghindari galat hampiran Normal yang buruk pada λ = 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X ≥ 7) = 1 − P(X ≤ 6) untuk λ = 3 ≈ 1 − 0,9665 = 0,0335. (Devore, 2016, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tambah suku k=5 (0,1008) dan k=6 (0,0504). 2) Kurangkan dari 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X ≤ 6) = 0,8153 + 0,1008 + 0,0504 = 0,9665, sehingga P(X ≥ 7) = 0,0335 (3,35%).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mempertimbangkan klaim yang tertunda dari hari sebelumnya.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan latihan (4.E) dan pemeriksaan parameter (4.F).</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.E melatih pemakaian Poisson sebagai hampiran Binomial saat n besar dan p sangat kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang cacah langka dari Bin(500, 0,004) menggunakan Poisson(λ = 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek syarat: n = 500 ≥ 100, p = 0,004 ≤ 0,05, λ = np = 2 ≤ 10.</li>
    <li>Hitung P(X ≤ 1) dengan Poisson(2).</li>
    <li>Bandingkan dengan P(X = 0) eksak 0,996⁵⁰⁰.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema limit Poisson: Bin(n, p) → Poisson(λ = np) saat n → ∞ dan p → 0 dengan np tetap. (Hogg, McKean, &amp; Craig, 2019, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) λ = 500 × 0,004 = 2. 2) P(X ≤ 1) = e⁻²(1 + 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X ≤ 1) ≈ 3e⁻² = 0,4060 (eksak Binomial 0,4060); P(X = 0) ≈ e⁻² = 0,1353 (eksak 0,1348).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya akurat bila p kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Diakhiri pemeriksaan parameter di Subbab 4.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa parameternya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.F memastikan ciri khas E(X) = Var(X) = λ terjaga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa satuan waktu dan nilai λ telah selaras.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio dispersi teoritis Poisson tepat 1,00.</li>
    <li>Jika data lapangan menunjukkan s² jauh lebih besar dari x̄, curigai campuran laju atau pengelompokan.</li>
    <li>Catat satuan λ (per hari, per jam, per m²) secara jelas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Poisson: E(X) = Var(X) = λ, D = 1. (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek satuan interval. 2) Cek nilai λ positif. 3) Cek rasio D = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk klaim per hari λ = 3, SD = √3 ≈ 1,7321 (bukan 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk Poisson homogen standar.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pembahasan populasi kecil tanpa pengembalian pada Bab 5.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Sebaran hipergeometrik untuk populasi kecil</h2></summary>

<p><em>Konteks bab:</em> Bab ini menangani pengambilan contoh tanpa pengembalian dari populasi berhingga kecil N di mana peluang p berubah di tiap tarikan.</p>

<p><strong>Catatan:</strong> Gunakan Hipergeometrik setiap kali fraksi sampling f = n/N lebih besar dari 0,05.</p>

  <details>
  <summary><h3>A. Pengambilan tanpa pengembalian dari populasi kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.A menjelaskan mengapa tarikan tanpa pengembalian melanggar syarat independensi Binomial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan PMF, harapan, dan varians Hipergeometrik(N, K, n) lengkap dengan faktor koreksi populasi berhingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Populasi berukuran N memuat K item tipe sukses dan N − K item gagal.</li>
    <li>Sampel n ditarik sekaligus tanpa pengembalian.</li>
    <li>Harapan E(X) = n(K/N) sama dengan Binomial, namun variansnya menyusut sebesar (N − n)/(N − 1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X = k) = [C(K, k)·C(N − K, n − k)] / C(N, n) untuk max(0, n − (N − K)) ≤ k ≤ min(n, K). (Devore, 2016, §3.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung kombinasi pembilang dan penyebut. 2) Hitung μ = nK/N. 3) Hitung σ² = n(K/N)(1−K/N)·(N−n)/(N−1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 20, K = 5, n = 4: E(X) = 4(0,25) = 1,0, FPC² = 16/19 ≈ 0,8421, sehingga Var(X) = 4(0,25)(0,75)(16/19) ≈ 0,6316 (lebih kecil dari Binomial 0,75).</p>

  <h4>Batas Cakupan</h4>
  <p>Jika n/N ≤ 0,05, Hipergeometrik dapat disederhanakan menjadi Binomial(n, K/N).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada contoh uji petik gudang di Subbab 5.B.</p>
  </details>

  <details>
  <summary><h3>B. Contoh hitung uji petik gudang</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.B menghitung peluang menemukan minimal 1 barang cacat saat memeriksa 4 barang dari kotak berisi 20 barang (5 cacat).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang eksak P(X ≥ 1) menggunakan komplemen 1 − P(X = 0).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyaknya cara memilih 4 dari 20 barang: C(20, 4) = 4.845.</li>
    <li>Banyaknya cara tidak menemukan cacat: C(5, 0)·C(15, 4) = 1.365.</li>
    <li>P(X = 0) = 1.365 / 4.845 ≈ 0,2817.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X ≥ 1) = 1 − C(N−K, n)/C(N, n). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.7)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung C(15, 4) = 1.365 dan C(20, 4) = 4.845. 2) Hitung P(X = 0). 3) Kurangkan dari 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X ≥ 1) = 1 − 0,2817 = 0,7183 (71,83%); bandingkan dengan Binomial salah 1 − 0,75⁴ = 0,6836 (meleset 0,0347).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh 20 barang memiliki peluang terambil sama.</p>

  <h4>Keterkaitan</h4>
  <p>Diperiksa kembali terhadap batas dukungan di Subbab 5.C.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.C memastikan jumlah peluang seluruh nilai k mungkin (0, 1, 2, 3, 4) sama dengan 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kelengkapan enumerasi pembilang kombinasi Hipergeometrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>k=0: 1×1.365 = 1.365; k=1: 5×455 = 2.275; k=2: 10×105 = 1.050.</li>
    <li>k=3: 10×15 = 150; k=4: 5×1 = 5.</li>
    <li>Total pembilang = 4.845 = C(20, 4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Vandermonde: ∑ C(K, k)·C(N−K, n−k) = C(N, n). (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jumlahkan seluruh suku pembilang. 2) Pastikan tepat sama dengan C(N, n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>1.365 + 2.275 + 1.050 + 150 + 5 = 4.845 — tepat 100% tanpa selisih.</p>

  <h4>Batas Cakupan</h4>
  <p>Enumerasi penuh praktis untuk n dan K kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan perbandingan terhadap Binomial di Subbab 5.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.D merangkum kapan efek koreksi populasi berhingga tidak boleh diabaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak praktis mengabaikan sifat tanpa pengembalian pada uji petik kotak kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada f = 4/20 = 0,20, Hipergeometrik menghasilkan varians 15,8% lebih sempit dari Binomial.</li>
    <li>Peluang mendeteksi cacat sedikit lebih tinggi pada Hipergeometrik (71,8% vs 68,4%).</li>
    <li>Mengabaikan FPC menghasilkan keputusan terlalu konservatif atau meleset di batas penolakan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio varians Hipergeometrik/Binomial = (N − n)/(N − 1). (Devore, 2016, §3.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung f = n/N. 2) Jika f lebih dari 0,05, wajib gunakan Hipergeometrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada lot N = 20, sampel n = 4 (f = 20%) jelas memaksa penggunaan Hipergeometrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk f ≤ 0,05, selisihnya sangat kecil sehingga Binomial dapat dipakai.</p>

  <h4>Keterkaitan</h4>
  <p>Diakhiri pemeriksaan parameter di Subbab 5.E.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa parameternya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.E memverifikasi batas dukungan k dan hubungan K, N, n.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah nilai kombinasi negatif seperti C(5, 6) saat n lebih besar dari K.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah k = max(0, n − (N − K)).</li>
    <li>Batas atas k = min(n, K).</li>
    <li>Pada contoh N = 20, K = 5, n = 4: 0 ≤ k ≤ 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dukungan sah: max(0, n + K − N) ≤ k ≤ min(n, K). (Hogg, McKean, &amp; Craig, 2019, §3.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek n + K − N. 2) Cek min(n, K). 3) Pastikan k berada dalam rentang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika N = 20, K = 18, n = 4, maka paling sedikit harus terambil 4 + 18 − 20 = 2 sukses (k ∈ {2, 3, 4}).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk seluruh Hipergeometrik dua kelas.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke Negatif Binomial pada Bab 6.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Sebaran negatif binomial untuk menunggu beberapa keberhasilan</h2></summary>

<p><em>Konteks bab:</em> Bab ini memperluas sebaran Geometrik untuk kasus menunggu r keberhasilan ke-r dalam deretan percobaan Bernoulli independen.</p>

<p><strong>Catatan:</strong> Gunakan konvensi X = total percobaan hingga sukses ke-r (dukungan r, r+1, r+2, …).</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.A memodelkan jumlah wawancara yang dibutuhkan hingga mendapatkan r = 3 kandidat memenuhi syarat dengan p = 0,40.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang tepat dan harapan total percobaan pada sebaran Negatif Binomial(r, p).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sukses ke-r terjadi tepat di percobaan ke-k, dan (r − 1) sukses sebelumnya tersebar di (k − 1) percobaan awal.</li>
    <li>Harapan E(X) = r/p dan varians Var(X) = r(1 − p)/p².</li>
    <li>Geometrik adalah kasus khusus Negatif Binomial dengan r = 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X = k) = C(k − 1, r − 1)·pʳ·(1 − p)ᵏ⁻ʳ untuk k = r, r+1, …. (Devore, 2016, §3.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusi r = 3, p = 0,40, k = 6. 2) Hitung C(5, 2)(0,4)³(0,6)³. 3) Hitung E(X) dan Var(X).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X = 6) = 10(0,064)(0,216) = 0,1382 (13,82%). Rata-rata wawancara = 3/0,4 = 7,5 dengan Var = 3(0,6)/0,16 = 11,25 (SD = 3,3541).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila peluang p tetap antar percobaan.</p>

  <h4>Keterkaitan</h4>
  <p>Diperiksa kembali di Subbab 6.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.B memverifikasi bahwa P(X = 3) adalah peluang minimal dan rasio varians/rata-rata lebih besar dari 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa sifat overdispersi alami Negatif Binomial terhadap Poisson.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>P(X = 3) = p³ = 0,4³ = 0,0640.</li>
    <li>Rasio dispersi (versi jumlah kegagalan Y = X − r): Var(Y)/E(Y) = 1/p lebih dari 1.</li>
    <li>Untuk contoh r = 3, p = 0,4: E(Y) = 4,5, Var(Y) = 11,25, D = 2,5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Overdispersi Negatif Binomial: Var(Y)/E(Y) = 1/p selalu melebihi 1. (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung E(Y) = E(X) − r. 2) Hitung Var(Y)/E(Y). 3) Bandingkan dengan 1/p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>11,25 / 4,5 = 2,50 tepat sama dengan 1 / 0,40.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan konvensi Y untuk rasio dispersi standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan kapan memilih Negatif Binomial di Subbab 6.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.C menegaskan perbedaan mendasar antara Binomial (n tetap, cacah sukses acak) dan Negatif Binomial (r sukses tetap, n acak).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kebingungan antara Binomial dan Negatif Binomial dalam analisis data cacah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Binomial mengunci jumlah percobaan n.</li>
    <li>Negatif Binomial mengunci target sukses r.</li>
    <li>Nilai P(X = k) Negatif Binomial selalu lebih kecil daripada P(Y_Bin = r) sebesar faktor r/k.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan: P_NB(X = k) = (r/k) · P_Bin(r sukses dari k percobaan). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan apa yang dikunci di soal (n atau r). 2) Pilih model yang tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk k = 6, r = 3, p = 0,4: Bin(6, 0,4) memberi P(3 sukses) = 0,2765; dikali 3/6 = 0,5 menghasilkan tepat 0,1382 (Negatif Binomial).</p>

  <h4>Batas Cakupan</h4>
  <p>Hubungan hanya berlaku bila p bernilai sama.</p>

  <h4>Keterkaitan</h4>
  <p>Dicatat pada Subbab 6.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.D mencatat konvensi dukungan X ≥ r secara eksplisit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan parameter r, p, konvensi X vs Y, E, dan SD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis 'X = total percobaan (≥ r)'.</li>
    <li>Catat padanan 'Y = total kegagalan = X − r'.</li>
    <li>Simpan pembulatan empat desimal pada peluang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Log: NB(r, p), dukungan X ≥ r, E(X) = r/p, SD = √(r(1−p))/p. (Devore, 2016, §3.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi baris ringkasan. 2) Cek E(X) ≥ r.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>NB(r = 3, p = 0,40), X ≥ 3: E(X) = 7,5, SD = 3,3541, P(X = 6) = 0,1382.</p>

  <h4>Batas Cakupan</h4>
  <p>Format catatan statis.</p>

  <h4>Keterkaitan</h4>
  <p>Diakhiri latihan memilih sebaran di Subbab 6.E.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.E melatih pemilihan antara Binomial, Geometrik, dan Negatif Binomial pada kasus serupa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan secara akurat pertanyaan yang menggunakan n tetap, r = 1, dan r &gt; 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang 3 produk lolos dari tepat 6 inspeksi → Binomial.</li>
    <li>Peluang produk lolos pertama terjadi di inspeksi ke-6 → Geometrik.</li>
    <li>Peluang produk lolos ke-3 terjadi di inspeksi ke-6 → Negatif Binomial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan p = 0,4: Bin(6, 3) = 0,2765; Geo(6) = 0,0311; NB(3; 6) = 0,1382. (Hogg, McKean, &amp; Craig, 2019, §3.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan ketiganya. 2) Perhatikan mengapa Geo paling kecil (5 gagal berturut-turut).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketiga soal memakai angka 6 dan p = 0,4 namun menghasilkan peluang berbeda jauh (0,2765 vs 0,0311 vs 0,1382).</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruhnya mengasumsikan independensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke taksiran peluang dan harapan di Bab 7.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Menaksir peluang dan harapan</h2></summary>

<p><em>Konteks bab:</em> Bab ini mempraktikkan penaksiran nilai harapan dan peluang cacah per shift kerja menggunakan parameter sampel dari data historis.</p>

<p><strong>Catatan:</strong> Bedakan selalu parameter populasi sejati (p, λ) dari taksiran sampel (p̂, λ̂).</p>

  <details>
  <summary><h3>A. Peluang cacat satu shift</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.A mengilustrasikan estimasi peluang cacat dalam satu shift kerja 8 jam dari catatan 10 shift sebelumnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir parameter p̂ atau λ̂ dari data historis dan memasukkannya ke rumus peluang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total 10 shift memproduksi 200 unit dan menemukan 12 cacat.</li>
    <li>Taksiran laju cacat per shift: λ̂ = 12/10 = 1,2 cacat/shift.</li>
    <li>Taksiran proporsi cacat per unit: p̂ = 12/200 = 0,06.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran momen/MLE untuk Poisson adalah λ̂ = x̄ dan untuk Binomial adalah p̂ = x/n. (Casella &amp; Berger, 2024, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung x̄ = ∑xᵢ / m. 2) Gunakan λ̂ = x̄ sebagai masukan sementara. 3) Catat sifatnya sebagai taksiran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan λ̂ = 1,2 cacat/shift, taksiran peluang shift berikutnya bebas cacat adalah P̂(X = 0) = e⁻¹·² = 0,3012 (30,12%).</p>

  <h4>Batas Cakupan</h4>
  <p>Taksiran titik belum mencerminkan ketidakpastian estimasi parameter (dibahas di inferensi).</p>

  <h4>Keterkaitan</h4>
  <p>Dihitung lebih rinci di Subbab 7.B.</p>
  </details>

  <details>
  <summary><h3>B. Contoh hitung peluang cacat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.B menghitung distribusi peluang lengkap 0, 1, 2, dan ≥ 3 cacat per shift.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan prediksi Binomial(20, 0,06) dan Poisson(1,2) untuk satu shift berisi 20 unit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Binomial: P(0) = 0,94²⁰ = 0,2901; P(1) = 0,3703; P(2) = 0,2246.</li>
    <li>Poisson: P(0) = e⁻¹·² = 0,3012; P(1) = 0,3614; P(2) = 0,2169.</li>
    <li>Keduanya menghasilkan prediksi sangat dekat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih absolut kedua model kurang dari 0,012 pada setiap nilai k. (Devore, 2016, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung P(k) untuk k = 0, 1, 2. 2) Hitung P(≥ 3) = 1 − P(≤ 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(≥ 3) menurut Binomial = 1 − 0,8850 = 0,1150 (11,50%), sedangkan menurut Poisson = 1 − 0,8795 = 0,1205 (12,05%).</p>

  <h4>Batas Cakupan</h4>
  <p>Perbedaan muncul karena p = 0,06 sedikit di atas batas 0,05.</p>

  <h4>Keterkaitan</h4>
  <p>Diperiksa lintas sebaran pada Subbab 7.C.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa peluang per sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.C menilai mana yang lebih cocok: Binomial atau Poisson.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih model taksiran peluang berdasarkan tetap/tidaknya jumlah produksi per shift.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila setiap shift memproduksi tepat 20 unit, Binomial lebih tepat.</li>
    <li>Bila jumlah produksi per shift berubah-ubah di sekitar 20, Poisson lebih fleksibel.</li>
    <li>Periksa juga nilai harapan keduanya yang sama-sama 1,2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesetaraan harapan: np̂ = 20 × 0,06 = 1,2 = λ̂. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.8)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah n konstan tiap shift. 2) Cek kecocokan rasio D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 10 shift memiliki varians 1,18 mendekati 1,20, Poisson cocok untuk proyeksi cepat lintas shift.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mempertimbangkan perbedaan operator antar shift.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan peluang terpilih di Subbab 7.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan peluang terpilih</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.D menuliskan laporan singkat taksiran peluang dan harapan cacat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyampaikan hasil estimasi titik dengan menyertakan peringatan variasi sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata cacat diharapkan sekitar 1,2 unit per shift.</li>
    <li>Sekitar 30% shift diperkirakan tanpa cacat, sedangkan ~12% shift berpotensi memiliki 3 cacat atau lebih.</li>
    <li>Perbarui λ̂ bila data tambahan 10 shift berikutnya sudah terkumpul.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran titik wajib diberi simbol topi (p̂, λ̂) untuk membedakannya dari parameter tetap. (Casella &amp; Berger, 2024, §7.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sebutkan sumber data (10 shift, 200 unit). 2) Laporkan P(0) dan P(≥ 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kesimpulan: 'Berdasarkan 10 shift terakhir (λ̂ = 1,2), peluang shift bebas cacat ≈ 30% dan peluang ≥ 3 cacat ≈ 12%.'</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan selang kepercayaan 95%.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan latihan (7.E) dan pemeriksaan parameter (7.F).</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.E melatih estimasi harapan biaya cacat bila setiap cacat menimbulkan biaya Rp50.000.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan sifat linearitas nilai harapan E(cX) = c·E(X) pada data cacah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya cacat per unit adalah c = Rp50.000.</li>
    <li>E(Biaya per shift) = 50.000 × 1,2.</li>
    <li>Proyeksi 25 hari kerja (1 shift/hari) = 25 × E(Biaya per shift).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Linearitas nilai harapan: E(aX + b) = aE(X) + b. (Devore, 2016, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung biaya per shift. 2) Kalikan 25 hari.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya cacat yang diharapkan = Rp60.000/shift atau Rp1.500.000 per bulan (25 shift).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan biaya perbaikan tak terduga saat cacat ≥ 3.</p>

  <h4>Keterkaitan</h4>
  <p>Diakhiri pemeriksaan parameter di Subbab 7.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa parameternya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.F memverifikasi kecocokan dimensi biaya dan jumlah cacat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh perkalian unit dan taksiran parameter konsisten.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek: 20 unit × 0,06 = 1,2 cacat/shift.</li>
    <li>Cek: 1,2 × Rp50.000 = Rp60.000/shift.</li>
    <li>Cek: 25 × 1,2 = 30 cacat/bulan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek proporsi total: 30 cacat / 500 unit = 0,06 (6%). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung total unit sebulan (500). 2) Kalikan p̂ = 0,06.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>500 × 0,06 = 30 cacat × Rp50.000 = Rp1.500.000 — cocok penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi aritmetika sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke penaksiran varian dan simpangan pada Bab 8.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Menaksir varian dan simpangan</h2></summary>

<p><em>Konteks bab:</em> Bab ini fokus pada varians dan simpangan baku berbagai sebaran diskrit sebagai ukuran kestabilan proses.</p>

<p><strong>Catatan:</strong> Gunakan rasio dispersi D = s²/x̄ untuk memvalidasi apakah asumsi sebaran cocok dengan sebaran nyata.</p>

  <details>
  <summary><h3>A. Ragam cacat harian</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.A membandingkan varians sampel dari 10 hari cacat terhadap varians teoritis model.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung varians sampel s² dan membandingkannya dengan prediksi model diskrit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Varians sampel memakai pembagi n − 1 agar tak bias.</li>
    <li>Simpangan baku s = √s² berada dalam satuan asli (unit cacat).</li>
    <li>Bandikan s² terhadap x̄ (Poisson) atau x̄(1 − p̂) (Binomial).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s² = ∑(xᵢ − x̄)² / (n − 1). (Devore, 2016, §1.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung x̄. 2) Jumlahkan kuadrat simpangan. 3) Bagi dengan n − 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data 10 hari: {1, 2, 0, 1, 3, 0, 2, 1, 1, 1} memberi x̄ = 1,2 dan ∑(xᵢ − 1,2)² = 7,6 → s² = 7,6/9 = 0,8444 dan s = 0,9189.</p>

  <h4>Batas Cakupan</h4>
  <p>Sampel kecil n = 10 menghasilkan fluktuasi s² yang cukup lebar.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan antar sebaran di Subbab 8.B dan 8.C.</p>
  </details>

  <details>
  <summary><h3>B. Contoh hitung ragam cacat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.B menghitung ragam teoritis dari empat keluarga sebaran diskrit pada rata-rata yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan perbedaan varians di antara Binomial, Poisson, Geometrik, dan Negatif Binomial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Binomial(20, 0,06): Var = 20(0,06)(0,94) = 1,128.</li>
    <li>Poisson(1,2): Var = 1,200.</li>
    <li>Hipergeometrik(N=100, K=6, n=20): Var = 1,128 × (80/99) = 0,9115.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan ragam pada μ = 1,2: Hipergeometrik (0,91) kurang dari Binomial (1,13) kurang dari Poisson (1,20). (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi masing-masing rumus varians. 2) Bandingkan dengan s² = 0,8444.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data {1,2,0,1,3,0,2,1,1,1} dengan s² = 0,8444, ragam terendah paling dekat dengan Hipergeometrik (0,91) atau Binomial (1,13).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada n = 10, perbedaan 0,84 vs 1,20 belum signifikan secara statistik tanpa uji formal.</p>

  <h4>Keterkaitan</h4>
  <p>Diperiksa lebih lanjut di Subbab 8.C.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa ragam per sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.C mengenalkan rasio dispersi D = s²/x̄ sebagai alat saring cepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan arti D &lt; 1, D ≈ 1, dan D &gt; 1 pada data cacah nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>D jauh kurang dari 1 mengarah ke Binomial atau Hipergeometrik (underdispersi).</li>
    <li>D mendekati 1 selaras dengan Poisson.</li>
    <li>D jauh lebih dari 1 mengarah ke Negatif Binomial atau campuran beberapa populasi (overdispersi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk data contoh: D = 0,8444 / 1,2 = 0,7037. (Hogg, McKean, &amp; Craig, 2019, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung D = s²/x̄. 2) Posisikan terhadap nilai 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila hari lain mencatat lonjakan {0, 0, 1, 0, 6, 0, 4, 0, 1, 0} (x̄ = 1,2, s² = 4,40), maka D = 3,67 — ciri kuat overdispersi.</p>

  <h4>Batas Cakupan</h4>
  <p>Rasio D tidak menggantikan uji goodness-of-fit formal (Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan simpangan terpilih di Subbab 8.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan simpangan terpilih</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.D menerjemahkan simpangan baku biaya cacat menjadi cadangan anggaran harian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan SD(cX) = c·SD(X) untuk menentukan batas atas biaya cacat harian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan c = Rp50.000 dan SD(X) = √1,2 ≈ 1,0954, SD(Biaya) = Rp54.772.</li>
    <li>Rentang μ ± 2σ adalah Rp60.000 ± Rp109.545 (terpotong di 0 pada sisi bawah).</li>
    <li>Gunakan kuantil Poisson eksak untuk batas atas biaya yang lebih akurat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan skala varians: Var(cX) = c²·Var(X) dan SD(cX) = |c|·SD(X). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SD(X). 2) Kalikan |c| untuk SD biaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang biaya cacat melebihi Rp150.000 (X ≥ 4) pada Poisson(1,2) ≈ 1 − e⁻¹·²(1+1,2+0,72+0,288) = 0,0338 (3,38%).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan biaya cacat tetap per unit.</p>

  <h4>Keterkaitan</h4>
  <p>Diakhiri pemeriksaan parameter di Subbab 8.E.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa parameternya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.E memastikan varians selalu dikalikan c² (bukan c) saat mengubah satuan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan skala klasik Var(cX) = c·Var(X).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SD bersifat linear terhadap c, sedangkan varians bersifat kuadratik terhadap c.</li>
    <li>Cek: (Rp50.000)² × 1,2 = Rp² 3.000.000.000; akarnya tepat Rp54.772.</li>
    <li>Tidak pernah melaporkan varians dengan satuan rupiah tunggal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi varians adalah [satuan]², dimensi SD adalah [satuan]. (Devore, 2016, §3.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kuadratkan faktor skala c untuk varians. 2) Ambil akar kuadrat untuk SD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Akar dari 3.000.000.000 = 54.772,26 — konsisten dengan 50.000 × 1,09545.</p>

  <h4>Batas Cakupan</h4>
  <p>Cek dimensi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke kriteria pemilihan sebaran pada Bab 9.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Memilih sebaran untuk data nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyusun alur diagnosis praktis untuk memilih satu sebaran diskrit terbaik bagi data cacah lapangan.</p>

<p><strong>Catatan:</strong> Pemilihan model selalu menggabungkan cerita proses pengumpulan data dengan angka diagnostik sampel.</p>

  <details>
  <summary><h3>A. Kriteria memilih sebaran cacah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.A memetakan empat pertanyaan penyaring utama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengajukan pertanyaan terstruktur untuk mengisolasi model diskrit paling tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1) Apakah yang dicatat cacah sukses atau waktu tunggu percobaan?</li>
    <li>2) Apakah ada batas atas n tetap?</li>
    <li>3) Apakah sampel diambil tanpa pengembalian dari N kecil?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan ke-4: apakah rasio dispersi D = s²/x̄ mendekati 1 (Poisson) atau lebih dari 1 (Negatif Binomial)? (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jawab pertanyaan 1–3 dari desain data. 2) Gunakan pertanyaan 4 sebagai konfirmasi numerik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mencatat cacah klaim masuk per hari tanpa batas atas n tetap dan D = 1,05 mengarah tegas ke Poisson.</p>

  <h4>Batas Cakupan</h4>
  <p>Data dengan lonjakan nol berlebihan (zero-inflated) memerlukan model lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada contoh klaim di Subbab 9.B.</p>
  </details>

  <details>
  <summary><h3>B. Contoh memilih sebaran klaim</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.B membandingkan data klaim harian dua cabang: Cabang A (homogen) dan Cabang B (bermusim).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih model berbeda berdasarkan perbedaan dispersi kedua cabang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cabang A (20 hari): x̄ = 4,0, s² = 4,20 → D = 1,05.</li>
    <li>Cabang B (20 hari): x̄ = 4,0, s² = 9,80 → D = 2,45.</li>
    <li>Keduanya memiliki rata-rata sama namun perilaku ekor sangat berbeda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter Negatif Binomial (versi gagal Y): p̂ = x̄/s² dan r̂ = x̄²/(s² − x̄). (Hogg, McKean, &amp; Craig, 2019, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek D cabang A dan B. 2) Untuk cabang B, hitung p̂ = 4,0/9,8 dan r̂ = 16/5,8.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cabang A cocok memakai Poisson(4,0). Cabang B mengalami overdispersi sehingga cocok memakai Negatif Binomial dengan p̂ ≈ 0,408 dan r̂ ≈ 2,76.</p>

  <h4>Batas Cakupan</h4>
  <p>Taksiran momen Negatif Binomial hanya valid bila s² lebih dari x̄.</p>

  <h4>Keterkaitan</h4>
  <p>Diuji kesesuaiannya di Subbab 9.C.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa kesesuaian pilihan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.C mengecek bahwa model Poisson untuk Cabang B akan meremehkan risiko hari sibuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan prediksi ekor kanan antara model cocok dan model keliru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Poisson(4,0) memiliki SD = 2,0 sehingga klaim ≥ 10 dianggap sangat langka (0,8%).</li>
    <li>Cabang B memiliki SD = 3,13 sehingga klaim ≥ 10 jauh lebih sering terjadi.</li>
    <li>Memilih Poisson untuk Cabang B membahayakan kecukupan staf.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Poisson(4), P(X ≥ 10) = 1 − P(X ≤ 9) ≈ 0,0081. (Devore, 2016, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan SD model (2,0 vs 3,13). 2) Catat risiko underestimate di ekor kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SD Cabang B 56,5% lebih lebar daripada prediksi Poisson; ini menjadi bukti kuat menolak Poisson di Cabang B.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengecekan awal sebelum uji khi-kuadrat di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan pilihan akhir di Subbab 9.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan pilihan sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.D merangkum keputusan pemodelan beserta alasannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis alasan teknis pemilihan model yang mudah diaudit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cabang A → Poisson(λ̂ = 4,0) karena tidak berbatas atas dan D = 1,05 ≈ 1.</li>
    <li>Cabang B → Negatif Binomial(r̂ = 2,76, p̂ = 0,408) karena D = 2,45 jauh melebihi 1.</li>
    <li>Pantau terus apakah Cabang B dipengaruhi pola hari Senin atau cuaca.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip parsimoni: gunakan model paling sederhana yang mampu menangkap rata-rata dan varians data. (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sebutkan model terpilih. 2) Sertakan metrik D dan parameter taksiran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Keputusan ini menjaga perencanaan kapasitas tetap realistis tanpa menambah kerumitan di Cabang A.</p>

  <h4>Batas Cakupan</h4>
  <p>Model diusulkan untuk analisis deskriptif dan peramalan jangka pendek.</p>

  <h4>Keterkaitan</h4>
  <p>Dicatat pada Subbab 9.E.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.E merekam diagnosis cabang dalam format kartu ringkas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan parameter taksiran, nilai D, dan model terpilih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cabang A: n=20, x̄=4,0, s²=4,20, D=1,05 → Poisson(4,0).</li>
    <li>Cabang B: n=20, x̄=4,0, s²=9,80, D=2,45 → NB(2,76; 0,408).</li>
    <li>Sertakan pengingat uji kesesuaian formal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format kartu: (Unit, n, x̄, s², D, Model, Parameter). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.8)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lengkapi semua kolom kartu. 2) Siapkan untuk uji Bab 10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cabang B | 20 | 4,0 | 9,80 | 2,45 | Negatif Binomial | r̂=2,76, p̂=0,408.</p>

  <h4>Batas Cakupan</h4>
  <p>Format catatan statis.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembaca ke uji kesesuaian cepat pada Bab 10.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Uji kesesuaian cepat dengan sebaran</h2></summary>

<p><em>Konteks bab:</em> Bab ini memperkenalkan uji khi-kuadrat kecocokan sebaran (goodness-of-fit) versi cepat untuk memeriksa apakah data cacah konsisten dengan model Poisson atau Binomial.</p>

<p><strong>Catatan:</strong> Selalu gabungkan kelas ekor sehingga setiap frekuensi harapan Eᵢ minimal 5.</p>

  <details>
  <summary><h3>A. Langkah uji kesesuaian cacah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.A menyusun prosedur empat langkah uji χ² = ∑(Oᵢ − Eᵢ)²/Eᵢ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan langkah penggabungan kelas, perhitungan harapan, statistik χ², dan derajat bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tentukan distribusi hipotesis (mis. Poisson dengan λ̂ dari data).</li>
    <li>Hitung frekuensi harapan Eᵢ = n · pᵢ dan gabungkan kelas ekor bila Eᵢ kurang dari 5.</li>
    <li>Derajat bebas df = k − 1 − p (dengan k jumlah kelas akhir dan p jumlah parameter ditaksir dari data).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ² = ∑ᵢ₌₁ᵏ (Oᵢ − Eᵢ)² / Eᵢ, dibandingkan dengan χ²_(α, df). (Devore, 2016, §14.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun Oᵢ dan Eᵢ. 2) Gabungkan kelas ekor hingga Eᵢ ≥ 5. 3) Hitung ∑(Oᵢ − Eᵢ)²/Eᵢ dan df.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 50 hari pengamatan klaim dengan Poisson(λ̂ = 2), kelas k = 0, 1, 2, 3, ≥ 4 masing-masing memiliki Eᵢ = 6,77; 13,53; 13,53; 9,02; 7,15 (semua ≥ 5) dan df = 5 − 1 − 1 = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji χ² membutuhkan ukuran sampel memadai agar semua Eᵢ ≥ 5.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada contoh lengkap di Subbab 10.B.</p>
  </details>

  <details>
  <summary><h3>B. Contoh uji kesesuaian cacat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.B menghitung nilai statistik χ² untuk 50 hari data klaim terhadap Poisson(2).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengerjakan secara tuntas satu tabel uji kesesuaian khi-kuadrat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi teramati O = {7, 13, 14, 9, 7} (jumlah 50).</li>
    <li>Frekuensi harapan E = {6,77; 13,53; 13,53; 9,02; 7,15} (jumlah 50,00).</li>
    <li>Hitung kontribusi tiap kelas (Oᵢ − Eᵢ)²/Eᵢ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontribusi tiap kelas: 0,0078; 0,0208; 0,0163; 0,0000; 0,0031. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §14.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kurangkan Oᵢ − Eᵢ. 2) Kuadratkan lalu bagi Eᵢ. 3) Jumlahkan seluruh suku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>χ²_hitung = 0,0078 + 0,0208 + 0,0163 + 0,0000 + 0,0031 = 0,0480 (jauh di bawah nilai kritis χ²_(0,05; 3) = 7,815).</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi pengamatan antar hari saling bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai χ² diverifikasi di Subbab 10.C.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa nilai uji kesesuaian</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.C mengecek jumlah Oᵢ = ∑Eᵢ = 50 dan penyesuaian df.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada salah hitung derajat bebas akibat melupakan parameter taksiran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika λ diketahui dari teori (bukan ditaksir), df = 5 − 1 = 4.</li>
    <li>Jika λ ditaksir dari data (λ̂ = 2), df turun 1 menjadi 3.</li>
    <li>Pastikan total Oᵢ dan total Eᵢ sama persis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek jumlah total: ∑Oᵢ = 50 dan ∑Eᵢ = 6,77 + 13,53 + 13,53 + 9,02 + 7,15 = 50,00. (Devore, 2016, §14.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jumlahkan Oᵢ dan Eᵢ. 2) Kurangkan 1 untuk batas total dan p untuk parameter taksiran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan χ²_hitung = 0,0480 dan df = 3, peluang ekor kanan (nilai-p) sangat besar (lebih dari 0,99).</p>

  <h4>Batas Cakupan</h4>
  <p>Uji cepat ini tidak sensitif terhadap penyimpangan sangat halus pada n = 50.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan keputusan di Subbab 10.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan keputusan kesesuaian</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.D merumuskan kalimat kesimpulan statistik yang tepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan gagal menolak H₀ dengan bahasa jujur (konsisten dengan model, bukan membuktikan model 100% benar).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>χ²_hitung = 0,0480 kurang dari χ²_(0,05; 3) = 7,815.</li>
    <li>Tidak ada bukti yang cukup untuk menolak kecocokan model Poisson(2).</li>
    <li>Laporkan bersama rasio dispersi D sebagai penguat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan keputusan: Tolak H₀ bila χ²_hitung ≥ χ²_(α, df). (Casella &amp; Berger, 2024, §10.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan χ²_hitung dengan nilai kritis. 2) Tulis putusan dalam konteks masalah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data 50 hari klaim sangat konsisten dengan sebaran Poisson(λ̂ = 2) pada taraf nyata 5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Gagal menolak bukan bukti mutlak bahwa tidak ada alternatif lain.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan latihan (10.E) dan cek parameter (10.F).</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.E menguji deteksi overdispersi memakai uji χ² sederhana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kapan nilai χ² besar menolak asumsi Poisson.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data lain (n = 50) memberi O = {16, 8, 6, 8, 12} terhadap E Poisson(2) = {6,77; 13,53; 13,53; 9,02; 7,15}.</li>
    <li>Hitung kontribusi kelas pertama (16 − 6,77)²/6,77 dan terakhir (12 − 7,15)²/7,15.</li>
    <li>Bandingkan total χ² dengan 7,815.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontribusi lengkap: 12,58 + 2,26 + 4,19 + 0,12 + 3,29 = 22,44. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §14.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ∑(Oᵢ − Eᵢ)²/Eᵢ. 2) Bandingkan dengan 7,815.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>χ²_hitung = 22,44 jauh melebihi 7,815 → tolak Poisson; data menumpuk di ekor 0 dan ≥ 4 sehingga Negatif Binomial lebih cocok.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa pula apakah ada percampuran dua jenis hari (sepi vs sibuk).</p>

  <h4>Keterkaitan</h4>
  <p>Diakhiri cek parameter di Subbab 10.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa parameternya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.F memastikan seluruh frekuensi harapan memenuhi syarat minimal 5.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa tidak ada kelas jarang yang membesarkan nilai χ² secara semu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>E_min pada contoh adalah 6,77 (aman di atas 5).</li>
    <li>Pastikan df = 3 (bukan 4 atau 5).</li>
    <li>Pastikan nilai kritis α = 0,05 untuk df = 3 adalah 7,815.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat Cochran klasik: seluruh Eᵢ ≥ 5 (atau minimal 80% ≥ 5 dan tidak ada di bawah 1). (Devore, 2016, §14.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek nilai terkecil Eᵢ. 2) Cek ulang df dan nilai kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>E_min = 6,77 ≥ 5 dan df = 3 valid — uji χ² sah.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengecekan syarat dasar uji goodness-of-fit.</p>

  <h4>Keterkaitan</h4>
  <p>Menuju tabel rujukan lengkap sebaran diskrit di Bab 11.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel sebaran dan pemakaian</h2></summary>

<p><em>Konteks bab:</em> Bab ini merangkai lima sebaran diskrit utama ke dalam satu tabel referensi komparatif siap cetak.</p>

<p><strong>Catatan:</strong> Semua kolom menggunakan konvensi dukungan X yang konsisten di seluruh buku.</p>

  <details>
  <summary><h3>A. Kolom sebaran cacah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.A mendefinisikan kolom nama sebaran, parameter, dukungan, E(X), dan Var(X).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun baris referensi seragam bagi kelima sebaran diskrit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Binomial(n, p): 0..n | E = np | Var = np(1−p).</li>
    <li>Geometrik(p): 1,2,… | E = 1/p | Var = (1−p)/p².</li>
    <li>Poisson(λ): 0,1,… | E = λ | Var = λ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua baris tambahan: Hipergeometrik(N,K,n) dan Negatif Binomial(r,p) (X ≥ r). (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis simbol parameter. 2) Tulis rentang dukungan. 3) Tulis rumus E(X) dan Var(X).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris Hipergeometrik(N,K,n): E = nK/N, Var = n(K/N)(1−K/N)(N−n)/(N−1). Baris NB(r,p): E = r/p, Var = r(1−p)/p².</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup lima sebaran diskrit univariat inti.</p>

  <h4>Keterkaitan</h4>
  <p>Dilengkapi kolom pemakaian pada Subbab 11.B.</p>
  </details>

  <details>
  <summary><h3>B. Kolom pemakaian pada data cacah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.B memasangkan masing-masing sebaran dengan contoh khas di dunia nyata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempermudah pembaca mencocokkan cerita soal ke baris tabel yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Binomial: cacah produk cacat dalam sampel tetap n dari lot besar.</li>
    <li>Geometrik: inspeksi keberapa hingga cacat pertama ditemukan.</li>
    <li>Poisson: cacah klaim, panggilan, atau cacat per satuan waktu/luas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hipergeometrik: uji petik tanpa pengembalian dari lot kecil; NB: inspeksi keberapa hingga sukses ke-r. (Devore, 2016, §3.4–§3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cocokkan ciri proses di soal ke kolom pemakaian. 2) Verifikasi asumsi di baris tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengambilan 5 chip dari kotak berisi 25 chip (3 rusak) langsung memetakan ke baris Hipergeometrik(25, 3, 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan pemetaan ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Dipraktikkan lewat contoh pengisian di Subbab 11.C.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian tabel sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.C mengisi contoh numerik konkret untuk kelima baris tabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan tabel contoh terisi penuh agar tidak ada kebingungan satuan maupun dukungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bin(10, 0,2): E = 2,0, Var = 1,6.</li>
    <li>Geo(0,25): E = 4,0, Var = 12,0.</li>
    <li>Poisson(3): E = 3,0, Var = 3,0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hipergeo(20,5,4): E = 1,0, Var = 0,6316; NB(3, 0,4): E = 7,5, Var = 11,25. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.4–§3.8)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi parameter. 2) Hitung E(X) dan Var(X) hingga 4 desimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelima baris contoh merangkum angka yang konsisten dengan Bab 2 sampai Bab 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Angka contoh diambil langsung dari bab sebelumnya.</p>

  <h4>Keterkaitan</h4>
  <p>Diperiksa kelengkapannya di Subbab 11.D dan 11.E.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa kelengkapan tabel</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.D memeriksa tidak ada kolom kosong atau konvensi yang bertentangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit konsistensi konvensi dukungan Geometrik dan Negatif Binomial di seluruh tabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometrik wajib bertulis dukungan '1, 2, …' agar E = 1/p benar.</li>
    <li>Negatif Binomial wajib bertulis dukungan 'r, r+1, …' agar E = r/p benar.</li>
    <li>Rasio dispersi D selaras dengan tiap baris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan audit tabel: konvensi dukungan harus cocok dengan rumus harapan yang tertulis di baris yang sama. (Hogg, McKean, &amp; Craig, 2019, §3.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek setiap pasangan (dukungan, E(X)). 2) Cek rumus Var(X).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>NB(3, 0,4) dengan dukungan X ≥ 3 memiliki E(X) = 7,5 ≥ 3 (konsisten).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit statis.</p>

  <h4>Keterkaitan</h4>
  <p>Diakhiri cek parameter di Subbab 11.E.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa parameternya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.E memastikan seluruh contoh memenuhi domain parameter sah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa tidak ada nilai parameter keluar batas dalam tabel contoh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>p pada Bin (0,2), Geo (0,25), NB (0,4) semuanya di (0,1).</li>
    <li>λ = 3 positif.</li>
    <li>N = 20 ≥ K = 5 dan N ≥ n = 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua parameter memenuhi syarat keabsahan probabilistik. (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji satu per satu tiap nilai parameter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelima baris contoh lolos 100% uji keabsahan domain parameter.</p>

  <h4>Batas Cakupan</h4>
  <p>Cek domain dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menuju pembahasan kesalahan umum di Bab 12.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum sebaran diskrit</h2></summary>

<p><em>Konteks bab:</em> Bab ini membedah tiga kekeliruan klasik pemakaian sebaran diskrit dan cara memperbaikinya secara tepat.</p>

<p><strong>Catatan:</strong> Bandingkan langsung angka keliru vs angka benar agar dampaknya nyata.</p>

  <details>
  <summary><h3>A. Memakai binomial saat pengambilan tanpa pengembalian</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.A menunjukkan galat nyata saat Binomial dipaksakan pada lot kecil N = 15 tanpa pengembalian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selisih antara Binomial keliru dan Hipergeometrik benar saat f lebih dari 0,05.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kotak berisi N = 15 komponen dengan K = 3 rusak; diambil n = 5 tanpa pengembalian (f = 33,3%).</li>
    <li>Hipergeometrik benar: P(X = 0) = C(12, 5)/C(15, 5) = 792/3.003 ≈ 0,2637.</li>
    <li>Binomial keliru (p = 0,2): P(X = 0) = 0,8⁵ = 0,3277.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih peluang 0,3277 − 0,2637 = +0,0640 (+6,4 poin persentase terlalu tinggi). (Devore, 2016, §3.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung f = n/N = 5/15 = 0,333. 2) Gunakan Hipergeometrik bila f lebih dari 0,05.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Binomial menaksir peluang bebas rusak 32,8%, padahal kenyataannya hanya 26,4%.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek menyusut drastis ketika f ≤ 0,05.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan kesalahan kedua pada Subbab 12.B.</p>
  </details>

  <details>
  <summary><h3>B. Salah memasang laju Poisson</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.B menunjukkan jebakan memakai λ = 1/waktu antar kejadian terbalik atau salah membagi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan laju rata-rata λ (kejadian per jam) dari rata-rata waktu antar kejadian 1/λ (jam per kejadian).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika rata-rata jarak antar kerusakan adalah 4 jam, maka laju per jam adalah λ = 1/4 = 0,25 (bukan 4).</li>
    <li>Dalam 12 jam, λ_total = 12 × 0,25 = 3 kerusakan.</li>
    <li>Salah memasang λ = 4 memberi ekspektasi 48 kerusakan dalam 12 jam (meleset 16×!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan kebalikan: laju λ (kejadian/satuan waktu) = 1 / μ_t (waktu/kejadian). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.8)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa satuan input (kejadian/jam vs jam/kejadian). 2) Balik nilai bila berbentuk waktu tunggu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang tepat 0 kerusakan dalam 12 jam adalah e⁻³ = 0,0498 (benar), bukan e⁻⁴⁸ ≈ 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk proses Poisson homogen.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan kesalahan satuan waktu di Subbab 12.C.</p>
  </details>

  <details>
  <summary><h3>C. Lupa satuan waktu</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.C membahas kelalaian tidak mengalikan laju λ per jam ketika pertanyaan menanyakan satu shift 8 jam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan panjang interval pertanyaan selaras penuh dengan parameter λ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diketahui 0,5 cacat/jam, ditanya peluang ≥ 2 cacat dalam satu shift 8 jam.</li>
    <li>Salah bila memakai λ = 0,5 (memberi P(≥ 2) = 0,0902).</li>
    <li>Benar bila memakai λ = 0,5 × 8 = 4,0 (memberi P(≥ 2) = 1 − 5e⁻⁴ = 0,9084).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penskalaan wajib: λ_target = λ_dasar × (t_target / t_dasar). (Devore, 2016, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis satuan waktu λ_dasar. 2) Tulis satuan waktu target. 3) Kalikan rasio waktunya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lupa mengalikan 8 mengubah risiko dari 90,8% menjadi hanya 9,0% — kesalahan fatal sepuluh kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi laju konstan sepanjang 8 jam.</p>

  <h4>Keterkaitan</h4>
  <p>Prosedur perbaikan dirangkum di Subbab 12.D.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.D menyusun checklist tiga detik sebelum menghitung peluang diskrit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan tiga pemeriksaan wajib: fraksi f = n/N, dimensi laju, dan rasio interval waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: tanpa pengembalian dan n/N &gt; 0,05 → Hipergeometrik.</li>
    <li>Cek 2: satuan input kejadian/waktu (bukan waktu/kejadian).</li>
    <li>Cek 3: skala λ sesuai panjang interval pertanyaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Protokol anti-galat diskrit: (f) → (laju) → (interval). (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Centang ketiga syarat sebelum substitusi angka. 2) Revisi model bila salah satu gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek tiga langkah ini langsung menangkap ketiga galat numerik 0,0640, e⁻⁴⁸, dan 0,0902 sebelum masuk laporan.</p>

  <h4>Batas Cakupan</h4>
  <p>Checklist operasional manual.</p>

  <h4>Keterkaitan</h4>
  <p>Dicatat pada Subbab 12.E.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.E menyajikan tabel audit sebelum vs sesudah perbaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan kesalahan, nilai keliru, nilai benar, dan selisihnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan 1 (f = 33%): 0,3277 → 0,2637.</li>
    <li>Kesalahan 2 (laju terbalik): 0,0000 → 0,0498.</li>
    <li>Kesalahan 3 (lupa ×8): 0,0902 → 0,9084.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format log perbaikan: (Jenis, Lama, Koreksi, Selisih). (Hogg, McKean, &amp; Craig, 2019, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lengkapi keempat kolom. 2) Simpan sebagai daftar uji editor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lupa ×8 | Lama: 0,0902 | Koreksi: 0,9084 | Selisih: +0,8182.</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke latihan terpadu di Bab 13.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan binomial dan geometrik</h2></summary>

<p><em>Konteks bab:</em> Bab ini berisi paket latihan terarah untuk cacah sukses (Binomial) dan waktu tunggu sukses pertama (Geometrik).</p>

<p><strong>Catatan:</strong> Seluruh soal memiliki angka berbeda dan dibahas lengkap pada Subbab 13.D.</p>

  <details>
  <summary><h3>A. Soal cacat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.A menguji perhitungan Binomial pada sampel kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang tepat dan kumulatif cacat dari Bin(n = 8, p = 0,25).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung P(X = 0) dan P(X = 2).</li>
    <li>Hitung P(X ≤ 2).</li>
    <li>Hitung E(X) dan SD(X).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bin(8, 0,25): μ = 2,0, Var = 1,5, σ ≈ 1,2247. (Devore, 2016, §3.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) P(0) = 0,75⁸. 2) P(1) = 8(0,25)(0,75)⁷. 3) P(2) = 28(0,25)²(0,75)⁶.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(0) = 0,1001; P(1) = 0,2670; P(2) = 0,3115; sehingga P(X ≤ 2) = 0,6786 (67,86%).</p>

  <h4>Batas Cakupan</h4>
  <p>Populasi induk besar.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan soal waktu tunggu di Subbab 13.B.</p>
  </details>

  <details>
  <summary><h3>B. Soal menunggu</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.B menguji waktu tunggu Geometrik pada peluang sukses p = 0,20.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang menemukan sukses pertama pada percobaan ke-4 dan setelah percobaan ke-5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung P(X = 4).</li>
    <li>Hitung P(X &gt; 5).</li>
    <li>Hitung rata-rata tunggu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Geo(p = 0,20), X ≥ 1: E(X) = 5,0, Var = 20, SD ≈ 4,4721. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) P(X = 4) = 0,8³·0,2. 2) P(X &gt; 5) = 0,8⁵.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X = 4) = 0,1024 (10,24%); P(X &gt; 5) = 0,3277 (32,77%); rata-rata tunggu = 5 percobaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Percobaan saling bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Digabung pada Subbab 13.C.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.C memadukan Binomial dan Geometrik dalam satu situasi lini produksi (p = 0,20).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan model tepat sesuai rumusan pertanyaan pada satu sumber data yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan 1: dari 6 unit diambil, peluang tepat 1 cacat.</li>
    <li>Pertanyaan 2: peluang unit cacat pertama muncul tepat di unit ke-6.</li>
    <li>Bandingkan kedua peluang tersebut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_Bin(6, 1) = 6·0,2·0,8⁵; P_Geo(6) = 0,8⁵·0,2. (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung P_Geo(6). 2) Kalikan 6 untuk P_Bin(6, 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P_Geo(6) = 0,0655 (6,55%), sedangkan P_Bin(6, 1) = 6 × 0,0655 = 0,3932 (39,32%) karena 1 cacat bisa di posisi mana saja.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku tepat untuk hubungan r = 1.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan lengkap di Subbab 13.D.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.D memverifikasi seluruh perhitungan soal A, B, dan C.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan faktor pengali C(6, 1) = 6 yang membedakan Binomial dan Geometrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek Soal A: jumlah 0,1001 + 0,2670 + 0,3115 = 0,6786.</li>
    <li>Cek Soal B: 1 − P(X ≤ 5) = 0,8⁵ = 0,3277.</li>
    <li>Cek Soal C: rasio P_Bin/P_Geo = 6 tepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas: P_Geo(X = k) = (1/k)·P_Bin(Y = 1 dari k). (Hogg, McKean, &amp; Craig, 2019, §3.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek ulang tiap pangkat 0,75 dan 0,80.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh hasil numerik cocok hingga empat desimal tanpa galat pembulatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembulatan standar empat desimal.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan latihan (13.E) dan cek parameter (13.F).</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.E menanyakan kasus tambahan: peluang unit cacat ke-2 muncul di unit ke-6.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji peralihan mulus dari Geometrik (r = 1) ke Negatif Binomial (r = 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan p = 0,20, k = 6, r = 2.</li>
    <li>Pilih Negatif Binomial.</li>
    <li>Bandingkan terhadap P_Bin(6, 2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_NB(X = 6 | r=2) = C(5,1)·0,2²·0,8⁴. (Devore, 2016, §3.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung 5 × 0,04 × 0,4096.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P_NB = 0,0819 (8,19%), tepat sama dengan (2/6) × P_Bin(6, 2) = (1/3) × 0,2458 = 0,0819.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan p = 0,20 konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Ditutup cek parameter di Subbab 13.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa parameternya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.F memeriksa konsistensi n, r, k, dan p pada seluruh soal Bab 13.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan semua syarat dukungan (k ≥ r, 0 ≤ x ≤ n) terpenuhi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal A: n = 8, x ∈ {0,1,2} sah.</li>
    <li>Soal B: k = 4 ≥ 1 sah.</li>
    <li>Soal E: k = 6 ≥ r = 2 sah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh nilai p ∈ {0,20; 0,25} berada dalam (0,1). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek domain p dan dukungan X tiap soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Semua soal memenuhi syarat domain dan menghasilkan peluang antara 0 dan 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke latihan Poisson dan Hipergeometrik di Bab 14.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Poisson dan hipergeometrik</h2></summary>

<p><em>Konteks bab:</em> Bab ini melatih perhitungan kedatangan langka (Poisson) dan uji petik populasi kecil (Hipergeometrik).</p>

<p><strong>Catatan:</strong> Perhatikan selalu satuan waktu pada Poisson dan fraksi f = n/N pada Hipergeometrik.</p>

  <details>
  <summary><h3>A. Soal kedatangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.A menguji penskalaan laju kedatangan per 30 menit ke jendela 2 jam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang Poisson setelah mengonversi satuan waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju kedatangan = 0,8 pelanggan per 30 menit.</li>
    <li>Jendela pengamatan = 2 jam (= 4 × 30 menit).</li>
    <li>Hitung P(X ≤ 2) dan P(X ≥ 5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ = 0,8 × 4 = 3,2 pelanggan per 2 jam. (Devore, 2016, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) e⁻³·² ≈ 0,0408. 2) Hitung suku k=0..4 dengan rekurensi λ/k. 3) Jumlahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(0)=0,0408; P(1)=0,1304; P(2)=0,2087; P(3)=0,2226; P(4)=0,1781. Jadi P(X ≤ 2) = 0,3799 dan P(X ≥ 5) = 1 − 0,7806 = 0,2194.</p>

  <h4>Batas Cakupan</h4>
  <p>Laju kedatangan konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan soal uji petik di Subbab 14.B.</p>
  </details>

  <details>
  <summary><h3>B. Soal uji petik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.B menguji pengambilan 3 berkas dari 12 berkas (4 salah) tanpa pengembalian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang tepat 1 dan minimal 1 berkas salah dengan Hipergeometrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>N = 12, K = 4, n = 3 (f = 25% lebih dari 5%).</li>
    <li>C(12, 3) = 220.</li>
    <li>Hitung P(X = 1) dan P(X ≥ 1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hipergeometrik(12, 4, 3): E(X) = 1,0, Var = 3(1/3)(2/3)(9/11) = 6/11 ≈ 0,5455. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.7)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) P(X = 1) = C(4,1)C(8,2)/220. 2) P(X = 0) = C(8,3)/220. 3) P(X ≥ 1) = 1 − P(X = 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X = 1) = 4(28)/220 = 112/220 = 0,5091; P(X = 0) = 56/220 = 0,2545; sehingga P(X ≥ 1) = 0,7455 (74,55%).</p>

  <h4>Batas Cakupan</h4>
  <p>Tanpa pengembalian.</p>

  <h4>Keterkaitan</h4>
  <p>Digabung pada Subbab 14.C.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.C membandingkan pilihan Poisson vs Hipergeometrik pada dua kasus cacat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kejadian berdimensi ruang (Poisson) dari uji petik lot kecil (Hipergeometrik).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1: cacat cat 0,5 per m² pada panel 4 m² → Poisson(2).</li>
    <li>Kasus 2: memilih 4 baterai dari kemasan 10 baterai (2 lemah) → Hipergeometrik(10, 2, 4).</li>
    <li>Hitung P(X = 0) untuk keduanya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kasus 1: e⁻² = 0,1353; Kasus 2: C(8,4)/C(10,4) = 70/210 = 0,3333. (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi masing-masing rumus P(X = 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang bebas cacat panel adalah 13,53%, sedangkan peluang keempat baterai semuanya baik adalah 33,33%.</p>

  <h4>Batas Cakupan</h4>
  <p>Dua konteks berbeda tanpa pencampuran.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan di Subbab 14.D.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.D memverifikasi identitas Vandermonde pada Soal B.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh pembilang kombinasi pada Soal B berjumlah 220.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>k=0: 56; k=1: 112; k=2: C(4,2)C(8,1) = 48; k=3: C(4,3)C(8,0) = 4.</li>
    <li>Jumlah 56 + 112 + 48 + 4 = 220.</li>
    <li>Pada Soal A, P(X=2) dan P(X=3) mengapit modus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji total peluang: 56/220 + 112/220 + 48/220 + 4/220 = 220/220 = 1,0000. (Hogg, McKean, &amp; Craig, 2019, §3.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jumlahkan seluruh suku pembilang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh nilai pembilang dan peluang pada Soal A–C terverifikasi tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi aritmetika penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Diakhiri cek parameter di Subbab 14.E.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa parameternya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.E memastikan seluruh parameter (λ, N, K, n) dan satuan waktu tepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah salah konversi satuan 30 menit ke 2 jam dan cek batas f = n/N.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>2 jam / 30 menit = 4 (bukan 2).</li>
    <li>Pada Soal B: f = 3/12 = 0,25 lebih dari 0,05.</li>
    <li>Pada Kasus 2: f = 4/10 = 0,40 lebih dari 0,05.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek fraksi sampling: keduanya jauh melampaui ambang 0,05 sehingga wajib Hipergeometrik. (Devore, 2016, §3.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rasio waktu dan rasio n/N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Semua parameter lolos audit konsistensi satuan dan domain.</p>

  <h4>Batas Cakupan</h4>
  <p>Cek dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke soal cerita cacat produk per shift di Bab 15.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita cacat produk per shift</h2></summary>

<p><em>Konteks bab:</em> Bab ini menerjemahkan skenario mutu pabrik menjadi pemilihan model, hitung peluang, dan keputusan operasional shift.</p>

<p><strong>Catatan:</strong> Menjaga konsistensi data satu lini produksi dari Subbab 15.A hingga 15.E.</p>

  <details>
  <summary><h3>A. Membaca data cacat per shift</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.A mengekstrak jumlah produksi dan catatan cacat selama 12 shift.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan informasi angka utama dari narasi cerita.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selama 12 shift tercatat total 18 cacat dengan produksi acak sekitar 150 unit/shift.</li>
    <li>Target mutu: peluang ≤ 2 cacat per shift harus minimal 80%.</li>
    <li>Hitung rata-rata cacat per shift.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran laju: λ̂ = 18/12 = 1,5 cacat/shift. (Devore, 2016, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi total cacat dengan jumlah shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata adalah 1,5 cacat per shift (setara ~1% dari 150 unit).</p>

  <h4>Batas Cakupan</h4>
  <p>Produksi antar shift tidak seragam persis.</p>

  <h4>Keterkaitan</h4>
  <p>Pemilihan model di Subbab 15.B.</p>
  </details>

  <details>
  <summary><h3>B. Memilih sebaran cacat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.B menjelaskan mengapa Poisson(1,5) paling cocok dibanding Binomial maupun Normal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih model diskrit paling tepat berdasarkan ukuran laju kecil dan jumlah produksi bervariasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Produksi per shift sedikit bervariasi sehingga n tidak benar-benar tetap.</li>
    <li>Laju λ̂ = 1,5 jauh di bawah ambang Normal (15–20).</li>
    <li>Poisson(λ̂ = 1,5) eksak menjaga batas nol dan kemencengan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model terpilih: X ~ Poisson(λ̂ = 1,5). (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tolak Normal (λ terlalu kecil). 2) Pilih Poisson eksak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SD teoritisnya adalah √1,5 ≈ 1,2247 cacat/shift.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi tidak ada lonjakan kerusakan mesin mendadak.</p>

  <h4>Keterkaitan</h4>
  <p>Dihitung di Subbab 15.C.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung peluang cacat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.C menghitung peluang tepat 0, 1, 2, dan kumulatif ≤ 2 cacat per shift.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi P(X ≤ 2) untuk dibandingkan dengan target mutu 80%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>P(0) = e⁻¹·⁵ ≈ 0,2231.</li>
    <li>P(1) = 1,5·e⁻¹·⁵ ≈ 0,3347.</li>
    <li>P(2) = 1,125·e⁻¹·⁵ ≈ 0,2510.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X ≤ 2) = 0,2231 + 0,3347 + 0,2510 = 0,8088 (80,88%). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.8)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung e⁻¹·⁵. 2) Jumlahkan k = 0, 1, 2. 3) Hitung komplemen P(X ≥ 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X ≤ 2) = 80,88% dan risiko melewati 2 cacat P(X ≥ 3) = 19,12%.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan taksiran titik λ̂ = 1,5.</p>

  <h4>Keterkaitan</h4>
  <p>Disimpulkan di Subbab 15.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan mutu shift</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.D menilai kedekatan 80,88% terhadap ambang target 80%.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis kesimpulan mutu yang realistis dan menyertakan margin kehati-hatian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Secara nominal, target 80% baru saja tercapai tipis (80,88%).</li>
    <li>Sekitar 1 dari 5 shift masih menghasilkan ≥ 3 cacat.</li>
    <li>Penurunan kecil λ ke 1,2 menaikkan P(X ≤ 2) menjadi 87,95% (margin jauh lebih aman).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas: λ = 1,2 memberi P(X ≤ 2) = 0,8795 (+7,1 poin persentase). (Devore, 2016, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan 80,88% terhadap 80%. 2) Uji target perbaikan λ = 1,2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekomendasi: perkuat pemeliharaan untuk menurunkan laju dari 1,5 ke ≤ 1,2 cacat/shift.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum memperhitungkan ketidakpastian sampel 12 shift.</p>

  <h4>Keterkaitan</h4>
  <p>Dicatat pada Subbab 15.E.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.E merekam parameter, peluang, dan rekomendasi dalam log mutu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan hasil analisis satu shift secara ringkas dan konsisten.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Input: 12 shift, 18 cacat → λ̂ = 1,5.</li>
    <li>Hasil: P(0) = 0,2231, P(≤ 2) = 0,8088, P(≥ 3) = 0,1912.</li>
    <li>Target baru: λ ≤ 1,2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Log mutu: (Data, λ̂, P(≤ 2), Target, Margin, Aksi). (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lengkapi semua kolom log.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Margin saat ini hanya +0,88% sehingga rawan jatuh di bawah target bila terjadi sedikit fluktuasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Format catatan statis.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke penaksiran peluang kejadian langka di Bab 16.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir peluang kejadian langka</h2></summary>

<p><em>Konteks bab:</em> Bab ini memfokuskan perhitungan dan pemeriksaan kewajaran untuk kejadian berpeluang sangat kecil (di bawah 1%).</p>

<p><strong>Catatan:</strong> Gunakan rumus komplemen atau Poisson eksak untuk mencegah galat pembulatan.</p>

  <details>
  <summary><h3>A. Contoh banding peluang langka</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.A membandingkan Bin(1.000, 0,001) dan Poisson(λ = 1) di titik k = 0 dan k ≥ 4.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan ketepatan sangat tinggi hampiran Poisson pada kejadian langka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>n = 1.000, p = 0,001 → λ = np = 1,0.</li>
    <li>Binomial: P(0) = 0,999¹⁰⁰⁰ = 0,3677.</li>
    <li>Poisson: P(0) = e⁻¹ = 0,3679.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih antara Binomial(1.000, 0,001) dan Poisson(1) hanya 0,0002 di titik k = 0. (Devore, 2016, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung e⁻¹. 2) Bandingkan dengan 0,999¹⁰⁰⁰. 3) Hitung P(X ≥ 4) = 1 − ∑₀³ e⁻¹/k!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X ≥ 4) pada Poisson(1) = 1 − e⁻¹(1 + 1 + 0,5 + 0,1667) = 1 − 0,9810 = 0,0190 (1,90%).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku saat p sangat kecil dan n besar.</p>

  <h4>Keterkaitan</h4>
  <p>Diperiksa kewajarannya di Subbab 16.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran peluang langka</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.B menggunakan batas Markov untuk memeriksa apakah peluang ekor tidak masuk akal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi batas atas sederhana P(X ≥ a) ≤ E(X)/a bagi peubah non-negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk X ≥ 0, ketidaksamaan Markov menjamin P(X ≥ a) ≤ μ/a.</li>
    <li>Pada λ = 1 dan a = 4: batas atas Markov = 1/4 = 0,25.</li>
    <li>Nilai eksak 0,0190 jauh berada di bawah 0,25 (wajar).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidaksamaan Markov: P(X ≥ a) ≤ E(X)/a untuk setiap a positif dan X ≥ 0. (Casella &amp; Berger, 2024, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung μ/a. 2) Pastikan P(X ≥ a) tidak melampaui μ/a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seseorang melaporkan P(X ≥ 4) = 0,30 padahal μ = 1, batas Markov langsung membuktikan angka itu pasti salah hitung.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Markov longgar, namun sangat efektif sebagai alat deteksi kesalahan besar.</p>

  <h4>Keterkaitan</h4>
  <p>Disimpulkan di Subbab 16.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan peluang langka</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.C membahas makna praktis risiko kecil yang berulang setiap hari.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan efek akumulasi peluang kejadian langka selama banyak periode pengamatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang 1% dalam 1 hari tampak kecil.</li>
    <li>Dalam 100 hari independen, peluang terjadi minimal sekali adalah 1 − 0,99¹⁰⁰ = 63,4%.</li>
    <li>Jangan meremehkan kejadian langka pada operasi berkelanjutan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akumulasi m periode independen: P(≥ 1 kejadian) = 1 − (1 − p)ᵐ ≈ 1 − e⁻ᵐᵖ. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.8)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung m·p. 2) Evaluasi 1 − e⁻ᵐᵖ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan peluang 0,0190 per minggu, dalam 52 minggu (1 tahun) peluang ≥ 1 kali terjadi adalah 1 − 0,9810⁵² ≈ 63,1%.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan periode saling bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Dicatat pada Subbab 16.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.D menyimpan perbandingan peluang tunggal vs peluang tahunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan parameter langka, cek Markov, dan peluang akumulasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periode dasar: per minggu (P = 0,0190).</li>
    <li>Akumulasi 52 minggu: 63,1%.</li>
    <li>Cek Markov: 0,0190 ≤ 0,25 (valid).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format log risiko langka: (Kejadian, p_periode, Batas Markov, m, P_akumulasi). (Devore, 2016, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi setiap kolom dengan satuan periode jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>X ≥ 4 (λ=1/minggu) | 0,0190 | ≤ 0,25 | 52 minggu | 63,1%.</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan latihan (16.E) dan cek parameter (16.F).</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.E melatih penggunaan Poisson pada kasus 1 kesalahan ketik per 2.000 karakter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang ≥ 2 kesalahan pada dokumen 4.000 karakter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>n = 4.000, p = 1/2.000 = 0,0005 → λ = 2,0.</li>
    <li>Gunakan Poisson(2) karena n besar dan p sangat kecil.</li>
    <li>Hitung P(X ≥ 2) = 1 − P(0) − P(1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X ≥ 2) = 1 − e⁻²(1 + 2) = 1 − 3e⁻². (Hogg, McKean, &amp; Craig, 2019, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) λ = 4.000 × 0,0005 = 2. 2) Evaluasi 1 − 3(0,1353).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X ≥ 2) = 1 − 0,4060 = 0,5940 (59,40%).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan ketik dianggap saling bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Diakhiri cek parameter di Subbab 16.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa parameternya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.F mengecek validitas batas Markov dan nilai λ = 2 pada latihan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi hasil 0,5940 terhadap batas atas Markov μ/a = 2/2 = 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek λ = 4.000 × 0,0005 = 2,0.</li>
    <li>Cek P(X ≥ 2) = 0,5940 berada di [0, 1].</li>
    <li>Cek komplemen P(X ≤ 1) = 0,4060.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji komplemen: 0,5940 + 0,4060 = 1,0000. (Casella &amp; Berger, 2024, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jumlahkan P(≥ 2) dan P(≤ 1). 2) Pastikan sama dengan 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Benar bahwa 0,5940 + 0,4060 = 1,0000 dan λ = 2 positif.</p>

  <h4>Batas Cakupan</h4>
  <p>Cek aljabar dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke penerapan keputusan mutu di Bab 17.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Sebaran diskrit dan keputusan mutu</h2></summary>

<p><em>Konteks bab:</em> Bab ini memadukan sebaran Hipergeometrik dan Binomial untuk mengevaluasi keputusan penerimaan atau penolakan lot barang.</p>

<p><strong>Catatan:</strong> Rencana sampling (n, c) selalu diuji pada dua titik mutu: lot baik (AQL) dan lot buruk (LTPD).</p>

  <details>
  <summary><h3>A. Contoh keputusan mutu cacat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.A mengevaluasi rencana penerimaan lot (n = 5, c = 0) pada lot berisi N = 25 unit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung risiko produsen α (lot baik ditolak) dan risiko konsumen β (lot buruk diterima).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lot baik memiliki K = 1 cacat (4%); lot buruk memiliki K = 5 cacat (20%).</li>
    <li>Aturan penerimaan: terima lot hanya jika 0 cacat ditemukan dalam sampel 5 unit.</li>
    <li>Gunakan Hipergeometrik karena f = 5/25 = 20% lebih dari 5%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>α = 1 − P_a(K = 1); β = P_a(K = 5). (Devore, 2016, §3.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lot baik: P_a = C(24,5)/C(25,5). 2) Lot buruk: P_a = C(20,5)/C(25,5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lot baik (K=1): P_a = 20/25 = 0,80 sehingga α = 0,20 (20%). Lot buruk (K=5): P_a = 15.504/53.130 = 0,2918 sehingga β = 0,2918 (29,18%).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengevaluasi rencana sampling tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Diperiksa dasar perhitungannya di Subbab 17.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa dasar keputusan mutu</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.B memverifikasi penyederhanaan C(24,5)/C(25,5) = 20/25 = 0,80.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kebenaran perhitungan kombinasi untuk kedua titik mutu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan hanya 1 barang cacat dari 25, peluang ia terpilih dalam sampel 5 adalah 5/25 = 0,20.</li>
    <li>Maka peluang lot baik diterima adalah tepat 1 − 0,20 = 0,80.</li>
    <li>Cek juga C(25, 5) = 53.130 dan C(20, 5) = 15.504.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji simetri: P(1 cacat masuk sampel 5 dari 25) = 5/25 = 0,20. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.7)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan metode langsung vs kombinasi. 2) Pastikan cocok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>15.504 / 53.130 = 0,291813 — lebih akurat dari pendekatan Binomial (0,8⁵ = 0,3277).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk penarikan acak merata.</p>

  <h4>Keterkaitan</h4>
  <p>Disimpulkan di Subbab 17.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan keputusan mutu</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.C menimbang risiko produsen (20%) dan risiko konsumen (29,2%).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa kedua risiko masih cukup tinggi sehingga sampel n = 5 terlalu kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasok kehilangan 1 dari 5 lot baik (α = 20%).</li>
    <li>Pembeli tetap menerima hampir 3 dari 10 lot buruk (β = 29,2%).</li>
    <li>Menaikkan n ke 8 (tetap c = 0) menurunkan β secara tajam tetapi menaikkan α.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menekan keduanya secara bersamaan, n dan c harus sama-sama disesuaikan (mis. n = 10, c = 1). (Devore, 2016, §3.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi α dan β terhadap ambang umum (α ≤ 5%, β ≤ 10%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rencana (n = 5, c = 0) hanya cocok untuk penyaringan cepat awal, bukan keputusan kontrak akhir.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengoptimasi biaya inspeksi destruktif.</p>

  <h4>Keterkaitan</h4>
  <p>Dicatat pada Subbab 17.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.D merangkum profil risiko rencana (N=25, n=5, c=0).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan dua titik OC beserta model Hipergeometriknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lot baik (K=1, 4%): P_a = 80,0%, α = 20,0%.</li>
    <li>Lot buruk (K=5, 20%): P_a = 29,2%, β = 29,2%.</li>
    <li>Model: Hipergeometrik eksak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format tabel OC: (N, n, c, K, p, P_a, α atau β). (Casella &amp; Berger, 2024, §8.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lengkapi semua kolom profil risiko.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>N=25, n=5, c=0 | K=1 → α=20,0% | K=5 → β=29,2%.</p>

  <h4>Batas Cakupan</h4>
  <p>Dua titik contoh pada kurva OC.</p>

  <h4>Keterkaitan</h4>
  <p>Diakhiri cek parameter di Subbab 17.E.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa parameternya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.E memastikan rasio f = 5/25 = 0,20 dan dukungan 0 ≤ c ≤ min(n, K).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi konsistensi seluruh parameter rencana sampling.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>f = 5/25 = 0,20 lebih dari 0,05 (wajib Hipergeometrik).</li>
    <li>c = 0 sah untuk kedua skenario K = 1 dan K = 5.</li>
    <li>P_a turun monoton saat K naik dari 1 ke 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji monotonisitas: P_a(K = 5) = 0,2918 kurang dari P_a(K = 1) = 0,8000. (Hogg, McKean, &amp; Craig, 2019, §3.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek arah perubahan P_a terhadap K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Arah monotonisitas benar dan seluruh kombinasi bernilai bulat positif.</p>

  <h4>Batas Cakupan</h4>
  <p>Cek dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke kajian kasus akhir Buku 07 pada Bab 18.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus cacah klaim harian</h2></summary>

<p><em>Konteks bab:</em> Bab penutup ini mengintegrasikan seluruh alur Buku 07—eksplorasi data, uji dispersi, pemilihan model, hitung peluang risiko, uji kesesuaian cepat, dan laporan keputusan—pada data klaim harian cabang layanan.</p>

<p><strong>Catatan:</strong> Seluruh angka dijaga konsisten untuk satu dataset 20 hari kerja.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.A memaparkan ringkasan 20 hari klaim harian cabang layanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak statistik ringkas (n, total klaim, x̄, s², D) dari catatan historis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengamatan dilakukan selama n = 20 hari kerja normal.</li>
    <li>Total klaim terkumpul = 50 klaim → x̄ = 2,50 klaim/hari.</li>
    <li>Varians sampel terhitung s² = 2,68 → rasio dispersi D = 2,68/2,50 = 1,072.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio D = 1,072 sangat dekat dengan 1, memberi petunjuk awal kuat bagi model Poisson(λ̂ = 2,5). (Devore, 2016, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung x̄ = 50/20. 2) Hitung D = s²/x̄. 3) Cek apakah D ≈ 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data 20 hari tidak menunjukkan batas atas tetap dan memiliki D = 1,072 sehingga Poisson(2,5) dipilih sebagai model kerja.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk hari kerja normal tanpa kejadian luar biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan langsung ke perhitungan peluang di Subbab 18.B.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.B menghitung distribusi eksak Poisson(2,5) dari k = 0 hingga k ≥ 6.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang beban klaim harian dan risiko melebihi kapasitas 5 klaim/hari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>P(0)=e⁻²·⁵ = 0,0821; P(1)=0,2052; P(2)=0,2565.</li>
    <li>P(3)=0,2138; P(4)=0,1336; P(5)=0,0668.</li>
    <li>Jumlah P(X ≤ 5) = 0,9580.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Risiko luapan kapasitas 5 klaim/hari: P(X ≥ 6) = 1 − 0,9580 = 0,0420 (4,20%). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.8)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung suku k=0..5 secara rekursif. 2) Kurangkan jumlahnya dari 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan kapasitas 5 klaim/hari, peluang luapan adalah 4,20% (sekitar 1 hari dalam 24 hari kerja). Jika kapasitas 4 klaim, risikonya naik menjadi 10,88%.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan taksiran λ̂ = 2,5 stabil.</p>

  <h4>Keterkaitan</h4>
  <p>Disimpulkan di Subbab 18.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.C menerjemahkan angka 4,20% menjadi rekomendasi kapasitas layanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapasitas petugas harian untuk menjaga tingkat layanan di atas 95%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitas 4 klaim/hari hanya memenuhi target pada 89,12% hari kerja (kurang dari 95%).</li>
    <li>Kapasitas 5 klaim/hari memenuhi target pada 95,80% hari kerja (lulus 95%).</li>
    <li>Kapasitas 6 klaim/hari menaikkan keterlayanan menjadi 98,58%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Target layanan ≥ 95% tercapai pertama kali tepat pada k = 5 klaim/hari. (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari bilangan bulat terkecil k dengan P(X ≤ k) ≥ 0,95.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekomendasi operasional: tetapkan kapasitas standar 5 klaim/hari dengan cadangan 1 slot lembur saat ada lonjakan.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan waktu pemrosesan berbeda per jenis klaim.</p>

  <h4>Keterkaitan</h4>
  <p>Dirangkum dalam laporan pada Subbab 18.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.D menyusun struktur laporan empat bagian yang siap diberikan kepada manajer layanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan hasil analisis data cacah secara lugas, berbasis angka, dan jujur tentang batasannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1) Data: 20 hari, total 50 klaim, rata-rata 2,5/hari, D = 1,072.</li>
    <li>2) Model: Poisson(2,5) eksak (menghindari bias Normal pada λ kecil).</li>
    <li>3) Keputusan &amp; Batas: kapasitas 5 klaim/hari memberi tingkat layanan 95,8%; tinjau ulang bila D naik melebihi 1,5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur laporan akhir: Ringkasan Data → Pemilihan Model → Peluang Risiko → Rekomendasi &amp; Batas. (Devore, 2016, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun empat bagian ringkas. 2) Lampirkan tabel P(0..5) dan P(≥ 6).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan menyoroti indikator pantau bulanan: hitung ulang x̄ dan D setiap 20 hari kerja baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup peramalan musiman tahunan.</p>

  <h4>Keterkaitan</h4>
  <p>Ditutup dengan pencatatan akhir seluruh buku di Subbab 18.E.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.E menutup Buku 07 dengan verifikasi akhir dan jembatan ke buku berikutnya dalam seri Statistika.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi konsistensi seluruh 18 bab (96 subbab) dan mencatat penutupan Blueprint Buku 07.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Checklist: lima sebaran diskrit lengkap, konvensi X konsisten, rasio D &amp; uji χ² teruji.</li>
    <li>Angka kunci kajian kasus terverifikasi: n = 20, x̄ = 2,5, s² = 2,68, D = 1,072, P(≤ 5) = 0,9580, P(≥ 6) = 0,0420.</li>
    <li>Jembatan ke Buku 08: memperluas analisis ke inferensi statistik dan selang kepercayaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penutupan Blueprint Buku 07: 18 bab, 96 subbab, 4 pustaka ber-ISBN, siap masuk produksi naskah. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.8)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi silang semua angka kajian kasus. 2) Tutup log buku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 18 bab (96 subbab) bersih dari templat berulang dan tersambung dengan Buku 05, 06, serta 08.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup formal Blueprint Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik berangkat langsung bagi buku lanjutan pada rumpun Distribusi dan Sebaran Sampel.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Casella, G., &amp; Berger, R. L. (2024). <em>Statistical Inference</em> (2nd ed., reprint). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</li>
  <li>Devore, J. L. (2016). <em>Probability and Statistics for Engineering and the Sciences</em> (9th ed.). Cengage Learning. ISBN 978-1-305-25180-9.</li>
  <li>Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). <em>Introduction to Mathematical Statistics</em> (8th ed.). Pearson. ISBN 978-0-13-468699-8.</li>
  <li>Wackerly, D. D., Mendenhall, W., &amp; Scheaffer, R. L. (2008). <em>Mathematical Statistics with Applications</em> (7th ed.). Cengage Learning. ISBN 978-0-495-11081-1.</li>
</ol>
