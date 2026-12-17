<h1>Solusi Rekursi Non-Homogen dan Kondisi Awal</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika · Cabang 06. Matematika Diskrit · Rumpun 03. Rekursi dan Fungsi Pembangkit · Buku 15 dari seri terstruktur Matematika Diskrit.</p>
<p><strong>Level &amp; Prasyarat:</strong> Menengah (mahasiswa tahun pertama–kedua Matematika/Ilmu Komputer/Teknik serta pembelajar mandiri). Prasyarat wajib: penyelesaian rekursi linear homogen melalui persamaan karakteristik (Buku 14), manipulasi aljabar polinom dan eksponen, serta sistem persamaan linear 2×2 dan induksi matematika dasar.</p>
<p><strong>Batas Cakupan Buku:</strong> Buku ini membahas penyelesaian relasi rekursi linear non-homogen berkoefisien konstan (aₙ = c₁aₙ₋₁ + … + cₖaₙ₋ₖ + F(n)) dengan metode tebakan/koefisien tak tentu, teorema resonansi, prinsip superposisi, penerapan kondisi awal, verifikasi numerik dan induksi, pemodelan keuangan/diskrit, analisis pertumbuhan jangka panjang, serta reduksi variabel sederhana. Penurunan akar karakteristik homogen dirujuk ke <strong>Buku 14</strong> (<em>Solusi Rekursi Homogen: Akar Karakteristik</em>), sedangkan metode deret kuasa dan ekstraksi koefisien fungsi pembangkit diserahkan sepenuhnya ke <strong>Buku 16</strong> (<em>Fungsi Pembangkit untuk Penghitungan</em>).</p>

<details>
<summary><h2>Daftar Bab Buku 15</h2></summary>
<p><strong>Catatan:</strong> Ringkasan peta 18 bab (92 subbab) yang membangun kompetensi penyelesaian rekursi non-homogen dari identifikasi struktur hingga kajian kasus terpadu.</p>
<ul>
  <li><strong>Bab 1:</strong> Bentuk Rekursi Linear Non-Homogen (5 subbab)</li>
  <li><strong>Bab 2:</strong> Struktur Solusi Umum: Homogen dan Khusus (5 subbab)</li>
  <li><strong>Bab 3:</strong> Metode Tebakan (Koefisien Tak Tentu) untuk Suku Konstanta (5 subbab)</li>
  <li><strong>Bab 4:</strong> Suku Tambahan Berbentuk Eksponensial (c · sⁿ) (5 subbab)</li>
  <li><strong>Bab 5:</strong> Suku Tambahan Berbentuk Polinom (Pₖ(n)) (5 subbab)</li>
  <li><strong>Bab 6:</strong> Kasus Resonansi / Tebakan Bertabrakan dengan Akar Karakteristik (6 subbab)</li>
  <li><strong>Bab 7:</strong> Prinsip Superposisi untuk Suku Tambahan Gabungan (5 subbab)</li>
  <li><strong>Bab 8:</strong> Menerapkan Satu dan Dua Kondisi Awal (5 subbab)</li>
  <li><strong>Bab 9:</strong> Memverifikasi Solusi Total dengan Substitusi &amp; Induksi (5 subbab)</li>
  <li><strong>Bab 10:</strong> Tabel Panduan Bentuk Tebakan &amp; Pengali Resonansi (6 subbab)</li>
  <li><strong>Bab 11:</strong> Klinik Kesalahan Umum Rekursi Non-Homogen (5 subbab)</li>
  <li><strong>Bab 12:</strong> Latihan Terbimbing Tebakan Solusi Khusus (5 subbab)</li>
  <li><strong>Bab 13:</strong> Latihan Terbimbing Penerapan Kondisi Awal (5 subbab)</li>
  <li><strong>Bab 14:</strong> Pemodelan Utang, Tabungan, dan Cicilan Bertingkat (5 subbab)</li>
  <li><strong>Bab 15:</strong> Membandingkan Perilaku Homogen dan Non-Homogen (5 subbab)</li>
  <li><strong>Bab 16:</strong> Analisis Pertumbuhan Jangka Panjang dan Dominasi Suku (5 subbab)</li>
  <li><strong>Bab 17:</strong> Metode Substitusi Variabel dan Reduksi ke Homogen (5 subbab)</li>
  <li><strong>Bab 18:</strong> Kajian Kasus Terpadu: Jadwal Cicilan Tetap dan Menara Hanoi (5 subbab)</li>
</ul>
</details>

