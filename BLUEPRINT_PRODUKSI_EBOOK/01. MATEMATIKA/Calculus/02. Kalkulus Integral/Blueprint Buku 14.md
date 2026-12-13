<h1>Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata: Besaran Kumulatif pada Satu Peubah</h1>

<p><strong>Catatan:</strong> Batas: buku ini menerapkan integral tentu pada besaran fisis satu peubah, yaitu kerja, massa dan pusat massa, serta nilai rata-rata fungsi. Geometri murni berupa luas, volume, dan panjang busur menjadi milik Buku 13, integral tak wajar menjadi milik Buku 12, teknik integrasi yang dipakai menjadi milik Buku 11, probabilitas beserta nilai harapannya menjadi milik cabang Probabilitas, analisis data menjadi milik cabang Statistika, dan integrasi peubah banyak menjadi milik Buku 19. Penurunan hukum fisika tidak dituntut di sini; yang dibangun adalah penerjemahan besaran fisis menjadi integral.</p>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Batas Cakupan:</strong> Buku “Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata” menguraikan 20 bab berikut: Bab 1 Pengantar Besaran Kumulatif; Bab 2 Kerja oleh Gaya Tetap dan Gaya yang Berubah; Bab 3 Kerja Pegas dan Gaya Pemulih; Bab 4 Kerja pada Gerak Satu Dimensi dan Kaitan Energi; Bab 5 Massa Kawat dan Kepadatan Linear; Bab 6 Massa Pelat Tipis dan Kepadatan Permukaan; Bab 7 Pusat Massa Kawat dan Pelat; Bab 8 Nilai Rata-Rata Fungsi pada Selang Tertutup; Bab 9 Sifat Nilai Rata-Rata dan Teorema Nilai Rata-Rata Integral; Bab 10 Nilai Rata-Rata pada Model Ekonomi dan Sosial; Bab 11 Media dengan Kepadatan Tidak Seragam; Bab 12 Tekanan dan Gaya Hidrostatis pada Permukaan Tegak; Bab 13 Kerja Memompa Fluida dari Tangki; Bab 14 Kerja Memompa dan Pemilihan Sumbu Acuan; Bab 15 Kesalahan Umum Model, Satuan, dan Batas Integral; Bab 16 Peta Keputusan Pemilihan Model Integral; Bab 17 Verifikasi Hasil melalui Uji Skala dan Pendekatan Kasar; Bab 18 Aplikasi Terpadu Kerja, Massa, dan Rata-Rata dalam Satu Sistem; Bab 19 Tinjauan Terpadu Besaran Kumulatif; Bab 20 Studi Kasus: Menghitung Kerja, Massa, dan Rata-Rata dari Pengukuran. Kedua puluh bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 02. Kalkulus Integral — Buku 09 Integral Tak Tentu dan Antiturunan, Buku 10 Integral Tentu dan Teorema Dasar Kalkulus, Buku 11 Teknik Integrasi, Buku 12 Integral Tak Wajar, Buku 13 Aplikasi Integral pada Luas, Volume, dan Panjang Kurva — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 05 pada rumpun 01 memuat optimasi yang menjadi prasyarat pemilihan model.</p>

<details>
<summary><h2>Bab 1: Pengantar Besaran Kumulatif: Dari Laju Menuju Total</h2></summary>
<p><strong>Catatan:</strong> Buku ini mengubah laju menjadi total, dan total menjadi besaran fisis. Bab pembuka menetapkan pola itu pada besaran sederhana sebelum masuk ke kerja, massa, dan nilai rata-rata.</p>

<details>
<summary><h3>A. Pola laju menjadi total</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bagaimana besaran kumulatif dibangun dengan mengalikan laju sesaat dengan selang kecil peubah bebas lalu menjumlahkannya sebagai integral tentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan pola laju menjadi total, lalu menerapkannya pada satu besaran sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Laju sebagai integran</li>
<li>Total sebagai integral pada selang</li>
<li>Contoh laju 3 liter per menit selama 4 menit</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Besaran kumulatif dihitung dengan menjumlahkan laju pada setiap potongan waktu. Jumlah itulah integral laju pada selang yang bersangkutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus dasar: Q = ∫<sub>a</sub><sup>b</sup> r(t) dt, dengan r(t) laju perubahan dan dt elemen selang. Prosedur: identifikasi peubah bebas dan batas [a, b], tuliskan laju r(t), bentuk potongan r(t) Δt, lalu integralkan dari a ke b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: laju tetap r(t) = 3 L/menit pada [0, 4] memberi Q = ∫<sub>0</sub><sup>4</sup> 3 dt = [3t]<sub>0</sub><sup>4</sup> = 12 L; untuk laju berubah r(t) = 2t L/menit pada [0, 4], Q = ∫<sub>0</sub><sup>4</sup> 2t dt = [t²]<sub>0</sub><sup>4</sup> = 16 L. Latihan: hitung total aliran untuk r(t) = 2,5 L/menit pada [0, 6]. Kunci singkat: Q = ∫<sub>0</sub><sup>6</sup> 2,5 dt = 15 L.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas laju yang berubah secara acak; bentuk itu memerlukan model statistik.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Buku 10 Bab 9 dan menjadi pola dasar buku ini. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §5.4 (pola laju menjadi total). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §1.4 (pola laju menjadi total).</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan laju pada satu saat dengan seluruh selang, padahal lajunya berubah.</p>

</details>

<details>
<summary><h3>B. Satuan hasil integral besaran fisis</h3></summary>
<p><strong>Catatan:</strong> Memeriksa keselarasan satuan antara integran, diferensial, dan hasil integral besaran fisis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa satuan hasil integral besaran fisis, lalu menemukan sumber ketidaksesuaiannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satuan integran dikali satuan diferensial</li>
<li>Contoh gaya kali jarak menjadi kerja</li>
<li>Pemeriksaan satuan sebelum pelaporan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Satuan hasil integral adalah hasil kali satuan integran dan satuan diferensial. Pemeriksaan itu menangkap kekeliruan konversi sebelum angkanya dilaporkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan satuan: satuan(∫ f(x) dx) = satuan(f(x)) × satuan(dx). Prosedur: tuliskan satuan f(x) dan dx secara eksplisit, kalikan keduanya, lalu pastikan satuan hasil sesuai dengan besaran sasaran (misalnya N × m = J, atau g/cm × cm = g).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: gaya F = 5 N sepanjang Δx = 3 m memberi W = ∫<sub>0</sub><sup>3</sup> 5 dx = 15 N·m = 15 J. Latihan: tentukan satuan hasil ∫ ρ(x) dx bila ρ dalam g/cm dan x dalam cm. Kunci singkat: (g/cm) × cm = gram (g).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas sistem satuan non-SI; konversinya mengikuti faktor baku.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi keterampilan satuan. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §5.4 (satuan hasil integral besaran fisis). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §1.4 (satuan hasil integral besaran fisis).</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan hasil tanpa satuan, sehingga angkanya tidak dapat ditafsirkan.</p>

</details>

<details>
<summary><h3>C. Gagasan potongan pada besaran fisis</h3></summary>
<p><strong>Catatan:</strong> Memeriksa cara memotong objek fisis menjadi elemen tipis agar besaran pada tiap potongan dapat dianggap seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan gagasan potongan pada besaran fisis, lalu menyusun integralnya dari potongan itu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Potongan kecil dengan besar sumbangan sendiri</li>
<li>Penjumlahan potongan menjadi integral</li>
<li>Contoh potongan air pada tangki</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Besaran fisis dibangun dari potongan kecil yang masing-masing memberi sumbangan. Penjumlahan sumbangan itu menjadi integral, dan batasnya mengikuti bentuk bendanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk potongan: ΔQ ≈ q(x<sub>i</sub>*) Δx, lalu Q = lim<sub>n→∞</sub> Σ q(x<sub>i</sub>*) Δx = ∫<sub>a</sub><sup>b</sup> q(x) dx. Prosedur: pilih arah pemotongan, nyatakan ukuran geometri dan besaran fisis potongan sebagai fungsi satu peubah, susun jumlah Riemann, lalu ubah menjadi integral tentu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: potongan lapisan air setebal Δy pada luas A = 2 m², massa jenis ρ = 1.000 kg/m³, dan jarak angkat (4 − y) m memberi ΔW = 1.000 × 9,8 × 2 × (4 − y) Δy = 19.600(4 − y) Δy J. Latihan: susun elemen massa Δm kawat dengan kepadatan λ(x) = 3x g/cm pada tebal Δx. Kunci singkat: Δm = 3x Δx g.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas potongan yang tidak seragam arahnya; bentuk itu di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi gagasan pokok buku ini. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §5.4 (gagasan potongan pada besaran fisis). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §1.4 (gagasan potongan pada besaran fisis).</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan potongan tanpa memperhatikan bahwa sumbangannya berbeda-beda.</p>

</details>

<details>
<summary><h3>D. Membaca besaran dari soal cerita</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penerjemahan informasi verbal dalam soal cerita menjadi fungsi integran, batas integrasi, dan satuan baku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilah laju, selang, dan satuan pada soal cerita, lalu menyusun integral yang sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan laju dan selang pada cerita</li>
<li>Satuan yang menyertai setiap besaran</li>
<li>Contoh aliran air dan kawat bermassa</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Soal cerita besaran kumulatif memuat tiga hal: laju, selang, dan satuan. Ketiganya harus dipisahkan sebelum integral disusun, karena kekeliruan pada salah satunya mengubah hasil secara menyeluruh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemetaan soal: identifikasi (1) besaran yang ditanyakan, (2) fungsi laju atau kepadatan f(x), dan (3) selang [a, b]. Prosedur: ubah semua angka ke satuan konsisten, nyatakan besaran dalam satu peubah bebas, lalu susun Q = ∫<sub>a</sub><sup>b</sup> f(x) dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: aliran r(t) = 4 L/menit selama t ∈ [0, 5] menit menghasilkan Q = ∫<sub>0</sub><sup>5</sup> 4 dt = 20 L. Latihan: nyatakan integral massa kawat sepanjang 12 cm dengan kepadatan tetap λ(x) = 2 g/cm dan hitung nilainya. Kunci singkat: M = ∫<sub>0</sub><sup>12</sup> 2 dx = 24 g.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas soal dengan data yang tidak lengkap; bentuk itu memerlukan asumsi yang dinyatakan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan C dan menjadi keterampilan pembacaan soal. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §5.4 (membaca besaran dari soal cerita). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §1.4 (membaca besaran dari soal cerita).</p>
<h4>Kesalahan umum</h4>
<p>Menukar laju dengan total pada pembacaan soal, sehingga integralnya disusun dari besaran yang salah.</p>

</details>

<details>
<summary><h3>E. Batas cakupan buku ini</h3></summary>
<p><strong>Catatan:</strong> Memeriksa batas cakupan Buku 14 terhadap buku lain dalam rumpun Kalkulus Integral dan cabang terkait.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyebutkan batas cakupan buku ini, lalu mengarahkan persoalan di luarnya ke buku yang sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kerja, massa, pusat massa, dan nilai rata-rata</li>
<li>Probabilitas bukan cakupan buku ini</li>
<li>Geometri murni menjadi milik Buku 13</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Buku ini membahas kerja, massa, pusat massa, dan nilai rata-rata pada satu peubah. Probabilitas menjadi bahan cabang tersendiri, sedangkan geometri murni sudah dibahas pada Buku 13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Klasifikasi cakupan: kerja W = ∫ F(x) dx, massa M = ∫ ρ(x) dx, pusat massa (x̄, ȳ), gaya hidrostatis F = ∫ ρg h(y) w(y) dy, dan nilai rata-rata f<sub>rata</sub> = (1/(b−a)) ∫<sub>a</sub><sup>b</sup> f(x) dx pada satu peubah termasuk Buku 14. Prosedur: periksa jumlah peubah dan jenis besaran sebelum memilih buku acuan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: nilai rata-rata f(x) = x² pada [0, 3] adalah f<sub>rata</sub> = (1/3) ∫<sub>0</sub><sup>3</sup> x² dx = 3 (Buku 14), sedangkan nilai harapan E[X] sebaran acak masuk cabang Probabilitas. Latihan: tentukan buku yang tepat untuk menghitung volume benda putar. Kunci singkat: Buku 13 (Aplikasi Integral pada Luas, Volume, dan Panjang Kurva).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas besaran multivariabel; bentuk itu menjadi bahan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 1 dan menetapkan batas cakupan buku. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §5.4 (batas cakupan buku ini). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §1.4 (batas cakupan buku ini).</p>
<h4>Kesalahan umum</h4>
<p>Mencari pembahasan probabilitas di buku ini, sehingga waktu terpakai pada bagian yang disediakan cabang lain.</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Kerja oleh Gaya Tetap dan Gaya yang Berubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah gaya menjadi kerja. Pada gaya tetap, kerja cukup dihitung dengan perkalian, tetapi pada gaya yang berubah kerja menuntut integral, dan peralihan itulah yang dibangun bab ini.</p>

<details>
<summary><h3>A. Kerja oleh gaya tetap</h3></summary>
<p><strong>Catatan:</strong> Memeriksa definisi dasar kerja mekanis oleh gaya tetap sepanjang lintasan lurus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kerja oleh gaya tetap, lalu menjelaskan mengapa perkalian sederhana sudah memadai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>W = F·d pada gaya tetap</li>
<li>Satuan joule</li>
<li>Contoh gaya 20 N sepanjang 3 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada gaya tetap, kerja adalah hasil kali besar gaya dan jarak perpindahan searah gaya. Perkalian itu sah karena gaya yang sama bekerja pada setiap potongan jarak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus kerja gaya tetap: W = F · d = ∫<sub>a</sub><sup>b</sup> F dx = F(b − a) dengan F komponen gaya searah perpindahan (N) dan d = b − a perpindahan (m). Prosedur: pastikan arah gaya sejajar perpindahan, selaraskan satuan ke N dan m, lalu kalikan F dengan d.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: gaya tetap F = 20 N menggerakkan benda dari x = 0 m ke x = 3 m menghasilkan W = ∫<sub>0</sub><sup>3</sup> 20 dx = 20 × 3 = 60 J. Latihan: hitung kerja gaya tetap F = 15 N sepanjang d = 4 m. Kunci singkat: W = 15 × 4 = 60 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas gaya yang arahnya berbeda dari perpindahan; bentuk itu memerlukan sudut.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 1 Subbab B dan menjadi kasus sederhana. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (kerja oleh gaya tetap). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (kerja oleh gaya tetap).</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan gaya dan jarak, padahal kerjanya adalah hasil kali keduanya.</p>

</details>

<details>
<summary><h3>B. Gagasan gaya yang berubah dan potongan jarak</h3></summary>
<p><strong>Catatan:</strong> Memeriksa cara menghampiri kerja gaya yang berubah melalui partisi selang jarak dan jumlah Riemann.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa gaya yang berubah menuntut integral, lalu menyusun potongan kerjanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gaya sebagai fungsi posisi</li>
<li>Potongan kerja dW = F(x) dx</li>
<li>Contoh gaya yang bertambah sepanjang jarak</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila gaya berubah sepanjang jarak, kerja dihitung dari potongan kecil F(x) dx. Penjumlahan potongan itu menjadi integral gaya terhadap jarak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hampiran partisi: W ≈ Σ<sub>i=1</sub><sup>n</sup> F(x<sub>i</sub>*) Δx dengan Δx = (b − a)/n. Prosedur: bagi selang [a, b] menjadi n potongan sama lebar Δx, taksir gaya pada titik wakil x<sub>i</sub>*, jumlahkan F(x<sub>i</sub>*) Δx, lalu ambil limit n → ∞.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk F(x) = 2x N pada [0, 3], partisi n = 3 dengan titik ujung kanan memberi W ≈ (2·1 + 2·2 + 2·3)(1) = 12 J, sedangkan limit integralnya W = ∫<sub>0</sub><sup>3</sup> 2x dx = [x²]<sub>0</sub><sup>3</sup> = 9 J. Latihan: hitung kerja eksak F(x) = 3x N pada [0, 2]. Kunci singkat: W = ∫<sub>0</sub><sup>2</sup> 3x dx = [1,5x²]<sub>0</sub><sup>2</sup> = 6 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas gaya yang berubah terhadap waktu saja; bentuk itu di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 1 Subbab C dan menjadi gagasan pokok bab ini. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (gagasan gaya yang berubah dan potongan). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (gagasan gaya yang berubah dan potongan).</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan gaya pada satu titik dengan seluruh jarak, padahal gayanya berubah.</p>

</details>

<details>
<summary><h3>C. Rumus kerja dan penerapannya</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penerapan rumus integral kerja untuk fungsi gaya kontinu terhadap posisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan rumus kerja, lalu menghitungnya untuk beberapa fungsi gaya sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>W = ∫F(x) dx dari a ke b</li>
<li>Penentuan batas dari soal</li>
<li>Contoh F(x) = 6x² pada [0, 2]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kerja oleh gaya berubah adalah integral gaya terhadap perpindahan. Batasnya diambil dari awal dan akhir perpindahan, bukan dari lamanya waktu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus kerja gaya berubah: W = ∫<sub>a</sub><sup>b</sup> F(x) dx. Prosedur: verifikasi kekontinuan F(x) pada [a, b], tentukan batas awal a dan akhir b, cari antiturunan F(x), lalu evaluasi selisih nilainya pada b dan a.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: gaya F(x) = 6x² N pada [0, 2] m memberi W = ∫<sub>0</sub><sup>2</sup> 6x² dx = [2x³]<sub>0</sub><sup>2</sup> = 2(8) − 0 = 16 J. Latihan: hitung kerja gaya F(x) = 4x³ N pada [0, 2] m. Kunci singkat: W = ∫<sub>0</sub><sup>2</sup> 4x³ dx = [x⁴]<sub>0</sub><sup>2</sup> = 16 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas gaya yang berbalik arah; bentuk itu memerlukan pemecahan selang.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan menjadi rumus utama. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (rumus kerja dan penerapannya). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (rumus kerja dan penerapannya).</p>
<h4>Kesalahan umum</h4>
<p>Memakai batas waktu sebagai batas integral, sehingga hasilnya tidak bersatuan kerja.</p>

</details>

<details>
<summary><h3>D. Pemeriksaan hasil melalui gaya rata-rata</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kewajaran hasil integral kerja menggunakan gaya rata-rata pada selang perpindahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa hasil kerja melalui gaya rata-rata, lalu menafsirkan selisihnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gaya rata-rata sebagai pembanding</li>
<li>Hasil kerja sebagai gaya rata-rata kali jarak</li>
<li>Contoh gaya linear</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kerja dapat diperiksa dengan mengalikan gaya rata-rata dengan jaraknya. Pada gaya linear, gaya rata-rata adalah nilai tengah kedua ujungnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hubungan gaya rata-rata: F<sub>rata</sub> = W / (b − a) = (1/(b − a)) ∫<sub>a</sub><sup>b</sup> F(x) dx, sehingga W = F<sub>rata</sub> · (b − a). Untuk gaya linear, F<sub>rata</sub> = (F(a) + F(b))/2. Prosedur: hitung W dengan integral, lalu bandingkan dengan F<sub>rata</sub>(b − a).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: gaya linear dari F(0) = 0 N ke F(4) = 20 N memiliki F(x) = 5x, sehingga W = ∫<sub>0</sub><sup>4</sup> 5x dx = 40 J, cocok dengan F<sub>rata</sub> · d = ((0 + 20)/2) × 4 = 40 J. Latihan: periksa kerja gaya linear dari 10 N ke 30 N sepanjang 5 m. Kunci singkat: F<sub>rata</sub> = 20 N, sehingga W = 20 × 5 = 100 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pemeriksaan melalui grafik gaya; cara itu menjadi bahan Buku 13 Bab 1.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab C dan menjadi pemeriksaan hasil. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (pemeriksaan hasil melalui gaya rata-rata). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (pemeriksaan hasil melalui gaya rata-rata).</p>
<h4>Kesalahan umum</h4>
<p>Memakai gaya terbesar sebagai gaya rata-rata, sehingga hasil pemeriksaannya terlalu besar.</p>

</details>

<details>
<summary><h3>E. Kerja dengan arah gaya yang berubah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kerja total ketika fungsi gaya berganti tanda di dalam selang perpindahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangani gaya yang arahnya berubah, lalu memecah integralnya dengan benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gaya yang berbalik arah pada satu titik</li>
<li>Pemecahan selang di titik itu</li>
<li>Contoh gaya yang menahan lalu mendorong</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gaya yang berbalik arah menuntut pemecahan selang, karena kerja pada setiap bagian dihitung dengan tanda yang sesuai arahnya. Penjumlahan langsung dapat saling menghapus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus kerja bertanda: W = ∫<sub>a</sub><sup>b</sup> F(x) dx = ∫<sub>a</sub><sup>c</sup> F(x) dx + ∫<sub>c</sub><sup>b</sup> F(x) dx dengan c akar F(c) = 0. Prosedur: cari titik nol F(x) di dalam (a, b), perhatikan mana bagian kerja positif dan negatif, lalu integralkan langsung untuk kerja neto.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: gaya F(x) = x − 2 pada [0, 4] bernilai negatif pada [0, 2] dan positif pada [2, 4], sehingga W = ∫<sub>0</sub><sup>4</sup> (x − 2) dx = [(x − 2)²/2]<sub>0</sub><sup>4</sup> = 2 − 2 = 0 J. Latihan: hitung kerja F(x) = 2x − 4 pada [0, 4]. Kunci singkat: W = [x² − 4x]<sub>0</sub><sup>4</sup> = 16 − 16 = 0 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas gaya gesek; bentuk itu menjadi bahan pelajaran fisika.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab C dan menjadi peringatan tanda. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (kerja dengan arah gaya yang berubah). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (kerja dengan arah gaya yang berubah).</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan kerja bertanda tanpa memecah selang, sehingga hasilnya tidak sesuai pekerjaan nyata.</p>

</details>

<details>
<summary><h3>F. Kasus batas: gaya yang hanya diketahui pada titik pengukuran</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penaksiran kerja ketika gaya hanya diketahui pada sejumlah titik diskret hasil pengukuran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangani gaya yang hanya diketahui pada beberapa titik, lalu memilih pendekatan yang sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gaya dari tabel pengukuran</li>
<li>Pendekatan numerik untuk kerja</li>
<li>Contoh lima titik pengukuran</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gaya yang hanya diketahui pada beberapa titik tidak dapat diintegralkan secara eksak. Kerjanya ditaksir dengan aturan numerik, misalnya trapesium, dan ketelitiannya dinyatakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan trapesium tak seragam: W ≈ Σ<sub>i=1</sub><sup>n</sup> ½[F(x<sub>i−1</sub>) + F(x<sub>i</sub>)](x<sub>i</sub> − x<sub>i−1</sub>). Prosedur: hitung lebar selang Δx<sub>i</sub> = x<sub>i</sub> − x<sub>i−1</sub> pada setiap pasangan titik berurutan, kalikan dengan rata-rata gaya pada selang tersebut, lalu jumlahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: data tak seragam F = [2, 6, 10, 14] N pada x = [0, 1, 3, 6] m memberi W ≈ ½(2+6)(1) + ½(6+10)(2) + ½(10+14)(3) = 4 + 16 + 36 = 56 J. Latihan: taksir kerja untuk F = [3, 9, 15] N pada x = [0, 2, 5] m. Kunci singkat: W ≈ ½(3+9)(2) + ½(9+15)(3) = 12 + 36 = 48 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pencocokan kurva melalui regresi; bentuk itu menjadi bahan cabang Statistika.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 2 dan menjadi peringatan bagi Bab 20. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (kasus batas: gaya yang hanya diketahui). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (kasus batas: gaya yang hanya diketahui).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap gaya di antara titik pengukuran sama dengan titik terdekat, sehingga taksirannya menyimpang.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Kerja Pegas dan Gaya Pemulih</h2></summary>
<p><strong>Catatan:</strong> Pegas memberi contoh gaya yang berubah secara linear terhadap simpangan. Bab ini memakai pegas untuk membangun kebiasaan membaca konstanta dan satuan sebelum mengintegralkan.</p>

<details>
<summary><h3>A. Hukum Hooke dan gaya pemulih</h3></summary>
<p><strong>Catatan:</strong> Memeriksa Hukum Hooke dan pembedaan tanda antara gaya pemulih pegas dan gaya luar yang melawannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan hukum Hooke, lalu menuliskan gaya pemulih sebuah pegas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>F = kx dengan k konstanta pegas</li>
<li>Arah gaya pemulih berlawanan simpangan</li>
<li>Contoh pegas k = 200 N/m pada simpangan 0,1 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gaya pemulih pegas sebanding dengan simpangannya dan berarah kembali ke posisi setimbang. Pada pembahasan kerja, yang dipakai adalah besarnya gaya yang harus dilawan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hukum Hooke: F<sub>pegas</sub>(x) = −kx dan gaya tarik luar F<sub>luar</sub>(x) = kx, dengan k konstanta pegas (N/m) dan x simpangan dari posisi setimbang (m). Prosedur: tetapkan x = 0 pada panjang alami pegas, konversi x ke meter, lalu hitung F = kx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pegas dengan k = 200 N/m pada simpangan x = 0,1 m memiliki besar gaya F = 200 × 0,1 = 20 N. Latihan: hitung besar gaya pada simpangan x = 0,25 m bila k = 120 N/m. Kunci singkat: F = 120 × 0,25 = 30 N.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pegas yang melewati batas elastisnya; bentuk itu di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 2 Subbab C dan menjadi dasar bab ini. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (hukum hooke dan gaya pemulih). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (hukum hooke dan gaya pemulih).</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan arah pemulih, sehingga tanda kerja pada penarikan dan pelepasan tertukar.</p>

</details>

<details>
<summary><h3>B. Kerja untuk menarik pegas</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perhitungan kerja untuk meregangkan atau menekan pegas dari posisi setimbang ke simpangan tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kerja penarikan pegas, lalu memeriksa hasilnya melalui gaya rata-rata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>W = ½kx² dari simpangan nol</li>
<li>Peran kuadrat simpangan</li>
<li>Contoh k = 200 N/m ditarik 0,1 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kerja penarikan pegas sebanding dengan kuadrat simpangan, bukan simpangan itu sendiri. Akibatnya menarik dua kali lebih jauh memerlukan kerja empat kali lebih besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus kerja dari setimbang: W = ∫<sub>0</sub><sup>d</sup> kx dx = ½ kd². Prosedur: pastikan x = 0 adalah posisi alami, ubah simpangan akhir d ke satuan meter, lalu integralkan kx dari 0 sampai d.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: menarik pegas k = 200 N/m dari x = 0 ke x = 0,1 m memerlukan W = ∫<sub>0</sub><sup>0,1</sup> 200x dx = [100x²]<sub>0</sub><sup>0,1</sup> = 100(0,01) = 1 J. Latihan: hitung kerja menarik pegas k = 100 N/m sejauh 0,2 m dari posisi setimbang. Kunci singkat: W = ½(100)(0,2)² = 2 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas kehilangan energi karena gesekan; bentuk itu diabaikan pada model sederhana.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan Bab 2 Subbab C. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (kerja untuk menarik pegas). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (kerja untuk menarik pegas).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kerja sebanding simpangan, sehingga hasilnya menjadi setengah dari nilai yang benar.</p>

