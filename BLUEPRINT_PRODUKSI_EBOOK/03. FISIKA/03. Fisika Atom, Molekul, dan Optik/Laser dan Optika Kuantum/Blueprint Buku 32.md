<h1>Optika Kuantum: Koherensi, Squeezed States, dan Foton Tunggal</h1>

<h2>Daftar Bab Buku 32</h2>
<p><strong>Bidang / Cabang / Rumpun:</strong> 03. FISIKA / 03. Fisika Atom, Molekul, dan Optik</p>
<p><strong>Batas Cakupan:</strong> State koheren |alpha&gt;; squeezed states; ketidakpastian x-p; foton tunggal dan SPDC; statistik foton; fungsi korelasi Glauber; beam splitter dan interferometri kuantum; serta representasi ruang fase. TIDAK membahas teleportasi kuantum lengkap (dibahas di cabang Fisika Kuantum, Informasi Kuantum).</p>

<h2>Daftar Rujukan Utama</h2>
<ul>
<li>Gerry, C. C., &amp; Knight, P. L. (2023). <em>Introductory Quantum Optics</em> (ed. ke-2). Cambridge University Press.</li>
<li>Fox, M. (2006). <em>Quantum Optics: An Introduction</em>. Oxford University Press.</li>
<li>Scully, M. O., &amp; Zubairy, M. S. (1997). <em>Quantum Optics</em>. Cambridge University Press.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Buku, Kuantisasi Medan, dan Kedudukan Cahaya Nonklasik</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menghubungkan optika gelombang klasik dengan kuantisasi osilator harmonik medan cahaya.</p>
  <details>
  <summary><h3>A. Posisi Optika Kuantum dalam Rumpun Laser</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan Buku 32 di antara prinsip resonator laser dan aplikasi industri Buku 33.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan alasan medan elektromagnetik harus dikuantisasi untuk menjelaskan statistik foton tunggal dan squeezed light.</p>
  <h4>Poin bahasan</h4>
  <p>Batasan teori semiklasik pada antibunching; peran keadaan koheren |alpha&gt;, squeezed state, dan pasangan foton SPDC; transisi menuju metrologi presisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator anihilasi a dan kreasi a_dagger; operator jumlah n = a_dagger a; energi foton hbar omega; relasi komutasi [a, a_dagger] = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah awal: pilih mode frekuensi tunggal omega, kuantisasi amplitudo medan ke operator a dan a_dagger, lalu evaluasi nilai harap observabel optik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah foton cahaya hijau panjang gelombang lambda = 532 nm memiliki energi E = hc/lambda = 3,734e-19 J (2,331 eV). Latihan: Berapa jumlah foton per detik pada berkas laser 532 nm berdaya 1,0 mW? Jawaban: 1e-3 / 3,734e-19 = 2,678e15 foton/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol teleportasi kuantum lengkap (milik cabang Fisika Kuantum / Informasi Kuantum).</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 1-2 memperkenalkan kuantisasi mode tunggal medan listrik; Fox (2006), Bab 1-2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap efek fotolistrik semata sudah membuktikan kuantisasi medan, padahal antibunching dan g^(2)(0) &lt; 1 yang memberi bukti tegas.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Operator Kuadratur dan Satuan Tak Berdimensi</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan normalisasi operator X_1 dan X_2 di seluruh 18 bab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan definisi kuadratur posisi-momentum medan agar batas vakum dan squeezing bebas faktor 2 yang rancu.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan X_1 = (a + a_dagger)/2 dan X_2 = (a - a_dagger)/(2i); relasi komutasi [X_1, X_2] = i/2; batas derau tembak vakum Delta X_1 = 1/2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur medan X_1, X_2; varians (Delta X_1)^2; parameter squeezing r &gt;= 0 dan sudut fase squeezing theta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan normalisasi varians vakum selalu tertulis konsisten (1/4 untuk X_1, X_2 normalisasi 1/2) sebelum membandingkan angka desibel squeezing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada keadaan vakum |0&gt;, (Delta X_1)^2 = (Delta X_2)^2 = 0,25 sehingga hasil kali ketidakpastian Delta X_1 Delta X_2 = 0,25 memenuhi batas minimum Heisenberg. Latihan: Jika varians X_1 diperkecil menjadi 0,0625, berapa dB squeezing yang dicapai? Jawaban: 10 log10(0,25/0,0625) = 6,02 dB.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator kuadratur multimode ruang bebas secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1 menetapkan konvensi X_1 dan X_2 yang dipakai konsisten di buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur konvensi varians vakum 1/4 dengan 1/2 sehingga salah faktor 2 saat menghitung squeezing.</p>
  </details>
  <details>
  <summary><h3>C. Keadaan Vakum |0&gt; dan Fluktuasi Titik Nol</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan energi minimum hbar omega/2 pada ruang tanpa foton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan nol rata-rata medan listrik &lt;E&gt; = 0 dari varians medan tak nol &lt;E^2&gt; &gt; 0 pada keadaan vakum.</p>
  <h4>Poin bahasan</h4>
  <p>Energi titik nol mode rongga; interpretasi diagram fase lingkaran ketidakpastian di titik asal; keterkaitan dengan emisi spontan dan derau tembak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan vakum |0&gt; memenuhi a|0&gt; = 0; energi E_0 = (1/2) hbar omega; lebar lingkaran vakum dalam ruang fase.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung energi titik nol dengan mengalikan setengah konstanta Planck tereduksi dan frekuensi sudut mode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mode cahaya merah 633 nm (omega = 2,976e15 rad/s) memiliki energi vakum per mode sebesar 1,569e-19 J (0,979 eV). Latihan: Mengapa detektor fotodioda ideal tidak terus memanen energi dari keadaan vakum? Jawaban: Karena vakum adalah keadaan energi terendah yang tidak dapat melepaskan foton nyata.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan efek Casimir antar pelat logam dalam elektrodinamika kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5-6 menghubungkan fluktuasi vakum dengan derau kuantum standar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai nol rata-rata medan listrik pada vakum dengan ketiadaan fluktuasi kuantum.</p>
  </details>
  <details>
  <summary><h3>D. Keadaan Bilangan Fock |n&gt; sebagai Dasar Diskrit</h3></summary>
  <p><strong>Catatan:</strong> Mengulas eigenstate operator jumlah foton sebelum masuk ke superposisi koheren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai harap energi, fluktuasi jumlah foton, dan fase tak terdefinisi pada keadaan Fock |n&gt;.</p>
  <h4>Poin bahasan</h4>
  <p>Ortonormalitas &lt;m|n&gt; = delta_mn; aksi a|n&gt; = sqrt(n)|n-1&gt;; varians (Delta n)^2 = 0 (sub-Poisson sempurna); ketakpastian fase penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan Fock |n&gt; dengan n = 0, 1, 2, ...; faktor Fano F = (Delta n)^2 / &lt;n&gt;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan operator kreasi berulang |n&gt; = (a_dagger)^n / sqrt(n!) |0&gt; untuk membangkitkan keadaan foton ke-n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk keadaan Fock n = 5, nilai harap &lt;n&gt; = 5 dan varians (Delta n)^2 = 0 sehingga faktor Fano F = 0 dan g^(2)(0) = (5 x 4)/25 = 0,80. Latihan: Hitung nilai g^(2)(0) untuk keadaan foton tunggal |1&gt;. Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrosesan gerbang logika fotonik Boson sampling.</p>
  <h4>Keterkaitan</h4>
  <p>Scully dan Zubairy (1997), Bab 1.2 dan Bab 2.1 merinci sifat aljabar keadaan bilangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keadaan Fock memiliki nilai harap medan listrik sinusoid seperti gelombang laser klasik.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Pengelompokan Cahaya: Klasik vs Nonklasik</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alat diagnostik berbasis fungsi korelasi g^(2)(0) dan parameter Mandel Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilah cahaya termal, cahaya koheren, dan cahaya nonklasik secara kuantitatif.</p>
  <h4>Poin bahasan</h4>
  <p>Statistik super-Poisson (termal, g^(2)(0) = 2), Poisson (koheren, g^(2)(0) = 1), dan sub-Poisson (foton tunggal, g^(2)(0) &lt; 1); parameter Mandel Q.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>g^(2)(0) = (&lt;n^2&gt; - &lt;n&gt;) / &lt;n&gt;^2; parameter Mandel Q = ((Delta n)^2 - &lt;n&gt;) / &lt;n&gt;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: hitung g^(2)(0) dan tanda Q; bila Q &lt; 0 dan g^(2)(0) &lt; 1, sumber dipastikan nonklasik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumber cahaya memiliki &lt;n&gt; = 4 dan varians (Delta n)^2 = 2; maka Q = (2 - 4)/4 = -0,50 (sub-Poisson) dan g^(2)(0) = (18 - 4)/16 = 0,875 &lt; 1. Latihan: Berapa nilai g^(2)(0) untuk berkas laser stabil ideal? Jawaban: Tepat 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas ketidaksetaraan Bell CHSH untuk keterbelitan polarisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5-6 merangkum klasifikasi bunched, coherent, dan antibunched.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan intensitas rendah dari laser teredam dengan sumber foton tunggal sejati.</p>
  </details>
  <details>
  <summary><h3>F. Peta Blok 18 Bab Buku 32</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan navigasi belajar dari keadaan koheren Glauber menuju eksperimen foton tunggal SPDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami empat blok terpadu yang mencakup 18 bab dan 91 subbab.</p>
  <h4>Poin bahasan</h4>
  <p>Blok I Fondasi Medan Kuantum (Bab 1-5, 26 subbab); Blok II Keadaan Koheren &amp; Koherensi Glauber (Bab 6-9, 20 subbab); Blok III Squeezed States &amp; Ketidakpastian x-p (Bab 10-13, 20 subbab); Blok IV Foton Tunggal, SPDC, &amp; Sintesis (Bab 14-18, 25 subbab).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Susunan 18 bab, 91 subbab (Bab 1: A-F; Bab 2-18: A-E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalur singkat eksperimen: Bab 1.E -&gt; Bab 6 -&gt; Bab 10 -&gt; Bab 14 -&gt; Bab 15.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peneliti interferometer gravitasi dapat memfokuskan kajian pada Blok III (Bab 10-13) untuk memahami pengurangan derau fase. Latihan: Di blok mana proses Spontaneous Parametric Down-Conversion dibahas? Jawaban: Blok IV (Bab 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas protokol teleportasi kuantum maupun koreksi galat kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3-7 dan Lampiran D selaras dengan alur Blok I-IV.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke deteksi homodin tanpa memahami definisi kuadratur X_1 dan X_2 di Bab 1.B.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Statistik Foton dan Distribusi Probabilitas Kuantum</h2></summary>
<p><strong>Catatan:</strong> Membandingkan distribusi Poisson, Bose-Einstein, dan sub-Poisson serta efek efisiensi detektor.</p>
  <details>
  <summary><h3>A. Distribusi Poisson pada Sumber Cahaya Stabil</h3></summary>
  <p><strong>Catatan:</strong> P(n) untuk keadaan koheren</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan distribusi Poisson jumlah foton pada berkas laser stabil.</p>
  <h4>Poin bahasan</h4>
  <p>P(n) = e^(-n_bar) n_bar^n / n!; kesamaan rata-rata dan varians; interpretasi kejadian independen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n_bar = |alpha|^2 (rata-rata foton); varians (Delta n)^2 = n_bar; probabilitas diskrit P(n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan nilai n_bar dari daya dan durasi pulsa; (2) substitusikan ke P(n) = e^(-n_bar) n_bar^n / n!; (3) cek jumlah sum P(n) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser n_bar = 2,0 memberi P(0) = e^-2 = 0,1353 dan P(1) = 0,2707. Latihan: Hitung P(2) untuk n_bar = 2,0. Jawaban: 0,2707.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada cahaya koheren mode tunggal; statistik termal dibahas pada Bab 2.B.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5.1; Gerry dan Knight (2023), Bab 3.2. Melanjutkan Bab 1.E menuju Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira distribusi Poisson memiliki varians sama dengan akar rata-rata, padahal akar rata-rata adalah simpangan baku Delta n.</p>
  </details>
  <details>
  <summary><h3>B. Statistik Termal (Bose-Einstein)</h3></summary>
  <p><strong>Catatan:</strong> Fluktuasi super-Poisson sumber kacau</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis probabilitas foton cahaya termal satu mode dan fenomena super-Poisson.</p>
  <h4>Poin bahasan</h4>
  <p>Distribusi geometris Bose-Einstein; varians n_bar + n_bar^2; perbandingan lebar puncak terhadap Poisson.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n_bar = 1/(e^(hbar omega/k_B T) - 1); varians (Delta n)^2 = n_bar + n_bar^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung n_bar dari suhu T; (2) terapkan P(n) = n_bar^n / (n_bar + 1)^(n+1); (3) evaluasi g^(2)(0) = 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mode termal n_bar = 1,0 memberi P(0) = 0,50, P(1) = 0,25, dan varians 2,0. Latihan: Hitung P(0) untuk n_bar = 3,0. Jawaban: 0,25.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk satu mode termal; spektrum multi-mode meredam varians menuju Poisson.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5.2; Scully dan Zubairy (1997), Bab 1.3. Berlanjut ke statistik sub-Poisson di Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan nilai P(n) termal memuncak di sekitar n_bar seperti Poisson, padahal maksimumnya selalu di n = 0.</p>
  </details>
  <details>
  <summary><h3>C. Statistik Sub-Poisson dan Antibunching</h3></summary>
  <p><strong>Catatan:</strong> Varians di bawah rata-rata</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan ciri kuantum statistik sub-Poisson pada pemancar atom tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi (Delta n)^2 &lt; n_bar; faktor Fano F &lt; 1; hubungan dengan waktu jeda emisi antar foton.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor Fano F = (Delta n)^2 / n_bar; nilai F &lt; 1 menandai cahaya sub-Poisson.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur distribusi hitung foton; (2) hitung n_bar dan (Delta n)^2; (3) bandingkan F terhadap 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemancar memberi n_bar = 3,0 dan varians 0,60 sehingga F = 0,20 (80% di bawah Poisson). Latihan: Berapa nilai F jika varians = 1,5 dan n_bar = 3,0? Jawaban: 0,50.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail eksperimen HBT yang diuraikan pada Bab 3.E.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6.1; Gerry dan Knight (2023), Bab 5.4. Menyiapkan konsep efisiensi detektor di Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pelemahan intensitas laser dengan filter netral dapat mengubah cahaya Poisson menjadi sub-Poisson.</p>
  </details>
  <details>
  <summary><h3>D. Efek Efisiensi Detektor eta terhadap Statistik Foton</h3></summary>
  <p><strong>Catatan:</strong> Transformasi binomial saat kehilangan foton</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung bagaimana efisiensi detektor eta &lt; 1 menggeser parameter Mandel Q terukur.</p>
  <h4>Poin bahasan</h4>
  <p>Model kanal Bernoulli; hubungan n_det = eta n; peluruhan nilai negatif Q menuju nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>eta (0 sampai 1): efisiensi kuantum detektor; Q_det = eta Q; varians deteksi eta^2 (Delta n)^2 + eta(1 - eta) n_bar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan nilai Q sumber; (2) kalikan dengan efisiensi optik total eta; (3) hitung F_det = 1 + eta Q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Foton tunggal (Q = -1) pada detektor eta = 0,40 memberi Q_det = -0,40 dan F_det = 0,60. Latihan: Hitung Q_det jika eta = 0,75 dan Q = -0,80. Jawaban: -0,60.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada statistik hitung foton; dampak rugi optik terhadap squeezing kuadratur dibahas pada Bab 9.E dan Bab 17.E.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5.3; Gerry dan Knight (2023), Bab 6.1. Mengantar parameter Mandel Q di Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rugi optik hanya menurunkan laju hitung tanpa mengubah sifat nonklasik rasio varians.</p>
  </details>
  <details>
  <summary><h3>E. Parameter Mandel Q dan Pengujian Nonklasikalitas</h3></summary>
  <p><strong>Catatan:</strong> Kriteria Q &lt; 0</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan parameter Mandel Q untuk mengklasifikasikan berbagai keadaan cahaya.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi Q = F - 1; kaitan Q negatif dengan singularitas representasi P Glauber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q = ((Delta n)^2 - n_bar) / n_bar; tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung n_bar dan (Delta n)^2; (2) kurangkan n_bar dari varians; (3) bagi dengan n_bar lalu cek tanda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data n_bar = 50 dan varians 35 menghasilkan Q = (35 - 50)/50 = -0,30 (nonklasik). Latihan: Hitung Q untuk keadaan Fock n = 4. Jawaban: -1,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup distribusi fase; representasi ruang fase dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 5.4; Scully dan Zubairy (1997), Bab 4.2. Menjadi jembatan ke fungsi korelasi Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sumber pasti klasik jika Q &gt;= 0, padahal squeezed vacuum memiliki Q &gt; 0 namun tetap nonklasik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Fungsi Korelasi Koherensi Kuantum Glauber</h2></summary>
<p><strong>Catatan:</strong> Merumuskan fungsi korelasi orde pertama g^(1) dan orde kedua g^(2).</p>
  <details>
  <summary><h3>A. Fungsi Korelasi Orde Pertama g^(1)(tau)</h3></summary>
  <p><strong>Catatan:</strong> Visibilitas frinji dan waktu koherensi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan derajat koherensi temporal dari fungsi autokorelasi medan listrik.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi g^(1)(tau); hubungan dengan visibilitas interferensi Michelson; profil spektral Lorentzian dan Gaussian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>g^(1)(tau) = &lt;E^-(t) E^+(t+tau)&gt; / &lt;E^-(t) E^+(t)&gt;; waktu koherensi tau_c (s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil bentuk spektrum daya; (2) transformasi Fourier untuk memperoleh g^(1)(tau); (3) baca tau_c pada peluruhan 1/e.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Garis Lorentzian Delta omega = 1,0e8 rad/s memberi g^(1)(tau) = exp(-5e7 |tau|), sehingga tau_c = 20 ns. Latihan: Berapa |g^(1)(tau)| pada tau = 20 ns? Jawaban: e^-1 = 0,368.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada koherensi temporal mode tunggal; tidak membahas koherensi spasial sudut jauh.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 5.2; Fox (2006), Bab 4.1. Mengantar korelasi orde kedua di Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira g^(1)(tau) membedakan laser ideal dari cahaya termal sempit, padahal keduanya bisa memiliki g^(1) identik.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Korelasi Orde Kedua g^(2)(tau)</h3></summary>
  <p><strong>Catatan:</strong> Korelasi intensitas normal-ordered</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung fungsi korelasi intensitas orde kedua pada keadaan koheren dan termal.</p>
  <h4>Poin bahasan</h4>
  <p>Normal ordering operator a^dagger dan a; interpretasi peluang bersyarat deteksi foton kedua setelah waktu tunda tau.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>g^(2)(tau) = &lt;a^dagger(t) a^dagger(t+tau) a(t+tau) a(t)&gt; / &lt;a^dagger(t) a(t)&gt;^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Susun operator dalam urutan normal; (2) evaluasi nilai harap pada keadaan input; (3) periksa nilai batas di tau = 0 dan tau -&gt; tak hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada cahaya koheren |alpha&gt;, a|alpha&gt; = alpha|alpha&gt; sehingga g^(2)(tau) = |alpha|^4 / |alpha|^4 = 1,0 untuk semua tau. Latihan: Hitung g^(2)(0) untuk keadaan Fock |2&gt;. Jawaban: (2 x 1)/4 = 0,50.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengukuran eksperimen tiga detektor untuk korelasi orde tiga g^(3).</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 5.3; Scully dan Zubairy (1997), Bab 4.1. Berlanjut ke relasi Siegert di Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menempatkan operator dalam urutan normal sehingga muncul suku komutator ekstra yang salah.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Siegert antara g^(1) dan g^(2)</h3></summary>
  <p><strong>Catatan:</strong> Syarat cahaya termal Gaussian</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan koherensi medan orde pertama dengan korelasi intensitas untuk cahaya termal.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan g^(2)(tau) = 1 + |g^(1)(tau)|^2; batas atas g^(2)(0) = 2; kegagalan pada cahaya non-Gaussian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>g^(1)(tau) (kompleks); g^(2)(tau) (riil tak negatif); asumsi statistik Gaussian sirkular.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pastikan sumber bersifat termal Gaussian; (2) hitung |g^(1)(tau)|^2; (3) tambahkan 1 untuk mendapatkan g^(2)(tau).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika |g^(1)(tau)| = 0,60 pada lampu termal terfilter, relasi Siegert memberi g^(2)(tau) = 1 + 0,36 = 1,36. Latihan: Berapa |g^(1)(tau)| jika g^(2)(tau) = 1,25? Jawaban: 0,50.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk sumber termal kacau; gagal pada cahaya koheren maupun foton tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5.2; Gerry dan Knight (2023), Bab 5.3. Memperjelas beda bunching vs antibunching di Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan relasi Siegert pada pulsa laser koheren sehingga keliru memprediksi g^(2)(0) = 2.</p>
  </details>
  <details>
  <summary><h3>D. Photon Bunching vs Photon Antibunching</h3></summary>
  <p><strong>Catatan:</strong> Tanda kemiringan awal di tau = 0</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kecenderungan foton tiba berkelompok dari foton tiba terpisah.</p>
  <h4>Poin bahasan</h4>
  <p>Bunching: g^(2)(0) &gt; g^(2)(tau); antibunching: g^(2)(0) &lt; g^(2)(tau); contoh fluoresensi atom tunggal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan awal dg^(2)/dtau saat tau -&gt; 0+; waktu pemulihan atom tau_1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi g^(2)(0); (2) bandingkan dengan limit tak hingga (= 1); (3) periksa tanda kemiringan kurva dekat tau = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Atom tunggal terpicu memberi g^(2)(tau) = 1 - e^(-gamma tau); dengan gamma = 1,0e8 s^-1, di tau = 10 ns nilai g^(2) = 0,632. Latihan: Berapa nilai g^(2)(0) ideal pemancar dua tingkat? Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan rinci sumber foton tunggal titik kuantum dilanjutkan pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6.2; Gerry dan Knight (2023), Bab 5.4. Menuju setup eksperimen HBT di Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap g^(2)(0) &lt; 1 selalu otomatis berarti antibunching tanpa memeriksa apakah kurva naik di sekitar tau = 0.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran g^(2)(0) dengan Hanbury Brown-Twiss</h3></summary>
  <p><strong>Catatan:</strong> Interferometer intensitas dua detektor</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kerja dan koreksi latar gelap pada setup Hanbury Brown-Twiss.</p>
  <h4>Poin bahasan</h4>
  <p>Beam splitter 50:50 membagi berkas ke dua APD; histogram selisih waktu tiba; koreksi dark count.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju koinsidensi N_c(tau); rasio puncak terhadap lantai tak hingga; dark count rate (DCR).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bagi cahaya dengan BS 50:50; (2) catat selisih waktu start-stop dua detektor; (3) normalisasi jumlah koinsidensi di tau = 0 terhadap tau &gt;&gt; tau_c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika koinsidensi di tau = 0 tercatat 24 klik dan rata-rata pada tau jauh 200 klik, maka g^(2)(0) = 24/200 = 0,12 (&lt; 0,5, foton tunggal). Latihan: Berapa g^(2)(0) jika tercatat 180 klik pada lantai 100? Jawaban: 1,80 (bunched).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaruh waktu jitter dan PNR dibahas lebih dalam pada Bab 15.D-15.E.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6.2; Gerry dan Knight (2023), Bab 5.4. Membuka kajian beam splitter di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu detektor saja untuk mengukur g^(2)(0) sehingga gagal menangkap pasangan foton selama waktu mati (dead time).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Beam Splitter dan Interferometri Kuantum</h2></summary>
<p><strong>Catatan:</strong> Memodelkan elemen optik pasif utama sebagai transformasi uniter dua mode.</p>
  <details>
  <summary><h3>A. Matriks Transformasi Uniter Beam Splitter 50:50</h3></summary>
  <p><strong>Catatan:</strong> Peran port vakum masuk</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan aturan transformasi operator masuk ke operator keluar pada beam splitter simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat unitaritas mempertahankan relasi komutasi; beda fase pi/2 antara pantul dan terus; masuknya fluktuasi vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator masuk a_in, b_in; keluar a_out, b_out; transmitansi T = |t|^2 dan reflektansi R = |r|^2 dengan R + T = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis a_out = (a_in + i b_in)/sqrt(2); (2) tulis b_out = (i a_in + b_in)/sqrt(2); (3) verifikasi [a_out, a_out^dagger] = 1 dan [a_out, b_out^dagger] = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika |1,0&gt; masuk ke BS 50:50, keluaran menjadi (|1,0&gt; + i|0,1&gt;)/sqrt(2) dengan peluang 0,50 di tiap port. Latihan: Untuk BS tak simetris T = 0,80 dan R = 0,20, berapa peluang foton terdeteksi di port transmisi? Jawaban: 0,80.</p>
  <h4>Batas Cakupan</h4>
  <p>Rugi penyerapan kaca BS dimodelkan terpisah pada Bab 4.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 6.2; Fox (2006), Bab 6.3. Dipakai langsung pada efek HOM di Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan port kosong b_in sehingga melanggar relasi komutasi operator [a_out, a_out^dagger] = 1.</p>
  </details>
  <details>
  <summary><h3>B. Efek Hong-Ou-Mandel (HOM Dip)</h3></summary>
  <p><strong>Catatan:</strong> Interferensi dua foton identik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan lenyapnya koinsidensi keluaran saat dua foton tak terbedakan bertemu di BS 50:50.</p>
  <h4>Poin bahasan</h4>
  <p>Pembatalan amplitudo refleksi-refleksi terhadap transmisi-transmisi; keadaan NOON (|2,0&gt; + |0,2&gt;)/sqrt(2); visibilitas dip.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Visibilitas V = (R_max - R_min) / R_max; keterlambatan waktu tiba delta tau.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan |1,1&gt; = a_in^dagger b_in^dagger |0&gt;; (2) substitusikan transformasi BS 50:50; (3) batalkan suku a_out^dagger b_out^dagger yang saling berlawanan tanda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Koinsidensi jauh R_max = 1000 cps turun ke R_min = 40 cps saat tunda nol sehingga visibilitas HOM adalah (1000 - 40)/1000 = 0,96 (96%). Latihan: Jika R_min = 250 cps pada R_max = 1000 cps, berapa visibilitasnya? Jawaban: 0,75 (75%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pemakaian efek HOM untuk gerbang CNOT fotonik pada komputasi kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 6.3; Fox (2006), Bab 6.4. Menuju interferometer Mach-Zehnder di Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua foton selalu keluar terpisah seperti kelereng klasik jika masuk dari port berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Interferometer Mach-Zehnder dengan Satu Foton</h3></summary>
  <p><strong>Catatan:</strong> Interferensi amplitudo jalur tunggal</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung probabilitas deteksi di kedua port keluaran Mach-Zehnder sebagai fungsi beda fase.</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi BS1, pergeseran fase e^(i phi n), dan BS2; komplementaritas informasi jalur dan frinji.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beda fase phi (rad); probabilitas P_1 = cos^2(phi/2) dan P_2 = sin^2(phi/2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Transformasikan operator melalui BS pertama; (2) terapkan geser fase e^(i phi n) pada satu lengan; (3) transformasikan melalui BS kedua lalu hitung nilai harap &lt;n_1&gt; dan &lt;n_2&gt;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada beda fase phi = pi/3 (60 derajat), P_1 = cos^2(30 derajat) = 0,75 dan P_2 = sin^2(30 derajat) = 0,25. Latihan: Hitung P_1 dan P_2 pada phi = pi/2. Jawaban: Keduanya 0,50.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada satu foton murni; batas presisi multi-foton dikaji pada Bab 4.D.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 6.4; Fox (2006), Bab 6.5. Melengkapi batas sensitivitas fase Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung probabilitas port sebagai cos(phi) alih-alih cos^2(phi/2) sehingga muncul nilai negatif tak fisis.</p>
  </details>
  <details>
  <summary><h3>D. Batas Kuantum Standar (SQL) pada Fase Interferometer</h3></summary>
  <p><strong>Catatan:</strong> Skala ketidakpastian 1/sqrt(N)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan batas presisi fase minimum untuk cahaya koheren dalam interferometer.</p>
  <h4>Poin bahasan</h4>
  <p>Propagasi kesalahan dari varians foton Poisson; perbandingan SQL (1/sqrt(N)) terhadap batas Heisenberg (1/N).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta phi (rad): ketidakpastian fase; N = &lt;n&gt; rata-rata jumlah foton per pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Nyatakan intensitas keluar I(phi) = I_0 sin^2(phi/2); (2) hitung turunan |dI/dphi|; (3) bagi simpangan baku Delta I = sqrt(N) dengan |dI/dphi|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan N = 1,0e4 foton koheren, Delta phi_SQL = 1/sqrt(1e4) = 0,010 rad. Latihan: Berapa N yang dibutuhkan agar Delta phi_SQL = 0,001 rad? Jawaban: 1,0e6 foton.</p>
  <h4>Batas Cakupan</h4>
  <p>Peningkatan melewati SQL dengan squeezing dibahas pada Bab 9 dan Bab 12.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 11.2; Fox (2006), Bab 7.5. Terhubung ke model rugi BS di Bab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan daya 2 kali melipatgandakan presisi fase, padahal hanya meningkat faktor sqrt(2).</p>
  </details>
  <details>
  <summary><h3>E. Kompensasi Kerugian Beam Splitter dengan Model Kanal</h3></summary>
  <p><strong>Catatan:</strong> Model absorpsi sebagai BS fiktif</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan rugi optik linier menggunakan beam splitter fiktif yang mencampur derau vakum.</p>
  <h4>Poin bahasan</h4>
  <p>Transmitansi T = eta; pencampuran mode lingkungan |0&gt;_env; konsekuensi terhadap SNR dan kemurnian keadaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transmitansi eta (0 sampai 1); operator lingkungan c_in dalam keadaan vakum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis a_out = sqrt(eta) a_in + sqrt(1 - eta) c_in; (2) hitung &lt;n_out&gt; = eta &lt;n_in&gt;; (3) hitung varians keluaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berkas n_bar = 10 melewati filter T = 0,80 memberi &lt;n_out&gt; = 8,0 foton dengan kontribusi mode vakum 20%. Latihan: Hitung &lt;n_out&gt; jika dua filter T = 0,80 dipasang seri. Jawaban: 6,4 foton.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ini diterapkan lebih lanjut pada rugi squeezing di Bab 9.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 8.2; Scully dan Zubairy (1997), Bab 8. Menutup Blok I dengan representasi ruang fase Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengalikan sinyal dengan sqrt(eta) tanpa menambahkan suku derau vakum sqrt(1 - eta) c_in.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Representasi Ruang Fase: Wigner, P, dan Q</h2></summary>
<p><strong>Catatan:</strong> Menggambarkan keadaan cahaya menggunakan fungsi kuasi-probabilitas.</p>
  <details>
  <summary><h3>A. Fungsi Wigner W(x, p) untuk Vakum dan Koheren</h3></summary>
  <p><strong>Catatan:</strong> Distribusi Gaussian positif</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi bentuk analitik fungsi Wigner untuk keadaan vakum dan keadaan koheren.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi Wigner riil namun dapat bernilai negatif pada keadaan non-Gaussian; distribusi marginal memberi probabilitas kuadratur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>W(x, p) pada ruang fase tak berdimensi; pusat (x_0, p_0); integral total int W dx dp = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan keadaan vakum ke rumus W(x, p) = (1/pi) exp(-(x^2 + p^2)); (2) geser pusat sebesar (sqrt(2) Re alpha, sqrt(2) Im alpha) untuk keadaan koheren; (3) verifikasi marginal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada keadaan vakum di titik asal (0,0), W(0,0) = 1/pi = 0,3183; pada jari-jari r = 1, nilainya turun menjadi 0,3183 e^-1 = 0,1171. Latihan: Berapa nilai puncak W untuk keadaan Fock |1&gt; di titik asal? Jawaban: -1/pi = -0,3183.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail tomografi pengukuran Wigner dibahas pada Bab 5.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.6; Scully dan Zubairy (1997), Bab 3.3. Berlanjut ke fungsi P di Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi Wigner adalah distribusi probabilitas klasik biasa padahal dapat bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>B. Representasi P Glauber-Sudarshan</h3></summary>
  <p><strong>Catatan:</strong> Kriteria nonklasikalitas P</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan penguraian matriks densitas rho dalam basis keadaan koheren diagonal.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk rho = int P(alpha) |alpha&gt;&lt;alpha| d^2 alpha; sifat positif untuk cahaya klasik dan singular untuk cahaya kuantum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P(alpha): fungsi kuasi-probabilitas Glauber-Sudarshan; distribusi delta Dirac pada laser ideal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Uji apakah rho dapat ditulis sebagai campuran cembung |alpha&gt;&lt;alpha|; (2) periksa kenegatifan P; (3) tandai keadaan sebagai nonklasik jika P negatif atau lebih singular dari delta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk cahaya termal n_bar = 2,0, P(alpha) = (1/(pi n_bar)) exp(-|alpha|^2 / n_bar) sehingga puncak di alpha = 0 bernilai 1/(2pi) = 0,1592. Latihan: Hitung puncak P(0) termal untuk n_bar = 5,0. Jawaban: 1/(5pi) = 0,0637.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perhitungan distribusi P teregularisasi untuk simulasi numerik kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.5; Scully dan Zubairy (1997), Bab 3.1. Berbanding terbalik dengan fungsi Q di Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap P(alpha) selalu dapat digambarkan sebagai kurva mulus seperti Gaussian pada keadaan Fock atau squeezed.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Q Husimi yang Selalu Positif</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran heterodin langsung</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung fungsi Q Husimi sebagai tumpang tindih langsung dengan keadaan koheren.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat selalu riil dan non-negatif; pelebaran ketidakpastian akibat konvolusi Gaussian dengan vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q(alpha) = (1/pi) |&lt;alpha|psi&gt;|^2; batas nilai 0 &lt;= Q(alpha) &lt;= 1/pi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung inner product &lt;alpha|psi&gt;; (2) kuadratkan modulusnya; (3) bagi dengan pi lalu integralkan untuk cek normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada keadaan Fock |1&gt;, Q(alpha) = (1/pi) |alpha|^2 exp(-|alpha|^2) mencapai puncak pada |alpha| = 1 sebesar 1/(pi e) = 0,1171. Latihan: Berapa nilai Q(0) untuk keadaan Fock |1&gt;? Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Resolusi negatif Wigner tidak terlihat langsung pada fungsi Q karena sudah terhalus.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.5; Scully dan Zubairy (1997), Bab 3.2. Membuka visualisasi elips squeezing di Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengidentifikasi sifat nonklasik hanya dari tanda negatif fungsi Q (mustahil karena Q &gt;= 0).</p>
  </details>
  <details>
  <summary><h3>D. Visualisasi Squeezed State sebagai Elips</h3></summary>
  <p><strong>Catatan:</strong> Sumbu minor tertekan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambarkan penyempitan satu sumbu kuadratur sambil menjaga luas elips ruang fase.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio sumbu e^-r dan e^+r; orientasi sudut fase theta/2; perbandingan terhadap lingkaran vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu minor Delta X_1 = (1/2) e^-r; sumbu mayor Delta X_2 = (1/2) e^+r; luas elips pi Delta X_1 Delta X_2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung faktor squeezing r dari target dB; (2) skalakan sumbu minor dengan e^-r dan sumbu mayor dengan e^+r; (3) putar elips sebesar theta/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada squeezing 6,02 dB (e^2r = 4, r = 0,693), Delta X_1 menyusut dari 0,50 menjadi 0,25 dan Delta X_2 melebar menjadi 1,00. Latihan: Hitung luas elips pi Delta X_1 Delta X_2 tersebut. Jawaban: 0,25 pi (tetap sama dengan vakum).</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan operator squeezing S(xi) diturunkan lengkap pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1; Fox (2006), Bab 7.2. Mengantar rekonstruksi tomografi di Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar kedua sumbu elips menyusut secara bersamaan, yang melanggar batas ketidakpastian Heisenberg.</p>
  </details>
  <details>
  <summary><h3>E. Tomografi Optik Kuantum Dasar</h3></summary>
  <p><strong>Catatan:</strong> Transformasi Radon terbalik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan rekonstruksi fungsi Wigner dari data pengukuran homodin pada banyak sudut fase.</p>
  <h4>Poin bahasan</h4>
  <p>Histograms kuadratur P(X_theta); proyeksi garis ruang fase; transformasi filtered back-projection.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut fase LO theta (0 sampai pi); distribusi marginal P(X_theta) = int W(x, p) dp'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pindai sudut fase LO dalam puluhan langkah; (2) rekam histogram arus selisih homodin; (3) terapkan invers transformasi Radon untuk membangun peta W(x, p).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan 18 langkah sudut terpisah 10 derajat (0 sampai 170 derajat) dan 10.000 sampel per sudut, total akuisisi mencapai 180.000 titik data. Latihan: Berapa lebar langkah sudut jika digunakan 36 sudut merata pada rentang [0, pi)? Jawaban: 5 derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi maximum likelihood (MLE) komputasi lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.4; Fox (2006), Bab 7.4. Menutup Blok I sebelum masuk ke Blok II Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengukur pada dua sudut ortogonal (0 dan 90 derajat) sehingga gagal mendeteksi elips miring.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Keadaan Koheren dan Operator Pergeseran</h2></summary>
<p><strong>Catatan:</strong> Menurunkan sifat dasar eigenstate operator anihilasi a|alpha&gt; = alpha|alpha&gt;.</p>
  <details>
  <summary><h3>A. Ekspansi dalam Basis Bilangan Fock</h3></summary>
  <p><strong>Catatan:</strong> Koefisien Poisson kompleks</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan keadaan koheren |alpha&gt; sebagai superposisi seluruh keadaan bilangan Fock.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat eigenstate a|alpha&gt; = alpha|alpha&gt;; hubungan amplitudo kompleks alpha dengan rata-rata foton |alpha|^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>c_n = e^(-|alpha|^2/2) alpha^n / sqrt(n!); probabilitas P(n) = |c_n|^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Substitusi ekspansi sum c_n |n&gt; ke a|alpha&gt; = alpha|alpha&gt;; (2) dapatkan relasi rekurensi c_n = (alpha/sqrt(n)) c_(n-1); (3) normalisasi agar sum |c_n|^2 = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk alpha = 2 (n_bar = 4), P(3) = e^-4 x 64/6 = 0,1954 dan P(4) = e^-4 x 256/24 = 0,1954. Latihan: Berapa rata-rata jumlah foton untuk alpha = 3i? Jawaban: |3i|^2 = 9 foton.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas fisis derau tembak laser nyata dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.1; Fox (2006), Bab 7.1. Menuju operator pergeseran di Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor normalisasi e^(-|alpha|^2/2) saat menghitung probabilitas P(n).</p>
  </details>
  <details>
  <summary><h3>B. Operator Pergeseran D(alpha)</h3></summary>
  <p><strong>Catatan:</strong> Pembangkitan |alpha&gt; dari vakum</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan operator uniter D(alpha) = exp(alpha a^dagger - alpha* a) untuk menggeser keadaan vakum.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema Baker-Campbell-Hausdorff; identitas D^dagger a D = a + alpha; invers D^(-1)(alpha) = D(-alpha).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D(alpha) uniter; parameter kompleks alpha.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk eksponen anti-Hermitian alpha a^dagger - alpha* a; (2) terapkan identitas BCH dengan [a, a^dagger] = 1; (3) hasilkan D(alpha)|0&gt; = |alpha&gt;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pergeseran berturut D(1) D(i) menghasilkan fase global exp(i Im(1 x -i)) = e^-i kali D(1 + i). Latihan: Berapa nilai rata-rata foton dari D(2) D(1)|0&gt;? Jawaban: |3|^2 = 9 foton.</p>
  <h4>Batas Cakupan</h4>
  <p>Kombinasi D(alpha) dengan operator squeezing S(xi) dikaji di Bab 10.C.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.2; Scully dan Zubairy (1997), Bab 2.2. Berlanjut ke ketidakortogonalan di Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua operator pergeseran D(alpha) dan D(beta) selalu saling komut tanpa faktor fase.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakortogonalan Keadaan Koheren</h3></summary>
  <p><strong>Catatan:</strong> Tumpang tindih eksponensial</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung besar tumpang tindih dua keadaan koheren berbeda dalam ruang Hilbert.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus |&lt;beta|alpha&gt;|^2 = e^(-|alpha - beta|^2); sifat overcomplete resolution of identity.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inner product kompleks &lt;beta|alpha&gt;; jarak ruang fase |alpha - beta|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan ekspansi Fock kedua keadaan; (2) jumlahkan deret eksponensial; (3) ambil kuadrat modulus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk alpha = 1 dan beta = -1, jarak |alpha - beta| = 2 sehingga |&lt;-1|1&gt;|^2 = e^-4 = 0,0183. Latihan: Berapa tumpang tindih untuk alpha = 3 dan beta = 0? Jawaban: e^-9 = 1,23e-4.</p>
  <h4>Batas Cakupan</h4>
  <p>Dampak ketidakortogonalan terhadap pemisahan sinyal QKD berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.1; Scully dan Zubairy (1997), Bab 2.1. Menuju evolusi waktu di Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan |alpha&gt; dan |-alpha&gt; sebagai dua basis ortogonal sempurna pada |alpha| kecil.</p>
  </details>
  <details>
  <summary><h3>D. Evolusi Waktu dan Fase Optik Koheren</h3></summary>
  <p><strong>Catatan:</strong> Rotasi lingkaran di ruang fase</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana keadaan koheren berevolusi di bawah Hamiltonian osilator harmonik.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat tetap koheren |alpha(t)&gt; = |alpha e^(-i omega t)&gt;; nilai harap medan listrik sinusoidal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut mode omega (rad/s); operator evolusi U(t) = exp(-i omega n t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Terapkan U(t) pada ekspansi Fock |alpha&gt;; (2) gabungkan faktor e^(-i n omega t) ke alpha^n; (3) hitung &lt;E(t)&gt; proporsional Re(alpha e^(-i omega t)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk alpha = 2 (fase awal 0) dan omega = 3,0e15 rad/s, pada t = pi/(2 omega) = 0,524 fs keadaan menjadi |-2i&gt;. Latihan: Berapa besar rata-rata jumlah foton |alpha(t)|^2 sepanjang evolusi bebas? Jawaban: Tetap 4 foton.</p>
  <h4>Batas Cakupan</h4>
  <p>Evolusi dalam medium nonlinier Kerr dibahas terpisah pada Bab 12.B.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.3; Fox (2006), Bab 7.1. Menutup dasar ke keadaan minimum Bab 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira paket koheren melebar seperti paket gelombang partikel bebas terhadap waktu.</p>
  </details>
  <details>
  <summary><h3>E. Keadaan Ketidakpastian Minimum untuk |alpha&gt;</h3></summary>
  <p><strong>Catatan:</strong> Derau isotropik di semua fase</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa Delta X_1 = Delta X_2 = 1/2 berlaku untuk setiap nilai kompleks alpha.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi nilai harap &lt;a^2&gt; = alpha^2; kesamaan fluktuasi dengan vakum; alasan keadaan koheren paling klasik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Varians (Delta X_1)^2 = &lt;X_1^2&gt; - &lt;X_1&gt;^2; produk Heisenberg minimal 1/4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung &lt;X_1&gt; = Re(alpha); (2) hitung &lt;X_1^2&gt; memakai komutator [a, a^dagger] = 1; (3) buktikan selisihnya konstan 1/4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baik pada alpha = 0,1 maupun alpha = 1000, varians kedua kuadratur tetap tepat 0,25 sehingga Delta X_1 Delta X_2 = 0,25. Latihan: Berapa rasio sinyal terhadap derau (SNR) amplitudo untuk alpha = 100? Jawaban: 100 / 0,5 = 200.</p>
  <h4>Batas Cakupan</h4>
  <p>Penekanan varians di bawah 0,25 memerlukan squeezing (Bab 9-10).</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.1; Fox (2006), Bab 7.1. Membuka kajian shot noise Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fluktuasi absolut kuadratur membesar saat intensitas laser dinaikkan, padahal hanya fluktuasi intensitas Delta n yang naik sebagai sqrt(n).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Batas Derau Tembak (Shot Noise) dan Laser Nyata</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan sifat Poisson keadaan koheren dengan limit pengukuran fotodioda.</p>
  <details>
  <summary><h3>A. Asal Kuantum Derau Tembak pada Fotodioda</h3></summary>
  <p><strong>Catatan:</strong> Varians arus 2 e I_dc B_w</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung arus derau tembak rms pada detektor fotodioda akibat statistik Poisson foton.</p>
  <h4>Poin bahasan</h4>
  <p>Konversi foton ke fotoelektron; spektrum derau putih Schottky; hubungan terhadap lebar pita elektronik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>e = 1,602e-19 C; arus searah I_dc (A); lebar pita deteksi B_w (Hz); i_sn rms (A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan I_dc dari daya dan responsivitas fotodioda; (2) kalikan 2 e I_dc B_w; (3) tarik akar kuadrat untuk arus rms.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk I_dc = 1,0 mA dan B_w = 1,0 MHz, i_sn = sqrt(2 x 1,602e-19 x 1e-3 x 1e6) = 17,9 nA. Latihan: Berapa i_sn jika lebar pita diperkecil ke 250 kHz? Jawaban: 8,95 nA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas derau termal Johnson-Nyquist resistor penguat secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5.4; Gerry dan Knight (2023), Bab 3.2. Melanjutkan Bab 6.E menuju Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai lebar pita penuh osiloskop tanpa memfilter sehingga derau terukur membengkak.</p>
  </details>
  <details>
  <summary><h3>B. Fluktuasi Jumlah Foton vs Fluktuasi Fase</h3></summary>
  <p><strong>Catatan:</strong> Batas angka-fase n_bar besar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan trade-off antara ketelitian jumlah foton dan ketelitian fase pada laser kuat.</p>
  <h4>Poin bahasan</h4>
  <p>Pendekatan tangen lingkaran ruang fase; Delta n = sqrt(n_bar); Delta phi = 1/(2 sqrt(n_bar)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta n (foton); Delta phi (rad); syarat n_bar &gt;&gt; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung Delta n = sqrt(n_bar); (2) bagi jari-jari vakum 1/2 dengan |alpha| = sqrt(n_bar); (3) cek hasil kali Delta n Delta phi = 1/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n_bar = 1,0e8 foton, Delta n = 1,0e4 (0,01%) dan Delta phi = 5,0e-5 rad. Latihan: Berapa Delta phi jika n_bar = 2,5e7? Jawaban: 1,0e-4 rad.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk keadaan amplitudo sangat lemah dibahas terpisah pada Bab 8.B.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 2.7; Fox (2006), Bab 7.1. Berlanjut ke derau teknis RIN di Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ketidakpastian fase tetap berlaku presisi sebagai 1/(2 sqrt(n_bar)) saat n_bar &lt; 1.</p>
  </details>
  <details>
  <summary><h3>C. Derau Teknis Laser (RIN) vs Shot Noise</h3></summary>
  <p><strong>Catatan:</strong> Jendela frekuensi quantum-limited</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan derau teknis klasik dari lantai derau tembak kuantum pada spektrum frekuensi.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber RIN (getaran rongga, fluktuasi arus pompa); ketergantungan RIN proporsional P^2 vs shot noise proporsional P.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RIN (dBc/Hz): Relative Intensity Noise; frekuensi sudut analisis Omega (MHz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur rapat spektrum daya derau terhadap frekuensi; (2) identifikasi penurunan tajam di bawah beberapa MHz; (3) periksa apakah daya derau naik linear terhadap daya laser (tanda shot noise).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika daya laser digandakan dan lantai derau di 5 MHz naik tepat 3,0 dB (faktor 2), pengukuran sudah quantum-noise limited; jika naik 6,0 dB (faktor 4), derau klasik masih dominan. Latihan: Berapa dB kenaikan shot noise saat daya naik 10 kali? Jawaban: 10 dB.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur balanced homodyne untuk menghapus RIN diuraikan pada Bab 12.C.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5.4 dan Bab 7.3. Menuju pulsa teredam di Bab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari squeezing di frekuensi rendah ratusan hertz tanpa memodulasi atau menstabilkan rongga.</p>
  </details>
  <details>
  <summary><h3>D. Keadaan Koheren Berpulsa dan Atenuasi</h3></summary>
  <p><strong>Catatan:</strong> Peluang multi-foton n &gt;= 2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung fraksi pulsa multi-foton ketika laser berpulsa diredam filter neutral density.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan OD filter dengan transmisi 10^(-OD); evaluasi P(n &gt;= 2) = 1 - P(0) - P(1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>OD (Optical Density); n_bar keluaran = n_bar awal x 10^(-OD).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Konversi nilai dB atau OD atenuasi ke faktor transmisi T; (2) kalikan dengan jumlah foton pulsa awal; (3) hitung peluang multi-foton bersyarat P(n &gt;= 2)/P(n &gt;= 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser 10^6 foton/pulsa melewati OD 6 (T = 10^-6) memberi n_bar = 1,0 dengan P(n &gt;= 2) = 1 - 2e^-1 = 0,264 (26,4%). Latihan: Hitung P(n &gt;= 2) untuk n_bar = 0,20. Jawaban: 0,0175 (1,75%).</p>
  <h4>Batas Cakupan</h4>
  <p>Implikasi terhadap serangan photon-number splitting pada QKD berada di cabang Informasi Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 10.2; Gerry dan Knight (2023), Bab 3.2. Mengantar sifat non-dispersif di Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira meredam laser hingga rata-rata 0,1 foton per pulsa sepenuhnya menghilangkan pulsa 2 foton.</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas Non-Dispersif Keadaan Koheren</h3></summary>
  <p><strong>Catatan:</strong> Propagasi bebas dalam ruang hampa</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi terjaganya bentuk paket koheren saat merambat melalui media ideal tanpa dispersi.</p>
  <h4>Poin bahasan</h4>
  <p>Invariansi rasio aspek lingkaran vakum; perbandingan cepat terhadap pelebaran paket Gaussian Schrödinger.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan fase c/n; fase akumulasi phi = k z - omega t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Nyatakan evolusi ruang sebagai penggantian t dengan t - z/v; (2) periksa varians kuadratur di setiap posisi z; (3) konfirmasi varians tetap 0,25.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsa koheren 1064 nm merambat 100 m di udara vakum tetap memiliki varians kuadratur tepat 0,25 tanpa pelebaran kuantum tambahan. Latihan: Berapa fase yang terakumulasi dalam jarak 1,064 um? Jawaban: 2pi radian.</p>
  <h4>Batas Cakupan</h4>
  <p>Dispersi kromatik serat optik nyata dibahas pada kelompok Fotonika.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.3. Menutup Bab 7 sebelum interaksi koheren Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan pelebaran pulsa waktu akibat dispersi grup klasik dengan ketidakpastian ruang fase kuadratur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Model Interaksi Koheren dan Kopling Fase</h2></summary>
<p><strong>Catatan:</strong> Mengulas pembentukan keadaan koheren dari arus klasik serta superposisi makroskopis.</p>
  <details>
  <summary><h3>A. Pembangkitan Keadaan Koheren dari Arus Klasik</h3></summary>
  <p><strong>Catatan:</strong> Interaksi dipol linier</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa sumber arus klasik yang berosilasi menghasilkan keadaan koheren murni.</p>
  <h4>Poin bahasan</h4>
  <p>Hamiltonian interaksi linear H_int = -j(t) . A; solusi operator evolusi berbentuk operator pergeseran D(alpha).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Amplitudo alpha sebanding dengan komponen Fourier arus J(omega) pada frekuensi mode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis operator evolusi U = T exp(-i/hbar int H_int dt); (2) gunakan sifat linier terhadap a dan a^dagger; (3) identifikasi U|0&gt; = D(alpha)|0&gt;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika arus puncak digandakan 3 kali dalam interaksi linier, |alpha| naik 3 kali sehingga rata-rata jumlah foton &lt;n&gt; naik 9 kali. Latihan: Jika daya sumber klasik dinaikkan 4 kali, berapa rasio kenaikan &lt;n&gt;? Jawaban: 4 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembangkitan squeezed state memerlukan interaksi kuadratik (Bab 10 dan 12).</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.4; Scully dan Zubairy (1997), Bab 2.3. Berlanjut ke fase kecil Bab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira proses pemancaran klasik dari antena radio menghasilkan keadaan bilangan Fock.</p>
  </details>
  <details>
  <summary><h3>B. Ketakpastian Fase Optik pada Amplitudo Kecil</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan alpha = 0,5 vs 50</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana ketidakpastian sudut fase membesar saat lingkaran vakum mendekati titik asal.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep operator fase Pegg-Barnett secara ringkas; taksiran geometris sin(Delta phi/2) ~ 1/(2|alpha|).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut fase phi; estimasi Delta phi pada |alpha| kecil vs besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gambar lingkaran jari-jari 1/2 berpusat di |alpha|; (2) tarik dua garis singgung dari titik asal; (3) hitung sudut apit untuk memperkirakan sebaran fase.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk |alpha| = 50, sudut apit sekitar 2 x arcsin(0,5/50) = 0,020 rad (1,15 derajat); untuk |alpha| = 0,5, lingkaran tepat menyentuh titik asal sehingga fase tersebar penuh. Latihan: Hitung taksiran sudut apit untuk |alpha| = 10. Jawaban: 0,100 rad (5,73 derajat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan matriks operator fase Pegg-Barnett berdimensi hingga secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 2.7; Scully dan Zubairy (1997), Bab 2.5. Menuju keadaan kucing Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus approksimasi Delta phi = 1/(2|alpha|) pada |alpha| = 0,1 yang memberi hasil &gt; 2pi.</p>
  </details>
  <details>
  <summary><h3>C. Keadaan Kucing Schrödinger Optik</h3></summary>
  <p><strong>Catatan:</strong> Superposisi |alpha&gt; + |-alpha&gt;</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis interferensi kuantum pada superposisi dua keadaan koheren berlawanan fase.</p>
  <h4>Poin bahasan</h4>
  <p>Normalisasi keadaan kucing genap dan ganjil; pembatalan suku Fock ganjil atau genap; negativitas fungsi Wigner.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|cat_+&gt; = N_+ (|alpha&gt; + |-alpha&gt;); faktor normalisasi N_+ = 1/sqrt(2(1 + e^(-2|alpha|^2))).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis ekspansi Fock |alpha&gt; dan |-alpha&gt;; (2) jumlahkan untuk menyisakan n genap; (3) hitung nilai harap &lt;n&gt; = |alpha|^2 tanh(|alpha|^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk |alpha| = 2, faktor e^-8 = 3,35e-4 sangat kecil sehingga N_+ ~ 0,7071 dan &lt;n&gt; ~ 4,00 foton dengan P(1) = P(3) = 0. Latihan: Berapa nilai P(2) untuk |cat_+&gt; pada |alpha| = 2? Jawaban: Sekitar 2 x 0,1465 = 0,293.</p>
  <h4>Batas Cakupan</h4>
  <p>Protokol pemakaian keadaan kucing dalam koreksi galat berada di cabang Informasi Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.7; Fox (2006), Bab 7.5. Menuju dekoherensi di Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira superposisi |alpha&gt; + |-alpha&gt; identik dengan campuran statistik klasik 50:50 keduanya.</p>
  </details>
  <details>
  <summary><h3>D. Kerentanan Dekoherensi Superposisi Koheren</h3></summary>
  <p><strong>Catatan:</strong> Laju peluruhan |alpha|^2 gamma</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa frinji interferensi keadaan kucing menghilang jauh lebih cepat daripada energi rata-ratanya.</p>
  <h4>Poin bahasan</h4>
  <p>Aksi operator kehilangan satu foton a|cat_+&gt; -&gt; |cat_-&gt;; skala waktu dekoherensi tau_dec ~ 1/(2 |alpha|^2 gamma).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju redaman rongga gamma (s^-1); jumlah foton awal n_bar = |alpha|^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan laju kehilangan foton tunggal gamma; (2) kalikan dengan 2 |alpha|^2; (3) bandingkan tau_dec dengan umur foton 1/gamma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n_bar = 100 foton dan waktu hidup rongga 1/gamma = 1,0 ms, waktu dekoherensi superposisi kucing hanya 1 ms / 200 = 5,0 us. Latihan: Berapa tau_dec jika n_bar = 25 pada rongga yang sama? Jawaban: 20 us.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan persamaan master Lindblad penuh dibahas di mata kuliah fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 8.3; Scully dan Zubairy (1997), Bab 8. Menuju deteksi homodin Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keadaan kucing makroskopis sama awetnya dengan laser klasik tunggal terhadap redaman serat.</p>
  </details>
  <details>
  <summary><h3>E. Peran Keadaan Koheren sebagai Acuan Homodin</h3></summary>
  <p><strong>Catatan:</strong> Penguatan sinyal dengan LO kuat</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana local oscillator koheren mengangkat sinyal kuantum lemah ke tingkat arus makroskopis.</p>
  <h4>Poin bahasan</h4>
  <p>Pencampuran sinyal lemah dengan alpha_LO &gt;&gt; 1 di BS 50:50; suku silang 2 |alpha_LO| X_theta.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Amplitudo LO |alpha_LO|; sudut fase LO theta; daya optik LO P_LO.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung jumlah foton sinyal dan LO; (2) terapkan transformasi BS 50:50; (3) ambil selisih intensitas kedua port untuk menghapus |alpha_LO|^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika P_LO = 5,0 mW dan daya sinyal setara 1 foton (~10^-15 W), penguatan heterodin amplitudo berbanding lurus dengan sqrt(5e-3/1e-15) ~ 2,2e6. Latihan: Jika P_LO dinaikkan 4 kali, berapa kali kenaikan amplitudo sinyal selisih homodin? Jawaban: 2 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian elektronik balanced homodyne diuraikan pada Bab 12.C.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.4; Fox (2006), Bab 7.3. Menutup Blok II sebelum masuk ke squeezing Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan local oscillator terlalu lemah sehingga derau elektronik penguat menenggelamkan fluktuasi kuantum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Batas Keadaan Koheren dan Motivasi Squeezing</h2></summary>
<p><strong>Catatan:</strong> Mengapa aplikasi presisi tinggi membutuhkan penekanan derau di bawah batas vakum.</p>
  <details>
  <summary><h3>A. Batas Sensitivitas Interferometer Berbasis Koheren</h3></summary>
  <p><strong>Catatan:</strong> Hukum akar kuadrat daya laser</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung trade-off biaya daya laser untuk menaikkan sensitivitas pengukuran fase klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Skala 1/sqrt(P); beban termal cermin optik; batas kerusakan lapisan anti-refleksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya laser P (W); sensitivitas regangan h atau beda fase Delta phi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan target peningkatan sensitivitas k; (2) kuadratkan k untuk memperoleh kenaikan daya laser k^2; (3) evaluasi kenaikan panas termal pada cermin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaikkan sensitivitas interferometer 10 kali dari cahaya koheren menuntut daya laser 100 kali lebih besar (misalnya dari 10 W ke 1000 W). Latihan: Berapa faktor kenaikan daya untuk peningkatan sensitivitas 5 kali? Jawaban: 25 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode injeksi squeezing sebagai pengganti daya tinggi dibahas di Bab 9.C dan Bab 12.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 11.2; Fox (2006), Bab 7.5. Berlanjut ke tekanan radiasi di Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan daya dua kali akan menekan batas shot noise fase sebesar dua kali penuh.</p>
  </details>
  <details>
  <summary><h3>B. Trade-Off Derau Amplitudo dan Tekanan Radiasi</h3></summary>
  <p><strong>Catatan:</strong> Komplementaritas dua sumber derau kuantum</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung keseimbangan antara derau tembak fase (turun sebagai 1/sqrt(P)) dan tekanan radiasi (naik sebagai sqrt(P)).</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh momentum foton 2 hbar k pada cermin bermassa m; titik minimum SQL.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa cermin m (kg); frekuensi getaran Omega (rad/s); daya laser P.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis varians shot noise S_sn ~ 1/P; (2) tulis varians tekanan radiasi S_rp ~ P/(m^2 Omega^4); (3) cari nilai P optimal saat S_sn = S_rp.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika P = 4 P_opt, maka derau shot turun menjadi 0,50 kali tetapi derau tekanan radiasi naik menjadi 2,00 kali sehingga derau total naik dari sqrt(2) ke sqrt(4,25) = 2,06. Latihan: Pada rasio P/P_opt berapa derau total paling minimum? Jawaban: Tepat 1,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail sistem suspensi bandul mekanik LIGO.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 11.3; Fox (2006), Bab 7.5. Memperkenalkan squeezing di Bab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan derau tekanan radiasi ketika daya optik di dalam rongga sudah mencapai ratusan kilowatt.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Kerja Squeezing Kuadratur</h3></summary>
  <p><strong>Catatan:</strong> Redistribusi varians di bawah vakum</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan cara menekan varians pada satu kuadratur sambil memperlebar kuadratur ortogonalnya.</p>
  <h4>Poin bahasan</h4>
  <p>Pemenuhan batas minimum Heisenberg; keuntungan setara menaikkan daya efektif tanpa beban panas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor squeezing S_dB = -10 log10(V / V_vac) untuk varians V.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan varians kuadratur yang ingin diukur; (2) hitung rasio V / V_vac; (3) konversi ke peningkatan daya ekuivalen P_eff = P_0 (V_vac / V).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menekan varians fase sebesar 6,02 dB (V/V_vac = 0,25) setara dengan menaikkan daya laser 4 kali lipat tanpa menambah panas cermin. Latihan: Berapa peningkatan daya ekuivalen untuk squeezing 10 dB? Jawaban: 10 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi operator S(xi) diturunkan lengkap pada Bab 10.A.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1; Fox (2006), Bab 7.2. Berlanjut ke perbandingan amplitudo vs fase Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka squeezing menghilangkan derau di semua fase secara bersamaan.</p>
  </details>
  <details>
  <summary><h3>D. Amplitude-Squeezed vs Phase-Squeezed Light</h3></summary>
  <p><strong>Catatan:</strong> Orientasi elips terhadap alpha</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat statistik foton antara squeezing amplitudo dan squeezing fase.</p>
  <h4>Poin bahasan</h4>
  <p>Sumbu minor sejajar alpha (sub-Poisson) vs tegak lurus alpha (super-Poisson); pilihan tepat sesuai observabel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Amplitudo alpha riil; sudut squeezing theta = 0 (amplitudo) atau theta = pi (fase).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gambarkan vektor alpha di sumbu X_1 positif; (2) arahkan sumbu minor sejajar X_1 untuk amplitude squeezing; (3) arahkan sejajar X_2 untuk phase squeezing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan alpha = 10 dan r = 0,693 (e^-2r = 0,25), amplitude squeezing memberi varians foton ~ 4 |alpha|^2 (0,25 x 0,25) = 25 (F = 0,25 &lt; 1), sedangkan phase squeezing memberi F = 4,0. Latihan: Keadaan mana yang menghasilkan F &lt; 1? Jawaban: Amplitude-squeezed light.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas squeezing polarisasi dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 7.2; Gerry dan Knight (2023), Bab 7.1. Menutup Bab 9 dengan rugi optik di Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan amplitude-squeezed light ketika ingin memperbaiki pembacaan fase kecil interferometer.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Desibel Squeezing dalam Eksperimen Nyata</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh efisiensi optik total eta</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung degradasi derajat squeezing terukur akibat rugi optik, absorpsi, dan ketidakefisienan detektor.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus pencampuran vakum V_out = eta V_in + (1 - eta) V_vac; batas maksimum squeezing pada rugi tertentu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>eta = eta_trans x eta_mode^2 x eta_det; V_vac = 1 (ternormalisasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung efisiensi total eta; (2) substitusi V_in = 10^(-S_in/10) ke V_out = eta V_in + (1 - eta); (3) konversi balik ke -10 log10(V_out).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Squeezing murni 10 dB (V_in = 0,10) melewati eta = 0,80 memberi V_out = 0,08 + 0,20 = 0,28 (-5,53 dB). Latihan: Berapa batas maksimum squeezing terukur jika rugi optik 50% (eta = 0,50) meski V_in = 0? Jawaban: 3,01 dB.</p>
  <h4>Batas Cakupan</h4>
  <p>Dampak efisiensi detektor terhadap statistik Fock sebelumnya telah dibahas di Bab 2.D.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.4; Fox (2006), Bab 7.3. Menjadi peringatan praktis di Bab 17.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kehilangan 10% daya hanya mengurangi 10% angka dB squeezing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Squeezed States dan Operator Squeezing</h2></summary>
<p><strong>Catatan:</strong> Membangun formalisme matematis S(xi) dan parameter squeezing r.</p>
  <details>
  <summary><h3>A. Definisi Operator Squeezing S(xi)</h3></summary>
  <p><strong>Catatan:</strong> Transformasi Bogoliubov</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan aksi uniter operator squeezing pada operator kreasi dan anihilasi.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk S(xi) = exp((xi* a^2 - xi a_dagger^2)/2); parameter xi = r e^(i theta); transformasi Bogoliubov.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>r &gt;= 0 (magnitudo squeezing); theta (sudut fase squeezing).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Terapkan identitas BCH pada S^dagger a S; (2) kumpulkan suku cosh(r) dan sinh(r); (3) pastikan [b, b^dagger] = 1 tetap terjaga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk r = 0,881 dan theta = 0, cosh(r) = 1,414 dan sinh(r) = 1,000 sehingga b = 1,414 a - 1,000 a_dagger. Latihan: Periksa nilai cosh^2(r) - sinh^2(r). Jawaban: 2,000 - 1,000 = 1,000.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap deret operator Lie tidak diturunkan ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1; Scully dan Zubairy (1997), Bab 2.7. Mengantar squeezed vacuum di Bab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira operator squeezing dapat dibentuk dari suku linear terhadap a dan a^dagger.</p>
  </details>
  <details>
  <summary><h3>B. Squeezed Vacuum State |xi&gt; = S(xi)|0&gt;</h3></summary>
  <p><strong>Catatan:</strong> Komponen bilangan foton genap</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rata-rata jumlah foton dan probabilitas Fock pada keadaan vakum tertekan.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai harap &lt;E&gt; = 0 namun &lt;n&gt; = sinh^2(r) &gt; 0; pembatalan seluruh P(n) ganjil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Probabilitas P(2k) = ((2k)! / (2^k k!)^2) tanh^(2k)(r) / cosh(r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung &lt;n&gt; = &lt;0|S^dagger a^dagger a S|0&gt; = sinh^2(r); (2) hitung P(0) = 1/cosh(r); (3) pastikan P(1) = P(3) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada r = 0,881, &lt;n&gt; = sinh^2(0,881) = 1,00 foton dan P(0) = 1/1,414 = 0,7071 sementara P(1) = 0. Latihan: Hitung &lt;n&gt; untuk r = 1,15 (10 dB). Jawaban: sinh^2(1,15) = 2,02 foton.</p>
  <h4>Batas Cakupan</h4>
  <p>Keterbelitan dua mode squeezed vacuum dibahas pada Bab 11.D.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.2; Fox (2006), Bab 7.2. Berlanjut ke displaced squeezed state Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka keadaan squeezed vacuum benar-benar tidak berisi foton sama sekali.</p>
  </details>
  <details>
  <summary><h3>C. Displaced Squeezed State D(alpha) S(xi)|0&gt;</h3></summary>
  <p><strong>Catatan:</strong> Squeezing dan pergeseran</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis keadaan umum Gaussian satu mode hasil kombinasi pergeseran dan penekanan.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai harap &lt;a_out&gt; = alpha; varians tetap dikendalikan r; sifat non-komutatif D dan S.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter kompleks alpha (posisi pusat) dan xi = r e^(i theta) (bentuk elips).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Terapkan S(xi) terlebih dahulu pada vakum; (2) geser pusat elips dengan D(alpha); (3) evaluasi &lt;n&gt; = |alpha|^2 + sinh^2(r).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk alpha = 3 dan r = 0,881 (sinh^2 r = 1,0), rata-rata jumlah foton total adalah &lt;n&gt; = 9,0 + 1,0 = 10,0 foton. Latihan: Hitung &lt;n&gt; jika alpha = 5 dan r = 0,881. Jawaban: 26,0 foton.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketidakpastian x-p diuraikan mendalam pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.2; Scully dan Zubairy (1997), Bab 2.7. Menuju varians kuadratur di Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan D(alpha) S(xi) menjadi S(xi) D(alpha) tanpa mengubah nilai alpha.</p>
  </details>
  <details>
  <summary><h3>D. Varians Kuadratur terhadap Parameter r</h3></summary>
  <p><strong>Catatan:</strong> Batas minimum Heisenberg</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung varians kedua kuadratur ortogonal sebagai fungsi eksponensial parameter r.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus (Delta X_1)^2 = (1/4) e^(-2r) dan (Delta X_2)^2 = (1/4) e^(2r) pada theta = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter r &gt;= 0; varians vakum 0,25.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih theta = 0; (2) hitung e^(-2r) dan e^(2r); (3) kalikan dengan 0,25 lalu konversi ke dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk r = 1,151 (e^(2r) = 10), (Delta X_1)^2 = 0,025 (-10 dB) dan (Delta X_2)^2 = 2,50 (+10 dB). Latihan: Hitung (Delta X_1)^2 untuk r = 0,347. Jawaban: 0,25 x 0,50 = 0,125 (-3,01 dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Kovarians saat theta != 0 dibahas di Bab 11.B.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1; Fox (2006), Bab 7.2. Menuju osilasi foton di Bab 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor 2 di dalam eksponen e^(-2r) sehingga nilai dB menjadi separuh dari nilai sebenarnya.</p>
  </details>
  <details>
  <summary><h3>E. Distribusi Foton Berosilasi pada Squeezed State</h3></summary>
  <p><strong>Catatan:</strong> Pola genap-ganjil P(n)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kemunculan osilasi naik-turun pada histogram jumlah foton akibat interferensi ruang fase.</p>
  <h4>Poin bahasan</h4>
  <p>Tumpang tindih elips terjepit dengan lingkaran Fock |n&gt;; kontribusi fase squeezing.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor amplitudo alpha riil; magnitudo r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi inner product &lt;n|D(alpha)S(r)|0&gt; memakai polinomial Hermite; (2) kuadratkan modulus; (3) bandingkan P(n) genap dan ganjil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada squeezed vacuum murni r = 1,0, P(0) = 0,648, P(1) = 0, P(2) = 0,188, P(3) = 0, P(4) = 0,082. Latihan: Berapa rasio P(2)/P(0) pada contoh tersebut? Jawaban: 0,290.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi polinomial Hermite kompleks secara manual.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.2; Scully dan Zubairy (1997), Bab 2.7. Menutup Bab 10 menuju ketidakpastian x-p Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira osilasi P(n) selalu disebabkan ketidakstabilan alat ukur di laboratorium.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Ketidakpastian x-p dan Relasi Heisenberg pada Mode Cahaya</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan kuadratur optik langsung dengan analogi osilator harmonik posisi-momentum.</p>
  <details>
  <summary><h3>A. Pemetaan Kuadratur ke Variabel x dan p Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Analogi osilator harmonik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan operator posisi dan momentum mekanis ke dalam kuadratur medan listrik X_1 dan X_2.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi x = sqrt(2 hbar/omega) X_1 dan p = sqrt(2 hbar omega) X_2; invariansi relasi komutasi [x, p] = i hbar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>x (posisi kuadratur, kg^(1/2) m); p (momentum kuadratur); konstanta hbar = 1,0546e-34 J s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis Hamiltonian mode H = (p^2 + omega^2 x^2)/2; (2) definisikan X_1 dan X_2; (3) periksa Delta x Delta p = 2 hbar Delta X_1 Delta X_2 &gt;= hbar/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Delta X_1 = 0,25 dan Delta X_2 = 1,00 (squeezing 6 dB), maka Delta x Delta p = 2 hbar (0,25 x 1,00) = hbar/2. Latihan: Berapa hasil kali Delta X_1 Delta X_2 di batas minimum Heisenberg? Jawaban: 0,25.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi kanonis sistem banyak mode.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 2.2; Fox (2006), Bab 7.2. Melanjutkan Bab 10.D menuju elips miring Bab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira besar batas ketidakpastian Delta x Delta p berubah saat frekuensi mode omega digandakan.</p>
  </details>
  <details>
  <summary><h3>B. Ketidakpastian Terkait Robertson-Schrödinger</h3></summary>
  <p><strong>Catatan:</strong> Kovarians pada elips miring</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung hubungan ketidakpastian umum ketika sumbu elips squeezing berputar terhadap sumbu X_1 dan X_2.</p>
  <h4>Poin bahasan</h4>
  <p>Suku kovarians simetris C_12 = (&lt;Delta X_1 Delta X_2 + Delta X_2 Delta X_1&gt;)/2; sudut rotasi elips theta/2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>C_12 (tak berdimensi); varians V_1 = (Delta X_1)^2 dan V_2 = (Delta X_2)^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung V_1, V_2, dan C_12; (2) evaluasi V_1 V_2 - C_12^2; (3) konfirmasi nilai &gt;= 1/16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk r = 0,693 (cosh 2r = 2,125; sinh 2r = 1,875) dan sudut theta = pi/2 (miring 45 derajat), V_1 = V_2 = 0,25 x 2,125 = 0,53125 dan C_12 = 0,25 x 1,875 = 0,46875 sehingga V_1 V_2 - C_12^2 = 0,2822 - 0,2197 = 0,0625. Latihan: Berapa nilai C_12 saat theta = 0? Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Formalisme umum untuk keadaan campuran dibahas singkat di Bab 11.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1; Scully dan Zubairy (1997), Bab 2.7. Berlanjut ke rotasi waktu di Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek V_1 V_2 &gt;= 1/16 dan melupakan suku kovarians C_12 saat elips miring.</p>
  </details>
  <details>
  <summary><h3>C. Rotasi Elips Ketidakpastian selama Evolusi Waktu</h3></summary>
  <p><strong>Catatan:</strong> Osilasi varians pada 2 omega</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana elips squeezing berputar di ruang fase seiring perambatan gelombang.</p>
  <h4>Poin bahasan</h4>
  <p>Varians berosilasi periodik dua kali tiap siklus optik; perbedaan fase terhadap local oscillator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut mode omega (rad/s); sudut fase terakumulasi phi(t) = omega t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Substitusi theta -&gt; theta - 2 omega t; (2) hitung V_1(t) = 0,25(cosh 2r - sinh 2r cos(2 omega t)); (3) baca periode osilasi pi/omega.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk cahaya 1000 nm (periode T = 3,33 fs), varians X_1 berosilasi antara minimum dan maksimum setiap setengah periode yaitu 1,67 fs. Latihan: Berapa kali varians X_1 mencapai minimum dalam satu periode optik penuh? Jawaban: 2 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas efek dispersi grup serat optik.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 7.2; Gerry dan Knight (2023), Bab 7.1. Menuju squeezing dua mode di Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka elips berputar pada frekuensi 2 omega alih-alih omega (variansnya yang berosilasi pada 2 omega).</p>
  </details>
  <details>
  <summary><h3>D. Two-Mode Squeezed Vacuum (Keadaan EPR Optik)</h3></summary>
  <p><strong>Catatan:</strong> Korelasi antar dua mode</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan korelasi posisi dan momentum antara mode signal dan idler.</p>
  <h4>Poin bahasan</h4>
  <p>Operator S_2(xi) = exp(xi* a b - xi a^dagger b^dagger); penekanan varians (X_1s - X_1i) dan (X_2s + X_2i).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing dua mode r; varians selisih e^(-2r) ternormalisasi vakum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Definisikan kuadratur gabungan X_- = (X_1s - X_1i)/sqrt(2); (2) hitung variansnya = 0,25 e^(-2r); (3) periksa masing-masing mode tunggal bersifat termal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada r = 0,881, varians masing-masing mode tunggal melebar menjadi cosh(2r) = 3,0 kali vakum (termal n_bar = 1,0), namun selisih kuadraturnya menyusut menjadi e^-1,762 = 0,172 (-7,65 dB). Latihan: Berapa rata-rata foton di tiap mode tunggal pada r = 0,881? Jawaban: 1,0 foton.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan EPR pada teleportasi kuantum dibahas di cabang Informasi Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.6; Scully dan Zubairy (1997), Bab 16. Menutup Bab 11 dengan matriks kovarians Bab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira masing-masing berkas signal dan idler tertekan sendiri-sendiri padahal keduanya secara lokal tampak termal.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Keadaan Gaussian Minimum</h3></summary>
  <p><strong>Catatan:</strong> Kemurnian dari matriks kovarians</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan determinan matriks kovarians sigma untuk menilai kemurnian keadaan cahaya Gaussian.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi Tr(rho^2) = 1/(4 sqrt(det sigma)); syarat keadaan murni det(sigma) = 1/16 (untuk normalisasi vakum 1/4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks kovarians 2x2 sigma = [[V_1, C_12], [C_12, V_2]]; kemurnian mu = Tr(rho^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Susun matriks sigma; (2) hitung determinan det(sigma) = V_1 V_2 - C_12^2; (3) hitung kemurnian 1/(4 sqrt(det sigma)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keadaan termal n_th = 1 memiliki V_1 = V_2 = 0,75 dan C_12 = 0 sehingga det(sigma) = 0,5625 dan kemurnian 1/(4 x 0,75) = 0,333. Latihan: Berapa kemurnian keadaan jika det(sigma) = 0,0625? Jawaban: 1,0 (keadaan murni).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan ini khusus untuk keadaan Gaussian; tidak berlaku untuk keadaan Fock |1&gt;.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Lampiran A dan Bab 7.4. Mengantar eksperimen pembangkitan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kemurnian hanya dari perkalian V_1 V_2 tanpa mengurangi kuadrat kovarians C_12^2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pembangkitan dan Deteksi Squeezed Light</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan teori squeezing dengan perangkat laboratorium OPO dan deteksi homodin.</p>
  <details>
  <summary><h3>A. Optical Parametric Oscillator di Bawah Ambang</h3></summary>
  <p><strong>Catatan:</strong> Kristal nonlinier chi^(2)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cara membangkitkan cahaya squeezed vacuum kontinu melalui OPO di bawah ambang osilasi.</p>
  <h4>Poin bahasan</h4>
  <p>Proses parametrik terbalik dalam rongga optik; kristal PPKTP/PPLN; kestabilan fase penguncian rongga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya pompa P; ambang osilasi P_th; efisiensi pelolosan rongga eta_esc.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Setel panjang gelombang pompa setengah dari target (532 nm -&gt; 1064 nm); (2) atur daya pompa P &lt; P_th; (3) ukur pengurangan varians pada port keluaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada OPO dengan eta_esc = 0,92 dan parameter pompa sqrt(P/P_th) = 0,50, varians tertekan mencapai V_out = 1 - 0,92 x (4 x 0,5)/(1 + 0,5)^2 = 1 - 0,818 = 0,182 (-7,4 dB). Latihan: Berapa V_out ideal jika eta_esc = 1,0 dan sqrt(P/P_th) = 0,50? Jawaban: 0,111 (-9,54 dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori optika nonlinier chi^(2) penuh tidak diturunkan ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.3; Fox (2006), Bab 7.3. Berlanjut ke metode Kerr Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan OPO jauh di atas ambang sambil mengharapkan keluaran squeezed vacuum murni.</p>
  </details>
  <details>
  <summary><h3>B. Efek Kerr Chi^(3) dalam Serat Optik</h3></summary>
  <p><strong>Catatan:</strong> Pergeseran fase bergantung intensitas</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan pembangkitan squeezing tanpa rongga resonansi melalui modulasi fase mandiri (SPM) serat optik.</p>
  <h4>Poin bahasan</h4>
  <p>Indeks bias n = n_0 + n_2 I; penekanan elips pada pulsa femtosecond; gangguan hamburan Brillouin termal (GAWBS).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien Kerr n_2 (m^2/W); panjang serat L (m); daya puncak P_peak (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung pergeseran fase nonlinier phi_NL = gamma P_peak L; (2) evaluasi efek rotasi-regangan pada lingkaran vakum; (3) kurangi derau GAWBS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsa laser berdaya puncak 100 W melalui serat gamma = 0,01 W^-1 m^-1 sepanjang 10 m memperoleh phi_NL = 10 rad. Latihan: Berapa panjang serat yang diperlukan agar phi_NL = 2 rad pada daya sama? Jawaban: 2,0 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Dispersi soliton optik lanjutan berada pada rumpun Fotonika.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 7.3; Gerry dan Knight (2023), Bab 7.5. Menuju teknik pembacaan homodin Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan hamburan Brillouin akustik termal saat menaikkan panjang serat silika.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Kerja Balanced Homodyne Detection</h3></summary>
  <p><strong>Catatan:</strong> Pengurangan arus dua fotodioda</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan sinyal selisih arus homodin yang proporsional langsung terhadap kuadratur X_theta.</p>
  <h4>Poin bahasan</h4>
  <p>Pencampuran sinyal lemah dan LO kuat pada BS 50:50; penghapusan derau amplitudo klasik LO; pemindaian fase piezo.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus selisih i_- = i_1 - i_2; sudut fase relatif theta; efisiensi kuantum fotodioda eta_d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung i_1 proporsional |alpha_LO + a_s|^2; (2) hitung i_2 proporsional |alpha_LO - a_s|^2; (3) kurangkan untuk memperoleh i_- proporsional 2 |alpha_LO| X_theta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan arus tiap fotodioda 2,0 mA dan efisiensi kuantum eta_d = 0,95, total daya derau tembak terukur berpatokan pada I_sum = 4,0 mA. Latihan: Berapa dB penurunan lantai sinyal jika daya LO dimatikan? Jawaban: Turun ke lantai derau elektronik gelap (sering &gt; 15 dB lebih rendah).</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian CMRR diperdalam pada Bab 12.D.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.4; Fox (2006), Bab 7.3. Berlanjut ke keseimbangan CMRR Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyesuaikan pencocokan mode spasial antara berkas LO dan sinyal sehingga visibilitas turun.</p>
  </details>
  <details>
  <summary><h3>D. Peran Common-Mode Rejection Ratio (CMRR)</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan penguatan detektor</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung seberapa baik rangkaian homodin menolak derau intensitas klasik dari local oscillator.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi CMRR = 20 log10(A_diff / A_cm); kalibrasi redaman salah satu lengan BS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CMRR (dB); selisih amplitudo relatif delta_gain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur daya sinyal satu fotodioda pada frekuensi uji; (2) ukur daya selisih kedua fotodioda saat jalur sinyal diblok; (3) hitung selisih dalam dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika satu lengan menghasilkan -30 dBm derau klasik dan sinyal selisih turun ke -75 dBm, maka CMRR rangkaian adalah 45 dB (penolakan faktor 31.600 daya). Latihan: Berapa CMRR jika daya selisih turun dari -20 dBm ke -60 dBm? Jawaban: 40 dB.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain papan PCB penguat transimpedansi.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 7.3. Menuju penerapan astronomi LIGO di Bab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ketidakseimbangan kapasitansi dioda sehingga CMRR anjlok di frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan Squeezed Light pada Detektor Gelombang Gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Peningkatan jangkauan LIGO</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tambahan jangkauan deteksi interferometer gelombang gravitasi akibat injeksi squeezing.</p>
  <h4>Poin bahasan</h4>
  <p>Peningkatan rasio sinyal-derau pada port gelap; squeezing bergantung frekuensi untuk meminimalisasi tekanan radiasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Squeezing terukur S_dB; faktor jangkauan jarak r_eff = r_0 x 10^(S_dB / 20).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur pengurangan derau pada pita sensitivitas (100-1000 Hz); (2) hitung faktor peningkatan jangkauan jarak; (3) pangkatkan tiga untuk estimasi volume ruang teramati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penekanan derau sebesar 3,0 dB pada LIGO menaikkan jangkauan jarak sebesar 10^(3/20) = 1,41 kali, sehingga volume alam semesta yang teramati naik 1,41^3 = 2,82 kali. Latihan: Berapa peningkatan volume pengamatan untuk squeezing efektif 6,0 dB? Jawaban: 2^3 = 8,0 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Fisika umum gelombang gravitasi berada di cabang Astrofisika dan Relativitas.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 11.3. Menutup Blok III sebelum masuk ke foton tunggal Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan volume pengamatan dengan faktor jarak saja tanpa memangkatkan tiga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Sumber Foton Tunggal Deterministik vs Probabilistik</h2></summary>
<p><strong>Catatan:</strong> Membedakan pemancar titik kuantum, pusat NV, dan sumber terpicu (heralded).</p>
  <details>
  <summary><h3>A. Indikator Kinerja Utama Sumber Foton Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Kemurnian, HOM, kecerahan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai mutu sumber foton tunggal menggunakan tiga metrik kuantitatif standar.</p>
  <h4>Poin bahasan</h4>
  <p>Kemurnian g^(2)(0) &lt; 0,01; ketakterbedaan visibilitas HOM V; efisiensi sumber-ke-serat (brightness).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>g^(2)(0); V_HOM; efisiensi total eta_src (foton/pulsa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur g^(2)(0) via HBT; (2) ukur V_HOM dari dua foton berurutan; (3) hitung laju klik terbagi laju pulsa pompa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser pompa 80 MHz memicu sumber efisiensi eta_src = 0,10 dan detektor efisiensi 0,80 menghasilkan laju deteksi 6,4e6 foton/s. Latihan: Berapa laju koinsidensi dua foton jika keduanya melalui sistem identik (0,10 x 0,80)^2 x 80 MHz? Jawaban: 5,12e5 cps.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail fabrikasi litografi mikrorongga.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6.2 dan Bab 8.3. Mengantar quantum dot di Bab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan g^(2)(0) rendah sambil menyembunyikan kecerahan yang sangat kecil.</p>
  </details>
  <details>
  <summary><h3>B. Quantum Dot Semikonduktor (InAs/GaAs)</h3></summary>
  <p><strong>Catatan:</strong> Emisi kaskade eksiton kriogenik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis sumber foton tunggal deterministik berbasis titik kuantum dalam mikrorongga pilar.</p>
  <h4>Poin bahasan</h4>
  <p>Transisi eksiton-ke-vakum; efek Purcell mempercepat emisi spontan; operasi pada 4 K.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor Purcell F_P; waktu hidup radiatif tau_0 ~ 1 ns; panjang gelombang emisi ~925 nm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan waktu hidup alami tau_0; (2) bagi dengan faktor Purcell F_P untuk memperoleh tau_cav; (3) cek pelebaran garis spektral Delta f = 1/(2pi tau_cav).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik kuantum tau_0 = 1,0 ns dalam mikropilar faktor Purcell F_P = 5 memiliki waktu hidup memendek menjadi 0,20 ns dengan lebar garis alami 796 MHz. Latihan: Berapa waktu hidup jika F_P = 10? Jawaban: 0,10 ns.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian struktur pita semikonduktor dibahas pada Fisika Zat Padat.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6.6; Gerry dan Knight (2023), Bab 10. Berlanjut ke NV center Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek jitter waktu pompa yang merusak ketakterbedaan foton berurutan.</p>
  </details>
  <details>
  <summary><h3>C. Pusat Kekosongan Nitrogen (NV Center) di Berlian</h3></summary>
  <p><strong>Catatan:</strong> Pemancar stabil suhu ruang</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi sifat spektral dan stabilitas foton tunggal dari cacat NV dalam kisi berlian.</p>
  <h4>Poin bahasan</h4>
  <p>Garis nol-fonon (ZPL) 637 nm; pita samping fonon lebar; stabilitas bebas photobleaching.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor Debye-Waller (fraksi ZPL ~ 3-4%); waktu hidup ~12 ns.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur spektrum fotoluminesensi; (2) hitung rasio luas puncak 637 nm terhadap luas total spektrum; (3) evaluasi kebutuhan filter spektral.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari laju emisi total 1,0e6 foton/s, hanya sekitar 3,5% (3,5e4 foton/s) yang keluar di garis tajam ZPL 637 nm pada suhu ruang. Latihan: Berapa persen emisi yang masuk ke pita samping fonon? Jawaban: 96,5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi magnetometri kuantum NV center tidak diulas rinci di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6.2. Menuju atom tunggal di Bab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai keseluruhan emisi NV center pada suhu kamar untuk interferensi HOM tanpa menyaring pita fonon.</p>
  </details>
  <details>
  <summary><h3>D. Atom Tunggal dan Ion Terperangkap dalam Rongga</h3></summary>
  <p><strong>Catatan:</strong> Lebar garis sempit dan koherensi panjang</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan koherensi atom terperangkap terhadap sumber padat.</p>
  <h4>Poin bahasan</h4>
  <p>Transisi resonansi terisolasi vakum; kopling rongga QED; laju pengulangan kHz hingga MHz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu hidup keadaan eksitasi tau; konstanta kopling atom-rongga g.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung lebar garis alami Gamma = 1/tau; (2) periksa kondisi strong coupling g &gt; (kappa, gamma); (3) hitung peluang ekstraksi foton ke mode rongga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Atom rubidium dengan waktu hidup tau = 26 ns memiliki lebar garis alami Gamma/(2pi) = 6,1 MHz. Latihan: Berapa lebar garis jika tau = 50 ns? Jawaban: 3,18 MHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail teknik perangkap Paul dan pendinginan laser berada di cabang Fisika Atom.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 10.1-10.3. Menuju perbandingan sumber heralded Bab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor kehilangan saat mengekstrak foton dari rongga ke serat optik luar.</p>
  </details>
  <details>
  <summary><h3>E. Heralded Single-Photon Source vs True On-Demand</h3></summary>
  <p><strong>Catatan:</strong> Trade-off peluang p dan g^(2)(0)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung hubungan antara probabilitas generasi pasangan p dan kemurnian multi-foton pada sumber heralded.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan statistik termal SPDC; trade-off brightness vs g^(2)_c(0) ~ 2p; konsep multiplexing.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Probabilitas per pulsa p &lt;&lt; 1; laju generasi multi-foton orde p^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan target batas g^(2)_c(0); (2) hitung batas daya pompa maksimum agar p &lt;= g^(2)_c / 2; (3) estimasi laju foton heralded.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Agar g^(2)_c(0) &lt;= 0,02, peluang generasi p wajib dibatasi &lt;= 0,01 per pulsa; pada laser pompa 80 MHz laju maksimum teoretis sebelum rugi adalah 8,0e5 cps. Latihan: Jika p dinaikkan ke 0,05, berapa taksiran g^(2)_c(0)? Jawaban: Sekitar 0,10.</p>
  <h4>Batas Cakupan</h4>
  <p>Proses nonlinier pembangkit pasangan diuraikan lengkap pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Lampiran D; Fox (2006), Bab 12.1. Mengantar SPDC di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan daya pompa terus-menerus untuk memperbanyak klik tanpa menyadari kemurnian g^(2)(0) memburuk drastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Spontaneous Parametric Down-Conversion (SPDC)</h2></summary>
<p><strong>Catatan:</strong> Menganalisis proses optika nonlinier orde dua penghasil pasangan foton terbelit.</p>
  <details>
  <summary><h3>A. Kekekalan Energi dan Momentum (Phase Matching)</h3></summary>
  <p><strong>Catatan:</strong> omega_p = omega_s + omega_i</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang gelombang pasangan signal-idler dan syarat vektor gelombang di kristal nonlinier.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum kekekalan energi dan momentum kristal; indeks bias biasa (o) dan luar biasa (e) pada birefringence.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>omega (rad/s); lambda_p, lambda_s, lambda_i (nm); ketidaksesuaian fase Delta k = k_p - k_s - k_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Terapkan 1/lambda_p = 1/lambda_s + 1/lambda_i; (2) cocokkan n_p/lambda_p = n_s/lambda_s + n_i/lambda_i; (3) periksa Delta k = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pompa 405 nm dengan signal 780 nm menghasilkan idler 1/lambda_i = 1/405 - 1/780 -&gt; lambda_i = 842,4 nm. Latihan: Berapa panjang gelombang pasangan degenerat untuk pompa 532 nm? Jawaban: 1064 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian tensor suseptibilitas chi^(2) penuh di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Lampiran D; Fox (2006), Bab 12.2. Berlanjut ke tipe SPDC Bab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari panjang gelombang idler dengan rumus pengurangan linear lambda_p - lambda_s alih-alih kebalikannya.</p>
  </details>
  <details>
  <summary><h3>B. SPDC Tipe-I vs Tipe-II</h3></summary>
  <p><strong>Catatan:</strong> Orientasi polarisasi pasangan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan konfigurasi polarisasi sejajar dan tegak lurus pada kristal penghasil pasangan foton.</p>
  <h4>Poin bahasan</h4>
  <p>Tipe-I (o + o atau e + e); Tipe-II (o + e); geometri dua kerucut saling berpotongan untuk keterbelitan polarisasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Polarisasi horizontal H dan vertikal V; sudut potong kristal theta_pm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa sumbu optik kristal BBO; (2) pisahkan pasangan Tipe-I pada satu cincin atau Tipe-II pada irisan dua cincin; (3) susun kompensator waktu walk-off.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kristal BBO Tipe-II tebal 2,0 mm, selisih kecepatan grup memisahkan tiba foton H dan V sekitar 0,30 ps sehingga perlu kristal kompensator tebal 1,0 mm. Latihan: Tipe SPDC mana yang memiliki polarisasi signal dan idler sejajar? Jawaban: Tipe-I.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis lengkap pelanggaran Bell CHSH berada di cabang Informasi Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 12.2; Gerry dan Knight (2023), Bab 9.1. Menuju teknik heralding Bab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasang kristal kompensator pada Tipe-II sehingga informasi waktu tiba merusak keterbelitan.</p>
  </details>
  <details>
  <summary><h3>C. Heralding: Mendeteksi Satu Foton Penanda Pasangan</h3></summary>
  <p><strong>Catatan:</strong> Korelasi bersyarat g^(2)_c(0)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung efektivitas heralding (heralding efficiency) dan pengaruh kehilangan di lengan signal.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio koinsidensi terhadap klik tunggal idler; efek dark counts detektor idler terhadap kemurnian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>eta_H = R_c / R_i (efisiensi heralding); laju klik idler R_i; laju koinsidensi R_c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Catat klik tunggal R_i; (2) catat koinsidensi R_c dalam jendela tau_w; (3) hitung eta_H = R_c / R_i setelah dikurangi dark count.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika R_i = 5,0e4 cps dan R_c = 1,2e4 cps (dark count diabaikan), efisiensi heralding adalah 24%. Latihan: Berapa klik palsu akibat dark count jika DCR = 500 cps dan jendela koinsidensi 2 ns? Jawaban: Diperhitungkan dari R_acc = DCR x R_s x tau_w.</p>
  <h4>Batas Cakupan</h4>
  <p>Kalibrasi absolut detektor memakai metode ini dibahas di Bab 16.D.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Lampiran D; Fox (2006), Bab 12.2. Berlanjut ke QPM Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan efisiensi heralding dengan efisiensi detektor saja padahal termasuk rugi kopling serat.</p>
  </details>
  <details>
  <summary><h3>D. Quasi-Phase Matching pada Kristal Periodically Poled</h3></summary>
  <p><strong>Catatan:</strong> Periode kisi Lambda</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung periode kisi pembalikan domain feroelektrik pada kristal PPKTP dan PPLN.</p>
  <h4>Poin bahasan</h4>
  <p>Kompensasi selisih momentum Delta k melalui vektor kisi 2pi/Lambda; penyetelan suhu kristal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Periode poling Lambda (um); suhu kristal T (C); ketidaksesuaian fase efektif Delta k_QPM = Delta k - 2pi/Lambda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung Delta k dari persamaan Sellmeier; (2) tetapkan Lambda = 2pi / Delta k; (3) atur suhu oven kristal untuk menyempurnakan degenerasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika selisih indeks n_p - n_s = 0,040 pada pompa 405 nm degenerat 810 nm, maka Lambda = 405e-9 / 0,040 = 10,1 um. Latihan: Berapa Lambda jika selisih indeks 0,080 pada pompa yang sama? Jawaban: 5,06 um.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail teknis proses poling tegangan tinggi berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Lampiran D. Menuju kemurnian spektral Bab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kristal PPKTP dapat dipakai pada suhu sembarang tanpa kendali stabilitas termal.</p>
  </details>
  <details>
  <summary><h3>E. Pita Spektral dan Kemurnian Mode Pair</h3></summary>
  <p><strong>Catatan:</strong> Fungsi JSA dan penyaringan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan pengaruh lebar spektral pompa dan panjang kristal terhadap kemurnian keadaan heralded.</p>
  <h4>Poin bahasan</h4>
  <p>Joint Spectral Amplitude (JSA); dekomposisi Schmidt; korelasi frekuensi yang mengurangi visibilitas HOM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemurnian spektral P_spec = Tr(rho_s^2); lebar pita filter bandpass Delta lambda (nm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kalikan amplop spektral pompa dengan fungsi phase-matching kristal; (2) periksa kebulatan kontur JSA; (3) pasang filter sempit untuk memotong korelasi spektral.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasangan 810 nm berlebar pita awal 12 nm yang disaring filter bandpass 3 nm memangkas laju foton sekitar 4 kali (idealnya) sambil menaikkan visibilitas HOM dari 78% ke 96%. Latihan: Apa dampak bila lebar filter dibuat terlalu sempit (0,1 nm)? Jawaban: Laju hitung (brightness) turun drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi rekayasa group-velocity matching dibahas di literatur fotonika lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Lampiran D; Fox (2006), Bab 12.2. Mengantar detektor foton Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih filter spektral lebar saat menguji interferensi HOM antar dua sumber SPDC terpisah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Deteksi Foton Tunggal dan Pengukuran Koinsidensi</h2></summary>
<p><strong>Catatan:</strong> Mengulas teknologi detektor sensitivitas tinggi dan metrik kinerjanya.</p>
  <details>
  <summary><h3>A. Single-Photon Avalanche Diode (SPAD)</h3></summary>
  <p><strong>Catatan:</strong> Operasi mode Geiger</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kinerja dan mekanisme pemulihan SPAD silikon dalam rentang cahaya tampak dan inframerah dekat.</p>
  <h4>Poin bahasan</h4>
  <p>Tegangan bias di atas breakdown V_bd; arus longsoran; rangkaian quenching pasif dan aktif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi kuantum deteksi eta_d; waktu mati tau_dead (ns); dark count rate DCR (cps).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bias dioda di atas V_bd; (2) deteksi lonjakan arus saat foton memicu pasangan elektron-lubang; (3) padamkan tegangan dengan sirkuit quenching selama tau_dead.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SPAD dengan tau_dead = 40 ns pada laju klik terukur 1,0e6 cps mengalami kehilangan saturasi sekitar 4% (laju sejati ~ R/(1 - R tau_dead) = 1,042e6 cps). Latihan: Berapa laju sejati jika laju terukur 5,0e6 cps dengan tau_dead = 50 ns? Jawaban: 5e6 / 0,75 = 6,67e6 cps.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fisika sambungan p-n semikonduktor secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6.2; Gerry dan Knight (2023), Bab 6.1. Berlanjut ke SNSPD Bab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan koreksi waktu mati saat mengukur sumber berkecepatan jutaan klik per detik.</p>
  </details>
  <details>
  <summary><h3>B. Superconducting Nanowire Single-Photon Detector</h3></summary>
  <p><strong>Catatan:</strong> Efisiensi &gt; 90% di 1550 nm</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis alasan SNSPD unggul dalam efisiensi, dark count, dan jitter di panjang gelombang telekomunikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme hotspot superkonduktor; operasi kriogenik 2-3 K; perbandingan terhadap SPAD InGaAs.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu operasi T_op (K); efisiensi deteksi eta_d; jitter waktu FWHM (ps).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Dinginkan kawat nano di bawah T_c; (2) alirkan arus bias mendekati arus kritis I_c; (3) baca pulsa tegangan cepat saat foton memutus superkonduktivitas lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panjang gelombang 1550 nm, SNSPD memberi eta_d = 0,92 dengan DCR = 5 Hz, sehingga rasio sinyal terhadap derau pada sinyal 5000 cps mencapai 1000:1. Latihan: Berapa SNR jika memakai SPAD InGaAs eta_d = 0,20 dan DCR = 1000 Hz? Jawaban: 1:1 (1000 cps vs 1000 Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain kriostat tertutup tidak dibahas secara mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6.2. Menuju perbandingan PMT di Bab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kebutuhan filter panjang gelombang dingin pada serat optik yang memicu radiasi termal hitam.</p>
  </details>
  <details>
  <summary><h3>C. Photomultiplier Tube (PMT) dan Batas Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Penggandaan dinoda bertingkat</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kerja dan niche aplikasi PMT dibandingkan detektor semikonduktor.</p>
  <h4>Poin bahasan</h4>
  <p>Efek fotolistrik pada katoda; penguatan berantai N dinoda; area aktif lebar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gain penguatan G = delta^N; efisiensi kuantum QE katoda; waktu transit elektron.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung jumlah elektron sekunder per tahap delta; (2) pangkatkan dengan jumlah dinoda N; (3) kalikan muatan e untuk memperoleh arus pulsa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PMT dengan 10 dinoda dan faktor emisi sekunder delta = 4 menghasilkan penguatan G = 4^10 = 1,049e6 elektron per satu fotoelektron. Latihan: Berapa gain jika terdapat 8 dinoda dengan delta = 5? Jawaban: 3,906e5.</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi fisika partikel berenergi tinggi berada di cabang Nuklir dan Partikel.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5.4. Menuju metrik koinsidensi di Bab 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaparkan katoda PMT bertegangan tinggi ke cahaya ruang terang yang dapat merusak tabung.</p>
  </details>
  <details>
  <summary><h3>D. Waktu Jitter, Dead Time, dan Dark Count Rate</h3></summary>
  <p><strong>Catatan:</strong> Koinsidensi kebetulan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung laju koinsidensi kebetulan (accidental coincidences) dari jendela waktu detektor.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus R_acc = R_1 R_2 tau_w; dampak jitter terhadap lebar minimum jendela waktu tau_w.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_1, R_2 (cps); jendela koinsidensi tau_w (s); R_acc (cps).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur laju tunggal kedua kanal; (2) tetapkan tau_w sedikit lebih lebar dari jitter gabungan; (3) hitung R_acc = R_1 R_2 tau_w lalu kurangkan dari koinsidensi total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika R_1 = R_2 = 1,0e5 cps dan tau_w = 1,0 ns, maka R_acc = (1e10)(1e-9) = 10 cps. Latihan: Berapa R_acc jika tau_w diperlebar menjadi 5,0 ns? Jawaban: 50 cps.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma koreksi elektronik time-to-digital converter (TDC).</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 12.2. Berlanjut ke detektor PNR Bab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan jendela waktu koinsidensi terlalu sempit sehingga memangkas klik sejati akibat jitter.</p>
  </details>
  <details>
  <summary><h3>E. Bucket Detector vs Photon-Number-Resolving</h3></summary>
  <p><strong>Catatan:</strong> Resolusi jumlah foton</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan deteksi klik biner dari kemampuan menghitung tepat jumlah foton dalam satu pulsa.</p>
  <h4>Poin bahasan</h4>
  <p>Limitasi bucket detector (0 vs &gt;= 1); prinsip Transition-Edge Sensor (TES); multiplexing temporal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi kuantum PNR; resolusi energi Delta E; puncak histogram pulsa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur tinggi/luas pulsa keluaran detektor; (2) kelompokkan ke bin bilangan foton n = 0, 1, 2, 3; (3) susun langsung distribusi P(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsa laser koheren n_bar = 1,5 yang dibaca bucket detector hanya menghasilkan peluang klik 1 - e^-1,5 = 0,777 (tidak membedakan 1 vs 2 foton), sedangkan PNR mencatat P(1) = 0,335 dan P(2) = 0,251. Latihan: Berapa peluang P(&gt;= 3) pada pulsa tersebut? Jawaban: 0,191.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol Boson sampling berskala besar.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 6.1. Membuka aplikasi metrologi Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua klik terpisah hanya membutuhkan satu detektor bucket biasa untuk memvalidasi n = 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Metrologi dan Pencitraan Kuantum Dasar</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan kegunaan praktis squeezing dan foton tunggal di luar informasi kuantum.</p>
  <details>
  <summary><h3>A. Interferometri Sub-Shot-Noise</h3></summary>
  <p><strong>Catatan:</strong> Mendekati batas Heisenberg</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan sensitivitas fase dari cahaya tertekan atau keadaan NOON.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan 1/sqrt(N) vs 1/N; kerentanan ekstrem keadaan NOON terhadap kehilangan satu foton.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah foton N; ketidakpastian fase Delta phi_H = 1/N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan Delta phi_SQL = 1/sqrt(N) terhadap Delta phi_H = 1/N; (2) hitung faktor keunggulan sqrt(N); (3) evaluasi penurunan akibat rugi eta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada N = 16 foton, batas SQL adalah 0,250 rad sedangkan batas Heisenberg ideal 0,0625 rad (4 kali lebih presisi). Latihan: Berapa rasio keunggulan teoretis untuk N = 100? Jawaban: 10 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan astronomi LIGO telah diulas pada Bab 12.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 11.2; Fox (2006), Bab 12.3. Berlanjut ke ghost imaging Bab 16.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keadaan NOON ber-N besar tetap tahan terhadap rugi serat optik tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Quantum Illumination dan Ghost Imaging Dasar</h3></summary>
  <p><strong>Catatan:</strong> Pencitraan cahaya redup</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan korelasi pasangan foton SPDC untuk merekonstruksi bayangan objek sensitif cahaya.</p>
  <h4>Poin bahasan</h4>
  <p>Foton signal menerangi objek menuju detektor bucket; foton idler dipindai kamera referensi; rasio sinyal-derau.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju koinsidensi spasial R_c(x, y); fluks foton per piksel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pisahkan berkas SPDC ke jalur objek dan referensi; (2) hubungkan kedua detektor ke rangkaian koinsidensi; (3) petakan klik koinsidensi terhadap koordinat idler (x, y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan 100 foton/piksel pada citra 10 x 10 piksel, total paparan energi cahaya 810 nm ke sampel biologis hanya 10^4 x 2,45e-19 = 2,45e-15 J (2,45 fJ). Latihan: Berapa total energi jika ukuran citra diperbesar ke 20 x 20 piksel pada fluks sama? Jawaban: 9,80 fJ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas versi klasik pseudo-termal ghost imaging secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 12.4. Menuju QRNG di Bab 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira citra terbentuk pada kamera referensi tanpa data korelasi waktu dari detektor objek.</p>
  </details>
  <details>
  <summary><h3>C. Pembangkitan Bilangan Acak Kuantum (QRNG)</h3></summary>
  <p><strong>Catatan:</strong> Keacakan intrinsik beam splitter</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung laju entropi dan bias pada pembangkit angka acak berbasis foton tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Superposisi 50:50 pada BS; konversi klik port 1 -&gt; 0 dan port 2 -&gt; 1; ekstraksi bias Von Neumann.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transmitansi T; entropi biner H_2 = -T log2 T - (1-T) log2(1-T) bit per foton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur frekuensi klik kedua port; (2) hitung rasio T; (3) terapkan ekstraktor hash atau Von Neumann untuk menghapus bias kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika BS sedikit miring (T = 0,55, R = 0,45), entropi turun sedikit menjadi 0,9928 bit per foton terdeteksi. Latihan: Berapa entropi jika BS sempurna 50:50? Jawaban: 1,000 bit per foton.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji statistik NIST penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 10.1. Berlanjut ke kalibrasi Klyshko Bab 16.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai laser daya tinggi yang menjenuhkan detektor sehingga menciptakan korelasi bit akibat dead time.</p>
  </details>
  <details>
  <summary><h3>D. Standar Metrologi Fluks Foton Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Kalibrasi absolut Klyshko</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan efisiensi kuantum absolut sebuah detektor tanpa lampu standar referensi.</p>
  <h4>Poin bahasan</h4>
  <p>Korelasi pasangan SPDC memastikan setiap foton idler memiliki pasangan signal; rasio R_c / R_i.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>eta_s = R_c / R_i (efisiensi saluran signal termasuk optik dan detektor).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kurangi dark count dari R_i dan koinsidensi kebetulan dari R_c; (2) bagi R_c dengan R_i; (3) koreksi dengan transmitansi optik terukur untuk mendapat efisiensi murni detektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diperoleh R_i bersih = 40.000 cps dan R_c bersih = 24.000 cps dengan transmitansi lensa/serat 0,80; maka efisiensi detektor murni adalah (24000/40000)/0,80 = 0,75 (75%). Latihan: Hitung eta_s jika R_c = 18.000 cps dan R_i = 30.000 cps. Jawaban: 0,60 (60%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ketidakpastian metrologi radiometri tingkat laboratorium nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 12.2; Gerry dan Knight (2023), Lampiran D. Menutup Bab 16 dengan batas cakupan Bab 16.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan transmitansi optik jalur signal sehingga menganggap seluruh rugi berasal dari detektor.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Terhadap Kriptografi &amp; Teleportasi</h3></summary>
  <p><strong>Catatan:</strong> Demarkasi cabang Informasi Kuantum</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan pemisahan materi antara fisika optika kuantum dan protokol pemrosesan informasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pelimpahan QKD BB84 penuh, teleportasi keadaan qubit, dan koreksi galat kuantum ke cabang Informasi Kuantum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi ekstraksi eta; fidelitas interferensi HOM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi apakah soal membahas sifat fisik cahaya (Buku 32); (2) alihkan analisis protokol keamanan dan gerbang logika ke cabang Informasi Kuantum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung visibilitas HOM V = 94% dari pasangan 810 nm termasuk lingkup Buku 32 (berdasar selisih laju 1000 cps dan 60 cps); membuktikan keamanan terhadap penyadap Eve pada laju kunci 50 kbps adalah lingkup cabang Informasi Kuantum. Latihan: Cabang mana yang mengkaji protokol teleportasi kuantum tiga qubit? Jawaban: Fisika Kuantum / Informasi Kuantum.</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk langsung ke cabang 04 Fisika Kuantum (Informasi Kuantum dan Komputasi Kuantum).</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 11.4; Fox (2006), Bab 10-12. Mengantar audit kesalahan umum Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun bab QKD panjang di dalam buku optika kuantum dasar sehingga melanggar batas seri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum dalam Optika Kuantum</h2></summary>
<p><strong>Catatan:</strong> Menghindari miskonsepsi matematis dan interpretatif seputar foton dan squeezing.</p>
  <details>
  <summary><h3>A. Menganggap Foton Seperti Bola Biliar Terlokalisasi</h3></summary>
  <p><strong>Catatan:</strong> Mode medan vs partikel klasik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meluruskan gambaran fisik foton sebagai eksitasi terkuantisasi dari mode medan ruang-waktu.</p>
  <h4>Poin bahasan</h4>
  <p>Penjelasan interferensi satu foton pada celah ganda dan interferometer Mach-Zehnder.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Probabilitas deteksi P = |psi_1 + psi_2|^2; beda fase phi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis amplitudo probabilitas kedua jalur; (2) jumlahkan secara kompleks sebelum mengkuadratkan; (3) bandingkan terhadap penjumlahan klasik tanpa suku interferensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua jalur amplitudo 0,50 masing-masing pada beda fase 180 derajat menghasilkan probabilitas |0,5 - 0,5|^2 = 0, bukan 0,50 klasik. Latihan: Berapa probabilitas jika beda fase 0 derajat? Jawaban: |0,5 + 0,5|^2 = 1,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas debat interpretasi filosofis mekanika kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 6.4; Fox (2006), Bab 6.5. Berlanjut ke laser teredam Bab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan penjumlahan probabilitas klasik P_1 + P_2 pada interferometri satu foton.</p>
  </details>
  <details>
  <summary><h3>B. Menyamakan Cahaya Koheren Redup dengan Foton Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Risiko suku n &gt;= 2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara numerik bahwa laser sangat redup tetap mengandung fraksi pulsa multi-foton.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi probabilitas bersyarat P(n &gt;= 2) / P(n &gt;= 1) pada distribusi Poisson.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n_bar = 0,10; P(0) = e^-0,1 = 0,90484; P(1) = 0,09048; P(&gt;=1) = 0,09516.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung P(&gt;=1) = 1 - e^(-n_bar); (2) hitung P(&gt;=2) = 1 - (1 + n_bar) e^(-n_bar); (3) bagi P(&gt;=2) dengan P(&gt;=1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rata-rata n_bar = 0,10 foton/pulsa, P(&gt;=2) = 0,004679 dan P(&gt;=1) = 0,095163 sehingga proporsi pulsa multi-foton terdeteksi mencapai 4,9%. Latihan: Berapa g^(2)(0) laser sangat redup tersebut? Jawaban: Tetap tepat 1,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Dampak keamanan QKD dibahas pada cabang Informasi Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 10.2. Menuju kesalahan port vakum Bab 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira meredam daya laser 1000 kali lebih kecil mengubah sifat statistiknya menjadi sub-Poisson.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan Port Kosong Beam Splitter</h3></summary>
  <p><strong>Catatan:</strong> Pelanggaran komutator</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan kesalahan matematis akibat membuang operator vakum pada transformasi beam splitter.</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan eksplisit [a_out, a_out^dagger] dengan dan tanpa b_in.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator masuk a_in, b_in; konstanta transmisi t dan refleksi r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis transformasi salah a_out = t a_in; (2) hitung komutator = |t|^2 != 1; (3) tambahkan suku r b_in untuk memulihkan |t|^2 + |r|^2 = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada BS 50:50 (|t|^2 = 0,5), membuang b_in membuat [a_out, a_out^dagger] = 0,50 yang melanggar hukum dasar kuantum sebesar 50%. Latihan: Berapa nilai komutator benar untuk T = 0,70 dan R = 0,30? Jawaban: 0,70 + 0,30 = 1,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Model rugi optik linier sejenis telah dirinci pada Bab 4.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 6.2. Menuju konversi dB squeezing Bab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung derau keluaran interferometer hanya dari intensitas cahaya terang tanpa fluktuasi vakum port gelap.</p>
  </details>
  <details>
  <summary><h3>D. Salah Konversi Skala Linear ke Desibel pada Squeezing</h3></summary>
  <p><strong>Catatan:</strong> 10 log10 vs 20 log10</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan ketepatan penggunaan rumus desibel untuk varians daya vs simpangan baku amplitudo.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio varians (daya derau) memakai 10 log10; rasio simpangan baku memakai 20 log10.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S_dB = -10 log10(V / V_vac) = -20 log10(Delta X / Delta X_vac).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi apakah data berupa varians atau simpangan baku; (2) gunakan faktor 10 untuk varians; (3) gunakan faktor 20 untuk simpangan baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penurunan varians sebesar 50% (V/V_vac = 0,50) setara dengan 10 log10(2) = 3,01 dB, bukan 6,02 dB. Latihan: Berapa dB squeezing jika simpangan baku Delta X menyusut menjadi setengahnya? Jawaban: 20 log10(2) = 6,02 dB.</p>
  <h4>Batas Cakupan</h4>
  <p>Diterapkan pada perhitungan rugi optik di Bab 9.E.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 7.2. Berlanjut ke rugi squeezing Bab 17.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus 20 log10 pada pembacaan daya varians spektrum sehingga menggandakan nilai dB secara keliru.</p>
  </details>
  <details>
  <summary><h3>E. Mengira Squeezing Selalu Terjaga Melewati Filter/Serat</h3></summary>
  <p><strong>Catatan:</strong> Degradasi akibat redaman</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cepatnya degradasi squeezing saat melintasi komponen optik dengan transmisi tidak sempurna.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum pencampuran vakum V_out = eta V_in + (1 - eta); peran lapisan anti-refleksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi optik L_loss = 1 - eta; squeezing awal S_in (dB).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung transmisi total eta dari perkalian efisiensi setiap elemen; (2) terapkan V_out = eta V_in + (1 - eta); (3) evaluasi kehilangan dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Squeezing awal 12 dB (V_in = 0,0631) yang melewati serat efisiensi 0,70 turun menjadi V_out = 0,0442 + 0,300 = 0,3442 (-4,63 dB). Latihan: Berapa squeezing akhir jika V_in = 0,10 (10 dB) melewati eta = 0,90? Jawaban: V_out = 0,19 (7,21 dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Dampak efisiensi terhadap statistik hitung foton telah dibahas pada Bab 2.D.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.4. Menutup Bab 17 menuju sintesis akhir Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kehilangan daya 30% hanya memangkas 30% dari nilai 12 dB menjadi 8,4 dB.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Peta Persamaan, dan Transisi ke Buku 33</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh hasil keadaan koheren, squeezed, dan SPDC.</p>
  <details>
  <summary><h3>A. Tabel Ringkasan Statistik Keadaan Cahaya Utama</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan 4 keadaan cahaya</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengintegrasikan nilai g^(2)(0), faktor Fano, dan Mandel Q untuk empat keadaan cahaya pokok.</p>
  <h4>Poin bahasan</h4>
  <p>Koheren (g2=1, Q=0); Termal (g2=2, Q=n_bar); Fock |n&gt; (g2=1-1/n, Q=-1); Squeezed vacuum (g2 = 3 + 1/sinh^2 r).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter g^(2)(0), F, Q untuk membandingkan klasifikasi klasik vs nonklasik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung &lt;n&gt; dan (Delta n)^2 tiap keadaan; (2) evaluasi Q dan g^(2)(0); (3) susun tabel perbandingan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada squeezed vacuum r = 0,5 (sinh^2 r = 0,271), g^(2)(0) = 3 + 1/0,271 = 6,69 (sangat bunched namun tetap nonklasik!). Latihan: Berapa nilai g^(2)(0) keadaan Fock |3&gt;? Jawaban: 1 - 1/3 = 0,667.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis khusus untuk mode tunggal tanpa interaksi atom kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 5 dan Bab 7. Menuju sintesis Bogoliubov di Bab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua keadaan cahaya nonklasik harus memiliki g^(2)(0) &lt; 1.</p>
  </details>
  <details>
  <summary><h3>B. Sintesis Hubungan Kuadratur dan Operator Bogoliubov</h3></summary>
  <p><strong>Catatan:</strong> Kesatuan D(alpha) dan S(xi)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum pembangkitan seluruh keadaan Gaussian murni satu mode lewat transformasi uniter.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur D(alpha) S(xi)|0&gt;; matriks kovarians; batas positif fungsi Wigner.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter alpha (kompleks), r &gt;= 0, theta; determinan sigma = 1/16.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Terapkan S(xi) untuk mengatur rasio sumbu elips; (2) terapkan D(alpha) untuk menggeser titik tengah; (3) periksa det(sigma) = 1/16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keadaan alpha = 4 dan r = 0,693 (theta = 0) menghasilkan pusat di (4, 0), V_1 = 0,0625, V_2 = 1,00, dan det(sigma) = 0,0625. Latihan: Jika alpha diubah ke 10, apakah V_1 dan V_2 ikut berubah? Jawaban: Tidak, tetap 0,0625 dan 1,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas keadaan non-Gaussian seperti keadaan Fock atau kucing.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1-7.2. Menuju evaluasi terpadu SPDC-HOM Bab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa pergeseran D(alpha) sama sekali tidak mengubah varians kuadratur.</p>
  </details>
  <details>
  <summary><h3>C. Uji Evaluasi Terpadu: Dari SPDC ke Interferensi HOM</h3></summary>
  <p><strong>Catatan:</strong> Alur parameter kristal ke detektor</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji keterpaduan perhitungan panjang gelombang, filter, rugi optik, dan visibilitas HOM dalam satu studi kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan pompa 405 nm; kristal PPKTP 810 nm; filter 3 nm; BS 50:50; SNSPD 90%.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju generasi pasangan R_pair; efisiensi total eta; visibilitas HOM V.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung lambda_s dan lambda_i degenerat; (2) hitung laju koinsidensi setelah rugi eta^2; (3) evaluasi visibilitas HOM dari rasio R_min/R_max.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_pair = 1,0e6 pasang/s dengan efisiensi saluran masing-masing 0,25 menghasilkan R_max = 1e6 x 0,25^2 = 62.500 cps; bila R_min = 2.500 cps maka V = (62500 - 2500)/62500 = 0,96 (96%). Latihan: Hitung R_max jika efisiensi tiap saluran naik ke 0,40. Jawaban: 1,6e5 cps.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus ini tidak membahas korelasi keterbelitan Bell.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Lampiran D; Fox (2006), Bab 12.2. Menuju jembatan Buku 33 Bab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengalikan laju pasangan dengan eta sekali saja alih-alih eta^2 pada pengukuran koinsidensi dua foton.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Optika Kuantum vs Rekayasa Laser Daya</h3></summary>
  <p><strong>Catatan:</strong> Jembatan menuju Buku 33</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan skala daya, panjang gelombang, dan tujuan fisis antara Buku 32 dan Buku 33.</p>
  <h4>Poin bahasan</h4>
  <p>Foton tunggal/miliwatt (Buku 32) vs kilowatt/megawatt pulsa (Buku 33); batas derau kuantum vs ablasi material.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi satu foton hbar omega (J); daya rata-rata P (W); iradians I (W/cm^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung energi per foton 1064 nm (1,867e-19 J); (2) bagi daya laser dengan energi foton; (3) bandingkan orde laju foton Buku 32 vs Buku 33.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser pemotong fiber 1000 W (1064 nm) memancarkan 5,36e21 foton/s, sekitar 10^15 kali lebih besar dari sumber foton tunggal 10^6 foton/s. Latihan: Berapa laju foton untuk berkas laser 1 mW pada 1064 nm? Jawaban: 5,36e15 foton/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail pemotongan, pengelasan, dan keselamatan laser kelas 1-4 dibahas lengkap di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 1; Svelto (2010), Bab 1. Mengantar daftar periksa akhir Bab 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap efek kuantum foton tunggal dapat langsung diukur menggunakan termopil industri daya tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Naskah Buku 32</h3></summary>
  <p><strong>Catatan:</strong> Audit akhir 4 poin kendali mutu</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi konsistensi simbol, satuan, angka numerik, dan batas cakupan di seluruh 18 bab.</p>
  <h4>Poin bahasan</h4>
  <p>Konsistensi X_1, X_2 (vakum 0,25); konversi dB (10 log10 varians); verifikasi rujukan primer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total cakupan: 18 bab, 91 subbab; 3 rujukan primer utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Audit semua definisi varians vakum; (2) cek ulang pembulatan contoh (termasuk Bab 17.B = 4,9%); (3) pastikan batas teleportasi dirujuk keluar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seluruh 85 subbab Bab 2-18 kini memiliki contoh numerik terhitung (misalnya 10 log10(0,25/0,0625) = 6,02 dB pada Bab 1.B dan 4,9% pada Bab 17.B). Latihan: Sebutkan rujukan utama untuk materi SPDC di buku ini. Jawaban: Gerry dan Knight (2023), Lampiran D.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan dokumen standar operasional laboratorium resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023); Fox (2006); Scully dan Zubairy (1997). Menutup seluruh rangkaian Buku 32.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan verifikasi konsistensi antara rumus teks dan hasil numerik pada saat penyuntingan akhir.</p>
  </details>
</details>
