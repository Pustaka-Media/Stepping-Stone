<h1>Proses Poisson dan Proses Perpanjangan</h1>

<h2>Daftar Bab Buku 26</h2>
<p><strong>Batas Cakupan:</strong> proses Poisson dan proses pembaharuan tingkat pengantar. Proses Poisson kompaun menjadi milik Buku 32, laju kelahiran-mati menjadi milik Buku 31, teori antrean lanjutan menjadi milik cabang Matematika Terapan.</p>
<ol>
<li>Bab 1: Gagasan proses Poisson</li>
<li>Bab 2: Sifat penambahan bebas</li>
<li>Bab 3: Sebaran banyak kejadian dalam selang</li>
<li>Bab 4: Sebaran selang antar kedatangan</li>
<li>Bab 5: Waktu sampai kejadian ke-k</li>
<li>Bab 6: Percampuran proses Poisson</li>
<li>Bab 7: Penapisan proses Poisson</li>
<li>Bab 8: Gagasan proses perpanjangan</li>
<li>Bab 9: Fungsi perpanjangan</li>
<li>Bab 10: Proses perpanjangan dengan sebaran tertentu</li>
<li>Bab 11: Membandingkan Poisson dan perpanjangan</li>
<li>Bab 12: Kesalahan umum proses Poisson</li>
<li>Bab 13: Latihan banyak kejadian</li>
<li>Bab 14: Latihan selang antar kedatangan</li>
<li>Bab 15: Soal cerita kedatangan kendaraan</li>
<li>Bab 16: Menaksir laju kedatangan</li>
<li>Bab 17: Proses Poisson dan perencanaan kapasitas</li>
<li>Bab 18: Kajian kasus kedatangan surat di kantor pos</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan proses Poisson</h2></summary>
<p><strong>Catatan:</strong> Bab 1 memperkenalkan proses Poisson homogen {N(t), t &gt;= 0} berparameter laju lambda &gt; 0 sebagai model hitung kejadian acak yang tiba secara mandiri dan stasioner sepanjang waktu.</p>
<details>
<summary><h3>A. Kejadian acak sepanjang waktu</h3></summary>
<p><strong>Catatan:</strong> Memahami tiga aksioma dasar proses Poisson: N(0) = 0, penambahan bebas &amp; stasioner, serta tidak ada dua kejadian tepat bersamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan proses hitung kontinu N(t) dari deret acak diskret.</p>
<h4>Poin bahasan</h4><p>N(t) = banyaknya kejadian dalam selang (0, t]; N(0) = 0; laju lambda &gt; 0 (kejadian/satuan waktu).</p>
<h4>Definisi &amp; notasi</h4><p>Pada selang sangat kecil h: P(N(h) = 1) = lambda h + o(h) dan P(N(h) &gt;= 2) = o(h).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji ketiga syarat: (1) mulai dari 0; (2) kejadian di selang tak beririsan saling bebas; (3) laju konstan sepanjang waktu.</p>
<h4>Contoh &amp; latihan</h4><p>Kedatangan panggilan ke pusat layanan darurat rata-rata lambda = 6 panggilan/jam (0,1 panggilan/menit). Dalam selang h = 1 detik (1/60 menit), peluang tepat 1 panggilan ≈ 0,1/60 ≈ 0,0017 dan peluang &gt;= 2 panggilan sangat kecil mendekati 0. Latihan: Berapa nilai N(0) pada setiap proses Poisson? Kunci: Tepat 0.</p>
<h4>Batas Cakupan</h4><p>Aksioma dasar proses hitung Poisson.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 1 menuju contoh kasus kedatangan di Subbab B. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Mengira kejadian terjadwal tetap (seperti kereta tiap 15 menit persis) merupakan proses Poisson.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung peluang tepat k kejadian dalam selang t = 2 jam pada proses Poisson lambda = 3 kejadian/jam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung parameter rata-rata mu = lambda * t dan mengevaluasi rumus P(N(t) = k).</p>
<h4>Poin bahasan</h4><p>P(N(t) = k) = e^{-lambda t} (lambda t)^k / k. untuk k = 0, 1, 2, ..</p>
<h4>Definisi &amp; notasi</h4><p>Parameter tunggal mu = lambda * t adalah sekaligus rata-rata E[N(t)] dan varian Var(N(t)).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung mu = 3 * 2 = 6, lalu substitusi k = 0, 1, 2 ke rumus e^{-6} 6^k / k.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan mu = 6 (e^{-6} ≈ 0,00248): P(N(2) = 0) = 0,00248; P(N(2) = 1) = 6(0,00248) = 0,01487; P(N(2) = 2) = 18(0,00248) = 0,04462. Latihan: Berapa peluang paling sedikit 1 kejadian muncul dalam 2 jam? Kunci: 1 - P(N(2) = 0) = 1 - 0,00248 = 0,9975 (99,75%.).</p>
<h4>Batas Cakupan</h4><p>Perhitungan dasar P(N(t) = k) dengan mu = lambda t.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan lambda dengan t (memakai lambda = 3 alih-alih mu = 6).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi batas domain nilai k (bilangan bulat non-negatif) serta rasio antar-suku berturutan P(k) / P(k - 1) = mu / k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat mengecek ketelitian perhitungan rekursif P(N(t) = k) dengan sangat cepat.</p>
<h4>Poin bahasan</h4><p>P(k) = (mu / k) * P(k - 1).</p>
<h4>Definisi &amp; notasi</h4><p>Peluang naik selama k &lt; mu dan turun selama k &gt; mu, memuncak tepat di floor(mu) (dan floor(mu) - 1 bila mu bulat).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek rasio P(2)/P(1) = 6/2 = 3 pada Subbab B.</p>
<h4>Contoh &amp; latihan</h4><p>Dari Subbab B: P(2)/P(1) = 0,04462 / 0,01487 = 3,000 (cocok.). Nilai puncak (modus) untuk mu = 6 tercapai kembar di k = 5 dan k = 6. Latihan: Pada k berapa P(N(t) = k) mencapai puncak tunggal bila mu = 4,5? Kunci: k = floor(4,5) = 4.</p>
<h4>Batas Cakupan</h4><p>Rekursi cepat dan modus distribusi Poisson.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan di Subbab D. Sumber: Norris (1997), Ch. 2.4.</p>
<h4>Kesalahan umum</h4><p>Mencoba menghitung faktorial k. besar secara terpisah alih-alih memakai rekursi mu/k.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan arti fisis parameter lambda sebagai kerapatan rata-rata kejadian per satuan waktu, bukan jarak antar-kejadian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa laju 4 kejadian/jam ekuivalen dengan rata-rata jarak antar-kejadian 1/4 jam = 15 menit.</p>
<h4>Poin bahasan</h4><p>E[N(t)] = lambda t; E[T_1] = 1 / lambda.</p>
<h4>Definisi &amp; notasi</h4><p>Salah menukar lambda dengan 1 / lambda adalah kekeliruan nomor satu dalam proses Poisson.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu tulis satuan eksplisit di sebelah lambda (misal 'kejadian/menit').</p>
<h4>Contoh &amp; latihan</h4><p>Jika pelanggan tiba setiap rata-rata 12 menit, maka lambda = 1/12 pelanggan/menit = 5 pelanggan/jam. Latihan: Jika lambda = 0,2 email/menit, berapa rata-rata jumlah email dalam 30 menit dan rata-rata jarak antar-email? Kunci: E[N(30)] = 0,2(30) = 6 email; rata-rata jarak = 1/0,2 = 5 menit.</p>
<h4>Batas Cakupan</h4><p>Hubungan kebalikan antara laju lambda dan jarak 1/lambda.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menghitung kedatangan di Subbab E. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Menulis lambda = 12 saat soal menyatakan 'rata-rata tiap 12 menit'.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung kedatangan</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan P(N(15 menit) = 0) dan P(N(15 menit) &lt;= 2) untuk laju lambda = 8 pelanggan/jam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil menyamakan satuan menit dan jam sebelum menghitung mu.</p>
<h4>Poin bahasan</h4><p>t = 15/60 = 0,25 jam -&gt; mu = 8 * 0,25 = 2.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan mu = 2, e^{-2} ≈ 0,1353 menjadi faktor pengali utama.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P(0), P(1), P(2) lalu jumlahkan.</p>
<h4>Contoh &amp; latihan</h4><p>P(0) = 0,1353; P(1) = 2(0,1353) = 0,2707; P(2) = (4/2)(0,1353) = 0,2707. Maka P(N &lt;= 2) = 0,1353 + 0,2707 + 0,2707 = 0,6767 (67,7%.). Latihan: Berapa P(N(15 menit) &gt;= 3)? Kunci: 1 - 0,6767 = 0,3233 (32,3%).</p>
<h4>Batas Cakupan</h4><p>Latihan konversi satuan waktu jam-menit.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selang antar kejadian di Subbab F. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Mengalikan lambda = 8/jam dengan t = 15 menit tanpa membaginya dengan 60.</p>
</details>
<details>
<summary><h3>F. Memeriksa selang antar kejadian</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan kejadian N(t) = 0 langsung dengan waktu tunggu kejadian pertama T_1 &gt; t: P(T_1 &gt; t) = P(N(t) = 0) = e^{-lambda t}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menemukan sendiri bahwa waktu tunggu pertama T_1 pasti menyebar Eksponensial(lambda).</p>
<h4>Poin bahasan</h4><p>P(T_1 &gt; t) = P(N(t) = 0) = e^{-lambda t}.</p>
<h4>Definisi &amp; notasi</h4><p>Identitas sederhana ini merupakan jembatan langsung antara jumlah kedatangan (Poisson) dan waktu tunggu (Eksponensial).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji untuk lambda = 8/jam, t = 0,25 jam.</p>
<h4>Contoh &amp; latihan</h4><p>P(T_1 &gt; 15 menit) = P(N(15 menit) = 0) = e^{-2} = 0,1353 (13,5%.). Peluang ada minimal 1 pelanggan dalam 15 menit pertama adalah 1 - 0,1353 = 86,5%. Latihan: Berapa peluang pelanggan pertama tiba dalam &lt;= 7,5 menit (0,125 jam)? Kunci: 1 - e^{-8(0,125)} = 1 - e^{-1} = 1 - 0,3679 = 0,6321 (63,2%).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 1 menuju sifat penambahan bebas di Bab 2.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 menuju sifat penambahan bebas dan stasioner di Bab 2. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Mengira waktu tunggu pertama menyebar seragam di [0, 1/lambda].</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Sifat penambahan bebas</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membedah sifat independent increments dan stationary increments sehingga dua selang waktu yang tidak beririsan dapat dihitung secara terpisah.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung peluang bersyarat P(N(3) = 5 | N(1) = 2) pada proses Poisson lambda = 2/jam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mereduksi kejadian bersyarat menjadi peluang penambahan sederhana N(3) - N(1) = 3.</p>
<h4>Poin bahasan</h4><p>P(N(3) = 5 | N(1) = 2) = P(N(3) - N(1) = 3) = P(N(2) = 3).</p>
<h4>Definisi &amp; notasi</h4><p>Penambahan bebas menghapus syarat N(1) = 2, lalu sifat stasioner mengganti selang (1, 3] dengan selang (0, 2].</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangi kedua waktu (3 - 1 = 2) dan kedua hitungan (5 - 2 = 3), lalu hitung Poisson(mu = 2 * 2 = 4).</p>
<h4>Contoh &amp; latihan</h4><p>mu = 2 * 2 = 4 (e^{-4} ≈ 0,01832). P(N(2) = 3) = e^{-4} * 4^3 / 6 = 0,01832 * 64 / 6 = 0,1954 (19,5%.). Latihan: Hitung P(N(5) = 6 | N(2) = 4) untuk lambda = 2/jam. Kunci: Selang 3 jam (mu = 6), butuh 2 kejadian -&gt; e^{-6} * 36/2 = 18 e^{-6} ≈ 0,0446.</p>
<h4>Batas Cakupan</h4><p>Aplikasi langsung independent &amp; stationary increments.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 2 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Membagi langsung P(N(3)=5) dengan P(N(1)=2) alih-alih menguranginya.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi perhitungan peluang gabungan dua selang tak beririsan: P(N(1) = 2 dan N(3) = 5).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memfaktorkan peluang gabungan menjadi perkalian P(N(1) = 2) * P(N(3) - N(1) = 3).</p>
<h4>Poin bahasan</h4><p>P(A dan B) = P(N(1) = 2) * P(N(3) - N(1) = 3).</p>
<h4>Definisi &amp; notasi</h4><p>Kejadian N(1) = 2 dan N(3) = 5 TIDAK saling bebas, tetapi N(1) = 2 dan N(3) - N(1) = 3 SALING BEBAS.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kedua faktor Poisson terpisah lalu kalikan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk lambda = 2/jam: P(N(1)=2) = e^{-2} * 4/2 = 2 e^{-2} ≈ 0,2707. P(N(3)-N(1)=3) = 0,1954. Gabungan = 0,2707 * 0,1954 = 0,0529. Latihan: Mengapa tidak boleh mengalikan P(N(1)=2) dengan P(N(3)=5)? Kunci: Karena selang (0, 1] termuat di dalam selang (0, 3] sehingga keduanya bergantung erat.</p>
<h4>Batas Cakupan</h4><p>Faktorisasi peluang gabungan lewat selang saling lepas.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Norris (1997), Ch. 2.4.</p>
<h4>Kesalahan umum</h4><p>Mengalikan P(N(1)=2) dengan P(N(3)=5) secara keliru.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan distribusi bersyarat yang sangat terkenal: diberikan N(t) = n, jumlah kejadian N(s) pada s &lt; t menyebar Binomial(n, s/t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung P(N(s) = k | N(t) = n) hanya dengan rumus Binomial tanpa memerlukan nilai lambda.</p>
<h4>Poin bahasan</h4><p>N(s) | (N(t) = n) ~ Binomial(n, p = s / t).</p>
<h4>Definisi &amp; notasi</h4><p>Perhatikan parameter laju lambda lenyap sepenuhnya dari rumus peluang bersyarat ini.</p>
<h4>Rumus &amp; prosedur</h4><p>Bentuk rasio panjang selang p = s / t lalu terapkan Binomial(n, p).</p>
<h4>Contoh &amp; latihan</h4><p>Diketahui ada 6 pelanggan tiba dalam 1 jam (N(60) = 6). Peluang tepat 2 pelanggan tiba dalam 20 menit pertama (p = 20/60 = 1/3): C(6, 2)(1/3)^2(2/3)^4 = 15 * 16 / 729 = 240/729 ≈ 0,3292 (32,9%.). Latihan: Berapa rata-rata jumlah pelanggan yang tiba di 20 menit pertama itu? Kunci: E = n * p = 6 * (1/3) = 2 pelanggan.</p>
<h4>Batas Cakupan</h4><p>Distribusi bersyarat Binomial yang bebas lambda.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Tetap memasukkan lambda ke dalam rumus P(N(s) = k | N(t) = n).</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tiga sifat penambahan bebas: P(N(t)=n | N(s)=k), P(N(s)=k dan N(t)=n), dan P(N(s)=k | N(t)=n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki peta pemilih rumus cepat untuk setiap arah pengondisian waktu (maju vs mundur).</p>
<h4>Poin bahasan</h4><p>Maju (t &gt; s): Poisson(lambda(t - s)). Mundur (s &lt; t): Binomial(n, s/t).</p>
<h4>Definisi &amp; notasi</h4><p>Membedakan arah pengondisian maju vs mundur mencegah kesalahan paling umum di soal ujian.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun kedua arah berdampingan dengan satu contoh mini masing-masing.</p>
<h4>Contoh &amp; latihan</h4><p>Maju (diketahui N(1)=2, tanya N(3)=5): Poisson(lambda*2) di k=3. Mundur (diketahui N(3)=5, tanya N(1)=2): Binomial(n=5, p=1/3) di k=2. Latihan: Hitung peluang mundur P(N(1)=2 | N(3)=5). Kunci: C(5, 2)(1/3)^2(2/3)^3 = 10 * 8 / 243 = 80/243 ≈ 0,3292.</p>
<h4>Batas Cakupan</h4><p>Perbandingan pengondisian maju (Poisson) vs mundur (Binomial).</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menghitung kedatangan di Subbab E. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Tertukar memakai Poisson untuk pengondisian mundur P(N(1)=2 | N(3)=5).</p>
</details>
<details>
<summary><h3>E. Memeriksa selang antar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat tak bermemori selang antar-kejadian sebagai pasangan langsung dari sifat penambahan bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat bahwa peluang tidak ada kejadian di selang (s, s + h] sama persis dengan di (0, h].</p>
<h4>Poin bahasan</h4><p>P(N(s + h) - N(s) = 0) = e^{-lambda h} = P(N(h) = 0).</p>
<h4>Definisi &amp; notasi</h4><p>Artinya seberapa lama pun kita sudah menunggu tanpa kejadian, sisa waktu tunggu tetap berdistribusi Eksponensial(lambda) yang sama persis.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan selang (s, s + h] ke rumus penambahan stasioner.</p>
<h4>Contoh &amp; latihan</h4><p>Jika mesin tidak rusak selama 100 jam pertama (umur eksponensial lambda = 0,01/jam), peluang ia tahan 50 jam lagi tetap e^{-0,01 * 50} = e^{-0,5} ≈ 0,6065, sama persis seperti mesin baru. Latihan: Kapan sifat ini tidak berlaku pada dunia nyata? Kunci: Saat komponen mengalami keausan mekanis sehingga butuh proses perpanjangan non-Poisson (Bab 8).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 2 menuju sebaran banyak kejadian dalam selang di Bab 3.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 menuju sifat lengkap sebaran Poisson dalam selang di Bab 3. Sumber: Ross (2023), Ch. 5.2-5.3.</p>
<h4>Kesalahan umum</h4><p>Mengira sudah lama tidak ada kejadian berarti peluang kejadian berikutnya naik.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Sebaran banyak kejadian dalam selang</h2></summary>
<p><strong>Catatan:</strong> Bab 3 memperdalam sifat distribusi N(t) ~ Poisson(lambda t): rata-rata, varians, koefisien variasi, dan hampiran Normal untuk lambda t besar.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung E[N(t)], Var(N(t)), SD(N(t)), dan koefisien variasi CV untuk lambda = 4 kejadian/jam pada t = 1 jam vs t = 4 jam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengamati bahwa rasio SD / Mean menyusut sebanding 1 / sqrt(lambda t).</p>
<h4>Poin bahasan</h4><p>E = mu = lambda t; Var = mu; SD = sqrt(mu); CV = 1 / sqrt(mu).</p>
<h4>Definisi &amp; notasi</h4><p>Sifat unik Poisson: rata-rata sama persis dengan varians (indeks dispersi Var/E = 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung mu, sqrt(mu), dan 1 / sqrt(mu) untuk t = 1 dan t = 4.</p>
<h4>Contoh &amp; latihan</h4><p>t = 1 jam: mu = 4, SD = 2, CV = 50%. t = 4 jam: mu = 16, SD = 4, CV = 25% (ketidakpastian relatif turun setengahnya.). Latihan: Berapa lama waktu t agar CV turun menjadi 10% pada lambda = 4/jam? Kunci: 1/sqrt(4t) = 0,1 -&gt; 4t = 100 -&gt; t = 25 jam.</p>
<h4>Batas Cakupan</h4><p>Sifat momen dan indeks dispersi Poisson.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Mengira SD(N(t)) = lambda t (sama dengan rata-rata) alih-alih sqrt(lambda t).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi rasio dispersi empiris s^2 / x_bar pada data pengamatan sebagai uji cepat kelayakan asumsi Poisson.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali gejala overdispersion (s^2 &gt;&gt; x_bar) atau underdispersion (s^2 &lt;&lt; x_bar).</p>
<h4>Poin bahasan</h4><p>Uji dispersi Poisson: Rasio D = s^2 / x_bar ≈ 1.</p>
<h4>Definisi &amp; notasi</h4><p>Bila rasio jauh di atas 1, kedatangan cenderung bergerombol (bukan Poisson murni); bila jauh di bawah 1, kedatangan terlalu teratur.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan varians sampel s^2 dengan rata-rata sampel x_bar.</p>
<h4>Contoh &amp; latihan</h4><p>Tiga hari mencatat jumlah keluhan: rata-rata 10/jam, varians 42/jam^2 -&gt; D = 4,2 (overdispersion kuat -&gt; curiga kedatangan berkelompok.). Data lain: rata-rata 10, varians 10,5 -&gt; D = 1,05 (cocok dengan Poisson.). Latihan: Jika kedatangan berupa bus terjadwal ketat tiap 15 menit (tepat 4 bus/jam), berapa rasio D-nya? Kunci: Varians 0 -&gt; D = 0 (underdispersion ekstrem).</p>
<h4>Batas Cakupan</h4><p>Uji cepat rasio dispersi s^2 / x_bar.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Langsung memakai rumus Poisson tanpa mengecek rasio varians terhadap rata-rata data.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan pendekatan sebaran Normal N(mu, mu) saat nilai mu = lambda t cukup besar (mu &gt;= 25).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran peluang P(N(t) &gt;= k) secara cepat memakai skor Z.</p>
<h4>Poin bahasan</h4><p>Z = (k - 0,5 - mu) / sqrt(mu) (koreksi kekontinuan opsional untuk presisi lebih tinggi).</p>
<h4>Definisi &amp; notasi</h4><p>Saat mu &gt;= 25, distribusi Poisson nyaris simetris lonceng sehingga koreksi kekontinuan membuat galat sangat kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung mu, SD = sqrt(mu), lalu skor Z untuk menaksir P(N(t) &gt;= 45) pada mu = 36.</p>
<h4>Contoh &amp; latihan</h4><p>mu = 36 -&gt; SD = 6. Skor Z tanpa koreksi: (45 - 36)/6 = 1,50 (P ≈ 6,7%). Dengan koreksi: (44,5 - 36)/6 = 1,42 (P ≈ 7,8%). Latihan: Berapa batas atas P(N(t) &lt;= 48) (sekitar 2 SD di atas rata-rata 36)? Kunci: Z = +2,0 -&gt; sekitar 97,7%.</p>
<h4>Batas Cakupan</h4><p>Pendekatan Normal dengan koreksi kekontinuan.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Membagi (k - mu) dengan mu alih-alih sqrt(mu) saat menghitung skor Z.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tabel peluang kumulatif Poisson untuk mu = 3 (P(N=k) dan F(k) untuk k = 0.5).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki tabel referensi mini untuk verifikasi soal.</p>
<h4>Poin bahasan</h4><p>mu = 3 -&gt; e^{-3} ≈ 0,04979.</p>
<h4>Definisi &amp; notasi</h4><p>Perhatikan bahwa 91,6% dari seluruh peluang sudah terkumpul di k &lt;= 5.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung berurutan memakai rekursi P(k) = (3/k) P(k - 1).</p>
<h4>Contoh &amp; latihan</h4><p>k=0: 0,0498 (F=0,050). k=1: 0,1494 (F=0,199). k=2: 0,2240 (F=0,423). k=3: 0,2240 (F=0,647). k=4: 0,1680 (F=0,815). k=5: 0,1008 (F=0,916). Latihan: Berapa peluang N &gt; 5 pada mu = 3? Kunci: 1 - 0,916 = 0,084 (8,4%).</p>
<h4>Batas Cakupan</h4><p>Tabel lengkap PMF dan CDF untuk mu = 3.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menghitung kedatangan di Subbab E. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Mengira P(N=2) dan P(N=3) berbeda pada mu = 3 (padahal tepat sama 0,2240.).</p>
</details>
<details>
<summary><h3>E. Latihan menghitung kedatangan</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan P(2 &lt;= N &lt;= 4) untuk mu = 3 menggunakan tabel Subbab D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai sifat F(4) - F(1) tanpa salah memasukkan batas bawah.</p>
<h4>Poin bahasan</h4><p>Selisih fungsi kumulatif diskret: peluang N antara 2 hingga 4 sama dengan F(4) dikurangi F(1).</p>
<h4>Definisi &amp; notasi</h4><p>Kesalahan paling sering pada distribusi diskret adalah menulis F(4) - F(2) sehingga kehilangan suku P(2).</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangkan F(1) = 0,199 dari F(4) = 0,815.</p>
<h4>Contoh &amp; latihan</h4><p>0,815 - 0,199 = 0,616 (61,6%.). Cek langsung: 0,224 + 0,224 + 0,168 = 0,616 (eksak cocok.). Latihan: Berapa P(2 &lt; N &lt;= 4) (tanda &lt; tegas)? Kunci: F(4) - F(2) = 0,815 - 0,423 = 0,392.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 3 menuju sebaran selang antar-kedatangan di Bab 4.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 menuju analisis sebaran Eksponensial antar-kedatangan di Bab 4. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Menghitung P(2 &lt;= N &lt;= 4) sebagai F(4) - F(2).</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Sebaran selang antar kedatangan</h2></summary>
<p><strong>Catatan:</strong> Bab 4 mengupas sifat waktu antar-kedatangan T_1, T_2, .. yang saling bebas dan menyebar Eksponensial(lambda), termasuk sifat tak bermemori dan minimum dua eksponensial.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung peluang, rata-rata, median, dan simpangan baku selang antar-kedatangan untuk lambda = 0,5 kejadian/menit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan rata-rata 1/lambda dari median ln(2)/lambda pada sebaran eksponensial.</p>
<h4>Poin bahasan</h4><p>f(t) = lambda e^{-lambda t}; F(t) = 1 - e^{-lambda t}; E[T] = SD[T] = 1/lambda; median = ln(2)/lambda.</p>
<h4>Definisi &amp; notasi</h4><p>Karena miring ke kanan, median eksponensial (~0,693/lambda) selalu lebih kecil dari rata-ratanya (1/lambda).</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan lambda = 0,5/menit ke seluruh rumus di atas.</p>
<h4>Contoh &amp; latihan</h4><p>E[T] = SD[T] = 2,0 menit. Median = 0,693 / 0,5 = 1,386 menit. Peluang jarak antar-kedatangan &gt; 4 menit: e^{-0,5 * 4} = e^{-2} ≈ 0,1353 (13,5%.). Latihan: Berapa peluang jarak antar-kedatangan di antara 1 dan 3 menit? Kunci: e^{-0,5} - e^{-1,5} = 0,6065 - 0,2231 = 0,3834 (38,3%).</p>
<h4>Batas Cakupan</h4><p>Parameter inti sebaran Eksponensial(lambda).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 4 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 5.2.</p>
<h4>Kesalahan umum</h4><p>Mengira 50% kedatangan berjarak &lt;= 2 menit (padahal 1 - e^{-1} = 63,2%.).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat tak bermemori P(T &gt; s + t | T &gt; s) = P(T &gt; t) pada angka konkret.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa usia tunggu masa lalu tidak menggeser sebaran sisa waktu tunggu.</p>
<h4>Poin bahasan</h4><p>P(T &gt; s + t | T &gt; s) = e^{-lambda(s+t)} / e^{-lambda s} = e^{-lambda t}.</p>
<h4>Definisi &amp; notasi</h4><p>Distribusi Eksponensial adalah satu-satunya distribusi kontinu yang memiliki sifat tak bermemori.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji lambda = 0,5/menit: s = 5 menit, t = 2 menit.</p>
<h4>Contoh &amp; latihan</h4><p>P(T &gt; 7 | T &gt; 5) = e^{-3,5} / e^{-2,5} = e^{-1} = 0,3679, sama persis dengan P(T &gt; 2) = e^{-1} = 0,3679. Latihan: Berapa rata-rata sisa waktu tunggu setelah sudah menunggu 10 menit tanpa hasil? Kunci: Tetap 1/0,5 = 2 menit lagi.</p>
<h4>Batas Cakupan</h4><p>Bukti dan konsekuensi sifat tak bermemori.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Norris (1997), Ch. 2.3.</p>
<h4>Kesalahan umum</h4><p>Mengira rata-rata sisa waktu tunggu berkurang setelah menunggu 10 menit.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan distribusi waktu tunggu minimum dua proses independen T_min = min(T_A, T_B) ~ Eksponensial(lambda_A + lambda_B).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung rata-rata waktu menuju kejadian pertama di antara dua sumber serta peluang sumber A mendahului B.</p>
<h4>Poin bahasan</h4><p>min(T_A, T_B) ~ Exp(lambda_A + lambda_B); P(T_A &lt; T_B) = lambda_A / (lambda_A + lambda_B).</p>
<h4>Definisi &amp; notasi</h4><p>Hasil ini adalah pondasi aljabar untuk rantai Markov waktu kontinu dan penggabungan proses Poisson.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan kedua laju untuk T_min, dan bentuk rasio laju untuk peluang mendahului.</p>
<h4>Contoh &amp; latihan</h4><p>Loket A melayani dengan laju 3/jam dan Loket B dengan laju 5/jam: waktu tunggu sampai salah satu selesai pertama menyebar Exp(8) (rata-rata 7,5 menit.), dan peluang A selesai duluan adalah 3/8 = 37,5%. Latihan: Berapa peluang B selesai duluan? Kunci: 5/8 = 62,5%.</p>
<h4>Batas Cakupan</h4><p>Minimum dan kompetisi dua peubah Eksponensial.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 5.2.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan rata-rata waktu tunggu (1/3 + 1/5) alih-alih menjumlahkan laju (3 + 5).</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan sifat utama sebaran antar-kedatangan Eksponensial(lambda).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki kartu rujukan cepat untuk Bab 5 sampai 14.</p>
<h4>Poin bahasan</h4><p>Mean = 1/lambda | SD = 1/lambda | Median = 0,693/lambda | P(T&gt;t) = e^{-lambda t} | CV = 1.</p>
<h4>Definisi &amp; notasi</h4><p>Sifat CV = SD / Mean = 1 adalah ciri khas proses Poisson; jika CV != 1, sistem tersebut proses perpanjangan umum.</p>
<h4>Rumus &amp; prosedur</h4><p>Sertakan pula catatan min(T_A, T_B) ~ Exp(lambda_A + lambda_B).</p>
<h4>Contoh &amp; latihan</h4><p>Kartu referensi untuk lambda = 4/jam: Mean = 15 menit | SD = 15 menit | Median = 10,4 menit | P(T&gt;30 menit) = e^{-2} = 13,5%. Latihan: Berapa persen peluang selang T lebih panjang dari rata-rata 15 menit? Kunci: e^{-1} = 36,8%.</p>
<h4>Batas Cakupan</h4><p>Kartu referensi cepat Eksponensial.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menghitung kedatangan di Subbab E. Sumber: Ross (2023), Ch. 5.2.</p>
<h4>Kesalahan umum</h4><p>Mengira peluang T melebihi rata-ratanya adalah 50%.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung kedatangan</h3></summary>
<p><strong>Catatan:</strong> Melatih penentuan ambang waktu t_90 agar peluang menunggu lebih dari t_90 hanya 10% pada lambda = 0,2/menit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil membalik rumus e^{-lambda t} = alpha menjadi t = ln(1/alpha) / lambda.</p>
<h4>Poin bahasan</h4><p>t_alpha = ln(1 / alpha) / lambda.</p>
<h4>Definisi &amp; notasi</h4><p>Persentil ke-90 adalah t = ln(10) / lambda ≈ 2,3026 / lambda.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 2,3026 / 0,2.</p>
<h4>Contoh &amp; latihan</h4><p>t_90 = 2,3026 / 0,2 = 11,51 menit. Artinya 90% selang antar-kedatangan &lt;= 11,51 menit dan hanya 10% &gt; 11,51 menit. Latihan: Berapa persentil ke-95 (ln 20 = 2,9957) pada lambda = 0,2/menit? Kunci: 2,9957 / 0,2 = 14,98 ≈ 15 menit.</p>
<h4>Batas Cakupan</h4><p>Perhitungan kuantil/persentil sebaran Eksponensial.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selang antar kejadian di Subbab F. Sumber: Ross (2023), Ch. 5.2.</p>
<h4>Kesalahan umum</h4><p>Menghitung ln(0,10) / 0,2 sehingga menghasilkan waktu negatif.</p>
</details>
<details>
<summary><h3>F. Memeriksa selang antar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kebebasan antara selang ke-1 (T_1) dan selang ke-2 (T_2) sebagai syarat sah proses Poisson.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi bahwa waktu tiba kejadian ke-2 adalah S_2 = T_1 + T_2 dengan T_1, T_2 i.i.d.</p>
<h4>Poin bahasan</h4><p>E[S_2] = E[T_1] + E[T_2] = 2/lambda; Var(S_2) = 2/lambda^2.</p>
<h4>Definisi &amp; notasi</h4><p>Kebebasan T_1 dan T_2 menjamin tidak ada korelasi antara jarak tunggu berturutan.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan Var(T_1 + T_2) = 2/lambda^2 terhadap Var(2 T_1) = 4/lambda^2.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk lambda = 0,5/mnt: Var(S_2) = 2/(0,25) = 8 (SD = 2,83 menit), jauh lebih kecil dari Var(2 T_1) = 16. Latihan: Mengapa SD(T_1 + T_2) lebih kecil daripada 2 SD(T_1)? Kunci: Karena dua selang saling bebas sehingga nilai ekstrem saling meredam.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 4 menuju waktu sampai kejadian ke-k (Erlang/Gamma) di Bab 5.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 menuju distribusi waktu kejadian ke-k (Erlang/Gamma) di Bab 5. Sumber: Ross (2023), Ch. 5.2.</p>
<h4>Kesalahan umum</h4><p>Mengira waktu tiba ke-2 menyebar Eksponensial(lambda/2).</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Waktu sampai kejadian ke-k</h2></summary>
<p><strong>Catatan:</strong> Bab 5 membahas distribusi waktu tunggu sampai kejadian ke-k yaitu S_k = T_1 + .. + T_k yang mengikuti distribusi Erlang/Gamma(k, lambda).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung E[S_k], Var(S_k), dan peluang P(S_k &gt; t) menggunakan kesetaraan fundamental {S_k &gt; t} &lt;=&gt; {N(t) &lt; k}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung peluang S_k tanpa perlu mengintegralkan fungsi Gamma.</p>
<h4>Poin bahasan</h4><p>E[S_k] = k / lambda; Var(S_k) = k / lambda^2; P(S_k &gt; t) = P(N(t) &lt;= k - 1).</p>
<h4>Definisi &amp; notasi</h4><p>Kesetaraan kejadian {S_k &gt; t} &lt;=&gt; {N(t) &lt;= k - 1} merupakan trik tercepat menghitung peluang Erlang.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk lambda = 2/jam, k = 3, t = 2 jam: ubah P(S_3 &gt; 2) menjadi P(N(2) &lt;= 2) dengan mu = 4.</p>
<h4>Contoh &amp; latihan</h4><p>mu = 2 * 2 = 4 (e^{-4} ≈ 0,01832). P(S_3 &gt; 2) = P(N(2) &lt;= 2) = e^{-4}(1 + 4 + 16/2) = 13 e^{-4} ≈ 0,2381 (23,8%.). E[S_3] = 3/2 = 1,5 jam; SD[S_3] = sqrt(3)/2 ≈ 0,866 jam. Latihan: Berapa peluang kejadian ke-3 tiba dalam &lt;= 2 jam? Kunci: 1 - 0,2381 = 0,7619 (76,2%).</p>
<h4>Batas Cakupan</h4><p>Hubungan dualitas {S_k &gt; t} &lt;=&gt; {N(t) &lt;= k - 1}.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 5 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Menulis P(S_3 &gt; 2) = P(N(2) &lt;= 3) (off-by-one error.).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kembali bahwa saat k = 1, seluruh rumus Erlang/Gamma menyederhana tepat kembali ke Eksponensial(lambda).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi konsistensi internal antar-bab.</p>
<h4>Poin bahasan</h4><p>k = 1: E = 1/lambda, Var = 1/lambda^2, P(S_1 &gt; t) = P(N(t) = 0) = e^{-lambda t}.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi padat Erlang f_{S_k}(t) = lambda e^{-lambda t} (lambda t)^{k-1} / (k - 1). di k = 1 tepat menjadi lambda e^{-lambda t}.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi k = 1 ke rumus PDF, CDF, rata-rata, dan varians.</p>
<h4>Contoh &amp; latihan</h4><p>Semuanya cocok 100% dengan Bab 4A. Pada k = 2, f_{S_2}(t) = lambda^2 t e^{-lambda t} yang naik dari 0, memuncak di t = 1/lambda, lalu turun. Latihan: Di mana letak puncak (modus) distribusi Erlang(k, lambda) untuk k &gt;= 2? Kunci: t_modus = (k - 1) / lambda.</p>
<h4>Batas Cakupan</h4><p>Uji kasus khusus k = 1 dan modus Erlang.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 5.2.</p>
<h4>Kesalahan umum</h4><p>Mengira f_{S_2}(0) &gt; 0 seperti Eksponensial (padahal f_{S_2}(0) = 0.).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan efek penurunan ketidakpastian relatif (koefisien variasi CV = 1 / sqrt(k)) seiring bertambahnya k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat bahwa penjumlahan banyak selang eksponensial membuat waktu tunggu total makin stabil mendekati Normal.</p>
<h4>Poin bahasan</h4><p>CV(S_k) = SD(S_k) / E[S_k] = (sqrt(k)/lambda) / (k/lambda) = 1 / sqrt(k).</p>
<h4>Definisi &amp; notasi</h4><p>Saat k = 100, CV hanya 10% sehingga S_100 hampir berupa kurva lonceng Normal simetris.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan CV untuk k = 1, 4, 16, dan 100.</p>
<h4>Contoh &amp; latihan</h4><p>k=1: CV=100%; k=4: CV=50%; k=16: CV=25%; k=100: CV=10%. Latihan: Berapa nilai k minimum agar koefisien variasi waktu tunggu &lt;= 20%? Kunci: 1/sqrt(k) &lt;= 0,2 -&gt; k &gt;= 25 kejadian.</p>
<h4>Batas Cakupan</h4><p>Penyempitan CV dan pendekatan Normal Erlang.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 5.2.</p>
<h4>Kesalahan umum</h4><p>Mengira SD(S_k) tumbuh linier sebanding k (padahal sqrt(k).).</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan rumus Erlang/Gamma(k, lambda) untuk pemakaian cepat di soal antrean maupun keandalan sistem (suku cadang).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca siap menerapkan Erlang pada sistem cadangan dingin (cold standby).</p>
<h4>Poin bahasan</h4><p>E = k/lambda | SD = sqrt(k)/lambda | P(S_k &gt; t) = sum_{j=0}^{k-1} e^{-lambda t} (lambda t)^j / j.</p>
<h4>Definisi &amp; notasi</h4><p>Pada sistem dengan 1 unit aktif + (k - 1) cadangan dingin, total umur hidup sistem adalah tepat S_k ~ Erlang(k, lambda).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis satu contoh aplikasi keandalan dengan 1 lampu aktif + 2 cadangan (k = 3).</p>
<h4>Contoh &amp; latihan</h4><p>Bila tiap lampu punya laju rusak lambda = 0,01/jam (rata-rata 100 jam), sistem 3 lampu (1 aktif + 2 cadangan) punya umur rata-rata 300 jam dan peluang bertahan &gt; 200 jam adalah P(N(200) &lt;= 2) = e^{-2}(1 + 2 + 2) = 5 e^{-2} = 67,7%. Latihan: Bandingkan dengan 1 lampu saja pada t = 200 jam. Kunci: e^{-2} = 13,5% (cadangan meningkatkan ketahanan 5x lipat.).</p>
<h4>Batas Cakupan</h4><p>Aplikasi Erlang pada sistem cadangan dingin.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selang antar kejadian di Subbab E. Sumber: Ross (2023), Ch. 5.2.</p>
<h4>Kesalahan umum</h4><p>Menghitung peluang 3 lampu tahan &gt; 200 jam sebagai 1 - (1 - e^{-2})^3 (itu untuk sistem paralel aktif, bukan cadangan dingin.).</p>
</details>
<details>
<summary><h3>E. Memeriksa selang antar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa diberikan S_{k+1} = t, waktu tunggu kejadian pertama sampai ke-k tersebar seperti statistik terurut dari k peubah Seragam(0, t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengenal sifat luar biasa proses Poisson: titik kedatangan di dalam selang (0, t) tidak memihak awal maupun akhir.</p>
<h4>Poin bahasan</h4><p>Diberikan N(t) = n, posisi n titik kedatangan berdistribusi seperti n sampel i.i.d. Seragam(0, t) yang diurutkan.</p>
<h4>Definisi &amp; notasi</h4><p>Sifat ini menjelaskan mengapa rata-rata waktu tiba kejadian pertama diberikan N(t) = 1 adalah tepat t / 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan sifat statistik terurut E[U_{(1)}] = t / (n + 1) untuk n = 1 dan n = 3.</p>
<h4>Contoh &amp; latihan</h4><p>Bila diketahui tepat 3 email masuk antara pukul 08.00 dan 09.00, rata-rata waktu masuk email ke-1, ke-2, dan ke-3 adalah pukul 08.15, 08.30, dan 08.45. Latihan: Jika ada tepat 1 kedatangan dalam 10 menit, berapa peluang ia tiba pada 2 menit pertama? Kunci: 2/10 = 20%.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 5 menuju percampuran proses Poisson di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 menuju penggabungan/percampuran proses Poisson di Bab 6. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Mengira diberikan N(t) = 1, waktu tiba tetap menyebar Eksponensial(lambda).</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Percampuran proses Poisson</h2></summary>
<p><strong>Catatan:</strong> Bab 6 membuktikan sifat penjumlahan (superposition): gabungan k proses Poisson saling bebas berlaju lambda_1, .., lambda_k tetap merupakan proses Poisson berlaju lambda_tot = sum lambda_i.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan kedatangan pria (lambda_1 = 4/jam) dan wanita (lambda_2 = 6/jam) yang saling bebas ke satu pintu toko.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung peluang total kedatangan dan peluang identitas kejadian berikutnya.</p>
<h4>Poin bahasan</h4><p>N(t) = N_1(t) + N_2(t) ~ Poisson((lambda_1 + lambda_2) t).</p>
<h4>Definisi &amp; notasi</h4><p>Peluang kejadian berikutnya berasal dari sumber i adalah tepat lambda_i / lambda_tot.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan laju: lambda_tot = 4 + 6 = 10/jam.</p>
<h4>Contoh &amp; latihan</h4><p>Total pelanggan dalam 30 menit menyebar Poisson(10 * 0,5 = 5). Peluang pelanggan berikutnya pria adalah 4/10 = 40%; wanita 6/10 = 60%. Latihan: Berapa peluang tepat 3 pelanggan masuk dalam 30 menit (e^{-5} ≈ 0,00674)? Kunci: 0,00674 * 125 / 6 = 0,1404 (14,0%).</p>
<h4>Batas Cakupan</h4><p>Sifat superposition proses Poisson saling bebas.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan proses Poisson yang tidak saling bebas seolah tetap Poisson.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kebebasan sumber antar-kejadian dan distribusi bersyarat jumlah masing-masing sumber diberikan N_tot = n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung P(N_1(t) = k | N_tot(t) = n) menggunakan Binomial(n, lambda_1 / lambda_tot).</p>
<h4>Poin bahasan</h4><p>N_1(t) | (N_1(t) + N_2(t) = n) ~ Binomial(n, p_1 = lambda_1 / (lambda_1 + lambda_2)).</p>
<h4>Definisi &amp; notasi</h4><p>Hasil ini tidak bergantung pada panjang waktu t.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi p_1 = 0,4 dan n = 5 ke rumus Binomial.</p>
<h4>Contoh &amp; latihan</h4><p>Jika diketahui 5 pelanggan masuk, peluang tepat 2 pria dan 3 wanita adalah C(5, 2)(0,4)^2(0,6)^3 = 10(0,16)(0,216) = 0,3456 (34,6%.). Latihan: Berapa peluang tepat 2 pria mendahului 3 wanita (urutan PPWWW) diberikan total 5 pelanggan? Kunci: (0,4)^2 (0,6)^3 = 0,03456 (3,46%).</p>
<h4>Batas Cakupan</h4><p>Distribusi bersyarat Binomial pada superposition.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Mengira N_1 dan N_2 bergantung pada panjang t setelah N_tot diketahui.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan efek penggabungan banyak sumber terhadap penurunan CV waktu antar-kedatangan maupun jumlah per jam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami alasan menggabungkan antrean beberapa cabang membuat beban total jauh lebih dapat diprediksi secara relatif.</p>
<h4>Poin bahasan</h4><p>CV_tot = 1 / sqrt(lambda_tot * t).</p>
<h4>Definisi &amp; notasi</h4><p>Menggabungkan 4 cabang identik berbeban lambda = 5 menjadi satu pusat berbeban lambda = 20 memangkas CV menjadi setengahnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung CV gabungan vs CV tiap cabang pada t = 1 jam.</p>
<h4>Contoh &amp; latihan</h4><p>1 cabang (lambda=5): CV = 1/sqrt(5) = 44,7%. Gabungan 4 cabang (lambda=20): CV = 1/sqrt(20) = 22,4%. Latihan: Berapa cabang identik lambda = 5 yang harus digabung agar CV per jam &lt;= 20%? Kunci: lambda_tot &gt;= 25 -&gt; minimal 5 cabang.</p>
<h4>Batas Cakupan</h4><p>Manfaat pooling lalu lintas Poisson.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Mengira menggabungkan dua proses Poisson menaikkan varians relatif.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan rumus superposition untuk k proses Poisson independen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca siap menggabungkan 2, 3, atau lebih aliran kedatangan dalam satu langkah.</p>
<h4>Poin bahasan</h4><p>lambda_tot = sum lambda_i | p_i = lambda_i / lambda_tot | E[N_tot(t)] = lambda_tot t.</p>
<h4>Definisi &amp; notasi</h4><p>Cek selalu bahwa jumlah seluruh p_i tepat 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Tampilkan contoh 3 sumber: email (12/jam), chat (18/jam), telepon (10/jam).</p>
<h4>Contoh &amp; latihan</h4><p>lambda_tot = 40/jam -&gt; p_email = 30%, p_chat = 45%, p_telepon = 25% (total 100%). Rata-rata pesan per 15 menit = 40 * 0,25 = 10 pesan. Latihan: Berapa peluang pesan berikutnya berasal dari telepon? Kunci: 10/40 = 25%.</p>
<h4>Batas Cakupan</h4><p>Format catatan superposition multi-sumber.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menghitung kedatangan di Subbab E. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa asumsi kebebasan antar-sumber (misal email dan telepon dipicu oleh gangguan server yang sama.).</p>
</details>
<details>
<summary><h3>E. Latihan menghitung kedatangan</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan peluang 'tidak ada pelanggan pria maupun wanita' dalam 12 menit pertama (0,2 jam) pada Subbab 6A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi bahwa e^{-lambda_1 t} * e^{-lambda_2 t} tepat sama dengan e^{-lambda_tot t}.</p>
<h4>Poin bahasan</h4><p>t = 0,2 jam; lambda_1 = 4, lambda_2 = 6, lambda_tot = 10.</p>
<h4>Definisi &amp; notasi</h4><p>Hasil kali dua eksponensial independen identik dengan eksponensial laju total.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kedua sisi dan cocokkan.</p>
<h4>Contoh &amp; latihan</h4><p>Sisi gabungan: e^{-10 * 0,2} = e^{-2} ≈ 0,1353. Sisi terpisah: e^{-0,8} * e^{-1,2} = 0,4493 * 0,3012 = 0,1353 (exact match.). Latihan: Berapa peluang masuk tepat 2 pria DAN tepat 1 wanita dalam 30 menit (t = 0,5)? Kunci: [e^{-2} 2^2/2] * [e^{-3} 3^1/1] = 6 e^{-5} ≈ 0,0404.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 6 menuju penapisan (thinning) proses Poisson di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 menuju penapisan (thinning/splitting) proses Poisson di Bab 7. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan peluang P(pria=0) + P(wanita=0) alih-alih mengalikannya.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Penapisan proses Poisson</h2></summary>
<p><strong>Catatan:</strong> Bab 7 membahas proses kebalikan dari superposition: penapisan (thinning/splitting), yaitu memilah tiap kejadian secara independen dengan peluang p menjadi tipe A dan 1 - p menjadi tipe B.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Memilah kedatangan pengunjung web (lambda = 20/menit) menjadi pembeli (peluang p = 0,15) dan hanya melihat (1 - p = 0,85).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa N_A(t) ~ Poisson(p lambda t) dan N_B(t) ~ Poisson((1 - p) lambda t) serta SALING BEBAS.</p>
<h4>Poin bahasan</h4><p>lambda_A = p * lambda; lambda_B = (1 - p) * lambda; N_A _|_ N_B.</p>
<h4>Definisi &amp; notasi</h4><p>Fakta mengejutkan: meskipun N_A + N_B = N, dalam proses Poisson jumlah N_A(t) dan N_B(t) benar-benar SALING BEBAS.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan laju total 20 dengan 0,15 (pembeli) dan 0,85 (melihat).</p>
<h4>Contoh &amp; latihan</h4><p>Laju pembeli lambda_A = 0,15 * 20 = 3/menit; laju melihat lambda_B = 17/menit. Dalam 1 menit, peluang tidak ada pembeli sama sekali adalah e^{-3} ≈ 0,0498 (5%.). Latihan: Berapa peluang ada 2 pembeli dalam 1 menit DAN 15 pengunjung yang hanya melihat? Kunci: Karena saling bebas, cukup kalikan P(Poi(3)=2) * P(Poi(17)=15).</p>
<h4>Batas Cakupan</h4><p>Teorema penapisan (thinning) dan kebebasan N_A, N_B.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Mengira mengetahui jumlah pembeli N_A = 10 mengurangi rata-rata jumlah yang hanya melihat N_B.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kebalikan intuitif: jika total kedatangan tetap N(t) = 10 diketahui, barulah N_A dan N_B menjadi bergantung (Binomial).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca membedakan dengan tegas: tanpa syarat N(t), N_A dan N_B saling bebas; dengan syarat N(t) = n, N_A + N_B = n.</p>
<h4>Poin bahasan</h4><p>Tanpa syarat: N_A _|_ N_B. Dengan syarat N(t) = n: N_A ~ Bin(n, p) dan N_B = n - N_A.</p>
<h4>Definisi &amp; notasi</h4><p>Kesadaran akan syarat ini mencegah kekeliruan saat beralih dari masalah waktu tetap ke jumlah sampel tetap.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan Cov(N_A, N_B) = 0 vs Cov(N_A, N_B | N = n) = -n p (1 - p).</p>
<h4>Contoh &amp; latihan</h4><p>Dalam 1 menit tanpa syarat: E[N_B | N_A = 10] tetap 17. Bila diketahui total pengunjung N(1) = 20: maka bila N_A = 10, N_B pasti tepat 10. Latihan: Jika diketahui N(1) = 20 dan p = 0,15, berapa E[N_A | N(1) = 20]? Kunci: 20 * 0,15 = 3 pembeli.</p>
<h4>Batas Cakupan</h4><p>Perbedaan kebebasan tak bersyarat vs ketergantungan bersyarat.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Mengira N_A dan N_B tetap saling bebas meski total N(t) sudah diketahui.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan generalisasi penapisan untuk k kategori (misal barang cacat ringan, sedang, berat, baik) sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memecah satu aliran Poisson menjadi k aliran Poisson saling bebas.</p>
<h4>Poin bahasan</h4><p>lambda_j = p_j * lambda dengan sum p_j = 1.</p>
<h4>Definisi &amp; notasi</h4><p>Penerapan langsung meliputi penyaringan spam, inspeksi kualitas, dan routing panggilan layanan.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan lambda dengan masing-masing p_j dan periksa sum lambda_j = lambda.</p>
<h4>Contoh &amp; latihan</h4><p>Produksi barang tiba untuk inspeksi dengan lambda = 100/jam: baik (92%), cacat ringan (6%), cacat berat (2%). Laju cacat berat adalah 2/jam -&gt; rata-rata jarak antar-temuan cacat berat adalah 30 menit. Latihan: Berapa peluang tidak ada cacat berat selama 1 shift 8 jam? Kunci: e^{-2*8} = e^{-16} ≈ 1,13 x 10^{-7} (sangat kecil.).</p>
<h4>Batas Cakupan</h4><p>Penapisan multi-kategori (k tipe kejadian).</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa jumlah seluruh p_j = 1.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan perbandingan berdampingan antara Superposition (Bab 6) dan Thinning (Bab 7).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki peta simetri kedua operasi dasar proses Poisson.</p>
<h4>Poin bahasan</h4><p>Superposition: gabung laju (sum lambda_i). Thinning: pecah laju (p_j lambda).</p>
<h4>Definisi &amp; notasi</h4><p>Kedua operasi ini tertutup di dalam kelas proses Poisson.</p>
<h4>Rumus &amp; prosedur</h4><p>Tampilkan rumus laju, sifat kebebasan, dan satu contoh aplikasi untuk masing-masing.</p>
<h4>Contoh &amp; latihan</h4><p>Superposition: N_1 + N_2 -&gt; lambda_1 + lambda_2 (gabung 2 cabang). Thinning: N -&gt; (N_A, N_B) dengan (p lambda, (1-p) lambda) (pisah pembeli vs penjelajah). Latihan: Jika dua sumber digabung (4 + 6 = 10) lalu ditapis dengan p = 0,3, berapa laju keluaran A? Kunci: 0,3 * 10 = 3/jam (masih tetap Poisson.).</p>
<h4>Batas Cakupan</h4><p>Simetri tertutup superposition dan thinning.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menghitung kedatangan di Subbab E. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Menyangka penapisan acak merusak sifat Poisson menjadi non-Poisson.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung kedatangan</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan waktu tunggu hingga cacat pertama ditemukan pada aliran lambda = 100/jam dengan peluang cacat p = 0,04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggabungkan thinning dengan distribusi Eksponensial Bab 4.</p>
<h4>Poin bahasan</h4><p>lambda_cacat = 0,04 * 100 = 4/jam -&gt; T_cacat ~ Exp(4/jam).</p>
<h4>Definisi &amp; notasi</h4><p>Rata-rata waktu tunggu cacat pertama adalah 1/4 jam = 15 menit.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P(T_cacat &gt; 30 menit) = e^{-4 * 0,5}.</p>
<h4>Contoh &amp; latihan</h4><p>P(tidak ada cacat selama 30 menit) = e^{-2} ≈ 0,1353 (13,5%.). Latihan: Berapa peluang ada tepat 1 cacat dalam 15 menit pertama? Kunci: mu = 4(0,25) = 1 -&gt; 1 * e^{-1} ≈ 0,3679 (36,8%).</p>
<h4>Batas Cakupan</h4><p>Gabungan thinning dan waktu tunggu Eksponensial.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selang antar kejadian di Subbab F. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Memakai lambda = 100/jam langsung di rumus e^{-lambda t}.</p>
</details>
<details>
<summary><h3>F. Memeriksa selang antar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa selang antar-kejadian bertipe A saja tetap menyebar Eksponensial(p lambda) meskipun kejadian tipe B menyelip di antaranya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami alasan mengapa jumlah penjelajah yang gagal membeli antara dua pembelian menyebar Geometri(p).</p>
<h4>Poin bahasan</h4><p>T_A = T_1 + T_2 + .. + T_G dengan G ~ Geometri(p).</p>
<h4>Definisi &amp; notasi</h4><p>Penjumlahan Geometrik dari peubah Eksponensial(lambda) tepat menghasilkan peubah Eksponensial(p lambda).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek rata-ratanya: E[T_A] = E[G] * E[T_1] = (1/p) * (1/lambda) = 1 / (p lambda).</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Bab 7A (lambda = 20/mnt, p = 0,15): rata-rata ada 1/0,15 = 6,67 pengunjung untuk setiap 1 pembeli, dan rata-rata waktu antar-pembeli adalah 6,67 * (1/20) = 1/3 menit = 20 detik. Latihan: Cek langsung 1 / lambda_A = 1 / 3 menit. Kunci: Tepat 20 detik (identik.).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 7 menuju proses perpanjangan umum di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 menuju generalisasi proses perpanjangan di Bab 8. Sumber: Ross (2023), Ch. 7.1.</p>
<h4>Kesalahan umum</h4><p>Mengira selang antar-kejadian tipe A tidak lagi eksponensial karena terselingi tipe B.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Gagasan proses perpanjangan</h2></summary>
<p><strong>Catatan:</strong> Bab 8 memperluas proses Poisson menjadi proses perpanjangan (renewal process): selang antar-kejadian T_1, T_2, .. tetap i.i.d. namun boleh berdistribusi apa saja (bukan wajib eksponensial).</p>
<details>
<summary><h3>A. Selang antar kejadian saling bebas sebaran sama</h3></summary>
<p><strong>Catatan:</strong> Memahami definisi formal proses perpanjangan N(t) = max{n &gt;= 0 : S_n &lt;= t} dengan S_n = T_1 + .. + T_n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali mengapa proses Poisson adalah kasus khusus proses perpanjangan dengan T_i ~ Eksponensial.</p>
<h4>Poin bahasan</h4><p>T_1, T_2, .. i.i.d. non-negatif dengan rata-rata mu = E[T_1] &gt; 0; S_n = sum_{i=1}^n T_i.</p>
<h4>Definisi &amp; notasi</h4><p>Pada proses perpanjangan umum, sifat penambahan bebas dan tak bermemori umumnya HILANG.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah selang antar-peristiwa i.i.d. dan periksa apakah distribusinya eksponensial atau bukan.</p>
<h4>Contoh &amp; latihan</h4><p>Penggantian bola lampu segera setelah putus (umur lampu T_i i.i.d. berdistribusi Normal(1000, 100^2) atau Weibull): bukan proses Poisson (karena lampu makin tua makin mudah putus.), melainkan proses perpanjangan. Latihan: Apa yang menjadi peristiwa 'perpanjangan' pada contoh tersebut? Kunci: Saat lampu baru dipasang kembali menggantikan yang putus.</p>
<h4>Batas Cakupan</h4><p>Definisi proses perpanjangan dan contoh non-Poisson.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 menuju contoh kasus di Subbab B. Sumber: Ross (2023), Ch. 7.1.</p>
<h4>Kesalahan umum</h4><p>Menganggap setiap proses perpanjangan tetap memiliki sifat tak bermemori.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menganalisis proses perpanjangan deterministik (T_i = 10 menit persis) dan menghitung N(t) serta rata-rata jangka panjang N(t) / t.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat perilaku limit N(t) / t -&gt; 1 / mu pada kasus paling jernih.</p>
<h4>Poin bahasan</h4><p>T_i = 10 menit konstan -&gt; S_n = 10 n -&gt; N(t) = floor(t / 10).</p>
<h4>Definisi &amp; notasi</h4><p>Di t = 25 menit, N(25) = 2; di t = 100 menit, N(100) = 10. Laju jangka panjang N(t) / t menuju 1 / 10 = 0,1/menit.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung N(t) dan rasio N(t) / t pada t = 25, 100, dan 1.000.</p>
<h4>Contoh &amp; latihan</h4><p>t=25: N=2, rasio=0,080. t=100: N=10, rasio=0,100. t=1.000: N=100, rasio=0,100. Latihan: Apakah proses T_i = 10 konstan memiliki sifat penambahan bebas? Kunci: Tidak, karena jika 0 kejadian di (0, 9], maka pasti ada tepat 1 kejadian di (9, 11].</p>
<h4>Batas Cakupan</h4><p>Teorema Perpanjangan Dasar pada contoh deterministik.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Ross (2023), Ch. 7.2.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan semua proses perpanjangan bersifat stasioner pada setiap t kecil.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi Hukum Kuat Proses Perpanjangan: N(t) / t -&gt; 1 / mu dengan peluang 1 saat t -&gt; tak terhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung laju perpanjangan jangka panjang cukup dari rata-rata umur komponen mu = E[T].</p>
<h4>Poin bahasan</h4><p>lim_{t-&gt;inf} N(t) / t = 1 / mu (hampir pasti).</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk distribusi T (Normal, Seragam, Weibull, Eksponensial) tidak mengubah laju jangka panjang 1 / mu.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung mu = E[T] lalu ambil kebalikannya 1 / mu.</p>
<h4>Contoh &amp; latihan</h4><p>Jika umur sebuah ban truk berdistribusi Seragam[40.000, 60.000] km, maka mu = 50.000 km -&gt; laju penggantian ban jangka panjang adalah 1 / 50.000 = 0,02 ban per 1.000 km (2 ban per 100.000 km.). Latihan: Bila dalam 500.000 km armada memakai 1 truk, kira-kira berapa kali ganti ban? Kunci: 500.000 / 50.000 = 10 kali.</p>
<h4>Batas Cakupan</h4><p>Aplikasi langsung laju perpanjangan jangka panjang 1 / mu.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan di Subbab D. Sumber: Ross (2023), Ch. 7.2.</p>
<h4>Kesalahan umum</h4><p>Memakai median atau nilai minimum alih-alih rata-rata mu dalam rumus 1 / mu.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan konsep paradoks waktu inspeksi (inspection paradox): jika kita datang di waktu acak t besar, selang yang sedang berlangsung cenderung lebih panjang dari rata-rata mu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami alasan mengapa kita selalu merasa 'bus baru saja lewat atau lama sekali datang'.</p>
<h4>Poin bahasan</h4><p>E[selang terpilih di waktu acak] = E[T^2] / E[T] = mu + Var(T) / mu.</p>
<h4>Definisi &amp; notasi</h4><p>Hanya jika T deterministik (Var = 0), rata-rata selang yang kita alami tepat sama dengan mu.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan E[T^2] / E[T] untuk bus konstan (10 menit) vs bus Poisson (Exp, rata-rata 10 menit).</p>
<h4>Contoh &amp; latihan</h4><p>Bus konstan (Var = 0): rata-rata tunggu 5 menit (total selang 10 menit). Bus Poisson (Var = 100): total selang terpilih 10 + 100/10 = 20 menit, sehingga rata-rata waktu tunggu 10 menit (2x lipat lebih lama.). Latihan: Mengapa selang yang panjang lebih sering 'tertabrak' saat kita datang acak? Kunci: Karena peluang jatuh di suatu selang sebanding dengan panjang selang itu (length-biased sampling).</p>
<h4>Batas Cakupan</h4><p>Paradoks inspeksi dan length-biased sampling.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selang antar kejadian di Subbab E. Sumber: Ross (2023), Ch. 7.7.</p>
<h4>Kesalahan umum</h4><p>Mengira datang acak di antara bus rata-rata 10 menit selalu menghasilkan rata-rata tunggu 5 menit.</p>
</details>
<details>
<summary><h3>E. Memeriksa selang antar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi rasio S_{N(t)} &lt;= t &lt; S_{N(t)+1} sebagai ketidaksamaan pengapit fundamental seluruh proses perpanjangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengerti bukti intuitif mengapa N(t) / t harus konvergen ke 1 / mu.</p>
<h4>Poin bahasan</h4><p>S_{N(t)} / N(t) &lt;= t / N(t) &lt; S_{N(t)+1} / N(t).</p>
<h4>Definisi &amp; notasi</h4><p>Karena kedua sisi luar sama-sama konvergen ke mu menurut Hukum Bilangan Besar, t / N(t) terjepit ke mu.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa ketidaksamaan pada t = 25 dengan T_i = [8, 12, 9].</p>
<h4>Contoh &amp; latihan</h4><p>S_1 = 8, S_2 = 20, S_3 = 29 -&gt; N(25) = 2. Verifikasi: S_2 = 20 &lt;= 25 &lt; 29 = S_3 (eksak benar.). Latihan: Berapa nilai sisa umur (excess life) Y(t) = S_{N(t)+1} - t pada t = 25? Kunci: 29 - 25 = 4.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 8 menuju fungsi perpanjangan m(t) di Bab 9.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 menuju fungsi perpanjangan m(t) = E[N(t)] di Bab 9. Sumber: Ross (2023), Ch. 7.2.</p>
<h4>Kesalahan umum</h4><p>Salah menulis S_{N(t)} &lt; t &lt;= S_{N(t)+1} pada kejadian tepat di t.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Fungsi perpanjangan</h2></summary>
<p><strong>Catatan:</strong> Bab 9 mendefinisikan fungsi perpanjangan m(t) = E[N(t)] dan menyajikan persamaan perpanjangan, Teorema Perpanjangan Elementer, serta hampiran linier t/mu.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung fungsi perpanjangan m(t) = sum_{n=1}^inf F_n(t) pada kasus Poisson m(t) = lambda t dan kasus umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa m(t) adalah rata-rata total kejadian hingga waktu t.</p>
<h4>Poin bahasan</h4><p>m(t) = E[N(t)] = sum_{n=1}^inf P(S_n &lt;= t) = sum_{n=1}^inf F_n(t).</p>
<h4>Definisi &amp; notasi</h4><p>Hanya pada proses Poisson m(t) berupa garis lurus murni lambda t untuk semua t &gt;= 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji rumus sum F_n(t) pada proses deterministik T_i = 5 di t = 12.</p>
<h4>Contoh &amp; latihan</h4><p>F_1(12)=1 (S_1=5&lt;=12), F_2(12)=1 (S_2=10&lt;=12), F_3(12)=0 (S_3=15&gt;12). Jadi m(12) = 1 + 1 + 0 = 2. Latihan: Berapa m(12) jika T_i ~ Exp(lambda = 0,2)? Kunci: 0,2 * 12 = 2,4.</p>
<h4>Batas Cakupan</h4><p>Definisi fungsi perpanjangan m(t) = sum F_n(t).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 7.2.</p>
<h4>Kesalahan umum</h4><p>Mengira m(t) = t / mu selalu eksak untuk semua t kecil pada proses non-Poisson.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi Teorema Perpanjangan Elementer m(t) / t -&gt; 1 / mu dan koreksi konstanta orde dua m(t) ≈ t/mu + (sigma^2 - mu^2)/(2 mu^2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menaksir m(t) dengan jauh lebih tajam untuk t sedang menggunakan mu dan sigma^2.</p>
<h4>Poin bahasan</h4><p>m(t) ≈ (t / mu) + (sigma^2 - mu^2) / (2 mu^2) untuk t besar (non-lattice).</p>
<h4>Definisi &amp; notasi</h4><p>Cek pada Poisson (sigma^2 = mu^2): suku koreksi menjadi (mu^2 - mu^2)/(2 mu^2) = 0 -&gt; tepat t / mu.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi mu = 10, sigma = 2 (sigma^2 = 4) ke koreksi konstanta tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Koreksi = (4 - 100) / (2 * 100) = -96 / 200 = -0,48. Jadi untuk komponen yang sangat teratur (sigma &lt;&lt; mu), m(t) berada di bawah garis t/mu sebesar sekitar 0,48. Latihan: Bagaimana tanda suku koreksi jika sigma &gt; mu (overdispersion)? Kunci: Positif (&gt; 0), sehingga m(t) berada di atas garis t/mu.</p>
<h4>Batas Cakupan</h4><p>Hampiran orde dua fungsi perpanjangan m(t).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 7.2.</p>
<h4>Kesalahan umum</h4><p>Salah tanda pada pembilang (mu^2 - sigma^2) alih-alih (sigma^2 - mu^2).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan penerapan proses perpanjangan berimbalan (renewal reward process): rata-rata biaya/laba per unit waktu = E[R] / E[T].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung biaya perawatan/penggantian jangka panjang dengan satu pembagian sederhana.</p>
<h4>Poin bahasan</h4><p>lim_{t-&gt;inf} R(t) / t = E[Biaya satu siklus] / E[Panjang satu siklus].</p>
<h4>Definisi &amp; notasi</h4><p>Setiap kali komponen diganti, sistem kembali seperti baru sehingga satu siklus lengkap mewakili rata-rata selamanya.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung biaya rata-rata satu siklus penggantian lalu bagi dengan rata-rata umur siklus E[T].</p>
<h4>Contoh &amp; latihan</h4><p>Suatu mesin berumur rata-rata 500 jam (biaya ganti terjadwal Rp1 juta di 400 jam vs biaya rusak mendadak Rp3 jt). Jika 80% bertahan sampai 400 jam (rata-rata siklus 380 jam), E[Biaya] = 0,8(1 jt) + 0,2(3 jt) = Rp1,4 juta -&gt; biaya/jam = Rp1,4 juta / 380 = Rp3.684/jam. Latihan: Bila biaya ganti tanpa pencegahan adalah Rp3 juta / 500 jam = Rp6.000/jam, mana yang lebih hemat? Kunci: Kebijakan pencegahan Rp3.684/jam jauh lebih hemat (hemat 39%.).</p>
<h4>Batas Cakupan</h4><p>Aplikasi renewal reward pada biaya perawatan optimal.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 7.4.</p>
<h4>Kesalahan umum</h4><p>Membagi biaya rata-rata dengan umur maksimum 500 jam alih-alih umur siklus aktual 380 jam.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan rumus fungsi perpanjangan: definisi eksak, limit elementer, koreksi orde dua, dan renewal reward.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki satu blok rumus terpadu untuk teori perpanjangan dasar.</p>
<h4>Poin bahasan</h4><p>Empat rumus utama proses perpanjangan.</p>
<h4>Definisi &amp; notasi</h4><p>Sifat koreksi (sigma^2 - mu^2)/(2 mu^2) selalu cepat diuji dengan kasus khusus Poisson (sigma = mu).</p>
<h4>Rumus &amp; prosedur</h4><p>Susun keempat rumus beserta syarat berlakunya (t &gt;= 0 vs t besar).</p>
<h4>Contoh &amp; latihan</h4><p>1. Eksak: m(t)=sum F_n(t). 2. Limit: m(t)/t -&gt; 1/mu. 3. Koreksi: t/mu + (sigma^2-mu^2)/(2mu^2). 4. Reward: E[R]/E[T]. Latihan: Pada komponen dengan T ~ Seragam[0, 2] (mu = 1, sigma^2 = 1/3), berapa koreksi orde duanya? Kunci: (1/3 - 1) / 2 = -1/3 ≈ -0,333.</p>
<h4>Batas Cakupan</h4><p>Blok rujukan cepat fungsi perpanjangan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menghitung kedatangan di Subbab E. Sumber: Ross (2023), Ch. 7.2 &amp; 7.4.</p>
<h4>Kesalahan umum</h4><p>Memakai koreksi orde dua untuk t sangat kecil (misal t = 0,1 mu).</p>
</details>
<details>
<summary><h3>E. Latihan menghitung kedatangan</h3></summary>
<p><strong>Catatan:</strong> Melatih penghitungan eksak m(t) untuk T_i ~ Seragam[1, 3] di t = 2 menggunakan F_1(2) dan F_2(2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat melihat mengapa hanya suku pertama F_1(2) yang tak nol pada t = 2.</p>
<h4>Poin bahasan</h4><p>T_1 &gt;= 1, T_2 &gt;= 1 -&gt; S_2 = T_1 + T_2 &gt;= 2 (peluang tepat 2 bernilai 0).</p>
<h4>Definisi &amp; notasi</h4><p>Seluruh suku F_2(2), F_3(2), .. bernilai tepat nol karena S_2 hampir pasti &gt; 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P(T_1 &lt;= 2) untuk Seragam[1, 3].</p>
<h4>Contoh &amp; latihan</h4><p>m(2) = F_1(2) = (2 - 1) / (3 - 1) = 0,50. Bandingkan dengan t / mu = 2 / 2 = 1,00 (selisihnya besar di t kecil.). Latihan: Berapa nilai F_1(3) dan P(S_2 &lt;= 3)? Kunci: F_1(3) = 1; pada persegi [1,3]x[1,3] luas 4, daerah T_1+T_2 &lt;= 3 berupa segitiga luas 0,5 -&gt; F_2(3) = 0,5/4 = 0,125 -&gt; m(3) = 1,125.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 9 menuju perpanjangan dengan sebaran tertentu di Bab 10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 menuju contoh proses perpanjangan dengan sebaran tertentu di Bab 10. Sumber: Ross (2023), Ch. 7.2.</p>
<h4>Kesalahan umum</h4><p>Menaksir m(2) = 2/2 = 1 pada T ~ Seragam[1, 3].</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Proses perpanjangan dengan sebaran tertentu</h2></summary>
<p><strong>Catatan:</strong> Bab 10 menganalisis proses perpanjangan ketika selang antar-kejadian mengikuti tiga sebaran spesifik: Erlang-2, Seragam, dan Geometri diskret.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung fungsi perpanjangan eksak m(t) untuk T_i ~ Erlang(2, lambda).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali bahwa perpanjangan Erlang-2 tepat berupa setiap kejadian genap dari proses Poisson(lambda).</p>
<h4>Poin bahasan</h4><p>m(t) = (lambda t / 2) - (1 / 4) + (1 / 4) e^{-2 lambda t}.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk t besar, suku eksponensial lenyap sehingga m(t) ≈ t/mu - 1/4 (dengan mu = 2/lambda, sigma^2 = 2/lambda^2.).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek rumus koreksi Bab 9B pada Erlang-2: (sigma^2 - mu^2)/(2 mu^2) = (2 - 4)/(8) = -1/4 (EXACT MATCH.).</p>
<h4>Contoh &amp; latihan</h4><p>Pada lambda = 2 (mu = 1): m(t) = t - 0,25 + 0,25 e^{-4 t}. Cek t = 0: 0 - 0,25 + 0,25 = 0 (eksak.). Di t = 1: 1 - 0,25 + 0,25(0,0183) = 0,7546. Latihan: Hitung m(2) untuk lambda = 2. Kunci: 2 - 0,25 + 0,25 e^{-8} ≈ 1,7501.</p>
<h4>Batas Cakupan</h4><p>Rumus tertutup eksak m(t) untuk Erlang-2.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 7.2.</p>
<h4>Kesalahan umum</h4><p>Mengira m(t) = t/mu = 1 pada t = 1 untuk Erlang-2.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat batas m(0) = 0 dan kemiringan awal m'(0) = 0 pada Erlang-2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan tidak ada kesalahan tanda pada rumus eksak m(t).</p>
<h4>Poin bahasan</h4><p>m'(t) = (lambda/2) (1 - e^{-2 lambda t}).</p>
<h4>Definisi &amp; notasi</h4><p>Saat t -&gt; inf, m'(t) -&gt; lambda/2 = 1/mu (sesuai Teorema Perpanjangan Kunci.).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi m'(0) dan limit m'(t) saat t -&gt; inf.</p>
<h4>Contoh &amp; latihan</h4><p>Di t = 0: m'(0) = (lambda/2)(1 - 1) = 0 (wajar: peluang dua kejadian eksponensial terjadi dalam selang sangat tipis sangat kecil.). Latihan: Bandingkan dengan proses Poisson m'(0) = lambda &gt; 0. Kunci: Poisson memiliki laju awal konstan lambda sejak t = 0.</p>
<h4>Batas Cakupan</h4><p>Audit turunan awal dan asimtotik m'(t).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 7.2.</p>
<h4>Kesalahan umum</h4><p>Salah menurunkan (1/4) e^{-2 lambda t} tanpa faktor -2 lambda.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan perilaku proses perpanjangan diskret (uji Bernoulli berulang dengan peluang p) di mana T_i ~ Geometri(p).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat bahwa E[N(n)] = n * p untuk setiap bilangan bulat n &gt;= 1.</p>
<h4>Poin bahasan</h4><p>T_i ~ Geometri(p) -&gt; mu = 1/p, N(n) ~ Binomial(n, p), sehingga m(n) = n p.</p>
<h4>Definisi &amp; notasi</h4><p>Pada waktu diskret, fungsi perpanjangan Geometri merupakan analog persis proses Poisson kontinu.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan sifat tak bermemori Geometri(p) vs Eksponensial(lambda).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan p = 0,25 (mu = 4 langkah): dalam n = 20 langkah, E[N(20)] = 20(0,25) = 5 kejadian dan Var(N(20)) = 20(0,25)(0,75) = 3,75. Latihan: Berapa peluang tepat 0 kejadian dalam 8 langkah pertama? Kunci: (0,75)^8 ≈ 0,1001 (10,0%).</p>
<h4>Batas Cakupan</h4><p>Analog diskret proses Poisson (Geometri-Binomial).</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 7.1.</p>
<h4>Kesalahan umum</h4><p>Memakai rumus Varians Poisson (5) untuk proses diskret Geometri (padahal 3,75.).</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tabel perbandingan tiga sebaran selang: Eksponensial, Erlang-2, dan Seragam[1, 3].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat langsung hubungan antara CV (koefisien variasi) dan suku koreksi orde dua m(t).</p>
<h4>Poin bahasan</h4><p>Koreksi = (CV^2 - 1) / 2.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus ringkas (CV^2 - 1) / 2 berlaku untuk semua sebaran kontinu non-lattice.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung CV^2 dan (CV^2 - 1)/2 untuk ketiga sebaran.</p>
<h4>Contoh &amp; latihan</h4><p>Eksponensial: CV^2 = 1 -&gt; koreksi = 0. Erlang-2: CV^2 = 0,5 -&gt; koreksi = -0,25. Seragam[1, 3]: mu = 2, Var = 4/12 = 1/3, CV^2 = 1/12 -&gt; koreksi = -11/24 ≈ -0,458. Latihan: Berapa koreksi orde dua untuk sebaran konstan (CV = 0) secara batas bawah? Kunci: (0 - 1)/2 = -0,50.</p>
<h4>Batas Cakupan</h4><p>Rumus universal koreksi perpanjangan (CV^2 - 1)/2.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menghitung kedatangan di Subbab E. Sumber: Ross (2023), Ch. 7.2.</p>
<h4>Kesalahan umum</h4><p>Mengira koreksi perpanjangan hanya bergantung pada nilai mu.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung kedatangan</h3></summary>
<p><strong>Catatan:</strong> Melatih penghitungan m(10) secara hampiran untuk komponen berumur Seragam[1, 3] tahun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menerapkan rumus t/mu + (CV^2 - 1)/2 secara tepat.</p>
<h4>Poin bahasan</h4><p>mu = 2, koreksi = -11/24 ≈ -0,458.</p>
<h4>Definisi &amp; notasi</h4><p>Hampiran sangat akurat pada t = 10 (= 5 kali rata-rata umur mu).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 10/2 - 0,458.</p>
<h4>Contoh &amp; latihan</h4><p>m(10) ≈ 5,000 - 0,458 = 4,542 penggantian. Latihan: Bandingkan dengan hampiran naif t/mu = 5,0. Kunci: Hampiran naif terlalu tinggi sekitar 0,46 penggantian (lebih dari 10%.).</p>
<h4>Batas Cakupan</h4><p>Latihan kuantitatif hampiran orde dua.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selang antar kejadian di Subbab F. Sumber: Ross (2023), Ch. 7.2.</p>
<h4>Kesalahan umum</h4><p>Lupa memperhitungkan suku koreksi -0,458 untuk komponen yang sangat teratur.</p>
</details>
<details>
<summary><h3>F. Memeriksa selang antar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa untuk komponen dengan sebaran Erlang-2 (lambda = 2), CV = 1/sqrt(2) ≈ 0,707 &lt; 1 menandakan lebih teratur dari Poisson.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi arti fisis CV &lt; 1 (aus/penuaan) vs CV = 1 (acak murni) vs CV &gt; 1 (bergerombol).</p>
<h4>Poin bahasan</h4><p>CV &lt; 1: lebih teratur. CV = 1: Poisson. CV &gt; 1: lebih acak/bergerombol.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai CV dari data selang waktu merupakan alat diagnostik pertama sebelum memilih model proses.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan kategori untuk tiga contoh CV: 0,3; 1,0; dan 2,1.</p>
<h4>Contoh &amp; latihan</h4><p>CV = 0,3 (lampu pabrik berkualitas -&gt; perpanjangan teratur). CV = 1,0 (kedatangan pelanggan -&gt; Poisson). CV = 2,1 (pesan media sosial viral -&gt; overdispersed). Latihan: Manakah dari ketiganya yang memiliki paradoks waktu inspeksi paling parah? Kunci: CV = 2,1 (selang terpilih = mu * (1 + CV^2) = 5,41 mu.).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 10 menuju perbandingan Poisson vs perpanjangan di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 menuju perbandingan komprehensif Poisson vs perpanjangan di Bab 11. Sumber: Ross (2023), Ch. 7.7.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan nilai CV = s/x_bar saat menganalisis data selang kedatangan.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Membandingkan Poisson dan perpanjangan</h2></summary>
<p><strong>Catatan:</strong> Bab 11 menyandingkan secara langsung proses Poisson dan proses perpanjangan umum agar pembaca tahu persis sifat mana yang tetap bertahan dan mana yang hilang.</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Membandingkan dua skenario berlaju sama 1/mu = 2/jam: A (Poisson, Exp(2)) dan B (Erlang-2, lambda = 4, mu = 0,5 jam).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat perbedaan tajam varians, koreksi m(t), dan peluang 0 kejadian pada selang t = 0,5 jam.</p>
<h4>Poin bahasan</h4><p>Keduanya punya mu = 0,5 jam (laju 2/jam).</p>
<h4>Definisi &amp; notasi</h4><p>Meski rata-rata jangka panjang identik (2/jam), perilaku jangka pendek keduanya sangat berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P(N(0,5) = 0) dan rata-rata waktu tunggu acak (inspeksi) untuk A dan B.</p>
<h4>Contoh &amp; latihan</h4><p>A (Poisson): P(N(0,5)=0) = e^{-1} = 0,368; tunggu acak = 0,5/2 * (1+1) = 0,50 jam (30 menit.). B (Erlang-2, CV^2=0,5): P(S_1 &gt; 0,5) = P(Poi(2)&lt;=1) = 3 e^{-2} = 0,406; tunggu acak = 0,25*(1+0,5) = 0,375 jam (22,5 menit.). Latihan: Mana yang memiliki waktu tunggu rata-rata penumpang datang acak lebih singkat? Kunci: B (Erlang-2, hemat 7,5 menit.) karena jadwalnya lebih teratur.</p>
<h4>Batas Cakupan</h4><p>Perbandingan kontras A (Poisson) vs B (Erlang-2).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 7.7.</p>
<h4>Kesalahan umum</h4><p>Mengira laju jangka panjang yang sama otomatis menghasilkan waktu tunggu yang sama.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat mana yang tetap berlaku di kedua proses (laju jangka panjang 1/mu) vs sifat yang hilang di perpanjangan umum (penambahan bebas, thinning, superposition).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencegah salah terapkan teorema khusus Poisson pada proses perpanjangan umum.</p>
<h4>Poin bahasan</h4><p>Bertahan: N(t)/t -&gt; 1/mu, renewal reward E[R]/E[T]. Hilang: penambahan bebas, superposition tetap Poisson, tak bermemori.</p>
<h4>Definisi &amp; notasi</h4><p>Menjumlahkan dua proses perpanjangan Erlang-2 TIDAK menghasilkan Erlang-2 lagi.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa empat operasi: laju limit, penambahan bebas, superposition, dan sifat tak bermemori.</p>
<h4>Contoh &amp; latihan</h4><p>Jika dua mesin dengan umur konstan 10 jam digabung, selang antar-kerusakan gabungan sama sekali bukan konstan maupun eksponensial. Latihan: Rumus mana yang tetap sah dipakai untuk kedua mesin gabungan bila biaya perbaikannya tetap? Kunci: Teorema renewal reward (laju biaya total = jumlah laju biaya tiap mesin.).</p>
<h4>Batas Cakupan</h4><p>Audit daftar sifat yang bertahan vs hilang.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 7.2-7.4.</p>
<h4>Kesalahan umum</h4><p>Menggunakan superposition Poisson saat menggabungkan dua proses perpanjangan Erlang.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan pohon keputusan pemilihan model: hitung CV data selang antar-kejadian dan uji indeks dispersi jumlah per jam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memilih antara Poisson atau Perpanjangan secara objektif berbasis data.</p>
<h4>Poin bahasan</h4><p>CV ≈ 1 dan D ≈ 1 -&gt; Poisson. CV != 1 (terutama &lt; 0,8 atau &gt; 1,2) -&gt; Perpanjangan umum.</p>
<h4>Definisi &amp; notasi</h4><p>Uji ganda (CV selang waktu DAN dispersi D hitungan) memberi keyakinan sangat kuat sebelum memodelkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun aturan tiga baris untuk data lapangan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika 100 selang waktu memberi rata-rata 10 menit dan SD 3 menit -&gt; CV = 0,30 -&gt; WAJIB proses perpanjangan. Jika SD = 9,8 menit -&gt; CV = 0,98 -&gt; proses Poisson sangat cocok. Latihan: Apa dampak bila data CV = 0,30 dipaksa memakai Poisson? Kunci: Menaksir waktu tunggu dan risiko antrean jauh lebih tinggi dari kenyataan.</p>
<h4>Batas Cakupan</h4><p>Kriteria pemilihan model berbasis CV.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 5.3 &amp; 7.1.</p>
<h4>Kesalahan umum</h4><p>Memakai Poisson secara otomatis tanpa mengukur SD selang waktu.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel perbandingan 5 baris antara Proses Poisson dan Proses Perpanjangan Umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki rujukan tunggal pembanding kedua proses.</p>
<h4>Poin bahasan</h4><p>Baris: Sebaran T | CV | Tak Bermemori | m(t) | Laju Limit.</p>
<h4>Definisi &amp; notasi</h4><p>Menampilkan kelima atribut berdampingan memperlihatkan persis apa yang berubah saat melepas asumsi eksponensial.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi kedua kolom untuk seluruh 5 baris.</p>
<h4>Contoh &amp; latihan</h4><p>Sebaran T: Exp(lambda) vs Umum F. CV: tepat 1 vs bebas. Tak bermemori: Ya vs Tidak. m(t): lambda t vs t/mu + koreksi. Laju limit: lambda vs 1/mu. Latihan: Di baris mana kedua kolom selalu bernilai sama secara struktur? Kunci: Laju limit N(t)/t -&gt; 1/mu.</p>
<h4>Batas Cakupan</h4><p>Tabel pembanding lima baris Poisson vs perpanjangan.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selang antar kejadian di Subbab E. Sumber: Ross (2023), Ch. 7.1-7.2.</p>
<h4>Kesalahan umum</h4><p>Mengisi kolom m(t) perpanjangan umum sebagai t/mu saja.</p>
</details>
<details>
<summary><h3>E. Memeriksa selang antar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa varians waktu tunggu inspeksi menurun seiring makin kecilnya CV selang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi manfaat operasional membuat jadwal kedatangan makin seragam (menekan CV).</p>
<h4>Poin bahasan</h4><p>E[T_tunggu] = (mu / 2) * (1 + CV^2).</p>
<h4>Definisi &amp; notasi</h4><p>Rumus cantik ini menyatukan semua kasus: CV=0 -&gt; mu/2; CV=1 -&gt; mu; CV&gt;1 -&gt; &gt; mu.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi CV = 0; 0,5; 1,0; dan 2,0 untuk mu = 10 menit.</p>
<h4>Contoh &amp; latihan</h4><p>CV=0: 5,0 menit. CV=0,5: 6,25 menit. CV=1,0: 10,0 menit. CV=2,0: 25,0 menit. Latihan: Mengapa memangkas ketidakteraturan jadwal bus dari CV=1 ke CV=0 memangkas waktu tunggu penumpang tepat setengahnya? Kunci: Karena faktor (1 + CV^2) turun dari 2 menjadi 1.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 11 menuju kesalahan umum proses Poisson di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 menuju daftar kesalahan umum proses Poisson di Bab 12. Sumber: Ross (2023), Ch. 7.7.</p>
<h4>Kesalahan umum</h4><p>Mengira waktu tunggu rata-rata penumpang tidak bergantung pada varians selang bus.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum proses Poisson</h2></summary>
<p><strong>Catatan:</strong> Bab 12 membedah tiga kekeliruan paling sering muncul: tertukar laju dan selang rata-rata, lupa satuan waktu, serta menganggap semua perpanjangan adalah Poisson.</p>
<details>
<summary><h3>A. Tertukar laju dan selang rata-rata</h3></summary>
<p><strong>Catatan:</strong> Mengoreksi kekeliruan memasukkan angka 'rata-rata tiap 10 menit' langsung sebagai lambda = 10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan 'jumlah per waktu' (lambda) dari 'waktu per kejadian' (1/lambda).</p>
<h4>Poin bahasan</h4><p>lambda = 1 / E[T] (berdimensi kejadian/waktu).</p>
<h4>Definisi &amp; notasi</h4><p>Selalu periksa kalimat soal: 'rata-rata 10 panggilan per jam' -&gt; lambda = 10/jam; 'rata-rata setiap 10 menit' -&gt; E[T] = 10 menit -&gt; lambda = 6/jam.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis kata 'per' di belakang angka yang diketahui untuk mengidentifikasi apakah ia lambda atau E[T].</p>
<h4>Contoh &amp; latihan</h4><p>Soal: 'Bus datang rata-rata setiap 15 menit.' Salah: lambda = 15/jam. Benar: E[T] = 15 menit = 0,25 jam -&gt; lambda = 4/jam. Latihan: Jika pelanggan datang rata-rata tiap 4 menit, berapa lambda dalam satuan per jam? Kunci: 60 / 4 = 15 pelanggan/jam.</p>
<h4>Batas Cakupan</h4><p>Pembedaan tegas lambda vs E[T] = 1/lambda.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju lupa satuan waktu di Subbab B. Sumber: Ross (2023), Ch. 5.2-5.3.</p>
<h4>Kesalahan umum</h4><p>Memasukkan angka menit antar-kejadian langsung ke rumus e^{-lambda t}.</p>
</details>
<details>
<summary><h3>B. Lupa satuan waktu</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan kerusakan besar perhitungan e^{-lambda t} saat lambda dalam jam dikalikan t dalam menit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca wajib selalu melakukan pembatalan satuan [kejadian/satuan] x [satuan] = tak berdimensi.</p>
<h4>Poin bahasan</h4><p>mu = lambda * t harus tak berdimensi.</p>
<h4>Definisi &amp; notasi</h4><p>Menulis e^{-lambda t} tanpa menyamakan satuan menghasilkan angka mustahil seperti e^{-60} ≈ 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi t ke satuan penyebut lambda sebelum mengalikan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika lambda = 3/jam dan t = 20 menit: salah -&gt; mu = 3 * 20 = 60. Benar -&gt; t = 20/60 = 1/3 jam -&gt; mu = 3 * (1/3) = 1. Latihan: Hitung P(N(20 menit) = 0) dengan benar. Kunci: e^{-1} ≈ 0,3679 (bukan e^{-60} = 0.).</p>
<h4>Batas Cakupan</h4><p>Audit pembatalan satuan pada mu = lambda * t.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju salah samakan perpanjangan di Subbab C. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Tidak menuliskan satuan jam atau menit pada baris hitung mu.</p>
</details>
<details>
<summary><h3>C. Menganggap perpanjangan sama dengan Poisson</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bahaya memakai rumus e^{-lambda t} pada komponen aus atau kedatangan terjadwal ketat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali bahwa komponen dengan usia terbatas (misal aki 2-3 tahun) tidak mematuhi sifat tak bermemori.</p>
<h4>Poin bahasan</h4><p>T ~ Normal(24, 3^2) bulan -&gt; CV = 0,125 (BUKAN 1.).</p>
<h4>Definisi &amp; notasi</h4><p>Memakai Poisson pada komponen aus menghasilkan taksiran peluang gagal dini yang sangat terlalu tinggi.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan P(rusak &lt; 12 bulan) untuk aki Normal(24, 3^2) vs Eksponensial(mu = 24).</p>
<h4>Contoh &amp; latihan</h4><p>Normal(24, 3^2): Z = (12 - 24)/3 = -4 -&gt; peluang rusak &lt; 12 bulan ≈ 0,003%. Eksponensial(1/24): 1 - e^{-0,5} = 39,3% (MELESET lebih dari 10.000x lipat.). Latihan: Mengapa aki baru jauh lebih aman dalam 12 bulan pertama dibanding aki eksponensial? Kunci: Karena aki memiliki laju gagal meningkat seiring usia (wear-out), bukan konstan.</p>
<h4>Batas Cakupan</h4><p>Bukti dramatis bahaya salah pakai Poisson pada komponen aus.</p>
<h4>Keterkaitan</h4><p>Menuju SOP perbaikan di Subbab D. Sumber: Ross (2023), Ch. 7.1.</p>
<h4>Kesalahan umum</h4><p>Menggunakan distribusi Eksponensial untuk masa pakai baterai/ban yang sudah jelas aus.</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Menyusun ceklis 4 langkah wajib sebelum memakai rumus Poisson.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memvalidasi seluruh asumsi dan satuan secara cepat.</p>
<h4>Poin bahasan</h4><p>Ceklis: (1) uji apakah laju konstan &amp; tak bermemori (CV ≈ 1); (2) pastikan mana lambda vs E[T]; (3) samakan satuan t; (4) cek modus &amp; rasio P(k)/P(k-1).</p>
<h4>Definisi &amp; notasi</h4><p>Keempat langkah menangkap seluruh sumber kesalahan paling fatal dalam analisis kedatangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan berurutan setiap kali membaca soal atau dataset baru.</p>
<h4>Contoh &amp; latihan</h4><p>Sebelum menghitung P(N(10 menit) = 2), periksa: satuan lambda sama dengan menit, CV ≈ 1, lalu hitung mu = lambda * 10. Latihan: Apa langkah koreksi bila data memiliki CV = 0,2? Kunci: Ganti model ke proses perpanjangan dengan distribusi ber-CV kecil (Normal/Weibull/Erlang).</p>
<h4>Batas Cakupan</h4><p>SOP validasi empat langkah proses Poisson.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab E. Sumber: Ross (2023), Ch. 5.3 &amp; 7.1.</p>
<h4>Kesalahan umum</h4><p>Melewatkan pengecekan satuan sebelum memakai e^{-mu}.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tiga kesalahan dan bukti angkanya sebagai pengingat sebelum masuk ke paket latihan Bab 13 dan 14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki blok pengingat praktis untuk menghindari kesalahan klasik.</p>
<h4>Poin bahasan</h4><p>Tiga pasang (Jebakan -&gt; Koreksi).</p>
<h4>Definisi &amp; notasi</h4><p>Menjaga satuan konsisten adalah kebiasaan wajib di setiap soal waktu kontinu.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis ringkasan singkat untuk ketiga poin Subbab A sampai C.</p>
<h4>Contoh &amp; latihan</h4><p>1. 'Tiap 15 menit' berarti E[T]=15 menit (lambda=4/jam). 2. Samakan satuan t dan lambda sebelum menghitung mu. 3. Jangan pakai Eksponensial untuk barang aus (CV &lt;&lt; 1). Latihan: Jika E[T] = 0,5 jam, berapa P(N(2 jam) = 0)? Kunci: lambda = 2/jam -&gt; mu = 4 -&gt; e^{-4} ≈ 0,0183.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 12 menuju latihan banyak kejadian di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 menuju paket latihan banyak kejadian di Bab 13. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Menghitung mu = 0,5 * 2 = 1 alih-alih (1/0,5) * 2 = 4.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Latihan banyak kejadian</h2></summary>
<p><strong>Catatan:</strong> Bab 13 menyediakan latihan menghitung banyaknya kejadian Poisson dalam 1 jam, 2 jam, soal campuran bersyarat, dan pembahasan lengkap.</p>
<details>
<summary><h3>A. Soal satu jam</h3></summary>
<p><strong>Catatan:</strong> Dua soal menghitung peluang kedatangan tepat 0, tepat 2, dan &gt;= 3 dalam 1 jam untuk lambda = 3/jam dan lambda = 5/jam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terlatih memakai faktor e^{-mu} dan rekursi cepat.</p>
<h4>Poin bahasan</h4><p>lambda = 3 -&gt; mu = 3; lambda = 5 -&gt; mu = 5.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan komplemen 1 - P(N &lt;= 2) untuk menghitung P(N &gt;= 3).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P(0), P(1), P(2) lalu kurangi dari 1.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1 (mu = 3, e^{-3} = 0,0498): P(0)=0,050; P(2)=0,224; P(&gt;=3) = 1 - (0,050+0,149+0,224) = 0,577 (57,7%.). Latihan: Hitung P(0), P(2), dan P(&gt;=3) untuk mu = 5 (e^{-5} = 0,00674). Kunci: P(0)=0,0067; P(2)=0,0842; P(&gt;=3) = 1 - (0,0067+0,0337+0,0842) = 0,8754 (87,5%).</p>
<h4>Batas Cakupan</h4><p>Latihan dasar satu jam pada dua nilai lambda.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 menuju soal dua jam di Subbab B. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangi P(0) dan P(1) saat mencari P(N &gt;= 3).</p>
</details>
<details>
<summary><h3>B. Soal dua jam</h3></summary>
<p><strong>Catatan:</strong> Menghitung peluang dalam selang 2 jam (lambda = 2/jam -&gt; mu = 4) termasuk pengondisian bersyarat maju dan mundur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil membedakan Poisson maju dari Binomial mundur.</p>
<h4>Poin bahasan</h4><p>mu = 2 * 2 = 4; maju: P(N(3)=6 | N(1)=2); mundur: P(N(1)=3 | N(4)=8).</p>
<h4>Definisi &amp; notasi</h4><p>Keduanya memiliki selang berbeda dan distribusi yang sama sekali berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Poisson(mu = 4) untuk maju dan Binomial(n = 8, p = 1/4) untuk mundur.</p>
<h4>Contoh &amp; latihan</h4><p>Maju: P(N(3)-N(1)=4) = e^{-4} * 4^4 / 24 = 0,01832 * 256 / 24 = 0,1954 (19,5%). Mundur: C(8, 3)(1/4)^3(3/4)^5 = 56 x 243 / 65.536 = 0,2076 (20,8%). Latihan: Berapa rata-rata jumlah kejadian di jam pertama jika diketahui ada 8 kejadian dalam 4 jam? Kunci: 8 * (1/4) = 2 kejadian.</p>
<h4>Batas Cakupan</h4><p>Latihan pengondisian maju vs mundur.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan nilai mu = 4 juga pada soal mundur.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan superposition dan thinning: pria (4/jam) dan wanita (6/jam) masuk toko, 25% dari seluruh pengunjung membeli.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung laju total pembeli dalam 1 jam dan peluang &gt;= 1 pembeli dalam 30 menit.</p>
<h4>Poin bahasan</h4><p>lambda_tot = 4 + 6 = 10/jam -&gt; lambda_beli = 0,25 * 10 = 2,5/jam.</p>
<h4>Definisi &amp; notasi</h4><p>Kedua operasi superposition lalu thinning tetap menghasilkan proses Poisson.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung mu_beli pada t = 0,5 jam lalu evaluasi 1 - e^{-mu_beli}.</p>
<h4>Contoh &amp; latihan</h4><p>Pada t = 0,5 jam: mu_beli = 2,5 * 0,5 = 1,25. Peluang &gt;= 1 pembeli = 1 - e^{-1,25} = 1 - 0,2865 = 0,7135 (71,4%.). Latihan: Berapa peluang ada tepat 3 pembeli dalam 2 jam? Kunci: mu = 5 -&gt; e^{-5} * 125 / 6 ≈ 0,1404 (14,0%).</p>
<h4>Batas Cakupan</h4><p>Gabungan operasi superposition dan thinning.</p>
<h4>Keterkaitan</h4><p>Menuju pembahasan lengkap di Subbab D. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Mengalikan p = 0,25 hanya ke salah satu jenis pengunjung.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi rasio antar-suku dan jumlah peluang kumulatif untuk Soal 13A (mu = 3) dan 13C (mu = 1,25).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit sendiri ketelitian desimal seluruh jawaban latihan.</p>
<h4>Poin bahasan</h4><p>Verifikasi: P(k)/P(k-1) = mu/k dan P(0) = e^{-mu}.</p>
<h4>Definisi &amp; notasi</h4><p>Uji rasio cepat langsung mendeteksi salah hitung pangkat atau faktorial.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa Soal 13C: P(N_beli(0,5) = 0) + P(N_beli(0,5) &gt;= 1) == 1.</p>
<h4>Contoh &amp; latihan</h4><p>0,2865 + 0,7135 = 1,0000 (eksak.). Untuk mu = 5: P(3)/P(2) = 5/3; 0,1404/0,0842 = 1,667 (eksak.). Latihan: Hitung P(N_beli(0,5) = 1) dari P(0) = 0,2865. Kunci: 1,25 * 0,2865 = 0,3581.</p>
<h4>Batas Cakupan</h4><p>Verifikasi rasio dan komplemen jawaban latihan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menghitung kedatangan di Subbab E. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Lupa melakukan uji rasio pada P(3)/P(2).</p>
</details>
<details>
<summary><h3>E. Latihan menghitung kedatangan</h3></summary>
<p><strong>Catatan:</strong> Melatih pendekatan Normal untuk menghitung P(N(10) &gt;= 60) pada lambda = 5/jam (mu = 50).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terlatih menggunakan SD = sqrt(50) ≈ 7,071 dan skor Z.</p>
<h4>Poin bahasan</h4><p>mu = 50; SD = sqrt(50) = 7,071.</p>
<h4>Definisi &amp; notasi</h4><p>Pada mu = 50, distribusi Poisson sangat simetris sehingga hampiran Normal sangat akurat.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Z = (59,5 - 50) / 7,071 dengan koreksi kekontinuan.</p>
<h4>Contoh &amp; latihan</h4><p>Z = 9,5 / 7,071 ≈ 1,34 -&gt; P(Z &gt;= 1,34) ≈ 0,0901 (9,0%.). Latihan: Hitung Z tanpa koreksi (60 - 50)/7,071. Kunci: Z = 1,41 -&gt; sekitar 7,9%.</p>
<h4>Batas Cakupan</h4><p>Latihan hampiran Normal pada mu besar.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selang antar kejadian di Subbab F. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Membagi (60 - 50) dengan 50 alih-alih sqrt(50).</p>
</details>
<details>
<summary><h3>F. Memeriksa selang antar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa kejadian N(10) &gt;= 60 sama persis dengan S_60 &lt;= 10 (waktu tiba kejadian ke-60 kurang dari atau sama dengan 10 jam).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi dualitas antara hitungan (Poisson) dan waktu tunggu (Erlang-60).</p>
<h4>Poin bahasan</h4><p>{N(10) &gt;= 60} &lt;=&gt; {S_60 &lt;= 10}.</p>
<h4>Definisi &amp; notasi</h4><p>Rata-rata S_60 adalah 60/5 = 12 jam (di atas 10 jam.), sehingga wajar peluangnya kecil (~9%).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek E[S_60] = 60/5 = 12 dan SD[S_60] = sqrt(60)/5 = 1,549.</p>
<h4>Contoh &amp; latihan</h4><p>Skor Z dari sisi waktu: (10 - 12)/1,549 = -1,29 -&gt; P(S_60 &lt;= 10) ≈ 9,8% (sangat dekat dengan 9,0% dari sisi hitungan.). Latihan: Mengapa kedua pendekatan Normal memberi angka hampir sama (~9-10%)? Kunci: Karena dualitas eksak {N(10) &gt;= 60} &lt;=&gt; {S_60 &lt;= 10}.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 13 menuju latihan selang antar-kedatangan di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 menuju paket latihan selang antar-kedatangan di Bab 14. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangi 1 pada dualitas {N(t) &lt; k} &lt;=&gt; {S_k &gt; t}.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan selang antar kedatangan</h2></summary>
<p><strong>Catatan:</strong> Bab 14 menyediakan paket latihan khusus menghitung peluang waktu tunggu Eksponensial, Erlang (kejadian ke-k), soal campuran, dan pembahasan.</p>
<details>
<summary><h3>A. Soal eksponensial</h3></summary>
<p><strong>Catatan:</strong> Menghitung P(T &gt; 6), P(2 &lt; T &lt; 6), dan sifat tak bermemori P(T &gt; 8 | T &gt; 5) untuk lambda = 0,25/menit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terlatih memakai F(t) = 1 - e^{-lambda t} dan S(t) = e^{-lambda t}.</p>
<h4>Poin bahasan</h4><p>lambda = 0,25/mnt -&gt; E[T] = 4 menit.</p>
<h4>Definisi &amp; notasi</h4><p>Sifat tak bermemori menyederhanakan P(T &gt; 8 | T &gt; 5) menjadi P(T &gt; 3).</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan t = 2, 3, 6 ke e^{-0,25 t}.</p>
<h4>Contoh &amp; latihan</h4><p>P(T &gt; 6) = e^{-1,5} = 0,2231. P(2 &lt; T &lt; 6) = e^{-0,5} - e^{-1,5} = 0,6065 - 0,2231 = 0,3834. P(T &gt; 8 | T &gt; 5) = e^{-0,75} = 0,4724. Latihan: Berapa median waktu tunggu untuk lambda = 0,25/mnt? Kunci: ln(2) / 0,25 = 2,77 menit.</p>
<h4>Batas Cakupan</h4><p>Latihan inti distribusi Eksponensial.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 menuju soal kejadian ke-k di Subbab B. Sumber: Ross (2023), Ch. 5.2.</p>
<h4>Kesalahan umum</h4><p>Menghitung P(T &gt; 8 | T &gt; 5) sebagai e^{-2} alih-alih e^{-0,75}.</p>
</details>
<details>
<summary><h3>B. Soal kejadian ke-k</h3></summary>
<p><strong>Catatan:</strong> Menghitung P(S_3 &lt;= 10) dan E[S_3], SD[S_3] untuk lambda = 0,25/menit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengubah P(S_3 &lt;= 10) menjadi 1 - P(N(10) &lt;= 2).</p>
<h4>Poin bahasan</h4><p>mu = 0,25 * 10 = 2,5 (e^{-2,5} ≈ 0,08208).</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah tiga peubah eksponensial menurunkan CV dari 100% ke 57,7%.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P(N(10) &lt;= 2) lalu kurangi dari 1.</p>
<h4>Contoh &amp; latihan</h4><p>P(N&lt;=2) = 0,08208 * (1 + 2,5 + 6,25/2) = 0,08208 * 6,625 = 0,5438. Jadi P(S_3 &lt;= 10) = 1 - 0,5438 = 0,4562 (45,6%.). E[S_3] = 3/0,25 = 12 menit; SD = sqrt(3)/0,25 = 6,93 menit. Latihan: Berapa peluang kejadian ke-2 tiba dalam &lt;= 10 menit? Kunci: 1 - e^{-2,5}(1 + 2,5) = 1 - 0,2873 = 0,7127 (71,3%).</p>
<h4>Batas Cakupan</h4><p>Latihan dualitas waktu kejadian ke-3 (Erlang-3).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Lupa bahwa S_3 &lt;= 10 berarti N(10) &gt;= 3 (bukan N(10) &lt;= 3).</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Dua server paralel melayani secara independen: A (lambda_A = 4/jam) dan B (lambda_B = 6/jam). Hitung peluang keduanya belum selesai dalam 6 menit (0,1 jam).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menggabungkan konsep min(T_A, T_B) ~ Exp(lambda_A + lambda_B) dengan peluang mendahului.</p>
<h4>Poin bahasan</h4><p>T_min ~ Exp(10/jam); t = 0,1 jam -&gt; mu = 1.</p>
<h4>Definisi &amp; notasi</h4><p>Keduanya belum selesai dalam 6 menit tepat sama dengan min(T_A, T_B) &gt; 0,1 jam.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung e^{-10 * 0,1} dan peluang A selesai duluan.</p>
<h4>Contoh &amp; latihan</h4><p>P(T_min &gt; 6 menit) = e^{-1} = 0,3679 (36,8%.). Peluang A selesai lebih dulu dari B = 4/10 = 40%. Latihan: Berapa rata-rata waktu sampai salah satu server selesai duluan? Kunci: 1/10 jam = 6 menit.</p>
<h4>Batas Cakupan</h4><p>Latihan kompetisi dua server eksponensial.</p>
<h4>Keterkaitan</h4><p>Menuju pembahasan lengkap di Subbab D. Sumber: Ross (2023), Ch. 5.2.</p>
<h4>Kesalahan umum</h4><p>Menghitung peluang A selesai dulu sebagai 6/10 (terbalik.).</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi angka P(S_3 &lt;= 10) = 0,4562 pada Subbab 14B dengan membandingkan terhadap E[S_3] = 12 menit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan kewajaran angka peluang menggunakan posisi t terhadap rata-rata.</p>
<h4>Poin bahasan</h4><p>t = 10 &lt; E[S_3] = 12.</p>
<h4>Definisi &amp; notasi</h4><p>Karena distribusi miring ke kanan, peluang berada di bawah rata-rata berkisar sedikit di atas atau dekat 0,45-0,55 (pada mu=2,5 didapat 0,456 -&gt; sangat wajar.).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan juga P(S_2 &lt;= 10) = 0,7127 &gt; P(S_3 &lt;= 10) = 0,4562.</p>
<h4>Contoh &amp; latihan</h4><p>Tentu kejadian ke-2 lebih mungkin selesai dalam 10 menit daripada kejadian ke-3 (0,713 &gt; 0,456). Latihan: Cek apakah 1 - e^{-1} = 0,6321 (Subbab 14C) adalah peluang minimal satu server selesai dalam 6 menit. Kunci: Ya, 1 - 0,3679 = 0,6321.</p>
<h4>Batas Cakupan</h4><p>Audit kewajaran urutan peluang S_1, S_2, S_3.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selang antar kejadian di Subbab E. Sumber: Ross (2023), Ch. 5.2.</p>
<h4>Kesalahan umum</h4><p>Tidak memeriksa monotonisitas P(S_2 &lt;= t) &gt; P(S_3 &lt;= t).</p>
</details>
<details>
<summary><h3>E. Memeriksa selang antar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memeriksa nilai peluang T_min = min(T_A, T_B) &gt; 6 menit dengan mengalikan P(T_A &gt; 0,1) * P(T_B &gt; 0,1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi konsistensi rumus min dua eksponensial dengan sifat independensi.</p>
<h4>Poin bahasan</h4><p>e^{-4*0,1} * e^{-6*0,1} = e^{-0,4} * e^{-0,6} = e^{-1,0}.</p>
<h4>Definisi &amp; notasi</h4><p>Perkalian ini langsung membuktikan rumus laju gabungan lambda_A + lambda_B.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi kedua eksponensial lalu kalikan.</p>
<h4>Contoh &amp; latihan</h4><p>0,6703 * 0,5488 = 0,3679 (identik tepat dengan e^{-1} di Subbab 14C.). Latihan: Bagaimana jika ada server ke-3 C (lambda_C = 2/jam)? Kunci: Laju gabungan 12/jam -&gt; P(semua &gt; 6 menit) = e^{-1,2} ≈ 0,3012.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 14 menuju soal cerita kedatangan kendaraan di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 menuju soal cerita kedatangan kendaraan di Bab 15. Sumber: Ross (2023), Ch. 5.2.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan peluang P(T_A &gt; 0,1) + P(T_B &gt; 0,1).</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita kedatangan kendaraan</h2></summary>
<p><strong>Catatan:</strong> Bab 15 menerapkan seluruh alat proses Poisson pada studi lalu lintas gerbang tol: menaksir laju, menghitung antrean kosong, dan memisahkan jenis kendaraan.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Mengekstrak data pengamatan 3 jam di gerbang tol: 180 kendaraan melintas (144 mobil pribadi = 80%, 36 truk = 20%).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung laju total, laju mobil, dan laju truk dalam satuan per menit.</p>
<h4>Poin bahasan</h4><p>lambda_tot = 180 / 180 menit = 1,0 kendaraan/menit.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan sifat thinning untuk memisahkan lambda_mobil = 0,8/mnt dan lambda_truk = 0,2/mnt.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi 3 jam menjadi 180 menit terlebih dulu agar laju mudah dibaca per menit.</p>
<h4>Contoh &amp; latihan</h4><p>Data: lambda_tot = 1,0/mnt (60/jam); lambda_mobil = 0,8/mnt (48/jam); lambda_truk = 0,2/mnt (12/jam). Latihan: Berapa rata-rata jarak antar-kedatangan truk? Kunci: 1 / 0,2 = 5 menit.</p>
<h4>Batas Cakupan</h4><p>Ekstraksi dan penapisan laju lalu lintas gerbang tol.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 menuju perhitungan di Subbab B. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Membagi 180 dengan 3 lalu menulis satuan sebagai per menit (salah 60x.).</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung peluang tidak ada truk selama 10 menit, tepat 3 kendaraan dalam 2 menit, dan &gt;= 2 truk diberikan 5 kendaraan tiba.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menggabungkan Poisson, Eksponensial, dan Binomial bersyarat dalam satu kasus.</p>
<h4>Poin bahasan</h4><p>mu_truk(10) = 2; mu_tot(2) = 2; Bin(n=5, p=0,2).</p>
<h4>Definisi &amp; notasi</h4><p>Setiap pertanyaan memakai sub-alat yang paling ringkas dan akurat.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan ketiga pertanyaan secara berurutan.</p>
<h4>Contoh &amp; latihan</h4><p>(1) P(tidak ada truk 10 menit) = e^{-2} = 0,1353 (13,5%). (2) P(3 kendaraan 2 menit) = e^{-2} * 8/6 = 0,1804 (18,0%). (3) P(&gt;=2 truk | N=5) = 1 - [0,8^5 + 5(0,2)(0,8)^4] = 1 - (0,3277 + 0,4096) = 0,2627 (26,3%.). Latihan: Berapa peluang kendaraan pertama yang datang dalam 1 menit adalah truk? Kunci: P(N(1)&gt;=1) * 0,2 = (1 - e^{-1})(0,2) = 0,1264 (12,6%).</p>
<h4>Batas Cakupan</h4><p>Tiga perhitungan terpadu gerbang tol.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Melupakan syarat P(N(1) &gt;= 1) saat ditanya peluang kedatangan pertama adalah truk dalam 1 menit.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan rekomendasi jalur khusus truk: jika 1 gardu tol hanya mampu melayani 15 truk/jam, beban truk 12/jam menghasilkan utilisasi 80%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengaitkan laju thinning truk dengan perencanaan kapasitas fisik gardu tol.</p>
<h4>Poin bahasan</h4><p>rho_truk = 12 / 15 = 80%.</p>
<h4>Definisi &amp; notasi</h4><p>Utilisasi 80% masih stabil namun berisiko antre panjang bila terjadi lonjakan jam sibuk.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan laju tiba truk (12/jam) terhadap kapasitas layanan (15/jam).</p>
<h4>Contoh &amp; latihan</h4><p>Pada jam biasa, gardu khusus truk aman (80%). Namun bila jam sibuk menaikkan laju tiba sebesar 30% (ke 15,6/jam &gt; 15/jam), antrean truk akan tumbuh tak terbatas. Latihan: Berapa gardu minimum agar jam sibuk 15,6 truk/jam terlayani stabil? Kunci: Minimal 2 gardu truk (kapasitas 30/jam).</p>
<h4>Batas Cakupan</h4><p>Penghubung laju Poisson ke keputusan kapasitas gardu.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan di Subbab D. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Hanya merancang kapasitas gardu untuk rata-rata harian tanpa memperhitungkan jam sibuk.</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kelayakan asumsi Poisson stasioner selama 3 jam pengamatan dengan membandingkan hitungan per jam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengenali bahwa bila jam 1 = 30 kendaraan, jam 2 = 60, jam 3 = 90, proses bersifat non-homogen.</p>
<h4>Poin bahasan</h4><p>Pengamatan per jam idealnya berfluktuasi di sekitar 60 +/- 7,7 (SD = sqrt(60)).</p>
<h4>Definisi &amp; notasi</h4><p>Fluktuasi 30 sampai 90 (+-30 = +-3,9 SD.) membantah asumsi laju konstan stasioner.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan rentang data aktual per jam terhadap 60 +/- 2 * sqrt(60) = [44,5; 75,5].</p>
<h4>Contoh &amp; latihan</h4><p>Jika ketiga jam mencatat [54, 65, 61]: semuanya jatuh rapi di dalam [44,5; 75,5] -&gt; asumsi Poisson homogen sangat sah. Latihan: Apa tanda bahwa lalu lintas membutuhkan model Poisson non-homogen lambda(t)? Kunci: Saat jumlah kendaraan per jam berubah sistematis (pagi padat, siang sepi, sore padat).</p>
<h4>Batas Cakupan</h4><p>Uji stasioneritas laju per jam terhadap +/- 2 sqrt(lambda).</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab E. Sumber: Ross (2023), Ch. 5.4.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan jam sibuk dan jam sepi menjadi satu rata-rata konstan lambda.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan data gerbang tol dalam format: Segmen | lambda (/jam) | P(0 dalam 10 menit) | Catatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki laporan ringkas lalu lintas siap guna.</p>
<h4>Poin bahasan</h4><p>Tiga baris (Total, Mobil, Truk).</p>
<h4>Definisi &amp; notasi</h4><p>Pencatatan satuan konsisten (/jam) mencegah kebingungan saat dibandingkan dengan kapasitas gardu.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi ketiga baris untuk t = 1/6 jam (10 menit).</p>
<h4>Contoh &amp; latihan</h4><p>Total: 60/jam | e^{-10} ≈ 0,0045% | sangat sibuk. Mobil: 48/jam | e^{-8} ≈ 0,034% | dominan. Truk: 12/jam | e^{-2} = 13,5% | pantau jam sibuk. Latihan: Berapa rata-rata jarak antar-kendaraan total? Kunci: 60/60 = 1 menit.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 15 menuju penaksiran laju kedatangan di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 menuju penaksiran statistik laju kedatangan di Bab 16. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Tidak menyertakan pengujian stasioneritas pada laporan lapangan.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Menaksir laju kedatangan</h2></summary>
<p><strong>Catatan:</strong> Bab 16 menjelaskan cara menaksir parameter lambda dari data pengamatan berhingga (lambda_topi = k / T) beserta selang kepercayaannya.</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Menaksir lambda dari pengamatan k = 100 kejadian dalam T = 4 jam (lambda_topi = 25/jam) dan menghitung galat baku SE = sqrt(k) / T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran titik dan selang kepercayaan 95% untuk lambda.</p>
<h4>Poin bahasan</h4><p>lambda_topi = k / T; SE = sqrt(lambda_topi / T) = sqrt(k) / T; CI 95% ≈ lambda_topi +/- 1,96 SE.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk k kecil (k &lt; 20), pendekatan Normal kurang simetris dan selang eksak Chi-square lebih tepat.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung lambda_topi = 100/4 = 25, SE = 10/4 = 2,5, lalu CI 95% = 25 +/- 1,96(2,5).</p>
<h4>Contoh &amp; latihan</h4><p>Taksiran: 25/jam; SE = 2,5/jam; CI 95% = [20,1; 29,9] kejadian/jam. Latihan: Jika waktu pengamatan diperpanjang 4x menjadi T = 16 jam (mendapat k = 400), berapa SE dan CI 95% barunya? Kunci: SE = 20/16 = 1,25/jam -&gt; CI 95% = [22,55; 27,45] (menyempit tepat setengahnya.).</p>
<h4>Batas Cakupan</h4><p>Estimator titik dan selang kepercayaan 95% untuk lambda.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 menuju pemeriksaan kewajaran di Subbab B. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Membagi sqrt(lambda_topi) dengan k alih-alih T.</p>
</details>
<details>
<summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi batas fisik bawah CI &gt; 0 dan membandingkan lebar relatif selang (1,96 / sqrt(k)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa ketelitian relatif taksiran lambda hanya bergantung pada TOTAL kejadian k yang diamati.</p>
<h4>Poin bahasan</h4><p>Galat relatif 95% = 1,96 / sqrt(k).</p>
<h4>Definisi &amp; notasi</h4><p>Mengamati 100 kejadian dalam 1 jam memberikan ketelitian relatif sama persis (19,6%) dengan 100 kejadian dalam 1 tahun.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung galat relatif 1,96 / sqrt(k) untuk k = 16, 100, dan 400.</p>
<h4>Contoh &amp; latihan</h4><p>k=16: galat relatif 49,0% (sangat kasar.). k=100: 19,6%. k=400: 9,8%. Latihan: Berapa banyak kejadian k yang harus diamati agar galat relatif 95% turun menjadi &lt;= 5%? Kunci: 1,96 / sqrt(k) &lt;= 0,05 -&gt; sqrt(k) &gt;= 39,2 -&gt; k &gt;= 1.537 kejadian.</p>
<h4>Batas Cakupan</h4><p>Hukum galat relatif 1,96 / sqrt(k).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Memakai T kecil dan k = 4 lalu berharap CI Normal akurat.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan cara menentukan lama pengamatan minimum T* untuk mencapai target galat relatif epsilon pada perkiraan awal lambda_0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merencanakan durasi survei lalu lintas atau layanan sebelum turun ke lapangan.</p>
<h4>Poin bahasan</h4><p>T* &gt;= (1,96 / epsilon)^2 / lambda_0.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus ini menjamin rata-rata terkumpul cukup banyak kejadian k* = (1,96 / epsilon)^2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung T* bila perkiraan awal lambda_0 = 20/jam dan target galat relatif epsilon = 0,10 (10%).</p>
<h4>Contoh &amp; latihan</h4><p>k* = (1,96 / 0,10)^2 = 384,16 -&gt; 385 kejadian. Dengan lambda_0 = 20/jam: T* = 385 / 20 = 19,25 jam pengamatan. Latihan: Jika laju sebenarnya dua kali lebih ramai (40/jam), berapa lama survei cukup? Kunci: 385 / 40 ≈ 9,6 jam.</p>
<h4>Batas Cakupan</h4><p>Perencanaan durasi survei T* sebelum pengamatan.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Mengira durasi survei 1 jam selalu cukup untuk menaksir laju secara presisi.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan taksiran laju: k | T | lambda_topi | SE | CI 95% | Galat Relatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil melaporkan laju kedatangan beserta ketidakpastian statistiknya.</p>
<h4>Poin bahasan</h4><p>Enam kolom dokumentasi taksiran lambda.</p>
<h4>Definisi &amp; notasi</h4><p>Melaporkan CI 95% mencegah perancangan kapasitas yang gagal saat laju asli ternyata dekat batas atas CI.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi untuk contoh Subbab A (k = 100, T = 4 jam).</p>
<h4>Contoh &amp; latihan</h4><p>k=100 | T=4 jam | 25,0/jam | 2,5/jam | [20,1; 29,9]/jam | 19,6%. Latihan: Nilai mana yang bijak diuji sebagai skenario beban puncak dalam perencanaan kapasitas? Kunci: Batas atas CI 95% yaitu sekitar 30/jam.</p>
<h4>Batas Cakupan</h4><p>Standar pelaporan taksiran parameter Poisson.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menghitung kedatangan di Subbab E. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Merancang kapasitas hanya memakai estimasi titik 25/jam tanpa melihat batas atas 29,9/jam.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung kedatangan</h3></summary>
<p><strong>Catatan:</strong> Melatih penaksiran lambda dari dua sesi pengamatan terpisah: 18 kejadian (2 jam) dan 30 kejadian (3 jam).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menggabungkan total kejadian dan total waktu, bukan merata-ratakan kedua laju bila durasinya berbeda.</p>
<h4>Poin bahasan</h4><p>lambda_topi = (k_1 + k_2) / (T_1 + T_2).</p>
<h4>Definisi &amp; notasi</h4><p>Estimator gabungan otomatis memberi bobot lebih besar pada sesi pengamatan yang lebih lama.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan k dan T dari kedua sesi lalu hitung SE.</p>
<h4>Contoh &amp; latihan</h4><p>k_tot = 48, T_tot = 5 jam -&gt; lambda_topi = 48 / 5 = 9,6/jam; SE = sqrt(48) / 5 = 6,93 / 5 = 1,39/jam; CI 95% = [6,88; 12,32]/jam. Latihan: Hitung jika sesi pertama T=1 jam (k=2) dan sesi kedua T=9 jam (k=90): mengapa rata-rata biasa (2+10)/2=6 salah? Kunci: Karena sesi 9 jam membawa informasi 9x lebih banyak (nilai benar 92/10 = 9,2/jam.).</p>
<h4>Batas Cakupan</h4><p>Penggabungan bobot tepat beberapa sesi pengamatan.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selang antar kejadian di Subbab F. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Merata-ratakan laju sesi pendek dan sesi panjang dengan bobot sama.</p>
</details>
<details>
<summary><h3>F. Memeriksa selang antar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi alternatif penaksiran lambda dari rata-rata selang waktu yang diamati: lambda_topi = n / sum_{i=1}^n t_i.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi bahwa penaksiran dari hitungan (k/T) dan dari selang waktu (n/sum t_i) adalah estimator maksimum likelihood (MLE) yang sama persis.</p>
<h4>Poin bahasan</h4><p>T = sum_{i=1}^n t_i -&gt; lambda_MLE = n / T.</p>
<h4>Definisi &amp; notasi</h4><p>Kedua metode selalu memberi hasil identik bila pengamatan berhenti tepat pada kejadian ke-n.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung lambda_topi dari 4 selang berurutan [3, 5, 2, 6] menit.</p>
<h4>Contoh &amp; latihan</h4><p>Total waktu = 16 menit untuk n = 4 kejadian -&gt; lambda_topi = 4 / 16 = 0,25 kejadian/menit (15/jam). Latihan: Berapa rata-rata jarak antar-kejadian? Kunci: 16 / 4 = 4 menit.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 16 menuju perencanaan kapasitas di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 menuju penerapan proses Poisson untuk perencanaan kapasitas di Bab 17. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Menghitung rata-rata dari (1/t_i) alih-alih n / sum(t_i).</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Proses Poisson dan perencanaan kapasitas</h2></summary>
<p><strong>Catatan:</strong> Bab 17 menghubungkan laju kedatangan Poisson dengan aturan kapasitas persentil (misal cukup menampung 95% atau 99% jam sibuk tanpa kewalahan).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menentukan kapasitas minimum c unit per jam agar peluang beban Poisson(mu = 16) melampaui kapasitas &lt;= 5%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung ambang kapasitas memakai pendekatan Normal mu + z * sqrt(mu).</p>
<h4>Poin bahasan</h4><p>c &gt;= mu + z_{1-alpha} * sqrt(mu); untuk 95% (z = 1,645), untuk 99% (z = 2,326).</p>
<h4>Definisi &amp; notasi</h4><p>Suku tambahan z * sqrt(mu) adalah penyangga (buffer) untuk menyerap lonjakan acak di atas rata-rata.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi mu = 16 (sqrt(16) = 4) ke rumus mu + 1,645 * sqrt(mu).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk target layanan 95%: c = 16 + 1,645(4) = 16 + 6,58 = 22,58 -&gt; bulatkan ke atas menjadi 23 unit/jam. Untuk 99%: c = 16 + 2,326(4) = 25,3 -&gt; 26 unit/jam. Latihan: Mengapa menyediakan hanya c = 16 unit (sesuai rata-rata) sangat buruk? Kunci: Karena sekitar 50% jam akan mengalami kelebihan beban.</p>
<h4>Batas Cakupan</h4><p>Rumus buffer kapasitas persentil Poisson.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Membulatkan kapasitas c ke bawah sehingga target layanan 95% gagal terpenuhi.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kembali bahwa buffer relatif (z / sqrt(mu)) makin kecil seiring membesarnya skala operasi mu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami alasan matematis skala ekonomis (economies of scale) pada pusat layanan besar.</p>
<h4>Poin bahasan</h4><p>Rasio buffer = (c - mu) / mu = z / sqrt(mu).</p>
<h4>Definisi &amp; notasi</h4><p>Saat beban rata-rata naik 4x (16 ke 64), buffer tambahan hanya naik 2x (7 ke 14).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan persen buffer untuk mu = 16 vs mu = 64 pada target 95%.</p>
<h4>Contoh &amp; latihan</h4><p>mu = 16: buffer 6,58 (41,1% di atas rata-rata.). mu = 64: buffer 13,16 (hanya 20,6% di atas rata-rata.). Latihan: Berapa buffer persen pada mu = 400 untuk target 95%? Kunci: 1,645 / 20 = 8,2% saja.</p>
<h4>Batas Cakupan</h4><p>Bukti matematis skala ekonomis pooling kapasitas.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Menambahkan buffer tetap 40% pada pusat layanan besar mu = 400 (pemborosan besar.).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan pertukaran biaya antara menaikkan target layanan dari 95% ke 99% vs biaya tambahan kapasitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung biaya marjinal setiap tambahan 1 unit kapasitas pengaman.</p>
<h4>Poin bahasan</h4><p>Pada mu = 16: dari 95% (23) ke 99% (26) butuh +3 unit (+13% kapasitas) untuk memangkas risiko 4 poin persen.</p>
<h4>Definisi &amp; notasi</h4><p>Mengejar 99,9% (z = 3,09) membutuhkan lonjakan biaya kapasitas yang jauh lebih mahal.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan tambahan unit dari 90% -&gt; 95% -&gt; 99% -&gt; 99,9% pada mu = 16.</p>
<h4>Contoh &amp; latihan</h4><p>90% (z=1,28): 22 unit. 95%: 23 unit (+1). 99%: 26 unit (+3). 99,9%: 29 unit (+3 lagi.). Latihan: Berapa persen risiko kelebihan beban yang dipangkas dari 95% ke 99%? Kunci: Dari 5% turun ke 1% (turun 80% secara relatif.).</p>
<h4>Batas Cakupan</h4><p>Analisis biaya marjinal tingkat layanan.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Menetapkan target 99,99% secara sepihak tanpa menghitung lonjakan biaya buffer.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel kapasitas mu = 16 untuk keempat target layanan (90%, 95%, 99%, 99,9%).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki format rekomendasi kapasitas bertingkat untuk pemangku kepentingan.</p>
<h4>Poin bahasan</h4><p>Kolom: Tingkat Layanan | z | c = ceil(mu + z sqrt(mu)) | Buffer %.</p>
<h4>Definisi &amp; notasi</h4><p>Menyajikan beberapa tingkat sekaligus memudahkan manajemen memilih sesuai anggaran.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi keempat baris untuk mu = 16.</p>
<h4>Contoh &amp; latihan</h4><p>90%: 22 (37,5%). 95%: 23 (43,8%). 99%: 26 (62,5%). 99,9%: 29 (81,3%). Latihan: Jika anggaran hanya cukup untuk 24 unit, di antara target layanan mana kinerja aktual berada? Kunci: Di antara 95% dan 99% (sekitar 97,7%, karena Z = 2,0.).</p>
<h4>Batas Cakupan</h4><p>Tabel rekomendasi kapasitas bertingkat.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selang antar kejadian di Subbab E. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Melaporkan hanya satu opsi kapasitas tanpa membandingkan trade-off biayanya.</p>
</details>
<details>
<summary><h3>E. Memeriksa selang antar kejadian</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa kapasitas c = 23/jam pada mu = 16 belum memperhitungkan lonjakan antrean menit-ke-menit jika kedatangan tidak merata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami batas model hitung per jam vs teori antrean penuh (cabang Matematika Terapan).</p>
<h4>Poin bahasan</h4><p>Hitungan N(1 jam) &lt;= c hanya memeriksa total volume per jam, bukan waktu tunggu menit-ke-menit.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk memastikan waktu tunggu pelanggan &lt;= 5 menit, wajib menggunakan model antrean M/M/c (bukan hanya P(N(1) &lt;= c)).</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai batasan ini pada setiap rekomendasi kapasitas.</p>
<h4>Contoh &amp; latihan</h4><p>Meski 23 unit/jam menampung total kedatangan di 95% jam, apabila 10 pelanggan datang berbarengan dalam 5 menit pertama, pelanggan ke-10 tetap harus menunggu. Latihan: Cabang mana dalam seri ini yang menangani waktu tunggu antrean rinci tersebut? Kunci: Cabang Matematika Terapan (model M/M/c dan simulasi).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 17 menuju kajian kasus kantor pos di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus kedatangan surat di kantor pos di Bab 18. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Mengira P(N(1 jam) &lt;= c) = 95% menjamin tidak ada antrean menunggu di dalam jam itu.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus kedatangan surat di kantor pos</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menutup Buku 26 dengan kajian kasus terpadu: menganalisis kedatangan surat di kantor pos (loket reguler vs kilat) dari penaksiran laju hingga rekomendasi kapasitas.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Membaca data pengamatan 5 jam kerja: 150 surat masuk (120 surat reguler = 80%, 30 surat kilat = 20%); hitungan per jam = [26, 33, 28, 34, 29].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung laju titik, memeriksa stasioneritas per jam, dan melakukan penapisan dua tipe surat.</p>
<h4>Poin bahasan</h4><p>k = 150, T = 5 jam -&gt; lambda_tot = 30/jam; lambda_reg = 24/jam; lambda_kilat = 6/jam.</p>
<h4>Definisi &amp; notasi</h4><p>Uji stasioneritas: 30 +/- 2 sqrt(30) = [19,0; 41,0]. Kelima angka [26, 33, 28, 34, 29] semuanya masuk dengan rapi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung lambda_tot, SE, CI 95%, dan laju masing-masing tipe surat.</p>
<h4>Contoh &amp; latihan</h4><p>lambda_tot = 30,0/jam; SE = sqrt(150)/5 = 2,45/jam; CI 95% = [25,2; 34,8]/jam. Laju reguler = 24/jam; laju kilat = 6/jam (rata-rata 1 surat kilat setiap 10 menit). Latihan: Hitung peluang tidak ada surat kilat dalam 20 menit (1/3 jam). Kunci: mu = 6/3 = 2 -&gt; e^{-2} = 13,5%.</p>
<h4>Batas Cakupan</h4><p>Ekstraksi, uji stasioneritas, dan penapisan data kantor pos.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 menuju perhitungan lengkap di Subbab B. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Langsung melanjutkan analisis tanpa memeriksa kelayakan fluktuasi [26.34] terhadap CI [19.41].</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung kapasitas pemrosesan surat total per jam (target 95% dan 99%) pada skenario tengah (30/jam) dan batas atas CI (34,8/jam).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menggabungkan ketidakpastian parameter (CI 95% dari Bab 16) dengan buffer acak Poisson (Bab 17).</p>
<h4>Poin bahasan</h4><p>c = ceil(mu + z * sqrt(mu)).</p>
<h4>Definisi &amp; notasi</h4><p>Merancang kapasitas memakai batas atas CI melindungi kantor pos bila laju asli lebih tinggi dari sampel 5 jam.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung c untuk mu = 30 dan mu = 34,8 pada target 95% (z = 1,645) dan 99% (z = 2,326).</p>
<h4>Contoh &amp; latihan</h4><p>Pada mu = 30 (SD = 5,48): 95% -&gt; ceil(30 + 1,645 x 5,477) = ceil(39,01) = 40 surat/jam (catatan: secara eksak Poisson, P(N &lt;= 39) ≈ 0,954 sudah melampaui 95%); 99% -&gt; 30 + 12,7 = 43 surat/jam. Pada batas atas mu = 34,8 (SD = 5,90): 95% -&gt; 34,8 + 9,7 = 45 surat/jam; 99% -&gt; 34,8 + 13,7 = 49 surat/jam. Latihan: Berapa peluang surat kilat tiba &gt;= 10 buah dalam 1 jam (mu = 6)? Kunci: P(N&gt;=10) = 1 - F(9) ≈ 8,4%.</p>
<h4>Batas Cakupan</h4><p>Integrasi CI parameter dan buffer kapasitas Poisson.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan operasional di Subbab C. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Melupakan ketidakpastian sampel 5 jam sehingga tidak menguji skenario mu = 34,8.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan rekomendasi operasional kantor pos: sediakan kapasitas dasar 40 surat/jam (cukup 95%+ jam normal) ditambah skema petugas fleksibel hingga 45-49 surat/jam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerjemahkan angka statistik menjadi kebijakan penjadwalan yang hemat biaya.</p>
<h4>Poin bahasan</h4><p>Kapasitas 40 surat/jam = buffer 33% di atas rata-rata 30.</p>
<h4>Definisi &amp; notasi</h4><p>Menggunakan petugas fleksibel untuk lonjakan 5-9 surat/jam jauh lebih hemat daripada menggaji penuh kapasitas puncak 49 sepanjang waktu.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya tetap kapasitas 49 vs kombinasi 40 tetap + 1 fleksibel.</p>
<h4>Contoh &amp; latihan</h4><p>Kesimpulan: Pada jam biasa, kapasitas 40 surat/jam sudah mengamankan &gt; 95% jam (termasuk seluruh 120 surat reguler dan 30 surat kilat). Untuk surat kilat yang sensitif waktu, prioritaskan pemrosesan langsung begitu tiba. Latihan: Berapa rata-rata waktu antar-tiba surat total di kantor pos tersebut? Kunci: 60 / 30 = 2 menit.</p>
<h4>Batas Cakupan</h4><p>Keputusan kapasitas efisien dan prioritas surat kilat.</p>
<h4>Keterkaitan</h4><p>Menuju penyusunan laporan akhir di Subbab D. Sumber: Ross (2023), Ch. 5.3.</p>
<h4>Kesalahan umum</h4><p>Menyarankan kapasitas tetap 49 surat/jam tanpa mempertimbangkan skema fleksibel.</p>
</details>
<details>
<summary><h3>D. Menyusun laporan</h3></summary>
<p><strong>Catatan:</strong> Menulis laporan ringkas satu paragraf lengkap berisi temuan data, uji stasioneritas, CI laju, kapasitas 95%/99%, dan rekomendasi fleksibel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan hasil kajian Poisson secara lengkap dan persuasif.</p>
<h4>Poin bahasan</h4><p>Lima elemen wajib laporan kasus.</p>
<h4>Definisi &amp; notasi</h4><p>Laporan mencantumkan batasan bahwa model belum mengukur waktu tunggu antrean menit-ke-menit.</p>
<h4>Rumus &amp; prosedur</h4><p>Rangkai seluruh hasil Subbab A sampai C dalam Bahasa Indonesia baku.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan: 'Dari 150 surat dalam 5 jam (fluktuasi [26.34] lolos uji stasioneritas [19.41]), diperoleh lambda_tot = 30,0/jam (CI 95%: [25,2; 34,8]/jam), terbagi menjadi reguler 24/jam dan kilat 6/jam. Kapasitas 95% membutuhkan 40 surat/jam menurut hampiran Normal ceil (39 menurut Poisson eksak; 45 pada batas atas CI). Direkomendasikan kapasitas dasar 40 surat/jam dengan dukungan fleksibel ke 45-49 pada jam sibuk serta jalur prioritas untuk surat kilat.' Latihan: Sebutkan 1 data tambahan yang perlu direkam bulan depan. Kunci: Waktu antar-kedatangan tepat per surat untuk menghitung CV dan memastikan CV ≈ 1.</p>
<h4>Batas Cakupan</h4><p>Laporan akhir kajian kasus Buku 26.</p>
<h4>Keterkaitan</h4><p>Menutup dengan rangkuman akhir Buku 26 di Subbab E. Sumber: Ross (2023), Ch. 5.3 &amp; 7.1.</p>
<h4>Kesalahan umum</h4><p>Menghilangkan catatan rencana uji lanjutan CV selang antar-surat.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum seluruh rangkaian Buku 26 (aksioma Poisson, penambahan bebas, Eksponensial, Erlang-k, superposition, thinning, perpanjangan, dan kajian pos).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki peta utuh proses waktu kontinu sebelum melangkah ke Buku 27 (Proses Percabangan).</p>
<h4>Poin bahasan</h4><p>Lima rumus inti: P(k)=e^{-mu}mu^k/k.; T~Exp(lambda); S_k~Erlang(k,lambda); CV_perpanjangan; E[R]/E[T].</p>
<h4>Definisi &amp; notasi</h4><p>Buku 26 menuntaskan proses hitung kedatangan waktu kontinu; Buku 27 kembali ke generasi diskret pada proses percabangan Galton-Watson.</p>
<h4>Rumus &amp; prosedur</h4><p>Arsipkan peta perbandingan Poisson vs Perpanjangan (Bab 11D) sebagai rujukan utama.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan akhir Buku 26: Poisson dicirikan CV = 1 dan sifat tak bermemori; tertutup terhadap superposition dan thinning; bila CV != 1 gunakan proses perpanjangan dengan koreksi (CV^2 - 1)/2 dan renewal reward E[R]/E[T]. Latihan: Sebutkan perbedaan utama objek yang dimodelkan di Buku 26 vs Buku 27. Kunci: Buku 26 memodelkan kedatangan kejadian seiring waktu t, sedangkan Buku 27 memodelkan jumlah keturunan per generasi n.</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Bab 1 hingga Bab 18 Buku 26.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 26 dan mengantar ke Buku 27 (Proses Percabangan dan Konvergensi Kepunahan). Sumber: Ross (2023), Ch. 5 &amp; 7; Norris (1997), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Mencampur laju kedatangan kontinu dengan parameter rata-rata keturunan mu di Buku 27.</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan buku teks teori peluang dan proses stokastik resmi yang dipetakan sesuai topik setiap bab.</p>
<ul>
<li>Ross, S. M. (2023). <em>Introduction to Probability Models</em> (13th ed., Ch. 5 The Exponential Distribution and the Poisson Process &amp; Ch. 7 Renewal Theory and Its Applications). Academic Press / Elsevier.</li>
<li>Norris, J. R. (1997). <em>Markov Chains</em> (Ch. 2 Continuous-time Markov chains I). Cambridge University Press.</li>
</ul>
</details>