<details>
<summary><h2>Bab 1: Bentuk Rekursi Linear Non-Homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengidentifikasi struktur relasi rekursi linear non-homogen berkoefisien konstan dan memisahkannya dari bagian homogen serta fungsi pemaksa F(n).</p>
  <details>
  <summary><h3>A. Anatomi Relasi Rekursi Linear Non-Homogen</h3></summary>
  <p><strong>Catatan:</strong> Mengenali suku-suku aₙ₋ᵢ dan fungsi pemaksa F(n) yang tidak identik nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan bagian homogen dan suku non-homogen F(n) pada relasi rekursi linear orde satu hingga orde tinggi.</p>
  <h4>Poin bahasan</h4><p>Identifikasi koefisien konstan c₁,…,cₖ; bentuk standar aₙ = c₁aₙ₋₁ + … + cₖaₙ₋ₖ + F(n); syarat F(n) ≠ 0; contoh dari Menara Hanoi Hₙ = 2Hₙ₋₁ + 1 (Graham et al., 1994; Rosen, 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ menyatakan suku ke-n; cᵢ ∈ ℝ koefisien konstan dengan cₖ ≠ 0; k orde rekursi; F(n) fungsi pemaksa (forcing function) bergantung hanya pada n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang relasi sehingga seluruh suku memuat aₙ₋ᵢ berada di ruas kiri dan fungsi F(n) murni di ruas kanan. Periksa derajat linearitas setiap suku aₙ₋ᵢ (pangkat satu, tanpa perkalian antar-suku).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aₙ = 3aₙ₋₁ − 2aₙ₋₂ + 5·2ⁿ, diperoleh c₁ = 3, c₂ = −2, orde k = 2, dan F(n) = 5·2ⁿ. Latihan: tentukan orde, koefisien, dan F(n) untuk bₙ − 4bₙ₋₂ = n² + 3 serta cek apakah pₙ = pₙ₋₁² + 1 termasuk linear.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup identifikasi struktur linear berkoefisien konstan; penyelesaian akar karakteristik merujuk ke Buku 14 dan relasi non-linear dibahas di luar rumpun ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan fondasi klasifikasi bagi Subbab 1B (orde dan linearitas) serta Bab 2 (dekomposisi solusi umum).</p>
  <h4>Kesalahan umum</h4><p>Menganggap konstanta pengali cᵢ pada aₙ₋ᵢ sebagai suku non-homogen padahal bagian homogen tetap nol jika F(n) = 0.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi Orde, Koefisien Konstan, dan Domain Indeks</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan orde k dan batas indeks n yang membuat relasi terdefinisi dengan sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan orde rekursi dan syarat domain indeks n ≥ n₀ sebelum menyusun persamaan karakteristik maupun tebakan khusus.</p>
  <h4>Poin bahasan</h4><p>Definisi orde k dari selisih indeks terbesar; koefisien konstan versus bergantung n; domain n ≥ k untuk kondisi awal a₀,…,aₖ₋₁; rujukan Johnsonbaugh (2018, Bagian 7.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain indeks ℕ₀ = {0,1,2,…}; indeks awal n₀; kondisi awal sejumlah k nilai berurutan {a₀, a₁, …, aₖ₋₁}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung k = nₘₐₓ − nₘᵢₙ dari semua indeks suku barisan yang muncul. Pastikan relasi mulai berlaku pada n ≥ n₀ + k sehingga tidak merujuk indeks negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 5aₙ₋₁ − 6aₙ₋₂ + 4n untuk n ≥ 2 memiliki orde k = 2 dan membutuhkan tepat dua kondisi awal (mis. a₀, a₁). Latihan: tentukan domain minimal bagi cₙ = 2cₙ₋₁ + cₙ₋₃ + 7.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas solusi barisan dengan koefisien fungsi n (seperti n! atau aₙ = n·aₙ₋₁); berfokus pada kasus koefisien konstan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 1A dan menjadi syarat langsung bagi penerapan kondisi awal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan domain mulai n ≥ 1 untuk rekursi orde dua sehingga memanggil suku fiktif a₋₁.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Fungsi Pemaksa F(n) Standar</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan F(n) ke dalam kelas konstanta, polinom, eksponensial, dan gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan bentuk F(n) agar pemilihan ansatz solusi khusus pada bab berikutnya akurat.</p>
  <h4>Poin bahasan</h4><p>Empat keluarga utama F(n): konstanta c, polinom Pₘ(n) berderajat m, eksponensial c·sⁿ, dan produk Pₘ(n)·sⁿ (Rosen, 2019, Bagian 8.2); deteksi suku non-standar seperti 1/n atau n!.</p>
  <h4>Definisi &amp; notasi</h4><p>Pₘ(n) = bₘnᵐ + bₘ₋₁nᵐ⁻¹ + … + b₀ dengan bₘ ≠ 0; basis eksponensial s ∈ ℝ \ {0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan F(n) menjadi suku-suku aditif. Identifikasi derajat polinom m dan basis s pada setiap suku. Tandai suku yang tidak termasuk kelas polinomial-eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: F(n) = (2n + 1)·3ⁿ + 5 terdiri atas suku P₁(n)·3ⁿ (m = 1, s = 3) dan konstanta 5 (m = 0, s = 1). Latihan: klasifikasikan F(n) = 4ⁿ − n³ + 2 dan F(n) = n/(n+1).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode variasi parameter untuk F(n) rasional/transenden umum; kasus khusus tersebut di luar cakupan Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Bab 1 menuju Bab 3 (konstanta), Bab 4 (eksponensial), Bab 5 (polinom), dan Bab 7 (superposisi).</p>
  <h4>Kesalahan umum</h4><p>Mengira suku 5 dapat ditulis dengan basis s = 0, padahal konstanta setara dengan 5·1ⁿ (basis s = 1).</p>
  </details>
  <details>
  <summary><h3>D. Mengubah Notasi Indeks Mundur dan Maju</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan bentuk aₙ₊₂ + c₁aₙ₊₁ + c₂aₙ = F(n+2) dengan bentuk indeks mundur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggeser indeks relasi rekursi tanpa mengubah makna barisan maupun fungsi pemaksa F(n).</p>
  <h4>Poin bahasan</h4><p>Konversi dari bentuk maju (forward shift) ke bentuk mundur (backward shift); penyesuaian argumen pada F(n); verifikasi lewat dua suku numerik awal (Epp, 2020, Bagian 5.7).</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi indeks t = n + k sehingga n = t − k; kesetaraan aₙ₊ₖ ↔ aₜ dan F(n) ↔ F(t − k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi indeks tertinggi di seluruh persamaan, nyatakan sebagai t, lalu ganti setiap kemunculan n dengan t − k (termasuk di dalam fungsi pemaksa F).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ₊₂ − 5aₙ₊₁ + 6aₙ = 2ⁿ (n ≥ 0) dengan t = n + 2 menjadi aₜ − 5aₜ₋₁ + 6aₜ₋₂ = 2ᵗ⁻² = (1/4)·2ᵗ (t ≥ 2). Latihan: ubah bₙ₊₁ = 2bₙ + 3n + 1 ke indeks mundur untuk t ≥ 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup pergeseran linear indeks integer; substitusi non-linear dibahas singkat pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Memastikan konsistensi notasi sebelum menggunakan Tabel Bentuk Tebakan di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggeser indeks pada aₙ saja tetapi lupa menggeser argumen n di dalam F(n), misalnya mengubah 2ⁿ tetap menjadi 2ᵗ.</p>
  </details>
  <details>
  <summary><h3>E. Rekursi Non-Homogen dari Masalah Diskrit Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan persoalan kombinatorik dan algoritmik sederhana ke bentuk rekursi non-homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun relasi non-homogen beserta kondisi awalnya dari deskripsi masalah nyata.</p>
  <h4>Poin bahasan</h4><p>Model Menara Hanoi Hₙ = 2Hₙ₋₁ + 1 (Graham et al., 1994, Bagian 1.1); pembagian bidang oleh garis Lₙ = Lₙ₋₁ + n (Bagian 1.2); tambahan tetap pada antrean/saldo.</p>
  <h4>Definisi &amp; notasi</h4><p>Hₙ = jumlah minimum langkah untuk n cakram; Lₙ = jumlah maksimum daerah oleh n garis di bidang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisikan besaran pada kasus ke-n, pisahkan kontribusi submasalah ukuran n − 1, tambahkan kontribusi baru F(n), dan catat nilai basis (n = 0 atau n = 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Lₙ, garis ke-n memotong n − 1 garis lama sehingga menambah n daerah baru: Lₙ = Lₙ₋₁ + n dengan L₀ = 1 (menghasilkan 1, 2, 4, 7, 11,…). Latihan: susun rekursi untuk jumlah bit tambahan dalam proses salin-tempel berulang.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perumusan awal relasi non-homogen; kajian mendalam aplikasi cicilan tetap dan Menara Hanoi dituntaskan pada Bab 14 dan Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konteks masalah diskrit ke analisis formal Bab 2 hingga Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat 'tidak sejajar dan tidak berpotongan di titik yang sama' pada model Lₙ sehingga rumus menjadi tidak sah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Struktur Solusi Umum: Homogen dan Khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan teorema dekomposisi fundamental bahwa setiap solusi rekursi linear non-homogen merupakan jumlah solusi homogen terkait dan satu solusi khusus.</p>
  <details>
  <summary><h3>A. Relasi Homogen Terkait (Associated Homogeneous Relation)</h3></summary>
  <p><strong>Catatan:</strong> Membentuk relasi homogen pendamping dengan menetapkan F(n) = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan relasi homogen terkait dari sembarang rekursi linear non-homogen dan merujuk metode akarnya ke Buku 14.</p>
  <h4>Poin bahasan</h4><p>Definisi relasi homogen terkait aₙ = c₁aₙ₋₁ + … + cₖaₙ₋ₖ; peran akar karakteristik r₁,…,rₖ; ringkasan bentuk aₙ⁽ʰ⁾ untuk akar berbeda dan kembar (Rosen, 2019, Bagian 8.2).</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ⁽ʰ⁾ menyatakan solusi umum bagian homogen; r adalah akar persamaan karakteristik rᵏ − c₁rᵏ⁻¹ − … − cₖ = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan F(n) = 0, tulis persamaan karakteristik, selesaikan akarnya, dan bentuk aₙ⁽ʰ⁾ dengan k konstanta bebas α₁,…,αₖ (tanpa memasukkan kondisi awal dulu!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk aₙ = 2aₙ₋₁ + 3·4ⁿ, relasi homogen terkait adalah aₙ = 2aₙ₋₁ dengan akar r = 2 sehingga aₙ⁽ʰ⁾ = α·2ⁿ. Latihan: tentukan aₙ⁽ʰ⁾ untuk bₙ = 5bₙ₋₁ − 6bₙ₋₂ + n.</p>
  <h4>Batas Cakupan</h4><p>Penurunan lengkap akar karakteristik kompleks/derajat tiga tidak diulang di sini karena telah tuntas di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen pertama dari solusi total aₙ = aₙ⁽ʰ⁾ + aₙ⁽ᵖ⁾ pada Subbab 2B.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan kondisi awal ke dalam aₙ⁽ʰ⁾ sebelum menambahkan solusi khusus aₙ⁽ᵖ⁾.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Dekomposisi Solusi Total</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika aₙ⁽ᵖ⁾ solusi khusus dan aₙ⁽ʰ⁾ solusi homogen terkait, maka aₙ⁽ʰ⁾ + aₙ⁽ᵖ⁾ solusi umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara aljabar bahwa selisih dua solusi non-homogen selalu memenuhi relasi homogen terkait.</p>
  <h4>Poin bahasan</h4><p>Bukti linearitas operator L(aₙ) = aₙ − ∑cᵢaₙ₋ᵢ; Teorema 6 pada Rosen (2019, hlm. 549–550); makna ketunggalan setelah k kondisi awal ditetapkan (Grimaldi, 2004, Bab 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator linear L; persamaan L(aₙ) = F(n); solusi total aₙ = aₙ⁽ʰ⁾ + aₙ⁽ᵖ⁾.</p>
  <h4>Rumus &amp; prosedur</h4><p>Misalkan uₙ dan vₙ keduanya memenuhi L(uₙ) = F(n) dan L(vₙ) = F(n). Kurangkan kedua persamaan: L(uₙ − vₙ) = F(n) − F(n) = 0. Maka uₙ − vₙ adalah solusi homogen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aₙ = 2aₙ₋₁ + 1, aₙ⁽ᵖ⁾ = −1 memenuhi −1 = 2(−1) + 1. Solusi totalnya aₙ = α·2ⁿ − 1. Latihan: buktikan aₙ = 3ⁿ + 5 memenuhi aₙ = 3aₙ₋₁ − 10.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus untuk operator rekursi linear; tidak berlaku jika terdapat suku aₙ₋₁² atau perkalian aₙ₋₁aₙ₋₂.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar teoretis seluruh strategi tebakan pada Bab 3–6 dan penerapan kondisi awal di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira ada satu 'solusi khusus' tunggal; padahal aₙ⁽ᵖ⁾ + c·aₙ⁽ʰ⁾ juga merupakan solusi khusus yang sah.</p>
  </details>
  <details>
  <summary><h3>C. Menguji Kandidat Solusi Khusus Secara Langsung</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi apakah barisan eksplisit memenuhi persamaan non-homogen tanpa peduli kondisi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa keabsahan kandidat aₙ⁽ᵖ⁾ melalui substitusi aljabar kedua ruas.</p>
  <h4>Poin bahasan</h4><p>Langkah substitusi ke ruas kiri dan kanan; penyamaan koefisien suku sejenis; perbedaan syarat solusi khusus vs solusi total (Epp, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>LHS = aₙ⁽ᵖ⁾ − ∑cᵢaₙ₋ᵢ⁽ᵖ⁾; RHS = F(n); identitas wajib berlaku untuk seluruh n ≥ n₀ + k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti setiap aₙ₋ᵢ pada relasi dengan rumus kandidat aₙ₋ᵢ⁽ᵖ⁾. Sederhanakan ruas kiri dan bandingkan identik dengan F(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji aₙ⁽ᵖ⁾ = 2n pada aₙ − aₙ₋₁ = 2: LHS = 2n − 2(n−1) = 2 = RHS (sah!). Uji pada aₙ = 2aₙ₋₁ + 2: LHS = 2n − 4(n−1) = 4 − 2n ≠ 2 (gagal!). Latihan: uji bₙ⁽ᵖ⁾ = n + 3 pada bₙ = 2bₙ₋₁ − n − 2.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi induksi penuh terhadap kondisi awal dibahas khusus pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk mengoreksi hasil tebakan sebelum memproses kondisi awal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa kandidat solusi khusus hanya pada n = 0 atau n = 1 lalu menyimpulkan sah untuk semua n.</p>
  </details>
  <details>
  <summary><h3>D. Kebebasan Memilih Konstanta Setelah Solusi Khusus Ditemukan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa konstanta bebas αᵢ harus dibiarkan sampai tahap akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjaga parameter α₁,…,αₖ hingga solusi total tersusun lengkap dan siap menerima kondisi awal.</p>
  <h4>Poin bahasan</h4><p>Konsep ruang solusi afin (aₙ⁽ᵖ⁾ + ruang homogen); peran k derajat kebebasan; akibat kesalahan penetapan dini αᵢ (Grimaldi, 2004).</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan solusi = {aₙ⁽ᵖ⁾ + ∑αᵢuᵢ(n) : αᵢ ∈ ℝ}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan simbol α₁,…,αₖ pada aₙ⁽ʰ⁾, temukan konstanta A, B, … khusus milik aₙ⁽ᵖ⁾ dari persamaan rekursi, baru selesaikan sistem linear untuk αᵢ dari kondisi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Hₙ = 2Hₙ₋₁ + 1 dengan H₀ = 0, aₙ⁽ʰ⁾ = α·2ⁿ dan aₙ⁽ᵖ⁾ = −1. Total Hₙ = α·2ⁿ − 1. Substitusi H₀ = 0 ⇒ α − 1 = 0 ⇒ α = 1, sehingga Hₙ = 2ⁿ − 1 (Graham et al., 1994). Latihan: selesaikan ulang untuk H₀ = 3.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian sistem linear 2×2 dan 3×3 secara teknis dirinci di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman alur kerja baku yang mencegah kesalahan klasik pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghitung α = 0 dari H₀ = 0 pada Hₙ⁽ʰ⁾ = α·2ⁿ, lalu mendapatkan Hₙ = −1 yang jelas salah.</p>
  </details>
  <details>
  <summary><h3>E. Peta Alur Penyelesaian Lima Langkah</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur standar dari identifikasi F(n) hingga verifikasi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan lima langkah terstruktur dalam menyelesaikan relasi rekursi linear non-homogen apa pun dalam cakupan buku.</p>
  <h4>Poin bahasan</h4><p>Lima langkah Rosen (2019): (1) cari aₙ⁽ʰ⁾, (2) tentukan bentuk tebakan aₙ⁽ᵖ⁾, (3) substitusi untuk konstanta tebakan, (4) bentuk aₙ = aₙ⁽ʰ⁾ + aₙ⁽ᵖ⁾ &amp; terapkan kondisi awal, (5) verifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan wajib: L1 → L2 → L3 → L4 → L5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis setiap langkah pada baris terpisah dan tandai statusnya. Jangan pernah melompat dari L1 langsung ke penerapan kondisi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: demonstrasi cepat 5 langkah pada aₙ = 3aₙ₋₁ + 4, a₀ = 2 ⇒ aₙ⁽ʰ⁾ = α·3ⁿ; aₙ⁽ᵖ⁾ = A = 3A + 4 ⇒ A = −2; aₙ = α·3ⁿ − 2; a₀ = 2 ⇒ α = 4; cek n = 1: 4·3 − 2 = 10 = 3(2) + 4. Latihan: susun kerangka 5 langkah untuk bₙ = 4bₙ₋₁ − 3bₙ₋₂ + 2ⁿ.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai peta jalan; rincian tiap langkah diperdalam pada Bab 3 hingga Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan mengantarkan langsung ke Bab 3 (tebakan konstanta).</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan konstanta α milik homogen di dalam perhitungan koefisien A, B milik solusi khusus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Metode Tebakan (Koefisien Tak Tentu) untuk Suku Konstanta</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kasus paling sederhana dari fungsi pemaksa, yaitu F(n) = c konstan, beserta kondisi ketika r = 1 menjadi akar karakteristik.</p>
  <details>
  <summary><h3>A. Intuisi Tebakan Konstanta aₙ⁽ᵖ⁾ = A</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa suku pemaksa konstan menghasilkan kandidat solusi khusus konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara aljabar kapan tebakan aₙ⁽ᵖ⁾ = A berhasil memberikan nilai A unik.</p>
  <h4>Poin bahasan</h4><p>Substitusi A ke aₙ = c₁aₙ₋₁ + … + cₖaₙ₋ₖ + c; syarat ∑cᵢ ≠ 1; kasus titik tetap (equilibrium) barisan (Rosen, 2019; Grimaldi, 2004).</p>
  <h4>Definisi &amp; notasi</h4><p>F(n) = c (konstan ≠ 0); tebakan awal aₙ⁽ᵖ⁾ = A; syarat non-resonansi 1 − ∑cᵢ ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi aₙ⁽ᵖ⁾ = A untuk semua indeks sehingga A(1 − ∑cᵢ) = c. Jika penyebut tidak nol, diperoleh A = c / (1 − ∑cᵢ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aₙ = 5aₙ₋₁ − 6aₙ₋₂ + 4, ∑cᵢ = 5 − 6 = −1 ≠ 1. Substitusi A = 5A − 6A + 4 ⇒ 2A = 4 ⇒ A = 2. Latihan: cari A untuk bₙ = 0,5bₙ₋₁ + 30 dan tafsirkan sebagai titik setimbang.</p>
  <h4>Batas Cakupan</h4><p>Kasus khusus ketika ∑cᵢ = 1 (akar r = 1) dibahas tuntas pada Subbab 3B dan Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik masuk sebelum generalisasi ke eksponensial (Bab 4) dan polinom (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan tebakan A = c langsung menjadi solusi khusus tanpa membagi dengan (1 − ∑cᵢ).</p>
  </details>
  <details>
  <summary><h3>B. Saat ∑cᵢ = 1: Modifikasi Tebakan menjadi An</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kegagalan persamaan 0·A = c ketika r = 1 merupakan akar karakteristik sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaikkan tebakan dari A menjadi An saat ∑cᵢ = 1 dan menghitung koefisien A.</p>
  <h4>Poin bahasan</h4><p>Hubungan ∑cᵢ = 1 dengan P(1) = 0 pada persamaan karakteristik; substitusi aₙ⁽ᵖ⁾ = An; contoh deret aritmetika aₙ = aₙ₋₁ + d (Epp, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Tebakan termodifikasi aₙ⁽ᵖ⁾ = An; multiplisitas akar r = 1 adalah m = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah P(1) = 1 − ∑cᵢ = 0. Jika ya (dan r = 1 bukan akar kembar), ganti tebakan menjadi An. Substitusi ke relasi sehingga suku n saling meniadakan dan selesaikan untuk A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = aₙ₋₁ + 7 mempunyai c₁ = 1 (akar r = 1). Tebakan A gagal (A = A + 7). Ganti ke aₙ⁽ᵖ⁾ = An ⇒ An = A(n−1) + 7 ⇒ A = 7, sehingga aₙ⁽ᵖ⁾ = 7n. Latihan: cari aₙ⁽ᵖ⁾ untuk bₙ = 2bₙ₋₁ − bₙ₋₂ + 6 (cek apakah An cukup atau perlu An²!).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan umum multiplisitas akar m ≥ 2 disajikan lengkap pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kasus konstanta dengan fenomena resonansi yang kelak diperluas pada Bab 4–6.</p>
  <h4>Kesalahan umum</h4><p>Tetap memaksa tebakan A saat muncul kontradiksi 0 = c, lalu mengira relasi tidak memiliki solusi.</p>
  </details>
  <details>
  <summary><h3>C. Solusi Lengkap Orde Satu dengan Konstanta: aₙ = raₙ₋₁ + c</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup langsung untuk rekursi linear orde satu dengan suku tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan memakai rumus tertutup untuk kasus r ≠ 1 maupun r = 1.</p>
  <h4>Poin bahasan</h4><p>Bentuk tertutup deret geometri bergeser; hubungan dengan iterasi/unrolling (Graham et al., 1994, Bagian 1.1); interpretasi r = 1 sebagai deret aritmetika.</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ = raₙ₋₁ + c dengan nilai awal a₀; solusi r ≠ 1: aₙ = (a₀ − c/(1−r))rⁿ + c/(1−r); solusi r = 1: aₙ = a₀ + cn.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk r ≠ 1, tentukan A = c/(1−r), susun aₙ = αrⁿ + A, lalu hitung α = a₀ − A. Untuk r = 1, langsung gunakan aₙ = a₀ + cn.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saldo tabung Mₙ = 1,05Mₙ₋₁ + 100 dengan M₀ = 0. Diperoleh A = 100/(1−1,05) = −2000, sehingga Mₙ = 2000(1,05ⁿ − 1). Cek M₁ = 100, M₂ = 205. Latihan: hitung M₃ dan bandingkan dengan iterasi langsung.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan finansial cicilan dan bunga majemuk bertingkat diperluas pada Bab 14 dan Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyediakan rumus praktis yang menjadi tolok ukur verifikasi metode umum di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada penyebut (1 − r) sehingga memperoleh A = +2000 dan saldo bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>D. Rekursi Orde Dua dengan Suku Pemaksa Konstanta</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua konstanta bebas α₁, α₂ dengan solusi khusus konstan A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan rekursi orde dua non-homogen dengan F(n) = c dari awal hingga verifikasi.</p>
  <h4>Poin bahasan</h4><p>Bentuk homogen dua akar real berbeda atau kembar; pencarian A tunggal; sistem linear 2×2 untuk α₁, α₂ (Johnsonbaugh, 2018, Bagian 7.2).</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ = c₁aₙ₋₁ + c₂aₙ₋₂ + c; syarat akar non-resonansi c₁ + c₂ ≠ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung akar r₁, r₂ dari r² − c₁r − c₂ = 0; cari A = c/(1 − c₁ − c₂); tulis solusi total aₙ = α₁r₁ⁿ + α₂r₂ⁿ + A; masukkan a₀ dan a₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 3aₙ₋₁ − 2aₙ₋₂ + 2, a₀ = 1, a₁ = 4. Akar r = 1 dan r = 2! Karena r = 1 akar, pakai An: An = 3A(n−1) − 2A(n−2) + 2 ⇒ 0 = A + 2 ⇒ A = −2, jadi aₙ⁽ᵖ⁾ = −2n. Total aₙ = α₁ + α₂·2ⁿ − 2n; masukkan a₀=1, a₁=4 ⇒ α₁+α₂=1, α₁+2α₂=6 ⇒ α₂=5, α₁=−4. Latihan: cek a₂ = 3(4)−2(1)+2 = 12.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada F(n) konstan; kombinasi suku lain dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan integrasi dua kondisi awal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyadari salah satu akar adalah 1 pada faktorisasi (r−1)(r−2) = 0 sehingga memakai tebakan A biasa.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Cek Cepat &amp; Latihan Soal Konstanta</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan prosedur diagnostik 3 detik untuk F(n) = c sebelum menghitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara A, An, atau An² untuk setiap F(n) = c berdasarkan multiplisitas r = 1.</p>
  <h4>Poin bahasan</h4><p>Uji cepat substitusi r = 1 pada polinomial karakteristik P(r) dan turunannya P′(r) untuk mengecek multiplisitas akar 1. (Rujukan: Rosen, 2019; Epp, 2020.)</p>
  <h4>Definisi &amp; notasi</h4><p>P(1) = 1 − ∑cᵢ; jika P(1) ≠ 0 ⇒ m = 0 (pakai A); jika P(1) = 0 dan P′(1) ≠ 0 ⇒ m = 1 (pakai An); jika keduanya 0 ⇒ m = 2 (pakai An²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai P(1) lebih dulu. Bila nol, diferensialkan P(r) secara aljabar lalu evaluasi P′(1) untuk mengetahui pangkat faktor pengali n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aₙ = 2aₙ₋₁ − aₙ₋₂ + 6, P(r) = (r−1)² ⇒ P(1) = 0 dan P′(1) = 0 ⇒ multiplisitas m = 2, pakai aₙ⁽ᵖ⁾ = An². Substitusi memberi 2A = 6 ⇒ A = 3, sehingga aₙ⁽ᵖ⁾ = 3n². Latihan: selesaikan dengan a₀ = 0, a₁ = 3.</p>
  <h4>Batas Cakupan</h4><p>Generalisasi uji multiplisitas untuk basis s sembarang dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan F(n) konstan dan beralih ke suku eksponensial di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tebakan An untuk P(r) = (r−1)² sehingga kedua ruas kehilangan seluruh suku A.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Suku Tambahan Berbentuk Eksponensial (c · sⁿ)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas metode koefisien tak tentu ke fungsi pemaksa eksponensial murni F(n) = c·sⁿ dengan membedakan kasus s bukan akar karakteristik dan s sebagai akar.</p>
  <details>
  <summary><h3>A. Tebakan Eksponensial Standar aₙ⁽ᵖ⁾ = A·sⁿ</h3></summary>
  <p><strong>Catatan:</strong> Menyusun solusi khusus eksponensial ketika basis s tidak berimpit dengan akar karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mensubstitusikan A·sⁿ, membagi faktor umum sⁿ⁻ᵏ, dan menentukan nilai A secara tepat.</p>
  <h4>Poin bahasan</h4><p>Mekanisme eliminasi faktor sⁿ; hubungan langsung dengan nilai polinomial karakteristik P(s); rujukan Rosen (2019, Teorema 6 Bagian 8.2).</p>
  <h4>Definisi &amp; notasi</h4><p>F(n) = c·sⁿ (c ≠ 0, s ≠ 0); tebakan aₙ⁽ᵖ⁾ = A·sⁿ; syarat P(s) = sᵏ − c₁sᵏ⁻¹ − … − cₖ ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi aₙ⁽ᵖ⁾ = A·sⁿ, keluarkan faktor A·sⁿ⁻ᵏ dari ruas kiri sehingga A·sⁿ⁻ᵏ·P(s) = c·sⁿ, lalu bagi kedua ruas dengan sⁿ⁻ᵏ untuk memperoleh A = (c·sᵏ)/P(s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 3aₙ₋₁ + 4·2ⁿ. Di sini s = 2, P(r) = r − 3, P(2) = −1 ≠ 0. Substitusi A·2ⁿ = 3A·2ⁿ⁻¹ + 4·2ⁿ ⇒ bagi 2ⁿ⁻¹: 2A = 3A + 8 ⇒ A = −8, jadi aₙ⁽ᵖ⁾ = −8·2ⁿ. Latihan: cek rumus A = (4·2)/(−1) = −8 dan cari solusi untuk a₀ = 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus resonansi s merupakan akar (lihat Subbab 4C dan Bab 6); hanya basis s riil tak nol.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari konstanta (s = 1) di Bab 3 ke produk polinom-eksponensial di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor sᵏ pada pembilang ketika membagi persamaan dengan sⁿ⁻ᵏ, sehingga salah menulis A = c/P(s).</p>
  </details>
  <details>
  <summary><h3>B. Menyederhanakan Eksponensial Bergeser (sⁿ⁺ᵈ)</h3></summary>
  <p><strong>Catatan:</strong> Menormalkan fungsi pemaksa seperti 3ⁿ⁺² atau 2·5ⁿ⁻¹ ke bentuk standar c·sⁿ sebelum menebak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan ulang eksponensial bergeser menjadi kelipatan konstan dari sⁿ.</p>
  <h4>Poin bahasan</h4><p>Aturan pangkat sⁿ⁺ᵈ = sᵈ·sⁿ; pencegahan kesalahan konstanta skala; contoh dengan d positif maupun negatif. (Rujukan: Rosen, 2019; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>c₀·sⁿ⁺ᵈ = (c₀·sᵈ)·sⁿ dengan konstanta efektif c = c₀·sᵈ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah pangkat terlebih dahulu sebelum melakukan substitusi tebakan. Pastikan seluruh suku eksponensial berada pada pangkat n yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: F(n) = 3·2ⁿ⁺² = 12·2ⁿ sehingga c = 12, s = 2. Untuk F(n) = 5ⁿ⁻¹ = (1/5)·5ⁿ, diperoleh c = 1/5, s = 5. Latihan: selesaikan aₙ = 4aₙ₋₁ + 3ⁿ⁺¹ dengan a₀ = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas eksponensial berbasis kompleks seperti e^{iθn}.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 4A agar mahasiswa tidak terjebak notasi pergeseran dari soal.</p>
  <h4>Kesalahan umum</h4><p>Menebak A·2ⁿ⁺² tetapi saat substitusi di aₙ₋₁ justru menurunkan pangkatnya menjadi A·2ⁿ⁺¹ secara tidak konsisten.</p>
  </details>
  <details>
  <summary><h3>C. Saat Basis s Sama dengan Akar Karakteristik Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan faktor pengali n (A·n·sⁿ) saat P(s) = 0 dengan multiplisitas satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi tabrakan s = rᵢ dan menemukan koefisien A melalui peniadaan suku n·sⁿ.</p>
  <h4>Poin bahasan</h4><p>Bukti singkat mengapa A·sⁿ lenyap saat P(s) = 0; cara merapikan suku (n − i)·sⁿ⁻ⁱ menjadi n·sⁿ⁻ⁱ − i·sⁿ⁻ⁱ (Grimaldi, 2004, Bab 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Tebakan termodifikasi aₙ⁽ᵖ⁾ = A·n·sⁿ saat P(s) = 0 dan P′(s) ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti tebakan menjadi A·n·sⁿ. Substitusi ke relasi, bagi kedua ruas dengan sⁿ⁻ᵏ, kumpulkan koefisien n (yang otomatis nol karena P(s) = 0), lalu selesaikan suku sisa konstan untuk A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 2aₙ₋₁ + 3·2ⁿ. Akar r = 2 = s! Pakai A·n·2ⁿ: An·2ⁿ = 2A(n−1)·2ⁿ⁻¹ + 3·2ⁿ ⇒ bagi 2ⁿ: An = A(n−1) + 3 ⇒ A = 3, sehingga aₙ⁽ᵖ⁾ = 3n·2ⁿ. Latihan: tentukan solusi total jika a₀ = 5 dan cek a₁, a₂.</p>
  <h4>Batas Cakupan</h4><p>Multiplisitas m ≥ 2 diperdalam bersama polinom pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung kasus resonansi s = 1 di Subbab 3B dengan s umum.</p>
  <h4>Kesalahan umum</h4><p>Memakai tebakan A·n·2ⁿ tetapi salah menuliskan aₙ₋₁⁽ᵖ⁾ = A·n·2ⁿ⁻¹ (lupa mengganti n menjadi n−1 di faktor linier).</p>
  </details>
  <details>
  <summary><h3>D. Basis Eksponensial Negatif dan Pecahan</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus F(n) = c·(−2)ⁿ atau c·(1/2)ⁿ dengan teliti terhadap tanda minus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjaga ketelitian tanda aljabar ketika basis s bernilai negatif atau rasional pecahan.</p>
  <h4>Poin bahasan</h4><p>Perilaku berganti tanda (oscillating) akibat (−1)ⁿ; aritmetika pecahan saat membagi oleh sⁿ⁻ᵏ (Johnsonbaugh, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>s &lt; 0 menyebabkan (−s)ⁿ = (−1)ⁿ|s|ⁿ; 0 &lt; |s| &lt; 1 menyebabkan suku pemaksa meluruh menuju nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis basis negatif selalu dalam tanda kurung: (−2)ⁿ, bukan −2ⁿ! Lakukan penyederhanaan rasio sⁿ/sⁿ⁻¹ = s termasuk tanda negatifnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 3aₙ₋₁ + 5·(−2)ⁿ. Bagi (−2)ⁿ⁻¹: (−2)A = 3A + 5(−2) ⇒ −5A = −10 ⇒ A = 2, sehingga aₙ⁽ᵖ⁾ = 2(−2)ⁿ. Latihan: selesaikan bₙ = 2bₙ₋₁ + (1/2)ⁿ dengan b₀ = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup basis s = 0 (kasus trivial di mana F(n) = 0 untuk n ≥ 1).</p>
  <h4>Keterkaitan</h4><p>Memperluas variasi hitungan sebelum analisis pertumbuhan asimtotik pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menulis (−2)ⁿ sebagai −2ⁿ saat mensubstitusi sehingga salah mendapatkan faktor −2 dari (−2)ⁿ/(−2)ⁿ⁻¹.</p>
  </details>
  <details>
  <summary><h3>E. Rekursi Orde Dua dengan Suku Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua akar karakteristik dengan F(n) = c·sⁿ beserta kondisi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan relasi orde dua non-homogen dengan suku eksponensial, baik resonan maupun non-resonan.</p>
  <h4>Poin bahasan</h4><p>Pembandingan kasus non-resonan (P(s) ≠ 0) vs resonan sederhana (P(s) = 0); penyelesaian sistem dua persamaan untuk α₁, α₂ (Rosen, 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ = c₁aₙ₋₁ + c₂aₙ₋₂ + c·sⁿ; P(r) = r² − c₁r − c₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan akar r₁, r₂; periksa apakah s ∈ {r₁, r₂}; pilih A·sⁿ atau A·n·sⁿ (atau A·n²·sⁿ); cari A; lalu hitung α₁, α₂ dari a₀, a₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 5aₙ₋₁ − 6aₙ₋₂ + 2·4ⁿ, a₀ = 1, a₁ = 5. Akar 2, 3 (4 bukan akar). P(4) = 16−20+6 = 2. A = (2·16)/2 = 16 ⇒ aₙ⁽ᵖ⁾ = 16·4ⁿ. Total aₙ = α₁·2ⁿ + α₂·3ⁿ + 16·4ⁿ. Latihan: cari α₁, α₂ dan verifikasi a₂.</p>
  <h4>Batas Cakupan</h4><p>Suku eksponensial dikalikan polinom (seperti n·2ⁿ) ditunda ke Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keterkaitan langsung ke metode koefisien tak tentu penuh pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi sⁿ⁻² ketika mensubstitusi ke suku aₙ₋₂ sehingga salah rasio 4 vs 16.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Suku Tambahan Berbentuk Polinom (Pₖ(n))</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyusunan ansatz polinom lengkap beserta bentuk produk polinom dan eksponensial (nᵐ·sⁿ).</p>
  <details>
  <summary><h3>A. Aturan Emas: Gunakan Polinom Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa F(n) = n² tidak boleh ditebak dengan A·n² saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis tebakan polinom lengkap berderajat m meskipun suku-suku berderajat rendah pada F(n) bernilai nol.</p>
  <h4>Poin bahasan</h4><p>Munculnya suku n−1, n−2 saat menggeser indeks aₙ₋₁⁽ᵖ⁾; contoh kegagalan tebakan tak lengkap A·n²; rujukan Rosen (2019) dan Grimaldi (2004).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk F(n) = bₘnᵐ + … + b₀, tebakan non-resonan wajib aₙ⁽ᵖ⁾ = Aₘnᵐ + Aₘ₋₁nᵐ⁻¹ + … + A₁n + A₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan derajat tertinggi m dari F(n). Masukkan seluruh pangkat n dari nᵐ turun ke n⁰ dengan koefisien tak tentu masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aₙ = 2aₙ₋₁ + n, tebakan wajib A₁n + A₀ (bukan A₁n saja!). Substitusi: A₁n + A₀ = 2A₁(n−1) + 2A₀ + n ⇒ (A₁+1)n + (A₀−2A₁) = 0 ⇒ A₁ = −1, A₀ = −2, jadi aₙ⁽ᵖ⁾ = −n − 2. Latihan: cek n = 1, 2.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada polinom non-resonan (r = 1 bukan akar); jika r = 1 akar, gunakan Bab 6.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pola koefisien tak tentu dari Bab 3 dan 4 menuju bentuk lengkap Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Hanya menebak A·n karena suku konstan F(n) nol, sehingga persamaan tidak konsisten untuk suku konstan.</p>
  </details>
  <details>
  <summary><h3>B. Menyamakan Koefisien Berdasarkan Pangkat n</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan sistem segitiga atas untuk koefisien Aₘ, Aₘ₋₁, …, A₀ secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel koefisien per pangkat n dan menyelesaikannya dari derajat tertinggi ke terendah.</p>
  <h4>Poin bahasan</h4><p>Metode penyamaan koefisien polinom identik; struktur segitiga atas yang selalu mudah diselesaikan mundur (back-substitution). (Rujukan: Rosen, 2019; Epp, 2020.)</p>
  <h4>Definisi &amp; notasi</h4><p>Kesamaan dua polinom ∑pⱼnʲ ≡ ∑qⱼnʲ ⇔ pⱼ = qⱼ untuk seluruh j = 0, 1, …, m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansi seluruh (n − i)ʲ memakai teorema binomial. Kelompokkan menurut pangkat nᵐ, nᵐ⁻¹, …, n⁰, samakan dengan koefisien di F(n), lalu selesaikan mulai dari Aₘ turun ke A₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 3aₙ₋₁ + n². Tebakan A₂n² + A₁n + A₀. Koefisien n²: A₂ = 3A₂ + 1 ⇒ A₂ = −1/2. Koefisien n¹: A₁ = 3(−2A₂ + A₁) ⇒ A₁ = −3/2. Koefisien n⁰: A₀ = 3(A₂ − A₁ + A₀) ⇒ A₀ = −3/2. Latihan: verifikasi aₙ⁽ᵖ⁾ = −½n² − ³⁄₂n − ³⁄₂.</p>
  <h4>Batas Cakupan</h4><p>Untuk derajat tinggi m ≥ 4, disarankan verifikasi komputasional atau metode fungsi pembangkit (Buku 16).</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan Subbab 5A agar tahan terhadap kesalahan aljabar.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda saat mengekspansi (n − 1)² = n² − 2n + 1 atau lupa mengalikan koefisien 3 pada semua suku.</p>
  </details>
  <details>
  <summary><h3>C. Produk Polinom dan Eksponensial: Pₘ(n) · sⁿ</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ansatz gabungan (Aₘnᵐ + … + A₀)·sⁿ untuk F(n) = Pₘ(n)·sⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menangani fungsi pemaksa campuran seperti (n + 1)·2ⁿ atau n²·3ⁿ secara tepat.</p>
  <h4>Poin bahasan</h4><p>Teorema 6 Rosen (2019, hlm. 549); cara meniadakan sⁿ⁻ᵏ terlebih dahulu sehingga masalah menyusut menjadi perbandingan polinom biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>F(n) = Pₘ(n)·sⁿ; tebakan non-resonan (Aₘnᵐ + … + A₀)·sⁿ; syarat P(s) ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis tebakan lengkap dikalikan sⁿ. Substitusi ke rekursi, langsung bagi seluruh persamaan dengan sⁿ⁻ᵏ, ekspansi polinom, dan samakan koefisien per pangkat n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 2aₙ₋₁ + n·3ⁿ. Tebakan (A₁n + A₀)·3ⁿ. Bagi 3ⁿ⁻¹: 3(A₁n + A₀) = 2(A₁(n−1) + A₀) + 3n ⇒ A₁n + (A₀ + 2A₁) = 3n ⇒ A₁ = 3, A₀ = −6. Jadi aₙ⁽ᵖ⁾ = (3n − 6)·3ⁿ. Latihan: selesaikan dengan a₀ = 0.</p>
  <h4>Batas Cakupan</h4><p>Jika P(s) = 0, wajib dikalikan faktor nᵐ⁺ʳᵉˢ pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menyatukan keahlian Bab 4 (eksponensial) dan Bab 5A–B (polinom).</p>
  <h4>Kesalahan umum</h4><p>Tidak membagi sⁿ⁻¹ terlebih dahulu sehingga terjebak dalam manipulasi pangkat yang berantakan.</p>
  </details>
  <details>
  <summary><h3>D. Kasus Polinom ketika r = 1 adalah Akar Karakteristik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran derajat dari A₁n + A₀ menjadi n(A₁n + A₀) = A₁n² + A₀n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan rekursi penjumlahan suku seperti Lₙ = Lₙ₋₁ + n menggunakan metode tebakan polinom.</p>
  <h4>Poin bahasan</h4><p>Kasus garis pembagi bidang Lₙ = Lₙ₋₁ + n (Graham et al., 1994, Bagian 1.2); peniadaan suku derajat tertinggi yang membuat derajat efektif naik satu.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika P(1) = 0 (multiplisitas m = 1) dan F(n) = P_d(n), tebakan naik menjadi n·(A_d·nᵈ + … + A₀).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji r = 1 di persamaan karakteristik. Bila merupakan akar tunggal, kalikan tebakan polinom lengkap dengan n (suku konstan bebas boleh diserap ke α₁ milik r = 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lₙ = Lₙ₋₁ + n, L₀ = 1. Akar r = 1! Tebakan n(A₁n + A₀) = A₁n² + A₀n. Substitusi: [A₁n²+A₀n] − [A₁(n−1)²+A₀(n−1)] = 2A₁n + (A₀−A₁) = n ⇒ A₁ = 1/2, A₀ = 1/2. Total Lₙ = α + ½n² + ½n; L₀ = 1 ⇒ α = 1 ⇒ Lₙ = n(n+1)/2 + 1. Latihan: cek L₁..L₄.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan umum resonansi multiplisitas tinggi berada di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Memberi bukti tuntas bagi rumus deret kuadratik/segitiga yang telah dimodelkan di Subbab 1E.</p>
  <h4>Kesalahan umum</h4><p>Tetap memasukkan suku konstan C pada tebakan saat r = 1 sehingga muncul persamaan 0·C = 0 yang membingungkan.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Efisiensi untuk Polinom Derajat Tiga</h3></summary>
  <p><strong>Catatan:</strong> Menata perhitungan derajat tiga dengan tabel koefisien agar minim kesalahan tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien tebakan derajat tiga secara rapi dan cepat diverifikasi.</p>
  <h4>Poin bahasan</h4><p>Format tabel koefisien n³, n², n¹, n⁰; penggunaan ekspansi binomial (n−1)³, (n−2)³; pemeriksaan dengan nilai uji n = 0, 1, 2 (Epp, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>F(n) = P₃(n) dengan tebakan A₃n³ + A₂n² + A₁n + A₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis baris untuk setiap pangkat n³, n², n¹, n⁰. Isi kontribusi koefisien dari setiap suku aₙ₋ᵢ, jumlahkan vertikal, samakan dengan F(n), selesaikan berurutan dari A₃ ke A₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aₙ − 2aₙ₋₁ = n³, tabel langsung menunjukkan A₃ = −1, lalu koefisien n² memberi A₂ = −6, dst. Latihan: lengkapi A₁ dan A₀ lalu uji nilai pada a₁, a₂, a₃.</p>
  <h4>Batas Cakupan</h4><p>Untuk derajat ≥ 4, direkomendasikan memakai perangkat lunak aljabar atau fungsi pembangkit.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan fondasi bagi Bab 6 (Resonansi Umum).</p>
  <h4>Kesalahan umum</h4><p>Melakukan ekspansi binomial dalam kepala tanpa tabel sehingga terlewat koefisien −3 atau +3 pada (n−1)³.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kasus Resonansi / Tebakan Bertabrakan dengan Akar Karakteristik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara sistematis Teorema Pengali Resonansi nᵐ untuk setiap tabrakan antara basis s pada F(n) dan akar karakteristik ber-multiplisitas m.</p>
  <details>
  <summary><h3>A. Mendeteksi Tabrakan (Resonansi) Sebelum Menebak</h3></summary>
  <p><strong>Catatan:</strong> Membangun kebiasaan memeriksa P(s) terlebih dahulu sebelum menulis ansatz apa pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi apakah basis s dari F(n) = P_d(n)·sⁿ merupakan akar karakteristik beserta multiplisitasnya.</p>
  <h4>Poin bahasan</h4><p>Definisi resonansi; evaluasi P(s) dan turunan P′(s), P″(s); multiplisitas m = 0, 1, 2, 3 (Rosen, 2019, Teorema 6 Bagian 8.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Multiplisitas m adalah bilangan bulat non-negatif terbesar sehingga (r − s)ᵐ membagi P(r).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan P(r) atau hitung P(s). Jika P(s) ≠ 0 ⇒ m = 0. Jika P(s) = 0, hitung P′(s), P″(s), … sampai menemukan turunan pertama yang tidak nol di s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: P(r) = (r − 2)²(r + 3). Untuk s = 5 ⇒ m = 0; untuk s = −3 ⇒ m = 1; untuk s = 2 ⇒ m = 2. Latihan: tentukan multiplisitas m bagi s = 1 dan s = 3 pada bₙ = 7bₙ₋₁ − 15bₙ₋₂ + 9bₙ₋₃ + F(n).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada akar real; akar kompleks dibahas terbatas di Subbab 6E.</p>
  <h4>Keterkaitan</h4><p>Merangkum kasus resonansi khusus dari Subbab 3B, 4C, dan 5D ke dalam satu kerangka umum.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa akar utama r₁ lalu melewatkan fakta bahwa s sama dengan akar kedua r₂.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Pengali Resonansi nᵐ</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan aturan universal aₙ⁽ᵖ⁾ = nᵐ·(A_d·nᵈ + … + A₀)·sⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan bentuk tebakan yang tepat untuk setiap kombinasi derajat d dan multiplisitas m.</p>
  <h4>Poin bahasan</h4><p>Teorema lengkap Rosen (2019, hlm. 549); mengapa faktor nᵐ menjamin suku-suku pangkat rendah tidak tersedot ke dalam solusi homogen aₙ⁽ʰ⁾.</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ⁽ᵖ⁾ = nᵐ·(A_d·nᵈ + A_{d-1}·nᵈ⁻¹ + … + A₀)·sⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah m dan d diketahui, kalikan polinom lengkap berderajat d dengan nᵐ dan sⁿ. Jangan pernah mengurangi derajat polinom di dalam tanda kurung!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: P(r) = (r − 3)² dan F(n) = (2n + 5)·3ⁿ. Di sini m = 2, d = 1, s = 3. Maka tebakan wajib n²(A₁n + A₀)·3ⁿ = (A₁n³ + A₀n²)·3ⁿ. Latihan: tulis bentuk tebakan (tanpa menghitung A) untuk P(r) = (r−1)³ dan F(n) = 4n².</p>
  <h4>Batas Cakupan</h4><p>Bukti formal umum menggunakan operator pergeseran (E − s)ᵐ berada di tingkat lanjut; disajikan intuisi operasional saja.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus inti untuk Tabel Panduan di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira nᵐ hanya dikalikan pada suku tertinggi (A₁n³ + A₀) bukan pada seluruh polinom n²(A₁n + A₀).</p>
  </details>
  <details>
  <summary><h3>C. Resonansi Multiplisitas Satu (m = 1) dengan Polinom</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kasus n·(A₁n + A₀)·sⁿ secara aljabar langkah demi langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeksekusi substitusi untuk resonansi m = 1 pada F(n) = (bn + c)·sⁿ.</p>
  <h4>Poin bahasan</h4><p>Penyederhanaan suku (n − 1) dan (n − 2) setelah pembagian oleh sⁿ⁻²; contoh terhitung penuh (Grimaldi, 2004, Bab 10).</p>
  <h4>Definisi &amp; notasi</h4><p>F(n) = (bn + c)·sⁿ; r₁ = s ≠ r₂; tebakan aₙ⁽ᵖ⁾ = n(A₁n + A₀)·sⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan n(A₁n + A₀) menjadi A₁n² + A₀n. Substitusi ke relasi, bagi dengan sⁿ⁻ᵏ, amati bahwa koefisien n² otomatis hilang, lalu cari A₁ dari koefisien n¹ dan A₀ dari koefisien n⁰.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 3aₙ₋₁ − 2aₙ₋₂ + n·2ⁿ. Akar 1, 2 (s = 2, m = 1). Tebakan (A₁n² + A₀n)·2ⁿ. Bagi 2ⁿ⁻²: 4(A₁n²+A₀n) − 6(A₁(n−1)²+A₀(n−1)) + 2(A₁(n−2)²+A₀(n−2)) = 4n. Koef. n²: 4−6+2=0 (cocok!). Koef. n¹: 4A₁ = 4 ⇒ A₁ = 1. Koef. n⁰: 2A₀ + 2A₁ = 0 ⇒ A₀ = −1. Jadi aₙ⁽ᵖ⁾ = (n² − n)·2ⁿ. Latihan: cek n = 2.</p>
  <h4>Batas Cakupan</h4><p>Mengecek konsistensi: koefisien n² wajib menjadi 0 sebagai alarm verifikasi internal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 6B dengan contoh tuntas yang bebas ambiguitas.</p>
  <h4>Kesalahan umum</h4><p>Menemukan koefisien n² ≠ 0 namun tetap melanjutkan perhitungan alih-alih mengecek ulang tanda substitusi.</p>
  </details>
  <details>
  <summary><h3>D. Resonansi Multiplisitas Dua (m = 2)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kasus akar kembar r₁ = r₂ = s dengan tebakan n²·sⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan koefisien A pada relasi berakar kembar seperti aₙ = 4aₙ₋₁ − 4aₙ₋₂ + 3·2ⁿ.</p>
  <h4>Poin bahasan</h4><p>Akar kembar P(r) = (r − s)²; lenyapnya suku n² dan n¹ sekaligus; ketergantungan koefisien A pada P″(s)/2 (Johnsonbaugh, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ = 2s·aₙ₋₁ − s²·aₙ₋₂ + c·sⁿ; tebakan aₙ⁽ᵖ⁾ = A·n²·sⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi A·n²·sⁿ, bagi dengan sⁿ⁻². Gunakan identitas n² − 2(n−1)² + (n−2)² = 2 untuk memperoleh 2A = c (setelah penyesuaian s²).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 4aₙ₋₁ − 4aₙ₋₂ + 3·2ⁿ. Akar kembar r = 2 (m = 2). Tebakan A·n²·2ⁿ. Bagi 2ⁿ⁻²: 4A[n² − 2(n−1)² + (n−2)²] = 3·4 ⇒ 4A(2) = 12 ⇒ A = 3/2. Jadi aₙ⁽ᵖ⁾ = (3/2)n²·2ⁿ. Latihan: tentukan solusi total untuk a₀ = 1, a₁ = 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup resonansi multiplisitas m ≥ 4 karena jarang muncul di aplikasi diskrit pengantar.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan uji diagnostik m = 2 sebelum menerapkan kondisi awal.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengalikan dengan n (bukan n²) sehingga kedua ruas berujung 0 = 12.</p>
  </details>
  <details>
  <summary><h3>E. Catatan Khusus: Resonansi dengan Akar Tak-Riil &amp; Simetri</h3></summary>
  <p><strong>Catatan:</strong> Mengenali batasan metode tebakan real ketika basis s tak langsung terlihat sebagai akar kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kapan fungsi pemaksa osilasi (seperti cos(nπ/2)) beresonansi dengan akar kompleks ±i.</p>
  <h4>Poin bahasan</h4><p>Kaitan akar kompleks r = ±i dengan cos(nπ/2), sin(nπ/2); penggunaan faktor pengali n tanpa melompat ke kalkulus diferensial kompleks. (Rujukan: Rosen, 2019; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>r² + 1 = 0 ⇒ akar ±i; F(n) = c·cos(nπ/2) + d·sin(nπ/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah F(n) merupakan kombinasi linier dari solusi homogen terkait. Jika ya, kalikan tebakan trigonometri lengkap [A cos(nπ/2) + B sin(nπ/2)] dengan n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ + aₙ₋₂ = cos(nπ/2). Homogennya α₁ cos(nπ/2) + α₂ sin(nπ/2). Karena F(n) identik dengan komponen homogen, pakai tebakan n[A cos(nπ/2) + B sin(nπ/2)]. Latihan: sebutkan bentuk tebakan untuk bₙ + bₙ₋₂ = 5·cos(nπ/2).</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai pengenalan konseptual; pembahasan mendalam eksponensial kompleks dirujuk ke literatur lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjembatani materi akar kompleks di Buku 14 dengan teori resonansi Buku 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira F(n) = cos(nπ/2) tidak pernah bertabrakan karena tidak berbentuk c·sⁿ real.</p>
  </details>
  <details>
  <summary><h3>F. Latihan Diagnostik Cepat Pemilihan Faktor nᵐ</h3></summary>
  <p><strong>Catatan:</strong> Mengasah ketepatan pemilihan bentuk ansatz pada sepuluh kombinasi relasi tanpa menghitung koefisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan bentuk ansatz yang tepat secara instan dan akurat pada berbagai soal campuran.</p>
  <h4>Poin bahasan</h4><p>Drill klasifikasi: pisahkan identifikasi akar, nilai m, derajat d, dan penulisan ansatz murni. (Rujukan: Rosen, 2019; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>Format jawaban: (r₁, r₂, …) → (s, m, d) → bentuk aₙ⁽ᵖ⁾.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap soal, selesaikan persamaan karakteristik lebih dulu, daftar semua akarnya beserta multiplisitasnya, lalu tulis bentuk aₙ⁽ᵖ⁾.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 6aₙ₋₁ − 9aₙ₋₂ + 5n·3ⁿ → akar 3, 3 → (s=3, m=2, d=1) → n²(A₁n + A₀)·3ⁿ. Latihan: tulis ansatz untuk (i) aₙ = aₙ₋₁ + 4n², (ii) aₙ = 4aₙ₋₁ − 4aₙ₋₂ + 7·2ⁿ, (iii) aₙ = 5aₙ₋₁ − 6aₙ₋₂ + 3ⁿ.</p>
  <h4>Batas Cakupan</h4><p>Menahan diri dari menghitung nilai A, B agar fokus penuh pada ketepatan bentuk ansatz.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mempersiapkan penerapan Prinsip Superposisi di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan simbol konstanta yang sama (mis. A) untuk dua suku berbeda pada ansatz gabungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Prinsip Superposisi untuk Suku Tambahan Gabungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan dan menerapkan prinsip superposisi agar fungsi pemaksa berbentuk jumlah beberapa suku dapat diselesaikan secara terpisah lalu dijumlahkan.</p>
  <details>
  <summary><h3>A. Teorema Superposisi Linear</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa solusi untuk F₁(n) + F₂(n) adalah jumlah solusi khusus masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membagi fungsi pemaksa majemuk menjadi komponen sederhana yang independen.</p>
  <h4>Poin bahasan</h4><p>Bukti linearitas L(uₙ + vₙ) = L(uₙ) + L(vₙ) = F₁(n) + F₂(n); efisiensi perhitungan modular dibanding menebak sekaligus (Grimaldi, 2004, Bab 10; Rosen, 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika L(p₁(n)) = F₁(n) dan L(p₂(n)) = F₂(n), maka aₙ⁽ᵖ⁾ = p₁(n) + p₂(n) memenuhi L(aₙ⁽ᵖ⁾) = F₁(n) + F₂(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah F(n) menjadi suku-suku ber-basis s berbeda (atau konstanta + eksponensial). Selesaikan L(pⱼ(n)) = Fⱼ(n) satu per satu, lalu jumlahkan p₁(n) + p₂(n) + ….</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aₙ = 2aₙ₋₁ + 3ⁿ + 5, pecah menjadi F₁(n) = 3ⁿ dan F₂(n) = 5. Untuk F₁: p₁ = 3·3ⁿ. Untuk F₂: p₂ = −5. Maka aₙ⁽ᵖ⁾ = 3·3ⁿ − 5. Latihan: cek substitusi langsung keduanya bersama-sama.</p>
  <h4>Batas Cakupan</h4><p>Prinsip ini hanya sah untuk operator linear; tidak berlaku untuk relasi perkalian atau kuadrat seperti aₙ = aₙ₋₁² + F₁ + F₂.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan keterampilan Bab 3–6 untuk menangani F(n) majemuk.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan konstanta homogen α·rⁿ pada setiap komponen Fⱼ sehingga akhirnya bingung menggabungkannya.</p>
  </details>
  <details>
  <summary><h3>B. Gabungan Polinom dan Konstanta dengan Basis Sama</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan contoh seperti F(n) = n² + 3n − 7 sebagai satu paket polinom berderajat dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kapan suku-suku perlu disatukan (basis s sama) dan kapan lebih efisien dipisah.</p>
  <h4>Poin bahasan</h4><p>Suku ber-basis sama (s = 1) digabung menjadi satu ansatz polinom; perbandingan cara gabung vs pisah. (Rujukan: Rosen, 2019; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>F(n) = b₂n² + b₁n + b₀ (satu basis s = 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika beberapa suku memiliki basis eksponensial s yang sama, gabungkan polinom pengalinya ke dalam satu tebakan (A_d·nᵈ + … + A₀)·sⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk F(n) = 2n·3ⁿ + 5·3ⁿ = (2n + 5)·3ⁿ, cukup satu tebakan (A₁n + A₀)·3ⁿ. Jangan memisahkan 2n·3ⁿ dan 5·3ⁿ menjadi dua masalah terpisah! Latihan: sederhanakan F(n) = 4n² + 2ⁿ + 3 − 5n + 7·2ⁿ menjadi kelompok basis.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke deret tak hingga (dibahas pada Buku 16).</p>
  <h4>Keterkaitan</h4><p>Mencegah pekerjaan ganda saat memakai prinsip superposisi.</p>
  <h4>Kesalahan umum</h4><p>Memisahkan 2n·3ⁿ dan 5·3ⁿ sehingga menghitung koefisien konstan 3ⁿ dua kali secara mubazir.</p>
  </details>
  <details>
  <summary><h3>C. Superposisi Saat Salah Satu Suku Beresonansi</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus campuran di mana F₁(n) non-resonan sementara F₂(n) bertabrakan dengan akar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan faktor pengali nᵐ hanya pada suku yang beresonansi saja.</p>
  <h4>Poin bahasan</h4><p>Isolasi multiplisitas per suku basis sⱼ; contoh F(n) = 2ⁿ + 3ⁿ pada akar r₁ = 2, r₂ = 5 (Rosen, 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>p₁(n) memakai n^{m₁} sesuai s₁; p₂(n) memakai n^{m₂} sesuai s₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa P(sⱼ) terpisah untuk tiap komponen Fⱼ(n). Kalikan n^{mⱼ} hanya pada komponen yang P(sⱼ) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 3aₙ₋₁ − 2aₙ₋₂ + 2ⁿ + 5. Akar 1 dan 2 — keduanya beresonansi! Maka p₁ = A·n·2ⁿ dan p₂ = B·n·1ⁿ = Bn. Substitusi memberi A = 2 dan B = −5, jadi aₙ⁽ᵖ⁾ = 2n·2ⁿ − 5n. Latihan: ubah F(n) menjadi 4ⁿ + 5 dan tentukan mana yang perlu dikali n.</p>
  <h4>Batas Cakupan</h4><p>Sama sekali tidak mengalikan nᵐ ke seluruh F(n) sekaligus bila hanya sebagian suku yang resonan.</p>
  <h4>Keterkaitan</h4><p>Menjadi aplikasi langsung Teorema Resonansi Bab 6 pada kasus majemuk.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan faktor n ke suku non-resonan 4ⁿ hanya karena suku lain (konstanta 5) beresonansi dengan akar r = 1.</p>
  </details>
  <details>
  <summary><h3>D. Superposisi dengan Tanda Negatif dan Pecahan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keakuratan tanda pada F(n) = 2ⁿ − 3ⁿ + 4(−1)ⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendistribusikan tanda minus ke masing-masing sub-masalah tanpa tertukar saat menjumlahkan.</p>
  <h4>Poin bahasan</h4><p>Konvensi penulisan F₁ = 2ⁿ, F₂ = −3ⁿ, F₃ = 4(−1)ⁿ; teknik verifikasi tanda per komponen. (Rujukan: Rosen, 2019; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ⁽ᵖ⁾ = p₁(n) + p₂(n) + p₃(n) dengan tanda negatif melekat pada koefisien masing-masing Fⱼ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis tanda minus sebagai bagian dari koefisien cⱼ pada setiap Fⱼ. Saat menyusun aₙ⁽ᵖ⁾ akhir, jumlahkan seluruh hasil pⱼ apa adanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 2aₙ₋₁ + 3ⁿ − 5·4ⁿ. F₁ = +3ⁿ ⇒ p₁ = +3·3ⁿ. F₂ = −5·4ⁿ ⇒ p₂ = −10·4ⁿ (cek: −10·4ⁿ − 2(−10·4ⁿ⁻¹) = −10·4ⁿ + 5·4ⁿ = −5·4ⁿ). Total: 3·3ⁿ − 10·4ⁿ. Latihan: uji n = 1.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada ketepatan aljabar superposisi; penerapan kondisi awal dilakukan di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan siswa menghadapi soal ujian/olimpiade dengan banyak suku pemaksa bertanda selang-seling.</p>
  <h4>Kesalahan umum</h4><p>Menghitung p₂ untuk +5·4ⁿ lalu lupa mengurangkan hasilnya dari p₁.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Penggabungan Superposisi dan Verifikasi Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menguji efisiensi pemecahan F(n) menjadi 2–3 sub-masalah dengan pengecekan numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan relasi orde dua dengan tiga komponen F(n) dan mengonfirmasi hasilnya lewat n = 2.</p>
  <h4>Poin bahasan</h4><p>Prosedur cek cepat selisih LHS − RHS pada n = 2 dan n = 3 setelah menjumlahkan komponen. (Rujukan: Rosen, 2019; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ⁽ᵖ⁾(n) − c₁aₙ⁽ᵖ⁾(n−1) − c₂aₙ⁽ᵖ⁾(n−2) = F₁(n) + F₂(n) + F₃(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk masing-masing pⱼ, jumlahkan, lalu evaluasi ruas kiri pada satu nilai n konkret (tanpa perlu ekspansi ulang seluruh aljabar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 4aₙ₋₁ − 3aₙ₋₂ + 2ⁿ + 3ⁿ + 6. Diperoleh komponen 2ⁿ (non-resonan), 3ⁿ (resonan m=1), 6 (resonan m=1). Verifikasi numerik di n=2 dan n=3. Latihan: selesaikan koefisien tiap komponen dan buktikan jumlahnya sah.</p>
  <h4>Batas Cakupan</h4><p>Pengecekan satu nilai n hanya indikator cepat; bukti aljabar penuh tetap diperlukan (Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan menyerahkan hasil aₙ⁽ᵖ⁾ total ke Bab 8 (Penerapan Kondisi Awal).</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung semua koefisien untuk suku dengan basis sama atau melewatkan satu konstanta saat penjumlahan akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Menerapkan Satu dan Dua Kondisi Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik sistematis penentuan konstanta bebas αᵢ dari k kondisi awal pada solusi total aₙ = aₙ⁽ʰ⁾ + aₙ⁽ᵖ⁾.</p>
  <details>
  <summary><h3>A. Penerapan Satu Kondisi Awal (Orde Satu)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan satu parameter bebas α dari a₀ atau dari nilai bergeser seperti a₁.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung α secara tepat baik saat kondisi awal diberikan di n = 0 maupun di n = 1 atau n = 2.</p>
  <h4>Poin bahasan</h4><p>Substitusi langsung a_{n₀} ke aₙ = α·rⁿ + aₙ⁽ᵖ⁾; kasus khusus saat r = 1 atau s = r (Epp, 2020, Bagian 5.7).</p>
  <h4>Definisi &amp; notasi</h4><p>α = (a_{n₀} − a_{n₀}⁽ᵖ⁾) / r^{n₀} untuk r ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis rumus total lengkap lebih dulu. Ganti n dengan indeks kondisi awal n₀ (bukan selalu 0!), pindahkan angka a_{n₀}⁽ᵖ⁾ ke ruas kanan, lalu bagi dengan r^{n₀}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 3aₙ₋₁ + 4, diberikan a₁ = 10 (bukan a₀!). Total: aₙ = α·3ⁿ − 2. Substitusi n = 1: 3α − 2 = 10 ⇒ 3α = 12 ⇒ α = 4. Jadi aₙ = 4·3ⁿ − 2 (cek: a₀ = 2, a₁ = 10). Latihan: cari α jika diketahui a₂ = 34.</p>
  <h4>Batas Cakupan</h4><p>Untuk orde ≥ 2 dibutuhkan sistem persamaan linear (Subbab 8B–D).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan konstanta pada model orde satu Bab 14 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Selalu mengganti n = 0 secara otomatis padahal soal memberikan nilai awal a₁ atau a₂.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Linear 2×2 untuk Dua Kondisi Awal</h3></summary>
  <p><strong>Catatan:</strong> Menyusun dan menyelesaikan sistem untuk α₁, α₂ pada rekursi orde dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan sistem dua persamaan linear dari a₀ dan a₁ lalu menyelesaikannya dengan eliminasi atau substitusi.</p>
  <h4>Poin bahasan</h4><p>Bentuk matriks/SPL 2×2; penanganan kasus akar berbeda dan akar kembar; determinan matriks Vandermonde yang selalu tak nol saat r₁ ≠ r₂ (Rosen, 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>n = 0: α₁ + α₂ = a₀ − a₀⁽ᵖ⁾; n = 1: α₁r₁ + α₂r₂ = a₁ − a₁⁽ᵖ⁾ (akar berbeda).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai numerik a₀⁽ᵖ⁾ dan a₁⁽ᵖ⁾ terlebih dahulu, kurangkan dari a₀ dan a₁ di ruas kanan, baru selesaikan sistem untuk α₁ dan α₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 5aₙ₋₁ − 6aₙ₋₂ + 2·4ⁿ, a₀ = 18, a₁ = 71. Telah didapat aₙ⁽ᵖ⁾ = 16·4ⁿ. Maka a₀⁽ᵖ⁾ = 16, a₁⁽ᵖ⁾ = 64. SPL: α₁ + α₂ = 18 − 16 = 2; 2α₁ + 3α₂ = 71 − 64 = 7. Diperoleh α₁ = −1, α₂ = 3. Total: aₙ = −2ⁿ + 3·3ⁿ + 16·4ⁿ. Latihan: cek a₂ = 5(71)−6(18)+2(16).</p>
  <h4>Batas Cakupan</h4><p>Kasus akar kembar (r₁ = r₂) memiliki struktur SPL berbeda (dibahas di Subbab 8C).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan solusi khusus Bab 3–7 dengan rumus akhir tertutup.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan a₀⁽ᵖ⁾ dan a₁⁽ᵖ⁾ dari ruas kanan, terutama ketika a₀⁽ᵖ⁾ = A·s⁰ = A ≠ 0.</p>
  </details>
  <details>
  <summary><h3>C. Dua Kondisi Awal pada Kasus Akar Kembar</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan SPL untuk α₁ + α₂n pada akar r₁ = r₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan fakta bahwa pada n = 0 suku α₂n lenyap sehingga α₁ langsung diketahui.</p>
  <h4>Poin bahasan</h4><p>Keunggulan indeks n = 0 pada aₙ = (α₁ + α₂n)rⁿ + aₙ⁽ᵖ⁾; penanganan ketika kondisi awal dimulai dari n = 1 (Grimaldi, 2004).</p>
  <h4>Definisi &amp; notasi</h4><p>n = 0: α₁ = a₀ − a₀⁽ᵖ⁾; n = 1: (α₁ + α₂)r = a₁ − a₁⁽ᵖ⁾.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung α₁ langsung dari n = 0 (menghemat satu langkah eliminasi!). Masukkan α₁ ke persamaan n = 1 untuk mendapatkan α₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 4aₙ₋₁ − 4aₙ₋₂ + 3·2ⁿ, a₀ = 1, a₁ = 2. Diperoleh aₙ⁽ᵖ⁾ = (3/2)n²·2ⁿ. Cek n=0: a₀⁽ᵖ⁾ = 0 ⇒ α₁ = 1 − 0 = 1. Cek n=1: a₁⁽ᵖ⁾ = 3 ⇒ (1 + α₂)·2 + 3 = 2 ⇒ α₂ = −3/2. Jadi aₙ = (1 − (3/2)n + (3/2)n²)·2ⁿ. Latihan: verifikasi a₂ = 4(2) − 4(1) + 12 = 16.</p>
  <h4>Batas Cakupan</h4><p>Jika n = 0 tidak terdefinisi (mulai dari n = 1), selesaikan SPL penuh menggunakan n = 1 dan n = 2.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan efisiensi bentuk akar kembar yang sangat sering muncul bersama resonansi m = 2.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor pengali r saat mengevaluasi persamaan n = 1: menulis α₁ + α₂ = a₁ − a₁⁽ᵖ⁾ alih-alih (α₁ + α₂)r.</p>
  </details>
  <details>
  <summary><h3>D. Kondisi Awal Tak-Berurutan (Misalnya a₀ dan a₂)</h3></summary>
  <p><strong>Catatan:</strong> Menangani variasi soal ketika dua kondisi awal yang diberikan tidak berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun SPL untuk kondisi batas seperti a₀ dan a₂ serta memeriksa ketunggalan solusinya.</p>
  <h4>Poin bahasan</h4><p>Perbedaan determinan untuk (a₀, a₂) vs (a₀, a₁); kasus khusus determinan nol ketika r₁ = −r₂. (Rujukan: Rosen, 2019; Johnsonbaugh, 2018.)</p>
  <h4>Definisi &amp; notasi</h4><p>n = 0: α₁ + α₂ = a₀ − a₀⁽ᵖ⁾; n = 2: α₁r₁² + α₂r₂² = a₂ − a₂⁽ᵖ⁾.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi indeks batas apa adanya ke solusi total. Periksa determinan sistem (r₂² − r₁²). Jika ≠ 0, solusi unik; jika 0 (mis. r = ±1), kondisi tidak bebas atau tak konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = aₙ₋₂ + 2 dengan a₀ = 0, a₂ = 2. Akar r = ±1 ⇒ r₂² − r₁² = 0! Solusi tak tunggal karena a₁ bebas menentukan seluruh suku ganjil. Latihan: selesaikan aₙ = 3aₙ₋₁ − 2aₙ₋₂ + 4 dengan a₀ = 1, a₂ = 9.</p>
  <h4>Batas Cakupan</h4><p>Kasus batas dengan indeks sangat besar (boundary value problem) hanya dibahas secara ringkas.</p>
  <h4>Keterkaitan</h4><p>Memperkaya pemahaman mengapa k kondisi awal wajib berurutan agar ketunggalan selalu terjamin.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan setiap pasang dua nilai barisan pasti selalu menghasilkan satu solusi unik.</p>
  </details>
  <details>
  <summary><h3>E. Perluasan ke Tiga Kondisi Awal (Orde Tiga)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun sistem 3×3 menggunakan eliminasi Gauss sederhana untuk orde tiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan SPL 3×3 untuk α₁, α₂, α₃ secara teratur dan tanpa salah hitung.</p>
  <h4>Poin bahasan</h4><p>Penerapan eliminasi Gauss/baris elementer; pemanfaatan indeks n = 0, 1, 2 (Johnsonbaugh, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>SPL 3×3 untuk tiga parameter α₁, α₂, α₃ dari a₀, a₁, a₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ketiga persamaan dengan rapi dalam tiga kolom α₁, α₂, α₃. Eliminasi α₁ dari persamaan (2) dan (3) memakai persamaan (1), lalu selesaikan sistem 2×2 sisanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 6aₙ₋₁ − 11aₙ₋₂ + 6aₙ₋₃ + 2, a₀ = 0, a₁ = 1, a₂ = 2. Akar 1, 2, 3. Karena r = 1 akar, tebakan An memberi A = −1 ⇒ aₙ⁽ᵖ⁾ = −n. Total: α₁ + α₂·2ⁿ + α₃·3ⁿ − n. Masukkan n = 0,1,2 untuk SPL 3×3. Latihan: selesaikan α₁, α₂, α₃ dan cek a₃.</p>
  <h4>Batas Cakupan</h4><p>Untuk orde ≥ 4, disarankan komputasi aljabar matriks/Python agar bebas salah aritmetika.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan menyiapkan tahap wajib verifikasi pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melakukan operasi baris hanya pada ruas kiri SPL tanpa mengubah nilai ruas kanan (aᵢ − aᵢ⁽ᵖ⁾).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Memverifikasi Solusi Total dengan Substitusi &amp; Induksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan protokol verifikasi ganda: pengujian suku awal secara numerik dan pembuktian formal dengan induksi kuat matematika.</p>
  <details>
  <summary><h3>A. Uji Cepat Suku Awal (n = 0, 1, 2, 3)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan barisan yang dibangkitkan rekursi dengan barisan dari rumus tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menangkap kesalahan aljabar kecil hanya dalam hitungan detik melalui tabel perbandingan dua kolom.</p>
  <h4>Poin bahasan</h4><p>Pembangkitan a₀, a₁, a₂, a₃, a₄ secara rekursif vs evaluasi rumus tertutup; mengapa uji hanya sampai n = 1 tidak pernah cukup. (Rujukan: Graham et al., 1994; Epp, 2020.)</p>
  <h4>Definisi &amp; notasi</h4><p>Δₙ = aₙ(rekursi) − aₙ(rumus tertutup); wajib Δₙ = 0 untuk semua n uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel dengan 4 kolom: n | Nilai Rekursi | Nilai Rumus Tertutup | Selisih Δₙ. Hitung minimal hingga n = k + 2 agar kesalahan koefisien A maupun α langsung terbongkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Menara Hanoi Hₙ = 2ⁿ − 1, n=0..3 memberi 0, 1, 3, 7; cocok persis dengan H₀=0, H₁=2(0)+1=1, H₂=2(1)+1=3, H₃=2(3)+1=7. Latihan: buat tabel uji n = 0..4 untuk aₙ = 4·3ⁿ − 2.</p>
  <h4>Batas Cakupan</h4><p>Uji numerik berhingga hanya mendeteksi kesalahan, bukan bukti mutlak untuk semua n ∈ ℕ₀.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah L5 pada peta lima langkah di Subbab 2E.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa n = 0 dan n = 1 (yang pasti cocok karena dipakai mencari α!) sehingga tidak mendeteksi salah A.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Induksi Matematika untuk Orde Satu</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keabsahan rumus tertutup non-homogen untuk seluruh n ≥ n₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis bukti induksi lengkap (basis, hipotesis, langkah induktif) untuk rumus tertutup orde satu.</p>
  <h4>Poin bahasan</h4><p>Struktur bukti induksi kuat/biasa; rujukan Graham et al. (1994, Bagian 1.1) dan Epp (2020, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Basis P(n₀); Hipotesis P(k) benar; Target membuktikan P(k + 1) benar dari relasi rekursi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis basis n = n₀ dan buktikan ruas kiri = ruas kanan. Asumsikan rumus benar untuk n = k. Substitusikan hipotesis ke relasi a_{k+1} = c₁a_k + F(k+1) dan sederhanakan aljabar hingga tepat sama dengan rumus di k + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan Hₙ = 2ⁿ − 1 untuk Hₙ = 2Hₙ₋₁ + 1, H₀ = 0. Basis: 2⁰ − 1 = 0 = H₀. Langkah induktif: H_{k+1} = 2(2ᵏ − 1) + 1 = 2^{k+1} − 2 + 1 = 2^{k+1} − 1 (terbukti!). Latihan: buktikan Lₙ = n(n+1)/2 + 1 untuk Lₙ = Lₙ₋₁ + n, L₀ = 1.</p>
  <h4>Batas Cakupan</h4><p>Induksi lengkap hanya dapat dijalankan setelah rumus tertutup selesai disusun.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali metode Buku 15 ke fondasi Induksi Matematika pada cabang Logika Matematika.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan target P(k + 1) langsung ke kedua ruas alih-alih memulai dari relasi rekursi.</p>
  </details>
  <details>
  <summary><h3>C. Induksi Kuat untuk Rekursi Orde Dua dan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan solusi total orde k menggunakan k nilai hipotesis berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis k basis sekaligus dan menerapkan hipotesis induksi pada a_{k-1} dan a_{k-2}.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan dua basis (n = 0 dan n = 1) untuk orde dua; peran ketepatan akar karakteristik saat menyederhanakan suku homogen. (Rujukan: Graham et al., 1994; Epp, 2020.)</p>
  <h4>Definisi &amp; notasi</h4><p>Basis: P(0) dan P(1); Hipotesis: P(j) benar untuk seluruh 0 ≤ j ≤ k − 1; Buktikan P(k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh k basis diverifikasi terpisah. Pada langkah induktif, ganti seluruh a_{k-1}, …, a_{k-i} dengan rumus hipotesis, kelompokkan koefisien r₁ᵏ, r₂ᵏ, dan F(k).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembuktian aₙ = −2ⁿ + 3·3ⁿ + 16·4ⁿ pada aₙ = 5aₙ₋₁ − 6aₙ₋₂ + 2·4ⁿ. Cek basis n=0 (18) dan n=1 (71). Pada langkah n=k: koef. 2ᵏ menjadi −1(5/2 − 6/4) = −1; koef. 3ᵏ menjadi 3; koef. 4ᵏ menjadi 16(5/4 − 6/16) + 2 = 16! Latihan: lengkapi baris perhitungan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Untuk orde tinggi ≥ 3, pembuktian boleh diringkas dengan memanfaatkan linearitas operator.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 9B untuk kasus orde dua yang dominan dalam buku ini.</p>
  <h4>Kesalahan umum</h4><p>Hanya membuktikan satu basis (n = 0) pada rekursi orde dua sehingga langkah induktif cacat di n = 1.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Menggunakan Selisih Maju / Nilai Sisa</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi lokasi kesalahan secara presisi ketika uji numerik Δₙ ≠ 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melokalisasi apakah galat berasal dari aₙ⁽ʰ⁾, aₙ⁽ᵖ⁾, atau αᵢ berdasarkan pola selisih Δₙ.</p>
  <h4>Poin bahasan</h4><p>Diagnostik galat: jika Δₙ konstan ⇒ galat di A₀/α; jika Δₙ proporsional sⁿ ⇒ galat di koefisien eksponensial A; jika Δ₀ = Δ₁ = 0 tetapi Δ₂ ≠ 0 ⇒ galat di aₙ⁽ᵖ⁾! (Rujukan: Graham et al., 1994; Epp, 2020.)</p>
  <h4>Definisi &amp; notasi</h4><p>Δₙ = aₙ(rekursi) − aₙ(rumus tertutup); Δ₀ = Δ₁ = 0 selalu terjadi jika SPL benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dulu apakah Δ₀ = Δ₁ = 0. Jika tidak, ulangi SPL Bab 8. Jika ya namun Δ₂ ≠ 0, jangan ulangi SPL dulu — periksa kembali tebakan aₙ⁽ᵖ⁾ dan akar r₁, r₂!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika Δ₀ = 0, Δ₁ = 0, Δ₂ = 4, dan Δ₃ = 16, rasio 4 menuju F(n) berbasis 4ⁿ sehingga jelas kesalahan terletak pada konstanta A di solusi khusus 4ⁿ! Latihan: diagnosis kesalahan dari Δ = (0, 0, −2, −6, −14).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pelacakan galat aljabar manusia; bukan pengganti pembuktian formal.</p>
  <h4>Keterkaitan</h4><p>Sangat membantu saat mengerjakan soal panjang dan saat mengaudit buku cetak.</p>
  <h4>Kesalahan umum</h4><p>Menghapus seluruh pekerjaan dari awal ketika Δ₂ ≠ 0, padahal cukup mengecek konstanta A pada satu suku.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Silang Cepat dengan Skrip Python</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan skrip 10 baris untuk mengecek 20 suku pertama secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan verifikasi komputasional sederhana untuk memastikan rumus tertutup bebas galat pembulatan/tanda.</p>
  <h4>Poin bahasan</h4><p>Penggunaan aritmetika pecahan eksak (fractions.Fraction) atau integer Python agar tidak terganggu presisi float. (Rujukan: Graham et al., 1994; Epp, 2020.)</p>
  <h4>Definisi &amp; notasi</h4><p>assert a_rec[n] == a_closed(n) untuk n in range(0, 20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis fungsi rekursif iteratif sederhana dalam Python menggunakan array, bandingkan terhadap fungsi rumus tertutup dengan loop 20 suku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Hₙ = 2Hₙ₋₁ + 1, jalankan `for n in range(1, 20): h.append(2*h[-1]+1)` dan cek `all(h[n] == 2**n - 1 for n in range(20))` ⇒ `True`. Latihan: tulis skrip verifikasi untuk soal Subbab 8B.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan Python hanya sebagai alat bantu verifikasi tambahan, bukan fokus utama buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan memberi kepercayaan penuh sebelum menggunakan Tabel Panduan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai bilangan floating-point biasa untuk suku eksponensial besar sehingga muncul galat palsu 1e−12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tabel Panduan Bentuk Tebakan &amp; Pengali Resonansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini berfungsi sebagai lembar referensi cepat (cheat sheet) terstruktur yang memetakan seluruh kombinasi F(n) dan multiplisitas akar ke ansatz solusi khusus yang tepat.</p>
  <details>
  <summary><h3>A. Tabel Utama: Fungsi Pemaksa Non-Resonan (m = 0)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan padanan F(n) ke ansatz aₙ⁽ᵖ⁾ saat basis s bukan akar karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih ansatz non-resonan secara cepat dan bebas salah untuk 7 pola F(n) tersering.</p>
  <h4>Poin bahasan</h4><p>Matriks rujukan Rosen (2019, Bagian 8.2) mencakup konstanta, linier, kuadratik, kubik, eksponensial, dan produk P_d(n)·sⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>c → A; bn+c → A₁n+A₀; bn²+cn+d → A₂n²+A₁n+A₀; c·sⁿ → A·sⁿ; (bn+c)·sⁿ → (A₁n+A₀)·sⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan P(s) ≠ 0 lebih dulu. Cari baris yang cocok di tabel, salin bentuk ansatz dengan koefisien huruf kapital berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk F(n) = 5n² − 3 (dengan r = 1 bukan akar), baris polinom derajat 2 memberi aₙ⁽ᵖ⁾ = A₂n² + A₁n + A₀. Latihan: petakan F(n) = (3n² + 1)·5ⁿ jika akar 2 dan 4.</p>
  <h4>Batas Cakupan</h4><p>Tabel tidak berlaku jika P(s) = 0; alihkan ke Subbab 10B.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat bagi Bab 12 (Latihan Tebakan) dan Bab 13 (Latihan Kondisi Awal).</p>
  <h4>Kesalahan umum</h4><p>Menyalin baris F(n) = c·n² menjadi A·n² saja karena melupakan suku derajat rendah.</p>
  </details>
  <details>
  <summary><h3>B. Tabel Utama: Fungsi Pemaksa Resonan (m = 1 dan m = 2)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan penyesuaian faktor pengali n dan n² saat basis s berimpit dengan akar karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung menambahkan faktor n atau n² tanpa salah letak tanda kurung.</p>
  <h4>Poin bahasan</h4><p>Perbandingan berdampingan kolom m = 0, m = 1, dan m = 2 untuk setiap keluarga F(n). (Rujukan: Rosen, 2019; Graham et al., 1994.)</p>
  <h4>Definisi &amp; notasi</h4><p>m = 1 ⇒ kalikan n; m = 2 ⇒ kalikan n²; m = j ⇒ kalikan nʲ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan bentuk dasar dari Subbab 10A, lalu bungkus seluruh polinomnya dalam tanda kurung dan kalikan nᵐ di depannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: F(n) = 4n·2ⁿ dengan P(r) = (r−2)² (m=2): dasar (A₁n + A₀)·2ⁿ ⇒ kali n² menjadi n²(A₁n + A₀)·2ⁿ. Latihan: lengkapi baris tabel untuk F(n) = 7 dan F(n) = 3n² saat r = 1 ber-multiplisitas m = 2.</p>
  <h4>Batas Cakupan</h4><p>Untuk m ≥ 3, gunakan pola umum nᵐ·P_d(n)·sⁿ.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 10A sebagai satu kesatuan referensi cepat.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan derajat polinom pengali saat mengalikan n (mis. menulis n·A₁n saja untuk F(n) = bn + c).</p>
  </details>
  <details>
  <summary><h3>C. Tabel Khusus: Suku Konstanta &amp; Deret Aritmetika–Geometri</h3></summary>
  <p><strong>Catatan:</strong> Meringkas rumus tertutup siap pakai untuk kasus paling sering muncul pada soal komputasi dan keuangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus tertutup langsung untuk bentuk orde satu aₙ = raₙ₋₁ + c dan aₙ = aₙ₋₁ + bn + c.</p>
  <h4>Poin bahasan</h4><p>Rangkuman rumus untuk r ≠ 1, r = 1, dan penjumlahan polinom derajat 1–2 (Graham et al., 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ = raₙ₋₁ + c ⇒ aₙ = a₀rⁿ + c(rⁿ−1)/(r−1) (r ≠ 1); aₙ = a₀ + cn (r = 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi r dan c, periksa apakah r = 1, lalu substitusikan langsung ke rumus tertutup yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 2aₙ₋₁ + 3, a₀ = 1 ⇒ aₙ = 1·2ⁿ + 3(2ⁿ−1)/(2−1) = 4·2ⁿ − 3. Cek a₁ = 5, a₂ = 13. Latihan: hitung aₙ untuk aₙ = 1,1aₙ₋₁ − 50 dengan a₀ = 1000.</p>
  <h4>Batas Cakupan</h4><p>Rumus siap pakai ini hanya berlaku tepat untuk orde satu; jangan dipakai untuk orde dua.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat saat membangun model keuangan Bab 14 dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus (rⁿ−1)/(r−1) saat r = 1 sehingga terjadi pembagian dengan nol.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Pengali Indeks Geser (F(n) vs F(n−1) vs F(n+1))</h3></summary>
  <p><strong>Catatan:</strong> Mencatat aturan konversi cepat ketika fungsi pemaksa ditulis dengan indeks bergeser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menormalisasi F(n) yang bergeser tanpa mengubah makna maupun koefisien efektifnya.</p>
  <h4>Poin bahasan</h4><p>Konversi pangkat sⁿ⁺ᵈ dan polinom (n + d)ᵐ ke bentuk standar n. (Rujukan: Rosen, 2019; Graham et al., 1994.)</p>
  <h4>Definisi &amp; notasi</h4><p>c·sⁿ⁺ᵈ = (c·sᵈ)·sⁿ; (n+1)² = n² + 2n + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sederhanakan seluruh bentuk geser terlebih dahulu sebelum mencocokkannya dengan Tabel 10A–B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: F(n) = 2·3ⁿ⁻¹ + (n−1) = (2/3)·3ⁿ + n − 1. Latihan: normalkan F(n) = 5·2ⁿ⁺² − (n+2)².</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pergeseran konstan integer d.</p>
  <h4>Keterkaitan</h4><p>Menyelamatkan pembaca dari kesalahan skala pada soal dengan notasi maju (forward shift).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan 3ⁿ⁻¹ tetap ditulis sebagai 3ⁿ⁻¹ dalam tebakan sementara bagian homogen ditulis 3ⁿ.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Sebelum Masuk ke Kondisi Awal</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 5 butir cek wajib (pre-flight checklist) agar kesalahan tidak merembet ke SPL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi kesiapan solusi total sebelum menyelesaikan sistem linear αᵢ.</p>
  <h4>Poin bahasan</h4><p>Lima butir cek: (1) orde k tepat, (2) semua akar P(r) ditemukan, (3) m tiap basis s diuji, (4) polinom lengkap, (5) LHS − RHS = F(n) untuk aₙ⁽ᵖ⁾. (Rujukan: Rosen, 2019; Graham et al., 1994.)</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist biner [Ya/Belum] untuk setiap butir 1–5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Centang kelima butir berurutan. Jika ada satu butir 'Belum', perbaiki dulu sebelum menulis kondisi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bₙ = 3bₙ₋₁ − 2bₙ₋₂ + 2ⁿ, cek (3) langsung menangkap bahwa s = 2 adalah akar sehingga tidak boleh memakai A·2ⁿ. Latihan: terapkan checklist pada contoh latihan Bab 7E.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada tahap pra-SPL; pasca-SPL dicakup oleh Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tabel tebakan dengan klinik kesalahan di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke SPL kondisi awal untuk menghemat waktu lalu harus mengulang dua kali.</p>
  </details>
  <details>
  <summary><h3>F. Peta Pemilih Metode: Tebakan vs Iterasi vs Fungsi Pembangkit</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca memutuskan kapan metode Buku 15 adalah pilihan terbaik dan kapan perlu beralih ke Buku 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kecocokan metode tebakan terhadap jenis F(n) dan orde relasi yang dihadapi.</p>
  <h4>Poin bahasan</h4><p>Kriteria keputusan: tebakan paling cepat untuk F(n) polinomial-eksponensial berkoefisien konstan; iterasi cocok untuk orde 1 umum; fungsi pembangkit (Buku 16) untuk F(n) kompleks atau konvolusi. (Rujukan: Rosen, 2019; Graham et al., 1994.)</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel matriks 3 metode × 4 kriteria (orde, jenis F(n), kecepatan hitung, kebutuhan alat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau bentuk F(n) dan orde k; bila koefisien konstan dan F(n) gabungan polinom-eksponensial, gunakan metode Buku 15.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 2aₙ₋₁ + n! tidak termasuk kelas polinomial-eksponensial sehingga metode tebakan gagal; gunakan iterasi langsung. Latihan: tentukan metode terbaik untuk (i) aₙ = 5aₙ₋₁−6aₙ₋₂+n·2ⁿ, (ii) aₙ = aₙ₋₁ + 1/n, (iii) konvolusi Catalan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan metode fungsi pembangkit (ranah Buku 16).</p>
  <h4>Keterkaitan</h4><p>Menjaga batas tegas antara Buku 15 dan Buku 16 sambil menutup Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan metode tebakan koefisien tak tentu pada F(n) = 1/n atau F(n) = n!.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Klinik Kesalahan Umum Rekursi Non-Homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah lima jebakan klasik dalam menyelesaikan rekursi non-homogen dengan pola 'Salah → Mengapa Salah → Perbaikan Benar'.</p>
  <details>
  <summary><h3>A. Kesalahan #1: Menerapkan Kondisi Awal Sebelum Solusi Khusus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana memasukkan a₀ ke aₙ⁽ʰ⁾ saja merusak seluruh solusi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dan memperbaiki kekeliruan penetapan dini konstanta α.</p>
  <h4>Poin bahasan</h4><p>Bedah kasus Hₙ = 2Hₙ₋₁ + 1, H₀ = 0; analisis akar kesalahan ruang homogen vs ruang afin (Rosen, 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Salah: α = a₀/r⁰ lalu ditambah aₙ⁽ᵖ⁾. Benar: α = (a₀ − a₀⁽ᵖ⁾)/r⁰.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa urutan langkah: jika aₙ⁽ᵖ⁾ baru dicari setelah α dihitung, seluruh hasil pasti keliru (kecuali kebetulan a₀⁽ᵖ⁾ = 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: Hₙ⁽ʰ⁾ = α·2ⁿ, H₀=0 ⇒ α=0 ⇒ Hₙ = −1. Perbaikan: Hₙ = α·2ⁿ − 1, H₀=0 ⇒ α=1 ⇒ Hₙ = 2ⁿ − 1. Latihan: temukan dan perbaiki galat serupa pada aₙ = 3aₙ₋₁ + 4, a₀ = 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas galat urutan penerapan kondisi awal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan Subbab 2D dengan latihan diagnosis kesalahan.</p>
  <h4>Kesalahan umum</h4><p>Berpikir bahwa jika a₀ = 0 maka solusi homogen pasti hilang seluruhnya.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan #2: Lupa Mengalikan nᵐ Saat Terjadi Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis munculnya persamaan kontradiktif seperti 0 = 5 atau 0 = 3·2ⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memaknai kontradiksi aljabar sebagai sinyal otomatis untuk menaikkan pangkat pengali n.</p>
  <h4>Poin bahasan</h4><p>Bedah kasus s = r₁ (m=1) dan akar kembar s = r₁ = r₂ (m=2); strategi pemulihan cepat. (Rujukan: Rosen, 2019; Epp, 2020.)</p>
  <h4>Definisi &amp; notasi</h4><p>0·A = c ≠ 0 ⇒ indikasi pasti bahwa P(s) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketika seluruh koefisien A lenyap di ruas kiri dan meninggalkan 0 = c, jangan panik: evaluasi P(s) untuk menentukan multiplisitas m dan kalikan ansatz dengan nᵐ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: aₙ = 4aₙ₋₁ − 4aₙ₋₂ + 2ⁿ memakai A·2ⁿ → menghasilkan 0 = 4. Perbaikan: akar kembar r = 2 (m=2), pakai A·n²·2ⁿ → 8A = 4 ⇒ A = 1/2. Latihan: perbaiki tebakan gagal untuk aₙ = 3aₙ₋₁ − 2aₙ₋₂ + 7.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus F(n) non-standar.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kewaspadaan terhadap Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memanipulasi tanda minus agar 0·A berubah menjadi 2A demi memaksakan nilai A.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan #3: Tebakan Polinom Tidak Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kegagalan menebak A·n² untuk F(n) = n² tanpa suku linier dan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi ketidakkonsistenan di pangkat n rendah sebagai tanda kurangnya suku pada ansatz.</p>
  <h4>Poin bahasan</h4><p>Mengapa pergeseran (n − 1)² memunculkan −2n + 1; konsekuensi sistem persamaan lebih banyak daripada variabel. (Rujukan: Rosen, 2019; Epp, 2020.)</p>
  <h4>Definisi &amp; notasi</h4><p>Derajat d selalu membutuhkan tepat d + 1 koefisien tak tentu (A_d, …, A₀).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah koefisien polinom dalam tebakan. Bila kurang dari d + 1, lengkapi segera sebelum melakukan substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: aₙ = 2aₙ₋₁ + n² memakai A·n² ⇒ A = −1 tetapi tersisa −4An + 2A = 0 yang mustahil! Perbaikan: pakai A₂n² + A₁n + A₀. Latihan: lengkapi tebakan untuk F(n) = n³ − 1.</p>
  <h4>Batas Cakupan</h4><p>Catatan: ketika resonansi r = 1, suku konstan A₀ bebas diserap ke α₁, namun menyertakannya di dalam n(…) tetap sah.</p>
  <h4>Keterkaitan</h4><p>Mengukuhkan aturan emas Subbab 5A.</p>
  <h4>Kesalahan umum</h4><p>Membuang suku A₁n ketika koefisien n di F(n) kebetulan nol.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan #4: Salah Tanda pada Indeks Mundur dan Eksponen Negatif</h3></summary>
  <p><strong>Catatan:</strong> Mengulas kesalahan aritmetika paling umum saat mengerjakan aₙ₋₁ dan aₙ₋₂ secara manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencegah kesalahan tanda saat memindahkan suku ke ruas kiri dan saat mengevaluasi (−s)ⁿ.</p>
  <h4>Poin bahasan</h4><p>Tanda standar bentuk aₙ − c₁aₙ₋₁ − c₂aₙ₋₂ = F(n); pemakaian kurung wajib pada basis negatif. (Rujukan: Rosen, 2019; Epp, 2020.)</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ = c₁aₙ₋₁ + c₂aₙ₋₂ + F(n) ⇔ aₙ − c₁aₙ₋₁ − c₂aₙ₋₂ = F(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang relasi dalam satu baris standar sebelum substitusi. Beri kurung pada setiap angka negatif dan setiap (n − i).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: pada aₙ = 2aₙ₋₁ + (−3)ⁿ, menulis (−3)ⁿ/(−3)ⁿ⁻¹ = −3 lalu salah menyalin menjadi +3. Perbaikan: evaluasi eksplisit untuk n = 1, (−3)¹/(−3)⁰ = −3/1 = −3. Latihan: periksa tanda pada aₙ = −2aₙ₋₁ − aₙ₋₂ + (−1)ⁿ.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan galat aljabar manual.</p>
  <h4>Keterkaitan</h4><p>Menjaga kualitas pengerjaan pada latihan Bab 12–13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kurung pada (−1)ⁿ sehingga menuliskan −1ⁿ yang selalu bernilai −1.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan #5: Mencampur aₙ⁽ᵖ⁾ dari Beberapa Sumber Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahaya memodifikasi rumus F(n) di tengah perhitungan tanpa mengulang langkah terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak konsistensi satu kesatuan F(n) dari langkah identifikasi hingga verifikasi akhir.</p>
  <h4>Poin bahasan</h4><p>Dampak salah salin koefisien F(n) (mis. 2ⁿ⁺¹ menjadi 2ⁿ); audit satu jalur dari baris awal ke baris akhir. (Rujukan: Rosen, 2019; Epp, 2020.)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan satu sumber kebenaran: setiap perubahan pada F(n) mewajibkan evaluasi ulang seluruh L2–L5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Salin ulang soal asli tepat di atas lembar jawaban. Tandai setiap pergeseran indeks F(n) dengan tanda sama dengan berurutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menukar F(n) = 3·2ⁿ⁺¹ menjadi 3·2ⁿ membuat seluruh aₙ⁽ᵖ⁾ meleset tepat faktor 2. Verifikasi numerik di n = 2 (Bab 9A) langsung mengungkapnya. Latihan: audit tiga langkah solusi fiktif yang memiliki galat salin tersembunyi.</p>
  <h4>Batas Cakupan</h4><p>Menutup klinik kesalahan tanpa mengulang prosedur verifikasi Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca memasuki rangkaian latihan terbimbing Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung memperbaiki koefisien akhir dengan mengalikan 2 tanpa memastikan bagian homogen dan kondisi awal ikut konsisten.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan Terbimbing Tebakan Solusi Khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan berjenjang khusus untuk menemukan aₙ⁽ᵖ⁾ saja (tanpa kondisi awal dulu), mulai dari level dasar hingga campuran resonansi.</p>
  <details>
  <summary><h3>A. Set Latihan 1: Suku Konstanta dan Orde Satu</h3></summary>
  <p><strong>Catatan:</strong> Melatih kecepatan penemuan A dan An pada rekursi orde satu dan dua ber-F(n) konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan minimal 5 soal F(n) = c dengan ketepatan 100%.</p>
  <h4>Poin bahasan</h4><p>Variasi koefisien positif, negatif, pecahan, serta kasus r = 1. (Rujukan: Rosen, 2019; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>Format jawaban: (P(1), m, tebakan, nilai A, aₙ⁽ᵖ⁾).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan tanpa melihat Tabel Bab 10 lebih dulu; gunakan hanya untuk koreksi mandiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: (1) aₙ = 4aₙ₋₁ + 9; (2) aₙ = aₙ₋₁ − 6; (3) aₙ = 0,8aₙ₋₁ + 20; (4) aₙ = 3aₙ₋₁ − 2aₙ₋₂ + 10; (5) aₙ = 2aₙ₋₁ − aₙ₋₂ + 4. Kunci ringkas (1) −3, (2) −6n, (3) 100, (4) −10n, (5) 2n². Latihan: verifikasi kelima kunci lewat substitusi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menuntut pencarian αᵢ; kondisi awal ditangani di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyegarkan kembali penguasaan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menulis solusi khusus (2) sebagai −6 alih-alih −6n.</p>
  </details>
  <details>
  <summary><h3>B. Set Latihan 2: Suku Eksponensial Non-Resonan</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyederhanaan faktor sⁿ⁻ᵏ dan ketelitian tanda pada eksponensial negatif/pecahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan A·sⁿ untuk beragam basis s riil tak nol tanpa salah skala sᵏ.</p>
  <h4>Poin bahasan</h4><p>Soal mencakup s = 2, 3, 5, −2, dan 1/2, termasuk bentuk geser sⁿ⁺¹ dan sⁿ⁻¹. (Rujukan: Rosen, 2019; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>A = (c·sᵏ) / P(s) saat P(s) ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah dulu semua eksponensial bergeser menjadi c·sⁿ, baru hitung P(s) dan substitusikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: (1) aₙ = 2aₙ₋₁ + 3ⁿ; (2) aₙ = 5aₙ₋₁ − 6aₙ₋₂ + 4ⁿ; (3) aₙ = 3aₙ₋₁ + 2ⁿ⁺¹; (4) aₙ = aₙ₋₁ + (−2)ⁿ. Kunci ringkas: (1) 3·3ⁿ, (2) 8·4ⁿ, (3) −4·2ⁿ, (4) (2/3)(−2)ⁿ. Latihan: buktikan kunci (3) dan (4) secara aljabar.</p>
  <h4>Batas Cakupan</h4><p>Kasus s sebagai akar dibahas di Subbab 12D.</p>
  <h4>Keterkaitan</h4><p>Mengokohkan penguasaan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa menaikkan faktor sᵏ pada pembilang untuk orde dua (mis. menulis 1/P(4) bukan 16/P(4)).</p>
  </details>
  <details>
  <summary><h3>C. Set Latihan 3: Suku Polinom Derajat Satu dan Dua</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyusunan sistem segitiga atas untuk koefisien A₂, A₁, A₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seluruh koefisien polinom lengkap tanpa melewatkan suku berderajat rendah.</p>
  <h4>Poin bahasan</h4><p>Campuran F(n) linier dan kuadratik pada relasi orde satu dan dua. (Rujukan: Rosen, 2019; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>Tebakan A₁n + A₀ atau A₂n² + A₁n + A₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel koefisien pangkat n seperti di Subbab 5E dan selesaikan berurutan dari derajat tertinggi ke terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: (1) aₙ = 3aₙ₋₁ + 4n; (2) aₙ = 2aₙ₋₁ + n² + 1; (3) aₙ = 5aₙ₋₁ − 6aₙ₋₂ + 2n − 4. Kunci uji (1): A₁ = −2, A₀ = −3 ⇒ −2n − 3 (cek: −2n−3 − 3(−2(n−1)−3) = 4n!). Latihan: tuntaskan soal (2) dan (3) serta verifikasi di n = 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan polinom derajat ≥ 4.</p>
  <h4>Keterkaitan</h4><p>Mengokohkan keterampilan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Melakukan aritmetika pecahan tergesa-gesa pada koefisien n⁰.</p>
  </details>
  <details>
  <summary><h3>D. Set Latihan 4: Kasus Resonansi m = 1 dan m = 2</h3></summary>
  <p><strong>Catatan:</strong> Melatih refleks deteksi tabrakan akar dan penggunaan faktor n atau n².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal resonansi orde dua termasuk kombinasi dengan polinom linier.</p>
  <h4>Poin bahasan</h4><p>Soal dirancang agar meliputi akar berbeda (m = 1) dan akar kembar (m = 2). (Rujukan: Rosen, 2019; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>nᵐ·(A_d·nᵈ + … + A₀)·sⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan faktorisasi P(r) lebih dulu di bagian atas setiap nomor agar tidak mungkin melewatkan akar.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: (1) aₙ = 2aₙ₋₁ + 5·2ⁿ; (2) aₙ = 4aₙ₋₁ − 4aₙ₋₂ + 2ⁿ; (3) aₙ = 6aₙ₋₁ − 9aₙ₋₂ + 6n·3ⁿ. Kunci (1): 5n·2ⁿ; (2): (1/2)n²·2ⁿ. Latihan: selesaikan (3) dengan faktor pengali n²(A₁n + A₀)·3ⁿ.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada penemuan aₙ⁽ᵖ⁾; kondisi awal dipadukan di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan penuh Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada perkalian n untuk soal (2) dan (3) padahal akarnya ber-multiplisitas dua.</p>
  </details>
  <details>
  <summary><h3>E. Set Latihan 5: Superposisi Tiga Suku Campuran</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemecahan masalah majemuk yang menggabungkan konstanta, polinom, dan eksponensial resonan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan F(n) kompleks menjadi sub-masalah rapi lalu menguji jumlahnya pada satu nilai n.</p>
  <h4>Poin bahasan</h4><p>Integrasi prinsip superposisi Bab 7 dengan semua teknik Bab 3–6. (Rujukan: Rosen, 2019; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ⁽ᵖ⁾ = p₁(n) + p₂(n) + p₃(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri label F₁, F₂, F₃ secara jelas, tulis hasil p₁, p₂, p₃ terpisah, baru jumlahkan di baris kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: aₙ = 3aₙ₋₁ − 2aₙ₋₂ + 2ⁿ + 3ⁿ + 4. Akar 1 dan 2: 2ⁿ (resonan m=1), 3ⁿ (non-resonan m=0), 4 (resonan m=1). Latihan: selesaikan ketiga komponen lalu uji selisih LHS − RHS pada n = 2 dan n = 3.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung α₁, α₂.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak latihan solusi khusus sebelum latihan solusi total di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyederhanakan suku 2ⁿ dan 3ⁿ bersama-sama sehingga keduanya tercampur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Terbimbing Penerapan Kondisi Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pengerjaan penuh L1–L5 dari relasi rekursi hingga rumus tertutup akhir beserta tabel verifikasi numerik.</p>
  <details>
  <summary><h3>A. Paket A: Orde Satu dengan Beragam Nilai Awal</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyelesaian penuh relasi orde satu dengan kondisi awal di n = 0, n = 1, dan n = 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan dan memverifikasi empat soal orde satu non-homogen tanpa salah tanda.</p>
  <h4>Poin bahasan</h4><p>Penerapan berulang pola L1–L5 dari Subbab 2E dan Subbab 8A; pemeriksaan n₀..n₀+3. (Rujukan: Rosen, 2019; Johnsonbaugh, 2018.)</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ = α·rⁿ + aₙ⁽ᵖ⁾; hitung α tepat dari a_{n₀}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan aₙ⁽ʰ⁾ dan aₙ⁽ᵖ⁾, terapkan kondisi awal pada indeks yang tertulis di soal, lalu verifikasi 3 suku berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: (1) aₙ = 2aₙ₋₁ + 3, a₀ = 1 ⇒ 4·2ⁿ − 3; (2) aₙ = 3aₙ₋₁ − 2ⁿ, a₁ = 7. Latihan: tuntaskan soal (2) beserta tabel perbandingan n = 1, 2, 3, 4.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup orde satu; orde dua dimulai di Subbab 13B.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 3, 4, 8, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan n = 0 saat soal hanya memberikan a₁.</p>
  </details>
  <details>
  <summary><h3>B. Paket B: Orde Dua dengan Akar Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyelesaian SPL 2×2 dan verifikasi pada tiga suku lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuntaskan relasi orde dua berakar berbeda dari nol hingga terbukti.</p>
  <h4>Poin bahasan</h4><p>Akar real berbeda dengan F(n) konstanta, eksponensial, dan linier (Rosen, 2019, Bagian 8.2).</p>
  <h4>Definisi &amp; notasi</h4><p>SPL: α₁ + α₂ = a₀ − a₀⁽ᵖ⁾; α₁r₁ + α₂r₂ = a₁ − a₁⁽ᵖ⁾.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung a₀⁽ᵖ⁾ dan a₁⁽ᵖ⁾ eksplisit terlebih dahulu sebelum menulis baris SPL.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: aₙ = 5aₙ₋₁ − 6aₙ₋₂ + 4, a₀ = 3, a₁ = 7. Diperoleh A = 2, SPL: α₁ + α₂ = 1; 2α₁ + 3α₂ = 5 ⇒ α₁ = −2, α₂ = 3. Total: −2·2ⁿ + 3·3ⁿ + 2. Cek n=2: −8+27+2=21 vs 5(7)−6(3)+4=21! Latihan: selesaikan variasi F(n) = 2ⁿ.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup akar kompleks.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 13A menuju akar kembar di Subbab 13C.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pengecekan n = 2 dan n = 3 setelah menemukan α₁, α₂.</p>
  </details>
  <details>
  <summary><h3>C. Paket C: Orde Dua dengan Akar Kembar &amp; Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Melatih gabungan bentuk (α₁ + α₂n)rⁿ dengan tebakan n²·rⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan masalah klasik akar kembar resonan secara tuntas.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan sifat n = 0 untuk langsung mendapatkan α₁; verifikasi induksi singkat. (Rujukan: Rosen, 2019; Johnsonbaugh, 2018.)</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ = (α₁ + α₂n)rⁿ + A·n²·rⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi n = 0 untuk α₁, lalu n = 1 untuk α₂; jangan pernah memfaktorkan rⁿ terlalu cepat sebelum mengurangkan aₙ⁽ᵖ⁾.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: aₙ = 6aₙ₋₁ − 9aₙ₋₂ + 18·3ⁿ, a₀ = 2, a₁ = 15. Akar kembar r = 3. Tebakan A·n²·3ⁿ ⇒ 9A(2) = 18·9 ⇒ A = 9 ⇒ aₙ⁽ᵖ⁾ = 9n²·3ⁿ. n=0: α₁ = 2; n=1: (2+α₂)3 + 27 = 15 ⇒ α₂ = −6. Jadi (2 − 6n + 9n²)·3ⁿ. Latihan: cek n = 2.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada orde dua akar kembar.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Subbab 6D dan Subbab 8C.</p>
  <h4>Kesalahan umum</h4><p>Salah memasukkan 18·3ⁿ di n = 1 (menulis 18 bukan 54) saat mengecek rekursi.</p>
  </details>
  <details>
  <summary><h3>D. Paket D: Superposisi dengan Dua Kondisi Awal</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggabungan solusi khusus banyak suku dengan SPL kondisi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi nilai numerik a₀⁽ᵖ⁾ dan a₁⁽ᵖ⁾ dari 2–3 suku sekaligus dengan teliti.</p>
  <h4>Poin bahasan</h4><p>Teknik penjumlahan baris komponen p₁(0)+p₂(0) dan p₁(1)+p₂(1). (Rujukan: Rosen, 2019; Johnsonbaugh, 2018.)</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ⁽ᵖ⁾ = p₁(n) + p₂(n); α₁ + α₂ = a₀ − (p₁(0) + p₂(0)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel kecil evaluasi p₁, p₂ pada n = 0 dan n = 1 sebelum menyusun SPL agar tidak ada suku yang tertinggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: aₙ = 2aₙ₋₁ + 3ⁿ + 5, a₀ = 2. Diperoleh aₙ⁽ᵖ⁾ = 3·3ⁿ − 5. Pada n=0: 3−5 = −2. Maka α − 2 = 2 ⇒ α = 4. Total: 4·2ⁿ + 3·3ⁿ − 5. Cek n=1: 8+9−5 = 12 vs 2(2)+3+5 = 12! Latihan: selesaikan orde dua untuk F(n) = 2ⁿ + 4n.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke lebih dari tiga suku pemaksa.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 7 dan Bab 8 dalam satu penyelesaian utuh.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengurangkan p₁(0) dari a₀ dan melupakan p₂(0).</p>
  </details>
  <details>
  <summary><h3>E. Paket E: Evaluasi Mandiri Menyeluruh &amp; Rubrik Cek</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan rubrik penilaian diri 5 kriteria untuk menilai kesiapan menuju pemodelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit pekerjaannya sendiri dan menemukan celah akurasi sebelum masuk ke bab aplikasi.</p>
  <h4>Poin bahasan</h4><p>Rubrik 5 kriteria: identifikasi orde/domain, ketepatan akar, ketepatan ansatz, ketepatan SPL, dan verifikasi n = 0..3. (Rujukan: Rosen, 2019; Johnsonbaugh, 2018.)</p>
  <h4>Definisi &amp; notasi</h4><p>Skor 0–2 per kriteria (maksimal 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai setiap langkah solusi latihan secara jujur menggunakan rubrik; ulangi bab terkait jika ada kriteria bernilai &lt; 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: soal evaluasi aₙ = 4aₙ₋₁ − 3aₙ₋₂ + 2·3ⁿ + 1, a₀ = 0, a₁ = 5. Latihan: selesaikan secara mandiri, buat tabel n = 0..4, dan skor memakai rubrik 5 kriteria.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai gerbang evaluasi diri sebelum bab aplikasi Bab 14–18.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian latihan murni dan membuka bagian pemodelan kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil benar hanya karena angka a₀ dan a₁ cocok dengan soal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pemodelan Utang, Tabungan, dan Cicilan Bertingkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah keuangan diskrit (bunga majemuk, setoran berkala, utang ber-cicilan bertingkat) ke dalam rekursi non-homogen.</p>
  <details>
  <summary><h3>A. Model Saldo Tabungan dengan Setoran Tetap</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan dan menyelesaikan Sₙ = (1 + i)Sₙ₋₁ + D menggunakan metode Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus nilai masa depan (future value) anuitas sebagai solusi rekursi non-homogen.</p>
  <h4>Poin bahasan</h4><p>Identifikasi rasio pertumbuhan r = 1 + i dan suku pemaksa konstan D; titik setimbang negatif −D/i; rujukan Epp (2020) dan Rosen (2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Sₙ = saldo akhir periode ke-n; i = suku bunga per periode (desimal); D = setoran tetap per periode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis Sₙ = (1 + i)Sₙ₋₁ + D, cari solusi khusus A = −D/i, bentuk Sₙ = α(1+i)ⁿ − D/i, lalu masukkan S₀ untuk memperoleh Sₙ = S₀(1+i)ⁿ + D[(1+i)ⁿ − 1]/i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: S₀ = Rp1.000.000, i = 1% per bulan (0,01), D = Rp500.000/bulan. Setelah 12 bulan: S₁₂ = 1.000.000(1,01¹²) + 500.000(1,01¹² − 1)/0,01 ≈ Rp7.468.077. Latihan: hitung S₂₄ dan bandingkan dengan total setoran pokok tanpa bunga.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan suku bunga i konstan dan tanpa pajak/biaya administrasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumus orde satu Subbab 3C ke konteks finansial nyata.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan persen mentah (i = 1) alih-alih desimal (i = 0,01) ke dalam rumus.</p>
  </details>
  <details>
  <summary><h3>B. Model Pelunasan Utang dengan Cicilan Tetap</h3></summary>
  <p><strong>Catatan:</strong> Membalik tanda setoran menjadi −C untuk memodelkan sisa pokok pinjaman Bₙ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus besar cicilan bulanan C agar utang lunas tepat pada periode N (B_N = 0).</p>
  <h4>Poin bahasan</h4><p>Bₙ = (1 + i)Bₙ₋₁ − C; syarat agar utang berkurang (C &gt; i·B₀); hubungan langsung dengan rumus amortisasi. (Rujukan: Epp, 2020; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>B₀ = pokok pinjaman awal; C = cicilan tetap; N = tenor (jumlah periode).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan solusi Sₙ dengan D = −C: Bₙ = B₀(1+i)ⁿ − C[(1+i)ⁿ − 1]/i. Tetapkan B_N = 0 dan selesaikan untuk C = B₀·i·(1+i)ᴺ / [(1+i)ᴺ − 1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pinjaman B₀ = Rp12.000.000, bunga i = 1%/bulan, tenor N = 12 bulan ⇒ C ≈ Rp1.066.185/bulan. Cek: total bayar ≈ Rp12.794.226 (total bunga ≈ Rp794.226). Latihan: hitung B₁ dan B₂ untuk memastikan sisa pokok menurun.</p>
  <h4>Batas Cakupan</h4><p>Kajian kasus terpadu jadwal amortisasi penuh disajikan di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan fondasi matematis untuk Bab 14C (cicilan bertingkat) dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih cicilan C ≤ i·B₀ sehingga utang justru tetap atau membengkak tanpa batas.</p>
  </details>
  <details>
  <summary><h3>C. Utang dan Tabungan dengan Cicilan/Setoran Bertingkat (Linier)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan D(n) = D₀ + Δ·n menggunakan solusi khusus polinom derajat satu Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan rumus tertutup ketika setoran/cicilan dinaikkan secara tetap setiap periode.</p>
  <h4>Poin bahasan</h4><p>Aplikasi langsung tebakan A₁n + A₀ pada model Sₙ = (1+i)Sₙ₋₁ + (D₀ + Δn) (Grimaldi, 2004).</p>
  <h4>Definisi &amp; notasi</h4><p>D₀ = setoran dasar; Δ = kenaikan tetap tiap periode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi tebakan aₙ⁽ᵖ⁾ = A₁n + A₀ ke relasi, selesaikan A₁ = −Δ/i dan A₀ = −(D₀/i + Δ(1+i)/i²), lalu masukkan S₀ untuk memperoleh α.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sₙ = 1,1Sₙ₋₁ + (100 + 20n), S₀ = 0. Diperoleh A₁ = −200, A₀ = −(1000 + 2200) = −3200 ⇒ Sₙ⁽ᵖ⁾ = −200n − 3200. Dari S₀ = 0 ⇒ α = 3200. Cek S₁ = 120, S₂ = 272 vs rumus 3200(1,21)−400−3200 = 272! Latihan: hitung S₃.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kenaikan bersifat aditif konstan Δ, bukan persentase.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa tebakan polinom lengkap di Bab 5 penting di dunia nyata.</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku konstan A₀ saat F(n) hanya berupa kenaikan murni Δn.</p>
  </details>
  <details>
  <summary><h3>D. Setoran Tumbuh Eksponensial (Indeksasi Inflasi/Gaji)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan D(n) = D₀·(1 + g)ⁿ termasuk kasus resonansi g = i!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan model setoran bertumbuh persentase dan mengenali resonansi ketika laju kenaikan gaji sama dengan bunga.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kasus non-resonan (g ≠ i) dan kasus resonansi (g = i ⇒ faktor pengali n!); rujukan Rosen (2019).</p>
  <h4>Definisi &amp; notasi</h4><p>r = 1 + i; s = 1 + g; resonansi terjadi tepat ketika g = i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah g = i. Jika g ≠ i, pakai A·(1+g)ⁿ. Jika g = i, naikkan tebakan menjadi A·n·(1+i)ⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh resonansi: Sₙ = 1,05Sₙ₋₁ + 100(1,05)ⁿ, S₀ = 0. Karena r = s = 1,05, pakai A·n·1,05ⁿ ⇒ A = 100. Solusi Sₙ = 100n·1,05ⁿ! Cek S₁ = 105, S₂ = 220,5 vs 200(1,1025) = 220,5! Latihan: ubah bunga menjadi 8% (g ≠ i) dan bandingkan rumusnya.</p>
  <h4>Batas Cakupan</h4><p>Model mengasumsikan i dan g tetap selama seluruh periode.</p>
  <h4>Keterkaitan</h4><p>Memberi contoh nyata yang sangat kuat bagi Teorema Resonansi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus deret geometri berpenyebut (i − g) saat g = i sehingga membagi dengan nol.</p>
  </details>
  <details>
  <summary><h3>E. Rekursi Biaya Operasional Bertingkat dan Titik Impas</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan model biaya pemeliharaan tahunan yang meningkat ke rumus akumulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan biaya total akumulatif Kₙ = Kₙ₋₁ + c₀ + c₁n dan mencari kapan melampaui anggaran.</p>
  <h4>Poin bahasan</h4><p>Penggunaan resonansi r = 1 pada suku polinom untuk biaya kumulatif. (Rujukan: Epp, 2020; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>Kₙ = biaya kumulatif tahun ke-n; Bₘₐₖₛ = plafon anggaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan Kₙ memakai tebakan n(A₁n + A₀) = A₁n² + A₀n, lalu selesaikan pertidaksamaan kuadrat Kₙ ≤ Bₘₐₖₛ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: biaya tahun ke-n adalah 10 + 4n (juta rupiah), K₀ = 0 ⇒ Kₙ = 10n + 2n(n+1) = 2n² + 12n. Cek plafon Rp160 juta: 2n² + 12n ≤ 160 ⇒ n ≤ 6 tahun (K₆ = 144, K₇ = 182). Latihan: hitung K₅ hingga K₈.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan nilai waktu uang (diskonto); bila didiskonto, kembali ke Subbab 14A–C.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan membuka perbandingan perilaku homogen vs non-homogen di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis 2n(n+1) sebagai 2n² + n karena lupa mengalikan 2 ke konstanta 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Membandingkan Perilaku Homogen dan Non-Homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara kualitatif dan kuantitatif bagaimana penambahan fungsi pemaksa F(n) mengubah lintasan, titik setimbang, dan kestabilan barisan.</p>
  <details>
  <summary><h3>A. Pergeseran Titik Setimbang (Equilibrium Shift)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana suku konstanta c menggeser titik tetap dari 0 menjadi c/(1 − r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan lintasan aₙ = raₙ₋₁ (menuju 0 saat |r| &lt; 1) dengan aₙ = raₙ₋₁ + c (menuju c/(1 − r)).</p>
  <h4>Poin bahasan</h4><p>Analisis titik tetap a* = ra* + c; interpretasi solusi khusus konstan sebagai keadaan tunak (steady state). (Rujukan: Rosen, 2019; Graham et al., 1994.)</p>
  <h4>Definisi &amp; notasi</h4><p>a* = c / (1 − r) untuk |r| &lt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan apakah |r| &lt; 1. Bila ya, bagian homogen α·rⁿ disebut suku transien yang meluruh ke nol, dan a* menjadi batas jangka panjang barisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 0,6aₙ₋₁ + 8 dengan a₀ = 50. Homogen murni 50(0,6)ⁿ → 0. Non-homogen: a* = 8/0,4 = 20, jadi aₙ = 30(0,6)ⁿ + 20 → 20! Latihan: gambarkan 5 suku pertama kedua barisan.</p>
  <h4>Batas Cakupan</h4><p>Berlaku jika |r| &lt; 1; jika |r| &gt; 1, suku transien justru membesar dominan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan solusi khusus Bab 3 dengan interpretasi dinamika diskrit.</p>
  <h4>Kesalahan umum</h4><p>Mengira jika a₀ = 50 &gt; 20 maka barisan melompati 20; padahal untuk r &gt; 0 pendekatan bersifat monoton.</p>
  </details>
  <details>
  <summary><h3>B. Efek Penguatan Saat r = s (Resonansi vs Pertumbuhan Alami)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pertumbuhan rⁿ (homogen) dengan n·rⁿ (non-homogen resonan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur seberapa cepat faktor pengali n memperbesar barisan dibanding kasus non-resonan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan rasio aₙ(resonan) / aₙ(non-resonan) untuk n = 1, 5, 10, 20; rujukan Rosen (2019) &amp; Graham et al. (1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tumbuh linier O(n) untuk m = 1 dan kuadratik O(n²) untuk m = 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung suku pada n = 1, 5, 10 untuk tiga kasus: homogen rⁿ, non-resonan rⁿ + sⁿ (s &lt; r), dan resonan n·rⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (r = 2): pada n = 10, 2¹⁰ = 1.024, sedangkan 10·2¹⁰ = 10.240 (10× lebih besar!). Pada akar kembar resonan m=2, n²·2¹⁰ = 102.400 (100× lebih besar!). Latihan: bandingkan pada n = 5 dan n = 8.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi laju pertumbuhan; notasi asimtotik formal diperdalam di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memberi makna fisis/intuitif pada faktor nᵐ di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan antara 2ⁿ dan n·2ⁿ tidak signifikan untuk n besar.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas terhadap Perubahan Kondisi Awal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perubahan Δa₀ pada barisan stabil (|r| &lt; 1) vs tidak stabil (|r| &gt; 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek perubahan kecil δ pada kondisi awal terhadap suku ke-n.</p>
  <h4>Poin bahasan</h4><p>Linearitas membuat Δaₙ = δ·rⁿ (terlepas dari F(n)!); konsep kestabilan asimtotik diskrit. (Rujukan: Rosen, 2019; Graham et al., 1994.)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ã₀ = a₀ + δ, maka ãₙ − aₙ = δ·rⁿ (untuk orde satu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan dua solusi total yang memiliki F(n) sama tetapi nilai awal berbeda δ. Suku F(n) saling menghapus sehingga selisihnya murni solusi homogen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Menara Hanoi Hₙ = 2Hₙ₋₁ + 1, mengubah H₀ dari 0 ke 1 menggeser H₁₀ sebesar 1·2¹⁰ = 1.024. Sebaliknya, pada peluruhan 0,5aₙ₋₁ + 10, pergeseran awal δ = 10 menyusut menjadi 10·0,5¹⁰ &lt; 0,01! Latihan: hitung untuk r = 1,2 dan n = 10.</p>
  <h4>Batas Cakupan</h4><p>Analisis kestabilan umum sistem orde k memakai spektral radius dibahas di persamaan beda lanjut.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali mengapa Teorema Dekomposisi Bab 2D sangat berguna di analisis sensitivitas.</p>
  <h4>Kesalahan umum</h4><p>Menyangka keberadaan suku pemaksa F(n) yang besar memengaruhi besarnya selisih ãₙ − aₙ.</p>
  </details>
  <details>
  <summary><h3>D. Osilasi Bertanda: Homogen vs Pemaksa Negatif</h3></summary>
  <p><strong>Catatan:</strong> Mengamati kemunculan pola naik-turun ketika r &lt; 0 atau s &lt; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi apakah barisan bergerak monoton atau berosilasi dari tanda r dan s.</p>
  <h4>Poin bahasan</h4><p>Peran (−1)ⁿ pada amplitudo suku homogen vs suku khusus; contoh osilasi teredam (|r| &lt; 1) dan membesar (|r| &gt; 1). (Rujukan: Rosen, 2019; Graham et al., 1994.)</p>
  <h4>Definisi &amp; notasi</h4><p>r &lt; 0 menghasilkan faktor (−1)ⁿ|r|ⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi tanda dari r (dan basis s pada F(n)). Bila keduanya positif, barisan cenderung monoton (setelah transien); bila salah satu negatif, cek suku mana yang dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = −0,5aₙ₋₁ + 12, a₀ = 0 ⇒ aₙ = 8 − 8(−0,5)ⁿ. Suku-sukunya: 0, 12, 6, 9, 7,5, 8,25 (berosilasi mendekati 8!). Latihan: bandingkan dengan aₙ = +0,5aₙ₋₁ + 4, a₀ = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis bifurkasi atau peta logistik non-linear.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tanda negatif Bab 4D dengan perilaku visual barisan.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan barisan berosilasi pasti tidak konvergen padahal −0,5 menghasilkan osilasi teredam.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Tabel Perbandingan Homogen vs Non-Homogen</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel perbandingan enam dimensi agar perbedaan kedua keluarga rekursi terpatri jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan definisi, struktur solusi, efek kondisi awal, dan kestabilan kedua tipe secara ringkas.</p>
  <h4>Poin bahasan</h4><p>Enam dimensi: F(n), solusi umum, solusi nol (a₀=0), peran a₀, titik tetap, dan potensi resonansi. (Rujukan: Rosen, 2019; Graham et al., 1994.)</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel 6 baris × 2 kolom (Homogen vs Non-Homogen).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi dan uji pemahaman setiap baris dengan satu contoh numerik minimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penting: jika semua kondisi awal 0, solusi homogen selalu identik 0 (aₙ ≡ 0), sedangkan solusi non-homogen tetap hidup (contoh Menara Hanoi H₀=0 tetap menghasilkan 0,1,3,7,…!). Latihan: berikan satu contoh orde dua dengan a₀=a₁=0 yang tetap bertumbuh.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai sintesis Bab 15 menuju Bab 16 (Dominasi Jangka Panjang).</p>
  <h4>Keterkaitan</h4><p>Mengokohkan pemahaman konseptual sebelum estimasi asimtotik.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan aₙ = 0 bila semua kondisi awal 0 pada rekursi non-homogen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Analisis Pertumbuhan Jangka Panjang dan Dominasi Suku</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara menaksir laju pertumbuhan asimtotik aₙ untuk n besar berdasarkan perbandingan magnitudo akar karakteristik |rᵢ| dan basis pemaksa |s|.</p>
  <details>
  <summary><h3>A. Hierarki Dominasi Suku Eksponensial dan Polinom</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan kekuatan pertumbuhan konstanta ≪ polinom ≪ eksponensial ≪ resonan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan suku tunggal dominan pada rumus tertutup panjang saat n → ∞.</p>
  <h4>Poin bahasan</h4><p>Urutan pertumbuhan: 1 ≪ n ≪ n² ≪ … ≪ s₁ⁿ ≪ n·s₁ⁿ ≪ s₂ⁿ (untuk 1 lebih kecil dari s₁ dan s₁ lebih kecil dari s₂). Sumber: Johnsonbaugh (2018, Bagian 7.3).</p>
  <h4>Definisi &amp; notasi</h4><p>f(n) mendominasi g(n) bila lim_{n→∞} |g(n)/f(n)| = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan basis eksponensial terbesar max(|rᵢ|, |s|) terlebih dahulu. Jika ada yang seri, pilih pangkat n terbesar sebagai pemenang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aₙ = −2ⁿ + 3·3ⁿ + 16·4ⁿ, basis terbesar adalah 4 ⇒ suku dominan 16·4ⁿ = Θ(4ⁿ). Pada aₙ = 5n²·2ⁿ + 100·3ⁿ, meskipun n² besar, basis 3 &gt; 2 sehingga 100·3ⁿ mendominasi untuk n besar! Latihan: urutkan n⁵, 2ⁿ, n·2ⁿ, dan 1,5ⁿ.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk menaksir n besar; untuk n kecil (n &lt; 10), konstanta pengali bisa lebih berpengaruh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumus tertutup Bab 8–13 dengan notasi asimtotik Θ(·).</p>
  <h4>Kesalahan umum</h4><p>Mengira koefisien besar 1000·2ⁿ selalu lebih besar dari 0,01·3ⁿ untuk semua n.</p>
  </details>
  <details>
  <summary><h3>B. Dominasi Bagian Homogen vs Bagian Pemaksa</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan |rₘₐₓ| terhadap |s| untuk menentukan siapa pengendali jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi orde Θ(aₙ) tanpa harus menghitung semua konstanta SPL αᵢ terlebih dahulu.</p>
  <h4>Poin bahasan</h4><p>Tiga rezim perbandingan |rₘₐₓ| terhadap |s|: homogen menang saat |rₘₐₓ| melebihi |s|, pemaksa menang saat |s| melebihi |rₘₐₓ|, dan resonansi menang saat keduanya sama. Sumber: Johnsonbaugh (2018); Rosen (2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Θ(aₙ) = Θ(n^{p}·Mⁿ) dengan M = max(|rₘₐₓ|, |s|).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari |rₘₐₓ| dari akar karakteristik dan |s| dari F(n) (s = 1 bila F(n) polinom). Bandingkan langsung untuk mendapat kelas Θ(aₙ) dalam 5 detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 3aₙ₋₁ + n²·2ⁿ ⇒ |r| = 3 &gt; |s| = 2 ⇒ homogen menang, Θ(3ⁿ). Sebaliknya, aₙ = 2aₙ₋₁ + n²·3ⁿ ⇒ |s| = 3 &gt; |r| = 2 ⇒ pemaksa menang, Θ(n²·3ⁿ). Latihan: tentukan Θ untuk bₙ = 4bₙ₋₁ − 4bₙ₋₂ + n·2ⁿ.</p>
  <h4>Batas Cakupan</h4><p>Asumsi koefisien suku dominan αᵢ atau A tidak kebetulan nol akibat kondisi awal khusus.</p>
  <h4>Keterkaitan</h4><p>Sangat praktis untuk memeriksa kelogisan jawaban rumus tertutup Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan rezim pemaksa menang ketika |r| = |s| tanpa menambahkan faktor resonansi nᵐ.</p>
  </details>
  <details>
  <summary><h3>C. Kasus Suku Khusus Berbasis Pecahan (|s| &lt; 1)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pemaksa meluruh menjadi tak signifikan ketika |r| ≥ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir perilaku jangka panjang saat gangguan luar mereda secara eksponensial.</p>
  <h4>Poin bahasan</h4><p>Peluruhan (1/2)ⁿ → 0; perbedaan perilaku saat |r| melebihi 1, sama dengan 1, dan kurang dari 1. Sumber: Rosen (2019); Johnsonbaugh (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>lim_{n→∞} sⁿ = 0 untuk |s| &lt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah basis pemaksa memenuhi |s| &lt; 1. Bila ya, suku pemaksa menghilang menuju 0; perilaku akhir dikendalikan penuh oleh akar r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = aₙ₋₁ + (1/2)ⁿ, a₀ = 1 ⇒ aₙ = 3 − 2(1/2)ⁿ → 3 (menuju batas konstan!). Latihan: cari limit lim_{n→∞} bₙ untuk bₙ = 0,8bₙ₋₁ + (0,5)ⁿ, b₀ = 10.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup gangguan tak-eksponensial seperti 1/n (deret harmonik divergen!).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis rezim Bab 16B untuk basis |s| &lt; 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua suku pemaksa yang mengecil pasti membuat jumlah akumulatifnya terbatas (lupa pengecualian 1/n).</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Waktu Tempuh Algoritma Rekursif</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan taksiran rekursi non-homogen ke kompleksitas waktu algoritma sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan relasi rekursi T(n) = T(n−1) + n dan T(n) = 2T(n−1) + 1 ke kompleksitas Θ(n²) dan Θ(2ⁿ).</p>
  <h4>Poin bahasan</h4><p>Relasi pengurangan satu (decrease-by-one) pada Insertion Sort terburuk dan Menara Hanoi; rujukan Johnsonbaugh (2018, Bagian 7.3).</p>
  <h4>Definisi &amp; notasi</h4><p>T(n) = T(n−1) + c·n ⇒ Θ(n²); T(n) = 2T(n−1) + c ⇒ Θ(2ⁿ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis relasi waktu tempuh, selesaikan bagian homogen &amp; khusus (memakai aturan resonansi jika perlu), lalu ambil suku dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: algoritma yang memproses n elemen lalu memanggil diri sendiri 1 kali untuk n−1 elemen: T(n) = T(n−1) + n ⇒ T(n) = n(n+1)/2 = Θ(n²). Untuk 2 panggilan (Hanoi): Θ(2ⁿ). Latihan: taksir T(n) = 2T(n−1) + n.</p>
  <h4>Batas Cakupan</h4><p>Rekursi divide-and-conquer T(n) = aT(n/b) + f(n) (Teorema Master) berada di ranah Analisis Algoritma/Ilmu Komputer, bukan koefisien konstan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan relevansi langsung Buku 15 bagi pembaca bidang Ilmu Komputer.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan T(n) = 2T(n−1) + 1 (eksponensial) dengan T(n) = 2T(n/2) + n (O(n log n)).</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Cepat Nilai Besar Menggunakan Suku Dominan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung galat relatif ketika menaksir aₙ hanya dengan satu suku dominan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung persentase selisih antara nilai eksak dan aproksimasi suku dominan.</p>
  <h4>Poin bahasan</h4><p>Definisi galat relatif |aₙ − aₙ_dom| / |aₙ| × 100%; contoh konkret pada n = 5 dan n = 10. (Rujukan: Johnsonbaugh, 2018; Rosen, 2019.)</p>
  <h4>Definisi &amp; notasi</h4><p>ε_rel = |aₙ − aₙ_dom| / |aₙ|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai eksak aₙ dan nilai suku dominannya, lalu hitung ε_rel untuk melihat seberapa cepat aproksimasi menjadi akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hₙ = 2ⁿ − 1. Pada n = 5: eksak 31, dominan 32, ε_rel = 1/31 ≈ 3,2%. Pada n = 10: eksak 1023, dominan 1024, ε_rel = 1/1023 &lt; 0,1%! Latihan: hitung ε_rel untuk aₙ = 3ⁿ − 2ⁿ pada n = 4 dan n = 8.</p>
  <h4>Batas Cakupan</h4><p>Berguna untuk estimasi cepat; jangan dipakai bila soal menuntut nilai eksak.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan mengantarkan ke teknik transformasi alternatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aproksimasi suku dominan pada kasus ketika suku kedua masih bernilai separuh suku pertama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Metode Substitusi Variabel dan Reduksi ke Homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan dua teknik alternatif elegan—pergeseran variabel dan eliminasi F(n)—yang menyederhanakan rekursi non-homogen menjadi homogen.</p>
  <details>
  <summary><h3>A. Substitusi Pergeseran uₙ = aₙ + d untuk Konstanta</h3></summary>
  <p><strong>Catatan:</strong> Mengubah aₙ = raₙ₋₁ + c menjadi uₙ = ruₙ₋₁ dengan menggeser titik nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan Menara Hanoi dan rekursi konstanta hanya dalam 3 baris tanpa menghafal rumus khusus.</p>
  <h4>Poin bahasan</h4><p>Teknik Graham et al. (1994, Bagian 1.1) untuk Tₙ = 2Tₙ₋₁ + 1 ⇒ Uₙ = Tₙ + 1 ⇒ Uₙ = 2Uₙ₋₁.</p>
  <h4>Definisi &amp; notasi</h4><p>uₙ = aₙ − a* dengan a* = c/(1 − r).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan konstanta d ke kedua ruas sedemikian rupa sehingga uₙ = r·uₙ₋₁. Selesaikan uₙ = u₀·rⁿ, lalu kembalikan aₙ = uₙ − d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hₙ = 2Hₙ₋₁ + 1, H₀ = 0. Tambah 1: (Hₙ+1) = 2(Hₙ₋₁+1). Misal Uₙ = Hₙ + 1 ⇒ U₀ = 1, Uₙ = 2ⁿ ⇒ Hₙ = 2ⁿ − 1. Latihan: gunakan trik yang sama untuk aₙ = 3aₙ₋₁ + 10, a₀ = 2.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku mudah jika F(n) = c (dengan r ≠ 1) atau polinom sederhana.</p>
  <h4>Keterkaitan</h4><p>Memberi perspektif alternatif yang memperkuat pemahaman terhadap solusi khusus konstan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan kembali konstanta d di langkah akhir sehingga menjawab uₙ alih-alih aₙ.</p>
  </details>
  <details>
  <summary><h3>B. Eliminasi Suku Konstan dengan Pengurangan Berurutan</h3></summary>
  <p><strong>Catatan:</strong> Mengurangkan persamaan ke-(n−1) dari persamaan ke-n untuk memusnahkan konstanta F(n) = c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaikkan orde rekursi sebesar 1 untuk menghilangkan F(n) konstan sepenuhnya.</p>
  <h4>Poin bahasan</h4><p>Metode beda hingga (finite difference): dari aₙ − c₁aₙ₋₁ = c dan aₙ₋₁ − c₁aₙ₋₂ = c diperoleh aₙ − (c₁+1)aₙ₋₁ + c₁aₙ₋₂ = 0. (Rujukan: Graham et al., 1994; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial karakteristik baru menjadi (r − 1)·P(r) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis relasi untuk indeks n dan indeks n − 1. Kurangkan persamaan kedua dari yang pertama; suku c saling menghilangkan. Tambah 1 kondisi awal dari relasi asli (hitung a₁ atau a₂) dan selesaikan secara homogen (Buku 14)!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hₙ = 2Hₙ₋₁ + 1, H₀ = 0 ⇒ H₁ = 1. Kurangkan: Hₙ − Hₙ₋₁ = 2(Hₙ₋₁ − Hₙ₋₂) ⇒ Hₙ = 3Hₙ₋₁ − 2Hₙ₋₂. Akar 1 dan 2 ⇒ Hₙ = α₁ + α₂·2ⁿ; dari H₀=0, H₁=1 didapat Hₙ = 2ⁿ − 1! Latihan: coba pada bₙ = 3bₙ₋₁ − 4, b₀ = 3.</p>
  <h4>Batas Cakupan</h4><p>Menaikkan orde menambah jumlah kondisi awal yang diperlukan (wajib hitung suku tambahan dari relasi asli).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara mendalam mengapa akar r = 1 muncul pada kasus konstanta Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung nilai awal tambahan dari relasi asli sebelum menyelesaikan relasi homogen baru.</p>
  </details>
  <details>
  <summary><h3>C. Eliminasi Suku Eksponensial c · sⁿ</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan persamaan indeks n − 1 dengan s lalu mengurangkannya untuk melenyapkan c·sⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mereduksi rekursi dengan F(n) = c·sⁿ menjadi rekursi homogen berorde k + 1.</p>
  <h4>Poin bahasan</h4><p>Operator annihilator (E − s); kemunculan faktor (r − s) pada persamaan karakteristik baru. (Rujukan: Graham et al., 1994; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ − s·aₙ₋₁ melenyapkan c·sⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis persamaan ke-n dan s kali persamaan ke-(n−1), lalu kurangkan. Suku c·sⁿ lenyap sempurna! Selesaikan homogen berakar {r₁,…,rₖ, s} dengan k + 1 kondisi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aₙ = 2aₙ₋₁ + 3ⁿ, a₀ = 1 ⇒ a₁ = 5. Kalikan persamaan n−1 dengan 3: 3aₙ₋₁ = 6aₙ₋₂ + 3ⁿ. Kurangkan: aₙ − 5aₙ₋₁ + 6aₙ₋₂ = 0! Akar 2 dan 3 ⇒ aₙ = α₁·2ⁿ + α₂·3ⁿ. Latihan: cari α₁, α₂ dari a₀=1, a₁=5.</p>
  <h4>Batas Cakupan</h4><p>Tidak disarankan untuk polinom derajat tinggi karena orde membengkak cepat.</p>
  <h4>Keterkaitan</h4><p>Menjembatani metode koefisien tak tentu Bab 4 dengan teori operator linear lanjut.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan persamaan ke-(n−1) tanpa mengalikannya terlebih dahulu dengan basis s.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi Logaritma dan Pergantian Variabel Non-Linear</h3></summary>
  <p><strong>Catatan:</strong> Mengenali rekursi perkalian seperti bₙ = bₙ₋₁² · 2 yang dapat diubah menjadi linear non-homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah relasi perkalian tertentu menjadi rekursi linear non-homogen dengan substitusi aₙ = log₂(bₙ).</p>
  <h4>Poin bahasan</h4><p>Linearisasi rekursi pangkat/perkalian (Rosen, 2019; Grimaldi, 2004); mengembalikan hasil lewat eksponensiasi.</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ = log_b(xₙ) mengubah perkalian menjadi penjumlahan dan pangkat menjadi pengali koefisien.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil logaritma kedua ruas dengan basis yang cocok, ganti log(xₙ) dengan variabel baru aₙ, selesaikan sebagai rekursi linear non-homogen (Buku 15), lalu pangkatkan kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: xₙ = 4·xₙ₋₁² dengan x₀ = 1. Ambil log₂: aₙ = 2aₙ₋₁ + 2, a₀ = 0 ⇒ aₙ = 2·2ⁿ − 2 = 2ⁿ⁺¹ − 2. Maka xₙ = 2^{2ⁿ⁺¹ − 2}! Cek: x₁ = 4·1² = 4 = 2²; x₂ = 4·16 = 64 = 2⁶. Latihan: selesaikan xₙ = 3·xₙ₋₁³, x₀ = 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya berhasil bila tidak ada penjumlahan antar-suku xₙ₋ᵢ di dalam persamaan asli.</p>
  <h4>Keterkaitan</h4><p>Memperluas daya guna metode Buku 15 di luar batas bentuk linear polos.</p>
  <h4>Kesalahan umum</h4><p>Lupa melakukan transformasi balik (eksponensiasi) sehingga berhenti pada jawaban aₙ bukan xₙ.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Konseptual Menuju Fungsi Pembangkit (Buku 16)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara singkat bagaimana deret kuasa menyatukan kondisi awal dan F(n) dalam satu persamaan aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan peralihan dari metode Buku 15 ke Buku 16 tanpa mempelajari detail ekstraksi koefisien.</p>
  <h4>Poin bahasan</h4><p>Definisi singkat G(x) = ∑aₙxⁿ; keunggulan otomatis menyerap F(n) dan kondisi awal sekaligus. (Rujukan: Graham et al., 1994; Grimaldi, 2004.)</p>
  <h4>Definisi &amp; notasi</h4><p>G(x) = ∑_{n=0}^{∞} aₙxⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan satu contoh mini (Menara Hanoi) hingga bentuk G(x) = x/[(1−x)(1−2x)] saja sebagai pengantar ke Buku 16.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hₙ = 2Hₙ₋₁ + 1, H₀ = 0 ⇒ G(x) − 2xG(x) = x/(1−x) ⇒ G(x) = x/[(1−x)(1−2x)]. Dekomposisi pecahan parsial dan ekstraksi koefisien diserahkan seluruhnya ke Buku 16!</p>
  <h4>Batas Cakupan</h4><p>Batas tegas: Buku 15 TIDAK mengajarkan aljabar deret kuasa atau aturan ekstraksi koefisien.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebagai jembatan bersih menuju Buku 16 (Fungsi Pembangkit untuk Penghitungan).</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan pemecahan pecahan parsial penuh sehingga menduplikasi materi Bab 9–10 Buku 16.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu: Jadwal Cicilan Tetap dan Menara Hanoi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh alur L1–L5 pada dua kajian kasus klasik yang kontras: amortisasi cicilan tetap (keuangan, |r|&gt;1, konstan negatif) dan Menara Hanoi (diskrit klasik, r=2, c=+1).</p>
  <details>
  <summary><h3>A. Kajian Kasus 1: Perumusan Masalah Cicilan Tetap</h3></summary>
  <p><strong>Catatan:</strong> Menyusun model pinjaman lengkap beserta seluruh asumsi bunga, tenor, dan jadwal bayar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan deskripsi pinjaman bank nyata ke relasi Bₙ = (1+i)Bₙ₋₁ − C beserta syarat batas B₀ dan B_N.</p>
  <h4>Poin bahasan</h4><p>Studi kasus numerik: pinjaman pokok B₀ = Rp60.000.000, bunga flat efektif 1%/bulan (i = 0,01), tenor N = 60 bulan (5 tahun). (Rujukan: Graham et al., 1994; Rosen, 2019.)</p>
  <h4>Definisi &amp; notasi</h4><p>Bₙ = sisa pokok akhir bulan ke-n; i = 0,01; N = 60; C = cicilan tetap bulanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat semua asumsi (bunga tetap bulanan, tanpa denda, pembayaran tepat waktu), tulis relasi Bₙ = 1,01Bₙ₋₁ − C, dan syarat lunas B₆₀ = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tentukan syarat minimal agar utang berkurang setiap bulan: C &gt; 0,01 × 60.000.000 = Rp600.000/bulan. Latihan: rumuskan relasi serupa untuk pinjaman 36 bulan dengan bunga 0,8%/bulan.</p>
  <h4>Batas Cakupan</h4><p>Model ini bersifat edukatif matematis; pinjaman bank nyata dapat melibatkan bunga anuitas vs flat, biaya provisi, dan pembulatan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan model Bab 14B pada skala kasus riil.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan bunga 12% per tahun dengan bunga flat total, padahal bunga efektif bulanan yang dipakai adalah 1%/bulan.</p>
  </details>
  <details>
  <summary><h3>B. Kajian Kasus 1: Penyelesaian Lengkap &amp; Jadwal Amortisasi</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan L1–L5 untuk mendapatkan rumus Bₙ, nilai cicilan C, dan tabel 4 bulan pertama serta 2 bulan terakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung cicilan C, proporsi bunga vs pokok di tiap bulan, dan memverifikasi B₆₀ = 0.</p>
  <h4>Poin bahasan</h4><p>Evaluasi numerik (1,01)⁶⁰ ≈ 1,8166967; C = 60.000.000 × 0,01 × 1,8166967 / 0,8166967 ≈ Rp1.334.667/bulan. (Rujukan: Graham et al., 1994; Rosen, 2019.)</p>
  <h4>Definisi &amp; notasi</h4><p>Porsi bunga bulan ke-n = i·Bₙ₋₁; porsi pokok = C − i·Bₙ₋₁.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung C dari rumus tertutup, lalu buat tabel amortisasi untuk bulan 1, 2, 3, dan 60 guna memverifikasi keseimbangan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bulan 1: bunga Rp600.000, pokok Rp734.667, sisa B₁ = Rp59.265.333. Bulan 2: bunga Rp592.653, pokok Rp742.014, sisa B₂ = Rp58.523.320. Latihan: hitung baris Bulan 3 dan cek total bunga selama 60 bulan (≈ Rp20.080.012).</p>
  <h4>Batas Cakupan</h4><p>Pembulatan rupiah terdekat pada praktik perbankan biasanya disesuaikan di cicilan bulan ke-60.</p>
  <h4>Keterkaitan</h4><p>Membuktikan keandalan rumus tertutup Bab 3C &amp; Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung porsi bunga tetap Rp600.000 setiap bulan alih-alih mengalikan 0,01 pada sisa pokok Bₙ₋₁.</p>
  </details>
  <details>
  <summary><h3>C. Kajian Kasus 1: Analisis Skenario Perubahan Bunga &amp; Tenor</h3></summary>
  <p><strong>Catatan:</strong> Menguji sensitivitas cicilan C dan total bunga terhadap variasi tenor (36 vs 60 bulan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan trade-off antara memperpanjang tenor (cicilan ringan) dan total bunga yang dibayar.</p>
  <h4>Poin bahasan</h4><p>Analisis perbandingan kuantitatif: skenario tenor 36 bulan vs 60 bulan pada pokok Rp60 juta, bunga 1%/bulan. (Rujukan: Graham et al., 1994; Rosen, 2019.)</p>
  <h4>Definisi &amp; notasi</h4><p>Total bunga = N·C − B₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ulang C dengan (1,01)³⁶ ≈ 1,4307688 untuk N = 36, bandingkan C dan total bunga dengan skenario N = 60.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada N = 36 bulan, C ≈ Rp1.992.859/bulan dan total bunga ≈ Rp11.742.909 (hemat ~Rp8,34 juta bunga dibanding tenor 60 bulan!). Latihan: evaluasi skenario pelunasan dipercepat dengan tambahan cicilan Rp200.000/bulan.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan analisis peluang gagal bayar atau investasi alternatif dana selisih.</p>
  <h4>Keterkaitan</h4><p>Menutup Kajian Kasus 1 dan melengkapi analisis sensitivitas Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan memperpanjang tenor dua kali lipat otomatis melipatgandakan cicilan separuhnya.</p>
  </details>
  <details>
  <summary><h3>D. Kajian Kasus 2: Menara Hanoi dan Variasi Non-Standar</h3></summary>
  <p><strong>Catatan:</strong> Menuntaskan kajian kasus klasik Hₙ = 2Hₙ₋₁ + 1 beserta variasi aturan biaya ganda/berbobot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan Menara Hanoi standar maupun variasi Hₙ = 2Hₙ₋₁ + 2 (cakram ganda) dan membuktikan optimalitasnya.</p>
  <h4>Poin bahasan</h4><p>Rujukan primer Graham et al. (1994, Bagian 1.1) dan Epp (2020); bukti induksi lengkap Hₙ = 2ⁿ − 1.</p>
  <h4>Definisi &amp; notasi</h4><p>H₀ = 0; Hₙ = 2Hₙ₋₁ + 1 (standar); Dₙ = 2Dₙ₋₁ + 2 (cakram ganda berpasangan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan standar memakai L1–L5, lalu terapkan substitusi atau tebakan untuk variasi Dₙ dan variasi dengan aturan warna/bobot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Dₙ = 2Dₙ₋₁ + 2 dengan D₀ = 0 ⇒ Dₙ⁽ᵖ⁾ = −2, α = 2 ⇒ Dₙ = 2ⁿ⁺¹ − 2 = 2(2ⁿ − 1) (cek: n=1→2, n=2→6, n=3→14). Latihan: selesaikan variasi larangan pindah langsung antara tiang A dan C: Mₙ = 3Mₙ₋₁ + 2, M₀ = 0 ⇒ Mₙ = 3ⁿ − 1!</p>
  <h4>Batas Cakupan</h4><p>Masalah Frame-Stewart untuk 4 tiang berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konteks awal Bab 1E, metode Bab 3, verifikasi induksi Bab 9B, dan trik Bab 17A.</p>
  <h4>Kesalahan umum</h4><p>Menyangka variasi larangan pindah A↔C tetap memiliki basis 2 (padahal menjadi 3ⁿ − 1).</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Akhir Buku &amp; Transisi ke Buku 16</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh penguasaan Buku 15 dan menyiapkan transisi terarah ke Buku 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kesiapan dirinya dalam seluruh aspek solusi rekursi linear non-homogen sebelum melangkah ke fungsi pembangkit.</p>
  <h4>Poin bahasan</h4><p>Peta kompetensi 18 bab: identifikasi F(n), dekomposisi, tebakan, resonansi, superposisi, kondisi awal, verifikasi, pemodelan, dan analisis jangka panjang. (Rujukan: Graham et al., 1994; Rosen, 2019.)</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga capaian utama: Akurat pada L1–L5, bebas kesalahan resonansi, terverifikasi numerik &amp; induksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau daftar 5 keterampilan inti. Bila seluruhnya dikuasai, lanjutkan ke Buku 16 (Fungsi Pembangkit untuk Penghitungan) untuk menangani deret formal dan konvolusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh refleksi: dari satu konsep tunggal (aₙ = aₙ⁽ʰ⁾ + aₙ⁽ᵖ⁾), pembaca telah menuntaskan seluruh variasi dari Hₙ = 2ⁿ − 1 hingga jadwal amortisasi 60 bulan. Latihan akhir: buat satu soal rekursi non-homogen ber-resonansi m = 1, selesaikan lengkap L1–L5, dan buktikan dengan induksi.</p>
  <h4>Batas Cakupan</h4><p>Menjaga transisi rapi tanpa membocorkan materi detail Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 15 dalam rumpun 03. Rekursi dan Fungsi Pembangkit dan menyerahkan estafet ke Buku 16.</p>
  <h4>Kesalahan umum</h4><p>Melompat ke Buku 16 sebelum benar-benar menguasai penerapan kondisi awal pada solusi total.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Seluruh rujukan akademik berikut telah diverifikasi identitas edisi, bab/seksi, penerbit, dan nomor ISBN-nya untuk mendukung isi Brief Buku 15.</p>
<ol>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em> (5th ed., Sections 5.7–5.8: Solving Recurrence Relations by Iteration &amp; Second-Order Linear Homogeneous Recurrence Relations). Boston: Cengage Learning. ISBN 978-1-337-69419-3.</li>
  <li>Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994). <em>Concrete Mathematics: A Foundation for Computer Science</em> (2nd ed., Chapter 1: Recurrent Problems). Boston: Addison-Wesley. ISBN 978-0-201-55802-9.</li>
  <li>Grimaldi, R. P. (2004). <em>Discrete and Combinatorial Mathematics: An Applied Introduction</em> (5th ed., Chapter 10: Recurrence Relations). Boston: Pearson Education. ISBN 0-201-72634-3.</li>
  <li>Johnsonbaugh, R. (2018). <em>Discrete Mathematics</em> (8th ed., Chapter 7: Recurrence Relations, Sections 7.1–7.3). Pearson. ISBN 978-0-321-96468-7.</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed., Section 8.2: Solving Linear Recurrence Relations, p. 540). New York: McGraw-Hill Education. ISBN 978-1-259-67651-2.</li>
</ol>
</details>