</details>

<details>
<summary><h3>C. Kerja dari satu simpangan ke simpangan lain</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kerja tambahan untuk meregangkan pegas dari satu simpangan awal tak nol ke simpangan akhir yang lebih besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kerja pegas antara dua simpangan, lalu menjelaskan mengapa batas nol tidak perlu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>W = ½k(x₂² − x₁²)</li>
<li>Pemilihan batas selain nol</li>
<li>Contoh pegas ditarik dari 0,1 m ke 0,2 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kerja pegas antara dua simpangan dihitung dari selisih kuadrat kedua simpangan. Batas bawah tidak harus nol, dan memilih nol hanya berlaku bila pegas mulai dari posisi setimbang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus kerja antar-simpangan: W = ∫<sub>a</sub><sup>b</sup> kx dx = ½ k(b² − a²). Prosedur: ukur kedua simpangan a dan b dari panjang alami pegas (bukan dari panjang awal a), lalu integralkan kx dari a ke b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pegas k = 200 N/m ditarik dari a = 0,1 m ke b = 0,2 m memerlukan W = ∫<sub>0,1</sub><sup>0,2</sup> 200x dx = 100(0,04 − 0,01) = 3 J. Latihan: hitung kerja pegas k = 100 N/m dari 0,1 m ke 0,3 m. Kunci singkat: W = ½(100)(0,09 − 0,01) = 4 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas kerja yang dikembalikan pegas; bentuk itu bertanda berlawanan dengan penarikan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan menjadi perluasan batas. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (kerja dari satu simpangan ke simpangan). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (kerja dari satu simpangan ke simpangan).</p>
<h4>Kesalahan umum</h4>
<p>Memakai simpangan awal nol padahal pegas sudah tertarik, sehingga kerjanya terlalu besar.</p>

</details>

<details>
<summary><h3>D. Membaca konstanta pegas dari data</h3></summary>
<p><strong>Catatan:</strong> Memeriksa cara menentukan konstanta pegas k dari data gaya atau kerja sebelum menghitung kerja pada selang lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan konstanta pegas dari data pengukuran, lalu memakainya pada perhitungan kerja.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konstanta sebagai kemiringan hubungan gaya dan simpangan</li>
<li>Pemeriksaan satuan konstanta</li>
<li>Contoh gaya 20 N pada simpangan 0,1 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konstanta pegas dibaca dari perbandingan gaya dan simpangan pada data. Satuannya newton per meter, dan pemeriksaan satuan itu mencegah kekeliruan pada hasil kerjanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penentuan k: k = F(x<sub>0</sub>) / x<sub>0</sub> dari data gaya pada simpangan x<sub>0</sub>, atau k = 2W<sub>0</sub> / x<sub>0</sub>² dari data kerja. Prosedur: hitung k dalam N/m lebih dahulu, lalu substitusikan k ke integral W = ∫<sub>a</sub><sup>b</sup> kx dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: gaya 20 N pada simpangan 0,1 m memberi k = 20 / 0,1 = 200 N/m; kerja menariknya sejauh 0,2 m menjadi W = ½(200)(0,2)² = 4 J. Latihan: tentukan k dari gaya 45 N pada simpangan 0,3 m. Kunci singkat: k = 45 / 0,3 = 150 N/m.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pencocokan garis melalui regresi; bentuk itu menjadi bahan cabang Statistika.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi keterampilan data. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (membaca konstanta pegas dari data). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (membaca konstanta pegas dari data).</p>
<h4>Kesalahan umum</h4>
<p>Membagi simpangan dengan gaya, sehingga satuannya terbalik dan hasil kerjanya keliru.</p>

</details>

<details>
<summary><h3>E. Kasus batas: pegas yang sudah tertarik sebelum diukur</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kasus pegas yang sudah berada dalam keadaan teregang saat pengukuran dimulai sehingga posisi setimbangnya bergeser.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangani pegas yang sudah tertarik pada awal pengukuran, lalu menyesuaikan batas integralnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Simpangan awal bukan nol</li>
<li>Pergeseran titik acuan</li>
<li>Contoh pegas ditarik dari 0,2 m ke 0,5 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pegas yang sudah tertarik pada awal pengukuran tetap memakai rumus yang sama, asalkan simpangannya diukur dari posisi setimbang, bukan dari posisi awal pengamatan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batas simpangan sejati: jika panjang alami pegas L<sub>0</sub> dan pegas diukur dari panjang L<sub>1</sub> ke L<sub>2</sub>, maka a = L<sub>1</sub> − L<sub>0</sub> dan b = L<sub>2</sub> − L<sub>0</sub>, sehingga W = ∫<sub>a</sub><sup>b</sup> kx dx = ½ k(b² − a²). Prosedur: ubah semua panjang menjadi simpangan terhadap L<sub>0</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pegas k = 200 N/m dengan simpangan awal a = 0,2 m ditarik ke b = 0,5 m memerlukan W = ∫<sub>0,2</sub><sup>0,5</sup> 200x dx = 100(0,25 − 0,04) = 21 J. Latihan: hitung kerja pegas k = 80 N/m dari a = 0,1 m ke b = 0,4 m. Kunci singkat: W = ½(80)(0,16 − 0,01) = 6 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pegas yang dipasang miring; bentuk itu di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab C dan menjadi peringatan titik acuan. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (kasus batas: pegas yang sudah tertarik). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (kasus batas: pegas yang sudah tertarik).</p>
<h4>Kesalahan umum</h4>
<p>Mengukur simpangan dari posisi awal pengamatan, sehingga batas integralnya tidak sesuai posisi setimbang.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Kerja pada Gerak Satu Dimensi dan Kaitan Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan kerja dengan perubahan energi. Hubungan itu memberi pemeriksaan bebas terhadap hasil integral, karena energi awal dan akhir dapat dihitung tanpa integral.</p>

<details>
<summary><h3>A. Kerja total dan perubahan energi kinetik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa hubungan antara kerja total oleh gaya resultan dan perubahan energi kinetik benda pada gerak satu dimensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan hubungan kerja total dengan perubahan energi kinetik, lalu memakainya untuk menaksir hasil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Energi kinetik ½mv²</li>
<li>Kerja total sebagai perubahan energi kinetik</li>
<li>Contoh benda 2 kg dari 1 m/s ke 3 m/s</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kerja total pada benda sama dengan perubahan energi kinetiknya. Hubungan itu memberi jalan pemeriksaan tanpa mengulang integral gayanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Teorema kerja–energi: W<sub>total</sub> = ∫<sub>x<sub>1</sub></sub><sup>x<sub>2</sub></sup> F<sub>net</sub>(x) dx = ΔE<sub>k</sub> = ½ m(v<sub>2</sub>² − v<sub>1</sub>²). Prosedur: periksa apakah yang diketahui fungsi gaya F(x) atau kelajuan v<sub>1</sub>, v<sub>2</sub>, lalu pilih sisi yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: benda m = 2 kg dipercepat dari v<sub>1</sub> = 1 m/s ke v<sub>2</sub> = 3 m/s menerima kerja total W = ½(2)(3² − 1²) = 9 − 1 = 8 J. Latihan: hitung kerja total benda m = 4 kg dari 2 m/s ke 5 m/s. Kunci singkat: W = ½(4)(25 − 4) = 42 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas arah gerak dua dimensi; bentuk itu menjadi bahan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 2 Subbab C dan menjadi jembatan ke energi. Sumber: Halliday, Resnick, &amp; Walker, <em>Fundamentals of Physics</em> 11e, §7.2–§7.4 (kerja total dan perubahan energi kinetik). Pembanding: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (kerja total dan perubahan energi kinetik).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan kerja dengan energi kinetik akhir, padahal yang dipakai adalah selisihnya.</p>

</details>

<details>
<summary><h3>B. Kerja oleh resultan gaya yang bergantung pada posisi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penggabungan beberapa gaya searah menjadi gaya resultan sebelum menghitung kerja totalnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kerja resultan gaya yang bergantung pada posisi, lalu membandingkannya dengan perubahan energi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gaya resultan dari beberapa gaya</li>
<li>Integral gaya resultan</li>
<li>Contoh gaya total 4 + 2x pada [0, 2]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kerja dihitung dari integral gaya resultan, yaitu jumlah seluruh gaya yang bekerja. Membandingkan hasilnya dengan perubahan energi kinetik memeriksa apakah gaya yang diperhitungkan sudah lengkap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Resultan gaya: F<sub>net</sub>(x) = Σ F<sub>i</sub>(x), sehingga W<sub>total</sub> = ∫<sub>a</sub><sup>b</sup> F<sub>net</sub>(x) dx. Prosedur: tetapkan arah positif lintasan, jumlahkan gaya bertanda (+ atau −) menjadi F<sub>net</sub>(x), lalu integralkan pada [a, b].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: gaya resultan F<sub>net</sub>(x) = 4 + 2x N pada [0, 2] m memberi W = ∫<sub>0</sub><sup>2</sup> (4 + 2x) dx = [4x + x²]<sub>0</sub><sup>2</sup> = 8 + 4 = 12 J. Latihan: hitung kerja gaya F<sub>net</sub>(x) = 6 + 3x N pada [0, 2] m. Kunci singkat: W = [6x + 1,5x²]<sub>0</sub><sup>2</sup> = 12 + 6 = 18 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas gaya gesek yang bergantung pada kecepatan; bentuk itu di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan Bab 2 Subbab C. Sumber: Halliday, Resnick, &amp; Walker, <em>Fundamentals of Physics</em> 11e, §7.2–§7.4 (kerja oleh resultan gaya yang bergantung). Pembanding: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (kerja oleh resultan gaya yang bergantung).</p>
<h4>Kesalahan umum</h4>
<p>Mengintegralkan hanya satu gaya, sehingga hasilnya tidak sesuai perubahan energinya.</p>

</details>

<details>
<summary><h3>C. Kerja melawan gravitasi pada gerak tegak</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kerja melawan gravitasi pada gerak vertikal dengan massa tetap maupun benda yang massanya berkurang selama naik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kerja melawan gravitasi, lalu memeriksanya dengan perubahan energi potensial.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gaya berat mg yang tetap</li>
<li>Energi potensial mgh</li>
<li>Contoh benda 5 kg diangkat 2 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gaya berat bersifat tetap pada ketinggian kecil, sehingga kerja melawan gravitasi sama dengan perubahan energi potensial. Pada ketinggian besar, gaya berat berubah dan integral diperlukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus kerja angkat: W = ∫<sub>y<sub>1</sub></sub><sup>y<sub>2</sub></sup> m(y) g dy; untuk massa tetap m, W = mg(y<sub>2</sub> − y<sub>1</sub>). Prosedur: nyatakan massa tersisa m(y) pada ketinggian y jika tali/beban bocor, kalikan g = 9,8 m/s², lalu integralkan terhadap y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: mengangkat benda m = 5 kg setinggi 2 m memerlukan W = ∫<sub>0</sub><sup>2</sup> 5(9,8) dy = 49 × 2 = 98 J. Latihan: hitung kerja mengangkat benda 3 kg setinggi 4 m (g = 9,8 m/s²). Kunci singkat: W = 3 × 9,8 × 4 = 117,6 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas perubahan g terhadap ketinggian; bentuk itu memerlukan model gravitasi umum.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi pemeriksaan potensial. Sumber: Halliday, Resnick, &amp; Walker, <em>Fundamentals of Physics</em> 11e, §7.2–§7.4 (kerja melawan gravitasi pada gerak tegak). Pembanding: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (kerja melawan gravitasi pada gerak tegak).</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan g pada gaya berat, sehingga kerja yang dilaporkan terlalu kecil sebesar faktor 9,8.</p>

</details>

<details>
<summary><h3>D. Membaca grafik gaya terhadap posisi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa cara membaca kerja langsung dari luas bertanda di bawah grafik gaya terhadap posisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membaca kerja dari grafik gaya terhadap posisi, lalu memeriksa hasil integral dengan luas daerah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kerja sebagai luas di bawah grafik gaya</li>
<li>Daerah di bawah sumbu sebagai kerja negatif</li>
<li>Contoh grafik gaya berbentuk segitiga</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kerja sama dengan luas bertanda di bawah grafik gaya terhadap posisi. Pembacaan itu memberi pemeriksaan cepat untuk gaya yang grafiknya sederhana.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tafsiran geometris: W = ∫<sub>a</sub><sup>b</sup> F(x) dx = Luas<sub>atas</sub> − Luas<sub>bawah</sub>. Prosedur: pecah kurva F(x) menjadi bangun sederhana (persegi panjang, segitiga, trapesium), hitung luasnya, beri tanda positif di atas sumbu x dan negatif di bawah sumbu x, lalu jumlahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: gaya naik linear dari 0 N ke 10 N sepanjang 4 m membentuk segitiga dengan W = ½ × 4 × 10 = 20 J. Latihan: hitung kerja grafik dengan F = 6 N pada [0, 3] m dan F = −2 N pada [3, 5] m. Kunci singkat: W = 6(3) − 2(2) = 18 − 4 = 14 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pembacaan grafik berskala tidak seragam; bentuk itu jarang dan harus diperiksa lebih dahulu.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A sampai C dan Buku 10 Bab 13. Sumber: Halliday, Resnick, &amp; Walker, <em>Fundamentals of Physics</em> 11e, §7.2–§7.4 (membaca grafik gaya terhadap posisi). Pembanding: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (membaca grafik gaya terhadap posisi).</p>
<h4>Kesalahan umum</h4>
<p>Menghitung luas tanpa tanda, sehingga kerja negatif ikut dijumlahkan sebagai positif.</p>

</details>

<details>
<summary><h3>E. Kasus batas: gaya yang bergantung pada kecepatan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kasus batas gaya yang bergantung pada kecepatan sehingga tidak dapat diintegralkan langsung terhadap posisi tanpa persamaan gerak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali gaya yang bergantung pada kecepatan, lalu menyatakan bahwa integral terhadap posisi tidak langsung berlaku.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gaya hambat yang sebanding kecepatan</li>
<li>Kebutuhan hubungan antara posisi dan kecepatan</li>
<li>Pernyataan batas cakupan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gaya yang bergantung pada kecepatan tidak dapat diintegralkan langsung terhadap posisi tanpa hubungan antara keduanya. Tanpa hubungan itu, modelnya berada di luar cakupan buku ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batas model: F = F(v) tidak dapat ditulis sebagai ∫ F(v) dx tanpa mengetahui v(x) atau menyelesaikan persamaan diferensial m dv/dt = F(v). Prosedur: kenali peubah bebas fungsi gaya; jika hanya bergantung pada v atau t, alihkan ke Buku 35 (Persamaan Diferensial).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: gaya hambat F(v) = −3v memerlukan pemecahan m dv/dt = −3v sebelum kerja pada selang waktu/jarak tertentu dapat dihitung. Latihan: tentukan peubah bebas dari gaya hambat F = 3v² dan apakah dapat langsung diintegralkan terhadap x. Kunci singkat: peubah bebasnya kecepatan v; perlu relasi v(x) atau persamaan diferensial terlebih dahulu.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas persamaan diferensial gerak; bentuk itu menjadi bahan Buku 35.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 4 dan menjadi peringatan bagi Bab 15. Sumber: Halliday, Resnick, &amp; Walker, <em>Fundamentals of Physics</em> 11e, §7.2–§7.4 (kasus batas: gaya yang bergantung pada). Pembanding: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (kasus batas: gaya yang bergantung pada).</p>
<h4>Kesalahan umum</h4>
<p>Mengintegralkan gaya berpeubah kecepatan terhadap posisi, sehingga hasilnya tidak sah.</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Massa Kawat dan Kepadatan Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah kepadatan linear menjadi massa. Kawat tipis diperlakukan sebagai garis, dan massa setiap potongan adalah kepadatan pada potongan itu dikali panjangnya.</p>

<details>
<summary><h3>A. Gagasan kepadatan linear dan potongan kawat</h3></summary>
<p><strong>Catatan:</strong> Memeriksa definisi kepadatan linear dan penyusunan potongan massa pada kawat atau batang tipis satu dimensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan kepadatan linear, lalu menyusun potongan massa pada kawat tipis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kepadatan linear sebagai massa per panjang</li>
<li>Potongan massa dm = λ(x) dx</li>
<li>Contoh kawat dengan kepadatan tetap 2 g/cm</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kepadatan linear menyatakan massa per satuan panjang. Massa setiap potongan kawat adalah kepadatan pada potongan itu dikali panjangnya, sehingga massa total menjadi integralnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus kepadatan linear tetap: M = ∫<sub>a</sub><sup>b</sup> λ dx = λ(b − a) dengan λ massa per satuan panjang (g/cm atau kg/m). Prosedur: pastikan satuan panjang batang dan penyebut λ sama, lalu kalikan λ dengan panjang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kawat sepanjang 30 cm dengan kepadatan tetap λ = 2 g/cm memiliki massa M = ∫<sub>0</sub><sup>30</sup> 2 dx = 2 × 30 = 60 g. Latihan: hitung massa kawat 25 cm dengan kepadatan 3 g/cm. Kunci singkat: M = 3 × 25 = 75 g.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas kawat yang sangat tebal sehingga kepadatannya berubah pada penampang; bentuk itu di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 1 Subbab C dan menjadi dasar bab ini. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3 (gagasan kepadatan linear dan potongan). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (gagasan kepadatan linear dan potongan).</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan kepadatan dengan panjang total padahal kepadatannya berubah sepanjang kawat.</p>

</details>

<details>
<summary><h3>B. Massa kawat dengan kepadatan yang berubah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perhitungan massa kawat lurus dengan fungsi kepadatan linear yang berubah terhadap posisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung massa kawat dengan kepadatan yang berubah, lalu memeriksa hasilnya dengan kepadatan rata-rata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Massa total sebagai integral kepadatan</li>
<li>Kepadatan rata-rata sebagai pembanding</li>
<li>Contoh kepadatan 1 + 0,1x pada [0, 20] cm</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Massa kawat dengan kepadatan berubah dihitung dengan mengintegralkan kepadatannya sepanjang kawat. Hasilnya dapat diperiksa dengan mengalikan kepadatan rata-rata dengan panjangnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus massa kawat lurus: M = ∫<sub>a</sub><sup>b</sup> ρ(x) dx. Prosedur: tetapkan titik asal x = a dan ujung x = b, pastikan ρ(x) ≥ 0 dan satuannya selaras dengan dx, lalu integralkan ρ(x) dari a ke b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kawat pada [0, 20] cm dengan ρ(x) = 1 + 0,1x g/cm bermassa M = ∫<sub>0</sub><sup>20</sup> (1 + 0,1x) dx = [x + 0,05x²]<sub>0</sub><sup>20</sup> = 20 + 20 = 40 g. Latihan: hitung massa untuk ρ(x) = 2 + 0,5x g/cm pada [0, 10] cm. Kunci singkat: M = [2x + 0,25x²]<sub>0</sub><sup>10</sup> = 20 + 25 = 45 g.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas perubahan satuan panjang; bentuk itu harus diseragamkan lebih dahulu.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi penerapan utama. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3 (massa kawat dengan kepadatan yang berubah). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (massa kawat dengan kepadatan yang berubah).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan satuan panjang yang berbeda antara kepadatan dan batas integral.</p>

</details>

<details>
<summary><h3>C. Massa kawat yang berbentuk kurva</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perluasan integral massa pada kawat melengkung menggunakan elemen panjang busur ds.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung massa kawat yang berbentuk kurva, lalu mengganti diferensial panjangnya dengan unsur busur.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Diferensial panjang menjadi ds</li>
<li>Kepadatan per satuan panjang busur</li>
<li>Contoh kawat lurus dan kawat melengkung</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kawat yang berbentuk kurva memiliki panjang potongan sebesar ds, bukan dx. Massanya menjadi integral kepadatan terhadap unsur panjang busur itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus massa kawat kurva: M = ∫<sub>a</sub><sup>b</sup> ρ(x, y(x)) √(1 + [y′(x)]²) dx. Prosedur: tuliskan persamaan kurva y(x), hitung elemen panjang busur ds = √(1 + [y′(x)]²) dx, kalikan dengan fungsi kepadatan pada kurva, lalu integralkan pada [a, b].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kawat berbentuk kurva sepanjang L = 10 cm dengan kepadatan seragam ρ = 2 g/cm memiliki M = ∫<sub>0</sub><sup>10</sup> 2 ds = 2 × 10 = 20 g. Latihan: susun integral massa kawat y = x² pada x ∈ [0, 1] dengan kepadatan ρ(x) = 1 + x. Kunci singkat: M = ∫<sub>0</sub><sup>1</sup> (1 + x) √(1 + 4x²) dx.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas penurunan rumus unsur panjang; rumus itu sudah dibahas pada Buku 13 Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan Buku 13 Bab 7. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.1 &amp; §16.2 (massa kawat yang berbentuk kurva). Pembanding: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.2–§6.3 (massa kawat yang berbentuk kurva).</p>
<h4>Kesalahan umum</h4>
<p>Memakai dx sebagai panjang potongan pada kawat melengkung, sehingga massanya terlalu kecil.</p>

</details>

<details>
<summary><h3>D. Kepadatan rata-rata dan tafsirannya</h3></summary>
<p><strong>Catatan:</strong> Memeriksa tafsiran kepadatan rata-rata kawat sebagai hasil bagi massa total dengan panjang totalnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kepadatan rata-rata kawat, lalu menafsirkan artinya pada bahan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kepadatan rata-rata sebagai massa dibagi panjang</li>
<li>Perbedaan dengan kepadatan pada satu titik</li>
<li>Contoh kepadatan linear yang bertambah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kepadatan rata-rata adalah massa total dibagi panjang total. Nilai itu berbeda dari kepadatan pada titik tertentu, dan perbedaannya penting pada bahan yang tidak seragam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus kepadatan rata-rata: ρ<sub>rata</sub> = M / (b − a) = (1/(b − a)) ∫<sub>a</sub><sup>b</sup> ρ(x) dx. Prosedur: hitung massa total M = ∫<sub>a</sub><sup>b</sup> ρ(x) dx, lalu bagi dengan panjang kawat L = b − a.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kawat pada [0, 20] cm dengan ρ(x) = 1 + 0,1x g/cm bermassa M = 40 g, sehingga ρ<sub>rata</sub> = 40 / 20 = 2 g/cm. Latihan: hitung kepadatan rata-rata untuk ρ(x) = 2 + 0,5x g/cm pada [0, 10] cm. Kunci singkat: M = 45 g, sehingga ρ<sub>rata</sub> = 45 / 10 = 4,5 g/cm.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas sebaran kepadatan secara statistik; bentuk itu menjadi bahan cabang Statistika.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan menjadi tafsiran hasil. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3 (kepadatan rata-rata dan tafsirannya). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (kepadatan rata-rata dan tafsirannya).</p>
<h4>Kesalahan umum</h4>
<p>Menyebut kepadatan pada satu titik sebagai kepadatan rata-rata seluruh kawat.</p>

</details>

<details>
<summary><h3>E. Kasus batas: kawat dengan kepadatan yang meledak di satu ujung</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kasus batas kawat yang kepadatannya membesar tanpa batas di satu ujung sehingga integralnya menjadi tak wajar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali kawat dengan kepadatan yang meledak di satu ujung, lalu menyatakan bahwa integralnya menjadi tak wajar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kepadatan yang menuju tak berhingga di ujung</li>
<li>Peralihan ke integral tak wajar</li>
<li>Contoh kepadatan 1/√x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kepadatan yang menuju tak berhingga di satu ujung membuat integral massa menjadi tak wajar. Status massanya ditentukan oleh orde ledakan itu, dan alatnya sudah dibahas pada Buku 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji integral tak wajar: M = lim<sub>t→a⁺</sub> ∫<sub>t</sub><sup>b</sup> ρ(x) dx. Prosedur: kenali titik singularitas di ujung selang, ganti batas bermasalah dengan parameter limit t → a⁺, evaluasi integralnya, dan periksa apakah limitnya berhingga (Buku 12).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kepadatan ρ(x) = 1/√x pada (0, 1] memberi M = lim<sub>t→0⁺</sub> [2√x]<sub>t</sub><sup>1</sup> = 2 − 0 = 2 satuan massa (konvergen). Latihan: tentukan status massa untuk kepadatan ρ(x) = 1/x pada (0, 1]. Kunci singkat: lim<sub>t→0⁺</sub> [ln x]<sub>t</sub><sup>1</sup> = ∞ (divergen, massa tak berhingga).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas penilaian integral tak wajar secara rinci; cara itu sudah dibahas pada Buku 12 Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 5 dan menjadi jembatan ke Buku 12. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3 (kasus batas: kawat dengan kepadatan yang). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (kasus batas: kawat dengan kepadatan yang).</p>
<h4>Kesalahan umum</h4>
<p>Menilai integral biasa pada kepadatan yang meledak, sehingga hasilnya tidak sah.</p>

</details>

</details>

<details>
<summary><h2>Bab 6: Massa Pelat Tipis dan Kepadatan Permukaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menaikkan kepadatan dari garis ke bidang. Pelat tipis diperlakukan sebagai daerah datar, dan massanya dijumlahkan dari potongan yang kepadatannya dapat berubah menurut satu arah.</p>

