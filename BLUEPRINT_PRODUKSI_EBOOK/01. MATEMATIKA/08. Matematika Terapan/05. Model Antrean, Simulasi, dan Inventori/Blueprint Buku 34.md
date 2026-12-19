<h1>Simulasi Monte Carlo dan Pembangkitan Acak</h1>

<h2>Daftar Bab Buku 34</h2>
<p><strong>Batas Cakupan:</strong> Buku 34 simulasi Monte Carlo dan pembangkitan titik acak; implementasi pemrogramannya menjadi milik cabang Ilmu Komputer, simulasi berbasis data serta peragaan statistiknya menjadi milik cabang Statistika Buku 33–36.</p>
<ol>
<li>Bab 1: Gagasan simulasi Monte Carlo</li>
<li>Bab 2: Bilangan acak semu</li>
<li>Bab 3: Metode transformasi balik</li>
<li>Bab 4: Membangkitkan sebaran eksponensial</li>
<li>Bab 5: Membangkitkan sebaran normal</li>
<li>Bab 6: Membangkitkan sebaran diskret</li>
<li>Bab 7: Menaksir peluang dengan simulasi</li>
<li>Bab 8: Menaksir nilai harapan dengan simulasi</li>
<li>Bab 9: Simulasi model biaya</li>
<li>Bab 10: Ketelitian hasil simulasi</li>
<li>Bab 11: Tabel hasil ulangan</li>
<li>Bab 12: Memilih jumlah ulangan</li>
<li>Bab 13: Kesalahan umum Monte Carlo</li>
<li>Bab 14: Latihan bilangan acak semu</li>
<li>Bab 15: Latihan menaksir peluang</li>
<li>Bab 16: Soal cerita menaksir permintaan barang</li>
<li>Bab 17: Menaksir selang hasil</li>
<li>Bab 18: Kajian kasus simulasi biaya proyek konstruksi</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan simulasi Monte Carlo</h2></summary>
<p><strong>Catatan:</strong> Bab 1 memperkenalkan simulasi Monte Carlo sebagai teknik menaksir peluang, luas, atau nilai harapan menggunakan pengambilan sampel acak berulang dalam jumlah besar.</p>
<details>
<summary><h3>A. Mengambil contoh acak berulang</h3></summary>
<p><strong>Catatan:</strong> Memahami inti metode Monte Carlo: mengubah masalah deterministik atau probabilistik rumit menjadi rata-rata eksperimen acak berulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan empat langkah dasar simulasi Monte Carlo (model, input acak, ulangan N, ringkasan statistik).</p>
<h4>Poin bahasan</h4><p>Variabel acak masukan X, fungsi keluaran Y = g(X), jumlah ulangan N.</p>
<h4>Definisi &amp; notasi</h4><p>Berdasarkan Hukum Bilangan Besar (Law of Large Numbers), rata-rata sampel Y_bar konvergen ke nilai harapan E[Y] saat N -&gt; tak terhingga.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan model Y = g(X); (2) tentukan distribusi X; (3) bangkitkan N sampel acak X_i; (4) hitung rata-rata dan sebaran Y_i.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk menaksir peluang total lemparan dua dadu &gt;= 10, alih-alih mendaftar semua 36 kombinasi, kita simulasikan 1.000 lemparan acak. Nilai teoretisnya 6/36 = 16,67%; simulasi biasanya memberi hasil di kisaran 15%-18%. Latihan: Kapan Monte Carlo jauh lebih praktis dibanding pencacahan eksak? Kunci: Saat jumlah variabel acak banyak (misal 15 aktivitas proyek) atau bentuk fungsinya tidak linear.</p>
<h4>Batas Cakupan</h4><p>Fokus pada simulasi statis Monte Carlo (bukan antrean berbasis jam FEL di Buku 33).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 1 menuju contoh klasik penaksiran luas tak beraturan di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengira Monte Carlo selalu menghasilkan angka eksak yang sama di setiap kali dijalankan.</p>
</details>
<details>
<summary><h3>B. Contoh luas tak beraturan</h3></summary>
<p><strong>Catatan:</strong> Menaksir nilai pi atau luas daerah lengkung dengan menebar N titik seragam di dalam persegi satuan [0, 1]^2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran luas = (k / N) x Luas_Kotak.</p>
<h4>Poin bahasan</h4><p>N titik acak (u_1, u_2) in [0, 1]^2; syarat kuartal lingkaran u_1^2 + u_2^2 &lt;= 1.</p>
<h4>Definisi &amp; notasi</h4><p>Luas seperempat lingkaran berjari-jari 1 adalah pi/4 ≈ 0,7854, sehingga pi_hat = 4 x (k / N).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji tiap pasangan (u_1, u_2): hitung u_1^2 + u_2^2; hitung k jumlah titik &lt;= 1; lalu hitung 4k/N.</p>
<h4>Contoh &amp; latihan</h4><p>Dari N = 1.000 titik acak dalam kotak [0,1]^2, sebanyak k = 782 titik memenuhi u_1^2 + u_2^2 &lt;= 1. Taksiran pi = 4 x (782 / 1.000) = 3,128 (galat hanya -0,43% terhadap 3,1416!). Latihan: Bila luas kotak pembungkus adalah 20 m^2 dan 350 dari 500 titik jatuh di dalam kolam tak beraturan, berapa taksiran luas kolam? Kunci: (350/500) x 20 = 14 m^2.</p>
<h4>Batas Cakupan</h4><p>Ilustrasi geometris paling populer metode Monte Carlo.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan 4 saat menaksir pi dari seperempat lingkaran [0, 1]^2.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi batas logis taksiran: peluang selalu di [0, 1] dan luas estimasi selalu di antara 0 dan Luas_Kotak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung galat relatif terhadap nilai analitik pada contoh uji.</p>
<h4>Poin bahasan</h4><p>Galat relatif = |est - eksak| / eksak x 100%.</p>
<h4>Definisi &amp; notasi</h4><p>Pada estimasi peluang p, simpangan baku (standard error) adalah sqrt(p(1-p)/N).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung SE untuk N = 1.000 dan p ≈ 0,7854.</p>
<h4>Contoh &amp; latihan</h4><p>SE = sqrt(0,7854 x 0,2146 / 1.000) ≈ 0,0130. Untuk pi_hat = 4p, SE(pi_hat) = 4 x 0,0130 ≈ 0,052. Maka selisih |3,128 - 3,1416| = 0,0136 sangat wajar (jauh di bawah 2 SE = 0,104!). Latihan: Berapa kira-kira SE(pi_hat) jika N diperbesar menjadi 100.000? Kunci: 0,052 / sqrt(100) = 0,0052.</p>
<h4>Batas Cakupan</h4><p>Uji statistik sederhana terhadap hasil eksperimen acak.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan kecepatan konvergensi di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Panik melihat hasil 3,128 berbeda dari 3,1416 tanpa mengecek besarnya SE.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan hukum konvergensi Monte Carlo: galat menyusut sebanding dengan 1 / sqrt(N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung kebutuhan penambahan N untuk menambah 1 digit presisi desimal.</p>
<h4>Poin bahasan</h4><p>Laju konvergensi O(1 / sqrt(N)).</p>
<h4>Definisi &amp; notasi</h4><p>Menurunkan galat menjadi 1/10-nya membutuhkan 100 kali lebih banyak sampel acak!</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan rasio (faktor_presisi)^2 untuk menghitung faktor kelipatan N.</p>
<h4>Contoh &amp; latihan</h4><p>Jika N = 1.000 memberi galat ~0,05 pada pi_hat, maka untuk galat ~0,005 (10x lebih presisi) diperlukan N = 100.000 sampel. Latihan: Berapa kali lipat N perlu ditambah untuk memangkas galat menjadi separuhnya? Kunci: 2^2 = 4 kali lipat.</p>
<h4>Batas Cakupan</h4><p>Sifat mendasar efisiensi metode Monte Carlo.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan membangkitkan bilangan di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mengira menggandakan N dari 1.000 ke 2.000 memotong galat menjadi separuhnya.</p>
</details>
<details>
<summary><h3>E. Latihan membangkitkan bilangan</h3></summary>
<p><strong>Catatan:</strong> Melatih pengecekan keanggotaan 5 pasangan titik acak (u_1, u_2) terhadap kuartal lingkaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menandai 'Dalam' vs 'Luar' dan menghitung proporsi k/5.</p>
<h4>Poin bahasan</h4><p>Uji u_1^2 + u_2^2 &lt;= 1.</p>
<h4>Definisi &amp; notasi</h4><p>Titik tepat pada batas u_1^2 + u_2^2 = 1 dihitung masuk ('Dalam').</p>
<h4>Rumus &amp; prosedur</h4><p>Kuadratkan kedua koordinat, jumlahkan, lalu bandingkan dengan 1.</p>
<h4>Contoh &amp; latihan</h4><p>5 titik: (0,2; 0,3)-&gt;0,13 (Dalam); (0,8; 0,7)-&gt;1,13 (Luar); (0,5; 0,5)-&gt;0,50 (Dalam); (0,9; 0,2)-&gt;0,85 (Dalam); (0,6; 0,9)-&gt;1,17 (Luar). k = 3 dari 5 =&gt; pi_hat = 4 x (3/5) = 2,40. Latihan: Mengapa taksiran 2,40 masih sangat kasar? Kunci: Karena N = 5 terlalu kecil (SE sangat besar).</p>
<h4>Batas Cakupan</h4><p>Latihan manual pemanasan.</p>
<h4>Keterkaitan</h4><p>Menutup dengan pemeriksaan sebaran hasil di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Lupa mengkuadratkan koordinat (menghitung u_1 + u_2 &lt;= 1 alih-alih u_1^2 + u_2^2 &lt;= 1).</p>
</details>
<details>
<summary><h3>F. Memeriksa sebaran hasil</h3></summary>
<p><strong>Catatan:</strong> Memastikan titik (u_1, u_2) benar-benar tersebar seragam (tidak berkumpul di satu sudut kotak).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memahami dua syarat dasar bilangan acak: seragam (uniform) dan independen.</p>
<h4>Poin bahasan</h4><p>Uniformity (merata) dan Independence (tidak berkorelasi).</p>
<h4>Definisi &amp; notasi</h4><p>Jika pasangan berurutan (u_i, u_{i+1}) membentuk garis diagonal, kualitas pembangkit acak rusak!</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa secara visual pada grafik sebar 2D apakah titik mengisi kotak secara merata.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 100 titik yang baik, kira-kira 25 titik jatuh di masing-masing dari 4 kuadran kotak [0,1]^2. Bila 80 titik menumpuk di kuadran kiri bawah, hasil luas akan bias parah. Latihan: Sebutkan 2 sifat wajib bilangan acak semu yang sehat. Kunci: Berdistribusi seragam U(0,1) dan saling bebas (independen).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 1 menuju bilangan acak semu di Bab 2.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 menuju bilangan acak semu Bab 2. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan uji independensi antar pasangan titik berurutan.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Bilangan acak semu</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membahas cara komputer membangkitkan bilangan acak semu (pseudorandom numbers / PRNG) yang tampak acak namun dapat diulang persis menggunakan seed (benih).</p>
<details>
<summary><h3>A. Cara membangkitkan</h3></summary>
<p><strong>Catatan:</strong> Memahami Linear Congruential Generator (LCG): x_{i+1} = (a x_i + c) mod m dan U_{i+1} = x_{i+1} / m.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung deret LCG manual dari parameter (a, c, m, x_0).</p>
<h4>Poin bahasan</h4><p>Pengali a, penambah c, modulus m, benih awal (seed) x_0.</p>
<h4>Definisi &amp; notasi</h4><p>Semua nilai U_i berada dalam rentang [0, 1) dengan presisi kelipatan 1/m.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan a x x_i, tambahkan c, ambil sisa bagi m, lalu bagi dengan m.</p>
<h4>Contoh &amp; latihan</h4><p>LCG kecil: a = 5, c = 3, m = 16, x_0 = 7. x_1 = (35+3) mod 16 = 38 mod 16 = 6 (U_1 = 0,375). x_2 = (30+3) mod 16 = 1 (U_2 = 0,0625). x_3 = (5+3) mod 16 = 8 (U_3 = 0,500). x_4 = (40+3) mod 16 = 11 (U_4 = 0,6875). Latihan: Hitung x_5 dan U_5. Kunci: (55+3) mod 16 = 58 mod 16 = 10 =&gt; U_5 = 10/16 = 0,625.</p>
<h4>Batas Cakupan</h4><p>Pemahaman mekanisme dasar pembangkitan acak deterministik.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 2 menuju sifat keterulangan seed di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Membagi x_{i+1} dengan m - 1 padahal standar U_i adalah x_{i+1} / m (bila U = 1 dapat merusak ln(1-U)!).</p>
</details>
<details>
<summary><h3>B. Sifat keterulangan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan keuntungan besar keterulangan (reproducibility): memasukkan seed x_0 yang sama selalu menghasilkan deret bilangan yang persis sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyebutkan dua manfaat seed: debugging kode dan perbandingan skenario CRN (Buku 33).</p>
<h4>Poin bahasan</h4><p>Seed / benih awal x_0.</p>
<h4>Definisi &amp; notasi</h4><p>Bilangan acak komputer bersifat deterministik; tidak ada 'sihir acak' tanpa sumber entropi luar.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu catat angka seed yang digunakan pada laporan simulasi penting.</p>
<h4>Contoh &amp; latihan</h4><p>Jika dua analis menjalankan model biaya proyek dengan seed = 42, keduanya wajib memperoleh angka keluaran hingga desimal terakhir yang tepat sama. Latihan: Kapan Anda sengaja MENGGANTI seed? Kunci: Saat ingin menjalankan replikasi independen baru untuk menghitung variansi/CI.</p>
<h4>Batas Cakupan</h4><p>Disiplin reproducibility ilmiah.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju contoh siklus/periode deret kecil di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Tidak menyimpan seed sehingga hasil simulasi tak dapat direproduksi saat diaudit.</p>
</details>
<details>
<summary><h3>C. Contoh deret kecil</h3></summary>
<p><strong>Catatan:</strong> Menelusuri satu LCG mini hingga kembali ke angka x_0 untuk menemukan panjang periode (cycle length).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali mengapa modulus m kecil tidak pernah layak untuk simulasi nyata.</p>
<h4>Poin bahasan</h4><p>Periode maksimum LCG adalah m (m tercapai bila memenuhi syarat Hull-Dobell).</p>
<h4>Definisi &amp; notasi</h4><p>Begitu suatu nilai x_k = x_0 muncul kembali, seluruh deret setelahnya berulang persis selamanya.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat nilai x_i sampai nilai awal muncul kembali.</p>
<h4>Contoh &amp; latihan</h4><p>Pada LCG m = 8, a = 5, c = 1, x_0 = 1: deret = [1, 6, 7, 4, 5, 2, 3, 0, 1]. Periode penuh = 8 langkah (lalu berulang 6, 7, 4, ...). Latihan: Bila simulasi butuh 10.000 bilangan acak, apakah m = 1.000 memadai? Kunci: Tidak! Deret akan berulang minimal 10 kali sehingga melanggar independensi.</p>
<h4>Batas Cakupan</h4><p>Konsep periode penuh pada PRNG.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan kualitas deret di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menggunakan pembangkit kecil buatan sendiri pada simulasi ribuan replikasi.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Mengenali dua uji cepat dasar bilangan acak semu: uji rata-rata (harus ≈ 0,5) dan uji frekuensi bin (chi-square sederhana).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek apakah suatu deret 100 bilangan U(0,1) tampak merata.</p>
<h4>Poin bahasan</h4><p>Ekspektasi E[U] = 0,50; Var(U) = 1/12 ≈ 0,0833.</p>
<h4>Definisi &amp; notasi</h4><p>Jika 100 bilangan dibagi ke 5 selang lebar 0,2 ([0, 0,2), ..., [0,8, 1,0)), masing-masing selang diharapkan memuat ~20 bilangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata sampel dan frekuensi per selang.</p>
<h4>Contoh &amp; latihan</h4><p>Bila rata-rata 100 bilangan U(0,1) adalah 0,487 dan frekuensi 5 selang = [19, 22, 18, 21, 20], deret lulus uji visual awal keseragaman. Latihan: Apa tanda kuat bahwa pembangkit acak bias ke angka kecil? Kunci: Selang [0, 0,2) memuat 45 angka sedangkan selang [0,8, 1) hanya memuat 5 angka.</p>
<h4>Batas Cakupan</h4><p>Uji keseragaman dasar.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek sebaran hasil di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek rata-rata = 0,5 padahal seluruh deret hanya berisi angka 0,49 dan 0,51.</p>
</details>
<details>
<summary><h3>E. Memeriksa sebaran hasil</h3></summary>
<p><strong>Catatan:</strong> Memastikan simulasi modern memakai PRNG berkualitas tinggi (seperti Mersenne Twister atau PCG) yang memiliki periode raksasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami peran LCG sebagai alat belajar konsep, bukan standar produksi kriptografi/riset besar.</p>
<h4>Poin bahasan</h4><p>LCG (edukasi) vs Mersenne Twister / PCG (produksi).</p>
<h4>Definisi &amp; notasi</h4><p>Mersenne Twister memiliki periode 2^{19937} - 1 sehingga tidak akan berulang dalam jutaan simulasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan fungsi acak bawaan pustaka standar (misal numpy.random.default_rng) dalam produksi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk analisis spreadsheet atau Python, pilih generator standar bawaan modern (PCG64) dan cukup simpan nilai seed awalnya. Latihan: Mengapa LCG standar tidak boleh dipakai untuk keamanan/sandi kriptografi? Kunci: Karena keluarannya mudah diprediksi bila beberapa angka berurutan diketahui.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 2 menuju metode transformasi balik di Bab 3.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 menuju metode transformasi balik Bab 3. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menulis ulang rumus LCG kecil di kode produksi ketika sudah tersedia PCG64.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Metode transformasi balik</h2></summary>
<p><strong>Catatan:</strong> Bab 3 membahas teknik paling fundamental untuk mengubah bilangan acak seragam U(0, 1) menjadi peubah acak dari distribusi apa pun melalui invers CDF: X = F^{-1}(U).</p>
<details>
<summary><h3>A. Membalik fungsi sebaran</h3></summary>
<p><strong>Catatan:</strong> Memahami teorema transformasi balik: jika F(x) adalah CDF dari X dan U ~ Uniform(0, 1), maka X = F^{-1}(U) memiliki distribusi persis F.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus X = F^{-1}(U) dalam 3 langkah aljabar.</p>
<h4>Poin bahasan</h4><p>CDF F(x) = P(X &lt;= x), invers F^{-1}(u).</p>
<h4>Definisi &amp; notasi</h4><p>Bukti satu baris: P(F^{-1}(U) &lt;= x) = P(U &lt;= F(x)) = F(x) (karena U seragam di [0,1]).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis u = F(x); (2) isolasi x di ruas kiri; (3) ganti u dengan bilangan acak U.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk distribusi segitiga sederhana dengan PDF f(x) = 2x pada [0, 1], CDF-nya F(x) = x^2. Membalik u = x^2 memberi x = sqrt(u). Bila U = 0,64, sampel acak X = sqrt(0,64) = 0,80. Latihan: Bila U = 0,25, berapa sampel X yang dihasilkan? Kunci: sqrt(0,25) = 0,50.</p>
<h4>Batas Cakupan</h4><p>Teknik umum untuk distribusi kontinu dengan CDF tertutup.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 menuju contoh sebaran seragam [a, b] di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Membalik fungsi kepadatan peluang PDF f(x) alih-alih fungsi distribusi kumulatif CDF F(x).</p>
</details>
<details>
<summary><h3>B. Contoh sebaran seragam</h3></summary>
<p><strong>Catatan:</strong> Menerapkan transformasi balik pada distribusi seragam umum X ~ Uniform(a, b): X = a + (b - a) U.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangkitkan bilangan acak di sembarang selang [a, b] dari U(0, 1).</p>
<h4>Poin bahasan</h4><p>F(x) = (x - a) / (b - a) untuk a &lt;= x &lt;= b.</p>
<h4>Definisi &amp; notasi</h4><p>Invers: X = a + (b - a) U.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung lebar selang (b - a), kalikan U, lalu tambahkan batas bawah a.</p>
<h4>Contoh &amp; latihan</h4><p>Waktu tempuh pengiriman berkisar seragam antara a = 20 menit dan b = 50 menit (lebar = 30 menit). Bila U = 0,40, sampel waktu tempuh = 20 + 30(0,40) = 32 menit. Latihan: Berapa sampel bila U = 0,0 dan U = 0,95? Kunci: 20 menit dan 20 + 28,5 = 48,5 menit.</p>
<h4>Batas Cakupan</h4><p>Kasus linear paling sederhana transformasi balik.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mengalikan U dengan b saja (b x U) dan melupakan batas bawah a.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi batas domain X: saat U -&gt; 0, X -&gt; a; saat U -&gt; 1, X -&gt; b; dan rata-rata E[X] = (a + b)/2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit apakah rumus F^{-1}(U) yang diturunkan benar di kedua ujung selang.</p>
<h4>Poin bahasan</h4><p>Uji ujung U = 0 dan U = 1.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus transformasi balik wajib memetakan 0 ke batas bawah domain dan 1 ke batas atas domain.</p>
<h4>Rumus &amp; prosedur</h4><p>Masukkan U = 0, U = 0,5, dan U = 1 ke dalam rumus untuk mengecek median dan ujung.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Uniform(20, 50): U=0 -&gt; 20; U=0,5 -&gt; 35 (tepat titik tengah!); U=1 -&gt; 50. Latihan: Uji ujung pada distribusi f(x) = 2x di [0, 1] (X = sqrt(U)). Kunci: U=0 -&gt; 0, U=1 -&gt; 1, median di U=0,5 -&gt; sqrt(0,5) ≈ 0,707.</p>
<h4>Batas Cakupan</h4><p>Uji cepat kebenaran invers CDF.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan kelebihan dan batas metode di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Tidak menguji U = 0 dan U = 1 sehingga salah konstanta lolos.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum keunggulan transformasi balik (sangat mudah dipadukan dengan CRN karena 1 U -&gt; 1 X) dan batasnya (bila CDF tidak tertutup, seperti normal).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih kapan transformasi balik langsung dipakai vs kapan perlu metode khusus (Bab 5).</p>
<h4>Poin bahasan</h4><p>Sifat monotonik 1-ke-1 antara U dan X.</p>
<h4>Definisi &amp; notasi</h4><p>Karena sifat monotonik, U kecil selalu memberi X kecil; ini membuat korelasi CRN antar-skenario tetap optimal.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek apakah CDF F(x) bisa dibalik secara aljabar sederhana.</p>
<h4>Contoh &amp; latihan</h4><p>Distribusi seragam, eksponensial, Weibull, dan diskret sangat cocok memakai transformasi balik. Sebaliknya, distribusi normal memerlukan metode Box-Muller atau fungsi invers numerik (NORM.INV di Excel). Latihan: Sebutkan 1 keuntungan utama hubungan 1-ke-1 antara U dan X? Kunci: Memudahkan teknik pengurangan variansi CRN.</p>
<h4>Batas Cakupan</h4><p>Posisi transformasi balik dalam kotak alat simulasi.</p>
<h4>Keterkaitan</h4><p>Menutup dengan pencatatan rumus di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mencoba membalik integral normal secara aljabar tertutup.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun tabel ringkas tiga rumus transformasi balik dasar: Uniform(a,b), Eksponensial(lambda), dan PDF polinomial sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki referensi cepat menuju Bab 4.</p>
<h4>Poin bahasan</h4><p>Uniform: a + (b-a)U; Eksponensial: -(1/lambda) ln(1 - U).</p>
<h4>Definisi &amp; notasi</h4><p>Karena (1 - U) juga berdistribusi Uniform(0,1), penulisan -(1/lambda) ln(U) sama sahnya secara distribusi.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat catatan kehati-hatian agar U &gt; 0 (cegah ln(0) error!).</p>
<h4>Contoh &amp; latihan</h4><p>Pastikan program menjaga U dalam (0, 1) agar ln(U) tidak menghasilkan error minus tak terhingga. Latihan: Untuk Uniform(10, 100), tulis rumus pembangkitnya. Kunci: 10 + 90 U.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 3 menuju sebaran eksponensial di Bab 4.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 menuju membangkitkan sebaran eksponensial Bab 4. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Membiarkan U = 0 masuk ke fungsi logaritma natural ln(U).</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Membangkitkan sebaran eksponensial</h2></summary>
<p><strong>Catatan:</strong> Bab 4 menurunkan dan mempraktikkan pembangkitan peubah acak eksponensial X = -(1/lambda) ln(U) untuk memodelkan waktu antar-kedatangan (IAT) dan durasi layanan.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menurunkan X = -(1/lambda) ln(1 - U) dari CDF eksponensial F(x) = 1 - e^{-lambda x} lalu menghitung 4 sampel waktu kedatangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung sampel X dengan akurat menggunakan logaritma natural ln.</p>
<h4>Poin bahasan</h4><p>Laju lambda (kejadian/satuan waktu); rata-rata beta = 1/lambda.</p>
<h4>Definisi &amp; notasi</h4><p>X = -beta x ln(U) = -(1/lambda) ln(U).</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil ln(U) (selalu bernilai negatif!), lalu kalikan dengan -beta = -1/lambda agar hasil positif.</p>
<h4>Contoh &amp; latihan</h4><p>Rata-rata waktu antar-kedatangan beta = 5 menit (lambda = 0,2/menit). 4 bilangan acak U = [0,10; 0,50; 0,80; 0,95]. Sampel X = -5 ln(U): U=0,10 -&gt; -5(-2,303) = 11,51 mnt; U=0,50 -&gt; -5(-0,693) = 3,47 mnt; U=0,80 -&gt; -5(-0,223) = 1,12 mnt; U=0,95 -&gt; -5(-0,051) = 0,26 mnt. Latihan: Hitung sampel jika U = 0,368 (~1/e). Kunci: -5 ln(e^{-1}) = 5,00 menit (tepat sama dengan rata-rata beta!).</p>
<h4>Batas Cakupan</h4><p>Fondasi utama pembangkitan input DES (Buku 33).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 4 menuju pemeriksaan sifat rata-rata dan median di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengalikan dengan lambda (0,2) alih-alih 1/lambda (5) pada rumus -ln(U)/lambda.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat khas sebaran eksponensial: median (0,693 beta) lebih kecil dari rata-rata (beta) karena miring kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek apakah rumus eksponensial benar memakai uji U = 0,5 dan U = 0,368.</p>
<h4>Poin bahasan</h4><p>Median = beta x ln(2) ≈ 0,693 beta; mean = beta.</p>
<h4>Definisi &amp; notasi</h4><p>U = 0,5 pada X = -beta ln(U) memberi 0,693 beta; pada X = -beta ln(1 - U) juga tepat 0,693 beta!</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa bahwa sebagian besar sampel kecil (&lt; beta) dan sesekali muncul sampel sangat besar (&gt; 2 beta).</p>
<h4>Contoh &amp; latihan</h4><p>Pada beta = 5 menit (Subbab A): 3 dari 4 sampel berada di bawah 5 menit (3,47; 1,12; 0,26), sedangkan 1 sampel mencapai 11,51 menit. Pola ini sangat khas distribusi eksponensial! Latihan: Nilai U berapa pada -beta ln(U) yang menghasilkan sampel sangat besar 15 menit (3 x beta)? Kunci: U = e^{-3} ≈ 0,0498.</p>
<h4>Batas Cakupan</h4><p>Audit kewajaran distribusi miring kanan.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan hubungan eksponensial dan Poisson di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mengevaluasi sampel eksponensial memakai logaritma basis 10 (log10) alih-alih ln.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan sampel eksponensial berurutan dengan proses kedatangan Poisson (N(T) = jumlah kedatangan sebelum T).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mensimulasikan jumlah kejadian Poisson dalam 1 jam dengan menjumlahkan sampel eksponensial.</p>
<h4>Poin bahasan</h4><p>Selang waktu Eksponensial(lambda) &lt;=&gt; Jumlah kejadian Poisson(lambda T).</p>
<h4>Definisi &amp; notasi</h4><p>Selama Sigma X_i &lt;= T, catat kedatangan tersebut; berhenti saat jumlah melewati T.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan X_1 + X_2 + ... sampai melampaui T.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab A (T = 15 menit): kumulatif = 11,51 (masuk), 11,51+3,47 = 14,98 (masuk!), 14,98+1,12 = 16,10 (lewat 15!). Jadi terdapat 2 kedatangan dalam 15 menit pertama. Latihan: Bila kumulatif T = 20 menit, berapa kedatangan? Kunci: 4 kedatangan (16,10 + 0,26 = 16,36 &lt;= 20).</p>
<h4>Batas Cakupan</h4><p>Jembatan teoretis eksponensial ke Poisson.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan parameter di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengira sampel eksponensial negatif bisa muncul saat U &lt; 1.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat pembedaan tegas antara parameter laju (lambda) dan parameter skala rata-rata (beta = 1/lambda).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencegah kesalahan input antara Excel/Python yang sering memakai parameter berbeda.</p>
<h4>Poin bahasan</h4><p>numpy exponential(scale=beta) vs rumus -(1/lambda) ln(U).</p>
<h4>Definisi &amp; notasi</h4><p>Salah menukar lambda = 0,2 dengan beta = 5 mengubah rata-rata sebesar 25 kali lipat!</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan keduanya (lambda dan beta) beserta satuannya setiap kali mendokumentasikan model.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 'Kedatangan pelanggan: Eksponensial dengan laju lambda = 12/jam (rata-rata beta = 5 menit).' Latihan: Bila di Python tertulis rng.exponential(scale=12), apakah itu sesuai lambda = 12/jam? Kunci: SALAH! Itu berarti rata-rata 12 jam/pelanggan; yang benar scale = 1/12 jam (atau 5 menit).</p>
<h4>Batas Cakupan</h4><p>Pencegahan bug software simulasi paling umum.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan membangkitkan bilangan di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Memasukkan laju lambda langsung ke parameter scale fungsi exponential().</p>
</details>
<details>
<summary><h3>E. Latihan membangkitkan bilangan</h3></summary>
<p><strong>Catatan:</strong> Melatih konversi 3 bilangan acak U = [0,20; 0,60; 0,90] ke durasi layanan eksponensial berata-rata 4 menit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung X_i = -4 ln(U_i).</p>
<h4>Poin bahasan</h4><p>beta = 4 menit.</p>
<h4>Definisi &amp; notasi</h4><p>ln(0,20)=-1,609; ln(0,60)=-0,511; ln(0,90)=-0,105.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan tiap nilai ln dengan -4.</p>
<h4>Contoh &amp; latihan</h4><p>U=0,20 -&gt; 6,44 mnt; U=0,60 -&gt; 2,04 mnt; U=0,90 -&gt; 0,42 mnt. Rata-rata sampel kecil ini = 2,97 mnt. Latihan: Ulangi memakai bentuk -4 ln(1 - U) untuk U = 0,20. Kunci: -4 ln(0,80) = -4(-0,223) = 0,89 mnt (sama sah secara distribusi!).</p>
<h4>Batas Cakupan</h4><p>Latihan presisi logaritma natural.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek sebaran hasil di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menulis tanda negatif pada durasi layanan yang dihasilkan.</p>
</details>
<details>
<summary><h3>F. Memeriksa sebaran hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah rata-rata dan simpangan baku sampel besar eksponensial keduanya mendekati beta = 1/lambda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengetahui ciri khas CV = SD / Mean ≈ 1 untuk sebaran eksponensial.</p>
<h4>Poin bahasan</h4><p>Pada Eksponensial: Mean = SD = beta (CV = 1).</p>
<h4>Definisi &amp; notasi</h4><p>Jika 1.000 sampel menghasilkan Mean = 5,0 tetapi SD = 1,2, pasti ada bug dalam pembangkitan!</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rasio SD / Mean pada sampel besar dan cek apakah dekat 1,0.</p>
<h4>Contoh &amp; latihan</h4><p>Uji 1.000 sampel beta = 5 menit yang sehat memberi Mean ≈ 4,95-5,05 dan SD ≈ 4,8-5,2 (CV ≈ 1). Latihan: Apa yang salah bila Mean = 5,0 dan SD = 0,5? Kunci: Kemungkinan rumus yang dipakai sebenarnya seragam sempit atau normal, bukan eksponensial.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 4 menuju pembangkitan sebaran normal di Bab 5.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 menuju membangkitkan sebaran normal Bab 5. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek rata-rata tanpa mengecek SD ≈ Mean.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Membangkitkan sebaran normal</h2></summary>
<p><strong>Catatan:</strong> Bab 5 membahas cara praktis membangkitkan peubah acak normal N(mu, sigma^2) menggunakan pendekatan jumlah 12 bilangan acak (CLT) dan metode eksak Box-Muller.</p>
<details>
<summary><h3>A. Cara sederhana</h3></summary>
<p><strong>Catatan:</strong> Memahami aproksimasi klasik Teorema Limit Pusat: Z ≈ (Sigma_{i=1}^{12} U_i) - 6, lalu X = mu + sigma x Z.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung Z tanpa fungsi logaritma/trigonometri menggunakan 12 bilangan seragam.</p>
<h4>Poin bahasan</h4><p>E[U] = 0,5 =&gt; E[Sigma_12 U] = 6; Var(U) = 1/12 =&gt; Var(Sigma_12 U) = 12 x (1/12) = 1!</p>
<h4>Definisi &amp; notasi</h4><p>Pendekatan ini praktis untuk belajar dan simulasi cepat, namun ekornya terbatas di [-6, +6].</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan 12 bilangan U(0,1), kurangi 6, lalu skalakan dengan mu + sigma Z.</p>
<h4>Contoh &amp; latihan</h4><p>Misal jumlah 12 bilangan acak = 6,85. Maka Z = 6,85 - 6 = +0,85. Untuk permintaan berdistribusi Normal(mu = 100, sigma = 15): X = 100 + 15(0,85) = 112,75 unit. Latihan: Bila jumlah 12 bilangan = 4,60, berapa X? Kunci: Z = -1,40 =&gt; X = 100 - 21 = 79 unit.</p>
<h4>Batas Cakupan</h4><p>Aproksimasi CLT cepat untuk pengantar simulasi.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 5 menuju metode eksak Box-Muller di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangi 6 (sehingga seluruh nilai Z selalu positif di sekitar 6!).</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghasilkan sepasang bilangan normal baku independen eksak memakai metode Box-Muller dari dua bilangan U_1, U_2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung Z_1 = sqrt(-2 ln U_1) cos(2 pi U_2) dan Z_2 = sqrt(-2 ln U_1) sin(2 pi U_2).</p>
<h4>Poin bahasan</h4><p>Box-Muller: 2 U(0,1) -&gt; 2 N(0,1) eksak independen.</p>
<h4>Definisi &amp; notasi</h4><p>Pastikan argumen sudut 2 pi U_2 dihitung dalam satuan RADIAN (bukan derajat!).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung radius r = sqrt(-2 ln U_1), sudut theta = 2 pi U_2, lalu kalikan cos(theta) dan sin(theta).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk U_1 = 0,20 dan U_2 = 0,25: r = sqrt(-2 x (-1,6094)) = sqrt(3,2189) = 1,794. Sudut theta = 2 pi (0,25) = pi/2 rad (90 derajat). Z_1 = 1,794 cos(pi/2) = 0,00; Z_2 = 1,794 sin(pi/2) = +1,794! Latihan: Hitung Z_1 dan Z_2 jika U_1 = 0,20 dan U_2 = 0,50. Kunci: theta = pi rad =&gt; Z_1 = -1,794, Z_2 = 0,00.</p>
<h4>Batas Cakupan</h4><p>Metode eksak klasik pembangkitan normal.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Memasukkan sudut dalam satuan derajat ke fungsi cos/sin radian.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi rentang dan simetri: sekitar 68% sampel normal berada di mu +/- sigma dan 95% di mu +/- 1,96 sigma.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji secara cepat apakah sampel normal sudah diskalakan dengan sigma (bukan sigma^2!).</p>
<h4>Poin bahasan</h4><p>Aturan empiris 68-95-99,7.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam rumus X = mu + sigma Z, pengali Z adalah simpangan baku sigma, bukan variansi sigma^2.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek apakah sekitar 2/3 sampel jatuh di [mu - sigma, mu + sigma].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Normal(mu = 100, sigma = 15): sekitar 68% sampel jatuh di [85, 115] dan hanya ~5% di luar [70, 130]. Latihan: Bila banyak sampel bernilai 400 atau -200, bug apa yang mungkin terjadi? Kunci: Salah memasukkan variansi sigma^2 = 225 alih-alih simpangan baku sigma = 15!</p>
<h4>Batas Cakupan</h4><p>Uji skala dan simetri sebaran normal.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan penanganan nilai negatif di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memasukkan variansi sigma^2 ke posisi simpangan baku sigma.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan kehati-hatian ketika memodelkan besaran fisik tak negatif (waktu, permintaan) dengan sebaran normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencegah munculnya waktu layanan negatif saat CV = sigma/mu besar.</p>
<h4>Poin bahasan</h4><p>Truncation max(X, 0) atau ganti ke distribusi lognormal/gamma/eksponensial.</p>
<h4>Definisi &amp; notasi</h4><p>Jika mu &gt;= 3 sigma, peluang negatif &lt; 0,13% sehingga normal masih aman dipakai.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa rasio mu / sigma sebelum memilih normal untuk waktu atau permintaan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika permintaan rata-rata 10 unit dengan sigma = 8 unit, normal menghasilkan negatif ~10,6% kali! Lebih baik pakai distribusi Poisson atau lognormal daripada memotong nol yang menggeser rata-rata. Latihan: Apakah Normal(100, 15) aman dari nilai negatif? Kunci: Ya, karena mu/sigma = 6,67 (sangat jauh dari 0).</p>
<h4>Batas Cakupan</h4><p>Kesadaran domain pemodelan distribusi.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek sebaran hasil di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Memotong paksa max(X, 0) pada Normal(10, 8) tanpa sadar rata-rata aktualnya naik di atas 10.</p>
</details>
<details>
<summary><h3>E. Memeriksa sebaran hasil</h3></summary>
<p><strong>Catatan:</strong> Membandingkan kualitas ekor Box-Muller (eksak) terhadap jumlah 12 U (terpotong di +/- 6) pada analisis risiko ekstrem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengetahui kapan pendekatan CLT tidak memadai (misal Value at Risk / tail risk).</p>
<h4>Poin bahasan</h4><p>Analisis ekor wajib memakai metode eksak (Box-Muller / invers normal).</p>
<h4>Definisi &amp; notasi</h4><p>Pendekatan jumlah 12 U cocok untuk nilai tengah, namun kurang akurat di luar +/- 3 sigma.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan fungsi standar rng.normal(mu, sigma) di Python atau NORM.INV(U, mu, sigma) di Excel.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam pemodelan risiko keuangan ekstrem atau keselamatan, selalu gunakan generator normal eksak modern (Ziggurat / Box-Muller). Latihan: Sebutkan satu alasan orang zaman dulu menyukai metode jumlah 12 U. Kunci: Tidak butuh perhitungan fungsi mahal ln dan cos/sin pada komputer lambat.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 5 menuju pembangkitan sebaran diskret di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 menuju membangkitkan sebaran diskret Bab 6. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memakai metode jumlah 12 U untuk analisis ekor ekstrem 1-dalam-1.000.000.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Membangkitkan sebaran diskret</h2></summary>
<p><strong>Catatan:</strong> Bab 6 mempraktikkan pembangkitan sebaran diskret empiris (misal permintaan harian 0, 1, 2, 3 unit) menggunakan tabel selang bilangan acak kumulatif.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membangun tabel CDF kumulatif dan rentang [bawah, atas) untuk permintaan harian toko roti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan bilangan acak U(0, 1) ke nilai diskret X menggunakan pencarian selang.</p>
<h4>Poin bahasan</h4><p>Nilai x_i, peluang p_i, kumulatif F_i = Sigma_{j&lt;=i} p_j, selang [F_{i-1}, F_i).</p>
<h4>Definisi &amp; notasi</h4><p>Lebar setiap selang harus persis sama dengan peluang p_i.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan Sigma p_i = 1; (2) hitung F_i kumulatif; (3) tentukan selang; (4) petakan U ke nilai x_i.</p>
<h4>Contoh &amp; latihan</h4><p>Permintaan roti: 0 unit (p=0,10, [0,00; 0,10)), 1 unit (p=0,30, [0,10; 0,40)), 2 unit (p=0,40, [0,40; 0,80)), 3 unit (p=0,20, [0,80; 1,00)). Untuk U = [0,05; 0,42; 0,79; 0,91]: hasil = [0, 2, 2, 3] unit. Latihan: Bila U = 0,40 tepat, masuk selang 1 atau 2? Kunci: Masuk 2 unit karena konvensi setengah-terbuka [0,40; 0,80).</p>
<h4>Batas Cakupan</h4><p>Metode lookup table diskret paling umum di spreadsheet.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju pemeriksaan jumlah peluang di Subbab B. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menggunakan batas inklusif ganda di kedua ujung sehingga U = 0,40 ambigu.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi bahwa nilai kumulatif terakhir tepat 1,00 dan lebar selang benar-benar sama dengan p_i.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menangkap kesalahan ketik peluang yang merusak total menjadi 0,95 atau 1,05.</p>
<h4>Poin bahasan</h4><p>Sigma p_i = 1,00; lebar = F_i - F_{i-1} = p_i.</p>
<h4>Definisi &amp; notasi</h4><p>Jika total peluang != 1, hasil pemetaan ujung U mendekati 1 akan error atau salah bobot.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek baris terakhir kolom kumulatif selalu tepat 1,0000.</p>
<h4>Contoh &amp; latihan</h4><p>Dari Subbab A: 0,10 + 0,30 + 0,40 + 0,20 = 1,00 (tepat!). Latihan: Bila seorang siswa membuat selang 2 unit menjadi [0,40; 0,70), berapa peluang aktual yang ia berikan ke 2 unit? Kunci: Hanya 0,30 (salah, seharusnya 0,40!).</p>
<h4>Batas Cakupan</h4><p>Audit tabel pemetaan diskret.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan keumuman metode empiris di Subbab C. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menulis nilai peluang p_i ke kolom batas atas tanpa menjumlahkannya secara kumulatif.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan keunggulan metode tabel diskret empiris: mampu meniru data historis bentuk apa pun (bahkan bimodal/tak beraturan) tanpa memaksa asumsi distribusi teoretis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membentuk p_i langsung dari frekuensi relatif data penjualan masa lalu.</p>
<h4>Poin bahasan</h4><p>Frekuensi relatif p_i = count_i / total_hari.</p>
<h4>Definisi &amp; notasi</h4><p>Makin panjang data historis (misal 100 hari), makin akurat estimasi p_i.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung frekuensi tiap angka penjualan lalu bagi total hari.</p>
<h4>Contoh &amp; latihan</h4><p>Jika dari 50 hari terjual 0 roti (5 hari), 1 roti (15 hari), 2 roti (20 hari), 3 roti (10 hari), maka p = [0,10; 0,30; 0,40; 0,20]. Latihan: Apa keterbatasan distribusi empiris murni? Kunci: Tidak pernah membangkitkan nilai di luar data historis (misal 4 roti bila belum pernah terjadi).</p>
<h4>Batas Cakupan</h4><p>Pemodelan berbasis data empiris nyata.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan tabel di Subbab D. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Lupa memperbarui tabel empiris saat pola musiman penjualan berubah.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat bahwa rata-rata sampel besar harus konvergen ke nilai harapan teoretis E[X] = Sigma x_i p_i.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji tabel empirisnya terhadap nilai E[X].</p>
<h4>Poin bahasan</h4><p>E[X] = 0(0,1) + 1(0,3) + 2(0,4) + 3(0,2) = 1,70 unit/hari.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan perbandingan mean sampel vs E[X] untuk memverifikasi kode VLOOKUP/IF.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung E[X] teoretis sebagai tolok ukur validasi simulasi.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 1.000 hari simulasi permintaan roti yang benar, rata-rata permintaan harus berkisar di 1,65-1,75 unit/hari. Latihan: Bila rata-rata 1.000 hari justru 2,15 unit/hari, apa yang perlu diperiksa? Kunci: Kemungkinan rumus lookup VLOOKUP meleset 1 baris (off-by-one error).</p>
<h4>Batas Cakupan</h4><p>Validasi nilai harapan tabel diskret.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan membangkitkan bilangan di Subbab E. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan uji E[X] setelah menulis rumus VLOOKUP bertingkat.</p>
</details>
<details>
<summary><h3>E. Latihan membangkitkan bilangan</h3></summary>
<p><strong>Catatan:</strong> Melatih pemetaan deret 6 bilangan acak ke sebaran diskret lemparan koin tak adil (P(Angka)=0,7, P(Gambar)=0,3).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan lookup pada variabel Bernoulli sederhana.</p>
<h4>Poin bahasan</h4><p>Selang: [0; 0,7) -&gt; Angka (1); [0,7; 1,0) -&gt; Gambar (0).</p>
<h4>Definisi &amp; notasi</h4><p>U = [0,15; 0,82; 0,68; 0,71; 0,30; 0,95] -&gt; [1, 0, 1, 0, 1, 0].</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan tiap angka U terhadap ambang 0,70.</p>
<h4>Contoh &amp; latihan</h4><p>Proporsi sampel Angka = 3/6 = 0,50 (masih fluktuatif karena hanya 6 lemparan dibanding teoretis 0,70). Latihan: Bila ambang diubah menjadi 0,30 untuk Angka, bagaimana hasil pemetaan U = 0,68? Kunci: Gambar (0), karena 0,68 &gt;= 0,30.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 6 menuju penaksiran peluang dengan simulasi di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 menuju menaksir peluang dengan simulasi Bab 7. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menaruh label 'Gambar' dan 'Angka' terbalik terhadap lebar selang 0,7 dan 0,3.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Menaksir peluang dengan simulasi</h2></summary>
<p><strong>Catatan:</strong> Bab 7 mengaplikasikan Monte Carlo untuk menaksir peluang kejadian majemuk P(A) menggunakan peubah indikator I_A in {0, 1}.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menaksir peluang kegagalan sistem paralel atau peluang total permintaan 2 hari &gt;= 5 roti dari Bab 6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendefinisikan peubah indikator I_j = 1 bila kejadian A terjadi, 0 bila tidak.</p>
<h4>Poin bahasan</h4><p>Estimator proporsi: p_hat = (Sigma_{j=1}^N I_j) / N.</p>
<h4>Definisi &amp; notasi</h4><p>SE(p_hat) = sqrt(p_hat (1 - p_hat) / N).</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan N simulasi independen, beri skor 1/0 tiap simulasi, lalu hitung rata-rata skornya.</p>
<h4>Contoh &amp; latihan</h4><p>Peluang permintaan 2 hari berturut-turut &gt;= 5 unit pada toko roti Bab 6: eksaknya P(2,3)+P(3,2)+P(3,3) = 0,08+0,08+0,04 = 20%. Simulasi N = 400 pasang hari mencatat 84 kali &gt;= 5 =&gt; p_hat = 84/400 = 21,0% dengan SE = sqrt(0,21 x 0,79 / 400) = 2,04%. Latihan: Apakah nilai eksak 20% berada dalam CI 95% (p_hat +/- 1,96 SE)? Kunci: CI = [17,0%; 25,0%], tepat memuat 20%!</p>
<h4>Batas Cakupan</h4><p>Penggunaan peubah indikator Monte Carlo.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 menuju pemeriksaan galat pada peluang sangat kecil di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menghitung SE memakai p / N alih-alih sqrt(p(1-p)/N).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa besarnya galat relatif SE/p pada kejadian langka (rare event, misal p = 0,01).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami mengapa simulasi Monte Carlo biasa sangat berat untuk peluang kejadian sangat kecil.</p>
<h4>Poin bahasan</h4><p>Galat relatif = SE/p ≈ 1 / sqrt(N p).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk N = 1.000 dan p = 0,01, rata-rata hanya terjadi 10 kejadian sehingga galat relatif mencapai 31,6%!</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa angka N x p: agar stabil, pastikan minimal terjadi puluhan hingga ratusan kejadian sukses.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk menaksir peluang gagal 1% dengan galat relatif 10%, dibutuhkan N x p = 100 =&gt; N = 10.000 ulangan! Latihan: Jika peluang gagal hanya 0,001 (0,1%), berapa N minimal agar rata-rata ada 100 kejadian? Kunci: 100 / 0,001 = 100.000 ulangan.</p>
<h4>Batas Cakupan</h4><p>Keterbatasan Monte Carlo naif pada kejadian langka.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan pemanfaatan di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menjalankan hanya N = 100 simulasi untuk menaksir peluang bencana 0,5% (hampir pasti dapat 0!).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan bahwa keluaran 0 sukses dari N = 100 simulasi tidak berarti peluang sejatinya nol!</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan tiga (rule of three): batas atas 95% saat k = 0 adalah ≈ 3 / N.</p>
<h4>Poin bahasan</h4><p>Rule of three: p_maks(95%) ≈ 3 / N saat k = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Jika 0 dari 100 simulasi gagal, peluang gagal tetap bisa setinggi 3/100 = 3%.</p>
<h4>Rumus &amp; prosedur</h4><p>Laporkan batas atas ~3/N apabila tidak ada kejadian sukses sama sekali.</p>
<h4>Contoh &amp; latihan</h4><p>Dari N = 1.000 uji dengan 0 kegagalan, tulis 'peluang gagal &lt; 0,3% (rule of three, kepercayaan 95%)', bukan '0%'. Latihan: Berapa batas atas 95% untuk 0 kegagalan dalam 300 ulangan? Kunci: 3 / 300 = 1,0%.</p>
<h4>Batas Cakupan</h4><p>Kehati-hatian statistik kejadian nol.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan estimasi peluang di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menyatakan 'mustahil terjadi (0%)' semata karena k = 0 dari N kecil.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat format pelaporan peluang: N | k | p_hat | SE | CI 95%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menghasilkan angka peluang simulasi yang lengkap.</p>
<h4>Poin bahasan</h4><p>CI 95% Wald: p_hat +/- 1,96 SE.</p>
<h4>Definisi &amp; notasi</h4><p>Menyandingkan p_hat dan CI langsung memperjelas tingkat keyakinan estimasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi kelima elemen secara konsisten.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 'N=400 | k=84 | p_hat=21,0% | SE=2,04% | CI 95%=[17,0%; 25,0%].' Latihan: Berapa lebar total CI 95% tersebut? Kunci: 2 x 1,96 x 2,04% = 8,0%.</p>
<h4>Batas Cakupan</h4><p>Standar pelaporan estimasi probabilitas.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan membangkitkan indikator di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Melaporkan hanya angka persentase tunggal 21% tanpa N atau SE.</p>
</details>
<details>
<summary><h3>E. Latihan membangkitkan bilangan</h3></summary>
<p><strong>Catatan:</strong> Melatih pemberian skor indikator I_j in {0, 1} untuk 5 pasang hari permintaan roti terhadap ambang &gt;= 5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung p_hat dari skor biner.</p>
<h4>Poin bahasan</h4><p>Skor = 1 jika (D1 + D2 &gt;= 5), selain itu 0.</p>
<h4>Definisi &amp; notasi</h4><p>5 pasang: (2,2)-&gt;0, (3,2)-&gt;1, (1,3)-&gt;0, (3,3)-&gt;1, (2,1)-&gt;0.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan skor biner lalu bagi 5.</p>
<h4>Contoh &amp; latihan</h4><p>k = 2 dari 5 =&gt; p_hat = 0,40. SE sangat lebar (sqrt(0,4 x 0,6 / 5) = 0,219). Latihan: Bila ambang diubah ke &gt;= 4, berapa skor untuk (2,2) dan (1,3)? Kunci: Keduanya menjadi 1 (k = 4/5 = 0,80).</p>
<h4>Batas Cakupan</h4><p>Latihan praktis indikator biner.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek sebaran hasil di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menghitung rata-rata dari jumlah (D1+D2) padahal yang dicari adalah proporsi &gt;= 5.</p>
</details>
<details>
<summary><h3>F. Memeriksa sebaran hasil</h3></summary>
<p><strong>Catatan:</strong> Memastikan tidak ada korelasi tersembunyi antara hari pertama dan hari kedua jika model mengasumsikan independen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai dua bilangan acak berbeda (U_1 untuk hari 1, U_2 untuk hari 2).</p>
<h4>Poin bahasan</h4><p>Satu bilangan acak hanya untuk satu variabel acak independen.</p>
<h4>Definisi &amp; notasi</h4><p>Memakai U yang sama untuk D1 dan D2 memaksa D1 = D2 (korelasi +1, merusak peluang!).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa bahwa setiap variabel independen menarik U baru dari generator.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus 2 hari roti: jika memakai 1 U sama untuk kedua hari, total 2 hari hanya bisa genap (0, 2, 4, 6) sehingga (2,3) dan (3,2) hilang! Latihan: Peluang &gt;= 5 jadi salah menjadi berapa jika salah memakai 1 U? Kunci: Hanya P(U &gt;= 0,80) = 20%... kebetulan sama angkanya di sini, namun P(total = 3) salah jadi 0%!</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 7 menuju menaksir nilai harapan di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 menuju menaksir nilai harapan dengan simulasi Bab 8. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menggunakan satu bilangan acak yang sama untuk dua peubah acak berbeda dalam satu ulangan.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Menaksir nilai harapan dengan simulasi</h2></summary>
<p><strong>Catatan:</strong> Bab 8 memperluas indikator biner ke peubah acak bernilai kontinu/uang untuk menaksir nilai harapan E[Y] beserta simpangan baku dan standard error-nya.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menaksir rata-rata keuntungan bersih harian E[Profit] dari simulasi permintaan acak toko roti (Bab 6).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung Y_bar = Sigma Y_j / N dan s = simpangan baku sampel.</p>
<h4>Poin bahasan</h4><p>Estimator: Y_bar = (1/N) Sigma Y_j; SE = s / sqrt(N).</p>
<h4>Definisi &amp; notasi</h4><p>Simulasi keuntungan membutuhkan perhitungan fungsi profit pada setiap ulangan SEBELUM dirata-rata.</p>
<h4>Rumus &amp; prosedur</h4><p>Bangkitkan permintaan D_j, hitung Profit(D_j), lalu ambil rata-rata dari seluruh Profit_j.</p>
<h4>Contoh &amp; latihan</h4><p>Toko membuat Q = 2 roti (biaya Rp6k/roti = Rp12k), harga jual Rp15k, sisa tak laku Rp0. Profit(D) = 15k x min(D, 2) - 12k. Untuk D=0: -12k; D=1: +3k; D&gt;=2: +18k. Eksaknya E[Profit] = -12(0,1)+3(0,3)+18(0,6) = +Rp10,5k. Simulasi 5 hari D=[0,2,2,3,1] memberi Y = [-12,18,18,18,3] =&gt; Y_bar = 45/5 = +Rp9,0k. Latihan: Mengapa kita tidak boleh menghitung Profit(E[D]) = Profit(1,7)? Kunci: Karena fungsi min(D, 2) tidak linear (Flaw of Averages)! Profit(1,7) = Rp13,5k, terlalu optimis Rp3k!</p>
<h4>Batas Cakupan</h4><p>Konsep penting Flaw of Averages (pertidaksamaan Jensen).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 menuju pemeriksaan hasil di Subbab B. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Memasukkan rata-rata permintaan E[D] langsung ke fungsi profit non-linear.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi nilai eksak E[Profit] terhadap rata-rata simulasi dan menghitung SE sampel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah selisih Y_bar dari nilai eksak masih wajar.</p>
<h4>Poin bahasan</h4><p>SE = s / sqrt(N).</p>
<h4>Definisi &amp; notasi</h4><p>Pada contoh Subbab A (Y = [-12, 18, 18, 18, 3]): s = 13,42k; SE = 13,42 / sqrt(5) = 6,00k.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan |Y_bar - E[Y]| terhadap 2 x SE.</p>
<h4>Contoh &amp; latihan</h4><p>Selisih |9,0k - 10,5k| = 1,5k &lt;&lt; 2 x 6,0k = 12k (sangat wajar!). Latihan: Bila N diperbesar menjadi 400 dengan s ≈ 11,4k, berapa SE barunya? Kunci: 11,4k / 20 = Rp570.</p>
<h4>Batas Cakupan</h4><p>Audit konvergensi estimasi nilai harapan.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan nilai tambah simulasi di Subbab C. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melupakan akar kuadrat pada pembagi SE (menulis s / N alih-alih s / sqrt(N)).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan Flaw of Averages secara gamblang: untuk fungsi cekung seperti min(D, Q), selalu berlaku E[min(D, Q)] &lt;= min(E[D], Q).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa perencanaan inventori berbasis rata-rata selalu melebih-lebihkan laba.</p>
<h4>Poin bahasan</h4><p>Pertidaksamaan Jensen: E[min(D, Q)] &lt;= min(E[D], Q).</p>
<h4>Definisi &amp; notasi</h4><p>Inilah alasan utama simulasi Monte Carlo sangat bernilai dalam bisnis nyata.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan angka Profit(E[D]) dengan E[Profit(D)].</p>
<h4>Contoh &amp; latihan</h4><p>Pada toko roti: Profit(E[D]=1,7) = Rp13.500, sedangkan rata-rata laba sejati hanya Rp10.500 (meleset +28,6% jika melupakan ketidakpastian!). Latihan: Sebutkan 1 contoh bisnis lain yang terkena Flaw of Averages. Kunci: Jadwal proyek konstruksi (jalur kritis max(T1, T2)).</p>
<h4>Batas Cakupan</h4><p>Wawasan strategis pemodelan risiko.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mempresentasikan Profit(E[D]) sebagai ekspektasi laba.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat lima ringkasan statistik sampel keluaran: Mean, SD, SE, Min, dan Max.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menyajikan gambaran distribusi penuh dari hasil simulasi.</p>
<h4>Poin bahasan</h4><p>5 statistik keluaran: Mean | SD | SE | Min | Max.</p>
<h4>Definisi &amp; notasi</h4><p>Menampilkan Min dan Max memberi peringatan adanya risiko kerugian ekstrem.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun kelima angka berdampingan dalam satu baris ringkasan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus roti (Q=2): Mean = Rp10,5k, Min = -Rp12k (peluang 10%), Max = +Rp18k (peluang 60%). Latihan: Jika ada yang menanyakan 'berapa peluang toko merugi hari ini?', angka apa jawabannya? Kunci: 10% (ketika permintaan D = 0).</p>
<h4>Batas Cakupan</h4><p>Pelaporan menyeluruh estimasi nilai harapan.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek sebaran hasil di Subbab E. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Hanya mencatat rata-rata Rp10,5k tanpa memberi tahu adanya peluang rugi 10%.</p>
</details>
<details>
<summary><h3>E. Memeriksa sebaran hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah distribusi keluaran Profit bersifat simetris atau sangat miring/diskret sebelum memakai rumus CI normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa berkat Teorema Limit Pusat, rata-rata Y_bar tetap mendekati normal pada N besar (&gt;= 30) meski Y sendiri miring.</p>
<h4>Poin bahasan</h4><p>Distribusi Y (bisa miring) vs distribusi Y_bar (normal untuk N &gt;= 30).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk N &gt;= 30, CI 95% = Y_bar +/- 1,96 (s / sqrt(N)) sangat andal.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan N cukup besar sebelum memakai z = 1,96.</p>
<h4>Contoh &amp; latihan</h4><p>Walau profit roti hanya punya 3 nilai diskret {-12k, 3k, 18k}, rata-rata dari N = 100 hari sudah berdistribusi sangat mendekati normal. Latihan: Untuk N kecil (misal N = 5), distribusi kritis apa yang dipakai? Kunci: Distribusi t-Student dengan df = N - 1 = 4.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 8 menuju simulasi model biaya di Bab 9.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 menuju simulasi model biaya Bab 9. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menggunakan z = 1,96 untuk N = 5 tanpa memeriksa ukuran sampel.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Simulasi model biaya</h2></summary>
<p><strong>Catatan:</strong> Bab 9 mengaplikasikan simulasi Monte Carlo pada model biaya inventori klasik (Newsvendor / penjual koran) untuk memilih kuantitas pesan optimal Q*.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membandingkan rata-rata keuntungan bersih untuk Q = 1, Q = 2, dan Q = 3 roti menggunakan pasangan bilangan acak bersama (CRN).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan Q* dengan membandingkan E[Profit(Q)] lintas alternatif.</p>
<h4>Poin bahasan</h4><p>Biaya beli c = Rp6k, harga jual p = Rp15k, nilai sisa s = Rp0.</p>
<h4>Definisi &amp; notasi</h4><p>Profit(Q, D) = p x min(D, Q) - c x Q.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan deret D yang sama (CRN) untuk menguji Q = 1, 2, dan 3.</p>
<h4>Contoh &amp; latihan</h4><p>Nilai eksak untuk p = [0,1; 0,3; 0,4; 0,2]: Q=1 =&gt; -6(0,1)+9(0,9) = +Rp7,5k. Q=2 =&gt; -12(0,1)+3(0,3)+18(0,6) = +Rp10,5k (TERBAIK!). Q=3 =&gt; -18(0,1)-3(0,3)+12(0,4)+27(0,2) = +Rp7,5k. Latihan: Mengapa Q = 2 jauh mengungguli Q = 3 meski rata-rata jual masih 1,70? Kunci: Karena biaya kelebihan stok (c=6k) besar terhadap peluang D=3 (hanya 20%).</p>
<h4>Batas Cakupan</h4><p>Aplikasi klasik Newsvendor dengan simulasi.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju pemeriksaan rasio kritis di Subbab B. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menyamakan Q* dengan rata-rata permintaan E[D] tanpa mempertimbangkan rasio biaya overage/underage.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi Q* = 2 memakai rumus rasio kritis Newsvendor: CR = C_u / (C_u + C_o).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek hasil simulasi dengan teori eksak.</p>
<h4>Poin bahasan</h4><p>C_u = p - c = 9k (underage); C_o = c - s = 6k (overage).</p>
<h4>Definisi &amp; notasi</h4><p>CR = 9 / (9 + 6) = 9 / 15 = 0,60; cari Q terkecil sehingga F(Q) &gt;= 0,60.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan CR = 0,60 dengan tabel kumulatif F = [0,10; 0,40; 0,80; 1,00].</p>
<h4>Contoh &amp; latihan</h4><p>F(1) = 0,40 &lt; 0,60; F(2) = 0,80 &gt;= 0,60 =&gt; Q* = 2 (tepat cocok dengan hasil simulasi!). Latihan: Bila sisa roti masih laku dijual Rp3k/roti (s = 3k), berapa C_o dan CR baru? Kunci: C_o = 6-3 = 3k; CR = 9/(9+3) = 0,75 =&gt; tetap Q* = 2 (F(2)=0,80 &gt;= 0,75).</p>
<h4>Batas Cakupan</h4><p>Validasi teori eksak atas simulasi model biaya.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan nilai sisa di Subbab C. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menghitung C_u sebagai harga jual penuh p (15k) alih-alih margin p - c (9k).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan sensitivitas Q* terhadap nilai sisa s dan risiko kehabisan stok (stockout).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca mengapa barang margin tinggi (C_u besar) layak disediakan lebih banyak dari rata-rata.</p>
<h4>Poin bahasan</h4><p>Semakin tinggi CR, semakin tinggi Q*.</p>
<h4>Definisi &amp; notasi</h4><p>Jika barang tidak laku bisa dikembalikan penuh (C_o ≈ 0), CR -&gt; 1 sehingga layak stok maksimal.</p>
<h4>Rumus &amp; prosedur</h4><p>Hubungkan margin produk dengan tingkat layanan siklus F(Q*).</p>
<h4>Contoh &amp; latihan</h4><p>Pada toko roti (CR = 0,60), tingkat layanan optimal hanyalah 80% (Q* = 2), artinya dalam 20% hari (saat D=3) toko memang sengaja kehabisan stok! Latihan: Mengapa memaksa stok 0% kehabisan (Q=3) malah merugikan? Kunci: Rata-rata laba anjlok dari Rp10,5k menjadi Rp7,5k.</p>
<h4>Batas Cakupan</h4><p>Wawasan manajemen inventori modern.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan perbandingan biaya di Subbab D. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menargetkan 'tidak pernah kehabisan stok' sebagai kebijakan otomatis.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel perbandingan Q: E[Profit] | SD | Peluang Rugi | Peluang Habis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menyajikan risiko dan keuntungan setiap alternatif Q berdampingan.</p>
<h4>Poin bahasan</h4><p>4 metrik per alternatif Q.</p>
<h4>Definisi &amp; notasi</h4><p>Q = 3 memiliki rata-rata sama dengan Q = 1 (Rp7,5k), tetapi risiko simpangan baku Q = 3 jauh lebih besar!</p>
<h4>Rumus &amp; prosedur</h4><p>Tampilkan keempat kolom agar risiko tidak tersembunyi.</p>
<h4>Contoh &amp; latihan</h4><p>Q=1: Mean 7,5k (risiko rugi 10%, habis 60%). Q=2: Mean 10,5k (rugi 10%, habis 20%). Q=3: Mean 7,5k (rugi 40%!, habis 0%). Latihan: Di antara Q=1 dan Q=3 yang sama-sama berata-rata Rp7,5k, mana lebih aman? Kunci: Q=1 (peluang rugi hanya 10% vs 40%).</p>
<h4>Batas Cakupan</h4><p>Evaluasi risiko di balik rata-rata identik.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan membangkitkan bilangan di Subbab E. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan Q = 1 dan Q = 3 sama bagusnya hanya karena mean-nya sama Rp7,5k.</p>
</details>
<details>
<summary><h3>E. Latihan membangkitkan bilangan</h3></summary>
<p><strong>Catatan:</strong> Melatih 1 ulangan simulasi perbandingan Q = 1, 2, 3 memakai U = 0,85 (D = 3).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung Profit(1), Profit(2), dan Profit(3) pada hari ramai.</p>
<h4>Poin bahasan</h4><p>D = 3: Profit(1)=9k; Profit(2)=18k; Profit(3)=27k.</p>
<h4>Definisi &amp; notasi</h4><p>Pada hari ramai saja, Q = 3 memang tampak terbaik, itulah sebabnya wajib disimulasikan ratusan hari.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji ulang pada U = 0,05 (D = 0).</p>
<h4>Contoh &amp; latihan</h4><p>Pada D = 0: Profit(1) = -6k, Profit(2) = -12k, Profit(3) = -18k. Latihan: Rata-rata hanya dari dua hari ekstrem itu (D=0 dan D=3)? Kunci: Q=1 (+1,5k), Q=2 (+3,0k), Q=3 (+4,5k); masih belum mewakili probabilitas aktual.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 9 menuju ketelitian hasil simulasi di Bab 10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 menuju ketelitian hasil simulasi Bab 10. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Memilih Q* hanya dari satu skenario hari ramai.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Ketelitian hasil simulasi</h2></summary>
<p><strong>Catatan:</strong> Bab 10 menganalisis hubungan antara jumlah ulangan N dan lebar galat baku (standard error) taksiran Monte Carlo serta aturan praktis menaikkan ketelitian.</p>
<details>
<summary><h3>A. Pengaruh jumlah ulangan</h3></summary>
<p><strong>Catatan:</strong> Memahami hukum akar kuadrat (1/sqrt(N)) yang mengatur penurunan galat baku taksiran rata-rata simulasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung faktor pengali N untuk memangkas galat baku menjadi setengah atau sepersepuluh.</p>
<h4>Poin bahasan</h4><p>Galat baku SE = s / sqrt(N); untuk memperkecil SE menjadi 1/k kali, dibutuhkan N_baru = k^2 kali N_lama.</p>
<h4>Definisi &amp; notasi</h4><p>Rata-rata sampel memiliki varians Var(Y_bar) = sigma^2 / N sehingga simpangan baku taksiran turun sebanding dengan akar N.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan N_1 dan N_2 lewat rasio SE_1 / SE_2 = sqrt(N_2 / N_1) bila ragam s^2 dianggap tetap.</p>
<h4>Contoh &amp; latihan</h4><p>Jika N = 100 menghasilkan s = 20, maka SE = 20 / sqrt(100) = 2,0. Untuk menurunkan SE menjadi 1,0 (setengahnya), kita butuh N = 400 (empat kali lipat!), bukan 200. Latihan: Berapa ulangan N yang diperlukan untuk menurunkan SE dari 2,0 menjadi 0,5? Kunci: Rasio k = 2,0 / 0,5 = 4, sehingga N = 16 x 100 = 1.600 ulangan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada ketelitian statistik simulasi statis berulangan saling bebas (i.i.d.).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 menuju contoh perbandingan dua ukuran ulangan di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengira menggandakan N dari 100 menjadi 200 otomatis memotong galat simulasi menjadi setengahnya.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membandingkan taksiran peluang muncul sisi angka pada koin seimbang (p = 0,5) saat N = 20 versus N = 500.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung galat baku proporsi SE_p = sqrt(p(1-p)/N) dan mengamati penyempitan selang fluktuasi.</p>
<h4>Poin bahasan</h4><p>SE_p = sqrt(p(1 - p) / N), nilai maksimumnya tercapai saat p = 0,5 yaitu 0,5 / sqrt(N).</p>
<h4>Definisi &amp; notasi</h4><p>Taksiran proporsi biner mengikuti sebaran sampling binomial yang berpusat di p dengan simpangan baku SE_p.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan p_topi = k / N ke dalam rumus SE_p dan bandingkan dua kali jarak SE_p terhadap nilai teoretis.</p>
<h4>Contoh &amp; latihan</h4><p>Pada N = 20 dengan p = 0,5: SE_p = 0,5 / sqrt(20) = 0,1118 (kisaran wajar 28%-72%, sangat lebar!). Pada N = 500: SE_p = 0,5 / sqrt(500) = 0,0224 (kisaran wajar 45,5%-54,5%). Latihan: Hitung SE_p pada N = 100 saat p = 0,5. Kunci: 0,5 / 10 = 0,05 (5 poin persentase).</p>
<h4>Batas Cakupan</h4><p>Contoh biner sederhana agar penyusutan SE terlihat konkret tanpa komputer.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan kewajaran hasil di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menilai akurasi simulasi hanya dari satu kali percobaan kecil N = 10.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi konsistensi hasil simulasi dengan memeriksa konvergensi rata-rata berjalan serta uji simpangan terhadap batas fisik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali apakah galat baku sudah cukup kecil dibanding perbedaan dua skenario yang dibandingkan.</p>
<h4>Poin bahasan</h4><p>Syarat keputusan stabil: |Y_bar_A - Y_bar_B| &gt; 2 x SE_selisih.</p>
<h4>Definisi &amp; notasi</h4><p>Dua kebijakan tidak boleh dinyatakan berbeda bila selisih rata-ratanya masih tertutup oleh derau acak simulasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai setengah lebar selang (half-width h = z * SE) terhadap skala keputusan bisnis (misal Rp5.000).</p>
<h4>Contoh &amp; latihan</h4><p>Misal keuntungan rata-rata Q=2 adalah Rp10.500 (SE = 600) dan Q=3 adalah Rp9.800 (SE = 700). Selisihnya Rp700, tetapi SE_selisih = sqrt(600^2 + 700^2) = 922! Karena 700 &lt; 2(922), N harus ditambah sebelum menyimpulkan. Latihan: Bila Q=2 unggul Rp2.500 dengan SE_selisih = 900, apakah selisihnya sudah melampaui 2 SE? Kunci: Ya, 2.500 &gt; 1.800.</p>
<h4>Batas Cakupan</h4><p>Audit kestabilan perbandingan antar-alternatif.</p>
<h4>Keterkaitan</h4><p>Menuju penarikan kesimpulan ketelitian di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memilih alternatif dengan rata-rata sampel tertinggi tanpa mengecek apakah selisihnya masih kalah oleh SE.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum trade-off antara biaya waktu hitung (jumlah N) dan ketelitian keputusan yang memang diperlukan di lapangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan kapan penambahan N tidak lagi bernilai tambah (diminishing returns).</p>
<h4>Poin bahasan</h4><p>Margin galat relatif = (1,96 x SE) / |Y_bar|.</p>
<h4>Definisi &amp; notasi</h4><p>Memangkas margin galat dari 2% ke 1% menuntut 4 kali waktu komputasi; dari 1% ke 0,1% menuntut 100 kali lipat.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan dulu toleransi galat keputusan (misal plus-minus 2%), baru hitung N minimum.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk menaksir ongkos harian sebesar Rp10.000.000, toleransi plus-minus Rp200.000 (2%) jauh lebih masuk akal daripada memaksa plus-minus Rp1.000 (0,01%) yang membutuhkan jutaan ulangan. Latihan: Bila margin galat relatif masih 8% sedangkan target 2%, berapa kali lipat N perlu ditingkatkan? Kunci: (8 / 2)^2 = 16 kali lipat.</p>
<h4>Batas Cakupan</h4><p>Pertimbangan praktis rekayasa dan bisnis.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan pembangkitan bilangan di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menambah N tanpa batas padahal selisih praktis antar-skenario sudah jauh melampaui batas toleransi.</p>
</details>
<details>
<summary><h3>E. Latihan membangkitkan bilangan</h3></summary>
<p><strong>Catatan:</strong> Melatih pembaca membangkitkan 4 pasang angka acak seragam untuk melihat perbedaan rata-rata sampel kecil vs teoretis 0,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil menghitung rata-rata Y_bar, simpangan baku s, dan galat baku SE dari data mentah U_i.</p>
<h4>Poin bahasan</h4><p>s = sqrt( sum((U_i - U_bar)^2) / (N - 1) ); SE = s / sqrt(N).</p>
<h4>Definisi &amp; notasi</h4><p>Pada U ~ Seragam(0, 1), nilai harapan teoretisnya adalah 0,5 dan simpangan baku teoretisnya 1 / sqrt(12) sekitar 0,2887.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil 4 nilai U_i, hitung U_bar, hitung deviasi kuadrat terhadap U_bar, bagi N - 1 = 3, tarik akar, lalu bagi sqrt(4) = 2.</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan U = [0,18; 0,62; 0,40; 0,88]. Rata-rata U_bar = 2,08 / 4 = 0,52. Jumlah kuadrat deviasi: (-0,34)^2 + (0,10)^2 + (-0,12)^2 + (0,36)^2 = 0,1156 + 0,0100 + 0,0144 + 0,1296 = 0,2696. Maka s = sqrt(0,2696 / 3) = 0,2998 dan SE = 0,2998 / 2 = 0,1499. Latihan: Apakah nilai teoretis 0,50 berada dalam selang U_bar +/- SE? Kunci: Ya, 0,50 berada di [0,3701; 0,6699].</p>
<h4>Batas Cakupan</h4><p>Latihan hitung manual statistik sampel pada 4 titik.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan sebaran hasil di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Membagi jumlah kuadrat deviasi dengan N = 4 alih-alih N - 1 = 3 saat menghitung s sampel.</p>
</details>
<details>
<summary><h3>F. Memeriksa sebaran hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah sebaran rata-rata sampel Y_bar mulai membentuk lonceng simetris sesuai Teorema Limit Pusat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi bentuk sebaran keluaran dari beberapa kelompok ulangan mandiri.</p>
<h4>Poin bahasan</h4><p>Pembagian data menjadi b batch masing-masing m ulangan; analisis rata-rata tiap batch.</p>
<h4>Definisi &amp; notasi</h4><p>Meskipun sebaran satu ulangan Y_i miring (misal eksponensial), rata-rata dari m ulangan (m &gt;= 30) cenderung simetris mendekati normal.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai median dan rata-rata hasil batch: jika keduanya berdekatan, sebaran mulai simetris.</p>
<h4>Contoh &amp; latihan</h4><p>Sebaran waktu tunggu pelanggan sangat miring ke kanan (median jauh di bawah rata-rata), namun rata-rata dari 10 kelompok masing-masing 50 pelanggan akan berkerumun simetris di sekitar rata-rata sejati. Latihan: Mengapa kita tidak boleh langsung menyimpulkan sebaran Y_i bersifat normal hanya karena Y_bar normal? Kunci: Karena Teorema Limit Pusat berlaku pada rata-rata sampel Y_bar, bukan data tunggal Y_i.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 10 menuju penyusunan tabel hasil ulangan di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 menuju tabel hasil ulangan di Bab 11. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Mencampuradukkan simpangan baku data tunggal (s) dengan galat baku rata-rata (SE).</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Tabel hasil ulangan</h2></summary>
<p><strong>Catatan:</strong> Bab 11 membangun struktur tabel pencatatan Monte Carlo standar agar setiap angka acak, hasil konversi, dan rata-rata berjalan dapat diaudit ulang.</p>
<details>
<summary><h3>A. Kolom ulangan</h3></summary>
<p><strong>Catatan:</strong> Merancang kolom identitas ulangan (i = 1, 2, ..., N) dan kolom bilangan acak mentah U_i sebagai jejak audit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan setiap baris memiliki nomor urut unik dan benih acak (seed) terdokumentasi.</p>
<h4>Poin bahasan</h4><p>Indeks i in {1, ..., N}; bilangan acak mentah U_i in [0, 1).</p>
<h4>Definisi &amp; notasi</h4><p>Dokumentasi U_i wajib agar orang lain dapat mereproduksi tepat hasil simulasi yang sama persis (reproducibility).</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan pasangan kolom (i, U_i) berdampingan sebelum melakukan transformasi ke variabel model.</p>
<h4>Contoh &amp; latihan</h4><p>Pada tabel 5 baris: i = 1 (U_1 = 0,14), i = 2 (U_2 = 0,78), i = 3 (U_3 = 0,43), i = 4 (U_4 = 0,91), i = 5 (U_5 = 0,25). Jika ada koreksi biaya pada model, analis tetap memakai U_1 sampai U_5 yang sama (Common Random Numbers). Latihan: Mengapa U_i harus dicatat terpisah dari nilai keluaran Y_i? Kunci: Agar simulasi dapat diulang dan diaudit bila rumus model berubah.</p>
<h4>Batas Cakupan</h4><p>Desain kolom dasar lembar kerja simulasi.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju kolom nilai keluaran di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menghapus kolom bilangan acak U_i sehingga hasil akhir tidak dapat dilacak balik.</p>
</details>
<details>
<summary><h3>B. Kolom nilai</h3></summary>
<p><strong>Catatan:</strong> Mencatat hasil pemetaan U_i menjadi variabel masukan X_i lalu nilai keluaran model Y_i pada tiap baris ulangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memisahkan kolom masukan acak dari kolom keluaran terhitung tanpa menumpuk rumus.</p>
<h4>Poin bahasan</h4><p>Transformasi X_i = F^{-1}(U_i), keluaran Y_i = g(X_i), dan jumlah kumulatif S_i = S_{i-1} + Y_i.</p>
<h4>Definisi &amp; notasi</h4><p>Kolom jumlah kumulatif S_i mempermudah perhitungan rata-rata berjalan tanpa menjumlah ulang dari baris 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi berurutan dari kiri ke kanan: i | U_i | X_i | Y_i | S_i.</p>
<h4>Contoh &amp; latihan</h4><p>Misal permintaan X bernilai 10 (U &lt; 0,5) atau 20 (U &gt;= 0,5), dan keuntungan Y = 5.000 * X. Untuk U_1 = 0,14 -&gt; X_1 = 10 -&gt; Y_1 = 50.000 -&gt; S_1 = 50.000. Untuk U_2 = 0,78 -&gt; X_2 = 20 -&gt; Y_2 = 100.000 -&gt; S_2 = 150.000. Latihan: Bila U_3 = 0,43, berapa X_3, Y_3, dan S_3? Kunci: X_3 = 10, Y_3 = 50.000, S_3 = 200.000.</p>
<h4>Batas Cakupan</h4><p>Alur pengisian kolom nilai yang transparan.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kolom rata-rata berjalan di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menimpa nilai X_i dengan Y_i sehingga pemetaan dari U_i ke X_i tidak bisa diperiksa.</p>
</details>
<details>
<summary><h3>C. Kolom rata-rata berjalan</h3></summary>
<p><strong>Catatan:</strong> Menambahkan kolom rata-rata berjalan (running average) untuk memantau stabilisasi taksiran dari ulangan ke-1 hingga ke-N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung M_i = S_i / i secara berurutan dan membaca kapan grafik mulai mendatar.</p>
<h4>Poin bahasan</h4><p>M_i = (Y_1 + Y_2 + ... + Y_i) / i = S_i / i.</p>
<h4>Definisi &amp; notasi</h4><p>Rata-rata berjalan berfluktuasi tajam pada i kecil lalu semakin tenang seiring bertambahnya i.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi nilai kumulatif S_i dengan nomor baris i; periksa selisih |M_i - M_{i-1}|.</p>
<h4>Contoh &amp; latihan</h4><p>Lanjutan Subbab B: i=1 -&gt; M_1 = 50.000/1 = 50.000; i=2 -&gt; M_2 = 150.000/2 = 75.000; i=3 -&gt; M_3 = 200.000/3 = 66.667. Perubahan lompatan menyusut dari 25.000 menjadi 8.333. Latihan: Jika i=4 menghasilkan Y_4 = 100.000, berapa S_4 dan M_4? Kunci: S_4 = 300.000, M_4 = 300.000 / 4 = 75.000.</p>
<h4>Batas Cakupan</h4><p>Teknik pemantauan konvergensi visual maupun numerik.</p>
<h4>Keterkaitan</h4><p>Menuju contoh pengisian tabel lengkap di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menghitung rata-rata berjalan dengan rumus (M_{i-1} + Y_i) / 2 yang memberi bobot salah.</p>
</details>
<details>
<summary><h3>D. Contoh pengisian</h3></summary>
<p><strong>Catatan:</strong> Menyajikan pengisian lengkap tabel 5 ulangan simulasi permintaan harian beserta pemeriksaan silang baris terakhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengisi seluruh 5 kolom secara konsisten dan memverifikasi bahwa S_5 / 5 sama dengan rata-rata biasa.</p>
<h4>Poin bahasan</h4><p>Uji silang akhir: M_N = (sum_{i=1}^N Y_i) / N.</p>
<h4>Definisi &amp; notasi</h4><p>Satu kesalahan penjumlahan di baris tengah akan merambat ke seluruh baris S_i dan M_i di bawahnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan seluruh kolom Y_i secara terpisah dan cocokkan dengan angka S_N di baris terakhir.</p>
<h4>Contoh &amp; latihan</h4><p>Data lengkap 5 baris (U = 0,14; 0,78; 0,43; 0,91; 0,25): Y = [50.000; 100.000; 50.000; 100.000; 50.000]. Kumulatif S = [50k; 150k; 200k; 300k; 350k]. Rata-rata berjalan M = [50k; 75k; 66,7k; 75k; 70k]. Uji silang: (3 x 50k + 2 x 100k) / 5 = 350k / 5 = 70k (cocok!). Latihan: Berapa proporsi hari dengan Y = 100.000 pada tabel itu? Kunci: 2/5 = 40%.</p>
<h4>Batas Cakupan</h4><p>Verifikasi silang tabel pencatatan manual.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan sebaran hasil di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Lupa melakukan uji silang jumlah kolom Y terhadap sel akhir S_N.</p>
</details>
<details>
<summary><h3>E. Memeriksa sebaran hasil</h3></summary>
<p><strong>Catatan:</strong> Meringkas kolom Y_i menjadi tabel frekuensi kelas dan menghitung nilai minimum, maksimum, serta rentang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat sebaran ekstrem dari hasil ulangan, tidak sekadar nilai rata-rata M_N.</p>
<h4>Poin bahasan</h4><p>Rentang R = Y_maks - Y_min; frekuensi relatif f_k = n_k / N.</p>
<h4>Definisi &amp; notasi</h4><p>Dua simulasi dengan rata-rata identik bisa memiliki rentang risiko yang sangat berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Kelompokkan Y_i ke dalam 3 sampai 5 selang nilai, hitung frekuensi, lalu periksa jumlah total frekuensi = N.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 5 ulangan Subbab D: nilai 50.000 muncul 3 kali (60%) dan 100.000 muncul 2 kali (40%), rentang = 50.000. Jika dibandingkan nilai harapan teoretis (0,5 x 50k + 0,5 x 100k = 75k), selisih M_5 = 70k wajar akibat N kecil. Latihan: Apakah jumlah seluruh frekuensi relatif f_k harus tepat 1,00? Kunci: Ya, 60% + 40% = 100%.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 11 menuju pemilihan jumlah ulangan di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 menuju memilih jumlah ulangan di Bab 12. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Hanya melaporkan satu angka M_N tanpa frekuensi atau rentang minimum-maksimum.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Memilih jumlah ulangan</h2></summary>
<p><strong>Catatan:</strong> Bab 12 mengajarkan rumus penentuan jumlah ulangan minimum N* berdasarkan simpangan baku pilot, tingkat kepercayaan, dan batas galat yang diinginkan.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menjalankan studi pendahuluan (pilot run) sebanyak n_0 = 25 ulangan untuk menaksir simpangan baku s sebelum menetapkan N*.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung N* = ceil((z_{alpha/2} * s / E)^2) dari data pilot.</p>
<h4>Poin bahasan</h4><p>N* &gt;= (z * s / E)^2, dengan z = 1,96 untuk tingkat kepercayaan 95% dan E = toleransi galat maksimum.</p>
<h4>Definisi &amp; notasi</h4><p>Karena simpangan baku populasi sigma belum diketahui, s dari studi pilot dipakai sebagai taksiran awal.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan E, pilih z (1,645 untuk 90%, 1,96 untuk 95%), hitung s dari pilot, lalu kuadratkan (z * s / E) dan bulatkan ke atas.</p>
<h4>Contoh &amp; latihan</h4><p>Pada simulasi waktu produksi proyek, pilot 25 ulangan memberi s = 8 hari. Jika analis ingin kepercayaan 95% (z = 1,96) dan galat maksimum E = 2 hari: N* = (1,96 * 8 / 2)^2 = (7,84)^2 = 61,47, dibulatkan ke atas menjadi 62 ulangan (tambah 37 ulangan baru). Latihan: Jika E diperketat menjadi 1 hari, berapa N*? Kunci: (1,96 * 8 / 1)^2 = 245,86 -&gt; 246 ulangan.</p>
<h4>Batas Cakupan</h4><p>Rumus ukuran sampel dasar pendekatan normal.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju pemeriksaan kecukupan hasil di Subbab B. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Membulatkan N* ke bawah (misal 61,47 menjadi 61) sehingga batas galat E sedikit terlampaui.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa ulang nilai simpangan baku s setelah tambahan ulangan selesai untuk memastikan margin galat akhir benar-benar &lt;= E.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memvalidasi apakah h_akhir = z * s_akhir / sqrt(N_akhir) sudah memenuhi target awal.</p>
<h4>Poin bahasan</h4><p>Syarat berhenti: h_akhir = (t_{N-1; alpha/2} * s_akhir) / sqrt(N_akhir) &lt;= E.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai s dari sampel pilot kecil bisa kebetulan terlalu kecil, sehingga perlu verifikasi ulang di akhir.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ulang s dengan seluruh N data dan cek apakah h_akhir &lt;= E; bila belum, tambah batch baru.</p>
<h4>Contoh &amp; latihan</h4><p>Setelah menambah menjadi N = 62 ulangan, ternyata s_akhir sedikit naik menjadi 8,6 hari. Maka h_akhir = 1,96 * 8,6 / sqrt(62) = 2,14 hari (&gt; 2 hari). Analis perlu menambah ulangan menjadi (1,96 * 8,6 / 2)^2 = 71,04 -&gt; 72 ulangan. Latihan: Berapa ulangan tambahan yang dibutuhkan? Kunci: 72 - 62 = 10 ulangan tambahan.</p>
<h4>Batas Cakupan</h4><p>Prosedur dua tahap (sequential stopping check).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju penarikan kesimpulan di Subbab C. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Berhenti otomatis di N* dari pilot tanpa mengecek ulang h_akhir dengan s yang diperbarui.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menentukan pilihan antara nilai N untuk menaksir rata-rata versus nilai N untuk menaksir peluang ekstrem (ekor sebaran).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali mengapa kejadian langka (p = 0,01) membutuhkan N jauh lebih besar daripada rata-rata biasa.</p>
<h4>Poin bahasan</h4><p>Untuk proporsi langka p, N* = (z / E)^2 * p(1 - p).</p>
<h4>Definisi &amp; notasi</h4><p>Jika kejadian hanya muncul 1% dari waktu, simulasi 100 ulangan mungkin hanya mencatat 0 atau 1 kejadian (sangat tak stabil).</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan E proporsional terhadap p (misal E = 0,002 untuk p = 0,01, bukan E = 0,05).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk menaksir peluang gagal p sekitar 0,02 dengan kepercayaan 95% dan batas galat E = 0,01: N* = (1,96 / 0,01)^2 * (0,02 * 0,98) = 38.416 * 0,0196 = 753 ulangan. Latihan: Bagaimana jika E diperketat ke 0,005? Kunci: 4 kali lipat yaitu 3.012 ulangan.</p>
<h4>Batas Cakupan</h4><p>Ukuran ulangan untuk taksiran risiko ekor.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan keputusan ukuran sampel di Subbab D. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Memakai N = 50 untuk menaksir peluang kerusakan langka sebesar 1%.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mendokumentasikan parameter pemilihan N (s pilot, z, E, N awal, N akhir, h akhir) dalam satu blok catatan metodologi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan bukti transparansi bahwa N tidak dipilih secara sembarang.</p>
<h4>Poin bahasan</h4><p>Format catatan: Pilot n_0 | s_pilot | Target E | Kepercayaan | N_akhir | h_akhir.</p>
<h4>Definisi &amp; notasi</h4><p>Laporan simulasi profesional selalu mencantumkan dasar penentuan jumlah ulangan agar pembaca yakin hasilnya stabil.</p>
<h4>Rumus &amp; prosedur</h4><p>Sajikan keenam komponen dalam ringkasan singkat sebelum tabel hasil utama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh catatan ringkas: Pilot n_0 = 25 menghasilkan s = 8 hari; target galat E = 2 hari pada kepercayaan 95% (z = 1,96); dijalankan total N = 72 ulangan (dengan s_akhir = 8,6 hari dari Bab 12B) dan diperoleh h_akhir = 1,99 hari (memenuhi syarat &lt;= 2 hari). Latihan: Sebutkan 1 informasi yang hilang bila analis hanya menulis 'N = 72 ulangan'! Kunci: Nilai batas galat h_akhir dan tingkat kepercayaannya.</p>
<h4>Batas Cakupan</h4><p>Standar pelaporan jumlah ulangan simulasi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan pembangkitan bilangan di Subbab E. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menulis angka N bulat (misal N = 100) semata karena kebiasaan tanpa menyebut toleransi galat E.</p>
</details>
<details>
<summary><h3>E. Latihan membangkitkan bilangan</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan N* untuk dua kasus: penaksiran rata-rata biaya proyek dan penaksiran peluang keterlambatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil menghitung kuadrat rasio (z * s / E)^2 dan membulatkannya ke atas (fungsi ceil).</p>
<h4>Poin bahasan</h4><p>N* = ceil((z * s / E)^2); untuk proporsi konservatif (p = 0,5), N* = ceil(0,25 * (z / E)^2).</p>
<h4>Definisi &amp; notasi</h4><p>Memakai p = 0,5 selalu menghasilkan batas atas jumlah ulangan yang aman bila proporsi awal belum diketahui.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung terlebih dulu nilai p = 0,5 pada 95% (0,25 * 1,96^2 = 0,9604) lalu bagi E^2.</p>
<h4>Contoh &amp; latihan</h4><p>Bila analis ingin menaksir peluang keterlambatan dengan batas galat E = 0,05 (5%) pada kepercayaan 95% tanpa data pilot: N* = 0,9604 / (0,05)^2 = 384,16 -&gt; 385 ulangan. Latihan: Berapa N* konservatif untuk E = 0,10 (10%) pada kepercayaan 95%? Kunci: 0,9604 / 0,01 = 96,04 -&gt; 97 ulangan.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 12 menuju kesalahan umum Monte Carlo di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 menuju kesalahan umum Monte Carlo di Bab 13. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rumus p = 0,5 padahal nilai p pilot sangat kecil sehingga membuang banyak ulangan, atau sebaliknya.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan umum Monte Carlo</h2></summary>
<p><strong>Catatan:</strong> Bab 13 membedah tiga kekeliruan paling sering terjadi pada simulasi Monte Carlo (bilangan acak berulang, ulangan terlalu sedikit, salah sebaran) serta cara mengoreksinya.</p>
<details>
<summary><h3>A. Memakai bilangan acak berulang</h3></summary>
<p><strong>Catatan:</strong> Mengenali dampak penggunaan ulang deret bilangan acak yang sama di dua variabel berbeda yang seharusnya saling bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi korelasi palsu (spurious correlation) akibat salah menggeser indeks atau seed.</p>
<h4>Poin bahasan</h4><p>Dua variabel bebas X dan Y wajib memakai aliran acak terpisah (U_X dan U_Y saling bebas).</p>
<h4>Definisi &amp; notasi</h4><p>Jika X dan Y memakai U yang sama persis, maka saat X tinggi Y selalu tinggi (korelasi buatan mendekati +1).</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan kolom atau aliran generator (stream) bagi setiap sumber ketidakpastian di dalam model.</p>
<h4>Contoh &amp; latihan</h4><p>Misal biaya bahan X dan biaya tenaga kerja Y seharusnya independen. Jika keduanya mengambil kolom U yang sama, maka saat U = 0,95 keduanya sama-sama maksimum sehingga total biaya tampak sangat ekstrem (ragam tergelembung!). Latihan: Apa dampak memakai U sama untuk pendapatan dan biaya yang saling bebas? Kunci: Korelasi buatan +1 yang membuat ragam laba justru mengecil palsu.</p>
<h4>Batas Cakupan</h4><p>Audit kebebasan aliran bilangan acak.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 menuju kesalahan ukuran ulangan di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menyalin satu kolom bilangan acak yang sama ke dua peubah acak berbeda.</p>
</details>
<details>
<summary><h3>B. Ulangan terlalu sedikit</h3></summary>
<p><strong>Catatan:</strong> Menggambarkan risiko keputusan yang salah arah akibat berhenti terlalu cepat saat N masih kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung seberapa besar fluktuasi acak yang mungkin terjadi saat N = 5 atau N = 10.</p>
<h4>Poin bahasan</h4><p>Lebar selang sebanding dengan 1 / sqrt(N); N = 5 memiliki lebar 4,5 kali lipat dibanding N = 100.</p>
<h4>Definisi &amp; notasi</h4><p>Pada sampel kecil, satu kejadian ekstrem tunggal dapat menggeser rata-rata secara drastis.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan uji ulang dengan benih acak (seed) berbeda: bila kesimpulan berubah, berarti N masih terlalu sedikit.</p>
<h4>Contoh &amp; latihan</h4><p>Pada simulasi permintaan 5 hari, munculnya 2 hari libur beruntun membuat rata-rata turun 35% dari nilai sebenarnya. Bila analis langsung memangkas stok berdasarkan 5 hari tersebut, perusahaan akan mengalami kekurangan barang parah. Latihan: Berapa kali lebih lebar SE pada N = 9 dibanding N = 36? Kunci: sqrt(36 / 9) = 2 kali lebih lebar.</p>
<h4>Batas Cakupan</h4><p>Gejala dan pembuktian kurangnya ulangan.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesalahan sebaran masukan di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menganggap satu simulasi singkat 'sudah cukup representatif' karena grafiknya tampak bagus.</p>
</details>
<details>
<summary><h3>C. Salah sebaran masukan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan prinsip GIGO (Garbage In, Garbage Out) saat distribusi input dipilih tanpa mencocokkan bentuk data nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan dampak memilih sebaran seragam, segitiga, atau normal secara keliru.</p>
<h4>Poin bahasan</h4><p>Ketidakcocokan sebaran: memakai Normal simetris untuk data durasi yang miring ke kanan atau bisa bernilai negatif.</p>
<h4>Definisi &amp; notasi</h4><p>Meski N = 1.000.000 ulangan dijalankan dengan sempurna, salah sebaran input tetap menghasilkan bias sistematis besar.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa batas bawah fisik (misal waktu &gt;= 0), kemiringan data, dan nilai ekstrem sebelum menetapkan distribusi.</p>
<h4>Contoh &amp; latihan</h4><p>Memodelkan waktu tunggu dokter (umumnya 5-60 menit, rata-rata 20, simpangan baku 15) dengan Normal(20, 15) akan menghasilkan sekitar 9% nilai waktu tunggu NEGATIF! Padahal waktu tunggu tidak mungkin negatif. Latihan: Sebaran apa yang lebih tepat menjaga batas bawah &gt;= 0 dan miring kanan? Kunci: Eksponensial, Weibull, Gamma, atau Lognormal.</p>
<h4>Batas Cakupan</h4><p>Validitas pemodelan distribusi masukan.</p>
<h4>Keterkaitan</h4><p>Menuju prosedur perbaikan kesalahan di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Selalu memakai distribusi Normal atau Seragam tanpa memeriksa batas fisik dan kemiringan data.</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Menyusun daftar periksa perbaikan praktis untuk ketiga kesalahan utama sebelum hasil simulasi dipresentasikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memasangkan setiap gejala kesalahan dengan satu tindakan koreksi konkret.</p>
<h4>Poin bahasan</h4><p>Ceklis 3 titik: (1) stream acak terpisah, (2) h_akhir &lt;= E, (3) uji kesesuaian distribusi (fit check).</p>
<h4>Definisi &amp; notasi</h4><p>Memperbaiki struktur aliran acak dan distribusi input harus didahulukan sebelum memperbesar N.</p>
<h4>Rumus &amp; prosedur</h4><p>Perbaiki dari hulu ke hilir: distribusi -&gt; aliran acak -&gt; uji pilot &amp; N* -&gt; validasi keluaran.</p>
<h4>Contoh &amp; latihan</h4><p>Jika model menghasilkan biaya negatif atau ragam terlampau tinggi: (1) cek apakah ada salah pakai Normal (potong atau ganti distribusi), (2) cek apakah dua peubah memakai U sama (pisahkan stream), (3) baru naikkan N untuk mempersempit h. Latihan: Mengapa menaikkan N dari 100 ke 10.000 tidak bisa memperbaiki kesalahan distribusi input? Kunci: Karena ia hanya membuat hasil makin presisi di sekitar angka yang bias.</p>
<h4>Batas Cakupan</h4><p>SOP koreksi model Monte Carlo.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan pembangkitan bilangan di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menutupi kesalahan model dengan terus menambah jumlah ulangan N.</p>
</details>
<details>
<summary><h3>E. Latihan membangkitkan bilangan</h3></summary>
<p><strong>Catatan:</strong> Melatih pembangkitan dua aliran bilangan acak berbeda menggunakan dua nilai benih (seed) terpisah untuk simulasi dua peubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai generator kongruensial linear (LCG) sederhana untuk menjaga independensi dua aliran.</p>
<h4>Poin bahasan</h4><p>X_{n+1} = (a * X_n + c) mod m; U_n = X_n / m.</p>
<h4>Definisi &amp; notasi</h4><p>Memulai dari seed berbeda yang berjauhan menjaga kedua aliran tidak bertumpang tindih pada N kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 3 langkah berurutan untuk Stream 1 (X_0 = 1) dan Stream 2 (X_0 = 7) dengan a=5, c=1, m=16.</p>
<h4>Contoh &amp; latihan</h4><p>Stream 1 (X_0=1): X_1 = (5*1+1) mod 16 = 6 (U=0,375); X_2 = 15 (U=0,938); X_3 = 12 (U=0,750). Stream 2 (X_0=7): X_1 = (5*7+1) mod 16 = 4 (U=0,250); X_2 = 5 (U=0,313); X_3 = 10 (U=0,625). Kedua aliran tidak bertumpang tindih pada tiga langkah awal! Latihan: Mengapa m = 16 terlalu kecil untuk simulasi nyata? Kunci: Karena periodenya maksimal hanya 16 sehingga angka cepat berulang.</p>
<h4>Batas Cakupan</h4><p>Demonstrasi konkret keterbatasan periode LCG kecil.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan sebaran hasil di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memilih parameter modulus m kecil pada generator kongruensial untuk simulasi ratusan ulangan.</p>
</details>
<details>
<summary><h3>F. Memeriksa sebaran hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji secara cepat apakah sebaran bilangan acak U yang dipakai sudah merata di [0, 1) lewat uji frekuensi 4 kuartil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi penumpukan angka acak di satu selang sebelum dipakai pada model utama.</p>
<h4>Poin bahasan</h4><p>Kuartil: Q1=[0; 0,25), Q2=[0,25; 0,50), Q3=[0,50; 0,75), Q4=[0,75; 1,00); frekuensi harapan = N / 4.</p>
<h4>Definisi &amp; notasi</h4><p>Deret acak semu yang sehat menyebar hampir seimbang di keempat kuartil tanpa celah kosong besar.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung jumlah U_i di masing-masing dari 4 kuartil dan bandingkan terhadap N / 4.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 20 bilangan acak, frekuensi harapan tiap kuartil adalah 5. Jika pengamatan menghasilkan [12, 4, 2, 2], jelas pembangkit bilangan bias ke angka kecil dan tidak layak dipakai. Latihan: Untuk N = 40, berapa frekuensi harapan ideal di tiap kuartil? Kunci: 40 / 4 = 10 angka per kuartil.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 13 menuju latihan bilangan acak semu di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 menuju latihan bilangan acak semu di Bab 14. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menggunakan deret angka acak hasil buatan sendiri tanpa mengecek keseragaman kuartilnya.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan bilangan acak semu</h2></summary>
<p><strong>Catatan:</strong> Bab 14 menyajikan paket latihan terstruktur membangkitkan bilangan acak semu dengan LCG, memetakannya ke sebaran seragam kontinu [a, b], serta pembahasan lengkap.</p>
<details>
<summary><h3>A. Soal deret</h3></summary>
<p><strong>Catatan:</strong> Kumpulan soal menghitung deret bilangan bulat X_i dan nilai U_i menggunakan metode kongruensial linear (LCG).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan iterasi modulo secara teliti hingga lima suku berurutan.</p>
<h4>Poin bahasan</h4><p>X_{i+1} = (a * X_i + c) mod m; U_{i+1} = X_{i+1} / m.</p>
<h4>Definisi &amp; notasi</h4><p>Kunci LCG terletak pada pengambilan sisa bagi (modulo m) di setiap langkah sebelum dipakai lagi.</p>
<h4>Rumus &amp; prosedur</h4><p>Kerjakan tabel: i | a*X_{i-1}+c | X_i (mod m) | U_i.</p>
<h4>Contoh &amp; latihan</h4><p>Soal: Dengan a = 3, c = 5, m = 10, dan seed X_0 = 2, bangkitkan 4 bilangan U_1 sampai U_4. Langkah pertama: 3(2)+5 = 11 -&gt; X_1 = 1 -&gt; U_1 = 0,1. Latihan: Lanjutkan hingga X_4 dan U_4! Kunci: X_2 = (3*1+5) mod 10 = 8 (0,8); X_3 = 9 (0,9); X_4 = 2 (0,2, kembali ke seed!).</p>
<h4>Batas Cakupan</h4><p>Latihan dasar mekanisme LCG.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 menuju soal pembangkitan seragam kontinu di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menulis nilai pembagian X_i / (m-1) secara tidak konsisten saat membandingkan rumus standar X_i / m.</p>
</details>
<details>
<summary><h3>B. Soal pembangkitan seragam</h3></summary>
<p><strong>Catatan:</strong> Latihan memetakan bilangan acak standar U ~ Seragam(0, 1) ke selang kontinu sembarang [a, b].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengubah U menjadi nilai waktu, suhu, atau biaya pada rentang [a, b].</p>
<h4>Poin bahasan</h4><p>X = a + (b - a) * U.</p>
<h4>Definisi &amp; notasi</h4><p>Saat U = 0, X = a (batas bawah); saat U = 1, X = b (batas atas); nilai tengah U = 0,5 memberi (a + b) / 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rentang (b - a), kalikan dengan U, lalu tambahkan batas bawah a.</p>
<h4>Contoh &amp; latihan</h4><p>Soal: Waktu antar-kedatangan truk menyebar Seragam[12, 28] menit. Jika U = 0,25 dan U = 0,75, berapa waktu yang dihasilkan? Rentang = 16 menit. Untuk U = 0,25: X = 12 + 16(0,25) = 16 menit. Latihan: Hitung X untuk U = 0,75 dan U = 0,50! Kunci: 12 + 12 = 24 menit dan 12 + 8 = 20 menit.</p>
<h4>Batas Cakupan</h4><p>Pemetaan linear ke sebaran seragam umum.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan batas bawah a sehingga hasil jatuh di [0, b-a].</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Soal terpadu: bangkitkan U dari LCG lalu langsung petakan menjadi variabel diskret dan kontinu sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merangkai generator acak dengan dua jenis aturan pemetaan dalam satu alur kerja.</p>
<h4>Poin bahasan</h4><p>X_LCG -&gt; U_i -&gt; (diskret via CDF atau kontinu via a + (b-a)U).</p>
<h4>Definisi &amp; notasi</h4><p>Menggabungkan LCG dan transformasi mensimulasikan alur kerja utuh dari bibit angka hingga angka simulasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan kolom U terlebih dulu sebelum melakukan konversi ke masing-masing variabel model.</p>
<h4>Contoh &amp; latihan</h4><p>Soal: Gunakan a = 5, c = 1, m = 16, X_0 = 4 untuk membangkitkan U_1 dan U_2. Petakan U_1 ke Seragam[10, 30] dan U_2 ke hasil koin (Angka jika U &lt; 0,5; Gambar jika &gt;= 0,5). Latihan: Tulis nilai X_1, U_1, X_2, U_2 dan hasil pemetaannya! Kunci: X_1 = 5 (U_1=0,3125 -&gt; 16,25); X_2 = 10 (U_2=0,625 -&gt; Gambar).</p>
<h4>Batas Cakupan</h4><p>Integrasi LCG dan pemetaan variabel.</p>
<h4>Keterkaitan</h4><p>Menuju pembahasan lengkap di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memakai nilai bulat X_i mentah langsung ke rumus a + (b-a)X_i tanpa membagi modulus m.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Pembahasan langkah demi langkah dan daftar periksa verifikasi setiap angka hasil latihan Subbab A sampai C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melacak sumber perbedaan bila angkanya meleset dari kunci.</p>
<h4>Poin bahasan</h4><p>Uji batas rentang: 0 &lt;= U_i &lt; 1 dan a &lt;= X_i &lt;= b.</p>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan cepat batas atas dan bawah menangkap 90% kekeliruan aritmetika pemetaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa: (1) apakah X_i &lt; m; (2) apakah 0 &lt;= U_i &lt; 1; (3) apakah nilai akhir berada di [a, b].</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab A, X_4 = 2 sama dengan seed X_0 = 2 sehingga periode generator hanya 4. Pada Subbab C, U_1 = 0,3125 memberi 10 + 20(0,3125) = 16,25 (sah di antara 10 dan 30). Latihan: Mengapa X_4 kembali ke 2 pada Subbab A? Kunci: Karena m = 10, a = 3 tidak memenuhi syarat Hull-Dobell (a - 1 = 2 tidak habis dibagi 5).</p>
<h4>Batas Cakupan</h4><p>Verifikasi matematis dan diagnostik kesalahan.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan sebaran hasil di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Hanya mencocokkan angka akhir tanpa menguji alasan mengapa suatu deret berulang cepat.</p>
</details>
<details>
<summary><h3>E. Memeriksa sebaran hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah deret hasil latihan cenderung berkumpul atau terdistribusi merata di kedua paruh selang [0, 0,5) dan [0,5, 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melakukan uji paruh sederhana (above/below 0,5) untuk deret pendek.</p>
<h4>Poin bahasan</h4><p>Paruh bawah: U &lt; 0,5; paruh atas: U &gt;= 0,5.</p>
<h4>Definisi &amp; notasi</h4><p>Pada deret seragam yang baik, jumlah titik di kedua paruh seharusnya mendekati N / 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai setiap U sebagai B (bawah) atau A (atas), hitung total B dan A, lalu evaluasi keseimbangannya.</p>
<h4>Contoh &amp; latihan</h4><p>Dari Subbab A (U = 0,1; 0,8; 0,9; 0,2): terdapat 2 nilai B (0,1; 0,2) dan 2 nilai A (0,8; 0,9), yaitu seimbang 50%-50%. Latihan: Cek keseimbangan B/A pada deret [0,12; 0,18; 0,25; 0,41; 0,89]. Kunci: 4 nilai B dan 1 nilai A (sangat condong ke bawah).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 14 menuju latihan menaksir peluang di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 menuju latihan menaksir peluang di Bab 15. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Langsung menyimpulkan suatu generator 'cacat' hanya karena sampel N = 4 kebetulan memberi 3 B dan 1 A.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Latihan menaksir peluang</h2></summary>
<p><strong>Catatan:</strong> Bab 15 melatih pembaca menaksir peluang kejadian diskret, permintaan harian, dan kasus gabungan menggunakan tabel bilangan acak serta membandingkannya dengan peluang eksak.</p>
<details>
<summary><h3>A. Soal lemparan</h3></summary>
<p><strong>Catatan:</strong> Latihan mensimulasikan 10 lemparan koin tidak seimbang (peluang Angka 0,6 dan Gambar 0,4) memakai deret U.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan selang [0; 0,6) -&gt; Angka dan [0,6; 1) -&gt; Gambar serta menaksir peluang.</p>
<h4>Poin bahasan</h4><p>p_topi = jumlah kemunculan kejadian / N.</p>
<h4>Definisi &amp; notasi</h4><p>Semakin tepat batas selang CDF diterapkan, semakin tidak bias taksiran peluang p_topi.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan selang CDF dari probabilitas kumulatif, klasifikasikan tiap U, lalu bagi jumlah sukses dengan N.</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan 10 nilai U: [0,12; 0,74; 0,35; 0,62; 0,08; 0,55; 0,81; 0,47; 0,29; 0,93]. Nilai &lt; 0,6 ada 6 buah (0,12; 0,35; 0,08; 0,55; 0,47; 0,29). Maka p_topi = 6/10 = 0,60 (kebetulan tepat sama dengan teoretis!). Latihan: Jika ambang berubah menjadi P(Angka) = 0,3, berapa p_topi dari deret yang sama? Kunci: 3 buah (&lt; 0,3: 0,12; 0,08; 0,29), jadi p_topi = 0,30.</p>
<h4>Batas Cakupan</h4><p>Latihan pemetaan biner tidak simetris.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 menuju soal permintaan harian di Subbab B. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Memakai ambang 0,5 padahal koin dinyatakan tidak seimbang 0,6 / 0,4.</p>
</details>
<details>
<summary><h3>B. Soal permintaan harian</h3></summary>
<p><strong>Catatan:</strong> Latihan menaksir peluang permintaan harian &gt;= 3 unit berdasarkan distribusi empiris 4 kategori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun CDF kumulatif dan menghitung proporsi kejadian gabungan.</p>
<h4>Poin bahasan</h4><p>Tabel CDF: 0 (0,10), 1 (0,25), 2 (0,35), 3 (0,20), 4 (0,10) -&gt; kumulatif: 0,10; 0,35; 0,70; 0,90; 1,00.</p>
<h4>Definisi &amp; notasi</h4><p>Peluang gabungan P(D &gt;= 3) sama dengan selisih 1 - F(2) = 0,30 secara teoretis.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan U terhadap batas kumulatif; hitung berapa banyak ulangan menghasilkan D = 3 atau D = 4.</p>
<h4>Contoh &amp; latihan</h4><p>Gunakan 10 nilai U Subbab A: D yang dihasilkan adalah [1; 3; 2; 2; 0; 2; 3; 2; 1; 4]. Kejadian D &gt;= 3 muncul 3 kali (U=0,74-&gt;3; 0,81-&gt;3; 0,93-&gt;4), maka p_topi = 3/10 = 0,30. Latihan: Berapa rata-rata permintaan harian dari 10 ulangan itu? Kunci: (1+3+2+2+0+2+3+2+1+4) / 10 = 20/10 = 2,0 unit (teoretisnya 1,95).</p>
<h4>Batas Cakupan</h4><p>Pemetaan kategori jamak ke estimasi peluang gabungan.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Salah menaruh batas D = 2 pada [0,35; 0,70) padahal peluang D=2 hanya 0,35 (sehingga 0,35+0,35=0,70).</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Latihan menaksir peluang dua kejadian terjadi bersamaan (misal permintaan &gt;= 3 DAN pasokan &lt; 3 -&gt; kehabisan stok).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi kejadian majemuk dengan menyandingkan dua aliran acak.</p>
<h4>Poin bahasan</h4><p>Kejadian stockout: D_i &gt; Q_i; indikator I_i = 1 jika D_i &gt; Q_i, 0 selainnya.</p>
<h4>Definisi &amp; notasi</h4><p>Peluang kehabisan stok ditaksir dari rata-rata peubah indikator I_i selama N hari.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai setiap hari dengan angka 1 jika permintaan melampaui pasokan, jumlahkan, lalu bagi N.</p>
<h4>Contoh &amp; latihan</h4><p>Misal pasokan tetap Q = 2 unit/hari. Dari 10 hari Subbab B (D = 1,3,2,2,0,2,3,2,1,4), hari dengan D &gt; 2 terjadi 3 kali (hari ke-2, 7, dan 10). Peluang stockout = 3/10 = 30%. Latihan: Jika pasokan dinaikkan menjadi Q = 3, berapa peluang stockout? Kunci: Hanya hari ke-10 (D=4), jadi 1/10 = 10%.</p>
<h4>Batas Cakupan</h4><p>Estimasi peluang kejadian bersyarat/majemuk.</p>
<h4>Keterkaitan</h4><p>Menuju pembahasan lengkap di Subbab D. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menghitung stockout sebagai D &gt;= Q alih-alih D &gt; Q (saat D = Q semua pembeli masih terlayani).</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Menyajikan tabel kunci perbandingan antara taksiran simulasi N = 10 dengan peluang teoretis eksak beserta selisih galatnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menafsirkan galat sampling tanpa menganggap selisih kecil sebagai kesalahan hitung.</p>
<h4>Poin bahasan</h4><p>Galat mutlak = |p_topi - p_teoretis|.</p>
<h4>Definisi &amp; notasi</h4><p>Selisih kecil antara p_topi dan p_teoretis selalu wajar pada N terbatas selama berada dalam kisaran 2 SE_p.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan |p_topi - p_teoretis| terhadap 2 * sqrt(p(1-p)/N).</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab B, teoretis P(D &gt;= 3) = 0,30, SE_p(N=10) = sqrt(0,3*0,7/10) = 0,145. Taksiran di antara 0,01 sampai 0,59 masih tergolong normal pada N = 10! Latihan: Mengapa taksiran kita kebetulan persis 0,30? Kunci: Karena kebetulan sampling pada N = 10; deret acak lain bisa memberi 0,20 atau 0,40.</p>
<h4>Batas Cakupan</h4><p>Evaluasi perbandingan simulasi vs analitik.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab E. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengubah-ubah angka acak supaya taksiran p_topi tampak persis sama dengan nilai teoretis.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun ringkasan pelaporan peluang lengkap dengan pembilang, penyebut, persen, dan galat baku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan taksiran peluang yang jujur beserta ketidakpastiannya.</p>
<h4>Poin bahasan</h4><p>Format: Kejadian A | k/N | p_topi (%) | SE_p (%).</p>
<h4>Definisi &amp; notasi</h4><p>Mencantumkan pecahan k/N mencegah pembaca salah mengira 30% berasal dari 300/1000 padahal hanya 3/10.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu tulis jumlah kejadian k dan total ulangan N di samping persentase akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan Subbab C (Q=2): Kehabisan stok = 3/10 (30,0%, SE = 14,5%). Ringkasan Q=3: Kehabisan stok = 1/10 (10,0%, SE = 9,5%). Latihan: Mana yang lebih informatif: menulis 'peluang gagal 10%' atau '1/10 (10%, SE 9,5%)'? Kunci: Pilihan kedua karena langsung menunjukkan ukuran sampel kecil.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 15 menuju soal cerita permintaan barang di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 menuju soal cerita permintaan barang di Bab 16. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menyajikan persentase taksiran peluang tanpa menyertakan ukuran sampel N.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Soal cerita menaksir permintaan barang</h2></summary>
<p><strong>Catatan:</strong> Bab 16 menerapkan Monte Carlo pada soal cerita ritel: menaksir rata-rata permintaan harian dan keuntungan bersih satu minggu untuk keputusan pemesanan stok.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Mengekstrak data frekuensi penjualan 50 hari terakhir menjadi distribusi peluang dan CDF kumulatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi bahwa jumlah frekuensi sama dengan total hari dan jumlah peluang sama dengan 1.</p>
<h4>Poin bahasan</h4><p>P(D = d) = frekuensi(d) / Total Hari.</p>
<h4>Definisi &amp; notasi</h4><p>Data historis 50 hari adalah fondasi empiris sebelum simulasi Monte Carlo dijalankan.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat tabel kolom: Permintaan | Frekuensi | Peluang | Kumulatif | Selang Bilangan Acak.</p>
<h4>Contoh &amp; latihan</h4><p>Toko roti mencatat 50 hari: 10 loyang (5 hari, 0,10), 20 loyang (15 hari, 0,30), 30 loyang (20 hari, 0,40), 40 loyang (10 hari, 0,20). Total = 50 hari (1,00). Selang: 10 [0;0,10), 20 [0,10;0,40), 30 [0,40;0,80), 40 [0,80;1,00). Latihan: Berapa nilai rata-rata permintaan historis tersebut? Kunci: 10(0,1)+20(0,3)+30(0,4)+40(0,2) = 27 loyang/hari.</p>
<h4>Batas Cakupan</h4><p>Pemodelan distribusi empiris dari data penjualan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 menuju pelaksanaan simulasi di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memulai simulasi padahal total frekuensi tidak sama dengan jumlah hari yang tercatat.</p>
</details>
<details>
<summary><h3>B. Mensimulasikan</h3></summary>
<p><strong>Catatan:</strong> Menjalankan simulasi 7 hari (1 minggu) untuk menghitung permintaan, penjualan aktual, sisa roti, dan laba harian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung terjual = min(D, Q) dan sisa = max(Q - D, 0) untuk kebijakan stok Q = 30 loyang.</p>
<h4>Poin bahasan</h4><p>Laba = (Harga Jual * min(D, Q)) - (Biaya Produksi * Q) + (Harga Sisa * max(Q - D, 0)).</p>
<h4>Definisi &amp; notasi</h4><p>Jika biaya Rp20.000, harga jual Rp35.000, dan roti sisa tidak bernilai (Rp0), stok Q = 30 berbiaya tetap Rp600.000/hari.</p>
<h4>Rumus &amp; prosedur</h4><p>Petakan 7 nilai U ke D, hitung unit terjual, omzet, lalu kurangi biaya tetap Rp600.000.</p>
<h4>Contoh &amp; latihan</h4><p>U 7 hari: [0,15; 0,52; 0,88; 0,33; 0,64; 0,07; 0,91] -&gt; D = [20; 30; 40; 20; 30; 10; 40]. Dengan Q = 30, unit terjual = [20; 30; 30; 20; 30; 10; 30] (total 170 loyang). Omzet = 170 x Rp35.000 = Rp5.950.000. Biaya = 7 x Rp600.000 = Rp4.200.000. Laba mingguan = Rp1.750.000. Latihan: Berapa loyang permintaan yang hilang (lost sales) pada 2 hari dengan D = 40? Kunci: 2 x 10 = 20 loyang.</p>
<h4>Batas Cakupan</h4><p>Simulasi arus kas harian kebijakan stok.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju penarikan kesimpulan di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menghitung unit terjual sebesar D = 40 padahal stok di etalase hanya Q = 30.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menafsirkan kinerja kebijakan Q = 30 dibandingkan rata-rata permintaan dan biaya kehilangan pelanggan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan keuntungan rata-rata per hari simulasi dengan patokan teoretis.</p>
<h4>Poin bahasan</h4><p>Laba rata-rata harian = Total Laba / 7; Tingkat layanan = Total Terjual / Total Permintaan.</p>
<h4>Definisi &amp; notasi</h4><p>Pada kebijakan Q = 30, keuntungan maksimum dibatasi 30 x Rp15.000 = Rp450.000/hari.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata harian, rasio hari merugi, dan tingkat pemenuhan permintaan (fill rate).</p>
<h4>Contoh &amp; latihan</h4><p>Total permintaan 7 hari = 190 loyang, terjual 170 loyang -&gt; Fill rate = 170/190 = 89,5%. Laba rata-rata = Rp1.750.000 / 7 = Rp250.000/hari. Hari ke-6 (D=10) mencatat rugi Rp250.000! Latihan: Berapa laba pada hari penuh terjual (D = 30)? Kunci: 30(35k) - 600k = Rp450.000.</p>
<h4>Batas Cakupan</h4><p>Analisis metrik keuangan dan layanan pelanggan.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan keabsahan perhitungan di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melupakan kerugian hari sepi (D=10) karena hanya melihat total laba positif di akhir minggu.</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Memeriksa keseimbangan massa stok dan neraca kas: Terjual + Hilang = Permintaan, serta Terjual + Sisa = Total Stok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi salah ketik kolom penjualan atau stok sisa dalam hitungan detik.</p>
<h4>Poin bahasan</h4><p>Total Stok (7 x Q) = Total Terjual + Total Sisa; Total Permintaan = Total Terjual + Lost Sales.</p>
<h4>Definisi &amp; notasi</h4><p>Identitas akuntansi inventori wajib selalu tepat nol selisihnya di setiap akhir simulasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan kolom terjual, sisa, dan lost sales lalu cocokkan terhadap stok 210 dan permintaan 190.</p>
<h4>Contoh &amp; latihan</h4><p>Stok 7 hari = 7 x 30 = 210 loyang. Total Terjual = 170; Total Sisa = 10 + 0 + 0 + 10 + 0 + 20 + 0 = 40. Cek: 170 + 40 = 210 (cocok!). Cek permintaan: 170 + 20 = 190 (cocok!). Latihan: Jika ada salah hitung terjual 180 dan sisa 40, apa yang langsung terlihat? Kunci: 180 + 40 = 220 tidak sama dengan 210.</p>
<h4>Batas Cakupan</h4><p>Audit neraca inventori simulasi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan pembangkitan bilangan di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Tidak menjalankan cek keseimbangan stok sebelum melaporkan angka laba.</p>
</details>
<details>
<summary><h3>E. Latihan membangkitkan bilangan</h3></summary>
<p><strong>Catatan:</strong> Melatih pengujian kebijakan pembanding Q = 20 loyang menggunakan tepat 7 nilai U yang sama (Common Random Numbers).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan Q = 20 vs Q = 30 secara adil tanpa gangguan variasi acak baru.</p>
<h4>Poin bahasan</h4><p>Biaya Q = 20 adalah Rp400.000/hari (7 hari = Rp2.800.000).</p>
<h4>Definisi &amp; notasi</h4><p>Memakai deret U yang sama mengurangi ragam selisih laba antar-kebijakan secara drastis.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ulang unit terjual min(D, 20) pada D = [20; 30; 40; 20; 30; 10; 40].</p>
<h4>Contoh &amp; latihan</h4><p>Dengan Q = 20, terjual = [20; 20; 20; 20; 20; 10; 20] = 130 loyang. Omzet = 130 x 35k = Rp4.550.000. Laba mingguan = Rp4.550.000 - Rp2.800.000 = Rp1.750.000! Latihan: Mengapa Q = 30 dan Q = 20 memberi laba sama persis di minggu ini meski fill rate Q=20 jauh lebih rendah? Kunci: Karena biaya bahan Q=30 lebih tinggi Rp1.400.000 sementara tambahan penjualan hanya 40 x 35k = Rp1.400.000 (impas!).</p>
<h4>Batas Cakupan</h4><p>Perbandingan adil dengan Common Random Numbers.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan sebaran hasil di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menggunakan deret acak berbeda untuk Q = 20 dan Q = 30 saat ukuran ulangan kecil.</p>
</details>
<details>
<summary><h3>F. Memeriksa sebaran hasil</h3></summary>
<p><strong>Catatan:</strong> Membandingkan profil risiko kerugian harian antara Q = 20 dan Q = 30 pada 7 hari simulasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat bahwa Q = 20 jauh lebih jarang rugi dibanding Q = 30 meski rata-rata labanya sama.</p>
<h4>Poin bahasan</h4><p>Hitung laba minimum harian dan frekuensi hari rugi.</p>
<h4>Definisi &amp; notasi</h4><p>Pengambil keputusan menghindari kerugian besar sering memilih kebijakan dengan laba terburuk yang lebih aman.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan hari terburuk (D = 10) untuk kedua kebijakan Q.</p>
<h4>Contoh &amp; latihan</h4><p>Pada hari sepi D = 10: Q = 20 rugi 10(35k) - 400k = -Rp50.000; Q = 30 rugi 10(35k) - 600k = -Rp250.000 (lima kali lipat!). Sebaliknya, pada hari ramai Q = 30 mencetak Rp450.000 vs Q = 20 hanya Rp300.000. Latihan: Kebijakan mana yang dipilih pemilik bermodal tipis yang takut rugi harian? Kunci: Q = 20 karena risiko rugi harian hanya -Rp50.000.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 16 menuju penaksiran selang hasil di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 menuju menaksir selang hasil di Bab 17. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Memilih kebijakan stok hanya dari angka laba rata-rata tanpa melihat besarnya kerugian di hari terburuk.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Menaksir selang hasil</h2></summary>
<p><strong>Catatan:</strong> Bab 17 menjelaskan cara membangun selang kepercayaan (confidence interval) dan selang persentil risiko (misal P5-P95) agar hasil simulasi tidak dilaporkan sebagai satu angka kaku.</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Membedakan dua jenis selang penting: selang kepercayaan rata-rata (uncertainty of mean) versus selang persentil hasil (inherent variability).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan keduanya secara konseptual maupun numerik.</p>
<h4>Poin bahasan</h4><p>CI 95% rata-rata: Y_bar +/- 1,96 * (s / sqrt(N)). Selang P5-P95: rentang 90% hasil individu Y_i.</p>
<h4>Definisi &amp; notasi</h4><p>Saat N naik, CI rata-rata menyempit menuju nol, tetapi selang P5-P95 tetap lebar sesuai ragam asli sistem.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan dulu apakah pertanyaan menanyakan 'berapa rata-ratanya?' atau 'seberapa ekstrem satu proyek bisa terjadi?'.</p>
<h4>Contoh &amp; latihan</h4><p>Dari N = 100 proyek dengan rata-rata biaya Rp120 juta dan s = Rp15 juta: CI 95% rata-rata adalah 120 +/- 1,96(1,5) = [117,1; 122,9] juta. Sementara kisaran P5-P95 biaya satu proyek adalah sekitar 120 +/- 1,645(15) = [95,3; 144,7] juta! Latihan: Jika N diperbesar ke 10.000, selang mana yang akan menyusut mendekati 120? Kunci: CI 95% rata-rata (jadi [119,7; 120,3]), bukan selang P5-P95.</p>
<h4>Batas Cakupan</h4><p>Distingsi fundamental dua jenis interval simulasi.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 menuju pemeriksaan kewajaran selang di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menggunakan CI 95% rata-rata sebagai cadangan risiko anggaran untuk satu proyek tunggal.</p>
</details>
<details>
<summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Catatan:</strong> Menguji apakah batas bawah dan batas atas selang berada dalam rentang fisik yang mungkin (misal biaya &gt; 0, peluang di [0, 1]).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghindari batas selang tak masuk akal akibat aproksimasi normal pada N kecil atau data miring.</p>
<h4>Poin bahasan</h4><p>Batas fisik: L &gt;= batas_bawah_domain; U &lt;= batas_atas_domain.</p>
<h4>Definisi &amp; notasi</h4><p>Aproksimasi simetris Y_bar +/- z * SE dapat menembus 0 atau 100% pada proporsi ekstrem.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan persentil empiris langsung dari urutan data Y_(1) &lt;= ... &lt;= Y_(N) bila distribusi sangat miring.</p>
<h4>Contoh &amp; latihan</h4><p>Jika taksiran peluang gagal adalah p = 0,04 dengan N = 25, SE = 0,039. Rumus normal memberi 0,04 +/- 1,96(0,039) = [-0,037; +0,117]. Batas bawah negatif -3,7% tidak masuk akal! Latihan: Berapa nilai pemangkasan fisik yang wajar? Kunci: Batas bawah dipotong minimal 0% (atau pakai selang Wilson/binomial).</p>
<h4>Batas Cakupan</h4><p>Uji batas fisik pada selang kepercayaan.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju penarikan kesimpulan di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Melaporkan selang peluang negatif kepada pemangku kepentingan tanpa penjelasan.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan keputusan manajerial dengan memakai dua batas risiko sekaligus: rata-rata harapan dan cadangan kontingensi P90/P95.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menetapkan angka anggaran aman (misal P85 atau P90) alih-alih rata-rata 50-50.</p>
<h4>Poin bahasan</h4><p>Peluang melebihi anggaran P90 adalah 10%; memakai rata-rata simetris berarti risiko meleset sekitar 50%.</p>
<h4>Definisi &amp; notasi</h4><p>Manajemen proyek umumnya menambahkan cadangan kontingensi sebesar selisih (P90 - Rata-rata).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan angka anggaran yang tersedia terhadap persentil hasil simulasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh proyek Subbab A (mean 120 jt, s 15 jt, normal): menetapkan anggaran Rp120 juta berarti peluang overbudget 50%! Agar peluang aman mencapai 90% (z = 1,28), anggaran perlu Rp120 + 1,28(15) = Rp139,2 juta (kontingensi Rp19,2 juta). Latihan: Berapa cadangan kontingensi agar aman 95% (z = 1,645)? Kunci: 1,645 x 15 = Rp24,7 juta (total Rp144,7 juta).</p>
<h4>Batas Cakupan</h4><p>Aplikasi selang persentil ke cadangan anggaran.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan selang hasil di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengajukan biaya rata-rata simulasi sebagai anggaran total tanpa menyebutkan 50% peluang pembengkakan.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyajikan selang hasil secara ringkas dan transparan: Estimasi Titik | CI 95% Rata-rata | Rentang P5-P95 | Tingkat Aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merangkum tabel persentil sehingga eksekutif mudah mengambil keputusan.</p>
<h4>Poin bahasan</h4><p>Kolom: Metrik | Mean | SE | CI 95% | P10 | P50 | P90.</p>
<h4>Definisi &amp; notasi</h4><p>Menampilkan P10, P50, dan P90 memperlihatkan langsung apakah sebaran hasil condong ke kiri atau ke kanan.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan N nilai hasil dari terkecil ke terbesar, lalu baca indeks ke-0,10*N, 0,50*N, dan 0,90*N.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 100 proyek terurut: biaya ke-10 (P10) = Rp101 juta, median ke-50 (P50) = Rp119 juta, ke-90 (P90) = Rp140 juta. P10-P90 melebar Rp39 juta sebagai ukuran ketidakpastian asli. Latihan: Jika P50 = 119 jt dan mean = 120 jt, apakah distribusinya hampir simetris? Kunci: Ya, karena selisih mean dan median sangat kecil.</p>
<h4>Batas Cakupan</h4><p>Format baku laporan selang risiko.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan sebaran hasil di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menghilangkan nilai P50 dan P90 sehingga kemiringan risiko ekor kanan tersembunyi.</p>
</details>
<details>
<summary><h3>E. Memeriksa sebaran hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi rasio cakupan: pada selang P10-P90 memang benar kira-kira 80% data jatuh di dalam selang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek apakah ada data ekstrem (outlier) yang mendorong mean jauh di atas P50.</p>
<h4>Poin bahasan</h4><p>Cakupan P10-P90 ideal = 80%; selisih ekor bawah = 10%, ekor atas = 10%.</p>
<h4>Definisi &amp; notasi</h4><p>Jika beberapa kejadian ekstrem melambungkan rata-rata, selisih (P90 - P50) akan jauh lebih lebar dari (P50 - P10).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rasio kemiringan kuantil: (P90 - P50) / (P50 - P10).</p>
<h4>Contoh &amp; latihan</h4><p>Bila P10 = 100 jt, P50 = 115 jt, P90 = 155 jt: jarak bawah 15 jt sedangkan jarak atas 40 jt (rasio 2,67!). Ini tanda kuat adanya risiko pembengkakan biaya berat ke kanan. Latihan: Apa saran tindakan untuk proyek dengan ekor kanan panjang? Kunci: Selidiki pemicu utama biaya di 10% ulangan termahal dan buat rencana mitigasi.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 17 menuju kajian kasus biaya proyek konstruksi di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus biaya proyek konstruksi di Bab 18. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan ketimpangan ekor kanan ketika rasio (P90 - P50) / (P50 - P10) melebihi 2.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus simulasi biaya proyek konstruksi</h2></summary>
<p><strong>Catatan:</strong> Bab 18 mengintegrasikan seluruh prinsip Monte Carlo Buku 34 dalam satu kajian kasus terpadu: memodelkan ketidakpastian biaya 3 paket pekerjaan proyek konstruksi.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Menganalisis tiga paket pekerjaan proyek (Fondasi, Struktur, Finishing) beserta distribusi diskret biaya masing-masing dalam jutaan rupiah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun CDF kumulatif dan menghitung biaya harapan teoretis total proyek.</p>
<h4>Poin bahasan</h4><p>Total Biaya T = C_1 (Fondasi) + C_2 (Struktur) + C_3 (Finishing).</p>
<h4>Definisi &amp; notasi</h4><p>Tiga paket diasumsikan saling bebas sehingga wajib memakai tiga aliran bilangan acak terpisah (U_1, U_2, U_3).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung E[C_k] tiap paket dan jumlahkan untuk mendapatkan patokan E[T] teoretis sebelum simulasi.</p>
<h4>Contoh &amp; latihan</h4><p>Data (dlm Rp juta): Fondasi C_1 = 20 (0,2), 30 (0,5), 40 (0,3) -&gt; E=31. Struktur C_2 = 50 (0,3), 60 (0,5), 75 (0,2) -&gt; E=60. Finishing C_3 = 20 (0,25), 30 (0,50), 45 (0,25) -&gt; E=31,25. Total patokan E[T] = 31 + 60 + 31,25 = Rp122,25 juta. Rentang ekstrem: min = 90 jt, maks = 160 jt. Latihan: Mengapa kita tetap butuh simulasi padahal E[T] = 122,25 jt sudah bisa dihitung? Kunci: Untuk mengetahui peluang T melampaui anggaran tetap (misal Rp135 juta) dan sebaran risikonya.</p>
<h4>Batas Cakupan</h4><p>Perumusan input proyek konstruksi 3 komponen.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 menuju pelaksanaan simulasi 5 ulangan di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menggunakan nilai rata-rata Rp122,25 juta tanpa menghitung peluang proyek melampaui anggaran Rp135 juta.</p>
</details>
<details>
<summary><h3>B. Mensimulasikan</h3></summary>
<p><strong>Catatan:</strong> Menjalankan 5 ulangan penuh simulasi biaya proyek dengan 3 kolom acak terpisah (U_1, U_2, U_3) dan menghitung rata-rata berjalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan ketiga aliran bilangan acak ke masing-masing komponen dan menjumlahkan T_i.</p>
<h4>Poin bahasan</h4><p>CDF: C_1 [0,2; 0,7; 1,0]; C_2 [0,3; 0,8; 1,0]; C_3 [0,25; 0,75; 1,0].</p>
<h4>Definisi &amp; notasi</h4><p>Penggunaan tiga aliran U_1, U_2, U_3 terpisah menjamin tidak terjadi korelasi buatan antar-paket.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi per ulangan: i | U1-&gt;C1 | U2-&gt;C2 | U3-&gt;C3 | T_i | M_i.</p>
<h4>Contoh &amp; latihan</h4><p>5 ulangan (dlm Rp juta): i=1 (0,15-&gt;20; 0,55-&gt;60; 0,40-&gt;30) =&gt; T_1=110, M_1=110. i=2 (0,82-&gt;40; 0,91-&gt;75; 0,80-&gt;45) =&gt; T_2=160, M_2=135. i=3 (0,45-&gt;30; 0,20-&gt;50; 0,10-&gt;20) =&gt; T_3=100, M_3=123,33. i=4 (0,60-&gt;30; 0,70-&gt;60; 0,90-&gt;45) =&gt; T_4=135, M_4=126,25. i=5 (0,30-&gt;30; 0,40-&gt;60; 0,50-&gt;30) =&gt; T_5=120, M_5=125,00. Latihan: Cek jumlah T_1..T_5 dan rata-ratanya! Kunci: 110+160+100+135+120 = 625 juta; 625/5 = Rp125,00 juta.</p>
<h4>Batas Cakupan</h4><p>Eksekusi lengkap simulasi multivariabel manual.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan risiko anggaran di Subbab C. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Memakai satu nilai U yang sama untuk Fondasi, Struktur, dan Finishing dalam satu ulangan.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi risiko melampaui anggaran pagu Rp135 juta serta membandingkan rata-rata simulasi Rp125,00 juta terhadap patokan teoretis Rp122,25 juta.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung simpangan baku sampel s dan galat baku SE dari 5 ulangan proyek.</p>
<h4>Poin bahasan</h4><p>s = sqrt(sum((T_i - T_bar)^2) / (N - 1)); SE = s / sqrt(N).</p>
<h4>Definisi &amp; notasi</h4><p>Selisih rata-rata simulasi Rp2,75 juta dari nilai teoretis masih wajar karena N = 5 sangat kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung deviasi kuadrat terhadap 125, jumlahkan, bagi 4, tarik akar, lalu hitung proporsi T_i &gt; 135.</p>
<h4>Contoh &amp; latihan</h4><p>Deviasi kuadrat: (-15)^2 + (35)^2 + (-25)^2 + (10)^2 + (-5)^2 = 225 + 1.225 + 625 + 100 + 25 = 2.200. Varians s^2 = 2.200/4 = 550; s = Rp23,45 juta; SE = 23,45/sqrt(5) = Rp10,49 juta! Kejadian T &gt; 135 jt muncul 1/5 (20%, hanya i=2 saat ketiga paket membengkak serentak). Latihan: Mengapa SE sangat besar (Rp10,49 juta)? Kunci: Karena N = 5 terlalu kecil untuk keputusan konstruksi nyata; wajib naikkan N &gt;= 100.</p>
<h4>Batas Cakupan</h4><p>Analisis risiko anggaran dan batas galat pilot.</p>
<h4>Keterkaitan</h4><p>Menuju penyusunan laporan eksekutif proyek di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Membuat komitmen kontrak konstruksi hanya dari 5 ulangan pilot dengan SE = Rp10,49 juta.</p>
</details>
<details>
<summary><h3>D. Menyusun laporan</h3></summary>
<p><strong>Catatan:</strong> Menyusun struktur laporan simulasi konstruksi satu halaman berisi tujuan, asumsi distribusi, tabel hasil, selang risiko, dan rekomendasi N lanjutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerjemahkan keluaran simulasi menjadi rekomendasi cadangan anggaran bagi pemilik proyek.</p>
<h4>Poin bahasan</h4><p>Rekomendasi awal: patokan teoretis Rp122,25 juta; cadangan kontingensi untuk menutup risiko pembengkakan.</p>
<h4>Definisi &amp; notasi</h4><p>Laporan wajib mencantumkan secara jujur keterbatasan sampel pilot N = 5 dan usulan jumlah ulangan berikutnya N*.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung N* agar galat baku turun ke margin E = Rp3 juta pada kepercayaan 95% (z = 1,96).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan s = 23,45 juta dan target E = 3 juta: N* = (1,96 x 23,45 / 3)^2 = (15,32)^2 = 234,7 -&gt; total 235 ulangan (yaitu 230 ulangan tambahan di luar 5 ulangan pilot) perlu dijalankan di komputer sebelum menetapkan pagu final. Latihan: Sebutkan 3 bagian utama yang wajib ada pada ringkasan laporan eksekutif! Kunci: (1) Estimasi rata-rata &amp; rentang risiko, (2) Peluang melebihi pagu Rp135 juta, (3) Tingkat ketelitian/N yang dipakai.</p>
<h4>Batas Cakupan</h4><p>Komunikasi hasil teknis kepada pengambil keputusan.</p>
<h4>Keterkaitan</h4><p>Menutup dengan pencatatan hasil dan rangkuman akhir buku di Subbab E. Sumber: Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Menyembunyikan nilai SE dan N kecil dari laporan akhir proyek.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum seluruh rangkaian Buku 34 (LCG, transformasi invers, rata-rata berjalan, N*, kesalahan umum, dan studi kasus konstruksi) ke lembar catatan penutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki peta ringkas seluruh metode Monte Carlo sebagai penutup Rumpun 05.</p>
<h4>Poin bahasan</h4><p>Formula inti: LCG -&gt; U in [0,1) -&gt; CDF/invers -&gt; M_N = S_N/N -&gt; SE = s/sqrt(N) -&gt; N* = (z*s/E)^2.</p>
<h4>Definisi &amp; notasi</h4><p>Monte Carlo adalah jembatan praktis ketika model analitik seperti M/M/c/K (Buku 32) tidak lagi mencukupi.</p>
<h4>Rumus &amp; prosedur</h4><p>Arsipkan seluruh seed, parameter distribusi, dan tabel ulangan untuk audit masa depan.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan akhir Buku 34: Pembangkit LCG (X_{i+1}=(aX_i+c) mod m); Seragam [a,b] = a+(b-a)U; Diskret via CDF kumulatif; Studi kasus 3 paket proyek konstruksi (E[T] = Rp122,25 jt, pilot N=5 memberi M_5=Rp125,00 jt, s=Rp23,45 jt, N*=235 ulangan untuk E=Rp3 jt). Latihan: Sebutkan satu alasan mengapa hasil simulasi proyek wajib dicatat bersama seed awalnya! Kunci: Agar seluruh 235 ulangan dapat direproduksi identik saat asumsi biaya diperbarui.</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Bab 1 hingga Bab 18 Buku 34.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 34 (Simulasi Monte Carlo dan Pembangkitan Acak) dan melengkapi seri Model Antrean, Simulasi, dan Inventori. Sumber: Hillier &amp; Lieberman (2021), Ch. 20 &amp; Winston (2004), Ch. 21.</p>
<h4>Kesalahan umum</h4><p>Melupakan pemisahan aliran bilangan acak antar-variabel bebas dan lupa memeriksa sebaran keluaran.</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan buku teks riset operasi dan simulasi resmi yang dipetakan sesuai topik pada Bab 1 hingga Bab 18.</p>
<ul>
<li>Hillier, F. S., &amp; Lieberman, G. J. (2021). <em>Introduction to Operations Research</em> (11th ed., Ch. 20 Simulation). McGraw-Hill Education.</li>
<li>Winston, W. L. (2004). <em>Operations Research: Applications and Algorithms</em> (4th ed., Ch. 21 Simulation). Thomson/Brooks/Cole.</li>
</ul>
</details>
