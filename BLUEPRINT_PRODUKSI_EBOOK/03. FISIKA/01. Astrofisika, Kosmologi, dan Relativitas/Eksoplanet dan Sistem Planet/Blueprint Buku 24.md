<h1>Studi Kasus Eksoplanet: Dari Kandidat ke Publikasi</h1>

<p><strong>Bidang:</strong> 03. Fisika | <strong>Cabang:</strong> 01. Astrofisika, Kosmologi, dan Relativitas | <strong>Rumpun:</strong> Eksoplanet dan Sistem Planet | <strong>Buku:</strong> 24</p>

<p><strong>Batas Cakupan:</strong> Studi integrasi alur kerja lengkap penemuan eksoplanet dari data TESS — deteksi transit → triase TCE/TOI dan penyingkiran positif palsu → koordinasi tindak lanjut TFOP (SG1–SG5) → validasi statistik Bayesian (VESPA/TRICERATOPS/TRICERATOPS+) → tindak lanjut kecepatan radial (RV) dan karakterisasi awal parameter bintang-planet → peran <em>citizen science</em> (Planet Hunters TESS) → arsip data (MAST, ExoFOP-TESS, NASA Exoplanet Archive), etika publikasi dan kredit TFOP, serta sintesis cabang eksoplanet pasca-6.000 planet terkonfirmasi. Studi kasus utama: TOI-700 d/e, TOI-1452 b, dan TOI-813 b. TIDAK membahas detail pemrosesan sinyal/fotometri piksel mentah TESS (milik Buku 15 Astrofisika, Kosmologi, dan Relativitas), TIDAK membahas rekayasa instrumentasi detektor CCD/CMOS atau spektrograf (milik Buku 11 dan Buku 13), TIDAK mengulang penurunan geometri transit dasar (Buku 18), teori Doppler/RV mendalam (Buku 19), metode mikrolensing/pencitraan langsung (Buku 20), spektroskopi transmisi detail (Buku 21), teori iklim zona layak huni (Buku 22), maupun dinamika pembentukan/migrasi planet (Buku 23).</p>

