<h1>Proses Markov Waktu Kontinu: Persamaan Kolmogorov Maju dan Mundur</h1>
<p>Cetak biru ini merancang buku <strong>Proses Markov Waktu Kontinu: Persamaan Kolmogorov Maju dan Mundur</strong> (Buku 30, Cabang 10. Probabilitas, Rumpun 06. Proses Kontinu dan Lanjut S1). Fokus buku ini adalah teori dan penyelesaian praktis rantai Markov waktu kontinu (CTMC) homogen pada ruang keadaan diskret: waktu tahan eksponensial dan rantai lompat tertanam, matriks generator infinitesimal <em>Q</em>, penurunan persamaan Kolmogorov mundur (<em>P'</em> = <em>QP</em>) dan maju (<em>P'</em> = <em>PQ</em>), eksponensial matriks <em>P</em>(<em>t</em>) = <em>e</em><sup><em>Qt</em></sup>, distribusi stasioner, uniformisasi (metode Jensen), penaksiran laju dari data, serta aplikasi keandalan mesin dan perpindahan status pelanggan.</p>
<p><strong>Posisi dan batas antar-buku:</strong> Rantai Markov waktu diskret menjadi milik rumpun 05. Proses Poisson dasar menjadi milik Buku 26, dan martingale diskret menjadi milik Buku 29. Laju kelahiran-mati umum serta keseimbangan model antrean menjadi milik Buku 31. Penurunan berbasis martingale waktu kontinu pada ruang abstrak menjadi milik jenjang lanjut S2. Buku 30 menjaga batas ketat hanya pada CTMC umum, persamaan Kolmogorov maju dan mundur, matriks laju <em>Q</em>, serta penyelesaian sistem dua dan tiga keadaan yang terhitung eksak maupun numerik.</p>
<h2>Daftar Bab Buku 30</h2>
<ol>
<li>Bab 1: Gagasan dan Definisi Proses Markov Waktu Kontinu (5 subbab)</li>
<li>Bab 2: Waktu Tahan Eksponensial dan Rantai Lompat Tertanam (5 subbab)</li>
<li>Bab 3: Matriks Laju Transisi (Generator Infinitesimal Q) (6 subbab)</li>
<li>Bab 4: Peluang Transisi Selang Kecil dan Persamaan Chapman-Kolmogorov (5 subbab)</li>
<li>Bab 5: Persamaan Kolmogorov Mundur (5 subbab)</li>
<li>Bab 6: Persamaan Kolmogorov Maju (5 subbab)</li>
<li>Bab 7: Eksponensial Matriks dan Solusi Eksak Sistem Terhingga (5 subbab)</li>
<li>Bab 8: Solusi Analitik Sistem Dua Keadaan (5 subbab)</li>
<li>Bab 9: Solusi Analitik Sistem Tiga Keadaan (6 subbab)</li>
<li>Bab 10: Sebaran Keadaan pada Waktu t dan Peluang Kunjungan (5 subbab)</li>
<li>Bab 11: Distribusi Stasioner, Keseimbangan Global, dan Keseimbangan Terperinci (5 subbab)</li>
<li>Bab 12: Uniformisasi (Metode Jensen) untuk Perhitungan Numerik (5 subbab)</li>
<li>Bab 13: Membangun Tabel dan Diagram Laju Transisi dari Data (5 subbab)</li>
<li>Bab 14: Klasifikasi Kesalahan Umum Proses Markov Waktu Kontinu (5 subbab)</li>
<li>Bab 15: Latihan Terstruktur Sistem Dua Keadaan (5 subbab)</li>
<li>Bab 16: Latihan Terstruktur Sistem Tiga Keadaan (5 subbab)</li>
<li>Bab 17: Aplikasi Keandalan Sistem dan Pemodelan Mesin (5 subbab)</li>
<li>Bab 18: Kajian Kasus Terpadu Perpindahan Status Pelanggan (5 subbab)</li>
</ol>
<details>
<summary><h2>Bab 1: Gagasan dan Definisi Proses Markov Waktu Kontinu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan ruang keadaan diskret dengan indeks waktu kontinu, sifat Markov tanpa memori masa lalu, homogenitas waktu, dan keluarga matriks peluang transisi P(t). Pembahasan dibatasi pada definisi dan sifat dasar; konstruksi waktu tahan eksponensial ditempatkan di Bab 2.</p>
  <details>
  <summary><h3>A. Ruang keadaan diskret dan indeks waktu kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan perbedaan mendasar antara proses waktu diskret dan waktu kontinu pada himpunan keadaan yang terhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendefinisikan proses stokastik {X(t) : t &gt;= 0} pada ruang keadaan diskret S dan membedakan lintasan waktu kontinu dari rantai waktu diskret.</p>
  <h4>Poin bahasan</h4><ul><li>Himpunan indeks t dalam [0, tak hingga) dan ruang keadaan terhitung S = {0, 1, 2, ...}</li><li>Konsep lintasan sampel (sample path) kontinu-kanan dengan limit kiri (cadlag)</li><li>Perbandingan pengamatan berkala X_n melawan pemantauan menerus X(t)</li><li>Interpretasi fisik perpindahan keadaan yang dapat terjadi kapan saja</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Proses stokastik {X(t) : t &gt;= 0} adalah keluarga peubah acak pada ruang peluang yang sama dengan nilai di ruang keadaan diskret S. Nilai X(t) menyatakan keadaan sistem tepat pada saat t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menetapkan model proses waktu kontinu: (1) identifikasi semua keadaan S yang saling lepas dan menyeluruh; (2) tetapkan satuan waktu kontinu t (misalnya jam, menit, atau bulan); (3) nyatakan aturan perpindahan yang dapat berlangsung pada sembarang t &gt;= 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Status server web pada t &gt;= 0 (jam) dimodelkan oleh X(t) dalam S = {0: berhenti, 1: berjalan}. Jika server berhenti pada t = 3,42 jam dan pulih pada t = 3,75 jam, maka lintasan memenuhi X(3,42) = 0 dan X(3,75) = 1. Latihan: Tentukan ruang keadaan S dan satuan waktu kontinu t untuk lampu lalu lintas tiga warna dan antrean loket tunggal berkapasitas dua pelanggan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menetapkan kerangka ruang keadaan dan indeks waktu. Sifat Markov dan matriks transisi belum diturunkan di sini; rantai waktu diskret penuh merujuk ke rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan notasi X(t) bagi subbab sifat Markov (Bab 1.B) serta seluruh model waktu kontinu di Buku 30. Sumber: Norris (1997) §2.1 &amp; §2.8; Ross (2023) §6.1 &amp; §6.2; Durrett (2016) §4.1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan X(t) dengan barisan X_n hasil pencatatan per jam sehingga melewatkan perpindahan cepat yang terjadi di antara dua titik pencatatan.</p>
  </details>
  <details>
  <summary><h3>B. Sifat Markov waktu kontinu</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan ketidakbergantungan masa depan terhadap riwayat masa lalu bila keadaan sekarang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan sifat Markov waktu kontinu secara formal dan memverifikasi kapan suatu proses stokastik kehilangan sifat tersebut.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan peluang bersyarat masa depan jika diketahui keadaan saat ini dan riwayat masa lalu</li><li>Peran himpunan titik waktu terurut 0 &lt;= s_1 &lt; s_2 &lt; ... &lt; s_k &lt; s &lt; s + t</li><li>Makna 'masa depan dan masa lalu saling bebas bersyarat terhadap masa kini'</li><li>Contoh sederhana proses non-Markov karena umur tinggal yang tidak eksponensial</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Proses {X(t) : t &gt;= 0} disebut rantai Markov waktu kontinu (CTMC) bila untuk semua s, t &gt;= 0, semua keadaan i, j, x_u dalam S, dan setiap koleksi waktu lampau 0 &lt;= u &lt; s berlaku P(X(s+t) = j | X(s) = i, X(u) = x_u) = P(X(s+t) = j | X(s) = i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menguji kelayakan sifat Markov: (1) periksa apakah peluang berpindah dari keadaan i dipengaruhi lama waktu sistem sudah berada di i; (2) periksa apakah sejarah kunjungan sebelum keadaan i membawa informasi tambahan; (3) jika ya, perluas definisi keadaan atau nyatakan asumsi Markov tidak berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin dengan umur komponen Weibull berparameter bentuk k = 2, laju kerusakan bertambah seiring usia pakai, sehingga P(X(s+t) = 0 | X(s) = 1, usia = 10) berbeda dari P(X(s+t) = 0 | X(s) = 1, usia = 1). Latihan: Jelaskan mengapa jumlah kedatangan N(t) memenuhi sifat Markov sementara umur baterai telepon yang makin aus tidak memenuhi sifat tersebut tanpa variabel tambahan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi filtrasi kontinu dan teori martingale kontinu-waktu jenjang S2; fokus pada bentuk peluang bersyarat hingga dimensi.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan definisi ruang keadaan (Bab 1.A) menuju asumsi homogenitas waktu (Bab 1.C) dan sifat tanpa memori eksponensial (Bab 2.A). Sumber: Norris (1997) §2.1 &amp; §2.8; Ross (2023) §6.1 &amp; §6.2; Durrett (2016) §4.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat Markov berarti keadaan X(s+t) bebas penuh dari X(s); sesungguhnya yang dihilangkan hanya riwayat sebelum s ketika X(s) diketahui.</p>
  </details>
  <details>
  <summary><h3>C. Homogenitas waktu dan transisi stasioner</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyederhanaan yang muncul ketika hukum transisi hanya bergantung pada selang waktu t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyatakan definisi homogenitas waktu dan membedakan sistem homogen dari sistem berparameter berubah menurut waktu.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat P(X(s+t) = j | X(s) = i) = P(X(t) = j | X(0) = i) untuk semua s, t &gt;= 0</li><li>Notasi peluang transisi homogen p_ij(t)</li><li>Contoh fisik homogen lawan tak homogen (beban jam sibuk, musim)</li><li>Dampak homogenitas terhadap penyederhanaan persamaan diferensial transisi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rantai Markov waktu kontinu bersifat homogen waktu (memiliki transisi stasioner) bila p_ij(t) = P(X(s+t) = j | X(s) = i) tidak bergantung pada waktu awal s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengujian cepat: bandingkan mekanisme fisik sistem pada pukul 02.00 dan pukul 12.00. Bila laju transisi tetap konstan sepanjang rentang analisis, gunakan p_ij(t). Bila bergantung pada s, diperlukan notasi dua argumen p_ij(s, s+t) di luar cakupan inti buku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemantauan peluruhan atom radioaktif stabil, peluang meluruh dalam selang [s, s+t] sama besar berapa pun s. Sebaliknya, laju panggilan masuk ke pusat layanan berbeda antara pukul 03.00 dan pukul 10.00. Latihan: Tentukan apakah model kerusakan komponen elektronik pada suhu ruang konstan dan model antrean kantin kampus selama satu hari penuh dapat diperlakukan homogen.</p>
  <h4>Batas Cakupan</h4><p>Seluruh buku dari Bab 2 hingga Bab 18 memfokuskan analisis pada rantai Markov waktu kontinu yang homogen waktu.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan definisi matriks peluang transisi satu parameter P(t) pada Bab 1.D. Sumber: Norris (1997) §2.1 &amp; §2.8; Ross (2023) §6.1 &amp; §6.2; Durrett (2016) §4.1.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan proses homogen waktu hanya karena rata-rata laju harian tetap, padahal fluktuasi jam sibuk membuat p_ij(s, s+t) berubah menurut s.</p>
  </details>
  <details>
  <summary><h3>D. Matriks peluang transisi P(t)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun fungsi peluang transisi p_ij(t) ke dalam struktur matriks stokastik berparameter waktu t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun matriks P(t) dan memverifikasi aksioma non-negatif, jumlah baris sama dengan satu, serta kondisi awal P(0) = I.</p>
  <h4>Poin bahasan</h4><ul><li>Entri p_ij(t) = P(X(t) = j | X(0) = i) untuk i, j dalam S</li><li>Sifat matriks stokastik baris: p_ij(t) &gt;= 0 dan jumlah_j p_ij(t) = 1</li><li>Syarat awal pada selang nol: P(0) = I (matriks identitas)</li><li>Konsep kontinuitas stokastik: lim_{t-&gt;0+} p_ii(t) = 1</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks peluang transisi P(t) = [p_ij(t)] adalah matriks berindeks S x S yang tiap barisnya membentuk sebaran peluang atas keadaan tujuan j pada waktu t jika dimulai dari keadaan i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan validitas matriks P(t): (1) pastikan setiap entri memenuhi 0 &lt;= p_ij(t) &lt;= 1; (2) jumlahkan setiap baris dan pastikan hasilnya tepat 1; (3) substitusi t = 0 dan pastikan diperoleh matriks identitas I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sistem dua keadaan dengan p_00(t) = 0,6 + 0,4 exp(-5t) dan p_11(t) = 0,4 + 0,6 exp(-5t), maka p_01(t) = 0,4 - 0,4 exp(-5t) dan p_10(t) = 0,6 - 0,6 exp(-5t). Pada t = 0 diperoleh P(0) = I; pada t = 0,5 diperoleh baris pertama (0,632834; 0,367166) berjumlah 1. Latihan: Periksa apakah matriks [[0,8; 0,2], [0,3; 0,6]] sah sebagai P(1).</p>
  <h4>Batas Cakupan</h4><p>Belum membahas cara menurunkan P(t) dari laju transisi; fokus hanya pada aksioma dan pembacaan matriks.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi interpretasi sebaran keadaan (Bab 1.E) dan persamaan Chapman-Kolmogorov (Bab 4.B). Sumber: Norris (1997) §2.1 &amp; §2.8; Ross (2023) §6.1 &amp; §6.2; Durrett (2016) §4.1.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kolom P(t) alih-alih barisnya saat memeriksa syarat stokastik, sehingga keliru menolak matriks transisi yang sebenarnya sah.</p>
  </details>
  <details>
  <summary><h3>E. Distribusi awal dan perbedaan dengan rantai diskret</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan distribusi awal p(0) dengan P(t) serta merangkum posisi CTMC terhadap rantai Markov diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung vektor peluang tak bersyarat p(t) = p(0) P(t) dan menjelaskan tiga perbedaan pokok antara rantai waktu kontinu dan diskret.</p>
  <h4>Poin bahasan</h4><ul><li>Vektor baris peluang awal p(0) = (P(X(0) = i) : i dalam S)</li><li>Rumus peluang total p_j(t) = jumlah_i p_i(0) p_ij(t)</li><li>Kontras indeks n vs t, langkah satuan vs waktu tahan acak, dan matriks P vs Q</li><li>Gambaran peta jalan isi Buku 30 dari laju hingga aplikasi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Distribusi keadaan pada waktu t diberikan oleh vektor baris p(t) = p(0) P(t), di mana p_i(0) &gt;= 0 dan jumlah_i p_i(0) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menghitung p(t): (1) tulis p(0) sebagai vektor baris; (2) kalikan p(0) di sebelah kiri matriks P(t); (3) periksa jumlah seluruh komponen p(t) sama dengan 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan P(0,5) = [[0,632834; 0,367166], [0,550749; 0,449251]] dan p(0) = (0,7; 0,3), diperoleh p_0(0,5) = 0,7(0,632834) + 0,3(0,550749) = 0,608209 dan p_1(0,5) = 0,391791. Latihan: Hitung p(0,5) bila sistem dipastikan mulai di keadaan 1, yakni p(0) = (0; 1).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik mencari distribusi stasioner atau analisis sifat berulang rantai diskret (milik rumpun 05).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantarkan pembaca ke analisis waktu tahan eksponensial pada Bab 2. Sumber: Norris (1997) §2.1 &amp; §2.8; Ross (2023) §6.1 &amp; §6.2; Durrett (2016) §4.1.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan vektor p(0) sebagai vektor kolom di kanan matriks P(t) sehingga menghasilkan dimensi atau makna yang salah.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Waktu Tahan Eksponensial dan Rantai Lompat Tertanam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi tahan-lalu-lompat (holding-time and jump-chain construction) sebagai mekanisme probabilistik yang melandasi CTMC. Bahasan meliputi sifat tanpa memori eksponensial, laju keluar total, rantai lompat tertanam, dan syarat tidak meledak (non-explosive).</p>
  <details>
  <summary><h3>A. Sifat tanpa memori peubah acak eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa waktu tahan di setiap keadaan CTMC homogen harus berdistribusi eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan sifat tanpa memori sebaran eksponensial dan menjelaskan implikasinya pada waktu tahan T_i.</p>
  <h4>Poin bahasan</h4><ul><li>Fungsi peluang survival P(T &gt; t) = exp(-q t) untuk q &gt; 0</li><li>Persamaan fungsional P(T &gt; s + t) = P(T &gt; s) P(T &gt; t)</li><li>Bukti singkat bahwa distribusi kontinu satu-satunya yang tanpa memori adalah eksponensial</li><li>Makna parameter laju q dan rata-rata waktu tunggu 1/q</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peubah acak kontinu T ~ Eks(q) memiliki fungsi kepadatan f(t) = q exp(-q t) untuk t &gt;= 0, rata-rata E[T] = 1/q, dan memenuhi sifat tanpa memori P(T &gt; s + t | T &gt; s) = P(T &gt; t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penurunan pada waktu tahan T_i = inf{t &gt;= 0 : X(t) != i} dengan syarat X(0) = i: karena sifat Markov homogen, P(T_i &gt; s+t | T_i &gt; s) = P(T_i &gt; t). Fungsi G(t) = P(T_i &gt; t) yang monoton turun dan kontinu-kanan harus berbentuk G(t) = exp(-q_i t) dengan q_i &gt;= 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika waktu tahan di keadaan aktif berdistribusi Eks(0,25) per bulan, rata-rata waktu tinggal adalah 1/0,25 = 4 bulan. Peluang pelanggan tetap aktif lebih dari 6 bulan setelah sudah aktif 2 bulan tetap sama dengan P(T &gt; 4) = exp(-1) = 0,367879. Latihan: Hitung peluang waktu tahan melampaui 3 jam bila rata-rata waktu tahan 2 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sebaran Erlang atau Gamma secara umum; hanya digunakan bila berkaitan dengan jumlah waktu tahan eksponensial bebas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat Markov homogen (Bab 1.C) dengan definisi laju keluar total q_i pada Bab 2.B. Sumber: Norris (1997) §2.2, §2.7 &amp; §2.8; Ross (2023) §6.2; Durrett (2016) §4.1.</p>
  <h4>Kesalahan umum</h4><p>Menukar parameter laju q dengan parameter skala 1/q sehingga menulis E[T] = q dan P(T &gt; t) = exp(-t/q) secara terbalik.</p>
  </details>
  <details>
  <summary><h3>B. Laju keluar total dan kompetisi jam eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana beberapa transisi kandidat bersaing menggunakan peubah acak eksponensial yang saling bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung distribusi minimum dari beberapa jam eksponensial bebas serta peluang transisi tertentu menang kompetisi.</p>
  <h4>Poin bahasan</h4><ul><li>Keluarga waktu tunggu kandidat T_{ij} ~ Eks(q_{ij}) yang saling bebas</li><li>Distribusi T_i = min_{j != i} T_{ij} ~ Eks(q_i) dengan q_i = jumlah_{j != i} q_{ij}</li><li>Peluang j menjadi tujuan pertama: P(T_{ij} = min_k T_{ik}) = q_{ij} / q_i</li><li>Kebebasan antara waktu minimum T_i dan indeks pemenang J</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika T_1 ~ Eks(a) dan T_2 ~ Eks(b) saling bebas, maka min(T_1, T_2) ~ Eks(a + b) dan P(T_1 &lt; T_2) = a / (a + b). Peristiwa {T_1 &lt; T_2} saling bebas dari peubah acak min(T_1, T_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis kompetisi dari keadaan i: (1) daftarkan seluruh keadaan tujuan j != i beserta laju q_{ij} &gt; 0; (2) jumlahkan semua laju menjadi q_i = jumlah_{j != i} q_{ij}; (3) tentukan rata-rata waktu tinggal 1/q_i dan peluang lompat r_{ij} = q_{ij}/q_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari keadaan Aktif (0), pelanggan dapat menjadi Pasif (1) dengan laju 0,20/bulan atau Berhenti (2) dengan laju 0,05/bulan. Laju keluar total q_0 = 0,20 + 0,05 = 0,25/bulan (rata-rata tinggal 4 bulan). Peluang perpindahan pertama ke Pasif adalah 0,20/0,25 = 0,80 dan ke Berhenti adalah 0,05/0,25 = 0,20. Latihan: Hitung laju keluar total dan peluang masing-masing tujuan bila q_{10} = 1,2 dan q_{12} = 1,8 per jam.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kompetisi jam eksponensial berhingga; kompetisi tak berhingga dibahas secara kualitatif pada syarat non-eksplosi (Bab 2.E).</p>
  <h4>Keterkaitan</h4><p>Menghasilkan definisi rantai lompat tertanam (Bab 2.C) dan interpretasi entri matriks laju Q (Bab 3.A). Sumber: Norris (1997) §2.2, §2.7 &amp; §2.8; Ross (2023) §6.2; Durrett (2016) §4.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira waktu tunggu minimum lebih lama dari salah satu komponen; padahal laju dijumlahkan sehingga rata-rata waktu minimum selalu lebih pendek.</p>
  </details>
  <details>
  <summary><h3>C. Rantai lompat tertanam (embedded jump chain)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan urutan keadaan yang dikunjungi sistem dari durasi waktu tinggalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun matriks peluang lompat R^{jump} = [r_{ij}] dari laju transisi dan membedakannya dari P(t).</p>
  <h4>Poin bahasan</h4><ul><li>Urutan waktu lompat J_0 = 0 &lt; J_1 &lt; J_2 &lt; ... dan keadaan Y_n = X(J_n)</li><li>Matriks peluang lompat r_{ij} = q_{ij}/q_i untuk j != i dan r_{ii} = 0 bila q_i &gt; 0</li><li>Konvensi keadaan menyerap: bila q_i = 0 maka r_{ii} = 1 dan r_{ij} = 0</li><li>Sifat Markov diskret bagi barisan {Y_n : n &gt;= 0}</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rantai lompat tertanam adalah rantai Markov waktu diskret {Y_n} dengan Y_n = X(J_n) dan matriks transisi r_{ij} = q_{ij}/q_i (j != i), r_{ii} = 0 bila q_i &gt; 0; jika q_i = 0 maka r_{ii} = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konstruksi dari laju q_{ij}: (1) hitung q_i untuk setiap i; (2) bagi setiap entri luar diagonal dengan q_i dan isi diagonal dengan 0 (untuk keadaan non-menyerap); (3) untuk keadaan menyerap q_i = 0, isi diagonal dengan 1; (4) pastikan jumlah tiap baris tepat 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sistem pelanggan (q_{01}=0,20, q_{02}=0,05, q_{10}=0,30, q_{12}=0,20, q_2=0), matriks lompatnya adalah baris 0: (0; 0,8; 0,2), baris 1: (0,6; 0; 0,4), baris 2: (0; 0; 1). Latihan: Susun matriks lompat tertanam dari rantai tiga keadaan siklus simetris dengan laju r = 1.</p>
  <h4>Batas Cakupan</h4><p>Rantai lompat tidak menyimpan informasi lamanya sistem tinggal di tiap keadaan sehingga tidak dapat langsung dipakai menghitung p_ij(t) tanpa q_i.</p>
  <h4>Keterkaitan</h4><p>Menjembatani materi rantai Markov diskret (rumpun 05) ke konstruksi penuh CTMC (Bab 2.D) dan distribusi stasioner (Bab 11). Sumber: Norris (1997) §2.2, §2.7 &amp; §2.8; Ross (2023) §6.2; Durrett (2016) §4.1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan distribusi stasioner rantai lompat tertanam dengan distribusi stasioner CTMC; keduanya berbeda bila q_i tidak sama untuk semua keadaan.</p>
  </details>
  <details>
  <summary><h3>D. Konstruksi tahan-lalu-lompat</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan waktu tahan eksponensial dan rantai lompat untuk membentuk lintasan X(t) secara utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan algoritma simulasi/konstruksi satu lintasan sampel X(t) dari distribusi awal, rantai lompat, dan vektor laju keluar.</p>
  <h4>Poin bahasan</h4><ul><li>Distribusi waktu antar-lompat H_n = J_{n+1} - J_n ~ Eks(q_{Y_n})</li><li>Definisi lintasan kontinu-kanan X(t) = Y_n untuk J_n &lt;= t &lt; J_{n+1}</li><li>Mengapa kedua definisi CTMC (infinitesimal vs hold-and-jump) ekuivalen pada kasus non-eksplosif</li><li>Penggunaan konstruksi untuk simulasi Monte Carlo dasar</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konstruksi tahan-lalu-lompat membangun proses {X(t)} dengan memilih Y_0 ~ p(0), lalu berulang kali menarik waktu tahan H_n ~ Eks(q_{Y_n}) bebas dari masa lalu, dan melompat ke Y_{n+1} menurut peluang r_{Y_n, j}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembangkitan lintasan hingga horizon T: (1) mulai di t = 0 dengan i = Y_0; (2) tarik H ~ Eks(q_i) (jika q_i = 0, proses berhenti di i hingga T); (3) catat X(u) = i untuk u dalam [t, min(t+H, T)); (4) perbarui t = t + H dan tarik keadaan baru j menurut r_{ij}; ulangi sampai t &gt;= T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mulai di keadaan 0 dengan q_0 = 2/jam, r_{01} = 1, tarik H_0 = 0,3 jam, lompat ke 1 (q_1 = 3/jam, r_{10} = 1), tarik H_1 = 0,5 jam, kembali ke 0. Maka X(0,2) = 0, X(0,5) = 1, dan X(0,85) = 0. Latihan: Tentukan nilai X(0,4) dan X(0,9) jika H_0 = 0,40 jam dan H_1 = 0,45 jam.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada lintasan diskret berhingga dalam selang [0, T]; bukti formal konvergensi ukuran lintasan dibahas pada jenjang S2.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan intuitif mengapa sistem tak meledak diperlukan (Bab 2.E) serta mendukung validasi data observasi (Bab 13). Sumber: Norris (1997) §2.2, §2.7 &amp; §2.8; Ross (2023) §6.2; Durrett (2016) §4.1.</p>
  <h4>Kesalahan umum</h4><p>Membuat selang setengah terbuka menjadi terbuka di kiri (J_n &lt; t &lt;= J_{n+1}), yang melanggar konvensi lintasan kontinu-kanan.</p>
  </details>
  <details>
  <summary><h3>E. Syarat tidak meledak (non-explosive)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena ledakan jumlah lompatan dalam waktu berhingga dan syarat cukup untuk mencegahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali definisi waktu ledakan zeta dan menyebutkan syarat cukup agar CTMC bersifat non-eksplosif.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi waktu ledakan zeta = lim_{n-&gt;tak hingga} J_n = jumlah_{n=0}^{tak hingga} H_n</li><li>Syarat non-eksplosif: P(zeta = tak hingga) = 1</li><li>Syarat cukup 1: ruang keadaan S berhingga</li><li>Syarat cukup 2: laju keluar terbatas seragam, sup_{i dalam S} q_i &lt; tak hingga</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Proses dikatakan tidak meledak (non-eksplosif) apabila peluang terjadinya tak berhingga lompatan dalam waktu berhingga bernilai nol, yaitu P(sup_n J_n = tak hingga) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan non-eksplosi: (1) jika |S| berhingga dan setiap q_i &lt; tak hingga, maka proses otomatis tidak meledak; (2) jika |S| tak berhingga, periksa apakah sup_i q_i terbatas atau apakah jumlah_n 1/q_{Y_n} = tak hingga hampir pasti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proses kelahiran murni dengan laju q_n = n^2 memiliki rata-rata waktu ledakan jumlah_{n=1}^{tak hingga} 1/n^2 = pi^2/6 &lt; tak hingga, sehingga ia meledak dalam waktu berhingga. Sebaliknya, setiap sistem 2 atau 3 keadaan pada Buku 30 otomatis tidak meledak. Latihan: Mengapa proses dengan q_i = 5 untuk semua i dalam {0, 1, 2, ...} dijamin tidak meledak?</p>
  <h4>Batas Cakupan</h4><p>Kriteria umum eksplosi berbasis persamaan batas Kolmogorov tak berhingga dibahas secara ringkas saja sebagai rujukan.</p>
  <h4>Keterkaitan</h4><p>Memastikan keabsahan penurunan persamaan Kolmogorov maju dan mundur pada Bab 5 dan Bab 6. Sumber: Norris (1997) §2.2, §2.7 &amp; §2.8; Ross (2023) §6.2; Durrett (2016) §4.1.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan setiap proses Markov waktu kontinu dengan laju q_i berhingga pada tiap keadaan pasti terdefinisi untuk semua t &gt;= 0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Matriks Laju Transisi (Generator Infinitesimal Q)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan matriks generator infinitesimal Q yang merangkum seluruh dinamika lokal CTMC dalam satu objek aljabar linear. Materi mencakup konvensi tanda entri, sifat jumlah baris nol, keadaan menyerap, interpretasi fluks, dan sifat stabil-konservatif.</p>
  <details>
  <summary><h3>A. Struktur dan konvensi entri matriks Q</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan definisi formal setiap elemen luar diagonal dan diagonal dari matriks generator Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun matriks Q dari daftar laju transisi q_{ij} dan memverifikasi konvensi tanda pada diagonal utama.</p>
  <h4>Poin bahasan</h4><ul><li>Entri luar diagonal q_{ij} &gt;= 0 untuk i != j (laju transisi dari i ke j)</li><li>Entri diagonal q_{ii} = -q_i = -jumlah_{j != i} q_{ij} &lt;= 0</li><li>Penggunaan simbol ganda q_i = -q_{ii} untuk menghindari kebingungan tanda</li><li>Satuan setiap elemen Q adalah kebalikan satuan waktu (1/waktu)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks laju transisi (generator infinitesimal atau Q-matrix) Q = [q_{ij}] berukuran S x S memenuhi q_{ij} &gt;= 0 untuk i != j dan q_{ii} = -jumlah_{j != i} q_{ij} &lt;= 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menyusun Q: (1) urutkan label keadaan secara tetap; (2) tempatkan setiap laju q_{ij} &gt;= 0 di baris i kolom j; (3) isi tiap posisi diagonal q_{ii} dengan negatif jumlah seluruh elemen lain pada baris i; (4) cantumkan satuan waktu di samping matriks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sistem tiga keadaan non-reversibel dengan q_{01}=1,5, q_{02}=0,5, q_{10}=1,0, q_{12}=2,0, q_{20}=0,5, q_{21}=1,5 (per jam), diperoleh Q = [[-2,0; 1,5; 0,5], [1,0; -3,0; 2,0], [0,5; 1,5; -2,0]]. Latihan: Bangun matriks Q untuk sistem dua keadaan dengan laju gagal 0,04/jam dan laju pulih 0,20/jam.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas struktur statis matriks Q; kaitan turunannya terhadap P'(0) dibuktikan di Bab 4.D.</p>
  <h4>Keterkaitan</h4><p>Menjadi pusat perhitungan bagi persamaan Kolmogorov (Bab 5 dan 6) serta eksponensial matriks (Bab 7). Sumber: Norris (1997) §2.1 &amp; §2.4; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan nilai q_i positif di diagonal utama Q sehingga jumlah baris menjadi 2 q_i alih-alih nol.</p>
  </details>
  <details>
  <summary><h3>B. Sifat jumlah baris nol dan konservativitas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa setiap baris Q harus berjumlah nol dan kaitannya dengan kekekalan total peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan Q 1 = 0 dan mengidentifikasi apakah suatu matriks Q memenuhi syarat konservatif.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan vektor Q 1 = 0 untuk setiap baris i</li><li>Hubungan kekekalan jumlah_j p_ij(t) = 1 dengan turunan baris jumlah_j p'_ij(0) = 0</li><li>Definisi Q konservatif: jumlah_{j != i} q_{ij} = -q_{ii} &lt; tak hingga</li><li>Deteksi dini kesalahan penyusunan matriks lewat uji jumlah baris</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks Q disebut konservatif apabila setiap barisnya memenuhi q_{ii} + jumlah_{j != i} q_{ij} = 0, atau dalam notasi matriks Q 1 = 0, dengan 1 vektor kolom semua satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji konservatif: hitung jumlah aljabar setiap baris matriks Q. Bila ada satu saja baris dengan jumlah bukan nol, cari kesalahan tanda atau laju yang hilang sebelum melanjutkan ke penyelesaian ODE.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q = [[-2,0; 1,5; 0,5], [1,0; -3,0; 2,0], [0,5; 1,5; -2,0]], jumlah baris 0 adalah -2,0+1,5+0,5 = 0; baris 1 adalah 1,0-3,0+2,0 = 0; baris 2 adalah 0,5+1,5-2,0 = 0. Latihan: Cari nilai x agar [[-x; 0,3; 0,7], [0,4; -1,2; 0,8], [0,5; 0,5; -1,0]] menjadi matriks Q yang sah.</p>
  <h4>Batas Cakupan</h4><p>Kasus Q non-konservatif (laju kebocoran ke luar ruang keadaan) tidak digunakan sebagai model utama buku ini.</p>
  <h4>Keterkaitan</h4><p>Syarat langsung bagi pembuktian bahwa baris matriks P(t) tetap berjumlah satu (Bab 6.E). Sumber: Norris (1997) §2.1 &amp; §2.4; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa jumlah kolom matriks Q sama dengan nol; secara umum jumlah kolom Q tidak perlu nol kecuali sistem bersifat doubly stochastic.</p>
  </details>
  <details>
  <summary><h3>C. Interpretasi laju keluar, laju masuk, dan satuan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan angka di dalam Q menjadi kecepatan aliran peluang dan makna fisik yang operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan setiap entri q_{ij} dalam konteks laju perpindahan per unit waktu dan mengonversi satuan waktu secara benar.</p>
  <h4>Poin bahasan</h4><ul><li>Interpretasi fisik q_{ij} h sebagai peluang pendekatan berpindah i ke j dalam selang sangat kecil h</li><li>Mengapa q_{ij} dapat lebih besar dari 1 walaupun peluang selalu di [0, 1]</li><li>Konversi satuan Q: mengubah satuan jam ke menit atau bulan ke tahun</li><li>Hubungan skala waktu dengan penggandaan konstanta Q_baru = c Q_lama</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Karena q_{ij} = d/dt p_{ij}(t)|_{t=0+} merupakan turunan terhadap waktu, nilainya tidak dibatasi oleh 1; syaratnya hanya q_{ij} &gt;= 0 untuk i != j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan konversi satuan: jika 1 unit waktu baru sama dengan c unit waktu lama (misal 1 jam = 60 menit sehingga 1 menit = 1/60 jam), maka setiap entri matriks Q dikalikan dengan c. Nilai p_ij(t) pada waktu fisik yang sama tidak berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laju gagal 0,04/jam setara dengan 0,04 x 24 = 0,96/hari atau 0,04 / 60 = 0,000667/menit. Nilai q_0 = 2,0/jam sah meskipun lebih besar dari 1, karena peluang keluar dalam 0,01 jam hanya sekitar 0,02. Latihan: Konversikan matriks Q_churn bersatuan /bulan menjadi bersatuan /tahun.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan konversi dari peluang diskret satu langkah ke laju Q ditempatkan di Bab 13.C.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca menghindari salah tafsir satuan pada pemodelan mesin (Bab 17) dan pelanggan (Bab 18). Sumber: Norris (1997) §2.1 &amp; §2.4; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menolak nilai q_{ij} = 2,5 karena menganggap semua angka di matriks Q harus berada di antara 0 dan 1.</p>
  </details>
  <details>
  <summary><h3>D. Representasi graf berarah dan matriks Q</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan diagram keadaan berarah dengan penulisan matriks generator Q secara satu-ke-satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerjemahkan diagram laju transisi ke dalam matriks Q maupun sebaliknya tanpa kehilangan panah atau bobot.</p>
  <h4>Poin bahasan</h4><ul><li>Simpul graf mewakili keadaan i dalam S; sisi berarah (i -&gt; j) diberi label q_{ij} &gt; 0</li><li>Konvensi tidak menggambar loop ke diri sendiri karena q_{ii} ditentukan oleh jumlah laju keluar</li><li>Mengidentifikasi struktur kelas komunikasi (irreducible vs reducible) dari graf</li><li>Membandingkan diagram CTMC dengan diagram rantai Markov diskret</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Graf berarah berbobot dari Q terdiri atas himpunan simpul S dan himpunan sisi berarah {(i, j) : i != j, q_{ij} &gt; 0} dengan bobot q_{ij}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca graf ke Q: (1) tulis semua simpul sesuai urutan; (2) untuk tiap panah keluar dari simpul i ke j, isi q_{ij} dengan label panah; (3) jika tidak ada panah dari i ke j, isi 0; (4) isi diagonal q_{ii} dengan negatif jumlah laju keluar simpul i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Graf berarah 0 -&gt; 1 (laju 2), 1 -&gt; 0 (laju 1), 1 -&gt; 2 (laju 3), simpul 2 tanpa panah keluar menghasilkan Q = [[-2; 2; 0], [1; -4; 3], [0; 0; 0]]. Latihan: Gambarkan graf berarah dari matriks Q siklus tiga keadaan Q_cyc dengan laju r = 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma teori graf lanjut seperti Tarjan; cukup ketercapaian visual untuk sistem kecil.</p>
  <h4>Keterkaitan</h4><p>Digunakan ulang dalam pembuatan tabel laju (Bab 13.D) dan kajian keandalan tiga keadaan (Bab 17.B). Sumber: Norris (1997) §2.1 &amp; §2.4; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan bobot panah masuk alih-alih panah keluar ketika menghitung elemen diagonal q_{ii}.</p>
  </details>
  <details>
  <summary><h3>E. Keadaan menyerap dan struktur blok Q</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa bentuk khusus matriks Q ketika terdapat satu atau lebih keadaan menyerap (absorbing states).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali keadaan menyerap pada matriks Q dan menyusun partisi blok antara keadaan transien dan menyerap.</p>
  <h4>Poin bahasan</h4><ul><li>Ciri keadaan menyerap: seluruh baris ke-i bernilai nol (q_{ij} = 0 untuk semua j)</li><li>Partisi matriks Q = [[T, t], [0, 0]] dengan T submatriks keadaan transien</li><li>Makna probabilistik submatriks T terhadap waktu tunggu penyerapan</li><li>Peran struktur blok pada pemodelan berhenti berlangganan dan kegagalan fatal</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Keadaan a disebut menyerap bila q_a = 0, sehingga sekali masuk ke a sistem tidak pernah keluar (p_{aa}(t) = 1 untuk semua t &gt;= 0). Dalam urutan (transien, menyerap), Q berbentuk blok [[T, t], [0, 0]].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur partisi: (1) kelompokkan semua keadaan transien di bagian atas; (2) letakkan keadaan menyerap di bagian bawah; (3) baca T sebagai blok persegi transien-ke-transien yang diagonal utamanya negatif dan jumlah barisnya &lt;= 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model pelanggan (Aktif=0, Pasif=1, Berhenti=2), baris 2 seluruhnya nol sehingga Berhenti menyerap. Submatriks transien T = [[-0,25; 0,20], [0,30; -0,50]] dan vektor laju penyerapan t = (0,05; 0,20)^T. Latihan: Partisi Q_abs dengan keadaan 0-&gt;1 (2), 1-&gt;0 (1), 1-&gt;2 (3) ke bentuk blok [[T, t], [0, 0]].</p>
  <h4>Batas Cakupan</h4><p>Perhitungan invers -T^{-1} untuk rata-rata waktu serap dikerjakan secara sistematis di Bab 10.E.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bentuk matriks untuk kasus sistem menyerap di Bab 16.A dan kajian pelanggan di Bab 18. Sumber: Norris (1997) §2.1 &amp; §2.4; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menulis angka -1 pada diagonal keadaan menyerap karena tertukar dengan aturan matriks peluang transisi diskret P.</p>
  </details>
  <details>
  <summary><h3>F. Syarat stabilitas dan keterkaitan Q dengan struktur kelas</h3></summary>
  <p><strong>Catatan:</strong> Merangkum syarat teknis Q stabil dan membedakan keadaan transien, berulang, serta kelas komunikasi pada CTMC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memeriksa apakah suatu Q-matrix bersifat stabil dan mengklasifikasikan keterhubungan antar-keadaan dari graf Q.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi Q stabil: q_i = -q_{ii} &lt; tak hingga untuk setiap i dalam S</li><li>Definisi komunikasi i &lt;-&gt; j lewat lintasan berarah positif pada graf Q</li><li>Sifat irreducible (satu kelas komunikasi) pada ruang keadaan berhingga</li><li>Perbedaan sifat transien vs menyerap pada CTMC waktu kontinu</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks Q disebut stabil jika setiap laju keluar diagonal terbatas (-q_{ii} &lt; tak hingga). Dua keadaan i dan j saling berkomunikasi bila masing-masing dapat dicapai dari yang lain melalui rantai sisi berarah berlabel positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi keterhubungan: periksa apakah dari setiap simpul i ada jalur berarah menuju setiap simpul j. Pada ruang berhingga, jika graf terhubung kuat (strongly connected), maka seluruh rantai bersifat irreducible dan memiliki distribusi stasioner tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q3 = [[-2,0; 1,5; 0,5], [1,0; -3,0; 2,0], [0,5; 1,5; -2,0]], setiap keadaan saling terhubung langsung sehingga rantai irreducible. Pada model pelanggan, keadaan 2 tidak memiliki jalan keluar menuju 0 atau 1, sehingga rantai reducible. Latihan: Periksa keterhubungan graf pada rantai tiga keadaan siklus murni 0 -&gt; 1 -&gt; 2 -&gt; 0.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi rinci positif-rekuren vs nol-rekuren pada ruang tak berhingga dibatasi pada pengantar konseptual; kasus S berhingga selalu positif-rekuren bila irreducible.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi ketunggalan distribusi stasioner pada Bab 11.C. Sumber: Norris (1997) §2.1 &amp; §2.4; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira graf tanpa panah dua arah langsung antar semua pasangan simpul pasti tidak irreducible; padahal ketercapaian lewat perantara sudah mencukupi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Peluang Transisi Selang Kecil dan Persamaan Chapman-Kolmogorov</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan sifat global P(t) dengan laju lokal Q melalui persamaan semigrup Chapman-Kolmogorov dan ekspansi orde pertama pada selang waktu sangat kecil h.</p>
  <details>
  <summary><h3>A. Ekspansi orde pertama dalam selang sangat kecil h</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hampiran linear peluang transisi dalam selang h -&gt; 0+ menggunakan notasi o(h).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyatakan dan membuktikan ekspansi p_{ij}(h) = q_{ij} h + o(h) dan p_{ii}(h) = 1 - q_i h + o(h).</p>
  <h4>Poin bahasan</h4><ul><li>Definisi notasi Landau o(h): lim_{h-&gt;0+} f(h)/h = 0</li><li>Peluang dua lompatan atau lebih dalam selang h berorde o(h)</li><li>Peluang tepat satu lompatan dari i ke j dalam selang h adalah q_{ij} h + o(h)</li><li>Bentuk matriks ringkas P(h) = I + h Q + o(h)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk h -&gt; 0+, matriks peluang transisi memenuhi P(h) = I + h Q + o(h), yaitu p_{ij}(h) = q_{ij} h + o(h) untuk i != j dan p_{ii}(h) = 1 + q_{ii} h + o(h).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian intuitif dari waktu tahan eksponensial: (1) peluang tidak ada lompatan exp(-q_i h) = 1 - q_i h + o(h); (2) peluang tepat satu lompatan ke j adalah (q_i h exp(-q_i h))(q_{ij}/q_i) + o(h) = q_{ij} h + o(h); (3) peluang &gt;= 2 lompatan berorde h^2 = o(h).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sistem dua keadaan (q_{01}=2, q_{10}=3) dan h = 0,01, hampiran linear memberi p_{00}(0,01) ~ 1 - 0,02 = 0,98 dan p_{01}(0,01) ~ 0,02. Nilai eksaknya dari exp(Qh) adalah 0,98049 dan 0,01951 (galat sekitar 0,0005). Latihan: Hitung hampiran P(0,005) untuk Q3 dan bandingkan jumlah tiap barisnya.</p>
  <h4>Batas Cakupan</h4><p>Ekspansi orde tinggi O(h^2) akan dibahas saat membandingkan deret eksponensial matriks di Bab 7.A.</p>
  <h4>Keterkaitan</h4><p>Pilar utama untuk menurunkan persamaan Kolmogorov mundur (Bab 5.A) dan maju (Bab 6.A). Sumber: Norris (1997) §2.1 &amp; §2.8; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ekspansi linear I + h Q untuk h besar (seperti h = 0,5 saat q_i = 3) sehingga menghasilkan entri peluang negatif.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Chapman-Kolmogorov waktu kontinu</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat semigrup matriks transisi P(s+t) = P(s) P(t) dari sifat Markov homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan persamaan Chapman-Kolmogorov bentuk komponen dan matriks untuk semua s, t &gt;= 0.</p>
  <h4>Poin bahasan</h4><ul><li>Pengondisian pada keadaan perantara X(s) = k</li><li>Bentuk komponen p_{ij}(s+t) = jumlah_{k dalam S} p_{ik}(s) p_{kj}(t)</li><li>Bentuk matriks semigrup P(s+t) = P(s) P(t)</li><li>Sifat komutatif semigrup P(s) P(t) = P(t) P(s) karena s+t = t+s</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk semua s, t &gt;= 0 dan i, j dalam S, berlaku persamaan Chapman-Kolmogorov: p_{ij}(s+t) = jumlah_k p_{ik}(s) p_{kj}(t), atau dalam bentuk matriks P(s+t) = P(s) P(t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur bukti: (1) terapkan hukum peluang total pada X(s) = k: P(X(s+t)=j | X(0)=i) = jumlah_k P(X(s+t)=j | X(s)=k, X(0)=i) P(X(s)=k | X(0)=i); (2) gunakan sifat Markov untuk menghapus syarat X(0)=i; (3) gunakan homogenitas waktu untuk mengganti P(X(s+t)=j | X(s)=k) dengan p_{kj}(t).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sistem dua keadaan (lam=2, mu=3), P(0,1) x P(0,1) harus sama dengan P(0,2). Hitung entri (0,0): (0,842612)^2 + (0,157388)(0,236082) = 0,709995 + 0,037157 = 0,747152, cocok tepat dengan p_{00}(0,2) = 0,747152. Latihan: Verifikasi entri (0,1) dari P(0,1) P(0,1) = P(0,2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas semigrup operator pada ruang Banach abstrak; fokus pada perkalian matriks keadaan diskret.</p>
  <h4>Keterkaitan</h4><p>Dipakai dua kali berturut-turut: dengan (h, t) pada Bab 5 dan dengan (t, h) pada Bab 6. Sumber: Norris (1997) §2.1 &amp; §2.8; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Lupa memverifikasi konvergensi deret saat ruang keadaan tak berhingga, atau salah menukar indeks perkalian menjadi jumlah_k p_{kj}(s) p_{ik}(t).</p>
  </details>
  <details>
  <summary><h3>C. Kontinuitas seragam dan sifat semigrup standar</h3></summary>
  <p><strong>Catatan:</strong> Menjamin bahwa fungsi waktu p_{ij}(t) kontinu dan dapat diturunkan secara mulus pada t &gt;= 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyatakan syarat matriks transisi standar lim_{t-&gt;0+} P(t) = I dan menurunkan kontinuitas p_{ij}(t) untuk semua t &gt;= 0.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi semigrup standar: lim_{t-&gt;0+} p_{ii}(t) = 1 untuk setiap i</li><li>Ketaksamaan |p_{ij}(t+h) - p_{ij}(t)| &lt;= 1 - p_{ii}(h)</li><li>Implikasi kontinuitas kanan dan kiri pada setiap t &gt; 0</li><li>Ketiadaan lompatan tiba-tiba pada fungsi peluang (walaupun lintasan X(t) melompat)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Semigrup stokastik {P(t)} disebut standar bila lim_{t-&gt;0+} p_{ii}(t) = 1 untuk setiap i dalam S. Sifat ini menjamin setiap fungsi p_{ij}(t) kontinu pada [0, tak hingga).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur bukti batas |p_{ij}(t+h) - p_{ij}(t)|: pisahkan suku k = i dari k != i pada Chapman-Kolmogorov p_{ij}(t+h) = p_{ii}(h) p_{ij}(t) + jumlah_{k!=i} p_{ik}(h) p_{kj}(t). Selisih mutlaknya tidak melebihi 1 - p_{ii}(h) yang menuju 0 saat h -&gt; 0+.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin beroperasi-rusak, lintasan X(t) melompat diskret antara 1 dan 0, tetapi peluang A(t) = p_{11}(t) = 0,833333 + 0,166667 exp(-0,24 t) merupakan fungsi mulus tanpa loncatan. Latihan: Tunjukkan bahwa jika lim_{h-&gt;0+} p_{ii}(h) = 1, maka otomatis lim_{h-&gt;0+} p_{ij}(h) = 0 untuk j != i.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kasus semigrup non-standar (instantaneous states) yang merupakan topik analisis stokastik S2.</p>
  <h4>Keterkaitan</h4><p>Menjamin keberadaan batas turunan pada Bab 4.D serta kontinuitas solusi ODE di Bab 5 dan Bab 6. Sumber: Norris (1997) §2.1 &amp; §2.8; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kontinuitas fungsi peluang p_{ij}(t) dengan kontinuitas lintasan sampel X(t); pada CTMC lintasan melompat, tetapi peluangnya kontinu.</p>
  </details>
  <details>
  <summary><h3>D. Turunan di titik nol dan matriks q-rates</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan secara eksak matriks laju Q dengan turunan kanan matriks transisi P(t) pada t = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung matriks Q langsung sebagai limit kanan P'(0+) = lim_{h-&gt;0+} (P(h) - I) / h.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus q_{ij} = lim_{h-&gt;0+} p_{ij}(h) / h untuk i != j</li><li>Rumus q_{ii} = lim_{h-&gt;0+} (p_{ii}(h) - 1) / h = -q_i</li><li>Penulisan matriks Q = P'(0+)</li><li>Keselarasan nilai limit kanan ini dengan parameter waktu tahan eksponensial Bab 2</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Generator infinitesimal didefinisikan dari semigrup transisi melalui turunan kanan di t = 0: q_{ij} = lim_{h-&gt;0+} (p_{ij}(h) - delta_{ij}) / h, dengan delta_{ij} adalah delta Kronecker.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: diberikan rumus tertutup p_{ij}(t), kurangi dengan delta_{ij}, bagi dengan h, lalu ambil limit h -&gt; 0+ menggunakan aturan L'Hopital atau deret Taylor exp(-a h) = 1 - a h + O(h^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan p_{00}(t) = 0,6 + 0,4 exp(-5t) dan p_{01}(t) = 0,4 - 0,4 exp(-5t). Maka q_{00} = d/dt p_{00}(0) = 0,4(-5) = -2,0 dan q_{01} = d/dt p_{01}(0) = -0,4(-5) = +2,0. Latihan: Tentukan matriks Q dari p_{00}(t) = 0,5 + 0,5 exp(-2t) dan p_{11}(t) = 0,5 + 0,5 exp(-2t).</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan keberadaan batas umum teorema Hille-Yosida; langsung diterapkan pada rantai berhingga dan stabil.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan sifat lokal Q kembali ke rumus eksponensial matriks di Bab 7. Sumber: Norris (1997) §2.1 &amp; §2.8; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Membagi p_{ii}(h) langsung dengan h tanpa mengurangkan 1 terlebih dahulu sehingga memperoleh limit tak berhingga.</p>
  </details>
  <details>
  <summary><h3>E. Batasan pendekatan selang kecil untuk perhitungan praktis</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kapan hampiran diskretisasi Euler P(h) ~ I + h Q akurat dan kapan gagal total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih ukuran langkah h yang menjaga validitas probabilistik dan menaksir galat pemotongan orde kedua.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat langkah wajib: h &lt; 1 / max_i q_i agar diagonal I + h Q tetap non-negatif</li><li>Estimasi orde galat pemotongan O(h^2) untuk satu langkah dan O(t h) untuk k langkah</li><li>Perbandingan biaya komputasi iterasi Euler lawan uniformisasi (pratinjau Bab 12)</li><li>Uji kewajaran hasil numerik terhadap jumlah baris dan rentang [0, 1]</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan Euler maju P(t) ~ (I + (t/n) Q)^n hanya sah sebagai matriks stokastik bila ukuran langkah h = t/n memenuhi h &lt;= 1 / max_i q_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pilih langkah aman: (1) cari laju keluar maksimum Lambda = max_i q_i; (2) pastikan h &lt;= 1/Lambda agar semua entri diagonal 1 - q_i h &gt;= 0; (3) untuk galat kecil, ambil h &lt;&lt; 1/Lambda (misalnya h &lt;= 0,05/Lambda).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q3 dengan max_i q_i = 3,0, batas stabilitas mutlak adalah h &lt;= 1/3 ~ 0,333. Jika diambil h = 0,5 maka entri diagonal (1,1) menjadi 1 - 3(0,5) = -0,5 yang tidak sah. Dengan h = 0,1 diperoleh matriks stokastik sah. Latihan: Tentukan batas maksimum h agar I + h Q tetap merupakan matriks stokastik pada model Q_abs (Bab 3.D).</p>
  <h4>Batas Cakupan</h4><p>Analisis stabilitas numerik metode Runge-Kutta tidak termasuk; fokus pada batas dasar Euler dan pengantar uniformisasi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebagai jembatan menuju penurunan Kolmogorov mundur (Bab 5) dan maju (Bab 6). Sumber: Norris (1997) §2.1 &amp; §2.8; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Memakai h = 1 tanpa memeriksa laju maksimum q_i sehingga hasil iterasi berosilasi keluar dari rentang [0, 1].</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Persamaan Kolmogorov Mundur</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan Kolmogorov mundur (backward equation) dengan memecah selang [0, t+h] pada langkah pertama [0, h], lalu menganalisis bentuk komponen, matriks, dan makna intuitifnya.</p>
  <details>
  <summary><h3>A. Pengondisian pada selang awal [0, h]</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan selisih hingga p_{ij}(t+h) - p_{ij}(t) dengan memisahkan kejadian di awal perjalanan [0, h].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan dekomposisi Chapman-Kolmogorov mundur dan menyederhanakan suku orde o(h) dengan tepat.</p>
  <h4>Poin bahasan</h4><ul><li>Penerapan Chapman-Kolmogorov P(t+h) = P(h) P(t)</li><li>Pengurangan P(t) dari kedua ruas: P(t+h) - P(t) = (P(h) - I) P(t)</li><li>Pembagian dengan h untuk membentuk hasil bagi selisih</li><li>Substitusi ekspansi p_{ik}(h) = delta_{ik} + q_{ik} h + o(h)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persamaan beda mundur diperoleh dari P(h + t) - P(t) = (P(h) - I) P(t), yaitu p_{ij}(t+h) - p_{ij}(t) = jumlah_k (p_{ik}(h) - delta_{ik}) p_{kj}(t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penurunan: (1) mulai dari p_{ij}(t+h) = p_{ii}(h) p_{ij}(t) + jumlah_{k!=i} p_{ik}(h) p_{kj}(t); (2) kurangi p_{ij}(t) di kedua ruas; (3) bagi dengan h; (4) pisahkan suku (p_{ii}(h)-1)/h menuju -q_i dan p_{ik}(h)/h menuju q_{ik}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada dua keadaan (0-&gt;1 laju lam, 1-&gt;0 laju mu), untuk i=0 dan j=0 diperoleh p_{00}(t+h) - p_{00}(t) = (-lam h) p_{00}(t) + (lam h) p_{10}(t) + o(h). Membagi dengan h lalu h -&gt; 0+ menghasilkan p'_{00}(t) = -lam p_{00}(t) + lam p_{10}(t). Latihan: Lakukan langkah serupa untuk p_{10}(t+h) - p_{10}(t).</p>
  <h4>Batas Cakupan</h4><p>Penanganan pertukaran limit dan penjumlahan tak berhingga (teorema konvergensi terkendali/Fatou) dibahas ringkas pada Bab 5.D.</p>
  <h4>Keterkaitan</h4><p>Mengarah langsung ke bentuk akhir diferensial Kolmogorov mundur pada Bab 5.B. Sumber: Norris (1997) §2.8; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Memecah selang [0, t+h] di ujung kanan [t, t+h] ketika diminta menurunkan persamaan mundur; itu menghasilkan persamaan maju.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk matriks dan komponen persamaan mundur</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sistem persamaan diferensial linear orde satu Kolmogorov mundur beserta syarat awalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan persamaan Kolmogorov mundur P'(t) = Q P(t) baik dalam notasi matriks maupun per komponen.</p>
  <h4>Poin bahasan</h4><ul><li>Bentuk matriks: P'(t) = Q P(t) dengan syarat awal P(0) = I</li><li>Bentuk komponen: p'_{ij}(t) = -q_i p_{ij}(t) + jumlah_{k != i} q_{ik} p_{kj}(t)</li><li>Pengelompokan kolom tetap j menjadi sistem ODE tertutup untuk p_{0j}(t), p_{1j}(t), ...</li><li>Sifat linear dan homogen dengan koefisien konstan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persamaan diferensial Kolmogorov mundur berbentuk P'(t) = Q P(t), P(0) = I, atau per komponen: p'_{ij}(t) = jumlah_k q_{ik} p_{kj}(t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menulis sistem mundur untuk keadaan tujuan j tetap: (1) tulis vektor kolom ke-j dari P(t); (2) kalikan matriks Q di sebelah kiri vektor kolom tersebut; (3) sertakan syarat awal p_{ij}(0) = 1 bila i=j dan 0 bila i!=j.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q3 = [[-2,0; 1,5; 0,5], [1,0; -3,0; 2,0], [0,5; 1,5; -2,0]], persamaan mundur untuk tujuan j = 0 adalah: p'_{00} = -2p_{00} + 1,5p_{10} + 0,5p_{20}; p'_{10} = p_{00} - 3p_{10} + 2p_{20}; p'_{20} = 0,5p_{00} + 1,5p_{10} - 2p_{20}. Latihan: Tuliskan sistem mundur untuk keadaan tujuan j = 1 pada model mesin dua keadaan.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian eksplisit untuk kasus dua dan tiga keadaan masing-masing diselesaikan di Bab 8 dan Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan kembar dari persamaan Kolmogorov maju P'(t) = P(t) Q (Bab 6.B). Sumber: Norris (1997) §2.8; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menulis persamaan mundur sebagai P'(t) = P(t) Q sehingga urutan perkalian matriks Q dan P(t) tertukar.</p>
  </details>
  <details>
  <summary><h3>C. Interpretasi probabilistik dan integral mundur</h3></summary>
  <p><strong>Catatan:</strong> Memberi makna fisis mengapa disebut 'mundur' dan menurunkannya melalui pengondisian pada waktu lompatan pertama J_1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan penamaan 'mundur' serta menuliskan bentuk persamaan integral pembaruan mundur.</p>
  <h4>Poin bahasan</h4><ul><li>Alasan nama mundur: mengondisikan keadaan awal (t = 0) dan langkah pertama</li><li>Persamaan integral: p_{ij}(t) = delta_{ij} exp(-q_i t) + integral_0^t q_i exp(-q_i s) jumlah_{k!=i} (q_{ik}/q_i) p_{kj}(t-s) ds</li><li>Makna suku pertama: tidak pernah melompat selama [0, t]</li><li>Makna suku kedua: lompatan pertama di s ke k lalu bergerak ke j selama sisa waktu t - s</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bentuk integral Kolmogorov mundur adalah p_{ij}(t) = delta_{ij} e^{-q_i t} + integral_0^t e^{-q_i s} jumlah_{k != i} q_{ik} p_{kj}(t - s) ds.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah memperoleh bentuk diferensial dari bentuk integral: lakukan substitusi u = t - s sehingga batas menjadi 0 sampai t, kalikan kedua ruas dengan e^{q_i t}, turunkan terhadap t memakai aturan Leibniz, lalu bagi kembali dengan e^{q_i t}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk keadaan menyerap a (q_a = 0), suku integral hilang sehingga diperoleh p_{aa}(t) = 1 dan p_{aj}(t) = 0 untuk j != a. Untuk i != a pada dua keadaan (lam, mu), p_{01}(t) = integral_0^t lam e^{-lam s} p_{11}(t-s) ds. Latihan: Periksa bahwa p_{01}(t) = lam/(lam+mu) (1 - e^{-(lam+mu)t}) memenuhi persamaan integral tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian ketunggalan solusi integral melalui iterasi Picard/minimal solution disajikan pada tingkat pengantar tanpa teori ukuran berat.</p>
  <h4>Keterkaitan</h4><p>Mendukung pemahaman mendalam saat membandingkan mundur vs maju di Bab 6.D. Sumber: Norris (1997) §2.8; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor q_i pada koefisien atau menukar sisa waktu t-s dengan s dalam argumen p_{kj}.</p>
  </details>
  <details>
  <summary><h3>D. Syarat keberlakuan dan solusi minimal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan solusi persamaan mundur bersifat unik dan kapan dapat gagal berjumlah satu akibat eksplosi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyatakan syarat cukup berlakunya persamaan mundur secara sah pada ruang keadaan berhingga dan tak berhingga.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk Q stabil dan konservatif, persamaan mundur selalu berlaku pada semua t &gt;= 0</li><li>Definisi solusi minimal non-negatif untuk semigrup yang mungkin meledak</li><li>Kaitan ketunggalan solusi mundur dengan sifat non-eksplosif (jumlah_j p_{ij}(t) = 1)</li><li>Otomatis unik pada semua model berhingga (seperti Buku 30)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap matriks Q stabil dan konservatif, semigrup minimal selalu memenuhi persamaan Kolmogorov mundur P'(t) = Q P(t). Jika Q tidak meledak, solusi ini adalah satu-satunya solusi stokastik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cek kelayakan sebelum menggunakan ODE mundur: (1) pastikan Q stabil (q_i &lt; tak hingga); (2) pastikan Q konservatif (baris berjumlah nol); (3) periksa apakah |S| berhingga atau sup_i q_i &lt; tak hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q3 (|S|=3), karena jumlah keadaan berhingga dan laju maksimal 3,0, solusi P'(t) = Q P(t) dengan P(0) = I pasti ada, unik, dan seluruh barisnya berjumlah tepat 1 untuk semua t &gt;= 0. Latihan: Mengapa pemeriksaan non-eksplosi sangat penting jika model memiliki ruang keadaan S = {0, 1, 2, ...} dengan laju tak terbatas?</p>
  <h4>Batas Cakupan</h4><p>Detail konstruksi Feller untuk batas keluar ruang tak berhingga berada pada jenjang S2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat non-eksplosi (Bab 2.E) dengan keabsahan pemakaian ODE pada seluruh bab aplikasi. Sumber: Norris (1997) §2.8; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan mundur hanya berlaku untuk ruang keadaan berhingga; sesungguhnya ia tetap berlaku pada ruang tak berhingga yang Q-stabil.</p>
  </details>
  <details>
  <summary><h3>E. Persamaan mundur untuk fungsi harapan dan penyerapan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa persamaan mundur unggul dalam menghitung peluang mencapai suatu keadaan tujuan atau rata-rata waktu serap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan struktur mundur untuk menyusun sistem persamaan waktu rata-rata penyerapan.</p>
  <h4>Poin bahasan</h4><ul><li>Keunggulan mundur saat keadaan akhir j atau himpunan serap A ditetapkan tetap</li><li>Persamaan untuk peluang serap u_i = P(mencapai A dari i)</li><li>Persamaan untuk ekspektasi waktu serap m_i = E[T_A | X(0) = i]: Q m = -1</li><li>Hubungan langsung dengan sistem aljabar linear T m = -1</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk himpunan keadaan menyerap A dan komplemen transien C, vektor waktu rata-rata penyerapan m = (m_i : i dalam C) memenuhi sistem linear T m = -1, di mana T adalah blok transien dari Q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menyusun persamaan mundur waktu serap: (1) dari i dalam C, waktu tunggu rata-rata ke lompatan pertama adalah 1/q_i; (2) tuliskan m_i = 1/q_i + jumlah_{k!=i} (q_{ik}/q_i) m_k; (3) kalikan kedua ruas dengan q_i dan susun ulang menjadi jumlah_k q_{ik} m_k = -1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q_abs (0-&gt;1 laju 2, 1-&gt;0 laju 1, 1-&gt;2 laju 3), sistem T m = -1 adalah -2 m_0 + 2 m_1 = -1 dan m_0 - 4 m_1 = -1. Penyelesaiannya memberi m_1 = 0,5 dan m_0 = 1,0. Latihan: Susun dan selesaikan T m = -1 untuk model pelanggan (Aktif, Pasif -&gt; Berhenti).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan distribusi lengkap waktu penyerapan (sebaran phase-type) tidak dibahas mendetail di sini.</p>
  <h4>Keterkaitan</h4><p>Akan dipakai secara penuh untuk menghitung MTTF mesin di Bab 17.D dan rata-rata waktu menuju churn di Bab 18.D. Sumber: Norris (1997) §2.8; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda minus pada ruas kanan persamaan T m = -1 sehingga menghasilkan ekspektasi waktu serap bernilai negatif.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Persamaan Kolmogorov Maju</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan Kolmogorov maju (forward equation) dengan mengondisikan kejadian pada selang akhir [t, t+h], membandingkannya dengan persamaan mundur, serta menurunkan persamaan evolusi distribusi keadaan p'(t) = p(t) Q.</p>
  <details>
  <summary><h3>A. Pengondisian pada selang akhir [t, t+h]</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan beda maju menggunakan dekomposisi Chapman-Kolmogorov di ujung akhir selang waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan persamaan selisih maju p_{ij}(t+h) - p_{ij}(t) dari P(t+h) = P(t) P(h).</p>
  <h4>Poin bahasan</h4><ul><li>Penerapan Chapman-Kolmogorov dengan urutan terbalik: P(t+h) = P(t) P(h)</li><li>Pengurangan P(t): P(t+h) - P(t) = P(t) (P(h) - I)</li><li>Pembagian oleh h dan substitusi laju keluar/masuk di keadaan tujuan j</li><li>Bentuk komponen beda maju dengan indeks penjumlahan k atas keadaan asal sebelum j</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persamaan beda maju bertumpu pada P(t+h) - P(t) = P(t) (P(h) - I), sehingga p_{ij}(t+h) - p_{ij}(t) = jumlah_k p_{ik}(t) (p_{kj}(h) - delta_{kj}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penurunan: (1) kondisikan pada X(t) = k; (2) pisahkan kasus tetap di j (k=j) dari kasus berpindah masuk ke j (k!=j); (3) bagi kedua ruas dengan h; (4) ambil limit h -&gt; 0+.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada dua keadaan (0-&gt;1 laju lam, 1-&gt;0 laju mu) dengan i=0 dan j=0: p_{00}(t+h) = p_{00}(t)(1 - lam h) + p_{01}(t)(mu h) + o(h). Membagi dengan h dan h -&gt; 0+ menghasilkan p'_{00}(t) = -lam p_{00}(t) + mu p_{01}(t). Latihan: Turunkan persamaan diferensial maju untuk p_{01}(t).</p>
  <h4>Batas Cakupan</h4><p>Syarat pertukaran limit dan deret tak berhingga disinggung pada akhir bab dan dirujuk ke literatur Norris (1997).</p>
  <h4>Keterkaitan</h4><p>Pasangan simetris dari penurunan mundur di Bab 5.A. Sumber: Norris (1997) §2.8; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Mencampur parameter laju keluar lam dengan laju masuk mu dalam suku p'_{00}(t), biasanya karena menulis rumus mundur ketika bermaksud maju.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk matriks dan komponen persamaan maju</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan persamaan Kolmogorov maju (juga dikenal sebagai persamaan master atau Fokker-Planck diskret).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan P'(t) = P(t) Q lengkap dengan bentuk komponen per baris i tetap dan syarat awal P(0) = I.</p>
  <h4>Poin bahasan</h4><ul><li>Bentuk matriks: P'(t) = P(t) Q dengan P(0) = I</li><li>Bentuk komponen: p'_{ij}(t) = -p_{ij}(t) q_j + jumlah_{k != j} p_{ik}(t) q_{kj}</li><li>Penafsiran aliran: laju perubahan peluang di j = laju masuk - laju keluar</li><li>Pengelompokan baris tetap i menjadi sistem ODE tertutup</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persamaan diferensial Kolmogorov maju berbentuk P'(t) = P(t) Q dengan syarat awal P(0) = I; secara komponen: p'_{ij}(t) = jumlah_k p_{ik}(t) q_{kj}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menulis sistem maju untuk keadaan awal i tetap: (1) tulis vektor baris ke-i dari P(t); (2) kalikan di sebelah kanan dengan matriks Q; (3) tuliskan syarat awal p_{ij}(0) = delta_{ij}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q3 = [[-2,0; 1,5; 0,5], [1,0; -3,0; 2,0], [0,5; 1,5; -2,0]], persamaan maju untuk baris awal i = 0 adalah: p'_{00} = -2p_{00} + 1,0p_{01} + 0,5p_{02}; p'_{01} = 1,5p_{00} - 3p_{01} + 1,5p_{02}; p'_{02} = 0,5p_{00} + 2,0p_{01} - 2p_{02}. Latihan: Jumlahkan ketiga ruas kanan tersebut untuk memverifikasi hasilnya tepat nol.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan metode solusi umum untuk sistem linear tersebut berada di Bab 7 (eksponensial matriks).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan langsung bagi evolusi distribusi keadaan p'(t) = p(t) Q pada Bab 6.C. Sumber: Norris (1997) §2.8; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan matriks Q di sebelah kiri baris i sehingga melanggar dimensi atau mencampur keadaan awal berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan evolusi sebaran keadaan p'(t) = p(t) Q</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan persamaan maju dari kiri dengan distribusi awal p(0) untuk memperoleh dinamika probabilitas mutlak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan p'(t) = p(t) Q dan memanfaatkannya untuk menemukan syarat keseimbangan stasioner.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi p(t) = p(0) P(t)</li><li>Penurunan p'(t) = p(0) P'(t) = p(0) P(t) Q = p(t) Q</li><li>Bentuk komponen p'_j(t) = jumlah_{k!=j} p_k(t) q_{kj} - p_j(t) q_j</li><li>Peralihan alami ke kondisi stasioner p'(t) = 0 =&gt; pi Q = 0</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Vektor baris sebaran keadaan p(t) memenuhi persamaan diferensial maju p'(t) = p(t) Q dengan syarat awal p(0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) tetapkan kondisi awal p(0); (2) tulis persamaan neraca fluks untuk tiap keadaan j (masuk dikurangi keluar); (3) manfaatkan p_0(t)+p_1(t)+...=1 untuk mereduksi satu persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin dua keadaan (lam=0,04, mu=0,20), ketersediaan A(t) = p_1(t) memenuhi dengan penetapan keadaan 1 = beroperasi (laju gagal lam = 0,04/jam) dan keadaan 0 = rusak (laju pulih mu = 0,20/jam), berlaku A'(t) = 0,20(1 - A(t)) - 0,04 A(t) = 0,20 - 0,24 A(t). Pada kondisi stasioner A'(t) = 0 diperoleh A = 0,20/0,24 = 0,833333. Latihan: Tulis sistem p'(t) = p(t) Q untuk model pelanggan tiga keadaan.</p>
  <h4>Batas Cakupan</h4><p>Uji kekomunikasian dan ketunggalan distribusi stasioner dibahas mendalam pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Merupakan alat yang paling sering dipakai dalam aplikasi praktis (Bab 10, Bab 11, dan Bab 17). Sumber: Norris (1997) §2.8; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menghitung p'(t) dengan Q p(t) (vektor kolom) alih-alih p(t) Q (vektor baris) tanpa mengambil transpos Q^T terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan struktural persamaan maju dan mundur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan sebaiknya memilih persamaan mundur dan kapan memilih persamaan maju dalam pemodelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan persamaan maju dan mundur dari segi urutan perkalian, indeks tetap, interpretasi, dan syarat validitas.</p>
  <h4>Poin bahasan</h4><ul><li>Urutan perkalian: Q P(t) (mundur) lawan P(t) Q (maju)</li><li>Variabel tetap: tujuan j tetap (mundur) lawan asal i tetap (maju)</li><li>Kasus kegunaan alami: waktu serap/hitting time (mundur) lawan sebaran waktu t/stasioner (maju)</li><li>Komutativitas Q P(t) = P(t) Q pada ruang berhingga dan non-eksplosif</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada CTMC berhingga atau non-eksplosif yang Q-stabil, solusi unik P(t) = e^{Qt} memenuhi kedua persamaan Kolmogorov secara serentak: Q P(t) = P'(t) = P(t) Q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan pemilihan metode: (1) bila mencari sebaran keadaan di waktu t dari distribusi awal p(0) atau mencari pi, gunakan persamaan maju; (2) bila mencari peluang atau waktu rata-rata mencapai keadaan target tertentu dari beragam keadaan awal, gunakan persamaan mundur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model pelanggan, untuk mengetahui persentase pelanggan Aktif/Pasif/Berhenti bulan ke-12, gunakan maju p'(t) = p(t) Q. Untuk mengetahui rata-rata bulan menuju Berhenti dari masing-masing status, gunakan mundur T m = -1. Latihan: Jelaskan mengapa untuk ruang keadaan tak berhingga dengan kondisi tertentu, persamaan maju bisa menuntut syarat tambahan dibanding mundur.</p>
  <h4>Batas Cakupan</h4><p>Bukti tandingan Feller mengenai kegagalan persamaan maju pada proses eksplosif hanya dirujuk sebagai batasan teori.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh teori Bab 5 dan Bab 6 sebelum masuk ke teknik penyelesaian eksak (Bab 7). Sumber: Norris (1997) §2.8; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan maju dan mundur menghasilkan fungsi p_{ij}(t) yang berbeda pada sistem dua atau tiga keadaan biasa.</p>
  </details>
  <details>
  <summary><h3>E. Kekekalan jumlah peluang pada solusi persamaan maju</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara aljabar bahwa solusi sistem p'(t) = p(t) Q otomatis mempertahankan jumlah komponen sama dengan satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan d/dt [p(t) 1] = 0 menggunakan sifat konservatif Q 1 = 0.</p>
  <h4>Poin bahasan</h4><ul><li>Perhitungan turunan jumlah total: d/dt (jumlah_j p_j(t)) = p'(t) 1</li><li>Substitusi p'(t) = p(t) Q sehingga diperoleh p(t) (Q 1) = 0</li><li>Konstanta integrasi ditentukan dari syarat awal p(0) 1 = 1</li><li>Uji konsistensi penting untuk mendeteksi salah ketik tanda pada sistem ODE</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika Q konservatif (Q 1 = 0) dan p'(t) = p(t) Q dengan p(0) 1 = 1, maka jumlah seluruh peluang selalu tetap: p(t) 1 = 1 untuk semua t &gt;= 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji mandiri di atas kertas: jumlahkan seluruh ruas kanan persamaan maju yang baru ditulis. Jika tidak saling meniadakan menjadi tepat nol, pasti ada salah tanda atau koefisien yang hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model Q_churn, ruas kanan p'_0 + p'_1 + p'_2 = (-0,25p_0+0,30p_1) + (0,20p_0-0,50p_1) + (0,05p_0+0,20p_1) = 0p_0 + 0p_1 = 0. Latihan: Buktikan juga bahwa untuk setiap baris P'(t) = P(t) Q, berlaku d/dt [P(t) 1] = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan bukti non-negativitas p_j(t) &gt;= 0 yang berasal dari konstruksi probabilistik atau uniformisasi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mempersiapkan verifikasi jawaban pada Bab 7 sampai Bab 9. Sumber: Norris (1997) §2.8; Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemeriksaan jumlah ruas kanan nol sehingga meneruskan kesalahan aljabar ke tahap perhitungan nilai eigen.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Eksponensial Matriks dan Solusi Eksak Sistem Terhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas solusi eksak P(t) = e^{Qt} untuk sistem berkeadaan berhingga menggunakan deret pangkat matriks, diagonalisasi nilai eigen, penanganan nilai eigen kompleks atau berulang, serta teorema Cayley-Hamilton ringkas.</p>
  <details>
  <summary><h3>A. Definisi deret pangkat eksponensial matriks</h3></summary>
  <p><strong>Catatan:</strong> Memperluas fungsi eksponensial skalar menjadi operator matriks P(t) = e^{Qt}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendefinisikan e^{Qt} sebagai deret tak berhingga dan membuktikan konvergensinya untuk setiap matriks Q berhingga.</p>
  <h4>Poin bahasan</h4><ul><li>Deret pangkat e^{Qt} = jumlah_{n=0}^{tak hingga} (t^n / n!) Q^n dengan Q^0 = I</li><li>Batas norma submultiplikatif ||Q^n|| &lt;= ||Q||^n</li><li>Bukti konvergensi mutlak pada setiap t dalam R</li><li>Verifikasi d/dt e^{Qt} = Q e^{Qt} = e^{Qt} Q dan e^{Q 0} = I</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Eksponensial dari matriks persegi Q berukuran d x d didefinisikan oleh deret konvergen mutlak e^{Qt} = I + t Q + (t^2/2!) Q^2 + (t^3/3!) Q^3 + ...</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengecekan sifat semigrup: karena Qt dan Qs selalu saling komutatif (Qt Qs = Qs Qt), berlaku sifat eksponensial e^{Q(s+t)} = e^{Qs} e^{Qt}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada matriks diagonal D = diag(0, -5), diperoleh e^{Dt} = diag(1, e^{-5t}). Pada Q2 = [[-2, 2], [3, -3]], hitung Q2^2 = -5 Q2, sehingga Q2^n = (-5)^{n-1} Q2 untuk n &gt;= 1, dan deret langsung terjumlah menjadi I + (1 - e^{-5t})/5 Q2. Latihan: Buktikan deret eksponensial langsung untuk matriks segitiga kecil Q = [[-1, 1], [0, 0]].</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan untuk perhitungan numerik langsung bila ||Qt|| besar akibat pembatalan angka tanda negatif; gunakan uniformisasi (Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menyatukan persamaan mundur (Bab 5) dan maju (Bab 6) dalam satu rumus solusi tertutup. Sumber: Norris (1997) §2.1 &amp; §2.10; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira e^{A+B} selalu sama dengan e^A e^B; sifat itu hanya berlaku bila A dan B saling komutatif (A B = B A).</p>
  </details>
  <details>
  <summary><h3>B. Diagonalisasi untuk nilai eigen berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan perhitungan e^{Qt} menjadi eksponensial skalar pada basis vektor eigen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung P(t) = V e^{Dt} V^{-1} apabila Q memiliki d nilai eigen yang saling berbeda.</p>
  <h4>Poin bahasan</h4><ul><li>Faktorisasi Q = V D V^{-1} dengan D diagonal memuat nilai eigen lambda_1, ..., lambda_d</li><li>Bukti Q^n = V D^n V^{-1} dan implikasinya e^{Qt} = V e^{Dt} V^{-1}</li><li>Keberadaan nilai eigen wajib lambda_1 = 0 karena Q 1 = 0</li><li>Fakta bahwa seluruh nilai eigen non-nol memiliki bagian riil negatif</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika Q berukuran d x d dapat didiagonalisasi sebagai Q = V D V^{-1} dengan D = diag(lambda_1, ..., lambda_d), maka e^{Qt} = V diag(e^{lambda_1 t}, ..., e^{lambda_d t}) V^{-1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah diagonalisasi: (1) cari nilai eigen dari det(Q - lambda I) = 0; (2) cari vektor eigen kolom V untuk setiap lambda_k; (3) hitung V^{-1}; (4) kalikan V diag(e^{lambda_k t}) V^{-1}; (5) periksa P(0) = I dan jumlah baris sama dengan 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk Q2 = [[-2, 2], [3, -3]], nilai eigennya 0 dan -5 dengan V = [[1, -2], [1, 3]] dan V^{-1} = (1/5)[[3, 2], [-1, 1]]. Perkalian V diag(1, e^{-5t}) V^{-1} memberi p_{00}(t) = 0,6 + 0,4 e^{-5t}. Latihan: Gunakan metode diagonalisasi pada Q_abs = [[-2, 2, 0], [1, -4, 3], [0, 0, 0]] (nilai eigen: 0, -1, -5).</p>
  <h4>Batas Cakupan</h4><p>Jika terdapat nilai eigen berulang yang tidak cukup vektor eigennya, gunakan bentuk Jordan pada Bab 7.D.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode utama untuk sistem dua keadaan (Bab 8) dan tiga keadaan umum (Bab 9). Sumber: Norris (1997) §2.1 &amp; §2.10; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi V dan V^{-1} menjadi V^{-1} e^{Dt} V atau salah menormalisasi vektor eigen tanpa menyesuaikan inversnya.</p>
  </details>
  <details>
  <summary><h3>C. Penanganan nilai eigen kompleks konjugat</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pasangan nilai eigen kompleks menjadi suku osilasi teredam bernilai riil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung e^{Qt} yang murni riil saat Q memiliki pasangan nilai eigen kompleks a +/- b i.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus Euler e^{(a + bi)t} = e^{at} (cos(bt) + i sin(bt))</li><li>Penggabungan suku konjugat kompleks untuk menghilangkan bagian imajiner</li><li>Sifat fisik osilasi teredam pada rantai siklik non-reversibel</li><li>Verifikasi bagian riil a &lt; 0 menjamin redaman menuju distribusi stasioner</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada matriks Q riil, nilai eigen kompleks selalu muncul berpasangan a +/- b i (dengan a &lt; 0). Suku kombinasinya dalam p_{ij}(t) selalu menghasilkan fungsi riil berbentuk e^{at} [c_1 cos(bt) + c_2 sin(bt)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ringkas: (1) pastikan Q memiliki simetri siklus sehingga akar kompleks mudah ditemukan; (2) tulis solusi umum dengan cos(bt) dan sin(bt) dikalikan e^{at}; (3) tentukan koefisien riil dari syarat awal P(0) = I dan P'(0) = Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rantai siklus simetris tiga keadaan Q_cyc (laju r=1), polinomial karakteristiknya adalah -lambda((lambda+1)^2 + (lambda+1) + 1) = 0 yang memberi lambda = 0 dan -3/2 +/- (sqrt(3)/2)i. Didapat p_{00}(t) = 1/3 + (2/3) e^{-1,5t} cos(sqrt(3)t/2). Pada t = 1 nilainya 0,429705. Latihan: Periksa nilai p_{01}(1) dari rumus 1/3 + (2/3)e^{-1,5}cos(sqrt(3)/2 - 2pi/3) = 0,383281.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori eigen kompleks penuh pada sistem mekanika; dibatasi pada kasus CTMC siklik tiga keadaan.</p>
  <h4>Keterkaitan</h4><p>Digunakan secara langsung untuk menyelesaikan kasus siklus di Bab 9.B dan Bab 16.B. Sumber: Norris (1997) §2.1 &amp; §2.10; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai eigen kompleks membuat peluang p_{ij}(t) menjadi bernilai kompleks; sesungguhnya suku imajiner wajib saling meniadakan.</p>
  </details>
  <details>
  <summary><h3>D. Nilai eigen berulang dan bentuk Jordan ringkas</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus matriks Q yang tidak dapat didiagonalisasi (defective matrix).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung e^{Jt} untuk blok Jordan ukuran 2 x 2 dan mengenali munculnya faktor t e^{lambda t}.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan multiplisitas aljabar dan multiplisitas geometri</li><li>Rumus eksponensial blok Jordan 2 x 2: [[e^{at}, t e^{at}], [0, e^{at}]]</li><li>Cara cepat dekomposisi Q = a I + N dengan N nilpoten</li><li>Pengenalan pola polinomial-eksponensial (c_0 + c_1 t) e^{at} pada p_{ij}(t)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika Q memiliki blok Jordan J = [[a, 1], [0, a]] (dengan a &lt; 0), maka karena aI dan N = [[0, 1], [0, 0]] komutatif dan N^2 = 0, berlaku e^{Jt} = e^{at} (I + t N) = [[e^{at}, t e^{at}], [0, e^{at}]].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) periksa apakah matriks Q kekurangan vektor eigen untuk suatu nilai eigen berulang a; (2) bentuk vektor eigen tergeneralisasi (Q - aI) v_2 = v_1; (3) susun P(t) = V e^{Jt} V^{-1} dan uji P(0) = I serta P'(0) = Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rantai searah tiga keadaan 0 -&gt; 1 (laju 1) -&gt; 2 (laju 1) dengan 2 menyerap, Q = [[-1, 1, 0], [0, -1, 1], [0, 0, 0]]. Nilai eigen -1 berulang dua kali dan menghasilkan p_{01}(t) = t e^{-t}, p_{00}(t) = e^{-t}, p_{02}(t) = 1 - (1+t) e^{-t}. Latihan: Verifikasi bahwa p_{00} + p_{01} + p_{02} = 1 dan turunan p'_{01} = p_{00} - p_{01}.</p>
  <h4>Batas Cakupan</h4><p>Kasus blok Jordan ukuran 3 x 3 atau lebih besar tidak dikembangkan penuh; cukup sebagai rujukan aljabar linear lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup celah teoretis sebelum masuk ke aplikasi khusus Cayley-Hamilton (Bab 7.E). Sumber: Norris (1997) §2.1 &amp; §2.10; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan rumus V e^{Dt} V^{-1} ketika matriks Q defective sehingga matriks V tidak memiliki invers.</p>
  </details>
  <details>
  <summary><h3>E. Teorema Cayley-Hamilton dan polinomial minimal</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan jalan pintas aljabar untuk menulis e^{Qt} sebagai kombinasi linear I, Q, ..., Q^{d-1}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan teorema Cayley-Hamilton untuk menghitung e^{Qt} tanpa harus mencari invers matriks vektor eigen V^{-1}.</p>
  <h4>Poin bahasan</h4><ul><li>Pernyataan teorema Cayley-Hamilton: setiap matriks memenuhi persamaan karakteristiknya</li><li>Representasi e^{Qt} = alpha_0(t) I + alpha_1(t) Q + ... + alpha_{d-1}(t) Q^{d-1}</li><li>Penentuan koefisien skalar alpha_k(t) dari evaluasi pada nilai eigen lambda_1, ..., lambda_d</li><li>Contoh cepat untuk matriks 2 x 2 (rumus Putzer / Sylvester)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Menurut teorema Cayley-Hamilton, terdapat fungsi skalar alpha_0(t), ..., alpha_{d-1}(t) sehingga e^{Qt} = jumlah_{k=0}^{d-1} alpha_k(t) Q^k. Jika nilai eigen berbeda, koefisien diperoleh dari e^{lambda_j t} = jumlah_k alpha_k(t) lambda_j^k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur untuk 2 x 2 dengan nilai eigen 0 dan -s: (1) tulis e^{Qt} = alpha_0(t) I + alpha_1(t) Q; (2) substitusi lambda=0 memberi alpha_0(t) = 1; (3) substitusi lambda=-s memberi e^{-st} = 1 - s alpha_1(t) sehingga alpha_1(t) = (1 - e^{-st})/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk Q2 = [[-2, 2], [3, -3]] dengan s = 5, langsung diperoleh P(t) = I + ((1 - e^{-5t})/5) Q2 tanpa mencari vektor eigen maupun V^{-1}. Latihan: Gunakan metode Cayley-Hamilton untuk memperoleh rumus tertutup e^{Q3 t} dengan nilai eigen 0, -2,5, dan -4,5.</p>
  <h4>Batas Cakupan</h4><p>Pada nilai eigen berulang, diperlukan turunan persamaan skalar terhadap lambda; dibatasi pada contoh 2 x 2 dan 3 x 3.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat verifikasi alternatif yang sangat cepat bagi Bab 8 dan Bab 9. Sumber: Norris (1997) §2.1 &amp; §2.10; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menulis terlalu sedikit suku pada ekspansi e^{Qt} (misalnya hanya I + alpha_1 Q untuk matriks 3 x 3 dengan tiga nilai eigen berbeda).</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Solusi Analitik Sistem Dua Keadaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tuntas model CTMC dua keadaan (bolak-balik dengan laju lambda dan mu) melalui persamaan Kolmogorov maju dan mundur, konstanta waktu relaksasi, kasus simetris, serta verifikasi batas asimtotik.</p>
  <details>
  <summary><h3>A. Penyusunan model dua keadaan bolak-balik</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan matriks Q, graf berarah, dan makna fisis kedua parameter laju pada ruang keadaan {0, 1}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun model CTMC dua keadaan beserta syarat awal dan sistem ODE maju maupun mundur.</p>
  <h4>Poin bahasan</h4><ul><li>Ruang keadaan S = {0, 1} dengan laju 0 -&gt; 1 sebesar lambda &gt;= 0 dan 1 -&gt; 0 sebesar mu &gt;= 0</li><li>Matriks Q = [[-lambda, lambda], [mu, -mu]]</li><li>Persamaan Kolmogorov mundur dan maju dalam bentuk skalar</li><li>Makna asumsi lambda + mu &gt; 0 agar sistem tidak beku</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem dua keadaan S = {0, 1}, generatornya adalah Q = [[-lambda, lambda], [mu, -mu]] dengan lambda &gt;= 0 dan mu &gt;= 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemodelan: (1) tetapkan arti konkret keadaan 0 dan 1; (2) periksa satuan lambda dan mu agar sama; (3) tulis persamaan p'_{00}(t) = -lambda p_{00}(t) + mu p_{01}(t) dengan memanfaatkan p_{01}(t) = 1 - p_{00}(t).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan lambda = 2/jam (0 -&gt; 1) dan mu = 3/jam (1 -&gt; 0), diperoleh Q = [[-2, 2], [3, -3]]. Menggunakan p_{01} = 1 - p_{00}, persamaan tereduksi menjadi p'_{00}(t) = 3 - 5 p_{00}(t). Latihan: Reduksi persamaan p'_{11}(t) menjadi ODE skalar orde satu tunggal.</p>
  <h4>Batas Cakupan</h4><p>Kasus laju salah satu nol (penyerapan) dibahas khusus sebagai latihan pada Bab 15.D.</p>
  <h4>Keterkaitan</h4><p>Landasan langsung bagi penurunan rumus tertutup pada Bab 8.B. Sumber: Ross (2023) §6.4; Norris (1997) §2.8; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menukar arti lambda dan mu antara transisi 0 -&gt; 1 dan 1 -&gt; 0 sehingga hasil stasioner terbalik.</p>
  </details>
  <details>
  <summary><h3>B. Penyelesaian eksplisit melalui faktor integrasi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup p_{00}(t), p_{01}(t), p_{10}(t), dan p_{11}(t) dari persamaan diferensial orde satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan keempat entri matriks P(t) dua keadaan secara lengkap menggunakan faktor integrasi e^{(lambda+mu)t}.</p>
  <h4>Poin bahasan</h4><ul><li>Bentuk standar p'_{00}(t) + (lambda + mu) p_{00}(t) = mu</li><li>Perkalian faktor integrasi e^{(lambda+mu)t} dan integrasi pada [0, t]</li><li>Rumus tertutup p_{00}(t) = mu/(lambda+mu) + (lambda/(lambda+mu)) e^{-(lambda+mu)t}</li><li>Penurunan ketiga entri lainnya dari kekekalan baris dan simetri indeks</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk lambda + mu &gt; 0, matriks transisi dua keadaan adalah: p_{00}(t) = mu/s + (lambda/s) e^{-st}, p_{01}(t) = lambda/s - (lambda/s) e^{-st}, p_{10}(t) = mu/s - (mu/s) e^{-st}, dan p_{11}(t) = lambda/s + (mu/s) e^{-st}, dengan s = lambda + mu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) tulis p'_{00} + s p_{00} = mu; (2) kalikan e^{st} menjadi d/dt[e^{st} p_{00}] = mu e^{st}; (3) integralkan 0 sampai t dengan p_{00}(0)=1; (4) bagi kembali dengan e^{st}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk lambda=2 dan mu=3 (s=5), diperoleh p_{00}(t) = 0,6 + 0,4 e^{-5t}. Pada t = 0,1: 0,842612; t = 0,2: 0,747152; t = 0,5: 0,632834; t = 1,0: 0,602695. Latihan: Turunkan p_{11}(t) dari langkah awal faktor integrasi dengan syarat awal p_{11}(0) = 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik transformasi Laplace (dapat dipakai sebagai verifikasi mandiri).</p>
  <h4>Keterkaitan</h4><p>Akan digunakan ulang pada model mesin beroperasi-rusak (Bab 17.A). Sumber: Ross (2023) §6.4; Norris (1997) §2.8; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Lupa memakai syarat awal p_{00}(0) = 1 ketika menentukan konstanta integrasi sehingga menghasilkan nilai salah di t = 0.</p>
  </details>
  <details>
  <summary><h3>C. Konstanta waktu relaksasi dan laju konvergensi</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan besaran tau = 1/(lambda + mu) sebagai ukuran kecepatan sistem melupakan keadaan awalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung waktu mencapai fraksi pendekatan tertentu (misalnya 95% atau 99%) menuju keseimbangan stasioner.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi selisih transien |p_{00}(t) - pi_0| = (lambda/(lambda+mu)) e^{-(lambda+mu)t}</li><li>Definisi konstanta waktu relaksasi tau = 1 / (lambda + mu)</li><li>Waktu paruh t_{1/2} = ln(2) / (lambda + mu) dan waktu 95% t_{95%} = -ln(0,05)/(lambda+mu)</li><li>Efek memperbesar kedua laju terhadap kecepatan peluruhan memori awal</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu relaksasi sistem dua keadaan adalah tau = 1/(lambda+mu). Waktu t_c untuk meredam selisih awal menjadi fraksi (1 - c) adalah t_c = -ln(1 - c) / (lambda + mu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: (1) hitung jumlah laju s = lambda + mu; (2) untuk redaman 95% (sisa 5%), hitung t_{95%} = ln(20)/s = 2,995732/s; (3) untuk redaman 99%, hitung t_{99%} = ln(100)/s = 4,605170/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lambda=2, mu=3 (s=5/jam), tau = 0,2 jam dan t_{95%} = 2,995732 / 5 = 0,599146 jam (sekitar 36 menit). Pada t = 1,0 jam, selisih |p_{00}(1) - 0,6| tinggal 0,002695. Latihan: Hitung t_{95%} untuk mesin dengan lambda=0,04/jam dan mu=0,20/jam.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku eksak pada sistem dua keadaan; pada sistem berdimensi lebih tinggi laju asimtotik ditentukan oleh celah spektral (nilai eigen non-nol terbesar).</p>
  <h4>Keterkaitan</h4><p>Menjembatani solusi sementara (Bab 8.B) menuju analisis keseimbangan jangka panjang (Bab 11). Sumber: Ross (2023) §6.4; Norris (1997) §2.8; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menghitung waktu relaksasi dari 1/lambda atau 1/mu saja; padahal yang menentukan kecepatan peluruhan adalah jumlah keduanya lambda + mu.</p>
  </details>
  <details>
  <summary><h3>D. Kasus simetris lambda = mu (saklar biner acak)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan model dua keadaan menjadi saklar telegraf simetris dan membandingkannya dengan proses Poisson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis kasus lambda = mu termasuk sifat simetri matriks P(t) dan peluang paritas lompatan Poisson.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus p_{00}(t) = p_{11}(t) = (1 + e^{-2 lambda t}) / 2</li><li>Rumus p_{01}(t) = p_{10}(t) = (1 - e^{-2 lambda t}) / 2</li><li>Interpretasi lewat paritas jumlah kejadian proses Poisson N(t) ~ Poisson(lambda t)</li><li>Bukti P(N(t) genap) = (1 + e^{-2 lambda t}) / 2</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Saat lambda = mu, peluang tetap di keadaan awal sama dengan peluang banyaknya lompatan Poisson(lambda t) bernilai genap: p_{00}(t) = (1 + e^{-2 lambda t})/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi lewat deret: jumlah_{k genap} e^{-lambda t} (lambda t)^k / k! = e^{-lambda t} cosh(lambda t) = (1 + e^{-2 lambda t})/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk lambda = mu = 1/jam, pada t = 0,5 diperoleh p_{00}(0,5) = 0,5 + 0,5 e^{-1} = 0,683940 dan p_{01}(0,5) = 0,316060. Pada t = 1,0 diperoleh p_{00}(1,0) = 0,567668 dan p_{01}(1,0) = 0,432332. Latihan: Buktikan p_{00}(t) &gt; 0,5 untuk semua t berhingga.</p>
  <h4>Batas Cakupan</h4><p>Kaitan langsung dengan proses Poisson hanya digunakan sebagai verifikasi alternatif (sifat umum proses Poisson berada di Buku 26).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi bagi sistem tiga keadaan simetris pada Bab 9.B. Sumber: Ross (2023) §6.4; Norris (1997) §2.8; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 2 di eksponen sehingga menulis (1 + e^{-lambda t})/2 alih-alih (1 + e^{-2 lambda t})/2.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi batas t -&gt; 0 dan t -&gt; tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist pemeriksaan wajib terhadap setiap solusi analitik sistem dua keadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguji kebenaran rumus P(t) dua keadaan melalui lima uji batas dan diferensial.</p>
  <h4>Poin bahasan</h4><ul><li>Uji 1 (syarat awal): substitusi t = 0 harus menghasilkan I</li><li>Uji 2 (jumlah baris): p_{i0}(t) + p_{i1}(t) = 1 untuk semua t</li><li>Uji 3 (turunan di nol): P'(0+) = Q</li><li>Uji 4 (batas asimtotik): lim_{t-&gt;tak hingga} P(t) = [[pi_0, pi_1], [pi_0, pi_1]]</li><li>Uji 5 (persamaan Kolmogorov): substitusi balik ke P'(t) = Q P(t) dan P(t) Q</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lima syarat wajib menjamin solusi bebas dari galat aljabar: P(0)=I, P(t)1=1, P'(0)=Q, lim P(t) berbaris identik (bila lambda, mu &gt; 0), dan P'(t) = QP(t) = P(t)Q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan kelima uji berurutan setiap selesai menurunkan rumus tertutup dua keadaan; bila satu uji gagal, hentikan dan periksa kembali faktor integrasi atau tanda eksponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada p_{00}(t) = 0,6 + 0,4 e^{-5t}: (1) t=0 -&gt; 1; (2) 0,6+0,4=1; (3) turunan di 0 adalah -2 = q_{00}; (4) t-&gt;tak hingga -&gt; 0,6; (5) p'_{00} = -2 e^{-5t} dan -2p_{00}+3p_{10} = -2(0,6+0,4e^{-5t})+3(0,4-0,4e^{-5t}) = -2 e^{-5t}. Latihan: Lakukan kelima uji pada solusi kasus simetris Bab 8.D.</p>
  <h4>Batas Cakupan</h4><p>Berlaku langsung untuk sistem dua keadaan; adaptasi untuk tiga keadaan diterapkan pada Bab 9.F.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 sebelum beralih ke sistem tiga keadaan (Bab 9). Sumber: Ross (2023) §6.4; Norris (1997) §2.8; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek batas t = 0 dan t -&gt; tak hingga tanpa memeriksa turunan di 0, sehingga kesalahan faktor skala waktu s tidak tertangkap.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Solusi Analitik Sistem Tiga Keadaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas penyelesaian eksak Kolmogorov ke ruang keadaan S = {0, 1, 2}, mencakup penyusunan polinomial karakteristik derajat tiga, siklus simetris, dekomposisi eigen sistem tak reversibel, serta pemeriksaan konsistensi matriks P(t).</p>
  <details>
  <summary><h3>A. Klasifikasi topologi graf tiga keadaan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan struktur graf tiga keadaan: rantai linear, siklus berarah, lengkap, dan menyerap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali jenis topologi graf tiga keadaan dan memprediksi apakah solusi mengandung suku osilasi atau batas menyerap.</p>
  <h4>Poin bahasan</h4><ul><li>Rantai linear 0 &lt;-&gt; 1 &lt;-&gt; 2 (reversibel, nilai eigen selalu riil)</li><li>Siklus berarah 0 -&gt; 1 -&gt; 2 -&gt; 0 (non-reversibel, dapat menghasilkan nilai eigen kompleks)</li><li>Graf lengkap tiga keadaan (irreducible, hingga dua eigen non-nol)</li><li>Struktur dengan satu keadaan menyerap (satu baris nol, blok 2 x 2 transien)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks Q berukuran 3 x 3 selalu memiliki lambda_1 = 0 sebagai salah satu nilai eigennya, sehingga masalah karakteristik derajat tiga selalu dapat difaktorkan menjadi lambda kali persamaan kuadrat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah awal analisis: (1) gambar graf berarahnya; (2) periksa apakah graf bersifat menyerap; (3) jika irreducible dan berupa rantai linear, pastikan seluruh akar riil; (4) jika memiliki siklus berarah kuat, bersiap menghadapi diskriminan kuadrat negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Q3 = [[-2,0; 1,5; 0,5], [1,0; -3,0; 2,0], [0,5; 1,5; -2,0]] bertopologi graf lengkap non-reversibel. Sebaliknya Q_cyc = [[-1, 1, 0], [0, -1, 1], [1, 0, -1]] bertopologi siklus murni. Latihan: Tentukan jenis topologi dan jumlah maksimum nilai eigen non-nol untuk model pelanggan tiga status.</p>
  <h4>Batas Cakupan</h4><p>Analisis sistem empat keadaan atau lebih dikerjakan secara numerik menggunakan uniformisasi (Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan pemilihan metode aljabar untuk Bab 9.B hingga 9.F. Sumber: Norris (1997) §2.8 &amp; §2.10; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Langsung memecahkan kubik umum dengan rumus Cardano tanpa memfaktorkan akar lambda = 0 terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Solusi tertutup siklus simetris tiga keadaan</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan sistem siklus murni 0 -&gt; 1 -&gt; 2 -&gt; 0 dengan laju seragam r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan matriks P(t) lengkap bagi siklus simetris tiga keadaan menggunakan akar satuan kubik.</p>
  <h4>Poin bahasan</h4><ul><li>Matriks Q_cyc = r [[-1, 1, 0], [0, -1, 1], [1, 0, -1]]</li><li>Persamaan karakteristik -lambda(lambda^2 + 3 r lambda + 3 r^2) = 0</li><li>Akar kompleks -3r/2 +/- i (sqrt(3)/2) r</li><li>Rumus tertutup simetris siklik untuk p_{00}(t), p_{01}(t), p_{02}(t)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk siklus simetris laju r, p_{00}(t) = 1/3 + (2/3) e^{-3rt/2} cos(sqrt(3)rt/2), p_{01}(t) = 1/3 + (2/3) e^{-3rt/2} cos(sqrt(3)rt/2 - 2pi/3), dan p_{02}(t) = 1/3 + (2/3) e^{-3rt/2} cos(sqrt(3)rt/2 + 2pi/3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Baris 1 dan baris 2 matriks P(t) diperoleh dengan menggeser baris 0 secara siklik ke kanan sebanyak satu dan dua posisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk r = 1 dan t = 1, diperoleh baris 0: p_{00}(1) = 0,429705, p_{01}(1) = 0,383281, p_{02}(1) = 0,187015 (jumlah = 1,000001 akibat pembulatan). Perhatikan bahwa p_{01}(1) &gt; p_{02}(1) mencerminkan arah siklus 0 -&gt; 1 -&gt; 2. Latihan: Periksa nilai P(0) dan hitung P(2) secara numerik.</p>
  <h4>Batas Cakupan</h4><p>Kasus siklus dengan laju berbeda (r_0 != r_1 != r_2) memerlukan evaluasi akar kuadrat diskriminan secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Memberikan contoh konkret munculnya gelombang teredam pada CTMC (berkaitan dengan Bab 7.C). Sumber: Norris (1997) §2.8 &amp; §2.10; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap siklus simetris 0-&gt;1-&gt;2-&gt;0 memenuhi keseimbangan terperinci; padahal fluks bersih selalu mengalir searah jarum jam.</p>
  </details>
  <details>
  <summary><h3>C. Faktorisasi polinomial karakteristik derajat tiga</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kuadrat untuk dua nilai eigen non-nol menggunakan jejak (trace) dan kofaktor utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan lambda_2 dan lambda_3 dari sembarang matriks Q berukuran 3 x 3 tanpa ekspansi determinan panjang.</p>
  <h4>Poin bahasan</h4><ul><li>Jejak matriks: tr(Q) = lambda_1 + lambda_2 + lambda_3 = lambda_2 + lambda_3</li><li>Jumlah minor utama 2 x 2: M_2 = lambda_1 lambda_2 + lambda_1 lambda_3 + lambda_2 lambda_3 = lambda_2 lambda_3</li><li>Persamaan kuadrat tereduksi: lambda^2 - tr(Q) lambda + M_2 = 0</li><li>Uji diskriminan Delta = (tr(Q))^2 - 4 M_2</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap Q berukuran 3 x 3, dua nilai eigen non-nol memenuhi lambda^2 - tr(Q) lambda + M_2 = 0, dengan tr(Q) = q_{00}+q_{11}+q_{22} dan M_2 jumlah ketiga determinan submatriks utama 2 x 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung cepat: (1) hitung tr(Q); (2) hitung tiga minor 2 x 2 (hapus baris-kolom 2, lalu 1, lalu 0) dan jumlahkan menjadi M_2; (3) selesaikan kuadrat dengan rumus abc; (4) periksa apakah kedua akar berbagian riil negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q3 = [[-2,0; 1,5; 0,5], [1,0; -3,0; 2,0], [0,5; 1,5; -2,0]], tr(Q3) = -2-3-2 = -7,0. Minor utama: (6-1,5) + (4-0,25) + (6-3) = 4,5 + 3,75 + 3,0 = 11,25. Persamaan kuadrat: lambda^2 + 7 lambda + 11,25 = 0 =&gt; (lambda + 2,5)(lambda + 4,5) = 0, sehingga nilai eigennya 0, -2,5, dan -4,5. Latihan: Cari nilai eigen dari Q_rel = [[-0,5; 0,5; 0], [0,1; -0,6; 0,5], [0; 0,2; -0,2]].</p>
  <h4>Batas Cakupan</h4><p>Metode trace dan M_2 hanya memberikan dua persamaan untuk tepat dua nilai eigen non-nol pada ukuran 3 x 3.</p>
  <h4>Keterkaitan</h4><p>Mempersingkat pengerjaan diagonalisasi untuk Bab 9.D dan Bab 9.E. Sumber: Norris (1997) §2.8 &amp; §2.10; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda koefisien tengah sehingga menulis lambda^2 + tr(Q) lambda + M_2 = 0 dan memperoleh nilai eigen positif.</p>
  </details>
  <details>
  <summary><h3>D. Dekomposisi spektral sistem tiga keadaan tak reversibel</h3></summary>
  <p><strong>Catatan:</strong> Membangun matriks P(t) lengkap dari tiga nilai eigen riil yang berbeda pada contoh umum Q3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun ekspresi matriks P(t) = E_0 + e^{lambda_2 t} E_2 + e^{lambda_3 t} E_3 menggunakan proyektor spektral.</p>
  <h4>Poin bahasan</h4><ul><li>Konsep proyektor spektral E_k = v_k w_k^T (dengan w_k^T v_k = 1)</li><li>Proyektor stasioner E_0 = 1 pi (semua baris identik berisi pi)</li><li>Sifat kelengkapan E_0 + E_2 + E_3 = I dan ortogonalitas E_j E_k = 0 (j != k)</li><li>Evaluasi numerik P3(t) pada t = 0,5</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika Q berukuran 3 x 3 memiliki nilai eigen berbeda 0, lambda_2, lambda_3, maka P(t) = E_0 + e^{lambda_2 t} E_2 + e^{lambda_3 t} E_3, dengan E_0 = 1 pi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung cepat proyektor dari Cayley-Hamilton (Lagrange): E_k = prod_{m != k} (Q - lambda_m I) / (lambda_k - lambda_m). Cara ini tidak memerlukan invers matriks V^{-1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q3 (lambda = 0, -2,5, -4,5), diperoleh distribusi stasioner pi = (4/15; 1/3; 2/5) = (0,266667; 0,333333; 0,400000). Evaluasi numerik P3(0,5) menghasilkan baris 0: (0,461678; 0,298200; 0,240122), baris 1: (0,220450; 0,403599; 0,375951), baris 2: (0,175173; 0,298200; 0,526626). Latihan: Verifikasi bahwa jumlah tiap baris P3(0,5) tepat sama dengan 1.</p>
  <h4>Batas Cakupan</h4><p>Proyektor Lagrange berlaku hanya jika seluruh nilai eigen berbeda.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur eksak saat membandingkan hasil deret uniformisasi di Bab 12.D. Sumber: Norris (1997) §2.8 &amp; §2.10; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi hasil kali matriks dengan penyebut (lambda_k - lambda_m) ketika memakai rumus interpolasi Lagrange.</p>
  </details>
  <details>
  <summary><h3>E. Sistem tiga keadaan dengan satu keadaan menyerap</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kasus khusus Q berukuran 3 x 3 yang memiliki satu baris nol (seperti model berhenti/churn).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan struktur blok untuk menyelesaikan blok transien 2 x 2 terlebih dahulu lalu memperoleh kolom penyerapan.</p>
  <h4>Poin bahasan</h4><ul><li>Partisi P(t) = [[e^{Tt}, (I - e^{Tt}) 1], [0, 1]]</li><li>Reduksi masalah 3 x 3 menjadi matriks 2 x 2 saja (submatriks T)</li><li>Perhitungan peluang sudah diserap pada waktu t: p_{i2}(t) = 1 - p_{i0}(t) - p_{i1}(t)</li><li>Verifikasi lim_{t-&gt;tak hingga} p_{i2}(t) = 1</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika keadaan 2 menyerap dan blok transien T berukuran 2 x 2 dapat dibalik, maka P(t) = [[e^{Tt}, (I - e^{Tt}) 1], [0, 1]].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) ekstrak blok 2 x 2 T; (2) cari dua nilai eigen negatif dari T; (3) hitung e^{Tt} dengan rumus 2 x 2; (4) isi kolom terakhir dengan 1 minus jumlah dua entri pertama pada masing-masing baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q_abs = [[-2, 2, 0], [1, -4, 3], [0, 0, 0]], submatriks T = [[-2, 2], [1, -4]] memiliki akar -3 +/- sqrt(3) (sekitar -1,2679 dan -4,7321). Pada t = 0,5 diperoleh baris 0: (0,438209; 0,252086; 0,309705) dan baris 1: (0,126043; 0,186123; 0,687834). Latihan: Hitung peluang sistem sudah terserap di keadaan 2 dari keadaan 0 pada t = 0,5.</p>
  <h4>Batas Cakupan</h4><p>Jika ada dua keadaan menyerap, kolom tujuan dibagi sesuai vektor laju t_1 dan t_2 lewat -T^{-1} t_a.</p>
  <h4>Keterkaitan</h4><p>Diterapkan secara penuh pada latihan Bab 16.A dan model pelanggan di Bab 18.C. Sumber: Norris (1997) §2.8 &amp; §2.10; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung invers Q penuh untuk mencari distribusi stasioner sistem menyerap; Q selalu singular.</p>
  </details>
  <details>
  <summary><h3>F. Uji validitas numerik dan jumlah baris P(t)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan protokol audit mandiri untuk memastikan seluruh 9 entri matriks P(t) bebas dari galat pembulatan atau tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memeriksa ketepatan 9 entri P(t) menggunakan lima pemeriksaan independen.</p>
  <h4>Poin bahasan</h4><ul><li>Pengecekan rentang 0 &lt;= p_{ij}(t) &lt;= 1 di sembilan sel</li><li>Pengecekan jumlah baris sama dengan 1 hingga presisi 6 desimal</li><li>Pengecekan sifat semigrup P(t/2) P(t/2) = P(t)</li><li>Pengecekan jejak matriks: tr(P(t)) = 1 + e^{lambda_2 t} + e^{lambda_3 t}</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Uji jejak (trace) memanfaatkan invariansi spektral: untuk setiap matriks P(t) berukuran 3 x 3, jumlah entri diagonalnya wajib sama dengan jumlah eksponensial nilai eigen Q, yaitu tr(P(t)) = 1 + e^{lambda_2 t} + e^{lambda_3 t}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan audit: (1) pastikan non-negatif; (2) periksa jumlah tiga baris; (3) hitung jejak p_{00}(t) + p_{11}(t) + p_{22}(t) dan cocokkan dengan 1 + e^{lambda_2 t} + e^{lambda_3 t}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q3 dengan lambda = 0, -2,5, -4,5 dan t = 0,5: 1 + e^{-1,25} + e^{-2,25} = 1 + 0,286505 + 0,105399 = 1,391904. Sementara jumlah diagonal P3(0,5) = 0,461678 + 0,403599 + 0,526626 = 1,391903 (cocok hingga 10^{-6}). Latihan: Lakukan uji jejak untuk P_cyc(1,0) di Bab 9.B.</p>
  <h4>Batas Cakupan</h4><p>Uji jejak sangat efektif tetapi tidak mendeteksi salah tukar dua entri luar diagonal yang saling simetris; tetap kombinasikan dengan uji jumlah baris.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan memberi standar kontrol kualitas bagi Bab 12 dan Bab 16. Sumber: Norris (1997) §2.8 &amp; §2.10; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Hanya memverifikasi baris pertama P(t) karena menganggap baris kedua dan ketiga otomatis benar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Sebaran Keadaan pada Waktu t dan Peluang Kunjungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengolah matriks P(t) menjadi besaran operasional: distribusi sesaat p(t), waktu tinggal total yang diharapkan (occupation time), matriks potensial berhingga, peluang kunjungan, dan rata-rata waktu tempuh pertama (hitting time).</p>
  <details>
  <summary><h3>A. Evolusi distribusi keadaan p(t) = p(0) P(t)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang tak bersyarat berada di setiap keadaan pada titik waktu t ketika keadaan awal bersifat acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung p(t) dari distribusi awal p(0) dan menafsirkan pergeseran proporsi populasi dari waktu ke waktu.</p>
  <h4>Poin bahasan</h4><ul><li>Perkalian vektor baris p(0) dengan matriks P(t)</li><li>Interpretasi kohor / populasi: fraksi unit yang berada di keadaan j pada saat t</li><li>Perbedaan peluang bersyarat p_{ij}(t) dengan peluang tak bersyarat p_j(t)</li><li>Pengecekan jumlah_j p_j(t) = 1</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bila distribusi awal adalah vektor baris p(0), maka distribusi keadaan pada waktu t diberikan oleh p_j(t) = jumlah_i p_i(0) p_{ij}(t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) pastikan p(0) ditulis sebagai vektor baris berjumlah 1; (2) kalikan tiap kolom j dari P(t) dengan p(0) secara dot product; (3) interpretasikan hasil sebagai peluang atau proporsi populasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model pelanggan (Aktif=0, Pasif=1, Berhenti=2) dengan p(0) = (0,70; 0,30; 0,00), pada bulan ke-3 diperoleh p(3) = (0,502249; 0,244011; 0,253740), dan pada bulan ke-12 diperoleh p(12) = (0,202633; 0,101296; 0,696071). Artinya hampir 70% pelanggan awal sudah berhenti dalam setahun. Latihan: Hitung p(3) jika seluruh pelanggan awal berstatus Aktif, yakni p(0) = (1; 0; 0).</p>
  <h4>Batas Cakupan</h4><p>Analisis tren jangka sangat panjang (t -&gt; tak hingga) dibahas lengkap di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Merupakan jembatan langsung antara kalkulus P(t) dan pelaporan bisnis/keandalan. Sumber: Norris (1997) §3.3 &amp; §3.4; Durrett (2016) §4.3.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan elemen diagonal p_{ii}(t) untuk menaksir proporsi populasi, padahal perpindahan antar keadaan saling berkontribusi.</p>
  </details>
  <details>
  <summary><h3>B. Total waktu tinggal yang diharapkan (occupation time)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ekspektasi akumulasi durasi sistem berada di suatu keadaan j sepanjang selang [0, t].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung matriks waktu tinggal M(t) = integral_0^t P(s) ds menggunakan peubah indikator dan teorema Fubini.</p>
  <h4>Poin bahasan</h4><ul><li>Peubah indikator I_{X(s) = j} dan representasi L_j(t) = integral_0^t I_{X(s)=j} ds</li><li>Ekspektasi bersyarat m_{ij}(t) = E[L_j(t) | X(0)=i] = integral_0^t p_{ij}(s) ds</li><li>Sifat kekekalan: jumlah_j m_{ij}(t) = t untuk setiap baris i</li><li>Penerapan pada biaya operasional atau downtime kumulatif hingga waktu t</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ekspektasi total waktu yang dihabiskan sistem di keadaan j selama [0, t] jika dimulai dari keadaan i diberikan oleh m_{ij}(t) = integral_0^t p_{ij}(s) ds.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung untuk sistem dua keadaan: integralkan suku konstan pi_j menjadi pi_j t dan suku eksponensial c e^{-st} menjadi (c/s)(1 - e^{-st}). Periksa bahwa m_{i0}(t) + m_{i1}(t) tepat sama dengan t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin dua keadaan (lam=0,04, mu=0,20, s=0,24) yang mulai beroperasi (keadaan 1), p_{11}(t) = 0,833333 + 0,166667 e^{-0,24t}. Integral dari 0 ke 24 jam memberi waktu operasi yang diharapkan = 0,833333(24) + (0,166667/0,24)(1 - e^{-5,76}) = 20,0000 + 0,6922 = 20,6922 jam, dan downtime 3,3078 jam. Latihan: Hitung ekspektasi waktu berhenti mesin dalam 10 jam pertama bila mesin awalnya rusak.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan integral numerik untuk matriks ukuran besar tidak dikembangkan penuh; cukup untuk sistem analitik kecil.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menilai kerugian akibat henti produksi di Bab 17.E. Sumber: Norris (1997) §3.3 &amp; §3.4; Durrett (2016) §4.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi suku eksponensial dengan s saat mengintegralkan e^{-st}, atau salah memeriksa jumlah baris (harus t, bukan 1).</p>
  </details>
  <details>
  <summary><h3>C. Matriks potensial pada sistem menyerap</h3></summary>
  <p><strong>Catatan:</strong> Memperluas waktu tinggal dari selang berhingga [0, t] menjadi [0, tak hingga) pada keadaan transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung matriks potensial U = -T^{-1} dan menafsirkan setiap entrinya sebagai rata-rata total waktu di keadaan transien j.</p>
  <h4>Poin bahasan</h4><ul><li>Konvergensi integral_0^{tak hingga} e^{Ts} ds = -T^{-1} karena seluruh nilai eigen T negatif</li><li>Entri u_{ij} = rata-rata total waktu di keadaan transien j sebelum terserap, mulai dari i</li><li>Hubungan jumlah baris U dengan waktu rata-rata penyerapan m = U 1 = -T^{-1} 1</li><li>Interpretasi nilai harapan pendapatan atau beban perawatan seumur hidup unit</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk submatriks transien T yang dapat dibalik, matriks potensial (fundamental) adalah U = integral_0^{tak hingga} e^{Ts} ds = -T^{-1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung untuk T ukuran 2 x 2: untuk T = [[a, b], [c, d]], det(T) = ad - bc &gt; 0, maka -T^{-1} = (1/(ad - bc)) [[-d, b], [c, -a]]. Pastikan seluruh entri U bernilai non-negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model pelanggan T = [[-0,25; 0,20], [0,30; -0,50]], det(T) = 0,125 - 0,060 = 0,065. Maka U = (1/0,065)[[0,50; 0,20], [0,30; 0,25]] = [[7,6923; 3,0769], [4,6154; 3,8462]] bulan. Jumlah baris 0 = 10,7692 bulan (total masa langganan dari Aktif). Latihan: Hitung matriks potensial U untuk Q_abs (T = [[-2, 2], [1, -4]]).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk blok transien yang pasti menuju penyerapan (nilai eigen berbagian riil negatif).</p>
  <h4>Keterkaitan</h4><p>Akan langsung dimanfaatkan pada analisis masa aktif pelanggan (Bab 18.D) dan MTTF mesin (Bab 17.D). Sumber: Norris (1997) §3.3 &amp; §3.4; Durrett (2016) §4.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda minus di depan T^{-1} sehingga memperoleh waktu tinggal rata-rata negatif.</p>
  </details>
  <details>
  <summary><h3>D. Peluang kunjungan dan matriks penyerapan B</h3></summary>
  <p><strong>Catatan:</strong> Menentukan peluang sistem pertama kali terserap di salah satu keadaan menyerap tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung matriks peluang penyerapan B = (-T^{-1}) R_abs ketika terdapat dua atau lebih keadaan menyerap.</p>
  <h4>Poin bahasan</h4><ul><li>Partisi matriks laju penyerapan R_abs (transien ke menyerap)</li><li>Bukti B = integral_0^{tak hingga} e^{Ts} R_abs ds = -T^{-1} R_abs</li><li>Equivalensi dengan matriks peluang lompat tertanam (I - Q_trans)^{-1} R_jump</li><li>Uji jumlah setiap baris B sama dengan 1</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika terdapat lebih dari satu keadaan menyerap, peluang mulai dari keadaan transien i dan berakhir di keadaan menyerap a diberikan oleh entri (i, a) dari B = -T^{-1} R_abs.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan Q berbentuk [[T, R_abs], [0, 0]]; (2) hitung U = -T^{-1}; (3) kalikan B = U R_abs; (4) pastikan setiap baris B berjumlah tepat 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Misal pelanggan Aktif (0) dan Pasif (1) dapat berakhir di Pindah Kompetitor (2) atau Tutup Permanen (3), dengan R_abs = [[0,03; 0,02], [0,15; 0,05]] (perhatikan jumlah baris R_abs tetap sama dengan (0,05; 0,20)). Menggunakan U dari Bab 10.C, peluang Aktif berakhir di Pindah Kompetitor adalah 7,6923(0,03) + 3,0769(0,15) = 0,6923. Latihan: Hitung peluang sisanya (Tutup Permanen) dan verifikasi jumlahnya 1.</p>
  <h4>Batas Cakupan</h4><p>Bila hanya ada satu keadaan menyerap, seluruh entri B trivial bernilai 1.</p>
  <h4>Keterkaitan</h4><p>Melengkapi toolkit waktu tinggal sebelum masuk ke kasus hitting time umum (Bab 10.E). Sumber: Norris (1997) §3.3 &amp; §3.4; Durrett (2016) §4.3.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan langsung R_abs tanpa mengalikannya dengan matriks potensial U = -T^{-1}.</p>
  </details>
  <details>
  <summary><h3>E. Rata-rata waktu tempuh pertama (hitting time)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ekspektasi waktu menuju suatu himpunan keadaan target A dalam sistem yang mungkin tidak menyerap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung rata-rata waktu tempuh pertama m_i = E[T_A | X(0) = i] dengan mengubah sementara himpunan target A menjadi menyerap.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi hitting time T_A = inf{t &gt;= 0 : X(t) dalam A}</li><li>Teknik modifikasi graf: potong seluruh panah keluar dari A untuk menyusun T_A</li><li>Sistem linear T m = -1 untuk i tidak dalam A dan m_i = 0 untuk i dalam A</li><li>Contoh aplikasi pada Mean Time To Failure (MTTF)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk menemukan ekspektasi waktu kunjungan pertama ke himpunan A pada CTMC mana pun, cukup tetapkan m_a = 0 bagi semua a dalam A dan selesaikan jumlah_{k bukan di A} q_{ik} m_k = -1 bagi setiap i bukan di A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tiga langkah: (1) tandai himpunan target A; (2) ambil submatriks Q pada baris dan kolom di luar A (buang baris dan kolom A); (3) selesaikan Q_{sub} m = -1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sistem dua mesin paralel dengan satu teknisi (keadaan = jumlah mesin hidup: 0, 1, 2; lam=0,1/jam, mu=0,5/jam), target gagal total adalah A = {0}. Q_{sub} pada {1, 2} adalah [[-0,6; 0,5], [0,2; -0,2]]. Menyelesaikan Q_{sub} m = [-1, -1]^T memberi m_1 = 35 jam dan m_2 = 40 jam (MTTF dari kondisi dua mesin hidup). Latihan: Hitung rata-rata waktu dari keadaan 0 sampai kembali lagi kedua mesin hidup (A = {2}).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas varians atau distribusi penuh waktu tempuh pertama (momen kedua memerlukan persamaan -2 m).</p>
  <h4>Keterkaitan</h4><p>Akan dipakai langsung pada analisis keandalan (Bab 17.D) dan retensi pelanggan (Bab 18.D). Sumber: Norris (1997) §3.3 &amp; §3.4; Durrett (2016) §4.3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kembali laju keluar dari himpunan target A ke dalam sistem linear sehingga mengubah arti waktu tempuh pertama.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Distribusi Stasioner, Keseimbangan Global, dan Keseimbangan Terperinci</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan perilaku jangka panjang CTMC ketika t -&gt; tak hingga, mulai dari persamaan keseimbangan global pi Q = 0, kondisi ketunggalan, keseimbangan terperinci (keterbalikan waktu), hingga teorema konvergensi.</p>
  <details>
  <summary><h3>A. Definisi distribusi stasioner dan keseimbangan global</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep distribusi invarian pi yang tidak berubah sepanjang waktu evolusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan persamaan keseimbangan global pi Q = 0 beserta syarat normalisasi dan menafsirkannya sebagai neraca fluks.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi distribusi invarian: pi P(t) = pi untuk semua t &gt;= 0</li><li>Ekuivalensi diferensial: pi Q = 0 dengan syarat pi_i &gt;= 0 dan jumlah_i pi_i = 1</li><li>Bentuk neraca fluks per keadaan j: pi_j q_j = jumlah_{k != j} pi_k q_{kj}</li><li>Alasan mengapa satu persamaan di pi Q = 0 selalu bergantung linear pada sisanya</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Vektor baris pi adalah distribusi stasioner (invarian) CTMC apabila memenuhi pi Q = 0, pi_i &gt;= 0 untuk semua i, dan jumlah_i pi_i = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menyelesaikan sistem d x d: (1) tulis d persamaan dari pi Q = 0; (2) buang sembarang satu persamaan (karena jumlah semua kolom Q tidak saling bebas, Q 1 = 0); (3) ganti dengan persamaan normalisasi jumlah_i pi_i = 1; (4) selesaikan sistem linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q3 = [[-2,0; 1,5; 0,5], [1,0; -3,0; 2,0], [0,5; 1,5; -2,0]], kolom 0: -2pi_0 + pi_1 + 0,5pi_2 = 0; kolom 1: 1,5pi_0 - 3pi_1 + 1,5pi_2 = 0; normalisasi: pi_0+pi_1+pi_2=1. Diperoleh pi = (4/15; 1/3; 2/5) = (0,266667; 0,333333; 0,400000). Latihan: Verifikasi kolom 2: 0,5pi_0 + 2pi_1 - 2pi_2 = 0.</p>
  <h4>Batas Cakupan</h4><p>Sistem berkeadaan tak berhingga memerlukan verifikasi ekstra bahwa solusi pi dapat dinormalisasi (jumlah berhingga).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan ketunggalan (Bab 11.C) dan perbandingan keseimbangan terperinci (Bab 11.D). Sumber: Norris (1997) §3.5, §3.6 &amp; §3.7; Ross (2023) §6.5 &amp; §6.6; Durrett (2016) §4.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengganti satu persamaan homogen dengan normalisasi jumlah pi = 1 sehingga memperoleh solusi trivial pi = 0.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi proporsi waktu jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan nilai pi_j dengan fraksi total waktu yang dihabiskan sistem dalam keadaan j selama pengamatan sangat panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan pi_j sebagai rata-rata waktu jangka panjang lim_{t-&gt;tak hingga} (1/t) integral_0^t I_{X(s)=j} ds.</p>
  <h4>Poin bahasan</h4><ul><li>Teorema ergodik bagi CTMC irreducible pada ruang keadaan berhingga</li><li>Hubungan dengan distribusi rantai lompat tertanam: pi_j berbanding lurus dengan nu_j / q_j</li><li>Rumus konversi: pi_j = (nu_j / q_j) / jumlah_k (nu_k / q_k)</li><li>Penggunaan praktis pada perencanaan kapasitas dan estimasi ketersediaan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada CTMC irreducible berhingga, proporsi waktu jangka panjang di keadaan j hampir pasti konvergen ke pi_j. Bila nu adalah distribusi stasioner rantai lompat tertanam, maka pi_j = (nu_j / q_j) / jumlah_k (nu_k / q_k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengecekan silang dua arah: bila Anda memiliki distribusi stasioner rantai lompat nu, bagi tiap nu_j dengan laju keluar q_j lalu normalisasi kembali agar berjumlah 1 untuk mendapatkan pi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada dua keadaan (lam=2, mu=3), rantai lompatnya berosilasi 0-1-0-1 sehingga nu = (0,5; 0,5). Membagi dengan q_0=2 dan q_1=3 memberi rasio (0,25; 0,1667). Normalisasi menghasilkan pi = (0,60; 0,40), persis sama dengan hasil pi Q = 0. Latihan: Terapkan rumus konversi ini pada Q_rel (Bab 9.C) untuk memeriksa pi_rel = (0,054054; 0,270270; 0,675676).</p>
  <h4>Batas Cakupan</h4><p>Bila ada keadaan menyerap, proporsi waktu jangka panjang pada semua keadaan transien bernilai nol.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali rantai lompat (Bab 2.C) dengan analisis keseimbangan kontinu. Sumber: Norris (1997) §3.5, §3.6 &amp; §3.7; Ross (2023) §6.5 &amp; §6.6; Durrett (2016) §4.3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pi_j langsung dengan nu_j padahal laju keluar q_j antar keadaan berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Irreducibility dan ketunggalan distribusi stasioner</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat graf agar distribusi stasioner ada, tunggal, dan seluruh komponennya positif tegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan apakah suatu CTMC berhingga memiliki distribusi stasioner tunggal atau tak berhingga banyaknya.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat cukup pada ruang berhingga: graf komunikasi terhubung kuat (irreducible)</li><li>Dampak adanya dua kelas tertutup terpisah: kombinasi konveks menjadi stasioner</li><li>Sifat positif tegas: pi_j &gt; 0 untuk semua j bila irreducible</li><li>Peran tidak adanya periodisitas dalam waktu kontinu</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap CTMC irreducible pada ruang keadaan berhingga memiliki tepat satu distribusi stasioner pi, dan seluruh entri pi_j bernilai positif tegas (pi_j &gt; 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji ketunggalan: gambar graf berarah dari Q dan periksa apakah setiap pasangan keadaan memiliki lintasan dua arah. Bila ya, solusi pi Q = 0, pi 1 = 1 pasti tunggal. Bila ada beberapa kelas tertutup terpisah, setiap kelas memiliki distribusi stasioner sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Q3 dan Q_cyc keduanya irreducible sehingga pi tunggal. Sebaliknya, pada sistem dengan dua keadaan menyerap terpisah (misal 2 dan 3), vektor (0, 0, c, 1-c) stasioner untuk setiap c dalam [0, 1] sehingga tidak tunggal. Latihan: Mengapa konsep 'rantai periodik' seperti pada rantai Markov diskret tidak menghalangi konvergensi pada CTMC?</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi positif-rekuren pada ruang tak berhingga merujuk ke teks lanjutan Norris (1997).</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi teorema konvergensi pada Bab 11.E. Sumber: Norris (1997) §3.5, §3.6 &amp; §3.7; Ross (2023) §6.5 &amp; §6.6; Durrett (2016) §4.3.</p>
  <h4>Kesalahan umum</h4><p>Menyangka graf siklus 0-&gt;1-&gt;2-&gt;0 bisa periodik dan gagal konvergen; waktu tahan eksponensial menghancurkan periodisitas.</p>
  </details>
  <details>
  <summary><h3>D. Keseimbangan terperinci dan keterbalikan waktu</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan syarat kuat pi_i q_{ij} = pi_j q_{ji} (detailed balance) dan uji siklus Kolmogorov.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi apakah suatu CTMC bersifat reversible dan menggunakan keseimbangan terperinci untuk mencari pi secara instan.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan keseimbangan terperinci: pi_i q_{ij} = pi_j q_{ji} untuk semua i != j</li><li>Bukti bahwa keseimbangan terperinci selalu mengimplikasikan keseimbangan global</li><li>Kriteria siklus Kolmogorov untuk matriks 3 x 3: q_{01} q_{12} q_{20} = q_{02} q_{21} q_{10}</li><li>Alasan praktis mengapa keseimbangan terperinci mempermudah hitungan pada rantai linear</li></ul>
  <h4>Definisi &amp; notasi</h4><p>CTMC bersifat dapat balik waktu (time-reversible) terhadap pi apabila memenuhi persamaan keseimbangan terperinci: pi_i q_{ij} = pi_j q_{ji} untuk setiap pasang keadaan i, j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat keterbalikan pada 3 keadaan: hitung hasil kali laju searah jarum jam (q_{01} q_{12} q_{20}) dan berlawanan arah (q_{02} q_{21} q_{10}). Jika berbeda, sistem pasti tidak reversible dan wajib memakai keseimbangan global pi Q = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q3, hasil kali searah = 1,5 x 2,0 x 0,5 = 1,5, sedangkan berlawanan = 0,5 x 1,5 x 1,0 = 0,75. Karena 1,5 != 0,75, Q3 tidak reversible (terlihat juga pi_0 q_{01} = 0,4 != pi_1 q_{10} = 0,3333). Sebaliknya, setiap rantai dua keadaan dan rantai linear Q_rel selalu reversible. Latihan: Gunakan keseimbangan terperinci untuk menghitung pi_rel pada Bab 10.E (dengan Q_rel di Bab 9.C) dalam tiga baris saja.</p>
  <h4>Batas Cakupan</h4><p>Model kelahiran-mati umum yang memakai keseimbangan terperinci secara luas dibahas tuntas di Buku 31.</p>
  <h4>Keterkaitan</h4><p>Membantu membedakan kesalahan umum di Bab 14.D. Sumber: Norris (1997) §3.5, §3.6 &amp; §3.7; Ross (2023) §6.5 &amp; §6.6; Durrett (2016) §4.3.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan rumus pi_i q_{ij} = pi_j q_{ji} pada graf siklik seperti Q3 atau Q_cyc sehingga menghasilkan sistem persamaan yang kontradiktif.</p>
  </details>
  <details>
  <summary><h3>E. Teorema konvergensi lim_{t-&gt;tak hingga} p_{ij}(t) = pi_j</h3></summary>
  <p><strong>Catatan:</strong> Menjamin bahwa dalam waktu kontinu, setiap CTMC irreducible berhingga selalu melupakan keadaan awalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyatakan teorema konvergensi asimtotik dan menjelaskan mengapa ia lebih sederhana dibanding kasus waktu diskret.</p>
  <h4>Poin bahasan</h4><ul><li>Pernyataan lim_{t-&gt;tak hingga} p_{ij}(t) = pi_j tidak bergantung pada keadaan awal i</li><li>Bentuk limit matriks: seluruh baris P(t) konvergen ke vektor baris pi</li><li>Alasan tidak diperlukannya asumsi aperiodisitas pada waktu kontinu</li><li>Kaitan celah spektral (nilai eigen non-nol terbesar) dengan kecepatan konvergensi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap CTMC irreducible pada ruang keadaan berhingga, berlaku lim_{t-&gt;tak hingga} p_{ij}(t) = pi_j untuk semua i, j dalam S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penerapan evaluasi jangka panjang: (1) pastikan rantai irreducible; (2) selesaikan pi Q = 0 dan pi 1 = 1; (3) interpretasikan baris-baris P(t) yang makin identik mendekati pi saat t jauh lebih besar dari 1/|Re(lambda_2)|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q3 dengan lambda_2 = -2,5 dan lambda_3 = -4,5, celah spektral sebesar 2,5 sehingga deviasi dari pi = (0,266667; 0,333333; 0,400000) meluruh secepat e^{-2,5t}. Pada t = 3, e^{-7,5} = 0,000553 sehingga semua baris P3(3) sudah sangat dekat ke pi. Latihan: Bandingkan celah spektral Q3 dan Q_cyc (laju r=1).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup estimasi konstanta total variation cutoff untuk graf sangat besar.</p>
  <h4>Keterkaitan</h4><p>Menutup teori analitik murni dan mengantarkan kebutuhan perhitungan numerik di Bab 12. Sumber: Norris (1997) §3.5, §3.6 &amp; §3.7; Ross (2023) §6.5 &amp; §6.6; Durrett (2016) §4.3.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan lim p_{ij}(t) bergantung pada indeks awal i pada sistem yang irreducible.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Uniformisasi (Metode Jensen) untuk Perhitungan Numerik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode uniformisasi (randomization) yang mengubah CTMC menjadi rantai Markov waktu diskret berbobot Poisson. Metode ini menghindari pembatalan numerik pada deret eksponensial matriks mentah dan menyediakan batas galat pemotongan yang eksak.</p>
  <details>
  <summary><h3>A. Pemilihan laju dominan Lambda dan matriks R</h3></summary>
  <p><strong>Catatan:</strong> Mentransformasi matriks generator Q yang memiliki entri negatif menjadi matriks stokastik non-negatif R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih laju uniformisasi Lambda yang valid dan membentuk matriks transisi diskret R = I + Q/Lambda.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat pemilihan Lambda &gt;= max_{i dalam S} q_i (dengan Lambda &gt; 0)</li><li>Definisi matriks stokastik R = I + Q / Lambda</li><li>Verifikasi r_{ij} &gt;= 0 untuk semua i, j dan R 1 = 1</li><li>Interpretasi lompatan fiktif (self-transition) dari keadaan i ke dirinya sendiri</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dengan memilih Lambda &gt;= max_i (-q_{ii}), matriks R = I + Q/Lambda adalah matriks stokastik sah (seluruh entri non-negatif dan tiap baris berjumlah 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembentukan: (1) cari nilai mutlak diagonal terbesar max_i |q_{ii}|; (2) pilih Lambda &gt;= nilai tersebut (umumnya tepat sama dengan nilai maksimumnya untuk meminimalkan jumlah suku); (3) hitung R = I + Q/Lambda dan periksa tidak ada entri negatif serta tiap baris berjumlah 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q3 = [[-2,0; 1,5; 0,5], [1,0; -3,0; 2,0], [0,5; 1,5; -2,0]], max q_i = 3,0. Pilih Lambda = 3,0, maka R = [[1/3; 1/2; 1/6], [1/3; 0; 2/3], [1/6; 1/2; 1/3]]. Seluruh entri non-negatif dan tiap baris berjumlah 1. Latihan: Bentuk matriks R untuk Q_churn dengan Lambda = 0,50.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku jika sup_i q_i &lt; tak hingga (otomatis dipenuhi untuk seluruh sistem berhingga).</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan baku utama deret uniformisasi pada Bab 12.B. Sumber: Ross (2023) §6.7; Norris (1997) §2.10.</p>
  <h4>Kesalahan umum</h4><p>Memilih Lambda lebih kecil dari max_i q_i sehingga muncul entri diagonal negatif pada R dan merusak interpretasi probabilistik.</p>
  </details>
  <details>
  <summary><h3>B. Representasi deret Poisson-bobot</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan P(t) = e^{Qt} sebagai kombinasi konveks dari pangkat-pangkat matriks stokastik R^n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan identitas uniformisasi P(t) = jumlah_{n=0}^{tak hingga} e^{-Lambda t} ((Lambda t)^n / n!) R^n.</p>
  <h4>Poin bahasan</h4><ul><li>Substitusi Q = Lambda (R - I) ke dalam e^{Qt}</li><li>Komutativitas Lambda R dan -Lambda I sehingga e^{Qt} = e^{-Lambda t} e^{Lambda t R}</li><li>Ekspansi deret Taylor bagi e^{Lambda t R}</li><li>Interpretasi proses Poisson jam Lambda yang memicu lompatan pada rantai diskret R</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Identitas uniformisasi (metode Jensen) berbunyi: P(t) = e^{-Lambda t} jumlah_{n=0}^{tak hingga} ((Lambda t)^n / n!) R^n, di mana bobot w_n = P(N(t) = n) berasal dari Poisson(Lambda t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur bukti tiga baris: (1) tulis Q = Lambda(R - I); (2) faktorkan e^{Lambda t(R - I)} = e^{-Lambda t} e^{Lambda t R} karena I komutatif dengan R; (3) uraikan eksponensial matriks R dalam deret pangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q3 dengan Lambda = 3,0 dan t = 0,5, parameter Poisson adalah Lambda t = 1,5. Bobot tiga suku pertama: w_0 = e^{-1,5} = 0,223130, w_1 = 1,5 w_0 = 0,334695, w_2 = (1,5^2/2) w_0 = 0,251021. Latihan: Hitung bobot Poisson w_3 dan w_4 untuk Lambda t = 1,5.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ini tidak memakai diagonalisasi sehingga tetap bekerja penuh pada matriks Q defective (eigen berulang).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan rumus pemotongan berhingga pada Bab 12.C. Sumber: Ross (2023) §6.7; Norris (1997) §2.10.</p>
  <h4>Kesalahan umum</h4><p>Memakai bobot Poisson dengan parameter t saja tanpa mengalikannya dengan laju uniformisasi Lambda.</p>
  </details>
  <details>
  <summary><h3>C. Pemotongan deret dan batas galat ekor Poisson</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik potong N sehingga galat aproksimasi seluruh entri P(t) dijamin di bawah toleransi epsilon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung batas atas galat pemotongan memakai peluang ekor distribusi Poisson.</p>
  <h4>Poin bahasan</h4><ul><li>Aproksimasi berhingga P_N(t) = jumlah_{n=0}^N w_n R^n</li><li>Bukti batas galat seragam: 0 &lt;= p_{ij}(t) - [P_N(t)]_{ij} &lt;= 1 - jumlah_{n=0}^N w_n</li><li>Pemilihan N terkecil sehingga ekor Poisson &lt;= epsilon</li><li>Mengapa galat selalu satu sisi (estimasi P_N selalu &lt;= nilai eksak)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Karena seluruh entri R^n berada di [0, 1], galat pemotongan setiap entri matriks memenuhi 0 &lt;= p_{ij}(t) - [P_N(t)]_{ij} &lt;= P(N(t) &gt; N) = 1 - jumlah_{n=0}^N e^{-Lambda t} (Lambda t)^n / n!.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur memilih N: (1) tetapkan toleransi epsilon (misal 0,005); (2) akumulasi bobot Poisson w_0 + w_1 + ... hingga mencapai minimal 1 - epsilon; (3) nilai indeks terakhir adalah N yang cukup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Lambda t = 1,5: pada N = 2, ekor = 0,191153; pada N = 3, ekor = 0,065642; pada N = 5, ekor = 0,004456 (&lt; 0,005!); pada N = 10, ekor = 0,000001. Artinya cukup 6 suku (n=0..5) untuk menjamin galat maksimal setiap entri &lt; 0,0045. Latihan: Tentukan N minimum agar galat ekor untuk Lambda t = 1,5 kurang dari 0,01.</p>
  <h4>Batas Cakupan</h4><p>Untuk Lambda t sangat besar (misalnya &gt; 500), disarankan pemotongan dua sisi atau penskalaan kuadrat (scaling and squaring).</p>
  <h4>Keterkaitan</h4><p>Diuji langsung pada contoh numerik Q3 di Bab 12.D. Sumber: Ross (2023) §6.7; Norris (1997) §2.10.</p>
  <h4>Kesalahan umum</h4><p>Mengira galat pemotongan berbanding lurus dengan bobot suku terakhir w_N saja tanpa menjumlahkan seluruh ekor sisa.</p>
  </details>
  <details>
  <summary><h3>D. Uji banding numerik pada matriks tiga keadaan Q3</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara langsung konvergensi deret uniformisasi P_N(0,5) terhadap solusi eksak P3(0,5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung suku-suku awal P_N(0,5) secara manual atau berbantuan kalkulator dan mengevaluasi galat aktualnya.</p>
  <h4>Poin bahasan</h4><ul><li>Perhitungan berulang v_{n+1} = v_n R untuk menghindari perkalian matriks penuh bila hanya butuh 1 baris</li><li>Evaluasi P_N(0,5) pada N = 2, 3, 5, dan 10</li><li>Perbandingan galat aktual terhadap batas atas ekor Poisson</li><li>Verifikasi keketatan konvergensi monoton dari bawah</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika hanya satu baris awal p(0) yang dibutuhkan, iterasi vektor-matriks v_n = v_{n-1} R mengurangi beban hitung dari O(d^3) menjadi O(d^2) per langkah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi baris 0: mulai v_0 = (1, 0, 0), hitung v_1 = v_0 R, v_2 = v_1 R, dan seterusnya; akumulasikan jumlah w_n v_n sampai bobot sisa &lt;= epsilon.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q3 (Lambda=3, t=0,5), baris 0 eksak adalah (0,461678; 0,298200; 0,240122). Uniformisasi memberi: N=2 -&gt; (0,411396; 0,230103; 0,167348) dengan galat maks 0,083093 (&lt;= 0,191153); N=3 -&gt; (0,443936; 0,277169; 0,213252) dengan galat 0,026908; N=5 -&gt; (0,460486; 0,296732; 0,238327) dengan galat 0,001795; N=10 -&gt; (0,461678; 0,298200; 0,240121) dengan galat &lt; 0,000001. Latihan: Verifikasi vektor v_1 dan v_2 dari baris 0 matriks R.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik Fox-Glynn untuk menghindari underflow eksponensial e^{-Lambda t} pada Lambda t raksasa.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode verifikasi numerik di Bab 16.E. Sumber: Ross (2023) §6.7; Norris (1997) §2.10.</p>
  <h4>Kesalahan umum</h4><p>Membagi setiap komponen P_N(t) dengan jumlah barisnya secara sembrono tanpa memahami bahwa pembagian hanya menormalkan galat proporsional.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan stabilitas atas deret Taylor e^{Qt} mentah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara aritmetika titik-ambang mengapa deret eksponensial mentah rawan gagal dibandingkan uniformisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan fenomena catastrophic cancellation pada deret Q^n dan kapan uniformisasi wajib dipilih.</p>
  <h4>Poin bahasan</h4><ul><li>Tanda bolak-balik pada pangkat matriks Q^n karena diagonal Q negatif</li><li>Risiko kehilangan digit signifikan (catastrophic cancellation) saat penjumlahan suku besar berbeda tanda</li><li>Jaminan penjumlahan seluruh bilangan non-negatif pada uniformisasi</li><li>Kapan sistem kaku (stiff) memerlukan alternatif seperti Pade atau implisit</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Deret Taylor e^{Qt} menjumlahkan matriks bertanda positif dan negatif yang dapat saling meniadakan sehingga merusak ketelitian numerik; uniformisasi hanya menjumlahkan bilangan non-negatif di [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: bila harus menghitung P(t) secara numerik untuk CTMC ukuran sedang dengan Lambda t &lt; 100, utamakan uniformisasi daripada deret e^{Qt} mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Lambda t = 20, suku terbesar deret Taylor e^{Qt} memiliki magnitudo sekitar 20^{20}/20! ~ 4,3 x 10^7 sementara hasil akhir berada di [0, 1], menyebabkan hilangnya 7 sampai 8 digit akurasi. Pada uniformisasi, setiap suku tetap berada di dalam [0, 1]. Latihan: Jelaskan kelebihan tambahan uniformisasi saat menghitung ekspektasi waktu tinggal integral_0^t P(s) ds.</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem sangat kaku (rasio laju maksimum terhadap 1/t di atas 10^4), metode Pade dengan scaling-and-squaring lebih efisien.</p>
  <h4>Keterkaitan</h4><p>Menutup blok teori &amp; numerik (Bab 7 sampai 12) sebelum masuk ke data, kesalahan umum, dan aplikasi (Bab 13 sampai 18). Sumber: Ross (2023) §6.7; Norris (1997) §2.10.</p>
  <h4>Kesalahan umum</h4><p>Mengira deret Taylor dan uniformisasi sama akuratnya pada komputer presisi ganda ketika t besar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Membangun Tabel dan Diagram Laju Transisi dari Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan teori CTMC dengan observasi lapangan melalui penaksiran kemungkinan maksimum (MLE) laju q_{ij}, konversi dari peluang selang tetap, penyusunan tabel terstandar, dan audit kualitas data.</p>
  <details>
  <summary><h3>A. Penaksiran kemungkinan maksimum (MLE) laju q_{ij}</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus penaksir laju q_{ij} = N_{ij} / T_i dari observasi lintasan waktu kontinu penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung taksiran laju transisi q_{ij} dan laju keluar total q_i dari hitungan lompatan dan total waktu tinggal.</p>
  <h4>Poin bahasan</h4><ul><li>Statistik cukup: jumlah perpindahan N_{ij} dari i ke j dan total waktu paparan (exposure) T_i di keadaan i</li><li>Fungsi log-likelihood lintasan CTMC: jumlah_{i!=j} [N_{ij} ln(q_{ij}) - q_{ij} T_i]</li><li>Rumus MLE: q_hat_{ij} = N_{ij} / T_i dan q_hat_i = (jumlah_{j!=i} N_{ij}) / T_i</li><li>Syarat T_i &gt; 0 agar penaksir terdefinisi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dari data pengamatan kontinu lengkap, penaksir kemungkinan maksimum untuk laju transisi i -&gt; j adalah q_hat_{ij} = N_{ij} / T_i, dengan N_{ij} banyaknya lompatan i ke j dan T_i total durasi yang dihabiskan di keadaan i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) tabulasi durasi setiap kunjungan ke keadaan i lalu jumlahkan menjadi T_i; (2) hitung frekuensi setiap transisi terarah i -&gt; j menjadi N_{ij}; (3) bagi N_{ij} dengan T_i; (4) susun diagonal negatif dari jumlah baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari log server diperoleh di keadaan 0 (total T_0 = 12,0 jam): 18 transisi ke 1 dan 6 ke 2; di keadaan 1 (T_1 = 10,0 jam): 12 transisi ke 0 dan 18 ke 2. Maka q_hat_{01} = 18/12 = 1,50/jam, q_hat_{02} = 6/12 = 0,50/jam (q_hat_0 = 2,00/jam); q_hat_{10} = 12/10 = 1,20/jam, q_hat_{12} = 18/10 = 1,80/jam (q_hat_1 = 3,00/jam). Latihan: Hitung estimasi q_hat_{20} dan q_hat_{21} bila di keadaan 2 (T_2 = 20 jam) tercatat 10 lompatan ke 0 dan 30 lompatan ke 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas inferensi Bayesian atau uji hipotesis rasio kemungkinan untuk perbandingan antar-kelompok.</p>
  <h4>Keterkaitan</h4><p>Menjadi sumber data empiris untuk menyusun matriks Q pada Bab 17 dan Bab 18. Sumber: Norris (1997) §2.8 &amp; §3.5; Ross (2023) §6.2 &amp; §6.4.</p>
  <h4>Kesalahan umum</h4><p>Membagi jumlah lompatan N_{ij} dengan banyaknya kunjungan (episode) alih-alih total durasi paparan T_i.</p>
  </details>
  <details>
  <summary><h3>B. Penyusunan tabel laju dan konsistensi satuan</h3></summary>
  <p><strong>Catatan:</strong> Membakukan format tabel laju transisi agar mudah diaudit, bebas ambiguitas satuan, dan siap diubah ke matriks Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang tabel laju lengkap dengan kolom Asal, Tujuan, N_{ij}, T_i, Laju q_{ij}, dan Satuan.</p>
  <h4>Poin bahasan</h4><ul><li>Format tabel standar berisi frekuensi, paparan, rasio laju, dan rata-rata waktu tunggu 1/q_i</li><li>Keharusan mencantumkan satu satuan waktu tunggal di seluruh tabel</li><li>Pemeriksaan baris diagonal negatif q_{ii} = -jumlah_{j!=i} q_{ij}</li><li>Pencegahan pencampuran unit jam, hari, dan bulan pada satu proyek</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel laju transisi yang lengkap selalu memuat statistik mentah (N_{ij}, T_i), satuan waktu konsisten, dan kolom verifikasi total baris nol untuk matriks Q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit tabel: (1) pastikan semua baris memakai satuan waktu identik; (2) periksa kembali pembagian N_{ij}/T_i; (3) salin ke bentuk matriks Q dan uji Q 1 = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari data Bab 13.A, rata-rata waktu tinggal empiris di keadaan 0 adalah 1/2,00 = 0,50 jam (30 menit) dan di keadaan 1 adalah 1/3,00 = 0,333 jam (20 menit). Baris 0 Q menjadi (-2,00; 1,50; 0,50)/jam. Latihan: Ubah tabel tersebut ke satuan /hari (dikalikan 24) dan periksa rata-rata waktu tinggalnya dalam satuan hari.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan perangkat lunak spreadsheet khusus tidak dibahas; fokus pada struktur tabel matematis.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan konversi graf berarah di Bab 3.D. Sumber: Norris (1997) §2.8 &amp; §3.5; Ross (2023) §6.2 &amp; §6.4.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan laju kegagalan per tahun dan laju perbaikan per jam di dalam satu tabel Q yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Konversi dari peluang transisi selang tetap Delta t</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mendekati matriks Q ketika data hanya diamati secara berkala pada selang waktu Delta t (panel data).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan hampiran orde satu q_{ij} ~ p_{ij}(Delta t) / Delta t untuk Delta t kecil dan mengenal keterbatasannya (masalah embeddability).</p>
  <h4>Poin bahasan</h4><ul><li>Data panel: hanya melihat X(0), X(Delta t), X(2 Delta t), ...</li><li>Hampiran sederhana q_{ij} ~ p_hat_{ij}(Delta t) / Delta t untuk Delta t sangat kecil</li><li>Kaitan eksak dengan logaritma matriks Q = (1/Delta t) ln(P(Delta t))</li><li>Masalah transisi tersembunyi (missed jumps) saat Delta t terlalu lebar</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika matriks transisi diskret P(Delta t) teramati pada selang tetap Delta t, maka generatornya memenuhi P(Delta t) = e^{Q Delta t}. Untuk Delta t kecil, q_{ij} ~ p_{ij}(Delta t) / Delta t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hati-hati: (1) hitung peluang empiris P_hat(Delta t); (2) bila Delta t kecil dibanding waktu tahan, pakai hampiran (P_hat - I)/Delta t; (3) periksa apakah semua entri luar diagonal non-negatif; (4) waspadai lompatan ganda yang tak tercatat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada dua keadaan (lam=2, mu=3) dengan Delta t = 0,1, p_{01}(0,1) = 0,157388. Hampiran kasar 0,157388/0,1 = 1,574 meremehkan nilai asli q_{01} = 2,0 sebesar 21% karena ada kemungkinan sistem berpindah 0-&gt;1-&gt;0 di dalam selang 0,1. Latihan: Hitung hampiran kasar menggunakan Delta t = 0,01 (gunakan p_{01}(0,01) ~ 0,01951) dan bandingkan galatnya.</p>
  <h4>Batas Cakupan</h4><p>Algoritma EM untuk optimasi maksimum likelihood pada data panel umum berada di luar cakupan pengantar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas validitas model ketika data bisnis hanya tersedia bulanan (Bab 18). Sumber: Norris (1997) §2.8 &amp; §3.5; Ross (2023) §6.2 &amp; §6.4.</p>
  <h4>Kesalahan umum</h4><p>Membagi p_{01}(Delta t) dengan Delta t pada selang lebar sehingga secara sistematis meremehkan laju transisi asli.</p>
  </details>
  <details>
  <summary><h3>D. Audit konsistensi diagram graf berarah dan matriks Q</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sinkronisasi sempurna antara deskripsi narasi, diagram graf, tabel data, dan matriks Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melakukan pemeriksaan silang tiga arah (graf - tabel - matriks Q) sebelum menjalankan penyelesaian Kolmogorov.</p>
  <h4>Poin bahasan</h4><ul><li>Kesesuaian jumlah simpul graf dengan dimensi matriks Q</li><li>Kesesuaian setiap panah berlabel positif dengan entri luar diagonal &gt; 0</li><li>Pemeriksaan tidak adanya panah keluar pada keadaan menyerap</li><li>Uji jumlah baris nol pada matriks akhir</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap model CTMC yang siap dihitung harus lulus konsistensi tiga arah: setiap sisi berarah (i -&gt; j) pada graf tepat berkorespondensi dengan entri q_{ij} &gt; 0 pada tabel dan matriks Q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar cek: (1) hitung total sisi pada graf dan bandingkan dengan banyaknya entri luar diagonal positif di Q; (2) cocokkan arah panah agar baris = asal dan kolom = tujuan; (3) periksa jumlah tiap baris Q = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model Q_abs (0-&gt;1 laju 2, 1-&gt;0 laju 1, 1-&gt;2 laju 3), graf harus memiliki tepat 3 sisi berarah, matriks Q tepat memiliki 3 entri luar diagonal positif, dan baris ke-2 seluruhnya nol. Latihan: Temukan kesalahan pada pasangan graf 3 sisi dan matriks Q yang memiliki 4 entri luar diagonal positif.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi manual untuk sistem kecil 2 sampai 4 keadaan.</p>
  <h4>Keterkaitan</h4><p>Mencegah sumber galat paling sering sebelum masuk ke bab kesalahan umum (Bab 14). Sumber: Norris (1997) §2.8 &amp; §3.5; Ross (2023) §6.2 &amp; §6.4.</p>
  <h4>Kesalahan umum</h4><p>Menulis entri q_{ij} terbalik ke posisi kolom i baris j (mengambil transpos Q secara tidak sengaja).</p>
  </details>
  <details>
  <summary><h3>E. Menangani pengamatan tersensor kanan sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa observasi yang terhenti di akhir periode tetap menyumbangkan waktu paparan T_i secara sah pada MLE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung T_i dan N_{ij} secara benar ketika periode pengamatan berakhir sebelum unit berpindah keadaan.</p>
  <h4>Poin bahasan</h4><ul><li>Konsep pengamatan tersensor kanan (right-censored) pada akhir jendela observasi [0, T_akhir]</li><li>Aturan wajib: durasi sisa sebelum jendela berakhir tetap ditambahkan ke T_i, tanpa menambah N_{ij}</li><li>Bias parah bila membuang lintasan yang belum selesai berpindah</li><li>Uji kewajaran rata-rata waktu tahan empiris setelah sensor dimasukkan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada MLE eksponensial, jika sebuah unit masih berada di keadaan i saat jendela pengamatan ditutup setelah durasi t_c, maka t_c tetap dijumlahkan ke total waktu paparan T_i tanpa menambah hitungan lompatan N_{ij}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tabulasi: untuk setiap unit, catat seluruh durasi kunjungan lengkap ke T_i dan lompatannya ke N_{ij}; untuk keadaan terakhir saat observasi berhenti, tambahkan durasi terakhir tersebut ke T_i saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga mesin dipantau selama 10 jam. Mesin A gagal pada jam ke-4 dan ke-9 (selang 4, 5, dan sisa 1 jam); Mesin B gagal pada jam ke-6 (selang 6 dan sisa 4 jam); Mesin C tidak gagal sama sekali (sisa 10 jam). Total T_1 = 30 jam dan N_{10} = 3, sehingga q_hat = 3/30 = 0,10/jam (MTTF ~ 10 jam). Jika sisa jam dibuang, T_1 hanya 15 jam dan q_hat membengkak jadi 0,20/jam. Latihan: Hitung estimasi laju gagal jika ditambah 1 mesin lagi yang terus bekerja selama 10 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis survival non-parametrik Kaplan-Meier atau regresi Cox.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan melengkapi prasyarat pengolahan data nyata untuk Bab 17 dan Bab 18. Sumber: Norris (1997) §2.8 &amp; §3.5; Ross (2023) §6.2 &amp; §6.4.</p>
  <h4>Kesalahan umum</h4><p>Membuang mesin yang tidak mengalami kerusakan selama masa pengamatan sehingga menaksir laju gagal terlalu tinggi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Klasifikasi Kesalahan Umum Proses Markov Waktu Kontinu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun lima kategori kesalahan paling fatal yang sering terjadi saat membangun dan menyelesaikan CTMC, lengkap dengan contoh salah, perbaikan benar, dan prosedur deteksi cepat.</p>
  <details>
  <summary><h3>A. Mencampur matriks peluang P dengan matriks laju Q</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perbedaan fundamental sifat aljabar antara P (diskret/waktu t) dan Q (generator infinitesimal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeteksi dan memperbaiki kesalahan akibat menerapkan aturan matriks stokastik P pada matriks laju Q.</p>
  <h4>Poin bahasan</h4><ul><li>Jumlah baris P = 1 lawan jumlah baris Q = 0</li><li>Rentang entri P dalam [0, 1] lawan entri Q boleh &gt; 1 dan diagonal Q &lt;= 0</li><li>Persamaan stasioner pi P = pi lawan pi Q = 0</li><li>Mengapa P(t) = e^{Qt}, bukan Q^t</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks Q adalah generator laju (satuan 1/waktu, baris berjumlah 0, diagonal &lt;= 0), sedangkan P(t) adalah matriks peluang (tak bersatuan, baris berjumlah 1, entri di [0, 1]).</p>
  <h4>Rumus &amp; prosedur</h4><p>Deteksi cepat: bila Anda menulis pi Q = pi atau mencoba memangkatkan Q^n untuk mendapat P(n), Anda sedang mencampur kedua matriks. Ganti segera dengan pi Q = 0 atau e^{Qt}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: Menulis pi [[-2, 2], [3, -3]] = pi yang menghasilkan -3 pi_0 + 3 pi_1 = 0 dan 2 pi_0 - 4 pi_1 = 0 (hanya punya solusi trivial nol). Perbaikan benar: pi [[-2, 2], [3, -3]] = 0 menghasilkan -2 pi_0 + 3 pi_1 = 0 =&gt; pi = (0,6; 0,4). Latihan: Identifikasi mana di antara dua matriks [[-0,5; 0,5], [0,2; -0,2]] dan [[0,6; 0,4], [0,2; 0,8]] yang merupakan Q dan mana yang P.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pencegahan miskonsepsi antar-konsep di dalam Buku 30.</p>
  <h4>Keterkaitan</h4><p>Merangkum kembali pembedaan yang dimulai sejak Bab 1.E dan Bab 3.A. Sumber: Norris (1997) §2.1, §2.8 &amp; §3.7; Ross (2023) §6.4 &amp; §6.6.</p>
  <h4>Kesalahan umum</h4><p>Memakai rata-rata aritmetika pada entri Q atau menginterpretasikan q_{01} = 2 sebagai '200% peluang'.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan tanda negatif pada diagonal q_{ii}</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kelalaian tanda yang langsung merusak kekekalan peluang dan kestabilan solusi ODE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali gejala solusi meledak ke tak hingga akibat tanda diagonal Q yang positif.</p>
  <h4>Poin bahasan</h4><ul><li>Akibat fatal menulis q_{ii} = +q_i: munculnya nilai eigen positif</li><li>Gejala solusi p_{ij}(t) membesar melewati 1 dan menuju tak hingga</li><li>Kegagalan uji baris nol Q 1 = 0</li><li>Kebiasaan wajib menjumlahkan baris sebelum menyelesaikan ODE</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap entri diagonal q_{ii} dari matriks generator wajib non-positif (-q_i &lt;= 0) agar nilai eigen Q tidak ada yang berbagian riil positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbaikan: begitu Anda mendapati suku e^{+a t} (a &gt; 0) dalam solusi p_{ij}(t), hentikan segera dan periksa tanda seluruh entri diagonal q_{ii}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: Menulis Q = [[2, 2], [3, 3]] menghasilkan nilai eigen +5 dan 0 serta jumlah baris bukan nol. Perbaikan benar: Q = [[-2, 2], [3, -3]] menghasilkan nilai eigen -5 dan 0. Latihan: Perbaiki matriks [[-1, 2, 1], [1, 3, 2], [0, 0, 0]] agar memenuhi Q 1 = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem populasi umum dengan pertumbuhan tak terbatas di luar CTMC stokastik.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang uji konservatif dari Bab 3.B dan Bab 6.E. Sumber: Norris (1997) §2.1, §2.8 &amp; §3.7; Ross (2023) §6.4 &amp; §6.6.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda minus di depan lam atau mu ketika menyalin dari tabel laju ke sistem ODE.</p>
  </details>
  <details>
  <summary><h3>C. Tertukarnya urutan perkalian Q P(t) dan P(t) Q</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak kesalahan menukar sisi kiri dan kanan matriks Q saat membentuk persamaan komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan persamaan komponen yang benar untuk indeks baris tetap (maju) dan kolom tetap (mundur).</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan mundur: Q di kiri (P' = Q P, fokus tujuan j tetap)</li><li>Persamaan maju: Q di kanan (P' = P Q, fokus asal i tetap)</li><li>Mengapa mencampur keduanya menghasilkan sistem ODE non-kompatibel</li><li>Periksa jumlah kolom vs baris sebagai uji cepat</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persamaan komponen p'_{ij}(t) = jumlah_k q_{ik} p_{kj}(t) (mundur) dan p'_{ij}(t) = jumlah_k p_{ik}(t) q_{kj} (maju) tidak boleh dicampur baris demi baris dalam satu sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi: tandai apakah huruf pertama (asal i) atau huruf kedua (tujuan j) yang tetap. Bila i tetap, seluruh laju harus masuk/keluar di keadaan tujuan j (maju). Bila j tetap, seluruh laju harus keluar dari keadaan asal i (mundur).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: Pada dua keadaan (0-&gt;1 lam, 1-&gt;0 mu), menulis p'_{00} = -lam p_{00} + lam p_{01} (mencampur p_{01} maju dengan koefisien lam mundur). Perbaikan benar (maju): p'_{00} = -lam p_{00} + mu p_{01}, atau (mundur): p'_{00} = -lam p_{00} + lam p_{10}. Latihan: Deteksi kesalahan dalam p'_{01} = -mu p_{01} + mu p_{11}.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konsistensi indeks pada sistem 2 dan 3 keadaan.</p>
  <h4>Keterkaitan</h4><p>Menguatkan perbandingan struktural dari Bab 6.D. Sumber: Norris (1997) §2.1, §2.8 &amp; §3.7; Ross (2023) §6.4 &amp; §6.6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kedua sisi sama saja karena Q P(t) = P(t) Q; identitas itu benar hanya untuk matriks penuh, bukan bila salah memasang indeks komponen.</p>
  </details>
  <details>
  <summary><h3>D. Menganggap semua CTMC memenuhi keseimbangan terperinci</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh kegagalan sistem persamaan pi_i q_{ij} = pi_j q_{ji} pada rantai non-reversibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan dengan uji siklus bahwa suatu rantai tidak reversible dan beralih ke keseimbangan global.</p>
  <h4>Poin bahasan</h4><ul><li>Ciri graf non-reversibel: memiliki siklus berarah dengan hasil kali laju searah != berlawanan</li><li>Contoh kontradiksi aljabar jika memaksakan pi_i q_{ij} = pi_j q_{ji} pada Q3</li><li>Aturan aman: keseimbangan global pi Q = 0 selalu berlaku, terperinci hanya berlaku khusus</li><li>Daftar singkat kelas yang selalu reversible (dua keadaan dan rantai linear)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan terperinci pi_i q_{ij} = pi_j q_{ji} adalah syarat cukup tetapi bukan syarat perlu bagi keseimbangan global pi Q = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: sebelum memakai keseimbangan terperinci pada graf berdimensi &gt;= 3, periksa seluruh siklus sederhana dengan kriteria Kolmogorov. Bila ada satu saja siklus yang gagal, gunakan pi Q = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: Pada Q3, memakai pi_0 (1,5) = pi_1 (1,0) -&gt; pi_1 = 1,5 pi_0 dan pi_1 (2,0) = pi_2 (1,5) -&gt; pi_2 = 2 pi_0 menghasilkan pi_2 q_{20} = (2 pi_0)(0,5) = 1,0 pi_0, padahal pi_0 q_{02} = 0,5 pi_0 (kontradiksi 1,0 != 0,5). Solusi global benar: pi = (4/15; 1/3; 2/5). Latihan: Tunjukkan kontradiksi yang sama pada Q_cyc.</p>
  <h4>Batas Cakupan</h4><p>Teori umum keterbalikan jaringan antrean Jackson dibahas di cabang Matematika Terapan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang hasil Bab 11.D. Sumber: Norris (1997) §2.1, §2.8 &amp; §3.7; Ross (2023) §6.4 &amp; §6.6.</p>
  <h4>Kesalahan umum</h4><p>Menggeneralisasi trik cepat rantai kelahiran-mati (Buku 31) ke sembarang graf CTMC tiga keadaan.</p>
  </details>
  <details>
  <summary><h3>E. Memakai hampiran linear I + h Q pada langkah h terlalu besar</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan munculnya peluang negatif atau &gt; 1 ketika batas langkah stabilitas dilanggar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperbaiki hampiran diskretisasi Euler yang rusak dengan mengecilkan h atau berpindah ke uniformisasi.</p>
  <h4>Poin bahasan</h4><ul><li>Batas mutlak h &lt;= 1 / max_i q_i</li><li>Batas praktis akurasi h &lt;= 0,05 / max_i q_i</li><li>Mengapa mengganti I + h Q dengan deret uniformisasi menghilangkan risiko peluang negatif</li><li>Evaluasi galat besarnya hampiran kasar pada satu langkah</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hampiran orde satu P(h) ~ I + h Q gagal total begitu h &gt; 1 / max_i q_i karena setidaknya satu entri diagonal 1 + h q_{ii} menjadi bernilai negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbaikan: periksa Lambda = max_i q_i. Untuk hitungan tangan cepat, bagi selang t menjadi n subselang sehingga t/n &lt;&lt; 1/Lambda, atau lebih baik gunakan uniformisasi Bab 12.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: Pada Q3 (Lambda = 3) dan t = 0,5, menulis P(0,5) ~ I + 0,5 Q3 = [[0; 0,75; 0,25], [0,5; -0,5; 1,0], [0,25; 0,75; 0]]. Nilai -0,5 jelas mustahil sebagai peluang. Perbaikan benar: gunakan uniformisasi 6 suku untuk mendapat P(0,5) akurat &lt; 0,002. Latihan: Cari galat maksimal I + 0,1 Q2 dibandingkan eksak P2(0,1).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik integrasi implisit Backward Euler untuk ODE kaku.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebagai bekal audit diri saat mengerjakan Bab 15 sampai Bab 18. Sumber: Norris (1997) §2.1, §2.8 &amp; §3.7; Ross (2023) §6.4 &amp; §6.6.</p>
  <h4>Kesalahan umum</h4><p>Menerima nilai negatif kecil (-0,02) lalu memotongnya jadi 0 tanpa memperbaiki ukuran langkah h.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Latihan Terstruktur Sistem Dua Keadaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan lima rangkaian soal latihan bertingkat untuk memantapkan penguasaan sistem dua keadaan bolak-balik, mulai dari parameter asimetris, kondisi awal acak, waktu relaksasi, kasus penyerapan, hingga komparasi metode.</p>
  <details>
  <summary><h3>A. Variasi parameter asimetris lambda != mu</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyusunan matriks Q dan perhitungan lengkap P(t) pada sistem dua keadaan dengan laju sangat timpang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan keempat entri P(t) serta distribusi stasioner ketika lambda berbeda jauh dari mu.</p>
  <h4>Poin bahasan</h4><ul><li>Latihan hitung cepat dengan lambda = 0,5 dan mu = 4,5 per jam</li><li>Pengaruh rasio lambda/mu terhadap posisi keseimbangan stasioner</li><li>Pemeriksaan P(0,2) dan P(1,0) menggunakan rumus tertutup</li><li>Validasi kelima uji batas Bab 8.E</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem asimetris dengan s = lambda + mu, keseimbangan stasioner (mu/s, lambda/s) selalu condong ke keadaan yang memiliki laju keluar paling kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tulis Q = [[-lambda, lambda], [mu, -mu]]; (2) hitung s = lambda+mu dan pi; (3) substitusikan ke rumus p_{ij}(t) Bab 8.B; (4) verifikasi jumlah baris dan nilai batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan utama: Untuk lambda = 0,5/jam dan mu = 4,5/jam (s = 5/jam), pi = (0,90; 0,10) dan p_{00}(t) = 0,9 + 0,1 e^{-5t}, p_{11}(t) = 0,1 + 0,9 e^{-5t}. Pada t = 0,2: e^{-1} = 0,367879 sehingga p_{00}(0,2) = 0,936788 dan p_{11}(0,2) = 0,431091. Latihan lanjutan: Ulangi untuk lambda = 4,5 dan mu = 0,5 lalu bandingkan simetri indeksnya.</p>
  <h4>Batas Cakupan</h4><p>Semua soal memakai homogenitas waktu dengan laju konstan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus Bab 8.B pada kondisi ekstrem sebelum masuk ke distribusi awal acak (Bab 15.B). Sumber: Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan nilai e^{-st} terlalu awal (misal menjadi 0,37) sehingga jumlah baris bergeser dari 1.</p>
  </details>
  <details>
  <summary><h3>B. Analisis kondisi awal acak p(0)</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan distribusi tak bersyarat p(t) = p(0) P(t) serta identifikasi kondisi invarian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung p(t) untuk sembarang distribusi awal p(0) dan membuktikan p(t) konstan bila p(0) = pi.</p>
  <h4>Poin bahasan</h4><ul><li>Perhitungan p_0(t) = p_0(0) p_{00}(t) + p_1(0) p_{10}(t)</li><li>Penyederhanaan p_0(t) = pi_0 + (p_0(0) - pi_0) e^{-(lambda+mu)t}</li><li>Penentuan titik waktu ketika p_0(t) melintasi ambang tertentu</li><li>Uji stasioneritas: p(0) = pi menghasilkan p(t) = pi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Distribusi keadaan pada waktu t selalu berbentuk p_0(t) = pi_0 + (p_0(0) - pi_0) e^{-st}, sehingga jarak ke keseimbangan menyusut secara eksponensial murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cepat: (1) hitung pi_0 = mu/(lambda+mu); (2) hitung selisih awal Delta_0 = p_0(0) - pi_0; (3) kalikan dengan e^{-st} lalu tambahkan kembali ke pi_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lambda=2, mu=3 (pi_0 = 0,6, s = 5) dengan awal p(0) = (0,2; 0,8), selisih awal Delta_0 = -0,4 sehingga p_0(t) = 0,6 - 0,4 e^{-5t}. Pada t = 0,2 diperoleh p_0(0,2) = 0,6 - 0,4(0,367879) = 0,452848. Latihan: Cari waktu t agar p_0(t) tepat mencapai 0,50.</p>
  <h4>Batas Cakupan</h4><p>Khusus sistem dua keadaan; untuk tiga keadaan tidak selalu menyusut monoton bila terdapat eigen kompleks.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10.A dengan latihan relaksasi Bab 15.C. Sumber: Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada selisih awal (p_0(0) - pi_0) sehingga kurva p_0(t) bergerak menjauhi keseimbangan.</p>
  </details>
  <details>
  <summary><h3>C. Pencarian waktu mencapai ambang menuju stasioner</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemecahan persamaan eksponensial untuk t ketika toleransi jarak terhadap pi ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung waktu transien minimum t* agar |p_0(t) - pi_0| &lt;= epsilon untuk setiap awal p(0).</p>
  <h4>Poin bahasan</h4><ul><li>Pertidaksamaan |p_0(0) - pi_0| e^{-st} &lt;= epsilon</li><li>Rumus invers logaritma t* = (1/s) ln(|p_0(0) - pi_0| / epsilon)</li><li>Kasus batas ketika awal sudah dalam pita toleransi (t* = 0)</li><li>Analisis sensitivitas perubahan t* bila laju s digandakan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu minimum untuk menjamin |p_0(t) - pi_0| &lt;= epsilon adalah t* = max(0, (1/s) ln(|p_0(0) - pi_0| / epsilon)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) pastikan |p_0(0) - pi_0| &gt; epsilon (jika tidak, jawab langsung t* = 0); (2) ambil logaritma natural dari rasio tersebut; (3) bagi dengan s = lambda + mu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lambda=0,04, mu=0,20 (s=0,24/jam, pi_1 = 0,833333), jika mesin awalnya bekerja (p_1(0) = 1), selisih awal = 0,166667. Untuk mencapai galat &lt;= 0,01 diperlukan t* = (1/0,24) ln(16,6667) = 11,7225 jam. Latihan: Hitung t* untuk kasus paling buruk (p_1(0) = 0, selisih awal = 0,833333) dengan toleransi 0,01.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan ketidakpastian parameter laju hasil estimasi data.</p>
  <h4>Keterkaitan</h4><p>Menguatkan konsep konstanta waktu relaksasi Bab 8.C. Sumber: Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Memakai logaritma basis 10 (log) alih-alih logaritma natural (ln) sehingga memperoleh waktu terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>D. Kasus penyerapan satu arah (salah satu laju nol)</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyederhanaan sistem dua keadaan menjadi peluruhan eksponensial murni saat mu = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung P(t) dan rata-rata waktu penyerapan ketika sistem hanya berpindah searah 0 -&gt; 1.</p>
  <h4>Poin bahasan</h4><ul><li>Matriks Q = [[-lambda, lambda], [0, 0]] dengan keadaan 1 menyerap</li><li>Hasil p_{00}(t) = e^{-lambda t}, p_{01}(t) = 1 - e^{-lambda t}, p_{10}(t) = 0, p_{11}(t) = 1</li><li>Distribusi waktu penyerapan T_1 ~ Eks(lambda) dan rata-rata 1/lambda</li><li>Alasan mengapa kondisi irreducible tidak terpenuhi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ketika mu = 0 dan lambda &gt; 0, rumus umum Bab 8.B tereduksi mulus menjadi P(t) = [[e^{-lambda t}, 1 - e^{-lambda t}], [0, 1]] dengan distribusi stasioner tunggal (0, 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi mu = 0 ke s = lambda + mu = lambda dan verifikasi kedua baris P(t) berjumlah 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lampu tanpa perbaikan dengan laju gagal lambda = 0,02/jam, peluang masih menyala pada t = 50 jam adalah p_{00}(50) = e^{-1} = 0,367879, dan rata-rata umur lampu 1/0,02 = 50 jam. Latihan: Hitung median waktu penyerapan (saat p_{01}(t) = 0,5).</p>
  <h4>Batas Cakupan</h4><p>Hanya satu transisi searah; model kegagalan komponen berlapis tiga keadaan berada di Bab 16.A.</p>
  <h4>Keterkaitan</h4><p>Jembatan mulus menuju sistem menyerap tiga keadaan (Bab 16.A). Sumber: Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung pi_0/pi_1 menggunakan keseimbangan terperinci yang menghasilkan pembagian oleh nol.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan pengerjaan Kolmogorov maju lawan mundur</h3></summary>
  <p><strong>Catatan:</strong> Melatih mahasiswa menyelesaikan satu soal dua keadaan yang sama memakai dua jalur terpisah dan membandingkan hasilnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan keempat entri P(t) sekali lewat maju dan sekali lewat mundur untuk verifikasi silang penuh.</p>
  <h4>Poin bahasan</h4><ul><li>Penurunan p_{00}(t) dan p_{01}(t) melalui persamaan maju</li><li>Penurunan p_{00}(t) dan p_{10}(t) melalui persamaan mundur</li><li>Penyamaan hasil akhir kedua metode pada setiap t &gt;= 0</li><li>Evaluasi kenyamanan aljabar kedua pendekatan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Menyelesaikan soal yang sama melalui P' = P Q dan P' = Q P wajib menghasilkan fungsi p_{ij}(t) yang identik hingga seluruh konstanta dan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan maju untuk baris 0 (memakai p_{00} + p_{01} = 1) dan mundur untuk kolom 0 (memakai p_{00} dan p_{10}); periksa bahwa p_{00}(t) yang diperoleh sama persis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lambda=2, mu=3: maju memberi p'_{00} = -2p_{00} + 3(1-p_{00}) = 3 - 5p_{00}; mundur memberi p'_{00} = -2p_{00} + 2p_{10} dan p'_{10} = 3p_{00} - 3p_{10} (kurangkan kedua persamaan untuk mengeliminasi p_{10} atau jumlahkan 3(1)+2(2) untuk memperoleh konstanta pertama). Keduanya memberi p_{00}(t) = 0,6 + 0,4 e^{-5t}. Latihan: Ulangi verifikasi silang untuk entri p_{11}(t).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kefasihan aljabar sistem dua keadaan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan mempersiapkan soal lebih menantang pada tiga keadaan (Bab 16). Sumber: Ross (2023) §6.4; Durrett (2016) §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menutup pengerjaan setelah memperoleh p_{00}(t) dari maju tanpa sadar bahwa p_{10}(t) membutuhkan baris berbeda.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Latihan Terstruktur Sistem Tiga Keadaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan penuh teori sistem tiga keadaan: rantai dengan penyerapan, siklus simetris, sistem tak reversibel dengan eigen riil berbeda, estimasi laju dari lintasan, dan uji numerik uniformisasi.</p>
  <details>
  <summary><h3>A. Rantai tiga keadaan dengan satu keadaan menyerap</h3></summary>
  <p><strong>Catatan:</strong> Melatih dekomposisi blok 2 x 2 untuk mencari peluang transien dan waktu rata-rata menuju penyerapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung rata-rata waktu serap dari kedua keadaan transien dan peluang tetap bertahan hingga waktu t.</p>
  <h4>Poin bahasan</h4><ul><li>Soal Q_abs: 0 -&gt; 1 (laju 2), 1 -&gt; 0 (laju 1), 1 -&gt; 2 (laju 3), 2 menyerap</li><li>Sistem linear T m = -1 untuk m_0 dan m_1</li><li>Pencarian nilai eigen blok T dan peluang bertahan p_{00}(0,5) + p_{01}(0,5)</li><li>Uji konsistensi terhadap nilai P_abs(0,5) Bab 9.E</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada model Q_abs dengan blok transien T = [[-2, 2], [1, -4]], rata-rata waktu menuju keadaan 2 memenuhi T m = -1 dengan solusi m = (1,0; 0,5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis T m = -1 dan selesaikan dengan eliminasi; (2) verifikasi lewat baris jumlah matriks potensial U = -T^{-1} = [[2/3, 1/3], [1/6, 1/3]]; (3) hitung peluang bertahan 1 - p_{i2}(0,5).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari U = [[2/3, 1/3], [1/6, 1/3]], rata-rata waktu di keadaan 0 dari awal 0 adalah 2/3 dan di keadaan 1 adalah 1/3 (total 1,0). Pada t = 0,5 peluang terserap dari 0 adalah 0,309705 sehingga peluang masih bertahan 0,690295. Latihan: Ubah laju 1 -&gt; 2 dari 3 menjadi 1, lalu hitung ulang m_0 dan m_1.</p>
  <h4>Batas Cakupan</h4><p>Keadaan 2 tidak dapat kembali ke 0 atau 1.</p>
  <h4>Keterkaitan</h4><p>Pemanasan langsung bagi model berhenti berlangganan di Bab 18. Sumber: Norris (1997) §2.8 &amp; §3.4; Durrett (2016) §4.2 &amp; §4.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa menjumlahkan laju keluar 1-&gt;0 dan 1-&gt;2 saat mengisi diagonal q_{11} sehingga menulis -3 alih-alih -4.</p>
  </details>
  <details>
  <summary><h3>B. Siklus simetris tiga keadaan</h3></summary>
  <p><strong>Catatan:</strong> Melatih evaluasi fungsi kosinus teredam pada sistem siklik non-reversibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung P_cyc(t) pada beragam t dan menentukan kapan osilasi hampir sepenuhnya teredam.</p>
  <h4>Poin bahasan</h4><ul><li>Evaluasi P_cyc(t) untuk laju r = 1 dan r = 2</li><li>Identifikasi pergeseran fasa 2pi/3 antar kolom</li><li>Menghitung selang waktu osilasi 2pi / (sqrt(3) r)</li><li>Uji jumlah baris dan uji jejak</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Periode osilasi semu pada siklus simetris laju r adalah T_osc = 4pi / (sqrt(3) r), sedangkan amplop redamannya meluruh sebagai e^{-3rt/2}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi sudut theta = sqrt(3)rt/2 ke rumus Bab 9.B dan jumlahkan cos(theta) + cos(theta-2pi/3) + cos(theta+2pi/3) = 0 untuk memeriksa jumlah baris = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk r = 1, T_osc = 4pi/sqrt(3) ~ 7,255 jam. Dalam satu periode penuh, amplop e^{-1,5 x 7,255} ~ 0,000019 sehingga osilasi nyaris tak terlihat setelah satu putaran. Pada t = 1: p_{00}(1) = 0,429705, p_{01}(1) = 0,383281, p_{02}(1) = 0,187015. Latihan: Hitung baris 0 dari P_cyc(0,5).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada siklus seragam; siklus tak seragam diselesaikan dengan uniformisasi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pemahaman nilai eigen kompleks Bab 7.C dan Bab 9.B. Sumber: Norris (1997) §2.8 &amp; §3.4; Durrett (2016) §4.2 &amp; §4.3.</p>
  <h4>Kesalahan umum</h4><p>Menyetel kalkulator pada mode derajat (DEG) alih-alih radian (RAD) saat menghitung cos(sqrt(3)t/2 - 2pi/3).</p>
  </details>
  <details>
  <summary><h3>C. Sistem tiga keadaan umum tanpa eigen berulang</h3></summary>
  <p><strong>Catatan:</strong> Melatih alur penuh dari matriks Q hingga pi dan P(t) pada graf lengkap tak reversibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan pi Q = 0, menghitung nilai eigen lewat tr(Q) dan M_2, serta memverifikasi uji jejak P(t).</p>
  <h4>Poin bahasan</h4><ul><li>Pengerjaan ulang langkah per langkah pada variasi Q3</li><li>Pencarian distribusi stasioner dan uji ketunggalan</li><li>Pemeriksaan kriteria siklus Kolmogorov</li><li>Evaluasi tr(P(t)) = 1 + e^{lambda_2 t} + e^{lambda_3 t}</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Alur pemecahan lengkap untuk Q 3 x 3 umum: (1) uji Q 1 = 0; (2) uji siklus Kolmogorov; (3) cari pi lewat pi Q = 0; (4) cari lambda_2, lambda_3 dari tr(Q) dan M_2; (5) susun P(t) dan uji jejak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti lima langkah tersebut secara berurutan; setiap langkah memiliki pemeriksaan mandiri yang menghentikan kesalahan sejak dini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q3 = [[-2,0; 1,5; 0,5], [1,0; -3,0; 2,0], [0,5; 1,5; -2,0]], tr = -7, M_2 = 11,25 =&gt; lambda = 0, -2,5, -4,5; pi = (4/15; 1/3; 2/5). Pada t = 0,5, jejak teoritis = 1 + e^{-1,25} + e^{-2,25} = 1,391904. Latihan: Kalikan semua entri Q3 dengan 2 (laju ganda) dan jelaskan bagaimana pi, lambda, dan P(0,25) berubah.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan seluruh akar bernilai riil berbeda.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 9.C, 9.D, 9.F, dan 11.A dalam satu latihan komprehensif. Sumber: Norris (1997) §2.8 &amp; §3.4; Durrett (2016) §4.2 &amp; §4.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah jumlah semua kolom Q3 konsisten sebelum menyelesaikan pi Q = 0.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi parameter dari lintasan observasi tiga keadaan</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengolahan log pengamatan mentah menjadi matriks Q siap hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung N_{ij}, T_i, laju MLE, dan distribusi stasioner dari catatan perpindahan keadaan berurutan.</p>
  <h4>Poin bahasan</h4><ul><li>Membaca pasangan (keadaan, durasi) dari catatan lapangan</li><li>Menjumlahkan waktu paparan T_0, T_1, T_2 termasuk pengamatan tersensor akhir</li><li>Membentuk matriks Q_hat dan memverifikasi baris nol</li><li>Menghitung distribusi stasioner empiris dan membandingkannya dengan fraksi waktu T_i / T_total</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Penaksir stasioner empiris berdasarkan Q_hat akan mendekati fraksi waktu teramati T_i / (T_0 + T_1 + T_2) pada lintasan tunggal yang sangat panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: buat tabel akumulasi N_{ij} (ukuran 3 x 3 diagonal kosong) dan vektor T_i; bagi setiap baris tabel N dengan T_i yang bersesuaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan ringkasan lintasan 42 jam: T_0 = 12 jam (N_{01}=18, N_{02}=6), T_1 = 10 jam (N_{10}=12, N_{12}=18), T_2 = 20 jam (N_{20}=10, N_{21}=30). Dihasilkan Q_hat = [[-2,0; 1,5; 0,5], [1,2; -3,0; 1,8], [0,5; 1,5; -2,0]]. Fraksi waktu teramati adalah (12/42; 10/42; 20/42) = (0,286; 0,238; 0,476). Latihan: Selesaikan pi Q_hat = 0 dan bandingkan dengan fraksi waktu teramati.</p>
  <h4>Batas Cakupan</h4><p>Data berasal dari pengamatan waktu kontinu penuh tanpa celah sensor interval.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 13.A dan 13.E pada kasus tiga keadaan. Sumber: Norris (1997) §2.8 &amp; §3.4; Durrett (2016) §4.2 &amp; §4.3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung fraksi kunjungan (banyaknya kali masuk keadaan i) dan membandingkannya dengan pi; yang seharusnya dibandingkan adalah fraksi waktu T_i / T_total.</p>
  </details>
  <details>
  <summary><h3>E. Uji numerik uniformisasi tiga suku pertama</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan tangan metode Jensen pada matriks Q_rel (Bab 9.C) agar berlatih pada angka baru yang berbeda dari Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung aproksimasi baris 0 dari P_rel(2,0) dengan tangan dan mengevaluasi batas atas galatnya.</p>
  <h4>Poin bahasan</h4><ul><li>Pemilihan Lambda = 0,6 dan penyusunan matriks R = I + Q_rel/0,6</li><li>Perkalian vektor baris berulang v_0 = (1,0,0), v_1 = v_0 R, v_2 = v_1 R, v_3 = v_2 R</li><li>Pembobotan Poisson w_0, w_1, w_2, w_3 untuk Lambda t = 1,2</li><li>Perbandingan galat aktual terhadap ekor Poisson 0,033769</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dengan v_0 = (1, 0, 0) dan v_n = v_{n-1} R untuk Lambda = 0,6 serta t = 2,0, pendekatan N=3 memberikan baris 0 hampiran sum_{n=0}^3 w_n v_n dengan batas galat setiap sel &lt;= 0,033769.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan hitungan dalam pecahan tepat terlebih dahulu agar tidak kehilangan presisi sebelum mengonversi ke desimal 6 digit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Q_rel (Bab 9.C) dengan Lambda = 0,6, diperoleh v_0 = (1; 0; 0), v_1 = (0,166667; 0,833333; 0), v_2 = (0,166667; 0,138889; 0,694444), dan v_3 = (0,050926; 0,370370; 0,578704). Dengan w_0=0,301194, w_1=0,361433, w_2=0,216860, w_3=0,086744 diperoleh P_3(2,0) baris 0 = (0,401994; 0,363441; 0,200796), dibandingkan nilai eksak (0,404224; 0,371773; 0,224004) dengan galat maks 0,023208 (&lt;= 0,033769). Latihan: Hitung vektor v_4 = v_3 R dan tambahkan suku n=4 untuk memperkecil galat.</p>
  <h4>Batas Cakupan</h4><p>Untuk presisi di bawah 0,001 diperlukan iterasi sampai N = 6 atau 7 (dikerjakan dengan bantuan kalkulator/komputer).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 sebagai latihan pamungkas sebelum dua bab aplikasi nyata (Bab 17 dan 18). Sumber: Norris (1997) §2.8 &amp; §3.4; Durrett (2016) §4.2 &amp; §4.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggeser indeks vektor sehingga mengalikan w_0 dengan v_1 alih-alih v_0 = (1, 0, 0).</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Aplikasi Keandalan Sistem dan Pemodelan Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan persamaan Kolmogorov dua dan tiga keadaan pada rekayasa keandalan: mesin tunggal beroperasi-rusak, dua mesin paralel dengan satu teknisi, ketersediaan sesaat vs asimtotik, MTTF, serta interpretasi risiko henti produksi.</p>
  <details>
  <summary><h3>A. Model mesin tunggal beroperasi-rusak (dua keadaan)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan siklus hidup mesin tunggal yang dapat gagal dan diperbaiki berulang kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun matriks Q, ketersediaan sesaat A(t), ketersediaan asimtotik A(tak hingga), MTTF, dan MTTR.</p>
  <h4>Poin bahasan</h4><ul><li>Keadaan 0 = rusak (perbaikan), keadaan 1 = beroperasi</li><li>Laju perbaikan mu (0 -&gt; 1) dan laju kegagalan lambda (1 -&gt; 0)</li><li>Rumus MTTF = 1/lambda, MTTR = 1/mu, dan A(tak hingga) = mu/(lambda+mu) = MTTF/(MTTF+MTTR)</li><li>Ketersediaan sesaat mulai dari beroperasi: A(t) = A(tak hingga) + (lambda/(lambda+mu)) e^{-(lambda+mu)t}</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk mesin tunggal dengan laju gagal lambda dan laju pulih mu, ketersediaan asimtotik adalah A(tak hingga) = MTTF / (MTTF + MTTR) = mu / (lambda + mu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) pastikan MTTF dan MTTR memakai satuan jam yang sama; (2) hitung lambda = 1/MTTF dan mu = 1/MTTR; (3) terapkan rumus dua keadaan Bab 8.B untuk mencari A(t) pada waktu t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin dengan MTTF = 25 jam (lambda = 0,04/jam) dan MTTR = 5 jam (mu = 0,20/jam) memiliki A(tak hingga) = 25/30 = 0,833333 (83,33%) dan ketidaktersediaan U(tak hingga) = 0,166667. Mulai beroperasi, A(5) = 0,883532, A(10) = 0,848453, dan A(24) = 0,833859. Latihan: Hitung A(10) bila mesin dimulai dalam keadaan rusak.</p>
  <h4>Batas Cakupan</h4><p>Asumsi waktu antar-gagal dan waktu perbaikan berdistribusi eksponensial (tidak mencakup keausan Weibull).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 8 pada konteks rekayasa keandalan. Sumber: Ross (2023) §6.4 &amp; §6.5; Norris (1997) §3.4 &amp; §3.5.</p>
  <h4>Kesalahan umum</h4><p>Menukar MTTF dan MTTR dalam pembilang sehingga memperoleh ketersediaan 16,67% alih-alih 83,33%.</p>
  </details>
  <details>
  <summary><h3>B. Sistem paralel dua mesin dengan satu teknisi (tiga keadaan)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sistem redundansi dua mesin identik yang berbagi tepat satu tim perbaikan (tanpa memakai teori antrean umum).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun matriks Q tiga keadaan untuk sistem paralel satu teknisi dan menghitung distribusi stasionernya.</p>
  <h4>Poin bahasan</h4><ul><li>Keadaan S = {0, 1, 2} menyatakan banyaknya mesin yang sedang beroperasi</li><li>Laju gagal per mesin lambda: 2 -&gt; 1 berlaju 2 lambda, 1 -&gt; 0 berlaju lambda</li><li>Satu teknisi laju mu: 0 -&gt; 1 berlaju mu, 1 -&gt; 2 berlaju mu</li><li>Peluang sistem hidup (minimal 1 mesin bekerja): A_sys = pi_1 + pi_2</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem dua mesin paralel dengan satu teknisi, generator Q = [[-mu, mu, 0], [lambda, -(lambda+mu), mu], [0, 2 lambda, -2 lambda]].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyelesaian stasioner: karena graf linear, keseimbangan terperinci berlaku langsung: pi_1 = (mu/lambda) pi_0 dan pi_2 = (mu/(2 lambda)) pi_1 = (mu^2 / (2 lambda^2)) pi_0. Normalisasi dengan pi_0+pi_1+pi_2 = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan lambda = 0,1/jam dan mu = 0,5/jam (rasio mu/lambda = 5), rasio (pi_0 : pi_1 : pi_2) = (1 : 5 : 12,5) dengan total 18,5. Diperoleh pi_0 = 0,054054, pi_1 = 0,270270, pi_2 = 0,675676. Ketersediaan sistem A_sys = pi_1 + pi_2 = 0,945946 (94,59%). Latihan: Bandingkan A_sys ini dengan ketersediaan satu mesin tunggal pada lambda=0,1 dan mu=0,5 (83,33%).</p>
  <h4>Batas Cakupan</h4><p>Model terbatas pada tepat 2 mesin dan 1 teknisi; perluasan M/M/s umum milik Buku 31 dan Matematika Terapan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan peningkatan keandalan melalui redundansi menggunakan alat CTMC tiga keadaan. Sumber: Ross (2023) §6.4 &amp; §6.5; Norris (1997) §3.4 &amp; §3.5.</p>
  <h4>Kesalahan umum</h4><p>Menulis laju 2-&gt;1 sebagai lambda saja (bukan 2 lambda) atau menulis laju 0-&gt;1 sebagai 2 mu padahal hanya ada satu teknisi.</p>
  </details>
  <details>
  <summary><h3>C. Ketersediaan sesaat melawan ketersediaan asimtotik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keandalan titik waktu awal terhadap kondisi tunak pada sistem perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa ketersediaan sesaat A(t) selalu lebih tinggi daripada A(tak hingga) jika dimulai dalam kondisi baik.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan konsep Reliability R(t) (tanpa gagal di [0,t]) dan Availability A(t) (hidup pada t)</li><li>Selisih A(t) &gt;= R(t) karena A(t) mengizinkan mesin pulih setelah sempat gagal</li><li>Evaluasi transien A(t) selama jam kerja pertama</li><li>Dampak pemilihan periode evaluasi terhadap klaim SLA</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Availability A(t) = P(X(t) &gt;= 1) memperhitungkan perbaikan, sedangkan Reliability R(t) = P(T_gagal &gt; t) menganggap keadaan gagal bersifat menyerap; selalu berlaku A(t) &gt;= R(t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menghitung R(t), ubah keadaan gagal menjadi menyerap (q_{01} = 0); untuk menghitung A(t), biarkan laju perbaikan aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin tunggal (lambda=0,04, mu=0,20) di t = 24 jam, Reliability R(24) = e^{-0,04 x 24} = e^{-0,96} = 0,382893 (hanya 38,3% peluang tanpa pernah mati), sementara Availability A(24) = 0,833859 (83,4% peluang hidup di jam ke-24). Latihan: Hitung selisih A(10) - R(10) pada mesin tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas Availability sesaat dan asimtotik (tidak masuk ke interval availability rata-rata multi-siklus).</p>
  <h4>Keterkaitan</h4><p>Menghindari kerancuan istilah antara keandalan dan ketersediaan pada laporan teknis. Sumber: Ross (2023) §6.4 &amp; §6.5; Norris (1997) §3.4 &amp; §3.5.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka Reliability e^{-lambda t} sebagai klaim ketersediaan kontrak SLA untuk mesin yang dapat diperbaiki.</p>
  </details>
  <details>
  <summary><h3>D. Rata-rata waktu menuju kegagalan total (MTTF)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan teknik hitting time Kolmogorov mundur (Bab 10.E) pada sistem paralel dua mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung MTTF dari keadaan 2 (dua mesin hidup) dan keadaan 1 (satu mesin hidup) hingga kegagalan total keadaan 0.</p>
  <h4>Poin bahasan</h4><ul><li>Penetapan keadaan 0 sebagai himpunan menyerap sementara</li><li>Sistem persamaan linear Q_{sub} m = -1 pada {1, 2}</li><li>Mengapa penambahan teknisi menaikkan MTTF jauh di atas 1/(2 lambda)</li><li>Perbandingan MTTF sistem paralel tanpa perbaikan vs dengan satu teknisi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem dua mesin paralel satu teknisi, vektor MTTF m = (m_1, m_2) memenuhi [-(lambda+mu), mu; 2 lambda, -2 lambda] m = [-1, -1]^T, menghasilkan m_2 = (3 lambda + mu) / (2 lambda^2) dan m_1 = (2 lambda + mu) / (2 lambda^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hapus baris dan kolom 0; (2) pecahkan sistem linear 2 x 2; (3) periksa bahwa saat mu = 0 diperoleh m_2 = 1,5/lambda (sesuai 1/(2 lambda) + 1/lambda tanpa perbaikan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan lambda = 0,1/jam dan mu = 0,5/jam, diperoleh m_1 = (0,2+0,5)/0,02 = 35 jam dan m_2 = (0,3+0,5)/0,02 = 40 jam. Bandingkan dengan sistem tanpa perbaikan (mu = 0) yang hanya memberi m_2 = 15 jam. Latihan: Hitung MTTF sistem dua mesin paralel jika laju perbaikan mu digandakan menjadi 1,0/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi varians waktu kegagalan atau sebaran fase lengkap.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 10.E secara nyata pada evaluasi pemeliharaan. Sumber: Ross (2023) §6.4 &amp; §6.5; Norris (1997) §3.4 &amp; §3.5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung MTTF hanya dari 1/(2 lambda) = 5 jam karena lupa memasukkan perbaikan saat satu mesin sedang rusak.</p>
  </details>
  <details>
  <summary><h3>E. Interpretasi risiko henti produksi dan biaya ekspektasi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah angka ketersediaan dan waktu tinggal menjadi taksiran kerugian finansial henti produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung taksiran jam henti tahunan dan membandingkan manfaat finansial investasi redundansi atau percepatan perbaikan.</p>
  <h4>Poin bahasan</h4><ul><li>Taksiran jam henti per tahun = 8.760 x pi_0</li><li>Perhitungan biaya henti ekspektasi = jam henti x tarif kerugian per jam</li><li>Perbandingan skenario 1 mesin lawan 2 mesin paralel 1 teknisi</li><li>Catatan kehati-hatian asumsi eksponensial (ketidakpastian laju)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada skala waktu operasi T jam (misal 8.760 jam/tahun), ekspektasi durasi sistem berada di keadaan gagal total adalah T pi_0 dengan biaya henti ekspektasi c_down T pi_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung pi_0 pada setiap skenario rancangan; (2) kalikan dengan T dan tarif biaya c_down per jam; (3) hitung selisih penghematan tahunan untuk dibandingkan dengan biaya modal mesin tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lambda=0,1/jam dan mu=0,5/jam, satu mesin tunggal mati rata-rata 8.760 x 0,166667 = 1.460 jam/tahun. Dengan dua mesin paralel satu teknisi, mati total turun menjadi 8.760 x 0,054054 = 473,5 jam/tahun (penghematan 986,5 jam henti). Jika kerugian Rp10 juta/jam, penghematan ekspektasi sekitar Rp9,865 miliar/tahun. Latihan: Hitung jam henti tahunan jika mu dinaikkan menjadi 1,0/jam.</p>
  <h4>Batas Cakupan</h4><p>Analisis diskon nilai kini bersih (NPV) penuh berada di ranah Matematika Keuangan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan nilai guna langsung pemodelan CTMC sebelum kajian kasus akhir di Bab 18. Sumber: Ross (2023) §6.4 &amp; §6.5; Norris (1997) §3.4 &amp; §3.5.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan biaya henti hanya pada waktu perbaikan MTTR tanpa mengalikan dengan banyaknya kejadian kegagalan per tahun.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu Perpindahan Status Pelanggan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep Buku 30 dalam satu kajian kasus bisnis utuh: segmentasi tiga status pelanggan (Aktif, Pasif, Berhenti), penyusunan matriks Q, proyeksi proporsi 3 dan 12 bulan, waktu tempuh menuju berhenti, serta validasi batas model.</p>
  <details>
  <summary><h3>A. Definisi tiga status dan pengumpulan data historis</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria operasional yang saling lepas untuk status Aktif (0), Pasif (1), dan Berhenti (2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan definisi keadaan yang bebas tumpang tindih serta memeriksa kelayakan asumsi Markov.</p>
  <h4>Poin bahasan</h4><ul><li>Kriteria Aktif (0): bertransaksi dalam 30 hari terakhir</li><li>Kriteria Pasif (1): tidak bertransaksi 31 sampai 90 hari, akun masih terbuka</li><li>Kriteria Berhenti/Churn (2): akun ditutup permanen (keadaan menyerap)</li><li>Penggunaan satuan waktu konsisten per bulan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Segmentasi pelanggan membentuk ruang keadaan S = {0: Aktif, 1: Pasif, 2: Berhenti} dengan status 2 bersifat menyerap (pelanggan baru/reaktivasi dihitung sebagai kohor terpisah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan data: (1) tetapkan aturan penentuan status agar tidak ada pelanggan ambigu; (2) ukur total bulan paparan T_0 dan T_1 serta frekuensi perpindahan; (3) periksa apakah laju berhenti stabil antar-kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari data kohor historis diperoleh laju perpindahan per bulan: Aktif -&gt; Pasif = 0,20, Aktif -&gt; Berhenti = 0,05, Pasif -&gt; Aktif = 0,30, dan Pasif -&gt; Berhenti = 0,20. Rata-rata waktu tinggal di Aktif = 1/0,25 = 4 bulan dan di Pasif = 1/0,50 = 2 bulan. Latihan: Jelaskan satu alasan mengapa pelanggan yang pernah pasif berulang kali bisa melanggar asumsi Markov.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan akuisisi pelanggan baru ke dalam kohor tertutup ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan penyusunan Q_churn pada Bab 18.B. Sumber: Norris (1997) §3.4 &amp; §3.5; Ross (2023) §6.4 &amp; §6.7.</p>
  <h4>Kesalahan umum</h4><p>Membuat kriteria Pasif dan Berhenti tumpang tindih sehingga satu pelanggan tercatat di dua keadaan sekaligus.</p>
  </details>
  <details>
  <summary><h3>B. Penyusunan matriks Q_churn dan rantai lompat tertanam</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan laju bisnis menjadi objek generator Q dan matriks peluang lompat R^{jump}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun matriks Q_churn, memverifikasi sifat blok menyerap, dan menafsirkan peluang langkah pertama.</p>
  <h4>Poin bahasan</h4><ul><li>Matriks Q_churn = [[-0,25; 0,20; 0,05], [0,30; -0,50; 0,20], [0; 0; 0]] (unit /bulan)</li><li>Peluang lompat pertama dari Aktif: 80% ke Pasif, 20% langsung Berhenti</li><li>Peluang lompat pertama dari Pasif: 60% pulih ke Aktif, 40% Berhenti</li><li>Pengujian jumlah baris nol Q 1 = 0</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Generator kohor pelanggan adalah Q_churn = [[-0,25; 0,20; 0,05], [0,30; -0,50; 0,20], [0; 0; 0]], dengan submatriks transien T = [[-0,25; 0,20], [0,30; -0,50]].</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun baris per baris, periksa diagonal negatif q_{00} = -(0,20+0,05) = -0,25 dan q_{11} = -(0,30+0,20) = -0,50, lalu hitung matriks lompat tertanam dengan membagi luar diagonal oleh q_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 100 pelanggan Aktif yang mengalami transisi pertama, sekitar 80 berpindah ke Pasif dan 20 langsung Berhenti. Dari 100 pelanggan Pasif yang berubah status, 60 kembali Aktif dan 40 Berhenti. Latihan: Ubah Q_churn ke satuan /tahun dengan mengalikan semua entri dengan 12.</p>
  <h4>Batas Cakupan</h4><p>Menjaga fokus pada matriks satu kohor tanpa variabel kovariat demografis.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk proyeksi P(t) pada Bab 18.C. Sumber: Norris (1997) §3.4 &amp; §3.5; Ross (2023) §6.4 &amp; §6.7.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan laju reaktivasi pelanggan baru ke baris ke-2 jika tujuannya melacak retensi kohor tertentu.</p>
  </details>
  <details>
  <summary><h3>C. Proyeksi proporsi pelanggan pada 3, 6, dan 12 bulan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung evolusi matriks P(t) dan vektor p(t) dari komposisi awal pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi proporsi Aktif, Pasif, dan Berhenti untuk kohor awal p(0) = (0,70; 0,30; 0,00).</p>
  <h4>Poin bahasan</h4><ul><li>Solusi P(t) pada t = 1, 3, 6, dan 12 bulan</li><li>Bandingkan nasib pelanggan yang dimulai di Aktif vs dimulai di Pasif</li><li>Proyeksi vektor kohor p(3) dan p(12) dari p(0) = (0,70; 0,30; 0,00)</li><li>Penggunaan kurva retensi 1 - p_2(t) dalam pelaporan bisnis</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dengan kohor awal p(0) = (0,70; 0,30; 0,00), komposisi kohor pada bulan t adalah p(t) = p(0) e^{Q_churn t}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah proyeksi: (1) hitung P(t) lewat eksponensial blok T (Bab 9.E) atau uniformisasi (Lambda = 0,50); (2) kalikan p(0) di sebelah kiri P(t); (3) hitung retensi sebagai 1 - p_2(t).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada t = 3 bulan, dari Aktif: (0,577579; 0,217652; 0,204769), dari Pasif: (0,326479; 0,305513; 0,368008), sehingga p(3) = (0,502249; 0,244011; 0,253740) (retensi 74,63%). Pada t = 12 bulan, dari Aktif: (0,219162; 0,109376; 0,671462), dari Pasif: (0,164064; 0,082442; 0,753494), sehingga p(12) = (0,202633; 0,101296; 0,696071) (retensi 30,39%). Latihan: Hitung p(6) dari data Bab 18.C ini.</p>
  <h4>Batas Cakupan</h4><p>Proyeksi mengasumsikan kondisi pasar dan strategi retensi tidak berubah selama 12 bulan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9.E, Bab 10.A, dan analisis waktu hidup pelanggan (Bab 18.D). Sumber: Norris (1997) §3.4 &amp; §3.5; Ross (2023) §6.4 &amp; §6.7.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan matriks P(1) sebanyak 12 kali tanpa membedakan bahwa P(1) sendiri harus dihitung dari e^{Q_churn} (bukan I + Q_churn).</p>
  </details>
  <details>
  <summary><h3>D. Analisis masa langganan dan waktu tempuh menuju berhenti</h3></summary>
  <p><strong>Catatan:</strong> Menghitung Customer Lifetime (CL) rata-rata dalam bulan menggunakan matriks potensial U = -T^{-1}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung total bulan rata-rata di status Aktif, di status Pasif, dan total waktu menuju status Berhenti.</p>
  <h4>Poin bahasan</h4><ul><li>Matriks potensial U = -T^{-1} = [[7,6923; 3,0769], [4,6154; 3,8462]] bulan</li><li>Ekspektasi masa langganan total: dari Aktif 10,7692 bulan, dari Pasif 8,4615 bulan</li><li>Pengukuran nilai ekonomi: CLV kasar = margin_aktif x u_{i0}</li><li>Simulasi sensitivitas: dampak menaikkan laju pulih Pasif-&gt;Aktif dari 0,30 ke 0,50</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dari blok transien T = [[-0,25; 0,20], [0,30; -0,50]], matriks potensial U = -T^{-1} menetapkan masa tinggal rata-rata di status Aktif sebesar 7,6923 bulan (mulai Aktif) dan 4,6154 bulan (mulai Pasif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung nilai ekonomi: kalikan margin laba bersih per bulan hanya dengan durasi yang dihabiskan di status Aktif (kolom 0 dari U), bukan total masa hidup akun yang mencakup status Pasif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika margin pelanggan Aktif adalah Rp100.000/bulan dan status Pasif Rp0, maka nilai umur rata-rata pelanggan baru Aktif adalah 7,6923 x Rp100.000 = Rp769.231 (bukan 10,7692 x Rp100.000 = Rp1.076.923). Latihan: Hitung ulang U dan nilai umur pelanggan jika program reaktivasi menaikkan q_{10} dari 0,30 menjadi 0,50.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan faktor tingkat diskonto uang terhadap waktu (diskonto finansial ada di cabang Matematika Keuangan).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 10.C pada perhitungan retensi bisnis. Sumber: Norris (1997) §3.4 &amp; §3.5; Ross (2023) §6.4 &amp; §6.7.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan margin bulanan dengan total masa langganan termasuk bulan-bulan ketika pelanggan tidak bertransaksi (Pasif).</p>
  </details>
  <details>
  <summary><h3>E. Sintesis validasi batas model dan rekomendasi kuantitatif</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kelemahan asumsi eksponensial/homogen dan menyusun rekomendasi bisnis yang terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun daftar batasan model CTMC pelanggan beserta uji validasi sebelum mengambil keputusan bisnis.</p>
  <h4>Poin bahasan</h4><ul><li>Audit asumsi: sifat tanpa memori, homogenitas musiman, dan tidak adanya perbedaan segmen pelanggan</li><li>Uji validasi silang dengan data aktual bulan ke-3 dan bulan ke-6</li><li>Prioritas intervensi: membandingkan penurunan q_{12} (berhenti dari pasif) vs kenaikan q_{10} (pulih)</li><li>Penutup benang merah seluruh 18 bab Buku 30</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Model CTMC berfungsi sebagai tolok ukur analitik yang transparan; keputusan operasional wajib didahului validasi proyeksi P(t) terhadap kohor uji dan analisis sensitivitas laju.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit akhir: (1) bandingkan prediksi proporsi p(3) terhadap realisasi historis; (2) bila deviasi besar pada bulan tertentu, cek efek musiman atau heterogenitas; (3) laporkan rentang proyeksi dengan skenario laju pesimis dan optimis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji sensitivitas menunjukkan bila kampanye retensi memfokuskan penurunan laju Pasif-&gt;Berhenti (q_{12}) dari 0,20 ke 0,10/bulan, T_baru = [[-0,25; 0,20], [0,30; -0,40]] memiliki det(T_baru) = 0,100 - 0,060 = 0,040 (turun dari 0,065), sehingga masa aktif rata-rata dari awal Aktif melonjak dari 7,6923 menjadi 0,40/0,040 = 10,0000 bulan (naik 30,0%). Rekomendasi kuat: prioritaskan pencegahan churn di fase Pasif. Latihan: Susun paragraf evaluasi batasan model saat kohor pelanggan berasal dari dua saluran promosi berbeda.</p>
  <h4>Batas Cakupan</h4><p>Kajian lebih lanjut dengan kovariat pelanggan (multi-state regression) berada di ranah Statistika Lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 30 dan mengarahkan pembaca ke model kelahiran-mati pada Buku 31. Sumber: Norris (1997) §3.4 &amp; §3.5; Ross (2023) §6.4 &amp; §6.7.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan hasil proyeksi eksak 6 desimal seolah-olah bebas dari ketidakpastian estimasi data dan asumsi homogenitas.</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ol>
<li><strong>Norris, J. R. (1997/1998).</strong> <em>Markov Chains</em>. Cambridge University Press. ISBN 978-0-521-63396-3 (pbk) / 978-0-521-48181-6 (hbk). <a href="https://www.cambridge.org/core/books/markov-chains/A3F966B10633A32C8F06F37158031739">Cambridge University Press</a>. Bagian rujukan: Bab 2 (Continuous-time Markov chains I: Q-matrix, hold-and-jump, persamaan Kolmogorov maju dan mundur, eksponensial matriks) dan Bab 3 (Continuous-time Markov chains II: hitting times, distribusi invarian, reversibilitas, konvergensi).</li>
<li><strong>Ross, S. M. (2023).</strong> <em>Introduction to Probability Models</em> (Ed. 13). Elsevier / Academic Press. ISBN 978-0-443-18761-2. <a href="https://www.stonybrook.edu/ams/academics/graduate/grad-courses/ams-550.html">Stony Brook University Syllabus</a>. Bagian rujukan: Bab 6 (Continuous-Time Markov Chains: §6.1–§6.2 definisi dan waktu tahan eksponensial, §6.4 persamaan Kolmogorov, §6.5 distribusi batas, §6.6 keterbalikan waktu, §6.7 uniformisasi).</li>
<li><strong>Durrett, R. (2016).</strong> <em>Essentials of Stochastic Processes</em> (Ed. 3). Springer. ISBN 978-3-319-45613-3 / 978-3-319-45614-0. <a href="https://www.biblio.com/9783319833316">Biblio / Springer</a>. Bagian rujukan: Bab 4 (Continuous-Time Markov Chains: §4.1 definisi dan contoh, §4.2 matriks laju dan persamaan transisi, §4.3 perilaku batas dan waktu tempuh pertama).</li>
</ol>