<details>
<summary><h3>A. Kepadatan permukaan dan potongan pelat</h3></summary>
<p><strong>Catatan:</strong> Memeriksa konsep kepadatan permukaan (massa per satuan luas) dan penyusunan potongan jalur pada pelat tipis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan kepadatan permukaan, lalu menyusun potongan massa pada pelat tipis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kepadatan permukaan sebagai massa per luas</li>
<li>Potongan massa dm = σ(x)·(tinggi potongan) dx</li>
<li>Contoh pelat dengan kepadatan tetap 3 g/cm²</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kepadatan permukaan menyatakan massa per satuan luas. Potongan pelat berbentuk jalur sempit, dan massanya adalah kepadatan dikali luas jalur itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus dasar pelat: M = σ · A untuk kepadatan permukaan σ tetap (g/cm² atau kg/m²), atau M = ∫<sub>a</sub><sup>b</sup> σ(x) w(x) dx untuk jalur selebar w(x) dan tebal dx. Prosedur: nyatakan luas jalur dA = w(x) dx, kalikan dengan σ, lalu integralkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pelat persegi panjang 10 cm × 5 cm dengan σ = 3 g/cm² memiliki M = 3 × (10 × 5) = 150 g. Latihan: hitung massa pelat 8 cm × 4 cm dengan σ = 2,5 g/cm². Kunci singkat: M = 2,5 × 32 = 80 g.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pelat yang tebalnya berubah; bentuk itu menjadi bahan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 5 Subbab A dan menjadi pola dasar bab ini. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (kepadatan permukaan dan potongan pelat). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.6 (kepadatan permukaan dan potongan pelat).</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan kepadatan dengan keliling pelat, sehingga satuannya tidak sesuai massa.</p>

</details>

<details>
<summary><h3>B. Pelat dengan kepadatan yang berubah menurut satu arah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perhitungan massa pelat tipis ketika kepadatan permukaannya hanya berubah menurut satu arah koordinat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung massa pelat yang kepadatannya berubah menurut satu arah, lalu memeriksa hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kepadatan sebagai fungsi satu peubah</li>
<li>Panjang jalur sebagai pengali</li>
<li>Contoh pelat segitiga dengan kepadatan σ(x) = 2 + x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila kepadatan berubah hanya menurut satu arah, massa pelat dihitung dengan mengintegralkan kepadatan dikali panjang jalurnya. Perubahan satu arah itu yang membuat integral satu peubah cukup.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus massa jalur tegak: M = ∫<sub>a</sub><sup>b</sup> σ(x) [f(x) − g(x)] dx dengan tinggi jalur h(x) = f(x) − g(x). Prosedur: pilih jalur yang sejajar arah kepadatan seragam (tegak lurus arah perubahan σ), nyatakan h(x) dan σ(x), lalu integralkan pada [a, b].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pelat segitiga dengan tinggi h(x) = x dan σ(x) = 2 + x pada [0, 2] memiliki M = ∫<sub>0</sub><sup>2</sup> x(2 + x) dx = [x² + x³/3]<sub>0</sub><sup>2</sup> = 4 + 8/3 = 20/3 ≈ 6,67 g. Latihan: hitung massa bila h(x) = x dan σ(x) = 1 + 2x pada [0, 3]. Kunci singkat: M = ∫<sub>0</sub><sup>3</sup> (x + 2x²) dx = [x²/2 + 2x³/3]<sub>0</sub><sup>3</sup> = 4,5 + 18 = 22,5 g.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas kepadatan yang berubah pada dua arah; bentuk itu menjadi bahan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi penerapan utama. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (pelat dengan kepadatan yang berubah). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.6 (pelat dengan kepadatan yang berubah).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan panjang jalur, sehingga massanya hanya menjumlahkan kepadatan tanpa luas.</p>

</details>

<details>
<summary><h3>C. Pelat dengan batas berbentuk kurva</h3></summary>
<p><strong>Catatan:</strong> Memeriksa massa pelat tipis yang dibatasi oleh dua kurva pada bidang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung massa pelat yang batasnya berbentuk kurva, lalu menyusun panjang jalurnya dari selisih kurva.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jalur sebagai selisih dua kurva</li>
<li>Kepadatan dikali panjang jalur</li>
<li>Contoh daerah antara y = x dan y = x²</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada pelat berbatas kurva, panjang jalurnya adalah selisih kedua kurva pada posisi x. Massanya menjadi integral kepadatan dikali selisih itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus massa daerah antara dua kurva: M = ∫<sub>a</sub><sup>b</sup> σ(x) [f<sub>atas</sub>(x) − f<sub>bawah</sub>(x)] dx. Prosedur: cari titik potong batas untuk menentukan [a, b], tentukan kurva atas dan kurva bawah, lalu integralkan hasil kali σ(x) dengan selisih kurva.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pelat antara y = x dan y = x² pada [0, 1] dengan σ = 1 g/cm² bermassa M = ∫<sub>0</sub><sup>1</sup> (x − x²) dx = [x²/2 − x³/3]<sub>0</sub><sup>1</sup> = 1/2 − 1/3 = 1/6 g. Latihan: hitung massa pelat antara y = x² dan y = 4 dengan σ = 2 g/cm². Kunci singkat: batas [−2, 2], M = 2 ∫<sub>−2</sub><sup>2</sup> (4 − x²) dx = 4[4x − x³/3]<sub>0</sub><sup>2</sup> = 4(16/3) = 64/3 ≈ 21,33 g.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pelat yang batasnya berpotongan di dalam selang; bentuk itu memerlukan pemecahan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan Buku 13 Bab 1. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (pelat dengan batas berbentuk kurva). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.6 (pelat dengan batas berbentuk kurva).</p>
<h4>Kesalahan umum</h4>
<p>Memakai satu kurva sebagai panjang jalur, sehingga massa pelat terlalu besar.</p>

</details>

<details>
<summary><h3>D. Pemeriksaan melalui massa jenis dan ketebalan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penurunan kepadatan permukaan dari massa jenis tiga dimensi dan ketebalan pelat seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghubungkan kepadatan permukaan dengan massa jenis dan ketebalan, lalu memeriksa konsistensinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kepadatan permukaan = massa jenis kali ketebalan</li>
<li>Pemeriksaan satuan</li>
<li>Contoh pelat baja tebal 0,2 cm</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kepadatan permukaan berhubungan dengan massa jenis bahan dan ketebalan pelat. Hubungan itu memberi pemeriksaan satuan dan taksiran kasar sebelum menghitung integral.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konversi kepadatan: σ = ρ<sub>vol</sub> · t, dengan ρ<sub>vol</sub> massa jenis bahan (g/cm³) dan t ketebalan pelat (cm). Prosedur: samakan satuan panjang pada ρ<sub>vol</sub> dan t, kalikan keduanya untuk memperoleh σ, lalu hitung massa pelat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pelat baja dengan ρ<sub>vol</sub> = 7,8 g/cm³ dan ketebalan t = 0,2 cm memiliki σ = 7,8 × 0,2 = 1,56 g/cm². Latihan: hitung kepadatan permukaan aluminium dengan ρ<sub>vol</sub> = 2,7 g/cm³ dan t = 0,5 cm. Kunci singkat: σ = 2,7 × 0,5 = 1,35 g/cm².</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pelat berlapis; bentuk itu dijumlahkan dari beberapa lapisan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi pemeriksaan satuan. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (pemeriksaan melalui massa jenis dan). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.6 (pemeriksaan melalui massa jenis dan).</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan massa jenis dengan luas tanpa ketebalan, sehingga satuannya tidak sesuai massa.</p>

</details>

<details>
<summary><h3>E. Kasus batas: pelat yang berlubang</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penentuan massa pelat berlubang menggunakan sifat keaditifan (pengurangan massa bagian lubang).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung massa pelat berlubang, lalu mengurangi bagian lubangnya dengan benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lubang sebagai pengurangan massa</li>
<li>Batas jalur yang terputus</li>
<li>Contoh pelat persegi dengan lubang lingkaran</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pelat berlubang dihitung dengan mengurangi massa bagian lubang. Bila lubangnya tidak memotong seluruh jalur, panjang jalurnya harus dikurangi pada posisi yang terkena.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prinsip pengurangan massa: M<sub>bersih</sub> = M<sub>utuh</sub> − M<sub>lubang</sub>. Prosedur: hitung massa pelat utuh tanpa lubang, hitung massa bagian yang dibuang dengan kepadatan pada lokasi lubang, lalu kurangkan keduanya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pelat persegi 10 cm × 10 cm berlubang lingkaran jari-jari r = 2 cm dengan σ tetap memiliki pengurangan massa ΔM = σ · π(2)² = 4πσ dan M<sub>bersih</sub> = (100 − 4π)σ. Latihan: hitung pengurangan massa untuk lubang berjari-jari 3 cm. Kunci singkat: ΔM = 9πσ ≈ 28,27σ.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas lubang yang jumlahnya banyak; polanya sama dan diulang.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 6 dan menjadi peringatan bagi Bab 15. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (kasus batas: pelat yang berlubang). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.6 (kasus batas: pelat yang berlubang).</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan massa lubang, sehingga massa pelat berlubang menjadi lebih besar daripada pelat utuh.</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Pusat Massa Kawat dan Pelat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mencari titik tempat benda dapat dianggap seimbang. Pusat massa dihitung sebagai momen dibagi massa, dan kedua besaran itu dibangun dari integral yang sudah dikenal.</p>

<details>
<summary><h3>A. Gagasan momen dan pusat massa</h3></summary>
<p><strong>Catatan:</strong> Memeriksa konsep momen dan pusat massa untuk sistem massa diskret sebagai dasar perumuman integral.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan momen sebagai hasil kali massa dan jarak, lalu menyusun pusat massa dari momen itu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Momen terhadap sumbu sebagai ∫x dm</li>
<li>Pusat massa sebagai momen dibagi massa total</li>
<li>Contoh dua titik bermassa 2 kg dan 4 kg</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Momen mengukur kecenderungan massa untuk memutar terhadap sebuah sumbu. Pusat massa adalah titik tempat momen itu seimbang, sehingga diperoleh dari momen dibagi massa total.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus momen diskret: M<sub>0</sub> = Σ m<sub>i</sub> x<sub>i</sub>, M<sub>tot</sub> = Σ m<sub>i</sub>, dan x̄ = M<sub>0</sub> / M<sub>tot</sub>. Prosedur: tetapkan titik acuan koordinat, kalikan tiap massa dengan posisinya (lengan momen), jumlahkan seluruh momen, lalu bagi dengan massa total.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: massa m<sub>1</sub> = 2 kg di x<sub>1</sub> = 0 dan m<sub>2</sub> = 4 kg di x<sub>2</sub> = 3 memberi M<sub>0</sub> = 2(0) + 4(3) = 12 kg·m dan x̄ = 12 / (2 + 4) = 2 m. Latihan: hitung x̄ untuk m<sub>1</sub> = 1 kg di x = 0 dan m<sub>2</sub> = 3 kg di x = 4. Kunci singkat: x̄ = (0 + 12) / 4 = 3.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas benda tiga dimensi; bentuk itu menjadi bahan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 5 Subbab A dan menjadi dasar bab ini. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (gagasan momen dan pusat massa). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.6 (gagasan momen dan pusat massa).</p>
<h4>Kesalahan umum</h4>
<p>Membagi momen dengan panjang benda, padahal pembaginya adalah massa total.</p>

</details>

<details>
<summary><h3>B. Pusat massa kawat dengan kepadatan berubah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perhitungan pusat massa kawat satu dimensi yang kepadatan linearnya berubah terhadap posisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung pusat massa kawat, lalu memeriksa letaknya terhadap sebaran kepadatannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Momen kawat sebagai ∫x·λ(x) dx</li>
<li>Pusat massa = momen dibagi massa</li>
<li>Contoh kepadatan 1 + x pada [0, 1]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pusat massa kawat memakai momen terhadap titik asal. Karena kepadatannya dapat berubah, pusat massanya bergeser ke bagian yang lebih rapat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus pusat massa kawat: M = ∫<sub>a</sub><sup>b</sup> ρ(x) dx, M<sub>0</sub> = ∫<sub>a</sub><sup>b</sup> x ρ(x) dx, dan x̄ = M<sub>0</sub> / M. Prosedur: hitung massa total M lebih dahulu, hitung momen terhadap titik asal M<sub>0</sub>, lalu bagi M<sub>0</sub> dengan M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kawat pada [0, 1] dengan ρ(x) = 1 + x memberi M = ∫<sub>0</sub><sup>1</sup> (1 + x) dx = 3/2 dan M<sub>0</sub> = ∫<sub>0</sub><sup>1</sup> (x + x²) dx = 1/2 + 1/3 = 5/6, sehingga x̄ = (5/6) / (3/2) = 5/9. Latihan: hitung x̄ kawat dengan ρ(x) = 2 + x pada [0, 1]. Kunci singkat: M = 5/2, M<sub>0</sub> = 1 + 1/3 = 4/3, sehingga x̄ = 8/15.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas kawat melengkung; bentuk itu memakai unsur panjang busur seperti Bab 5 Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan Bab 5 Subbab B. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (pusat massa kawat dengan kepadatan berubah). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.6 (pusat massa kawat dengan kepadatan berubah).</p>
<h4>Kesalahan umum</h4>
<p>Menghitung pusat massa sebagai titik tengah, padahal kepadatannya tidak seragam.</p>

</details>

<details>
<summary><h3>C. Pusat massa pelat dengan batas kurva</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perhitungan koordinat pusat massa (x̄, ȳ) lamina datar dengan kepadatan seragam yang dibatasi kurva.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung koordinat pusat massa pelat, lalu menjelaskan peran kuadrat pada momennya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Momen terhadap sumbu y sebagai ∫x·(tinggi) dx</li>
<li>Momen terhadap sumbu x sebagai ½∫(tinggi)² dx</li>
<li>Contoh daerah antara y = x dan y = x²</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pusat massa pelat memerlukan dua momen, satu terhadap setiap sumbu. Momen terhadap sumbu x memuat kuadrat tinggi jalur, karena tinggi jalur itu sendiri menjadi lengan momennya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus pusat massa pelat seragam: A = ∫<sub>a</sub><sup>b</sup> [f(x) − g(x)] dx, M<sub>y</sub> = ρ ∫<sub>a</sub><sup>b</sup> x[f(x) − g(x)] dx, M<sub>x</sub> = (ρ/2) ∫<sub>a</sub><sup>b</sup> ([f(x)]² − [g(x)]²) dx, sehingga x̄ = M<sub>y</sub> / (ρA) dan ȳ = M<sub>x</sub> / (ρA). Prosedur: hitung A, M<sub>y</sub>, dan M<sub>x</sub>, lalu bagi dengan M = ρA.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pelat antara y = x dan y = x² pada [0, 1] memiliki A = 1/6, x̄ = 6 ∫<sub>0</sub><sup>1</sup> (x² − x³) dx = 6(1/12) = 1/2, dan ȳ = 3 ∫<sub>0</sub><sup>1</sup> (x² − x⁴) dx = 3(2/15) = 2/5. Latihan: hitung pusat massa pelat antara y = x² dan y = 1. Kunci singkat: simetri memberi x̄ = 0; A = 4/3 dan ȳ = (3/8) ∫<sub>−1</sub><sup>1</sup> (1 − x⁴) dx = (3/8)(8/5) = 3/5.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pelat yang batasnya berpotongan di dalam selang; bentuk itu memerlukan pemecahan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan Bab 6 Subbab C. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (pusat massa pelat dengan batas kurva). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.6 (pusat massa pelat dengan batas kurva).</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan faktor setengah pada momen terhadap sumbu x, sehingga ordinat pusat massanya dua kali lipat.</p>

</details>

<details>
<summary><h3>D. Pemeriksaan letak pusat massa</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kewajaran letak pusat massa menggunakan prinsip simetri dan batas kotak pembungkus daerah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa letak pusat massa melalui simetri dan sebaran massa, lalu menyimpulkan kewajarannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Simetri sebagai penentu satu koordinat</li>
<li>Sebaran massa sebagai penentu arah pergeseran</li>
<li>Contoh pelat simetris dan tidak simetris</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pusat massa pelat simetris terletak pada sumbu simetrinya, sedangkan pada pelat tidak simetris letaknya bergeser ke bagian yang lebih berat. Pemeriksaan itu menangkap kekeliruan tanda atau pembagi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prinsip simetri: jika pelat seragam simetris terhadap garis x = c, maka x̄ = c; selain itu x̄ harus berada di antara x<sub>min</sub> dan x<sub>maks</sub> dan bergeser ke bagian yang lebih bermassa. Prosedur: uji simetri sebelum menghitung integral, lalu periksa apakah hasil akhir berada di rentang yang masuk akal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pelat antara y = x² dan y = 4 simetris terhadap sumbu y (x = 0) karena fungsi genap, sehingga x̄ = 0 tanpa perlu menghitung M<sub>y</sub>, sedangkan ȳ = 12/5 = 2,4 berada di antara 0 dan 4. Latihan: periksa letak pusat massa segitiga siku-siku dengan titik sudut (0, 0), (3, 0), (0, 3). Kunci singkat: karena lebih berat di dekat sumbu, (x̄, ȳ) = (1, 1) &lt; (1,5, 1,5).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pusat massa benda tiga dimensi; bentuk itu menjadi bahan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab C dan menjadi pemeriksaan hasil. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (pemeriksaan letak pusat massa). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.6 (pemeriksaan letak pusat massa).</p>
<h4>Kesalahan umum</h4>
<p>Menerima absis pusat massa yang tidak nol pada pelat simetris terhadap sumbu y.</p>

</details>

<details>
<summary><h3>E. Pusat massa dan titik berat</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perbedaan konseptual antara pusat massa dan titik berat ketika medan gravitasi seragam maupun tidak seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan pusat massa dari titik berat, lalu menjelaskan kapan keduanya berimpit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pusat massa bergantung pada sebaran massa</li>
<li>Titik berat bergantung pada medan gravitasi</li>
<li>Contoh benda pada medan seragam</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pusat massa bergantung pada sebaran massa, sedangkan titik berat bergantung pada medan gravitasi. Pada medan seragam keduanya berimpit, sehingga istilahnya sering ditukar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perbandingan definisi: x̄<sub>massa</sub> = ∫ x dm / ∫ dm, sedangkan x̄<sub>berat</sub> = ∫ x g(x) dm / ∫ g(x) dm. Bila g tetap, faktor g saling meniadakan sehingga keduanya berimpit. Prosedur: periksa apakah percepatan gravitasi g dapat dianggap konstan pada skala benda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada pelat seragam di ruang laboratorium (g = 9,8 m/s² konstan), x̄<sub>berat</sub> = (g ∫ x dm)/(g ∫ dm) = x̄<sub>massa</sub>. Latihan: jelaskan keadaan ketika pusat massa dan titik berat berbeda. Kunci singkat: ketika benda sangat tinggi atau berada dalam medan gravitasi yang nilainya berubah menurut posisi.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas medan gravitasi tidak seragam secara rinci; bentuk itu di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A sampai D dan menjadi pembedaan istilah. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (pusat massa dan titik berat). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.6 (pusat massa dan titik berat).</p>
<h4>Kesalahan umum</h4>
<p>Memakai istilah titik berat pada medan yang tidak seragam, sehingga pernyataannya tidak sah.</p>

</details>

<details>
<summary><h3>F. Kasus batas: pusat massa di luar benda</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kasus batas ketika pusat massa berada di ruang kosong di luar badan kawat atau pelat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan bagaimana pusat massa dapat berada di luar bendanya, lalu memberi contohnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pusat massa bukan bagian benda</li>
<li>Contoh kawat berbentuk huruf U</li>
<li>Tafsiran pusat massa sebagai titik seimbang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pusat massa tidak harus berada di dalam benda. Pada benda berbentuk lengkung terbuka, pusat massanya dapat berada di ruang kosong, dan itu tidak mengurangi maknanya sebagai titik seimbang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sifat kepadatan tak cembung: untuk benda berbentuk cekung atau melengkung (seperti huruf U, L, atau cincin), rata-rata tertimbang posisi (x̄, ȳ) tetap dihitung dengan rumus momen baku M<sub>y</sub>/M dan M<sub>x</sub>/M meski titiknya tidak terletak pada bahan benda. Prosedur: hitung koordinat tiap segmen, gabungkan momennya, lalu tafsirkan posisinya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kawat seragam berbentuk huruf U dengan kaki di x = −1 dan x = 1 sepanjang y ∈ [0, 2] serta alas di y = 0 sepanjang x ∈ [−1, 1] (total panjang 6) memiliki x̄ = 0 dan ȳ = (2(1) + 2(1) + 2(0))/6 = 2/3, yang berada di ruang kosong tengah. Latihan: periksa apakah pusat massa kawat huruf L siku-siku dengan kaki sepanjang 2 di sumbu x dan sumbu y terletak di dalam bahan. Kunci singkat: (x̄, ȳ) = (0,5, 0,5), berada di luar badan kawat.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas kestabilan benda; bentuk itu menjadi bahan pelajaran fisika.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 7 dan menjadi peringatan tafsiran. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (kasus batas: pusat massa di luar benda). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.6 (kasus batas: pusat massa di luar benda).</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan hasilnya salah karena pusat massanya di luar benda, padahal keadaan itu wajar.</p>

</details>

</details>

<details>
<summary><h2>Bab 8: Nilai Rata-Rata Fungsi pada Selang Tertutup</h2></summary>
<p><strong>Catatan:</strong> Bab ini memindahkan gagasan rata-rata dari daftar angka ke fungsi. Pada fungsi kontinu, rata-rata dihitung dari integral dan dibagi panjang selangnya.</p>

<details>
<summary><h3>A. Gagasan rata-rata pada fungsi kontinu</h3></summary>
<p><strong>Catatan:</strong> Memeriksa gagasan nilai rata-rata fungsi kontinu pada selang tertutup sebagai perumuman rata-rata diskret.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan gagasan rata-rata fungsi, lalu membedakannya dari rata-rata daftar angka.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rata-rata sebagai hasil bagi integral dan panjang selang</li>
<li>Perbedaan dengan rata-rata aritmetika biasa</li>
<li>Contoh rata-rata y = x pada [0, 2]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rata-rata fungsi adalah tinggi rata-rata kurvanya pada selang tertentu. Nilai itu diperoleh dari integral dibagi panjang selang, bukan dari penjumlahan sejumlah nilai terbatas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus nilai rata-rata: f<sub>rata</sub> = (1/(b − a)) ∫<sub>a</sub><sup>b</sup> f(x) dx. Prosedur: hitung luas bertanda di bawah kurva pada [a, b], lalu bagi dengan panjang selang (b − a) untuk memperoleh tinggi persegi panjang setara.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk f(x) = x pada [0, 2], f<sub>rata</sub> = (1/(2 − 0)) ∫<sub>0</sub><sup>2</sup> x dx = ½ [x²/2]<sub>0</sub><sup>2</sup> = ½(2) = 1. Latihan: hitung rata-rata f(x) = x pada [0, 4]. Kunci singkat: f<sub>rata</sub> = (1/4) ∫<sub>0</sub><sup>4</sup> x dx = (1/4)(8) = 2.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas rata-rata berbobot; bentuk itu dibahas pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Buku 10 Bab 17 dan menjadi dasar bab ini. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.5 (gagasan rata-rata pada fungsi kontinu). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §1.2 (gagasan rata-rata pada fungsi kontinu).</p>
<h4>Kesalahan umum</h4>
<p>Membagi integral dengan banyaknya titik sampel, padahal pembaginya adalah panjang selang.</p>

</details>

<details>
<summary><h3>B. Rumus nilai rata-rata dan penerapannya</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penerapan rumus nilai rata-rata integral untuk fungsi polinomial dan fungsi non-linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan rumus nilai rata-rata, lalu menghitungnya untuk beberapa fungsi sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>f̄ = (1/(b − a))∫f(x) dx</li>
<li>Panjang selang sebagai pembagi</li>
<li>Contoh y = x² pada [0, 3]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai rata-rata fungsi dihitung dengan membagi integralnya oleh panjang selang. Pembagi itu harus positif, dan arah batasnya disusun menaik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus baku: f<sub>rata</sub> = (1/(b − a)) [F(b) − F(a)] dengan F′ = f. Prosedur: pastikan panjang pembagi b − a dihitung benar (terutama jika a ≠ 0), evaluasi integral tentu ∫<sub>a</sub><sup>b</sup> f(x) dx, lalu kalikan dengan 1/(b − a).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: rata-rata f(x) = x² pada [0, 3] adalah f<sub>rata</sub> = (1/3) ∫<sub>0</sub><sup>3</sup> x² dx = (1/3)[x³/3]<sub>0</sub><sup>3</sup> = (1/3)(9) = 3. Latihan: hitung rata-rata f(x) = x² pada [0, 6]. Kunci singkat: f<sub>rata</sub> = (1/6)[x³/3]<sub>0</sub><sup>6</sup> = 72/6 = 12.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas selang yang batasnya tak berhingga; bentuk itu di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi rumus utama. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.5 (rumus nilai rata-rata dan penerapannya). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §1.2 (rumus nilai rata-rata dan penerapannya).</p>
<h4>Kesalahan umum</h4>
<p>Memakai panjang selang yang salah, sehingga hasilnya keliru sebanding kekeliruan panjangnya.</p>

</details>

<details>
<summary><h3>C. Rata-rata fungsi trigonometri</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perhitungan nilai rata-rata fungsi trigonometri serta pengaruh panjang selang terhadap pembatalan bagian positif dan negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung rata-rata fungsi trigonometri pada satu periode, lalu menafsirkan hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rata-rata sinus pada satu periode</li>
<li>Peran simetri pada hasil</li>
<li>Contoh sin x pada [0, π]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rata-rata fungsi trigonometri pada satu periode penuh sering nol karena simetri di atas dan di bawah sumbu. Pada setengah periode, rata-ratanya tidak nol dan perlu dihitung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus pada fungsi periodik: f<sub>rata</sub> = (1/(b − a)) ∫<sub>a</sub><sup>b</sup> A sin(ωx) dx. Prosedur: periksa apakah selang [a, b] mencakup setengah periode atau satu periode penuh, lalu integralkan dengan cermat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: rata-rata sin x pada [0, π] adalah (1/π) ∫<sub>0</sub><sup>π</sup> sin x dx = (1/π)[−cos x]<sub>0</sub><sup>π</sup> = 2/π ≈ 0,6366, sedangkan pada [0, 2π] adalah (1/(2π))(0) = 0. Latihan: hitung rata-rata cos x pada [0, π/2]. Kunci singkat: (2/π) ∫<sub>0</sub><sup>π/2</sup> cos x dx = 2/π ≈ 0,6366.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas rata-rata fungsi trigonometri bersumbu geser; bentuk itu dihitung dengan cara yang sama.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan menjadi penerapan trigonometri. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.5 (rata-rata fungsi trigonometri). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §1.2 (rata-rata fungsi trigonometri).</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan rata-rata nol pada sembarang selang karena fungsinya trigonometri.</p>

</details>