<h2>Daftar Bab Buku 24</h2>
<ol>
  <li>Bab 1: Arsitektur Misi TESS dan Alur Kandidat Menuju Publikasi (6 subbab)</li>
  <li>Bab 2: Seleksi Target, Katalog Input TIC, dan Penandaan Awal TOI (5 subbab)</li>
  <li>Bab 3: Sinyal Transit Pertama dan Triase Awal (TCE ke TOI) (5 subbab)</li>
  <li>Bab 4: Deteksi Skenario Positif Palsu Astrofisika (5 subbab)</li>
  <li>Bab 5: Peran TFOP SG1 — Fotometri Darat Berbatas Seeing (5 subbab)</li>
  <li>Bab 6: Peran TFOP SG2 — Spektroskopi Rekonesans Bintang Inang (5 subbab)</li>
  <li>Bab 7: Peran TFOP SG3 — Pencitraan Resolusi Tinggi dan Kurva Kontras (5 subbab)</li>
  <li>Bab 8: Validasi Statistik Bayesian dengan VESPA dan TRICERATOPS (5 subbab)</li>
  <li>Bab 9: Peran TFOP SG4 — Kampanye Kecepatan Radial Presisi Tinggi (5 subbab)</li>
  <li>Bab 10: Peran TFOP SG5 — Fotometri Ruang Angkasa dan Pembaruan Ephemeris (5 subbab)</li>
  <li>Bab 11: Karakterisasi Awal Bintang Inang dan Parameter Planet (5 subbab)</li>
  <li>Bab 12: Studi Kasus I — Validasi Planet Zona Layak Huni TOI-700 d dan e (5 subbab)</li>
  <li>Bab 13: Studi Kasus II — Dunia Samudra Kandidat TOI-1452 b dengan SPIRou (5 subbab)</li>
  <li>Bab 14: Citizen Science dan Planet Hunters TESS untuk Transit Tunggal (5 subbab)</li>
  <li>Bab 15: Studi Kasus III — Penemuan Planet Periode Panjang TOI-813 b (5 subbab)</li>
  <li>Bab 16: Ekosistem Arsip Data — ExoFOP-TESS, MAST, dan NASA Exoplanet Archive (5 subbab)</li>
  <li>Bab 17: Etika Publikasi, Kepenulisan, Kredit TFOP, dan Sains Terbuka (5 subbab)</li>
  <li>Bab 18: Sintesis Cabang Eksoplanet dan Peta Jalan Pasca-6.000 Planet (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Arsitektur Misi TESS dan Alur Kandidat Menuju Publikasi</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan desain observasi TESS, orbit resonansi bulan, serta rantai kerja terpadu dari cahaya bintang hingga publikasi terelaah sejawat.</p>
  <details>
  <summary><h3>A. Mandat Ilmiah TESS dan Target 50 Planet Kecil Bermassa Terukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perancangan misi pemburu planet dekat yang cukup terang untuk tindak lanjut spektroskopi darat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan tujuan utama TESS serta menjelaskan alasan pemilihan bintang terang dan dekat sebagai sasaran prioritas dibandingkan survei medan dalam seperti Kepler (Ricker et al., 2015, JATIS 1, 014003).</p>
  <h4>Poin bahasan</h4><p>Perbandingan cakupan langit TESS versus Kepler (116 deg²), mandat pengukuran massa 50 planet beradius R_p < 4 R_⊕ lewat kecepatan radial (Guerrero et al., 2021, ApJS 254, 39), serta keterkaitan kecerlangan bintang terhadap efisiensi tindak lanjut JWST.</p>
  <h4>Definisi &amp; notasi</h4><p>R_p (radius planet dalam R_⊕), M_p (massa planet dalam M_⊕), T_mag (magnitudo pita TESS 600–1000 nm), FOV (medan pandang), serta baseline pengamatan sektor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio fluks foton antara bintang V = 10 mag dan V = 15 mag memakai F_1/F_2 = 10^(−0,4 (m_1 − m_2)). Urutkan empat tahap besar alur kerja: akuisisi ruang angkasa → triase kandidat → tindak lanjut TFOP → karakterisasi dan publikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bintang V = 10 mag memberi fluks foton 100 kali lebih tinggi daripada bintang Kepler tipikal V = 15 mag, sehingga memangkas waktu integrasi spektrograf RV sebesar faktor ≈100 pada presisi serupa. Latihan: estimasi rasio SNR foton antara target T_mag = 9,2 dan T_mag = 12,7 untuk eksposur identik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan desain optik kamera CCD secara mekanis (dialihkan ke Buku 11 Astrofisika) maupun sejarah lengkap penemuan sebelum 2018 (Buku 17).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan strategis bagi seleksi target pada Bab 2 dan pemetaan koordinasi lima subgrup TFOP pada Bab 5–10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap TESS menggantikan seluruh populasi statistik Kepler; nyatanya TESS unggul pada radius dekat-terang tetapi memiliki bias periode pendek akibat durasi sektor 27,4 hari.</p>
  </details>

  <details>
  <summary><h3>B. Orbit Eliptis 13,7 Hari dan Cakupan Sektor 27,4 Hari</h3></summary>
  <p><strong>Catatan:</strong> Menelaah geometri orbit resonansi 2:1 terhadap bulan serta implikasinya terhadap kelengkapan waktu pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung probabilitas cakupan temporal dan panjang garis dasar untuk target pada lintang ekliptika rendah versus Zona Pengamatan Kontinu (CVZ).</p>
  <h4>Poin bahasan</h4><p>Spesifikasi empat kamera 24°×24° membentuk jalur 24°×96° (Ricker et al., 2015), periode orbit 13,7 hari, pembentukan 1 sektor dari 2 orbit (≈27,4 hari), serta rotasi garis bujur ekliptika ≈27° tiap sektor selama misi primer 26 sektor.</p>
  <h4>Definisi &amp; notasi</h4><p>P_orb (periode orbit wahana), β (lintang ekliptika), CVZ (Continuous Viewing Zone, |β| > 78°), skala piksel 21″/piksel, dan jeda downlink perigee sekitar 1 hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi jumlah sektor pengamatan: tentukan |β| target → petakan terhadap zona tumpang tindih 24°×96° → kalikan jumlah sektor N_sec dengan 27,4 hari dan kurangi waktu jeda downlink perigee ≈1,0 hari per orbit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target pada |β| = 15° umumnya diamati 1 sektor (≈27,4 hari), sehingga planet berperiode P > 13,7 hari berisiko hanya menampilkan satu transit. Latihan: hitung total hari pengamatan nominal untuk target di CVZ selatan yang tercakup 13 sektor.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan gangguan tiga benda Bumi-Bulan-wahana (bagian mekanika orbit klasik).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung dengan keterbatasan periode pada Bab 3 dan alasan lahirnya pencarian transit tunggal oleh warga di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melupakan jeda transmisi data saat perigee sehingga keliru mengasumsikan siklus kerja (duty cycle) TESS selalu 100% sepanjang 27,4 hari.</p>
  </details>

  <details>
  <summary><h3>C. Perbedaan Kadens Data: FFI versus Postage Stamp 2 Menit</h3></summary>
  <p><strong>Catatan:</strong> Membedakan produk pengamatan primer TESS dari sisi resolusi waktu, kuota pita lebar, dan kegunaannya dalam studi kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih jenis kadens yang tepat (30/10/200 detik FFI versus 2 menit atau 20 detik target terpilih) untuk mendeteksi transit planet kecil atau memantau aktivitas flare.</p>
  <h4>Poin bahasan</h4><p>Perubahan kadens FFI dari 30 menit (misi primer 2018–2020) menjadi 10 menit dan 200 detik pada misi diperpanjang, target postage stamp 2 menit dari Candidate Target List (Guerrero et al., 2021), serta mode 20 detik untuk bintang M kerdil seperti TOI-700 (Gilbert et al., 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Δt (kadens integrasi), T_dur (durasi transit total t_14), TPF (Target Pixel File), FFI (Full-Frame Image), serta smearing durasi masuk-keluar transit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria Nyquist/sampling ingress: pastikan Δt ≤ t_12 / 3 agar bentuk dinding transit (ingress/egress) tidak terdistorsi menjadi bentuk V palsu oleh perataan waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk transit planet kerdil M berdurasi t_14 = 1,8 jam dengan t_12 = 12 menit, kadens FFI 30 menit memperlebar ingress secara artifisial sehingga parameter dampak b menjadi tidak terbatasi. Latihan: evaluasi kecukupan kadens 200 detik untuk t_12 = 8 menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mempraktikkan ekstraksi fotometri apertur atau detrending piksel mentah (ranah Buku 15).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman keluaran jalur pipa SPOC dan QLP yang dibedah pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menilai kedalaman transit dari data FFI 30 menit sebagai ukuran sejati tanpa memperhitungkan koreksi perataan bin waktu (binning suppression).</p>
  </details>

  <details>
  <summary><h3>D. Peta Enam Gerbang Utama: Deteksi hingga Publikasi</h3></summary>
  <p><strong>Catatan:</strong> Memberikan diagram konseptual gerbang verifikasi yang harus dilalui setiap kandidat sebelum menyandang status planet terkonfirmasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan transisi status resmi dari TCE (Threshold Crossing Event) → CTOI/TOI → PC (Planet Candidate) → VP (Validated Planet) atau KP/CP (Confirmed Planet).</p>
  <h4>Poin bahasan</h4><p>Peran Science Processing Operations Center (SPOC) dan Quick-Look Pipeline (QLP), status disposisi TFOP (PC, APC, FP, FA, CP, KP), kriteria konfirmasi massa RV/TTV versus validasi statistik (Giacalone et al., 2021, AJ 161, 24).</p>
  <h4>Definisi &amp; notasi</h4><p>TCE (sinyal periodik melewati ambang MES), TOI (TESS Object of Interest), CTOI (Community TOI), PC (Planet Candidate), FP (False Positive), CP (Confirmed Planet).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur keputusan gerbang: (1) Lolos uji bentuk cahaya & centroid → (2) Singkirkan NEB lewat SG1 → (3) Tentukan parameter bintang lewat SG2 → (4) Cari pendamping dekat lewat SG3 → (5) Hitung FPP/NFPP atau ukur K_RV lewat SG4 → (6) Arsipkan di NASA Exoplanet Archive.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kandidat yang memiliki probabilitas awal FPP = 0,018 (> 0,015) tanpa data pencitraan resolusi tinggi tetap berstatus PC di ExoFOP-TESS; baru setelah pencitraan speckle menyingkirkan bintang tetangga Δm ≤ 5 mag di dalam radius 1″ dan menekan FPP menjadi 0,004 (< 0,015), kandidat layak naik ke status tervalidasi. Latihan: tempatkan lima pengamatan berbeda (Zorro speckle, LCOGT, TRES, ESPRESSO, Spitzer) pada gerbang yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci protokol operasional masing-masing subgrup TFOP (dibahas mendalam pada Bab 5–10).</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai peta induk yang dirujuk ulang oleh setiap studi kasus (Bab 12, 13, 15).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan status TOI dengan planet terkonfirmasi dalam naskah ilmiah atau rilis media sebelum proses penyingkiran positif palsu selesai.</p>
  </details>

  <details>
  <summary><h3>E. Peran Komunitas Global dan Jaringan Observatorium Darat</h3></summary>
  <p><strong>Catatan:</strong> Mengulas ekosistem kolaborasi antara tim misi MIT/NASA dengan astronom darat amatir maupun profesional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi kontribusi unik observatorium kelas 0,3–1,0 m, 2–4 m, dan 8–10 m dalam rantai pembuktian TESS.</p>
  <h4>Poin bahasan</h4><p>Pembagian kerja efisiensi biaya waktu teleskop (aperture tiering), koordinasi jaringan LCOGT, peran observatorium amatir terkalibrasi di SG1, hingga spektrograf stabil kelas dunia seperti HARPS, ESPRESSO, dan SPIRou (tess.mit.edu/followup/).</p>
  <h4>Definisi &amp; notasi</h4><p>SG1–SG5 (subgrup TFOP), aperture tiering (alokasi bukaan bertingkat), presisi fotometri mmag, dan presisi RV m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur eskalasi sumber daya: jalankan pemeriksaan murah berbasis arsip (Gaia DR3, DSS) → teleskop 0,4–1 m (SG1) → spektrograf resolusi menengah 1,5–2 m (SG2) → kamera speckle 4–8 m (SG3) → spektrograf RV ultra-stabil 3,6–10 m (SG4).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika 10 kandidat TOI disaring lebih dulu memakai fotometri darat 0,5 m (misal 2 jam/kandidat = 20 jam kelas kecil) dan menyingkirkan 6 positif palsu, maka VLT 8,2 m hanya perlu mengamati 4 kandidat tersisa (menghemat 6 × 2 jam = 12 jam waktu teleskop 8 m; rasio luas pengumpul (8,2/0,5)² ≈ 269× lebih bernilai untuk karakterisasi target bersih). Latihan: rancang alokasi jam observasi bertingkat untuk 10 kandidat TOI baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme pengajuan proposal alokasi waktu teleskop (TAC) spesifik masing-masing konsorsium.</p>
  <h4>Keterkaitan</h4><p>Sumber: Ricker et al. (2015, JATIS 1, 014003); Guerrero et al. (2021, ApJS 254, 39). Menjembatani struktur Bab 1 dengan pembahasan operasional SG1–SG5 di Bab 5–10 dan etika kredit pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap teleskop kecil kelas <1 m tidak relevan dalam riset eksoplanet modern; faktanya verifikasi on-target SG1 sebagian besar diselesaikan teleskop kecil.</p>
  </details>

  <details>
  <summary><h3>F. Metrik Keberhasilan Studi Integrasi dan Transparansi Data</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan indikator kuantitatif kualitas sebuah makalah penemuan eksoplanet dari data kandidat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi kelengkapan pelaporan parameter, ketidakpastian 1σ, dan aksesibilitas data reproduksibel dalam makalah penemuan TESS.</p>
  <h4>Poin bahasan</h4><p>Persyaratan laporan minimal NASA Exoplanet Archive (referensi orbit, T_0, P, R_p, M_p atau batas atas massa, parameter bintang T_eff, log g, [Fe/H]), kebijakan data publik tanpa periode embargo TESS, serta standar reproduksibilitas kode.</p>
  <h4>Definisi &amp; notasi</h4><p>T_0 (epok transit tengah dalam BJD_TDB), σ (ketidakpastian 1σ), BJD_TDB (Barycentric Julian Date, Barycentric Dynamical Time), serta arsip MAST.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa audit makalah: (1) Epok dinyatakan dalam BJD_TDB; (2) Batas atas massa 3σ dilaporkan jika RV belum mendeteksi sinyal signifikan; (3) Kurva kontras SG3 disertakan sebagai tabel terunduh; (4) Parameter bintang mencantumkan galat sistematis minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perubahan dari sistem waktu JD_UTC ke BJD_TDB menghindari selisih sistematis hingga ≈8,3 menit akibat gerak orbit Bumi terhadap pusat massa Tata Surya. Latihan: periksa sebuah tabel parameter eksoplanet untuk mendeteksi 3 informasi waktu atau galat yang hilang.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas tata letak LaTeX jurnal AAS/MNRAS atau gaya penulisan bahasa Inggris akademik.</p>
  <h4>Keterkaitan</h4><p>Sumber: Ricker et al. (2015, JATIS 1, 014003); Guerrero et al. (2021, ApJS 254, 39). Menyiapkan tolok ukur kualitas yang akan dipakai ulang dalam studi kasus TOI-700 (Bab 12), TOI-1452 b (Bab 13), dan publikasi (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan referensi sistem waktu saat melaporkan T_0 sehingga prediksi transit lima tahun kemudian meleset beberapa menit dan menggagalkan jadwal JWST.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Seleksi Target, Katalog Input TIC, dan Penandaan Awal TOI</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan struktur katalog bintang induk TESS Input Catalog (TIC), estimasi awal radius/kontaminasi, serta bagaimana sinyal diseleksi masuk daftar kandidat.</p>
  <details>
  <summary><h3>A. Struktur TESS Input Catalog (TIC) dan Integrasi Gaia DR3</h3></summary>
  <p><strong>Catatan:</strong> Memahami fondasi informasi astrometri, fotometri, dan parameter fisis bintang yang menopang seluruh pipeline TESS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca dan menafsirkan kolom utama entri TIC (ID, koordinat, T_mag, rad, mass, d, contRatio) serta mengaitkannya dengan katalog Gaia.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan paralaks presisi Gaia untuk penentuan radius bintang, pemetaan fotometri 2MASS/Gaia ke pita TESS, serta identifikasi duplikasi atau bintang kerdil versus raksasa (Stassun et al., 2019; Guerrero et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>TIC ID (pengenal unik bintang), d (jarak dalam parsec), contRatio (rasio fluks kontaminasi bintang tetangga di dalam apertur), T_eff (suhu efektif dalam K), dan R_* (radius bintang dalam R_⊙).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung luminositas bolometrik aproximasi L/L_⊙ = (R_*/R_⊙)² (T_eff/5778 K)⁴ dan periksa konsistensi jarak d = 1000 / ϖ (ϖ dalam mas). Evaluasi contRatio sebelum menerima kedalaman transit mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada TOI-700 (TIC 150428135), jarak 31,1 pc dari Gaia menempatkannya sebagai kerdil M2.5V dengan V = 13,15 mag (Gilbert et al., 2023). Latihan: hitung ulang radius planet terukur bila contRatio = 0,25 tidak dikoreksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma pembuatan ulang fotometri sintetis TIC v8 dari awal.</p>
  <h4>Keterkaitan</h4><p>Menjadi data masukan wajib bagi triase Bab 3 dan perhitungan kedalaman dilusi di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan radius bintang dari katalog lama pra-Gaia yang berisiko meremehkan ukuran bintang subraksasa dan mengecilkan estimasi radius planet hingga 50%.</p>
  </details>

  <details>
  <summary><h3>B. Candidate Target List (CTL) dan Prioritas Seleksi Planet Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kriteria kurasi daftar target kadens 2 menit untuk memaksimalkan temuan planet beradius R_p < 4 R_⊕.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung metrik prioritas deteksi berdasarkan ukuran bintang, kecerlangan T_mag, dan tingkat kontaminasi medan.</p>
  <h4>Poin bahasan</h4><p>Definisi metrik prioritas CTL dalam misi primer (Guerrero et al., 2021), keunggulan bintang kerdil K/M karena kedalaman transit (R_p/R_*)² lebih besar, serta penyesuaian kuota target melalui program Guest Investigator (GI).</p>
  <h4>Definisi &amp; notasi</h4><p>CTL (Candidate Target List), δ = (R_p/R_*)² (kedalaman transit geometris), σ_1hr (presisi fotometri 1 jam), dan Guest Investigator (GI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeringkatan: hitung nilai perkiraan SNR satu transit ∝ (R_p/R_*)² / σ_1hr → boboti dengan jumlah transit terduga → kurangi prioritas bila contRatio tinggi pada wilayah bidang galaksi padat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: planet beradius 2 R_⊕ menghasilkan kedalaman 336 ppm pada bintang Matahari (1 R_⊙), namun mencapai 2.100 ppm pada kerdil M 0,4 R_⊙ — enam kali lebih mudah dideteksi. Latihan: bandingkan prioritas antara bintang G2V T_mag=10 dan M2V T_mag=11,5.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan proposal administratif NASA GI.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan distribusi spektral bintang inang TOI pada Bab 3 dan karakterisasi bintang M di Bab 12–13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kerapatan bintang latar belakang pada lintang galaksi rendah (|b| < 10°), di mana piksel 21″ TESS menumpuk banyak bintang.</p>
  </details>

  <details>
  <summary><h3>C. Peran Kontaminasi Medan (Crowding) dan Dilusi Fluks</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa besar cahaya bintang tetangga memperkecil kedalaman transit tampak pada kamera TESS berskala piksel besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung faktor dilusi fluks D dan radius planet terkoreksi R_p,corr dari daftar tetangga dalam apertur TESS.</p>
  <h4>Poin bahasan</h4><p>Skala piksel besar 21″/piksel menyebabkan 1 apertur fotometri dapat mencakup bintang tetangga terpisah <1′. Penurunan rumus koreksi kedalaman transit δ_true = δ_obs × (1 + F_cont/F_target), serta dampaknya pada false positive.</p>
  <h4>Definisi &amp; notasi</h4><p>F_target (fluks bintang target), F_cont (total fluks bintang kontaminan dalam apertur), δ_obs (kedalaman teramati), δ_true (kedalaman sejati), dan CROWDSAP (fraksi fluks milik bintang target).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung CROWDSAP = F_target / (F_target + F_cont). Radius planet sebenarnya diperoleh dari R_p,corr = R_p,obs / √CROWDSAP. Untuk skenario gerhana di bintang tetangga, kedalaman lokal menjadi δ_neigh = δ_obs × (F_target + F_cont)/F_neigh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika transit tampak sedalam 1.000 ppm (0,1%) pada apertur dengan CROWDSAP = 0,80, maka kedalaman sejati di bintang target ialah 1.250 ppm (radius terkoreksi 11,8% lebih besar). Latihan: berapa kedalaman gerhana sejati jika sinyal berasal dari tetangga 4 mag lebih redup?</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan bentuk PSF spasial detektor di tepi kamera (dibahas di dokumentasi teknis TESS/Buku 11).</p>
  <h4>Keterkaitan</h4><p>Sumber: Guerrero et al. (2021, ApJS 254, 39); NASA HEASARC TFOP (heasarc.gsfc.nasa.gov/docs/tess/tfop.html). Menjadi landasan matematis langsung bagi uji NEB di SG1 (Bab 5) dan kurva kontras SG3 (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Langsung menolak kandidat akibat kedalaman terlalu kecil sebelum memeriksa nilai CROWDSAP dan memeriksa keberadaan bintang pengencer terang.</p>
  </details>

  <details>
  <summary><h3>D. Konvensi Penamaan: TIC, TCE, CTOI, dan TOI</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sistem penomoran resmi agar pelacakan kandidat lintas repositori tidak menimbulkan kerancuan identitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan arti indeks desimal (.01, .02) pada TOI serta aturan perubahan penamaan ketika planet dikonfirmasi.</p>
  <h4>Poin bahasan</h4><p>Evolusi nama dari TIC (bintang) → TOI (sinyal terkurasi TESS Science Office) → huruf kecil (.01 → b, c, d) setelah terkonfirmasi. Peran CTOI yang diunggah komunitas melalui ExoFOP-TESS (heasarc.gsfc.nasa.gov/docs/tess/tfop.html).</p>
  <h4>Definisi &amp; notasi</h4><p>TIC 150428135, TOI-700.01 (TOI-700 b), CTOI (Community TESS Object of Interest), dan konvensi urutan penemuan huruf b, c, d, e.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur resolusi identitas: pastikan nomor TIC selalu menjadi kunci primer database; petakan indeks desimal .01/.02 berdasarkan waktu rilis TOI, bukan berdasarkan urutan periode orbit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: TOI-700 e (P = 27,8 hari) berada di antara orbit TOI-700 c (16,05 hari) dan TOI-700 d (37,43 hari), tetapi mendapat huruf 'e' karena ditemukan tiga tahun kemudian (Gilbert et al., 2023). Latihan: urutkan label orbit sistem multi-planet jika planet dalam ditemukan paling akhir.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci sejarah skema penamaan IAU untuk bintang di luar katalog TESS.</p>
  <h4>Keterkaitan</h4><p>Wajib dikuasai saat bekerja dengan halaman target ExoFOP-TESS pada Bab 16 dan penulisan makalah Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan urutan huruf alfabet b-c-d-e selalu mencerminkan jarak meningkat dari bintang inang.</p>
  </details>

  <details>
  <summary><h3>E. Metrik Kemampuan Karakterisasi: TSM dan ESM</h3></summary>
  <p><strong>Catatan:</strong> Memakai parameter kuantitatif untuk memprioritaskan kandidat TESS mana yang layak mendapat alokasi spektrograf dan JWST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung Transmission Spectroscopy Metric (TSM) dan mengevaluasi ranking kelayakan tindak lanjut target.</p>
  <h4>Poin bahasan</h4><p>Formulasi TSM untuk target transit berpotensi diamati JWST (Kempton et al., 2018), sensitivitas terhadap skala tinggi atmosfer H dan magnitudo J, serta bagaimana ranking ini memandu prioritas SG4.</p>
  <h4>Definisi &amp; notasi</h4><p>TSM (Transmission Spectroscopy Metric), T_eq (suhu kesetimbangan dalam K), J (magnitudo pita J 2MASS), faktor skala C_scale, dan g (gravitasi permukaan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: TSM = C_scale × (R_p³ T_eq) / (M_p R_*²) × 10^(-0,2 m_J), dengan C_scale sesuai bin radius (0,190 untuk R_p < 1,5 R_⊕; 1,26 untuk 1,5–2,75 R_⊕). Bandingkan terhadap ambang observasi JWST.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua planet identik dengan T_eq = 350 K dan M_p = 5 M_⊕ yang satu mengorbit bintang J = 8,5 mag dan lainnya J = 11,0 mag memiliki perbedaan nilai TSM sebesar faktor 10^(0,5) ≈ 3,16 kali lipat. Latihan: hitung perbandingan TSM jika radius bintang diperkecil dari 1,0 ke 0,3 R_⊙.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan spektrum transmisi detail maupun transfer radiasi atmosfer (milik Buku 21).</p>
  <h4>Keterkaitan</h4><p>Menjadi filter strategis saat memilih target untuk kampanye RV SG4 (Bab 9) dan diskusi karakterisasi masa depan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan massa perkiraan empiris (mass-radius relation) dalam TSM tanpa menandai ketidakpastian besar pada zona transisi 1,5–2,0 R_⊕.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sinyal Transit Pertama dan Triase Awal (TCE ke TOI)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah bagaimana sinyal periodik yang lolos ambang pipa otomatis diperiksa manusia maupun algoritma sebelum dipromosikan menjadi TOI.</p>
  <details>
  <summary><h3>A. Pipa SPOC dan QLP: Dua Jalur Produksi Kandidat TESS</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan karakteristik teknis pipa resmi SPOC (Ames) dengan pipa cepat QLP (MIT) dalam menghasilkan kandidat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan input data, cakupan bintang, dan waktu rilis laporan antara SPOC dan QLP (Guerrero et al., 2021).</p>
  <h4>Poin bahasan</h4><p>SPOC berjalan pada kadens 2 menit dan subset FFI terpilih dengan warisan algoritma Kepler (Jenkins et al.), sementara QLP memproses seluruh FFI untuk bintang T_mag < 13,5 mag guna menjaring planet raksasa dan kandidat ekstra.</p>
  <h4>Definisi &amp; notasi</h4><p>SPOC (Science Processing Operations Center), QLP (Quick-Look Pipeline), BLS (Box-fitting Least Squares), TPS (Transiting Planet Search), dan MES (Multiple Event Statistic).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbandingan keluaran: periksa flag sumber katalog pada tabel TOI (SPOC vs QLP) → verifikasi jumlah sektor yang digabung → bandingkan ketidakpastian epok T_0 dan durasi transit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kandidat panas berperiode pendek di bintang F/G terang T_mag = 10,5 yang tidak masuk daftar CTL 2 menit tetap tertangkap oleh pencarian BLS pada kurva cahaya QLP; dengan durasi transit T_14 = 2,4 jam (144 menit), kadens 2 menit menghasilkan 72 titik data per transit sedangkan FFI 30 menit hanya menghasilkan 4,8 (~5) titik data sehingga bentuk ingress/egress jauh lebih halus pada kadens 2 menit. Latihan: susun kriteria kapan analis wajib memeriksa kedua laporan sekaligus.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjelaskan kode sumber detrending PDC-SAP secara mendalam (materi Buku 15).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman struktur katalog Bab 2 dan menjadi pintu masuk uji diagnostik Subbab 3B–3E.</p>
  <h4>Kesalahan umum</h4><p>Menilai kandidat yang tidak muncul di SPOC sebagai tidak nyata, padahal bintang tersebut mungkin belum masuk daftar target 2 menit.</p>
  </details>

  <details>
  <summary><h3>B. Pengujian Perbandingan Kedalaman Ganjil-Genap</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi bintang ganda gerhana (EB) berperiode ganda melalui ketidaksamaan kedalaman transit berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguji signifikansi statistik perbedaan kedalaman antara transit ganjil dan genap guna menyingkirkan EB mirip planet.</p>
  <h4>Poin bahasan</h4><p>Mekanisme biner gerhana bermassa hampir sama yang dilipat pada setengah periode sejati, perhitungan statistik Z-score selisih kedalaman (δ_odd − δ_even), serta ambang penolakan tipikal >3σ.</p>
  <h4>Definisi &amp; notasi</h4><p>δ_odd (kedalaman transit indeks ganjil), δ_even (kedalaman transit indeks genap), σ_odd, σ_even (galat pengukuran), dan Z_oe (statistik selisih).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Z_oe = |δ_odd − δ_even| / √(σ_odd² + σ_even²). Bila Z_oe ≥ 3,0 disertai perbedaan durasi atau gerhana sekunder pada fase 0,5, klasifikasikan sebagai kandidat kuat EB dan ubah periode uji menjadi 2P.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua seri gerhana dengan δ_odd = 4.200 ± 180 ppm dan δ_even = 3.100 ± 190 ppm menghasilkan Z_oe = 1.100 / √(180² + 190²) ≈ 4,20σ, menandakan sumber gerhana ganda bintang. Latihan: hitung Z_oe untuk δ_odd = 850 ± 95 ppm dan δ_even = 790 ± 100 ppm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika bintang ganda gerhana kontak penuh (Wilson-Devinney).</p>
  <h4>Keterkaitan</h4><p>Sumber: Guerrero et al. (2021, ApJS 254, 39); Giacalone et al. (2021, AJ 161, 24). Menghubungkan triase cahaya awal dengan klasifikasi positif palsu astrofisika pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Langsung menolak kandidat akibat satu outlier bintik bintang atau momentum dump yang kebetulan jatuh di salah satu transit genap.</p>
  </details>

  <details>
  <summary><h3>C. Deteksi Gerhana Sekunder dan Variasi Elipsoidal</h3></summary>
  <p><strong>Catatan:</strong> Mencari sinyal optik halus di luar fase transit utama yang mengindikasikan objek pemancar cahaya sendiri atau bermassa bintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeteksi gerhana sekunder pada fase φ ≈ 0,5 serta modulasi elipsoidal bermagnitudo besar sebagai tanda objek pendamping bermassa besar.</p>
  <h4>Poin bahasan</h4><p>Perbedaan amplitudo gerhana sekunder antara planet panas ultra-short-period (~10–100 ppm) versus katai coklat/bintang bermassa rendah (>1.000 ppm), plus modulasi Doppler beaming dan pasang surut elipsoidal pada kurva fase.</p>
  <h4>Definisi &amp; notasi</h4><p>φ (fase orbital 0–1), A_ellip (amplitudo variasi elipsoidal), δ_sec (kedalaman gerhana sekunder), dan e (eksentrisitas orbit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan fase: lipat kurva cahaya pada periode P → samarkan jendela transit utama ±1,5×t_14 → cari penurunan fluks di sekitar φ = 0,5 (atau tergeser jika e > 0) → ukur rasio δ_sec / δ_prim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila transit utama sedalam 1% (10.000 ppm) disertai gerhana sekunder 0,2% (2.000 ppm) di pita TESS merah, suhu kecerlangan pendamping terlalu tinggi untuk planet normal (kecuali hot Jupiter ekstrem pada bintang dingin). Latihan: analisis implikasi bila φ_sec = 0,58.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan fisika albedo atmosfer atau sirkulasi angin panas (ranah Buku 21).</p>
  <h4>Keterkaitan</h4><p>Sumber: Guerrero et al. (2021, ApJS 254, 39); Giacalone et al. (2021, AJ 161, 24). Melengkapi uji ganjil-genap dan membantu memisahkan EB dari kandidat planet sebelum memesan spektrograf SG2/SG4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tidak adanya gerhana sekunder di φ = 0,5 otomatis membuktikan orbit sirkular dan objek berupa planet, padahal orbit eksentrik dapat menyembunyikan gerhana di fase lain.</p>
  </details>

  <details>
  <summary><h3>D. Analisis Pergeseran Centroid dan Difference Imaging</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah lokasi sumber peredupan foton benar-benar bertepatan dengan posisi astrometri bintang target di dalam piksel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan peta difference image (out-of-transit minus in-transit) untuk mendeteksi gerhana yang berasal dari bintang tetangga.</p>
  <h4>Poin bahasan</h4><p>Pembentukan citra selisih piksel, pengukuran posisi centroid Δx/Δy, ketidakpastian posisi terkait ukuran PSF TESS dan efek crowding, serta identifikasi offset signifikan >3σ (sebagaimana diterapkan dalam DAVE dan SPOC DV report).</p>
  <h4>Definisi &amp; notasi</h4><p>Δr_cent (jarak offset centroid dalam detik busur atau piksel), σ_cent (ketidakpastian posisi centroid), dan SNR_offset = Δr_cent / σ_cent.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnostik: susun rata-rata frame di luar transit (F_out) dan di dalam transit (F_in) → hitung citra selisih D = F_out − F_in → cocokkan model PRF/Gaussian pada D → bandingkan koordinat puncak dengan posisi Gaia DR3 target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pergeseran centroid sebesar 0,6 piksel (≈12,6″) dengan σ_cent = 0,12 piksel menghasilkan offset 5,0σ ke arah bintang tetangga berjarak 18″, mengonfirmasi sinyal sebagai NEB. Latihan: evaluasi apakah offset 0,08 piksel (σ = 0,06 piksel) sudah cukup untuk menolak kandidat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi matriks distorsi optik WCS tingkat instrumen.</p>
  <h4>Keterkaitan</h4><p>Sumber: Guerrero et al. (2021, ApJS 254, 39); Giacalone et al. (2021, AJ 161, 24). Berfungsi sebagai saringan langsung sebelum merencanakan pengamatan darat berbatas seeing SG1 (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fakta bahwa bintang sangat terang (T_mag < 6) mengalami saturasi kolom bleed sehingga centroid in-transit dapat tampak bergeser palsu.</p>
  </details>

  <details>
  <summary><h3>E. Penyaringan Artefak Instrumental dan Triage Komite TOI</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sinyal palsu akibat operasi wahana TESS dan merangkum protokol resmi penerbitan alert TOI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan sinyal transit fisik dari artefak momentum dump, cahaya hamburan Bumi/Bulan, serta memahami alur voting tim kurasi.</p>
  <h4>Poin bahasan</h4><p>Sumber artefak TESS: momentum dump tiap ~2–3 hari, scattered light Bumi/Bulan mendekati perigee, cosmic ray hit, dan crosstalk; peninjauan visual oleh tim TSO (TESS Science Office) dan penerbitan publik ke ExoFOP-TESS.</p>
  <h4>Definisi &amp; notasi</h4><p>FA (False Alarm / artefak instrumental), momentum dump (pembuangan momentum roda reaksi), flag kualitas data (QUALITY bitmask), dan TSO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah triase akhir: cocokkan waktu kejadian terhadap tabel waktu momentum dump dan kurva latar belakang (background flux) → pastikan bentuk transit simetris berbentuk U bukan lonjakan eksponensial → putuskan promosi menjadi TOI atau tolak sebagai FA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan fluks berperiodisitas ≈2,5 hari yang tepat berimpit dengan lonjakan nilai latar belakang atau flag bitmask 32 adalah artefak roda reaksi, bukan planet berperiode ultra-pendek. Latihan: daftarkan tiga tanda visual utama yang membedakan scattered light dari transit.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan rekayasa sistem kendali sikap satelit (ADCS).</p>
  <h4>Keterkaitan</h4><p>Sumber: Guerrero et al. (2021, ApJS 254, 39); Giacalone et al. (2021, AJ 161, 24). Menutup tahap penandaan awal sebelum kandidat masuk proses pemetaan skenario positif palsu di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghapus titik data di sekitar momentum dump secara membabi buta lalu memaksa periode palsu di celah data yang kosong.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Deteksi Skenario Positif Palsu Astrofisika</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan berbagai fenomena astrofisika selain planet yang sanggup meniru kurva cahaya transit secara meyakinkan.</p>
  <details>
  <summary><h3>A. Biner Gerhana Meluncur (Grazing Eclipsing Binary)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus bintang ganda yang hanya saling menyentuh tepi sehingga menghasilkan penurunan cahaya dangkal mirip planet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan bentuk V kurva cahaya grazing binary dari bentuk U datar milik transit planet kecil melalui parameter dampak b.</p>
  <h4>Poin bahasan</h4><p>Geometri tumbukan miring (b ≈ 1), degenerasi bentuk transit ketika b mendekati 1 + R_p/R_*, durasi transit memendek, serta verifikasi batas ukuran objek R_2 melalui parameter rasio ingress/durasi.</p>
  <h4>Definisi &amp; notasi</h4><p>b (parameter dampak), k = R_p/R_* (rasio jari-jari), τ = t_12 (durasi ingress), T = t_14 (durasi total), dan batas atas radius planet vs bintang/katai coklat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aproksimasi kemiringan bentuk V: bila rasio τ / T mendekati 0,5 (tanpa dasar datar yang jelas), kandidat sangat dicurigai sebagai grazing geometry. Periksa distribusi posterior (k, b) lewat MCMC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua bintang tipe G yang bergerhana miring dengan b = 0,98 dapat menghasilkan kedalaman hanya 0,8%, identik dengan hot Jupiter 0,9 R_Jup. Latihan: mengapa transit berbentuk V juga kadang terjadi pada planet nyata berukuran besar?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas evolusi transfer massa pada bintang ganda dekat.</p>
  <h4>Keterkaitan</h4><p>Sumber: Giacalone et al. (2021, AJ 161, 24); VaTEST III (2024, PASA). Mendasari pemilihan prior bentuk transit dalam pemodelan TRICERATOPS (Bab 8) dan keputusan pengamatan RV cepat (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menolak semua kurva berbentuk V secara otomatis sebagai EB, padahal planet raksasa berparameter dampak tinggi (b ≈ 0,85–0,95) juga tampak berbentuk V.</p>
  </details>

  <details>
  <summary><h3>B. Biner Gerhana Latar Belakang (BEB) dan Tetangga (NEB)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana bintang ganda yang tidak terikat secara fisik dengan target mencemari sinyal dalam piksel TESS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kedalaman gerhana maksimum yang diizinkan oleh magnitudo bintang latar belakang dan mengaitkannya dengan warna kromatik.</p>
  <h4>Poin bahasan</h4><p>Perbedaan BEB (tak teresolusi di dalam batas PSF) versus NEB (teresolusi terpisah beberapa detik busur–menit busur), efek dilusi fluks berdasarkan selisih magnitudo Δm, serta ketergantungan kedalaman pada panjang gelombang (filter multiband).</p>
  <h4>Definisi &amp; notasi</h4><p>BEB (Background Eclipsing Binary), NEB (Nearby Eclipsing Binary), Δm (selisih magnitudo), dan χ_color (rasio kedalaman antar pita warna).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas magnitudo kontaminan: Δm_max = −2,5 log₁₀(δ_obs / δ_max,EB). Dengan kedalaman gerhana EB maksimum ≈0,5 (50%), bintang kontaminan tidak mungkin lebih redup daripada Δm_max = −2,5 log₁₀(2 δ_obs).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk transit teramati δ_obs = 500 ppm (0,0005), bintang latar belakang masih sanggup menjadi penyebab BEB sampai Δm_max ≈ 7,5 mag lebih redup dari bintang target! Latihan: hitung Δm_max untuk transit dalam δ_obs = 1,2%.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan simulasi populasi bintang galaksi TRILEGAL secara manual.</p>
  <h4>Keterkaitan</h4><p>Sumber: Giacalone et al. (2021, AJ 161, 24); VaTEST III (2024, PASA). Berhubungan langsung dengan tujuan utama SG1 (menguji NEB) di Bab 5 dan SG3 (menguji BEB/PEB) di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bintang tetangga redup berjarak 40″ dari target dalam pencarian NEB hanya karena tidak tampak jelas di citra optik DSS.</p>
  </details>

  <details>
  <summary><h3>C. Sistem Bintang Tripel Hierarkis (PEB)</h3></summary>
  <p><strong>Catatan:</strong> Menelaah skenario biner gerhana yang secara gravitasi mengorbit bintang target primer (Hierarchical Triple).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan PEB menjadi skenario positif palsu paling sulit disingkirkan oleh pencitraan resolusi tinggi saja.</p>
  <h4>Poin bahasan</h4><p>Arsitektur sistem (A + [B+C]), di mana cahaya bintang A mengencerkan gerhana pasangan B+C; kestabilan dinamika jangka panjang serta mengapa tidak ada offset centroid karena ketiganya terikat di jarak yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>PEB/HEB (Partner/Hierarchical Eclipsing Binary), a_out (sumbu semi-mayor pasangan luar), dan efek dilusi warna karena suhu efektif berbeda antara A dan B+C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi: periksa perbedaan kedalaman antara filter biru (g'/B) dan inframerah dekat (z'/J/TESS) — bila pasangan B+C jauh lebih merah dari bintang A, kedalaman gerhana tampak lebih dalam di filter merah (chromatic depth test).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah bintang G5V terang (A) dengan pasangan M3V+M4V (B+C) terpisah 0,2″ tidak menunjukkan offset centroid di TESS, namun kedalaman transit di pita z' dapat 2× lebih dalam dibanding pita g'. Latihan: prediksi tren warna jika A adalah M dwarf dan B+C adalah pasangannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan batas kestabilan dinamis Mardling-Aarseth untuk sistem tripel.</p>
  <h4>Keterkaitan</h4><p>Sumber: Giacalone et al. (2021, AJ 161, 24); VaTEST III (2024, PASA). Menjelaskan perlunya validasi multiband TRICERATOPS+ (Bab 8) dan spektroskopi rekonesans SB2 (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan kandidat bebas dari skenario bintang ganda hanya karena pencitraan speckle gagal menemukan bintang di luar 0,5″.</p>
  </details>

  <details>
  <summary><h3>D. Variabilitas Bintang: Bintik, Pulsasi, dan Flare</h3></summary>
  <p><strong>Catatan:</strong> Membedakan aktivitas intrinsik fotosfer/kromosfer bintang dari peredupan eksternal akibat transit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali pola rotasi bintik bintang, osilasi akustik, dan profil asimetris flare yang dapat mengecoh detektor periodik.</p>
  <h4>Poin bahasan</h4><p>Bintik dingin berotasi (quasi-periodic modulation) pada kerdil M/K muda, pulsasi δ Scuti atau γ Doradus pada bintang A/F, serta kesalahan penapisan (over-fitting) detrending yang menciptakan penurunan palsu tepat di sisi kanan-kiri flare.</p>
  <h4>Definisi &amp; notasi</h4><p>P_rot (periode rotasi bintang), A_spot (amplitudo modulasi bintik), serta τ_flare (skala waktu peluruhan eksponensial flare).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembedaan: lakukan transformasi periode Lomb-Scargle pada kurva di luar transit → uji apakah sinyal transit tetap konsisten antar-sektor meski amplitudo bintik berubah → periksa simetri kenaikan-penurunan fluks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bintik bintang dingin berubah fase dan amplitudo dalam beberapa minggu (misal variasi 0,8% dalam siklus rotasi 12 hari), berbeda dari transit planet berdurasi 3,0 jam yang mempertahankan kedalaman konstan (misal 1.200 ppm) serta fase stabil lintas tahun; sementara suar (flare) naik tajam dalam < 10 menit lalu meluruh eksponensial (τ ≈ 25–60 menit), berkebalikan dengan profil simetris transit. Latihan: sebutkan ciri kurva flare terbalik akibat detrending.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika dinamo magnetik bintang secara mendalam (materi Astrofisika Bintang).</p>
  <h4>Keterkaitan</h4><p>Sumber: Giacalone et al. (2021, AJ 161, 24); VaTEST III (2024, PASA). Kritis dalam memvalidasi planet di sekitar bintang muda dan kerdil M aktif sebelum masuk analisis SG4 (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menganggap variasi periodik beramplitudo kecil (<1 mmag) berprofil sinusoidal sebagai transit ganda planet ultra-pendek.</p>
  </details>

  <details>
  <summary><h3>E. Taksonomi Probabilitas Positif Palsu dalam Era TESS</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan seluruh skenario Bab 4A–4D menjadi kerangka daftar periksa probabilistik yang operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun matriks eliminasi yang memetakan setiap skenario FP (EB, BEB, NEB, PEB, FA) ke pengamatan TFOP spesifik yang sanggup menyingkirkannya.</p>
  <h4>Poin bahasan</h4><p>Ringkasan statistik tingkat positif palsu TESS (~30–60% dari kandidat awal tergantung radius dan lintang galaksi), serta konsep complementarily antar-metode observasi.</p>
  <h4>Definisi &amp; notasi</h4><p>TP (True Planet), FP (False Positive), FPP (False Positive Probability total), dan NFPP (Nearby False Positive Probability).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan matriks: untuk setiap skenario {EB, NEB, BEB, PEB, STP (bintang transit planet sekitar pendamping)}, tetapkan observasi minimum penyingkir: EB→SG2/SG4, NEB→SG1, BEB→SG3+SG1, PEB→SG1 multiband+SG2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kandidat planet berukuran 1,2 R_⊕ dengan tetangga Δm = 3 mag berjarak 12″ memiliki risiko NEB tinggi; kombinasi SG1 teresolusi dan Gaia DR3 langsung menyingkirkan >99% probabilitas skenario itu. Latihan: lengkapi baris matriks untuk planet beradius 10 R_⊕.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjalankan komputasi posterior penuh TRICERATOPS (dibahas lengkap pada Bab 8).</p>
  <h4>Keterkaitan</h4><p>Sumber: Giacalone et al. (2021, AJ 161, 24); VaTEST III (2024, PASA). Menjadi jembatan logis dari diagnosis masalah (Bab 4) ke solusi pengamatan berurutan (Bab 5–7).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tingkat false positive Kepler sebagai angka mentah untuk TESS tanpa memperhitungkan perbedaan ukuran piksel (4″ Kepler versus 21″ TESS).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Peran TFOP SG1 — Fotometri Darat Berbatas Seeing</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tugas garda depan TFOP Subgroup 1 dalam memastikan apakah sinyal transit benar-benar terjadi pada bintang target (on-target) atau bintang tetangga (NEB).</p>
  <details>
  <summary><h3>A. Mengapa Skala Piksel Darat (~0,4″–1″) Krusial bagi TESS</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan resolusi sudut pengamatan darat dibandingkan piksel TESS 21″.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung jumlah bintang yang dapat dipisahkan oleh teleskop darat kelas 0,4–1,0 m dalam satu apertur fotometri TESS.</p>
  <h4>Poin bahasan</h4><p>Resolusi PSF darat berbatas seeing (~1″–3″) dibandingkan PSF TESS (~1′), kapasitas deteksi NEB hingga jarak 2,5′ dari bintang target, serta koordinasi jadwal pengamatan global LCOGT (tess.mit.edu/followup/).</p>
  <h4>Definisi &amp; notasi</h4><p>FWHM (Full Width at Half Maximum), seeing atmosfer dalam detik busur, R_aper (radius apertur fotometri TESS ~2–4 piksel), dan clearing radius (radius pembersihan NEB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung luas apertur TESS (π × (2,5 × 21″)²) dibanding luas elemen resolusi darat (π × 1,5²). Rasio ini menunjukkan berapa banyak sumber terpisah yang sebelumnya tercampur menjadi satu piksel TESS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu piksel TESS (21″ × 21″ = 441 arcsec²) dapat menampung 441 / (π × 1,5²) ≈ 62,4 elemen resolusi PSF darat berdiameter seeing 3″ (radius 1,5″), sehingga bintang pengganggu Δm = 5 mag langsung terukur terpisah. Latihan: hitung radius pembersihan untuk Δm = 6 mag dengan δ_obs = 800 ppm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pencitraan optik adaptif atau speckle (ranah SG3 Bab 7).</p>
  <h4>Keterkaitan</h4><p>Sumber: MIT TFOP Working Group (tess.mit.edu/followup/, 2026); Giacalone et al. (2025, TRICERATOPS+). Menindaklanjuti secara langsung hasil crowding Bab 2 dan daftar potensi NEB Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bintang tetangga hingga radius 2,5′ dari target pada katalog Gaia saat melakukan fotometri terfokus hanya pada bintang pusat.</p>
  </details>

  <details>
  <summary><h3>B. Perencanaan Ephemeris dan Jendela Transit (Transit Finder)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rencana observasi malam yang presisi dengan memperhitungkan ketidakpastian waktu transit dan massa udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung epok transit mendatang beserta propagasi ketidakpastian 1σ untuk menentukan panjang observasi sebelum ingress dan sesudah egress.</p>
  <h4>Poin bahasan</h4><p>Penggunaan T_0 dan periode P beserta galat σ_T0 dan σ_P, pembatasan airmass < 2,0, ketersediaan bintang pembanding (comparison stars), serta fenomena drift/stale ephemeris.</p>
  <h4>Definisi &amp; notasi</h4><p>N_tr (jumlah siklus sejak T_0), σ_T(N) (ketidakpastian waktu transit mendatang), airmass (X ≈ sec z), dan out-of-transit baseline.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus propagasi galat: σ_T(N) = √(σ_T0² + (N_tr × σ_P)²). Rencanakan jendela mulai minimum 60 menit (atau 3σ_T) sebelum t_1 dan berakhir 60 menit sesudah t_4 untuk mengikat baseline dengan kokoh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kandidat TESS dari sektor tunggal berjarak 2 tahun (N_tr = 73) dengan σ_P = 0,002 hari memiliki ketidakpastian σ_T ≈ 0,146 hari (≈3,5 jam) — memerlukan pengamatan panjang atau pembaruan ephemeris! Latihan: hitung σ_T pada N_tr = 150 jika σ_P = 0,0004 hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak otomatisasi kubah observatorium.</p>
  <h4>Keterkaitan</h4><p>Sumber: MIT TFOP Working Group (tess.mit.edu/followup/, 2026); Giacalone et al. (2025, TRICERATOPS+). Menghubungkan kualitas waktu transit di Bab 3 dengan kebutuhan jadwal RV presisi SG4 (Bab 9) dan pembaruan SG5 (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memulai pengambilan data tepat 10 menit sebelum prediksi t_1 tanpa menyediakan buffer baseline dan toleransi ketidakpastian ephemeris.</p>
  </details>

  <details>
  <summary><h3>C. Fotometri Diferensial dan Pemeriksaan NEB dengan AstroImageJ</h3></summary>
  <p><strong>Catatan:</strong> Melaksanakan reduksi standar komunitas TFOP SG1 untuk menghasilkan kurva cahaya yang teruji dan bebas artefak atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alur kerja standar AstroImageJ (kalibrasi, apertur diferensial, detrending airmass/FWHM, dan NEBcheck).</p>
  <h4>Poin bahasan</h4><p>Penggunaan ensemble comparison stars dengan warna mendekati target, detrending terhadap airmass/x/y/sky/FWHM, serta produksi tabel NEB terstandar untuk memastikan tidak ada gerhana tersembunyi di setiap tetangga dalam 2,5′.</p>
  <h4>Definisi &amp; notasi</h4><p>Rel_flux_T1 (fluks relatif target), COMP stars (bintang pembanding), BIC (Bayesian Information Criterion) untuk pemilihan detrending, dan NEB depth.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi NEB: untuk tiap tetangga ke-i yang cukup terang untuk menghasilkan δ_obs, hitung kedalaman gerhana yang diperlukan δ_req,i = δ_obs × 10^(0,4 Δm_i) → plot kurva cahayanya → tandai 'Cleared' jika deviasi 3σ lokal < δ_req,i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika transit target 1.000 ppm dan bintang tetangga 2,5 mag lebih redup (10× lebih redup fluks), maka tetangga harus menunjukkan gerhana 1% (10.000 ppm) — mudah disingkirkan bahkan dengan presisi darat 3 mmag! Latihan: berapa δ_req untuk tetangga Δm = 4,0 mag?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan instalasi dan sintaks makro Java pada AstroImageJ.</p>
  <h4>Keterkaitan</h4><p>Sumber: MIT TFOP Working Group (tess.mit.edu/followup/, 2026); Giacalone et al. (2025, TRICERATOPS+). Menjadi masukan langsung untuk status disposisi 'On-Target' atau 'NEB' di ExoFOP-TESS (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Memilih bintang pembanding yang jauh lebih terang atau lebih biru daripada target sehingga memicu tren ekstingsi atmosfer diferensial (airmass slope).</p>
  </details>

  <details>
  <summary><h3>D. Uji Kromatisitas Transit Multi-Pita (Multicolor Photometry)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan dua atau lebih filter berbeda untuk membuktikan sifat akromatik transit planet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan kedalaman transit antara pita biru (B/g') dan pita merah/inframerah dekat (i'/z'/J) guna mengidentifikasi PEB/BEB.</p>
  <h4>Poin bahasan</h4><p>Sifat akromatik transit planet (kecuali efek kecil limb darkening atau atmosfer ~10–100 ppm), kontras warna tajam pada gerhana dua bintang bersuhu berbeda, serta penerapan pada kerangka TRICERATOPS+ (2025).</p>
  <h4>Definisi &amp; notasi</h4><p>u_1, u_2 (koefisien limb darkening kuadratik bergantung pita filter), δ_g' versus δ_z', dan Δδ_chrom.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji: pasangkan model transit secara simultan pada kedua filter dengan parameter orbit terikat (P, T_0, a/R_*, b) tetapi biarkan rasio radius k_band bebas per filter → uji konsistensi k_g' ≈ k_z' dalam 2σ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengamatan multiband pita J di Hale 200-inci Palomar bersama kurva LCOGT pada TOI-1346 dan TOI-6324 berhasil menurunkan FPP dan memvalidasi enam planet baru lewat TRICERATOPS+ (Giacalone et al., 2025); sebagai ilustrasi uji kromatik, transit akromatik (planet nyata) memberi selisih kedalaman |δ_g' − δ_z'| ≈ 50 ppm (dalam batas galat), sedangkan biner gerhana latar biru dapat menghasilkan Δδ > 800 ppm antara pita g' dan z'. Latihan: mengapa efek limb darkening lebih kuat di pita B dibanding z'?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan teori struktur atmosfer bintang penghasil koefisien limb darkening.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan berharga untuk pemodelan Bayesian TRICERATOPS+ pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan perbedaan kecil kedalaman transit lintas filter tanpa terlebih dulu memperbaiki perbedaan koefisien limb darkening antara bintang panas dan dingin.</p>
  </details>

  <details>
  <summary><h3>E. Pelaporan Disposisi SG1 ke ExoFOP-TESS</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan format unggahan hasil observasi, plot NEB, dan komentar teknis agar dapat dipakai ulang oleh seluruh anggota TFOP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan ringkasan hasil observasi SG1 yang memenuhi format arsip resmi ExoFOP-TESS beserta kode disposisi.</p>
  <h4>Poin bahasan</h4><p>Struktur tabel unggahan (tanggal, observatorium, filter, apertur, RMS), pelabelan disposisi standar (VPC = Verified Planet Candidate, VPC+, NEB, NPC), dan dokumentasi kondisi cuaca/awan.</p>
  <h4>Definisi &amp; notasi</h4><p>VPC (Verified Planet Candidate on-target), VPC+ (verified on-target dengan kedalaman terkonfirmasi), NEB, dan NPC (Nearby Planet Candidate).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pelaporan: unggah berkas FITS/ASCII kurva cahaya, plot PNG multiband/NEB, dan teks ringkasan memuat nilai RMS per bin, rentang airmass, kedalaman terukur, serta daftar bintang tetangga yang belum tersingkirkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: catatan 'NEB check cleared 14/15 stars within 2.5 arcmin; TIC 123456789 (Δm=5.1, d=1.8″) unresolved' langsung memberi tahu koordinator SG3 untuk memprioritaskan pencitraan speckle. Latihan: tuliskan catatan ringkas disposisi VPC+ yang rapi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas administrasi akses pengguna privat di portal IPAC/ExoFOP.</p>
  <h4>Keterkaitan</h4><p>Sumber: MIT TFOP Working Group (tess.mit.edu/followup/, 2026); Giacalone et al. (2025, TRICERATOPS+). Menentukan apakah kandidat layak diteruskan ke SG2 (Bab 6) dan dicatat di portal arsip Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengunggah kurva cahaya tanpa menyertakan tabel ketidakpastian atau sistem waktu BJD_TDB sehingga tidak bisa dipakai dalam analisis gabungan (joint fit).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Peran TFOP SG2 — Spektroskopi Rekonesans Bintang Inang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penggunaan spektrum beresolusi sedang oleh Subgroup 2 untuk memverifikasi jenis bintang inang, kecepatan rotasi, dan menyingkirkan bintang ganda spektroskopi secara efisien.</p>
  <details>
  <summary><h3>A. Penentuan Parameter Fotosfer Bintang (T_eff, log g, [Fe/H])</h3></summary>
  <p><strong>Catatan:</strong> Memastikan ukuran dan jenis evolusi bintang inang yang secara langsung menentukan skala radius planet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghubungkan ketidakpastian parameter spektroskopi bintang terhadap galat radius planet R_p yang diturunkan.</p>
  <h4>Poin bahasan</h4><p>Peran spektrograf kelas 1,5–2 m seperti TRES, CHIRON, dan NRES; pencocokan pustaka spektral (Stellar Parameter Classification / SPC); serta perbedaan tegas antara bintang kerdil deret utama dan subraksasa/raksasa.</p>
  <h4>Definisi &amp; notasi</h4><p>T_eff (suhu efektif, K), log g (logaritma gravitasi permukaan cm/s²), [Fe/H] (metalisitas), dan R_* (radius bintang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa perambatan galat: karena R_p = k × R_*, galat fraksional σ_Rp / R_p = √((σ_k/k)² + (σ_R*/R_*)²). Pada sebagian besar survei, σ_R*/R_* menjadi batas bawah dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesalahan klasifikasi log g dari 4,4 (deret utama) menjadi 3,6 (subraksasa) dapat menggandakan estimasi radius bintang sehingga mengubah 'super-Bumi' 1,8 R_⊕ menjadi 'sub-Saturnus' 3,6 R_⊕; bahkan bila klasifikasi benar, dengan σ_k/k = 2% dan σ_R*/R* = 5%, perambatan galat memberi σ_Rp/Rp = √(0,02² + 0,05²) ≈ 5,39% (didominasi ketidakpastian radius bintang). Latihan: hitung σ_Rp jika k = 0,040 ± 0,001 dan R_* = 1,00 ± 0,05 R_⊙.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik sintesis atmosfer LTE/NLTE untuk pemodelan garis spektral.</p>
  <h4>Keterkaitan</h4><p>Sumber: MIT TFOP Working Group (tess.mit.edu/followup/, 2026); Guerrero et al. (2021, ApJS 254, 39). Memberikan parameter input utama bagi pemodelan gabungan bintang-planet di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan suhu efektif dari katalog fotometri saja untuk bintang berkeredupan antar-bintang (reddening) tinggi tanpa verifikasi spektrum.</p>
  </details>

  <details>
  <summary><h3>B. Pendeteksian Bintang Ganda Spektroskopi (SB1 dan SB2)</h3></summary>
  <p><strong>Catatan:</strong> Menyingkirkan skenario pendamping bermassa bintang secara cepat cukup dari satu hingga dua spektrum rekonesans.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali tanda SB2 lewat fungsi korelasi silang (CCF) dan tanda SB1 lewat variasi RV bermagnitudo km/s.</p>
  <h4>Poin bahasan</h4><p>Pengukuran pergeseran kecepatan radial orde km/s dari hanya 2 epok pada kuadratur orbit (φ = 0,25 dan 0,75), identifikasi dua puncak CCF pada SB2, serta efisiensi menghemat waktu spektrograf SG4.</p>
  <h4>Definisi &amp; notasi</h4><p>SB1 (Single-lined Spectroscopic Binary), SB2 (Double-lined Spectroscopic Binary), CCF (Cross-Correlation Function), dan K_RV (amplitudo RV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan seleksi kuadratur: ambil spektrum 1 dekat φ = 0,25 dan spektrum 2 dekat φ = 0,75 → hitung ΔRV = |RV_2 − RV_1|. Bila ΔRV > 1 km/s untuk kandidat planet pendek, hitung batas bawah massa M_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kandidat berperiode 4 hari yang menunjukkan pergeseran RV sebesar 42 km/s di antara dua kuadratur mustahil berupa planet — ia merupakan biner gerhana bermassa bintang (≈0,3 M_⊙). Latihan: hitung perkiraan ΔRV kuadratur untuk planet 1 M_Jup mengorbit bintang 1 M_⊙ pada P = 4 hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode disentangling spektrum SB2 multi-komponen tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Sumber: MIT TFOP Working Group (tess.mit.edu/followup/, 2026); Guerrero et al. (2021, ApJS 254, 39). Mencegah pemborosan sumber daya SG4 (Bab 9) pada sistem yang sebenarnya merupakan bintang ganda.</p>
  <h4>Kesalahan umum</h4><p>Mengambil kedua spektrum rekonesans dekat fase konjungsi (φ ≈ 0 dan 0,5) di mana kecepatan radial relatif hampir sama sehingga SB1 lolos tak terdeteksi.</p>
  </details>

  <details>
  <summary><h3>C. Pengukuran Kecepatan Rotasi (v sin i) dan Aktivitas Kromosfer</h3></summary>
  <p><strong>Catatan:</strong> Menilai kesesuaian bintang target untuk tindak lanjut kecepatan radial presisi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana rotasi cepat v sin i memperlebar garis spektral dan menurunkan presisi RV secara drastis.</p>
  <h4>Poin bahasan</h4><p>Pelebaran Doppler rotasional, batas praktis v sin i untuk pengukuran RV sub-10 m/s (umumnya v sin i < 10–15 km/s), serta indeks emisi kromosfer log R'_HK dan garis Hα sebagai penanda bintang muda aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>v sin i (kecepatan rotasi terproyeksi dalam km/s), σ_RV (presisi RV), log R'_HK (indeks aktivitas Ca II H&K), dan EW(Hα).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan aproksimasi degradasi presisi: σ_RV ∝ (v sin i)^(3/2) untuk pelebaran rotasional dominan. Evaluasi juga lebar garis FWHM sebelum memasukkan target ke antrean SG4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bintang tipe F panas dengan v sin i = 45 km/s memiliki garis spektral terlalu lebar sehingga presisi RV jatuh di atas 50–100 m/s — tidak realistis untuk super-Bumi (K ≈ 1–3 m/s); menggunakan skala aproksimasi σ_RV ∝ (v sin i)^(3/2), kenaikan rotasi dari v sin i = 3 km/s ke 12 km/s memperburuk ketidakpastian RV sebesar 4^(3/2) = 8×. Latihan: jelaskan mengapa bintang aktif muda tetap kadang dipantau untuk planet baru terbentuk.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek Rossiter-McLaughlin secara mendalam (ranah karakterisasi obliquity).</p>
  <h4>Keterkaitan</h4><p>Sumber: MIT TFOP Working Group (tess.mit.edu/followup/, 2026); Guerrero et al. (2021, ApJS 254, 39). Menjadi saringan langsung kelayakan target sebelum diajukan ke tim SG4 di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan puluhan eksposur RV presisi tinggi pada bintang aktif cepat berputar tanpa terlebih dahulu memeriksa spektrum SG2.</p>
  </details>

  <details>
  <summary><h3>D. Pemilihan Instrumen dan Presisi Epok Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Memahami kompromi antara resolusi spektral (R), ukuran cermin teleskop, dan waktu integrasi pada tahap rekonesans.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan kecerlangan target T_mag ke spektrograf rekonesans yang tepat (TRES, CHIRON, NRES, FIES).</p>
  <h4>Poin bahasan</h4><p>Resolusi spektral tipikal SG2 (R ≈ 30.000–80.000), kebutuhan SNR per piksel (SNR ≥ 15–30) untuk klasifikasi bintang dan RV orde 0,1–0,5 km/s, serta keterbatasan pengamatan bintang kerdil M redup di pita optik.</p>
  <h4>Definisi &amp; notasi</h4><p>R = λ / Δλ (daya urai spektral), SNR_spec (rasio sinyal terhadap derau per elemen resolusi), dan stabilitas kalibrasi ThAr.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: untuk T_mag < 11,5 gunakan teleskop 1,5 m (TRES/CHIRON); untuk bintang M redup (T_mag > 12,5), alihkan ke instrumen inframerah dekat atau teleskop >3 m guna mempertahankan SNR cukup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: TRES pada teleskop 1,5 m di Fred Lawrence Whipple Observatory (R ≈ 44.000) sanggup mencapai presisi RV ~20–50 m/s pada bintang G/K terang dalam 10 menit, cukup ideal untuk menyaring SB1. Latihan: mengapa pita inframerah dekat lebih menguntungkan untuk bintang M4V?</p>
  <h4>Batas Cakupan</h4><p>Tidak membedah desain internal grating echelle dan serat optik (milik Buku 13).</p>
  <h4>Keterkaitan</h4><p>Sumber: MIT TFOP Working Group (tess.mit.edu/followup/, 2026); Guerrero et al. (2021, ApJS 254, 39). Berhubungan dengan strategi alokasi aperture tiering di Bab 1E dan kebutuhan RV m/s di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan spektrograf optik resolusi sedang untuk mengukur RV massa Bumi pada bintang redup sehingga sinyal tenggelam dalam derau baca.</p>
  </details>

  <details>
  <summary><h3>E. Sintesis Status Bintang dan Pembaruan Disposisi SG2</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan keluaran SG2 menjadi laporan ringkas terstandar untuk koordinator validasi dan tim SG4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengklasifikasikan target ke kategori 'Clear' (layak lanjut), 'SB2/SB1' (ditolak sebagai FP), atau 'Fast Rotator' (sulit untuk RV).</p>
  <h4>Poin bahasan</h4><p>Integrasi parameter (T_eff, log g, [Fe/H], v sin i, ΔRV) ke dalam halaman target ExoFOP-TESS, serta komunikasi langsung antara pimpinan SG2 dan pimpinan SG3/SG4.</p>
  <h4>Definisi &amp; notasi</h4><p>Status SG2 (Active, Clear, SB1, SB2, Giant, Fast Rotator), RMS_RV, dan Δt_baseline.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penutupan SG2: pastikan minimal 2 spektrum pada kuadratur berlawanan tersedia → unggah hasil analisis SPC dan nilai RV → beri tanda status 'Clear' jika tidak ada variasi signifikan dan bintang sesuai deret utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: '2 TRES spectra at φ=0.23 and 0.78 show single-lined G4V star (T_eff=5680 K, log g=4.42, vsini=3.8 km/s), ΔRV=45 m/s; cleared for SG4.' Latihan: buat rekomendasi tindak lanjut untuk kandidat yang menunjukkan log g = 3,5 dan R_p direvisi menjadi 1,9 R_Jup.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penulisan laporan akhir publikasi jurnal (Bab 17).</p>
  <h4>Keterkaitan</h4><p>Sumber: MIT TFOP Working Group (tess.mit.edu/followup/, 2026); Guerrero et al. (2021, ApJS 254, 39). Menjadi gerbang prasyarat bagi analisis pencitraan resolusi tinggi SG3 (Bab 7) dan validasi statistik (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menulis komentar 'looks good' di ExoFOP tanpa menyertakan nilai numerik v sin i, T_eff, dan rentang fase pengamatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Peran TFOP SG3 — Pencitraan Resolusi Tinggi dan Kurva Kontras</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana Subgroup 3 memetakan lingkungan sub-detik busur di sekitar bintang target untuk menyingkirkan bintang pendamping pengencer fluks maupun BEB/PEB.</p>
  <details>
  <summary><h3>A. Pencitraan Speckle dan Optik Adaptif (AO)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua teknik utama pembekuan turbulensi atmosfer untuk mencapai batas difraksi teleskop besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih antara speckle interferometry optik (Alopeke/Zorro/NESSI) dan AO inframerah dekat (NIRC2/PHARO) berdasarkan kecerlangan dan warna bintang target.</p>
  <h4>Poin bahasan</h4><p>Pengambilan ribuan eksposur ultra-pendek (~30–60 ms) pada speckle versus koreksi cermin deformable real-time pada AO; skala difraksi λ/D (~0,02″–0,05″) serta kontribusi resolusi Gaia DR3 (>0,5″–1″).</p>
  <h4>Definisi &amp; notasi</h4><p>λ/D (batas difraksi sudut), IWA (Inner Working Angle), Δm (beda magnitudo yang terdeteksi), dan speckle (pola interferensi atmosfer).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas difraksi sudut θ ≈ 1,22 λ / D dalam radian (konversi ×206265 ke detik busur). Evaluasi kecocokan pita warna terhadap bintang merah atau biru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada teleskop Gemini 8,1 m (Alopeke/Zorro), filter λ = 562 nm memberi batas difraksi ≈0,017″, cukup untuk mendeteksi bintang pendamping berjarak <2 AU pada bintang berjarak 100 pc. Latihan: hitung batas difraksi NIRC2 pada Keck 10 m di pita K (2,2 μm).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan rekayasa sensor muka gelombang Shack-Hartmann atau algoritma cermin AO.</p>
  <h4>Keterkaitan</h4><p>Sumber: Giacalone et al. (2021, AJ 161, 24); MIT TFOP Working Group (tess.mit.edu/followup/, 2026). Menutup celah spasial sub-detik busur yang tidak terjangkau oleh fotometri SG1 (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menganggap data katalog Gaia DR3 saja cukup menyingkirkan semua bintang pendamping dekat, padahal sensitivitas Gaia menurun tajam di bawah jarak 0,5″–1″.</p>
  </details>

  <details>
  <summary><h3>B. Membaca dan Menggunakan Kurva Kontras (Δm vs. Separasi)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah citra resolusi tinggi menjadi batas deteksi kuantitatif 5σ yang siap dimasukkan ke model statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan kurva kontras 5σ terhadap jarak sudut dan menghitung apakah kontaminan tersembunyi masih sanggup memicu transit palsu.</p>
  <h4>Poin bahasan</h4><p>Definisi kurva sensitivitas kontras radial (Δm pada separasi 0,1″, 0,2″, 0,5″, 1,0″), penentuan magnitudo batas pendamping tak terdeteksi, serta hubungannya dengan Δm_max skenario BEB/PEB.</p>
  <h4>Definisi &amp; notasi</h4><p>C(ρ) (kurva kontras 5σ sebagai fungsi separasi sudut ρ), Δm_5σ, dan ρ_blind (zona buta di bawah IWA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: baca Δm_5σ(ρ) dari tabel teks SG3 → bandingkan dengan batas maksimum gerhana EB Δm_max = −2,5 log₁₀(2 δ_obs). Bila Δm_5σ(ρ) > Δm_max, ruang parameter BEB/PEB di jarak ρ tersebut dinyatakan tersingkir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk transit dalam 1% (Δm_max ≈ 4,25 mag), kurva kontras Zorro yang mencapai Δm_5σ = 5,5 mag pada ρ = 0,2″ menyingkirkan seluruh biner gerhana di atas jarak 0,2″. Latihan: periksa apakah Δm_5σ = 4,8 mag cukup bagi transit 400 ppm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan kurva kontras sintetis melalui metode injeksi sumber PSF.</p>
  <h4>Keterkaitan</h4><p>Sumber: Giacalone et al. (2021, AJ 161, 24); MIT TFOP Working Group (tess.mit.edu/followup/, 2026). Menjadi masukan kuantitatif langsung bagi kalkulasi FPP dalam perangkat lunak TRICERATOPS (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kurva kontras pita I untuk mengevaluasi bintang pendamping di pita TESS merah tanpa menyesuaikan perbedaan warna spektral bintang.</p>
  </details>

  <details>
  <summary><h3>C. Koreksi Dilusi Radius Planet Akibat Pendamping Terdeteksi</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus ketika pencitraan SG3 benar-benar menemukan bintang tetangga dekat di dalam apertur TESS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung faktor koreksi radius X_R untuk planet baik ketika mengorbit bintang primer maupun bintang sekunder terdeteksi.</p>
  <h4>Poin bahasan</h4><p>Persamaan dilusi untuk dua bintang tak teresolusi di TESS dengan rasio fluks F_2/F_1 = 10^(−0,4 Δm), perbedaan koreksi jika planet berada di bintang terang (primer) versus redup (sekunder), dan potensi pergeseran status ke planet raksasa.</p>
  <h4>Definisi &amp; notasi</h4><p>F_1 (fluks bintang primer), F_2 (fluks bintang pendamping), Δm_TESS (selisih magnitudo di pita TESS), dan X_R (faktor koreksi radius).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk langsung persamaan faktor koreksi dilusi X_R yang telah diturunkan pada Bab 2C; pada cabang bintang sekunder (2), kalikan tambahan rasio radius bintang (R_*,2/R_*,1) dan evaluasi kedua cabang (primer vs sekunder) sebelum membuang kandidat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bintang pendamping Δm = 0,5 mag (F_2/F_1 ≈ 0,63) memperbesar radius planet pada bintang primer sebesar √1,63 ≈ 1,28× (+28%). Dengan asumsi khusus bintang sekunder berukuran setara (R_*,2 ≈ R_*,1), radius planet pada bintang sekunder membesar hingga √(1 + 1/0,63) ≈ 1,61×; pada bintang deret utama biasa (R_*,2/R_*,1 < 1), rasio radius tersebut sedikit menurunkan faktor pembesaran akhir. Latihan: hitung koreksi jika Δm = 2,5 mag.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan orbit visual jangka panjang bintang ganda.</p>
  <h4>Keterkaitan</h4><p>Sumber: Giacalone et al. (2021, AJ 161, 24); MIT TFOP Working Group (tess.mit.edu/followup/, 2026). Wajib diperiksa sebelum mempublikasikan parameter radius final di Bab 11 dan arsip Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan semua target dengan bintang pendamping visual adalah positif palsu; nyatanya banyak planet nyata berada di sistem biner.</p>
  </details>

  <details>
  <summary><h3>D. Peran Gaia RUWE sebagai Indikator Biner Dekat</h3></summary>
  <p><strong>Catatan:</strong> Memakai indikator kualitas kecocokan astrometri Gaia untuk mendeteksi bintang ganda tak teresolusi yang terikat secara fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan nilai Renormalised Unit Weight Error (RUWE) dari Gaia DR3 sebagai bukti awal keberadaan pendamping sub-detik busur.</p>
  <h4>Poin bahasan</h4><p>Makna statistik RUWE ≈ 1,0 untuk bintang tunggal sehat, ambang peringatan RUWE > 1,4 bagi potensi biner astrometri/spektroskopi (Stassun & Torres, 2021), serta keterkaitan dengan prioritas pengamatan speckle SG3.</p>
  <h4>Definisi &amp; notasi</h4><p>RUWE (Renormalised Unit Weight Error), χ²_red terkalibrasi astrometri Gaia, dan astrometric wobble.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur saring cepat: tarik nilai RUWE dari Gaia DR3 → bila RUWE > 1,4, tandai target sebagai prioritas tinggi observasi SG3 dan periksa apakah terdapat deviasi RV atau dilusi warna fotometri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bintang kerdil G berjarak 50 pc dengan RUWE = 3,2 (> 1,4) mengindikasikan pendamping bintang tak teresolusi pada pemisahan s ≈ 0,1″ (setara ≈5 AU pada jarak 50 pc); jika pendamping tersebut memiliki Δm = 1,0 mag (F_2/F_1 ≈ 0,40), maka dilusi fluks akan memperbesar radius planet pada bintang primer sebesar √1,40 ≈ 1,18× (+18%). Latihan: jelaskan mengapa bintang muda atau sangat terang dapat menghasilkan RUWE tinggi palsu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan solusi orbit astrometri non-single-star Gaia DR3 secara matematis.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kombinasi seleksi target Bab 2 dan pengurangan ketidakpastian prior di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan RUWE tinggi hanya karena spektrum SG2 tunggal diambil pada satu malam.</p>
  </details>

  <details>
  <summary><h3>E. Integrasi Berkas SG3 ke Arsip ExoFOP dan Publikasi</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan penyajian data pencitraan resolusi tinggi agar mudah diverifikasi ulang oleh penelaah sejawat dan kode validasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memeriksa kelengkapan berkas unggahan SG3 (kurva kontras .tbl/.csv, citra pratinjau FITS/PNG, dan metadata filter/teleskop).</p>
  <h4>Poin bahasan</h4><p>Format tabel dua kolom (separasi dalam arcsec, Δm 5σ) yang diterima langsung oleh TRICERATOPS, pencatatan tanggal pengamatan dan FWHM, serta konvensi kredit pengamat SG3 dalam kebijakan publikasi TFOP.</p>
  <h4>Definisi &amp; notasi</h4><p>File format contrast curve (.tbl/.csv), PSF inset, dan position angle (PA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengemasan: pastikan berkas kontras mencakup kolom separasi monoton naik tanpa NaN → sertakan filter efektif (mis. 562 nm/832 nm/Brγ) → unggah langsung ke tab 'Imaging' ExoFOP-TESS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kurva kontras Alopeke 832 nm dari Gemini-North yang diunggah ke ExoFOP dapat langsung dibaca oleh modul TRICERATOPS untuk memotong ekor probabilitas BEB/PEB secara otomatis (Giacalone et al., 2021). Latihan: sebutkan 4 metadata wajib pada header berkas kontras SG3.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemrosesan astrometri biner visual multi-tahun.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data observasi mentah SG3 langsung ke komputasi validasi statistik di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengunggah gambar PNG kurva kontras tanpa tabel angka mentah sehingga peneliti lain terpaksa mendigitalisasi grafik secara manual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Validasi Statistik Bayesian dengan VESPA dan TRICERATOPS</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah bagaimana seluruh bukti observasi dari Bab 3–7 digabung secara matematis untuk menghitung peluang positif palsu tanpa wajib menunggu massa RV.</p>
  <details>
  <summary><h3>A. Prinsip Validasi Statistik versus Konfirmasi Massa</h3></summary>
  <p><strong>Catatan:</strong> Membedakan status planet tervalidasi secara probabilistik (validated) dari planet terkonfirmasi secara dinamis (confirmed).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan kapan validasi statistik diperlukan (misalnya planet kecil R_p ≈ 1 R_⊕ di zona layak huni dengan K_RV < 0,5 m/s) serta keterbatasan dasarnya.</p>
  <h4>Poin bahasan</h4><p>Teorema Bayes untuk membandingkan hipotesis planet terhadap himpunan hipotesis FP, tradisi validasi Kepler (Morton, 2012/2015, VESPA), dan alasan TESS mengandalkan TRICERATOPS (Giacalone et al., 2021, AJ 161, 24).</p>
  <h4>Definisi &amp; notasi</h4><p>P(H_i | D) = P(D | H_i) P(H_i) / Σ_j P(D | H_j) P(H_j), FPP (False Positive Probability), dan prior populasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi konsep: bandingkan bukti dinamis (pengukuran massa RV/TTV > 3σ) versus bukti probabilistik (FPP < 0,015 dan NFPP < 0,001). Nyatakan status secara jujur di abstrak makalah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: TOI-700 d beradius ~1,14 R_⊕ dengan sinyal RV yang sangat kecil (<0,5 m/s) divalidasi secara statistik terlebih dulu oleh Gilbert et al. (2020) sambil menunggu tindak lanjut RV ekstrem masa depan. Latihan: sebutkan dua risiko bila validasi statistik dipakai tanpa data pencitraan SG3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian teoretis inferensi Bayesian non-parametrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan utama dari seluruh data TFOP (Bab 5–7) menuju penentuan status kandidat sebelum kampanye RV Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyebut planet hasil validasi statistik sebagai '100% pasti memiliki massa planet terukur' dalam laporan teknis.</p>
  </details>

  <details>
  <summary><h3>B. Warisan VESPA dan Transisi ke Era TESS</h3></summary>
  <p><strong>Catatan:</strong> Mengulas cara kerja VESPA dari era Kepler serta alasan teknis munculnya alat khusus TESS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan kemampuan dan keterbatasan VESPA (Morton, 2015) dibandingkan TRICERATOPS pada piksel lebar TESS.</p>
  <h4>Poin bahasan</h4><p>Struktur model VESPA (EB, BEB, HEB, planet), ketergantungan pada simulasi bintang latar TRILEGAL, kelemahan VESPA terhadap bintang tetangga teresolusi (nearby stars) dalam apertur besar TESS, serta rekomendasi komunitas (VaTEST III, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>VESPA (Validation of Exoplanet Signals using a Probabilistic Algorithm), TRILEGAL (simulasi populasi bintang galaksi), dan FPP_Kepler < 0,01.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbandingan arsitektur: periksa apakah perangkat lunak secara eksplisit menghitung skenario bintang tetangga Gaia (NFPP) → verifikasi ketersediaan pemeliharaan aktif repositori → pilih TRICERATOPS untuk kandidat TESS baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: studi VaTEST III (2024, PASA) menegaskan penggunaan paket TRICERATOPS yang aktif dipelihara daripada VESPA untuk memvalidasi delapan kandidat super-Bumi TESS termasuk TOI-238 b dan TOI-771 b. Latihan: identifikasi skenario mana yang paling sering gagal dimodelkan VESPA pada TESS.</p>
  <h4>Batas Cakupan</h4><p>Tidak membedah kode sumber Fortran/C pada modul isochrones lama milik VESPA.</p>
  <h4>Keterkaitan</h4><p>Memberikan konteks historis bagi pemilihan standar validasi TRICERATOPS di Subbab 8C–8E.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan VESPA versi usang tanpa memodelkan dilusi dari bintang tetangga berjarak 10″–40″ di dalam piksel TESS.</p>
  </details>

  <details>
  <summary><h3>C. Arsitektur TRICERATOPS: 18 Skenario dan Ambang FPP/NFPP</h3></summary>
  <p><strong>Catatan:</strong> Membedah daftar skenario astrofisika, prior populasi, dan ambang batas numerik resmi validasi TESS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan keluaran probabilitas relatif tiap skenario dalam TRICERATOPS serta menerapkan ambang FPP < 0,015 dan NFPP < 0,001.</p>
  <h4>Poin bahasan</h4><p>Kelompok skenario pada bintang target (TP, EB, EB×2P, PTP, PEB, PEB×2P, STP, SEB, SEB×2P, DTP, DEB, DEB×2P, BTP, BEB, BEB×2P) dan skenario tetangga (NTP, NEB, NEB×2P); penggunaan Gaia DR3 menggantikan/melengkapi TRILEGAL (Giacalone et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>FPP = 1 − (P_TP + P_PTP + P_DTP), NFPP = P_NTP + P_NEB + P_NEB×2P, serta ambang resmi validasi: FPP < 0,015 (1,5%) dan NFPP < 0,001 (0,1%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur eksekusi logis: muat target TIC dan apertur TESS aktual → hitung probabilitas awal dari kurva cahaya fase-terlipat → masukkan kurva kontras SG3 → ulangi kalkulasi N = 20 kali guna memperoleh mean dan deviasi standar (σ_FPP).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kandidat TIC 402710280.01 memperoleh FPP = 0,12 ± 0,01 dan NFPP = 0,015 ± 0,001 sehingga ditolak untuk klaim planet tervalidasi karena melampaui batas NFPP 0,001 (harus diselesaikan lewat fotometri darat teresolusi). Latihan: klasifikasikan kandidat dengan FPP = 0,008 ± 0,003 dan NFPP = 0,0002.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan sintaks baris demi baris instalasi lingkungan Python Jupyter.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan keluaran apertur Bab 2, kurva SG1 Bab 5, dan kontras SG3 Bab 7 ke dalam satu angka keputusan.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan TRICERATOPS hanya satu kali (single run) tanpa mengambil rata-rata & galat Monte Carlo dari banyak iterasi.</p>
  </details>

  <details>
  <summary><h3>D. TRICERATOPS+ dan Kekuatan Fotometri Multicolor</h3></summary>
  <p><strong>Catatan:</strong> Mengulas pemutakhiran modern kerangka validasi statistik melalui penggabungan kurva cahaya darat multi-filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana penambahan fotometri pita J/g'/i'/z' memangkas degenerasi skenario PEB/BEB dalam perhitungan FPP.</p>
  <h4>Poin bahasan</h4><p>Kerangka TRICERATOPS+ (Agustus 2025): integrasi simultan kurva cahaya TESS dengan kurva darat pita J (Palomar Hale 200-inci) atau LCOGT; demonstrasi validasi TOI-1346 b/c, TOI-2719 b, TOI-4155 b, TOI-6000 b, dan TOI-6324 b.</p>
  <h4>Definisi &amp; notasi</h4><p>L_band (likelihood per pita filter), Δχ²_chrom, dan penurunan FPP pasca-integrasi multiwavelength.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembaruan: hitung FPP dasar dari data TESS + SG3 → tambahkan kurva darat terkalibrasi filter J/g'/z' → evaluasi penurunan relatif FPP dan konfirmasi konsistensi radius lintas filter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kandidat yang memiliki FPP dasar = 0,08 akibat kemungkinan PEB merah dapat turun di bawah FPP < 0,015 setelah kurva pita J menunjukkan kedalaman yang cocok dengan bintang primer akromatik. Latihan: sebutkan dua keuntungan TRICERATOPS+ dibanding hanya menambah satu malam TESS lagi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengembangan kode sumber cabang pengembangan TRICERATOPS+.</p>
  <h4>Keterkaitan</h4><p>Mengikat langsung materi uji kromatisitas SG1 (Bab 5D) ke dalam keputusan validasi mutakhir.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kurva cahaya darat dengan kalibrasi detrending buruk ke dalam TRICERATOPS+, sehingga justru menghasilkan bias kedalaman palsu.</p>
  </details>

  <details>
  <summary><h3>E. Kasus Gagal Validasi, Deteksi Anomali, dan Jebakan Prior</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi situasi ketika hasil FPP rendah palsu harus ditolak oleh pertimbangan fisik astronom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali keterbatasan asumsi prior TRICERATOPS pada bintang raksasa, bintang muda, planet berperiode sangat panjang, atau sistem tanpa data SG3.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan FPP terhadap asumsi laju kemunculan planet (occurrence rate) dan fraksi biner bintang; bahaya memvalidasi kandidat beradius >8 R_⊕ tanpa RV karena tumpang tindih ukuran katai coklat & M dwarf; daftar audit sebelum mengklaim 'Validated'.</p>
  <h4>Definisi &amp; notasi</h4><p>Prior occurrence rate (f_p), degenerasi massa-radius raksasa (0,8–2 R_Jup), dan flag peringatan validasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan kritis: (1) Apakah R_p > 8 R_⊕? Jika ya, wajib konfirmasi massa RV; (2) Apakah kurva kontras SG3 sudah masuk? (3) Apakah seluruh tetangga dalam NFPP sudah diperiksa SG1? (4) Apakah transit berbentuk V ekstrem?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: objek beradius 1,2 R_Jup bisa berupa hot Jupiter (1 M_Jup), katai coklat (40 M_Jup), atau bintang M8V (90 M_Jup) — ketiganya menghasilkan kedalaman transit serupa sehingga validasi statistik fotometri saja tidak memadai. Latihan: rancang daftar alasan penolakan klaim validasi pada kandidat R_p = 1,1 R_Jup tanpa RV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode machine learning alternatif (mis. ExoMiner/AstroNet).</p>
  <h4>Keterkaitan</h4><p>Sumber: Morton (2015, ascl:1503.011); Giacalone et al. (2021, AJ 161, 24); Giacalone et al. (2025). Menjadi pengaman ilmiah sebelum masuk ke pengukuran massa dinamis SG4 pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap FPP = 0,001 secara otomatis menghilangkan kebutuhan tindak lanjut RV bila tujuan makalah adalah menentukan komposisi interior planet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Peran TFOP SG4 — Kampanye Kecepatan Radial Presisi Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan strategi observasi dan analisis data spektroskopi ultra-stabil oleh Subgroup 4 untuk mengonfirmasi sifat keplanetan melalui pengukuran massa langsung.</p>
  <details>
  <summary><h3>A. Perkiraan Amplitudo RV dan Kelayakan Deteksi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung besar goyangan gravitasi bintang yang diharapkan guna merancang alokasi malam teleskop secara realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung amplitudo setengah kecepatan radial K untuk kandidat planet berperiodisitas dan radius diketahui.</p>
  <h4>Poin bahasan</h4><p>Hubungan massa-radius empiris (mis. Chen & Kipping 2017) untuk estimasi awal M_p, rumus amplitudo RV Keplerian, serta seleksi instrumen (HARPS, ESPRESSO, HIRES, CARMENES, SPIRou, MAROON-X) berdasarkan nilai K.</p>
  <h4>Definisi &amp; notasi</h4><p>K (amplitudo setengah RV dalam m/s), P (hari), M_* (M_⊙), M_p (M_⊕ atau M_Jup), e (eksentrisitas), dan i (inklinasi ≈ 90° untuk planet transit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus standar planet transit (sin i ≈ 1): K ≈ 28,43 m/s × (P/1 yr)^(−1/3) × (M_p sin i / M_Jup) × (M_*/M_⊙)^(−2/3) × (1 − e²)^(−1/2). Hitung jumlah pengukuran N ≈ 2 × (3 σ_eff / K)² untuk deteksi 3σ awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: super-Bumi 5 M_⊕ pada P = 11 hari mengorbit bintang M4V (0,25 M_⊙) menghasilkan K ≈ 3,6 m/s (jauh lebih besar dibanding sekitar bintang Matahari ≈1,4 m/s), sangat terjangkau bagi SPIRou. Latihan: hitung K untuk planet 1,5 M_⊕ pada orbit 20 hari di bintang 0,5 M_⊙.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan mekanika dua benda orbit Keplerian dari hukum Newton (ranah Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan hasil parameter radius dan bintang (Bab 6 & 8) menjadi rencana observasi SG4 yang terukur.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan massa perkiraan tunggal dari hubungan M-R tanpa menyiapkan skenario kontingensi bila planet ternyata berinti besi padat atau beratmosfer ringan.</p>
  </details>

  <details>
  <summary><h3>B. Strategi Penjadwalan Epok dan Penghindaran Alias</h3></summary>
  <p><strong>Catatan:</strong> Merancang waktu pengambilan spektrum agar fase orbit terliput merata dan terhindar dari artefak periode rotasi bintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun strategi sampling RV untuk planet berperiode pendek maupun sedang sambil mengendalikan efek jendela observasi harian/bulanan.</p>
  <h4>Poin bahasan</h4><p>Distribusi fase seragam di antara φ = 0–1 (fokus kuat di kuadratur 0,25 dan 0,75), risiko aliasing 1 hari (sidereal day) dari pengamatan lokasi tunggal, serta pengamatan tinggi-kadens untuk memetakan aktivitas bintang bersamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Window function, alias periode f_alias = |f_true ± 1/P_sample|, baseline T_base, dan cakupan fase orbital.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur jadwal: prioritaskan minimal 3×P durasi baseline untuk memisahkan tren jangka panjang (planet luar/drift) → pecah jam observasi ke luar jendela waktu tetap tiap malam → pastikan jarak waktu minimum menembus skala waktu korelasi bintik τ_spot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengamatan RV setiap tepat pukul 23:00 malam untuk bintang yang memiliki planet P = 1,05 hari dapat menciptakan alias periode palsu di ≈21 hari. Latihan: rancang pola sampling 15 epok dalam 40 hari untuk planet P = 7,2 hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak penjadwalan antrean robotik teleskop.</p>
  <h4>Keterkaitan</h4><p>Sumber: MIT TFOP Working Group (tess.mit.edu/followup/, 2026); Cadieux et al. (2022, AJ 164, 96). Menghubungkan kualitas waktu transit SG1/SG5 (Bab 5 & 10) sebagai pengikat kuat fase orbit dalam model RV.</p>
  <h4>Kesalahan umum</h4><p>Mengambil 10 eksposur berturut-turut dalam satu minggu yang sama sehingga tren bintik bintang berotasi 20 hari tampak seperti sinyal linear palsu.</p>
  </details>

  <details>
  <summary><h3>C. Pemisahan Sinyal Planet dari Aktivitas Bintang (GP & Jitter)</h3></summary>
  <p><strong>Catatan:</strong> Menangani tantangan terbesar pengukuran RV presisi sub-m/s hingga beberapa m/s akibat fotosfer bintang yang tidak diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan konsep Gaussian Process (GP) quasi-periodic dan parameter jitter instrumental/bintang saat mengekstrak K_RV.</p>
  <h4>Poin bahasan</h4><p>Efek bintik dingin dan penindasan konveksi pada RV; indikator aktivitas (BIS, FWHM, Hα, S-index, chromatic RV); serta pemodelan derau berkorelasi waktu dengan kernel Gaussian Process quasi-periodic (seperti pada kasus TOI-1452 b).</p>
  <h4>Definisi &amp; notasi</h4><p>σ_jit (jitter tambahan kuadratur), kernel GP quasi-periodic k(Δt) = A² exp[−Δt²/(2 l²) − sin²(π Δt / P_rot)/(2 Γ²)], BIS (bisector inverse slope).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemodelan: periksa korelasi periodogram RV terhadap BIS/FWHM/Hα → jika ada puncak kuat di P_rot atau harmoniknya (P_rot/2), latih model GP simultan pada RV dan indikator aktivitas → bandingkan ΔBIC / Δln Z terhadap model Keplerian murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bintang M4V aktif, amplitudo aktivitas bintang sering kali 3–10 m/s, sehingga pemisahan dengan GP quasi-periodic wajib dipakai guna menyelamatkan sinyal planet K ≈ 3,6 m/s (Cadieux et al., 2022). Latihan: sebutkan perbedaan antara planet sejati dan sinyal aktivitas bintik jika diamati di optik versus inframerah dekat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membedah aljabar linear inversi matriks kovarians O(N³) pada Gaussian Process.</p>
  <h4>Keterkaitan</h4><p>Kritis bagi ketepatan penentuan massa dan densitas pada Bab 11 dan studi kasus TOI-1452 b di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai K_RV dari kecocokan Keplerian polos pada bintang muda tanpa menambahkan jitter atau model aktivitas sehingga galat massa diremehkan drastis.</p>
  </details>

  <details>
  <summary><h3>D. Analisis Batas Atas Massa dan Skenario Non-Deteksi</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus ilmiah yang sah ketika RV belum sanggup mendeteksi sinyal planet kecil di atas ambang 3σ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung dan melaporkan batas atas massa 3σ (upper limit) secara jujur untuk memvalidasi sifat planet (bukan bintang/katai coklat).</p>
  <h4>Poin bahasan</h4><p>Peran batas atas massa (<10–50 M_⊕ atau <1–3 M_Jup) dalam menggugurkan skenario katai coklat/EB; cara menghitung persentil ke-99,7 dari posterior MCMC amplitudo K; serta pembedaan antara konfirmasi penuh dan validasi berbatas atas.</p>
  <h4>Definisi &amp; notasi</h4><p>M_p,99.7% (batas atas massa 3σ), K_max, dan posterior distribution sampling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pelaporan: jika rasio K / σ_K < 3, jangan klaim deteksi massa signifikan. Ekstrak persentil ke-99,7 atau ke-95 distribusi posterior M_p dengan P dan T_0 terikat kuat pada ephemeris transit, lalu laporkan sebagai M_p < X M_⊕ (3σ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk kandidat 1,5 R_⊕ dengan hasil RV K = 0,8 ± 0,7 m/s, batas atas 3σ sebesar M_p < 9,2 M_⊕ sudah cukup membuktikan objek bukan bintang atau katai coklat meski komposisi interior belum terbatasi ketat. Latihan: mengapa mengikat P dan T_0 pada data transit membuat batas atas RV jauh lebih ketat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik injeksi-pemulihan sintetis untuk survei batas kelengkapan bintang non-transit.</p>
  <h4>Keterkaitan</h4><p>Sumber: MIT TFOP Working Group (tess.mit.edu/followup/, 2026); Cadieux et al. (2022, AJ 164, 96). Melengkapi pemahaman publikasi jujur di Bab 17 dan transisi status di NASA Exoplanet Archive Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim 'deteksi massa 1,2σ' sebagai konfirmasi densitas batuan atau air secara spekulatif.</p>
  </details>

  <details>
  <summary><h3>E. Koordinasi Multi-Tim SG4 dan Kebijakan Tidak Duplikasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme tata kelola berbagi target agar dua tim spektrograf tidak membuang waktu mengamati bintang yang sama tanpa komunikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memahami sistem penandaan kepemimpinan target SG4 di ExoFOP-TESS serta etika penggabungan dataset RV lintas instrumen.</p>
  <h4>Poin bahasan</h4><p>Koordinasi pimpinan SG4 (tess.mit.edu/followup/), klaim/status kolaboratif di ExoFOP, keuntungan menggabungkan data dari beberapa instrumen (mis. HARPS + ESPRESSO + HIRES) dengan parameter offset γ_inst dan jitter terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>γ_inst (titik nol kecepatan radial per instrumen), σ_jit,inst, dan kolaborasi antar-tim RV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penggabungan multi-instrumen: tetapkan parameter kecepatan sistemik γ_i dan jitter σ_jit,i yang independen bagi tiap spektrograf → pastikan koreksi barisentrik memakai standar waktu yang seragam (BJD_TDB).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggabungkan RV dari HARPS dan MAROON-X pada satu bintang dapat menggandakan presisi massa sekaligus membantu mendeteksi pergeseran jangka panjang (planet luar masif) dengan dua offset γ terpisah. Latihan: mengapa nilai γ berbeda antar spektrograf meskipun mengamati bintang yang sama?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan perjanjian hukum antar-konsorsium universitas internasional.</p>
  <h4>Keterkaitan</h4><p>Sumber: MIT TFOP Working Group (tess.mit.edu/followup/, 2026); Cadieux et al. (2022, AJ 164, 96). Berhubungan erat dengan etika kepenulisan dan kredit data pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan angka RV mentah dari dua makalah berbeda ke satu kurva fase tanpa menyertakan parameter offset kecepatan nol masing-masing instrumen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Peran TFOP SG5 — Fotometri Ruang Angkasa dan Pembaruan Ephemeris</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas peran teleskop ruang angkasa pendukung (CHEOPS, Spitzer historis, HST, JWST) dalam mengamankan waktu transit dan meningkatkan ketepatan radius planet.</p>
  <details>
  <summary><h3>A. Mengapa Teleskop Ruang Angkasa Dibutuhkan Pasca-TESS</h3></summary>
  <p><strong>Catatan:</strong> Memahami keterbatasan fotometri darat dan TESS yang hanya dapat diatasi oleh pengamatan ruang angkasa berpresisi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi skenario kandidat TESS mana yang memerlukan dukungan Subgroup 5 (CHEOPS, HST, JWST).</p>
  <h4>Poin bahasan</h4><p>Bebas dari kilauan atmosfer (scintillation noise), pemecahan masalah transit dangkal (<500 ppm) yang tak terjangkau teleskop darat 1 m, serta penyelamatan target prioritas tinggi dari hilangnya ephemeris.</p>
  <h4>Definisi &amp; notasi</h4><p>Scintillation noise, presisi ppm (parts per million), ephemeris maintenance, dan transit recovery.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi SG5: periksa apakah δ < 500 ppm (sulit bagi SG1) atau σ_T mendatang > 30 menit menjelang jendela pengamatan JWST → ajukan pemulihan/pembaruan ephemeris ke CHEOPS atau HST.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: transit TOI-700 d hanya sedalam ≈380–400 ppm dan berdurasi 3,3 jam; verifikasi konfirmasi akhir dilakukan dengan fotometri inframerah Spitzer IRAC Channel 2 (4,5 μm) sebelum pengamatan lanjutan. Latihan: mengapa pengamatan inframerah Spitzer sangat efektif menyingkirkan PEB dingin?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas prosedur pengajuan waktu kompetisi (DDT/GO) JWST secara administratif.</p>
  <h4>Keterkaitan</h4><p>Sumber: NASA HEASARC TFOP (heasarc.gsfc.nasa.gov/docs/tess/tfop.html); Gilbert et al. (2020, AJ 160, 116). Melengkapi keterbatasan jendela transit SG1 (Bab 5) dan menyiapkan jadwal presisi JWST (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menganggap data TESS dua sektor saja selalu cukup akurat untuk memprediksi jendela transit 5 tahun kemudian dengan galat di bawah 10 menit.</p>
  </details>

  <details>
  <summary><h3>B. CHEOPS: Pemulihan Periode Planet Tunggal dan Pemetaan Radius</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sinergi misi ESA CHEOPS sebagai pemburu presisi target terang yang ditemukan TESS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang logika observasi tertarget (targeted transit follow-up) memakai CHEOPS untuk mempersempit radius planet dan memecahkan period ambiguity.</p>
  <h4>Poin bahasan</h4><p>Kapasitas fotometri presisi ultra-tinggi CHEOPS (~10–20 ppm pada bintang terang), strategi pencarian period aliases dari kandidat transit tunggal/ganda TESS, serta perbaikan parameter dampak b dan inklinasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Period alias (P/2, P/3, P_max), targeted photometry, dan SAA (South Atlantic Anomaly) gap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemecahan ambiguitas: urutkan periode harmonik yang konsisten dengan dua transit terpisah jauh → jadwalkan pengamatan jendela pendek CHEOPS pada hipotesis P terkuat → bila transit nihil, coret alias tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika TESS menangkap dua transit terpisah 360 hari akibat celah sektor, CHEOPS cukup mengamati jendela 6 jam pada dugaan P = 180 atau 120 hari untuk menyingkirkan/mengonfirmasi periode sejati. Latihan: hitung rasio pengurangan galat radius bila presisi kedalaman naik 4×.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi teleskop Ritchey-Chrétien 32 cm CHEOPS.</p>
  <h4>Keterkaitan</h4><p>Sumber: NASA HEASARC TFOP (heasarc.gsfc.nasa.gov/docs/tess/tfop.html); Gilbert et al. (2020, AJ 160, 116). Menjembatani antara penemuan transit tunggal citizen science (Bab 14–15) dan pemodelan presisi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan celah observasi reguler akibat lintasan orbit rendah Bumi CHEOPS melewati South Atlantic Anomaly atau okultasi Bumi.</p>
  </details>

  <details>
  <summary><h3>C. Peran Historis Spitzer dalam Konfirmasi Kandidat Awal TESS</h3></summary>
  <p><strong>Catatan:</strong> Merekam kontribusi krusial teleskop inframerah Spitzer (beroperasi hingga Januari 2020) dalam menvalidasi planet awal TESS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana kedalaman transit akromatik di 4,5 μm (Spitzer IRAC) membedakan planet kecil dari skenario positif palsu merah.</p>
  <h4>Poin bahasan</h4><p>Penggunaan pita 3,6 μm dan 4,5 μm di mana kontaminan bintang M sangat terang dibandingkan di pita optik; minimnya efek limb darkening inframerah; dan studi kasus konfirmasi TOI-700 d oleh Rodriguez et al. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>IRAC 4,5 μm, kontras warna TESS vs Spitzer, dan limb darkening inframerah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi perbandingan: bandingkan rasio radius (R_p/R_*)_TESS versus (R_p/R_*)_4.5μm → jika kedua pita sepakat dalam 1–2σ, skenario pendamping dingin yang sangat merah langsung terpangkas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika transit disebabkan oleh biner gerhana latar belakang bertipe M5V yang tercampur bintang G2V, kedalaman di 4,5 μm akan melonjak jauh lebih besar daripada pita TESS karena bintang M5V jauh lebih terang relatif di inframerah. Latihan: mengapa data arsip Spitzer tetap bernilai dalam studi TTV saat ini?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme pemetaan piksel sensitivitas (pixel-level decorrelation) Spitzer.</p>
  <h4>Keterkaitan</h4><p>Menjadi latar belakang teknis penting bagi studi kasus TOI-700 di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan seolah-olah Spitzer masih dapat dijadwalkan untuk observasi baru pasca-pensiun Januari 2020.</p>
  </details>

  <details>
  <summary><h3>D. Kontribusi Astrometri/Fotometri Tak Terpublikasi Gaia di SG5</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan data resolusi tinggi Gaia yang dibagikan kepada tim TESS untuk memantau bintang tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mekanisme kolaborasi TESS–Gaia (dimulai 2021) dalam menyaring biner gerhana dekat melalui resolusi sudut Gaia yang jauh lebih tajam.</p>
  <h4>Poin bahasan</h4><p>Berbagi informasi fotometri epok Gaia belum terpublikasi untuk TOI dan tetangganya (tess.mit.edu/followup/), identifikasi variabilitas pada bintang yang menyatu dalam piksel TESS, serta pelacakan TTV lintas-tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi Gaia (~0,1″–0,2″), epoch photometry, dan deteksi variabilitas tetangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi: cocokkan daftar kandidat PC dengan laporan silang TESS-Gaia → tandai kandidat yang tetangga sub-detik busurnya menunjukkan penurunan fluks terdeteksi Gaia sebagai NEB/BEB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sepasang bintang terpisah 0,4″ yang tidak terpisahkan oleh SG1 berbatas seeing 2″ tetap dapat diuji keutuhan fluksnya secara terpisah melalui fotometri resolusi tinggi Gaia. Latihan: sebutkan perbedaan peran Gaia di Bab 7D (RUWE) versus Bab 10D.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol kerahasiaan data internal ESA DPAC sebelum rilis DR4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data astrometri Bab 2/7 dengan arsip pembaruan ephemeris jangka panjang di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap data Gaia DR3 publik saat ini sudah berisi seluruh deret waktu fotometri setiap bintang redup di langit.</p>
  </details>

  <details>
  <summary><h3>E. Pemeliharaan Ephemeris Jangka Panjang dan TTV</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi deviasi waktu transit (Transit Timing Variations) dan mencegah target menghilang sebelum era spektroskopi atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca diagram O−C (Observed minus Calculated) untuk membedakan drift linier (perbaikan periode) dari modulasi periodik (TTV planet pengganggu).</p>
  <h4>Poin bahasan</h4><p>Konstruksi grafik O−C dari gabungan data TESS + SG1 + SG5; identifikasi ketidakpastian kumulatif yang membuat jadwal JWST meleset; serta sinyal interaksi gravitasi antar-planet dalam sistem kompak.</p>
  <h4>Definisi &amp; notasi</h4><p>O−C = T_obs − (T_0 + N × P), drift linier (ΔP), dan amplitudo TTV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis O−C: cocokkan garis lurus pada diagram O−C terhadap N → jika kemiringan ≠ 0, perbarui T_0 dan P → jika terdapat lengkungan sinusoidal signifikan >3σ, modelkan interaksi gravitasi N-benda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: galat periode kecil sebesar 10 detik per orbit akan menumpuk menjadi selisih waktu 25 menit setelah 150 orbit (~1–2 tahun), cukup untuk menggeser ingress keluar dari jendela eksposur JWST. Latihan: tafsirkan diagram O−C berbentuk parabola halus.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan perturbasi resonansi gerak rata-rata (milik Buku 20 dan 23).</p>
  <h4>Keterkaitan</h4><p>Sumber: NASA HEASARC TFOP (heasarc.gsfc.nasa.gov/docs/tess/tfop.html); Gilbert et al. (2020, AJ 160, 116). Menutup rantai data fotometri sebelum seluruh dataset digabung dalam pemodelan bintang-planet di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai T_0 tunggal dari sektor pertama tanpa memperhitungkan data tahun-tahun berikutnya saat merencanakan observasi lanjutan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Karakterisasi Awal Bintang Inang dan Parameter Planet</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik pemodelan gabungan (joint fitting) untuk menurunkan ukuran, massa, densitas, insolasi, dan petunjuk awal struktur dalam planet dari seluruh data Bab 2–10.</p>
  <details>
  <summary><h3>A. Pemodelan SED dan Isokron Evolusi Bintang</h3></summary>
  <p><strong>Catatan:</strong> Menentukan radius, massa, dan usia bintang secara konsisten melalui gabungan fotometri multi-pita, paralaks Gaia, dan spektrum SG2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merangkum alur kerja penentuan parameter bintang menggunakan Spectral Energy Distribution (SED) dan grid isokron (MIST/PARSEC).</p>
  <h4>Poin bahasan</h4><p>Penggunaan fotometri UV hingga inframerah tengah (GALEX, Gaia, 2MASS, WISE), kendala jarak presisi Gaia DR3, penentuan ekstingsi antar-bintang A_V, serta perkiraan usia sistem (penting untuk evolusi planet).</p>
  <h4>Definisi &amp; notasi</h4><p>SED (Spectral Energy Distribution), A_V (ekstingsi visual), M_* (M_⊙), R_* (R_⊙), ρ_* (g/cm³), dan lantai galat sistematis (error floor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis (mis. ARIADNE / EXOFASTv2): pasang spektrum atmosfer teoretis pada fotometri SED dengan batas prior T_eff dan [Fe/H] dari SG2 serta ϖ dari Gaia → turunkan R_* → cocokkan dengan isokron MIST untuk M_* dan usia → terapkan lantai galat minimum ~2–4% untuk R_* dan ~4–5% untuk M_* (Tayar et al., 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meskipun kecocokan internal MCMC memberi galat R_* hanya 0,5%, komunitas exoplanet mewajibkan lantai galat sistematis ~2–4% agar perbedaan antar-model bintang terakomodasi secara jujur. Latihan: hitung galat densitas planet jika R_* memiliki galat 4% dan M_p 10%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membedah fisika fusi inti bintang dan pencampuran konvektif internal dalam model isokron.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi skala fisik seluruh parameter planet pada Subbab 11B–11E.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan radius planet hingga empat angka di belakang koma (mis. 1,6723 R_⊕) padahal ketidakpastian bintang induknya sendiri sebesar 4%.</p>
  </details>

  <details>
  <summary><h3>B. Pemodelan Gabungan (Joint Fit) Transit dan Kecepatan Radial</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh kurva cahaya (TESS, SG1, SG5) dan deret RV (SG4) dalam satu optimasi Bayesian yang saling mengikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang vektor parameter bersama dan menjelaskan keuntungan statistik penggabungan simultan dibandingkan pencocokan terpisah.</p>
  <h4>Poin bahasan</h4><p>Perangkat lunak standar komunitas (EXOFASTv2, juliet, pyaneti, allesfitter); konsistensi densitas bintang ρ_* antara keluaran isokron dan parameter transit (a/R_*, P); serta pengambilan sampel posterior MCMC/Nested Sampling.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter bersama: {P, T_0, R_p/R_*, b, a/R_*, √e cos ω, √e sin ω, K, γ_i, σ_jit,i, u_1, u_2}; nilai bukti log Z (Nested Sampling).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur joint fit: jalankan uji konvergensi rantai Gelman-Rubin (R̂ < 1,01) dan pastikan ukuran sampel efektif ESS > 1000 → bandingkan model sirkular (e=0) versus eksentrik menggunakan Δln Z > 5 sebagai ambang kompleksitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memaksa e = 0 untuk planet berperiode sangat pendek yang sudah ter-sirkularisasi pasang surut sering kali menghasilkan parameter densitas yang lebih presisi dibanding membiarkan dua parameter tambahan bebas pada data RV minim. Latihan: mengapa parameterisasi (√e cos ω, √e sin ω) lebih disukai daripada (e, ω) dalam MCMC?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma matematis sampler emcee atau dynesty.</p>
  <h4>Keterkaitan</h4><p>Sumber: Cadieux et al. (2022, AJ 164, 96); Gilbert et al. (2020, AJ 160, 116). Menyatukan semua data yang telah dikumpulkan pada Bab 5–10 ke dalam satu tabel parameter final makalah.</p>
  <h4>Kesalahan umum</h4><p>Mencocokkan kurva cahaya secara terpisah untuk mengambil nilai P dan T_0 tanpa menyebarkan ketidakpastiannya ke model RV.</p>
  </details>

  <details>
  <summary><h3>C. Densitas Rata-Rata Planet dan Interpretasi Komposisi Awal</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan massa dan radius terukur menjadi hipotesis struktur dalam (batuan, kaya air, atau selubung gas H/He).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung densitas curah ρ_p dalam satuan SI/CGS dan memetakannya terhadap kurva teoretis komposisi massa-radius (Zeng et al., 2019).</p>
  <h4>Poin bahasan</h4><p>Perhitungan ρ_p, perbandingan terhadap densitas Bumi (5,51 g/cm³), Neptunus (1,64 g/cm³), dan Jupiter (1,33 g/cm³); degenerasi komposisi pada wilayah sub-Neptunus (batuan+H/He vs dunia air 50% H₂O).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_p = M_p / (4/3 π R_p³) dalam kg/m³ atau g/cm³; fraksi massa inti besi (CMF); dan fraksi massa selubung volatil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus praktis dalam satuan Bumi: ρ_p / ρ_⊕ = (M_p/M_⊕) / (R_p/R_⊕)³. Propagasi galat: σ_ρ/ρ = √((σ_M/M)² + (3 σ_R/R)²). Perhatikan bahwa galat radius berlipat tiga kali lipat!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk TOI-1452 b (R_p = 1,672 ± 0,071 R_⊕, M_p = 4,82 ± 1,30 M_⊕; Cadieux et al., 2022), ρ_p/ρ_⊕ = 4,82 / (1,672)³ ≈ 1,03 → ρ_p ≈ 5,6 g/cm³ (konsisten baik dengan planet batuan murni bermasa kecil maupun dunia kaya air ≈20–30% jika inti besi serupa Bumi). Latihan: hitung ρ_p untuk planet 3 M_⊕ dengan R_p = 2,0 R_⊕.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan keadaan materi terkompresi tinggi (EOS) di inti planet secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data pengukuran langsung Bab 11B dengan studi kasus karakterisasi TOI-1452 b (Bab 13) dan potensi target atmosfer JWST.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan komposisi '100% planet lautan' hanya dari satu nilai ρ_p tanpa mengakui degenerasi kuat dengan model inti batuan beratmosfer tipis H/He.</p>
  </details>

  <details>
  <summary><h3>D. Suhu Kesetimbangan, Fluks Insolasi, dan Kelayakan Zona Huni</h3></summary>
  <p><strong>Catatan:</strong> Menilai anggaran energi radiatif yang diterima planet dari bintang induknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung fluks insolasi relatif S/S_⊕ dan suhu kesetimbangan T_eq sebagai fungsi albedo Bond A_B dan efisiensi redistribusi panas.</p>
  <h4>Poin bahasan</h4><p>Definisi S/S_⊕ berdasarkan luminositas bintang dan jarak semi-mayor a; batas zona layak huni konservatif vs optimistik (Kopparapu et al., 2013/2014); serta mengapa T_eq berbeda drastis dari suhu permukaan sejati bila ada efek rumah kaca.</p>
  <h4>Definisi &amp; notasi</h4><p>S/S_⊕ = (L_*/L_⊙) / (a/AU)², A_B (albedo Bond), dan T_eq = T_eff √(R_*/(2a)) (1 − A_B)^(1/4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai S/S_⊕ dan T_eq untuk asumsi A_B = 0 (batas maksimum panas) dan A_B = 0,3 (mirip Bumi). Bandingkan hasilnya terhadap batas runaway greenhouse dan maximum greenhouse Kopparapu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: TOI-700 d menerima insolasi S ≈ 0,86 S_⊕ (sekitar 86% sinar Matahari ke Bumi), sehingga dengan A_B = 0,3 suhu kesetimbangannya ≈246 K (sekitar Bumi ~255 K) sebelum efek rumah kaca (Gilbert et al., 2020). Latihan: hitung T_eq untuk planet a = 0,04 AU di sekitar bintang T_eff = 3200 K, R_* = 0,28 R_⊙ (A_B = 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan model iklim 3D GCM atau umpan balik awan rinci (ranah Buku 22).</p>
  <h4>Keterkaitan</h4><p>Menyediakan parameter lingkungan awal untuk menilai konteks studi kasus TOI-700 (Bab 12) dan TOI-1452 b (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan suhu kesetimbangan T_eq dengan suhu permukaan planet tanpa memperhitungkan potensi efek rumah kaca atmosfer seperti di Venus.</p>
  </details>

  <details>
  <summary><h3>E. Validasi Silang dan Evaluasi Lanjutan Target</h3></summary>
  <p><strong>Catatan:</strong> Membuat ringkasan terpadu apakah sistem siap dipublikasikan sekaligus menentukan eksperimen penerus bernilai tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih jenis tindak lanjut pasca-publikasi terbaik (JWST transmisi, emisi, pengamatan RV tambahan, atau pemantauan TTV) berdasarkan nilai TSM dan parameter akhir.</p>
  <h4>Poin bahasan</h4><p>Evaluasi metrik TSM/ESM pasca-penentuan massa RV sejati (menggantikan massa empiris), identifikasi sistem multi-planet untuk studi arsitektur komparatif, serta penyusunan daftar tabel akhir untuk publikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>TSM_measured, ESM (Emission Spectroscopy Metric), dan skala tinggi atmosfer H = k_B T_eq / (μ g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: substitusi massa terukur M_p ke rumus TSM (Bab 2E) → bandingkan terhadap batas prioritas JWST (mis. TSM > 10 untuk terestrial, TSM > 90 untuk sub-Neptunus) → rekomendasikan instrumen (NIRSpec/PRISM, NIRISS/SOSS, atau MIRI).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengetahui massa aktual planet sub-Neptunus yang ternyata dua kali lebih padat dari dugaan awal memotong skala tinggi atmosfer H menjadi setengahnya, mengubah drastis jumlah transit JWST yang dibutuhkan (dari 2 menjadi 8 transit). Latihan: hitung ulang rasio perubahan H bila massa naik dari 3 menjadi 6 M_⊕ pada radius tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan simulasi spektrum PandExo secara langsung.</p>
  <h4>Keterkaitan</h4><p>Sumber: Cadieux et al. (2022, AJ 164, 96); Gilbert et al. (2020, AJ 160, 116). Menjadi jembatan evaluatif langsung menuju studi kasus nyata pada Bab 12, 13, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Merencanakan jadwal pengamatan spektroskopi JWST menggunakan perkiraan massa kasar saat galat massa masih >50%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Studi Kasus I — Validasi Planet Zona Layak Huni TOI-700 d dan e</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara utuh alur penemuan salah satu sistem unggulan TESS: mulai dari deteksi zona kontinu, koreksi parameter bintang, validasi Spitzer, hingga penemuan planet keempat TOI-700 e.</p>
  <details>
  <summary><h3>A. Bintang Induk TOI-700 di Zona Pengamatan Kontinu (CVZ)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal mengapa posisi ekliptika bintang M2.5V ini memungkinkan deteksi planet kecil berperiode hingga 37 hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghubungkan sifat astrofisika bintang TOI-700 (TIC 150428135) dan lamanya liputan sektor TESS terhadap keberhasilan penemuan empat planetnya.</p>
  <h4>Poin bahasan</h4><p>Parameter bintang (M2.5V, jarak 31,1 pc, V = 13,15 mag, tenang/rendah aktivitas sinar-X dan flare), liputan 11 sektor pada Tahun 1 (Gilbert et al., 2020) serta tambahan 10 sektor kadens 20 detik pada Tahun 3 (total 21 sektor, Gilbert et al., 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>TIC 150428135, M2.5V, d = 31,1 pc, aktivitas kromosfer tenang (L_X setara Matahari modern), dan CVZ selatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio deteksi: bandingkan jumlah siklus transit yang teramati untuk TOI-700 d (P = 37,43 hari) dalam 11 sektor (~300 hari → ≈8 transit) versus target biasa 1 sektor (27,4 hari → maksimal 1 transit).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: posisi TOI-700 di CVZ selatan memberikan 21 sektor data sehingga planet sekecil TOI-700 e (0,95 R_⊕, P = 27,8 hari) dapat terangkat di atas ambang SNR deteksi lewat penumpukan lebih dari selusin transit. Latihan: berapa total hari garis dasar jika target dipantau selama 21 sektor?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas evolusi radiasi XUV jangka panjang bintang M secara menyeluruh (materi Astrofisika Bintang).</p>
  <h4>Keterkaitan</h4><p>Menjadi penerapan konkret dari konsep arsitektur CVZ (Bab 1B) dan kadens 20 detik (Bab 1C).</p>
  <h4>Kesalahan umum</h4><p>Mengira semua bintang kerdil M selalu dipenuhi flare ekstrem setiap hari yang merusak atmosfer planet; TOI-700 menjadi bukti adanya M dwarf relatif tenang.</p>
  </details>

  <details>
  <summary><h3>B. Kisah Koreksi Awal: Dari Salah Klasifikasi Bintang ke Planet Seukuran Bumi</h3></summary>
  <p><strong>Catatan:</strong> Meninjau episode nyata yang membuktikan pentingnya verifikasi parameter bintang SG2/SED sebelum menyimpulkan ukuran planet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana koreksi klasifikasi suhu dan radius bintang TOI-700 menyelamatkan status planet layak huni TOI-700 d.</p>
  <h4>Poin bahasan</h4><p>Kesalahan klasifikasi katalog awal yang sempat mengira TOI-700 jauh lebih panas/besar sehingga planet tampak terlalu panas dan besar; koreksi parameter bintang melalui spektroskopi darat dan pemodelan SED (Gilbert et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi T_eff, R_*, L_*, dan dampaknya terhadap radius R_p serta lokasi zona layak huni (HZ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rumus R_p = k × R_* dan S ∝ L_* / a²: jika R_* awalnya ditaksir 1,5× terlalu besar dan T_eff terlalu tinggi, maka R_p dan insolasi ikut melambung keluar dari kategori Bumi di zona layak huni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pasca-koreksi parameter bintang ke kerdil M2.5V yang lebih dingin dan kecil, radius TOI-700 d turun mendekati ~1,14 R_⊕ dan insolasinya tepat jatuh pada ≈0,86 S_⊕ — planet seukuran Bumi pertama di zona layak huni TESS. Latihan: jelaskan mengapa kesalahan T_eff 500 K pada bintang M berdampak jauh lebih besar pada L_* dibanding pada bintang G.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail sejarah rilis pers internal NASA/AAS 2020.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti nyata dari prinsip kritis SG2 dan error propagation di Bab 6A dan 11A.</p>
  <h4>Kesalahan umum</h4><p>Menerima nilai radius planet awal dari katalog otomatis TOI tanpa melakukan verifikasi ulang parameter bintang inang.</p>
  </details>

  <details>
  <summary><h3>C. Tindak Lanjut TFOP dan Konfirmasi Inframerah Spitzer</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri rantai pembuktian multi-observatorium yang digunakan Gilbert et al. (2020) dan Rodriguez et al. (2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan kontribusi masing-masing subgrup TFOP (SG1, SG2, SG3, SG5) dalam memvalidasi TOI-700 b, c, dan d.</p>
  <h4>Poin bahasan</h4><p>Pengecekan NEB lewat fotometri darat, pencitraan resolusi tinggi SOAR/Gemini untuk menyingkirkan bintang pendamping, validasi statistik VESPA, serta deteksi ulang transit TOI-700 d oleh Spitzer IRAC 4,5 μm (menyingkirkan BEB/PEB merah).</p>
  <h4>Definisi &amp; notasi</h4><p>TOI-700 b (9,98 d, ~1,0 R_⊕), TOI-700 c (16,05 d, ~2,6 R_⊕), TOI-700 d (37,43 d, ~1,14 R_⊕).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi bukti: verifikasi bahwa kedalaman transit 4,5 μm di Spitzer konsisten dengan pita TESS merah sehingga rasio radius k_Spitzer ≈ k_TESS, mengunci sifat planet pada skala galat <10%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengamatan Spitzer memperbaiki ketidakpastian waktu transit dan mengonfirmasi bahwa tidak ada efek kromatik tajam yang menandakan pendamping bintang redup (Rodriguez et al., 2020). Latihan: susun tabel ceklis gerbang mana saja yang dipenuhi TOI-700 d dibanding definisi Bab 1D.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi atmosfer 3D TOI-700 d secara mendalam (fokus studi lanjutan Bab 22).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan praktik SG1 (Bab 5), SG3 (Bab 7), validasi statistik (Bab 8), dan SG5 Spitzer (Bab 10C).</p>
  <h4>Kesalahan umum</h4><p>Menyebut TOI-700 d terkonfirmasi melalui pengukuran massa RV; hingga 2023+ statusnya tetap merupakan planet tervalidasi karena amplitudo RV terlalu kecil (<0,5 m/s).</p>
  </details>

  <details>
  <summary><h3>D. Penambahan Data Tahun 3 dan Penemuan TOI-700 e</h3></summary>
  <p><strong>Catatan:</strong> Menelaah bagaimana observasi misi diperpanjang (extended mission) membuka planet keempat yang sebelumnya tersembunyi di dalam derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan fisik mengapa planet kecil TOI-700 e (0,95 R_⊕) baru ditemukan pada misi diperpanjang dan bagaimana validasinya dikerjakan.</p>
  <h4>Poin bahasan</h4><p>Penambahan 10 sektor kadens 20 detik di Tahun 3 (Gilbert et al., 2023), periode orbital 27,8 hari yang terletak di antara planet c dan d, kedalaman transit dangkal, serta penempatan di zona layak huni optimistik (optimistic HZ).</p>
  <h4>Definisi &amp; notasi</h4><p>TOI-700 e (P = 27,8 d, R_p = 0,95 R_⊕), optimistic HZ (batas Venus baru), dan peningkatan SNR ∝ √N_transit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung peningkatan SNR dari pengamatan 11 sektor (N_1 ≈ 10 transit) ke 21 sektor (N_2 ≈ 19 transit): faktor peningkatan ≈ √(19/10) ≈ 1,38×. Nilai inilah yang mendorong sinyal melewati ambang deteksi pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penambahan data bertahun-tahun juga memperlihatkan bahwa planet TOI-700 c (2,6 R_⊕) terjepit tepat di antara dua planet batuan kecil b dan e/d — tantangan unik bagi teori penguapan atmosfer. Latihan: mengapa TOI-700 e mendapat huruf 'e' alih-alih 'd'?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model evolusi erosi atmosfer untuk sistem TOI-700.</p>
  <h4>Keterkaitan</h4><p>Menjadi studi kasus konkret konvensi penamaan Bab 2D dan nilai misi diperpanjang TESS.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh bintang yang sudah dipublikasikan pada misi primer TESS tidak mungkin menyembunyikan planet ekstra berukuran sub-Bumi.</p>
  </details>

  <details>
  <summary><h3>E. Sintesis Pelajaran dan Rencana Masa Depan Sistem TOI-700</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kontribusi metodologis sistem TOI-700 sebagai cetak biru bagi penemuan planet zona layak huni berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi tantangan spektroskopi atmosfer JWST untuk TOI-700 d dan e serta merumuskan strategi pengamatan jangka panjang.</p>
  <h4>Poin bahasan</h4><p>Ringkasan tiga pelajaran utama: (1) nilai strategis CVZ, (2) kewajiban verifikasi parameter bintang, dan (3) peran validasi statistik + inframerah. Catatan tentang tantangan TSM rendah TOI-700 d akibat jarak 31 pc dibandingkan TRAPPIST-1.</p>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur sistem empat planet (b, c, e, d), HZ konservatif vs optimistik, dan tantangan SNR transmisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi masa depan: bandingkan kecerlangan bintang TOI-700 (V=13,15 mag, M2.5V) dan skala tinggi atmosfer planet terestrialnya terhadap target ideal spektroskopi emisi/transmisi generasi mendatang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: TOI-700 d menjadi tolok ukur penting pemodelan iklim dan atmosfer planet zona layak huni (Gilbert et al., 2020, AJ 160, 116; Gilbert et al., 2023, ApJL 944, L35), meskipun pendeteksian langsung fitur atmosfernya di JWST memerlukan tumpukan puluhan transit. Latihan: bandingkan keunggulan TOI-700 d (bintang tenang) dengan TRAPPIST-1 e (lebih dekat dan lebih kecil bintangnya).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas prediksi hasil observasi JWST tertutup yang belum dipublikasikan.</p>
  <h4>Keterkaitan</h4><p>Memberikan kontras langsung dengan studi kasus planet lebih masif dan bermassa terukur RV pada Bab 13 (TOI-1452 b).</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan bahwa setiap planet zona layak huni TESS mudah diamati atmosfernya oleh JWST dalam 1–2 transit saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Studi Kasus II — Dunia Samudra Kandidat TOI-1452 b dengan SPIRou</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengikuti studi kasus konfirmasi massa langsung melalui spektrograf inframerah dekat SPIRou pada sistem biner kerdil M4V, TOI-1452 b (Cadieux et al., 2022, AJ 164, 96).</p>
  <details>
  <summary><h3>A. Tantangan Sistem Biner Visual Dekat TOI-1452</h3></summary>
  <p><strong>Catatan:</strong> Menelaah kompleksitas sinyal transit TESS ketika bintang target memiliki saudara biner visual berjarak beberapa detik busur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung efek dilusi fluks antara bintang primer TOI-1452 dan pasangannya yang terpisah ~3,2 detik busur di dalam satu piksel TESS.</p>
  <h4>Poin bahasan</h4><p>Karakteristik pasangan M4V yang hampir kembar (TOI-1452 A & B), kegagalan TESS memisahkan keduanya akibat skala piksel 21″, serta kewajiban fotometri darat beresolusi tinggi di Observatoire du Mont-Mégantic (OMM) untuk mengidentifikasi bintang asal transit.</p>
  <h4>Definisi &amp; notasi</h4><p>TOI-1452 b (P = 11,06 d), separasi biner visual ≈3,2″, dan dilusi fluks ≈50% dari saudara bintang sepadan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung efek koreksi kedalaman transit ketika kedua bintang sama terang (F_A ≈ F_B): δ_true = δ_obs × (1 + F_B/F_A) ≈ 2 × δ_obs → radius planet sejati menjadi √2 ≈ 1,41× lebih besar dari taksiran mentah tanpa koreksi!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa memisahkan cahaya bintang pasangan, planet super-Bumi 1,67 R_⊕ akan salah dikira sebagai planet beradius 1,18 R_⊕ mirip Bumi — kesalahan besar yang mengubah seluruh interpretasi interiornya (Cadieux et al., 2022). Latihan: hitung koreksi radius jika F_B / F_A = 0,8.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika pembentukan planet di dalam sistem biner visual.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung persamaan koreksi dilusi Bab 2C (tanpa penurunan ulang) dan fotometri terpisah SG1 Bab 5 pada data nyata TOI-1452.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pasangan biner visual hanya karena kedua bintang tidak muncul terpisah pada gambar pratinjau TESS.</p>
  </details>

  <details>
  <summary><h3>B. Fotometri Darat Presisi Tinggi dan Penentuan Ephemeris</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana pengamatan darat teresolusi membuktikan TOI-1452 sebagai bintang inang dan mengunci waktu transit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana kombinasi data TESS dan teleskop darat PESTO (OMM 1,6 m) menyelesaikan ambiguitas sumber sinyal.</p>
  <h4>Poin bahasan</h4><p>Pengamatan transit resolusi penuh dengan kamera PESTO pada filter i'/z', pemisahan PSF kedua bintang M4V, penentuan periode tepat P = 11,06 hari dan radius terkoreksi R_p = 1,672 ± 0,071 R_⊕ (Cadieux et al., 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>R_p = 1,672 ± 0,071 R_⊕, P = 11,06 hari, dan fotometri teresolusi PESTO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemastian bintang inang: ukur fluks masing-masing komponen biner (A dan B) selama jendela ingress hingga egress → identifikasi bintang mana yang mengalami penurunan tajam ≈2× kedalaman TESS → kunci sebagai bintang target RV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika transit hanya muncul pada salah satu komponen dengan kedalaman dua kali lipat dari sinyal tercampur TESS, maka skenario BEB/NEB tersingkir sekaligus menyingkirkan ambiguitas bintang mana yang harus dibidik oleh spektrograf SPIRou. Latihan: sebutkan syarat minimal seeing agar pasangan 3,2″ terpisah bersih.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan teknis optik kamera EMCCD PESTO.</p>
  <h4>Keterkaitan</h4><p>Mengikat langsung prosedur SG1 (Bab 5C) dengan perencanaan target spektrograf SG4 inframerah dekat.</p>
  <h4>Kesalahan umum</h4><p>Menembakkan serat spektrograf SPIRou tanpa mengetahui pasti anggota biner mana yang menjadi induk planet transit.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa Spektrograf Inframerah Dekat SPIRou Dipilih</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keuntungan panjang gelombang inframerah dekat (0,98–2,35 μm) untuk mengamati bintang kerdil M dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan efisiensi pengumpulan foton dan sensitivitas bintik bintang antara spektrograf optik dan inframerah dekat pada bintang M4V.</p>
  <h4>Poin bahasan</h4><p>Puncak distribusi energi spektral (SED) kerdil M4V berada di dekat pita Y/J/H/K (~1–2 μm); pengurangan kontras aktivitas bintik dingin di inframerah dekat; serta kemampuan spektropolarimetri SPIRou (CFHT 3,6 m) untuk melacak medan magnet bintang.</p>
  <h4>Definisi &amp; notasi</h4><p>SPIRou (SpectroPolarimètre InfraRouge), pita 0,98–2,35 μm, kontras bintik ΔT/T, dan velocimetry inframerah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbandingan efisiensi: evaluasi kecerlangan target pada pita J/H/K dibanding pita V (selisih V−K besar pada kerdil M4V) → periksa ketajaman garis molekul CO/OH di inframerah → tentukan keuntungan SNR per jam teleskop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kerdil M4V seperti TOI-1452 jauh lebih terang di pita inframerah dekat dibanding optik, sehingga SPIRou di CFHT 3,6 m mampu mengumpulkan sinyal RV berpresisi tinggi yang akan jauh lebih mahal bila dilakukan spektrograf optik murni. Latihan: mengapa kontras bintik bintang mengecil pada panjang gelombang lebih panjang (hukum Planck)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme sel referensi gas/Fabry-Pérot di dalam instrumen SPIRou (milik Buku 13).</p>
  <h4>Keterkaitan</h4><p>Sumber: Cadieux et al. (2022, AJ 164, 96, DOI: 10.3847/1538-3881/ac7cea). Menerapkan konsep pemilihan instrumen SG4 (Bab 9A) untuk kasus nyata bintang dingin.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan semua spektrograf RV berpresisi m/s memiliki kinerja identik baik untuk bintang Matahari (G2V) maupun bintang merah dingin (M4V).</p>
  </details>

  <details>
  <summary><h3>D. Ekstraksi Massa RV (4,82 M_⊕) dan Pemodelan Interior</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hasil akhir kampanye RV SPIRou serta bagaimana parameter massa dan radius diterjemahkan menjadi hipotesis dunia air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi konsistensi massa M_p = 4,82 ± 1,30 M_⊕, radius R_p = 1,672 ± 0,071 R_⊕, dan suhu kesetimbangan T_eq ≈ 326 K terhadap diagram massa-radius.</p>
  <h4>Poin bahasan</h4><p>Pengukuran kecepatan radial menggunakan pipa reduksi khusus dan model Gaussian Process untuk meredam jitter bintang; perbandingan densitas curah (~5,6 g/cm³) terhadap kurva Bumi murni dan model kaya air (Cadieux et al., 2022, AJ 164, 96).</p>
  <h4>Definisi &amp; notasi</h4><p>M_p = 4,82 ± 1,30 M_⊕, R_p = 1,672 ± 0,071 R_⊕, T_eq ≈ 326 K (asumsi A_B ≈ 0,1–0,3), dan batas zona layak huni sedang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio densitas terhadap Bumi: ρ_p/ρ_⊕ = 4,82 / (1,672)³ = 1,03 ± 0,31. Catat bahwa galat massa ≈27% (4,82 ± 1,30) mendominasi ketidakpastian komposisi dibandingkan galat radius ≈4,2%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meskipun densitasnya tampak sangat mirip Bumi, inti besi-batuan berdiameter penuh untuk bintang M bermassa rendah (dengan rasio Fe/Si lebih kecil) memprediksi densitas lebih tinggi, sehingga TOI-1452 b memerlukan fraksi air substansial (≈5–30% H₂O tergantung komposisi inti). Latihan: hitung pengurangan galat densitas bila σ_M ditekan menjadi ±0,5 M_⊕.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika lautan bertekanan tinggi dan fase es VII/X secara mikroskopis.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan contoh lengkap implementasi analisis densitas dan error floor Bab 11C pada publikasi terkemuka.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim secara mutlak bahwa TOI-1452 b pasti memiliki lautan cair terbuka tanpa menyebut degenerasi dengan model atmosfer H/He tipis.</p>
  </details>

  <details>
  <summary><h3>E. Status Target Prioritas JWST Pasca-Publikasi</h3></summary>
  <p><strong>Catatan:</strong> Menutup studi kasus TOI-1452 b dengan melihat bagaimana makalah penemuan membuka pintu bagi spektroskopi atmosfer ruang angkasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai kekuatan dan kelemahan TOI-1452 b sebagai kandidat spektroskopi transmisi JWST (NIRISS/SOSS, NIRSpec).</p>
  <h4>Poin bahasan</h4><p>Keunggulan suhu moderat (T_eq ≈ 326 K) dan ukuran bintang induk kecil (M4V) yang memperbesar kedalaman transmisi atmosfer; tantangan galat massa awal 27% bagi interpretasi berat molekul rata-rata atmosfer (μ); serta kebutuhan pengukuran RV lanjutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman fitur transmisi Δδ_atm ≈ 2 R_p H / R_*², berat molekul rata-rata μ, dan TSM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kedalaman fitur atmosfer untuk atmosfer kaya uap air (μ ≈ 18 g/mol) versus kaya H/He (μ ≈ 2,3 g/mol): perbedaan faktor ≈8× pada skala tinggi H. Ini menentukan berapa transit JWST yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penemuan TOI-1452 b secara cepat menarik perhatian untuk tindak lanjut JWST karena sifatnya yang berpotensi menjadi 'dunia samudra' (ocean world) berjarak dekat. Latihan: mengapa mempertajam pengukuran massa M_p sangat krusial sebelum menafsirkan spektrum transmisi datar JWST?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hasil rahasia atau analisis awal siklus pengamatan JWST yang belum dirilis.</p>
  <h4>Keterkaitan</h4><p>Sumber: Cadieux et al. (2022, AJ 164, 96, DOI: 10.3847/1538-3881/ac7cea). Menjadi perbandingan langsung dengan keterbatasan pengamatan atmosfer TOI-700 d (Bab 12E) dan prospek Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa awan/kabut tipis (haze) juga dapat meratakan spektrum transmisi planet kaya air sehingga menyerupai planet batuan tanpa atmosfer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Citizen Science dan Planet Hunters TESS untuk Transit Tunggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mengapa kecerdasan visual relawan manusia melalui Zooniverse masih mengungguli algoritma otomatis dalam menangkap sinyal transit tunggal berperiode panjang.</p>
  <details>
  <summary><h3>A. Titik Buta Pipa Otomatis terhadap Planet Periode Panjang</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan struktural mengapa sebagian besar TOI awal TESS terkonsentrasi pada periode sangat pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan hubungan antara syarat deteksi minimal dua transit pada pipa SPOC/QLP dengan kelengkapan populasi periode P > 15–30 hari.</p>
  <h4>Poin bahasan</h4><p>Temuan statistik awal TESS (Eisner et al., 2020, MNRAS 494, 750): 88% dari 1.075 TOI pertama memiliki P < 15 hari dan 95% memiliki P < 30 hari; konsekuensi dari panjang sektor 27,4 hari di luar CVZ.</p>
  <h4>Definisi &amp; notasi</h4><p>Single-transit event (transit tunggal), duty cycle deteksi, dan kelengkapan survei (completeness).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung peluang melihat ≥2 transit dalam 1 sektor (T_obs = 27,4 hari) untuk planet periode P: untuk P > 27,4 hari peluang selalu nol; untuk 13,7 < P ≤ 27,4 hari peluang turun linier sebagai (27,4 − P)/P.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: planet mirip Saturnus berperiode P = 84 hari hanya melintas satu kali di depan bintangnya sepanjang pengamatan 2–3 sektor, sehingga pipa pencarian periodik otomatis secara sistematis mengabaikannya. Latihan: hitung peluang melihat 2 transit dalam 27,4 hari untuk planet P = 20 hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma machine learning pendeteksi transit tunggal (mis. CNN/Transformer).</p>
  <h4>Keterkaitan</h4><p>Menjawab keterbatasan durasi sektor yang dipetakan pada Bab 1B dan menjadi motivasi utama studi kasus TOI-813 b (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa tidak ada planet berperiode >30 hari di sekitar bintang terang TESS hanya karena katalog TOI otomatis sepi di rentang tersebut.</p>
  </details>

  <details>
  <summary><h3>B. Antarmuka dan Alur Klasifikasi Planet Hunters TESS</h3></summary>
  <p><strong>Catatan:</strong> Membedah rancangan sederhana namun efektif proyek Planet Hunters TESS (PHT) di platform Zooniverse.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan bagaimana kurva cahaya kadens 2 menit disajikan kepada relawan dan diterjemahkan menjadi skor konsensus kuantitatif.</p>
  <h4>Poin bahasan</h4><p>Tampilan satu pertanyaan tunggal 'Do you see a transit?' (Eisner et al., 2021, MNRAS 501, 4669), penandaan kolom semi-transparan dengan mouse pada waktu transit, penggabungan penilaian banyak relawan independen per kurva cahaya, dan forum diskusi Talk.</p>
  <h4>Definisi &amp; notasi</h4><p>PHT (Planet Hunters TESS), Zooniverse, user weighting (pembobotan akurasi pengguna), dan transit score.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur agregasi: tiap kurva cahaya dinilai N relawan → tiap relawan diberi bobot w_i berdasar performanya pada kurva cahaya simulasi → skor transit puncak dihitung dari penjumlahan terbobot di jendela waktu t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: relawan yang konsisten mengenali sinyal injeksi tanpa menandai noise acak memperoleh bobot w_i lebih tinggi, sehingga mencegah spam/penandaan keliru menurunkan rasio kemurnian kandidat. Latihan: sebutkan 2 alasan mengapa antarmuka PHT dibatasi hanya satu pertanyaan sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas infrastruktur backend web atau API platform Zooniverse.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan metode kurasi kandidat CTOI komunitas pada Bab 2D dan penemuan TOI-813 b (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh penandaan manusia memiliki keandalan seragam tanpa sistem kalibrasi sinyal simulasi.</p>
  </details>

  <details>
  <summary><h3>C. Efisiensi Pemulihan Relawan Berdasarkan Sinyal Injeksi</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kinerja kuantitatif warga sains menggunakan pengujian buta (blind injection-recovery tests).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan kurva efisiensi pemulihan PHT sebagai fungsi Signal-to-Noise Ratio (SNR) transit.</p>
  <h4>Poin bahasan</h4><p>Analisis dua tahun pertama PHT (Eisner et al., 2021, MNRAS 501, 4669): sinyal simulasi dengan S/N = 4 hingga 20 disisipkan ke kurva cahaya nyata; hasil menunjukkan mayoritas besar relawan sanggup menemukan transit dengan S/N ≥ 7,5.</p>
  <h4>Definisi &amp; notasi</h4><p>S/N transit (Signal-to-Noise Ratio), median/mean transit score, dan batas kelengkapan manusia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengujian: sisipkan transit sintetis pada rentang S/N ∈ [4, 20] dalam bin 0,5 → ukur fraksi relawan terbobot yang menandai jendela tepat → petakan kurva pemulihan terhadap ambang deteksi SPOC (MES = 7,1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada S/N ≥ 7,5, kemampuan mata manusia mengenali bentuk penurunan transit yang terisolasi menyamai bahkan kadang melampaui filter otomatis pada kurva cahaya yang penuh bintik/gangguan sistematis. Latihan: mengapa tingkat false positive analog tidak bisa dihitung secara murni dari sampel data nyata injeksi PHT?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus analitik statistik deteksi wavelet SPOC.</p>
  <h4>Keterkaitan</h4><p>Memberikan bukti ilmiah kuat atas keandalan metode citizen science sebelum diadopsi pada studi kasus Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan hasil penemuan citizen science dengan tebakan amatir tanpa bukti kuantitatif kurva efisiensi pemulihan.</p>
  </details>

  <details>
  <summary><h3>D. Proses Kurasi dari Forum Talk ke Status CTOI Resmi</h3></summary>
  <p><strong>Catatan:</strong> Melacak bagaimana penemuan relawan diverifikasi oleh tim ilmuwan inti sebelum memasuki antrean TFOP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengikuti langkah triase tim PHT saat meninjau ratusan kandidat bertanda tinggi dari forum Talk.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan cepat terhadap artefak instrumental (momentum dump, scattered light), pengujian centroid, konfirmasi bahwa objek belum terdaftar sebagai TOI atau biner gerhana dikenal (SIMBAD/VSX), dan pendaftaran resmi ke ExoFOP sebagai CTOI.</p>
  <h4>Definisi &amp; notasi</h4><p>Zooniverse Talk, vetting panel, registrasi CTOI, dan eskalasi ke TFOP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur verifikasi warga ke sains profesional: puncak skor tinggi + diskusi aktif di Talk → cek daftar momentum dump & background flux → cek centroid → periksa katalog EB → unggah sebagai CTOI di ExoFOP untuk diamati SG1/SG2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: banyak bintang berperiode panjang ditemukan berkat kecermatan relawan memeriksa ulang tepi celah data yang sering dipangkas otomatis oleh skrip detrending standar. Latihan: susun daftar 4 pemeriksaan cepat yang harus dilakukan moderator forum Talk.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata kelola moderasi komunitas daring secara sosiologis.</p>
  <h4>Keterkaitan</h4><p>Sumber: Eisner et al. (2021, MNRAS 501, 4669–4690, DOI: 10.1093/mnras/staa3739). Menghubungkan antarmuka warga (14B) dengan arsip ExoFOP-TESS (Bab 16) dan alur etika kepenulisan warga (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengajukan waktu teleskop 8 m untuk kandidat transit tunggal sebelum memeriksa apakah sinyal tersebut tepat berimpit dengan waktu momentum dump.</p>
  </details>

  <details>
  <summary><h3>E. Keunggulan Hibrida: Sinergi Manusia, Algoritma, dan AI</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pembagian kerja optimal antara otomatisasi skala jutaan bintang dan ketajaman konteks visual manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi kelas objek langka (transit tunggal, planet sirkumbiner, eksokomet, disintegrating planets) yang masih paling baik ditangkap relawan manusia.</p>
  <h4>Poin bahasan</h4><p>Peran kolaboratif antara pencarian pipa SPOC/QLP (massal, cepat, konsisten pada periodik pendek) dengan citizen science (fleksibel pada sinyal unik/non-periodik dan kurva sangat aktif), termasuk contoh bintang unik hasil PHT.</p>
  <h4>Definisi &amp; notasi</h4><p>Hibrida manusia-mesin, planet sirkumbiner (seperti penemuan TOI-1338 b), dan anomali morfologi kurva cahaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain survei modern: jalankan pipa otomatis → latih machine learning dengan label terverifikasi → arahkan sisa kurva ber-outlier/transit tunggal kepada relawan manusia terkalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sinyal transit planet yang melintasi sistem bintang ganda (circumbinary) memiliki periode dan durasi yang berubah-ubah setiap siklus sehingga algoritma BLS standar sering gagal, namun mudah dikenali mata manusia. Latihan: bandingkan biaya dan keunggulan antara ML murni versus PHT untuk anomali tak terduga.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas arsitektur jaringan saraf tiruan mendalam untuk deteksi eksoplanet.</p>
  <h4>Keterkaitan</h4><p>Sumber: Eisner et al. (2021, MNRAS 501, 4669–4690, DOI: 10.1093/mnras/staa3739). Menyiapkan fondasi analitis bagi bedah menyeluruh studi kasus TOI-813 b pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perkembangan AI otomatis akan segera meniadakan kebutuhan pengawasan visual manusia terhadap kurva cahaya anomali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus III — Penemuan Planet Periode Panjang TOI-813 b</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah makalah tonggak sejarah Planet Hunters TESS I (Eisner et al., 2020, MNRAS 494, 750): penemuan planet seukuran Saturnus yang mengorbit bintang subraksasa dengan periode ~84 hari.</p>
  <details>
  <summary><h3>A. Identifikasi Sinyal oleh Relawan di Kurva Cahaya Sektor Awal</h3></summary>
  <p><strong>Catatan:</strong> Menelaah bagaimana sinyal transit tunggal/jarang pada TOI-813 berhasil menarik perhatian para relawan Zooniverse.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan pipa otomatis TESS awalnya melewatkan TOI-813 b namun proyek PHT langsung mendeteksinya.</p>
  <h4>Poin bahasan</h4><p>Posisi TOI-813 di langit selatan yang teramati banyak sektor sehingga memunculkan transit terpisah jauh (~84 hari); penandaan manual oleh relawan dengan skor konsensus tinggi; serta kolaborasi langsung penemu warga dengan tim Oxford.</p>
  <h4>Definisi &amp; notasi</h4><p>TOI-813 b (planet seukuran Saturnus, P ≈ 83,89 hari), bintang induk subraksasa (F/G subgiant), dan konsensus relawan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ambang sinyal: ukur kedalaman transit planet seukuran Saturnus pada bintang subraksasa (~1,9 R_⊙) dan durasi transit panjang (~13 jam) yang jauh lebih lambat daripada hot Jupiter normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: transit berdurasi panjang sekitar ~13 jam tersebut terlihat sangat mencolok dan simetris oleh mata manusia pada tampilan kurva cahaya Zooniverse, sehingga langsung memperoleh skor konsensus jauh di atas latar belakang (Eisner et al., 2020). Latihan: mengapa bintang subraksasa menghasilkan durasi transit lebih panjang untuk periode yang sama?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan ulang data TESS dari citra kalibrasi mentah.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara nyata konsep Bab 14 tentang keterbatasan pipa periodik pada P > 30 hari.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sinyal peredupan berdurasi >10 jam otomatis selalu merupakan artefak pemanasan kamera atau scattered light.</p>
  </details>

  <details>
  <summary><h3>B. Karakterisasi Bintang Subraksasa dan Tantangan Dilusi</h3></summary>
  <p><strong>Catatan:</strong> Memahami pentingnya penentuan akurat radius dan evolusi bintang subraksasa untuk menetapkan ukuran sebenarnya TOI-813 b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana fase evolusi bintang lepas dari deret utama (turn-off/subgiant) memperbesar ketidakpastian radius dan usia.</p>
  <h4>Poin bahasan</h4><p>Penggunaan spektrum darat beresolusi tinggi (FEROS, CHIRON, dll.) dan pencocokan isokron untuk bintang subraksasa TOI-813 (R_* ≈ 1,94 R_⊙, M_* ≈ 1,32 M_⊙); efek ketergantungan radius planet pada radius bintang yang lebih besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Subgiant branch, R_* ≈ 1,94 R_⊙, usia sistem ~3,7 Gyr, dan rasio R_p/R_*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi evolusi: plot posisi (T_eff, log g) bintang pada diagram Hertzsprung-Russell bersama jalur evolusi MIST → pastikan estimasi R_* dan usia konsisten dengan jarak Gaia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bagi bintang subraksasa, kedalaman transit seukuran Saturnus (~0,1–0,2%) jauh lebih dangkal dibanding bila planet sama mengorbit bintang Matahari (~1%), sehingga membutuhkan presisi fotometri dan parameter bintang yang sangat kokoh. Latihan: hitung kedalaman transit untuk planet 0,6 R_Jup mengorbit bintang 1,94 R_⊙.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas evolusi interior pembakaran selubung hidrogen bintang subraksasa.</p>
  <h4>Keterkaitan</h4><p>Sumber: Eisner et al. (2020, MNRAS 494, 750–763, DOI: 10.1093/mnras/staa138). Mengulang dan memperluas penerapan Bab 6A dan 11A pada bintang di luar deret utama.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus empiris massa-radius bintang deret utama untuk memodelkan bintang subraksasa.</p>
  </details>

  <details>
  <summary><h3>C. Tindak Lanjut dan Validasi Statistik Tanpa Deteksi RV Penuh</h3></summary>
  <p><strong>Catatan:</strong> Menelaah strategi pembuktian TOI-813 b ketika periode panjang 84 hari membuat pengamatan RV penuh memakan waktu lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana pengamatan pencitraan resolusi tinggi dan pemodelan statistik dipakai untuk memvalidasi TOI-813 b.</p>
  <h4>Poin bahasan</h4><p>Penyaringan skenario BEB/PEB melalui pencitraan speckle/AO, pemetaan tidak adanya offset centroid pada data TESS, pengecekan spektrum untuk menyingkirkan SB1/SB2, serta perhitungan FPP menggunakan model Bayesian (Eisner et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi statistik periode panjang, batas atas massa/eksentrisitas, dan keterbatasan penentuan e dari transit tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemodelan: gunakan profil durasi transit untuk membatasi hubungan antara eksentrisitas e dan argumen periastron ω (photoeccentric effect) sambil menunggu epok RV penuh lintas bertahun-tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bagi planet berperiode ≈84 hari, mengamati 1–2 siklus penuh orbit dengan RV saja membutuhkan waktu minimal 3–6 bulan musim pengamatan darat; validasi statistik membolehkan publikasi cepat agar komunitas dapat membantu pengamatan lanjut. Latihan: sebutkan manfaat 'photoeccentric effect' saat mengukur orbit planet dari kurva transit presisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membedah alur pembaruan RV publikasi susulan bertahun-tahun setelah Eisner et al. (2020).</p>
  <h4>Keterkaitan</h4><p>Memadukan teknik SG3 (Bab 7), validasi statistik (Bab 8), dan manajemen risiko periode panjang.</p>
  <h4>Kesalahan umum</h4><p>Menunda publikasi temuan kandidat penting selama bertahun-tahun tanpa alasan kuat hanya karena menunggu deteksi RV 10σ.</p>
  </details>

  <details>
  <summary><h3>D. Pengakuan Kredit dan Kepenulisan Relawan Warga</h3></summary>
  <p><strong>Catatan:</strong> Meninjau terobosan etis makalah Planet Hunters TESS I dalam memberikan kredit setara kepada para relawan penemu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan kriteria dan praktik terbaik pencantuman nama citizen scientist sebagai co-author pada makalah penemuan ilmiah.</p>
  <h4>Poin bahasan</h4><p>Pencantuman relawan Zooniverse yang berjasa menemukan dan menandai TOI-813 b langsung di daftar penulis makalah utama (Eisner et al., 2020, MNRAS 494, 750), serta mekanisme pengakuan kolektif di bagian Acknowledgements.</p>
  <h4>Definisi &amp; notasi</h4><p>Co-authorship, Citizen Scientist affiliation, kriteria kontribusi ICMJE/AAS, dan transparansi kredit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penghargaan: identifikasi relawan yang pertama kali menandai kandidat atau berkontribusi pada analisis/verifikasi → hubungi melalui sistem pesan resmi platform → tawarkan posisi co-author sesuai aturan jurnal dan preferensi privasi relawan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemberian afiliasi resmi 'Citizen Scientist, Zooniverse' pada deretan penulis makalah MNRAS memotivasi partisipasi ribuan relawan baru dan menjaga kepercayaan sains terbuka. Latihan: mengapa izin tertulis dari relawan wajib diminta sebelum mencantumkan nama aslinya?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi hukum hak cipta kontribusi sukarela lintas negara.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung menuju pedoman etika kepenulisan dan kredit profesional pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengambil penemuan kandidat dari forum publik tanpa mengutip atau mencantumkan nama relawan penemu aslinya.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan Tiga Jalur Penemuan: TOI-700 vs. TOI-1452 b vs. TOI-813 b</h3></summary>
  <p><strong>Catatan:</strong> Mensintesis pelajaran lintas ketiga studi kasus buku ini dalam satu kerangka perbandingan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan secara sistematis perbedaan jalur deteksi, hambatan utama, metode konfirmasi/validasi, dan luaran ilmiah dari ketiga sistem nyata.</p>
  <h4>Poin bahasan</h4><p>Matriks perbandingan: TOI-700 d/e (CVZ + validasi statistik + Spitzer), TOI-1452 b (biner visual + PESTO + RV inframerah SPIRou), dan TOI-813 b (citizen science PHT + subraksasa periode panjang + validasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks komparatif jalur penemuan (jalur deteksi, jenis bintang, metode kunci, status akhir, tantangan lanjutan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur sintesis: untuk setiap kandidat baru yang masuk antrean, cocokkan ciri utamanya (periode pendek vs panjang, tunggal vs biner, bintang terang vs dingin) ke salah satu dari tiga arketipe studi kasus ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kandidat berperiode 60 hari dengan hanya dua transit di sekitar bintang F terang lebih dekat dengan pola kerja TOI-813 b (Bab 15), sementara kandidat 10 hari di bintang M4V biner dekat harus meniru pola TOI-1452 b (Bab 13). Latihan: petakan di mana letak tantangan terbesar bagi masing-masing arketipe.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambahkan studi kasus baru keempat di luar ruang lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Sumber: Eisner et al. (2020, MNRAS 494, 750–763, DOI: 10.1093/mnras/staa138). Menutup seluruh rangkaian studi kasus (Bab 12, 13, 15) sebelum masuk ke tata kelola arsip Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan satu resep tindak lanjut kaku yang sama rata untuk seluruh kandidat TESS tanpa memedulikan jenis bintang dan panjang periode.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Ekosistem Arsip Data — ExoFOP-TESS, MAST, dan NASA Exoplanet Archive</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan infrastruktur repositori publik yang menyatukan seluruh siklus hidup data eksoplanet dari bit piksel mentah hingga katalog planet terkonfirmasi dunia.</p>
  <details>
  <summary><h3>A. MAST (Mikulski Archive for Space Telescopes)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal repositori resmi NASA yang menyimpan seluruh produk data primer misi TESS, Kepler, HST, dan JWST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi jenis berkas utama di MAST (TPF, LC/PDC-SAP, FFI, DVT/DV Reports) dan cara mengunduhnya secara reproduksibel.</p>
  <h4>Poin bahasan</h4><p>Arsitektur penyimpanan di STScI, ketersediaan data TESS tanpa masa embargo (zero-proprietary period), pencarian berbasis DOI dataset, serta akses programatis melalui antarmuka web dan Astroquery.</p>
  <h4>Definisi &amp; notasi</h4><p>MAST, DOI dataset TESS (mis. Sectors 1–13: 10.17909/t9-17nt-6c71), TPF (Target Pixel File), dan DV Report (Data Validation).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengunduhan reproduksibel: catat nomor misi, sektor, versi pipa (SPOC/QLP), serta DOI koleksi data STScI → simpan salinan lokal metadata FITS header untuk lampiran publikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Guerrero et al. (2021) mencantumkan DOI koleksi MAST terpisah untuk Sektor 1–13 dan Sektor 14–26 agar setiap ilmuwan dapat mereplikasi tepat piksel dan kurva cahaya yang dianalisis. Latihan: sebutkan perbedaan antara berkas TPF dan berkas Light Curve (LC).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pemrograman skrip Python pengunduhan massal lewat API Astroquery.</p>
  <h4>Keterkaitan</h4><p>Menjadi sumber data hulu yang dirujuk di Bab 1–3 dan wajib dicantumkan dalam Data Availability Statement di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'data diambil dari situs NASA' tanpa mencantumkan DOI dataset, nomor sektor, dan versi pipa reduksi.</p>
  </details>

  <details>
  <summary><h3>B. ExoFOP-TESS: Meja Kerja Kolaborasi Real-Time</h3></summary>
  <p><strong>Catatan:</strong> Memahami fungsi portal ExoFOP-TESS (IPAC/Caltech) sebagai pusat koordinasi harian ribuan peneliti dan pengamat TFOP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menavigasi halaman target ExoFOP-TESS untuk membaca parameter TOI/CTOI, catatan observasi, dan status disposisi tiap subgrup.</p>
  <h4>Poin bahasan</h4><p>Cakupan ~1,7 miliar target TIC V8 (heasarc.gsfc.nasa.gov/docs/tess/tfop.html), integrasi daftar TOI/CTOI, tab unggahan Imaging/Spectroscopy/Time Series, kalender sumber daya teleskop, serta tautan silang ke SIMBAD/Gaia.</p>
  <h4>Definisi &amp; notasi</h4><p>ExoFOP-TESS, TIC V8, tab Observing Notes, dan status disposisi TFOP (PC, KP, CP, FP, FA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan pra-observasi: buka halaman TIC di ExoFOP-TESS → baca bagian 'Observing Notes' terbaru → cek tab SG1/SG2/SG3 agar tidak mengulangi pengamatan yang sudah tuntas → periksa catatan kepemimpinan tim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum memesan malam di LCOGT untuk sebuah TOI, pengamat memeriksa tab Time Series ExoFOP untuk memastikan apakah target tersebut baru saja dibersihkan (VPC+) atau sudah ditolak sebagai NEB kemarin malam. Latihan: daftarkan 4 jenis informasi yang wajib dicek pada halaman ExoFOP sebelum menulis proposal RV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata cara pendaftaran akun anggota TFOP resmi di MIT/IPAC.</p>
  <h4>Keterkaitan</h4><p>Sumber: NASA HEASARC TFOP (heasarc.gsfc.nasa.gov/docs/tess/tfop.html); Guerrero et al. (2021, ApJS 254, 39). Menyatukan keluaran praktis dari Bab 5 (SG1), Bab 6 (SG2), Bab 7 (SG3), dan Bab 9 (SG4).</p>
  <h4>Kesalahan umum</h4><p>Merencanakan tindak lanjut atau menulis makalah hanya dari tabel statis CSV lama tanpa memeriksa pembaruan disposisi terbaru di ExoFOP-TESS.</p>
  </details>

  <details>
  <summary><h3>C. NASA Exoplanet Archive: Kriteria Masuk Planet Terkonfirmasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana sebuah makalah yang baru diterima jurnal resmi masuk ke katalog definitif dunia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan syarat teknis NASA Exoplanet Archive (NExScI/Caltech) dalam memasukkan sebuah eksoplanet baru ke tabel Planetary Systems (PS).</p>
  <h4>Poin bahasan</h4><p>Persyaratan publikasi terelaah sejawat (peer-reviewed), kepastian massa atau bukti validasi statistik dengan FPP di bawah ambang diterima komunitas, konsistensi koordinat/identitas bintang, dan proses pembaruan bulanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Planetary Systems (PS) Table, Planetary Systems Composite Parameters (PSCompPars), dan status Default Parameter Set.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi entri: periksa perbedaan antara tabel PS (satu baris per makalah) dan PSCompPars (gabungan terbaik per planet) → pastikan kode referensi bibcode ADS aktif dan lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penghitungan resmi NASA Exoplanet Archive menembus tonggak 6.000 planet terkonfirmasi pada September 2025 (nasa.gov/universe/exoplanets/), dengan setiap entri memiliki rujukan langsung ke makalah telaah sejawat. Latihan: kapan peneliti sebaiknya memakai tabel PS dibanding PSCompPars untuk plot demografi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem arsip Eropa (Extrasolar Planets Encyclopaedia / exoplanet.eu) secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Sumber: NASA HEASARC TFOP (heasarc.gsfc.nasa.gov/docs/tess/tfop.html); Guerrero et al. (2021, ApJS 254, 39). Menjadi tujuan akhir dari rantai kerja Bab 1D sebelum refleksi masa depan di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh entri arXiv pra-cetak (preprint) yang belum lolos telaah sejawat otomatis masuk hitungan planet terkonfirmasi NASA.</p>
  </details>

  <details>
  <summary><h3>D. Integrasi Layanan Bantu: SIMBAD, VizieR, ADS, dan Gaia Archive</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana alat lintas-arsip membantu verifikasi sejarah bintang, referensi literatur, dan data pendukung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merangkai pencarian lintas-katalog (cross-matching) antara identitas TIC, Gaia DR3, 2MASS, dan nama historis bintang.</p>
  <h4>Poin bahasan</h4><p>Resolusi nama ganda (cross-ID) lewat SIMBAD/VizieR, penarikan bibliografi standar lewat NASA ADS (bibcode), pengecekan riwayat bintang ganda/variabel pada WDS/VSX, serta pencegahan salah identifikasi target.</p>
  <h4>Definisi &amp; notasi</h4><p>Cross-ID, ADS bibcode, WDS (Washington Double Star Catalog), dan VSX (Variable Star Index).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur validasi silang: masukkan koordinat J2000 atau TIC ke SIMBAD → periksa proper motion (μ_α, μ_δ) untuk memastikan kecocokan bintang antar-epok 2MASS (2000) dan Gaia (2016) → cari makalah lama di ADS dengan bibcode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bintang kerdil M dekat dengan gerak diri (proper motion) besar (>100 mas/tahun) dapat bergeser beberapa detik busur selama 20 tahun, sehingga cross-match koordinat polos tanpa koreksi epok dapat mengambil magnitudo bintang tetangga yang salah. Latihan: hitung total pergeseran posisi selama 25 tahun bagi bintang dengan μ = 400 mas/thn.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan bahasa kueri ADQL tingkat lanjut untuk Gaia Archive.</p>
  <h4>Keterkaitan</h4><p>Sumber: Wenger et al. (2000, A&amp;AS 143, 9–22, DOI: 10.1051/aas:2000332) untuk SIMBAD; Ochsenbein et al. (2000, A&amp;AS 143, 23–32) untuk VizieR. Mendukung akurasi parameter masukan pada Bab 2A dan penelusuran literatur Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyalin magnitudo dari survei lama tanpa mengoreksi proper motion bintang dekat yang bergerak cepat.</p>
  </details>

  <details>
  <summary><h3>E. Pengarsipan Data Pendamping Makalah dan Reproduksibilitas</h3></summary>
  <p><strong>Catatan:</strong> Menjamin bahwa seluruh kurva cahaya, deret RV, dan keluaran MCMC yang digunakan dalam makalah dapat diverifikasi ulang oleh pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun daftar data suplemen (machine-readable tables) dan paket kode terbuka sesuai standar jurnal astronomi modern.</p>
  <h4>Poin bahasan</h4><p>Penyimpanan berkas tabel digital (MRT) di jurnal AAS/MNRAS/VizieR, penyimpanan kode analisis permanen dengan DOI di Zenodo, serta penggunaan bagian 'Software' dan 'Facilities' baku dalam makalah.</p>
  <h4>Definisi &amp; notasi</h4><p>MRT (Machine-Readable Table), Zenodo DOI, Software citation (ASCL), dan data availability statement.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penutupan data: unggah kurva cahaya terdetrend, tabel RV multi-instrumen, dan kurva kontras SG3 sebagai berkas teks MRT → beri tag rilis kode Python di GitHub → hubungkan dengan Zenodo untuk mencetak DOI permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: paket triceratops tidak hanya dikutip lewat makalah Giacalone et al. (2021) tetapi juga kode ASCL-nya (ascl:2002.004) agar versi algoritma yang digunakan jelas terlacak. Latihan: daftarkan tiga isi wajib dalam paragraf Data Availability Statement makalah penemuan TESS.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik kontainerisasi Docker untuk lingkungan perangkat lunak ilmiah.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan nilai integritas dan sains terbuka pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan tautan repositori GitHub sementara atau lokal tanpa DOI arsip jangka panjang (Zenodo/Figshare).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Etika Publikasi, Kepenulisan, Kredit TFOP, dan Sains Terbuka</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aturan sosial, kebijakan kepenulisan resmi misi, dan standar etika ilmiah yang mengatur bagaimana kredit dibagi dalam kolaborasi penemuan eksoplanet modern.</p>
  <details>
  <summary><h3>A. Kebijakan Publikasi Misi TESS dan TFOP Working Group</h3></summary>
  <p><strong>Catatan:</strong> Mengenal aturan resmi yang mengatur penggunaan data pengamatan tindak lanjut dan pengajuan kepenulisan kolaboratif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merangkum kewajiban utama seorang penulis utama ketika menggunakan data yang diunggah anggota TFOP di ExoFOP-TESS.</p>
  <h4>Poin bahasan</h4><p>Rujukan dokumen hidup: TESS Mission Publication Policy (pembaruan Januari 2025) dan TFOP WG Publication Policy (pembaruan Juli 2026) di tess.mit.edu/followup/; aturan penawaran kepenulisan (opt-in authorship) bagi penyedia data SG1–SG5 dan pengulas.</p>
  <h4>Definisi &amp; notasi</h4><p>Opt-in authorship, data release policy, TFOP WG Charter, dan TESS Science Office (TSO).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur komunikasi pra-submit: identifikasi seluruh kontributor data di tab ExoFOP-TESS → hubungi pimpinan subgrup dan pengamat jauh sebelum pengajuan draf (biasanya ≥2–4 minggu) → konfirmasi daftar penulis dan afiliasi resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggunakan kurva cahaya LCOGT atau spektrum TRES dari ExoFOP-TESS tanpa terlebih dulu menghubungi pemilik data dan menawarkan kepenulisan melanggar kode etik kolaborasi TFOP. Latihan: urutkan pihak mana saja yang harus menerima draf makalah sebelum dikirim ke jurnal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengutip pasal hukum hak cipta penerbit jurnal tertentu secara verbatim.</p>
  <h4>Keterkaitan</h4><p>Mengatur secara langsung kerja sama operasional yang dijalani seluruh subgrup pada Bab 5–10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh data di ExoFOP-TESS bebas dipakai tanpa komunikasi kredit sama seperti data mentah publik TESS di MAST.</p>
  </details>

  <details>
  <summary><h3>B. Struktur Daftar Penulis: Lead Author, Arsitek, dan Builder</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana proyek ruang angkasa berskala besar menghargai insinyur, programmer pipa, dan pengamat di balik layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan munculnya puluhan hingga ratusan nama penulis pada makalah penemuan eksoplanet kolaborasi besar.</p>
  <h4>Poin bahasan</h4><p>Pembagian kontribusi: penulis utama & analis, penyedia data observasi tindak lanjut (SG1–SG5), TESS Mission Architects (perancang misi), dan TESS Builders (pembuat pipa/instrumen). Penggunaan taksonomi CRediT untuk transparansi peran.</p>
  <h4>Definisi &amp; notasi</h4><p>CRediT taxonomy (Conceptualization, Investigation, Formal Analysis, Software, Data Curation), Lead/Corresponding Author, dan Architect/Builder lists.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan daftar penulis: urutkan kontributor inti sesuai tingkat peran langsung (1–N) → susun daftar kontributor kolaborasi TFOP & builder secara alfabetis atau sesuai kesepakatan konsorsium → lengkapi pernyataan kontribusi bila diminta jurnal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: makalah katalog dan validasi seperti Guerrero et al. (2021) dan Giacalone et al. (2021) menyertakan tim inti instrumen serta jaringan pengamat global sebagai bentuk penghargaan atas kerja infrastruktur bertahun-tahun. Latihan: bedakan peran Data Curation dan Formal Analysis pada studi kasus TOI-1452 b.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konflik internal penentuan penulis pertama antar-mahasiswa doktoral.</p>
  <h4>Keterkaitan</h4><p>Menjaga keterkaitan harmonis dengan pengakuan relawan citizen science di Bab 15D.</p>
  <h4>Kesalahan umum</h4><p>Menghapus nama pengembang perangkat lunak atau pengamat pendukung hanya untuk membuat daftar penulis terlihat pendek.</p>
  </details>

  <details>
  <summary><h3>C. Tantangan Balapan Publikasi (Scooping) dan Etika Transparansi</h3></summary>
  <p><strong>Catatan:</strong> Menelaah bagaimana komunitas mengelola risiko dua tim meneliti kandidat TOI yang sama secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan langkah komunikasi profesional ketika mendapati tim lain sedang menyiapkan analisis untuk bintang target yang sama.</p>
  <h4>Poin bahasan</h4><p>Keterbukaan data publik TESS membuat duplikasi riset kerap terjadi (misalnya dua makalah independen pada planet populer yang terbit berselang hari); peran fitur deklarasi ketertarikan di ExoFOP serta solusi koordinasi/penggabungan (joint submission).</p>
  <h4>Definisi &amp; notasi</h4><p>Coordinated submission, back-to-back papers, scooping, dan embargo komunikasi media.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur resolusi: saat mengetahui ada tumpang tindih → hubungi pemimpin tim lain secara profesional → pilih salah satu dari dua jalur sehat: (a) menggabungkan dataset menjadi satu makalah lebih kuat, atau (b) mengajukan makalah berurutan (coordinated submission) di jurnal yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem berprofil tinggi seperti TOI-700, berbagai aspek penemuan (validasi sistem, konfirmasi Spitzer, dan analisis iklim) dibagi menjadi makalah seri yang saling melengkapi dan dirilis terkoordinasi. Latihan: tuliskan dua manfaat ilmiah dari menerbitkan dua studi independen yang terkoordinasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sengketa administratif di dewan etika jurnal penerbit.</p>
  <h4>Keterkaitan</h4><p>Sumber: TESS Mission & TFOP WG Publication Policy (tess.mit.edu/followup/, 2025–2026). Mengikat perilaku komunitas pengguna arsip ExoFOP-TESS (Bab 16B) agar saling membangun kepercayaan.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan fakta kesalahan/ketidakcocokan data demi terburu-buru mengunggah draf ke arXiv sebelum tim pesaing.</p>
  </details>

  <details>
  <summary><h3>D. Proses Telaah Sejawat (Peer Review) dan Tanggapan Kritis</h3></summary>
  <p><strong>Catatan:</strong> Mengulas aspek paling umum yang diperiksa oleh reviewer (referee) jurnal astronomi terhadap makalah penemuan eksoplanet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengantisipasi pertanyaan kritis penelaah sejawat terkait parameter bintang, false positive, aktivitas RV, dan batas atas massa.</p>
  <h4>Poin bahasan</h4><p>Fokus evaluasi referee: kecukupan data SG3 terhadap BEB, kebenaran perhitungan lantai galat R_*/M_*, uji konvergensi MCMC, konsistensi model GP versus Keplerian, serta keterbukaan terhadap kemungkinan positif palsu tersisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Referee report, point-by-point response, resubmission, dan arXiv preprint.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tanggapan revisi: tanggapi setiap komentar dengan bukti angka atau uji tambahan → tandai perubahan langsung pada naskah (bold/track changes) → jika menolak saran reviewer, berikan argumen fisis/statistik berbasis sumber primer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: reviewer sering meminta perhitungan ulang batas kontras SG3 atau verifikasi apakah sinyal RV masih bertahan jika titik data epok tertentu dengan aktivitas flare tinggi dihapus (leave-one-out check). Latihan: rancang jawaban ilmiah bila reviewer mempertanyakan klaim 'ocean world' pada planet densitas 5,6 g/cm³.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gaya bahasa surat pengantar redaksi (cover letter) jurnal.</p>
  <h4>Keterkaitan</h4><p>Sumber: TESS Mission & TFOP WG Publication Policy (tess.mit.edu/followup/, 2025–2026). Menutup standar mutu makalah yang pertama kali dirancang pada Bab 1F.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan naskah penemuan ke publikasi media massa sebelum melewati telaah sejawat atau tanpa menyertakan batas ketidakpastian jelas.</p>
  </details>

  <details>
  <summary><h3>E. Komunikasi Sains ke Publik dan Pencegahan Sensasionalisme</h3></summary>
  <p><strong>Catatan:</strong> Membangun kesadaran tanggung jawab astronom dalam menerjemahkan istilah teknis menjadi informasi publik yang akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kalimat rilis berita yang akurat secara ilmiah dari klaim berlebihan tentang 'Bumi kedua' atau 'kehidupan ditemukan'.</p>
  <h4>Poin bahasan</h4><p>Perbedaan makna 'berada di zona layak huni' versus 'dapat dihuni' versus 'berpenghuni'; penyajian jujur rentang galat dan status 'validated' vs 'confirmed'; serta tanggung jawab menjaga kredibilitas jangka panjang bidang eksoplanet.</p>
  <h4>Definisi &amp; notasi</h4><p>Press release embargo, overclaiming, potensi habitabilitas vs biosignature.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit komunikasi publik: pastikan setiap pernyataan tentang planet batuan/air/layak huni menyebutkan syarat asumsi atmosfer → bedakan antara sinyal awal kandidat dan planet terkonfirmasi → tautkan selalu ke makalah sumber asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat melaporkan TOI-700 d atau TOI-1452 b, frasa tepat ialah 'kandidat kuat planet seukuran Bumi di zona layak huni' atau 'kandidat dunia kaya air' — bukan 'planet dengan samudra yang berisi kehidupan'. Latihan: sunting satu judul berita sensasional menjadi akurat dan tetap menarik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strategi pemasaran media sosial lembaga antariksa.</p>
  <h4>Keterkaitan</h4><p>Sumber: TESS Mission & TFOP WG Publication Policy (tess.mit.edu/followup/, 2025–2026). Menjadi jembatan etika antara pencapaian riset Bab 1–16 dan visi masa depan cabang eksoplanet pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kata 'pasti memiliki air cair' untuk setiap planet dengan T_eq di antara 250–300 K tanpa memeriksa ukuran, massa, dan aktivitas bintang induk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Cabang Eksoplanet dan Peta Jalan Pasca-6.000 Planet</h2></summary>
<p><strong>Catatan:</strong> Bab penutup mensintesis seluruh pencapaian cabang Eksoplanet dan Sistem Planet (Buku 17–24) serta memetakan gelombang misi ruang angkasa dekade berikutnya.</p>
  <details>
  <summary><h3>A. Pencapaian Tonggak 6.000 Eksoplanet dan Pergeseran Paradigma</h3></summary>
  <p><strong>Catatan:</strong> Meninjau bagaimana bidang ini berevolusi dari penemuan tunggal penuh skeptisisme menjadi ilmu populasi presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan transisi era penemuan (1995–2010 RV, 2009–2018 Kepler, 2018–2026 TESS & JWST) berdasarkan jenis target dan metode kunci.</p>
  <h4>Poin bahasan</h4><p>Pencapaian resmi NASA Exoplanet Archive melewati 6.000 planet terkonfirmasi pada September 2025 (nasa.gov/universe/exoplanets/), kontribusi TESS (>7.000 kandidat TOI dan ratusan terkonfirmasi hingga 2025+), serta pergeseran fokus dari sekadar 'menghitung' menuju 'membedah atmosfer dan asal-usul'.</p>
  <h4>Definisi &amp; notasi</h4><p>6.000+ confirmed exoplanets (Sep 2025), era demografi versus era karakterisasi, dan rasio konfirmasi TOI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur sintesis tren: bandingkan populasi planet berdasarkan metode penemuan (transit dominan pada jumlah, RV unggul pada massa dekat, direct imaging <100 planet masif muda) → identifikasi celah observasi yang masih kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kurang dari 100 eksoplanet telah dicitrakan secara langsung (direct imaging) karena kontras cahaya ekstrem bintang induk (NASA, 2025), memperlihatkan betapa besarnya ruang pertumbuhan teknologi koronagraf masa depan. Latihan: buat perbandingan ringkas sasaran utama era Kepler versus era TESS.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang kronologi rinci penemuan 51 Pegasi b dan planet awal (materi Buku 17).</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh lintasan cabang Eksoplanet dan Sistem Planet dari Buku 17 sampai Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Menilai jumlah 6.000 planet sudah mewakili secara merata semua jenis planet; populasi orbit jauh seukuran Bumi di bintang mirip Matahari masih nyaris kosong.</p>
  </details>

  <details>
  <summary><h3>B. Peta Jalan Terdekat: PLATO dan Nancy Grace Roman</h3></summary>
  <p><strong>Catatan:</strong> Mengenal misi ruang angkasa besar yang segera melanjutkan estafet TESS untuk mengisi celah populasi yang tersisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan target ilmiah spesifik misi ESA PLATO (analog Bumi sekitar bintang G/K) dan NASA Roman Space Telescope (mikrolensing dan koronagraf).</p>
  <h4>Poin bahasan</h4><p>PLATO: susunan 26 kamera multi-teleskop, fokus pada planet terestrial di zona layak huni bintang mirip Matahari (periode ~1 tahun) plus asteroseismologi presisi tinggi. Roman: survei mikrolensing galaksi untuk planet dingin melampaui garis salju serta demonstrasi koronagraf ruang angkasa.</p>
  <h4>Definisi &amp; notasi</h4><p>PLATO (ESA), Nancy Grace Roman Space Telescope (NASA), asteroseismologi, dan batas snow line.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbandingan arsitektur: petakan setiap misi ke sumbu (periode orbit, massa planet) → perhatikan bagaimana TESS (dekat/pendek), PLATO (sedang/HZ bintang G), dan Roman (dingin/jauh) saling menutup titik buta satu sama lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: asteroseismologi presisi tinggi oleh PLATO dirancang untuk menekan ketidakpastian usia dan radius bintang induk jauh lebih rendah daripada isokron murni, langsung mengatasi kendala error floor Bab 11A. Latihan: misi mana yang paling ideal untuk mencari analog Neptunus di orbit 5 AU?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian jadwal teknis peluncuran atau anggaran negara terbaru.</p>
  <h4>Keterkaitan</h4><p>Sumber: Rauer et al. (2025, Experimental Astronomy 59:26, DOI: 10.1007/s10686-025-09985-9) untuk misi ESA PLATO; NASA/JPL (September 2025, 6.000 confirmed exoplanets). Menghubungkan keterbatasan durasi sektor TESS (Bab 1B) dengan inovasi cakupan panjang misi masa depan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap misi baru akan membuat data arsip TESS tidak lagi relevan; nyatanya baseline lintas-dekade TESS–PLATO akan mengunci ephemeris planet periode panjang.</p>
  </details>

  <details>
  <summary><h3>C. Tantangan Dekade Mendatang: Habitable Worlds Observatory (HWO)</h3></summary>
  <p><strong>Catatan:</strong> Melihat visi jangka panjang pencarian tanda kehidupan langsung pada planet mirip Bumi di bintang mirip Matahari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan teknis mengapa deteksi langsung analog Bumi membutuhkan lompatan teknologi koronagraf kontras ekstrem (10⁻¹⁰).</p>
  <h4>Poin bahasan</h4><p>Konsep misi NASA Habitable Worlds Observatory (HWO) yang disebut sebagai kelanjutan pencapaian 6.000 planet (nasa.gov/universe/exoplanets/), target survei pencitraan langsung ~25 planet berpotensi layak huni, serta peran katalog RV presisi tinggi ekstrem (EPRV) pra-misi.</p>
  <h4>Definisi &amp; notasi</h4><p>HWO (Habitable Worlds Observatory), kontras fluks 10⁻¹⁰, dan EPRV (Extreme Precision Radial Velocity ~10 cm/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi tantangan: hitung rasio kecerlangan antara Bumi dan Matahari di optik (~10⁻¹⁰ pada pemisahan sudut 0,1″ di jarak 10 pc) → bandingkan terhadap batas kontras pencitraan darat SG3 saat ini (~10⁻³–10⁻⁴).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kontras 10⁻¹⁰ setara memotret kunang-kunang yang terbang beberapa sentimeter di samping lampu sorot stadion dari jarak ratusan kilometer — membutuhkan stabilitas cermin ruang angkasa skala pikometer. Latihan: mengapa target HWO harus diidentifikasi dan dipetakan orbitnya lebih dulu melalui EPRV?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail politik pendanaan Decadal Survey Astro2020.</p>
  <h4>Keterkaitan</h4><p>Sumber: NASA/JPL (September 2025, 6.000 confirmed exoplanets); Rauer et al. (2025, Experimental Astronomy 59:26). Menutup busur evolusi presisi deteksi yang dimulai dari seleksi target TIC Bab 2 hingga misi pencitraan langsung masa depan.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan karakterisasi atmosfer planet dingin dekat di sekitar bintang G menggunakan HWO dengan spektroskopi transmisi kerdil M di JWST.</p>
  </details>

  <details>
  <summary><h3>D. Integrasi Lintas Disiplin dalam Riset Eksoplanet Modern</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa buku penutup ini menegaskan kebutuhan kolaborasi fisika, kimia, geologi, statistik, dan ilmu komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi lima keahlian lintas disiplin yang menyatu dalam satu makalah penemuan dan karakterisasi modern.</p>
  <h4>Poin bahasan</h4><p>Sinergi Astrofisika Observasional (SG1–SG5), Ilmu Statistik & AI (TRICERATOPS, GP, neural networks), Fisika/Kimia Interior & Atmosfer (EOS, fotokimia), Geologi Planet, serta Komputasi Terbuka & Reproduksibilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Interdisiplinaritas, alur kerja kolaboratif modern, dan literasi data terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan keahlian: ambil satu proyek penemuan (seperti TOI-1452 b) → petakan setiap tahap dari kurva cahaya hingga kesimpulan interior ke disiplin ilmu pendukung utamanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memisahkan sinyal RV 3,6 m/s pada TOI-1452 b menuntut keahlian optik instrumen inframerah sekaligus pemodelan statistik Gaussian Process tingkat lanjut — bukan hanya astronomi klasik. Latihan: bidang apa yang paling menjanjikan untuk kontribusi peneliti muda Indonesia dalam kolaborasi TFOP global?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurikulum program studi universitas secara administratif.</p>
  <h4>Keterkaitan</h4><p>Sumber: NASA HEASARC / TESS Science Support Center (heasarc.gsfc.nasa.gov/docs/tess/tfop.html); NASA/JPL (September 2025, 6.000 confirmed exoplanets). Menghubungkan cabang Astrofisika dengan bidang lain di repository Stepping-Stone (Matematika, Fisika Statistik, Ilmu Komputer, Kimia).</p>
  <h4>Kesalahan umum</h4><p>Menganggap penelitian eksoplanet hanya dapat dilakukan oleh pemilik teleskop raksasa; faktanya analisis arsip publik dan validasi statistik terbuka bagi seluruh dunia.</p>
  </details>

  <details>
  <summary><h3>E. Sintesis Akhir Cabang Eksoplanet dan Sistem Planet</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan benang merah konseptual dari delapan buku dalam rumpun Eksoplanet dan Sistem Planet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan bagaimana konsep Buku 17–24 membentuk pemahaman utuh mulai dari sejarah, metode deteksi, atmosfer, habitabilitas, evolusi, hingga publikasi.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi fungsi unik tiap buku: Buku 17 (peta & sejarah), Buku 18 (transit), Buku 19 (RV), Buku 20 (metode pelengkap), Buku 21 (atmosfer), Buku 22 (habitabilitas), Buku 23 (pembentukan & evolusi), dan Buku 24 (integrasi kandidat hingga publikasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta pengetahuan rumpun Eksoplanet dan Sistem Planet (Buku 17–24).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tinjauan akhir: buat daftar cek mandiri apakah pembaca mampu merancang alur pembuktian lengkap dari satu sinyal kurva cahaya baru di ExoFOP hingga draf makalah siap submit tanpa kehilangan satu pun gerbang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang peneliti yang menguasai alur Buku 24 tahu tepat kapan harus menggunakan rumus kedalaman Buku 18, kapan menghitung amplitudo K dari Buku 19, kapan meminta validasi TRICERATOPS, dan kapan menulis etika kredit TFOP yang benar. Latihan: pilih satu TOI aktif berstatus PC di ExoFOP-TESS dan rancang peta jalan verifikasinya hingga publikasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penjelasan teoretis mendetail dari masing-masing buku tetangga (17–23).</p>
  <h4>Keterkaitan</h4><p>Sumber: Guerrero et al. (2021, ApJS 254, 39); NASA/JPL (September 2025, 6.000 confirmed exoplanets). Menjadi simpul penutup seluruh rumpun Eksoplanet dan Sistem Planet di Cabang 01 (Astrofisika, Kosmologi, dan Relativitas).</p>
  <h4>Kesalahan umum</h4><p>Berhenti membaca pada tahap penemuan sinyal tanpa memahami tanggung jawab penuh validasi, pengarsipan reproduksibel, dan etika komunikasi ilmiah.</p>
  </details>
</details>


<h2>Daftar Pustaka Kunci</h2>
<ol>
  <li>Ricker, G. R., et al. (2015). Transiting Exoplanet Survey Satellite. <em>Journal of Astronomical Telescopes, Instruments, and Systems</em>, 1(1), 014003. DOI: 10.1117/1.JATIS.1.1.014003.</li>
  <li>Guerrero, N. M., et al. (2021). The TESS Objects of Interest Catalog from the TESS Prime Mission. <em>The Astrophysical Journal Supplement Series</em>, 254, 39. arXiv:2103.12538.</li>
  <li>Giacalone, S., Dressing, C. D., Jensen, E. L. N., Collins, K. A., et al. (2021). Vetting of 384 TESS Objects of Interest with TRICERATOPS and Statistical Validation of 12 Planet Candidates. <em>The Astronomical Journal</em>, 161, 24. Kode: ascl:2002.004.</li>
  <li>Giacalone, S., et al. (2025). Validation of TESS Planet Candidates with Multicolor Transit Photometry and TRICERATOPS+. <em>The Astronomical Journal</em>, 170(3), 148. DOI: 10.3847/1538-3881/ade68b.</li>
  <li>Morton, T. D. (2015). VESPA: False positive probabilities calculator. <em>Astrophysics Source Code Library</em>, ascl:1503.011.</li>
  <li>Mistry, P., Prasad, A., Maity, M., et al. (2024). VaTEST III: Validation of eight potential super-earths from TESS data. <em>Publications of the Astronomical Society of Australia</em>, 41, e030. DOI: 10.1017/pasa.2024.29.</li>
  <li>Gilbert, E. A., et al. (2020). The First Habitable-zone Earth-sized Planet from TESS. I. Validation of the TOI-700 System. <em>The Astronomical Journal</em>, 160, 116.</li>
  <li>Gilbert, E. A., et al. (2023). A Second Earth-Sized Planet in the Habitable Zone of the M Dwarf, TOI-700. <em>The Astrophysical Journal Letters</em>, 944, L35.</li>
  <li>Cadieux, C., et al. (2022). TOI-1452 b: SPIRou and TESS reveal a super-Earth in a temperate orbit transiting an M4 dwarf. <em>The Astronomical Journal</em>, 164, 96. DOI: 10.3847/1538-3881/ac7cea.</li>
  <li>Eisner, N. L., Barragán, O., Aigrain, S., et al. (2020). Planet Hunters TESS I: TOI 813, a subgiant hosting a transiting Saturn-sized planet on an 84-day orbit. <em>Monthly Notices of the Royal Astronomical Society</em>, 494(1), 750–763. DOI: 10.1093/mnras/staa138.</li>
  <li>Eisner, N. L., et al. (2021). Planet Hunters TESS II: findings from the first two years of TESS. <em>Monthly Notices of the Royal Astronomical Society</em>, 501(4), 4669–4690. DOI: 10.1093/mnras/staa3739.</li>
  <li>NASA HEASARC / TESS Science Support Center. TESS Follow-up Observing Program (TFOP). <a href="https://heasarc.gsfc.nasa.gov/docs/tess/tfop.html">https://heasarc.gsfc.nasa.gov/docs/tess/tfop.html</a>.</li>
  <li>MIT TESS Follow-up Observing Program (TFOP) &amp; Publication Policy (dokumentasi hidup TFOP Working Group, diakses Desember 2026). <a href="https://tess.mit.edu/followup/">https://tess.mit.edu/followup/</a>.</li>
  <li>NASA / JPL (September 2025). NASA's Tally of Planets Outside Our Solar System Reaches 6,000. <a href="https://www.nasa.gov/universe/exoplanets/nasas-tally-of-planets-outside-our-solar-system-reaches-6000/">https://www.nasa.gov/universe/exoplanets/nasas-tally-of-planets-outside-our-solar-system-reaches-6000/</a>.</li>
  <li>Rauer, H., Aerts, C., Cabrera, J., et al. (2025). The PLATO mission. <em>Experimental Astronomy</em>, 59(3), Article 26. DOI: 10.1007/s10686-025-09985-9.</li>
  <li>Wenger, M., Ochsenbein, F., Egret, D., et al. (2000). The SIMBAD astronomical database. <em>Astronomy and Astrophysics Supplement Series</em>, 143(1), 9–22. DOI: 10.1051/aas:2000332.</li>
  <li>Ochsenbein, F., Bauer, P., &amp; Marcout, J. (2000). The VizieR database of astronomical catalogues. <em>Astronomy and Astrophysics Supplement Series</em>, 143, 23–32.</li>
</ol>
