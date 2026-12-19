<h1>Pemrograman Dinamis untuk Model Bersuku</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA / 08. Matematika Terapan / 04. Jaringan, Proyek, dan Pemrograman Dinamis / Buku 26</p>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Buku 26 membahas pemrograman dinamis (dynamic programming) untuk masalah optimasi bertahap/bersuku: prinsip optimalitas Bellman, dekomposisi tahap-keadaan-keputusan, rekursi mundur dan maju, alokasi sumber daya diskrit, masalah knapsack, jaringan terpendek asiklik, perencanaan persediaan multi-periode, penggantian mesin, serta batasan kutukan dimensi (curse of dimensionality). Penjadwalan dua mesin dan aturan Johnson dibahas pada Buku 27, penjadwalan multimesin pada Buku 28, sedangkan program linear kontinu menjadi cakupan cabang 03.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Bellman, R. E. (1957). <em>Dynamic Programming</em>. Princeton University Press.</li>
  <li><strong>[S2]</strong> Hillier, F. S., &amp; Lieberman, G. J. <em>Introduction to Operations Research</em> (bab Dynamic Programming).</li>
  <li><strong>[S3]</strong> Winston, W. L. <em>Operations Research: Applications and Algorithms</em> (Ch. 18, Deterministic Dynamic Programming).</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan Keputusan Bersuku</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara memecah persoalan optimasi kompleks menjadi urutan submasalah bertahap yang saling terhubung melalui keadaan (state).</p>

  <details>
  <summary><h3>A. Masalah dipecah bertahap</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menjelaskan bagaimana persoalan optimasi majemuk dapat diuraikan menjadi beberapa tahap keputusan berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana persoalan optimasi majemuk dapat diuraikan menjadi beberapa tahap keputusan berurutan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian tahap keputusan (stage) dan hubungan antar-tahap; Perbandingan enumerasi langsung terhadap pemecahan bertahap; Ilustrasi permainan 20 batang korek api dari belakang [S3]. Rujukan: [S3] Ch. 18.1, [S2], [S3], [S1], [S2], [S3] Ch. 18.4, [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemrograman dinamis (PD) adalah teknik optimasi yang memecah masalah keputusan majemuk menjadi urutan submasalah lebih kecil bernama tahap ($t=1,2,\dots,T$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$F(s_0) = \operatorname{opt}_{x_1,\dots,x_T} \phi(r_1, r_2, \dots, r_T)$$. Prosedur pengerjaan: 1) Identifikasi berapa kali keputusan harus diambil secara berurutan.; 2) Tentukan informasi minimum yang perlu dibawa dari satu tahap ke tahap berikutnya.; 3) Susun hubungan biaya atau manfaat langsung pada tiap tahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada permainan 20 batang korek api (ambil 1–3 batang, pengambil batang terakhir kalah), posisi kalah adalah 1, 5, 9, 13, 17. Mulai dari 20, pemain pertama mengambil 3 batang agar menyisakan 17 bagi lawan. <strong>Latihan:</strong> Tentukan langkah pertama yang menjamin kemenangan bila awalnya tersedia 14 batang korek api dengan aturan ambil 1–3 batang.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks gagasan keputusan bersuku dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 1 dan mendukung pembahasan lanjutan pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Pola bilangan 1, 5, 9, 13, 17 mengikuti aritmetika modulo 4 (bersisa 1).</p>
  </details>

  <details>
  <summary><h3>B. Tahap, keadaan, dan keputusan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Membedakan ketiga unsur dasar model PD: tahap ($t$), keadaan ($s_t$), dan variabel keputusan ($x_t$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ketiga unsur dasar model PD: tahap ($t$), keadaan ($s_t$), dan variabel keputusan ($x_t$).</p>
  <h4>Poin bahasan</h4>
  <p>Definisi formal tahap, ruang keadaan $S_t$, dan himpunan keputusan layak $X_t(s_t)$; Fungsi transisi keadaan $s_{t+1} = T_t(s_t, x_t)$; Syarat Markovian: masa depan hanya bergantung pada keadaan saat ini. Rujukan: [S3] Ch. 18.1, [S2], [S3], [S1], [S2], [S3] Ch. 18.4, [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan $s_t \in S_t$ merangkum seluruh informasi riwayat yang relevan untuk mengambil keputusan $x_t \in X_t(s_t)$ pada tahap $t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$s_{t+1} = T_t(s_t, x_t), \quad x_t \in X_t(s_t)$$. Prosedur pengerjaan: 1) Daftarkan indeks tahap $t$ (waktu, lokasi, atau nomor proyek).; 2) Pilih variabel keadaan $s_t$ yang paling ringkas namun cukup (sifat Markov).; 3) Tuliskan aturan perpindahan $T_t(s_t, x_t)$ menuju tahap berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada alokasi anggaran Rp4 miliar untuk 3 proyek: tahap $t \in \{1,2,3\}$ adalah indeks proyek, keadaan $s_t \in \{0,1,2,3,4\}$ adalah sisa anggaran, dan keputusan $x_t \in \{0,\dots,s_t\}$ adalah dana yang diberikan ke proyek $t$, dengan transisi $s_{t+1} = s_t - x_t$. <strong>Latihan:</strong> Sebutkan tahap, keadaan, keputusan, dan fungsi transisi untuk masalah penentuan rute terpendek dari kota A ke kota E melalui 3 kota antara.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks gagasan keputusan bersuku dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 1 dan mendukung pembahasan lanjutan pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Keadaan yang terlalu rinci memperbesar tabel PD secara eksponensial.</p>
  </details>

  <details>
  <summary><h3>C. Kontribusi tahap dan tujuan total</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Merumuskan fungsi imbalan/biaya tahap $r_t(s_t, x_t)$ serta fungsi tujuan akumulatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan fungsi imbalan/biaya tahap $r_t(s_t, x_t)$ serta fungsi tujuan akumulatif.</p>
  <h4>Poin bahasan</h4>
  <p>Kontribusi aditif $\sum r_t(s_t, x_t)$ vs multiplikatif $\prod r_t(s_t, x_t)$; Kriteria minimasi biaya vs maksimasi laba; Keterpisahan fungsi tujuan (separability). Rujukan: [S3] Ch. 18.1, [S2], [S3], [S1], [S2], [S3] Ch. 18.4, [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontribusi tahap $r_t(s_t, x_t)$ adalah nilai langsung (biaya, jarak, laba, atau peluang) yang diperoleh ketika memilih $x_t$ pada keadaan $s_t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$Z = \sum_{t=1}^{T} r_t(s_t, x_t) \quad \text{atau} \quad Z = \prod_{t=1}^{T} r_t(s_t, x_t)$$. Prosedur pengerjaan: 1) Pastikan satuan kontribusi sama di seluruh tahap.; 2) Periksa apakah tujuan total dapat dihitung ulang dari $r_t$ dan nilai sisa $f_{t+1}$.; 3) Untuk model keandalan multiplikatif, pastikan seluruh $r_t \ge 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada sistem 2 subsistem seri berbiaya total 40 unit (pilihan 10, 20, atau 30 per subsistem), tujuan multiplikatifnya adalah memaksimalkan $p_1(b_1) p_2(b_2)$. Hasil optimum Python: $b_1 = 20$, $b_2 = 20$ dengan keandalan 0,560. <strong>Latihan:</strong> Bandingkan nilai $p_1(20) p_2(20)$ terhadap alokasi $(10,30)$ dan $(30,10)$ menggunakan tabel di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks gagasan keputusan bersuku dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 1 dan mendukung pembahasan lanjutan pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Logaritma dapat mengubah fungsi tujuan multiplikatif positif menjadi aditif.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan PD dengan pemrograman linear</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Membandingkan asumsi dan domain penerapan pemrograman dinamis terhadap pemrograman linear (PL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan asumsi dan domain penerapan pemrograman dinamis terhadap pemrograman linear (PL).</p>
  <h4>Poin bahasan</h4>
  <p>Linearitas dan divisibilitas pada PL vs diskrit/non-linear pada PD; Tidak ada satu algoritma tunggal PD (kerangka berpikir, bukan matriks baku); Keunggulan PD untuk variabel bulat dan fungsi bertangga. Rujukan: [S3] Ch. 18.1, [S2], [S3], [S1], [S2], [S3] Ch. 18.4, [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PL menyelesaikan satu sistem linier kontinu serentak, sedangkan PD menyelesaikan keluarga submasalah diskrit atau non-linear secara berurutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$x_t \in \mathbb{Z}_{\ge 0} \text{ atau } f_t(x_t) \text{ non-linear tanpa merusak rekursi Bellman}$$. Prosedur pengerjaan: 1) Periksa apakah fungsi tujuan atau kendala mengandung fungsi tak linear.; 2) Periksa apakah variabel keputusan wajib bilangan bulat kecil.; 3) Pilih PD bila tahap sedikit dan ruang keadaan terbatas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Fungsi laba Proyek 1 pada anggaran diskrit $[0,1,2,3,4]$ adalah $[0,3,5,6,7]$ yang cekung dan diskrit. PD langsung mengolah tabel nilai tersebut tanpa memerlukan aproksimasi linear seperti pada PL. <strong>Latihan:</strong> Jelaskan mengapa masalah knapsack 0-1 tidak tepat diselesaikan dengan PL kontinu tanpa pembulatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks gagasan keputusan bersuku dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 1 dan mendukung pembahasan lanjutan pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Pada masalah besar dengan puluhan kendala kontinu, PL jauh lebih efisien daripada PD.</p>
  </details>

  <details>
  <summary><h3>E. Contoh pengantar empat tahap</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengamati anatomi satu model jaringan empat tahap secara utuh dari awal hingga akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengamati anatomi satu model jaringan empat tahap secara utuh dari awal hingga akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Representasi graf asiklik berlapis; Daftar busur dan bobot biaya antar-lapis; Enumerasi pembanding sebagai verifikasi awal. Rujukan: [S3] Ch. 18.1, [S2], [S3], [S1], [S2], [S3] Ch. 18.4, [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model <em>stagecoach</em> empat tahap memetakan pemilihan rute biaya minimum dari simpul asal A ke simpul tujuan E melewati lapisan B, C, dan D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$f_1(A) = \min \{ c(A, B_1) + f_2(B_1),\; c(A, B_2) + f_2(B_2) \}$$. Prosedur pengerjaan: 1) Gambar simpul per tahap dari kiri (asal) ke kanan (tujuan).; 2) Cantumkan bobot setiap busur yang layak.; 3) Siapkan ruang pencatatan nilai optimal $f_t(s_t)$ dan keputusan terbaik $x_t^*(s_t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada jaringan 4 tahap dengan bobot $c(A,B_1)=3, c(A,B_2)=5$ dan sisa jarak terbaik $f_2(B_1)=8, f_2(B_2)=7$, diperoleh $f_1(A) = \min(3+8, 5+7) = 11$ dengan rute optimal $A \to B1 \to C2 \to D2 \to E$. <strong>Latihan:</strong> Hitung biaya rute alternatif $A \to B_2 \to C_3 \to D_1 \to E$ dan bandingkan terhadap rute optimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks gagasan keputusan bersuku dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 1 dan mendukung pembahasan lanjutan pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Banyaknya jalur penuh membesar cepat, sedangkan PD cukup mengevaluasi setiap busur sekali.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Prinsip Optimalitas Bellman</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan fondasi teoretis PD berupa prinsip optimalitas Bellman, sifat keterpisahan, dan persamaan fungsional rekursif.</p>

  <details>
  <summary><h3>A. Bunyi prinsip optimalitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menyatakan prinsip optimalitas Bellman secara verbal dan memahami implikasi praktisnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan prinsip optimalitas Bellman secara verbal dan memahami implikasi praktisnya.</p>
  <h4>Poin bahasan</h4>
  <p>Rumusan asli Bellman (1957); Subkebijakan dari kebijakan optimal harus tetap optimal; Mengapa keputusan masa lalu tidak mengubah sisa terbaik dari keadaan kini. Rujukan: [S1], [S2], [S1], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip optimalitas Bellman menyatakan: apa pun keadaan awal dan keputusan pertama yang diambil, sisa keputusan harus membentuk kebijakan optimal bagi keadaan hasil keputusan pertama tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Jika } (x_1^*, x_2^*, \dots, x_T^*) \text{ optimal dari } s_1, \text{ maka } (x_2^*, \dots, x_T^*) \text{ optimal dari } s_2 = T_1(s_1, x_1^*).$$. Prosedur pengerjaan: 1) Uji apakah keputusan masa kini menyembunyikan informasi masa lalu yang memengaruhi biaya sisa.; 2) Jika ya, perluas definisi keadaan $s_t$ hingga sifat Markov terpenuhi.; 3) Jika tidak, terapkan rekursi Bellman secara sah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada rute optimal $A \to B1 \to C2 \to D2 \to E$ bernilai 11, subrute dari $B_1$ ke $E$ bernilai $f_2(B_1) = 8$. Apabila ada jalur lain dari $B_1$ ke $E$ berbiaya 6, maka total dari $A$ akan turun menjadi 9 sehingga bertentangan dengan keoptimalan rute semula. <strong>Latihan:</strong> Berikan satu contoh masalah keputusan yang melanggar prinsip optimalitas jika variabel keadaannya dipilih terlalu sempit.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks prinsip optimalitas bellman dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 1 dan mendukung pembahasan lanjutan pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Pelanggaran prinsip optimalitas hampir selalu berasal dari definisi keadaan yang belum Markovian.</p>
  </details>

  <details>
  <summary><h3>B. Syarat keterpisahan dan monotonisitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Memverifikasi dua syarat matematis agar persamaan rekursi Bellman selalu sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi dua syarat matematis agar persamaan rekursi Bellman selalu sah.</p>
  <h4>Poin bahasan</h4>
  <p>Keterpisahan (separability) fungsi tujuan; Monotonisitas fungsi penggabung $g(r_t, f_{t+1})$; Kegagalan rekursi pada fungsi non-monoton. Rujukan: [S1], [S2], [S1], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tujuan bersifat terpisah bila kontribusi tahap $t$ dan sisa tahap $t+1..T$ dapat digabung melalui fungsi $g_t(r_t, \psi_{t+1})$, dan bersifat monoton bila peningkatan $\psi_{t+1}$ tidak menurunkan nilai gabungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\phi_t(r_t,\dots,r_T) = g_t\big(r_t, \phi_{t+1}(r_{t+1},\dots,r_T)\big), \quad \frac{\partial g_t}{\partial \psi} \ge 0$$. Prosedur pengerjaan: 1) Tuliskan fungsi penggabung $g_t$ secara eksplisit.; 2) Periksa tanda turunan atau arah perbandingan terhadap argumen kedua.; 3) Waspadai tanda negatif pada fungsi multiplikatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk biaya aditif $g(r, \psi) = r + \psi$, monotonisitas selalu berlaku untuk semua bilangan real $r$. Sebaliknya, pada perkalian $g(r, \psi) = r \cdot \psi$ dengan $r = -2$, nilai $\psi$ yang lebih besar justru menghasilkan gabungan lebih kecil sehingga prinsip Bellman naif gagal. <strong>Latihan:</strong> Tunjukkan apakah fungsi penggabung $g(r, \psi) = \max(r, \psi)$ memenuhi syarat keterpisahan dan monotonisitas.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks prinsip optimalitas bellman dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 1 dan mendukung pembahasan lanjutan pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Masalah <em>bottleneck path</em> (meminimalkan bobot busur maksimum) memenuhi Bellman karena $\max(r,\psi)$ monoton.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan fungsional Bellman</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menurunkan persamaan fungsional rekursif beserta kondisi batas terminal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan fungsional rekursif beserta kondisi batas terminal.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk minimasi dan bentuk maksimasi; Kondisi batas $f_{T+1}(s_{T+1}) = 0$ atau nilai sisa terminal; Notasi keputusan optimal $x_t^*(s_t)$. Rujukan: [S1], [S2], [S1], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan fungsional Bellman menghubungkan nilai optimal tahap $t$ terhadap nilai optimal tahap $t+1$ yang telah dihitung terlebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$f_t(s_t) = \min_{x_t \in X_t(s_t)} \{ r_t(s_t, x_t) + f_{t+1}(T_t(s_t, x_t)) \}, \quad f_{T+1}(s_{T+1}) = 0$$. Prosedur pengerjaan: 1) Tetapkan nilai batas pada tahap akhir $T+1$.; 2) Tuliskan domain seluruh keadaan $s_t \in S_t$ pada tahap $t$.; 3) Hitung seluruh kandidat $x_t$ dan simpan nilai optimal beserta pilihan pemenangnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada tahap 4 jaringan <em>stagecoach</em>, $f_4(D_1) = 3 + 0 = 3$ dan $f_4(D_2) = 4 + 0 = 4$. Hasil ini langsung menjadi masukan tahap 3 untuk mencari $f_3(C_1), f_3(C_2), f_3(C_3)$. <strong>Latihan:</strong> Tuliskan persamaan Bellman untuk masalah maksimasi keuntungan 3 tahap dengan kondisi batas terminal bernilai $v(s_4)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks prinsip optimalitas bellman dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 1 dan mendukung pembahasan lanjutan pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu bedakan simbol nilai fungsi ($f_t$) dan simbol kebijakan ($x_t^*$).</p>
  </details>

  <details>
  <summary><h3>D. Bukti singkat lewat kontradiksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menjelaskan logika pembuktian bahwa rekursi Bellman pasti menghasilkan optimum global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan logika pembuktian bahwa rekursi Bellman pasti menghasilkan optimum global.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi solusi optimal global yang melanggar nilai rekursif; Subtitusi subsolusi lebih baik untuk menurunkan biaya; Induksi mundur dari tahap $T$ ke tahap $1$. Rujukan: [S1], [S2], [S1], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti kontradiksi memastikan tidak ada kebijakan layak yang lebih baik daripada kebijakan yang dibangun dari persamaan Bellman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Jika } \exists \tilde{X}_{t+1} \text{ dengan } \psi(\tilde{X}_{t+1}) \lt f_{t+1}(s_{t+1}), \text{ maka } r_t + \psi(\tilde{X}_{t+1}) \lt r_t + f_{t+1}(s_{t+1}).$$. Prosedur pengerjaan: 1) Buktikan dasar induksi pada tahap terakhir $t=T$.; 2) Asumsikan $f_{t+1}(s_{t+1})$ optimal bagi semua $s_{t+1}$.; 3) Simpulkan bahwa memilih $\min_{x_t} \{r_t + f_{t+1}\}$ menjamin keoptimalan $f_t(s_t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada tahap 3 untuk simpul $C_2$: jalur $C_2 \to D_2 \to E$ memberi $2 + 4 = 6$, sedangkan $C_2 \to D_1 \to E$ memberi $6 + 3 = 9$. Karena $D_1, D_2$ sudah optimal, tidak mungkin ada jalur dari $C_2$ ke $E$ bernilai kurang dari 6. <strong>Latihan:</strong> Tuliskan argumen induksi satu langkah untuk membuktikan $f_2(B_1) = 8$ benar-benar optimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks prinsip optimalitas bellman dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 1 dan mendukung pembahasan lanjutan pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Induksi hanya sah bila tidak ada siklus negatif pada graf keadaan.</p>
  </details>

  <details>
  <summary><h3>E. Submasalah tumpang tindih</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengenali pola <em>overlapping subproblems</em> yang membedakan PD dari <em>divide and conquer</em> biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola <em>overlapping subproblems</em> yang membedakan PD dari <em>divide and conquer</em> biasa.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan pohon rekursi naif terhadap tabel memoization; Jumlah pemanggilan ulang fungsi Fibonacci naif; Penghematan kompleksitas waktu melalui tabel. Rujukan: [S1], [S2], [S1], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah memiliki submasalah tumpang tindih apabila submasalah dengan pasangan $(t, s_t)$ yang sama muncul berulang kali dalam pohon keputusan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Fibonacci: } F(n) = F(n-1) + F(n-2) \implies T_{\text{naif}}(n) = O(\varphi^n) \text{ vs } T_{\text{PD}}(n) = O(n)$$. Prosedur pengerjaan: 1) Gambar pohon rekursi hingga kedalaman 4.; 2) Tandai simpul berulang yang memiliki argumen identik.; 3) Simpan hasil hitung pertama di larik atau kamus agar tidak dihitung ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Menghitung $F(10)$ secara rekursif naif memicu 177 pemanggilan fungsi, padahal dengan PD (tabulasi dari $F(0)$ hingga $F(10)$) hanya diperlukan 11 langkah pengisian tabel. <strong>Latihan:</strong> Hitung banyaknya pemanggilan rekursif naif untuk $F(6)$ dengan melukis pohon pemanggilannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks prinsip optimalitas bellman dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 1 dan mendukung pembahasan lanjutan pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Semakin banyak submasalah yang bertumpuk, semakin besar keuntungan efisiensi PD.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Rekursi Mundur (Backward Recursion)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendalami metode rekursi mundur dari tahap terminal ke tahap awal dengan penyusunan tabel kerja yang rapi.</p>

  <details>
  <summary><h3>A. Pola kerja dari tahap akhir</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Melaksanakan urutan perhitungan rekursi mundur dari tahap $T$ menuju tahap $1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melaksanakan urutan perhitungan rekursi mundur dari tahap $T$ menuju tahap $1$.</p>
  <h4>Poin bahasan</h4>
  <p>Penentuan kondisi batas $f_{T+1}=0$; Pengisian tabel tahap demi tahap secara menurun; Mengapa rekursi mundur paling umum pada buku ajar RO [S2]. Rujukan: [S2], [S2], [S3], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekursi mundur menghitung $f_T(s_T)$ terlebih dahulu, lalu menggunakan hasilnya untuk mengisi $f_{T-1}(s_{T-1})$ hingga mencapai keadaan awal $s_1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$t = T, T-1, \dots, 1: \quad f_t(s_t) = \operatorname{opt}_{x_t} \{ r_t(s_t, x_t) + f_{t+1}(s_{t+1}) \}$$. Prosedur pengerjaan: 1) Bangun tabel terpisah untuk setiap tahap $t$.; 2) Jadikan baris sebagai keadaan $s_t$ dan kolom sebagai keputusan $x_t$.; 3) Catat kolom dua terakhir berisi $f_t(s_t)$ dan $x_t^*(s_t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada tahap 3 <em>stagecoach</em>, kita mendapat $f_3(C_1)=7$ (ke $D_1$ atau $D_2$ sama-sama 7), $f_3(C_2)=6$ (ke $D_2$), dan $f_3(C_3)=6$ (ke $D_1$). Nilai ini siap dipakai di tahap 2. <strong>Latihan:</strong> Susun tabel tahap 2 untuk simpul $B_1$ dan $B_2$ dengan menggunakan hasil $f_3$ di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rekursi mundur (backward recursion) dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 2 dan mendukung pembahasan lanjutan pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Simpan semua pemenang seri (tie) bila ingin melaporkan seluruh rute optimal alternatif.</p>
  </details>

  <details>
  <summary><h3>B. Anatomi tabel keputusan tahap</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menyusun tabel kerja PD yang mudah diaudit tanpa salah baca baris atau kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel kerja PD yang mudah diaudit tanpa salah baca baris atau kolom.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur kolom: $s_t$, kandidat $x_t$, nilai $r_t + f_{t+1}$, $f_t^*(s_t)$, $x_t^*(s_t)$; Menandai sel tak layak dengan tanda strip (—); Verifikasi ulang sebelum pindah ke tahap sebelumnya. Rujukan: [S2], [S2], [S3], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel keputusan tahap membakukan setiap substitusi $r_t(s_t, x_t) + f_{t+1}(s_{t+1})$ agar seluruh evaluasi kandidat tampak transparan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Sel}(s_t, x_t) = r_t(s_t, x_t) + f_{t+1}(T_t(s_t, x_t))$$. Prosedur pengerjaan: 1) Tuliskan rumus di atas kolom evaluasi.; 2) Coret atau tandai (—) untuk setiap $x_t$ yang melanggar kendala $X_t(s_t)$.; 3) Lingkari nilai terbaik pada setiap baris $s_t$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk proyek alokasi anggaran pada tahap 2 dengan sisa $s_2=3$: kandidat $x_2=0 \to 0+6=6$, $x_2=1 \to 2+5=7$, $x_2=2 \to 4+1=5$, $x_2=3 \to 7+0=7$. Nilai optimal $f_2(3) = 7$ dengan pemenang seri $x_2^* \in \{1, 3\}$. <strong>Latihan:</strong> Isilah baris $s_2=4$ pada tabel tahap 2 masalah alokasi anggaran tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rekursi mundur (backward recursion) dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 2 dan mendukung pembahasan lanjutan pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Tanda strip membantu mencegah pengambilan nilai 0 semu pada transisi tak layak.</p>
  </details>

  <details>
  <summary><h3>C. Penelusuran balik kebijakan optimal</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Membaca ulang urutan keputusan optimal $(x_1^*, x_2^*, \dots, x_T^*)$ setelah $f_1(s_1)$ diperoleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca ulang urutan keputusan optimal $(x_1^*, x_2^*, \dots, x_T^*)$ setelah $f_1(s_1)$ diperoleh.</p>
  <h4>Poin bahasan</h4>
  <p>Mulai dari keadaan awal $s_1$ menuju $s_T$; Pemakaian fungsi transisi $s_{t+1} = T_t(s_t, x_t^*)$; Verifikasi total kontribusi dari keputusan hasil lacak. Rujukan: [S2], [S2], [S3], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penelusuran kebijakan berjalan maju dari tahap $1$ ke tahap $T$ dengan mengikuti catatan $x_t^*(s_t)$ yang tersimpan pada tiap tabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$s_1 \xrightarrow{x_1^*(s_1)} s_2 \xrightarrow{x_2^*(s_2)} \dots \xrightarrow{x_T^*(s_T)} s_{T+1}$$. Prosedur pengerjaan: 1) Baca $x_1^*$ untuk keadaan awal $s_1$.; 2) Hitung $s_2 = T_1(s_1, x_1^*)$.; 3) Ulangi sampai tahap $T$ lalu jumlahkan kembali $r_t(s_t, x_t^*)$ sebagai cek silang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada masalah alokasi anggaran Rp4 miliar: $f_1(4) = 10$, lalu $x_1^* = 2 \implies s_2 = 2$, $x_2^* = 0 \implies s_3 = 2$, $x_3^* = 2$. Cek: $5 + 0 + 5 = 10$. <strong>Latihan:</strong> Lakukan pengecekan silang bila ada solusi seri alternatif pada masalah alokasi anggaran di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rekursi mundur (backward recursion) dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 2 dan mendukung pembahasan lanjutan pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan penjumlahan saat <em>traceback</em> langsung terbongkar oleh cek silang.</p>
  </details>

  <details>
  <summary><h3>D. Menangani solusi optimal alternatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengidentifikasi dan melaporkan seluruh kebijakan optimal ketika terjadi nilai seri (<em>tie</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi dan melaporkan seluruh kebijakan optimal ketika terjadi nilai seri (<em>tie</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Tanda seri pada kolom $x_t^*(s_t)$; Pohon percabangan solusi optimal ganda; Pertimbangan kualitatif untuk memilih satu kebijakan. Rujukan: [S2], [S2], [S3], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi optimal alternatif muncul apabila dua atau lebih keputusan $x_t$ pada keadaan $s_t$ menghasilkan nilai $f_t(s_t)$ yang persis sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$X_t^*(s_t) = \arg\min_{x_t \in X_t(s_t)} \{ r_t(s_t, x_t) + f_{t+1}(s_{t+1}) \}$$. Prosedur pengerjaan: 1) Catat seluruh anggota himpunan $X_t^<em>(s_t)$, bukan hanya yang pertama.; 2) Telusuri setiap cabang secara terpisah saat </em>traceback*.; 3) Pilih kebijakan akhir dengan pertimbangan risiko atau keluwesan lapangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada simpul $C_1$ masalah <em>stagecoach</em>, jalur $C_1 \to D_1 \to E$ memberi $4+3=7$ dan $C_1 \to D_2 \to E$ memberi $3+4=7$. Keduanya wajib dicatat sebagai $x_3^*(C_1) \in \{D_1, D_2\}$. <strong>Latihan:</strong> Tuliskan dampak bisnis jika manajer memilih rute yang menggunakan simpul dengan risiko kemacetan lebih rendah di antara dua rute seri.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rekursi mundur (backward recursion) dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 2 dan mendukung pembahasan lanjutan pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan <em>tie</em> dapat menutup opsi operasional yang lebih aman.</p>
  </details>

  <details>
  <summary><h3>E. Penalti kendala tak layak</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menggunakan konstanta penalti $M$ besar untuk menjaga batas kendala saat implementasi algoritmik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan konstanta penalti $M$ besar untuk menjaga batas kendala saat implementasi algoritmik.</p>
  <h4>Poin bahasan</h4>
  <p>Representasi $\infty$ atau $-\infty$ bagi keputusan tak layak; Pemilihan $M$ yang aman terhadap luapan numerik; Membedakan biaya 0 dengan larangan transisi. Rujukan: [S2], [S2], [S3], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam implementasi tabel atau kode, keputusan tak layak diberi nilai $+\infty$ pada masalah minimasi dan $-\infty$ pada masalah maksimasi agar tidak pernah terpilih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$r_t(s_t, x_t) = \begin{cases} c(s_t, x_t), & x_t \in X_t(s_t) \\ +\infty, & x_t \notin X_t(s_t) \end{cases}$$. Prosedur pengerjaan: 1) Identifikasi batas atas atau bawah setiap keadaan.; 2) Tetapkan penalti $M$ jauh lebih besar dari jumlah maksimum semua biaya.; 3) Periksa apakah hasil akhir $f_1(s_1) \ge M$; jika ya, masalah tidak layak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada perencanaan produksi berkapasitas gudang $I_{\text{maks}} = 4$, keputusan yang menghasilkan stok akhir $I_{\text{end}} = 5$ langsung diberi penalti $+\infty$ sehingga tidak masuk daftar kandidat. <strong>Latihan:</strong> Jelaskan risiko penggunaan angka $M=100$ pada jaringan yang total biaya jalurnya dapat mencapai 150.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rekursi mundur (backward recursion) dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 2 dan mendukung pembahasan lanjutan pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan <code>float('inf')</code> dalam Python agar aman dari kesalahan estimasi $M$.</p>
  </details>

  <details>
  <summary><h3>F. Uji balik dan verifikasi akhir</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.F pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menyusun prosedur audit singkat untuk memastikan tabel PD bebas kekeliruan hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun prosedur audit singkat untuk memastikan tabel PD bebas kekeliruan hitung.</p>
  <h4>Poin bahasan</h4>
  <p>Cek konsistensi arah opt (min vs max); Uji kembali satu jalur sampel secara enumeratif; Pengecekan batas dimensi tabel. Rujukan: [S2], [S2], [S3], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi akhir membandingkan nilai $f_1(s_1)$ hasil rekursi terhadap evaluasi manual kebijakan yang dihasilkan pada <em>traceback</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\sum_{t=1}^{T} r_t(s_t, x_t^*) \stackrel{?}{=} f_1(s_1)$$. Prosedur pengerjaan: 1) Hitung ulang seluruh $r_t$ pada kebijakan optimal langsung dari data soal.; 2) Pastikan setiap $x_t^*$ berada dalam $X_t(s_t)$.; 3) Pastikan transisi $s_{t+1}$ sesuai batas domain keadaan tahap $t+1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Cek akhir untuk jaringan <em>stagecoach</em>: rute $A \to B1 \to C2 \to D2 \to E$ memiliki bobot $3 + 2 + 2 + 4 = 11$, sama persis dengan $f_1(A) = 11$. <strong>Latihan:</strong> Lakukan cek silang terhadap total biaya solusi optimal inventori 3 periode bila $I_1=0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rekursi mundur (backward recursion) dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 2 dan mendukung pembahasan lanjutan pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Audit dua arah menangkap 95 persen kesalahan salin angka antar-tabel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Rekursi Maju (Forward Recursion)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pendekatan rekursi maju dari tahap awal ke tahap akhir serta kriteria pemilihan arah rekursi.</p>

  <details>
  <summary><h3>A. Pola kerja dari tahap awal</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menurunkan persamaan fungsional rekursi maju dari $t=1$ hingga $t=T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan fungsional rekursi maju dari $t=1$ hingga $t=T$.</p>
  <h4>Poin bahasan</h4>
  <p>Makna $g_t(s_{t+1})$ sebagai biaya terbaik mencapai keadaan $s_{t+1}$; Kondisi batas awal $g_0(s_1) = 0$; Hubungan dengan algoritma jarak terpendek DAG. Rujukan: [S2], [S2], [S3], [S3] Ch. 18.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekursi maju mendefinisikan nilai optimal sebagai biaya terbaik untuk <em>tiba</em> di keadaan $s_{t+1}$ dari keadaan awal $s_1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$g_t(s_{t+1}) = \min_{s_t: (s_t,s_{t+1}) \in E} \{ g_{t-1}(s_t) + r_t(s_t, s_{t+1}) \}, \quad g_0(s_1) = 0$$. Prosedur pengerjaan: 1) Mulai dari keadaan awal yang diketahui nilainya 0.; 2) Perbarui semua keadaan pada tahap berikutnya menggunakan busur masuk.; 3) Catat pendahulu optimal untuk pelacakan balik dari tahap akhir ke awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada jaringan <em>stagecoach</em>, rekursi maju memberi $g_1(B_1)=3, g_1(B_2)=5$; lalu $g_2(C_2)=\min(3+2, 5+5)=5$; $g_3(D_2)=\min(7+3, 5+2, 6+5)=7$; akhirnya $g_4(E)=\min(8+3, 7+4)=11$. <strong>Latihan:</strong> Hitung nilai $g_2(C_1)$ dan $g_2(C_3)$ dengan rekursi maju pada jaringan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rekursi maju (forward recursion) dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 3 dan mendukung pembahasan lanjutan pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Rekursi maju terasa lebih alami saat waktu akhir $T$ belum pasti.</p>
  </details>

  <details>
  <summary><h3>B. Kesetaraan hasil maju dan mundur</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Membuktikan bahwa kedua arah rekursi menghasilkan nilai optimum global yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa kedua arah rekursi menghasilkan nilai optimum global yang identik.</p>
  <h4>Poin bahasan</h4>
  <p>Kedua metode mengeksplorasi himpunan jalur layak yang sama; Perbedaan hanya pada arah pembaruan tabel dan arah <em>traceback</em>; Contoh numerik pembanding. Rujukan: [S2], [S2], [S3], [S3] Ch. 18.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah deterministik asiklik yang memenuhi keterpisahan, nilai optimum $g_T(s_{T+1}^*)$ selalu sama dengan $f_1(s_1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\min_{s_{T+1}} g_T(s_{T+1}) = \min_{s_1} f_1(s_1)$$. Prosedur pengerjaan: 1) Susun kedua tabel secara berdampingan untuk satu kasus kecil.; 2) Bandingkan nilai akhir di simpul ujung.; 3) Bandingkan rute hasil <em>traceback</em> kedua arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Baik rekursi mundur ($f_1(A)=11$) maupun rekursi maju ($g_4(E)=11$) mengidentifikasi rute optimal yang sama, yaitu $A \to B1 \to C2 \to D2 \to E$. <strong>Latihan:</strong> Bandingkan jumlah operasi penjumlahan pada rekursi maju dan mundur untuk jaringan simetris 4 tahap.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rekursi maju (forward recursion) dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 3 dan mendukung pembahasan lanjutan pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Pilihan arah tidak memengaruhi keoptimalan, hanya memengaruhi kemudahan perumusan.</p>
  </details>

  <details>
  <summary><h3>C. Kapan rekursi maju lebih unggul</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengidentifikasi situasi praktis yang menguntungkan penggunaan rekursi maju.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi situasi praktis yang menguntungkan penggunaan rekursi maju.</p>
  <h4>Poin bahasan</h4>
  <p>Horizon waktu fleksibel atau dapat diperpanjang; Keadaan awal tunggal sedangkan keadaan akhir beragam; Penerapan pada perencanaan stok Wagner-Whitin. Rujukan: [S2], [S2], [S3], [S3] Ch. 18.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekursi maju lebih efisien bila nilai horizon $T$ kemungkinan bertambah di masa depan karena hasil tahap $1..T$ tetap dapat dipakai ulang tanpa menghitung dari nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Tambah tahap } T+1: \text{ cukup hitung } g_{T+1}(s_{T+2}) \text{ dari } g_T(s_{T+1}).$$. Prosedur pengerjaan: 1) Periksa apakah keputusan bergantung pada sisa waktu atau waktu yang sudah berlalu.; 2) Periksa apakah analisis sensitivitas perubahan $T$ dibutuhkan.; 3) Gunakan rekursi maju jika analisis perpanjangan horizon sering dilakukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada perencanaan produksi 3 bulan yang tiba-tiba diperpanjang menjadi 4 bulan, tabel rekursi maju $g_1, g_2, g_3$ tetap sah dan kita cukup menambah satu tabel $g_4$. <strong>Latihan:</strong> Jelaskan mengapa rekursi mundur perlu dihitung ulang seluruhnya jika kondisi terminal berubah.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rekursi maju (forward recursion) dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 3 dan mendukung pembahasan lanjutan pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Pada PD stokastik, rekursi mundur tetap menjadi standar karena ekspektasi dihitung dari belakang.</p>
  </details>

  <details>
  <summary><h3>D. Pelacakan pendahulu (backpointer)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengelola pencatatan simpul pendahulu pada rekursi maju agar rute optimal mudah direkonstruksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelola pencatatan simpul pendahulu pada rekursi maju agar rute optimal mudah direkonstruksi.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur peta <code>prev[s_{t+1}]</code>; Urutan pembalikan daftar (reverse path); Menghindari penimpaan pointer saat pembaruan paralel. Rujukan: [S2], [S2], [S3], [S3] Ch. 18.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Backpointer</em> menyimpan keadaan $s_t^*$ yang memberikan nilai minimum saat tiba di $s_{t+1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{prev}(s_{t+1}) = \arg\min_{s_t} \{ g_{t-1}(s_t) + r_t(s_t, s_{t+1}) \}$$. Prosedur pengerjaan: 1) Inisialisasi <code>prev[s_1] = None</code>.; 2) Setiap kali menemukan biaya masuk lebih kecil, perbarui <code>g</code> dan <code>prev</code> sekaligus.; 3) Setelah mencapai tujuan, ikuti <code>prev</code> mundur ke <code>s_1</code> lalu balik urutannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk tiba di $E$, <code>prev[E] = D2</code>, <code>prev[D2] = C2</code>, <code>prev[C2] = B1</code>, <code>prev[B1] = A</code>. Saat dibalik diperoleh rute $A \to B_1 \to C_2 \to D_2 \to E$. <strong>Latihan:</strong> Tuliskan daftar <code>prev</code> untuk seluruh simpul tahap $C$ dan $D$ pada jaringan <em>stagecoach</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rekursi maju (forward recursion) dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 3 dan mendukung pembahasan lanjutan pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah nilai <code>g</code> tanpa ikut memperbarui <code>prev</code> adalah sumber <em>bug</em> klasik.</p>
  </details>

  <details>
  <summary><h3>E. Contoh tabel maju inventori</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menyusun rekursi maju ringkas untuk memilih bulan pemesanan produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rekursi maju ringkas untuk memilih bulan pemesanan produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya setel (setup) tetap dan biaya simpan linier; Keputusan periode produksi terakhir yang melayani permintaan hingga $t$; Perbandingan terhadap pemesanan setiap bulan. Rujukan: [S2], [S2], [S3], [S3] Ch. 18.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model lot-sizing sederhana tanpa batas gudang, suatu pesanan pada periode $j$ memenuhi penuh permintaan periode $j, j+1, \dots, t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$g(t) = \min_{1 \le j \le t} \left\{ g(j-1) + K + \sum_{k=j}^{t} c d_k + h \sum_{k=j}^{t} (k-j) d_k \right\}$$. Prosedur pengerjaan: 1) Mulai dari $g(0)=0$.; 2) Evaluasi semua pilihan titik pesan terakhir $j \in \{1,\dots,t\}$.; 3) Ambil biaya terkecil dan simpan $j^*(t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk permintaan $[2, 3, 2]$, setup $K=5$, biaya unit $c=1$, simpan $h=1$: $g(1)=5+2=7$; $g(2)=\min(7+5+3,\; 0+5+5+3)=13$; $g(3)=\min(13+5+2,\; 7+5+5+2,\; 0+5+7+3+4)=19$. <strong>Latihan:</strong> Bandingkan nilai $g(3)=19$ terhadap kebijakan memesan terpisah di tiap bulan (tanpa biaya simpan).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rekursi maju (forward recursion) dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 3 dan mendukung pembahasan lanjutan pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Kebijakan memesan terpisah menghasilkan biaya $3 \times 5 + 7 = 22$, lebih mahal 3 satuan daripada $g(3)=19$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Pemodelan Tahap dan Keadaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan menerjemahkan masalah nyata ke dalam kerangka tahap, keadaan, keputusan, dan transisi PD.</p>

  <details>
  <summary><h3>A. Seni memilih definisi tahap</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menentukan partisi masalah menjadi urutan tahap yang alami dan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan partisi masalah menjadi urutan tahap yang alami dan sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap berbasis waktu (periode/tahun); Tahap berbasis urutan objek (barang/proyek); Tahap berbasis lapisan spasial (jaringan berlapis). Rujukan: [S2], [S3], [S1], [S2], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap merepresentasikan satu posisi dalam urutan pengambilan keputusan, bukan selalu satuan waktu kronologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$t \in \{1, 2, \dots, T\}$$. Prosedur pengerjaan: 1) Cari struktur berurutan yang paling alami dalam pernyataan soal.; 2) Pastikan setiap keputusan hanya berlaku pada satu tahap.; 3) Hindari membagi tahap terlalu halus bila tidak menambah ketepatan model.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada masalah knapsack 4 barang berkapasitas 7 kg, tidak ada unsur waktu sama sekali, namun nomor barang $t=1,2,3,4$ bertindak sebagai tahap keputusan apakah barang ke-$t$ dimuat atau ditinggalkan. <strong>Latihan:</strong> Usulkan definisi tahap yang paling tepat untuk masalah penyusunan jadwal penggantian bus selama 5 tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pemodelan tahap dan keadaan dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 4 dan mendukung pembahasan lanjutan pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Definisi tahap yang tepat menyederhanakan persamaan transisi secara drastis.</p>
  </details>

  <details>
  <summary><h3>B. Menjaga sifat Markov pada keadaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Memastikan variabel keadaan merangkum seluruh informasi masa lalu yang memengaruhi keputusan mendatang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan variabel keadaan merangkum seluruh informasi masa lalu yang memengaruhi keputusan mendatang.</p>
  <h4>Poin bahasan</h4>
  <p>Uji kecukupan keadaan; Menambah dimensi keadaan bila biaya bergantung pada riwayat; Trade-off antara keakuratan dan ukuran tabel. Rujukan: [S2], [S3], [S1], [S2], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan memenuhi sifat Markov jika distribusi biaya dan transisi masa depan hanya bergantung pada $(t, s_t, x_t)$, bukan pada jalur yang dilalui sebelum mencapai $s_t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Transisi dan biaya di tahap } t..T \perp (s_1,\dots,s_{t-1}) \mid s_t$$. Prosedur pengerjaan: 1) Tanyakan informasi apa yang dibutuhkan untuk menghitung biaya tahap ini tanpa melihat tabel lalu.; 2) Jika masih memerlukan data tahap sebelumnya, masukkan data tersebut ke vektor keadaan.; 3) Sederhanakan kembali jika sebagian komponen tidak berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada penggantian mesin, biaya perawatan tahun depan bergantung pada <em>umur mesin</em> saat ini, bukan tahun pembelian semata. Maka keadaan yang tepat adalah umur mesin $a_t$, bukan hanya status 'memiliki mesin'. <strong>Latihan:</strong> Sebutkan variabel keadaan tambahan yang diperlukan bila terdapat diskon pengiriman ketika total barang mencapai 10 unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pemodelan tahap dan keadaan dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 4 dan mendukung pembahasan lanjutan pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Setiap penambahan satu variabel keadaan akan mengalikan ukuran tabel dengan jumlah nilainya.</p>
  </details>

  <details>
  <summary><h3>C. Mengurangi ukuran ruang keadaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menerapkan penyederhanaan matematis agar ruang keadaan lebih ringkas dan cepat dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan penyederhanaan matematis agar ruang keadaan lebih ringkas dan cepat dihitung.</p>
  <h4>Poin bahasan</h4>
  <p>Skala unit (mis. kelipatan Rp10 juta menjadi 1 unit); Eliminasi keadaan tak mungkin dicapai (<em>reachability</em>); Memanfaatkan simetri masalah. Rujukan: [S2], [S3], [S1], [S2], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi keadaan memangkas simpul $(t, s_t)$ yang tidak mungkin dicapai dari keadaan awal atau dapat digabung melalui perubahan skala satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$s_t' = s_t / \Delta s, \quad \Delta s = \gcd(\text{semua ukuran dan kapasitas})$$. Prosedur pengerjaan: 1) Cari faktor persekutuan terbesar (FPB) dari kapasitas dan bobot.; 2) Bagilah semua ukuran dengan FPB tersebut.; 3) Buang keadaan yang berada di luar rentang layak $[s_{\min}, s_{\max}]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika kapasitas gudang 400 ton dan tiap pengiriman selalu kelipatan 50 ton, menggunakan satuan 50 ton memangkas ukuran tabel keadaan dari 401 baris menjadi hanya 9 baris. <strong>Latihan:</strong> Hitung penghematan ukuran tabel pada masalah knapsack berkapasitas 1.000 gram jika berat setiap barang kelipatan 25 gram.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pemodelan tahap dan keadaan dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 4 dan mendukung pembahasan lanjutan pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Reduksi skala tidak mengubah solusi optimal selama FPB dipilih secara tepat.</p>
  </details>

  <details>
  <summary><h3>D. Bentuk variabel keputusan layak</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Merumuskan himpunan keputusan layak $X_t(s_t)$ secara presisi di setiap tahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan himpunan keputusan layak $X_t(s_t)$ secara presisi di setiap tahap.</p>
  <h4>Poin bahasan</h4>
  <p>Kendala kapasitas bawah dan atas; Kendala integrality diskrit; Batas permintaan yang harus terpenuhi. Rujukan: [S2], [S3], [S1], [S2], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan $X_t(s_t)$ membatasi keputusan agar transisi $s_{t+1} = T_t(s_t, x_t)$ selalu jatuh di dalam ruang keadaan yang sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$X_t(s_t) = \{ x_t \in D_t \mid T_t(s_t, x_t) \in S_{t+1} \}$$. Prosedur pengerjaan: 1) Tuliskan kendala fisik (stok tidak negatif, dana tidak melebihi sisa).; 2) Gabungkan batas produksi dan batas gudang menjadi satu selang $[x_{\min}, x_{\max}]$.; 3) Periksa kasus tepi saat $X_t(s_t)$ kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada produksi periode 2 ($d_2=3$, kapasitas gudang $I_{\max}=4$) dengan stok awal $I_2=1$, syarat $0 \le I_2 + x_2 - 3 \le 4$ menghasilkan $2 \le x_2 \le 6$. <strong>Latihan:</strong> Tentukan himpunan keputusan layak $X_3(I_3)$ bila $d_3=2$, $I_{\max}=4$, dan diinginkan stok akhir $I_4=0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pemodelan tahap dan keadaan dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 4 dan mendukung pembahasan lanjutan pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan batas $X_t$ sering membuat model menerima solusi dengan persediaan negatif.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa pemodelan PD</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menggunakan daftar periksa lima langkah sebelum memulai perhitungan tabel numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan daftar periksa lima langkah sebelum memulai perhitungan tabel numerik.</p>
  <h4>Poin bahasan</h4>
  <p>Validasi konsistensi satuan biaya; Validasi kondisi batas awal dan terminal; Uji mini satu skenario sederhana. Rujukan: [S2], [S3], [S1], [S2], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa pemodelan memastikan model PD sudah konsisten secara dimensi, logika transisi, dan syarat Bellman sebelum dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Model lengkap} = (T, \{S_t\}, \{X_t\}, \{T_t\}, \{r_t\}, f_{T+1})$$. Prosedur pengerjaan: 1) Tuliskan keenam komponen model secara eksplisit.; 2) Cek satu lintasan acak untuk memastikan tidak ada loncatan indeks.; 3) Konfirmasi apakah kriteria adalah minimasi atau maksimasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada model alokasi 3 proyek, kelengkapan tuple dicek: $T=3$, $S_t=\{0..4\}$, $X_t(s)=\{0..s\}$, $T_t(s,x)=s-x$, $r_t=\text{laba}_t(x)$, dan $f_4(s)=0$. <strong>Latihan:</strong> Lengkapi keenam tuple model PD untuk masalah pendakian bukit berbiaya bahan bakar minimum dengan tangki maksimum 10 liter.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pemodelan tahap dan keadaan dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 4 dan mendukung pembahasan lanjutan pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Waktu 2 menit di tahap pemodelan menghemat revisi tabel berulang kali.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Jaringan Terpendek Berlapis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan PD secara mendalam pada graf asiklik terarah (DAG) dan jaringan transportasi berlapis.</p>

  <details>
  <summary><h3>A. Pengurutan topologis DAG</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengurutkan simpul graf asiklik terarah sehingga seluruh busur mengarah dari indeks kecil ke besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan simpul graf asiklik terarah sehingga seluruh busur mengarah dari indeks kecil ke besar.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi graf asiklik terarah (DAG); Syarat ketiadaan siklus agar PD berlaku; Pengurutan berlapis dari simpul asal ke tujuan. Rujukan: [S2], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengurutan topologis memastikan ketika simpul $v$ dievaluasi, seluruh simpul pendahulu $u$ (pada rekursi maju) atau penerus $w$ (pada rekursi mundur) sudah memiliki nilai optimal final.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\forall (u, v) \in E \implies \operatorname{ord}(u) \lt \operatorname{ord}(v)$$. Prosedur pengerjaan: 1) Identifikasi simpul tanpa busur masuk (in-degree 0).; 2) Tempatkan simpul tersebut di lapisan awal lalu hapus busur keluarnya.; 3) Ulangi hingga semua simpul terurut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada graf <em>stagecoach</em>, urutan topologis alaminya adalah $A, B_1, B_2, C_1, C_2, C_3, D_1, D_2, E$ karena setiap busur selalu berpindah satu lapis ke kanan. <strong>Latihan:</strong> Jelaskan mengapa metode ini berhenti jika terdapat siklus berarah $B_1 \to C_2 \to B_1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks jaringan terpendek berlapis dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 5 dan mendukung pembahasan lanjutan pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Jika terdapat siklus tanpa bobot negatif, gunakan algoritma Dijkstra; jika ada bobot negatif, gunakan Bellman-Ford.</p>
  </details>

  <details>
  <summary><h3>B. Rute terpendek biaya negatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menunjukkan bahwa PD tetap sah pada DAG walaupun terdapat bobot busur negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa PD tetap sah pada DAG walaupun terdapat bobot busur negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Keuntungan terhadap Dijkstra yang melarang bobot negatif; Tidak mungkin ada siklus negatif karena graf asiklik; Contoh aplikasi diskon atau subsidi rute. Rujukan: [S2], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada DAG, bobot busur negatif diperbolehkan tanpa menimbulkan tak hingga negatif karena setiap lintasan pasti berakhir di simpul terminal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$f(u) = \min_{(u,v) \in E} \{ c(u,v) + f(v) \}, \quad c(u,v) \in \mathbb{R}$$. Prosedur pengerjaan: 1) Pastikan tidak ada siklus sama sekali dalam graf.; 2) Terapkan rekursi mundur atau maju persis seperti bobot positif.; 3) Catat apakah ada nilai total biaya akhir yang negatif (surplus bersih).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika busur $B_1 \to C_2$ diubah mendapat subsidi sehingga $c(B_1,C_2)=-1$, maka $f_2(B_1) = \min(4+7, -1+6, 6+6) = 5$ dan total rute $A \to B_1 \to C_2 \to D_2 \to E$ turun menjadi $3+5=8$. <strong>Latihan:</strong> Hitung kembali biaya total rute jika subsidi juga diberikan pada $C_3 \to D_1$ sebesar $c=-2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks jaringan terpendek berlapis dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 5 dan mendukung pembahasan lanjutan pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Dijkstra akan gagal pada bobot negatif, tetapi PD pada DAG tetap eksak 100%.</p>
  </details>

  <details>
  <summary><h3>C. Rute terpanjang pada DAG</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Membalik operator $\min$ menjadi $\max$ untuk mencari lintasan kritis atau keuntungan maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membalik operator $\min$ menjadi $\max$ untuk mencari lintasan kritis atau keuntungan maksimum.</p>
  <h4>Poin bahasan</h4>
  <p>Konversi langsung persamaan Bellman untuk maksimasi; Hubungan dengan CPM (Critical Path Method); Kondisi batas $f_{\text{tujuan}} = 0$. Rujukan: [S2], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan terpanjang pada DAG menggunakan struktur identik dengan lintasan terpendek, cukup mengganti $\min$ menjadi $\max$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$f(u) = \max_{(u,v) \in E} \{ c(u,v) + f(v) \}$$. Prosedur pengerjaan: 1) Urutkan simpul secara topologis.; 2) Gunakan tanda $-\infty$ untuk busur yang tidak ada.; 3) Telusuri simpul pemenang $\max$ sebagai jalur kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dengan bobot jaringan <em>stagecoach</em> yang sama, memaksimalkan total bobot memberi $f_3(C_1)=7, f_3(C_2)=9, f_3(C_3)=9$; lalu $f_2(B_1)=\max(4+7, 2+9, 6+9)=15$; $f_2(B_2)=\max(3+7, 5+9, 1+9)=14$; sehingga $f_1(A)=\max(3+15, 5+14)=19$ melalui $A \to B_2 \to C_2 \to D_1 \to E$. <strong>Latihan:</strong> Verifikasi jumlah bobot jalur $A \to B_2 \to C_2 \to D_1 \to E$ langsung dari daftar busur.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks jaringan terpendek berlapis dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 5 dan mendukung pembahasan lanjutan pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan jalur terpanjang pada graf <em>bersiklus</em> adalah masalah NP-hard.</p>
  </details>

  <details>
  <summary><h3>D. Kompleksitas waktu evaluasi DAG</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menghitung kompleksitas waktu PD pada jaringan berlapis dibanding enumerasi seluruh jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kompleksitas waktu PD pada jaringan berlapis dibanding enumerasi seluruh jalur.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya $O(|V| + |E|)$ karena setiap busur dievaluasi tepat sekali; Pertumbuhan eksponensial jumlah jalur pada jaringan padat; Efisiensi ruang memori. Rujukan: [S2], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PD pada DAG bekerja dalam waktu linear terhadap jumlah simpul $|V|$ dan busur $|E|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$T = O(|V| + |E|)$$. Prosedur pengerjaan: 1) Hitung total simpul $|V|$ dan busur $|E|$ dalam jaringan.; 2) Bandingkan $|E|$ dengan perkalian jumlah simpul antar-lapis (total jalur).; 3) Gunakan matriks ketetanggaan atau daftar ketetanggaan sesuai kepadatan graf.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada jaringan <em>stagecoach</em> di atas, $|V|=9$ dan $|E|=16$, sehingga PD cukup mengecek 16 penjumlahan. Untuk jaringan 10 lapis berisi 5 simpul per lapis, terdapat $5^9 \approx 1,95$ juta jalur, tetapi PD hanya mengecek sekitar 200 busur. <strong>Latihan:</strong> Hitung selisih antara jumlah jalur penuh dan jumlah busur pada jaringan 5 lapis dengan 4 simpul di tiap lapis dalam.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks jaringan terpendek berlapis dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 5 dan mendukung pembahasan lanjutan pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Daftar ketetanggaan (<em>adjacency list</em>) meminimalkan memori pada graf jarang.</p>
  </details>

  <details>
  <summary><h3>E. Rute dengan kendala sumber daya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Memperluas keadaan jaringan menjadi pasangan $(v, b)$ untuk menangani batas waktu atau biaya tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperluas keadaan jaringan menjadi pasangan $(v, b)$ untuk menangani batas waktu atau biaya tambahan.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk masalah <em>Resource-Constrained Shortest Path</em>; Transisi dua dimensi $(v, b) \to (w, b - \tau(v,w))$; Peningkatan ukuran tabel akibat parameter sumber daya. Rujukan: [S2], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila rute harus memenuhi anggaran waktu $B$, simpul saja tidak cukup; keadaan harus diperluas menjadi $(v, b)$ dengan $b$ sisa anggaran waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$f(v, b) = \min_{(v,w) \in E,\; \tau(v,w) \le b} \{ c(v,w) + f(w, b - \tau(v,w)) \}$$. Prosedur pengerjaan: 1) Tetapkan batas waktu maksimum $B$ dalam bilangan bulat.; 2) Buang busur yang waktu tempuhnya melebihi sisa waktu $b$.; 3) Bandingkan biaya minimum untuk seluruh $b \in \{0,\dots,B\}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika rute termurah berbiaya 11 memerlukan 12 jam sedangkan batas maksimal adalah 10 jam, perluasan keadaan $(v,b)$ akan otomatis menyaring rute 12 jam dan memilih rute tercepat berikutnya yang layak. <strong>Latihan:</strong> Tuliskan persamaan transisi bila selain anggaran waktu ada pula batas minimal berhenti di 1 kota istirahat.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks jaringan terpendek berlapis dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 5 dan mendukung pembahasan lanjutan pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Ini adalah contoh klasik di mana sifat Markov dipulihkan lewat penambahan satu komponen keadaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Masalah Knapsack 0-1</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas formulasi PD untuk masalah tas punggung biner (0-1 knapsack) beserta tabel pengisian dan pelacakan barang.</p>

  <details>
  <summary><h3>A. Formulasi model knapsack 0-1</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Merumuskan fungsi tujuan, kendala kapasitas, dan variabel biner masalah knapsack 0-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan fungsi tujuan, kendala kapasitas, dan variabel biner masalah knapsack 0-1.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai $v_i$, berat $w_i$, dan kapasitas maksimum $W$; Keputusan biner $x_i \in \{0, 1\}$; Mengapa heuristik rasio nilai/berat (<em>greedy</em>) bisa gagal. Rujukan: [S2], [S3], [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah knapsack 0-1 memilih subset barang yang memaksimalkan total nilai tanpa melampaui kapasitas berat $W$, dengan setiap barang maksimal diambil sekali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\max \sum_{i=1}^{n} v_i x_i \quad \text{s.t.} \quad \sum_{i=1}^{n} w_i x_i \le W,\; x_i \in \{0,1\}$$. Prosedur pengerjaan: 1) Daftarkan tabel berat dan nilai untuk setiap barang.; 2) Hitung rasio $v_i/w_i$ sekadar sebagai pembanding intuisi.; 3) Tetapkan kapasitas bilangan bulat $W$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dengan $W=7$ dan 4 barang $(w,v)$: $(2,3), (3,5), (4,6), (5,8)$, PD menghasilkan nilai optimum 11 melalui pemilihan Barang 2, Barang 3. <strong>Latihan:</strong> Uji apakah metode serakah (<em>greedy</em>) berdasarkan rasio $v_i/w_i$ juga memperoleh nilai 11 pada data tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks masalah knapsack 0-1 dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 6 dan mendukung pembahasan lanjutan pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Strategi <em>greedy</em> optimal pada <em>fractional knapsack</em>, tetapi tidak menjamin optimal pada knapsack 0-1.</p>
  </details>

  <details>
  <summary><h3>B. Rekursi tabel dua dimensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menurunkan rumus pengisian tabel <code>dp[i][w]</code> baris demi baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus pengisian tabel <code>dp[i][w]</code> baris demi baris.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus dasar <code>dp[0][w] = 0</code> dan <code>dp[i][0] = 0</code>; Pilihan tidak ambil (<code>dp[i-1][w]</code>) vs ambil (<code>dp[i-1][w-w_i] + v_i</code>); Syarat $w_i \le w$ sebelum membandingkan. Rujukan: [S2], [S3], [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sel <code>dp[i][w]</code> menyimpan nilai maksimum yang dapat dicapai dari $i$ barang pertama dengan sisa kapasitas $w$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{{dp}}[i][w] = \begin{cases} \text{{dp}}[i-1][w], & w_i \gt w \\ \max\big(\text{{dp}}[i-1][w],\; v_i + \text{{dp}}[i-1][w-w_i]\big), & w_i \le w \end{cases}$$. Prosedur pengerjaan: 1) Inisialisasi baris 0 dengan nol seluruhnya.; 2) Untuk setiap barang $i$ dan kapasitas $w=0..W$, salin nilai atas bila $w_i > w$.; 3) Jika $w_i \le w$, bandingkan nilai atas dengan opsi memasukkan barang $i$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada barang 2 ($w_2=3, v_2=5$) dan kapasitas $w=5$: opsi tidak ambil memberi <code>dp[1][5]=3</code>, opsi ambil memberi $5 + \text{dp}[1][2] = 5+3=8$. Maka <code>dp[2][5] = 8</code>. <strong>Latihan:</strong> Hitung nilai <code>dp[3][6]</code> dan <code>dp[4][7]</code> menggunakan rumus yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks masalah knapsack 0-1 dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 6 dan mendukung pembahasan lanjutan pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Nilai akhir <code>dp[n][W]</code> selalu berada di sudut kanan bawah tabel.</p>
  </details>

  <details>
  <summary><h3>C. Pelacakan barang terpilih</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menentukan barang mana saja yang masuk ke dalam tas dari tabel <code>dp[i][w]</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan barang mana saja yang masuk ke dalam tas dari tabel <code>dp[i][w]</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Bandingkan <code>dp[i][w]</code> terhadap <code>dp[i-1][w]</code>; Pengurangan kapasitas $w \leftarrow w - w_i$ saat barang diambil; Berhenti ketika $i=0$ atau $w=0$. Rujukan: [S2], [S3], [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Apabila <code>dp[i][w]</code> berbeda dari <code>dp[i-1][w]</code>, berarti barang ke-$i$ pasti dipilih pada solusi optimal tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Jika } \text{{dp}}[i][w] \neq \text{{dp}}[i-1][w]: \text{ ambil } i,\; w \leftarrow w - w_i$$. Prosedur pengerjaan: 1) Mulai dari posisi sudut $(i=n, w=W)$.; 2) Jika nilai sama dengan baris di atasnya, barang tidak diambil ($i \leftarrow i-1$).; 3) Jika berbeda, catat barang $i$ dan kurangi $w$ sebesar $w_i$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dari <code>dp[4][7] = 11</code>: dibandingkan <code>dp[3][7] = 11</code>, bernilai sama sehingga Barang 4 tidak diambil; lacak balik memperoleh Barang 2, Barang 3 (total berat $3+4=7$, nilai $5+6=11$). <strong>Latihan:</strong> Periksa apakah kombinasi Barang 2 dan Barang 3 juga menghasilkan nilai 11 dengan berat total 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks masalah knapsack 0-1 dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 6 dan mendukung pembahasan lanjutan pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Jika dua kombinasi memberi nilai sama, pilihan <em>traceback</em> bergantung pada aturan perbandingan (<code>></code> vs <code>>=</code>).</p>
  </details>

  <details>
  <summary><h3>D. Kompleksitas semu-polinomial</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Membedakan kompleksitas $O(nW)$ yang semu-polinomial terhadap kompleksitas polinomial sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kompleksitas $O(nW)$ yang semu-polinomial terhadap kompleksitas polinomial sejati.</p>
  <h4>Poin bahasan</h4>
  <p>Ketergantungan pada besaran numerik $W$, bukan hanya jumlah bit $\log W$; Perbandingan dengan enumerasi $O(2^n)$; Optimasi memori menjadi larik 1D. Rujukan: [S2], [S3], [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma PD knapsack berjalan dalam waktu $O(nW)$ yang disebut semu-polinomial (<em>pseudo-polynomial</em>) karena $W$ dapat membesar eksponensial terhadap panjang input biner.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Waktu} = O(nW), \quad \text{Ruang} = O(nW) \text{ (atau } O(W) \text{ terkompresi)}$$. Prosedur pengerjaan: 1) Gunakan larik 1D `dp[w]` jika hanya membutuhkan nilai optimum akhir.; 2) Iterasikan $w$ secara *menurun* dari $W$ ke $w_i$ agar satu barang tidak terpakai dua kali.; 3) Gunakan teknik skala/pembulatan bila $W$ sangat besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n=30$ barang dan $W=100$, enumerasi butuh $2^{30} \approx 10^9$ operasi, sedangkan tabel PD hanya butuh $30 \times 100 = 3.000$ operasi. Namun jika $W=10^9$, tabel PD menjadi terlalu besar. <strong>Latihan:</strong> Jelaskan mengapa iterasi $w$ naik dari $w_i$ ke $W$ pada larik 1D justru memecahkan <em>unbounded knapsack</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks masalah knapsack 0-1 dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 6 dan mendukung pembahasan lanjutan pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Arah perulangan $w$ menentukan apakah barang boleh dipilih berulang atau hanya sekali.</p>
  </details>

  <details>
  <summary><h3>E. Variasi knapsack tak terbatas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menyesuaikan rekursi PD ketika setiap jenis barang boleh dimuat lebih dari satu kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan rekursi PD ketika setiap jenis barang boleh dimuat lebih dari satu kali.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan transisi: <code>dp[i][w-w_i]</code> bukan <code>dp[i-1][w-w_i]</code>; Aplikasi pemotongan bahan (cutting stock 1D); Kemudahan menggunakan larik 1D tunggal. Rujukan: [S2], [S3], [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>unbounded knapsack</em>, variabel keputusan berubah dari biner $\{0,1\}$ menjadi bilangan bulat non-negatif $x_i \in \mathbb{Z}_{\ge 0}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{{dp}}[w] = \max_{i: w_i \le w} \{ v_i + \text{{dp}}[w - w_i] \}$$. Prosedur pengerjaan: 1) Tetapkan `dp[0] = 0`.; 2) Hitung berurutan dari kapasitas $w=1$ hingga $W$.; 3) Uji semua jenis barang yang beratnya tidak melebihi $w$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dengan barang sama $(2,3), (3,5), (4,6), (5,8)$ tetapi boleh diulang untuk $W=7$: mengambil Barang 1 dua kali dan Barang 2 sekali ($2+2+3=7$) memberi nilai $3+3+5=11$. <strong>Latihan:</strong> Tentukan nilai maksimum <em>unbounded knapsack</em> untuk $W=6$ dengan barang yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks masalah knapsack 0-1 dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 6 dan mendukung pembahasan lanjutan pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Pada masalah penukaran koin minimum, struktur <em>unbounded</em> digunakan dengan mengganti $\max$ menjadi $\min$.</p>
  </details>

  <details>
  <summary><h3>F. Uji kasus knapsack ganda</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.F pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengulas singkat tantangan knapsack dua kendala (berat dan volume).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengulas singkat tantangan knapsack dua kendala (berat dan volume).</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan menjadi tiga indeks $(i, w, u)$; Lonjakan ukuran memori $O(nWU)$; Contoh pembatasan ruang bagasi. Rujukan: [S2], [S3], [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan kendala volume $U$ mengharuskan penambahan satu dimensi baru pada tabel sehingga menjadi <code>dp[i][w][u]</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{{dp}}[i][w][u] = \max\big(\text{{dp}}[i-1][w][u],\; v_i + \text{{dp}}[i-1][w-w_i][u-u_i]\big)$$. Prosedur pengerjaan: 1) Periksa apakah kedua kendala aktif secara bersamaan.; 2) Bagi kedua kendala dengan FPB masing-masing untuk menghemat memori.; 3) Pertimbangkan *branch and bound* jika $W \cdot U$ terlalu besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila $n=20, W=50, U=40$, ukuran tabel 3D mencapai $20 \times 51 \times 41 = 41.820$ sel—masih ringan di komputer modern, tetapi tidak lagi praktis untuk hitungan manual. <strong>Latihan:</strong> Hitung perkiraan jumlah sel bila ditambah kendala ketiga berupa batas biaya $C=100$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks masalah knapsack 0-1 dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 6 dan mendukung pembahasan lanjutan pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lonjakan dimensi ini menjadi pengantar langsung ke pembahasan kutukan dimensi di bab berikutnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Alokasi Sumber Daya Diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan PD pada pembagian modal, tenaga kerja, atau armada ke beberapa proyek dengan fungsi imbalan non-linear.</p>

  <details>
  <summary><h3>A. Model alokasi multi-proyek</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Memodelkan pembagian anggaran $B$ ke $N$ proyek dengan tabel imbalan diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan pembagian anggaran $B$ ke $N$ proyek dengan tabel imbalan diskrit.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi aditivitas antar-proyek; Ketidakharusan proporsionalitas (imbalan cekung/bertangga); Kendala total $\sum x_k \le B$. Rujukan: [S2], [S3], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alokasi sumber daya PD memilih jumlah bulat $x_k$ bagi setiap proyek $k$ untuk memaksimalkan total manfaat dari anggaran terbatas $B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\max \sum_{k=1}^{N} r_k(x_k) \quad \text{s.t.} \quad \sum_{k=1}^{N} x_k \le B,\; x_k \in \mathbb{Z}_{\ge 0}$$. Prosedur pengerjaan: 1) Susun tabel matriks imbalan $r_k(x)$ untuk $x=0..B$.; 2) Pastikan satuan $x$ seragam bagi seluruh proyek.; 3) Tetapkan tahap $k=N$ sebagai titik awal rekursi mundur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada contoh 3 proyek dengan anggaran $B=4$ miliar, matriks imbalan adalah P1: $[0,3,5,6,7]$, P2: $[0,2,4,7,8]$, P3: $[0,1,5,6,7]$. Hasil PD memberi total laba maksimum 10 miliar. <strong>Latihan:</strong> Tentukan apakah menyisakan anggaran ($x_1+x_2+x_3 \lt 4$) pernah menguntungkan bila semua $r_k(x)$ monoton naik.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks alokasi sumber daya diskrit dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 7 dan mendukung pembahasan lanjutan pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Selama $r_k(x)$ tak menurun, optimalitas selalu tercapai dengan menghabiskan seluruh anggaran.</p>
  </details>

  <details>
  <summary><h3>B. Substitusi mundur tiga proyek</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menjalankan perhitungan tabel tahap 3, 2, dan 1 secara lengkap untuk kasus 3 proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan perhitungan tabel tahap 3, 2, dan 1 secara lengkap untuk kasus 3 proyek.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap 3 langsung menyalin kolom $r_3(s_3)$; Tahap 2 menggabungkan $r_2(x_2) + f_3(s_2-x_2)$; Tahap 1 mengevaluasi khusus $s_1=B$. Rujukan: [S2], [S3], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap terakhir pada rekursi mundur tidak memerlukan optimasi bila $r_3$ monoton naik karena seluruh sisa $s_3$ diberikan ke proyek 3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$f_2(s_2) = \max_{0 \le x_2 \le s_2} \{ r_2(x_2) + f_3(s_2 - x_2) \}$$. Prosedur pengerjaan: 1) Isi $f_3(s_3) = r_3(s_3)$ untuk $s_3=0..B$.; 2) Isi $f_2(s_2)$ untuk seluruh $s_2=0..B$.; 3) Pada tahap 1, cukup hitung satu baris saja yaitu $s_1=B$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Hasil lengkap: $f_2 = [0, 2, 5, 7, 9]$ dan $f_1(4) = 10$. Pada tahap 1, $x_1^*=2$ menyisakan $s_2=2$; tahap 2 memilih $x_2^*=0$ menyisakan $s_3=2$; proyek 3 menerima $x_3^*=2$. <strong>Latihan:</strong> Bandingkan alokasi optimal tersebut dengan alokasi merata $(1,1,2)$ atau $(2,1,1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks alokasi sumber daya diskrit dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 7 dan mendukung pembahasan lanjutan pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Pada tahap 1, menghitung baris selain $s_1=B$ hanya diperlukan jika ingin analisis sensitivitas anggaran.</p>
  </details>

  <details>
  <summary><h3>C. Analisis sensitivitas anggaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Membaca nilai marginal tambahan anggaran langsung dari tabel tahap 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca nilai marginal tambahan anggaran langsung dari tabel tahap 1.</p>
  <h4>Poin bahasan</h4>
  <p>Keuntungan menghitung seluruh $f_1(s_1)$ untuk $s_1=0..B$; Konsep nilai bayangan diskrit (<em>marginal return</em>); Titik jenuh investasi. Rujukan: [S2], [S3], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih $\Delta f_1(s) = f_1(s) - f_1(s-1)$ mengukur tambahan laba bersih dari setiap satu satuan anggaran ekstra.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\Delta f_1(s) = f_1(s) - f_1(s-1)$$. Prosedur pengerjaan: 1) Lengkapi seluruh baris $s_1=0..B$ pada tahap 1.; 2) Hitung selisih antar-baris berurutan.; 3) Bandingkan $\Delta f_1(s)$ dengan biaya modal per unit untuk menentukan anggaran terbaik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Nilai $f_1(s)$ untuk $s=0..4$ adalah [0, 3, 5, 8, 10]. Tambahan dari 3 ke 4 miliar memberi kenaikan $2$ miliar, lebih kecil daripada kenaikan 1 ke 2 miliar. <strong>Latihan:</strong> Bila biaya pinjaman modal adalah 1,5 miliar per unit anggaran, tentukan besar anggaran ideal yang sebaiknya dipinjam.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks alokasi sumber daya diskrit dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 7 dan mendukung pembahasan lanjutan pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Analisis sensitivitas PD tidak memerlukan pemecahan ulang tabel dari nol.</p>
  </details>

  <details>
  <summary><h3>D. Alokasi keandalan multiplikatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menerapkan PD untuk memaksimalkan peluang keberhasilan sistem seri dengan anggaran terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan PD untuk memaksimalkan peluang keberhasilan sistem seri dengan anggaran terbatas.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi tujuan $\prod p_k(b_k)$; Perubahan operasi penjumlahan menjadi perkalian; Peluang sistem meningkat dengan alokasi redundansi. Rujukan: [S2], [S3], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem seri yang terdiri atas $N$ subsistem, keandalan total adalah hasil kali peluang tiap subsistem sehingga rekursi Bellman memakai perkalian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$f_k(s_k) = \max_{b_k \le s_k} \{ p_k(b_k) \cdot f_{k+1}(s_k - b_k) \}$$. Prosedur pengerjaan: 1) Pastikan semua $p_k(b_k) \in [0, 1]$.; 2) Tetapkan kondisi batas terminal $f_{N+1}(s) = 1$ (bukan 0!).; 3) Kalikan kontribusi tahap dengan nilai sisa optimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada sistem 2 subsistem dengan anggaran 40 unit: $p_1(10)=0,60; p_1(20)=0,80; p_1(30)=0,90$ dan $p_2(10)=0,50; p_2(20)=0,70; p_2(30)=0,85$. Hasil optimum adalah alokasi $(20, 20)$ dengan keandalan 0,560. <strong>Latihan:</strong> Mengapa kondisi batas $f_{N+1}=0$ akan menghancurkan perhitungan pada model multiplikatif?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks alokasi sumber daya diskrit dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 7 dan mendukung pembahasan lanjutan pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Identitas perkalian adalah 1, sedangkan identitas penjumlahan adalah 0.</p>
  </details>

  <details>
  <summary><h3>E. Contoh pembagian tenaga penjualan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menerjemahkan studi kasus pembagian tim pemasaran ke wilayah berbeda dengan imbalan melandai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan studi kasus pembagian tim pemasaran ke wilayah berbeda dengan imbalan melandai.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <em>diminishing returns</em> pada wilayah pasar; Batasan minimum 1 orang per wilayah; Verifikasi ketercapaian kendala. Rujukan: [S2], [S3], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika setiap wilayah wajib menerima minimal 1 tenaga penjual, domain keputusan dipersempit menjadi $x_k \ge 1$ dan sisa anggaran selalu menyisakan minimal 1 per wilayah tersisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$1 \le x_k \le s_k - (N - k)$$. Prosedur pengerjaan: 1) Kurangi anggaran awal $B$ dengan jumlah minimum yang diwajibkan.; 2) Selesaikan masalah sisa dengan batas bawah 0.; 3) Tambahkan kembali 1 orang ke setiap wilayah pada hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dengan $B=4$ orang untuk 3 wilayah yang masing-masing minimal 1 orang, sisa bebasnya hanya $4-3=1$ orang. Cukup mencari wilayah mana yang memberi lonjakan laba tertinggi $\max_k [r_k(2)-r_k(1)]$. <strong>Latihan:</strong> Tentukan alokasi terbaik jika laba wilayah 1, 2, 3 dari 1 ke 2 orang naik berturut-turut sebesar 2, 2, dan 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks alokasi sumber daya diskrit dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 7 dan mendukung pembahasan lanjutan pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Trik pergeseran batas bawah ini jauh menyederhanakan tabel PD.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Perencanaan Persediaan dan Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan PD untuk menentukan jumlah produksi atau pemesanan multi-periode dengan biaya tetap dan biaya simpan.</p>

  <details>
  <summary><h3>A. Struktur biaya multi-periode</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Merumuskan biaya produksi tetap (<em>setup</em>), variabel, dan biaya simpan (<em>holding</em>) sepanjang horizon $T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan biaya produksi tetap (<em>setup</em>), variabel, dan biaya simpan (<em>holding</em>) sepanjang horizon $T$.</p>
  <h4>Poin bahasan</h4>
  <p>Keseimbangan persediaan $I_t = I_{t-1} + x_t - d_t$; Fungsi biaya setup bertangga $K \cdot \mathbf{1}_{x_t \gt  0}$; Kendala kapasitas produksi dan kapasitas gudang. Rujukan: [S3] Ch. 18.3, [S3], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perencanaan persediaan multi-periode meminimalkan total biaya pemenuhan permintaan deterministik $d_1, \dots, d_T$ tanpa kekurangan stok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$c_t(x_t, I_t) = K \cdot \mathbf{1}_{x_t \gt 0} + c x_t + h I_t$$. Prosedur pengerjaan: 1) Tuliskan permintaan tiap periode $d_1..d_T$.; 2) Tetapkan batas stok gudang $I_{\max}$ dan stok awal $I_0$.; 3) Rumuskan syarat kelayakan $I_{t-1} + x_t - d_t \in [0, I_{\max}]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kasus 3 periode $d=[2,3,2]$, $K=5$, $c=1$, $h=1$, dan $I_{\max}=4$: PD menghasilkan biaya minimum 19 dengan jadwal produksi $x=[2,5,0]$. <strong>Latihan:</strong> Hitung total biaya jika seluruh permintaan 7 unit diproduksi sekaligus pada periode 1 (cek kelayakan batas gudang dulu).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks perencanaan persediaan dan produksi dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 8 dan mendukung pembahasan lanjutan pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Batas gudang $I_{\max}=4$ melarang produksi 7 unit di periode 1 karena $I_1 = 7-2 = 5 \gt  4$.</p>
  </details>

  <details>
  <summary><h3>B. Rekursi mundur model inventori</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menyelesaikan perencanaan produksi 3 periode dengan tabel rekursi mundur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan perencanaan produksi 3 periode dengan tabel rekursi mundur.</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan $s_t = I_{t-1}$ (stok awal periode $t$); Kondisi batas $f_4(I_3) = 0$; Evaluasi semua produksi layak $x_t$. Rujukan: [S3] Ch. 18.3, [S3], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $f_t(I_{t-1})$ adalah biaya total minimum dari periode $t$ sampai $T$ apabila stok awal periode $t$ sebesar $I_{t-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$f_t(I_{t-1}) = \min_{x_t} \{ c_t(x_t, I_{t-1}+x_t-d_t) + f_{t+1}(I_{t-1}+x_t-d_t) \}$$. Prosedur pengerjaan: 1) Hitung tahap terakhir $t=3$ untuk semua $I_2=0..I_{\max}$ (biasanya $x_3 = \max(0, d_3-I_2)$).; 2) Lanjutkan ke $t=2$ lalu $t=1$.; 3) Lacak jadwal $(x_1^<em>, x_2^</em>, x_3^*)$ mulai dari $I_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada periode 3 ($d_3=2$), jika $I_2=0$ maka wajib $x_3=2$ berbiaya $5+2=7$; jika $I_2=2$ maka $x_3=0$ berbiaya $0$. Solusi keseluruhan dari $I_0=0$ adalah $x_1=2, x_2=5, x_3=0$ dengan total 19. <strong>Latihan:</strong> Tentukan keputusan $x_3^*$ dan biayanya bila stok awal periode 3 sebesar $I_2=1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks perencanaan persediaan dan produksi dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 8 dan mendukung pembahasan lanjutan pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Sisa stok di akhir horizon bernilai 0 sehingga produksi berlebih di periode terakhir tidak pernah optimal.</p>
  </details>

  <details>
  <summary><h3>C. Teorema nol-inventori Wagner-Whitin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menjelaskan sifat khusus pemesanan optimal saat kapasitas gudang tak terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan sifat khusus pemesanan optimal saat kapasitas gudang tak terbatas.</p>
  <h4>Poin bahasan</h4>
  <p>Pemesanan hanya terjadi saat stok awal sama dengan nol ($I_{t-1} \cdot x_t = 0$); Pengurangan jumlah kandidat $x_t$ menjadi paling banyak $T-t+1$ pilihan; Mengapa sifat ini batal jika ada kapasitas gudang ketat. Rujukan: [S3] Ch. 18.3, [S3], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model biaya cekung tanpa batas kapasitas, solusi optimal selalu memenuhi $I_{t-1} \cdot x_t = 0$: pesanan baru hanya dibuat saat gudang benar-benar kosong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$I_{t-1} \cdot x_t = 0 \quad \forall t = 1,\dots,T$$. Prosedur pengerjaan: 1) Periksa apakah biaya produksi per unit tetap dan tanpa batas gudang.; 2) Jika ya, batasi pilihan $x_t$ ke jumlah akumulatif $\sum_{k=t}^{j} d_k$ saja.; 3) Jika ada batas gudang, tetap pakai rekursi PD umum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dengan sifat nol-inventori pada $d=[2,3,2]$, kandidat produksi di periode 1 hanyalah $0$ (tak layak), $2$, $5$, atau $7$ (tak layak bila $I_{\max}=4$). <strong>Latihan:</strong> Buktikan secara intuitif mengapa memproduksi sebagian kebutuhan di periode 1 dan sisanya di periode 2 padahal sama-sama kena setup tidak pernah efisien.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks perencanaan persediaan dan produksi dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 8 dan mendukung pembahasan lanjutan pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Teorema ini memangkas beban komputasi dari $O(T I_{\max}^2)$ menjadi $O(T^2)$.</p>
  </details>

  <details>
  <summary><h3>D. Batas kapasitas produksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menyesuaikan model PD ketika jumlah produksi per periode dibatasi oleh $C_t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan model PD ketika jumlah produksi per periode dibatasi oleh $C_t$.</p>
  <h4>Poin bahasan</h4>
  <p>Kendala $0 \le x_t \le C_t$; Kebutuhan membangun stok pengaman dini sebelum puncak permintaan; Contoh musiman permintaan tinggi. Rujukan: [S3] Ch. 18.3, [S3], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas produksi terbatas memaksa perusahaan berproduksi lebih awal dan menanggung biaya simpan guna menutupi lonjakan permintaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$x_t \in [\max(0, d_t - I_{t-1}),\; \min(C_t, I_{\max} + d_t - I_{t-1})]$$. Prosedur pengerjaan: 1) Hitung selisih antara permintaan puncak dan kapasitas periode tersebut.; 2) Pastikan periode sebelumnya memiliki kapasitas cadangan cukup.; 3) Tandai tak layak jika total kapasitas kumulatif kurang dari total permintaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika permintaan bulan 2 sebesar 5 unit sedangkan kapasitas maksimum pabrik hanya 3 unit/bulan, minimal 2 unit wajib diproduksi ekstra pada bulan 1 dan disimpan ke bulan 2. <strong>Latihan:</strong> Hitung batas bawah dan batas atas $x_1$ bila $d=[2,5], C_1=C_2=3, I_0=0, I_{\max}=4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks perencanaan persediaan dan produksi dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 8 dan mendukung pembahasan lanjutan pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Cek kelayakan kumulatif $\sum_{k=1}^t C_k \ge \sum_{k=1}^t d_k$ sebelum menyusun tabel.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi total biaya jadwal</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Melakukan audit biaya terperinci atas jadwal produksi hasil <em>traceback</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit biaya terperinci atas jadwal produksi hasil <em>traceback</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian per periode: stok awal, produksi, stok akhir, setup, var, simpan; Pengecekan stok tidak pernah negatif; Memastikan total sama persis dengan $f_1(I_0)$. Rujukan: [S3] Ch. 18.3, [S3], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel audit biaya menampilkan arus fisik dan arus kas setiap periode secara berdampingan untuk mencegah salah tafsir di lantai produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Total} = \sum_{t=1}^{T} (K \mathbf{1}_{x_t \gt 0} + c x_t + h I_t)$$. Prosedur pengerjaan: 1) Susun tabel dengan baris periode $1..T$.; 2) Hitung stok akhir tiap baris secara berurutan.; 3) Jumlahkan seluruh kolom biaya dan cocokkan dengan $f_1(I_0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Audit jadwal optimum $x=[2,5,0]$: P1 ($I_1=0$, biaya $5+2+0$), P2 ($I_2=2$, biaya $5+5+2$), P3 ($I_3=0$, biaya $0+0+0$). Jumlah total persis 19. <strong>Latihan:</strong> Bandingkan rincian biaya tersebut terhadap kebijakan produksi tepat-waktu $x=[2,3,2]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks perencanaan persediaan dan produksi dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 8 dan mendukung pembahasan lanjutan pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Transparansi rincian biaya memudahkan persetujuan manajer operasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Masalah Penggantian Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas keputusan mempertahankan (<em>keep</em>) atau mengganti (<em>replace</em>) aset berdasarkan umur mesin selama horizon $T$ tahun.</p>

  <details>
  <summary><h3>A. Pilihan simpan atau ganti</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Merumuskan pohon keputusan biner <em>keep</em> vs <em>replace</em> pada setiap awal tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan pohon keputusan biner <em>keep</em> vs <em>replace</em> pada setiap awal tahun.</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan berupa umur mesin $a_t$; Biaya perawatan meningkat seiring umur, nilai jual menurun; Biaya investasi mesin baru $P$. Rujukan: [S2], [S3], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model penggantian mesin membandingkan biaya memelihara mesin tua setahun lagi terhadap biaya menjualnya dan membeli mesin baru berumur 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$f_t(a) = \min \begin{cases} m(a) + f_{t+1}(a+1), & \text{simpan (keep)} \\ P - s(a) + m(0) + f_{t+1}(1), & \text{ganti (replace)} \end{cases}$$. Prosedur pengerjaan: 1) Daftarkan biaya perawatan $m(a)$ dan nilai sisa $s(a)$ tiap umur.; 2) Tetapkan umur maksimum teknis $A_{\max}$ di mana mesin wajib diganti.; 3) Masukkan nilai jual kembali terminal pada $f_{T+1}(a) = -s(a)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dengan model jalur penggantian 3 tahun ($c_{0,1}=4, c_{0,2}=7, c_{0,3}=12, c_{1,2}=4, c_{1,3}=7, c_{2,3}=4$), PD memberi biaya minimum 11 dengan mengganti di awal tahun 1 lalu tahun 3. <strong>Latihan:</strong> Bandingkan biaya mengganti setiap tahun ($0 \to 1 \to 2 \to 3$) terhadap mempertahankan satu mesin selama 3 tahun ($0 \to 3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks masalah penggantian mesin dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 9 dan mendukung pembahasan lanjutan pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Model ini dapat langsung dipetakan ke masalah rute terpendek pada DAG.</p>
  </details>

  <details>
  <summary><h3>B. Representasi sebagai DAG penggantian</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengubah masalah penggantian aset $T$ tahun menjadi jaringan terpendek berbusur $(i,j)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah masalah penggantian aset $T$ tahun menjadi jaringan terpendek berbusur $(i,j)$.</p>
  <h4>Poin bahasan</h4>
  <p>Simpul menyatakan awal tahun $i=0..T$; Busur $(i,j)$ artinya membeli di tahun $i$ dan menjual/mengganti di tahun $j$; Bobot $c(i,j)$ memuat harga beli, perawatan, dan nilai sisa. Rujukan: [S2], [S3], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan DAG mengemas seluruh keputusan antara tahun $i$ dan $j$ ke dalam satu bobot busur $c(i,j)$ sehingga tabel PD menjadi jauh lebih ringkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$f(i) = \min_{i \lt j \le T} \{ c(i,j) + f(j) \}, \quad f(T) = 0$$. Prosedur pengerjaan: 1) Hitung terlebih dahulu tabel biaya bersih $c(i,j)$ untuk semua $i<j$.; 2) Gunakan rekursi mundur dari $i=T-1$ ke $i=0$.; 3) Telusuri simpul tahun penggantian optimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Perhitungan mundur: $f(3)=0$; $f(2)=4$; $f(1)=\min(4+4, 7+0)=7$; $f(0)=\min(4+7, 7+4, 12+0)=11$. Terdapat solusi seri: $(0 \to 1 \to 3)$ dan $(0 \to 2 \to 3)$. <strong>Latihan:</strong> Gambar graf DAG untuk horizon 3 tahun tersebut beserta bobot seluruh 6 busurnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks masalah penggantian mesin dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 9 dan mendukung pembahasan lanjutan pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Bentuk DAG sangat memudahkan penanganan perubahan harga mesin baru di masa depan.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh nilai sisa terminal</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Memasukkan nilai jual kembali (<em>salvage value</em>) di akhir horizon $T$ secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan nilai jual kembali (<em>salvage value</em>) di akhir horizon $T$ secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa mengabaikan nilai sisa bias terhadap penundaan penggantian; Pengurangan biaya sebesar $s(a)$ di tahun akhir; Tanda negatif pada fungsi tujuan minimasi biaya. Rujukan: [S2], [S3], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai sisa akhir $s(a)$ mengurangi total biaya kepemilikan sehingga ditulis negatif ($-s(a)$) pada kondisi batas $f_{T+1}(a)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$f_{T+1}(a) = -s(a)$$. Prosedur pengerjaan: 1) Catat umur mesin pada akhir tahun $T$.; 2) Kurangkan taksiran harga pasar mesin berumur tersebut.; 3) Cek apakah mesin baru di tahun terakhir layak secara ekonomi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika mesin berumur 1 tahun masih bernilai jual tinggi $s(1)=8$, biaya bersih periode 3 bisa turun drastis dibanding membiarkan mesin tua berumur 3 tahun yang hanya bernilai $s(3)=2$. <strong>Latihan:</strong> Jelaskan bagaimana ketidakpastian harga pasar mesin bekas memengaruhi keputusan tahun ke-2.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks masalah penggantian mesin dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 9 dan mendukung pembahasan lanjutan pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Nilai sisa memastikan perbandingan umur pakai tetap adil di ujung horizon.</p>
  </details>

  <details>
  <summary><h3>D. Dampak laju inflasi atau teknologi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menyesuaikan bobot biaya busur $c(i,j)$ ketika harga mesin baru berubah atau teknologi membaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan bobot biaya busur $c(i,j)$ ketika harga mesin baru berubah atau teknologi membaik.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan parameter waktu $i$ eksplisit dalam $c(i,j)$; Efisiensi perawatan mesin generasi baru; Peningkatan kelayakan penggantian dini. Rujukan: [S2], [S3], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika biaya perawatan atau harga beli bergantung pada tahun kalender $i$, model DAG tetap bekerja sempurna tanpa perubahan algoritma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$c(i, j) = P_i + \sum_{k=i}^{j-1} m_i(k-i) - s_i(j-i)$$. Prosedur pengerjaan: 1) Pisahkan indeks tahun beli $i$ dari umur pakai $k-i$.; 2) Perbarui matriks biaya $c(i,j)$ untuk teknologi baru.; 3) Jalankan kembali rekursi mundur yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila mesin hemat energi dirilis di awal tahun 2 sehingga biaya operasional tahun 2 turun 2 satuan, biaya jalur $(0 \to 2 \to 3)$ turun dari 11 menjadi 9 dan langsung mengalahkan jalur $(0 \to 1 \to 3)$. <strong>Latihan:</strong> Hitung ulang $f(0)$ jika hanya $c(2,3)$ yang turun dari 4 menjadi 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks masalah penggantian mesin dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 9 dan mendukung pembahasan lanjutan pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Fleksibilitas menangani parameter tak stasioner adalah keunggulan utama PD.</p>
  </details>

  <details>
  <summary><h3>E. Jadwal operasional penggantian aset</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menyusun ringkasan rekomendasi penggantian untuk manajemen aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ringkasan rekomendasi penggantian untuk manajemen aset.</p>
  <h4>Poin bahasan</h4>
  <p>Penerjemahan rute simpul ke tanggal kalender; Penganggaran belanja modal (CapEx) vs pemeliharaan (OpEx); Menghubungkan solusi seri dengan kesiapan arus kas. Rujukan: [S2], [S3], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal operasional mengubah lintasan optimal seperti $0 \to 2 \to 3$ menjadi rencana belanja modal yang konkret dan dapat dianggarkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Tahun penggantian} = \{ i^* \mid i^* \text{ pada rute optimal} \}$$. Prosedur pengerjaan: 1) Tuliskan tahun beli dan tahun jual tiap siklus.; 2) Kelompokkan biaya menjadi arus kas keluar awal vs tahunan.; 3) Pilih antara solusi seri sesuai kelonggaran anggaran tahun pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada hasil seri $(0 \to 1 \to 3)$ vs $(0 \to 2 \to 3)$ sama-sama berbiaya 11, memilih $(0 \to 2 \to 3)$ menunda belanja modal penggantian hingga awal tahun ke-2. <strong>Latihan:</strong> Sebutkan satu alasan keuangan untuk tetap memilih $(0 \to 1 \to 3)$ bila suku bunga diprediksi melonjak di tahun ke-2.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks masalah penggantian mesin dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 9 dan mendukung pembahasan lanjutan pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Solusi seri memberi ruang fleksibilitas strategis yang berharga bagi pengambil keputusan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pemrograman Dinamis pada String</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan kekuatan PD dalam ilmu komputer terapan: subsekuens umum terpanjang (LCS) dan jarak sunting (<em>edit distance</em>).</p>

  <details>
  <summary><h3>A. Subsekuens umum terpanjang (LCS)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menemukan panjang dan isi subsekuens terpanjang yang muncul berurutan di dua string.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan panjang dan isi subsekuens terpanjang yang muncul berurutan di dua string.</p>
  <h4>Poin bahasan</h4>
  <p>Beda subsekuens (boleh melompat) vs substring (harus bersebelahan); Transisi karakter cocok vs tidak cocok; Aplikasi pembandingan dokumen dan bioinformatika. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LCS memaksimalkan panjang urutan karakter yang sama dari awalan string $X[1..i]$ dan $Y[1..j]$ dengan menjaga urutan relatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$L(i,j) = \begin{cases} 0, & i=0 \text{ atau } j=0 \\ 1 + L(i-1,j-1), & X_i = Y_j \\ \max(L(i-1,j), L(i,j-1)), & X_i \neq Y_j \end{cases}$$. Prosedur pengerjaan: 1) Buat matriks berukuran $(m+1)\times(n+1)$.; 2) Isi baris 0 dan kolom 0 dengan angka 0.; 3) Bandingkan karakter baris dan kolom untuk mengisi sel demi sel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk string <code>BATU</code> dan <code>BANTU</code>, karakter B, A, T, U seluruhnya muncul berurutan sehingga panjang LCS adalah 4 (<code>BATU</code>). <strong>Latihan:</strong> Tentukan panjang LCS dari pasangan string <code>MATEM</code> dan <code>ATEM</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pemrograman dinamis pada string dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 10 dan mendukung pembahasan lanjutan pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>LCS adalah inti dari fitur <em>diff</em> pada sistem kendali versi seperti Git.</p>
  </details>

  <details>
  <summary><h3>B. Jarak sunting (Levenshtein)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menghitung jumlah operasi minimum (sisip, hapus, ganti) untuk mengubah satu string menjadi string lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah operasi minimum (sisip, hapus, ganti) untuk mengubah satu string menjadi string lain.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga operasi dasar berbiaya 1; Kondisi batas $D(i,0)=i$ dan $D(0,j)=j$; Aplikasi koreksi ejaan otomatis. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak sunting mengukur seberapa mirip dua string berdasarkan jumlah perubahan karakter paling sedikit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$D(i,j) = \min \begin{cases} D(i-1,j) + 1 \\ D(i,j-1) + 1 \\ D(i-1,j-1) + \mathbf{1}_{X_i \neq Y_j} \end{cases}$$. Prosedur pengerjaan: 1) Isi baris 0 dari $0..n$ dan kolom 0 dari $0..m$.; 2) Jika karakter sama, biaya substitusi 0.; 3) Ambil nilai terkecil dari ketiga arah tetangga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk mengubah <code>KITA</code> menjadi <code>KATA</code>, cukup 1 operasi penggantian (<code>I</code> menjadi <code>A</code>), sehingga $D(\text{KITA}, \text{KATA}) = 1$. <strong>Latihan:</strong> Hitung jarak sunting antara <code>PITA</code> dan <code>PATI</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pemrograman dinamis pada string dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 10 dan mendukung pembahasan lanjutan pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Operasi bobot berbeda mudah ditambahkan bila salah ketik tombol berdekatan diberi penalti lebih kecil.</p>
  </details>

  <details>
  <summary><h3>C. Pelacakan balik tabel karakter</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Merekonstruksi deret karakter LCS atau langkah sunting dari matriks PD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi deret karakter LCS atau langkah sunting dari matriks PD.</p>
  <h4>Poin bahasan</h4>
  <p>Arah diagonal saat karakter sama; Arah atas atau kiri saat nilai berasal dari $\max$/$\min$; Pembalikan hasil dari belakang ke depan. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelacakan balik pada matriks 2D berjalan dari sudut kanan bawah $(m,n)$ menuju sudut kiri atas $(0,0)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$(i,j) \to \begin{cases} (i-1,j-1), & \text{cocok / substitusi} \\ (i-1,j), & \text{hapus} \\ (i,j-1), & \text{sisip} \end{cases}$$. Prosedur pengerjaan: 1) Mulai dari sel $(m,n)$.; 2) Simpan panah arah saat mengisi tabel agar <em>traceback</em> instan.; 3) Balikkan urutan karakter yang terkumpul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada <code>BATU</code> vs <code>BANTU</code>, jejak bergerak diagonal pada U, T, melangkah kiri melompati N, lalu diagonal pada A dan B. <strong>Latihan:</strong> Gambarkan panah <em>traceback</em> pada matriks 2D untuk pasangan <code>KITA</code> dan <code>KATA</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pemrograman dinamis pada string dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 10 dan mendukung pembahasan lanjutan pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan arah panah memangkas kebingungan saat terjadi nilai seri.</p>
  </details>

  <details>
  <summary><h3>D. Kompresi ruang ke dua baris</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengurangi memori matriks dari $O(mn)$ menjadi $O(\min(m,n))$ saat hanya skor numerik yang dibutuhkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurangi memori matriks dari $O(mn)$ menjadi $O(\min(m,n))$ saat hanya skor numerik yang dibutuhkan.</p>
  <h4>Poin bahasan</h4>
  <p>Ketergantungan sel hanya pada baris saat ini dan baris sebelumnya; Tukar peran string agar panjang kolom sekecil mungkin; Trade-off hilangnya kemampuan <em>traceback</em> sederhana. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena pengisian baris $i$ hanya membaca baris $i-1$, seluruh baris lebih awal dapat dibuang dari memori.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Ruang}(m, n) \text{ turun dari } O(mn) \text{ menjadi } O(\min(m, n)).$$. Prosedur pengerjaan: 1) Siapkan dua larik <code>prev</code> dan <code>curr</code> sepanjang string terpendek.; 2) Salin <code>curr</code> ke <code>prev</code> di akhir tiap iterasi baris.; 3) Ambil jawaban di <code>prev[n]</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk membandingkan dua dokumen DNA sepanjang 10.000 karakter, tabel penuh butuh 100 juta sel, sedangkan kompresi dua baris hanya butuh 20.000 sel. <strong>Latihan:</strong> Hitung penghematan memori (dalam persen) dari kompresi baris pada string sepanjang 500 dan 400 karakter.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pemrograman dinamis pada string dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 10 dan mendukung pembahasan lanjutan pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Untuk <em>traceback</em> dengan ruang linear, digunakan algoritma Hirschberg.</p>
  </details>

  <details>
  <summary><h3>E. Contoh deteksi kemiripan kata</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menerapkan jarak sunting terstandar untuk menilai kemiripan dua istilah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan jarak sunting terstandar untuk menilai kemiripan dua istilah.</p>
  <h4>Poin bahasan</h4>
  <p>Normalisasi skor terhadap panjang maksimum; Ambang batas koreksi ejaan otomatis; Sensitivitas terhadap panjang kata pendek. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kemiripan ternormalisasi memetakan jarak sunting ke rentang $[0, 1]$ agar kata pendek dan panjang dapat dibandingkan adil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Sim}(X, Y) = 1 - \frac{D(X, Y)}{\max(|X|, |Y|)}$$. Prosedur pengerjaan: 1) Hitung jarak sunting $D(X, Y)$.; 2) Bagi dengan panjang string yang lebih panjang.; 3) Kurangkan hasilnya dari 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pasangan <code>KITA</code> dan <code>KATA</code> memiliki panjang 4 dan $D=1$, sehingga $\text{Sim} = 1 - 1/4 = 0,75$ (75% mirip). <strong>Latihan:</strong> Hitung skor kemiripan antara <code>OPTIMASI</code> dan <code>OPTIMAL</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pemrograman dinamis pada string dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 10 dan mendukung pembahasan lanjutan pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Untuk kata 2 huruf, 1 kesalahan langsung menurunkan kemiripan menjadi 0,50.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Rantai Perkalian Matriks</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan <em>interval dynamic programming</em> untuk meminimalkan jumlah perkalian skalar dalam perkalian beruntun matriks.</p>

  <details>
  <summary><h3>A. Pengaruh urutan kurung matriks</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Membuktikan bahwa sifat asosiatif perkalian matriks mengubah drastis biaya komputasi tanpa mengubah hasil matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa sifat asosiatif perkalian matriks mengubah drastis biaya komputasi tanpa mengubah hasil matriks.</p>
  <h4>Poin bahasan</h4>
  <p>Perkalian $A_{p\times q} B_{q\times r}$ butuh $p \cdot q \cdot r$ operasi skalar; Sifat asosiatif $(AB)C = A(BC)$; Contoh tiga matriks dengan perbedaan hampir 2 kali lipat. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penempatan tanda kurung tidak mengubah hasil perkalian akhir, tetapi sangat menentukan total operasi skalar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Biaya}(A_{p\times q} B_{q\times r}) = p \cdot q \cdot r$$. Prosedur pengerjaan: 1) Catat deret dimensi $p_0, p_1, \dots, p_n$ di mana matriks $A_i$ berukuran $p_{i-1} \times p_i$.; 2) Hitung biaya kedua cara pengelompokan untuk 3 matriks.; 3) Pilih urutan kurung dengan total skalar terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $A(10\times 20)$, $B(20\times 30)$, dan $C(30\times 5)$: cara $(AB)C$ membutuhkan 7.500 operasi, sedangkan $A(BC)$ hanya membutuhkan 4.000 operasi (hemat 3.500 operasi). <strong>Latihan:</strong> Bandingkan biaya $(AB)C$ vs $A(BC)$ untuk dimensi $5\times 10$, $10\times 100$, dan $100\times 2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rantai perkalian matriks dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 11 dan mendukung pembahasan lanjutan pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Jumlah kemungkinan pengelompokan $n$ matriks tumbuh mengikuti bilangan Catalan.</p>
  </details>

  <details>
  <summary><h3>B. Rekursi interval PD</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menuliskan persamaan Bellman untuk subrantai matriks $A_i \cdots A_j$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan Bellman untuk subrantai matriks $A_i \cdots A_j$.</p>
  <h4>Poin bahasan</h4>
  <p>Indeks interval $(i, j)$ dan titik potong $k$; Urutan pengisian berdasarkan panjang rantai $\ell = j - i + 1$; Kondisi batas $m[i][i] = 0$. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sel $m[i][j]$ menyimpan biaya minimum perkalian beruntun mulai dari matriks ke-$i$ hingga ke-$j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$m[i][j] = \min_{i \le k \lt j} \{ m[i][k] + m[k+1][j] + p_{i-1} p_k p_j \}$$. Prosedur pengerjaan: 1) Isi diagonal utama $m[i][i]=0$.; 2) Loop panjang rantai $\ell$ dari 2 hingga $n$.; 3) Evaluasi semua titik potong $k$ di antara $i$ dan $j-1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada 3 matriks di atas ($p=[10,20,30,5]$): $m[1][2]=6000$, $m[2][3]=3000$; lalu $m[1][3]=\min(0+3000+10\cdot 20\cdot 5,\; 6000+0+10\cdot 30\cdot 5)=\min(4000, 7500)=4000$. <strong>Latihan:</strong> Catat titik potong $k^*$ yang memenangkan $m[1][3]$ pada perhitungan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rantai perkalian matriks dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 11 dan mendukung pembahasan lanjutan pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Berbeda dari PD garis lurus, pengisian tabel bergerak secara diagonal ke kanan atas.</p>
  </details>

  <details>
  <summary><h3>C. Pohon pengelompokan optimal</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Merekonstruksi ekspresi tanda kurung lengkap dari matriks titik potong <code>s[i][j]</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi ekspresi tanda kurung lengkap dari matriks titik potong <code>s[i][j]</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi cetak rekursif <code>print_parens(i, j)</code>; Titik akhir saat $i=j$ mencetak nama matriks; Verifikasi jumlah kurung buka dan tutup. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks <code>s[i][j]</code> mencatat indeks potong $k^*$ sehingga ekspresi optimal dapat dicetak secara rekursif sebagai <code>(kiri)(kanan)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Ekspresi}(i, j) = \big( \text{Ekspresi}(i, s[i][j]) \cdot \text{Ekspresi}(s[i][j]+1, j) \big)$$. Prosedur pengerjaan: 1) Jika $i=j$, kembalikan nama $A_i$.; 2) Ambil $k = s[i][j]$.; 3) Gabungkan hasil rekursi $(i,k)$ dan $(k+1,j)$ dalam tanda kurung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Karena $s[1][3]=1$, ekspresi terbagi menjadi $(A_1)(A_2 A_3)$, yaitu <code>A(BC)</code> dengan biaya 4.000. <strong>Latihan:</strong> Jika untuk 4 matriks didapat $s[1][4]=2$, $s[1][2]=1$, dan $s[3][4]=3$, tuliskan ekspresi tanda kurung lengkapnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rantai perkalian matriks dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 11 dan mendukung pembahasan lanjutan pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Setiap matriks <code>s[i][j]</code> mencerminkan satu pohon biner penuh.</p>
  </details>

  <details>
  <summary><h3>D. Kompleksitas kubik $O(n^3)$</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menganalisis mengapa <em>interval DP</em> membutuhkan waktu kubik dan ruang kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis mengapa <em>interval DP</em> membutuhkan waktu kubik dan ruang kuadratik.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga kalang bersarang ($\ell$, $i$, $k$); Bandingkan terhadap enumerasi bilangan Catalan $O(4^n / n^{3/2})$; Ukuran tabel hanya $n \times n$. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah pasangan $(i,j)$ sebanyak $O(n^2)$ dan tiap pasangan mengecek hingga $n$ titik potong $k$, sehingga total waktu $O(n^3)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$T = O(n^3), \quad S = O(n^2)$$. Prosedur pengerjaan: 1) Hitung $\binom{n}{2}$ untuk mengetahui jumlah sel segitiga atas.; 2) Kalikan dengan rata-rata panjang interval $n/3$.; 3) Bandingkan terhadap jumlah pohon biner untuk $n=10$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n=10$ matriks, terdapat 4.862 cara pemasangan kurung (bilangan Catalan $C_9$), tetapi <em>interval DP</em> hanya melakukan sekitar $10^3/6 \approx 167$ evaluasi perkalian. <strong>Latihan:</strong> Hitung perkiraan jumlah evaluasi jika jumlah matriks bertambah dua kali lipat menjadi $n=20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rantai perkalian matriks dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 11 dan mendukung pembahasan lanjutan pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Algoritma PD ini tetap super cepat untuk ratusan matriks dalam pustaka aljabar linear.</p>
  </details>

  <details>
  <summary><h3>E. Analogi penggabungan interval lain</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengenali pola <em>interval DP</em> serupa pada masalah penggabungan berkas atau pemotongan kayu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola <em>interval DP</em> serupa pada masalah penggabungan berkas atau pemotongan kayu.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur umum memotong interval $[i,j]$ di titik $k$; Aplikasi pemotongan batang berbiaya panjang potong; Persamaan fungsional seragam. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbagai persoalan optimasi berurutan memiliki struktur <em>interval DP</em> identik di mana biaya memotong di $k$ hanya bergantung pada ujung $i$ dan $j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$c(i,j) = \min_{i \lt k \lt j} \{ c(i,k) + c(k,j) + \text{biaya}(i,j) \}$$. Prosedur pengerjaan: 1) Identifikasi apakah penggabungan selalu melibatkan dua segmen bersebelahan.; 2) Rumuskan biaya langsung penggabungan segmen $[i,k]$ dan $[k+1,j]$.; 3) Gunakan pola pengisian diagonal yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada pemotongan kayu sepanjang 10 m dengan titik potong di 2 m dan 6 m, memotong di 6 m lebih dulu memberi biaya $10+6=16$, sedangkan memotong di 2 m lebih dulu memberi $10+8=18$. <strong>Latihan:</strong> Hitung biaya kedua urutan jika titik potong ada di 3 m dan 7 m pada kayu 10 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks rantai perkalian matriks dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 11 dan mendukung pembahasan lanjutan pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengenali pola <em>interval DP</em> menghemat waktu pemodelan masalah baru secara signifikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pemrograman Dinamis pada Pohon dan Subset</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan perluasan PD pada graf pohon serta <em>bitmask DP</em> untuk himpunan kecil seperti TSP.</p>

  <details>
  <summary><h3>A. Pola PD pada struktur pohon</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menyusun rekursi dari daun menuju akar (<em>bottom-up</em>) pada graf pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rekursi dari daun menuju akar (<em>bottom-up</em>) pada graf pohon.</p>
  <h4>Poin bahasan</h4>
  <p>Penghitungan <code>dp[u]</code> dari seluruh anak <code>v</code> milik simpul <code>u</code>; Tidak ada siklus sehingga urutan pasca-kunjungan (<em>post-order</em>) pasti sah; Contoh himpunan bebas maksimum (<em>independent set</em>). Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf pohon berakar, setiap subpohon independen sehingga nilai optimal di simpul induk dihitung dari nilai anak-anaknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{{dp}}[u][1] = w_u + \sum_{v \in \text{anak}(u)} \text{{dp}}[v][0], \quad \text{{dp}}[u][0] = \sum_{v \in \text{anak}(u)} \max(\text{{dp}}[v][0], \text{{dp}}[v][1])$$. Prosedur pengerjaan: 1) Pilih satu simpul sebagai akar.; 2) Lakukan penelusuran <em>post-order</em> hingga ke daun.; 3) Gabungkan nilai anak sesuai aturan induk dipilih atau tidak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada pohon rantai 3 simpul berbobot $[4, 5, 4]$, memilih simpul ujung memberi $4+4=8$, mengalahkan memilih simpul tengah berbobot $5$. <strong>Latihan:</strong> Tentukan bobot maksimum himpunan bebas pada rantai 4 simpul berbobot $[3, 6, 4, 5]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pemrograman dinamis pada pohon dan subset dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 12 dan mendukung pembahasan lanjutan pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>PD pada pohon berjalan dalam waktu linear $O(|V|)$.</p>
  </details>

  <details>
  <summary><h3>B. Representasi keadaan bitmask</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengkodekan himpunan bagian (subset) kota yang telah dikunjungi ke dalam bilangan bulat biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkodekan himpunan bagian (subset) kota yang telah dikunjungi ke dalam bilangan bulat biner.</p>
  <h4>Poin bahasan</h4>
  <p>Bit ke-$i$ bernilai 1 jika elemen $i$ termasuk dalam subset; Operasi bit: uji (<code>mask & (1<<i)</code>), tambah (<code>mask | (1<<i)</code>); Batas praktis $n \le 20$. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Bitmask</em> memanfaatkan representasi biner integer untuk menyimpan status kunjungan himpunan sebagai satu indeks array.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{mask} \in \{0, 1, \dots, 2^n - 1\}$$. Prosedur pengerjaan: 1) Tetapkan penomoran simpul $0..n-1$.; 2) Gunakan bit ke-$i$ untuk menandai apakah simpul $i$ sudah dikunjungi.; 3) Pastikan $2^n$ masih muat dalam memori sebelum memilih pendekatan ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n=4$ kota, <code>mask = 0b0101</code> (desimal 5) berarti kota 0 dan kota 2 sudah dikunjungi, sedangkan kota 1 dan kota 3 belum. <strong>Latihan:</strong> Tuliskan nilai desimal <em>bitmask</em> saat kota 0, 1, dan 3 sudah dikunjungi.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pemrograman dinamis pada pohon dan subset dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 12 dan mendukung pembahasan lanjutan pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Bitmask sangat padat dan ramah terhadap <em>cache</em> prosesor.</p>
  </details>

  <details>
  <summary><h3>C. Formulasi Held-Karp untuk TSP</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menurunkan persamaan PD Held-Karp yang menyelesaikan masalah <em>Traveling Salesperson</em> secara eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan PD Held-Karp yang menyelesaikan masalah <em>Traveling Salesperson</em> secara eksak.</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan <code>(mask, u)</code> = himpunan kota terlewati dan kota terakhir <code>u</code>; Kondisi batas <code>dp[1][0] = 0</code>; Penutupan kembali ke kota asal 0. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma Held-Karp memangkas pencarian TSP dari $O(n!)$ menjadi $O(n^2 2^n)$ dengan menyimpan biaya minimum mencapai kota $u$ melalui subset <code>mask</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{{dp}}[\text{mask}, u] = \min_{v \in \text{mask}, v \neq u} \{ \text{{dp}}[\text{mask} \setminus \{u\}, v] + d(v, u) \}$$. Prosedur pengerjaan: 1) Mulai dari kota asal 0 dengan `dp[1\lt \lt 0][0] = 0`.; 2) Perbarui semua `mask` berukuran menaik dari 2 hingga $n$.; 3) Tutup tur dengan menambahkan $d(u, 0)$ pada <code>mask</code> penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada 4 kota, jumlah tur permutasi adalah $(4-1)! = 6$, sedangkan untuk 15 kota permutasi meledak ke $8,7 \times 10^{10}$ namun Held-Karp hanya butuh sekitar $7 \times 10^6$ evaluasi. <strong>Latihan:</strong> Hitung jumlah subset <code>mask</code> yang memiliki tepat 3 kota dari total 5 kota ($\binom{5}{3}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pemrograman dinamis pada pohon dan subset dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 12 dan mendukung pembahasan lanjutan pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Untuk $n \gt  20$, beralihlah ke heuristik atau <em>branch and cut</em>.</p>
  </details>

  <details>
  <summary><h3>D. Batas ukuran himpunan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengukur lonjakan memori dan waktu <em>bitmask DP</em> saat $n$ bertambah satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur lonjakan memori dan waktu <em>bitmask DP</em> saat $n$ bertambah satu.</p>
  <h4>Poin bahasan</h4>
  <p>Penggandaan tabel setiap kali $n \leftarrow n+1$; Perbandingan $2^{15}, 2^{20}, 2^{25}$; Kapan beralih ke metaheuristik. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap penambahan 1 simpul pada <em>bitmask DP</em> minimal menggandakan memori dan memperbesar waktu lebih dari dua kali lipat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Rasio pertumbuhan} = \frac{(n+1)^2 2^{n+1}}{n^2 2^n} \approx 2 \left(1 + \frac{1}{n}\right)^2$$. Prosedur pengerjaan: 1) Hitung estimasi jumlah byte: $n \cdot 2^n \cdot 8$ byte (float64).; 2) Bandingkan dengan RAM yang tersedia.; 3) Pilih aproksimasi bila melewati batas praktis 1–2 GB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $n=20$, tabel <code>dp[2^20][20]</code> membutuhkan $20 \times 1.048.576 \approx 21$ juta sel ($pprox 168$ MB). Saat $n=24$, kebutuhan melonjak ke lebih dari 3 GB. <strong>Latihan:</strong> Perkirakan berapa MB memori dibutuhkan bila $n=16$ dan tiap sel bertipe 8 byte.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pemrograman dinamis pada pohon dan subset dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 12 dan mendukung pembahasan lanjutan pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Bitmask sangat elegan untuk $n$ kecil, tetapi tetap tunduk pada batas eksponensial.</p>
  </details>

  <details>
  <summary><h3>E. Contoh tur 3 kota singkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Memverifikasi transisi Held-Karp secara manual pada contoh mini 3 kota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi transisi Held-Karp secara manual pada contoh mini 3 kota.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks jarak simetris $3\times 3$; Pengisian <code>mask</code> ukuran 2 lalu ukuran 3; Penutupan kembali ke kota 0. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh 3 kota memvalidasi mekanika <code>mask</code> dan penutupan tur tanpa kerumitan tabel besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Tur}^* = \min_{u \in \{1,2\}} \{ \text{{dp}}[\text{0b111}, u] + d(u, 0) \}$$. Prosedur pengerjaan: 1) Tetapkan <code>dp[0b001][0] = 0</code>.; 2) Hitung <code>dp[0b011][1]</code> dan <code>dp[0b101][2]</code>.; 3) Hitung <code>dp[0b111][1]</code> dan <code>dp[0b111][2]</code> lalu tambahkan jarak pulang ke 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Misal $d(0,1)=4, d(0,2)=6, d(1,2)=5$: <code>dp[0b011][1]=4</code>, <code>dp[0b101][2]=6</code>; <code>dp[0b111][1]=6+5=11</code>, <code>dp[0b111][2]=4+5=9</code>; tambah pulang: $\min(11+4, 9+6) = 15$ (simetris). <strong>Latihan:</strong> Ulangi perhitungan bila $d(1,2)$ berubah menjadi 2 (cek perubahan biaya tur optimal).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pemrograman dinamis pada pohon dan subset dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 12 dan mendukung pembahasan lanjutan pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Tur TSP simetris selalu menghasilkan pasangan arah maju-mundur bernilai sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Kutukan Dimensi dan Batas PD</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan secara kuantitatif fenomena <em>curse of dimensionality</em> yang dicetuskan Bellman [S1] serta cara mitigasinya.</p>

  <details>
  <summary><h3>A. Pertumbuhan eksponensial keadaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menghitung ledakan jumlah keadaan tabel ketika dimensi vektor keadaan $d$ bertambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ledakan jumlah keadaan tabel ketika dimensi vektor keadaan $d$ bertambah.</p>
  <h4>Poin bahasan</h4>
  <p>Jika tiap variabel memiliki $K$ nilai diskrit, total keadaan $K^d$; Istilah <em>curse of dimensionality</em> dari Bellman (1957); Tabel pembanding $d=2, 3, 5, 10$. Rujukan: [S1], [S2], [S1], [S2], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kutukan dimensi adalah pertumbuhan eksponensial volume ruang keadaan dan biaya komputasi seiring bertambahnya jumlah variabel keadaan $d$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$|S_t| = K^d$$. Prosedur pengerjaan: 1) Hitung jumlah nilai diskrit $K$ per komponen keadaan.; 2) Pangkatkan dengan dimensi vektor keadaan $d$.; 3) Kalikan dengan jumlah tahap $T$ untuk estimasi operasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $K=10$ titik diskrit per variabel: pada $d=2$ hanya 100 keadaan, pada $d=3$ menjadi 1.000, pada $d=5$ mencapai 100.000, dan pada $d=10$ meledak menjadi 10.000.000.000 keadaan. <strong>Latihan:</strong> Berapa total keadaan bila ada $d=4$ variabel dengan masing-masing $K=15$ tingkat nilai?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks kutukan dimensi dan batas pd dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 13 dan mendukung pembahasan lanjutan pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Bila $d \ge 5$, tabel PD eksak hampir selalu tidak praktis lagi secara langsung.</p>
  </details>

  <details>
  <summary><h3>B. Penyebab ledakan ruang memori</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Membedakan kebutuhan memori penyimpanan tabel dibandingkan kecepatan CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kebutuhan memori penyimpanan tabel dibandingkan kecepatan CPU.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap keadaan perlu disimpan untuk <em>traceback</em>; Perkiraan kapasitas RAM pada <code>float64</code>; Kemungkinan mengorbankan <em>traceback</em> lewat kompresi. Rujukan: [S1], [S2], [S1], [S2], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada banyak kasus nyata, PD kehabisan RAM jauh sebelum CPU kehabisan waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{RAM} = T \cdot K^d \cdot 8 \text{ byte}$$. Prosedur pengerjaan: 1) Hitung total sel $T \cdot K^d$.; 2) Kalikan 8 byte untuk bilangan pecahan presisi ganda.; 3) Evaluasi apakah perlu beralih ke metode aproksimasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dengan $T=10$, $K=20$, dan $d=5$, total sel mencapai $3,2 \times 10^7$ ($pprox 256$ MB). Menambah 1 dimensi ($d=6$) langsung melambungkannya ke $pprox 5,1$ GB. <strong>Latihan:</strong> Hitung kebutuhan RAM minimum untuk $T=5, K=10, d=7$ pada presisi 4 byte.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks kutukan dimensi dan batas pd dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 13 dan mendukung pembahasan lanjutan pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Simpan hanya kebijakan $x_t^*$ bila memori nilai $f_t$ terlalu besar.</p>
  </details>

  <details>
  <summary><h3>C. Teknik pengurangan dimensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menerapkan penyederhanaan variabel, agregasi, atau eliminasi keadaan tak relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan penyederhanaan variabel, agregasi, atau eliminasi keadaan tak relevan.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum kekekalan (mis. $s_3 = B - s_1 - s_2$); Penggabungan variabel menjadi satu rasio/indeks; Penggunaan diskritisasi lebih kasar. Rujukan: [S1], [S2], [S1], [S2], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengurangan dimensi menyusutkan $d$ secara aljabar tanpa mengorbankan kebenaran model apabila ada hubungan ketergantungan antar-variabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\sum_{j=1}^{d} s_j = C \implies d_{\text{efektif}} = d - 1$$. Prosedur pengerjaan: 1) Cari persamaan konservasi (anggaran, massa, waktu).; 2) Nyatakan satu variabel sebagai fungsi variabel sisanya.; 3) Uji apakah perubahan kasar-halus grid memengaruhi keputusan optimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada sistem 3 antrean berkapasitas total tetap 10 orang, alih-alih menyimpan $(n_1, n_2, n_3)$, cukup simpan $(n_1, n_2)$ karena $n_3 = 10 - n_1 - n_2$, menurunkan dimensi dari 3 ke 2. <strong>Latihan:</strong> Hitung faktor penghematan jumlah keadaan dari 3 dimensi ke 2 dimensi bila $K=10$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks kutukan dimensi dan batas pd dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 13 dan mendukung pembahasan lanjutan pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Satu reduksi dimensi sudah memangkas pekerjaan hingga satu orde besar.</p>
  </details>

  <details>
  <summary><h3>D. Pengantar PD aproksimasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengenal ide dasar <em>Approximate Dynamic Programming</em> (ADP) sebagai jalan keluar dimensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal ide dasar <em>Approximate Dynamic Programming</em> (ADP) sebagai jalan keluar dimensi tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Mengganti tabel penuh $f_t(s)$ dengan fungsi aproksimasi $\hat{f}_t(s; \theta)$; Pengambilan sampel simulasi lintas keadaan; Kaitan historis dengan <em>reinforcement learning</em>. Rujukan: [S1], [S2], [S1], [S2], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ADP mendekati fungsi nilai Bellman menggunakan basis polinomial, regresi, atau jaringan saraf alih-alih mengevaluasi setiap titik grid.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$f_t(s) \approx \hat{f}_t(s; \theta) = \sum_{m=1}^{M} \theta_m \phi_m(s)$$. Prosedur pengerjaan: 1) Pilih fitur penting $\phi_m(s)$ dari keadaan.; 2) Simulasikan lintasan untuk memperbarui parameter $\theta$.; 3) Evaluasi mutu kebijakan terhadap batas bawah/atas sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kontrol persediaan 10 gudang sekaligus ($d=10$), ADP dapat mewakili nilai sisa dengan fungsi kuadratik 55 parameter alih-alih tabel $10^{10}$ sel. <strong>Latihan:</strong> Sebutkan satu kelemahan utama ADP dibanding PD tabel eksak.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks kutukan dimensi dan batas pd dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 13 dan mendukung pembahasan lanjutan pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>ADP mengorbankan jaminan keoptimalan global demi kemampuan menangani skala besar.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria memilih PD vs metode lain</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menyusun matriks keputusan praktis untuk memilih antara PD, PL, <em>branch and bound</em>, atau heuristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks keputusan praktis untuk memilih antara PD, PL, <em>branch and bound</em>, atau heuristik.</p>
  <h4>Poin bahasan</h4>
  <p>Dimensi kecil ($d \le 3$) & diskrit $\to$ PD eksak; Variabel kontinu & kendala linear $\to$ PL; Skala sangat besar $\to$ metaheuristik/ADP. Rujukan: [S1], [S2], [S1], [S2], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan metode optimasi yang tepat menyeimbangkan kepastian global terhadap batas waktu komputasi dan ketersediaan memori.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Pilih PD bila } T \cdot |S_t| \cdot |X_t| \text{ terjangkau secara memori dan waktu.}$$. Prosedur pengerjaan: 1) Periksa apakah model linear kontinu (coba PL lebih dulu).; 2) Jika diskrit/non-linear, hitung estimasi ukuran tabel PD.; 3) Bila tabel terlalu besar, beralihlah ke aproksimasi atau <em>branch and bound</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk alokasi 3 proyek beranggaran Rp4 miliar, PD selesai sekejap (15 evaluasi). Untuk alokasi 500 proyek beranggaran Rp1 triliun dengan kendala linear, PL jauh lebih tepat. <strong>Latihan:</strong> Tentukan metode terbaik untuk optimasi rute 100 kota tanpa struktur berlapis.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks kutukan dimensi dan batas pd dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 13 dan mendukung pembahasan lanjutan pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak ada satu metode terbaik untuk semua masalah optimasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Top-Down Memoization vs Bottom-Up Tabulation</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan dua gaya implementasi algoritma PD dalam pemrograman praktis beserta kelebihan masing-masing.</p>

  <details>
  <summary><h3>A. Pendekatan top-down memoization</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menerapkan fungsi rekursif dengan penyimpanan <em>cache</em> agar setiap keadaan hanya dihitung satu kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan fungsi rekursif dengan penyimpanan <em>cache</em> agar setiap keadaan hanya dihitung satu kali.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur kamus <code>memo[(t, s)]</code>; Hanya menghitung keadaan yang benar-benar dibutuhkan (<em>lazy evaluation</em>); Risiko batas kedalaman tumpukan (<em>stack overflow</em>). Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Memoization</em> menulis persamaan Bellman secara langsung sebagai fungsi rekursif dan menyimpan hasilnya saat pertama kali dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Jika } (t,s) \in \text{memo}: \text{ kembalikan } \text{memo}[(t,s)]$$. Prosedur pengerjaan: 1) Tangani kasus batas terlebih dahulu.; 2) Cek keberadaan kunci $(t,s)$ pada <em>cache</em>.; 3) Simpan hasil minimum/maksimum sebelum <code>return</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada <em>stagecoach</em> atau knapsack dengan kapasitas besar tetapi berat barang besar-besar (misal semua kelipatan 500), <em>memoization</em> hanya mengunjungi keadaan kelipatan 500 tanpa mengisi sel-sel antara. <strong>Latihan:</strong> Jelaskan kapan <em>memoization</em> berisiko mengalami <code>RecursionError</code> di Python.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks top-down memoization vs bottom-up tabulation dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 14 dan mendukung pembahasan lanjutan pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan <code>functools.lru_cache</code> atau kamus manual untuk kerapian kode.</p>
  </details>

  <details>
  <summary><h3>B. Pendekatan bottom-up tabulation</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengisi larik secara iteratif mulai dari kondisi batas hingga mencapai tujuan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi larik secara iteratif mulai dari kondisi batas hingga mencapai tujuan akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Bebas overhead pemanggilan fungsi rekursif; Mudah dikompresi ruang memorinya; Wajib menentukan urutan pengisian yang benar. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Tabulation</em> menggunakan kalang <code>for</code> iteratif dari submasalah terkecil hingga submasalah utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{for } t = T \text{ downto } 1:\; \text{for } s \in S_t:\; \text{hitung } f[t][s]$$. Prosedur pengerjaan: 1) Tentukan urutan topologis pengisian indeks.; 2) Inisialisasi sel kasus dasar.; 3) Isi seluruh tabel dengan kalang bersarang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk knapsack 0-1 dengan $n=100$ dan $W=500$, tabulasi 1D mengisi larik 501 elemen dengan kecepatan tinggi dan tanpa risiko <em>stack overflow</em>. <strong>Latihan:</strong> Tuliskan perbedaan urutan loop antara tabulasi knapsack 0-1 dan <em>unbounded knapsack</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks top-down memoization vs bottom-up tabulation dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 14 dan mendukung pembahasan lanjutan pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Tabulasi umumnya lebih cepat 2–5 kali di Python dibanding rekursi.</p>
  </details>

  <details>
  <summary><h3>C. Uji banding waktu dan memori</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menilai trade-off praktis kedua gaya implementasi berdasarkan kepadatan ruang keadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai trade-off praktis kedua gaya implementasi berdasarkan kepadatan ruang keadaan.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang keadaan jarang (<em>sparse</em>) $\to$ unggul <em>top-down</em>; Ruang keadaan padat (<em>dense</em>) $\to$ unggul <em>bottom-up</em>; Kemudahan penulisan kode awal. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilihan antara <em>top-down</em> dan <em>bottom-up</em> ditentukan oleh proporsi keadaan yang benar-benar terjangkau serta kebutuhan kompresi memori.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Efisiensi relatif} \propto \frac{|S_{\text{terjangkau}}|}{|S_{\text{total}}|}$$. Prosedur pengerjaan: 1) Periksa apakah banyak keadaan yang tidak mungkin tercapai.; 2) Jika jarang, pilih <em>top-down</em>.; 3) Jika padat dan butuh optimasi memori ketat, pilih <em>bottom-up</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Saat $W=10.000$ tetapi hanya 4 barang dengan berat masing-masing 1.000, 2.000, 3.000, dan 4.000, <em>top-down</em> hanya mengevaluasi $\le 16$ keadaan sedangkan <em>bottom-up</em> mengisi 40.000 sel. <strong>Latihan:</strong> Pilih pendekatan terbaik untuk perhitungan LCS dua string padat sepanjang 1.000 huruf.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks top-down memoization vs bottom-up tabulation dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 14 dan mendukung pembahasan lanjutan pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan ragu membuat <em>prototype</em> dengan <em>top-down</em> lalu mengonversinya bila perlu kecepatan.</p>
  </details>

  <details>
  <summary><h3>D. Struktur rekonstruksi kebijakan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menyimpan pilihan keputusan optimal di kedua gaya implementasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpan pilihan keputusan optimal di kedua gaya implementasi.</p>
  <h4>Poin bahasan</h4>
  <p>Larik terpisah <code>choice[t][s]</code> vs pemeriksaan ulang <code>dp</code>; Konsistensi pencatatan saat terjadi seri; Verifikasi kesamaan biaya hasil <em>traceback</em>. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekonstruksi kebijakan jauh lebih aman bila pilihan $x^*$ disimpan berdampingan dengan nilai $f[t][s]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{if cand} \lt \text{best}:\; \text{best = cand};\; \text{choice}[t][s] = x$$. Prosedur pengerjaan: 1) Siapkan struktur <code>choice</code> seukuran <code>dp</code>.; 2) Perbarui <code>choice</code> tepat di dalam blok <code>if</code> ketika <code>best</code> berubah.; 3) Tulis fungsi terpisah untuk mencetak kebijakan dari <code>choice</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada <em>stagecoach</em>, kamus <code>pol_opt</code> langsung menghasilkan rute <code>A -> B1 -> C2 -> D2 -> E</code> dalam 4 langkah tanpa perlu membandingkan ulang semua bobot busur. <strong>Latihan:</strong> Sebutkan keuntungan menuliskan fungsi <em>traceback</em> secara terpisah dari fungsi optimasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks top-down memoization vs bottom-up tabulation dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 14 dan mendukung pembahasan lanjutan pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Pemisahan ini membuat pengujian unit lebih bersih dan mudah dibaca.</p>
  </details>

  <details>
  <summary><h3>E. Kesalahan implementasi paling umum</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengenali empat <em>bug</em> klasik dalam pengkodean PD beserta cara mencegahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali empat <em>bug</em> klasik dalam pengkodean PD beserta cara mencegahnya.</p>
  <h4>Poin bahasan</h4>
  <p>Inisialisasi batas salah (<code>0</code> vs <code>inf</code>); Salah arah loop pada array terkompresi; Tidak menangani nilai negatif atau duplikasi state. Rujukan: [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar kesalahan PD berasal dari inisialisasi awal, urutan indeks yang mendahului dependensi, atau batas array meleset satu (<em>off-by-one</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Uji batas: } n=0, n=1, W=0, \text{ dan nilai bobot sama semua.}$$. Prosedur pengerjaan: 1) Selalu uji kode dengan kasus terkecil ($n=1, W=0$).; 2) Cek kembali hasil dengan enumerasi *brute force* pada data mini ($n \le 8$).; 3) Cetak isi tabel penuh bila hasil tampak aneh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada minimasi biaya, menginisialisasi <code>best = 0</code> membuat seluruh biaya positif tertolak dan program selalu mengembalikan 0. Gunakan <code>float('inf')</code> untuk minimasi dan <code>-float('inf')</code> untuk maksimasi. <strong>Latihan:</strong> Apa yang terjadi jika inisialisasi <code>dp[0][w] = float('inf')</code> dipakai pada knapsack 0-1?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks top-down memoization vs bottom-up tabulation dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 14 dan mendukung pembahasan lanjutan pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Pengujian <em>brute force</em> kecil adalah jaring pengaman terbaik untuk memastikan rumus PD benar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: PD Stokastik Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberi pengantar ringkas mengenai perluasan persamaan Bellman ketika hasil keputusan atau permintaan bersifat acak.</p>

  <details>
  <summary><h3>A. Nilai harapan pada rekursi Bellman</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Memasukkan operator ekspektasi $\mathbb{E}$ ke dalam persamaan fungsional untuk risiko diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan operator ekspektasi $\mathbb{E}$ ke dalam persamaan fungsional untuk risiko diskrit.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan keputusan pasti vs peluang transisi $P(s_{t+1}|s_t, x_t)$; Kriteria memaksimalkan nilai harapan (<em>expected value</em>); Asumsi netral risiko. Rujukan: [S2], [S3], [S2], [S3], [S1], [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada PD stokastik, keputusan $x_t$ menentukan distribusi peluang keadaan berikutnya sehingga rekursi meminimalkan atau memaksimalkan nilai harapan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$f_t(s_t) = \max_{x_t \in X_t(s_t)} \left\{ r_t(s_t, x_t) + \sum_{s_{t+1}} P(s_{t+1} \mid s_t, x_t) f_{t+1}(s_{t+1}) \right\}$$. Prosedur pengerjaan: 1) Daftarkan semua kemungkinan hasil acak dan peluangnya (pastikan jumlahnya 1).; 2) Hitung nilai harapan tahap sisa untuk setiap kandidat $x_t$.; 3) Pilih $x_t$ dengan total ekspektasi terbaik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Misal proyek memberi peluang 0,6 berhasil (nilai sisa 10) dan 0,4 gagal (nilai sisa 2), maka ekspektasi sisanya adalah $0,6(10) + 0,4(2) = 6,8$. <strong>Latihan:</strong> Hitung ekspektasi sisa jika peluang berhasil naik menjadi 0,75 dengan nilai yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pd stokastik dasar dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 15 dan mendukung pembahasan lanjutan pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Pada PD stokastik, kebijakan optimal berbentuk fungsi keadaan $x_t^*(s_t)$, bukan deret angka tetap.</p>
  </details>

  <details>
  <summary><h3>B. Urutan waktu keputusan dan acak</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Membedakan model di mana ketidakpastian teramati sebelum vs sesudah keputusan diambil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan model di mana ketidakpastian teramati sebelum vs sesudah keputusan diambil.</p>
  <h4>Poin bahasan</h4>
  <p>Posisi node keputusan (persegi) vs node peluang (lingkaran); Tidak boleh mengintip kejadian acak masa depan; Kesesuaian dengan pohon keputusan. Rujukan: [S2], [S3], [S2], [S3], [S1], [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip non-antisipasi menegaskan keputusan tahap $t$ hanya boleh memakai informasi yang sudah tersedia hingga tahap $t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Keputusan } x_t \text{ hanya bergantung pada } s_t, \text{ bukan realisasi } \xi_t \text{ yang belum terjadi.}$$. Prosedur pengerjaan: 1) Gambarkan urutan waktu: amati keadaan $\to$ pilih aksi $\to$ amati acak $\to$ catat imbalan.; 2) Terapkan rekursi mundur selaras dengan arah pohon keputusan.; 3) Hitung nilai informasi sempurna (<em>EVPI</em>) sebagai pembanding bila relevan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada masalah pemesanan barang ritel musiman, jumlah pesan $x_t$ ditentukan <em>sebelum</em> permintaan acak $D_t$ diketahui, bukan sesudahnya. <strong>Latihan:</strong> Tuliskan perbedaan biaya inventori bila toko mengetahui permintaan tepat sebelum memesan.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pd stokastik dasar dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 15 dan mendukung pembahasan lanjutan pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Selisihnya menjadi batas atas nilai investasi sistem peramalan permintaan.</p>
  </details>

  <details>
  <summary><h3>C. Permintaan acak inventori satu tahap</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menghubungkan PD stokastik dengan konsep <em>newsvendor</em> klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan PD stokastik dengan konsep <em>newsvendor</em> klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya kelebihan stok ($c_o$) dan biaya kekurangan ($c_u$); Persamaan rasio kritis $F(Q^*) \ge c_u / (c_u + c_o)$; Integrasi dengan horizon banyak tahap. Rujukan: [S2], [S3], [S2], [S3], [S1], [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada satu periode permintaan acak diskrit, jumlah pesan optimal menyeimbangkan risiko sisa barang terhadap risiko kehilangan penjualan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$P(D \le Q^*) \ge \frac{c_u}{c_u + c_o}$$. Prosedur pengerjaan: 1) Tentukan biaya kelebihan $c_o$ dan kekurangan $c_u$.; 2) Hitung rasio kritis $c_u / (c_u + c_o)$.; 3) Cari nilai $Q^*$ terkecil di mana peluang kumulatif mencapai rasio kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika $c_u = 3$ dan $c_o = 1$, rasio kritisnya adalah $3/(3+1) = 0,75$. Dengan $P(D=10)=0,4, P(D=15)=0,4, P(D=20)=0,2$, kumulatif mencapai $0,8 \ge 0,75$ di $Q^*=15$. <strong>Latihan:</strong> Tentukan $Q^*$ bila $c_u$ turun menjadi 1 sedangkan $c_o$ tetap 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pd stokastik dasar dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 15 dan mendukung pembahasan lanjutan pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Rasio kritis berubah menjadi 0,50 sehingga tingkat layanan optimal turun.</p>
  </details>

  <details>
  <summary><h3>D. Keputusan penerimaan proyek berurutan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menerapkan PD stokastik mundur pada pemilihan maksimal 1 penawaran dari $T$ tawaran acak (<em>optimal stopping</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan PD stokastik mundur pada pemilihan maksimal 1 penawaran dari $T$ tawaran acak (<em>optimal stopping</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan berupa nilai penawaran saat ini vs 'masih mencari'; Aturan ambang batas (<em>threshold policy</em>); Perbandingan terhadap rata-rata sisa. Rujukan: [S2], [S3], [S2], [S3], [S1], [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah berhenti optimal, pengambil keputusan membandingkan nilai penawaran sekarang terhadap nilai harapan jika menolak dan menunggu periode berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$f_t(v) = \max\big(v,\; \mathbb{E}[f_{t+1}(V_{t+1})]\big)$$. Prosedur pengerjaan: 1) Di periode terakhir $T$, terima semua penawaran positif.; 2) Hitung nilai ambang $E_{t+1} = \mathbb{E}[f_{t+1}(V_{t+1})]$.; 3) Di periode $t$, terima tawaran hanya bila $v \ge E_{t+1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika tawaran bernilai 10 atau 20 sama-sama berpeluang 0,5 pada 2 periode: di periode 2 nilai harapannya $0,5(10)+0,5(20)=15$. Maka di periode 1, tawaran 10 ditolak (karena $10 \lt 15$) dan tawaran 20 langsung diterima. <strong>Latihan:</strong> Hitung ambang penerimaan periode 1 jika peluang mendapat 20 adalah 0,2 dan mendapat 10 adalah 0,8.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pd stokastik dasar dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 15 dan mendukung pembahasan lanjutan pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Semakin dekat ke akhir horizon, standar ambang penerimaan otomatis melonggar.</p>
  </details>

  <details>
  <summary><h3>E. Kaitan menuju MDP horizon panjang</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menjembatani PD stokastik berhingga menuju Proses Keputusan Markov (MDP) dengan faktor diskonto $\gamma$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjembatani PD stokastik berhingga menuju Proses Keputusan Markov (MDP) dengan faktor diskonto $\gamma$.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor diskonto $0 \lt \gamma \lt 1$; Konvergensi iterasi nilai (<em>value iteration</em>); Batasan model berhingga terhadap stasioner. Rujukan: [S2], [S3], [S2], [S3], [S1], [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika horizon memanjang tanpa batas, persamaan Bellman mengandung faktor diskonto $\gamma$ agar jumlah nilai harapan tetap konvergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$V^*(s) = \max_{x \in X(s)} \left\{ r(s,x) + \gamma \sum_{s'} P(s' \mid s,x) V^*(s') \right\}$$. Prosedur pengerjaan: 1) Tetapkan $\gamma \lt 1$ sesuai tingkat bunga atau preferensi waktu.; 2) Perbarui $V_{k+1}(s)$ dari $V_k(s')$ berulang kali.; 3) Hentikan iterasi ketika perubahan maksimum $\|V_{k+1}-V_k\|_\infty \lt \epsilon$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dengan $\gamma = 0,9$ dan imbalan konstan $r=10$ setiap periode, nilai kini total jangka panjang konvergen menuju $10 / (1 - 0,9) = 100$. <strong>Latihan:</strong> Hitung nilai batas konvergen jika $\gamma$ turun menjadi 0,8.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks pd stokastik dasar dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 15 dan mendukung pembahasan lanjutan pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Pembahasan mendalam MDP stokastik melampaui fokus deterministik Buku 26.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Validasi, Sensitivitas, dan Pelaporan Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum cara menguji ketangguhan hasil PD terhadap perubahan parameter serta menyusun laporan keputusan yang jernih.</p>

  <details>
  <summary><h3>A. Uji parameter biaya dan kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengevaluasi stabilitas kebijakan optimal saat biaya atau kapasitas digeser sedikit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi stabilitas kebijakan optimal saat biaya atau kapasitas digeser sedikit.</p>
  <h4>Poin bahasan</h4>
  <p>Perubahan bertahap pada parameter kritis ($\pm 10\%$); Mengamati apakah kebijakan optimal berubah atau tetap stabil; Memanfaatkan tabel stage 1 untuk sensitivitas anggaran. Rujukan: [S2], [S2], [S3], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis sensitivitas menguji seberapa lebar kisaran parameter sebelum rekomendasi keputusan optimal PD harus diganti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\Delta \text{nilai} = f_1(s_1; \theta') - f_1(s_1; \theta)$$. Prosedur pengerjaan: 1) Pilih satu atau dua parameter paling tidak pasti.; 2) Ubah nilainya naik dan turun lalu jalankan ulang PD.; 3) Laporkan rentang kestabilan kebijakan pemenang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada jaringan <em>stagecoach</em>, jika biaya busur $B_1 \to C_2$ naik dari 2 menjadi 5, total jalur lama naik menjadi 14 sehingga rute optimal berpindah ke $A \to B_2 \to C_3 \to D_1 \to E$ (biaya 12). <strong>Latihan:</strong> Berapa batas kenaikan biaya maksimum pada busur $C_2 \to D_2$ agar rute awal tetap optimal?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks validasi, sensitivitas, dan pelaporan model dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 16 dan mendukung pembahasan lanjutan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengetahui titik perpindahan rute jauh lebih berguna daripada sekadar satu angka optimum.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan terhadap heuristik sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mengukur nilai tambah nyata penggunaan PD dibanding aturan praktis (<em>rule of thumb</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur nilai tambah nyata penggunaan PD dibanding aturan praktis (<em>rule of thumb</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Heuristik <em>greedy</em> / keputusan lokal terbaik; Menghitung <em>optimality gap</em> dalam persen; Menjustifikasi investasi komputasi. Rujukan: [S2], [S2], [S3], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih persentase antara hasil heuristik dan optimum PD menunjukkan manfaat langsung optimasi global.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Gap}(\%) = \frac{Z_{\text{heuristik}} - Z_{\text{PD}}}{Z_{\text{PD}}} \times 100\%$$. Prosedur pengerjaan: 1) Jalankan satu aturan praktis yang mudah dipahami tim lapangan.; 2) Bandingkan hasilnya terhadap $f_1(s_1)$.; 3) Sajikan penghematan absolut maupun persentase.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada jaringan <em>stagecoach</em>, aturan serakah memilih busur termurah di tiap simpul: $A \to B_1(3) \to C_2(2) \to D_2(2) \to E(4) = 11$ (kebetulan sama). Pada inventori 3 periode, memesan terpisah tiap bulan berbiaya 22 vs PD 19, sehingga heuristik lebih mahal 15,8%. <strong>Latihan:</strong> Hitung persentase <em>gap</em> jika pada inventori seseorang memesan 5 unit di periode 1 dan 2 unit di periode 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks validasi, sensitivitas, dan pelaporan model dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 16 dan mendukung pembahasan lanjutan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlihatkan <em>gap</em> persentase memudahkan komunikasi dengan pemangku kepentingan.</p>
  </details>

  <details>
  <summary><h3>C. Pengecekan kendala dan konsistensi satuan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Memastikan solusi akhir memenuhi seluruh batas fisik, hukum, dan finansial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan solusi akhir memenuhi seluruh batas fisik, hukum, dan finansial.</p>
  <h4>Poin bahasan</h4>
  <p>Audit satuan biaya (Rp vs juta Rp vs jam); Cek batas integrality dan non-negativitas; Cek ketercapaian target terminal. Rujukan: [S2], [S2], [S3], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi optimum matematis tidak bernilai apabila satuan salah atau satu kendala fisik terlewat saat pengisian tabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\forall t: x_t^* \in X_t(s_t) \text{ dan } s_{t+1} = T_t(s_t, x_t^*) \in S_{t+1}$$. Prosedur pengerjaan: 1) Periksa ulang semua satuan di baris kepala tabel.; 2) Cek apakah setiap keputusan adalah bilangan bulat sesuai syarat.; 3) Pastikan saldo akhir tidak menyalahi perjanjian batas bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada masalah alokasi modal dalam miliar rupiah, pastikan <code>profit</code> dan anggaran $B$ tidak tercampur antara satuan juta dan miliar karena selisih faktor 1.000 merusak hasil. <strong>Latihan:</strong> Sebutkan akibatnya jika biaya setup $K$ dalam ribu rupiah dijumlahkan langsung dengan biaya simpan dalam rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks validasi, sensitivitas, dan pelaporan model dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 16 dan mendukung pembahasan lanjutan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Tulis satuan secara eksplisit di setiap judul kolom tabel.</p>
  </details>

  <details>
  <summary><h3>D. Menyajikan tabel rekomendasi eksekutif</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Merangkum hasil PD yang teknis menjadi tabel tindakan siap eksekusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum hasil PD yang teknis menjadi tabel tindakan siap eksekusi.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom tahap, keputusan konkret, alasan singkat, dan biaya; Hindari membanjiri pembaca non-teknis dengan seluruh tabel antara; Sertakan opsi cadangan bila ada solusi seri. Rujukan: [S2], [S2], [S3], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan eksekutif menempatkan rekomendasi tindakan di halaman depan sementara tabel rekursi mundur diletakkan pada lampiran audit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Aksi}(t) = x_t^*(s_t^*) \text{ beserta dampak biaya/laba langsung } r_t$$. Prosedur pengerjaan: 1) Tuliskan langkah tindakan dari tahap 1 hingga $T$ secara berurutan.; 2) Cantumkan total hasil akhir di baris ringkasan.; 3) Tambahkan satu kalimat risiko utama dan mitigasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Ringkasan alokasi Rp4 miliar: Proyek 1 diberi 2 miliar, Proyek 2 diberi 0 miliar, Proyek 3 diberi 2 miliar; proyeksi total laba 10 miliar (optimal penuh tanpa sisa anggaran). <strong>Latihan:</strong> Susun satu paragraf ringkasan eksekutif untuk hasil perencanaan produksi 3 periode ($x=[2,3,2]$).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks validasi, sensitivitas, dan pelaporan model dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 16 dan mendukung pembahasan lanjutan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Tabel bersih memampukan keputusan cepat di rapat operasional.</p>
  </details>

  <details>
  <summary><h3>E. Transisi ke penjadwalan mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menghubungkan konsep urutan keputusan bertahap Buku 26 dengan masalah <em>flow shop</em> di Buku 27 dan 28.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan konsep urutan keputusan bertahap Buku 26 dengan masalah <em>flow shop</em> di Buku 27 dan 28.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan: mencari urutan keputusan terbaik; Perbedaan: penjadwalan dua mesin punya aturan tertutup (<em>Johnson's rule</em>); Pemetaan ke penjadwalan multimesin heuristik. Rujukan: [S2], [S2], [S3], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun penjadwalan mesin dapat dirumuskan sebagai PD, struktur khusus dua mesin memungkinkan algoritma $O(n \log n)$ yang jauh lebih cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Buku 26 (PD umum)} \longrightarrow \text{Buku 27 (2 mesin)} \longrightarrow \text{Buku 28 (} m \text{ mesin)}$$. Prosedur pengerjaan: 1) Kenali kapan suatu masalah berurutan memiliki aturan urutan eksplisit.; 2) Gunakan aturan Johnson pada <em>flow shop</em> 2 mesin sebelum mencoba PD.; 3) Kembali ke PD atau heuristik CDS/NEH saat jumlah mesin meningkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada 10 pekerjaan di 2 mesin, aturan Johnson menyelesaikan urutan optimal dalam hitungan milidetik, sementara PD <em>bitmask</em> perlu mengecek $2^{10} = 1.024$ subset. <strong>Latihan:</strong> Jelaskan mengapa pemahaman PD tetap berguna sebagai pembanding eksak bagi algoritma heuristik penjadwalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks validasi, sensitivitas, dan pelaporan model dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 16 dan mendukung pembahasan lanjutan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Keterkaitan antar-buku dalam Cabang 04 membantu memilih alat paling efisien.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu Pemrograman Dinamis</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh prinsip PD pada satu studi kasus distribusi dan alokasi terpadu dari formulasi hingga evaluasi.</p>

  <details>
  <summary><h3>A. Deskripsi kasus distribusi bertahap</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.A pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Memahami latar belakang persoalan pengiriman dan alokasi kapasitas 4 tahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami latar belakang persoalan pengiriman dan alokasi kapasitas 4 tahap.</p>
  <h4>Poin bahasan</h4>
  <p>Profil jaringan distribusi 4 tahap; Data biaya rute dan batas anggaran; Sasaran meminimalkan total biaya operasional. Rujukan: [S2], [S3], [S2], [S1], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus terpadu menggabungkan pemilihan rute tahap 1–4 (<em>stagecoach</em>) dengan alokasi anggaran proyek tahap 1–3 untuk memvalidasi seluruh alur PD.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$Z_{\text{total}} = \min f_1(A) \quad \text{dan} \quad L_{\text{total}} = \max f_1(4)$$. Prosedur pengerjaan: 1) Baca seluruh data biaya jaringan dan tabel laba proyek.; 2) Pisahkan kedua submodel sesuai sifat keterpisahannya.; 3) Catat target numerik untuk masing-masing keputusan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Kasus menggabungkan jaringan pengiriman berbiaya minimum ($A \to E$) dan pembagian dana peningkatan kapasitas 4 miliar rupiah ke 3 simpul distribusi. <strong>Latihan:</strong> Identifikasi variabel mana yang menghubungkan keputusan rute dan keputusan anggaran jika anggaran memengaruhi bobot busur.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks studi kasus terpadu pemrograman dinamis dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 17 dan mendukung pembahasan lanjutan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Pemisahan masalah mengurangi dimensi keadaan dari gabungan menjadi dua model kecil.</p>
  </details>

  <details>
  <summary><h3>B. Formulasi model tahap-keadaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.B pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Mendefinisikan tuple model lengkap $(T, S_t, X_t, T_t, r_t, f_{T+1})$ untuk kedua submodel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan tuple model lengkap $(T, S_t, X_t, T_t, r_t, f_{T+1})$ untuk kedua submodel.</p>
  <h4>Poin bahasan</h4>
  <p>Submodel rute: 4 tahap simpul; Submodel modal: 3 tahap proyek dengan $s_t \in \{0..4\}$; Uji sifat Markov keduanya. Rujukan: [S2], [S3], [S2], [S1], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi tuple mencegah tumpang tindih asumsi saat model dikerjakan oleh lebih dari satu analis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Rute: } T=4,\; s_t \in \text{lapis}_t; \quad \text{Modal: } T=3,\; s_t \in \{0,1,2,3,4\}$$. Prosedur pengerjaan: 1) Tuliskan ruang keadaan di setiap tahap.; 2) Tentukan fungsi transisi masing-masing submodel.; 3) Konfirmasi nilai batas terminal sama dengan 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada submodel modal, $s_{t+1} = s_t - x_t$ memenuhi sifat Markov secara mutlak karena laba proyek $t+1$ hanya bergantung pada dana yang tersisa $s_{t+1}$. <strong>Latihan:</strong> Cek apakah menambah syarat wajib mengalokasikan minimal 1 miliar ke Proyek 3 merusak sifat Markov atau hanya mempersempit $X_t$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks studi kasus terpadu pemrograman dinamis dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 17 dan mendukung pembahasan lanjutan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Syarat batas minimum hanya mempersempit $X_t$ tanpa menambah dimensi keadaan.</p>
  </details>

  <details>
  <summary><h3>C. Eksekusi rekursi mundur lengkap</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.C pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menyajikan hasil numerik lengkap rekursi mundur untuk kedua submodel kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan hasil numerik lengkap rekursi mundur untuk kedua submodel kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Hasil jaringan: $f_4, f_3, f_2, f_1$; Hasil modal: $f_3, f_2, f_1$; Seluruh angka diverifikasi langsung oleh Python. Rujukan: [S2], [S3], [S2], [S1], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksekusi menyeluruh menghasilkan tabel keputusan yang dapat diaudit baris demi baris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$f_1^{\text{rute}}(A) = 11, \qquad f_1^{\text{modal}}(4) = 10$$. Prosedur pengerjaan: 1) Rekapitulasi nilai optimal tiap simpul dari tahap akhir ke awal.; 2) Catat nilai pemenang di setiap tahap.; 3) Simpan daftar seluruh solusi seri bila ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Submodel rute: $f_4(D_1)=3, f_4(D_2)=4$; $f_3(C_1)=7, f_3(C_2)=6, f_3(C_3)=6$; $f_2(B_1)=8, f_2(B_2)=7$; $f_1(A)=11$. Submodel modal: $f_1(4)=10$ dengan tabel $f_2=[0, 2, 5, 7, 9]$. <strong>Latihan:</strong> Hitung ulang $f_2(B_2) = \min(3+7, 5+6, 1+6)$ dan pastikan $f_1(A)$ tetap sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks studi kasus terpadu pemrograman dinamis dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 17 dan mendukung pembahasan lanjutan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Verifikasi setiap $\min$ per simpul secara teliti sebelum lanjut ke tahap lebih awal.</p>
  </details>

  <details>
  <summary><h3>D. Rekonstruksi kebijakan dan cek silang</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.D pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Melacak balik keputusan akhir dan mencocokkannya dengan penjumlahan manual langsung dari data asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak balik keputusan akhir dan mencocokkannya dengan penjumlahan manual langsung dari data asli.</p>
  <h4>Poin bahasan</h4>
  <p>Penelusuran rute: $A \to B_1 \to C_2 \to D_2 \to E$; Penelusuran modal: $(x_1, x_2, x_3)$; Verifikasi nol selisih. Rujukan: [S2], [S3], [S2], [S1], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek silang dari data mentah memastikan seluruh tabel antara bebas dari kesalahan ketik maupun salah salin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\sum r_t(s_t, x_t^*) = f_1(s_1)$$. Prosedur pengerjaan: 1) Ambil bobot busur dari tabel asli.; 2) Ambil laba proyek dari tabel asli.; 3) Pastikan keduanya sama dengan $f_1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Rute $A \to B1 \to C2 \to D2 \to E$ berbiaya $3+2+2+4=11$ (cocok $f_1(A)=11$, sedangkan dari $B_2$ biaya minimumnya $5 + f_2(B_2) = 5 + 7 = 12$). Modal $(2,0,2)$ berlaba $5+0+5=10$ (cocok $f_1(4)=10$). <strong>Latihan:</strong> Periksa apakah $f_2(B_2)$ bernilai 7 dan $5+7=12$ tetap kalah dibanding rute $B_1$ berbiaya 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks studi kasus terpadu pemrograman dinamis dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 17 dan mendukung pembahasan lanjutan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Verifikasi silang langsung menyingkirkan kekeliruan nilai antara pada subbab sebelumnya.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi batas dan sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.E pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menguji keandalan solusi studi kasus saat kondisi lapangan berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji keandalan solusi studi kasus saat kondisi lapangan berubah.</p>
  <h4>Poin bahasan</h4>
  <p>Pengujian kenaikan biaya busur $C_2 \to D_2$; Pengujian tambahan anggaran modal dari 4 ke 5 miliar; Rekomendasi rencana kontinjensi. Rujukan: [S2], [S3], [S2], [S1], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji batas membekali pengambil keputusan dengan rencana cadangan bila parameter asli bergeser saat pelaksanaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Ambang pindah rute: } c(C_2, D_2) \gt 3 \implies \text{pindah ke jalur } B_2 \to C_3 \to D_1$$. Prosedur pengerjaan: 1) Hitung selisih biaya rute terbaik kedua terhadap rute pertama.; 2) Tambahkan selisih tersebut pada busur kritis.; 3) Simpan jalur terbaik kedua sebagai rute cadangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jalur $A \to B_2 \to C_3 \to D_1 \to E$ berbiaya $5+1+3+3=12$, hanya terpaut 1 satuan dari rute optimal 11. Bila hambatan di $C_2 \to D_2$ menambah biaya lebih dari 1 satuan, segera alihkan ke jalur $B_2$. <strong>Latihan:</strong> Bandingkan selisih biaya tersebut jika hambatan terjadi pada busur $A \to B_1$ sebesar +2 satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks studi kasus terpadu pemrograman dinamis dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 17 dan mendukung pembahasan lanjutan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Selisih tipis (1 satuan) menandakan kedua rute hampir setara secara operasional.</p>
  </details>

  <details>
  <summary><h3>F. Rangkuman dan daftar periksa akhir</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.F pada <em>Pemrograman Dinamis untuk Model Bersuku</em>: Menutup studi kasus dengan daftar periksa menyeluruh bagi penerapan PD di dunia nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menutup studi kasus dengan daftar periksa menyeluruh bagi penerapan PD di dunia nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi sifat Markov dan keterpisahan; Verifikasi ukuran tabel dan kompleksitas; Audit dua arah dan uji sensitivitas. Rujukan: [S2], [S3], [S2], [S1], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa akhir memastikan setiap pemodel PD menerapkan standar ilmiah dari perumusan hingga pelaporan keputusan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan utama: $$\text{Model Valid} \iff \text{Markov} \land \text{Keterpisahan} \land \text{Traceback Cocok}$$. Prosedur pengerjaan: 1) Pastikan semua satuan dan batas domain seragam.; 2) Simpan semua solusi optimal alternatif.; 3) Sertakan perbandingan terhadap heuristik sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Seluruh contoh utama pada Buku 26 telah diverifikasi otomatis menggunakan Python: rute <em>stagecoach</em> = 11, knapsack = 11, alokasi modal = 10, inventori = 19, rantai matriks = 4.000. <strong>Latihan:</strong> Buat satu lembar ringkasan pribadi berisi 5 persamaan rekursi PD yang paling sering dipakai di pekerjaan Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konteks studi kasus terpadu pemrograman dinamis dalam ruang lingkup Buku 26; topik penjadwalan dua mesin merujuk ke Buku 27 dan multimesin ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka tahap-keadaan pada Bab 17 dan mendukung pembahasan lanjutan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Siap melanjutkan ke Buku 27 (<em>Sequencing Dua Mesin dan Urutan Optimal</em>).</p>
  </details>

</details>