<details>
<summary><h3>D. Rata-rata sebagai laju tetap yang setara</h3></summary>
<p><strong>Catatan:</strong> Memeriksa tafsiran fisis nilai rata-rata sebagai laju tetap setara yang menghasilkan akumulasi total yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan rata-rata fungsi sebagai laju tetap yang setara, lalu memakainya pada soal laju.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Laju tetap setara memberi total yang sama</li>
<li>Contoh laju 2t + 6 pada [0, 2]</li>
<li>Pemeriksaan melalui total</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rata-rata fungsi laju adalah laju tetap yang menghasilkan total sama pada selang itu. Tafsiran ini memberi pemeriksaan langsung terhadap hasil integralnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kesetaraan total: ∫<sub>a</sub><sup>b</sup> r(t) dt = r<sub>rata</sub> · (b − a). Prosedur: hitung total akumulasi Q = ∫<sub>a</sub><sup>b</sup> r(t) dt, bagi dengan durasi (b − a) untuk memperoleh r<sub>rata</sub>, lalu verifikasi bahwa r<sub>rata</sub>(b − a) kembali sama dengan Q.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: laju r(t) = 2t + 6 pada [0, 2] memberi total Q = [t² + 6t]<sub>0</sub><sup>2</sup> = 16, sehingga r<sub>rata</sub> = 16 / 2 = 8 (laju tetap 8 selama 2 jam juga memberi 8 × 2 = 16). Latihan: hitung rata-rata laju 3t + 4 pada [0, 4]. Kunci singkat: Q = [1,5t² + 4t]<sub>0</sub><sup>4</sup> = 40, sehingga r<sub>rata</sub> = 40/4 = 10.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas laju yang berubah secara acak; bentuk itu memerlukan model statistik.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan Buku 10 Bab 9. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.5 (rata-rata sebagai laju tetap yang setara). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §1.2 (rata-rata sebagai laju tetap yang setara).</p>
<h4>Kesalahan umum</h4>
<p>Mengambil laju pada awal selang sebagai rata-ratanya, sehingga totalnya tidak sesuai.</p>

</details>

<details>
<summary><h3>E. Kasus batas: fungsi yang tidak kontinu pada selang</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perhitungan nilai rata-rata pada fungsi kontinu sepotong-sepotong yang memiliki lompatan berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangani fungsi yang tidak kontinu pada selang, lalu memecah integralnya sebelum merata-ratakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik lompat di dalam selang</li>
<li>Pemecahan selang sebagai perbaikan</li>
<li>Contoh fungsi sepotong</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi yang tidak kontinu pada selang masih dapat dirata-ratakan bila integralnya ada. Integralnya dipecah di titik lompat, lalu hasilnya dibagi panjang selang seluruhnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Keaditifan integral: f<sub>rata</sub> = (1/(b − a)) [∫<sub>a</sub><sup>c</sup> f(x) dx + ∫<sub>c</sub><sup>b</sup> f(x) dx]. Prosedur: pecah selang di titik lompatan c, integralkan masing-masing cabang, jumlahkan hasilnya, lalu bagi dengan panjang selang total (b − a).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: fungsi bernilai 1 pada [0, 1) dan 3 pada [1, 2] memiliki f<sub>rata</sub> = (1/2)[∫<sub>0</sub><sup>1</sup> 1 dx + ∫<sub>1</sub><sup>2</sup> 3 dx] = (1 + 3)/2 = 2. Latihan: hitung rata-rata fungsi bernilai 0 pada [0, 1) dan 4 pada [1, 2]. Kunci singkat: f<sub>rata</sub> = (0 + 4)/2 = 2.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas fungsi dengan lompatan tak terhingga banyaknya; bentuk itu di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan Buku 10 Bab 12. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.5 (kasus batas: fungsi yang tidak kontinu). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §1.2 (kasus batas: fungsi yang tidak kontinu).</p>
<h4>Kesalahan umum</h4>
<p>Membagi integral hanya pada satu bagian selang, sehingga rata-ratanya terlalu besar.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Sifat Nilai Rata-Rata dan Teorema Nilai Rata-Rata Integral</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan jaminan atas nilai rata-rata: pada fungsi kontinu, ada titik yang nilainya sama dengan rata-rata. Jaminan itu dipakai untuk menaksir dan untuk memeriksa hasil.</p>

<details>
<summary><h3>A. Pernyataan teorema nilai rata-rata integral</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pernyataan formal Teorema Nilai Rata-Rata Integral beserta syarat kekontinuannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyatakan teorema nilai rata-rata integral, lalu menjelaskan syaratnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi kontinu pada selang tertutup</li>
<li>Titik c dengan f(c) sama dengan rata-ratanya</li>
<li>Contoh y = x² pada [0, 3]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema nilai rata-rata integral menjamin adanya titik di dalam selang yang nilai fungsinya sama dengan rata-rata. Syaratnya fungsi kontinu pada selang tertutup.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Teorema Nilai Rata-Rata Integral: jika f kontinu pada [a, b], maka ada c ∈ [a, b] sehingga f(c) = f<sub>rata</sub> = (1/(b − a)) ∫<sub>a</sub><sup>b</sup> f(x) dx. Prosedur: pastikan f kontinu pada [a, b], hitung f<sub>rata</sub>, lalu selesaikan f(c) = f<sub>rata</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk f(x) = x² pada [0, 3], f<sub>rata</sub> = 3, sehingga c² = 3 memberi c = √3 ≈ 1,732 ∈ [0, 3]. Latihan: cari c untuk f(x) = x² pada [0, 6]. Kunci singkat: f<sub>rata</sub> = 12, sehingga c = √12 = 2√3 ≈ 3,464.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas bukti teorema; bukti itu memakai sifat kekontinuan pada selang tertutup.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 8 Subbab B dan menjadi pernyataan utama. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.5 (pernyataan teorema nilai rata-rata). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §1.3 (pernyataan teorema nilai rata-rata).</p>
<h4>Kesalahan umum</h4>
<p>Mencari titik c di luar selang, sehingga hasilnya tidak memenuhi teorema.</p>

</details>

<details>
<summary><h3>B. Menentukan titik yang mencapai rata-rata</h3></summary>
<p><strong>Catatan:</strong> Memeriksa cara menentukan seluruh titik c di dalam selang [a, b] yang memenuhi f(c) = f<sub>rata</sub>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan titik yang mencapai nilai rata-rata, lalu memeriksa hasilnya pada grafik fungsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyelesaian f(c) sama dengan rata-rata</li>
<li>Kemungkinan lebih dari satu titik</li>
<li>Contoh fungsi kuadrat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik yang mencapai rata-rata dicari dengan menyelesaikan persamaan nilai fungsi sama dengan rata-ratanya. Pada fungsi yang tidak monoton, titik semacam itu bisa lebih dari satu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penyelesaian persamaan: f(c) = f<sub>rata</sub> dengan syarat penyaring a ≤ c ≤ b. Prosedur: hitung f<sub>rata</sub>, pecahkan persamaan f(c) = f<sub>rata</sub>, lalu buang akar yang berada di luar selang [a, b].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x² pada [−1, 1] memiliki f<sub>rata</sub> = (1/2) ∫<sub>−1</sub><sup>1</sup> x² dx = 1/3, sehingga c² = 1/3 menghasilkan dua titik sah c = −1/√3 dan c = 1/√3 di dalam [−1, 1]. Latihan: cari c untuk f(x) = x² pada [1, 3]. Kunci singkat: f<sub>rata</sub> = (1/2)(26/3) = 13/3, sehingga c = √(13/3) ≈ 2,082 (akar negatif ditolak).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas penyelesaian numerik untuk persamaan yang tidak tertutup; bentuk itu ditaksir.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi penerapan utama. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.5 (menentukan titik yang mencapai rata-rata). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §1.3 (menentukan titik yang mencapai rata-rata).</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan hanya satu titik padahal ada dua, sehingga gambarannya tidak lengkap.</p>

</details>

<details>
<summary><h3>C. Rata-rata fungsi yang terbatas antara dua nilai</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penaksiran batas bawah dan batas atas nilai rata-rata dari nilai minimum dan maksimum fungsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan bahwa rata-rata fungsi kontinu terletak di antara nilai terkecil dan terbesarnya, lalu memakainya untuk menaksir.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas rata-rata dari nilai minimum dan maksimum</li>
<li>Taksiran tanpa menghitung integral</li>
<li>Contoh fungsi yang nilainya antara 2 dan 5</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rata-rata fungsi kontinu selalu terletak di antara nilai terkecil dan terbesarnya. Batas itu memberi taksiran cepat dan pemeriksaan hasil integral.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertidaksamaan nilai rata-rata: jika m ≤ f(x) ≤ M pada [a, b], maka m ≤ f<sub>rata</sub> ≤ M. Prosedur: cari nilai terkecil m dan terbesar M pada [a, b] untuk langsung mengapit nilai rata-rata sebelum atau untuk memeriksa integral.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika 2 ≤ f(x) ≤ 5 pada [0, 4], maka 8 ≤ ∫<sub>0</sub><sup>4</sup> f(x) dx ≤ 20 sehingga 2 ≤ f<sub>rata</sub> ≤ 5. Latihan: taksir apitan dan hitung nilai eksak rata-rata f(x) = x² + 1 pada [0, 3]. Kunci singkat: apitan 1 ≤ f<sub>rata</sub> ≤ 10; nilai eksak f<sub>rata</sub> = (1/3)[x³/3 + x]<sub>0</sub><sup>3</sup> = 4.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas batas yang lebih tajam melalui turunan; bentuk itu menjadi bahan Buku 05.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi pemeriksaan cepat. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.5 (rata-rata fungsi yang terbatas antara dua). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §1.3 (rata-rata fungsi yang terbatas antara dua).</p>
<h4>Kesalahan umum</h4>
<p>Menerima rata-rata di luar batas nilai fungsinya tanpa memeriksa kembali.</p>

</details>

<details>
<summary><h3>D. Rata-rata dan nilai yang dijamin muncul</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kesimpulan eksistensi nilai fungsi berdasarkan tanda atau nilai rata-rata pada suatu selang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghubungkan rata-rata dengan nilai yang dijamin muncul pada fungsi kontinu, lalu menjelaskan kegunaannya pada penaksiran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jaminan keberadaan tanpa menunjukkan letaknya</li>
<li>Kegunaan pada penaksiran dan pembuktian</li>
<li>Contoh fungsi yang nilainya tidak pernah nol</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema menjamin keberadaan titik, tetapi tidak menunjukkan letaknya. Jaminan itu berguna untuk pembuktian dan penaksiran, bukan untuk perhitungan langsung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Implikasi keberadaan: untuk f kontinu pada [a, b], jika f<sub>rata</sub> &gt; 0 maka ada c ∈ [a, b] dengan f(c) &gt; 0; jika f<sub>rata</sub> = 0 maka f wajib bernilai nol di sedikitnya satu titik c. Prosedur: hubungkan tanda rata-rata dengan Teorema Nilai Rata-Rata Integral.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bila suhu rata-rata harian kontinu pada [0, 24] jam adalah 28 °C, pasti ada saat c ketika suhu tepat 28 °C; bila rata-rata suatu fungsi kontinu positif, fungsi itu pasti pernah bernilai positif. Latihan: jelaskan jaminan untuk fungsi kontinu dengan rata-rata nol pada [a, b]. Kunci singkat: terdapat sedikitnya satu c ∈ [a, b] sehingga f(c) = 0.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas teorema nilai antara; kaitannya dipakai sebagai perbandingan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A sampai C dan menjadi tafsiran teorema. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.5 (rata-rata dan nilai yang dijamin muncul). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §1.3 (rata-rata dan nilai yang dijamin muncul).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap teorema menunjukkan letak titiknya, sehingga pencariannya dilewati.</p>

</details>

<details>
<summary><h3>E. Kasus batas: fungsi yang tidak kontinu</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kegagalan jaminan titik c pada Teorema Nilai Rata-Rata Integral apabila fungsi tidak kontinu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan teorema yang gagal pada fungsi tidak kontinu, lalu menjelaskan penyebabnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh fungsi bernilai 1 dan 3</li>
<li>Kegagalan mencapai rata-rata</li>
<li>Peran syarat kekontinuan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada fungsi yang tidak kontinu, rata-rata tetap dapat dihitung, tetapi nilainya mungkin tidak pernah dicapai. Kegagalan itu memperlihatkan bahwa syarat kekontinuan pada teorema bukan hiasan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat kekontinuan: f<sub>rata</sub> tetap ada bagi fungsi kontinu sepotong-sepotong, tetapi persamaan f(c) = f<sub>rata</sub> tidak wajib memiliki penyelesaian di [a, b]. Prosedur: hitung f<sub>rata</sub> terlebih dahulu, lalu uji apakah nilai tersebut ada dalam daerah hasil f pada [a, b].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: fungsi f(x) = 2 pada [0, 2) dan f(x) = 6 pada [2, 3] memiliki f<sub>rata</sub> = (1/3)[∫<sub>0</sub><sup>2</sup> 2 dx + ∫<sub>2</sub><sup>3</sup> 6 dx] = (4 + 6)/3 = 10/3 ≈ 3,33, yang tidak pernah dicapai f. Latihan: periksa apakah f(x) = −1 pada [0, 1) dan f(x) = 5 pada [1, 3] mencapai rata-ratanya. Kunci singkat: f<sub>rata</sub> = (−1 + 10)/3 = 3, namun f hanya bernilai −1 atau 5 sehingga c tidak ada.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas fungsi dengan lompatan yang dapat diisi; bentuk itu menjadi fungsi kontinu setelah didefinisikan ulang.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 9 dan menjadi peringatan syarat teorema. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.5 (kasus batas: fungsi yang tidak kontinu). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §1.3 (kasus batas: fungsi yang tidak kontinu).</p>
<h4>Kesalahan umum</h4>
<p>Memakai teorema pada fungsi tidak kontinu, sehingga jaminan yang dikutip tidak berlaku.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Nilai Rata-Rata pada Model Ekonomi dan Sosial</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai nilai rata-rata pada model ekonomi dan sosial. Yang ditekankan adalah pemilihan fungsi yang tepat dan penafsiran hasilnya, bukan teori ekonominya.</p>

<details>
<summary><h3>A. Rata-rata laju produksi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penerapan nilai rata-rata fungsi pada laju produksi pabrik atau aliran barang dalam selang waktu tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung rata-rata laju produksi, lalu menafsirkannya sebagai kapasitas tetap yang setara.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Laju produksi sebagai fungsi waktu</li>
<li>Rata-rata sebagai kapasitas tetap setara</li>
<li>Contoh laju 100 + 10t satuan per jam pada [0, 4]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rata-rata laju produksi adalah kapasitas tetap yang menghasilkan jumlah produksi sama pada selang itu. Tafsiran itu memudahkan perencanaan karena satu angka mewakili seluruh selang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus laju produksi rata-rata: P<sub>rata</sub> = (1/(t<sub>2</sub> − t<sub>1</sub>)) ∫<sub>t<sub>1</sub></sub><sup>t<sub>2</sub></sup> P(t) dt. Prosedur: pastikan satuan laju (unit/jam) konsisten dengan satuan waktu t (jam), integralkan P(t), lalu bagi dengan (t<sub>2</sub> − t<sub>1</sub>).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: laju P(t) = 100 + 10t unit/jam pada [0, 4] jam memberi total ∫<sub>0</sub><sup>4</sup> (100 + 10t) dt = [100t + 5t²]<sub>0</sub><sup>4</sup> = 480 unit, sehingga P<sub>rata</sub> = 480 / 4 = 120 unit/jam. Latihan: hitung rata-rata laju 80 + 5t pada [0, 6] jam. Kunci singkat: total = 480 + 90 = 570 unit, P<sub>rata</sub> = 570/6 = 95 unit/jam.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas perencanaan produksi secara rinci; bentuk itu menjadi bahan pelajaran manajemen.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 8 Subbab D dan menjadi penerapan pertama. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.4 &amp; §6.5 (rata-rata laju produksi). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.6 &amp; §5.3 (rata-rata laju produksi).</p>
<h4>Kesalahan umum</h4>
<p>Mengambil laju pada akhir selang sebagai rata-ratanya, sehingga angkanya terlalu tinggi.</p>

</details>

<details>
<summary><h3>B. Rata-rata biaya per satuan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perhitungan biaya rata-rata per satuan produksi dari fungsi biaya marginal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung rata-rata biaya per satuan, lalu membandingkannya dengan biaya pada satu titik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Biaya total sebagai integral biaya marginal</li>
<li>Rata-rata biaya per satuan</li>
<li>Contoh biaya marginal 20 + 2x pada [0, 10]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Biaya total diperoleh dari integral biaya marginal, dan rata-rata biaya per satuan adalah biaya total dibagi jumlah satuannya. Nilai itu berbeda dari biaya marginal pada satu titik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus biaya rata-rata: C<sub>rata</sub>(x) = [C(0) + ∫<sub>0</sub><sup>x</sup> C′(u) du] / x; bila biaya tetap C(0) = 0, maka C<sub>rata</sub> = (1/x) ∫<sub>0</sub><sup>x</sup> C′(u) du. Prosedur: integralkan biaya marginal C′(u) pada [0, x], tambahkan biaya tetap jika ada, lalu bagi dengan jumlah unit x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: biaya marginal C′(x) = 20 + 2x pada [0, 10] dengan C(0) = 0 memberi biaya total ∫<sub>0</sub><sup>10</sup> (20 + 2x) dx = [20x + x²]<sub>0</sub><sup>10</sup> = 300, sehingga biaya rata-rata = 300 / 10 = 30 per satuan. Latihan: hitung biaya rata-rata untuk C′(x) = 10 + 4x pada [0, 4] (C(0) = 0). Kunci singkat: total = [10x + 2x²]<sub>0</sub><sup>4</sup> = 72, rata-rata = 72/4 = 18 per satuan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas biaya tetap; bentuk itu ditambahkan di luar integral.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi penerapan biaya. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.4 &amp; §6.5 (rata-rata biaya per satuan). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.6 &amp; §5.3 (rata-rata biaya per satuan).</p>
<h4>Kesalahan umum</h4>
<p>Menyebut biaya marginal pada satu titik sebagai rata-rata biaya per satuan.</p>

</details>

