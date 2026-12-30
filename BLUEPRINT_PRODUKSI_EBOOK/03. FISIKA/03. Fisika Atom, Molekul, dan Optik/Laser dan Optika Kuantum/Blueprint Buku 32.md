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
<p><strong>Catatan:</strong> Membandingkan distribusi Bose-Einstein, Poisson, dan binomial dalam deteksi foton.</p>
  <details>
  <summary><h3>A. Distribusi Poisson pada Sumber Cahaya Stabil</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.A: P(n) = e^-n_bar n_bar^n / n! dan sifat (Delta n)^2 = n_bar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi distribusi poisson pada sumber cahaya stabil pada topik statistik foton dan distribusi probabilitas kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 2.A membahas P(n) = e^-n_bar n_bar^n / n! dan sifat (Delta n)^2 = n_bar dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur distribusi poisson pada sumber cahaya stabil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 2.A: uji prediksi P(n) = e^-n_bar n_bar^n / n! dan sifat (Delta n)^2 = n_bar terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser stabil rata-rata n_bar = 2,0 foton per pulsa memiliki peluang 0 foton P(0) = e^-2 = 0,1353 dan peluang 1 foton P(1) = 0,2707. Latihan: Berapa peluang mendapatkan tepat 2 foton pada pulsa tersebut? Jawaban: P(2) = 0,2707.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 2.A.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5; Gerry dan Knight (2023), Bab 3 (Bab 2.A, distribusi poisson pada sumber cahaya stabil).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam distribusi poisson pada sumber cahaya stabil.</p>
  </details>
  <details>
  <summary><h3>B. Statistik Termal (Bose-Einstein)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.B: P(n) = n_bar^n / (n_bar + 1)^(n+1) dengan varians n_bar + n_bar^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis statistik termal (bose-einstein) untuk statistik foton dan distribusi probabilitas kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 2.B mencakup P(n) = n_bar^n / (n_bar + 1)^(n+1) dengan varians n_bar + n_bar^2 dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk statistik termal (bose-einstein).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 2.B: turunkan P(n) = n_bar^n / (n_bar + 1)^(n+1) dengan varians n_bar + n_bar^2 lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lampu termal rata-rata n_bar = 1,0 foton memberi P(0) = 0,50, P(1) = 0,25, dan varians 2,0 (dua kali Poisson). Latihan: Hitung nilai g^(2)(0) untuk cahaya termal mode tunggal. Jawaban: 2,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 2.B pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5; Gerry dan Knight (2023), Bab 3 (Bab 2.B, statistik termal (bose-einstein)).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap statistik termal (bose-einstein).</p>
  </details>
  <details>
  <summary><h3>C. Statistik Sub-Poisson dan Antibunching</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.C: varians lebih kecil daripada rata-rata pada emisi atom tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat statistik sub-poisson dan antibunching sepanjang statistik foton dan distribusi probabilitas kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 2.C menelaah varians lebih kecil daripada rata-rata pada emisi atom tunggal secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi statistik sub-poisson dan antibunching.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 2.C: evaluasi varians lebih kecil daripada rata-rata pada emisi atom tunggal pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumber nonklasik memberi n_bar = 3,0 dengan varians 0,60; faktor Fano F = 0,20 menunjukkan fluktuasi ditekan 80% di bawah batas tembak. Latihan: Apakah cahaya laser teredam dapat menjadi sub-Poisson? Jawaban: Tidak, tetap mengikuti Poisson.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 2.C.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5; Gerry dan Knight (2023), Bab 3 (Bab 2.C, statistik sub-poisson dan antibunching).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di statistik sub-poisson dan antibunching.</p>
  </details>
  <details>
  <summary><h3>D. Efek Efisiensi Detektor eta terhadap Statistik Foton</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.D: transformasi distribusi binomial saat foton hilang (eta &lt; 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi efek efisiensi detektor eta terhadap statistik foton terhadap statistik foton dan distribusi probabilitas kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 2.D: transformasi distribusi binomial saat foton hilang (eta &lt; 1) disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun efek efisiensi detektor eta terhadap statistik foton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 2.D: hitung transformasi distribusi binomial saat foton hilang (eta &lt; 1) kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Foton tunggal ideal (Q = -1) yang dibaca detektor efisiensi eta = 0,40 memiliki parameter Mandel terukur Q_det = eta Q = -0,40. Latihan: Apa yang terjadi pada Q_det saat eta mendekati nol? Jawaban: Mendekati 0 (tampak seperti Poisson klasik).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 2.D.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5; Gerry dan Knight (2023), Bab 3 (Bab 2.D, efek efisiensi detektor eta terhadap statistik foton).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada efek efisiensi detektor eta terhadap statistik foton.</p>
  </details>
  <details>
  <summary><h3>E. Parameter Mandel Q dan Pengujian Nonklasikalitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.E: interpretasi nilai negatif Q terhadap distribusi P Glauber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami parameter mandel q dan pengujian nonklasikalitas di dalam kajian statistik foton dan distribusi probabilitas kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 2.E memuat interpretasi nilai negatif Q terhadap distribusi P Glauber serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di parameter mandel q dan pengujian nonklasikalitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 2.E: substitusi operator untuk memperoleh interpretasi nilai negatif Q terhadap distribusi P Glauber.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pulsa diukur memiliki rata-rata 50 foton dan varians 35, maka Q = (35 - 50)/50 = -0,30 membuktikan sifat nonklasik. Latihan: Rentang nilai Q yang mungkin untuk keadaan Fock sempurna? Jawaban: Q = -1.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 2.E.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5; Gerry dan Knight (2023), Bab 3 (Bab 2.E, parameter mandel q dan pengujian nonklasikalitas).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung parameter mandel q dan pengujian nonklasikalitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Fungsi Korelasi Koherensi Kuantum Glauber</h2></summary>
<p><strong>Catatan:</strong> Merumuskan fungsi korelasi orde pertama g^(1) dan orde kedua g^(2).</p>
  <details>
  <summary><h3>A. Fungsi Korelasi Orde Pertama g^(1)(tau)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.A: visibilitas frinji interferensi dan waktu koherensi tau_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi fungsi korelasi orde pertama g^(1)(tau) terhadap fungsi korelasi koherensi kuantum glauber.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 3.A: visibilitas frinji interferensi dan waktu koherensi tau_c disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun fungsi korelasi orde pertama g^(1)(tau).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 3.A: hitung visibilitas frinji interferensi dan waktu koherensi tau_c kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk spektrum Lorentzian lebar garis Delta omega = 1,0e8 rad/s, g^(1)(tau) = exp(-Delta omega |tau| / 2) memberi waktu koherensi orde 20 ns. Latihan: Pada tau = 0, berapa nilai g^(1)(0) untuk mode tunggal? Jawaban: 1,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 3.A.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 5; Scully dan Zubairy (1997), Bab 4 (Bab 3.A, fungsi korelasi orde pertama g^(1)(tau)).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung fungsi korelasi orde pertama g^(1)(tau).</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Korelasi Orde Kedua g^(2)(tau)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.B: relasi normal-ordered &lt;a^dagger(0) a^dagger(tau) a(tau) a(0)&gt; / &lt;n&gt;^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami fungsi korelasi orde kedua g^(2)(tau) di dalam kajian fungsi korelasi koherensi kuantum glauber.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 3.B memuat relasi normal-ordered &lt;a^dagger(0) a^dagger(tau) a(tau) a(0)&gt; / &lt;n&gt;^2 serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di fungsi korelasi orde kedua g^(2)(tau).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 3.B: substitusi operator untuk memperoleh relasi normal-ordered &lt;a^dagger(0) a^dagger(tau) a(tau) a(0)&gt; / &lt;n&gt;^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sumber termal chaotic, g^(2)(tau) = 1 + |g^(1)(tau)|^2 sehingga g^(2)(0) = 2 dan meluruh ke 1 untuk tau &gt;&gt; tau_c. Latihan: Berapa nilai g^(2)(tau) untuk cahaya koheren pada semua nilai tau? Jawaban: 1,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 3.B.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 5; Scully dan Zubairy (1997), Bab 4 (Bab 3.B, fungsi korelasi orde kedua g^(2)(tau)).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam fungsi korelasi orde kedua g^(2)(tau).</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Siegert antara g^(1) dan g^(2)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.C: syarat keabsahan untuk cahaya Gaussian termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi hubungan siegert antara g^(1) dan g^(2) pada topik fungsi korelasi koherensi kuantum glauber.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 3.C membahas syarat keabsahan untuk cahaya Gaussian termal dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur hubungan siegert antara g^(1) dan g^(2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 3.C: uji prediksi syarat keabsahan untuk cahaya Gaussian termal terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat |g^(1)(tau)| = 0,60 pada sumber termal, relasi Siegert memprediksi g^(2)(tau) = 1 + 0,36 = 1,36. Latihan: Apakah relasi Siegert berlaku pada sumber foton tunggal? Jawaban: Tidak, karena statistiknya tidak Gaussian.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 3.C.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 5; Scully dan Zubairy (1997), Bab 4 (Bab 3.C, hubungan siegert antara g^(1) dan g^(2)).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap hubungan siegert antara g^(1) dan g^(2).</p>
  </details>
  <details>
  <summary><h3>D. Photon Bunching vs Photon Antibunching</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.D: analisis tanda kemiringan awal dg^(2)/dtau di tau = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis photon bunching vs photon antibunching untuk fungsi korelasi koherensi kuantum glauber.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 3.D mencakup analisis tanda kemiringan awal dg^(2)/dtau di tau = 0 dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk photon bunching vs photon antibunching.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 3.D: turunkan analisis tanda kemiringan awal dg^(2)/dtau di tau = 0 lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada emisi fluoresensi resonansi atom tunggal, g^(2)(0) = 0 dan naik menuju 1 seiring waktu pemompaan ulang atom, ciri khas antibunching. Latihan: Berapa ambang batas g^(2)(0) yang menandai pemancar foton tunggal murni di lab? Jawaban: g^(2)(0) &lt; 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 3.D pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 5; Scully dan Zubairy (1997), Bab 4 (Bab 3.D, photon bunching vs photon antibunching).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di photon bunching vs photon antibunching.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran g^(2)(0) dengan Hanbury Brown-Twiss</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.E: koreksi latar gelap (dark counts) pada detektor avalanche.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat pengukuran g^(2)(0) dengan hanbury brown-twiss sepanjang fungsi korelasi koherensi kuantum glauber.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 3.E menelaah koreksi latar gelap (dark counts) pada detektor avalanche secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi pengukuran g^(2)(0) dengan hanbury brown-twiss.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 3.E: evaluasi koreksi latar gelap (dark counts) pada detektor avalanche pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan dua detektor APD dan beam splitter 50:50, rasio koinsidensi di tau = 0 dibanding tau jauh memberi g^(2)(0) = 0,12 untuk quantum dot. Latihan: Mengapa beam splitter dibutuhkan dalam eksperimen HBT? Jawaban: Untuk menghindari waktu mati (dead time) satu detektor.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 3.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 5; Scully dan Zubairy (1997), Bab 4 (Bab 3.E, pengukuran g^(2)(0) dengan hanbury brown-twiss).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada pengukuran g^(2)(0) dengan hanbury brown-twiss.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Beam Splitter dan Interferometri Kuantum</h2></summary>
<p><strong>Catatan:</strong> Memodelkan elemen optik pasif utama sebagai transformasi uniter dua mode.</p>
  <details>
  <summary><h3>A. Matriks Transformasi Uniter Beam Splitter 50:50</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.A: masukan port vakum yang wajib ikut dikuantisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis matriks transformasi uniter beam splitter 50:50 untuk beam splitter dan interferometri kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 4.A mencakup masukan port vakum yang wajib ikut dikuantisasi dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk matriks transformasi uniter beam splitter 50:50.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 4.A: turunkan masukan port vakum yang wajib ikut dikuantisasi lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk beam splitter 50:50, a_out = (a_in + i b_in)/sqrt(2) dan b_out = (i a_in + b_in)/sqrt(2) menjaga [a_out, a_out^dagger] = 1. Latihan: Mengapa port kosong b_in tidak boleh diabaikan dalam mekanika kuantum? Jawaban: Karena akan melanggar relasi komutasi operator.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 4.A pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 6; Fox (2006), Bab 6 (Bab 4.A, matriks transformasi uniter beam splitter 50:50).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada matriks transformasi uniter beam splitter 50:50.</p>
  </details>
  <details>
  <summary><h3>B. Efek Hong-Ou-Mandel (HOM Dip)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.B: interferensi destruktif dua foton identik keluar bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat efek hong-ou-mandel (hom dip) sepanjang beam splitter dan interferometri kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 4.B menelaah interferensi destruktif dua foton identik keluar bersamaan secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi efek hong-ou-mandel (hom dip).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 4.B: evaluasi interferensi destruktif dua foton identik keluar bersamaan pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua foton tak terbedakan yang masuk bersamaan di dua port BS 50:50 menghasilkan keadaan (|2,0&gt; + |0,2&gt;)/sqrt(2) sehingga koinsidensi turun ke nol. Latihan: Apa syarat agar visibilitas HOM dip mendekati 100%? Jawaban: Polarisasi, frekuensi, waktu tiba, dan mode spasial kedua foton wajib identik.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 4.B.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 6; Fox (2006), Bab 6 (Bab 4.B, efek hong-ou-mandel (hom dip)).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung efek hong-ou-mandel (hom dip).</p>
  </details>
  <details>
  <summary><h3>C. Interferometer Mach-Zehnder dengan Satu Foton</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.C: probabilitas deteksi P_1 = cos^2(phi/2) dan P_2 = sin^2(phi/2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi interferometer mach-zehnder dengan satu foton terhadap beam splitter dan interferometri kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 4.C: probabilitas deteksi P_1 = cos^2(phi/2) dan P_2 = sin^2(phi/2) disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun interferometer mach-zehnder dengan satu foton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 4.C: hitung probabilitas deteksi P_1 = cos^2(phi/2) dan P_2 = sin^2(phi/2) kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat beda fase phi = pi/3 (60 derajat), probabilitas foton keluar di port 1 adalah cos^2(30 derajat) = 0,75 dan di port 2 adalah 0,25. Latihan: Jika salah satu jalur ditutup oleh detektor mana-jalur, apa yang terjadi pada frinji? Jawaban: Pola interferensi hilang menjadi 50:50.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 4.C.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 6; Fox (2006), Bab 6 (Bab 4.C, interferometer mach-zehnder dengan satu foton).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam interferometer mach-zehnder dengan satu foton.</p>
  </details>
  <details>
  <summary><h3>D. Batas Kuantum Standar (SQL) pada Fase Interferometer</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.D: skala ketidakpastian fase Delta phi = 1/sqrt(N) untuk keadaan koheren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami batas kuantum standar (sql) pada fase interferometer di dalam kajian beam splitter dan interferometri kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 4.D memuat skala ketidakpastian fase Delta phi = 1/sqrt(N) untuk keadaan koheren serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di batas kuantum standar (sql) pada fase interferometer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 4.D: substitusi operator untuk memperoleh skala ketidakpastian fase Delta phi = 1/sqrt(N) untuk keadaan koheren.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan N = 1,0e4 foton koheren, ketidakpastian fase SQL adalah 1/100 = 0,010 rad. Latihan: Berapa N yang diperlukan agar Delta phi turun menjadi 1,0e-3 rad? Jawaban: 1,0e6 foton.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 4.D.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 6; Fox (2006), Bab 6 (Bab 4.D, batas kuantum standar (sql) pada fase interferometer).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap batas kuantum standar (sql) pada fase interferometer.</p>
  </details>
  <details>
  <summary><h3>E. Kompensasi Kerugian Beam Splitter dengan Model Kanal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.E: pemodelan absorpsi sebagai beam splitter fiktif ke mode lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi kompensasi kerugian beam splitter dengan model kanal pada topik beam splitter dan interferometri kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 4.E membahas pemodelan absorpsi sebagai beam splitter fiktif ke mode lingkungan dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur kompensasi kerugian beam splitter dengan model kanal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 4.E: uji prediksi pemodelan absorpsi sebagai beam splitter fiktif ke mode lingkungan terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: BS dengan transmitansi T = 0,80 meneruskan sinyal sebesar 0,80 dan mencampur derau vakum sebesar 0,20 ke keluaran. Latihan: Apakah kerugian optik selalu menghancurkan sifat squeezing? Jawaban: Melemahkan squeezing menuju batas vakum.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 4.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 6; Fox (2006), Bab 6 (Bab 4.E, kompensasi kerugian beam splitter dengan model kanal).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di kompensasi kerugian beam splitter dengan model kanal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Representasi Ruang Fase: Wigner, P, dan Q</h2></summary>
<p><strong>Catatan:</strong> Menggambarkan keadaan cahaya menggunakan fungsi kuasi-probabilitas.</p>
  <details>
  <summary><h3>A. Fungsi Wigner W(x, p) untuk Vakum dan Koheren</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.A: distribusi Gaussian positif di ruang fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami fungsi wigner w(x, p) untuk vakum dan koheren di dalam kajian representasi ruang fase: wigner, p, dan q.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 5.A memuat distribusi Gaussian positif di ruang fase serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di fungsi wigner w(x, p) untuk vakum dan koheren.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 5.A: substitusi operator untuk memperoleh distribusi Gaussian positif di ruang fase.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi Wigner keadaan koheren berpusat di (alpha_r, alpha_i) dengan lebar tetap seperti vakum di semua sudut fase. Latihan: Apa ciri utama fungsi Wigner keadaan Fock |1&gt;? Jawaban: Memiliki nilai negatif di dekat titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 5.A.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.6; Scully dan Zubairy (1997), Bab 3 (Bab 5.A, fungsi wigner w(x, p) untuk vakum dan koheren).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di fungsi wigner w(x, p) untuk vakum dan koheren.</p>
  </details>
  <details>
  <summary><h3>B. Representasi P Glauber-Sudarshan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.B: kriteria nonklasikalitas ketika P menjadi singular atau negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi representasi p glauber-sudarshan pada topik representasi ruang fase: wigner, p, dan q.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 5.B membahas kriteria nonklasikalitas ketika P menjadi singular atau negatif dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur representasi p glauber-sudarshan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 5.B: uji prediksi kriteria nonklasikalitas ketika P menjadi singular atau negatif terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk cahaya termal dan koheren, P(alpha) selalu non-negatif seperti distribusi klasik; untuk squeezed state, P tidak lagi berupa fungsi positif biasa. Latihan: Keadaan mana yang memiliki P(alpha) berupa fungsi delta Dirac tunggal? Jawaban: Keadaan koheren |alpha&gt;.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 5.B.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.6; Scully dan Zubairy (1997), Bab 3 (Bab 5.B, representasi p glauber-sudarshan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada representasi p glauber-sudarshan.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Q Husimi yang Selalu Positif</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.C: definisi Q(alpha) = (1/pi)|&lt;alpha|psi&gt;|^2 dan pelebaran ketidakpastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis fungsi q husimi yang selalu positif untuk representasi ruang fase: wigner, p, dan q.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 5.C mencakup definisi Q(alpha) = (1/pi)|&lt;alpha|psi&gt;|^2 dan pelebaran ketidakpastian dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk fungsi q husimi yang selalu positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 5.C: turunkan definisi Q(alpha) = (1/pi)|&lt;alpha|psi&gt;|^2 dan pelebaran ketidakpastian lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi Q selalu real dan non-negatif sehingga mudah diukur melalui deteksi heterodin, meski resolusinya terhalus oleh fluktuasi vakum. Latihan: Berapa nilai puncak Q(0) untuk keadaan vakum |0&gt;? Jawaban: 1/pi ~ 0,3183.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 5.C pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.6; Scully dan Zubairy (1997), Bab 3 (Bab 5.C, fungsi q husimi yang selalu positif).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung fungsi q husimi yang selalu positif.</p>
  </details>
  <details>
  <summary><h3>D. Visualisasi Squeezed State sebagai Elips</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.D: sumbu minor tertekan e^-r dan sumbu mayor memanjang e^+r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat visualisasi squeezed state sebagai elips sepanjang representasi ruang fase: wigner, p, dan q.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 5.D menelaah sumbu minor tertekan e^-r dan sumbu mayor memanjang e^+r secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi visualisasi squeezed state sebagai elips.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 5.D: evaluasi sumbu minor tertekan e^-r dan sumbu mayor memanjang e^+r pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan r = 0,693 (e^r = 2), sumbu varians tertekan menyusut faktor 4 (-6 dB) sementara sumbu ortogonal melebar faktor 4 (+6 dB). Latihan: Apakah luas elips ketidakpastian berubah pada squeezing murni? Jawaban: Tetap konstan memenuhi batas minimum Heisenberg.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 5.D.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.6; Scully dan Zubairy (1997), Bab 3 (Bab 5.D, visualisasi squeezed state sebagai elips).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam visualisasi squeezed state sebagai elips.</p>
  </details>
  <details>
  <summary><h3>E. Tomografi Optik Kuantum Dasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.E: rekonstruksi fungsi Wigner melalui transformasi Radon terbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi tomografi optik kuantum dasar terhadap representasi ruang fase: wigner, p, dan q.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 5.E: rekonstruksi fungsi Wigner melalui transformasi Radon terbalik disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun tomografi optik kuantum dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 5.E: hitung rekonstruksi fungsi Wigner melalui transformasi Radon terbalik kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data histogram kuadratur dari banyak sudut fase lokal oscillator theta diubah secara komputasi menjadi peta W(x, p). Latihan: Minimal berapa sudut fase yang diukur agar rekonstruksi elips akurat? Jawaban: Puluhan sudut fase merata dari 0 sampai pi.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 5.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.6; Scully dan Zubairy (1997), Bab 3 (Bab 5.E, tomografi optik kuantum dasar).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap tomografi optik kuantum dasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Keadaan Koheren dan Operator Pergeseran</h2></summary>
<p><strong>Catatan:</strong> Menurunkan sifat dasar eigenstate operator anihilasi a|alpha&gt; = alpha|alpha&gt;.</p>
  <details>
  <summary><h3>A. Ekspansi |alpha&gt; dalam Basis Bilangan Fock</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.A: |alpha&gt; = e^(-|alpha|^2/2) sum (alpha^n / sqrt(n!)) |n&gt;.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat ekspansi |alpha&gt; dalam basis bilangan fock sepanjang keadaan koheren dan operator pergeseran.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 6.A menelaah |alpha&gt; = e^(-|alpha|^2/2) sum (alpha^n / sqrt(n!)) |n&gt; secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi ekspansi |alpha&gt; dalam basis bilangan fock.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 6.A: evaluasi |alpha&gt; = e^(-|alpha|^2/2) sum (alpha^n / sqrt(n!)) |n&gt; pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk |alpha| = 2 (n_bar = 4), koefisien Fock terbesar terletak di n = 3 dan n = 4 dengan probabilitas masing-masing 0,1954. Latihan: Berapa rata-rata jumlah foton pada keadaan koheren |alpha = 3i&gt;? Jawaban: |3i|^2 = 9 foton.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 6.A.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.1-3.3; Fox (2006), Bab 7 (Bab 6.A, ekspansi |alpha&gt; dalam basis bilangan fock).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap ekspansi |alpha&gt; dalam basis bilangan fock.</p>
  </details>
  <details>
  <summary><h3>B. Operator Pergeseran D(alpha) = exp(alpha a^dagger - alpha* a)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.B: membangkitkan |alpha&gt; langsung dari vakum D(alpha)|0&gt;.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi operator pergeseran d(alpha) = exp(alpha a^dagger - alpha* a) terhadap keadaan koheren dan operator pergeseran.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 6.B: membangkitkan |alpha&gt; langsung dari vakum D(alpha)|0&gt; disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun operator pergeseran d(alpha) = exp(alpha a^dagger - alpha* a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 6.B: hitung membangkitkan |alpha&gt; langsung dari vakum D(alpha)|0&gt; kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformasi uniter D^dagger(alpha) a D(alpha) = a + alpha menggeser titik asal lingkaran vakum tanpa mengubah jari-jarinya. Latihan: Apa nilai D(alpha) ketika alpha = 0? Jawaban: Operator identitas I.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 6.B.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.1-3.3; Fox (2006), Bab 7 (Bab 6.B, operator pergeseran d(alpha) = exp(alpha a^dagger - alpha* a)).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di operator pergeseran d(alpha) = exp(alpha a^dagger - alpha* a).</p>
  </details>
  <details>
  <summary><h3>C. Ketidakortogonalan Keadaan Koheren</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.C: tumpang tindih |&lt;beta|alpha&gt;|^2 = exp(-|alpha - beta|^2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami ketidakortogonalan keadaan koheren di dalam kajian keadaan koheren dan operator pergeseran.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 6.C memuat tumpang tindih |&lt;beta|alpha&gt;|^2 = exp(-|alpha - beta|^2) serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di ketidakortogonalan keadaan koheren.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 6.C: substitusi operator untuk memperoleh tumpang tindih |&lt;beta|alpha&gt;|^2 = exp(-|alpha - beta|^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua keadaan koheren |1&gt; dan |-1&gt; memiliki jarak 2 sehingga tumpang tindihnya exp(-4) = 0,0183 (hampir ortogonal). Latihan: Apakah himpunan |alpha&gt; membentuk basis lengkap? Jawaban: Ya, bahkan berlebih (overcomplete).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 6.C.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.1-3.3; Fox (2006), Bab 7 (Bab 6.C, ketidakortogonalan keadaan koheren).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada ketidakortogonalan keadaan koheren.</p>
  </details>
  <details>
  <summary><h3>D. Evolusi Waktu dan Fase Optik Koheren</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.D: |alpha(t)&gt; = |alpha e^(-i omega t)&gt; yang berputar di ruang fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi evolusi waktu dan fase optik koheren pada topik keadaan koheren dan operator pergeseran.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 6.D membahas |alpha(t)&gt; = |alpha e^(-i omega t)&gt; yang berputar di ruang fase dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur evolusi waktu dan fase optik koheren.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 6.D: uji prediksi |alpha(t)&gt; = |alpha e^(-i omega t)&gt; yang berputar di ruang fase terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di bawah Hamiltonian harmonik, lingkaran ketidakpastian keadaan koheren mengorbit titik asal tanpa mengalami dispersi bentuk. Latihan: Bagaimana perilaku nilai harap medan listrik &lt;E(t)&gt; terhadap waktu? Jawaban: Bergetar sinusoidal persis seperti gelombang klasik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 6.D.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.1-3.3; Fox (2006), Bab 7 (Bab 6.D, evolusi waktu dan fase optik koheren).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung evolusi waktu dan fase optik koheren.</p>
  </details>
  <details>
  <summary><h3>E. Keadaan Ketidakpastian Minimum untuk |alpha&gt;</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.E: verifikasi Delta X_1 = Delta X_2 = 1/2 di semua nilai alpha.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis keadaan ketidakpastian minimum untuk |alpha&gt; untuk keadaan koheren dan operator pergeseran.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 6.E mencakup verifikasi Delta X_1 = Delta X_2 = 1/2 di semua nilai alpha dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk keadaan ketidakpastian minimum untuk |alpha&gt;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 6.E: turunkan verifikasi Delta X_1 = Delta X_2 = 1/2 di semua nilai alpha lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Terlepas dari besar amplitudo alpha, fluktuasi kuadratur keadaan koheren selalu isotropik dan tepat menyamai derau tembak vakum. Latihan: Mengapa laser stabil di atas ambang sangat dekat dengan keadaan koheren? Jawaban: Karena fase stabil dan derau amplitudonya didominasi shot noise.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 6.E pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 3.1-3.3; Fox (2006), Bab 7 (Bab 6.E, keadaan ketidakpastian minimum untuk |alpha&gt;).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam keadaan ketidakpastian minimum untuk |alpha&gt;.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Batas Derau Tembak (Shot Noise) dan Laser Nyata</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan sifat Poisson keadaan koheren dengan limit pengukuran fotodioda.</p>
  <details>
  <summary><h3>A. Asal Kuantum Derau Tembak pada Fotodioda</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.A: varians arus i_sn^2 = 2 e I_dc B_w.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi asal kuantum derau tembak pada fotodioda pada topik batas derau tembak (shot noise) dan laser nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 7.A membahas varians arus i_sn^2 = 2 e I_dc B_w dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur asal kuantum derau tembak pada fotodioda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 7.A: uji prediksi varians arus i_sn^2 = 2 e I_dc B_w terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Arus fotodioda I_dc = 1,0 mA pada lebar pita B_w = 1,0 MHz menghasilkan arus derau tembak rms sqrt(2 x 1,6e-19 x 1e-3 x 1e6) = 17,9 nA. Latihan: Bagaimana rasio signal-to-noise (SNR) berubah jika daya laser dinaikkan 4 kali? Jawaban: SNR daya naik 4 kali (SNR amplitudo naik 2 kali).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 7.A.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5 dan Bab 7; Gerry dan Knight (2023), Bab 3 (Bab 7.A, asal kuantum derau tembak pada fotodioda).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam asal kuantum derau tembak pada fotodioda.</p>
  </details>
  <details>
  <summary><h3>B. Fluktuasi Jumlah Foton vs Fluktuasi Fase</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.B: ketidakpastian fase Delta phi ~ 1/(2 sqrt(n_bar)) untuk n_bar &gt;&gt; 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis fluktuasi jumlah foton vs fluktuasi fase untuk batas derau tembak (shot noise) dan laser nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 7.B mencakup ketidakpastian fase Delta phi ~ 1/(2 sqrt(n_bar)) untuk n_bar &gt;&gt; 1 dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk fluktuasi jumlah foton vs fluktuasi fase.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 7.B: turunkan ketidakpastian fase Delta phi ~ 1/(2 sqrt(n_bar)) untuk n_bar &gt;&gt; 1 lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pulsa koheren berisi n_bar = 1,0e8 foton, ketidakpastian jumlah foton 10^4 (0,01%) dan ketidakpastian fase 5,0e-5 rad. Latihan: Berapa hasil kali Delta n Delta phi di batas n_bar besar? Jawaban: 1/2 (minimum Heisenberg angka-fase).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 7.B pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5 dan Bab 7; Gerry dan Knight (2023), Bab 3 (Bab 7.B, fluktuasi jumlah foton vs fluktuasi fase).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap fluktuasi jumlah foton vs fluktuasi fase.</p>
  </details>
  <details>
  <summary><h3>C. Derau Teknis Laser (RIN) vs Shot Noise</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.C: pemisahan frekuensi tinggi agar terbebas dari getaran mekanik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat derau teknis laser (rin) vs shot noise sepanjang batas derau tembak (shot noise) dan laser nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 7.C menelaah pemisahan frekuensi tinggi agar terbebas dari getaran mekanik secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi derau teknis laser (rin) vs shot noise.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 7.C: evaluasi pemisahan frekuensi tinggi agar terbebas dari getaran mekanik pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada frekuensi audio 100 Hz, derau intensitas relatif (RIN) mendominasi; di atas beberapa megahertz, spektrum turun menyentuh lantai shot noise. Latihan: Teknik apa yang sering dipakai untuk mencapai pengamatan quantum-noise limited? Jawaban: Modulasi frekuensi tinggi dan deteksi lock-in atau balanced homodyne.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 7.C.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5 dan Bab 7; Gerry dan Knight (2023), Bab 3 (Bab 7.C, derau teknis laser (rin) vs shot noise).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di derau teknis laser (rin) vs shot noise.</p>
  </details>
  <details>
  <summary><h3>D. Keadaan Koheren Berpulsa dan Atenuasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.D: pengurangan |alpha|^2 oleh filter neutral density.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi keadaan koheren berpulsa dan atenuasi terhadap batas derau tembak (shot noise) dan laser nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 7.D: pengurangan |alpha|^2 oleh filter neutral density disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun keadaan koheren berpulsa dan atenuasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 7.D: hitung pengurangan |alpha|^2 oleh filter neutral density kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser 10^6 foton/pulsa yang dilewatkan filter ND 60 dB (T = 10^-6) menghasilkan keadaan koheren lemah n_bar = 1,0 dengan peluang multi-foton (n &gt;= 2) sekitar 26,4%. Latihan: Mengapa laser teredam memiliki batas keamanan pada kriptografi kuantum? Jawaban: Karena adanya peluang pulsa berisi &gt;= 2 foton (rentan photon-number splitting).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 7.D.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5 dan Bab 7; Gerry dan Knight (2023), Bab 3 (Bab 7.D, keadaan koheren berpulsa dan atenuasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada keadaan koheren berpulsa dan atenuasi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Sifat Non-Dispersif dan Aplikasinya</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.E: stabilitas |alpha&gt; dalam serat optik ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami ringkasan sifat non-dispersif dan aplikasinya di dalam kajian batas derau tembak (shot noise) dan laser nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 7.E memuat stabilitas |alpha&gt; dalam serat optik ideal serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di ringkasan sifat non-dispersif dan aplikasinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 7.E: substitusi operator untuk memperoleh stabilitas |alpha&gt; dalam serat optik ideal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berbeda dari paket gelombang partikel bebas yang melebar, paket kuadratur cahaya koheren mempertahankan rasio aspek lingkarannya selama merambat. Latihan: Besaran mana yang membuat keadaan koheren tetap memiliki varians konstan? Jawaban: Evolusi rotasi uniter di ruang fase osilator harmonik.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 7.E.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5 dan Bab 7; Gerry dan Knight (2023), Bab 3 (Bab 7.E, ringkasan sifat non-dispersif dan aplikasinya).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung ringkasan sifat non-dispersif dan aplikasinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Model Interaksi Koheren dan Kopling Fase</h2></summary>
<p><strong>Catatan:</strong> Mengulas singkat pembentukan keadaan koheren oleh sumber arus klasik.</p>
  <details>
  <summary><h3>A. Pembangkitan Keadaan Koheren dari Arus Klasik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.A: interaksi dipol linier membangkitkan D(alpha)|0&gt;.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi pembangkitan keadaan koheren dari arus klasik terhadap model interaksi koheren dan kopling fase.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 8.A: interaksi dipol linier membangkitkan D(alpha)|0&gt; disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun pembangkitan keadaan koheren dari arus klasik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 8.A: hitung interaksi dipol linier membangkitkan D(alpha)|0&gt; kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah dipol berosilasi klasik yang dikopel ke mode rongga vakum secara otomatis menghasilkan keadaan koheren dengan amplitudo proporsional terhadap integral arus. Latihan: Apakah sumber arus klasik dapat menghasilkan squeezed state? Jawaban: Tidak, diperlukan interaksi kuadratik (nonlinier).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 8.A.</p>
  <h4>Keterkaitan</h4>
  <p>Scully dan Zubairy (1997), Bab 2; Gerry dan Knight (2023), Bab 3 (Bab 8.A, pembangkitan keadaan koheren dari arus klasik).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung pembangkitan keadaan koheren dari arus klasik.</p>
  </details>
  <details>
  <summary><h3>B. Ketakpastian Fase Optik pada Amplitudo Kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.B: perbandingan alpha = 0,5 versus alpha = 50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami ketakpastian fase optik pada amplitudo kecil di dalam kajian model interaksi koheren dan kopling fase.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 8.B memuat perbandingan alpha = 0,5 versus alpha = 50 serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di ketakpastian fase optik pada amplitudo kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 8.B: substitusi operator untuk memperoleh perbandingan alpha = 0,5 versus alpha = 50.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat |alpha| = 0,5, lingkaran vakum masih menutupi titik asal sehingga sudut fase sangat kabur; saat |alpha| = 50, sudut fase tajam. Latihan: Bagaimana bentuk ketidakpastian fase Delta phi saat |alpha| sangat kecil? Jawaban: Mendekati acak seragam 0 sampai 2pi.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 8.B.</p>
  <h4>Keterkaitan</h4>
  <p>Scully dan Zubairy (1997), Bab 2; Gerry dan Knight (2023), Bab 3 (Bab 8.B, ketakpastian fase optik pada amplitudo kecil).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam ketakpastian fase optik pada amplitudo kecil.</p>
  </details>
  <details>
  <summary><h3>C. Keadaan Kucing Schrödinger Optik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.C: interferensi dua komponen koheren |alpha&gt; + |-alpha&gt; di ruang fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi keadaan kucing schrödinger optik pada topik model interaksi koheren dan kopling fase.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 8.C membahas interferensi dua komponen koheren |alpha&gt; + |-alpha&gt; di ruang fase dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur keadaan kucing schrödinger optik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 8.C: uji prediksi interferensi dua komponen koheren |alpha&gt; + |-alpha&gt; di ruang fase terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk |alpha| = 2, superposisi genap |alpha&gt; + |-alpha&gt; hanya mengandung bilangan foton genap sehingga frinji osilasi muncul di fungsi Wigner. Latihan: Apa tanda khas superposisi genap dibanding ganjil pada probabilitas P(n)? Jawaban: P(n) bernilai nol untuk seluruh n ganjil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 8.C.</p>
  <h4>Keterkaitan</h4>
  <p>Scully dan Zubairy (1997), Bab 2; Gerry dan Knight (2023), Bab 3 (Bab 8.C, keadaan kucing schrödinger optik).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap keadaan kucing schrödinger optik.</p>
  </details>
  <details>
  <summary><h3>D. Kerentanan Dekoherensi Superposisi Koheren</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.D: laju peluruhan proporsional dengan |alpha|^2 gamma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis kerentanan dekoherensi superposisi koheren untuk model interaksi koheren dan kopling fase.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 8.D mencakup laju peluruhan proporsional dengan |alpha|^2 gamma dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk kerentanan dekoherensi superposisi koheren.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 8.D: turunkan laju peluruhan proporsional dengan |alpha|^2 gamma lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kehilangan satu foton saja dapat menukar paritas superposisi genap ke ganjil sehingga dekoherensi berjalan jauh lebih cepat untuk |alpha| besar. Latihan: Apa penyebab utama dekoherensi superposisi optik di serat? Jawaban: Absorpsi dan hamburan foton ke lingkungan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 8.D pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Scully dan Zubairy (1997), Bab 2; Gerry dan Knight (2023), Bab 3 (Bab 8.D, kerentanan dekoherensi superposisi koheren).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di kerentanan dekoherensi superposisi koheren.</p>
  </details>
  <details>
  <summary><h3>E. Peran Keadaan Koheren sebagai Acuan Homodin</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.E: pemakaian local oscillator kuat untuk membaca kuadratur sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat peran keadaan koheren sebagai acuan homodin sepanjang model interaksi koheren dan kopling fase.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 8.E menelaah pemakaian local oscillator kuat untuk membaca kuadratur sinyal secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi peran keadaan koheren sebagai acuan homodin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 8.E: evaluasi pemakaian local oscillator kuat untuk membaca kuadratur sinyal pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam deteksi homodin, sinyal lemah dicampur dengan local oscillator koheren alpha_LO &gt;&gt; 1 sehingga fluktuasi amplitudo diperkuat ke aras arus makroskopis. Latihan: Apa akibat jika local oscillator terlalu lemah? Jawaban: Derau elektronik detektor akan menutupi derau kuantum sinyal.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 8.E.</p>
  <h4>Keterkaitan</h4>
  <p>Scully dan Zubairy (1997), Bab 2; Gerry dan Knight (2023), Bab 3 (Bab 8.E, peran keadaan koheren sebagai acuan homodin).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada peran keadaan koheren sebagai acuan homodin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Batas Keadaan Koheren dan Motivasi Squeezing</h2></summary>
<p><strong>Catatan:</strong> Mengapa aplikasi presisi tinggi membutuhkan penekanan derau di bawah batas vakum.</p>
  <details>
  <summary><h3>A. Batas Sensitivitas Interferometer Berbasis Koheren</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.A: hukum akar kuadrat jumlah foton pada deteksi pergeseran kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis batas sensitivitas interferometer berbasis koheren untuk batas keadaan koheren dan motivasi squeezing.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 9.A mencakup hukum akar kuadrat jumlah foton pada deteksi pergeseran kecil dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk batas sensitivitas interferometer berbasis koheren.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 9.A: turunkan hukum akar kuadrat jumlah foton pada deteksi pergeseran kecil lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menaikkan sensitivitas interferometer 10 kali hanya memakai cahaya koheren, daya laser harus dinaikkan 100 kali lipat. Latihan: Mengapa menaikkan daya laser terlalu tinggi bermasalah pada LIGO? Jawaban: Memicu pemanasan termal cermin dan derau tekanan radiasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 9.A pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1; Fox (2006), Bab 7 (Bab 9.A, batas sensitivitas interferometer berbasis koheren).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada batas sensitivitas interferometer berbasis koheren.</p>
  </details>
  <details>
  <summary><h3>B. Trade-Off Antara Derau Amplitudo dan Tekanan Radiasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.B: kuadratur X_1 terkait daya sementara X_2 terkait fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat trade-off antara derau amplitudo dan tekanan radiasi sepanjang batas keadaan koheren dan motivasi squeezing.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 9.B menelaah kuadratur X_1 terkait daya sementara X_2 terkait fase secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi trade-off antara derau amplitudo dan tekanan radiasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 9.B: evaluasi kuadratur X_1 terkait daya sementara X_2 terkait fase pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaikkan daya menekan derau shot fase namun meningkatkan derau tekanan radiasi kuantum pada cermin tergantung. Latihan: Istilah apa yang menandai titik minimum kedua derau tersebut? Jawaban: Standard Quantum Limit (SQL).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 9.B.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1; Fox (2006), Bab 7 (Bab 9.B, trade-off antara derau amplitudo dan tekanan radiasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung trade-off antara derau amplitudo dan tekanan radiasi.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Kerja Squeezing Kuadratur</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.C: memindahkan ketidakpastian dari kuadratur terukur ke kuadratur ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi prinsip kerja squeezing kuadratur terhadap batas keadaan koheren dan motivasi squeezing.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 9.C: memindahkan ketidakpastian dari kuadratur terukur ke kuadratur ortogonal disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun prinsip kerja squeezing kuadratur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 9.C: hitung memindahkan ketidakpastian dari kuadratur terukur ke kuadratur ortogonal kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan menekan varians fase sebesar 6 dB (faktor 4), interferometer mencapai sensitivitas sama dengan menaikkan daya laser 4 kali lipat tanpa panas tambahan. Latihan: Apakah prinsip ketidakpastian Heisenberg dilanggar oleh squeezing? Jawaban: Tidak, hasil kali varians kedua kuadratur tetap memenuhi batas.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 9.C.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1; Fox (2006), Bab 7 (Bab 9.C, prinsip kerja squeezing kuadratur).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam prinsip kerja squeezing kuadratur.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Amplitude-Squeezed vs Phase-Squeezed Light</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.D: orientasi sumbu minor elips terhadap arah vektor alpha.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami perbedaan amplitude-squeezed vs phase-squeezed light di dalam kajian batas keadaan koheren dan motivasi squeezing.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 9.D memuat orientasi sumbu minor elips terhadap arah vektor alpha serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di perbedaan amplitude-squeezed vs phase-squeezed light.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 9.D: substitusi operator untuk memperoleh orientasi sumbu minor elips terhadap arah vektor alpha.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Squeezing amplitudo memiliki varians foton sub-Poisson (F &lt; 1), sedangkan squeezing fase menghasilkan fluktuasi foton lebih besar (super-Poisson). Latihan: Manakah yang paling ideal untuk menekan derau pengukuran beda fase kecil? Jawaban: Phase-squeezed light.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 9.D.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1; Fox (2006), Bab 7 (Bab 9.D, perbedaan amplitude-squeezed vs phase-squeezed light).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap perbedaan amplitude-squeezed vs phase-squeezed light.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Desibel Squeezing dalam Eksperimen Nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.E: pengaruh efisiensi optik total eta pada dB terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi kriteria desibel squeezing dalam eksperimen nyata pada topik batas keadaan koheren dan motivasi squeezing.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 9.E membahas pengaruh efisiensi optik total eta pada dB terukur dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur kriteria desibel squeezing dalam eksperimen nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 9.E: uji prediksi pengaruh efisiensi optik total eta pada dB terukur terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika squeezing murni -10 dB (V = 0,10) melewati rugi optik 20% (eta = 0,80), varians terukur menjadi 0,80(0,10) + 0,20(1) = 0,28 (-5,53 dB). Latihan: Berapa squeezing maksimum terukur jika rugi optik mencapai 50%? Jawaban: Tidak bisa melebihi -3,01 dB.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 9.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1; Fox (2006), Bab 7 (Bab 9.E, kriteria desibel squeezing dalam eksperimen nyata).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di kriteria desibel squeezing dalam eksperimen nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Squeezed States dan Operator Squeezing</h2></summary>
<p><strong>Catatan:</strong> Membangun formalisme matematis S(xi) dan parameter squeezing r.</p>
  <details>
  <summary><h3>A. Definisi Operator Squeezing S(xi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.A: S(xi) = exp((1/2)(xi* a^2 - xi (a_dagger)^2)) dengan xi = r e^(i theta).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami definisi operator squeezing s(xi) di dalam kajian squeezed states dan operator squeezing.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 10.A memuat S(xi) = exp((1/2)(xi* a^2 - xi (a_dagger)^2)) dengan xi = r e^(i theta) serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di definisi operator squeezing s(xi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 10.A: substitusi operator untuk memperoleh S(xi) = exp((1/2)(xi* a^2 - xi (a_dagger)^2)) dengan xi = r e^(i theta).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator S(xi) mencampurkan a dan a_dagger melalui transformasi Bogoliubov: S^dagger a S = a cosh(r) - a_dagger e^(i theta) sinh(r). Latihan: Mengapa Hamiltonian pembangkit harus kuadratik terhadap a dan a_dagger? Jawaban: Karena menghasilkan dan memusnahkan foton secara berpasangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 10.A.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1-7.2; Scully dan Zubairy (1997), Bab 2.7 (Bab 10.A, definisi operator squeezing s(xi)).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di definisi operator squeezing s(xi).</p>
  </details>
  <details>
  <summary><h3>B. Squeezed Vacuum State |xi&gt; = S(xi)|0&gt;</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.B: ekspansi hanya memuat komponen bilangan foton genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi squeezed vacuum state |xi&gt; = s(xi)|0&gt; pada topik squeezed states dan operator squeezing.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 10.B membahas ekspansi hanya memuat komponen bilangan foton genap dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur squeezed vacuum state |xi&gt; = s(xi)|0&gt;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 10.B: uji prediksi ekspansi hanya memuat komponen bilangan foton genap terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rata-rata jumlah foton pada squeezed vacuum adalah &lt;n&gt; = sinh^2(r); untuk r = 0,881 diperoleh &lt;n&gt; = 1,0 foton meski &lt;E&gt; = 0. Latihan: Berapa peluang mendapatkan 1 foton tunggal pada squeezed vacuum murni? Jawaban: Tepat nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 10.B.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1-7.2; Scully dan Zubairy (1997), Bab 2.7 (Bab 10.B, squeezed vacuum state |xi&gt; = s(xi)|0&gt;).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada squeezed vacuum state |xi&gt; = s(xi)|0&gt;.</p>
  </details>
  <details>
  <summary><h3>C. Displaced Squeezed State D(alpha) S(xi)|0&gt;</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.C: kombinasi pergeseran amplitudo laser dan penekanan derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis displaced squeezed state d(alpha) s(xi)|0&gt; untuk squeezed states dan operator squeezing.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 10.C mencakup kombinasi pergeseran amplitudo laser dan penekanan derau dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk displaced squeezed state d(alpha) s(xi)|0&gt;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 10.C: turunkan kombinasi pergeseran amplitudo laser dan penekanan derau lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keadaan ini memadukan nilai harap medan tak nol sebesar alpha dengan elips ketidakpastian berasio e^-r terhadap e^+r. Latihan: Apakah urutan D(alpha) S(xi) identik dengan S(xi) D(alpha)? Jawaban: Tidak, nilai pergeserannya berubah menurut transformasi Bogoliubov.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 10.C pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1-7.2; Scully dan Zubairy (1997), Bab 2.7 (Bab 10.C, displaced squeezed state d(alpha) s(xi)|0&gt;).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung displaced squeezed state d(alpha) s(xi)|0&gt;.</p>
  </details>
  <details>
  <summary><h3>D. Varians Kuadratur terhadap Parameter r</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.D: (Delta X_1)^2 = (1/4) e^(-2r) dan (Delta X_2)^2 = (1/4) e^(2r) saat theta = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat varians kuadratur terhadap parameter r sepanjang squeezed states dan operator squeezing.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 10.D menelaah (Delta X_1)^2 = (1/4) e^(-2r) dan (Delta X_2)^2 = (1/4) e^(2r) saat theta = 0 secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi varians kuadratur terhadap parameter r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 10.D: evaluasi (Delta X_1)^2 = (1/4) e^(-2r) dan (Delta X_2)^2 = (1/4) e^(2r) saat theta = 0 pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk r = 1,15 (sekitar 10 dB), (Delta X_1)^2 turun menjadi 0,025 sementara (Delta X_2)^2 naik menjadi 2,50. Latihan: Hitung hasil kali (Delta X_1)^2 (Delta X_2)^2. Jawaban: Tetap 1/16 (0,0625), keadaan minimum Heisenberg.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 10.D.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1-7.2; Scully dan Zubairy (1997), Bab 2.7 (Bab 10.D, varians kuadratur terhadap parameter r).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam varians kuadratur terhadap parameter r.</p>
  </details>
  <details>
  <summary><h3>E. Distribusi Foton Berosilasi pada Squeezed State</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.E: pola naik-turun genap-ganjil pada histogram P(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi distribusi foton berosilasi pada squeezed state terhadap squeezed states dan operator squeezing.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 10.E: pola naik-turun genap-ganjil pada histogram P(n) disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun distribusi foton berosilasi pada squeezed state.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 10.E: hitung pola naik-turun genap-ganjil pada histogram P(n) kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk displaced squeezed state dengan amplitudo sedang, interferensi ruang fase memunculkan osilasi menonjol pada distribusi jumlah foton P(n). Latihan: Apa penyebab fisis osilasi genap-ganjil pada squeezed vacuum? Jawaban: Foton diciptakan berpasangan oleh proses parametrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 10.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.1-7.2; Scully dan Zubairy (1997), Bab 2.7 (Bab 10.E, distribusi foton berosilasi pada squeezed state).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap distribusi foton berosilasi pada squeezed state.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Ketidakpastian x-p dan Relasi Heisenberg pada Mode Cahaya</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan kuadratur optik langsung dengan analogi osilator harmonik posisi-momentum.</p>
  <details>
  <summary><h3>A. Pemetaan Kuadratur ke Variabel x dan p Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.A: x = sqrt(2 hbar/omega) X_1 dan p = sqrt(2 hbar omega) X_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat pemetaan kuadratur ke variabel x dan p mekanis sepanjang ketidakpastian x-p dan relasi heisenberg pada mode cahaya.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 11.A menelaah x = sqrt(2 hbar/omega) X_1 dan p = sqrt(2 hbar omega) X_2 secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi pemetaan kuadratur ke variabel x dan p mekanis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 11.A: evaluasi x = sqrt(2 hbar/omega) X_1 dan p = sqrt(2 hbar omega) X_2 pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam analogi osilator harmonik, amplitudo medan listrik pada dua fase terpisah 90 derajat berperan persis seperti posisi x dan momentum p. Latihan: Apakah hasil kali Delta x Delta p bergantung pada frekuensi mode omega? Jawaban: Tidak, selalu &gt;= hbar/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 11.A.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 2 dan Bab 7; Fox (2006), Bab 7 (Bab 11.A, pemetaan kuadratur ke variabel x dan p mekanis).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap pemetaan kuadratur ke variabel x dan p mekanis.</p>
  </details>
  <details>
  <summary><h3>B. Ketidakpastian Terkait Robertson-Schrödinger</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.B: penambahan suku kovarians simetris untuk elips miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi ketidakpastian terkait robertson-schrödinger terhadap ketidakpastian x-p dan relasi heisenberg pada mode cahaya.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 11.B: penambahan suku kovarians simetris untuk elips miring disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun ketidakpastian terkait robertson-schrödinger.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 11.B: hitung penambahan suku kovarians simetris untuk elips miring kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat sudut squeezing theta != 0 dan theta != pi, kuadratur X_1 dan X_2 saling berkorelasi sehingga elips berputar di bidang x-p. Latihan: Di sudut berapa kovarians &lt;Delta X_1 Delta X_2 + Delta X_2 Delta X_1&gt; nol? Jawaban: Saat sumbu elips sejajar dengan sumbu X_1 dan X_2.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 11.B.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 2 dan Bab 7; Fox (2006), Bab 7 (Bab 11.B, ketidakpastian terkait robertson-schrödinger).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di ketidakpastian terkait robertson-schrödinger.</p>
  </details>
  <details>
  <summary><h3>C. Rotasi Elips Ketidakpastian selama Evolusi Waktu</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.C: perubahan derau kuadratur periodik pada frekuensi 2 omega.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami rotasi elips ketidakpastian selama evolusi waktu di dalam kajian ketidakpastian x-p dan relasi heisenberg pada mode cahaya.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 11.C memuat perubahan derau kuadratur periodik pada frekuensi 2 omega serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di rotasi elips ketidakpastian selama evolusi waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 11.C: substitusi operator untuk memperoleh perubahan derau kuadratur periodik pada frekuensi 2 omega.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elips ketidakpastian berputar pada frekuensi sudut omega sehingga varians kuadratur tetap berosilasi penuh dua kali tiap periode optik. Latihan: Apakah besar squeezing maksimum berubah saat hanya mengalami rotasi fase? Jawaban: Tidak, hanya arah sumbu tertekannya yang berputar.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 11.C.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 2 dan Bab 7; Fox (2006), Bab 7 (Bab 11.C, rotasi elips ketidakpastian selama evolusi waktu).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada rotasi elips ketidakpastian selama evolusi waktu.</p>
  </details>
  <details>
  <summary><h3>D. Two-Mode Squeezed Vacuum (Keadaan EPR Optik)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.D: korelasi posisi x_1 - x_2 dan momentum p_1 + p_2 antar dua berkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi two-mode squeezed vacuum (keadaan epr optik) pada topik ketidakpastian x-p dan relasi heisenberg pada mode cahaya.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 11.D membahas korelasi posisi x_1 - x_2 dan momentum p_1 + p_2 antar dua berkas dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur two-mode squeezed vacuum (keadaan epr optik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 11.D: uji prediksi korelasi posisi x_1 - x_2 dan momentum p_1 + p_2 antar dua berkas terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua mode berbeda (signal dan idler) dapat memiliki masing-masing varians besar namun selisih kuadratur (X_1s - X_1i) tertekan jauh di bawah vakum. Latihan: Siapa nama fenomena keterkaitan kuadratur dua mode ini? Jawaban: Keterbelitan Einstein-Podolsky-Rosen (EPR) kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 11.D.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 2 dan Bab 7; Fox (2006), Bab 7 (Bab 11.D, two-mode squeezed vacuum (keadaan epr optik)).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung two-mode squeezed vacuum (keadaan epr optik).</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Keadaan Gaussian Minimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.E: memastikan kemurnian Tr(rho^2) = 1 dari determinan matriks kovarians.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis kriteria keadaan gaussian minimum untuk ketidakpastian x-p dan relasi heisenberg pada mode cahaya.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 11.E mencakup memastikan kemurnian Tr(rho^2) = 1 dari determinan matriks kovarians dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk kriteria keadaan gaussian minimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 11.E: turunkan memastikan kemurnian Tr(rho^2) = 1 dari determinan matriks kovarians lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk keadaan murni, determinan matriks kovarians bernilai minimal; rugi optik memperbesar determinan dan menurunkan kemurnian keadaan. Latihan: Apa akibat jika suhu lingkungan tidak nol (termal)? Jawaban: Determinan meningkat sebanding dengan (2 n_th + 1)^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 11.E pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 2 dan Bab 7; Fox (2006), Bab 7 (Bab 11.E, kriteria keadaan gaussian minimum).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam kriteria keadaan gaussian minimum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pembangkitan dan Deteksi Squeezed Light</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan teori squeezing dengan perangkat laboratorium OPO dan deteksi homodin.</p>
  <details>
  <summary><h3>A. Optical Parametric Oscillator di Bawah Ambang</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.A: penguatan sensitif fase melalui kristal nonlinier chi^(2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi optical parametric oscillator di bawah ambang pada topik pembangkitan dan deteksi squeezed light.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 12.A membahas penguatan sensitif fase melalui kristal nonlinier chi^(2) dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur optical parametric oscillator di bawah ambang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 12.A: uji prediksi penguatan sensitif fase melalui kristal nonlinier chi^(2) terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kristal PPKTP dalam rongga optik yang dipompa laser 532 nm membangkitkan cahaya squeezed vacuum pada 1064 nm hingga lebih dari 10 dB. Latihan: Mengapa OPO biasanya dioperasikan sedikit di bawah ambang osilasi? Jawaban: Agar kestabilan fase dan derajat squeezing tetap tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 12.A.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.3-7.4; Fox (2006), Bab 7 (Bab 12.A, optical parametric oscillator di bawah ambang).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam optical parametric oscillator di bawah ambang.</p>
  </details>
  <details>
  <summary><h3>B. Efek Kerr Chi^(3) dalam Serat Optik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.B: squeezing polarisasi tanpa rongga resonansi rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis efek kerr chi^(3) dalam serat optik untuk pembangkitan dan deteksi squeezed light.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 12.B mencakup squeezing polarisasi tanpa rongga resonansi rumit dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk efek kerr chi^(3) dalam serat optik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 12.B: turunkan squeezing polarisasi tanpa rongga resonansi rumit lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsa laser femtosecond dalam serat optik mengalami pergeseran fase bergantung intensitas yang merentangkan lingkaran ketidakpastian menjadi elips. Latihan: Kekurangan utama squeezing serat optik dibandingkan OPO? Jawaban: Gangguan hamburan Brillouin termal dari fonon kaca.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 12.B pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.3-7.4; Fox (2006), Bab 7 (Bab 12.B, efek kerr chi^(3) dalam serat optik).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap efek kerr chi^(3) dalam serat optik.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Kerja Balanced Homodyne Detection</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.C: pencampuran sinyal lemah dan LO kuat pada BS 50:50 lalu pengurangan arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat prinsip kerja balanced homodyne detection sepanjang pembangkitan dan deteksi squeezed light.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 12.C menelaah pencampuran sinyal lemah dan LO kuat pada BS 50:50 lalu pengurangan arus secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi prinsip kerja balanced homodyne detection.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 12.C: evaluasi pencampuran sinyal lemah dan LO kuat pada BS 50:50 lalu pengurangan arus pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selisih arus dua fotodioda i_1 - i_2 langsung proporsional terhadap kuadratur X_theta sinyal sambil menghapus derau klasik berlebih dari LO. Latihan: Bagaimana cara memindai sumbu minor dan mayor elips di eksperimen? Jawaban: Menggeser fase local oscillator menggunakan cermin piezo.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 12.C.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.3-7.4; Fox (2006), Bab 7 (Bab 12.C, prinsip kerja balanced homodyne detection).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di prinsip kerja balanced homodyne detection.</p>
  </details>
  <details>
  <summary><h3>D. Peran Common-Mode Rejection Ratio (CMRR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.D: keseimbangan dua jalur detektor agar derau LO terhapus sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi peran common-mode rejection ratio (cmrr) terhadap pembangkitan dan deteksi squeezed light.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 12.D: keseimbangan dua jalur detektor agar derau LO terhapus sempurna disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun peran common-mode rejection ratio (cmrr).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 12.D: hitung keseimbangan dua jalur detektor agar derau LO terhapus sempurna kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika penguatan dua fotodioda seimbang hingga CMRR 40 dB, derau amplitudo LO tertekan 10.000 kali sebelum masuk ke penganalisis spektrum. Latihan: Mengapa efisiensi kuantum fotodioda sangat krusial pada homodin? Jawaban: Setiap 10% ketidakefisienan bertindak sama seperti rugi optik 10%.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 12.D.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.3-7.4; Fox (2006), Bab 7 (Bab 12.D, peran common-mode rejection ratio (cmrr)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada peran common-mode rejection ratio (cmrr).</p>
  </details>
  <details>
  <summary><h3>E. Penerapan Squeezed Light pada Detektor Gelombang Gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.E: peningkatan jangkauan deteksi LIGO dan Virgo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami penerapan squeezed light pada detektor gelombang gravitasi di dalam kajian pembangkitan dan deteksi squeezed light.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 12.E memuat peningkatan jangkauan deteksi LIGO dan Virgo serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di penerapan squeezed light pada detektor gelombang gravitasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 12.E: substitusi operator untuk memperoleh peningkatan jangkauan deteksi LIGO dan Virgo.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suntikan squeezed vacuum ke port gelap interferometer LIGO berhasil meningkatkan laju deteksi merger bintang neutron secara signifikan. Latihan: Mengapa squeezing bergantung frekuensi dibutuhkan pada LIGO? Jawaban: Agar menekan derau shot frekuensi tinggi dan derau radiasi frekuensi rendah sekaligus.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 12.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7.3-7.4; Fox (2006), Bab 7 (Bab 12.E, penerapan squeezed light pada detektor gelombang gravitasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung penerapan squeezed light pada detektor gelombang gravitasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Sumber Foton Tunggal Deterministik vs Probabilistik</h2></summary>
<p><strong>Catatan:</strong> Membedakan pemancar titik kuantum, pusat NV, dan sumber terpicu (heralded).</p>
  <details>
  <summary><h3>A. Indikator Kinerja Utama Sumber Foton Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.A: kemurnian g^(2)(0), ketakterbedaan HOM, dan kecerahan (brightness).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi indikator kinerja utama sumber foton tunggal terhadap sumber foton tunggal deterministik vs probabilistik.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 13.A: kemurnian g^(2)(0), ketakterbedaan HOM, dan kecerahan (brightness) disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun indikator kinerja utama sumber foton tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 13.A: hitung kemurnian g^(2)(0), ketakterbedaan HOM, dan kecerahan (brightness) kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumber titik kuantum ideal menargetkan g^(2)(0) &lt; 0,01, visibilitas HOM &gt; 0,95, serta efisiensi ekstraksi tinggi. Latihan: Mengapa kecerahan penting untuk komputasi optik fotonik? Jawaban: Agar laju deteksi koinsidensi multi-foton tidak turun eksponensial.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 13.A.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6 dan Bab 8; Gerry dan Knight (2023), Bab 6 (Bab 13.A, indikator kinerja utama sumber foton tunggal).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung indikator kinerja utama sumber foton tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Quantum Dot Semikonduktor (InAs/GaAs)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.B: emisi kaskade eksiton di suhu kriogenik dalam mikrorongga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami quantum dot semikonduktor (inas/gaas) di dalam kajian sumber foton tunggal deterministik vs probabilistik.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 13.B memuat emisi kaskade eksiton di suhu kriogenik dalam mikrorongga serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di quantum dot semikonduktor (inas/gaas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 13.B: substitusi operator untuk memperoleh emisi kaskade eksiton di suhu kriogenik dalam mikrorongga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transisi eksiton tunggal bertindak seperti sistem dua tingkat buatan; penyaringan resonansi menekan emisi multi-foton. Latihan: Kelemahan operasional utama sumber titik kuantum InAs? Jawaban: Membutuhkan pendinginan kriogenik sekitar 4 K.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 13.B.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6 dan Bab 8; Gerry dan Knight (2023), Bab 6 (Bab 13.B, quantum dot semikonduktor (inas/gaas)).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam quantum dot semikonduktor (inas/gaas).</p>
  </details>
  <details>
  <summary><h3>C. Pusat Kekosongan Nitrogen (NV Center) di Berlian</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.C: pemancar foton tunggal stabil pada suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi pusat kekosongan nitrogen (nv center) di berlian pada topik sumber foton tunggal deterministik vs probabilistik.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 13.C membahas pemancar foton tunggal stabil pada suhu ruang dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur pusat kekosongan nitrogen (nv center) di berlian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 13.C: uji prediksi pemancar foton tunggal stabil pada suhu ruang terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pusat NV dalam kisi berlian memancarkan foton merah ~637 nm dengan stabilitas tinggi tanpa fotobleaching meski pada suhu kamar. Latihan: Kendala utama NV center untuk interferensi HOM jarak jauh? Jawaban: Pelebaran spektral akibat fonon kisi berlian.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 13.C.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6 dan Bab 8; Gerry dan Knight (2023), Bab 6 (Bab 13.C, pusat kekosongan nitrogen (nv center) di berlian).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap pusat kekosongan nitrogen (nv center) di berlian.</p>
  </details>
  <details>
  <summary><h3>D. Atom Tunggal dan Ion Terperangkap dalam Rongga</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.D: waktu koherensi panjang dan kontrol deterministik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis atom tunggal dan ion terperangkap dalam rongga untuk sumber foton tunggal deterministik vs probabilistik.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 13.D mencakup waktu koherensi panjang dan kontrol deterministik dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk atom tunggal dan ion terperangkap dalam rongga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 13.D: turunkan waktu koherensi panjang dan kontrol deterministik lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ion tunggal terperangkap memancarkan foton berlebar garis sangat sempit yang mudah dicocokkan antar stasiun kuantum. Latihan: Apa kelemahan utama sistem ion terperangkap dibandingkan chip fotonik? Jawaban: Laju pengulangan lebih lambat dan perangkat vakum rumit.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 13.D pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6 dan Bab 8; Gerry dan Knight (2023), Bab 6 (Bab 13.D, atom tunggal dan ion terperangkap dalam rongga).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di atom tunggal dan ion terperangkap dalam rongga.</p>
  </details>
  <details>
  <summary><h3>E. Heralded Single-Photon Source vs True On-Demand</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.E: pembatasan probabilitas generasi pasangan p &lt;&lt; 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat heralded single-photon source vs true on-demand sepanjang sumber foton tunggal deterministik vs probabilistik.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 13.E menelaah pembatasan probabilitas generasi pasangan p &lt;&lt; 1 secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi heralded single-photon source vs true on-demand.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 13.E: evaluasi pembatasan probabilitas generasi pasangan p &lt;&lt; 1 pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sumber heralded berbasis SPDC, menaikkan daya pompa menaikkan peluang pasangan ganda p^2 yang merusak nilai g^(2)(0). Latihan: Bagaimana cara meningkatkan peluang heralded tanpa menaikkan multi-foton? Jawaban: Menggunakan skema multiplexing ruang atau waktu.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 13.E.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6 dan Bab 8; Gerry dan Knight (2023), Bab 6 (Bab 13.E, heralded single-photon source vs true on-demand).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada heralded single-photon source vs true on-demand.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Spontaneous Parametric Down-Conversion (SPDC)</h2></summary>
<p><strong>Catatan:</strong> Menganalisis proses optika nonlinier orde dua penghasil pasangan foton terbelit.</p>
  <details>
  <summary><h3>A. Kekekalan Energi dan Momentum (Phase Matching)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.A: omega_p = omega_s + omega_i dan k_p = k_s + k_i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis kekekalan energi dan momentum (phase matching) untuk spontaneous parametric down-conversion (spdc).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 14.A mencakup omega_p = omega_s + omega_i dan k_p = k_s + k_i dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk kekekalan energi dan momentum (phase matching).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 14.A: turunkan omega_p = omega_s + omega_i dan k_p = k_s + k_i lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Foton pompa 405 nm dalam kristal BBO menghasilkan pasangan foton degenerat masing-masing 810 nm dengan vektor gelombang memenuhi kecocokan fase. Latihan: Berapa panjang gelombang idler jika signal berada pada 780 nm dari pompa 405 nm? Jawaban: 1/lambda_i = 1/405 - 1/780 -&gt; lambda_i = 842 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 14.A pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Lampiran D; Fox (2006), Bab 12 (Bab 14.A, kekekalan energi dan momentum (phase matching)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada kekekalan energi dan momentum (phase matching).</p>
  </details>
  <details>
  <summary><h3>B. SPDC Tipe-I vs Tipe-II</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.B: orientasi polarisasi pasangan signal dan idler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat spdc tipe-i vs tipe-ii sepanjang spontaneous parametric down-conversion (spdc).</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 14.B menelaah orientasi polarisasi pasangan signal dan idler secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi spdc tipe-i vs tipe-ii.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 14.B: evaluasi orientasi polarisasi pasangan signal dan idler pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Tipe-I, signal dan idler berpolarisasi sejajar (misal H, H); pada Tipe-II, keduanya berpolarisasi saling tegak lurus (H, V). Latihan: Tipe mana yang langsung menghasilkan dua kerucut saling berpotongan untuk keterbelitan polarisasi? Jawaban: SPDC Tipe-II.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 14.B.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Lampiran D; Fox (2006), Bab 12 (Bab 14.B, spdc tipe-i vs tipe-ii).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung spdc tipe-i vs tipe-ii.</p>
  </details>
  <details>
  <summary><h3>C. Heralding: Mendeteksi Satu Foton Penanda Pasangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.C: penurunan fungsi korelasi bersyarat g^(2)_c(0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi heralding: mendeteksi satu foton penanda pasangan terhadap spontaneous parametric down-conversion (spdc).</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 14.C: penurunan fungsi korelasi bersyarat g^(2)_c(0) disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun heralding: mendeteksi satu foton penanda pasangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 14.C: hitung penurunan fungsi korelasi bersyarat g^(2)_c(0) kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat detektor idler berbunyi, keberadaan foton signal dipastikan dalam jendela waktu koinsidensi beberapa nanodetik. Latihan: Apa penyebab utama kemunculan bunyi palsu heralded pada suhu kamar? Jawaban: Dark counts detektor idler dan rugi optik jalur signal.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 14.C.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Lampiran D; Fox (2006), Bab 12 (Bab 14.C, heralding: mendeteksi satu foton penanda pasangan).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam heralding: mendeteksi satu foton penanda pasangan.</p>
  </details>
  <details>
  <summary><h3>D. Quasi-Phase Matching pada Kristal Periodically Poled</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.D: pembalikan domain periodik Lambda untuk efisiensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami quasi-phase matching pada kristal periodically poled di dalam kajian spontaneous parametric down-conversion (spdc).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 14.D memuat pembalikan domain periodik Lambda untuk efisiensi tinggi serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di quasi-phase matching pada kristal periodically poled.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 14.D: substitusi operator untuk memperoleh pembalikan domain periodik Lambda untuk efisiensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan memilih periode kisi Lambda yang tepat, energi pompa terus mengalir ke pasangan signal-idler tanpa batas panjang koherensi kristal biasa. Latihan: Bagaimana cara menyetel panjang gelombang output pada PPKTP? Jawaban: Mengubah suhu kristal menggunakan kontroler termoelektrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 14.D.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Lampiran D; Fox (2006), Bab 12 (Bab 14.D, quasi-phase matching pada kristal periodically poled).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap quasi-phase matching pada kristal periodically poled.</p>
  </details>
  <details>
  <summary><h3>E. Pita Spektral dan Kemurnian Mode Pair</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.E: fungsi joint spectral amplitude (JSA) dan penyaringan filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi pita spektral dan kemurnian mode pair pada topik spontaneous parametric down-conversion (spdc).</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 14.E membahas fungsi joint spectral amplitude (JSA) dan penyaringan filter dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur pita spektral dan kemurnian mode pair.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 14.E: uji prediksi fungsi joint spectral amplitude (JSA) dan penyaringan filter terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Filter bandpass sempit sering ditempatkan pada jalur signal dan idler agar kedua foton tidak membawa informasi frekuensi yang bisa membedakan asal-usulnya. Latihan: Kerugian praktis pemakaian filter spektral sangat sempit? Jawaban: Menurunkan laju hitung total (brightness) secara drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 14.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Lampiran D; Fox (2006), Bab 12 (Bab 14.E, pita spektral dan kemurnian mode pair).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di pita spektral dan kemurnian mode pair.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Deteksi Foton Tunggal dan Pengukuran Koinsidensi</h2></summary>
<p><strong>Catatan:</strong> Mengulas teknologi detektor sensitivitas tinggi dan metrik kinerjanya.</p>
  <details>
  <summary><h3>A. Single-Photon Avalanche Diode (SPAD / APD)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.A: operasi mode Geiger di atas tegangan tembus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami single-photon avalanche diode (spad / apd) di dalam kajian deteksi foton tunggal dan pengukuran koinsidensi.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 15.A memuat operasi mode Geiger di atas tegangan tembus serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di single-photon avalanche diode (spad / apd).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 15.A: substitusi operator untuk memperoleh operasi mode Geiger di atas tegangan tembus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SPAD silikon mencapai efisiensi sekitar 60-70% di rentang 650-800 nm dengan waktu mati sekitar 30-50 ns. Latihan: Apa fungsi sirkuit quenching pada SPAD? Jawaban: Memadamkan arus longsoran agar detektor siap menerima foton berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 15.A.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6; Gerry dan Knight (2023), Bab 6 (Bab 15.A, single-photon avalanche diode (spad / apd)).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di single-photon avalanche diode (spad / apd).</p>
  </details>
  <details>
  <summary><h3>B. Superconducting Nanowire Single-Photon Detector</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.B: efisiensi &gt; 90% di panjang gelombang telekomunikasi 1550 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi superconducting nanowire single-photon detector pada topik deteksi foton tunggal dan pengukuran koinsidensi.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 15.B membahas efisiensi &gt; 90% di panjang gelombang telekomunikasi 1550 nm dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur superconducting nanowire single-photon detector.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 15.B: uji prediksi efisiensi &gt; 90% di panjang gelombang telekomunikasi 1550 nm terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SNSPD bekerja pada suhu &lt; 3 K dengan dark count di bawah 10 Hz dan jitter waktu puluhan pikodetik. Latihan: Mengapa SNSPD mendominasi eksperimen jaringan serat telekomunikasi kuantum? Jawaban: Karena efisiensi dan rasio sinyal-derau jauh melampaui SPAD InGaAs.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 15.B.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6; Gerry dan Knight (2023), Bab 6 (Bab 15.B, superconducting nanowire single-photon detector).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada superconducting nanowire single-photon detector.</p>
  </details>
  <details>
  <summary><h3>C. Photomultiplier Tube (PMT) dan Batas Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.C: penggandaan elektron melalui dinoda bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis photomultiplier tube (pmt) dan batas pengukuran untuk deteksi foton tunggal dan pengukuran koinsidensi.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 15.C mencakup penggandaan elektron melalui dinoda bertingkat dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk photomultiplier tube (pmt) dan batas pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 15.C: turunkan penggandaan elektron melalui dinoda bertingkat lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PMT memiliki area aktif besar dan laju dark count rendah namun efisiensi kuantumnya terbatas di bawah 30-40% untuk merah dekat. Latihan: Kapan PMT tetap dipilih dibandingkan SPAD? Jawaban: Pada eksperimen fluoresensi area lebar dengan cahaya biru-hijau.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 15.C pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6; Gerry dan Knight (2023), Bab 6 (Bab 15.C, photomultiplier tube (pmt) dan batas pengukuran).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung photomultiplier tube (pmt) dan batas pengukuran.</p>
  </details>
  <details>
  <summary><h3>D. Waktu Jitter, Dead Time, dan Dark Count Rate</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.D: tiga parameter pembatas akurasi eksperimen optika kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat waktu jitter, dead time, dan dark count rate sepanjang deteksi foton tunggal dan pengukuran koinsidensi.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 15.D menelaah tiga parameter pembatas akurasi eksperimen optika kuantum secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi waktu jitter, dead time, dan dark count rate.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 15.D: evaluasi tiga parameter pembatas akurasi eksperimen optika kuantum pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk jendela koinsidensi 1 ns dengan laju masing-masing 10^5 cps, koinsidensi kebetulan adalah R_acc = R_1 R_2 tau_w = 10 cps. Latihan: Bagaimana cara menekan jumlah koinsidensi kebetulan? Jawaban: Mempersempit jendela waktu koinsidensi atau menurunkan daya pompa.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 15.D.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6; Gerry dan Knight (2023), Bab 6 (Bab 15.D, waktu jitter, dead time, dan dark count rate).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam waktu jitter, dead time, dan dark count rate.</p>
  </details>
  <details>
  <summary><h3>E. Bucket Detector vs Photon-Number-Resolving (PNR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.E: membedakan deteksi klik biner dari resolusi jumlah foton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi bucket detector vs photon-number-resolving (pnr) terhadap deteksi foton tunggal dan pengukuran koinsidensi.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 15.E: membedakan deteksi klik biner dari resolusi jumlah foton disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun bucket detector vs photon-number-resolving (pnr).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 15.E: hitung membedakan deteksi klik biner dari resolusi jumlah foton kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SPAD biasa hanya membedakan 0 foton dari &gt;= 1 foton; transition-edge sensor (TES) mampu menghitung tepat 1, 2, 3, atau lebih foton dalam satu pulsa. Latihan: Mengapa detektor PNR krusial untuk menghitung kemurnian sumber? Jawaban: Langsung mendeteksi komponen multi-foton tanpa pemecah berkas bertingkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 15.E.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 6; Gerry dan Knight (2023), Bab 6 (Bab 15.E, bucket detector vs photon-number-resolving (pnr)).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap bucket detector vs photon-number-resolving (pnr).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Metrologi dan Pencitraan Kuantum Dasar</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan kegunaan praktis squeezing dan foton tunggal di luar informasi kuantum.</p>
  <details>
  <summary><h3>A. Interferometri Sub-Shot-Noise</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.A: peningkatan sensitivitas fase mendekati batas Heisenberg 1/N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat interferometri sub-shot-noise sepanjang aplikasi metrologi dan pencitraan kuantum dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 16.A menelaah peningkatan sensitivitas fase mendekati batas Heisenberg 1/N secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi interferometri sub-shot-noise.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 16.A: evaluasi peningkatan sensitivitas fase mendekati batas Heisenberg 1/N pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penggunaan keadaan terkuantisasi memungkinkan pengukuran pergeseran cermin nanometer di bawah batas derau tembak laser klasik. Latihan: Apakah sensitivitas interferometer tahan terhadap kerugian foton besar? Jawaban: Rugi foton menurunkan keunggulan kembali menuju SQL.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 16.A.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 11; Fox (2006), Bab 12 (Bab 16.A, interferometri sub-shot-noise).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap interferometri sub-shot-noise.</p>
  </details>
  <details>
  <summary><h3>B. Quantum Illumination dan Ghost Imaging Dasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.B: korelasi pasangan foton SPDC untuk pencitraan cahaya lemah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi quantum illumination dan ghost imaging dasar terhadap aplikasi metrologi dan pencitraan kuantum dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 16.B: korelasi pasangan foton SPDC untuk pencitraan cahaya lemah disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun quantum illumination dan ghost imaging dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 16.B: hitung korelasi pasangan foton SPDC untuk pencitraan cahaya lemah kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ghost imaging, foton signal menyinari objek menuju bucket detector sementara foton idler tidak menyentuh objek tetapi dipindai kamera untuk membentuk bayangan. Latihan: Kelebihan utama pencitraan cahaya sangat redup? Jawaban: Mengurangi paparan energi foton pada sampel biologis peka cahaya.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 16.B.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 11; Fox (2006), Bab 12 (Bab 16.B, quantum illumination dan ghost imaging dasar).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di quantum illumination dan ghost imaging dasar.</p>
  </details>
  <details>
  <summary><h3>C. Pembangkitan Bilangan Acak Kuantum (QRNG)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.C: memanfaatkan sifat intrinsik acak foton pada BS 50:50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami pembangkitan bilangan acak kuantum (qrng) di dalam kajian aplikasi metrologi dan pencitraan kuantum dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 16.C memuat memanfaatkan sifat intrinsik acak foton pada BS 50:50 serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di pembangkitan bilangan acak kuantum (qrng).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 16.C: substitusi operator untuk memperoleh memanfaatkan sifat intrinsik acak foton pada BS 50:50.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu foton tunggal atau fluktuasi vakum yang terbagi sama pada beam splitter memberikan aliran bit acak sejati yang tak dapat diprediksi. Latihan: Faktor teknis yang dapat menimbulkan bias pada QRNG? Jawaban: Ketidakseimbangan rasio transmitansi-reflektansi beam splitter.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 16.C.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 11; Fox (2006), Bab 12 (Bab 16.C, pembangkitan bilangan acak kuantum (qrng)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada pembangkitan bilangan acak kuantum (qrng).</p>
  </details>
  <details>
  <summary><h3>D. Standar Metrologi Fluks Foton Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.D: kalibrasi absolut efisiensi kuantum detektor dengan SPDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi standar metrologi fluks foton tunggal pada topik aplikasi metrologi dan pencitraan kuantum dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 16.D membahas kalibrasi absolut efisiensi kuantum detektor dengan SPDC dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur standar metrologi fluks foton tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 16.D: uji prediksi kalibrasi absolut efisiensi kuantum detektor dengan SPDC terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan membandingkan laju koinsidensi R_c terhadap laju idler R_i, efisiensi detektor signal dihitung langsung sebagai eta_s = R_c / R_i tanpa standar lampu referensi. Latihan: Sebutkan nama metode kalibrasi tersebut. Jawaban: Metode kalibrasi absolut Klyshko.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 16.D.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 11; Fox (2006), Bab 12 (Bab 16.D, standar metrologi fluks foton tunggal).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung standar metrologi fluks foton tunggal.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Terhadap Kriptografi &amp; Teleportasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.E: demarkasi tegas menuju cabang Fisika Kuantum / Informasi Kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis batas cakupan terhadap kriptografi &amp; teleportasi untuk aplikasi metrologi dan pencitraan kuantum dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 16.E mencakup demarkasi tegas menuju cabang Fisika Kuantum / Informasi Kuantum dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk batas cakupan terhadap kriptografi &amp; teleportasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 16.E: turunkan demarkasi tegas menuju cabang Fisika Kuantum / Informasi Kuantum lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buku 32 memfokuskan pada fisika keadaan cahaya dan pembangkitannya; protokol QKD BB84 penuh, teleportasi kuantum, dan komputasi kuantum berada di cabang Informasi Kuantum. Latihan: Konsep Buku 32 mana yang paling sering menjadi blok penyusun gerbang fotonik? Jawaban: Efek Hong-Ou-Mandel dan sumber foton tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 16.E pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 11; Fox (2006), Bab 12 (Bab 16.E, batas cakupan terhadap kriptografi &amp; teleportasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam batas cakupan terhadap kriptografi &amp; teleportasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum dalam Optika Kuantum</h2></summary>
<p><strong>Catatan:</strong> Menghindari miskonsepsi matematis dan interpretatif seputar foton dan squeezing.</p>
  <details>
  <summary><h3>A. Menganggap Foton Seperti Bola Biliar Terlokalisasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.A: membedakan mode medan ruang-waktu dari partikel titik klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi menganggap foton seperti bola biliar terlokalisasi pada topik kesalahan umum dalam optika kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 17.A membahas membedakan mode medan ruang-waktu dari partikel titik klasik dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur menganggap foton seperti bola biliar terlokalisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 17.A: uji prediksi membedakan mode medan ruang-waktu dari partikel titik klasik terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Foton mengisi seluruh mode interferometer; interferensi satu foton berasal dari superposisi amplitudo jalur, bukan tumbukan dua partikel. Latihan: Mengapa analogi bola biliar gagal menjelaskan efek Hong-Ou-Mandel? Jawaban: Karena tidak menangkap interferensi destruktif amplitudo probabilitas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 17.A.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5-7; Gerry dan Knight (2023), Bab 3-7 (Bab 17.A, menganggap foton seperti bola biliar terlokalisasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam menganggap foton seperti bola biliar terlokalisasi.</p>
  </details>
  <details>
  <summary><h3>B. Menyamakan Cahaya Koheren Redup dengan Foton Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.B: risiko suku n &gt;= 2 pada distribusi Poisson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis menyamakan cahaya koheren redup dengan foton tunggal untuk kesalahan umum dalam optika kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 17.B mencakup risiko suku n &gt;= 2 pada distribusi Poisson dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk menyamakan cahaya koheren redup dengan foton tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 17.B: turunkan risiko suku n &gt;= 2 pada distribusi Poisson lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bahkan pada rata-rata n_bar = 0,1 foton per pulsa, sekitar 4,8% pulsa terdeteksi berisi dua atau lebih foton sehingga bukan foton tunggal murni. Latihan: Berapa nilai g^(2)(0) laser sangat redup tersebut? Jawaban: Tetap 1,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 17.B pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5-7; Gerry dan Knight (2023), Bab 3-7 (Bab 17.B, menyamakan cahaya koheren redup dengan foton tunggal).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap menyamakan cahaya koheren redup dengan foton tunggal.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan Port Kosong Beam Splitter</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.C: pelanggaran unitaritas dan komutasi operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat mengabaikan port kosong beam splitter sepanjang kesalahan umum dalam optika kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 17.C menelaah pelanggaran unitaritas dan komutasi operator secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi mengabaikan port kosong beam splitter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 17.C: evaluasi pelanggaran unitaritas dan komutasi operator pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menulis a_out = (a_in)/sqrt(2) tanpa suku vakum b_in memberi [a_out, a_out^dagger] = 1/2 yang salah secara prinsip. Latihan: Peran fisis port vakum saat membagi berkas laser? Jawaban: Memasukkan fluktuasi vakum yang menjaga batas ketidakpastian.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 17.C.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5-7; Gerry dan Knight (2023), Bab 3-7 (Bab 17.C, mengabaikan port kosong beam splitter).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di mengabaikan port kosong beam splitter.</p>
  </details>
  <details>
  <summary><h3>D. Salah Konversi Skala Linear ke Desibel pada Squeezing</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.D: membedakan faktor 10 log10 (varians) dari 20 log10 (amplitudo).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi salah konversi skala linear ke desibel pada squeezing terhadap kesalahan umum dalam optika kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 17.D: membedakan faktor 10 log10 (varians) dari 20 log10 (amplitudo) disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun salah konversi skala linear ke desibel pada squeezing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 17.D: hitung membedakan faktor 10 log10 (varians) dari 20 log10 (amplitudo) kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penurunan varians 50% adalah 10 log10(2) = 3,01 dB, bukan 6,02 dB (nilai 6 dB berlaku untuk simpangan baku / amplitudo). Latihan: Jika varians turun faktor 10, berapa dB squeezing? Jawaban: 10,0 dB.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 17.D.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5-7; Gerry dan Knight (2023), Bab 3-7 (Bab 17.D, salah konversi skala linear ke desibel pada squeezing).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada salah konversi skala linear ke desibel pada squeezing.</p>
  </details>
  <details>
  <summary><h3>E. Mengira Squeezing Selalu Terjaga Melewati Filter/Serat</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.E: penurunan eksponensial keunggulan akibat redaman eta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mengira squeezing selalu terjaga melewati filter/serat di dalam kajian kesalahan umum dalam optika kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 17.E memuat penurunan eksponensial keunggulan akibat redaman eta serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di mengira squeezing selalu terjaga melewati filter/serat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 17.E: substitusi operator untuk memperoleh penurunan eksponensial keunggulan akibat redaman eta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap rugi optik mencampur keadaan vakum murni kembali ke berkas sehingga menekan varians terukur mendekati 0 dB. Latihan: Mengapa komponen anti-refleksi sangat penting pada eksperimen squeezing? Jawaban: Untuk menjaga efisiensi total sedekat mungkin dengan 100%.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 17.E.</p>
  <h4>Keterkaitan</h4>
  <p>Fox (2006), Bab 5-7; Gerry dan Knight (2023), Bab 3-7 (Bab 17.E, mengira squeezing selalu terjaga melewati filter/serat).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung mengira squeezing selalu terjaga melewati filter/serat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Peta Persamaan, dan Transisi ke Buku 33</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh hasil keadaan koheren, squeezed, dan SPDC.</p>
  <details>
  <summary><h3>A. Tabel Ringkasan Statistik Keadaan Cahaya Utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.A: perbandingan koheren, termal, Fock, dan squeezed pada g^(2)(0) &amp; Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai implikasi tabel ringkasan statistik keadaan cahaya utama terhadap sintesis, peta persamaan, dan transisi ke buku 33.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 18.A: perbandingan koheren, termal, Fock, dan squeezed pada g^(2)(0) &amp; Q disertai uji batas vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur X_1, X_2 serta varians menyusun tabel ringkasan statistik keadaan cahaya utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 18.A: hitung perbandingan koheren, termal, Fock, dan squeezed pada g^(2)(0) &amp; Q kemudian cek skala dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Koheren: g^(2)(0)=1, Q=0; Termal: g^(2)(0)=2, Q=n_bar; Fock |1&gt;: g^(2)(0)=0, Q=-1; Squeezed vacuum: g^(2)(0) &gt; 3 untuk r kecil. Latihan: Manakah keadaan cahaya yang selalu memiliki varians foton paling rendah? Jawaban: Keadaan bilangan Fock |n&gt;.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek rugi optik dimodelkan secara linier sederhana pada Bab 18.A.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7 dan Bab 11; Fox (2006), Bab 6-7 (Bab 18.A, tabel ringkasan statistik keadaan cahaya utama).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan port vakum beam splitter saat menghitung tabel ringkasan statistik keadaan cahaya utama.</p>
  </details>
  <details>
  <summary><h3>B. Sintesis Hubungan Kuadratur dan Operator Bogoliubov</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.B: kesatuan bahasa D(alpha) dan S(xi) untuk keadaan Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami sintesis hubungan kuadratur dan operator bogoliubov di dalam kajian sintesis, peta persamaan, dan transisi ke buku 33.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 18.B memuat kesatuan bahasa D(alpha) dan S(xi) untuk keadaan Gaussian serta tafsir fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi korelasi g^(2)(0) dan Q hadir di sintesis hubungan kuadratur dan operator bogoliubov.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 18.B: substitusi operator untuk memperoleh kesatuan bahasa D(alpha) dan S(xi) untuk keadaan Gaussian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap keadaan Gaussian murni satu mode dapat dibangun dengan mengaplikasikan operator squeezing lalu operator pergeseran pada vakum. Latihan: Mengapa representasi fungsi Wigner Gaussian selalu positif? Jawaban: Sesuai teorema Hudson untuk keadaan murni.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan medan elektromagnetik terkuantisasi di Bab 18.B.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7 dan Bab 11; Fox (2006), Bab 6-7 (Bab 18.B, sintesis hubungan kuadratur dan operator bogoliubov).</p>
  <h4>Kesalahan umum</h4>
  <p>Gunakan 10 log10 untuk rasio varians dalam sintesis hubungan kuadratur dan operator bogoliubov.</p>
  </details>
  <details>
  <summary><h3>C. Uji Evaluasi Terpadu: Dari SPDC ke Interferensi HOM</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.C: alur lengkap parameter fisis dari kristal ke detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai formulasi uji evaluasi terpadu: dari spdc ke interferensi hom pada topik sintesis, peta persamaan, dan transisi ke buku 33.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 18.C membahas alur lengkap parameter fisis dari kristal ke detektor dengan verifikasi metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r dan efisiensi eta mengatur uji evaluasi terpadu: dari spdc ke interferensi hom.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 18.C: uji prediksi alur lengkap parameter fisis dari kristal ke detektor terhadap shot noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pompa 405 nm -&gt; PPKTP menghasilkan pasangan 810 nm -&gt; filter 3 nm -&gt; BS 50:50 -&gt; SNSPD efisiensi 90% menghasilkan HOM dip visibilitas 96%. Latihan: Besaran mana yang diukur langsung untuk membuktikan tidak adanya multi-foton? Jawaban: g^(2)_c(0) bersyarat di bawah 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teleportasi kuantum penuh pada Bab 18.C.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7 dan Bab 11; Fox (2006), Bab 6-7 (Bab 18.C, uji evaluasi terpadu: dari spdc ke interferensi hom).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan efek redaman optik eta terhadap uji evaluasi terpadu: dari spdc ke interferensi hom.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Optika Kuantum vs Rekayasa Laser Daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.D: jembatan menuju aplikasi industri dan medis Buku 33.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dasar fisis perbedaan optika kuantum vs rekayasa laser daya untuk sintesis, peta persamaan, dan transisi ke buku 33.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 18.D mencakup jembatan menuju aplikasi industri dan medis Buku 33 dan kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton hbar omega membentuk perbedaan optika kuantum vs rekayasa laser daya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 18.D: turunkan jembatan menuju aplikasi industri dan medis Buku 33 lalu periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buku 32 berfokus pada batas kuantum cahaya lemah dan terkorelasi; Buku 33 beralih ke interaksi foton-materi intensitas tinggi untuk pemotongan, pengelasan, dan bedah laser. Latihan: Besaran laser mana yang jauh lebih dominan pada Buku 33? Jawaban: Kerapatan daya (iradians W/cm^2) dan energi pulsa (fluence J/cm^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 18.D pada rezim optika kuantum mode tunggal/dua mode.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7 dan Bab 11; Fox (2006), Bab 6-7 (Bab 18.D, perbedaan optika kuantum vs rekayasa laser daya).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampur normalisasi varians vakum 1/4 dan 1/2 di perbedaan optika kuantum vs rekayasa laser daya.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Naskah Buku 32</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.E: empat pengecekan akhir sebelum produksi konten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat daftar periksa kesiapan naskah buku 32 sepanjang sintesis, peta persamaan, dan transisi ke buku 33.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasan Bab 18.E menelaah empat pengecekan akhir sebelum produksi konten secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator a, a_dagger, dan n melandasi daftar periksa kesiapan naskah buku 32.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 18.E: evaluasi empat pengecekan akhir sebelum produksi konten pada kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Periksa konsistensi normalisasi X_1, X_2; verifikasi semua dB memakai 10 log10 varians; pastikan batas teleportasi dirujuk ke cabang Informasi Kuantum; cocokkan semua sitasi. Latihan: Apa rujukan primer utama untuk ekspansi bab SPDC? Jawaban: Gerry dan Knight (2023), Lampiran D.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fisika cahaya nonklasik tanpa protokol QKD penuh di Bab 18.E.</p>
  <h4>Keterkaitan</h4>
  <p>Gerry dan Knight (2023), Bab 7 dan Bab 11; Fox (2006), Bab 6-7 (Bab 18.E, daftar periksa kesiapan naskah buku 32).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan laser lemah dengan foton tunggal murni pada daftar periksa kesiapan naskah buku 32.</p>
  </details>
</details>
