<h1>Antrean Berkapasitas Terbatas</h1>

<h2>Daftar Bab Buku 32</h2>
<p><strong>Batas Cakupan:</strong> sistem antrean berkapasitas terbatas M/M/1/K, M/M/c/K, dan Erlang-B (M/M/c/c), peluang sistem penuh dan penolakan (PASTA), laju kedatangan efektif dan Hukum Little, jumlah dan waktu rata-rata dalam sistem, pengaruh batas ruang terhadap tunggu, balking/reneging, populasi sumber terbatas (M/M/c//M), tabel peluang keadaan, optimasi ukuran ruang tunggu, aturan praktis kapasitas, serta kajian kasus parkir rumah sakit dan ruang tunggu bengkel. Simulasi peristiwa diskret dibahas di Buku 33 dan Monte Carlo di Buku 34.</p>
<ol>
<li>Bab 1: Gagasan kapasitas terbatas</li>
<li>Bab 2: Peluang sistem penuh</li>
<li>Bab 3: Peluang pelanggan ditolak</li>
<li>Bab 4: Laju kedatangan yang berhasil masuk</li>
<li>Bab 5: Jumlah rata-rata dalam sistem terbatas</li>
<li>Bab 6: Waktu rata-rata dalam sistem terbatas</li>
<li>Bab 7: Pengaruh batas ruang terhadap tunggu</li>
<li>Bab 8: Antrean dengan pelanggan membatalkan</li>
<li>Bab 9: Antrean dengan sumber terbatas</li>
<li>Bab 10: Tabel peluang keadaan</li>
<li>Bab 11: Menentukan besar ruang tunggu</li>
<li>Bab 12: Kesalahan umum kapasitas terbatas</li>
<li>Bab 13: Latihan ruang kecil</li>
<li>Bab 14: Latihan peluang penolakan</li>
<li>Bab 15: Soal cerita tempat parkir rumah sakit</li>
<li>Bab 16: Menaksir kebutuhan ruang</li>
<li>Bab 17: Kapasitas dan pengalaman pelanggan</li>
<li>Bab 18: Kajian kasus ruang tunggu bengkel</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan kapasitas terbatas</h2></summary>
<p><strong>Catatan:</strong> Bab 1 memperkenalkan sistem antrean berkapasitas maksimum K (M/M/1/K dan M/M/c/K), di mana pelanggan baru yang datang saat ruang penuh langsung ditolak atau meninggalkan sistem.</p>
<details>
<summary><h3>A. Ruang tunggu tidak luas</h3></summary>
<p><strong>Catatan:</strong> Memahami batas maksimum K dalam notasi Kendall A/B/c/K: total pelanggan yang sedang dilayani ditambah yang menunggu di antrean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitas antrean (K - c) dari kapasitas total K dan jumlah pelayan c.</p>
<h4>Poin bahasan</h4><p>Kapasitas total K, jumlah pelayan c, kapasitas ruang tunggu K - c.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam notasi Kendall M/M/c/K, K adalah batas maksimum pelanggan di dalam seluruh sistem (bukan hanya di kursi tunggu).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung pelayan aktif c; (2) hitung kursi/slot tunggu; (3) jumlahkan keduanya untuk mendapatkan K.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah klinik memiliki 1 dokter (c = 1) dan 4 kursi tunggu. Maka kapasitas total sistem adalah K = 1 + 4 = 5 pasien. Bila 1 pasien sedang diperiksa dan 4 duduk menunggu, pasien ke-6 yang tiba langsung ditolak. Latihan: Tentukan K pada pencucian mobil 2 lajur (c = 2) dengan ruang antre 6 mobil. Kunci: K = 2 + 6 = 8 mobil.</p>
<h4>Batas Cakupan</h4><p>Fokus pada sistem berkapasitas terbatas tunggal tanpa jaringan antrean bertingkat.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 1 menuju contoh nyata tempat parkir di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menyamakan K dengan jumlah kursi tunggu saja dan melupakan pelanggan yang sedang dilayani.</p>
</details>
<details>
<summary><h3>B. Contoh parkir</h3></summary>
<p><strong>Catatan:</strong> Menerapkan model M/M/c/K (atau Erlang-B M/M/K/K bila tanpa ruang antre ekstra) pada area parkir kendaraan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan model K = c (murni layanan tanpa tunggu) dari model K &gt; c (layanan + ruang tunggu).</p>
<h4>Poin bahasan</h4><p>Slot parkir K = c; peluang penolakan Erlang-B B(c, a).</p>
<h4>Definisi &amp; notasi</h4><p>Pada lahan parkir berisi K petak tanpa ruang antre di jalan, setiap petak adalah 1 pelayan sehingga modelnya M/M/K/K.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah kendaraan boleh mengantre di dalam area saat semua petak penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Lahan parkir mini memiliki 3 petak tanpa area tunggu (M/M/3/3), laju kedatangan lambda = 2 mobil/jam, rata-rata durasi parkir 1 jam (mu = 1 mobil/jam per petak), sehingga beban ditawarkan a = lambda/mu = 2. Saat ketiga petak terisi, mobil ke-4 langsung pergi. Latihan: Jika ada jalur antre internal muat 2 mobil di depan 3 petak parkir, berapa notasi Kendall-nya? Kunci: M/M/3/5.</p>
<h4>Batas Cakupan</h4><p>Pengenalan intuitif kapasitas parkir sebagai sistem antrean.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan syarat kestabilan di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengira mobil yang ditolak karena parkir penuh tetap dihitung sebagai antrean.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat penting antrean berkapasitas terbatas: selalu mencapai kondisi tunak (steady state) bahkan ketika rho = lambda/mu &gt;= 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa batas K mencegah panjang antrean meledak tak terhingga.</p>
<h4>Poin bahasan</h4><p>Intensitas lalu lintas ditawarkan rho = lambda / (c mu).</p>
<h4>Definisi &amp; notasi</h4><p>Berbeda dari M/M/1 yang wajib rho &lt; 1, sistem M/M/1/K selalu stabil untuk seluruh rho &gt; 0 (termasuk rho = 1 dan rho &gt; 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji dua kasus: pada rho = 1 di M/M/1/K, seluruh keadaan n = 0, 1, ..., K memiliki peluang seragam P_n = 1/(K + 1).</p>
<h4>Contoh &amp; latihan</h4><p>Pada M/M/1/3 dengan lambda = 4/jam dan mu = 4/jam (rho = 1): tidak ada ledakan antrean! Peluang tiap keadaan 0, 1, 2, 3 adalah tepat 1/4 = 0,25. Latihan: Apakah M/M/1 tanpa batas dengan rho = 1 stabil? Kunci: Tidak stabil (panjang antrean tumbuh tanpa batas).</p>
<h4>Batas Cakupan</h4><p>Verifikasi stabilitas steady-state sistem terbatas.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan peran K dalam pemodelan di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menghentikan perhitungan M/M/1/K dengan alasan 'rho &gt;= 1 sehingga sistem tidak stabil'.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum bahwa membatasi kapasitas K menciptakan trade-off antara keterbatasan biaya ruang dan kehilangan pelanggan (penolakan P_K).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyebut dua dampak langsung memperbesar K: menurunkan peluang penolakan P_K dan menaikkan rata-rata antrean L.</p>
<h4>Poin bahasan</h4><p>Trade-off biaya ruang vs tingkat kehilangan pelanggan.</p>
<h4>Definisi &amp; notasi</h4><p>Saat K bertambah, P_K menurun monoton sementara rata-rata pelanggan L dan waktu tunggu W meningkat.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan arah gerak P_K dan W ketika K diperbesar dari 2 menjadi 10.</p>
<h4>Contoh &amp; latihan</h4><p>Menambah kursi tunggu klinik dari 2 menjadi 6 kursi menekan persentase pasien pulang tanpa layanan, namun membuat pasien yang masuk terkadang menunggu lebih lama saat ramai. Latihan: Apa konsekuensi memperkecil K hingga sama dengan 1? Kunci: Tidak ada antrean sama sekali (L_q = 0), tetapi peluang penolakan P_1 = rho/(1+rho) menjadi sangat besar.</p>
<h4>Batas Cakupan</h4><p>Interpretasi manajerial kapasitas terbatas.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung peluang penuh di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengira menambah ruang tunggu otomatis mempercepat waktu tunggu W.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung peluang penuh</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan P_0 dan P_K pada M/M/1/K kecil menggunakan rumus deret geometri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung P_K = P_0 rho^K pada kasus rho != 1 maupun rho = 1.</p>
<h4>Poin bahasan</h4><p>Untuk M/M/1/K: P_0 = (1 - rho)/(1 - rho^{K+1}) bila rho != 1; P_0 = 1/(K + 1) bila rho = 1.</p>
<h4>Definisi &amp; notasi</h4><p>P_n = P_0 rho^n untuk n = 0, 1, ..., K; jumlah seluruh P_n tepat sama dengan 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rho = lambda/mu, evaluasi P_0, lalu kalikan rho^K untuk memperoleh P_K.</p>
<h4>Contoh &amp; latihan</h4><p>M/M/1/2 dengan lambda = 3/jam, mu = 6/jam (rho = 0,5). P_0 = (1 - 0,5)/(1 - 0,5^3) = 0,5 / 0,875 = 4/7 ≈ 0,5714. P_1 = 2/7 ≈ 0,2857. P_2 = 1/7 ≈ 0,1429 (peluang penuh 14,3%). Latihan: Cek jumlah P_0 + P_1 + P_2. Kunci: 4/7 + 2/7 + 1/7 = 7/7 = 1,00.</p>
<h4>Batas Cakupan</h4><p>Kasus dasar satu pelayan berkapasitas terbatas.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan batas ruang di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rumus M/M/1 tanpa batas P_0 = 1 - rho untuk sistem berkapasitas K = 2.</p>
</details>
<details>
<summary><h3>F. Memeriksa batas ruang</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah ruang tunggu benar-benar tegas menolak (hard cap K) atau pelanggan masih bisa berdiri di luar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan situasi batas ruang fisik keras vs batas psikologis (balking).</p>
<h4>Poin bahasan</h4><p>Hard cap (M/M/c/K) vs balking (menolak masuk atas kemauan sendiri).</p>
<h4>Definisi &amp; notasi</h4><p>Pada hard cap, peluang masuk di n &lt; K adalah 1 dan di n = K tepat 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Tanyakan: apakah sistem menolak pelanggan ke-(K+1) secara mutlak atau hanya membuat sebagian pelanggan enggan menunggu?</p>
<h4>Contoh &amp; latihan</h4><p>Server buffer data berukuran 10 paket benar-benar membuang paket ke-11 (hard cap K = 10). Sebaliknya, kedai kopi kecil bisa tetap menerima pelanggan berdiri meski kursi penuh. Latihan: Manakah yang tepat dimodelkan sebagai M/M/1/K murni? Kunci: Server buffer data berukuran 10 paket.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 1 menuju analisis peluang sistem penuh di Bab 2.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 menuju peluang sistem penuh Bab 2. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memaksakan hard cap K pada sistem terbuka di mana pelanggan masih bisa mengantre di luar pintu.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Peluang sistem penuh</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membahas rumus dan interpretasi peluang keadaan penuh P_K pada M/M/1/K dan M/M/c/K termasuk kasus beban berat rho &gt;= 1.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung P_K pada bengkel kecil 1 mekanik dengan ruang maksimal K = 3 mobil (M/M/1/3) saat rho = 1,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi rumus P_K tanpa khawatir terhadap rho &gt; 1.</p>
<h4>Poin bahasan</h4><p>rho = lambda / mu = 1,5; K = 3.</p>
<h4>Definisi &amp; notasi</h4><p>P_0 = (1 - 1,5) / (1 - 1,5^4) = -0,5 / -4,0625 = 0,1231; P_3 = P_0 x (1,5)^3 = 0,4154.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan pembilang dan penyebut bernilai negatif saat rho &gt; 1 sehingga hasilnya tetap positif.</p>
<h4>Contoh &amp; latihan</h4><p>Bengkel menerima rata-rata lambda = 6 mobil/jam, melayani mu = 4 mobil/jam (rho = 1,5), K = 3. P_0 = 0,1231; P_1 = 0,1846; P_2 = 0,2769; P_3 = 0,4154. Sebanyak 41,54% waktu bengkel berada dalam keadaan penuh! Latihan: Berapa peluang bengkel sedang kosong sama sekali? Kunci: P_0 = 12,31%.</p>
<h4>Batas Cakupan</h4><p>Aplikasi langsung M/M/1/K beban tinggi.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 2 menuju pemeriksaan normalisasi peluang di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Mengira rho &gt; 1 menghasilkan peluang negatif.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi bahwa seluruh peluang P_0 sampai P_K bersifat positif, berada di [0, 1], dan berjumlah tepat 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi salah pangkat (K vs K+1) melalui uji jumlah peluang.</p>
<h4>Poin bahasan</h4><p>Sigma_{n=0}^K P_n = 1.</p>
<h4>Definisi &amp; notasi</h4><p>Kesalahan paling sering adalah menulis 1 - rho^K di penyebut P_0 alih-alih 1 - rho^{K+1}.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan semua P_n dari n = 0 hingga n = K dan pastikan tepat 1,0000.</p>
<h4>Contoh &amp; latihan</h4><p>Dari Subbab A: 0,1231 + 0,1846 + 0,2769 + 0,4154 = 1,0000 (tepat!). Latihan: Apa yang terjadi pada penjumlahan jika seseorang memakai penyebut 1 - 1,5^3 (salah pangkat)? Kunci: Jumlah P_0..P_3 melebihi 1,00.</p>
<h4>Batas Cakupan</h4><p>Uji normalisasi peluang keadaan.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan hubungan K dan P_K di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memakai pangkat K alih-alih K + 1 pada penyebut rumus P_0.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan secara kualitatif mengapa saat rho sangat besar, P_K mendekati 1 dan sistem hampir selalu penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperkirakan perilaku batas P_K saat rho &gt;&gt; 1 dan saat rho &lt;&lt; 1.</p>
<h4>Poin bahasan</h4><p>Limit rho -&gt; tak terhingga =&gt; P_K -&gt; 1; limit rho -&gt; 0 =&gt; P_K -&gt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Pada rho = 2 dan K = 4, P_4 = (16 x 1) / (32 - 1) = 16/31 ≈ 51,6%.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan suku terbesar rho^K terhadap jumlah semua suku 1 + rho + ... + rho^K.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk K = 3, saat rho = 0,5, P_3 = 1/15 = 6,7%; saat rho = 1,0, P_3 = 25%; saat rho = 1,5, P_3 = 41,5%; saat rho = 2,0, P_3 = 53,3%. Latihan: Apakah P_K akan menyentuh tepat 100% untuk rho berhingga? Kunci: Tidak pernah; selalu ada peluang kecil sistem kosong.</p>
<h4>Batas Cakupan</h4><p>Intuisi perilaku asimptotik sistem terbatas.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan pola P_K di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan P_K naik linear terhadap rho.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel nilai P_K untuk K = 1..5 pada satu tingkat beban rho tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat langsung berkurangnya P_K (diminishing returns) tiap tambahan 1 slot ruang tunggu.</p>
<h4>Poin bahasan</h4><p>Penurunan marginal P_K saat K naik 1 unit.</p>
<h4>Definisi &amp; notasi</h4><p>Tambahan slot dari K = 1 ke 2 memangkas P_K jauh lebih drastis dibanding dari K = 4 ke 5.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun kolom K dan P_K lalu hitung selisih penurunannya.</p>
<h4>Contoh &amp; latihan</h4><p>Pada rho = 0,8: K=1 (44,4%), K=2 (26,2%), K=3 (17,3%), K=4 (12,2%), K=5 (8,9%). Dari 1-&gt;2 turun 18,2 poin; dari 4-&gt;5 hanya turun 3,3 poin. Latihan: Berapa P_K untuk K = 1 pada rho = 0,8? Kunci: 0,8 / (1 + 0,8) = 4/9 ≈ 44,4%.</p>
<h4>Batas Cakupan</h4><p>Visualisasi diminishing returns kapasitas ruang.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek batas ruang di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Berharap setiap tambahan 1 kursi memangkas P_K dengan jumlah persentase yang sama.</p>
</details>
<details>
<summary><h3>E. Memeriksa batas ruang</h3></summary>
<p><strong>Catatan:</strong> Memastikan bahwa pada model Erlang-B M/M/c/c (tanpa antrean ekstra), rumus peluang penuh adalah (a^c/c!) / Sigma_{n=0}^c (a^n/n!).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan rumus M/M/1/K dari rumus M/M/c/c (K = c).</p>
<h4>Poin bahasan</h4><p>Erlang-B: a = lambda/mu, K = c.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus deret geometri sederhana hanya berlaku untuk c = 1 (M/M/1/K); bila c &gt;= 2 gunakan keseimbangan birth-death.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa nilai c terlebih dahulu sebelum memilih rumus P_K.</p>
<h4>Contoh &amp; latihan</h4><p>Pada M/M/2/2 dengan a = lambda/mu = 2: pembilang = 2^2/2! = 2; penyebut = 1 + 2 + 2 = 5 =&gt; P_2 = 2/5 = 40%. Latihan: Berapa peluang penuh bila M/M/2/2 memiliki a = 1? Kunci: (1/2) / (1 + 1 + 0,5) = 0,5 / 2,5 = 20%.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 2 menuju peluang pelanggan ditolak di Bab 3.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 menuju peluang pelanggan ditolak Bab 3. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Memakai rumus M/M/1/K (rho = lambda/(c mu)) langsung untuk M/M/c/c.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Peluang pelanggan ditolak</h2></summary>
<p><strong>Catatan:</strong> Bab 3 menjelaskan sifat PASTA (Poisson Arrivals See Time Averages) yang membuat peluang seorang pelanggan yang datang mendapati sistem penuh sama persis dengan proporsi waktu penuh P_K.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung jumlah pelanggan ditolak per jam dan per hari dari laju kedatangan lambda dan peluang penolakan P_K.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung laju kehilangan pelanggan lambda_hilang = lambda x P_K.</p>
<h4>Poin bahasan</h4><p>Laju penolakan = lambda x P_K; sifat PASTA.</p>
<h4>Definisi &amp; notasi</h4><p>Karena kedatangan berdistribusi Poisson, pelanggan yang datang melihat distribusi steady-state P_n; sehingga P(ditolak) = P_K.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P_K terlebih dahulu lalu kalikan dengan lambda dan jam operasional.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah ATM tunggal beruang antre 3 orang (M/M/1/4) menerima lambda = 12 orang/jam dan mu = 15 orang/jam (rho = 0,8). P_4 = 0,0891 (8,91%... cek: P_0 = 0,2/(1-0,8^5)=0,2/0,67232=0,29748; P_4 = 0,29748 x 0,4096 = 0,12185 = 12,19%). Maka pelanggan ditolak = 12 x 0,12185 ≈ 1,46 orang/jam (atau ~15 orang dalam 10 jam!). Latihan: Berapa persen pelanggan yang BERHASIL masuk? Kunci: 1 - 0,12185 = 87,81%.</p>
<h4>Batas Cakupan</h4><p>Konversi peluang P_K ke kerugian volume pelanggan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 menuju pemeriksaan kehilangan pendapatan di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menggunakan lambda_eff alih-alih lambda total saat menghitung jumlah pelanggan yang ditolak.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji konservasi aliran pelanggan: lambda_masuk + lambda_ditolak = lambda total.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan tidak ada pelanggan yang hilang dari neraca aliran.</p>
<h4>Poin bahasan</h4><p>Konservasi aliran: lambda(1 - P_K) + lambda P_K = lambda.</p>
<h4>Definisi &amp; notasi</h4><p>Seluruh pelanggan yang datang hanya memiliki dua nasib: masuk sistem (1 - P_K) atau ditolak (P_K).</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan laju masuk dan laju ditolak lalu bandingkan dengan lambda awal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus ATM Subbab A (lambda = 12, P_4 = 0,12185): lambda_masuk = 12 x 0,87815 = 10,54/jam; lambda_ditolak = 1,46/jam; total = 10,54 + 1,46 = 12,00/jam (tepat!). Latihan: Bila margin laba Rp10.000 per transaksi ATM, berapa potensi kehilangan per 10 jam? Kunci: 14,6 x Rp10.000 ≈ Rp146.000.</p>
<h4>Batas Cakupan</h4><p>Audit konservasi aliran pelanggan.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan hubungan P_K dan kualitas layanan di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melaporkan hanya persentase P_K tanpa menerjemahkannya ke jumlah pelanggan atau nilai ekonomi.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menegaskan bahwa pada kedatangan non-Poisson (misal kedatangan terjadwal konstan), P(ditolak) tidak selalu persis sama dengan P_K.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat berlakunya persamaan P(ditolak) = P_K (sifat PASTA kedatangan Poisson).</p>
<h4>Poin bahasan</h4><p>Syarat PASTA: proses kedatangan harus Poisson (tanpa memori).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk sistem sumber terbatas (Bab 9), sifat PASTA tidak berlaku sehingga P(ditolak) != P_K.</p>
<h4>Rumus &amp; prosedur</h4><p>Sebutkan asumsi kedatangan Poisson setiap kali menyamakan proporsi waktu penuh P_K dengan peluang penolakan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika pelanggan datang tepat setiap 10 menit dan layanan tepat 10 menit pada K = 1, sistem penuh 100% secara waktu, namun tidak satu pun pelanggan ditolak! Latihan: Mengapa contoh deterministik tersebut melanggar PASTA? Kunci: Karena kedatangannya tidak acak Poisson.</p>
<h4>Batas Cakupan</h4><p>Kehati-hatian asumsi teoretis PASTA.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan batas toleransi penolakan di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menganggap P(ditolak) = P_K tetap berlaku mutlak pada sistem sumber populasi kecil.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menetapkan format target tingkat layanan (service level) berbasis batas atas P_K (misal P_K &lt;= 5% atau &lt;= 1%).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan P_K aktual terhadap standar batas layanan.</p>
<h4>Poin bahasan</h4><p>Target blocking probability (misal Grade of Service 2% atau 5%).</p>
<h4>Definisi &amp; notasi</h4><p>Sistem memenuhi syarat hanya bila P_K &lt;= target GoS.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis kolom P_K aktual, target GoS, dan status Memenuhi / Tidak Memenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus ATM (P_4 = 12,19%), bila target GoS bank adalah maksimal 5%, sistem saat ini TIDAK memenuhi syarat sehingga ruang antre perlu diperbesar atau kecepatan layanan ditingkatkan. Latihan: Jika K dinaikkan dari 4 ke 7 pada rho = 0,8, apakah memenuhi GoS &lt;= 5%? Kunci: P_7 = (0,2 x 0,8^7)/(1 - 0,8^8) = 0,04194 / 0,83223 = 5,04% (nyaris memenuhi; butuh K = 8!).</p>
<h4>Batas Cakupan</h4><p>Standar evaluasi Grade of Service.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung peluang penuh di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menetapkan K = 5 tanpa mengecek apakah P_5 benar-benar sudah di bawah target 5%.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung peluang penuh</h3></summary>
<p><strong>Catatan:</strong> Melatih pencarian K minimum agar P_K &lt;= 10% pada M/M/1/K dengan rho = 0,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji K = 1, 2, 3, ... secara berurutan sampai ambang tercapai.</p>
<h4>Poin bahasan</h4><p>Uji P_K &lt;= 0,10 untuk rho = 0,5.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk M/M/1/K dengan rho = 0,5: P_K = 0,5^{K+1} / (1 - 0,5^{K+1}).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi bertahap K = 1, 2, 3 hingga P_K &lt;= 0,10.</p>
<h4>Contoh &amp; latihan</h4><p>K=1: 0,25/0,75 = 33,3%. K=2: 0,125/0,875 = 14,3%. K=3: 0,0625/0,9375 = 6,67% (&lt;= 10%, memenuhi!). Jadi minimal K = 3. Latihan: Berapa K minimum bila target diperketat menjadi P_K &lt;= 5%? Kunci: K = 4 (0,03125/0,96875 = 3,23%).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 3 menuju laju kedatangan efektif di Bab 4.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 menuju laju kedatangan efektif Bab 4. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Berhenti di K = 2 karena mengira 0,5^3 = 12,5% hampir sama dengan 10%.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Laju kedatangan yang berhasil masuk</h2></summary>
<p><strong>Catatan:</strong> Bab 4 membahas konsep krusial laju kedatangan efektif lambda_eff = lambda(1 - P_K) yang wajib digunakan dalam Hukum Little pada antrean berkapasitas terbatas.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung lambda_eff pada sistem yang sering penuh untuk melihat seberapa besar beban kerja sesungguhnya yang dilayani.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung lambda_eff = lambda (1 - P_K) dan utilisasi aktual pelayan.</p>
<h4>Poin bahasan</h4><p>Laju efektif lambda_eff = lambda(1 - P_K); utilisasi aktual M/M/1/K = lambda_eff / mu = 1 - P_0.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk M/M/1/K, berlaku identitas indah: lambda(1 - P_K) / mu = 1 - P_0.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P_K, kalikan lambda dengan (1 - P_K), lalu bagi dengan mu untuk mengecek utilisasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bengkel M/M/1/3 di Bab 2 (lambda = 6/jam, mu = 4/jam, P_0 = 0,1231, P_3 = 0,4154): lambda_eff = 6 x (1 - 0,4154) = 3,508 mobil/jam. Utilisasi aktual mekanik = 3,508 / 4 = 0,8769 = 1 - 0,1231 (tepat sama!). Latihan: Bila lambda = 4, mu = 4, K = 3 (rho = 1), berapa lambda_eff? Kunci: P_3 = 0,25 =&gt; lambda_eff = 4 x 0,75 = 3,0 mobil/jam.</p>
<h4>Batas Cakupan</h4><p>Konsep wajib sebelum menerapkan Hukum Little.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 4 menuju pemeriksaan utilisasi aktual di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Mengira utilisasi mekanik melebihi 100% saat lambda = 6 &gt; mu = 4.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji batas atas lambda_eff: lambda_eff selalu &lt;= min(lambda, c mu).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menangkap kesalahan hitung bila lambda_eff melampaui kapasitas layanan c mu.</p>
<h4>Poin bahasan</h4><p>Batas fisik: lambda_eff &lt;= mu (c=1) dan lambda_eff &lt;= lambda.</p>
<h4>Definisi &amp; notasi</h4><p>Tidak mungkin sebuah pelayan dengan kapasitas 4/jam menyelesaikan 5/jam secara rata-rata jangka panjang.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan angka lambda_eff terhadap kedua angka lambda dan c mu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bengkel di Subbab A: lambda_eff = 3,508 &lt;= min(6, 4) = 4 (sah!). Latihan: Jika ada mahasiswa menghitung lambda_eff = 4,5 pada mu = 4, apa kesalahannya? Kunci: Kemungkinan besar ia memakai P_K yang salah hitung atau lupa (1 - P_K).</p>
<h4>Batas Cakupan</h4><p>Uji batas kewajaran fisik.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan ekonomi lambda_eff di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melaporkan utilisasi sistem sebagai lambda/mu = 150% alih-alih lambda_eff/mu = 87,7%.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bahwa pendapatan aktual bisnis ditentukan oleh lambda_eff (pelanggan yang benar-benar terlayani), bukan lambda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung selisih pendapatan akibat kapasitas terbatas.</p>
<h4>Poin bahasan</h4><p>Pendapatan aktual = lambda_eff x tarif layanan.</p>
<h4>Definisi &amp; notasi</h4><p>Bila kapasitas K diperbesar, lambda_eff mendekati lambda sehingga pendapatan meningkat.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan lambda_eff dengan tarif per pelanggan dan bandingkan terhadap potensi penuh lambda x tarif.</p>
<h4>Contoh &amp; latihan</h4><p>Jika tarif servis bengkel Rp200.000/mobil, dengan K = 3 (lambda_eff = 3,508/jam) pendapatan = Rp701.600/jam (kehilangan Rp498.400/jam dibanding potensi kapasitas penuh 6 mobil/jam = Rp1,2 jt/jam, atau kehilangan Rp98.400/jam dibanding batas mekanik 4/jam = Rp800.000/jam). Latihan: Mana pembanding realistis untuk perbaikan ruang tunggu saja tanpa menambah mekanik? Kunci: Batas kapasitas mekanik Rp800.000/jam.</p>
<h4>Batas Cakupan</h4><p>Penerapan langsung untuk evaluasi investasi ruang tunggu.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hubungan lambda_eff dan Hukum Little di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Memakai laju kedatangan bruto lambda saat menghitung proyeksi omzet sistem yang sering menolak pelanggan.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat bahwa Hukum Little versi kapasitas terbatas wajib ditulis L = lambda_eff W dan L_q = lambda_eff W_q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memisahkan L/W memakai lambda_eff secara konsisten.</p>
<h4>Poin bahasan</h4><p>L = lambda_eff W; L_q = lambda_eff W_q; W = W_q + 1/mu.</p>
<h4>Definisi &amp; notasi</h4><p>Memakai lambda bruto pada Hukum Little menghasilkan waktu tunggu W yang terlalu kecil dan salah!</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis lambda_eff di setiap baris perhitungan W dan W_q.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bengkel (lambda_eff = 3,508/jam), jika L = 1,9846 mobil, maka W = 1,9846 / 3,508 = 0,5657 jam (33,9 menit). Jika salah memakai lambda bruto = 6, didapat 1,9846 / 6 = 0,3308 jam (19,8 menit, salah besar!). Latihan: Berapa W_q bila 1/mu = 0,25 jam (15 menit)? Kunci: 33,9 - 15 = 18,9 menit.</p>
<h4>Batas Cakupan</h4><p>Hukum Little pada sistem terbatas.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung peluang dan lambda_eff di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Membagi L dengan lambda bruto (6) alih-alih lambda_eff (3,508).</p>
</details>
<details>
<summary><h3>E. Latihan menghitung peluang penuh</h3></summary>
<p><strong>Catatan:</strong> Melatih rangkaian lengkap: lambda, mu, K -&gt; P_0 -&gt; P_K -&gt; lambda_eff -&gt; utilisasi aktual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengeksekusi rantai 4 langkah tanpa galat.</p>
<h4>Poin bahasan</h4><p>Rantai hitung: rho -&gt; P_0 -&gt; P_K -&gt; lambda_eff.</p>
<h4>Definisi &amp; notasi</h4><p>Selalu cocokkan hasil lambda_eff/mu terhadap 1 - P_0.</p>
<h4>Rumus &amp; prosedur</h4><p>Kerjakan berurutan pada M/M/1/2 dengan lambda = 5, mu = 5 (rho = 1).</p>
<h4>Contoh &amp; latihan</h4><p>rho = 1, K = 2: P_0 = P_1 = P_2 = 1/3 ≈ 0,3333. lambda_eff = 5 x (1 - 1/3) = 10/3 ≈ 3,333/jam. Utilisasi = (10/3)/5 = 2/3 = 1 - 1/3 (cocok!). Latihan: Hitung lambda_eff bila K dinaikkan ke 4 (rho tetap 1). Kunci: P_4 = 1/5 =&gt; lambda_eff = 5 x 4/5 = 4,0/jam.</p>
<h4>Batas Cakupan</h4><p>Penguatan rantai hitung inti.</p>
<h4>Keterkaitan</h4><p>Menutup dengan pemeriksaan batas ruang di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Melewatkan verifikasi identitas lambda_eff/mu = 1 - P_0.</p>
</details>
<details>
<summary><h3>F. Memeriksa batas ruang</h3></summary>
<p><strong>Catatan:</strong> Memastikan tidak ada arus kedatangan tambahan (seperti pelanggan kembali / retry) yang diam-diam memperbesar lambda efektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan model penolakan hilang (loss system) dari model pelanggan mengulang (retrial).</p>
<h4>Poin bahasan</h4><p>Loss system (pergi selamanya) vs retrial queue.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam buku ini, pelanggan yang ditolak dianggap hilang (lost calls cleared), bukan mencoba masuk kembali 5 menit kemudian.</p>
<h4>Rumus &amp; prosedur</h4><p>Nyatakan asumsi lost-customer secara eksplisit pada setiap kasus.</p>
<h4>Contoh &amp; latihan</h4><p>Pada call center sibuk, pelanggan yang ditolak sering menelepon ulang (retrial) sehingga lambda nyata melonjak melebihi lambda awal. Di model M/M/c/K klasik, asumsi ini diabaikan. Latihan: Apa akibat bila banyak pelanggan melakukan retrial? Kunci: Peluang sibuk aktual menjadi lebih tinggi dari ramalan rumus M/M/c/K.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 4 menuju jumlah rata-rata dalam sistem L di Bab 5.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 menuju jumlah rata-rata dalam sistem Bab 5. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menerapkan rumus loss system tanpa mencatat adanya perilaku retrial pelanggan.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Jumlah rata-rata dalam sistem terbatas</h2></summary>
<p><strong>Catatan:</strong> Bab 5 membahas perhitungan jumlah rata-rata pelanggan dalam sistem (L) dan dalam antrean (L_q) untuk M/M/1/K.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung L = Sigma n P_n secara langsung dan membandingkannya dengan rumus tertutup M/M/1/K.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung L dan L_q = L - (1 - P_0) pada K kecil maupun sedang.</p>
<h4>Poin bahasan</h4><p>L = Sigma_{n=0}^K n P_n; L_q = L - (1 - P_0) untuk c = 1.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk rho = 1 pada M/M/1/K: L = K/2. Untuk rho != 1: L = rho/(1-rho) - ((K+1) rho^{K+1})/(1 - rho^{K+1}).</p>
<h4>Rumus &amp; prosedur</h4><p>Pada K &lt;= 5, hitung Sigma n P_n secara langsung agar minim kesalahan aljabar.</p>
<h4>Contoh &amp; latihan</h4><p>Dari bengkel M/M/1/3 (rho = 1,5): P_0=0,1231, P_1=0,1846, P_2=0,2769, P_3=0,4154. L = 0(0,1231) + 1(0,1846) + 2(0,2769) + 3(0,4154) = 0,1846 + 0,5538 + 1,2462 = 1,9846 mobil. L_q = 1,9846 - (1 - 0,1231) = 1,1077 mobil. Latihan: Hitung L dan L_q pada M/M/1/4 dengan rho = 1. Kunci: L = 4/2 = 2,0; P_0 = 0,2 =&gt; L_q = 2,0 - 0,8 = 1,2 pelanggan.</p>
<h4>Batas Cakupan</h4><p>Perhitungan presisi L dan L_q sistem satu pelayan terbatas.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 5 menuju verifikasi batas L di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menghitung L_q sebagai L - rho (salah untuk M/M/1/K karena harus dikurangi utilisasi aktual 1 - P_0!).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji batas logis: 0 &lt;= L &lt;= K dan 0 &lt;= L_q &lt;= K - c.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menangkap kesalahan rumus jika L &gt; K atau L_q &lt; 0.</p>
<h4>Poin bahasan</h4><p>Rentang sah: 0 &lt;= L &lt;= K; 0 &lt;= L_q &lt;= K - 1 (untuk c = 1).</p>
<h4>Definisi &amp; notasi</h4><p>Karena sistem tidak pernah memuat lebih dari K pelanggan, nilai rata-ratanya tidak mungkin melampaui K.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan L dengan K dan L_q dengan K - 1.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bengkel (K = 3): L = 1,9846 &lt;= 3 dan L_q = 1,1077 &lt;= 2 (sah!). Latihan: Bila ada mahasiswa memakai rumus M/M/1 (L = rho/(1-rho)) pada rho = 0,9 dan K = 3 lalu mendapat L = 9, mengapa jelas salah? Kunci: L = 9 jauh melampaui kapasitas maksimum K = 3.</p>
<h4>Batas Cakupan</h4><p>Audit kewajaran batas nilai L dan L_q.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan hubungan L dan kapasitas di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengurangkan lambda/mu dari L ketika lambda &gt; mu sehingga menghasilkan L_q negatif.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan hubungan antara rata-rata jumlah dalam antrean L_q dan pemanfaatan ruang tunggu (L_q / (K - c)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi tingkat kepadatan kursi tunggu dari rasio L_q / (K - c).</p>
<h4>Poin bahasan</h4><p>Okupansi kursi tunggu = L_q / (K - c).</p>
<h4>Definisi &amp; notasi</h4><p>Bila rata-rata okupansi kursi sudah &gt; 60%, sistem sering mencapai kondisi penuh K.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi L_q dengan jumlah kursi tunggu (K - c).</p>
<h4>Contoh &amp; latihan</h4><p>Pada bengkel M/M/1/3 (2 kursi tunggu): okupansi kursi rata-rata = 1,1077 / 2 = 55,4%. Latihan: Berapa rata-rata jumlah kursi kosong di bengkel? Kunci: 2 - 1,1077 = 0,8923 kursi.</p>
<h4>Batas Cakupan</h4><p>Interpretasi praktis ruang tunggu.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan perbedaan L vs L_q di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menggunakan L / K tanpa memisahkan pelanggan yang sedang dilayani.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat identitas universal: L - L_q = rata-rata pelanggan sedang dilayani = lambda_eff / mu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi hasil L dan L_q dalam satu baris.</p>
<h4>Poin bahasan</h4><p>L - L_q = L_s = lambda_eff / mu.</p>
<h4>Definisi &amp; notasi</h4><p>Identitas ini berlaku untuk seluruh model M/M/c/K (c = 1 maupun c &gt; 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangkan L - L_q lalu cocokkan dengan lambda_eff / mu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bengkel: L - L_q = 1,9846 - 1,1077 = 0,8769; lambda_eff / mu = 3,508 / 4 = 0,8770 (cocok!). Latihan: Untuk M/M/2/5 dengan lambda_eff = 3/jam dan mu = 2/jam per pelayan, berapa L - L_q? Kunci: 3 / 2 = 1,5 pelanggan sedang dilayani.</p>
<h4>Batas Cakupan</h4><p>Rekonsiliasi L, L_q, dan utilisasi.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek batas ruang di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menyangka L - L_q selalu tepat sama dengan 1 saat sistem ramai.</p>
</details>
<details>
<summary><h3>E. Memeriksa batas ruang</h3></summary>
<p><strong>Catatan:</strong> Memastikan rumus L pada rho = 1 menggunakan L = K/2 (menghindari pembagian nol 0/0 pada rumus umum).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menangani titik singular rho = 1 secara bersih.</p>
<h4>Poin bahasan</h4><p>Kasus khusus rho = 1 =&gt; P_n = 1/(K + 1) =&gt; L = K/2.</p>
<h4>Definisi &amp; notasi</h4><p>Ketika rho tepat 1, rumus rho/(1-rho) membagi dengan nol; wajib beralih ke L = K/2.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek apakah |rho - 1| &lt; 1e-9 sebelum memanggil rumus tertutup.</p>
<h4>Contoh &amp; latihan</h4><p>Pada M/M/1/6 dengan lambda = 5, mu = 5 (rho = 1): langsung peroleh L = 6/2 = 3,0, P_0 = 1/7, L_q = 3 - 6/7 = 15/7 ≈ 2,143. Latihan: Berapa L pada M/M/1/10 dengan rho = 1? Kunci: 10/2 = 5,0 pelanggan.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 5 menuju waktu rata-rata dalam sistem di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 menuju waktu rata-rata dalam sistem Bab 6. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Memasukkan rho = 1 langsung ke rumus pecahan (1-rho) sehingga kalkulator menampilkan error.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Waktu rata-rata dalam sistem terbatas</h2></summary>
<p><strong>Catatan:</strong> Bab 6 menerapkan Hukum Little memakai lambda_eff untuk menghitung waktu rata-rata dalam sistem (W) dan waktu tunggu dalam antrean (W_q) bagi pelanggan yang berhasil masuk.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung W = L / lambda_eff dan W_q = L_q / lambda_eff lengkap dengan konversi jam ke menit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan waktu tunggu di antrean (W_q) dari total waktu tinggal di sistem (W).</p>
<h4>Poin bahasan</h4><p>W = L / lambda_eff; W_q = L_q / lambda_eff; W = W_q + 1/mu.</p>
<h4>Definisi &amp; notasi</h4><p>W dan W_q hanya berlaku bagi pelanggan yang BERHASIL masuk (tidak ditolak).</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi L dan L_q dengan lambda_eff (bukan lambda bruto!), lalu kalikan 60 untuk menit.</p>
<h4>Contoh &amp; latihan</h4><p>M/M/1/4 (lambda = 4/jam, mu = 4/jam, rho = 1): P_0 = P_4 = 0,2; lambda_eff = 4(0,8) = 3,2/jam; L = 2,0; L_q = 1,2. Maka W = 2,0 / 3,2 = 0,625 jam (37,5 menit); W_q = 1,2 / 3,2 = 0,375 jam (22,5 menit). Cek: 22,5 + 15 = 37,5 menit (tepat!). Latihan: Berapa W jika lambda = 5, mu = 5, K = 4? Kunci: L = 2, lambda_eff = 4 =&gt; W = 2/4 = 0,5 jam (30 menit).</p>
<h4>Batas Cakupan</h4><p>Penerapan presisi Hukum Little.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju verifikasi identitas W = W_q + 1/mu di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menghitung W dengan membagi L oleh lambda bruto.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji konsistensi W - W_q = 1/mu dan batas atas W &lt;= K / mu (heuristik kasar).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi kesalahan konversi satuan waktu (jam vs menit).</p>
<h4>Poin bahasan</h4><p>W - W_q = 1/mu.</p>
<h4>Definisi &amp; notasi</h4><p>Selisih total waktu di sistem dan waktu menunggu antrean harus tepat sama dengan rata-rata waktu layanan 1/mu.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung W - W_q dalam menit dan bandingkan dengan 60 / mu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus Subbab A (mu = 4/jam =&gt; layanan 15 menit): W - W_q = 37,5 - 22,5 = 15,0 menit (tepat!). Latihan: Jika ada yang mendapat W = 20 menit dan W_q = 12 menit pada layanan 15 menit, apa kesalahannya? Kunci: 20 - 12 = 8 != 15, berarti ada kesalahan hitung pada L atau L_q.</p>
<h4>Batas Cakupan</h4><p>Audit cepat satuan dan konsistensi W dan W_q.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan interpretasi pelanggan di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengurangkan waktu dalam jam dan menit tanpa menyamakan satuan.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menegaskan bahwa waktu tunggu pelanggan yang ditolak tidak masuk ke perhitungan W_q (karena mereka menunggu 0 menit lalu pergi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan sudut pandang pelanggan yang masuk vs seluruh pelanggan yang datang.</p>
<h4>Poin bahasan</h4><p>Rata-rata bersyarat (conditional on entering).</p>
<h4>Definisi &amp; notasi</h4><p>Bila manajemen ingin memasukkan waktu tunggu 0 bagi yang ditolak, itu mencampur pengalaman dua kelompok berbeda dan menutupi masalah penolakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu laporkan dua angka berdampingan: P_K (persentase ditolak) dan W_q (waktu tunggu yang masuk).</p>
<h4>Contoh &amp; latihan</h4><p>Pada M/M/1/1 (tanpa ruang tunggu): W_q selalu tepat 0 menit karena tak ada yang mengantre, namun 50% pelanggan (bila rho = 1) langsung ditolak! Latihan: Mengapa melaporkan 'W_q = 0 menit' sendirian sangat menyesatkan pada M/M/1/1? Kunci: Karena menyembunyikan kegagalan melayani setengah pelanggan.</p>
<h4>Batas Cakupan</h4><p>Etika pelaporan metrik layanan.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan dua metrik berpasangan di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Membanggakan W_q rendah tanpa melaporkan tingginya P_K.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun kartu metrik sistem terbatas: P_K | lambda_eff | L | L_q | W | W_q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki standar pelaporan lengkap 6 angka kinerja.</p>
<h4>Poin bahasan</h4><p>Enam metrik inti M/M/c/K.</p>
<h4>Definisi &amp; notasi</h4><p>Keenam angka ini cukup untuk evaluasi kapasitas, kepuasan tunggu, dan kehilangan pendapatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi satu baris ringkas untuk tiap konfigurasi K yang diuji.</p>
<h4>Contoh &amp; latihan</h4><p>M/M/1/4 (rho=1, lambda=4): P_K=20% | lambda_eff=3,2 | L=2,0 | L_q=1,2 | W=37,5 mnt | W_q=22,5 mnt. Latihan: Jika K turun menjadi 2 (rho=1, lambda=4), berapa keenam angka tersebut? Kunci: P_2=33,3% | lambda_eff=2,67 | L=1,0 | L_q=0,33 | W=22,5 mnt | W_q=7,5 mnt.</p>
<h4>Batas Cakupan</h4><p>Standarisasi perbandingan antar-skenario K.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung peluang penuh dan waktu tunggu di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mencatat hanya W tanpa mencatat P_K.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung peluang penuh</h3></summary>
<p><strong>Catatan:</strong> Melatih pengecekan dampak penurunan K dari 4 ke 2 terhadap P_K dan W_q secara bersamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengkuantifikasi pertukaran 'hemat ruang &amp; tunggu lebih singkat' vs 'banyak pelanggan ditolak'.</p>
<h4>Poin bahasan</h4><p>Perbandingan K = 4 vs K = 2 pada rho = 1.</p>
<h4>Definisi &amp; notasi</h4><p>Menurunkan K memangkas W_q secara tajam namun menaikkan P_K.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan selisih P_K dan W_q kedua konfigurasi.</p>
<h4>Contoh &amp; latihan</h4><p>Dari catatan Subbab D: memangkas K dari 4 ke 2 menurunkan W_q dari 22,5 ke 7,5 menit (-15 menit!), tetapi menaikkan penolakan dari 20% ke 33,3% (+13,3 poin persen!). Latihan: Mana yang lebih baik jika kehilangan 1 pelanggan bernilai Rp50.000 sedangkan menunggu 10 menit hampir tak berbiaya? Kunci: K = 4 (atau bahkan lebih besar lagi).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 6 menuju analisis pengaruh batas ruang di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 menuju pengaruh batas ruang terhadap tunggu Bab 7. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Memilih K kecil semata karena W_q-nya lebih rendah.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Pengaruh batas ruang terhadap tunggu</h2></summary>
<p><strong>Catatan:</strong> Bab 7 membandingkan secara langsung bagaimana perubahan kapasitas K menggeser seluruh kurva P_K, L_q, dan W_q dari K = 1 hingga mendekati batas tak terhingga (M/M/1).</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Menyusun tabel perbandingan M/M/1/K untuk K = 1, 2, 4, 8, dan tak terhingga pada rho = 0,8.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat konvergensi metrik ke rumus M/M/1 klasik saat K membesar.</p>
<h4>Poin bahasan</h4><p>Konvergensi M/M/1/K -&gt; M/M/1 saat K -&gt; tak terhingga (bila rho &lt; 1).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk rho = 0,8 pada M/M/1 tak terbatas: L = 0,8/0,2 = 4,0; L_q = 3,2; P_K = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai P_K dan L tiap baris terhadap batas tak terhingga.</p>
<h4>Contoh &amp; latihan</h4><p>Pada rho = 0,8: K=1 (P_K=44,4%, L=0,44); K=2 (P_K=26,2%, L=0,84); K=4 (P_K=12,2%, L=1,52); K=8 (P_K=3,1%, L=2,61); tak terhingga (P_K=0%, L=4,00). Latihan: Kapan M/M/1/K tidak pernah konvergen ke angka berhingga saat K -&gt; tak terhingga? Kunci: Ketika rho &gt;= 1.</p>
<h4>Batas Cakupan</h4><p>Visualisasi konvergensi kapasitas terbatas ke tak terbatas.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 menuju pemeriksaan pola peningkatan W_q di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menggunakan aproksimasi M/M/1 tak terbatas pada K = 4 saat rho = 0,8 (padahal L meleset dari 1,52 ke 4,0!).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi bahwa setiap kenaikan K pada rho &lt; 1 selalu menaikkan L menuju rho/(1-rho) dan menurunkan P_K menuju 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa monotonisitas tabel perbandingan.</p>
<h4>Poin bahasan</h4><p>Monotonisitas: P_K turun, lambda_eff naik, L naik, W naik.</p>
<h4>Definisi &amp; notasi</h4><p>Tidak mungkin menambah ruang tunggu membuat P_K bertambah atau L berkurang pada input tetap.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa arah tanda selisih antarbaris pada tiap kolom.</p>
<h4>Contoh &amp; latihan</h4><p>Dari K=4 ke K=8 pada rho = 0,8: P_K turun 9,1 poin persen (12,2% -&gt; 3,1%) dan L naik +1,09 pelanggan (1,52 -&gt; 2,61). Latihan: Bila seorang analis mendapati W turun saat K naik dari 4 ke 8, apa indikasinya? Kunci: Terjadi kesalahan rumus (biasanya masih memakai lambda bruto di satu baris).</p>
<h4>Batas Cakupan</h4><p>Audit monotonisitas tabel sensitivitas.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan pemilihan ukuran K yang seimbang di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Tidak melakukan cek monotonisitas antarbaris K.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menarik aturan praktis: bila rho &lt; 0,7 dan P_K &lt; 1%, model M/M/1 tak terbatas sudah cukup akurat sebagai pendekatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memutuskan kapan perlu memakai rumus M/M/1/K yang lebih lengkap.</p>
<h4>Poin bahasan</h4><p>Ambang pendekatan M/M/1 vs M/M/1/K.</p>
<h4>Definisi &amp; notasi</h4><p>Pada rho tinggi (0,8-1,2), galat mengabaikan batas K sangat besar bahkan untuk K = 8 atau 10.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa nilai rho^K: bila sangat kecil (&lt; 0,01) dan rho &lt; 0,8, pendekatan tak terbatas memadai.</p>
<h4>Contoh &amp; latihan</h4><p>Pada rho = 0,5 dan K = 8, P_8 = 0,2% sehingga selisih L terhadap M/M/1 sangat kecil. Sebaliknya, pada rho = 0,9 dan K = 8, P_8 ≈ 6,3% sehingga mengabaikan batas K merusak akurasi. Latihan: Apakah boleh memakai M/M/1 bila rho = 0,95 dan K = 5? Kunci: Tidak boleh; wajib M/M/1/5.</p>
<h4>Batas Cakupan</h4><p>Panduan pemilihan model efisien.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan rekomendasi di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Memakai aturan 'K = 5 sudah besar' tanpa memeriksa nilai rho.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat batas atas waktu tunggu W_q(K) yang boleh ditoleransi sebelum pelanggan merasa tidak nyaman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memadukan dua kendala: batas atas P_K dan batas atas W_q.</p>
<h4>Poin bahasan</h4><p>Masalah optimasi ganda: P_K &lt;= alpha dan W_q &lt;= beta.</p>
<h4>Definisi &amp; notasi</h4><p>Kadang menambah ruang tunggu saja tidak sanggup memenuhi keduanya sekaligus; solusi sejatinya adalah menambah pelayan c!</p>
<h4>Rumus &amp; prosedur</h4><p>Uji apakah ada nilai K yang memenuhi P_K &lt;= alpha sekaligus W_q &lt;= beta.</p>
<h4>Contoh &amp; latihan</h4><p>Bila toko ingin P_K &lt;= 5% sekaligus W_q &lt;= 10 menit namun K besar justru mendorong W_q ke 25 menit, maka tidak ada nilai K yang menyelesaikan masalah dengan 1 pelayan; wajib naik ke c = 2 pelayan. Latihan: Apa dampak menambah pelayan dari c = 1 ke c = 2 pada K tetap? Kunci: P_K dan W_q sama-sama turun drastis sekaligus!</p>
<h4>Batas Cakupan</h4><p>Pembedaan solusi 'perluas ruang' vs 'tambah pelayan'.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Terus memperluas ruang tunggu padahal akar masalahnya adalah kekurangan pelayan c.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung peluang penuh</h3></summary>
<p><strong>Catatan:</strong> Melatih pengecekan nilai rho^K pada dua tingkat beban (rho = 0,4 vs rho = 0,9) untuk K = 6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung seberapa cepat P_K mendekati nol pada beban ringan.</p>
<h4>Poin bahasan</h4><p>rho^K untuk K = 6.</p>
<h4>Definisi &amp; notasi</h4><p>P_6 = (1 - rho) rho^6 / (1 - rho^7).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi pada rho = 0,4 dan rho = 0,9.</p>
<h4>Contoh &amp; latihan</h4><p>Pada rho = 0,4: rho^6 = 0,0041 =&gt; P_6 = 0,6 x 0,0041 / 0,9984 ≈ 0,25%. Pada rho = 0,9: rho^6 = 0,5314 =&gt; P_6 = 0,1 x 0,5314 / 0,5217 ≈ 10,19% (40 kali lebih besar!). Latihan: Berapa K agar pada rho = 0,4 didapat P_K &lt;= 0,5%? Kunci: K = 5 atau K = 6 sudah memenuhi.</p>
<h4>Batas Cakupan</h4><p>Sensitivitas beban terhadap peluang penuh.</p>
<h4>Keterkaitan</h4><p>Menutup dengan pemeriksaan batas ruang di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menganggap kenaikan rho dari 0,4 ke 0,9 hanya menaikkan P_6 sekitar dua kali lipat.</p>
</details>
<details>
<summary><h3>F. Memeriksa batas ruang</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kelayakan ruang fisik sebelum mengusulkan K yang lebih tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyandingkan kebutuhan slot teoretis dengan luas area m^2 yang tersedia.</p>
<h4>Poin bahasan</h4><p>Luas area = K x luas per slot (misal 1,5 m^2/kursi atau 12,5 m^2/parkir).</p>
<h4>Definisi &amp; notasi</h4><p>Jika K ideal melampaui ruang fisik, beralih ke perbaikan kecepatan layanan mu atau penambahan pelayan c.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan (K - c) dengan standar luas per orang/kendaraan.</p>
<h4>Contoh &amp; latihan</h4><p>Menambah 10 kursi tunggu klinik membutuhkan ~15 m^2. Bila ruangan hanya tersisa 6 m^2 (maks 4 kursi), solusi wajib mengarah ke penjadwalan janji temu atau tambahan perawat. Latihan: Jika 1 petak parkir butuh 12,5 m^2, berapa luas minimal untuk 8 petak? Kunci: 100 m^2 (belum termasuk lajur manuver).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 7 menuju antrean dengan pelanggan membatalkan di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 menuju antrean dengan pelanggan membatalkan Bab 8. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Merekomendasikan K = 15 tanpa mengecek ketersediaan luas fisik.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Antrean dengan pelanggan membatalkan</h2></summary>
<p><strong>Catatan:</strong> Bab 8 memperkenalkan perilaku pelanggan manusia yang bisa menolak masuk (balking) atau keluar setelah menunggu terlalu lama (reneging).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Memodelkan balking sebagai laju kedatangan bergantung keadaan lambda_n &lt; lambda (misal lambda_n = lambda / (n + 1)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan peluang keadaan P_n dengan persamaan keseimbangan birth-death.</p>
<h4>Poin bahasan</h4><p>Balking: lambda_n menurun saat n naik; Reneging: laju keluar mu_n = c mu + (n - c) theta.</p>
<h4>Definisi &amp; notasi</h4><p>Keseimbangan rinci: lambda_{n-1} P_{n-1} = mu_n P_n.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rasio r_n = (lambda_0 ... lambda_{n-1}) / (mu_1 ... mu_n), lalu P_0 = 1 / Sigma r_n.</p>
<h4>Contoh &amp; latihan</h4><p>M/M/1/2 dengan lambda_0 = 4, lambda_1 = 2 (separuh pelanggan enggan saat ada 1 orang di dalam), mu = 4. Rasio: r_0 = 1, r_1 = 4/4 = 1, r_2 = (4 x 2)/(4 x 4) = 0,5. Total = 2,5 =&gt; P_0 = 0,40; P_1 = 0,40; P_2 = 0,20. Latihan: Berapa laju kedatangan efektif total? Kunci: lambda_0 P_0 + lambda_1 P_1 = 4(0,4) + 2(0,4) = 2,4 pelanggan/jam.</p>
<h4>Batas Cakupan</h4><p>Pengenalan model birth-death dengan balking/reneging.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 menuju pemeriksaan hasil reneging di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Memakai lambda tetap padahal soal menyatakan sebagian pelanggan batal masuk saat melihat antrean.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Membandingkan sistem tanpa balking vs dengan balking pada parameter yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa balking menurunkan panjang antrean namun memangkas laju pelanggan terlayani.</p>
<h4>Poin bahasan</h4><p>Efek balking: P_K turun, L turun, lambda_eff turun.</p>
<h4>Definisi &amp; notasi</h4><p>Balking berfungsi seperti 'katup pengaman alami' yang mengurangi kepadatan tetapi mengorbankan omzet.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan P_2 dan lambda_eff tanpa balking (rho=1 =&gt; P_2=0,333, lambda_eff=2,67) vs dengan balking (P_2=0,20, lambda_eff=2,40).</p>
<h4>Contoh &amp; latihan</h4><p>Di contoh Subbab A, balking menurunkan waktu tunggu pelanggan yang masuk, tetapi memangkas pelanggan terlayani dari 2,67 menjadi 2,40/jam (kehilangan 10% omzet tambahan!). Latihan: Bila seorang manajer hanya melihat antrean makin pendek, salah tafsir apa yang terjadi? Kunci: Mengira pelayanan membaik padahal pelanggan kabur karena malas menunggu.</p>
<h4>Batas Cakupan</h4><p>Pembedaan perbaikan layanan vs kaburnya pelanggan.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan reneging di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menganggap antrean yang memendek otomatis menandakan peningkatan kepuasan pelanggan.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan dampak reneging (keluar di tengah antrean) pada call center dan layanan gawat darurat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung laju total kehilangan pelanggan akibat reneging (abandonment rate).</p>
<h4>Poin bahasan</h4><p>Total laju reneging = Sigma_{n=c+1}^K (n - c) theta P_n.</p>
<h4>Definisi &amp; notasi</h4><p>Pelanggan yang sudah masuk lalu reneging tetap membuang kapasitas ruang dan menurunkan kepuasan lebih parah dibanding balking.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai apakah data kehilangan pelanggan berasal dari 'batal masuk' (balk) atau 'batal di tengah' (renege).</p>
<h4>Contoh &amp; latihan</h4><p>Call center yang menerima 100 panggilan/jam dengan 12% abandon rate berarti 12 penelepon menutup telepon setelah sempat menunggu (reneging). Latihan: Cara operasional apa untuk menekan balking dan reneging? Kunci: Berikan informasi estimasi waktu tunggu akurat atau fitur callback.</p>
<h4>Batas Cakupan</h4><p>Aplikasi nyata manajemen antrean jasa.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan perbedaan metrik di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan balking dan reneging ke satu angka tanpa membedakan penyebabnya.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat struktur tabel birth-death: n | lambda_n | mu_n | r_n | P_n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki format baku untuk setiap antrean bergantung keadaan.</p>
<h4>Poin bahasan</h4><p>Lima kolom tabel birth-death.</p>
<h4>Definisi &amp; notasi</h4><p>Format ini universal untuk balking, reneging, dan sumber terbatas (Bab 9).</p>
<h4>Rumus &amp; prosedur</h4><p>Isi rasio kumulatif r_n dan normalisasi P_n = r_n / Sigma r_n.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab A: n=0 (4, -, 1, 0,40); n=1 (2, 4, 1, 0,40); n=2 (0, 4, 0,5, 0,20). Jumlah P_n = 1,00. Latihan: Jika ada reneging theta = 1/jam pada keadaan n = 2 (1 menunggu), berapa nilai mu_2? Kunci: mu + theta = 4 + 1 = 5/jam.</p>
<h4>Batas Cakupan</h4><p>Kerangka tabel serbaguna birth-death.</p>
<h4>Keterkaitan</h4><p>Menutup dengan pemeriksaan batas ruang di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Lupa menetapkan lambda_K = 0 di baris terakhir.</p>
</details>
<details>
<summary><h3>E. Memeriksa batas ruang</h3></summary>
<p><strong>Catatan:</strong> Memastikan bahwa pada sistem dengan reneging cepat, tetap ada batas fisik K di dalam fasilitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggabungkan hard cap K dan laju reneging theta dalam satu model.</p>
<h4>Poin bahasan</h4><p>Kombinasi M/M/c/K + reneging.</p>
<h4>Definisi &amp; notasi</h4><p>Bila kapasitas ruang cukup besar dan reneging kuat, pelanggan jarang membentur dinding K namun abandonment rate tetap tinggi.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kedua metrik sekaligus: P_K (penolakan di pintu) dan P(renege).</p>
<h4>Contoh &amp; latihan</h4><p>Pada ruang tunggu bank berisi 20 kursi dengan rata-rata sabar 15 menit (theta = 4/jam), nyaris tidak ada yang ditolak di pintu (P_20 ~ 0%), tetapi banyak nasabah meninggalkan antrean setelah 15 menit. Latihan: Metrik mana yang paling tepat dipantau bank tersebut? Kunci: Persentase abandonment (reneging), bukan hanya P_20.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 8 menuju antrean sumber terbatas di Bab 9.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 menuju antrean sumber terbatas Bab 9. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Hanya memantau P_K dan mengabaikan tingkat pembatalan di dalam antrean.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Antrean dengan sumber terbatas</h2></summary>
<p><strong>Catatan:</strong> Bab 9 membahas model populasi/sumber terbatas (finite calling population, M/M/c//M) seperti masalah perbaikan mesin di satu pabrik.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Memodelkan M mesin identik yang masing-masing rusak dengan laju lambda dan diperbaiki oleh 1 teknisi dengan laju mu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan laju kedatangan bergantung keadaan lambda_n = (M - n) lambda.</p>
<h4>Poin bahasan</h4><p>Populasi sumber M, laju rusak per mesin lambda, laju perbaikan mu.</p>
<h4>Definisi &amp; notasi</h4><p>Saat n mesin sedang rusak/diperbaiki, hanya tersisa (M - n) mesin aktif yang bisa rusak sehingga lambda_n = (M - n) lambda.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi tabel birth-death untuk n = 0, 1, ..., M dengan lambda_n = (M - n) lambda.</p>
<h4>Contoh &amp; latihan</h4><p>Pabrik punya M = 3 mesin, laju rusak per mesin lambda = 1/jam, 1 teknisi mu = 2/jam. n=0: lambda_0=3; n=1: lambda_1=2; n=2: lambda_2=1; n=3: lambda_3=0. Rasio: r_0=1, r_1=3/2=1,5, r_2=(3x2)/4=1,5, r_3=(3x2x1)/8=0,75. Total = 4,75 =&gt; P_0 = 0,2105; P_1 = 0,3158; P_2 = 0,3158; P_3 = 0,1579. Latihan: Berapa rata-rata mesin yang rusak/menunggu (L)? Kunci: 1(0,3158)+2(0,3158)+3(0,1579) = 1,421 mesin.</p>
<h4>Batas Cakupan</h4><p>Model klasik machine-repairman.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju pemeriksaan laju efektif di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Memakai lambda konstan M x lambda di setiap keadaan n (seolah mesin yang sudah rusak bisa rusak dua kali!).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menghitung laju kerusakan efektif lambda_eff = lambda (M - L) dan memverifikasinya terhadap mu (1 - P_0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melakukan cek silang Hukum Little pada populasi sumber terbatas.</p>
<h4>Poin bahasan</h4><p>Identitas: lambda_eff = lambda (M - L) = mu (1 - P_0).</p>
<h4>Definisi &amp; notasi</h4><p>Nilai lambda_eff tidak lagi sama dengan lambda(1 - P_M), melainkan proporsional terhadap rata-rata mesin yang masih beroperasi (M - L).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kedua sisi persamaan lambda(M - L) dan mu(1 - P_0).</p>
<h4>Contoh &amp; latihan</h4><p>Dari Subbab A: lambda(M - L) = 1 x (3 - 1,421) = 1,579 kerusakan/jam. Cek: mu(1 - P_0) = 2 x (1 - 0,2105) = 1,579 kerusakan/jam (identik!). Maka W = L / lambda_eff = 1,421 / 1,579 = 0,90 jam (54 menit downtime per kerusakan). Latihan: Berapa rata-rata mesin yang aktif berproduksi? Kunci: 3 - 1,421 = 1,579 mesin.</p>
<h4>Batas Cakupan</h4><p>Verifikasi konservasi mesin aktif vs rusak.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan nilai tambah teknisi kedua di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengira seluruh M mesin menghasilkan kerusakan dengan laju tetap.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan bahwa pada populasi sumber terbatas, kapasitas fisik otomatis terbatasi oleh M sehingga tidak pernah ada pelanggan yang 'ditolak di pintu'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan model kapasitas terbatas K (penolakan) dari model sumber terbatas M (populasi kecil).</p>
<h4>Poin bahasan</h4><p>K = batas ruang tunggu; M = jumlah total entitas dalam populasi.</p>
<h4>Definisi &amp; notasi</h4><p>Di model sumber terbatas, P_M adalah peluang seluruh mesin rusak bersamaan (system-wide outage), bukan peluang ditolak.</p>
<h4>Rumus &amp; prosedur</h4><p>Tafsirkan P_3 = 15,79% pada kasus pabrik sebagai probabilitas pabrik berhenti total.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus Subbab A, P_3 = 15,79% berarti sekitar 15,8% waktu ketiga mesin rusak bersamaan sehingga produksi nol. Menambah teknisi kedua (c = 2) memangkas P_3 secara drastis. Latihan: Mengapa sifat PASTA tidak berlaku pada model sumber terbatas? Kunci: Karena peluang melihat n mesin rusak saat sebuah mesin baru rusak bergantung pada (M - n), bukan merata.</p>
<h4>Batas Cakupan</h4><p>Pembedaan tajam model M/M/c/K dan M/M/c//M.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan ketersediaan mesin di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menyebut P_M pada masalah mesin sebagai 'peluang mesin baru ditolak masuk'.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat persentase ketersediaan mesin (availability) = (M - L) / M x 100%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerjemahkan output model ke KPI produksi pabrik.</p>
<h4>Poin bahasan</h4><p>Availability = (M - L) / M.</p>
<h4>Definisi &amp; notasi</h4><p>Semakin tinggi ketersediaan mesin, semakin rendah kerugian kehilangan produksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung (M - L)/M x 100% untuk tiap skenario jumlah teknisi.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan 1 teknisi (Subbab A): Availability = 1,579 / 3 = 52,6% (terlalu rendah!). Latihan: Jika tiap mesin menghasilkan Rp500.000/jam saat aktif, berapa kehilangan produksi per jam akibat 1,421 mesin rusak? Kunci: 1,421 x Rp500.000 = Rp710.500/jam.</p>
<h4>Batas Cakupan</h4><p>KPI operasional produksi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung peluang penuh di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melaporkan hanya W tanpa menghitung ketersediaan total armada mesin.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung peluang penuh</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan P_M (semua mesin rusak) untuk M = 2 mesin, lambda = 0,5, mu = 2 (1 teknisi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun r_0, r_1, r_2 dengan cepat.</p>
<h4>Poin bahasan</h4><p>r_0 = 1, r_1 = 2(0,5)/2 = 0,5, r_2 = 0,5 x (1(0,5)/2) = 0,125.</p>
<h4>Definisi &amp; notasi</h4><p>P_0 = 1 / 1,625 = 0,6154; P_1 = 0,3077; P_2 = 0,0769.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung L = P_1 + 2 P_2 dan ketersediaan armada.</p>
<h4>Contoh &amp; latihan</h4><p>L = 0,3077 + 2(0,0769) = 0,4615 mesin rusak. Ketersediaan = (2 - 0,4615)/2 = 76,9%. Peluang kedua mesin rusak bersamaan = 7,69%. Latihan: Cek lambda_eff = mu(1 - P_0) terhadap lambda(2 - L). Kunci: 2(1 - 0,6154) = 0,7692; 0,5(2 - 0,4615) = 0,7692 (identik!).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 9 menuju tabel peluang keadaan di Bab 10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 menuju tabel peluang keadaan Bab 10. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Salah mengalikan faktor (M - n) sehingga memakai r_2 = (2 x 2) / 4 = 1,0.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Tabel peluang keadaan</h2></summary>
<p><strong>Catatan:</strong> Bab 10 merapikan penyajian distribusi keadaan P_n dalam bentuk tabel kerja yang siap dipakai untuk menghitung P_K, L, L_q, dan peluang kumulatif.</p>
<details>
<summary><h3>A. Kolom jumlah pelanggan</h3></summary>
<p><strong>Catatan:</strong> Menyusun baris keadaan n dari 0 hingga batas maksimum K secara berurutan tanpa ada yang terlewat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan jumlah baris keadaan tepat K + 1 (termasuk keadaan kosong n = 0).</p>
<h4>Poin bahasan</h4><p>Indeks keadaan n in {0, 1, ..., K}.</p>
<h4>Definisi &amp; notasi</h4><p>Kapasitas K berarti ada K + 1 keadaan mungkin (0 hingga K).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis angka 0 sampai K di kolom pertama, beri keterangan 'kosong' pada 0 dan 'penuh' pada K.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk M/M/1/4, baris keadaan terdiri atas 5 baris: n = 0 (kosong), 1, 2, 3, dan 4 (penuh). Latihan: Berapa baris keadaan untuk M/M/2/5? Kunci: 5 + 1 = 6 baris (n = 0..5).</p>
<h4>Batas Cakupan</h4><p>Kerapian kolom keadaan pada tabel antrean.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 menuju pengisian kolom peluang di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Lupa memasukkan baris keadaan kosong n = 0.</p>
</details>
<details>
<summary><h3>B. Kolom peluang</h3></summary>
<p><strong>Catatan:</strong> Menambahkan kolom r_n (bobot relatif), P_n (peluang eksak), P_kumulatif, dan n x P_n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperoleh L langsung dari jumlah kolom n x P_n.</p>
<h4>Poin bahasan</h4><p>Kolom: n | r_n | P_n | Kumulatif | n x P_n.</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah kolom P_n = 1; baris terakhir kolom Kumulatif = 1; jumlah kolom n x P_n = L.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung r_n dari n = 0 sampai K, jumlahkan Sigma r_n, lalu isi tiga kolom lainnya.</p>
<h4>Contoh &amp; latihan</h4><p>Pada M/M/1/3 dengan rho = 0,8: r_0=1, r_1=0,8, r_2=0,64, r_3=0,512 (Sigma = 2,952). P_0=0,3388, P_1=0,2710, P_2=0,2168, P_3=0,1734. Jumlah n x P_n = 0 + 0,2710 + 0,4336 + 0,5202 = 1,2248. Latihan: Berapa nilai kolom Kumulatif pada n = 2? Kunci: 0,3388 + 0,2710 + 0,2168 = 0,8266 (1 - P_3).</p>
<h4>Batas Cakupan</h4><p>Tata letak tabel kerja universal.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju contoh pengisian lengkap di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menghitung r_n menggunakan pembulatan kasar sehingga Sigma P_n != 1.</p>
</details>
<details>
<summary><h3>C. Contoh pengisian</h3></summary>
<p><strong>Catatan:</strong> Mengisi penuh tabel keadaan untuk model dua pelayan terbatas M/M/2/4 dengan lambda = 3/jam, mu = 2/jam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung r_n ketika laju pelayanan mu_n berubah dari mu (n=1) ke 2 mu (n&gt;=2).</p>
<h4>Poin bahasan</h4><p>mu_1 = 2; mu_2 = mu_3 = mu_4 = 4.</p>
<h4>Definisi &amp; notasi</h4><p>Pada M/M/2/4: r_0=1, r_1=3/2=1,5, r_2=1,5x3/4=1,125, r_3=1,125x3/4=0,84375, r_4=0,84375x3/4=0,63281.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan mu_n = min(n, c) x mu pada tiap transisi n-1 ke n.</p>
<h4>Contoh &amp; latihan</h4><p>Sigma r_n = 5,10156. Maka P_0=0,1960, P_1=0,2940, P_2=0,2205, P_3=0,1654, P_4=0,1240. Peluang penuh P_4 = 12,40%. L = 0,2940 + 0,4410 + 0,4962 + 0,4960 = 1,727 pelanggan. Latihan: Hitung lambda_eff untuk M/M/2/4 tersebut. Kunci: 3 x (1 - 0,1240) = 2,628 pelanggan/jam.</p>
<h4>Batas Cakupan</h4><p>Contoh lengkap multi-pelayan berkapasitas terbatas.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan konsistensi tabel di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Memakai mu_1 = 4 (dua pelayan bekerja untuk satu pelanggan) di baris n = 1.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi baris n = 0..4 dengan identitas L_q = L - lambda_eff / mu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek hasil L_q dari kolom langsung max(n - c, 0) x P_n.</p>
<h4>Poin bahasan</h4><p>Uji silang L_q: Sigma_{n=c+1}^K (n - c) P_n vs L - lambda_eff / mu.</p>
<h4>Definisi &amp; notasi</h4><p>Kedua jalur harus menghasilkan nilai L_q identik.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 1 x P_3 + 2 x P_4 dan bandingkan dengan L - 2,628/2.</p>
<h4>Contoh &amp; latihan</h4><p>Jalur langsung: 1(0,1654) + 2(0,1240) = 0,4134 pelanggan. Jalur Little: 1,7272 - 1,3140 = 0,4132 pelanggan (identik dalam toleransi pembulatan!). Latihan: Berapa waktu tunggu antrean W_q dalam menit? Kunci: (0,4133 / 2,628) x 60 = 9,44 menit.</p>
<h4>Batas Cakupan</h4><p>Verifikasi dua jalur tabel M/M/c/K.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung peluang penuh di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangi faktor c = 2 pada indeks max(n - c, 0).</p>
</details>
<details>
<summary><h3>E. Latihan menghitung peluang penuh</h3></summary>
<p><strong>Catatan:</strong> Melatih pembacaan langsung peluang sistem memiliki minimal 2 pelanggan P(N &gt;= 2) dari kolom Kumulatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai komplemen P(N &gt;= 2) = 1 - P_kumulatif(1).</p>
<h4>Poin bahasan</h4><p>P(N &gt;= m) = 1 - P_kumulatif(m - 1).</p>
<h4>Definisi &amp; notasi</h4><p>Hati-hati pada batas indeks: 'minimal 2' berarti mulai dari n = 2, bukan mengurangi P_kumulatif(2).</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangkan P_kumulatif baris tepat di atas m dari 1.</p>
<h4>Contoh &amp; latihan</h4><p>Dari tabel Subbab C (P_0 = 0,1960, P_1 = 0,2940): P(semua pelayan sibuk, N &gt;= 2) = 1 - (0,1960 + 0,2940) = 0,5100 (51%). Latihan: Berapa peluang ada tepat 1 kursi tunggu terisi (n = 3)? Kunci: P_3 = 16,54%.</p>
<h4>Batas Cakupan</h4><p>Pembacaan cepat probabilitas kumulatif.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek batas ruang di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menghitung P(N &gt;= 2) sebagai 1 - P_kumulatif(2).</p>
</details>
<details>
<summary><h3>F. Memeriksa batas ruang</h3></summary>
<p><strong>Catatan:</strong> Memastikan tidak ada kesalahan copy-paste di baris terakhir K: jumlah r_K / Sigma r harus tepat P_K.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melakukan audit akhir baris penuh sebelum melaporkan P_K.</p>
<h4>Poin bahasan</h4><p>Validasi baris akhir K.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai Kumulatif pada baris K - 1 ditambah P_K wajib tepat 1,0000.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek P_kumulatif(K-1) + P_K.</p>
<h4>Contoh &amp; latihan</h4><p>Di Subbab C: 0,8760 + 0,1240 = 1,0000 (sah!). Latihan: Bila P_K terbaca 0,15 namun 1 - P_kumulatif(K-1) = 0,124, apa artinya? Kunci: Ada kesalahan hitung pada r_K atau normalisasi Sigma r_n.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 10 menuju penentuan ukuran ruang tunggu di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 menuju menentukan besar ruang tunggu Bab 11. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan uji 1 - P_kumulatif(K-1) = P_K.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Menentukan besar ruang tunggu</h2></summary>
<p><strong>Catatan:</strong> Bab 11 merumuskan keputusan desain kapasitas K yang optimal dengan meminimalkan total biaya per jam: biaya ruang ditambah biaya kehilangan pelanggan.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membandingkan total biaya TC(K) = C_ruang x (K - c) + C_tolak x lambda x P_K untuk K = 1, 2, 3, 4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan nilai K* yang menghasilkan total biaya terendah.</p>
<h4>Poin bahasan</h4><p>C_ruang = biaya sewa/pemeliharaan 1 slot tunggu per jam; C_tolak = margin hilang per pelanggan ditolak.</p>
<h4>Definisi &amp; notasi</h4><p>K* dipilih pada titik minimum TC(K) (atau bila ada kendala luas maksimum K_maks).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kedua komponen biaya untuk setiap K lalu jumlahkan.</p>
<h4>Contoh &amp; latihan</h4><p>Bengkel M/M/1/K (lambda = 4/jam, mu = 4/jam, rho = 1). C_ruang = Rp50.000/slot/jam, C_tolak = Rp200.000/pelanggan (lambda C_tolak = Rp800k). K=1: 0 + 800(1/2) = Rp400k. K=2: 50 + 800(1/3) = Rp316,7k. K=3: 100 + 800(1/4) = Rp300,0k (MINIMUM!). K=4: 150 + 800(1/5) = Rp310,0k. Latihan: Mengapa K = 4 mulai lebih mahal dari K = 3? Kunci: Penghematan penolakan (Rp40k) lebih kecil dari tambahan biaya sewa slot (Rp50k).</p>
<h4>Batas Cakupan</h4><p>Optimasi biaya kapasitas ruang tunggu.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju analisis marginal di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Hanya meminimalkan P_K tanpa memperhitungkan biaya sewa ruang tunggu.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi titik optimal K* = 3 dengan uji marginal: tambah slot hanya bila penghematan penolakan &gt;= C_ruang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek selisih biaya TC(K) - TC(K-1) tanpa salah tanda.</p>
<h4>Poin bahasan</h4><p>Uji marginal: Delta C_tolak &gt;= C_ruang.</p>
<h4>Definisi &amp; notasi</h4><p>Dari K = 2 ke 3, penghematan = 800k(1/3 - 1/4) = Rp66,7k &gt;= Rp50k (layak). Dari K = 3 ke 4, penghematan = 800k(1/4 - 1/5) = Rp40k &lt; Rp50k (stop!).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung penghematan marginal per tambahan 1 kursi dan bandingkan terhadap Rp50k.</p>
<h4>Contoh &amp; latihan</h4><p>Penghematan marginal: 1-&gt;2 (Rp133,3k, ambil), 2-&gt;3 (Rp66,7k, ambil), 3-&gt;4 (Rp40,0k, berhenti!). Hasil K* = 3 cocok 100% dengan tabel total biaya. Latihan: Bila biaya sewa ruang turun menjadi Rp35k/slot/jam, berapa K* baru? Kunci: K = 4 (karena penghematan Rp40k &gt;= Rp35k).</p>
<h4>Batas Cakupan</h4><p>Uji marginal efisiensi ekonomi.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan sensitivitas biaya di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memilih K = 4 hanya karena P_4 lebih kecil dari P_3.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum bahwa desain kapasitas selalu bergantung pada rasio biaya C_tolak / C_ruang, bukan semata angka P_K.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa bisnis bernilai transaksi tinggi butuh K lebih besar daripada layanan berbiaya murah.</p>
<h4>Poin bahasan</h4><p>Rasio keputusan lambda C_tolak / C_ruang.</p>
<h4>Definisi &amp; notasi</h4><p>Semakin mahal nilai pelanggan yang hilang (C_tolak), semakin besar ruang tunggu optimal K*.</p>
<h4>Rumus &amp; prosedur</h4><p>Hubungkan jenis industri dengan tinggi-rendahnya C_tolak.</p>
<h4>Contoh &amp; latihan</h4><p>Bengkel mobil mewah (C_tolak = Rp2 juta) layak menyediakan ruang tunggu jauh lebih luas dibanding kios fotokopi (C_tolak = Rp5.000). Latihan: Bila C_ruang sangat mahal (misal di pusat kota), strategi apa selain memperluas K? Kunci: Mempercepat layanan mu atau menambah sistem reservasi.</p>
<h4>Batas Cakupan</h4><p>Wawasan desain layanan lintas industri.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan rekomendasi di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menerapkan target P_K = 1% secara seragam ke seluruh bisnis tanpa menghitung nilai ekonomi pelanggan.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mendokumentasikan asumsi biaya C_ruang, C_tolak, serta hasil perbandingan K = 1..5 dalam satu tabel keputusan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menghasilkan laporan optimasi ruang yang siap diajukan ke manajemen.</p>
<h4>Poin bahasan</h4><p>Tabel keputusan: K | P_K | Biaya Ruang | Biaya Tolak | Total Biaya.</p>
<h4>Definisi &amp; notasi</h4><p>Tandai baris K* minimum beserta penghematannya dibanding kondisi saat ini.</p>
<h4>Rumus &amp; prosedur</h4><p>Sajikan penghematan per jam dan ekstrapolasi per bulan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bengkel (dari K=1 ke K*=3): hemat Rp100.000/jam. Untuk 200 jam kerja/bulan, penghematan mencapai Rp20 juta/bulan! Latihan: Jika ada kendala biaya renovasi awal Rp60 juta, berapa bulan waktu balik modal (payback period)? Kunci: 60 / 20 = 3 bulan.</p>
<h4>Batas Cakupan</h4><p>Penerjemahan hasil ke payback period investasi.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek batas ruang fisik di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melupakan biaya investasi awal renovasi saat melaporkan penghematan operasional.</p>
</details>
<details>
<summary><h3>E. Memeriksa batas ruang</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah solusi optimal K* = 3 dapat ditampung oleh tata letak fisik ruangan saat ini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menangani solusi terbatasi (constrained optimum) min(K*, K_maks).</p>
<h4>Poin bahasan</h4><p>K_final = min(K*, K_maks).</p>
<h4>Definisi &amp; notasi</h4><p>Jika K* &gt; K_maks, maka solusi terbaik yang mungkin adalah tepat di batas fisik K_maks (selama TC(K_maks) &lt; TC(K_awal)).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan K* terhadap K_maks fisik.</p>
<h4>Contoh &amp; latihan</h4><p>Jika ruang tunggu fisik maksimal hanya muat K_maks = 2, maka meski K* = 3 lebih murah, pilihan terbaik yang realistis adalah K = 2. Latihan: Berapa penghematan K = 2 dibanding K = 1 di Subbab A? Kunci: 400k - 316,7k = Rp83,3k/jam.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 11 menuju katalog kesalahan umum di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 menuju kesalahan umum kapasitas terbatas Bab 12. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Mengusulkan K* = 3 ke manajemen tanpa memeriksa ketersediaan lahan.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum kapasitas terbatas</h2></summary>
<p><strong>Catatan:</strong> Bab 12 merangkum tiga kekeliruan paling sering pada analisis antrean terbatas (mengabaikan penolakan, memakai rumus tak terbatas, salah menghitung lambda_eff) beserta perbaikannya.</p>
<details>
<summary><h3>A. Mengabaikan penolakan</h3></summary>
<p><strong>Catatan:</strong> Mendeteksi bias ketika seorang analis mengevaluasi kinerja antrean hanya dari data pelanggan yang berhasil masuk dan melupakan yang ditolak di pintu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat bagaimana mengabaikan P_K menciptakan ilusi sistem sehat.</p>
<h4>Poin bahasan</h4><p>Bias survivorship pada data log antrean.</p>
<h4>Definisi &amp; notasi</h4><p>Mesin tiket antrean tidak mencetak tiket bagi pelanggan yang langsung pergi saat melihat ruangan penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan data mesin tiket dengan pengamatan langsung di pintu masuk.</p>
<h4>Contoh &amp; latihan</h4><p>Jika mesin tiket mencatat rata-rata tunggu 8 menit tetapi 30% pengunjung pulang karena kursi penuh, analisis yang hanya membaca mesin tiket gagal total mendeteksi kehilangan 30% omzet. Latihan: Bagaimana cara sederhana mengukur penolakan di pintu? Kunci: Penghitung sensor pintu atau survei singkat selama jam sibuk.</p>
<h4>Batas Cakupan</h4><p>Audit kualitas data lapangan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju bahaya memakai rumus tanpa batas di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menganggap jumlah tiket tercetak sama dengan seluruh permintaan pelanggan.</p>
</details>
<details>
<summary><h3>B. Memakai rumus tanpa batas</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan besarnya kesalahan ketika memakai rumus M/M/1 klasik (L = rho/(1-rho)) pada ruang kecil (misal K = 3 atau 4).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengoreksi prediksi L dan W dengan rumus M/M/1/K.</p>
<h4>Poin bahasan</h4><p>Galat L_MM1 vs L_MM1K.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus M/M/1 selalu melebih-lebihkan L dan W ketika ada batas ruang K.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa selalu apakah soal menyebut kapasitas maksimum ruangan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada rho = 0,8 dan K = 3: M/M/1 memberi L = 4,0 (salah, melebihi K = 3!), sedangkan M/M/1/3 yang benar memberi L = 1,225. Latihan: Apa tanda langsung bahwa rumus M/M/1 telah keliru dipakai? Kunci: Muncul nilai L &gt; K atau error saat rho &gt;= 1.</p>
<h4>Batas Cakupan</h4><p>Pencegahan kesalahan pemilihan model.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju salah hitung lambda_eff di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengira rumus M/M/1 tetap mendekati benar untuk ruang kecil K = 3 saat rho = 0,8.</p>
</details>
<details>
<summary><h3>C. Salah menghitung laju masuk</h3></summary>
<p><strong>Catatan:</strong> Mencegah kesalahan memakai lambda bruto (bukan lambda_eff = lambda(1 - P_K)) pada Hukum Little.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperbaiki perhitungan W = L / lambda menjadi W = L / lambda_eff.</p>
<h4>Poin bahasan</h4><p>lambda_eff = lambda(1 - P_K).</p>
<h4>Definisi &amp; notasi</h4><p>Memakai lambda bruto mengecilkan estimasi waktu tunggu W secara tidak realistis.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek silang: apakah W - W_q tepat sama dengan 1/mu?</p>
<h4>Contoh &amp; latihan</h4><p>Pada M/M/1/3 (lambda = 4, mu = 4, L = 1,5, L_q = 0,75, P_3 = 0,25): memakai lambda bruto memberi W = 1,5/4 = 0,375 jam dan W_q = 0,1875 jam (selisih hanya 0,1875 != 0,25 = 1/mu!). Memakai lambda_eff = 3 memberi W = 0,50 jam dan W_q = 0,25 jam (selisih tepat 0,25!). Latihan: Mengapa uji W - W_q = 1/mu ampuh mendeteksi salah lambda_eff? Kunci: Karena salah pembagi merusak selisih W - W_q.</p>
<h4>Batas Cakupan</h4><p>Alat deteksi cepat kesalahan lambda_eff.</p>
<h4>Keterkaitan</h4><p>Menyiapkan prosedur perbaikan 4 langkah di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Membagi L dengan lambda dan mengabaikan P_K.</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Menerapkan daftar periksa 4 langkah audit antrean terbatas: identifikasi K &amp; c, cek Sigma P_n = 1, cek lambda_eff, cek W - W_q = 1/mu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memvalidasi seluruh laporan analisis antrean terbatas.</p>
<h4>Poin bahasan</h4><p>4 gerbang validasi M/M/c/K.</p>
<h4>Definisi &amp; notasi</h4><p>Jika keempat gerbang lolos, hasil numerik bebas dari kesalahan struktural utama.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan keempat pemeriksaan berurutan pada tiap soal atau model spreadsheet.</p>
<h4>Contoh &amp; latihan</h4><p>Jika L_q = 0,75 dan lambda_eff = 3, cek keempat gerbang memastikan 0 &lt;= L &lt;= K, Sigma P_n = 1, lambda_eff/mu = 1 - P_0, dan W - W_q = 1/mu. Latihan: Gerbang mana yang pertama kali menangkap error saat lupa baris n = 0? Kunci: Sigma P_n != 1.</p>
<h4>Batas Cakupan</h4><p>Standar kendali mutu pemodelan antrean.</p>
<h4>Keterkaitan</h4><p>Menutup dengan pencatatan hasil di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Langsung melaporkan hasil akhir tanpa menjalankan satu pun uji identitas.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum keempat identitas pengaman M/M/c/K dalam satu catatan cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki referensi verifikasi untuk latihan Bab 13-14.</p>
<h4>Poin bahasan</h4><p>4 identitas: Sigma P_n = 1; lambda_eff = lambda(1-P_K); L - L_q = lambda_eff/mu; W - W_q = 1/mu.</p>
<h4>Definisi &amp; notasi</h4><p>Keempat identitas berlaku pada setiap model M/M/c/K tunak.</p>
<h4>Rumus &amp; prosedur</h4><p>Salin keempat persamaan di bagian atas lembar kerja.</p>
<h4>Contoh &amp; latihan</h4><p>Daftar singkat siap pakai untuk seluruh perhitungan antrean terbatas. Latihan: Pada M/M/1/K, identitas L - L_q = lambda_eff / mu sama dengan apa? Kunci: 1 - P_0 (utilisasi aktual pelayan).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 12 menuju latihan ruang kecil di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 menuju latihan ruang kecil Bab 13. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menghitung rumus panjang tanpa menyimpan identitas cek silang.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Latihan ruang kecil</h2></summary>
<p><strong>Catatan:</strong> Bab 13 menyediakan latihan bertahap untuk ruang kecil (K = 2, K = 4, dan campuran) lengkap dengan pembahasan langkah demi langkah.</p>
<details>
<summary><h3>A. Soal dua tempat</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan lengkap M/M/1/2 (1 dilayani, 1 menunggu) pada beban ringan rho = 0,5 dan berat rho = 1,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung P_0, P_2, lambda_eff, L, dan W dengan cepat.</p>
<h4>Poin bahasan</h4><p>M/M/1/2: 3 keadaan (0, 1, 2).</p>
<h4>Definisi &amp; notasi</h4><p>Rumus ringkas: r_0 = 1, r_1 = rho, r_2 = rho^2.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan untuk rho = 0,5 terlebih dahulu, lalu ulangi untuk rho = 1,5.</p>
<h4>Contoh &amp; latihan</h4><p>rho = 0,5 (lambda=2, mu=4): Sigma = 1,75 =&gt; P_0=4/7, P_1=2/7, P_2=1/7 (14,3%). lambda_eff = 2(6/7) = 1,714/jam. L = 4/7 = 0,571. W = L/lambda_eff = 1/3 jam (20 menit). Latihan: Hitung P_2 saat rho = 1,5 (lambda=6, mu=4). Kunci: Sigma = 1 + 1,5 + 2,25 = 4,75 =&gt; P_2 = 2,25/4,75 = 47,4%.</p>
<h4>Batas Cakupan</h4><p>Latihan dasar M/M/1/2.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 menuju soal empat tempat di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Lupa bahwa K = 2 berarti hanya ada 1 kursi tunggu.</p>
</details>
<details>
<summary><h3>B. Soal empat tempat</h3></summary>
<p><strong>Catatan:</strong> Melatih M/M/1/4 pada beban seimbang rho = 1 (lambda = 6, mu = 6).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanfaatkan sifat seragam P_n = 1/5 = 0,20.</p>
<h4>Poin bahasan</h4><p>M/M/1/4 saat rho = 1: P_0 = ... = P_4 = 0,20.</p>
<h4>Definisi &amp; notasi</h4><p>L = K/2 = 2,0; lambda_eff = 6(0,8) = 4,8/jam.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi langsung L, L_q, W, dan W_q dalam menit.</p>
<h4>Contoh &amp; latihan</h4><p>L = 2,0; L_q = 2,0 - 0,8 = 1,2. W = 2,0 / 4,8 = 0,4167 jam (25 menit). W_q = 1,2 / 4,8 = 0,25 jam (15 menit). Cek: 25 - 15 = 10 menit = 1/6 jam (tepat!). Latihan: Bila K diperluas menjadi 5 pada rho = 1, berapa L dan P_5? Kunci: L = 2,5 dan P_5 = 1/6 ≈ 16,7%.</p>
<h4>Batas Cakupan</h4><p>Latihan cepat kasus singular rho = 1.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Tetap memasukkan rho = 1 ke rumus pecahan pembagian nol.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Membandingkan dua desain untuk ruang berkapasitas total 4: M/M/1/4 (1 pelayan, 3 tunggu) vs M/M/2/4 (2 pelayan, 2 tunggu).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung dan membandingkan P_4 dan W_q kedua konfigurasi.</p>
<h4>Poin bahasan</h4><p>lambda = 4/jam, mu = 4/jam per pelayan, K = 4.</p>
<h4>Definisi &amp; notasi</h4><p>Menambah pelayan kedua pada K = 4 memangkas penolakan P_4 secara dramatis.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun tabel r_n kedua model lalu bandingkan P_4 dan W_q.</p>
<h4>Contoh &amp; latihan</h4><p>M/M/1/4 (rho=1): P_4 = 20,0%, W_q = 22,5 menit. M/M/2/4 (lambda=4, mu_1=4, mu_2..4=8): r_0=1, r_1=1, r_2=0,5, r_3=0,25, r_4=0,125 (Sigma=2,875) =&gt; P_4 = 0,125/2,875 = 4,35%! Latihan: Berapa L_q pada M/M/2/4 tersebut? Kunci: 1(0,25/2,875) + 2(0,125/2,875) = 0,5/2,875 = 0,174 pelanggan.</p>
<h4>Batas Cakupan</h4><p>Perbandingan desain 1 pelayan vs 2 pelayan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan lengkap di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Mengira M/M/2/4 mengurangi P_4 hanya separuhnya (nyatanya dari 20% anjlok ke 4,35%!).</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Menyajikan cek silang seluruh hasil soal A-C memakai keempat identitas pengaman Bab 12.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit pekerjaannya sendiri hingga yakin 100%.</p>
<h4>Poin bahasan</h4><p>Cek: W_q M/M/2/4 = 0,174 / (4 x 0,9565) = 0,0455 jam = 2,73 menit!</p>
<h4>Definisi &amp; notasi</h4><p>Menambah pelayan kedua memangkas W_q dari 22,5 menit menjadi hanya 2,73 menit.</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi L - L_q = lambda_eff/mu pada M/M/2/4.</p>
<h4>Contoh &amp; latihan</h4><p>L_M/M/2/4 = (1 + 2(0,5) + 3(0,25) + 4(0,125))/2,875 = 3,25/2,875 = 1,130. Cek: L - L_q = 1,130 - 0,174 = 0,956 = lambda_eff/mu = 3,826/4 (tepat!). Latihan: Apa pelajaran desain terbesar dari perbandingan ini? Kunci: Pada beban padat, menambah pelayan jauh lebih efektif daripada sekadar menambah kursi tunggu.</p>
<h4>Batas Cakupan</h4><p>Pembuktian kuantitatif daya ungkit jumlah pelayan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung peluang penuh di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melupakan uji identitas L - L_q = lambda_eff/mu pada model c = 2.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung peluang penuh</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan P_2 pada M/M/2/2 (tanpa antrean ekstra) dengan beban yang sama lambda = 4, mu = 4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan Erlang-B (K = 2) dengan M/M/2/4.</p>
<h4>Poin bahasan</h4><p>M/M/2/2: a = 4/4 = 1.</p>
<h4>Definisi &amp; notasi</h4><p>r_0=1, r_1=1, r_2=0,5 (Sigma=2,5) =&gt; P_2 = 0,5/2,5 = 20,0%.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan P_K = 20% (K=2) vs 4,35% (K=4) untuk c = 2.</p>
<h4>Contoh &amp; latihan</h4><p>Menyediakan 2 slot ruang tunggu saja (dari K=2 ke K=4) pada 2 pelayan memangkas penolakan dari 20% ke 4,35%! Latihan: Berapa L_q pada M/M/2/2? Kunci: Tepat 0 (karena tak ada kursi tunggu).</p>
<h4>Batas Cakupan</h4><p>Sinergi ruang tunggu dan multi-pelayan.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek batas ruang di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Mengira 2 slot tunggu tidak berarti banyak pada sistem 2 pelayan.</p>
</details>
<details>
<summary><h3>F. Memeriksa batas ruang</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kelayakan K = 4 pada kasus dua lajur layanan (apakah tiap pelayan punya lajur antre terpisah atau satu antrean gabungan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menegaskan asumsi single pooled queue pada model M/M/2/4.</p>
<h4>Poin bahasan</h4><p>Single pooled queue vs 2 separate M/M/1/2 queues.</p>
<h4>Definisi &amp; notasi</h4><p>Satu antrean gabungan untuk 2 pelayan selalu lebih efisien daripada membagi 2 antrean terpisah.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan P_K pooled M/M/2/4 (4,35%) vs 2 x M/M/1/2 terpisah (lambda=2, mu=4 =&gt; 14,3%).</p>
<h4>Contoh &amp; latihan</h4><p>Pada data yang sama (total lambda = 4, 2 pelayan, total K = 4), menggabungkan antrean memangkas penolakan dari 14,3% menjadi hanya 4,35% (tiga kali lebih baik!). Latihan: Apa syarat fisik agar antrean bisa digabung? Kunci: Satu pintu masuk bersama dan pemanggilan pelayan mana pun yang kosong lebih dulu.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 13 menuju latihan peluang penolakan di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 menuju latihan peluang penolakan Bab 14. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menganggap membagi 2 pelayan menjadi 2 antrean terpisah berkinerja sama dengan 1 antrean gabungan.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan peluang penolakan</h2></summary>
<p><strong>Catatan:</strong> Bab 14 berfokus melatih penentuan peluang penolakan P_K dan ukuran kapasitas minimum K untuk memenuhi target Grade of Service (GoS).</p>
<details>
<summary><h3>A. Soal sederhana</h3></summary>
<p><strong>Catatan:</strong> Menghitung P_K dan jumlah pelanggan ditolak per hari pada M/M/1/3 dengan rho = 0,6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengubah P_K menjadi angka kehilangan harian yang nyata.</p>
<h4>Poin bahasan</h4><p>rho = 0,6, K = 3, lambda = 6/jam, jam buka 8 jam/hari.</p>
<h4>Definisi &amp; notasi</h4><p>P_3 = (0,4 x 0,6^3)/(1 - 0,6^4) = 0,0864 / 0,8704 = 9,93%.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan P_3 dengan total kedatangan harian (6 x 8 = 48 orang).</p>
<h4>Contoh &amp; latihan</h4><p>Dari 48 kedatangan/hari, sekitar 48 x 0,0993 ≈ 4,77 orang/hari (≈ 5 orang) ditolak. Latihan: Bila kapasitas dinaikkan menjadi K = 4, berapa kehilangan harian? Kunci: P_4 = (0,4 x 0,1296)/(1 - 0,07776) = 5,62% =&gt; ~2,7 orang/hari.</p>
<h4>Batas Cakupan</h4><p>Latihan cepat penolakan harian.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 menuju soal pembanding di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan jumlah jam operasional harian saat menghitung kehilangan per hari.</p>
</details>
<details>
<summary><h3>B. Soal pembanding</h3></summary>
<p><strong>Catatan:</strong> Membandingkan seberapa banyak K yang dibutuhkan agar P_K &lt;= 5% pada rho = 0,6 vs rho = 0,9.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat lonjakan kebutuhan ruang saat utilisasi mendekati 1.</p>
<h4>Poin bahasan</h4><p>Target GoS: P_K &lt;= 5%.</p>
<h4>Definisi &amp; notasi</h4><p>Pada rho = 0,6 cukup K = 5; pada rho = 0,9 dibutuhkan K lebih dari dua kali lipatnya!</p>
<h4>Rumus &amp; prosedur</h4><p>Uji bertahap K sampai P_K &lt;= 0,05.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk rho = 0,6: K=4 (5,62%), K=5 (3,26% &lt;= 5%!). Untuk rho = 0,9: K=5 (13,5%), K=10 (5,09%), K=11 (4,38% &lt;= 5%!). Latihan: Apa pelajaran operasional dari perbandingan 5 vs 11 slot ini? Kunci: Menjaga rho di bawah 0,7-0,8 menghemat banyak ruang tunggu.</p>
<h4>Batas Cakupan</h4><p>Perbandingan non-linear kebutuhan kapasitas.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran Erlang-B di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menaksir kebutuhan ruang pada rho = 0,9 dengan mengalikan 0,9/0,6 x 5 = 7,5 (terlalu kecil!).</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menghitung peluang penolakan pada sistem telepon 3 saluran tanpa antrean (M/M/3/3 Erlang-B) dengan a = 1,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus Erlang-B untuk c = 3.</p>
<h4>Poin bahasan</h4><p>a = lambda / mu = 1,5; K = c = 3.</p>
<h4>Definisi &amp; notasi</h4><p>r_0=1, r_1=1,5, r_2=1,125, r_3=0,5625 (Sigma=4,1875).</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi r_3 dengan Sigma r_n untuk mendapatkan peluang blokir.</p>
<h4>Contoh &amp; latihan</h4><p>P_3 = 0,5625 / 4,1875 = 13,43%. Jika datang 15 panggilan/jam (mu = 10/jam), sekitar 2,01 panggilan/jam mendapat nada sibuk. Latihan: Jika ditambah 1 saluran menjadi M/M/4/4, berapa P_4 barunya? Kunci: r_4 = 0,5625 x 1,5/4 = 0,2109; Sigma = 4,3984 =&gt; P_4 = 0,2109/4,3984 = 4,80%.</p>
<h4>Batas Cakupan</h4><p>Latihan sistem blokir murni Erlang-B.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan lengkap di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menyelesaikan M/M/3/3 dengan rumus deret geometri M/M/1/K.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi hasil rekursi cepat Erlang-B: B(c, a) = [a B(c-1, a)] / [c + a B(c-1, a)].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus rekursi Erlang-B yang kebal overflow faktorial.</p>
<h4>Poin bahasan</h4><p>B(0, a) = 1; B(c, a) = a B(c-1, a) / (c + a B(c-1, a)).</p>
<h4>Definisi &amp; notasi</h4><p>Rekursi Erlang-B jauh lebih aman dihitung untuk c besar (misal 20 saluran) dibanding menghitung 20!.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji rekursi pada a = 1,5 dari c = 0 sampai c = 4.</p>
<h4>Contoh &amp; latihan</h4><p>B(0)=1; B(1)=1,5/2,5=0,60; B(2)=0,9/2,9=0,3103; B(3)=0,4655/3,4655=0,1343; B(4)=0,2015/4,2015=0,0480 (cocok 100%!). Latihan: Hitung B(5, 1,5) memakai rekursi. Kunci: (1,5 x 0,0480) / (5 + 0,0720) = 0,0720 / 5,0720 = 1,42%.</p>
<h4>Batas Cakupan</h4><p>Teknik komputasi stabil Erlang-B.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek batas ruang di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menghitung c! langsung saat c besar sehingga memicu galat pembulatan.</p>
</details>
<details>
<summary><h3>E. Memeriksa batas ruang</h3></summary>
<p><strong>Catatan:</strong> Memastikan perbedaan apakah panggilan yang diblokir tetap antre (hold music) atau langsung putus (busy signal).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan nada sibuk ke M/M/c/c dan hold music berkapasitas terbatas ke M/M/c/K.</p>
<h4>Poin bahasan</h4><p>Nada sibuk = Erlang-B (K = c); Hold music = M/M/c/K (K &gt; c).</p>
<h4>Definisi &amp; notasi</h4><p>Menambah kapasitas hold music secara drastis menurunkan peluang panggilan putus namun menambah waktu tunggu.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan mekanisme nyata sistem sebelum memilih rumus Erlang-B vs M/M/c/K.</p>
<h4>Contoh &amp; latihan</h4><p>Jika call center 3 agen juga menyediakan 2 antrean musik tunggu, modelnya berubah dari M/M/3/3 (P_3 = 13,43%) menjadi M/M/3/5 dengan peluang putus jauh lebih rendah. Latihan: Apa risiko menyediakan terlalu banyak jalur musik tunggu tanpa menambah agen? Kunci: Biaya pulsa/antrean membengkak dan tingkat tutup telepon (reneging) naik.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 14 menuju soal cerita parkir rumah sakit di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 menuju soal cerita tempat parkir rumah sakit Bab 15. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Memakai Erlang-B untuk call center yang jelas memiliki antrean musik tunggu.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita tempat parkir rumah sakit</h2></summary>
<p><strong>Catatan:</strong> Bab 15 menerapkan model kapasitas terbatas (Erlang-B) pada kasus nyata perencanaan jumlah petak parkir gawat darurat rumah sakit.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Menyaring data kedatangan kendaraan darurat lambda = 4 mobil/jam dan rata-rata durasi parkir 30 menit (mu = 2 mobil/jam per petak).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung beban ditawarkan a = lambda / mu = 2 erlang.</p>
<h4>Poin bahasan</h4><p>lambda = 4/jam; 1/mu = 0,5 jam =&gt; mu = 2/jam; a = 2.</p>
<h4>Definisi &amp; notasi</h4><p>Target keselamatan rumah sakit: peluang seluruh petak penuh tidak boleh melebihi 2% (B(c, 2) &lt;= 0,02).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat ketiga input (lambda, mu, target GoS) dan pastikan satuan jam konsisten.</p>
<h4>Contoh &amp; latihan</h4><p>Area parkir IGD saat ini memiliki 3 petak tanpa area tunggu pinggir jalan (M/M/3/3). Dengan a = 2 erlang, apakah 3 petak sudah aman? Latihan: Mengapa target GoS IGD jauh lebih ketat (&lt;= 2%) dibanding minimarket? Kunci: Karena kendaraan yang ditolak adalah pasien darurat sehingga biaya kegagalannya sangat tinggi.</p>
<h4>Batas Cakupan</h4><p>Penerjemahan kasus nyata berisiko tinggi.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 menuju perhitungan rekursi Erlang-B di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menghitung a = 4 x 30 = 120 karena lupa mengubah 30 menit ke 0,5 jam.</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung B(c, 2) secara rekursi dari c = 3 hingga target &lt;= 2% tercapai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah petak minimum c* yang memenuhi syarat keselamatan.</p>
<h4>Poin bahasan</h4><p>Rekursi Erlang-B pada a = 2.</p>
<h4>Definisi &amp; notasi</h4><p>B(0)=1; B(1)=2/3=66,7%; B(2)=40,0%; B(3)=21,05%; B(4)=9,52%; B(5)=3,67%; B(6)=1,21%.</p>
<h4>Rumus &amp; prosedur</h4><p>Lanjutkan rekursi hingga B(c, 2) &lt;= 0,02.</p>
<h4>Contoh &amp; latihan</h4><p>Saat ini c = 3 memberi B(3, 2) = 21,05% (lebih dari 1 dari 5 mobil ditolak!). c = 4 (9,52%), c = 5 (3,67%), c = 6 (1,21% &lt;= 2%!). Jadi dibutuhkan minimal 6 petak (tambahan 3 petak baru). Latihan: Berapa mobil/jam rata-rata yang tertolak pada c = 3 vs c = 6? Kunci: 0,84/jam (c=3) vs hanya 0,048/jam (c=6).</p>
<h4>Batas Cakupan</h4><p>Analisis rekursi kapasitas parkir darurat.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan keputusan di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Berhenti di c = 5 (3,67%) karena menganggap 'sudah dekat 2%'.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyusun rekomendasi penambahan 3 petak baru disertai penjelasan pengurangan risiko dari 21,05% ke 1,21%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan lonjakan kualitas layanan dengan kebutuhan lahan parkir 3 petak (~37,5 m^2).</p>
<h4>Poin bahasan</h4><p>Penurunan risiko penolakan &gt; 17 kali lipat.</p>
<h4>Definisi &amp; notasi</h4><p>Menambah dari 3 ke 6 petak memangkas penolakan sebesar 94%.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis dua angka utama: jumlah petak tambahan dan peluang penolakan baru.</p>
<h4>Contoh &amp; latihan</h4><p>Kesimpulan: 'Perlu penambahan 3 petak parkir IGD (total 6 petak, lahan bersih ~37,5 m^2). Langkah ini menekan peluang penolakan pasien darurat dari 21,05% menjadi 1,21% (di bawah standar 2%).' Latihan: Berapa rata-rata jumlah petak yang terisi pada c = 6? Kunci: L = a(1 - B) = 2(1 - 0,0121) = 1,98 petak (okupansi 33%).</p>
<h4>Batas Cakupan</h4><p>Pengambilan keputusan berbasis standar layanan.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan asumsi puncak di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menolak menambah 6 petak karena rata-rata okupansi terlihat rendah (33%).</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Menguji sensitivitas apabila pada malam akhir pekan laju kedatangan naik 50% menjadi lambda = 6/jam (a = 3).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi ketahanan desain 6 petak pada skenario jam puncak.</p>
<h4>Poin bahasan</h4><p>Uji stres: a = 3 erlang pada c = 6.</p>
<h4>Definisi &amp; notasi</h4><p>B(6, 3) ≈ 5,22% (melampaui 2% pada malam akhir pekan).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung B(6, 3) dan cek berapa petak bila target 2% harus aman bahkan di jam puncak.</p>
<h4>Contoh &amp; latihan</h4><p>Pada a = 3: B(6, 3) = 5,22% (naik dari 1,21%), B(7, 3) = 2,19%, B(8, 3) = 0,81%. Jadi bila harus aman di jam puncak, butuh 8 petak (atau sediakan 2 petak cadangan fleksibel!). Latihan: Mengapa uji stres lonjakan 50% sangat penting pada IGD? Kunci: Karena kedatangan pasien darurat tidak datar sepanjang hari.</p>
<h4>Batas Cakupan</h4><p>Uji ketahanan jam puncak.</p>
<h4>Keterkaitan</h4><p>Menutup dengan pencatatan hasil di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mendesain fasilitas darurat hanya dari rata-rata 24 jam tanpa menguji jam sibuk.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan satu halaman berisi data normal, data jam puncak, tabel B(c, a), dan rekomendasi petak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menghasilkan lembar rekomendasi teknis yang siap dipakai manajemen rumah sakit.</p>
<h4>Poin bahasan</h4><p>Format: Normal (a=2 -&gt; 6 petak) | Puncak (a=3 -&gt; 8 petak).</p>
<h4>Definisi &amp; notasi</h4><p>Pembedaan kapasitas normal vs puncak mempermudah perencanaan bertahap lahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Sajikan rekomendasi inti 6 petak permanen + 2 petak cadangan dinamis.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan: '6 petak menjamin GoS 1,21% pada beban normal (a=2); siapkan 2 slot cadangan tambahan di dekat pintu untuk menahan beban puncak (a=3 -&gt; GoS 0,81%).' Latihan: Berapa rata-rata utilisasi pada 6 petak di beban normal? Kunci: 1,98 / 6 = 33%.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 15 menuju penaksiran kebutuhan ruang di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 menuju menaksir kebutuhan ruang Bab 16. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menyajikan satu angka kapasitas tanpa skenario jam puncak.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Menaksir kebutuhan ruang</h2></summary>
<p><strong>Catatan:</strong> Bab 16 membahas aturan praktis (rule of thumb) untuk menaksir kapasitas ruang tunggu K tanpa menghitung deret geometri penuh di kepala.</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Menggunakan aproksimasi cepat pada M/M/c/c (rule of thumb square-root staffing: c ≈ a + z sqrt(a)) untuk menaksir jumlah slot awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperoleh tebakan awal c yang dekat dengan angka rekursi eksak.</p>
<h4>Poin bahasan</h4><p>c ≈ ceil(a + z sqrt(a)), dengan z ~ 2 untuk GoS ~ 2-5%.</p>
<h4>Definisi &amp; notasi</h4><p>Aturan akar kuadrat (Halfin-Whitt heuristic) menangkap sifat bahwa ketidakpastian tumbuh sebanding dengan sqrt(a).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung a, ambil akar sqrt(a), kalikan z = 2, jumlahkan dengan a, lalu bulatkan ke atas.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus IGD Bab 15 (a = 2): c ≈ ceil(2 + 2 x 1,414) = ceil(4,83) = 5-6 petak (tepat dekat jawaban eksak 6!). Pada call center a = 25: c ≈ ceil(25 + 2 x 5) = 35 saluran. Latihan: Taksir jumlah saluran untuk a = 16 erlang dengan z = 2. Kunci: ceil(16 + 2 x 4) = 24 saluran.</p>
<h4>Batas Cakupan</h4><p>Heuristik cepat perencanaan kapasitas.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 menuju pemeriksaan kewajaran heuristik di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Menambah margin persentase tetap (misal +20% x a) alih-alih z sqrt(a).</p>
</details>
<details>
<summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Catatan:</strong> Menguji hasil heuristik c ≈ a + z sqrt(a) dengan rumus rekursi Erlang-B eksak untuk memastikan akurat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi kapan heuristik perlu ditambah atau dikurangi 1 slot.</p>
<h4>Poin bahasan</h4><p>Uji eksak wajib setelah taksiran awal.</p>
<h4>Definisi &amp; notasi</h4><p>Heuristik adalah titik awal pencarian cepat, bukan pengganti rumus eksak.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan Erlang-B pada nilai c hasil taksiran dan c + 1.</p>
<h4>Contoh &amp; latihan</h4><p>Pada a = 2, heuristik z = 2 memberi c = 5 dengan B(5, 2) = 3,67% (sedikit di atas 2%). Menaikkan 1 slot ke c = 6 memberi B(6, 2) = 1,21% (pas!). Latihan: Untuk a = 2, mengapa z = 2,5 memberi taksiran lebih pas? Kunci: 2 + 2,5(1,414) = 5,54 -&gt; dibulatkan ke 6.</p>
<h4>Batas Cakupan</h4><p>Disiplin verifikasi heuristik.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan skala ekonomi di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melaporkan angka heuristik bulat sebagai jawaban akhir tanpa uji Erlang-B.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan fenomena skala ekonomi (economies of scale): beban besar butuh rasio ruang cadangan lebih kecil (sqrt(a)/a = 1/sqrt(a)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa menggabungkan dua cabang kecil menjadi satu fasilitas besar menghemat banyak ruang.</p>
<h4>Poin bahasan</h4><p>Pooling effect: 1/sqrt(a) menurun saat a naik.</p>
<h4>Definisi &amp; notasi</h4><p>Dua sistem a = 4 butuh ~2 x 8 = 16 slot; satu sistem gabungan a = 8 hanya butuh ~13-14 slot untuk GoS yang sama!</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio cadangan z/sqrt(a) pada a = 4 (100%) vs a = 100 (20%).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk target GoS serupa (z = 2): pada a = 4 butuh cadangan 4 slot (100% dari beban); pada a = 100 hanya butuh cadangan 20 slot (20% dari beban!). Latihan: Apa dampak praktis pooling pada pusat panggilan regional? Kunci: Menggabungkan call center beberapa kota menghemat puluhan agen sekaligus menjaga GoS.</p>
<h4>Batas Cakupan</h4><p>Wawasan strategis pooling kapasitas.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan panduan cepat di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Mengira menggabungkan dua lokasi tidak menghemat kapasitas ruang total.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel panduan cepat z untuk berbagai target GoS umum (5%, 2%, 1%).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki contekan kalibrasi heuristik akar kuadrat.</p>
<h4>Poin bahasan</h4><p>z ~ 1,6 (5%), 2,0 (2-3%), 2,4 (1%).</p>
<h4>Definisi &amp; notasi</h4><p>Nilai z lebih tinggi memberikan ruang pengaman lebih lebar namun menurunkan utilisasi rata-rata.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat pasangan (target GoS, z) untuk acuan lapangan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk a = 9 (sqrt = 3): GoS ~5% -&gt; 9 + 5 = 14; GoS ~2% -&gt; 9 + 6 = 15; GoS ~1% -&gt; 9 + 8 = 17. Latihan: Mengapa selisih 5% ke 1% hanya butuh tambahan sekitar 3 slot? Kunci: Karena ekor distribusi Erlang menurun cepat setelah melewati a.</p>
<h4>Batas Cakupan</h4><p>Ringkasan panduan lapangan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung peluang penuh di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memakai z = 1 ketika target keselamatan sistem adalah &lt;= 1%.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung peluang penuh</h3></summary>
<p><strong>Catatan:</strong> Melatih pengecekan eksak hasil taksiran M/M/1/K untuk rho = 0,7 dan target P_K &lt;= 5%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai taksiran K ≈ ln(0,05 / (1-0,7)) / ln(0,7) - 1 lalu mengujinya.</p>
<h4>Poin bahasan</h4><p>Pendekatan logaritmik K untuk M/M/1/K.</p>
<h4>Definisi &amp; notasi</h4><p>K ≈ ln(alpha / (1 - rho)) / ln(rho) (bulatkan ke atas).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung nilai K dari logaritma lalu uji pada rumus P_K eksak.</p>
<h4>Contoh &amp; latihan</h4><p>rho = 0,7, alpha = 0,05: ln(0,05/0,3) / ln(0,7) = -1,792 / -0,357 = 5,02 -&gt; uji K = 6 dan K = 7. Pada K = 6: P_6 = (0,3 x 0,1176)/(1 - 0,08235) = 3,84% (&lt;= 5%!). Latihan: Cek apakah K = 5 sudah memenuhi? Kunci: P_5 = (0,3 x 0,16807)/(1 - 0,11765) = 5,71% (&gt; 5%, belum memenuhi!).</p>
<h4>Batas Cakupan</h4><p>Metode cepat pencarian K pada M/M/1/K.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek batas ruang di Subbab F. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Membulatkan K = 5,02 ke bawah menjadi 5 sehingga melanggar batas 5%.</p>
</details>
<details>
<summary><h3>F. Memeriksa batas ruang</h3></summary>
<p><strong>Catatan:</strong> Memastikan cadangan ruang tambahan (buffer fisik) untuk pergerakan kursi roda atau jalur evakuasi tidak terpotong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kapasitas antrean teoretis dari kapasitas ruang bersih keselamatan.</p>
<h4>Poin bahasan</h4><p>Luas kotor &gt; luas bersih slot antrean.</p>
<h4>Definisi &amp; notasi</h4><p>Selalu pisahkan kapasitas logis K dari luas sirkulasi wajib bangunan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan rasio ruang gerak sesuai peraturan bangunan setelah memperoleh K*.</p>
<h4>Contoh &amp; latihan</h4><p>Bila K* = 6 kursi memerlukan 9 m^2 bersih, sediakan ~12-14 m^2 ruang kotor agar lorong akses tetap bebas hambatan. Latihan: Mengapa lorong tidak boleh dihitung sebagai slot antrean resmi? Kunci: Demi keselamatan evakuasi dan kenyamanan pengunjung.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 16 menuju kepuasan pelanggan di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 menuju kapasitas dan pengalaman pelanggan Bab 17. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memadatkan 10 kursi di ruang yang hanya muat 6 kursi.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Kapasitas dan pengalaman pelanggan</h2></summary>
<p><strong>Catatan:</strong> Bab 17 menghubungkan metrik teknis P_K dan W_q dengan persepsi kenyamanan, kepuasan, dan retensi pelanggan.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membandingkan dua desain restoran: 10 meja + ruang tunggu kecil (K_q=2) vs 10 meja + ruang tunggu nyaman (K_q=6).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat perubahan P_K dan W_q terhadap kepuasan total pengunjung.</p>
<h4>Poin bahasan</h4><p>Biaya ketidakpuasan = tunggu berlebih (W_q) dan penolakan (P_K).</p>
<h4>Definisi &amp; notasi</h4><p>Menambah kursi tunggu dengan fasilitas nyaman menurunkan persepsi rasa kesal menunggu (perceived wait time).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua desain dari sudut pandang pelanggan yang gagal dapat kursi vs yang menunggu 15 menit.</p>
<h4>Contoh &amp; latihan</h4><p>Restoran yang ramai (rho = 0,85) dengan K_q = 2 menolak terlalu banyak pengunjung di pintu (kesan 'selalu penuh, susah masuk'). Memperluas K_q = 6 memangkas penolakan tajam sekaligus membuat pelanggan yang menunggu merasa nyaman. Latihan: Bila W_q menjadi 20 menit namun ruang tunggu sangat nyaman, apa faktor psikologisnya? Kunci: Occupied time feels shorter than unoccupied time.</p>
<h4>Batas Cakupan</h4><p>Integrasi kuantitatif dan psikologi antrean.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 menuju pemeriksaan batas ketidaknyamanan di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Hanya mengevaluasi waktu tunggu angka mati tanpa melihat kualitas ruang tunggu.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah ada batas tunggu psikologis (patience threshold) di mana pelanggan mulai reneging.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghubungkan W_q aktual dengan ambang batas sabar pelanggan.</p>
<h4>Poin bahasan</h4><p>Patience threshold T_sabar.</p>
<h4>Definisi &amp; notasi</h4><p>Bila W_q mendekati atau melampaui T_sabar, tingkat reneging melonjak tajam.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan W_q terhadap hasil survei batas sabar.</p>
<h4>Contoh &amp; latihan</h4><p>Bila batas sabar pelanggan kopi adalah 10 menit dan memperbesar K mendorong W_q ke 14 menit, solusi ruang tunggu saja akan gagal; wajib menambah barista (c) atau menyederhanakan menu (naik mu). Latihan: Sebutkan satu indikator awal bahwa W_q telah melampaui batas sabar. Kunci: Lonjakan keluhan antrean atau pengunjung keluar setelah mengambil nomor.</p>
<h4>Batas Cakupan</h4><p>Audit keselarasan metrik dengan psikologi pelanggan.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan matriks keputusan di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Menambah kursi terus-menerus tanpa mengukur ambang batas sabar menunggu.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum strategi pengalaman pelanggan tiga lapis: kelola K (cegah penolakan), kelola c/mu (pangkas W_q), dan kelola persepsi (transparansi estimasi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggabungkan ketiga tuas dalam satu rencana perbaikan layanan.</p>
<h4>Poin bahasan</h4><p>Tiga tuas: Kapasitas K, Kecepatan c mu, Persepsi waktu.</p>
<h4>Definisi &amp; notasi</h4><p>Solusi terbaik sering menggabungkan tambahan ruang wajar dengan layar estimasi waktu tunggu.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis satu tindakan nyata untuk masing-masing dari ketiga tuas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh klinik: (1) tambah 3 kursi agar P_K &lt;= 5%; (2) siapkan perawat triase agar waktu dokter mu lebih cepat; (3) tampilkan nomor antrean real-time di layar. Latihan: Tuas mana yang paling murah dijalankan dalam 1 hari? Kunci: Transparansi estimasi waktu tunggu.</p>
<h4>Batas Cakupan</h4><p>Sintesis operasional dan layanan.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan metrik kepuasan di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Langsung membeli ruang tambahan tanpa mencoba perbaikan proses pelayanan mu terlebih dahulu.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun kartu skor pengalaman antrean: P_K | W_q | Abandonment % | Skor Kepuasan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memantau keempat indikator bersama dari bulan ke bulan.</p>
<h4>Poin bahasan</h4><p>Balanced queue scorecard.</p>
<h4>Definisi &amp; notasi</h4><p>Meningkatkan satu metrik dengan mengorbankan metrik lain akan terlihat seketika pada scorecard.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi empat kolom tersebut secara rutin setelah setiap perubahan kapasitas.</p>
<h4>Contoh &amp; latihan</h4><p>Sebelum perbaikan: P_K=20%, W_q=18 mnt, Abandon=12%. Target sesudah: P_K&lt;=5%, W_q&lt;=10 mnt, Abandon&lt;=3%. Latihan: Apa tanda perubahan hanya menggeser masalah? Kunci: P_K turun ke 4% tetapi W_q melonjak ke 30 menit dan Abandon naik ke 20%.</p>
<h4>Batas Cakupan</h4><p>Alat pantau kinerja berkelanjutan.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek batas ruang di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Mengevaluasi proyek perluasan ruang hanya dari penurunan P_K.</p>
</details>
<details>
<summary><h3>E. Memeriksa batas ruang</h3></summary>
<p><strong>Catatan:</strong> Memastikan kapasitas antrean fisik dilengkapi sistem penomoran/reservasi bila ruang tak mungkin diperluas lagi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan antrean virtual (virtual queue) untuk mengatasi batas ruang fisik.</p>
<h4>Poin bahasan</h4><p>Antrean fisik K_fisik vs antrean virtual K_virtual.</p>
<h4>Definisi &amp; notasi</h4><p>Antrean virtual memindahkan kursi tunggu ke ponsel pelanggan sehingga kenyamanan naik tanpa perlu lahan ekstra.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah pelanggan dapat menunggu di luar lokasi sambil menerima notifikasi SMS/aplikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Restoran dan klinik modern memakai nomor antrean virtual sehingga kapasitas tunggu K tidak lagi dibatasi luas lobi sempit. Latihan: Apa manfaat utama antrean virtual selain hemat luas lobi? Kunci: Pelanggan bebas memanfaatkan waktu menunggu sehingga persepsi kesal turun drastis.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 17 menuju kajian kasus ruang tunggu bengkel di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus ruang tunggu bengkel Bab 18. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Mengira kapasitas terbatas tidak punya jalan keluar saat lahan fisik habis.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus ruang tunggu bengkel</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menerapkan seluruh konsep Buku 32 pada satu studi kasus lengkap bengkel motor resmi: mengevaluasi ekspansi dari M/M/2/4 ke M/M/2/6 atau M/M/3/6.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Menyusun parameter lengkap bengkel: laju datang lambda = 6 motor/jam, kecepatan per mekanik mu = 3 motor/jam, saat ini 2 mekanik dan 2 slot parkir antre (M/M/2/4).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan seluruh data biaya dan kondisi awal.</p>
<h4>Poin bahasan</h4><p>lambda = 6/jam, mu = 3/jam, C_tolak = Rp75.000/motor, C_ruang = Rp25.000/slot/jam, C_mekanik = Rp120.000/jam.</p>
<h4>Definisi &amp; notasi</h4><p>Kondisi awal: 2 mekanik, 2 slot tunggu (total K = 4).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat seluruh data kedatangan, layanan, dan biaya per jam dalam satu kotak parameter.</p>
<h4>Contoh &amp; latihan</h4><p>Bengkel menerima rata-rata 6 motor/jam. Setiap mekanik menyelesaikan 3 motor/jam. Saat ini hanya ada 2 bay servis + 2 slot tunggu (M/M/2/4). Margin hilang per motor yang pergi adalah Rp75.000. Latihan: Berapa beban ditawarkan a = lambda / mu? Kunci: a = 6 / 3 = 2 erlang (rho = a/c = 2/2 = 1,0!).</p>
<h4>Batas Cakupan</h4><p>Satu studi kasus terpadu sepanjang Bab 18.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 menuju perhitungan ketiga alternatif di Subbab B. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Memakai rumus M/M/2 tak terbatas pada rho = 1,0 (gagal/meledak).</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung P_K, lambda_eff, L, L_q, W_q, dan Total Biaya untuk tiga opsi: A (M/M/2/4), B (M/M/2/6), dan C (M/M/3/6).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan seluruh metrik secara adil dan terverifikasi.</p>
<h4>Poin bahasan</h4><p>Opsi A: M/M/2/4; Opsi B: M/M/2/6; Opsi C: M/M/3/6.</p>
<h4>Definisi &amp; notasi</h4><p>Pada Opsi A &amp; B (c=2, a=2): r_0=1, r_1=2, r_2=2, r_3=2, r_4=2, r_5=2, r_6=2!</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan r_n konstan 2 untuk n &gt;= 2 pada Opsi A &amp; B, lalu hitung Opsi C (c=3, a=2).</p>
<h4>Contoh &amp; latihan</h4><p>Opsi A (M/M/2/4): Sigma = 7 =&gt; P_4 = 2/7 = 28,6%; lambda_eff = 4,29/jam; penolakan = 1,71 x 75k = Rp128,6k/jam; ruang (2) = Rp50k; mekanik (2) = Rp240k =&gt; TC = Rp418,6k/jam. Opsi B (M/M/2/6): Sigma = 11 =&gt; P_6 = 2/11 = 18,2%; penolakan = 1,09 x 75k = Rp81,8k; ruang (4) = Rp100k; mekanik = Rp240k =&gt; TC = Rp421,8k/jam. Opsi C (M/M/3/6): r = [1, 2, 2, 4/3, 8/9, 16/27, 32/81], Sigma = 8,214 =&gt; P_6 = 0,395/8,214 = 4,81%; penolakan = 0,289 x 75k = Rp21,6k; ruang (3) = Rp75k; mekanik (3) = Rp360k =&gt; TC = Rp456,6k/jam. Latihan: Berapa L_q dan W_q pada Opsi A (M/M/2/4)? Kunci: L_q = (1(2)+2(2))/7 = 6/7 = 0,857 motor; W_q = 0,857/4,29 = 12,0 menit.</p>
<h4>Batas Cakupan</h4><p>Perhitungan utuh tiga alternatif desain.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan pilihan terbaik di Subbab C. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Salah menghitung r_3 pada M/M/3/6 sebagai 2 x 2/2 alih-alih 2 x 2/3 = 4/3.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menilai pertukaran biaya total (TC) vs kepuasan dan retensi jangka panjang pelanggan di ketiga opsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih opsi terbaik sesuai prioritas biaya murni vs reputasi layanan.</p>
<h4>Poin bahasan</h4><p>Opsi A: TC terendah (Rp418,6k) tapi P_K = 28,6% sangat buruk. Opsi C: P_K = 4,81% sangat baik namun TC Rp456,6k (+Rp38k/jam).</p>
<h4>Definisi &amp; notasi</h4><p>Jika pelanggan yang kecewa juga menurunkan reputasi jangka panjang (C_tolak riil &gt; Rp75k), Opsi C segera menjadi pemenang!</p>
<h4>Rumus &amp; prosedur</h4><p>Uji pada C_tolak = Rp120.000: berapa total biaya Opsi A vs C?</p>
<h4>Contoh &amp; latihan</h4><p>Pada C_tolak = Rp120k: Opsi A = 1,71(120)+290 = Rp495,7k/jam; Opsi C = 0,289(120)+435 = Rp469,7k/jam (Opsi C lebih hemat Rp26k/jam!). Latihan: Pada C_tolak berapa Opsi C tepat impas dengan Opsi A? Kunci: (435 - 290) / (1,714 - 0,289) = 145 / 1,425 ≈ Rp101.750/motor.</p>
<h4>Batas Cakupan</h4><p>Analisis titik impas keputusan manajerial.</p>
<h4>Keterkaitan</h4><p>Menuju penyusunan laporan ringkas di Subbab D. Sumber: Hillier &amp; Lieberman (2021), Ch. 17.</p>
<h4>Kesalahan umum</h4><p>Memilih Opsi A semata karena biaya per jam terkecil sambil mengabaikan 28,6% pelanggan kabur.</p>
</details>
<details>
<summary><h3>D. Menyusun laporan</h3></summary>
<p><strong>Catatan:</strong> Menulis laporan rekomendasi satu paragraf lengkap berisi metrik Opsi A/B/C, titik impas C_tolak, dan usulan implementasi bertahap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengomunikasikan analisis antrean secara tegas dan persuasif.</p>
<h4>Poin bahasan</h4><p>Format: Kondisi Awal | Perbandingan 3 Opsi | Titik Impas | Rekomendasi.</p>
<h4>Definisi &amp; notasi</h4><p>Laporan eksekutif wajib mencantumkan angka biaya dan persentase penolakan berdampingan.</p>
<h4>Rumus &amp; prosedur</h4><p>Rangkai 4 poin tersebut dalam bahasa Indonesia baku.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan: 'Kondisi awal M/M/2/4 menolak 28,6% motor (W_q = 12 mnt, biaya Rp418,6k/jam). Menambah slot saja (M/M/2/6) hanya menurunkan penolakan ke 18,2% dan menaikkan biaya ke Rp421,8k/jam. Menambah 1 mekanik (M/M/3/6) memangkas penolakan ke 4,81% dengan biaya Rp456,6k/jam; titik impas tercapai bila nilai pelanggan hilang &gt;= Rp102k/motor.' Latihan: Sebutkan 1 data tambahan yang perlu dipantau bulan pertama setelah menambah mekanik ke-3. Kunci: Tingkat utilisasi mekanik dan penurunan aktual pelanggan pergi.</p>
<h4>Batas Cakupan</h4><p>Format pelaporan siap presentasi.</p>
<h4>Keterkaitan</h4><p>Menutup dengan rangkuman akhir seluruh Buku 32 di Subbab E. Sumber: Winston (2004), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Melupakan perhitungan titik impas saat opsi termahal ternyata unggul secara layanan.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum empat pilar utama Buku 32 sebagai jembatan menuju Buku 33 (Simulasi Peristiwa Diskret).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan kapan metode analitik M/M/c/K harus beralih ke simulasi (Buku 33).</p>
<h4>Poin bahasan</h4><p>Sintesis Buku 32: P_K &amp; stabilitas, lambda_eff &amp; Hukum Little, optimasi biaya ruang, balking/reneging/sumber terbatas.</p>
<h4>Definisi &amp; notasi</h4><p>Ketika kedatangan/layanan tidak lagi eksponensial (misal ada jam makan siang atau jadwal janji temu), rumus analitik berhenti dan simulasi (Buku 33) mengambil alih.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat rumus inti tiap pilar dalam satu lembar ringkasan penutup.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan akhir Buku 32: P_0 = (1-rho)/(1-rho^{K+1}) (atau 1/(K+1) saat rho=1); lambda_eff = lambda(1-P_K); L = lambda_eff W; W - W_q = 1/mu; Erlang-B untuk K = c. Latihan: Jika bengkel memiliki aturan istirahat makan siang serentak dan distribusi waktu servis tak eksponensial, alat apa yang paling cocok? Kunci: Simulasi peristiwa diskret (Buku 33).</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Bab 1 hingga Bab 18 Buku 32.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 32 dan mengantar ke Buku 33 (Simulasi Peristiwa Diskret). Sumber: Hillier &amp; Lieberman (2021), Ch. 17 &amp; Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Memaksakan rumus M/M/c/K pada sistem dengan jadwal shift dan distribusi layanan kompleks.</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan buku teks riset operasi dan teori antrean resmi yang dipetakan sesuai topik pada Bab 1 hingga Bab 18.</p>
<ul>
<li>Hillier, F. S., &amp; Lieberman, G. J. (2021). <em>Introduction to Operations Research</em> (11th ed., Ch. 17 Queueing Theory &amp; Ch. 20 Simulation). McGraw-Hill Education.</li>
<li>Winston, W. L. (2004). <em>Operations Research: Applications and Algorithms</em> (4th ed., Ch. 20 Queuing Theory). Thomson/Brooks/Cole.</li>
</ul>
</details>