<details>
<summary><h3>C. Rata-rata pada data penduduk dan kepadatan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa nilai rata-rata fungsi kepadatan penduduk atau kepadatan lalu lintas sepanjang suatu koridor satu dimensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung rata-rata kepadatan penduduk, lalu menafsirkannya pada wilayah memanjang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kepadatan sebagai fungsi jarak</li>
<li>Rata-rata kepadatan sepanjang wilayah</li>
<li>Contoh kepadatan 200 + 20x jiwa per kilometer pada [0, 5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada wilayah yang dimodelkan memanjang, kepadatan penduduk dinyatakan sebagai fungsi jarak. Rata-ratanya memberi gambaran satu angka yang mewakili seluruh wilayah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus kepadatan rata-rata koridor: ρ<sub>rata</sub> = (1/(b − a)) ∫<sub>a</sub><sup>b</sup> ρ(x) dx. Prosedur: integralkan kepadatan ρ(x) untuk memperoleh populasi total pada segmen jalan [a, b], lalu bagi dengan panjang segmen (b − a).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kepadatan ρ(x) = 200 + 20x jiwa/km pada [0, 5] km memberi populasi ∫<sub>0</sub><sup>5</sup> (200 + 20x) dx = [200x + 10x²]<sub>0</sub><sup>5</sup> = 1.250 jiwa, sehingga ρ<sub>rata</sub> = 1.250 / 5 = 250 jiwa/km. Latihan: hitung rata-rata kepadatan 150 + 30x jiwa/km pada [0, 4] km. Kunci singkat: total = [150x + 15x²]<sub>0</sub><sup>4</sup> = 840 jiwa, rata-rata = 840/4 = 210 jiwa/km.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas wilayah dua dimensi; bentuk itu menjadi bahan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan B dan menjadi penerapan sosial. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.4 &amp; §6.5 (rata-rata pada data penduduk dan kepadatan). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.6 &amp; §5.3 (rata-rata pada data penduduk dan kepadatan).</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan kepadatan rata-rata dengan panjang wilayah tanpa memeriksa satuannya.</p>

</details>

<details>
<summary><h3>D. Rata-rata pada fungsi yang naik tajam</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perbandingan antara nilai rata-rata fungsi yang naik tajam (cekung ke atas) dengan nilai di titik tengah selang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan rata-rata pada fungsi yang naik tajam, lalu menjelaskan mengapa rata-rata lebih dekat ke nilai rendah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi naik tajam di ujung selang</li>
<li>Rata-rata lebih dekat ke nilai awal</li>
<li>Contoh fungsi kuadrat pada selang lebar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada fungsi yang naik tajam, rata-rata lebih dekat ke nilai awalnya karena sebagian besar selang ditempati nilai rendah. Tafsiran itu penting agar rata-rata tidak disalahartikan sebagai nilai tengah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perbandingan kurva cekung ke atas: bila f″(x) &gt; 0 pada [a, b], maka f<sub>rata</sub> &gt; f((a + b)/2). Prosedur: hitung f<sub>rata</sub> dengan integral, hitung nilai di titik tengah f((a + b)/2), lalu bandingkan besarnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x² pada [0, 6] memiliki f<sub>rata</sub> = (1/6) ∫<sub>0</sub><sup>6</sup> x² dx = 12, lebih besar daripada nilai di titik tengah f(3) = 9 dan lebih kecil dari nilai ujung f(6) = 36. Latihan: bandingkan f<sub>rata</sub> dan nilai tengah untuk f(x) = x³ pada [0, 3]. Kunci singkat: f<sub>rata</sub> = (1/3)[x⁴/4]<sub>0</sub><sup>3</sup> = 20,25/3 = 6,75, sedangkan nilai tengah f(1,5) = 3,375 (f<sub>rata</sub> = 2 × nilai tengah).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas sebaran nilai fungsi; bentuk itu menjadi bahan cabang Statistika.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi tafsiran hati-hati. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.4 &amp; §6.5 (rata-rata pada fungsi yang naik tajam). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.6 &amp; §5.3 (rata-rata pada fungsi yang naik tajam).</p>
<h4>Kesalahan umum</h4>
<p>Menyebut rata-rata sebagai nilai tengah selang, sehingga tafsirannya menyesatkan.</p>

</details>

<details>
<summary><h3>E. Kasus batas: rata-rata pada selang yang dipilih sembarang</h3></summary>
<p><strong>Catatan:</strong> Memeriksa sensitivitas nilai rata-rata terhadap pemilihan batas selang pengamatan yang sembarang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan bagaimana rata-rata berubah ketika selangnya diubah, lalu menjelaskan akibatnya pada laporan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rata-rata bergantung pada selang</li>
<li>Bahaya memilih selang yang menguntungkan</li>
<li>Contoh laju pada dua selang berbeda</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rata-rata fungsi bergantung pada selang yang dipilih. Melaporkan rata-rata tanpa menyebut selangnya membuat angkanya tidak dapat ditafsirkan, dan pemilihan selang yang menguntungkan dapat menyesatkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ketergantungan selang: f<sub>rata</sub>([a, b]) = (1/(b − a)) ∫<sub>a</sub><sup>b</sup> f(x) dx bergantung langsung pada a dan b bila f tidak konstan. Prosedur: selalu nyatakan selang acuan secara eksplisit bersama hasil rata-rata, dan hindari membandingkan rata-rata dari selang berbeda tanpa konteks.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: laju 100 + 10t memiliki rata-rata (1/1)[100t + 5t²]<sub>0</sub><sup>1</sup> = 105 pada [0, 1], tetapi pada [0, 4] rata-ratanya 120. Latihan: hitung rata-rata laju 100 + 10t pada [0, 2]. Kunci singkat: rata-rata = (1/2)[100t + 5t²]<sub>0</sub><sup>2</sup> = 220/2 = 110.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pemilihan selang yang sah secara statistik; bentuk itu menjadi bahan cabang Statistika.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 10 dan menjadi peringatan pelaporan. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.4 &amp; §6.5 (kasus batas: rata-rata pada selang yang). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.6 &amp; §5.3 (kasus batas: rata-rata pada selang yang).</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan rata-rata tanpa selangnya, sehingga angkanya tidak dapat diperiksa.</p>

</details>

</details>

<details>
<summary><h2>Bab 11: Media dengan Kepadatan Tidak Seragam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani bahan yang kepadatannya berubah menurut posisi. Polanya sama dengan bab sebelumnya, tetapi fungsinya berubah dan pemeriksaan satuannya menjadi lebih menuntut.</p>

<details>
<summary><h3>A. Kepadatan sebagai fungsi posisi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemodelan media padat satu dimensi dengan kepadatan yang berubah kontinu sebagai fungsi posisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun kepadatan sebagai fungsi posisi, lalu menjelaskan akibatnya pada besaran total.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kepadatan yang bergantung pada satu arah</li>
<li>Penjumlahan potongan sebagai jalan satu-satunya</li>
<li>Contoh kepadatan 3 + x pada batang panjang 4</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila kepadatan berubah menurut posisi, besaran totalnya tidak dapat dihitung dengan satu perkalian. Setiap potongan harus dihitung dengan kepadatannya sendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus massa media: M = ∫<sub>a</sub><sup>b</sup> A · ρ(x) dx (atau ∫<sub>a</sub><sup>b</sup> ρ<sub>lin</sub>(x) dx bila sudah berupa kepadatan linear). Prosedur: kenali apakah ρ(x) berupa massa per panjang atau massa per volume, kalikan luas penampang A jika perlu, lalu integralkan pada [a, b].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: batang dengan kepadatan linear ρ(x) = 3 + x satuan/m pada [0, 4] m memberi M = ∫<sub>0</sub><sup>4</sup> (3 + x) dx = [3x + x²/2]<sub>0</sub><sup>4</sup> = 12 + 8 = 20 satuan. Latihan: hitung massa untuk ρ(x) = 2 + 2x pada [0, 3]. Kunci singkat: M = [2x + x²]<sub>0</sub><sup>3</sup> = 6 + 9 = 15 satuan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas kepadatan yang berubah pada dua arah; bentuk itu menjadi bahan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 5 Subbab B dan menjadi pola dasar bab ini. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3 (kepadatan sebagai fungsi posisi). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (kepadatan sebagai fungsi posisi).</p>
<h4>Kesalahan umum</h4>
<p>Memakai kepadatan pada satu titik sebagai kepadatan seluruh bahan.</p>

</details>

<details>
<summary><h3>B. Batang dengan kepadatan yang mengecil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa batang dengan fungsi kepadatan yang menurun terhadap posisi dan syarat kepadatan tak negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung besaran pada batang yang kepadatannya mengecil, lalu memeriksanya dengan rata-rata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kepadatan yang menurun terhadap posisi</li>
<li>Pemeriksaan melalui kepadatan rata-rata</li>
<li>Contoh kepadatan 5 − x pada [0, 4]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Batang yang kepadatannya mengecil tetap dihitung dengan integral, dan hasilnya dapat diperiksa dengan kepadatan rata-ratanya. Pemeriksaan itu menangkap kesalahan tanda pada fungsi kepadatannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat fisis: ρ(x) ≥ 0 untuk seluruh x ∈ [a, b], dan M = ∫<sub>a</sub><sup>b</sup> ρ(x) dx. Prosedur: periksa nilai ρ(b) di ujung kanan agar tidak negatif sebelum mengintegralkan fungsi kepadatan yang mengecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: batang pada [0, 4] dengan ρ(x) = 5 − x (di ujung x = 4, ρ(4) = 1 ≥ 0) bermassa M = ∫<sub>0</sub><sup>4</sup> (5 − x) dx = [5x − x²/2]<sub>0</sub><sup>4</sup> = 20 − 8 = 12 satuan. Latihan: hitung massa untuk ρ(x) = 6 − 2x pada [0, 2]. Kunci singkat: ρ(2) = 2 ≥ 0; M = [6x − x²]<sub>0</sub><sup>2</sup> = 12 − 4 = 8 satuan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas kepadatan yang menjadi negatif; bentuk itu menandakan model yang tidak sah.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi pemeriksaan model. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3 (batang dengan kepadatan yang mengecil). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (batang dengan kepadatan yang mengecil).</p>
<h4>Kesalahan umum</h4>
<p>Menerima kepadatan negatif di sebagian selang tanpa memeriksa keberlakuan modelnya.</p>

</details>

<details>
<summary><h3>C. Bahan dengan kepadatan yang berubah menurut ketinggian</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perhitungan massa kolom bahan berlapis yang kepadatannya berubah menurut kedalaman atau ketinggian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung besaran pada bahan yang kepadatannya berubah menurut ketinggian, lalu menyesuaikan peubah integralnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kepadatan sebagai fungsi ketinggian</li>
<li>Luas penampang sebagai pengali</li>
<li>Contoh tanah dengan kepadatan 1 + 0,2y pada kedalaman 5</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada bahan yang tersusun tegak, kepadatan berubah menurut ketinggian dan luas penampang menjadi pengali. Integralnya disusun terhadap ketinggian, bukan terhadap panjang mendatar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus kolom vertikal: M = ∫<sub>0</sub><sup>H</sup> A(y) ρ(y) dy. Prosedur: tetapkan arah sumbu kedalaman y, periksa penampang A(y), nyatakan ρ(y) dalam kg/m³ (atau satuan sepadan), lalu integralkan dari permukaan y = 0 ke dasar y = H.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kolom tanah berpenampang tetap A = 2 m² dengan ρ(y) = 1 + 0,2y satuan/m³ pada kedalaman [0, 5] m memiliki M = ∫<sub>0</sub><sup>5</sup> 2(1 + 0,2y) dy = 2[y + 0,1y²]<sub>0</sub><sup>5</sup> = 2(5 + 2,5) = 15 satuan. Latihan: hitung massa untuk ρ(y) = 1 + 0,4y pada kedalaman [0, 5] m dengan A = 2 m². Kunci singkat: M = 2[y + 0,2y²]<sub>0</sub><sup>5</sup> = 2(5 + 5) = 20 satuan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas lapisan dengan kepadatan yang melompat; bentuk itu dipecah pada titik lompatnya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan Bab 6 Subbab A. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3 (bahan dengan kepadatan yang berubah). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (bahan dengan kepadatan yang berubah).</p>
<h4>Kesalahan umum</h4>
<p>Mengintegralkan terhadap panjang mendatar padahal kepadatannya berubah menurut ketinggian.</p>

</details>

<details>
<summary><h3>D. Pemeriksaan satuan pada media tidak seragam</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penyelarasan satuan panjang, luas, dan volume sebelum mengintegralkan fungsi kepadatan media tidak seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa satuan pada media tidak seragam, lalu menemukan sumber ketidaksesuaiannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satuan kepadatan dikali satuan panjang atau luas</li>
<li>Contoh kepadatan per meter dan panjang dalam sentimeter</li>
<li>Penyelarasan satuan sebelum integral</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Satuan hasil integral media tidak seragam adalah hasil kali satuan kepadatan dan satuan diferensialnya. Ketidaksesuaian satuan hampir selalu berasal dari campuran meter dan sentimeter.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konversi satuan baku: 1 m = 100 cm, 1 m² = 10⁴ cm², 1 m³ = 10⁶ cm³. Prosedur: ubah batas integral [a, b] dan peubah fungsi kepadatan ke satuan yang sama persis dengan penyebut kepadatan sebelum menghitung integral.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kepadatan ρ(x) = 3 g/cm pada batang sepanjang 2 m diselaraskan menjadi batas [0, 200] cm sehingga M = ∫<sub>0</sub><sup>200</sup> 3 dx = 600 g. Latihan: selaraskan kepadatan 5 g/m pada batang 300 cm dan hitung massanya. Kunci singkat: panjang = 3 m, sehingga M = ∫<sub>0</sub><sup>3</sup> 5 dx = 15 g.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas satuan nonmetrik; penyelarasan mengikuti faktor baku.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A sampai C dan menjadi pemeriksaan satuan. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3 (pemeriksaan satuan pada media tidak). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (pemeriksaan satuan pada media tidak).</p>
<h4>Kesalahan umum</h4>
<p>Mengintegralkan satuan yang berbeda tanpa penyelarasan, sehingga hasilnya keliru sebesar faktor konversi.</p>

</details>

<details>
<summary><h3>E. Kasus batas: kepadatan yang berubah secara mendadak</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kasus batas media berlapis yang kepadatannya melompat secara mendadak pada batas antar-lapisan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangani kepadatan yang berubah mendadak, lalu memecah integralnya di titik perubahan itu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik tempat kepadatan melompat</li>
<li>Pemecahan integral di titik itu</li>
<li>Contoh dua lapisan berbeda</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kepadatan yang berubah mendadak tidak dapat dinyatakan satu fungsi tunggal. Integralnya dipecah di titik perubahan, dan setiap bagian memakai fungsinya sendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Integrasi sepotong-sepotong: M = ∫<sub>a</sub><sup>c</sup> ρ<sub>1</sub>(x) dx + ∫<sub>c</sub><sup>b</sup> ρ<sub>2</sub>(x) dx. Prosedur: pecah batas integral tepat di bidang batas x = c tempat bahan berganti, hitung tiap lapisan secara terpisah, lalu jumlahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bahan dengan ρ = 1 pada [0, 2] dan ρ = 3 pada [2, 5] bermassa M = ∫<sub>0</sub><sup>2</sup> 1 dx + ∫<sub>2</sub><sup>5</sup> 3 dx = 2 + 9 = 11 satuan. Latihan: hitung massa untuk ρ = 2 pada [0, 1] dan ρ = 5 pada [1, 3]. Kunci singkat: M = 2(1) + 5(2) = 12 satuan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas perubahan yang berlapis banyak; polanya sama dan diulang.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 11 dan menjadi peringatan bagi Bab 15. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3 (kasus batas: kepadatan yang berubah). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (kasus batas: kepadatan yang berubah).</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan satu fungsi pada kepadatan yang melompat, sehingga salah satu lapisan terhitung keliru.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Tekanan dan Gaya Hidrostatis pada Permukaan Tegak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung gaya yang ditimbulkan fluida pada dinding tegak. Tekanan bertambah dengan kedalaman, sehingga gaya total menuntut integral, bukan satu perkalian.</p>

<details>
<summary><h3>A. Tekanan hidrostatis dan kedalaman</h3></summary>
<p><strong>Catatan:</strong> Memeriksa hukum tekanan hidrostatis sebagai fungsi kedalaman dari permukaan bebas fluida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan tekanan hidrostatis, lalu menyusun gaya pada potongan dinding.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tekanan p = ρgh</li>
<li>Gaya pada potongan dinding = tekanan kali luas potongan</li>
<li>Contoh kedalaman 2 m pada air</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tekanan hidrostatis bertambah sebanding kedalaman. Gaya pada setiap potongan dinding adalah tekanan pada kedalaman itu dikali luas potongan, sehingga gaya total menjadi integral.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus tekanan hidrostatis: P(h) = ρgh, dengan ρ massa jenis fluida (1.000 kg/m³ untuk air tawar), g = 9,8 m/s², dan h kedalaman dari permukaan fluida (m), menghasilkan satuan Pascal (Pa = N/m²). Prosedur: ukur h vertikal ke bawah dari permukaan cairan, lalu kalikan ρgh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada kedalaman h = 2 m dalam air tawar, P(2) = 1.000 × 9,8 × 2 = 19.600 Pa. Latihan: hitung tekanan hidrostatis air pada kedalaman 3 m. Kunci singkat: P(3) = 1.000 × 9,8 × 3 = 29.400 Pa.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas tekanan atmosfer di atas permukaan; bentuk itu ditambahkan bila diperlukan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 1 Subbab B dan menjadi dasar bab ini. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (tekanan hidrostatis dan kedalaman). Pembanding: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.4 (tekanan hidrostatis dan kedalaman).</p>
<h4>Kesalahan umum</h4>
<p>Memakai tekanan pada dasar untuk seluruh dinding, sehingga gayanya terlalu besar.</p>

</details>

<details>
<summary><h3>B. Gaya pada dinding tegak berbentuk persegi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perhitungan gaya hidrostatis total pada dinding tegak berbentuk persegi panjang yang terendam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung gaya hidrostatis pada dinding persegi, lalu memeriksanya dengan tekanan rata-rata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lebar dinding tetap</li>
<li>Integral tekanan terhadap kedalaman</li>
<li>Contoh dinding 4 m kali 3 m berisi air penuh</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada dinding persegi, lebarnya tetap sehingga gaya hidrostatis menjadi integral tekanan terhadap kedalaman dikali lebar. Hasilnya dapat diperiksa dengan tekanan pada kedalaman rata-rata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus gaya pada dinding persegi: F = ∫<sub>0</sub><sup>H</sup> ρg · y · L dy = ½ ρg L H², dengan L lebar tetap dan y kedalaman dari permukaan air. Prosedur: susun gaya pita horizontal dF = (ρgy)(L dy), lalu integralkan dari y = 0 sampai kedalaman dasar H.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dinding berlebar L = 4 m dan tinggi H = 3 m yang terisi air penuh menerima F = ∫<sub>0</sub><sup>3</sup> 1.000(9,8)(4y) dy = 39.200[y²/2]<sub>0</sub><sup>3</sup> = 39.200 × 4,5 = 176.400 N. Latihan: hitung gaya pada dinding berlebar 2 m dan tinggi 5 m terisi penuh air. Kunci singkat: F = 9.800 × 2 × (25/2) = 245.000 N.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas dinding miring; bentuk itu menuntut lebar sebagai fungsi kedalaman.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi penerapan pertama. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (gaya pada dinding tegak berbentuk persegi). Pembanding: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.4 (gaya pada dinding tegak berbentuk persegi).</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan tekanan dasar dengan seluruh luas dinding tanpa integral.</p>

</details>

<details>
<summary><h3>C. Gaya pada dinding dengan lebar yang berubah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penyusunan integral gaya hidrostatis pada dinding tegak yang lebarnya berubah terhadap kedalaman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung gaya hidrostatis pada dinding yang lebarnya berubah, lalu menyatakan lebarnya sebagai fungsi kedalaman.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lebar sebagai fungsi kedalaman</li>
<li>Integral tekanan kali lebar</li>
<li>Contoh dinding berbentuk trapesium</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dinding yang lebarnya berubah menuntut lebar sebagai fungsi kedalaman. Integralnya tetap sama, tetapi integrannya memuat dua fungsi kedalaman.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus umum gaya hidrostatis: F = ∫<sub>a</sub><sup>b</sup> ρg · h(y) · w(y) dy, dengan h(y) kedalaman pita dari permukaan air dan w(y) lebar dinding pada ketinggian/kedalaman y. Prosedur: nyatakan w(y) menggunakan persamaan garis atau kurva batas, lalu integralkan h(y)w(y).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dinding trapesium lebar atas 6 m, lebar dasar 4 m, dan tinggi 2 m pada kedalaman y ∈ [0, 2] memiliki w(y) = 6 − y, sehingga F = 9.800 ∫<sub>0</sub><sup>2</sup> y(6 − y) dy = 9.800[3y² − y³/3]<sub>0</sub><sup>2</sup> = 9.800(12 − 8/3) = 9.800(28/3) ≈ 91.467 N. Latihan: susun w(y) dan hitung F untuk trapesium lebar atas 8 m, dasar 4 m, tinggi 2 m terisi penuh air. Kunci singkat: w(y) = 8 − 2y; F = 9.800 ∫<sub>0</sub><sup>2</sup> y(8 − 2y) dy = 9.800(16 − 16/3) ≈ 104.533 N.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas dinding yang lebarnya berubah tidak linear; bentuk itu memakai fungsi yang sesuai.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan menjadi perluasan lebar. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (gaya pada dinding dengan lebar yang). Pembanding: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.4 (gaya pada dinding dengan lebar yang).</p>
<h4>Kesalahan umum</h4>
<p>Memakai lebar dasar untuk seluruh dinding, sehingga gayanya terlalu kecil.</p>

</details>

<details>
<summary><h3>D. Pemeriksaan melalui tekanan pada kedalaman rata-rata</h3></summary>
<p><strong>Catatan:</strong> Memeriksa verifikasi cepat gaya hidrostatis menggunakan tekanan pada kedalaman rata-rata (pusat massa pelat).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa hasil gaya hidrostatis melalui tekanan pada kedalaman rata-rata, lalu menjelaskan keterbatasannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tekanan pada kedalaman rata-rata kali luas</li>
<li>Keterbatasan pada dinding melebar</li>
<li>Contoh dinding persegi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada dinding dengan lebar tetap, gaya hidrostatis sama dengan tekanan pada kedalaman rata-rata dikali luas. Pemeriksaan itu tidak berlaku pada dinding yang lebarnya berubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan pemeriksaan cepat: F = P(ȳ) · A = ρg ȳ A, dengan ȳ kedalaman pusat massa daerah terendam dan A luasnya. Prosedur: untuk persegi atau bangun simetris, tentukan kedalaman tengah ȳ, hitung P(ȳ), lalu kalikan dengan luas A untuk mencocokkan hasil integral.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dinding persegi 5 m × 4 m (A = 20 m²) memiliki pusat di kedalaman ȳ = 2 m, sehingga F = (1.000 × 9,8 × 2) × 20 = 392.000 N (sama dengan hasil integral). Latihan: periksa gaya dinding 3 m × 6 m terisi penuh air memakai tekanan pada kedalaman rata-rata. Kunci singkat: A = 18 m², ȳ = 3 m, F = 9.800(3)(18) = 529.200 N.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas kedalaman rata-rata pada dinding melebar; bentuk itu memerlukan integral langsung.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan menjadi pemeriksaan hasil. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (pemeriksaan melalui tekanan pada). Pembanding: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.4 (pemeriksaan melalui tekanan pada).</p>
<h4>Kesalahan umum</h4>
<p>Memakai pemeriksaan kedalaman rata-rata pada dinding melebar, sehingga hasilnya tidak sesuai.</p>

</details>

<details>
<summary><h3>E. Kasus batas: dinding yang hanya terisi sebagian</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penyesuaian batas integral dan kedalaman acuan ketika dinding tegak hanya terisi fluida sebagian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung gaya hidrostatis pada dinding yang terisi sebagian, lalu menyesuaikan batas integralnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas integral mengikuti tinggi isi</li>
<li>Perbandingan dengan dinding penuh</li>
<li>Contoh dinding 4 m kali 3 m terisi 2 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dinding yang terisi sebagian hanya menerima gaya pada bagian yang terendam. Batas integralnya mengikuti tinggi isi, bukan tinggi dinding.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penyesuaian batas air: jika tinggi dinding H<sub>dinding</sub> namun tinggi air hanya H<sub>air</sub> &lt; H<sub>dinding</sub>, maka integrasi hanya berlangsung pada daerah basah kedalaman y ∈ [0, H<sub>air</sub>]. Prosedur: abaikan bagian dinding di atas permukaan air, lalu integralkan dari permukaan air (h = 0) ke dasar (h = H<sub>air</sub>).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dinding lebar 4 m, tinggi 3 m yang hanya terisi air setinggi H<sub>air</sub> = 2 m menerima F = 9.800 × 4 ∫<sub>0</sub><sup>2</sup> y dy = 39.200 × 2 = 78.400 N. Latihan: hitung gaya pada dinding berlebar 3 m dan tinggi 4 m yang terisi air setinggi 3 m. Kunci singkat: F = 9.800 × 3 ∫<sub>0</sub><sup>3</sup> y dy = 29.400 × 4,5 = 132.300 N.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas fluida berbeda lapisan; bentuk itu dijumlahkan dari beberapa bagian.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 12 dan menjadi peringatan bagi Bab 15. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §8.3 (kasus batas: dinding yang hanya terisi). Pembanding: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.4 (kasus batas: dinding yang hanya terisi).</p>
<h4>Kesalahan umum</h4>
<p>Memakai tinggi dinding sebagai batas integral walaupun isinya kurang, sehingga gayanya terlalu besar.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Kerja Memompa Fluida dari Tangki</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung kerja untuk mengangkat fluida keluar dari tangki. Setiap lapisan fluida diangkat dengan jarak yang berbeda, sehingga kerja total menuntut integral.</p>

<details>
<summary><h3>A. Gagasan lapisan fluida dan jarak angkatnya</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemodelan lapisan fluida tipis horizontal dan penentuan jarak angkatnya ke titik pembuangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun kerja untuk satu lapisan fluida, lalu menjelaskan mengapa jaraknya berbeda setiap lapisan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Berat lapisan sebagai gaya</li>
<li>Jarak angkat bergantung ketinggian lapisan</li>
<li>Contoh tangki silinder setinggi 4 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap lapisan fluida memiliki berat sendiri dan harus diangkat dengan jarak yang bergantung pada ketinggiannya. Karena itu kerja total adalah integral, bukan satu perkalian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Elemen kerja lapisan: ΔW = (berat lapisan) × (jarak angkat) = ρg A(y) Δy · D(y). Prosedur: gambar irisan horizontal setebal Δy pada koordinat y, periksa jarak angkat D(y) ke bibir pembuangan di ujung bawah dan ujung atas fluida.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada tangki setinggi 4 m dengan y diukur dari dasar, lapisan pada ketinggian y memiliki D(y) = 4 − y m; di dasar (y = 0) D = 4 m, di permukaan atas (y = 4) D = 0 m. Latihan: tentukan jarak angkat lapisan pada ketinggian y = 1 m untuk tangki setinggi 4 m. Kunci singkat: D(1) = 4 − 1 = 3 m.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas kebocoran atau gesekan pompa; bentuk itu diabaikan pada model sederhana.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 2 Subbab C dan menjadi gagasan pokok bab ini. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (gagasan lapisan fluida dan jarak angkatnya). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (gagasan lapisan fluida dan jarak angkatnya).</p>
<h4>Kesalahan umum</h4>
<p>Memakai satu jarak angkat untuk seluruh lapisan, sehingga kerjanya keliru.</p>

</details>

<details>
<summary><h3>B. Rumus kerja memompa dan penerapannya</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penerapan integral kerja memompa fluida untuk tangki berpenampang tetap seperti silinder atau balok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan rumus kerja memompa, lalu menghitungnya untuk tangki silinder.</p>
<h4>Poin bahasan</h4>
<ul>
<li>W = ∫ρgA(y)·D(y) dy</li>
<li>A(y) luas lapisan dan D(y) jarak angkat</li>
<li>Contoh tangki silinder jari-jari 1 m dan tinggi 4 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kerja memompa adalah integral berat lapisan dikali jarak angkatnya. Luas lapisan dan jarak angkat dinyatakan sebagai fungsi ketinggian, dan keduanya harus diperiksa pada satu titik sebelum diintegralkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus kerja memompa: W = ∫<sub>a</sub><sup>b</sup> ρg A(y) D(y) dy. Prosedur: substitusi luas penampang A(y) (m²), jarak angkat D(y) (m), massa jenis ρ (1.000 kg/m³ untuk air), dan g = 9,8 m/s², lalu integralkan sepanjang tinggi fluida [a, b].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tangki silinder berjari-jari r = 1 m (A = π m²) dan tinggi 4 m penuh air memberi W = 9.800π ∫<sub>0</sub><sup>4</sup> (4 − y) dy = 9.800π[4y − y²/2]<sub>0</sub><sup>4</sup> = 9.800π(8) = 78.400π ≈ 246.301 J. Latihan: hitung kerja untuk tangki silinder r = 2 m dan tinggi 3 m penuh air. Kunci singkat: W = 9.800(4π) ∫<sub>0</sub><sup>3</sup> (3 − y) dy = 39.200π(4,5) = 176.400π ≈ 554.177 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pompa yang mengangkat fluida melewati ketinggian tertentu; bentuk itu menambah jarak angkat tetap.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi rumus utama. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (rumus kerja memompa dan penerapannya). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (rumus kerja memompa dan penerapannya).</p>
<h4>Kesalahan umum</h4>
<p>Menukar luas lapisan dengan volume total, sehingga integrannya tidak berdimensi kerja per ketinggian.</p>

</details>

<details>
<summary><h3>C. Tangki dengan penampang yang berubah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penyusunan luas penampang A(y) yang berubah terhadap ketinggian pada tangki kerucut atau bola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kerja memompa pada tangki yang penampangnya berubah, lalu menyatakan luas lapisannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Luas lapisan sebagai fungsi ketinggian</li>
<li>Kesebangunan untuk tangki kerucut</li>
<li>Contoh kerucut terbalik jari-jari 2 m dan tinggi 4 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tangki yang penampangnya berubah menuntut luas lapisan sebagai fungsi ketinggian. Pada tangki kerucut, kesebangunan menghubungkan jari-jari lapisan dengan ketinggiannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus penampang berubah: nyatakan jari-jari irisan r(y) memakai kesebangunan segitiga atau persamaan lingkaran, sehingga A(y) = π[r(y)]², lalu W = ∫<sub>a</sub><sup>b</sup> ρg π[r(y)]² D(y) dy. Prosedur: uji r(y) pada y = a dan y = b sebelum mengintegralkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kerucut terbalik puncak di bawah berjari-jari atas 2 m dan tinggi 4 m memiliki r(y) = y/2 dan D(y) = 4 − y, sehingga W = 9.800π ∫<sub>0</sub><sup>4</sup> (y²/4)(4 − y) dy = 2.450π[4y³/3 − y⁴/4]<sub>0</sub><sup>4</sup> = 2.450π(64/3) ≈ 164.201 J. Latihan: hitung kerja untuk kerucut terbalik r = 1 m dan tinggi 3 m penuh air. Kunci singkat: r(y) = y/3, W = 9.800π ∫<sub>0</sub><sup>3</sup> (y²/9)(3 − y) dy = (9.800π/9)(27/4) = 7.350π ≈ 23.091 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas bentuk tangki yang tidak sebangun; bentuk itu memerlukan fungsi luas tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan Buku 13 Bab 12. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (tangki dengan penampang yang berubah). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (tangki dengan penampang yang berubah).</p>
<h4>Kesalahan umum</h4>
<p>Memakai jari-jari puncak untuk seluruh lapisan, sehingga kerjanya terlalu besar.</p>

</details>

<details>
<summary><h3>D. Pemeriksaan melalui energi potensial</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kesesuaian hasil integral kerja memompa dengan energi potensial total berdasarkan pusat massa fluida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa hasil kerja memompa melalui energi potensial, lalu menjelaskan asumsinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Energi potensial seluruh fluida bila terkumpul di satu titik</li>
<li>Perbedaan dengan hasil integral</li>
<li>Contoh tangki silinder</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kerja memompa dapat diperiksa dengan energi potensial jika seluruh fluida dianggap terkumpul pada satu ketinggian. Karena seluruh berat fluida dapat dipusatkan pada ketinggian pusat massanya ȳ, hasil Mg(H − ȳ) sama persis dengan integral kerja memompa (tanpa rugi gesekan).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Identitas pusat massa–kerja pompa: W = ∫<sub>a</sub><sup>b</sup> ρg A(y)(H − y) dy = M g (H − ȳ), dengan M massa total fluida dan ȳ ketinggian pusat massanya. Prosedur: hitung M dan ȳ (bila simetris), kalikan Mg(H − ȳ), lalu cocokkan nilainya dengan integral pompa (tanpa rugi gesekan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: silinder r = 1,5 m dan tinggi 5 m penuh air bermassa M = 1.000π(2,25)(5) = 11.250π kg dengan pusat massa ȳ = 2,5 m, sehingga Mg(5 − 2,5) = 11.250π × 9,8 × 2,5 = 275.625π ≈ 865.901 J, tepat sama dengan integralnya. Latihan: periksa kerja pompa tangki balok 2 × 3 × 4 m penuh air memakai M dan ȳ. Kunci singkat: M = 24.000 kg, ȳ = 2 m, sehingga W = 24.000 × 9,8 × 2 = 470.400 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pemeriksaan melalui daya pompa; bentuk itu menjadi bahan pelajaran fisika.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan Bab 7 Subbab C. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (pemeriksaan melalui energi potensial). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (pemeriksaan melalui energi potensial).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan kerja pompa dengan energi potensial pada satu titik tanpa memeriksa jarak angkatnya.</p>

</details>

<details>
<summary><h3>E. Kasus batas: tangki yang dipompa melewati bibir atas</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penyesuaian fungsi jarak angkat D(y) apabila fluida harus dipompa melewati pipa di atas bibir tangki.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangani tangki yang dipompa melewati bibir atas, lalu menambahkan jarak angkat tetap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jarak angkat tetap di atas tangki</li>
<li>Penambahan pada D(y)</li>
<li>Contoh pompa 2 m di atas tangki</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila fluida harus dipompa melewati ketinggian tertentu di atas tangki, jarak angkatnya bertambah dengan nilai tetap. Penambahan itu harus masuk ke fungsi jarak, bukan ke hasil akhir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penambahan tinggi buang: jika fluida dipompa hingga ketinggian h<sub>ekstra</sub> di atas bibir atas H, maka D(y) = (H + h<sub>ekstra</sub>) − y, sehingga W<sub>baru</sub> = W<sub>bibir</sub> + M g h<sub>ekstra</sub>. Prosedur: tambahkan h<sub>ekstra</sub> pada jarak angkat D(y) sebelum mengintegralkan, lalu verifikasi selisihnya sebesar M g h<sub>ekstra</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: silinder r = 1 m dan tinggi 4 m penuh air (berat total Mg = 39.200π N) yang dipompa 2 m di atas bibir tangki memerlukan D(y) = 6 − y, memberi W = 78.400π + 39.200π(2) = 156.800π ≈ 492.602 J. Latihan: hitung kerja tambahan untuk menaikkan buangan 3 m di atas bibir pada tangki r = 1 m, tinggi 4 m. Kunci singkat: ΔW = 39.200π × 3 = 117.600π ≈ 369.451 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pipa dengan gesekan; bentuk itu menjadi bahan pelajaran teknik.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 13 dan menjadi peringatan bagi Bab 14. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (kasus batas: tangki yang dipompa melewati). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (kasus batas: tangki yang dipompa melewati).</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan jarak tetap pada hasil akhir, sehingga kesalahannya tidak tampak pada satuan.</p>

</details>

</details>

<details>
<summary><h2>Bab 14: Kerja Memompa dan Pemilihan Sumbu Acuan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas satu keputusan yang paling sering menimbulkan kekeliruan: penempatan sumbu acuan. Letak sumbu mengubah bentuk fungsi jarak angkat, tetapi tidak mengubah hasil akhirnya bila disusun dengan benar.</p>

<details>
<summary><h3>A. Dua pilihan sumbu acuan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa dua pilihan penempatan sumbu koordinat vertikal (di dasar tangki vs di permukaan atas/bibir) pada masalah memompa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih sumbu acuan pada perhitungan kerja memompa, lalu menjelaskan akibatnya pada fungsi jarak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sumbu di dasar tangki</li>
<li>Sumbu di permukaan atas tangki</li>
<li>Contoh tangki silinder setinggi 4 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sumbu acuan dapat diletakkan di dasar atau di permukaan atas tangki. Kedua pilihan memberi bentuk fungsi jarak yang berbeda, tetapi hasil integralnya sama bila batasnya disesuaikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dua konvensi sumbu: (1) asal y = 0 di dasar (y ke atas): fluida pada [0, h], jarak angkat D(y) = H − y; (2) asal y = 0 di bibir atas (y ke bawah): jarak angkat D(y) = y, fluida pada [H − h, H]. Prosedur: tetapkan asal dan arah positif sumbu sebelum menulis A(y) dan batas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk tangki penuh setinggi H = 4 m, sumbu di dasar memberi D(y) = 4 − y dengan y ∈ [0, 4], sedangkan sumbu di bibir atas memberi D(y) = y dengan y ∈ [0, 4]. Latihan: tuliskan pasangan (D(y), batas) kedua pilihan sumbu untuk tangki penuh setinggi 6 m. Kunci singkat: di dasar D(y) = 6 − y, [0, 6]; di atas D(y) = y, [0, 6].</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas sumbu acuan di luar tangki; bentuk itu hanya menggeser fungsi jaraknya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 13 Subbab B dan menjadi pokok bab ini. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (dua pilihan sumbu acuan). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (dua pilihan sumbu acuan).</p>
<h4>Kesalahan umum</h4>
<p>Mencampur sumbu acuan dengan batas integral, sehingga jarak angkatnya menjadi negatif.</p>

</details>

<details>
<summary><h3>B. Kesetaraan hasil pada dua sumbu</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kesetaraan nilai integral kerja memompa di bawah pergeseran atau pembalikan sumbu koordinat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan kesetaraan hasil pada dua pilihan sumbu, lalu memeriksa perhitungannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk integral pada kedua pilihan</li>
<li>Pemeriksaan numerik sebagai bukti</li>
<li>Contoh tangki silinder</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kedua pilihan sumbu memberi hasil yang sama karena keduanya hanya mengganti peubah. Pemeriksaan numerik pada satu kasus sederhana memperlihatkan kesetaraan itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Invariansi substitusi linear: jika u = H − y maka du = −dy, sehingga ∫<sub>0</sub><sup>h</sup> A(y)(H − y) dy = ∫<sub>H−h</sub><sup>H</sup> A(H − u) u du. Prosedur: hitung kerja dengan kedua pilihan sumbu pada tangki sederhana untuk memastikan tidak ada kesalahan tanda atau batas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tangki balok berluas alas A = 5 m² dan tinggi H = 4 m penuh air memberi W<sub>dasar</sub> = 9.800(5) ∫<sub>0</sub><sup>4</sup> (4 − y) dy = 392.000 J dan W<sub>atas</sub> = 49.000 ∫<sub>0</sub><sup>4</sup> y dy = 392.000 J. Latihan: bandingkan kedua integral untuk tangki silinder r = 3 m dan tinggi H = 2 m penuh air. Kunci singkat: keduanya menghasilkan 9.800(9π) ∫<sub>0</sub><sup>2</sup> y dy = 176.400π ≈ 554.177 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pembuktian formal kesetaraan; kesetaraan itu dipakai sebagai sifat.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan Bab 13 Subbab B. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (kesetaraan hasil pada dua sumbu). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (kesetaraan hasil pada dua sumbu).</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan salah satu pilihan salah karena bentuk integralnya berbeda.</p>

</details>

<details>
<summary><h3>C. Sumbu acuan pada tangki yang tertanam</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penentuan batas integral dan jarak angkat ketika tangki tertanam di bawah permukaan tanah tempat fluida dibuang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangani tangki yang tertanam di bawah permukaan tanah, lalu memilih sumbu yang paling sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Permukaan tanah sebagai acuan alami</li>
<li>Kedalaman sebagai peubah</li>
<li>Contoh tangki tertanam 2 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tangki yang tertanam memakai permukaan tanah sebagai acuan alami, sehingga jarak angkatnya adalah kedalaman. Pilihan itu menghindari jarak tetap yang harus ditambahkan kemudian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tangki tertanam sedalam d<sub>tanam</sub>: dengan y diukur ke atas dari dasar tangki setinggi H, bibir pembuangan di permukaan tanah berada di y = H + d<sub>tanam</sub>, sehingga D(y) = H + d<sub>tanam</sub> − y untuk y ∈ [0, h]. Prosedur: ukur jarak titik pembuangan dari dasar tangki lebih dahulu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: silinder r = 1 m, tinggi 4 m yang tertanam 2 m di bawah tanah memiliki permukaan tanah di y = 6 m, sehingga D(y) = 6 − y pada [0, 4] (jarak angkat 6 m di dasar dan 2 m di puncak tangki), memberi W = 9.800π[6y − y²/2]<sub>0</sub><sup>4</sup> = 156.800π ≈ 492.602 J. Latihan: tentukan D(y) dan W bila tangki tersebut tertanam 3 m. Kunci singkat: D(y) = 7 − y pada [0, 4]; W = 9.800π[7y − y²/2]<sub>0</sub><sup>4</sup> = 196.000π ≈ 615.752 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas tanah yang tidak rata; bentuk itu memerlukan acuan tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi penerapan acuan. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (sumbu acuan pada tangki yang tertanam). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (sumbu acuan pada tangki yang tertanam).</p>
<h4>Kesalahan umum</h4>
<p>Memakai dasar tangki sebagai acuan lalu menambahkan kedalaman secara terpisah, sehingga jaraknya terhitung dua kali.</p>

</details>

<details>
<summary><h3>D. Memeriksa jarak angkat pada beberapa titik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa validasi fungsi jarak angkat D(y) dengan mengevaluasinya pada dasar, tengah, dan permukaan fluida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa fungsi jarak angkat pada beberapa titik, lalu menangkap kekeliruan tanda lebih awal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan di dasar dan di permukaan</li>
<li>Jarak harus tidak negatif pada seluruh selang</li>
<li>Contoh jarak angkat 4 − y</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi jarak angkat dapat diperiksa pada dua titik, yaitu dasar dan permukaan tangki. Jarak yang negatif pada salah satu titik menandakan sumbu acuan yang tertukar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji titik D(y): nilai D(y) harus sama dengan jarak fisik sebenarnya di y = a (terbawah) dan y = b (teratas), serta wajib tak negatif di seluruh [a, b]. Prosedur: substitusi batas bawah dan batas atas ke rumus D(y) sebelum mulai mengintegralkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada tangki setinggi 4 m (penuh), rumus D(y) = 4 − y memberi D(0) = 4 m dan D(4) = 0 m, sehingga sah. Latihan: uji apakah D(y) = y − 1 valid untuk tangki penuh setinggi 4 m dengan y ∈ [0, 4]. Kunci singkat: tidak valid karena pada y = 0 memberi D(0) = −1 m (negatif, tidak fisis).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pemeriksaan melalui grafik; dua titik uji sudah cukup untuk menangkap kekeliruan tanda.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan B dan menjadi pemeriksaan cepat. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (memeriksa jarak angkat pada beberapa titik). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (memeriksa jarak angkat pada beberapa titik).</p>
<h4>Kesalahan umum</h4>
<p>Melewati pemeriksaan tanda, sehingga jarak negatif di sebagian selang tidak terdeteksi.</p>

</details>

<details>
<summary><h3>E. Kasus batas: sumbu acuan yang membuat integrannya rumit</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemilihan sumbu acuan yang paling menyederhanakan aljabar integran pada tangki kerucut dan setengah bola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali sumbu acuan yang membuat integrannya rumit, lalu memilih sumbu lain yang lebih sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Integran rumit akibat pilihan acuan</li>
<li>Pemilihan acuan yang meringkas bentuk</li>
<li>Contoh tangki dengan penampang berubah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pilihan sumbu acuan memengaruhi kerumitan integrannya, walaupun hasil akhirnya sama. Acuan yang membuat luas lapisan dan jarak angkat sederhana dipilih lebih dahulu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kaidah efisiensi sumbu: letakkan asal koordinat di puncak kerucut atau di pusat bola agar jari-jari irisan r(y) berbentuk sebanding y atau √(R² − y²) tanpa pergeseran kuadrat. Prosedur: bandingkan kerumitan A(y) dari dua calon titik asal, lalu pilih yang bebas suku konstanta geser.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada kerucut terbalik (r = 2 m, H = 4 m) dengan asal di puncak bawah, r(y) = y/2 dan A(y) = πy²/4, jauh lebih ringkas daripada asal di bibir atas yang memberi r(y) = (4 − y)/2. Latihan: pilih asal terbaik untuk tangki setengah bola berjari-jari R = 3 m yang dipompa ke bibir atas. Kunci singkat: asal di pusat lingkaran atas (bibir), karena r(y) = √(9 − y²) dan D(y) = y pada [0, 3].</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pemilihan acuan melalui perangkat lunak; pilihan tetap dibuat oleh perancang soal.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 14 dan menjadi jembatan ke Bab 15. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4 (kasus batas: sumbu acuan yang membuat). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5 (kasus batas: sumbu acuan yang membuat).</p>
<h4>Kesalahan umum</h4>
<p>Mempertahankan acuan yang membuat integrannya rumit hanya karena sudah terlanjur dipakai.</p>

</details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum Model, Satuan, dan Batas Integral</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengumpulkan kekeliruan yang paling sering muncul pada besaran kumulatif. Setiap kekeliruan dikaitkan dengan pemeriksaan yang dapat menangkapnya sebelum hasil dilaporkan.</p>

<details>
<summary><h3>A. Satuan yang tidak diselaraskan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kekeliruan pencampuran satuan (seperti g/cm dengan meter atau N/cm dengan meter) dalam satu integral.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendeteksi satuan yang tidak diselaraskan, lalu menyelaraskannya sebelum mengintegralkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Campuran meter dan sentimeter</li>
<li>Contoh kepadatan per sentimeter dengan panjang meter</li>
<li>Penyelarasan sebagai langkah pertama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Satuan yang tidak diselaraskan membuat hasil integral keliru sebesar faktor konversi. Penyelarasan harus dilakukan sebelum integran disusun, bukan setelah hasilnya diperoleh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Audit satuan pra-integrasi: konversi seluruh panjang ke satu satuan dasar (meter untuk kerja/hidrostatis SI, sentimeter atau meter untuk massa) sebelum menulis batas integral. Prosedur: tulis satuan di samping setiap konstanta dan batas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kepadatan 2 g/cm pada batang sepanjang 3 m wajib diubah menjadi batas [0, 300] cm agar M = ∫<sub>0</sub><sup>300</sup> 2 dx = 600 g (bukan 6 g). Latihan: selaraskan kepadatan 4 g/m pada batang 200 cm dan hitung massanya. Kunci singkat: 200 cm = 2 m, sehingga M = ∫<sub>0</sub><sup>2</sup> 4 dx = 8 g.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas satuan nonmetrik; penyelarasan mengikuti faktor baku.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 11 Subbab D dan menjadi kekeliruan pertama. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (satuan yang tidak diselaraskan). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5–§2.6 (satuan yang tidak diselaraskan).</p>
<h4>Kesalahan umum</h4>
<p>Mengintegralkan satuan yang berbeda, sehingga hasilnya meleset sebesar faktor konversi.</p>

</details>

<details>
<summary><h3>B. Memakai gaya pada satu titik untuk seluruh jarak</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kesalahan menganggap gaya yang berubah sebagai gaya tetap di titik ujung sehingga mengabaikan integrasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendeteksi pemakaian gaya pada satu titik, lalu menggantinya dengan integral gaya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gaya terbesar sebagai pengganti seluruh gaya</li>
<li>Akibat pada hasil kerja</li>
<li>Contoh gaya linear</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Memakai gaya pada satu titik untuk seluruh jarak mengabaikan perubahan gaya. Kesalahan itu membuat kerja terlalu besar atau terlalu kecil bergantung titik yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kontrol gaya berubah: W ≠ F<sub>maks</sub> · d kecuali F konstan; untuk gaya linear dari 0 ke F<sub>maks</sub>, W = ½ F<sub>maks</sub> d. Prosedur: periksa apakah F bergantung pada x; jika ya, wajib gunakan ∫ F(x) dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: gaya linear F(x) = 5x dari 0 N ke 20 N sepanjang [0, 4] m memberi W = ∫<sub>0</sub><sup>4</sup> 5x dx = 40 J, bukan 20 × 4 = 80 J. Latihan: hitung kerja gaya linear dari 0 N ke 30 N sepanjang 5 m. Kunci singkat: F(x) = 6x, W = ∫<sub>0</sub><sup>5</sup> 6x dx = 75 J (bukan 150 J).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas gaya yang berubah tidak linear; bentuk itu tetap memakai integral.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 2 Subbab B dan menjadi kekeliruan kedua. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (memakai gaya pada satu titik untuk). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5–§2.6 (memakai gaya pada satu titik untuk).</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan gaya terbesar dengan jarak, sehingga kerja yang dilaporkan dua kali nilai sebenarnya pada gaya linear.</p>

</details>

<details>
<summary><h3>C. Jarak angkat yang dipakai seragam</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kesalahan memakai jarak angkat seragam untuk seluruh fluida pada masalah memompa tangki.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendeteksi jarak angkat yang dipakai seragam, lalu menyusunnya sebagai fungsi ketinggian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jarak angkat bergantung ketinggian lapisan</li>
<li>Contoh tangki setinggi 4 m</li>
<li>Pemeriksaan pada dua lapisan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Memakai satu jarak angkat untuk semua lapisan mengabaikan posisi lapisan. Jarak angkat harus dinyatakan sebagai fungsi ketinggian, dan pemeriksaan pada dua lapisan menangkap kekeliruan itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kontrol jarak angkat: karena tiap lapisan berada pada kedalaman berbeda, D(y) harus berupa fungsi y (kecuali seluruh fluida sudah berada di satu titik) sehingga W = ∫ ρg A(y) D(y) dy. Prosedur: periksa apakah D(y) berubah dari dasar ke permukaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada tangki penuh setinggi 4 m (asal di dasar), lapisan di dasar diangkat D(0) = 4 m sedangkan di permukaan D(4) = 0 m; memakai D = 4 m seragam akan menggandakan hasil menjadi dua kali lipat. Latihan: tentukan jarak angkat lapisan di ketinggian y = 1 m untuk tangki setinggi 6 m. Kunci singkat: D(1) = 6 − 1 = 5 m.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas tangki yang dipompa melewati bibir atas; bentuk itu menambah jarak tetap.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 13 Subbab A dan menjadi kekeliruan ketiga. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (jarak angkat yang dipakai seragam). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5–§2.6 (jarak angkat yang dipakai seragam).</p>
<h4>Kesalahan umum</h4>
<p>Memakai jarak angkat lapisan bawah untuk seluruh lapisan, sehingga kerjanya terlalu besar.</p>

</details>

<details>
<summary><h3>D. Momen yang dihitung tanpa lengan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kesalahan menghitung momen pertama tanpa mengalikan elemen massa dengan lengan momennya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendeteksi momen yang dihitung tanpa lengan, lalu memperbaikinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Momen sebagai massa kali jarak</li>
<li>Akibat pada letak pusat massa</li>
<li>Contoh pelat dengan dua jalur</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Momen selalu memuat lengan, yaitu jarak ke sumbu acuan. Menghilangkan lengan membuat pusat massa tidak bergeser walaupun sebaran massanya berubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kontrol rumus momen: M<sub>y</sub> = ∫ x dm dan M<sub>x</sub> = ∫ y dm; menghilangkan faktor x atau y mengembalikan massa M alih-alih momen. Prosedur: pastikan satuan pembilang pusat massa adalah [massa × panjang] sebelum dibagi [massa].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pelat pada [0, 2] dengan tinggi 1 dan kepadatan ρ(x) = 1 + x bermassa M = ∫<sub>0</sub><sup>2</sup> (1 + x) dx = 4, bermomen M<sub>y</sub> = ∫<sub>0</sub><sup>2</sup> x(1 + x) dx = 2 + 8/3 = 14/3, sehingga x̄ = 7/6 &gt; 1 (bergeser ke sisi kanan yang lebih padat). Latihan: berapa nilai M<sub>y</sub> untuk pelat seragam simetris terhadap sumbu y pada [−2, 2]? Kunci singkat: M<sub>y</sub> = 0 karena x f(x) fungsi ganjil pada selang simetris.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas momen inersia; bentuk itu menjadi bahan buku lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 7 Subbab A dan menjadi kekeliruan keempat. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (momen yang dihitung tanpa lengan). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5–§2.6 (momen yang dihitung tanpa lengan).</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan massa sebagai momen, sehingga pusat massanya selalu berada di titik tengah.</p>

</details>

<details>
<summary><h3>E. Batas integral yang tidak mengikuti benda</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kesalahan memakai dimensi penuh wadah sebagai batas integral padahal benda atau fluida hanya mengisi sebagian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendeteksi batas integral yang tidak mengikuti benda, lalu menyesuaikannya dengan bentuk nyata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tinggi isi dan tinggi dinding</li>
<li>Kedalaman dan ketinggian</li>
<li>Contoh dinding terisi sebagian</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas integral harus mengikuti bagian benda yang benar-benar terlibat, misalnya tinggi isi pada dinding terisi sebagian. Memakai tinggi seluruh benda membuat hasilnya terlalu besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kontrol batas terisi: batas integral [a, b] harus mengikuti rentang fisik benda atau fluida yang benar-benar ada, bukan tinggi total dinding atau tangki. Prosedur: pisahkan parameter tinggi wadah H<sub>wadah</sub> dan tinggi isi h<sub>isi</sub> di awal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dinding 6 m × 5 m yang hanya terisi air 3 m menerima gaya F = 9.800 × 6 ∫<sub>0</sub><sup>3</sup> y dy = 58.800(4,5) = 264.600 N (bukan 735.000 N untuk dinding penuh). Latihan: hitung gaya pada dinding lebar 5 m dan tinggi 4 m yang hanya terisi air 1,5 m. Kunci singkat: F = 9.800 × 5 ∫<sub>0</sub><sup>1,5</sup> y dy = 49.000(1,125) = 55.125 N.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas benda yang terisi dua fluida; bentuk itu dijumlahkan dari dua bagian.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 12 Subbab E dan menjadi kekeliruan kelima. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (batas integral yang tidak mengikuti benda). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5–§2.6 (batas integral yang tidak mengikuti benda).</p>
<h4>Kesalahan umum</h4>
<p>Memakai tinggi benda sebagai batas integral walaupun hanya sebagian yang terlibat.</p>

</details>

<details>
<summary><h3>F. Rata-rata yang dibagi panjang yang salah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kekeliruan membagi integral dengan b atau dengan bilangan sembarang alih-alih panjang selang (b − a) saat menghitung nilai rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendeteksi pembagi yang salah pada nilai rata-rata, lalu memperbaikinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Panjang selang sebagai pembagi</li>
<li>Banyak titik sampel sebagai pembagi yang keliru</li>
<li>Contoh rata-rata y = x² pada [0, 3]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai rata-rata fungsi dibagi oleh panjang selangnya, bukan oleh banyak titik sampel. Pembagi yang salah membuat hasilnya tidak berdimensi sama dengan fungsinya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kontrol pembagi rata-rata: f<sub>rata</sub> = (1/(b − a)) ∫<sub>a</sub><sup>b</sup> f(x) dx; bila a ≠ 0, pembaginya b − a, bukan b. Prosedur: selalu hitung panjang selang L = b − a secara terpisah sebelum membagi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: rata-rata f(x) = x² pada [0, 3] adalah (1/(3 − 0)) ∫<sub>0</sub><sup>3</sup> x² dx = 9/3 = 3 (bukan 9 atau 1), sedangkan pada [1, 3] pembaginya 3 − 1 = 2 sehingga rata-ratanya (26/3)/2 = 13/3. Latihan: hitung rata-rata f(x) = x² pada [0, 6] dengan pembagi yang benar. Kunci singkat: (1/6) ∫<sub>0</sub><sup>6</sup> x² dx = 72/6 = 12.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas rata-rata berbobot; bentuk itu dibahas pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 8 Subbab B dan menjadi kekeliruan keenam. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (rata-rata yang dibagi panjang yang salah). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5–§2.6 (rata-rata yang dibagi panjang yang salah).</p>
<h4>Kesalahan umum</h4>
<p>Membagi integral dengan banyak titik sampel, sehingga hasilnya tidak berdimensi fungsi.</p>

</details>

<details>
<summary><h3>G. Kasus batas: dua kekeliruan yang saling menutupi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa jebakan kasus batas ketika dua kesalahan yang berlawanan arah kebetulan saling meniadakan sehingga angka akhir tampak benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali dua kekeliruan yang saling menutupi, lalu memeriksa setiap komponen secara terpisah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh gaya terlalu besar dengan jarak terlalu kecil</li>
<li>Pemeriksaan komponen satu per satu</li>
<li>Bahaya hasil yang tampak wajar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua kekeliruan dapat saling menutupi sehingga hasilnya tampak wajar. Pemeriksaan terpisah pada gaya, jarak, dan batas menemukan kekeliruan semacam itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Audit komponen tunggal: jangan hanya memeriksa angka akhir; verifikasi terpisah (1) integran, (2) batas [a, b], dan (3) faktor pengali/pembagi. Prosedur: uji tiap komponen pada nilai khusus sebelum menerima jawaban.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: menghitung kerja gaya linear dari 0 ke 20 N sepanjang 4 m dengan memakai gaya puncak 20 N (salah ×2) tetapi salah memakai jarak 2 m (salah ×½) menghasilkan 20 × 2 = 40 J yang kebetulan sama dengan nilai benar ∫<sub>0</sub><sup>4</sup> 5x dx = 40 J. Latihan: sebutkan tiga komponen yang wajib diaudit terpisah pada rumus kerja memompa. Kunci singkat: (1) luas penampang A(y), (2) jarak angkat D(y), dan (3) batas tinggi fluida [a, b] beserta ρg.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pemeriksaan otomatis; pola ini dirancang untuk perhitungan tangan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 15 dan menjadi jembatan ke Bab 16. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (kasus batas: dua kekeliruan yang saling). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5–§2.6 (kasus batas: dua kekeliruan yang saling).</p>
<h4>Kesalahan umum</h4>
<p>Menerima hasil karena angkanya tampak wajar, tanpa memeriksa komponennya satu per satu.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Peta Keputusan Pemilihan Model Integral</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun seluruh model besaran menjadi satu peta keputusan. Pertanyaan pertama bukan rumus mana yang dipakai, melainkan besaran apa yang diminta dan laju apa yang tersedia.</p>

<details>
<summary><h3>A. Dua pertanyaan pembuka</h3></summary>
<p><strong>Catatan:</strong> Memeriksa dua pertanyaan pembuka untuk mengklasifikasikan soal aplikasi menjadi model kerja, massa/pusat massa, gaya hidrostatis, atau nilai rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menetapkan dua pertanyaan pembuka pada soal besaran, lalu memakainya untuk memilih model.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Besaran apa yang diminta</li>
<li>Laju atau sebaran apa yang tersedia</li>
<li>Contoh kerja, massa, dan rata-rata</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan model dimulai dari besaran yang diminta dan laju atau sebaran yang tersedia. Kedua jawaban itu menentukan integrannya, dan rumus baru dipilih setelahnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dua pertanyaan pembuka: (1) Besaran apa yang diakumulasikan atau dirata-ratakan? (2) Unsur infinitesimal apa yang dianggap konstan pada satu potongan (gaya × jarak, kepadatan × ukuran, tekanan × luas, atau fungsi × lebar selang)? Prosedur: jawab kedua pertanyaan sebelum menulis lambang integral.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: gaya F(x) = 3x² N pada [0, 2] m menghasilkan kerja W = ∫<sub>0</sub><sup>2</sup> 3x² dx = 8 J, sedangkan fungsi f(x) = 3x² pada [0, 2] memiliki nilai rata-rata f<sub>rata</sub> = (1/2) ∫<sub>0</sub><sup>2</sup> 3x² dx = 4. Latihan: terapkan dua pertanyaan pembuka lalu hitung massa pelat berlebar w(x) = 2x pada [0, 3] m dengan kepadatan tetap σ = 5 kg/m². Kunci singkat: akumulasi massa dengan elemen luas 2x dx; M = ∫<sub>0</sub><sup>3</sup> 10x dx = 45 kg.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas soal yang menyediakan dua besaran sekaligus; bentuk itu dipecah menjadi dua bagian.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 1 Subbab A dan menjadi dasar bab ini. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (dua pertanyaan pembuka). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5–§2.6 (dua pertanyaan pembuka).</p>
<h4>Kesalahan umum</h4>
<p>Memilih rumus lebih dahulu, lalu mencocokkan soal dengan rumus itu, sehingga modelnya sering tidak sesuai.</p>

</details>

<details>
<summary><h3>B. Peta model kerja</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pohon keputusan untuk memilih model kerja yang tepat: gaya langsung, Hukum Hooke, atau pemompaan fluida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih bentuk integral kerja yang sesuai, lalu menuliskan unsur gaya dan jaraknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gaya berubah terhadap posisi</li>
<li>Gaya berat lapisan fluida</li>
<li>Contoh pegas dan tangki</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Model kerja memiliki dua bentuk utama: integral gaya terhadap perpindahan, dan integral berat lapisan terhadap jarak angkat. Pilihan bentuknya bergantung pada penyajian soalnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Peta model kerja: (a) gaya F(x) diketahui → W = ∫ F(x) dx; (b) pegas dengan k dan simpangan dari setimbang → W = ∫ kx dx; (c) memompa fluida berpotongan A(y) sejauh D(y) → W = ∫ ρg A(y) D(y) dy. Prosedur: cocokan mekanisme fisik soal dengan salah satu dari tiga cabang tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: menarik pegas k = 150 N/m sejauh 0,2 m memakai W = ∫<sub>0</sub><sup>0,2</sup> 150x dx = 3 J, sedangkan memompa tangki balok 2 × 2 × 3 m penuh air memakai W = 9.800(4) ∫<sub>0</sub><sup>3</sup> (3 − y) dy = 176.400 J. Latihan: hitung kerja mengangkat rantai menggantung bermassa λ = 2 kg/m sepanjang L = 5 m ke puncak. Kunci singkat: W = ∫<sub>0</sub><sup>5</sup> 2(9,8)y dy = [9,8y²]<sub>0</sub><sup>5</sup> = 245 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas kerja oleh gaya gesek; bentuk itu menjadi bahan pelajaran fisika.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan Bab 2 sampai Bab 4 serta Bab 13. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (peta model kerja). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5–§2.6 (peta model kerja).</p>
<h4>Kesalahan umum</h4>
<p>Memakai bentuk gaya terhadap perpindahan pada soal tangki, sehingga unsur lapisannya hilang.</p>

</details>

<details>
<summary><h3>C. Peta model massa dan pusat massa</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pohon keputusan untuk membedakan model kawat 1D, pelat 2D, dan penentuan titik pusat massanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih model massa dan pusat massa, lalu menuliskan unsur kepadatan serta lengannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kawat, pelat, dan media berlapis</li>
<li>Lengan momen untuk pusat massa</li>
<li>Contoh kawat dan pelat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Model massa bergantung pada bentuk bahannya: garis, bidang, atau lapisan. Pusat massa menambahkan lengan momen pada model massa yang sudah dipilih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Peta model massa & pusat massa: (a) benda 1D → M = ∫ ρ(x) dx, M<sub>0</sub> = ∫ x ρ(x) dx; (b) pelat 2D antara dua kurva → M = ∫ σ(x)[f(x) − g(x)] dx, M<sub>y</sub> = ∫ x dm, M<sub>x</sub> = ∫ y<sub>tengah</sub> dm. Prosedur: identifikasi dimensi benda dan apakah pusat massa ikut ditanyakan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: batang 1D ρ(x) = 4 + x kg/m pada [0, 2] m bermassa M = ∫<sub>0</sub><sup>2</sup> (4 + x) dx = 10 kg, sedangkan pelat 2D di antara y = x dan y = x² (σ = 1 g/cm²) bermassa M = ∫<sub>0</sub><sup>1</sup> (x − x²) dx = 1/6 g. Latihan: hitung massa kolom media berlapis A = 0,5 m² dengan ρ(y) = 10 + 2y kg/m³ pada y ∈ [0, 4] m. Kunci singkat: M = 0,5 ∫<sub>0</sub><sup>4</sup> (10 + 2y) dy = 0,5[10y + y²]<sub>0</sub><sup>4</sup> = 28 kg.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas bahan tiga dimensi; bentuk itu menjadi bahan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan Bab 5 sampai Bab 7 serta Bab 11. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (peta model massa dan pusat massa). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5–§2.6 (peta model massa dan pusat massa).</p>
<h4>Kesalahan umum</h4>
<p>Memakai unsur panjang pada pelat, sehingga massanya tidak memperhitungkan lebar jalurnya.</p>

</details>

<details>
<summary><h3>D. Peta model nilai rata-rata</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pohon keputusan dalam memilih panjang pembagi pada berbagai penerapan nilai rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih model nilai rata-rata, lalu memastikan pembaginya sesuai besaran yang diminta.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rata-rata fungsi pada selang</li>
<li>Rata-rata laju sebagai laju tetap setara</li>
<li>Contoh laju produksi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Model nilai rata-rata hanya memiliki satu bentuk integral, tetapi pembaginya bergantung pada besaran yang diminta. Rata-rata laju memakai panjang waktu, sedangkan rata-rata per satuan memakai jumlah satuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Peta pembagi rata-rata: f<sub>rata</sub> = (1/(b − a)) ∫<sub>a</sub><sup>b</sup> f(u) du; peubah u menentukan arti pembagi (b − a): waktu untuk laju produksi, jumlah unit untuk biaya marginal, jarak untuk kepadatan koridor. Prosedur: cocokkan satuan pembagi dengan satuan peubah integrasi du.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: rata-rata laju produksi P(t) = 50 + 6t unit/jam pada [0, 4] jam adalah P<sub>rata</sub> = (1/4) ∫<sub>0</sub><sup>4</sup> (50 + 6t) dt = 248/4 = 62 unit/jam, sedangkan rata-rata biaya marginal C′(x) = 12 + 2x pada [0, 5] unit adalah (1/5)(60 + 25) = 17 per unit. Latihan: hitung rata-rata kepadatan penduduk ρ(x) = 100 + 20x jiwa/km pada koridor [2, 7] km. Kunci singkat: pembagi 7 − 2 = 5 km; ρ<sub>rata</sub> = (1/5)[100x + 10x²]<sub>2</sub><sup>7</sup> = 950/5 = 190 jiwa/km.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas rata-rata berbobot; bentuk itu menjadi bahan cabang Statistika.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan Bab 8 sampai Bab 10. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (peta model nilai rata-rata). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5–§2.6 (peta model nilai rata-rata).</p>
<h4>Kesalahan umum</h4>
<p>Memakai panjang waktu sebagai pembagi rata-rata biaya per satuan, sehingga hasilnya tidak sesuai besaran.</p>

</details>

<details>
<summary><h3>E. Kasus batas: soal yang meminta dua besaran sekaligus</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penguraian soal gabungan yang menanyakan dua besaran berbeda (misalnya volume dan kerja, atau massa dan pusat massa) secara berurutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memecah soal yang meminta dua besaran, lalu menyusun dua model yang berbeda dari satu penyajian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu penyajian, dua besaran</li>
<li>Pemisahan pekerjaan menjadi dua bagian</li>
<li>Contoh tangki yang diminta volume dan kerja pompanya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Soal yang meminta dua besaran menuntut dua model, walaupun penyajiannya satu. Pekerjaan dipecah menjadi dua bagian, dan setiap bagian memakai alatnya sendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dekomposisi bertahap: pecah soal majemuk menjadi sub-masalah berurutan sesuai ketergantungan (volume/massa lebih dahulu, baru kerja/pusat massa). Prosedur: tandai besaran geometri murni ke Buku 13 jika diperlukan, dan besaran fisis ke Buku 14.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tangki balok 2 × 3 × 4 m penuh air memiliki volume V = ∫<sub>0</sub><sup>4</sup> 6 dy = 24 m³ (Buku 13) dan kerja pompa W = 9.800(6) ∫<sub>0</sub><sup>4</sup> (4 − y) dy = 470.400 J (Buku 14). Latihan: hitung massa M dan pusat massa (x̄, ȳ) pelat segitiga di antara y = 2x dan y = 0 pada [0, 3] m dengan σ = 1 kg/m². Kunci singkat: M = ∫<sub>0</sub><sup>3</sup> 2x dx = 9 kg; M<sub>y</sub> = ∫<sub>0</sub><sup>3</sup> 2x² dx = 18 → x̄ = 2 m; M<sub>x</sub> = ½ ∫<sub>0</sub><sup>3</sup> 4x² dx = 18 → ȳ = 2 m.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas penyajian gabungan dalam satu laporan; bentuk itu dibahas pada Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 16 dan menjadi jembatan ke Bab 17. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (kasus batas: soal yang meminta dua). Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.5–§2.6 (kasus batas: soal yang meminta dua).</p>
<h4>Kesalahan umum</h4>
<p>Memakai satu model untuk dua besaran, sehingga salah satu hasilnya tidak sesuai besaran yang diminta.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Verifikasi Hasil melalui Uji Skala dan Pendekatan Kasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memeriksa hasil besaran fisis tanpa menghitung ulang integralnya. Uji skala memeriksa perilaku hasil ketika ukuran diubah, dan pendekatan kasar memberi batas yang mudah dihitung.</p>

<details>
<summary><h3>A. Uji skala pada besaran fisis</h3></summary>
<p><strong>Catatan:</strong> Memeriksa verifikasi hasil integral melalui uji penskalaan dimensi ketika ukuran panjang sistem diperbesar dengan faktor skala k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan uji skala pada besaran fisis, lalu menyebutkan pangkat perubahan setiap besaran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbesaran ukuran dengan faktor k</li>
<li>Kerja, massa, dan rata-rata memiliki pangkat berbeda</li>
<li>Contoh tangki yang diperbesar dua kali</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap besaran fisis berubah dengan pangkat tertentu ketika ukuran benda diperbesar. Kerja dan massa berubah kubik, sedangkan nilai rata-rata tidak berubah karena pembilang dan pembaginya sama-sama berubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hukum penskalaan (faktor skala k): panjang ~ k, luas/massa pelat seragam ~ k², volume/massa fluida & gaya hidrostatis ~ k³, tekanan hidrostatis ~ k, dan kerja memompa tangki ~ k⁴ (karena volume ~ k³ dan jarak angkat ~ k). Prosedur: uji apakah rumus akhir Anda berubah sesuai pangkat dimensi yang benar saat semua ukuran dikalikan k.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bila jari-jari dan tinggi tangki silinder diperbesar k = 2 kali, tekanan rata-rata naik 2¹ = 2 kali, gaya dinding naik 2³ = 8 kali, dan kerja memompa naik 2⁴ = 16 kali. Latihan: tentukan faktor pengali massa pelat seragam bila panjang dan lebarnya diperbesar k = 3 kali. Kunci singkat: luas dan massa menjadi 3² = 9 kali lipat.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas perbesaran sebagian arah; bentuk itu mengubah pangkat perubahannya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 13 Subbab D dan menjadi alat pertama bab ini. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4–§6.5, §8.3 (uji skala pada besaran fisis). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–§8.5 (uji skala pada besaran fisis).</p>
<h4>Kesalahan umum</h4>
<p>Mengharapkan semua besaran berubah dengan pangkat yang sama, sehingga pemeriksaannya menjadi tidak peka.</p>

</details>

<details>
<summary><h3>B. Pendekatan kasar melalui besaran tetap</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penaksiran kasar hasil integral menggunakan nilai konstan rata-rata atau titik pusat massa sebelum dan sesudah integrasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun pendekatan kasar dengan menganggap besaran tetap, lalu membandingkannya dengan hasil integral.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gaya tetap sebagai pendekatan gaya berubah</li>
<li>Tekanan pada kedalaman rata-rata</li>
<li>Contoh kerja pompa</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pendekatan kasar dibuat dengan mengganti besaran yang berubah oleh nilai tetap, misalnya gaya rata-rata atau tekanan pada kedalaman rata-rata. Selisih yang wajar menandakan integralnya berjalan benar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Taksiran cepat: ganti fungsi berubah f(x) pada [a, b] dengan nilai tengah f((a+b)/2) atau nilai rata-rata, sehingga W ≈ F<sub>tengah</sub>(b − a) atau W<sub>pompa</sub> = Mg(H − ȳ). Prosedur: hitung taksiran mental dalam satu perkalian, lalu pastikan hasil integral berada di orde besar yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada tangki silinder r = 1 m, tinggi 4 m penuh air (M = 4.000π kg, ȳ = 2 m), mengangkat seluruh massa dari pusat massanya sejauh (4 − 2) = 2 m memberi W = 4.000π × 9,8 × 2 = 78.400π ≈ 246.301 J, tepat cocok dengan integralnya. Latihan: dekati kerja gaya linear F(x) = 4x pada [0, 6] m memakai gaya di titik tengah x = 3 m. Kunci singkat: F(3) = 12 N, sehingga taksiran 12 × 6 = 72 J (tepat sama dengan ∫<sub>0</sub><sup>6</sup> 4x dx = 72 J).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas besar selisih yang dianggap wajar; penilaiannya bergantung pada bentuk fungsinya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi pemeriksaan kasar. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4–§6.5, §8.3 (pendekatan kasar melalui besaran tetap). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–§8.5 (pendekatan kasar melalui besaran tetap).</p>
<h4>Kesalahan umum</h4>
<p>Menerima selisih yang sangat besar tanpa memeriksa ulang modelnya.</p>

</details>

<details>
<summary><h3>C. Pemeriksaan tanda dan arah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa validasi tanda (+ atau −) pada hasil kerja, momen, dan nilai rata-rata berdasarkan arah gaya atau posisi kurva.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa tanda dan arah hasil besaran, lalu menjelaskan makna tanda negatif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kerja bertanda menurut arah</li>
<li>Gaya yang menahan memberi kerja negatif</li>
<li>Contoh gaya pemulih pegas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tanda hasil besaran fisis memiliki makna arah. Kerja negatif berarti gaya menahan perpindahan, dan tanda itu harus ditafsirkan, bukan dibuang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan tanda fisis: (1) massa dan kerja memompa ke atas selalu &gt; 0; (2) kerja gaya yang berlawanan arah gerak bertanda &lt; 0; (3) tanda momen M<sub>y</sub> mengikuti posisi dominan massa terhadap sumbu y. Prosedur: cek apakah tanda hasil perhitungan sesuai dengan arah fisis yang diharapkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: saat pegas ditarik dari x = 0 ke x = d &gt; 0, gaya pemulih F<sub>pegas</sub>(x) = −kx berlawanan dengan perpindahan, sehingga kerja oleh gaya pegas adalah W<sub>pegas</sub> = ∫<sub>0</sub><sup>d</sup> (−kx) dx = −½ kd² &lt; 0 (sedangkan kerja gaya tarik luar +½ kd²). Latihan: tentukan tanda kerja oleh gaya gesek kinetis f<sub>k</sub> pada benda yang meluncur maju sejauh d. Kunci singkat: bertanda negatif (W = −f<sub>k</sub> d &lt; 0) karena gaya gesek berlawanan dengan arah perpindahan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas kerja oleh gaya yang arahnya berubah terus; bentuk itu dipecah pada titik balik.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan menjadi pemeriksaan tanda. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4–§6.5, §8.3 (pemeriksaan tanda dan arah). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–§8.5 (pemeriksaan tanda dan arah).</p>
<h4>Kesalahan umum</h4>
<p>Membuang tanda negatif, sehingga arah gayanya tidak lagi terbaca dari hasil.</p>

</details>

<details>
<summary><h3>D. Pemeriksaan melalui besaran pembanding</h3></summary>
<p><strong>Catatan:</strong> Memeriksa ketepatan hasil integral menggunakan batas bawah dan batas atas dari besaran pembanding yang lebih sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa hasil melalui besaran pembanding yang sudah diketahui, lalu menafsirkan selisihnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Berat total sebagai pembanding kerja minimum</li>
<li>Volume sebagai pembanding massa</li>
<li>Contoh tangki dan pelat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Besaran pembanding yang mudah dihitung memberi batas bagi hasil integral. Kerja memompa tidak mungkin lebih kecil daripada berat total dikali jarak terpendek, dan massa pelat tidak mungkin melebihi kepadatan terbesar dikali luasnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prinsip pengapitan: untuk fungsi positif dengan m ≤ f(x) ≤ M pada [a, b], wajib berlaku m(b − a) ≤ ∫<sub>a</sub><sup>b</sup> f(x) dx ≤ M(b − a); untuk kerja pompa tangki setinggi H penuh fluida bermassa M, berlaku 0 &lt; W<sub>pompa</sub> = Mg(H − ȳ) &lt; MgH. Prosedur: hitung batas bawah/atas sederhana lalu pastikan hasil integral berada di dalamnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: silinder penuh r = 2 m, tinggi 6 m memiliki berat air Mg = 235.200π N; batas atas mengangkat seluruh air sejauh 6 m adalah MgH = 1.411.200π J, dan kerja pompa sebenarnya 705.600π J = Mg(6 − 3) memang berada di bawah batas atas tersebut. Latihan: tentukan batas atas dan batas bawah massa pelat 2 m × 5 m dengan kepadatan σ(x) ∈ [3, 7] kg/m². Kunci singkat: 30 kg ≤ M ≤ 70 kg (luas 10 m²).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas batas yang lebih tajam; batas kasar sudah cukup untuk menangkap kekeliruan besar.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan menjadi pemeriksaan batas. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4–§6.5, §8.3 (pemeriksaan melalui besaran pembanding). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–§8.5 (pemeriksaan melalui besaran pembanding).</p>
<h4>Kesalahan umum</h4>
<p>Menerima hasil di luar batas pembandingnya tanpa memeriksa modelnya kembali.</p>

</details>

<details>
<summary><h3>E. Kasus batas: uji skala yang tidak berlaku</h3></summary>
<p><strong>Catatan:</strong> Memeriksa batas keberlakuan uji penskalaan sederhana ketika hanya satu dimensi diperbesar atau kepadatan bergantung pada bahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali keadaan ketika uji skala tidak berlaku, lalu memilih pemeriksaan lain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Benda yang tidak sebangun</li>
<li>Besaran yang bergantung pada bahan</li>
<li>Pilihan: pemeriksaan melalui pendekatan kasar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji skala menuntut benda yang diperbesar secara seragam. Bila bentuknya berubah atau bahannya berbeda, uji skala tidak berlaku dan pendekatan kasar menjadi pilihan yang lebih sesuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batas uji skala: uji skala seragam pangkat kⁿ hanya berlaku bila seluruh panjang geometri diskalakan dengan faktor k yang sama dan konstanta fisis (ρ, g) tetap. Prosedur: periksa apakah penskalaan bersifat isotropik (semua arah sama) dan apakah material tetap sama sebelum menerapkan pangkat skala.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pelat persegi panjang yang hanya panjangnya diperbesar 2 kali (lebar tetap) mengalami kenaikan luas dan massa sebesar 2¹ = 2 kali, bukan 2² = 4 kali. Latihan: pemeriksaan apa yang harus dilakukan bila sebuah tangki dibuat ulang dengan ukuran sama tetapi diisi minyak bermassa jenis 800 kg/m³ (bukan air 1.000 kg/m³)? Kunci singkat: pakai rasio massa jenis (0,8 × kerja air) karena ρ ikut berubah secara linear.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas perbesaran sebagian arah secara rinci; bentuk itu menjadi kasus tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 17 dan menjadi jembatan ke Bab 18. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4–§6.5, §8.3 (kasus batas: uji skala yang tidak berlaku). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–§8.5 (kasus batas: uji skala yang tidak berlaku).</p>
<h4>Kesalahan umum</h4>
<p>Memakai uji skala pada benda yang tidak sebangun, sehingga kesimpulannya tidak sah.</p>

</details>

</details>

<details>
<summary><h2>Bab 18: Aplikasi Terpadu Kerja, Massa, dan Rata-Rata dalam Satu Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan tiga besaran pada satu sistem. Satu benda sering menuntut lebih dari satu besaran, dan setiap besaran dihitung dengan modelnya sendiri dari penyajian yang sama.</p>

<details>
<summary><h3>A. Membaca satu sistem menjadi tiga besaran</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pembacaan satu sistem fisis tunggal ke dalam tiga pertanyaan besaran kumulatif: kerja, massa, dan nilai rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membaca satu sistem menjadi tiga besaran, lalu menetapkan model untuk masing-masing.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sistem tangki sebagai contoh</li>
<li>Kerja, massa, dan rata-rata pada satu benda</li>
<li>Urutan pengerjaan yang hemat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Satu sistem dapat menuntut kerja, massa, dan nilai rata-rata sekaligus. Ketiganya dihitung dari penyajian yang sama, tetapi dengan model dan batas yang berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ekstraksi tiga besaran: dari satu sistem fisis, petakan (1) W = ∫ F ds atau ∫ ρg A D dy, (2) M = ∫ ρ dV atau ∫ ρ dx, dan (3) f<sub>rata</sub> = (1/(b − a)) ∫<sub>a</sub><sup>b</sup> f(u) du. Prosedur: pisahkan peubah integrasi dan satuan masing-masing besaran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dari satu tangki air berdimensi r = 1 m, tinggi 4 m dapat dihitung massa air M = 4.000π kg, kerja memompa W = 78.400π J, dan tekanan hidrostatis rata-rata terhadap kedalaman P<sub>rata</sub> = (1/4) ∫<sub>0</sub><sup>4</sup> 9.800y dy = 19.600 Pa. Latihan: daftarkan tiga besaran serupa untuk sistem pegas ber konstanta k yang ditarik oleh beban m. Kunci singkat: (1) kerja tarik pegas W = ½ kd², (2) massa beban m (atau massa tali/batang penarik), (3) gaya pegas rata-rata F<sub>rata</sub> = ½ kd.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas kopel antar besaran; bentuk itu menjadi bahan buku lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 16 Subbab E dan menjadi langkah pertama. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4–§6.5, §8.3 (membaca satu sistem menjadi tiga besaran). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–§8.5 (membaca satu sistem menjadi tiga besaran).</p>
<h4>Kesalahan umum</h4>
<p>Menghitung satu besaran lalu memakainya untuk besaran lain yang sebenarnya menuntut model berbeda.</p>

</details>

<details>
<summary><h3>B. Kerja dan massa pada sistem yang sama</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perhitungan gabungan massa dan kerja pada sistem tangki yang sama secara konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kerja dan massa pada sistem yang sama, lalu memeriksa keduanya dengan besaran pembanding.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Massa sebagai dasar berat</li>
<li>Kerja sebagai berat lapisan dikali jarak angkat</li>
<li>Contoh tangki silinder</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Massa dan kerja pada sistem yang sama saling terkait karena berat adalah massa dikali percepatan gravitasi. Pemeriksaan massa membantu memeriksa kerja yang dihitung darinya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kaitan massa–kerja tangki: M = ρ ∫<sub>a</sub><sup>b</sup> A(y) dy dan W = ρg ∫<sub>a</sub><sup>b</sup> A(y) D(y) dy. Prosedur: gunakan fungsi luas penampang A(y) dan massa jenis ρ yang sama persis untuk menghitung M lebih dahulu, lalu susun W dengan menyertakan g dan jarak angkat D(y).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: silinder r = 1,5 m dan tinggi 4 m berisi minyak (ρ = 800 kg/m³) memiliki M = 800π(2,25)(4) = 7.200π ≈ 22.619 kg dan W = 800(9,8)π(2,25) ∫<sub>0</sub><sup>4</sup> (4 − y) dy = 141.120π ≈ 443.342 J. Latihan: hitung massa dan kerja pompa untuk silinder r = 2 m dan tinggi 5 m penuh air (ρ = 1.000 kg/m³). Kunci singkat: M = 20.000π ≈ 62.832 kg; W = 9.800(4π)(12,5) = 490.000π ≈ 1.539.380 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas kerja oleh pompa berdaya tetap; bentuk itu menjadi bahan pelajaran fisika.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan Bab 13 Subbab B. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4–§6.5, §8.3 (kerja dan massa pada sistem yang sama). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–§8.5 (kerja dan massa pada sistem yang sama).</p>
<h4>Kesalahan umum</h4>
<p>Menghitung kerja tanpa massa, sehingga berat lapisan fluida tidak pernah ditentukan.</p>

</details>

<details>
<summary><h3>C. Kerja dan nilai rata-rata pada sistem yang sama</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemisahan batas integrasi ketika satu sistem memakai peubah ruang untuk kerja dan peubah waktu untuk laju rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kerja dan nilai rata-rata pada sistem yang sama, lalu menjelaskan perbedaan batasnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas kerja mengikuti jarak angkat</li>
<li>Batas rata-rata mengikuti selang fungsi</li>
<li>Contoh laju aliran dan kerja pompa</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kerja dan nilai rata-rata memakai batas yang berbeda walaupun penyajiannya sama. Kerja mengikuti jarak atau waktu pengangkatan, sedangkan rata-rata mengikuti selang fungsi yang dirata-ratakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemisahan domain: W = ∫<sub>y<sub>1</sub></sub><sup>y<sub>2</sub></sup> ... dy (domain ruang), sedangkan Q<sub>rata</sub> = (1/(t<sub>2</sub> − t<sub>1</sub>)) ∫<sub>t<sub>1</sub></sub><sup>t<sub>2</sub></sup> Q(t) dt (domain waktu). Prosedur: beri nama peubah yang berbeda (y vs t) agar batas ruang dan batas waktu tidak tertukar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: mengosongkan tangki setinggi 4 m memakai batas ruang y ∈ [0, 4] m untuk W = 78.400π J, sedangkan menghitung laju pengisian rata-rata selama 10 menit memakai batas waktu t ∈ [0, 10] menit. Latihan: tentukan batas dan peubah untuk sistem pengisian tangki setinggi 5 m oleh pompa berdebit r(t) selama 8 menit. Kunci singkat: kerja/energi memakai ruang y ∈ [0, 5] m; rata-rata debit memakai waktu t ∈ [0, 8] menit.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas sistem yang batasnya saling bergantung; bentuk itu dipecah lebih dahulu.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan Bab 8 Subbab D. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4–§6.5, §8.3 (kerja dan nilai rata-rata pada sistem). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–§8.5 (kerja dan nilai rata-rata pada sistem).</p>
<h4>Kesalahan umum</h4>
<p>Memakai batas kerja untuk nilai rata-rata, sehingga rata-ratanya tidak sesuai fungsi yang dirata-ratakan.</p>

</details>

<details>
<summary><h3>D. Menyusun laporan tiga besaran</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penyusunan laporan ringkas tiga besaran beserta satuan, asumsi acuan, dan hasil pemeriksaannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun laporan tiga besaran, lalu menyatakan asumsi dan satuan setiap hasil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satuan setiap besaran</li>
<li>Asumsi model yang dipakai</li>
<li>Contoh laporan sistem tangki</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laporan tiga besaran mencantumkan satuan, asumsi, dan hasil pemeriksaan setiap besaran. Kelengkapan itu membuat laporan dapat diperiksa ulang tanpa menebak model yang dipakai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Format laporan tiga besaran: sajikan tabel/butir berpasangan berisi (1) nama besaran & rumus, (2) batas & asumsi (ρ, g, asal sumbu), dan (3) nilai numerik + satuan SI baku. Prosedur: verifikasi bahwa tiap nilai memiliki satuan dan pembulatan yang konsisten.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: laporan tangki silinder r = 1 m, H = 4 m (air ρ = 1.000 kg/m³, g = 9,8 m/s²): M ≈ 12.566 kg, W<sub>pompa</sub> ≈ 246.301 J, P<sub>rata</sub> = 19.600 Pa. Latihan: susun butir laporan untuk pegas k = 200 N/m yang ditarik sejauh d = 0,2 m. Kunci singkat: gaya maksimum F(0,2) = 40 N, gaya rata-rata F<sub>rata</sub> = 20 N, kerja tarik W = ½(200)(0,2)² = 4 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas format laporan teknik; yang dilatih adalah kelengkapan isinya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A sampai C dan menjadi langkah penutup. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4–§6.5, §8.3 (menyusun laporan tiga besaran). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–§8.5 (menyusun laporan tiga besaran).</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan angka tanpa satuan dan asumsi, sehingga hasilnya tidak dapat diperiksa.</p>

</details>

<details>
<summary><h3>E. Kasus batas: besaran yang saling bergantung</h3></summary>
<p><strong>Catatan:</strong> Memeriksa urutan penyelesaian besaran yang saling bergantung ketika hasil besaran pertama menjadi masukan besaran kedua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali besaran yang saling bergantung pada satu sistem, lalu menyusun urutan pengerjaan yang benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hasil satu besaran menjadi masukan besaran lain</li>
<li>Urutan pengerjaan yang benar</li>
<li>Contoh massa air yang menentukan kerja pompa</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebagian besaran menjadi masukan bagi besaran lain, misalnya massa air yang menentukan berat lapisan pada kerja pompa. Urutan pengerjaannya harus mengikuti ketergantungan itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rantai ketergantungan: tentukan graf ketergantungan rumus (misalnya M → M<sub>y</sub>, M<sub>x</sub> → (x̄, ȳ), atau r(y) → A(y) → M dan W). Prosedur: selesaikan besaran prasyarat lebih dahulu dan simpan bentuk eksaknya sebelum dimasukkan ke langkah berikutnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada tangki, massa air M = 4.000π kg dan pusat massa ȳ = 2 m dihitung lebih dahulu untuk memeriksa kerja pompa W = Mg(4 − 2) = 78.400π J. Latihan: susun urutan ketergantungan untuk pelat kurva yang ditanyakan massa dan koordinat pusat massanya. Kunci singkat: (1) luas & massa M = ∫ σ[f − g] dx, (2) momen M<sub>y</sub> dan M<sub>x</sub>, (3) koordinat x̄ = M<sub>y</sub>/M dan ȳ = M<sub>x</sub>/M.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas sistem dengan ketergantungan melingkar; bentuk itu di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 18 dan menjadi jembatan ke Bab 19. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4–§6.5, §8.3 (kasus batas: besaran yang saling). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–§8.5 (kasus batas: besaran yang saling).</p>
<h4>Kesalahan umum</h4>
<p>Menghitung besaran turunan lebih dahulu, sehingga masukan yang benar belum tersedia.</p>

</details>

</details>

<details>
<summary><h2>Bab 19: Tinjauan Terpadu Besaran Kumulatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh alat buku menjadi satu pandangan. Yang dilatih adalah membaca besaran, memilih model, dan memeriksa hasil dalam satu alur yang utuh.</p>

<details>
<summary><h3>A. Pola umum besaran kumulatif</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penyatuan seluruh aplikasi buku ini ke dalam satu pola induk: penjumlahan potongan besaran intensif kali elemen ukuran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan pola umum besaran kumulatif, lalu menerapkannya pada tiga besaran berbeda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Laju atau sebaran sebagai integran</li>
<li>Panjang atau luas sebagai pengali</li>
<li>Contoh kerja, massa, dan rata-rata</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Semua besaran dalam buku ini mengikuti satu pola: sebaran atau laju dijumlahkan pada selangnya, dengan panjang atau luas sebagai pengali. Pola itu memudahkan perpindahan antar besaran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pola induk besaran kumulatif: Total = ∫<sub>a</sub><sup>b</sup> [Intensitas(u)] × [Elemen ukuran(u) du], dan Nilai rata-rata = Total / (b − a). Prosedur: petakan setiap aplikasi baru ke pasangan (intensitas, elemen ukuran) untuk langsung menulis integralnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada selang [0, 2], intensitas f(x) = 6x menghasilkan kerja ∫<sub>0</sub><sup>2</sup> 6x dx = 12 J (gaya), massa ∫<sub>0</sub><sup>2</sup> 6x dx = 12 kg (kepadatan), dan rata-rata 12/2 = 6. Latihan: hitung akumulasi total dan nilai rata-rata untuk intensitas f(x) = 2x pada [1, 4]. Kunci singkat: total = ∫<sub>1</sub><sup>4</sup> 2x dx = 16 − 1 = 15; nilai rata-rata = 15/(4 − 1) = 5.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas besaran yang tidak berbentuk kumulatif; bentuk itu di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum Bab 1 sampai Bab 14. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4–§6.5, §8.3 (pola umum besaran kumulatif). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–§8.5 (pola umum besaran kumulatif).</p>
<h4>Kesalahan umum</h4>
<p>Memandang setiap besaran sebagai rumus terpisah, sehingga polanya tidak terlihat dan mudah tertukar.</p>

</details>

<details>
<summary><h3>B. Pemeriksaan tiga tingkat</h3></summary>
<p><strong>Catatan:</strong> Memeriksa protokol audit tiga tingkat (satuan, tanda/batas, dan taksiran kasar) sebelum mengesahkan jawaban integral.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa hasil besaran pada tiga tingkat, lalu menyusun urutan pemeriksaannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satuan, skala, dan kewajaran angka</li>
<li>Urutan dari cepat ke lambat</li>
<li>Contoh pemeriksaan kerja pompa</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan besaran dilakukan bertingkat: satuan paling cepat, lalu skala, lalu kewajaran angka. Urutan itu menangkap sebagian besar kekeliruan dengan biaya kecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemeriksaan tiga tingkat: (1) Tingkat 1 — dimensi & satuan hasil; (2) Tingkat 2 — tanda fisis dan batas selang [a, b]; (3) Tingkat 3 — taksiran rata-rata atau pengapitan [m(b − a), M(b − a)]. Prosedur: jalankan ketiga tingkat secara berurutan pada setiap jawaban akhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jawaban kerja pompa bertanda satuan N (bukan J) langsung gagal di Tingkat 1; hasil W = 246.301 J pada silinder r = 1 m, H = 4 m lolos Tingkat 1 (Joule), Tingkat 2 (&gt; 0, batas [0, 4]), dan Tingkat 3 (cocok dengan Mg(H − ȳ)). Latihan: periksa hasil massa pelat 2 m × 3 m dengan σ ∈ [1, 4] kg/m² yang bernilai 15 kg memakai tiga tingkat. Kunci singkat: T1 satuan kg benar; T2 positif benar; T3 berada di dalam [6, 24] kg (lolos).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 17 Subbab A sampai C dan menjadi patokan pemeriksaan. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4–§6.5, §8.3 (pemeriksaan tiga tingkat). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–§8.5 (pemeriksaan tiga tingkat).</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa kewajaran angka lebih dahulu, sehingga kekeliruan satuan yang mudah terlewat.</p>

</details>

<details>
<summary><h3>C. Kesalahan yang paling mahal dan penangkalnya</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemetaan kesalahan yang paling sering berakibat fatal beserta mekanisme pencegahannya sejak tahap pemodelan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali kekeliruan yang paling mahal, lalu menyebutkan penangkal masing-masing.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satuan tidak selaras, jarak angkat seragam, dan momen tanpa lengan</li>
<li>Penangkal: penyelarasan, uji dua titik, dan pemeriksaan lengan</li>
<li>Contoh pekerjaan yang berputar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kekeliruan pada satuan, jarak angkat, dan lengan momen paling mahal karena mengubah hasil secara menyeluruh. Penangkalnya sederhana dan dapat dijalankan sebelum perhitungan panjang dimulai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Matriks penangkal kesalahan mahal: (1) jarak angkat seragam → wajib uji D(a) dan D(b); (2) momen tanpa lengan → wajib cek satuan [massa·panjang]; (3) satuan campur → wajib konversi sebelum batas ditulis. Prosedur: pasang satu cek singkat sebelum tombol hitung ditekan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: memakai jarak angkat seragam D = 4 m pada tangki penuh tinggi 4 m menggandakan kerja menjadi 156.800π J (galat 100%); penangkalnya adalah uji titik D(0) = 4 m dan D(4) = 0 m. Latihan: tentukan penangkal paling cepat untuk kesalahan momen tanpa lengan. Kunci singkat: cek dimensi pembilang harus [massa × panjang], bukan [massa], sebelum membagi dengan M.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas daftar lengkap kekeliruan; daftar itu sudah ada pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 15 Subbab A sampai G dan menjadi ringkasan. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4–§6.5, §8.3 (kesalahan yang paling mahal dan). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–§8.5 (kesalahan yang paling mahal dan).</p>
<h4>Kesalahan umum</h4>
<p>Mengulang perhitungan tanpa memperbaiki sumber kekeliruannya, sehingga hasilnya tetap salah.</p>

</details>

<details>
<summary><h3>D. Meninjau kembali soal yang tampak sederhana</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pembacaan ulang soal pendek yang tampak sederhana tetapi menyembunyikan asumsi acuan yang harus dinyatakan eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu meninjau kembali soal sederhana, lalu menemukan hal yang terlewat pada pandangan pertama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh gaya tetap dan pegas</li>
<li>Peran titik acuan yang tidak disebut</li>
<li>Pemeriksaan ulang yang menghasilkan koreksi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Soal yang tampak sederhana sering menyembunyikan asumsi titik acuan atau satuan yang tidak disebut. Peninjauan ulang dengan pertanyaan yang tepat menemukan asumsi itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Daftar periksa asumsi tersembunyi: periksa (1) titik nol/setimbang pegas, (2) arah gaya terhadap gerak, (3) letak bibir pembuangan tangki, dan (4) apakah kepadatan konstan atau berubah. Prosedur: tuliskan asumsi yang dipakai secara eksplisit bila soal tidak menyebutkannya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: soal 'hitung kerja menarik pegas 0,2 m dengan k = 100 N/m' mengasumsikan pegas mulai dari posisi setimbang (x = 0) sehingga W = ½(100)(0,2)² = 2 J. Latihan: asumsi apa yang harus dinyatakan untuk soal 'hitung kerja gaya 10 N sepanjang 5 m' yang tidak menyebut arah gaya? Kunci singkat: asumsi bahwa gaya searah dengan perpindahan (cos θ = 1), sehingga W = 50 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas soal yang datanya memang tidak lengkap; bentuk itu memerlukan asumsi tertulis.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A sampai C dan menjadi latihan peninjauan. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4–§6.5, §8.3 (meninjau kembali soal yang tampak). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–§8.5 (meninjau kembali soal yang tampak).</p>
<h4>Kesalahan umum</h4>
<p>Menerima jawaban pandangan pertama tanpa meninjau asumsi yang tidak disebut pada soal.</p>

</details>

<details>
<summary><h3>E. Kasus batas: besaran yang hasilnya nol</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kasus batas ketika hasil integral besaran kumulatif bernilai tepat nol dan cara membedakan nol yang sah dari kesalahan batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan bagaimana besaran dapat bernilai nol, lalu membedakan nol yang sah dari nol yang keliru.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kerja nol pada perpindahan tegak lurus gaya</li>
<li>Massa nol pada batas yang berimpit</li>
<li>Pemeriksaan melalui model dan batas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hasil nol dapat sah, misalnya kerja oleh gaya yang tegak lurus perpindahan, atau keliru, misalnya batas integral yang berimpit. Pembedaan keduanya menuntut pemeriksaan model dan batasnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Klasifikasi hasil nol: hasil W = 0 atau M<sub>y</sub> = 0 sah bila (1) gaya tegak lurus gerak, (2) kerja positif dan negatif saling meniadakan pada [a, b], atau (3) simetri momen terhadap sumbu acuan; hasil nol pada massa M = 0 hanya terjadi jika selang degenerasi a = b. Prosedur: periksa integran dan batasnya untuk membedakan kesetimbangan dari kesalahan input.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: gaya F(x) = x − 2 pada [0, 4] menghasilkan kerja total W = ∫<sub>0</sub><sup>4</sup> (x − 2) dx = 0 J yang sah karena bagian negatif [0, 2] meniadakan bagian positif [2, 4]. Latihan: tafsirkan hasil massa pelat M = ∫<sub>1</sub><sup>1</sup> σ(x) w(x) dx = 0. Kunci singkat: sah secara matematis karena lebar selang b − a = 0 (tidak ada pelat), tetapi dalam soal fisik menandakan batas integral keliru.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas besaran yang memang dapat nol pada seluruh sistem; bentuk itu jarang dan harus diperiksa tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 19 dan menjadi jembatan ke Bab 20. Sumber: Stewart dkk., <em>Calculus</em> 9e (2021), §6.4–§6.5, §8.3 (kasus batas: besaran yang hasilnya nol). Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–§8.5 (kasus batas: besaran yang hasilnya nol).</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan hasil nol sebagai jawaban sah tanpa memeriksa batas dan modelnya.</p>

</details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Menghitung Kerja, Massa, dan Rata-Rata dari Pengukuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup buku dengan kasus yang dimulai dari data pengukuran, bukan dari rumus. Setiap kasus menuntut pemilihan model, penaksiran numerik, dan pernyataan ketelitian.</p>

<details>
<summary><h3>A. Kasus 1: kerja dari tabel gaya</h3></summary>
<p><strong>Catatan:</strong> Memeriksa studi kasus penaksiran kerja mekanis dari tabel data gaya hasil pengukuran diskret menggunakan aturan trapesium.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menaksir kerja dari tabel gaya, lalu menyatakan ketelitian taksirannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gaya terukur pada beberapa jarak</li>
<li>Aturan trapesium sebagai alat</li>
<li>Contoh lima titik pengukuran</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gaya yang hanya tersedia sebagai tabel tidak dapat diintegralkan secara eksak. Kerjanya ditaksir dengan aturan trapesium, dan ketelitiannya dinyatakan melalui perbandingan dua kerapatan titik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan trapesium jarak seragam: W ≈ (Δx/2)[F<sub>0</sub> + 2F<sub>1</sub> + ... + 2F<sub>n−1</sub> + F<sub>n</sub>]. Prosedur: verifikasi jarak antar-titik Δx seragam, kalikan titik tengah dengan 2, jumlahkan dengan ujung, lalu kalikan Δx/2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk gaya non-linear F(x) = 2x² N pada [0, 4] m (nilai eksak ∫<sub>0</sub><sup>4</sup> 2x² dx = 128/3 ≈ 42,67 J), trapesium 3 titik (Δx = 2 m: F = [0, 8, 32]) memberi 48 J, sedangkan 5 titik (Δx = 1 m: F = [0, 2, 8, 18, 32]) memperhalus taksiran menjadi 44 J. Latihan: taksir kerja untuk F = [0, 4, 8, 12] N pada x = [0, 2, 4, 6] m. Kunci singkat: W ≈ (2/2)[0 + 2(4) + 2(8) + 12] = 36 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pencocokan kurva melalui regresi; bentuk itu menjadi bahan cabang Statistika.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 2 Subbab F dan Bab 17 Subbab B. Sumber: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §5.3, §8.4–§8.5 (kasus 1: kerja dari tabel gaya). Pembanding: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (kasus 1: kerja dari tabel gaya).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap gaya tetap di antara dua titik, sehingga taksirannya menyimpang pada data yang melengkung.</p>

</details>

<details>
<summary><h3>B. Kasus 2: massa kawat dari pengukuran kepadatan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa studi kasus penaksiran massa kawat dari data pengukuran kepadatan linear pada beberapa titik sampel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menaksir massa kawat dari pengukuran kepadatan, lalu memeriksa hasilnya dengan massa jenis bahan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kepadatan terukur pada beberapa titik</li>
<li>Penaksiran integral kepadatan</li>
<li>Pemeriksaan melalui massa jenis</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kepadatan yang terukur pada beberapa titik ditaksir integralnya untuk memperoleh massa. Pemeriksaan melalui massa jenis bahan menangkap kekeliruan satuan lebih awal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hampiran trapesium massa: M ≈ (Δx/2)[ρ<sub>0</sub> + 2ρ<sub>1</sub> + ... + 2ρ<sub>n−1</sub> + ρ<sub>n</sub>]. Prosedur: pastikan satuan x sesuai dengan penyebut ρ (misalnya keduanya cm), lalu terapkan aturan trapesium.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kepadatan ρ = [2, 3, 4, 5] g/cm pada x = [0, 10, 20, 30] cm (Δx = 10 cm) memberi M ≈ (10/2)[2 + 2(3) + 2(4) + 5] = 5 × 21 = 105 g. Latihan: taksir massa untuk ρ = [1, 2, 3] g/cm pada x = [0, 10, 20] cm. Kunci singkat: M ≈ (10/2)[1 + 2(2) + 3] = 5 × 8 = 40 g.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas ketidakpastian pengukuran secara formal; bentuk itu menjadi bahan cabang Statistika.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 5 Subbab B dan Bab 17 Subbab B. Sumber: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §5.3, §8.4–§8.5 (kasus 2: massa kawat dari pengukuran). Pembanding: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (kasus 2: massa kawat dari pengukuran).</p>
<h4>Kesalahan umum</h4>
<p>Memakai satu pengukuran kepadatan untuk seluruh kawat, sehingga massanya menyimpang jauh.</p>

</details>

<details>
<summary><h3>C. Kasus 3: kerja memompa dengan tangki yang diukur</h3></summary>
<p><strong>Catatan:</strong> Memeriksa studi kasus kerja memompa air dari tangki kerucut terpancung yang jari-jarinya diperoleh dari pengukuran dasar dan puncak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kerja memompa dari ukuran tangki yang diukur, lalu memeriksa hasilnya melalui energi potensial.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ukuran tangki dari pengukuran</li>
<li>Jari-jari sebagai fungsi ketinggian</li>
<li>Pemeriksaan melalui energi potensial</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tangki yang diukur pada beberapa ketinggian memberi jari-jari sebagai fungsi ketinggian. Kerja pompanya dihitung dari fungsi itu dan diperiksa melalui energi potensial seluruh isi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Model jari-jari linear: r(y) = r<sub>0</sub> + ((r<sub>H</sub> − r<sub>0</sub>)/H) y, lalu W = 9.800π ∫<sub>0</sub><sup>H</sup> [r(y)]² (H − y) dy. Prosedur: susun persamaan garis r(y) dari dua titik ukur (0, r<sub>0</sub>) dan (H, r<sub>H</sub>), lalu integralkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tangki dengan r(0) = 1 m dan r(3) = 1,5 m (H = 3 m) memiliki r(y) = 1 + y/6, sehingga W = 9.800π ∫<sub>0</sub><sup>3</sup> (1 + y/6)² (3 − y) dy = 9.800π[3y − y³/12 − y⁴/144]<sub>0</sub><sup>3</sup> = 9.800π(6,1875) = 60.637,5π ≈ 190.498 J. Latihan: susun r(y) dan hitung W untuk tangki penuh air dengan r(0) = 1 m dan r(4) = 2 m (H = 4 m). Kunci singkat: r(y) = 1 + y/4; W = 9.800π ∫<sub>0</sub><sup>4</sup> (1 + y/4)² (4 − y) dy = 9.800π(44/3) ≈ 451.552 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas ketebalan dinding tangki; bentuk itu diabaikan pada model sederhana.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 13 Subbab C dan Bab 17 Subbab D. Sumber: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §5.3, §8.4–§8.5 (kasus 3: kerja memompa dengan tangki yang). Pembanding: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (kasus 3: kerja memompa dengan tangki yang).</p>
<h4>Kesalahan umum</h4>
<p>Memakai jari-jari dasar untuk seluruh tangki, sehingga kerjanya terlalu kecil.</p>

</details>

<details>
<summary><h3>D. Kasus 4: nilai rata-rata dari data laju</h3></summary>
<p><strong>Catatan:</strong> Memeriksa studi kasus penaksiran nilai rata-rata laju aliran dari tabel pengukuran waktu diskret.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung nilai rata-rata dari data laju yang terukur, lalu menafsirkannya sebagai laju tetap setara.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Laju terukur pada beberapa waktu</li>
<li>Rata-rata dari taksiran integral</li>
<li>Tafsiran laju tetap setara</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rata-rata dari data laju dihitung dari taksiran integralnya dibagi panjang waktu. Hasilnya ditafsirkan sebagai laju tetap yang menghasilkan total sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rata-rata trapesium: r<sub>rata</sub> ≈ [1/(t<sub>n</sub> − t<sub>0</sub>)] · (Δt/2)[r<sub>0</sub> + 2r<sub>1</sub> + ... + 2r<sub>n−1</sub> + r<sub>n</sub>]. Prosedur: taksir total akumulasi dengan aturan trapesium lebih dahulu, lalu bagi dengan durasi total (t<sub>n</sub> − t<sub>0</sub>).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: laju r = [4, 6, 8, 10] L/menit pada t = [0, 1, 2, 3] menit (Δt = 1) memberi total ≈ (1/2)[4 + 12 + 16 + 10] = 21 L dan r<sub>rata</sub> ≈ 21 / 3 = 7 L/menit. Latihan: hitung rata-rata untuk r = [2, 4, 6] L/menit pada t = [0, 1, 2] menit. Kunci singkat: total ≈ (1/2)[2 + 8 + 6] = 8 L, r<sub>rata</sub> ≈ 8/2 = 4 L/menit.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas ketidakpastian data; bentuk itu menjadi bahan cabang Statistika.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 8 Subbab D dan Bab 10 Subbab A. Sumber: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §5.3, §8.4–§8.5 (kasus 4: nilai rata-rata dari data laju). Pembanding: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (kasus 4: nilai rata-rata dari data laju).</p>
<h4>Kesalahan umum</h4>
<p>Mengambil laju terbesar sebagai rata-ratanya, sehingga totalnya terlalu besar.</p>

</details>

<details>
<summary><h3>E. Menyusun laporan dari pengukuran</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penyusunan laporan pengukuran lengkap yang memuat tabel data, metode hampiran, angka penting, dan batas galat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun laporan dari data pengukuran, lalu menyatakan model, satuan, dan ketelitiannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model yang dipilih dari data</li>
<li>Satuan dan ketelitian setiap hasil</li>
<li>Contoh laporan singkat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laporan dari pengukuran menyebut model yang dipilih, satuan hasil, dan ketelitiannya. Tanpa ketelitian, angka hasil taksiran tampak lebih tepat daripada datanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Struktur laporan pengukuran: cantumkan (1) tabel titik ukur & satuannya, (2) rumus hampiran (misalnya aturan trapesium), (3) nilai taksiran dengan angka penting sesuai ketelitian alat, dan (4) catatan asumsi kekontinuan di antara titik ukur. Prosedur: susun keempat bagian secara ringkas dan terverifikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: laporan kerja dari lima titik ukur gaya (0–20 N pada 0–4 m) mencantumkan metode trapesium dengan Δx = 1 m dan hasil taksiran 40 J (dua angka penting). Latihan: susun ringkasan laporan massa kawat dari data kepadatan [2, 3, 4, 5] g/cm pada [0, 10, 20, 30] cm. Kunci singkat: metode trapesium (Δx = 10 cm), taksiran massa M ≈ 105 g, asumsi perubahan linear antar-titik.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas format laporan laboratorium; yang dilatih adalah kelengkapan isinya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 17 Subbab A sampai D dan Bab 18 Subbab D. Sumber: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §5.3, §8.4–§8.5 (menyusun laporan dari pengukuran). Pembanding: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (menyusun laporan dari pengukuran).</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan hasil taksiran dengan banyak angka, sehingga ketelitian yang sebenarnya tidak terbaca.</p>

</details>

<details>
<summary><h3>F. Kasus batas: data yang tidak mendukung model</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kasus batas ketika pola data pengukuran menyimpang dari asumsi model (misalnya data berosilasi atau jarak antar-titik tidak seragam).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menutup kasus ketika data tidak mendukung model, lalu menyatakan batas hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Data yang tidak monoton</li>
<li>Model yang dipaksakan pada data</li>
<li>Pernyataan batas yang jujur</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebagian data tidak mendukung model yang diinginkan, misalnya karena tidak monoton atau terlalu jarang. Menyatakan batas hasilnya lebih jujur daripada memaksakan model yang tidak sesuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji kesesuaian data–model: periksa kemonotonan, selisih Δx seragam, dan keberadaan pencilan sebelum memakai satu rumus trapesium atau regresi linear sederhana. Prosedur: bila Δx tidak seragam, hitung luas tiap segmen trapesium secara terpisah; bila data berosilasi tajam, perhalus grid pengukuran atau ganti model.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: data kepadatan [2, 5, 3, 6] g/cm yang naik-turun tidak mendukung model linear monoton menurun, sehingga memaksakan garis lurus akan menimbulkan galat besar. Latihan: tindakan apa yang diperlukan untuk data gaya F = [4, 9, 3, 10] N pada x = [0, 1, 3, 6] m? Kunci singkat: hitung tiap trapesium dengan Δx masing-masing (Δx = 1, 2, 3 m) karena jarak tidak seragam dan data berosilasi: ½(4+9)(1) + ½(9+3)(2) + ½(3+10)(3) = 6,5 + 12 + 19,5 = 38 J.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pemilihan model melalui uji statistik; bentuk itu menjadi bahan cabang Statistika.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 20 dan seluruh Buku 14, lalu mengarahkan pembaca ke geometri ruang pada Buku 15 dan deret pada Buku 30. Sumber: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §5.3, §8.4–§8.5 (kasus batas: data yang tidak mendukung). Pembanding: Boelkins dkk., <em>Active Calculus</em> 2e (2018), §6.3–§6.4 (kasus batas: data yang tidak mendukung).</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan model pada data yang tidak mendukungnya, sehingga laporannya menyesatkan.</p>

</details>

</details>
