<h1>Mikroskopi Elektron: SEM dan TEM untuk Morfologi</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> Membahas prinsip fisika dan praktik karakterisasi mikrostruktur menggunakan mikroskop elektron pemindai (SEM) dan mikroskop elektron transmisi (TEM/STEM), meliputi optika elektron, interaksi elektron-materi, mekanisme kontras citra, difraksi elektron area terpilih (SAED), analisis morfologi partikel dan permukaan, serta persiapan sampel tipis dan interpretasi artefak. Tidak mencakup difraksi sinar-X dan neutron secara mendalam (Buku 01–03), teori cacat kristal dan dislokasi (Buku 04), kuasikristal (Buku 05), maupun spektroskopi fotoelektron (XPS) atau mikroskopi gaya atom (AFM).</p>

<p><strong>Daftar Rujukan Utama:</strong> Williams, D. B., &amp; Carter, C. B. (2009). Transmission Electron Microscopy: A Textbook for Materials Science (ed. ke-2). Springer. Goldstein, J. I., Newbury, D. E., Michael, J. R., Ritchie, N. W. M., Scott, J. H. J., &amp; Joy, D. C. (2018). Scanning Electron Microscopy and X-Ray Microanalysis (ed. ke-4). Springer. Reimer, L., &amp; Kohl, H. (2008). Transmission Electron Microscopy: Physics of Image Formation (ed. ke-5). Springer. Fultz, B., &amp; Howe, J. M. (2013). Transmission Electron Microscopy and Diffractometry of Materials (ed. ke-4). Springer. Egerton, R. F. (2011). Electron Energy-Loss Spectroscopy in the Electron Microscope (ed. ke-3). Springer.</p>

<details>
<summary><h2>Bab 1: Peta dan Batas Resolusi Mikroskopi Elektron</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan alasan fisis penggunaan berkas elektron menggantikan cahaya tampak untuk menembus batas difraksi Abbe hingga resolusi sub-angstrom.</p>

  <details>
  <summary><h3>A. Mengapa Elektron Menggantikan Cahaya Tampak</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan panjang gelombang de Broglie elektron energi keV terhadap panjang gelombang cahaya tampak (400-700 nm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang gelombang relativistik elektron pada tegangan pemercepat 10 kV, 100 kV, 200 kV, dan 300 kV.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus de Broglie relativistik: lambda = h / sqrt(2 m_0 e V * (1 + e V / (2 m_0 c^2))).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi diam elektron m_0 c^2 = 511 keV; h = 6,626 x 10^(-34) J*s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan tegangan pemercepat V dalam volt; (2) periksa koreksi relativistik eV / (2 m_0 c^2); (3) hitung lambda dalam pikometer (pm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada TEM 200 kV, koreksi relativistik 1 + 200/1022 = 1,196 menghasilkan panjang gelombang elektron lambda = 2,508 pm (0,00251 nm), sekitar 200.000 kali lebih pendek daripada cahaya hijau 550 nm! Latihan: Mengapa tegangan 200 kV wajib memakai rumus relativistik, bukan non-relativistik? Jawaban: Karena v/c mencapai 0,695 sehingga galat rumus non-relativistik mencapai hampir 10%.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian difraksi sinar-X (XRD) dibahas terpisah pada Blueprint Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 1; Goldstein dkk. (2018), Bab 1; lanjut ke Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan batas resolusi praktis mikroskop elektron langsung sama dengan panjang gelombang de Broglie (sebenarnya dibatasi oleh aberasi lensa).</p>
  </details>

  <details>
  <summary><h3>B. Batas Difraksi Rayleigh dan Sudut Semi-Bukaan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan resolusi spasial d_min terhadap panjang gelombang lambda dan sudut bukaan objektif beta (NA).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas resolusi teoretis difraksi pada SEM dan TEM.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria Rayleigh: d = 0,61 * lambda / (n sin beta) ~ 0,61 * lambda / beta (untuk sudut kecil).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aberasi sferis memaksa beta sangat kecil (~5-20 mrad pada TEM konvensional).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan panjang gelombang lambda; (2) evaluasi sudut bukaan objektif beta [rad]; (3) bandingkan d_difraksi terhadap d_aberasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada TEM 200 kV (lambda = 2,51 pm) dengan beta = 10 mrad (0,01 rad), batas difraksi Rayleigh saja memberi d = 0,61 * 2,51 / 0,01 = 153 pm (0,153 nm). Latihan: Mengapa memperbesar bukaan objektif tanpa korektor aberasi justru memperburuk resolusi? Jawaban: Karena aberasi sferis meningkat sebanding dengan beta^3!</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian optimasi aberasi sferis dan korektor C_s dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 1 dan Bab 6; dari Bab 1.A ke Bab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap memperbesar pembesaran digital (magnification) otomatis meningkatkan resolusi nyata.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan Paradigma SEM vs TEM</h3></summary>
  <p><strong>Catatan:</strong> Membedakan arsitektur pancaran, ketebalan sampel, sinyal yang dikumpulkan, dan informasi yang diperoleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih SEM atau TEM secara tepat sesuai pertanyaan karakterisasi material.</p>
  <h4>Poin bahasan</h4>
  <p>SEM (1-30 kV, pindai berkas fokus, elektron pantul/sekunder, sampel ruah); TEM (80-300 kV, transmisi berkas paralel/konvergen, sampel ultra-tipis &lt; 100 nm).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi tipikal: SEM ~ 1 nm; TEM/STEM modern ~ 0,05 nm (50 pm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan apakah informasi yang dicari berupa topografi permukaan 3D atau struktur kristal internal; (2) cek ketebalan sampel yang memungkinkan; (3) pilih mode instrumen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk melihat morfologi permukaan patahan baja berdiameter 1 cm, SEM adalah pilihan utama; untuk mengamati batas butir atomik atau dislokasi di dalam butir, diperlukan TEM pada irisan tipis &lt; 100 nm. Latihan: Mengapa sampel TEM harus jauh lebih tipis daripada sampel SEM? Jawaban: Agar elektron dapat menembus sampel dengan hamburan jamak minimal (mean free path elektron terbatas).</p>
  <h4>Batas Cakupan</h4>
  <p>Persiapan sampel ultra-tipis (FIB, ion milling) dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 1; Goldstein dkk. (2018), Bab 1; dari Bab 1.B ke Bab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengukur ketebalan film tipis 5 nm dari citra topografi permukaan SEM standar tanpa potongan melintang (cross-section).</p>
  </details>

  <details>
  <summary><h3>D. Kedalaman Fokus (Depth of Field) yang Sangat Besar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa citra SEM tampak tajam secara serentak pada permukaan kasar yang sangat berundak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kedalaman fokus D_f dari resolusi d dan sudut konvergensi alpha.</p>
  <h4>Poin bahasan</h4>
  <p>D_f ~ d / alpha (dengan alpha = sudut semi-konvergensi berkas elektron ~ mrad).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena alpha ratusan kali lebih kecil dari lensa optik, D_f SEM ratusan kali lebih besar dari mikroskop optik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil ukuran piksel/resolusi target d pada perbesaran tertentu; (2) bagi dengan sudut semi-konvergensi alpha; (3) bandingkan dengan tinggi relief sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SEM dengan d = 10 nm dan sudut konvergensi alpha = 5 mrad (0,005 rad), kedalaman fokus mencapai D_f = 10 nm / 0,005 = 2 mikrometer (jauh lebih besar dari mikroskop optik pada perbesaran setara!). Latihan: Bagaimana cara memperbesar kedalaman fokus SEM lebih lanjut? Jawaban: Memperkecil diameter bukaan objektif atau memperbesar jarak kerja (working distance, WD).</p>
  <h4>Batas Cakupan</h4>
  <p>Konsekuensi jarak kerja terhadap resolusi dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 5; dari Bab 1.C ke Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap memperbesar jarak kerja (WD) juga mempertajam resolusi lateral (justru menurunkan resolusi karena C_s membesar).</p>
  </details>

  <details>
  <summary><h3>E. Sejarah Singkat Pengembangan Mikroskopi Elektron</h3></summary>
  <p><strong>Catatan:</strong> Meninjau tonggak sejarah dari lensa elektromagnetik Busch (1926) dan TEM pertama Ruska (1931) hingga korektor C_s (1998).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan lompatan resolusi per dekade terhadap inovasi perangkat keras utama.</p>
  <h4>Poin bahasan</h4>
  <p>Ruska &amp; Knoll (1931, TEM pertama, Nobel 1986); von Ardenne/Oatley (SEM komersial 1965); Haider/Rose/Krivanek (korektor aberasi C_s 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Revolusi korektor aberasi berhasil menembus batas 1 Angstrom (~50 pm pada 300 kV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Telusuri evolusi sumber elektron (W hairpin -&gt; LaB_6 -&gt; FEG); (2) hubungkan dengan lonjakan kecerahan (brightness); (3) tandai era kamera deteksi langsung elektron (DED).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peralihan dari filamen tungsten (W) ke Field Emission Gun (FEG) meningkatkan kecerahan sumber elektron lebih dari 1000 kali lipat, memungkinkan pencitraan atomik dan spektroskopi EELS sub-nanometer. Latihan: Siapa peraih Nobel Fisika 1986 untuk penemuan mikroskop elektron transmisi? Jawaban: Ernst Ruska.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rincian sejarah paten komersial instrumen.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 1; dari Bab 1.D ke Bab 1.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mikroskop elektron pertama langsung mencapai resolusi atomik (resolusi awal 1931 masih di bawah mikroskop optik terbaik).</p>
  </details>

  <details>
  <summary><h3>F. Peta Blok 18 Bab Buku 06</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan alur 18 bab (91 subbab) buku Mikroskopi Elektron: SEM dan TEM untuk Morfologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membantu pembaca menavigasi jalur dari optik elektron ke interaksi berkas-materi, SEM/EDS, TEM/SAED/HRTEM, dan analisis material.</p>
  <h4>Poin bahasan</h4>
  <p>Blok I Fondasi, Sumber &amp; Optik Elektron (Bab 1-5, 26 subbab); Blok II Mikroskopi Elektron Pindai (SEM) &amp; EDS (Bab 6-9, 20 subbab); Blok III Mikroskopi Elektron Transmisi (TEM), Difraksi &amp; HRTEM (Bab 10-14, 25 subbab); Blok IV Preparasi Sampel, Aplikasi, Latihan &amp; Sintesis (Bab 15-18, 20 subbab).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi bab: Bab X.Y merujuk subbab Y dalam Bab X; total 18 bab dan 91 subbab.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pahami fisika lensa magnetik dan interaksi elektron-materi di Blok I; (2) kuasai SE/BSE/EDS pada Blok II; (3) bedah mode BF/DF, SAED, HRTEM, dan STEM di Blok III; (4) terapkan ke preparasi sampel dan studi kasus morfologi di Blok IV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembaca yang hanya mengoperasikan SEM/EDS di laboratorium industri dapat langsung memfokuskan diri pada Blok I (Bab 1-4) dan Blok II (Bab 6-9). Latihan: Di blok mana teknik preparasi Focused Ion Beam (FIB) dibahas? Jawaban: Blok IV (Bab 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas difraksi sinar-X (XRD) sesuai batas cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009); Goldstein dkk. (2018); dari Bab 1.E ke Bab 2.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati Bab 4 (Interaksi Elektron-Materi) sebelum menafsirkan citra SE, BSE, atau spektrum EDS.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Sumber Elektron dan Sistem Vakum</h2></summary>
<p><strong>Catatan:</strong> Membahas cara membangkitkan berkas elektron ber-kecerahan tinggi dan menjaga lintasan bebas hamburan gas di dalam kolom.</p>

  <details>
  <summary><h3>A. Emisi Termionik: Filamen Tungsten (W) dan LaB_6</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip kerja emisi termionik berdasarkan hukum Richardson-Dushman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan fungsi kerja phi, suhu operasi, kecerahan, dan umur pakai filamen W vs LaB_6.</p>
  <h4>Poin bahasan</h4>
  <p>J = A T^2 exp(-phi / (k_B T)); W (phi = 4,5 eV, T ~ 2800 K); LaB_6 (phi = 2,7 eV, T ~ 1800 K).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecerahan beta [A / (cm^2 . sr)]: W ~ 10^5, LaB_6 ~ 10^6 (sekitar 10x lebih terang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan fungsi kerja phi dan suhu operasi; (2) evaluasi kerapatan arus J; (3) sesuaikan kebutuhan tingkat vakum (10^(-5) Pa untuk W vs 10^(-6) Pa untuk LaB_6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena fungsi kerja LaB_6 jauh lebih rendah (2,7 eV vs 4,5 eV), kristal LaB_6 memancarkan arus 10 kali lebih terang pada suhu 1000 K lebih rendah dengan sebaran energi berkas lebih sempit (~1,5 eV vs ~3 eV). Latihan: Mengapa filamen tungsten akhirnya putus? Jawaban: Akibat penguapan (sublimasi) logam secara perlahan pada suhu ~2800 K yang menipiskan kawat hingga putus.</p>
  <h4>Batas Cakupan</h4>
  <p>Peralatan kontrol tegangan tinggi sumber daya tidak dibahas secara elektronika.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 5; Goldstein dkk. (2018), Bab 5; lanjut ke Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan filamen LaB_6 pada vakum buruk milik filamen tungsten (akan meracuni dan merusak kristal LaB_6!).</p>
  </details>

  <details>
  <summary><h3>B. Emisi Medan: Cold-FEG dan Schottky FEG</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan sumber elektron paling terang yang memanfaatkan penerowongan kuantum akibat medan listrik ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kelebihan dan keterbatasan Cold-FEG terhadap Schottky FEG (ZrO/W).</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Fowler-Nordheim; jari-jari ujung jarum r_tip ~ 10-100 nm; medan E &gt; 10^9 V/m.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecerahan beta: Cold-FEG ~ 10^8 - 10^9 A/(cm^2 . sr); sebaran energi Delta E ~ 0,3 eV (Cold) vs ~ 0,7 eV (Schottky).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih Cold-FEG untuk spektroskopi EELS resolusi energi ekstrem; (2) pilih Schottky FEG untuk kestabilan arus tinggi dan EDS; (3) jaga vakum ultra-tinggi (~10^(-8) - 10^(-9) Pa).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ujung jarum tungsten tajam berjari-jari 100 nm dengan tegangan ekstraksi 4 kV, medan listrik permukaan mencapai orde E ~ V / (5 r) = 4000 / 5e-7 = 8 x 10^9 V/m, cukup kuat untuk menipiskan penghalang potensial agar elektron menerobos secara kuantum! Latihan: Mengapa Cold-FEG membutuhkan proses 'flashing' berkala? Jawaban: Untuk menguapkan molekul gas sisa yang menempel di ujung jarum dan menurunkan arus emisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian desain monokromator energi elektron disinggung singkat di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 5; dari Bab 2.A ke Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Cold-FEG selalu lebih stabil arus jangka panjangnya dibandingkan Schottky FEG.</p>
  </details>

  <details>
  <summary><h3>C. Kecerahan (Brightness), Koherensi, dan Sebaran Energi</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter kualitas utama berkas elektron yang membatasi resolusi dan kontras interferensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang koherensi spasial L_c dari sudut sumber efektif.</p>
  <h4>Poin bahasan</h4>
  <p>beta = I_beam / (Area * Omega) [A/(cm^2 sr)]; kecerahan tereduksi beta_r = beta / V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang koherensi spasial L_c = lambda / (2 alpha_s); koherensi temporal sebanding dengan E_0 / Delta E.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan arus berkas dan luas fokus; (2) evaluasi sudut setengah bukaan sumber alpha_s; (3) nilai apakah cukup koheren untuk HRTEM / holografi elektron.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumber FEG dengan Delta E = 0,3 eV pada energi berkas 200 keV memiliki rasio monokromatisitas Delta E / E_0 = 1,5 x 10^(-6), menghasilkan koherensi temporal sangat tinggi untuk pencitraan HRTEM atomik. Latihan: Mengapa menaikkan arus kondensor justru memperkecil koherensi spasial? Jawaban: Karena sudut divergensi berkas alpha_s harus diperbesar untuk menampung lebih banyak elektron dari sumber.</p>
  <h4>Batas Cakupan</h4>
  <p>Holografi elektron off-axis tidak dibahas mendalam pada buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 5; dari Bab 2.B ke Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kecerahan beta dapat diperbesar oleh lensa kondensor (kecerahan bersifat kekal menurut teorema Liouville!).</p>
  </details>

  <details>
  <summary><h3>D. Kebutuhan Vakum Tinggi (HV) dan Ultra-Tinggi (UHV)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jalan bebas rata-rata (mean free path) elektron di udara dan menjelaskan kebutuhan pompa berbeda tiap ruang kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih kombinasi pompa mekanis, turbomolekular, difusi, dan ion getter untuk sistem vakum bertingkat.</p>
  <h4>Poin bahasan</h4>
  <p>Jalan bebas rata-rata lambda_mfp ~ 0,066 / P [Pa] mm (pada udara suhu ruang).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat vakum: ruang sampel SEM ~ 10^(-4) Pa; ruang sampel TEM ~ 10^(-5) Pa; ruang FEG ~ 10^(-8) - 10^(-9) Pa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung lambda_mfp pada tekanan tertentu; (2) pastikan lambda_mfp &gt;&gt; panjang kolom (~1 m); (3) terapkan differential pumping aperture antara gun dan chamber.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tekanan 10^(-4) Pa, jalan bebas rata-rata molekul udara mencapai ~660 m (jauh melampaui panjang kolom ~1 m), mencegah hamburan berkas elektron oleh gas sekaligus menekan kontaminasi karbon. Latihan: Mengapa sampel biologis basah dapat diamati pada SEM vakum rendah (ESEM)? Jawaban: Karena ESEM memakai tekanan ruang sampel ~100-1000 Pa dengan bukaan differential pumping yang mempertahankan vakum tinggi di ruang sumber elektron.</p>
  <h4>Batas Cakupan</h4>
  <p>Operasi detektor gas sekunder (GSED) pada ESEM dibahas singkat pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 5; Williams &amp; Carter (2009), Bab 5; dari Bab 2.C ke Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan sampel organik volatil/berair ke dalam ruang TEM vakum tinggi tanpa dikeringkan atau dibekukan (cryo).</p>
  </details>

  <details>
  <summary><h3>E. Kontaminasi Karbon akibat Radiasi Berkas (Beam-Induced)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembentukan bercak gelap persegi (raster burn) akibat polimerisasi hidrokarbon sisa oleh berkas elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan protokol pembersihan plasma dan cold-trap nitrogen cair untuk mencegah kontaminasi.</p>
  <h4>Poin bahasan</h4>
  <p>Molekul hidrokarbon di permukaan bermigrasi ke area teriradiasi dan terikat silang menjadi karbon amorf.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cold finger (perangkap N_2 cair) di dekat sampel TEM mengkondensasikan uap air dan hidrokarbon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bersihkan sampel dengan plasma O_2/Ar sebelum masuk kolom; (2) isi cold-trap N_2 cair (TEM); (3) hindari fokus berkas terlalu lama pada satu titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada perbesaran sangat tinggi (&gt;100.000x) di SEM, pemindaian berulang pada satu kotak kecil sering menghasilkan lapisan karbon gelap yang menutupi detail permukaan dan menurunkan resolusi. Latihan: Mengapa pendinginan sampel dengan N_2 cair atau baking UHV mengurangi laju kontaminasi? Jawaban: Karena menurunkan tekanan uap dan mobilitas permukaan molekul hidrokarbon sisa.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur cryo-EM untuk sampel protein berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 10; Goldstein dkk. (2018), Bab 20; dari Bab 2.D ke Bab 3.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kotak hitam hasil kontaminasi berkas adalah lubang yang menembus sampel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Optik Elektron, Lensa Magnetik, dan Aberasi</h2></summary>
<p><strong>Catatan:</strong> Membahas cara medan magnet melengkungkan dan memfokuskan lintasan elektron serta empat aberasi intrinsik utama.</p>

  <details>
  <summary><h3>A. Prinsip Lensa Elektromagnetik (Gaya Lorentz)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan aksi pemfokusan kumparan solenoida berpelindung besi (pole piece) menggunakan gaya Lorentz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan rotasi citra magnetik akibat komponen medan radial B_r dan aksial B_z.</p>
  <h4>Poin bahasan</h4>
  <p>F = -e (v x B); panjang fokus 1/f = (e / (8 m_0 V*)) integral B_z^2 dz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuat lensa dapat diubah halus hanya dengan mengubah arus listrik kumparan (tidak perlu menggeser lensa secara fisik!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Terapkan gaya Lorentz pada elektron off-axis; (2) hitung panjang fokus f dari tegangan pemercepat V* dan arus I^2; (3) perhitungkan sudut rotasi Larmor theta_rot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lensa magnetik, menaikkan tegangan pemercepat V* sebesar 2 kali lipat tanpa mengubah arus kumparan membuat panjang fokus f menjadi ~2 kali lebih panjang (fokus lebih lemah). Latihan: Mengapa citra dan pola difraksi TEM ikut berputar saat perbesaran diubah? Jawaban: Karena elektron menempuh lintasan spiral di dalam medan magnet aksial B_z.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail desain kurva jenuh pole-piece besi-kobalt berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 6; lanjut ke Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fokus lensa magnetik mengubah magnifikasi tanpa memutar orientasi citra.</p>
  </details>

  <details>
  <summary><h3>B. Aberasi Sferis (C_s) dan Radius Cakram Kebingungan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cacat lensa terpenting pada mikroskop elektron: sinar jauh dari sumbu (sudut beta besar) terfokus lebih pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung radius cakram kebingungan d_s akibat koefisien aberasi sferis C_s.</p>
  <h4>Poin bahasan</h4>
  <p>d_s = 0,5 * C_s * beta^3 (pada bidang fokus optimal Gaussian/disk of least confusion).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai C_s lensa objektif TEM konvensional ~ 0,5 - 2,0 mm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil nilai C_s objektif dari spesifikasi alat; (2) evaluasi sudut bukaan beta; (3) seimbangkan suku difraksi (0,61 lambda/beta) terhadap suku aberasi sferis (0,5 C_s beta^3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk TEM 200 kV (lambda = 2,51 pm) dengan C_s = 1,0 mm, sudut optimal beta_opt ~ (lambda / C_s)^(1/4) = (2,51e-12 / 1e-3)^(1/4) = 7,08 mrad, menghasilkan batas resolusi ~ 0,22 nm (2,2 Angstrom). Latihan: Mengapa lensa elektromagnetik bulat simetris tanpa korektor selalu memiliki C_s &gt; 0? Jawaban: Sesuai teorema Scherzer (1936) untuk medan bebas muatan ruang dan statis.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi C_s dengan multipol hexapole/quadrupole-octupole dibahas di Bab 3.E.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 6; dari Bab 3.A ke Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memperkecil sudut beta selalu menaikkan resolusi tanpa batas (pada beta terlalu kecil, difraksi mendominasi!).</p>
  </details>

  <details>
  <summary><h3>C. Aberasi Kromatik (C_c) dan Ketidakstabilan Energi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran titik fokus bagi elektron yang memiliki variasi energi Delta E akibat sumber maupun hamburan tak-elastik sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung cakram kebingungan kromatik d_c = C_c * (Delta E / E_0) * beta.</p>
  <h4>Poin bahasan</h4>
  <p>d_c = C_c * (Delta E / E_0) * beta; nilai tipikal C_c ~ 1-2 mm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor Delta E dapat berasal dari sumber termionik (1-3 eV) atau rugi energi plasmon/ionisasi di sampel tebal (10-30 eV!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil koefisien C_c dan tegangan pemercepat E_0; (2) estimasi lebar energi sumber + rugi sampel; (3) hitung d_c dan bandingkan terhadap d_s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sampel tebal TEM 200 kV yang memberi Delta E = 20 eV (Delta E / E_0 = 10^(-4)) dengan C_c = 1,5 mm dan beta = 10 mrad, d_c = 1,5e-3 * 1e-4 * 0,01 = 1,5 nm (merusak resolusi atomik!). Latihan: Mengapa filter energi (in-column Omega filter) sangat meningkatkan ketajaman citra TEM sampel agak tebal? Jawaban: Karena membuang elektron yang telah kehilangan energi sehingga menekan Delta E -&gt; ~0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemanfaatan rugi energi untuk EELS disinggung pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 6; dari Bab 3.B ke Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontribusi ketebalan sampel terhadap Delta E dan aberasi kromatik.</p>
  </details>

  <details>
  <summary><h3>D. Astigmatisme dan Prosedur Koreksi Stigmator</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cacat asimetri lensa yang memfokuskan berkas secara berbeda pada dua bidang ortogonal (meridional vs sagital).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali ciri astigmatisme pada citra SEM dan pada pola FFT (cincin Thon) HRTEM.</p>
  <h4>Poin bahasan</h4>
  <p>d_a = Delta f_a * beta; dikoreksi memakai kumparan kuadrupol (stigmator) X dan Y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fokus tepat tanpa astigmatisme, citra bergerak simetris keluar-masuk fokus tanpa 'bergeser arah'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Lakukan overfocus dan underfocus perlahan; (2) amati apakah detail citra memanjang di dua arah tegak lurus; (3) atur stigmator X/Y hingga cincin FFT berbentuk lingkaran sempurna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada film karbon amorf tipis di TEM, pola FFT yang berbentuk elips menandakan adanya astigmatisme objektif; penyetelan stigmator mengubah elips menjadi lingkaran konsentris sempurna. Latihan: Apa penyebab paling umum astigmatisme muncul tiba-tiba selama operasi SEM/TEM? Jawaban: Kontaminasi muatan dielektrik pada tepi lubang bukaan objektif (aperture).</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi koma aksial tingkat lanjut dibahas di manual korektor aberasi.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 5; Williams &amp; Carter (2009), Bab 6; dari Bab 3.C ke Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menghilangkan astigmatisme hanya dengan memutar kenop fokus utama.</p>
  </details>

  <details>
  <summary><h3>E. Korektor Aberasi Sferis (C_s Corrector) dan Resolusi Sub-Angstrom</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana elemen lensa non-bulat (hexapole / quadrupole-octupole) menembus batas teorema Scherzer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan resolusi probe STEM/TEM sebelum dan sesudah koreksi C_s.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan C_s ~ 0 (hingga beberapa mikrometer), sudut bukaan beta dapat diperbesar menjadi 25-35 mrad.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi turun dari ~0,20 nm ke ~0,05 nm (50 pm pada 300 kV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi apakah korektor dipasang di sistem pembentuk probe (STEM) atau pencitraan (TEM); (2) atur sudut bukaan optimal besar; (3) pantau stabilitas ruang bebas getaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada STEM terkoreksi-C_s 200 kV (lambda = 2,51 pm) dengan beta = 25 mrad, batas difraksi Rayleigh turun drastis menjadi 0,61 * 2,51 / 0,025 = 61 pm (cukup untuk memisahkan kolom atom silikon dumbbell [110] yang berjarak 136 pm dengan jelas!). Latihan: Apa konsekuensi memperbesar sudut bukaan beta terhadap kedalaman fokus pada STEM terkoreksi-C_s? Jawaban: Kedalaman fokus menyusut tajam menjadi hanya beberapa nanometer (memungkinkan optical sectioning 3D!).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain multipol magnetik khusus berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 6 dan Bab 28; dari Bab 3.D ke Bab 4.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap korektor C_s otomatis menghilangkan aberasi kromatik C_c (diperlukan korektor C_c terpisah atau monokromator).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Interaksi Elektron dengan Materi</h2></summary>
<p><strong>Catatan:</strong> Membedah seluruh produk fisis akibat tumbukan berkas elektron berenergi tinggi terhadap atom sampel (volume interaksi).</p>

  <details>
  <summary><h3>A. Hamburan Elastik vs Tak-Elastik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pembelokan arah tanpa kehilangan energi (Rutherford/elastik) dari proses transfer energi ke elektron sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi peran kedua jenis hamburan dalam membentuk citra, difraksi, dan spektroskopi.</p>
  <h4>Poin bahasan</h4>
  <p>Elastik (berinteraksi dengan inti atom bermuatan +Ze, sudut besar, membentuk difraksi dan BSE); Tak-elastik (berinteraksi dengan elektron atom, rugi energi, membentuk SE, sinar-X, plasmon).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penampang lintang elastis sebanding dengan ~ Z^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Klasifikasikan sinyal yang dideteksi ke asal elastis atau tak-elastik; (2) perhatikan ketergantungan terhadap nomor atom Z; (3) evaluasi perubahan energi berkas primer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hamburan Rutherford elastis pada inti atom berat emas (Z=79) jauh lebih kuat dibandingkan karbon (Z=6) oleh faktor mendekati (79/6)^2 ~ 173, menjadi dasar kontras nomor atom (Z-contrast) pada BSE dan HAADF-STEM. Latihan: Proses mana yang menghasilkan elektron sekunder (SE) dan sinar-X karakteristik? Jawaban: Hamburan tak-elastik.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan rumus penampang lintang Mott penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 3; Goldstein dkk. (2018), Bab 1; lanjut ke Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hamburan elastis selalu menghasilkan sinar-X karakteristik (sebenarnya Bremsstrahlung berasal dari perlambatan elastis dekat inti, sedangkan sinar-X karakteristik berasal dari ionisasi kulit dalam tak-elastik).</p>
  </details>

  <details>
  <summary><h3>B. Volume Interaksi (Teardrop Shape) dan Jangkauan Kanaya-Okayama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ukuran daerah tempat elektron primer tersebar di dalam sampel ruah SEM sebagai fungsi tegangan V dan nomor atom Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kedalaman penetrasi maksimum elektron R_KO menggunakan rumus Kanaya-Okayama.</p>
  <h4>Poin bahasan</h4>
  <p>R_KO [um] = (0,0276 * A / (rho * Z^(0,89))) * E_0^(1,67), dengan E_0 [keV], rho [g/cm^3], A [g/mol].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada E_0 rendah atau Z tinggi, volume interaksi mengecil dan membulat dekat permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan data A, Z, rho material target; (2) tentukan tegangan operasi SEM E_0 [keV]; (3) hitung R_KO untuk memperkirakan resolusi spasial EDS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk silikon (A=28,09, Z=14, rho=2,33 g/cm^3) pada E_0 = 20 keV, diperoleh R_KO = (0,0276 * 28,09 / (2,33 * 10,47)) * 149,1 = 4,74 mikrometer! Bandingkan pada E_0 = 5 keV: R_KO menyusut drastis menjadi ~0,47 mikrometer. Latihan: Apa dampak memperbesar tegangan kV terhadap resolusi permukaan partikel tipis di SEM? Jawaban: Menurunkan resolusi spasial karena volume interaksi melebar jauh di bawah dan ke samping titik fokus berkas.</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi lintasan elektron Monte Carlo (CASINO) dirujuk pada Bab 4.E.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 1; dari Bab 4.A ke Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira volume interaksi sinar-X EDS sama kecilnya dengan diameter probe elektron SEM (~2 nm).</p>
  </details>

  <details>
  <summary><h3>C. Elektron Sekunder (SE) dan Elektron Pantul Balik (BSE)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan energi, kedalaman asal keluar (escape depth), dan informasi citra antara SE dan BSE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa SE memberi topografi tajam sementara BSE memberi kontras komposisi Z.</p>
  <h4>Poin bahasan</h4>
  <p>SE: energi &lt; 50 eV (puncak ~2-5 eV), escape depth ~ 1-10 nm (logam/isolator); BSE: energi mendekati E_0, escape depth ~ 0,3 R_KO.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien pantul balik eta_BSE meningkat monoton dari ~0,06 (C) ke ~0,50 (Au).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi jenis detektor (Everhart-Thornley bias positif untuk SE, detektor cincin solid-state untuk BSE); (2) hubungkan kecerahan piksel dengan sudut kemiringan permukaan (SE) atau Z rata-rata (BSE).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tepi tajam suatu struktur permukaan memancarkan SE jauh lebih banyak (edge effect) karena elektron mudah keluar dari kedua sisi dinding sehingga tepian tampak terang menyala di citra SE. Latihan: Jika suatu wilayah pada citra BSE tampak jauh lebih terang daripada matriks aluminium, apa kesimpulan paling aman? Jawaban: Wilayah tersebut mengandung unsur dengan nomor atom rata-rata Z lebih tinggi (lebih berat) dari aluminium.</p>
  <h4>Batas Cakupan</h4>
  <p>Detektor SE in-lens beresolusi tinggi dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 3 dan Bab 6; dari Bab 4.B ke Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan area terang pada citra SE sebagai unsur berat tanpa membandingkannya dengan citra BSE.</p>
  </details>

  <details>
  <summary><h3>D. Sinar-X Karakteristik vs Sinar-X Bremsstrahlung</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua mekanisme emisi foton sinar-X yang muncul secara bersamaan pada spektrum EDS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan puncak tajam garis K, L, M (untuk identifikasi unsur) dari latar kontinu Bremsstrahlung.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum Moseley: E_K_alpha proportional to (Z - 1)^2; syarat eksitasi: E_0 &gt; E_c (overvoltage ratio U = E_0 / E_c ~ 2-3 ideal).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bremsstrahlung (radiasi pengereman kontinu) meluas dari 0 hingga batas energi Duane-Hunt E_max = E_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan garis sinar-X utama unsur target (K, L, atau M); (2) pilih tegangan pemercepat E_0 minimal 2 kali lipat energi tepi serapan E_c; (3) periksa latar kontinu spektrum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mendeteksi garis K-alpha besi (E = 6,40 keV, energi eksitasi E_c = 7,11 keV), tegangan SEM yang ideal adalah minimal 15-20 keV (U ~ 2,1-2,8). Jika dioperasikan pada 5 kV, puncak Fe K-alpha tidak akan muncul sama sekali! Latihan: Mengapa unsur ringan (Z &lt; 11) sulit dikuantifikasi akurat dengan EDS? Jawaban: Karena hasil fluoresensi sinar-X omega rendah (didominasi elektron Auger) dan sinar-X berenergi rendah mudah terserap di dalam sampel dan jendela detektor.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan koreksi matriks ZAF untuk kuantifikasi EDS dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 4 dan Bab 19; dari Bab 4.C ke Bab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih tegangan SEM 5 kV untuk mengukur garis Fe K-alpha (7,11 keV).</p>
  </details>

  <details>
  <summary><h3>E. Simulasi Monte Carlo Lintasan Elektron (Pengantar Konseptual)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana komputer memodelkan jutaan tumbukan acak elastis dan peluruhan energi Bethe untuk memprediksi volume interaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi pengaruh ketebalan film tipis dan sudut miring sampel terhadap resolusi SE/BSE/EDS.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum peluruhan energi Bethe dE/ds; distribusi sudut acak hamburan elastis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perangkat lunak standar bebas: CASINO (untuk SEM dan EDS).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan komposisi lapisan dan ketebalan; (2) tetapkan tegangan E_0 dan jumlah lintasan (mis. 10.000 elektron); (3) baca distribusi kedalaman emisi sinar-X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simulasi Monte Carlo pada film Au 50 nm di atas substrat Si menunjukkan bahwa pada 20 kV sebagian besar sinar-X berasal dari substrat Si, sedangkan pada 5 kV sinyal dominan berasal dari film Au. Latihan: Apa dampak memiringkan sampel 70 derajat (seperti pada EBSD) terhadap volume interaksi? Jawaban: Volume interaksi menjadi sangat memanjang dan dangkal dekat permukaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup panduan kode pemrograman Monte Carlo penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 2; dari Bab 4.D ke Bab 5.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua elektron berhenti pada satu kedalaman yang sama persis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Parameter Operasi dan Kalibrasi SEM</h2></summary>
<p><strong>Catatan:</strong> Membahas keseimbangan praktis antar-parameter utama SEM: tegangan kV, arus probe, jarak kerja (WD), dan ukuran bukaan.</p>

  <details>
  <summary><h3>A. Pemilihan Tegangan Pemercepat (kV) untuk Morfologi vs EDS</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kompromi antara resolusi permukaan sensitif (kV rendah) dan eksitasi sinar-X/resolusi sumber (kV tinggi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan rentang kV optimal untuk sampel konduktif, polimer sensitif, dan analisis EDS.</p>
  <h4>Poin bahasan</h4>
  <p>kV rendah (0,5-3 kV): topografi ultra-permukaan, menekan efek charging; kV tinggi (15-30 kV): eksitasi garis K EDS dan penetrasi BSE.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas tegangan tidak boleh melebihi titik tembus muatan atau merusak sampel polimer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi sifat konduktivitas dan kepekaan radiasi sampel; (2) cek apakah analisis EDS diperlukan; (3) pilih kV optimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk melihat partikel nanopori setebal 2 nm di permukaan polimer tipis, gunakan 1-2 kV dengan detektor in-lens; untuk memetakan komposisi baja dengan EDS, naikkan ke 15-20 kV. Latihan: Mengapa tegangan 1 kV sering menghilangkan efek charging pada sampel isolator tanpa pelapisan? Jawaban: Karena pada tegangan kritis E_2 (~0,5-2 kV), jumlah elektron keluar (SE+BSE) tepat sama dengan elektron masuk (yield total = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian penanganan charging isolator dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 5 dan Bab 20; lanjut ke Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tegangan 20 kV secara bawaan untuk semua jenis sampel morfologi permukaan.</p>
  </details>

  <details>
  <summary><h3>B. Jarak Kerja (Working Distance, WD) dan Bukaan Objektif</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana WD dan ukuran aperture memengaruhi resolusi, kedalaman fokus, dan sinyal EDS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan posisi WD analitis standar (~8-10 mm) dibanding WD resolusi tinggi (~3-5 mm).</p>
  <h4>Poin bahasan</h4>
  <p>WD pendek -&gt; C_s kecil -&gt; resolusi tajam; WD panjang -&gt; D_f besar -&gt; fokus merata di sampel berelief.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut koleksi detektor EDS terkalibrasi optimal pada satu WD analitis tetap (biasanya 8,5 atau 10 mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Atur fokus kasar ke WD target; (2) pilih aperture kecil untuk resolusi atau besar untuk arus EDS; (3) lakukan koreksi fokus dan astigmatisme.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memindahkan sampel dari WD = 15 mm ke WD = 5 mm umumnya menajamkan resolusi lateral hampir 2 kali lipat, tetapi membuat sampel kasar kehilangan fokus di bagian lembah dan menurunkan efisiensi sudut tangkap detektor EDS. Latihan: Mengapa perubahan WD tanpa kalibrasi ulang dapat mengacaukan pembacaan skala perbesaran? Jawaban: Karena SEM harus menghitung ulang sudut pindai terhadap posisi bidang fokus aktual.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyetelan fokus dinamis untuk sampel miring (tilt compensation) dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 5; dari Bab 5.A ke Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan pemetaan EDS pada WD = 4 mm yang meleset jauh dari titik temu sumbu detektor sinar-X.</p>
  </details>

  <details>
  <summary><h3>C. Ukuran Titik (Spot Size / Arus Probe) dan Rasio Sinyal-Derau (SNR)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan terbalik antara ukuran spot (resolusi) dan arus berkas (kecepatan pindai dan kekuatan sinyal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ambang rasio SNR berdasarkan kriteria Rose untuk membedakan fitur kecil dari derau tembak.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria Rose: SNR = (C * sqrt(N)) &gt;= 5, dengan C = kontras dan N = jumlah elektron per piksel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Spot kecil -&gt; arus kecil -&gt; butuh dwell time pindai lebih lama untuk menjaga SNR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan kontras fitur terkecil target; (2) hitung jumlah cacah piksel N minimum; (3) sesuaikan arus probe dan waktu pindai (scan speed).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk melihat fitur ber-kontras lemah C = 0,1 (10%), kriteria Rose (SNR &gt;= 5) menuntut N &gt;= (5 / 0,1)^2 = 2500 elektron terdeteksi per piksel! Latihan: Apa cara termudah memperbaiki citra berderau tanpa mengorbankan resolusi spot size? Jawaban: Memperlambat kecepatan pindai (menaikkan dwell time) atau merata-ratakan beberapa frame (frame averaging).</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi derau detektor scintillator dirujuk ke Goldstein dkk. Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 6; dari Bab 5.B ke Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan spot size terlalu besar untuk menghilangkan derau pada perbesaran tinggi sehingga citra menjadi kabur.</p>
  </details>

  <details>
  <summary><h3>D. Kalibrasi Perbesaran dan Batang Skala (Scale Bar)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan aturan baku penyajian skala pada publikasi ilmiah agar tidak terjadi distorsi ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung resolusi piksel fisik (nm/piksel) dari lebar bidang pandang (FOV) dan jumlah piksel gambar.</p>
  <h4>Poin bahasan</h4>
  <p>Ukuran piksel = FOV / jumlah piksel horizontal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu gunakan batang skala tertanam (scale bar), bukan angka 'perbesaran 10.000x' semata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kalibrasi SEM memakai kisi standar bersertifikat (mis. Si/Au grating); (2) pastikan FOV konsisten terhadap WD; (3) verifikasi skala terhadap rasio aspek cetak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah citra berlebar 1024 piksel memiliki bidang pandang FOV = 5,12 mikrometer, maka lebar 1 piksel adalah 5,0 nm. Fitur terkecil yang terpercaya minimal harus mencakup 3-5 piksel (~15-25 nm). Latihan: Mengapa label teks '10.000x' menyesatkan bila gambar dicetak ulang di jurnal? Jawaban: Karena memperbesar/memperkecil ukuran gambar di halaman mengubah pembesaran aktual, sedangkan scale bar ikut berskala proporsional!</p>
  <h4>Batas Cakupan</h4>
  <p>Standar pelaporan metadata citra ilmiah dirujuk ke panduan jurnal terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 7; dari Bab 5.C ke Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong (cropping) gambar tanpa menjaga proporsi atau menghapus scale bar asli.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Alur Penyelarasan (Alignment) Kolom SEM</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan daftar urut praktis saat memulai sesi SEM agar memperoleh citra tajam tanpa pergeseran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan urutan alignment: aperture center, wobble, stigmator, fokus akhir, dan pengaturan brightness/contrast.</p>
  <h4>Poin bahasan</h4>
  <p>Aperture wobble: saat fokus digoyang, citra tidak boleh bergeser ke samping (hanya membesar/mengecil di tempat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan benar menghemat waktu dan mencegah perburuan fokus sia-sia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Lakukan centering aperture objektif (eliminasi wobble); (2) perbaiki astigmatisme pada perbesaran tinggi; (3) atur brightness/contrast dengan histogram agar tidak jenuh (clipping).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum mengambil citra publikasi, periksa histogram skala abu-abu: hindari nilai piksel menumpuk di 0 (hitam pekat) atau 255 (putih jenuh) agar tidak ada detail informasi yang hilang. Latihan: Apa penyebab paling sering citra tampak bergoyang ke kiri-kanan saat fokus diputar? Jawaban: Lubang bukaan objektif tidak berada tepat di sumbu optik lensa (off-center).</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelarasan lebih kompleks pada TEM dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 5; dari Bab 5.D ke Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengambil gambar dengan kontras ekstrem tanpa memeriksa klip histogram.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Detektor dan Pembentukan Citra SEM</h2></summary>
<p><strong>Catatan:</strong> Menguraikan cara kerja detektor SE (Everhart-Thornley, in-lens), BSE solid-state, serta detektor gas ESEM.</p>

  <details>
  <summary><h3>A. Detektor Everhart-Thornley (ETD) untuk Elektron Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur sangkar Faraday (+300 V), scintillator (+10 kV), pipa cahaya, dan photomultiplier tube (PMT).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan mode tarik SE (bias positif +300 V) dari mode tolak SE (bias negatif -50 V).</p>
  <h4>Poin bahasan</h4>
  <p>Koleksi SE sangat efisien karena elektron berenergi rendah (&lt; 50 eV) dibelokkan oleh medan +300 V sangkar Faraday.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efek bayangan (shadowing) muncul karena lokasi ETD miring di satu sisi ruang sampel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Terapkan bias +300 V untuk mengumpulkan citra topografi SE; (2) amati pencahayaan terarah dari sisi detektor; (3) kurangi sinyal kontaminasi BSE dari pantulan dinding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada citra ETD, lereng permukaan yang menghadap detektor tampak lebih terang daripada lereng yang membelakanginya, memberikan ilusi pencahayaan 3D intuitif yang menyerupai pengamatan visual dengan senter dari samping. Latihan: Mengapa tegangan +10 kV diperlukan di permukaan scintillator ETD? Jawaban: Untuk mempercepat elektron sekunder agar memiliki energi cukup untuk menghasilkan kilatan foton di scintillator.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemisahan sinyal SE1 (langsung titik fokus) vs SE2 (terpicu BSE) dijelaskan di Bab 6.B.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 6; lanjut ke Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua sinyal yang masuk ke ETD murni adalah SE1 beresolusi tinggi (sebagian besar berasal dari SE2 dan SE3!).</p>
  </details>

  <details>
  <summary><h3>B. Detektor In-Lens / Through-the-Lens (TTL) untuk Resolusi Ultra-Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan detektor di dalam lensa objektif yang menangkap SE1 murni pada jarak kerja sangat pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kualitas citra struktur nano (&lt; 5 nm) antara ETD samping dan detektor in-lens.</p>
  <h4>Poin bahasan</h4>
  <p>Medan magnet lensa objektif menjebak SE energi rendah ke atas menuju detektor annular di atas pole-piece.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sangat sensitif pada kV rendah (0,5-2 kV) dan bebas bayangan samping karena simetri radial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Setel jarak kerja pendek (2-5 mm); (2) pilih tegangan rendah; (3) aktifkan detektor in-lens untuk menampilkan tekstur permukaan ultra-halus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada nanopartikel emas 5 nm yang didukung karbon, detektor ETD konvensional sering hanya menampilkan bintik terang kabur, sedangkan detektor in-lens pada 2 kV menampilkan tepi faset tajam partikel. Latihan: Apa kekurangan utama detektor in-lens dibanding ETD? Jawaban: Kurang nyaman untuk mengamati relief 3D ber-kontras bayangan pada sampel besar berjarak kerja panjang.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem filter energi pada kolom Schottky tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 6; dari Bab 6.A ke Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira detektor in-lens dapat digunakan pada sampel magnetik kuat tanpa mengacaukan medan fokus objektif.</p>
  </details>

  <details>
  <summary><h3>C. Detektor Elektron Pantul Balik (BSE): Kontras Nomor Atom Z</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan detektor solid-state annular (di bawah pole-piece) yang terdiri dari segmen A dan B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan mode komposisi (A + B) dari mode topografi (A - B).</p>
  <h4>Poin bahasan</h4>
  <p>Jumlah (A + B): menguatkan kontras Z dan meniadakan sebagian topografi; Selisih (A - B): menonjolkan kemiringan topografi permukaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontras komposisi: eta_BSE ~ -0,0254 + 0,016 Z - 1,86e-4 Z^2 + 8,3e-7 Z^3 (Reuter).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan mode (A+B) untuk mencari inklusi logam berat dalam matriks ringan; (2) periksa perbedaan kecerahan Z dengan EDS; (3) gunakan mode (A-B) untuk melihat kekasaran tanpa efek charging SE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan rumus Reuter untuk C (Z=6) dan Au (Z=79), diperoleh eta(C) ~ 0,064 dan eta(Au) ~ 0,487, sehingga emas tampak hampir 8 kali lebih terang dibandingkan karbon pada citra BSE komposisi! Latihan: Mengapa detektor BSE hampir kebal terhadap efek charging ringan? Jawaban: Karena energi BSE sangat tinggi (keV) sehingga tidak mudah dibelokkan oleh muatan statis permukaan kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan kontras penyaluran elektron (ECC / ECCI) untuk dislokasi dirujuk ke literatur khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 3 dan Bab 6; dari Bab 6.B ke Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bahwa kemiringan permukaan ekstrem masih memengaruhi sinyal BSE mode (A+B).</p>
  </details>

  <details>
  <summary><h3>D. Mode Vakum Rendah (VP-SEM) dan ESEM untuk Sampel Basah/Isolator</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran gas sisa (uap air/N_2) dalam menetralkan muatan permukaan negatif sampel non-konduktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan amplifikasi kaskade elektron di dalam detektor GSED.</p>
  <h4>Poin bahasan</h4>
  <p>Tekanan ruang sampel: 10 - 150 Pa (VP-SEM) hingga ~1000 Pa (ESEM).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ion gas positif yang terbentuk oleh tumbukan SE mengalir ke permukaan isolator dan menetralkan penumpukan muatan negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Atur tekanan ruang sesuai tingkat charging atau tekanan uap air jenuh; (2) pilih detektor GSED/BSE; (3) kurangi tegangan kV bila terjadi pelebaran berkas (skirt effect).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sampel keramik tak-terlapis atau jaringan biologis segar, menaikkan tekanan ruang uap air ke ~60 Pa langsung menghilangkan garis terang akibat charging tanpa memerlukan pelapisan emas/karbon. Latihan: Apa dampak negatif utama tekanan gas tinggi terhadap analisis EDS? Jawaban: Elektron yang terhambur gas sebelum sampai ke sampel ('beam skirt') membangkitkan sinar-X dari area jauh di luar titik fokus!</p>
  <h4>Batas Cakupan</h4>
  <p>Kurva fasa tekanan-suhu air pada cryo/wet ESEM dirujuk ke Goldstein dkk. Bab 21.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 21; dari Bab 6.C ke Bab 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan kuantifikasi EDS presisi tinggi di mode VP-SEM bertekanan tinggi tanpa koreksi beam skirt.</p>
  </details>

  <details>
  <summary><h3>E. Kombinasi Sinyal STEM-in-SEM dan EBSD (Ringkasan)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau aksesori modern yang memperluas kemampuan SEM standar ke pencitraan transmisi tegangan rendah dan pemetaan kristalografi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kegunaan detektor STEM-in-SEM terhadap TEM sejati serta fungsi EBSD.</p>
  <h4>Poin bahasan</h4>
  <p>STEM-in-SEM: 15-30 kV untuk sampel tipis organik/polimer berkontras tinggi; EBSD: kemiringan 70 deg untuk pola Kikuchi orientasi butir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>EBSD memetakan orientasi kristal, ukuran butir, dan karakter batas butir (LAGB/HAGB/CSL).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk EBSD, poles permukaan sampai bebas lapisan deformasi (CMP/ion polishing); (2) miringkan sampel 70 deg; (3) indeks pita Kikuchi secara otomatis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemetaan EBSD pada paduan baja menghasilkan peta Inverse Pole Figure (IPF) berwarna yang memperlihatkan distribusi tekstur kristalografi ratusan butir sekaligus dalam hitungan menit. Latihan: Mengapa EBSD menuntut persiapan permukaan jauh lebih halus daripada pencitraan SE biasa? Jawaban: Karena pola Kikuchi difraksi hanya berasal dari lapisan paling atas sedalam ~10-50 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori penuh pola Kikuchi dan orientasi kristal tidak dibahas mendalam di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 22; dari Bab 6.D ke Bab 7.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengambil peta EBSD pada permukaan patahan kasar tanpa pemolesan datar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Analisis Morfologi dan Artefak Citra pada SEM</h2></summary>
<p><strong>Catatan:</strong> Membantu peneliti menafsirkan bentuk permukaan secara akurat serta menghindari salah tafsir akibat artefak instrumen.</p>

  <details>
  <summary><h3>A. Efek Tepi (Edge Effect) dan Interpretasi Relief 3D</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penguatan emisi SE pada tepi tajam dan sudut permukaan akibat meningkatnya luas permukaan keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan partikel padat menonjol dari cekungan/pori menggunakan arah bayangan detektor ETD.</p>
  <h4>Poin bahasan</h4>
  <p>Jangkauan SE dekat permukaan miring memperbanyak jalan keluar ke vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dinding tegak lurus atau puncak jarum selalu tampak putih terang menyala pada citra SE.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa posisi detektor ETD (arah cahaya semu); (2) amati apakah bagian terang mengikuti sisi yang menghadap detektor; (3) gunakan pencitraan stereo (tilt +/- 5 deg) bila bentuk 3D meragukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gambar serbuk keramik, cekungan dalam tampak gelap bukan hanya karena komposisi berbeda, melainkan karena elektron sekunder terperangkap kembali oleh dinding sekitarnya sebelum mencapai detektor. Latihan: Bagaimana cara membedakan secara pasti apakah suatu struktur bulat di citra SEM adalah kubah (cembung) atau kawah (cekung)? Jawaban: Balikkan arah pandang atau ambil pasangan citra stereo dengan kemiringan +/- 5 derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Rekonstruksi fotogrametri 3D dari pasangan stereo tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 7; lanjut ke Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan tepian terang putih pada citra SE sebagai lapisan oksida atau logam berat.</p>
  </details>

  <details>
  <summary><h3>B. Efek Pengisian Muatan (Charging Artifacts) pada Isolator</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi ciri visual charging: garis horizontal melompat, pergeseran gambar, area putih silau, atau hitam pekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme charging negatif (E_0 &gt; E_2) dan cara mengatasinya.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi netral: delta + eta = 1 (terjadi di dua tegangan kritis E_1 dan E_2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mitigasi: pelapisan sputter tipis Au/Pt/C (5-10 nm), kV rendah (~1 kV), atau mode VP-SEM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Amati apakah fitur bergeser tiba-tiba antar-baris pindai; (2) turunkan tegangan ke sekitar 1 kV atau gunakan pelapisan konduktif; (3) pastikan pita karbon menghubungkan permukaan sampel ke stub logam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada partikel oksida keramik tak-terlapis yang dipindai di 15 kV, muatan negatif menumpuk sehingga membelokkan berkas elektron masuk dan menghasilkan artefak 'berkaca' (mirror effect). Latihan: Mengapa pelapisan emas (Au) berbutir harus dihindari pada perbesaran &gt; 50.000x? Jawaban: Karena pulau-pulau emas sputter sendiri dapat terlihat seperti tekstur nano palsu (lebih baik pakai Pt/Ir/Cr atau karbon).</p>
  <h4>Batas Cakupan</h4>
  <p>Pilihan ketebalan sputter coater dibahas lebih jauh di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 20; dari Bab 7.A ke Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira struktur pulau-pulau halus lapisan emas adalah fitur nano asli permukaan sampel.</p>
  </details>

  <details>
  <summary><h3>C. Artefak Kerusakan Berkas dan Pergeseran (Drift)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan distorsi gambar akibat penyusutan/pelelehan polimer dan pergeseran mekanis atau termal stage sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kerusakan termal lokal dengan menurunkan arus probe dan menggunakan pendinginan/pindai cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Drift tampak sebagai objek bulat berubah menjadi lonjong atau garis lurus menjadi miring.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi frame cepat (multi-frame drift corrected) mengurangi efek drift dan radiasi lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pantau kestabilan posisi satu titik sudut pada perbesaran tinggi selama 1 menit; (2) bila drift &gt; 1 piksel/detik, tunggu kesetimbangan termal stage; (3) gunakan scan mode line/frame integration.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengamatan nanopartikel polimer atau sampel biologis pada arus tinggi sering meninggalkan bekas melepuh atau retakan lokal tepat di bingkai pindai sebelumnya. Latihan: Apa penyebab paling umum drift pada sampel yang baru dimasukkan ke ruang SEM? Jawaban: Ketidakseimbangan suhu dan relaksasi mekanis pita karbon perekat.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode cryo-SEM untuk sampel lunak dirujuk ke literatur khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 20; dari Bab 7.B ke Bab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan partikel sampel berbentuk elips akibat efek drift stage.</p>
  </details>

  <details>
  <summary><h3>D. Kompensasi Kemiringan (Tilt Compensation) dan Pengukuran Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemendekan perspektif (foreshortening) saat sampel dimiringkan sebesar sudut theta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang sebenarnya L_true dari panjang terproyeksi L_proj pada arah kemiringan.</p>
  <h4>Poin bahasan</h4>
  <p>L_true = L_proj / cos(theta) (hanya pada sumbu tegak lurus sumbu tilt!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah sejajar sumbu putar tilt tidak mengalami pemendekan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Catat sudut tilt theta dari goniometer stage; (2) aktifkan koreksi dynamic focus dan tilt compensation; (3) hitung ketebalan lapisan pada foto cross-section miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah lapisan tipis diukur tampak setebal 400 nm pada citra cross-section yang dimiringkan theta = 52 deg (sudut umum FIB-SEM, cos 52 = 0,6157), maka ketebalan vertikal sebenarnya adalah 400 / 0,6157 = 650 nm! Latihan: Mengapa pengukuran diameter bola miring tetap akurat pada salah satu sumbu? Jawaban: Karena sumbu yang sejajar dengan poros kemiringan tidak mengalami pemendekan perspektif.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri pencitraan cross-section FIB-SEM dijelaskan di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 7; dari Bab 7.C ke Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur tebal lapisan miring pada layar tanpa membagi dengan cos(theta) atau tanpa mengaktifkan koreksi tilt.</p>
  </details>

  <details>
  <summary><h3>E. Pengukuran Statistik Ukuran Partikel dari Citra SEM</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan praktik terbaik pengambilan sampel statistik yang tak-bias untuk distribusi diameter partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ukuran rata-rata, simpangan baku, dan jumlah minimum partikel yang harus diukur.</p>
  <h4>Poin bahasan</h4>
  <p>Jumlah minimum representatif umumnya N &gt;= 100 - 200 partikel dari minimal 3 area terpisah secara acak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan ambang batas (thresholding) otomatis terverifikasi (ImageJ/Fiji) untuk mencegah bias manusia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil minimal 3 citra di area acak berbeda; (2) pisahkan partikel tumpang tindih; (3) laporkan mean +/- std serta histogram distribusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung rata-rata dari hanya 10 partikel terbesar yang tampak jelas menghasilkan bias pemilihan besar; pengukuran acak 150 partikel memberi simpangan baku rata-rata ~8% (1/sqrt(150)). Latihan: Apa yang dimaksud diameter Feret pada analisis citra morfologi? Jawaban: Jarak terjauh antara dua garis sejajar yang menyinggung batas partikel.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma segmentasi citra berbasis pembelajaran mesin berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 7; dari Bab 7.D ke Bab 8.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan distribusi ukuran partikel hanya dari satu sudut foto tunggal yang dipilih secara subjektif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Spektroskopi Sinar-X Dispersif Energi (EDS / EDX)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan prinsip deteksi foton sinar-X menggunakan Silicon Drift Detector (SDD) untuk analisis unsur kualitatif dan semi-kuantitatif.</p>

  <details>
  <summary><h3>A. Prinsip Kerja Detektor SDD (Silicon Drift Detector)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana setiap foton sinar-X menciptakan pasangan elektron-lubang di kristal silikon sebanding dengan energinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jumlah rata-rata pasangan e-h yang dihasilkan oleh satu foton sinar-X energi E.</p>
  <h4>Poin bahasan</h4>
  <p>N_eh = E / epsilon_Si, dengan epsilon_Si = 3,8 eV per pasangan e-h (pada silikon).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi energi FWHM pada garis Mn K-alpha (5,9 keV) sekitar ~125-130 eV untuk SDD modern.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Serap foton sinar-X di kristal silikon; (2) kumpulkan elektron menuju anoda pusat oleh medan drift; (3) konversi tinggi pulsa tegangan ke energi keV pada MCA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu foton Fe K-alpha (E = 6,40 keV = 6400 eV) menghasilkan rata-rata 6400 / 3,8 = 1684 pasangan elektron-lubang di dalam kristal SDD. Latihan: Mengapa SDD modern menggantikan detektor Si(Li) lama? Jawaban: Karena SDD hanya butuh pendinginan Peltier (tanpa N_2 cair!) dan mampu memproses laju cacah hingga ratusan ribu cps.</p>
  <h4>Batas Cakupan</h4>
  <p>Detektor WDS (Wavelength Dispersive) beresolusi ~5-10 eV disinggung singkat di Bab 8.D.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 16; lanjut ke Bab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira SDD memiliki resolusi energi setajam WDS sehingga puncak yang berdekatan selalu terpisah sempurna.</p>
  </details>

  <details>
  <summary><h3>B. Identifikasi Unsur dan Puncak Artefak Spektrum EDS</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembacaan spektrum EDS sekaligus mengenali puncak palsu (escape peak, sum peak, dan tumpang tindih).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan puncak unsur asli dari escape peak silikon dan sum peak.</p>
  <h4>Poin bahasan</h4>
  <p>Escape peak = E_peak - 1,74 keV (energi Si K-alpha); Sum peak = E_1 + E_2 (akibat dua foton masuk bersamaan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Puncak tumpang tindih klasik: S K-alpha (2,31 keV) vs Mo L-alpha (2,29 keV); Ti K-alpha (4,51 keV) vs Ba L-alpha (4,47 keV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa pasangan puncak K-alpha + K-beta (atau famili L/M lengkap); (2) uji apakah puncak muncul tepat di E_utama - 1,74 keV atau 2*E_utama; (3) cek pada tegangan kV berbeda untuk memecahkan tumpang tindih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika spektrum baja kuat menunjukkan puncak besar di Fe K-alpha (6,40 keV) dan puncak kecil di 4,66 keV (6,40 - 1,74 keV), itu adalah Si escape peak, bukan unsur titanium (Ti K-alpha 4,51 keV)! Latihan: Bagaimana cara mengatasi munculnya sum peak pada laju cacah terlalu tinggi? Jawaban: Turunkan arus probe sehingga waktu mati (dead time) berada di rentang ideal 20-35%.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma dekonvolusi puncak penuh dirujuk ke manual perangkat lunak pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 17; dari Bab 8.A ke Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan fitur identifikasi otomatis (auto-ID) perangkat lunak EDS tanpa memverifikasi famili garis K/L/M secara manual.</p>
  </details>

  <details>
  <summary><h3>C. Kuantifikasi Semi-Kuantitatif dan Koreksi Matriks ZAF</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa rasio intensitas puncak tidak langsung sama dengan fraksi berat unsur sebelum dikoreksi Z, A, dan F.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan arti fisis faktor Nomor Atom (Z), Serapan (A), dan Fluoresensi Sekunder (F).</p>
  <h4>Poin bahasan</h4>
  <p>C_i / C_std = (I_i / I_std) * (Z * A * F); metode Cliff-Lorimer (k-factor) untuk sampel tipis TEM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z: perbedaan stopping power &amp; backscatter; A: serapan sinar-X di dalam sampel; F: eksitasi sinar-X oleh foton unsur lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur intensitas bersih puncak setelah pengurangan latar Bremsstrahlung; (2) terapkan koreksi ZAF (atau standardless); (3) periksa total berat sebelum normalisasi (~98-102 wt% jika memakai standar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada paduan baja tahan karat (Fe-Cr-Ni), foton Ni K-alpha (7,48 keV) cukup berenergi untuk mengeksitasi atom Fe (7,11 keV), dan foton Fe K-alpha (6,40 keV) dapat mengeksitasi Cr (5,99 keV) sehingga koreksi fluoresensi F sangat krusial! Latihan: Mengapa koreksi serapan (A) dan fluoresensi (F) umumnya diabaikan pada sampel ultra-tipis TEM? Jawaban: Karena ketebalan &lt; 100 nm memungkinkan hampir seluruh sinar-X keluar tanpa diserap (aproksimasi thin-film Cliff-Lorimer).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus Cliff-Lorimer untuk STEM-EDS dibahas lebih rinci pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 19; Williams &amp; Carter (2009), Bab 35; dari Bab 8.B ke Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan analisis EDS standardless pada permukaan kasar/miring lalu melaporkannya dengan ketelitian 0,01 wt% (galat riil bisa 1-5 wt%!).</p>
  </details>

  <details>
  <summary><h3>D. Pemetaan Unsur (EDS Mapping) dan Line Scan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penggunaan sinyal sinar-X tersinkronisasi pindai untuk memetakan sebaran spasial unsur secara 2D dan 1D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kelebihan line scan (SNR tinggi) dibanding mapping 2D (visual global).</p>
  <h4>Poin bahasan</h4>
  <p>Resolusi spasial pemetaan EDS pada SEM ruah dibatasi oleh volume interaksi (~0,5-2 mikrometer pada 20 kV).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas deteksi EDS tipikal ~ 0,1 - 0,5 wt% (untuk unsur Z &gt;= 11).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih kV sesuai batas overvoltage unsur; (2) kumpulkan cacah mencukupi per piksel; (3) periksa artefak topografi bayangan detektor pada area cekung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada paduan eutektik dengan lamela setebal 200 nm, pemetaan EDS SEM pada 20 kV akan tampak tercampur akibat volume interaksi ~2 um; solusi cepatnya adalah menurunkan kV ke 5-7 kV (bila garis L/M tersedia) atau pindah ke STEM-EDS! Latihan: Mengapa bagian lembah di permukaan kasar tampak 'kekurangan unsur' di peta EDS? Jawaban: Karena sinar-X terhalang secara geometris oleh dinding sampel di jalur lurus menuju detektor (efek bayangan).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan EDS terhadap WDS berpresisi tinggi disinggung singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 19; dari Bab 8.C ke Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim adanya segregasi kimia 5 nm dari peta EDS SEM ruah pada 20 kV.</p>
  </details>

  <details>
  <summary><h3>E. Rangkuman Praktik Terbaik Analisis Morfologi + EDS</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist integrasi SEM (SE, BSE) dan EDS sebelum menarik kesimpulan komposisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari jebakan umum kuantifikasi karbon/oksigen serta efek pelapisan konduktif.</p>
  <h4>Poin bahasan</h4>
  <p>Checklist: laporkan tegangan kV, WD, koreksi lapisan sputter, dan status standardless.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jangan mengkuantifikasi konsentrasi karbon pada sampel yang ditempel pita karbon atau dilapisi karbon!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil citra SE dan BSE di lokasi sama; (2) cocokkan titik terang BSE dengan spektrum EDS titik; (3) hindari mencantumkan unsur lapisan (Au/Pt) sebagai komposisi asli sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Puncak Au M-alpha (2,12 keV) dari pelapis sputter sering bertumpuk dengan garis Nb L-alpha atau P K-alpha (2,01 keV); gunakan pelapisan Cr atau Pt atau mode VP-SEM bila menganalisis fosfor. Latihan: Apa batas deteksi unsur teringan yang dapat diukur akurat oleh EDS kuantitatif? Jawaban: Umumnya unsur Z &gt;= 11 (Na ke atas) untuk akurasi kuantitatif; C, N, O bersifat semi-kuantitatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk analisis rutin SEM-EDS laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 19-20; dari Bab 8.D ke Bab 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan kadar karbon 12,35% sebagai hasil asli sampel padahal sampel berada di atas pita karbon perekat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Studi Kasus Integrasi SEM dan EDS pada Material</h2></summary>
<p><strong>Catatan:</strong> Menerapkan seluruh konsep Blok II pada beberapa contoh analisis kegagalan dan mikrostruktur material nyata.</p>

  <details>
  <summary><h3>A. Analisis Patahan (Fraktografi) Logam: Ulet vs Getas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ciri morfologi permukaan patahan SEM: dimples (ulet), cleavage facets (getas), dan striations (fatik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan geometri permukaan patahan terhadap mekanisme beban mekanis penyebab kegagalan.</p>
  <h4>Poin bahasan</h4>
  <p>Patah ulet: cekungan microvoid coalescence (dimples); patah getas transgranular: sungai (river patterns); patah fatik: garis pantai (striations).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada batas butir rapuh: facet poligonal tajam (rock-candy appearance).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Mulai dari perbesaran rendah untuk menemukan titik awal retak (origin); (2) zoom ke area propagasi; (3) konfirmasi di perbesaran tinggi dengan SE dan cek pengotor batas butir dengan EDS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Patahan poros baja yang menunjukkan pita melingkar halus dengan jarak konstan di bawah SEM merupakan bukti klasik patah lelah (fatigue striations) akibat beban siklik berulang. Latihan: Apa tanda khas fraktografi kegagalan akibat penggetasan segregasi sulfur di batas butir? Jawaban: Facet poligonal halus antarbutir (intergranular) dengan sinyal S terdeteksi di EDS.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme segregasi batas butir diuraikan terpisah di Blueprint Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 7; lanjut ke Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menuju perbesaran 50.000x tanpa memetakan asal-usul retak pada perbesaran rendah.</p>
  </details>

  <details>
  <summary><h3>B. Karakterisasi Film Tipis pada Penampang Melintang (Cross-Section)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengukuran ketebalan lapisan multilapis nanometer menggunakan SEM cross-section.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurangi galat pengukuran akibat kemiringan permukaan atau efek charging substrat isolator.</p>
  <h4>Poin bahasan</h4>
  <p>Ukur tegak lurus antarmuka lapisan; gunakan detektor in-lens atau BSE untuk kontras antar-lapisan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan minimum terukur akurat pada FESEM modern ~ 5-10 nm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Patahkan atau potong dengan FIB sampel tegak lurus bidang film; (2) pastikan antarmuka benar-benar vertikal (0 deg tilt); (3) ukur minimal di 5 titik untuk rata-rata dan keseragaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Film SiO_2 di atas wafer Si memiliki kontras BSE lemah (Z rata-rata mirip), tetapi tampak sangat kontras pada citra SE tegangan rendah (1,5 kV) akibat perbedaan yield elektron sekunder antara oksida isolator dan silikon semikonduktor. Latihan: Mengapa film tipis logam pada wafer kaca lebih baik dilapisi tipis karbon saat pengamatan cross-section? Jawaban: Untuk mengalirkan muatan dari substrat kaca isolator tanpa mengganggu kontras logam.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur pemotongan cross-section FIB dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 20; dari Bab 9.A ke Bab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur ketebalan lapisan tanpa memastikan bidang potongan tepat sejajar berkas elektron.</p>
  </details>

  <details>
  <summary><h3>C. Identifikasi Inklusi dan Presipitat dengan Kombinasi BSE + EDS</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan efisiensi penyaringan otomatis inklusi logam berat/ringan menggunakan kontras BSE sebelum pemindaian EDS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan inklusi oksida/sulfida gelap dari karbida logam berat terang di dalam matriks baja.</p>
  <h4>Poin bahasan</h4>
  <p>Inklusi Al_2O_3/MnS: Z_eff rendah (gelap di BSE); karbida W/Nb/Mo: Z_eff tinggi (terang di BSE).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis titik EDS mengonfirmasi stoikiometri perkiraan inklusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pindai area luas dalam mode BSE (A+B); (2) tandai partikel terang dan gelap anomali; (3) kumpulkan spektrum EDS titik pada tiap jenis dan matriks sebagai pembanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam baja paduan, partikel hitam bulat berukuran 3 mikrometer pada citra BSE yang menunjukkan puncak kuat Mn dan S di EDS teridentifikasi langsung sebagai inklusi MnS. Latihan: Mengapa kontras BSE selalu lebih cepat untuk mencari partikel dibanding mapping EDS area luas? Jawaban: Karena citra BSE berkecepatan tinggi menangkap kontras Z dalam hitungan detik, sementara mapping EDS butuh menit hingga jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi matriks pada partikel lebih kecil dari volume interaksi dibahas pada Bab 8.C.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 19; dari Bab 9.B ke Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan partikel kecil ber-diameter 0,2 mikrometer hanya berisi besi karena spektrum EDS didominasi sinyal matriks baja di sekitarnya.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi Porositas, Ukuran Butir, dan Mikrostruktur Komposit</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pengolahan citra digital pada foto BSE/SE untuk mengukur fraksi area pori dan fase penguat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung fraksi volume fase menggunakan prinsip stereologi (fraksi area A_A = fraksi volume V_V).</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip Delesse: V_V = A_A = L_L (pada sampel acak isotropik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Minimal 5-10 bidang pandang independen untuk sampel heterogen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil citra BSE ber-kontras tajam tanpa clipping; (2) lakukan binarisasi ambang batas (thresholding); (3) hitung persen area fase penguat atau pori.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 5 citra acak keramik sinter menunjukkan fraksi area pori gelap rata-rata 4,2%, maka estimasi porositas volume total material adalah ~4,2% (densitas relatif ~95,8%). Latihan: Mengapa citra SE kurang ideal untuk segmentasi otomatis fraksi pori dibanding citra BSE? Jawaban: Karena efek tepi terang di bibir pori pada citra SE mengacaukan ambang batas gelap-terang.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar uji ukuran butir ASTM E112 dirujuk ke literatur metalografi.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 7; dari Bab 9.C ke Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan prinsip stereologi A_A = V_V pada komposit serat terarah yang dipotong tidak acak.</p>
  </details>

  <details>
  <summary><h3>E. Transisi dari Analisis Permukaan SEM ke Struktur Internal TEM</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas informasi SEM yang mewajibkan kelanjutan studi menggunakan TEM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan pertanyaan riset mana yang hanya terjawab dengan TEM (difraksi lokal, dislokasi, batas butir atomik).</p>
  <h4>Poin bahasan</h4>
  <p>Skala transisi: &gt; 10 nm (SEM), &lt; 10 nm / atomik / difraksi kristal lokal (TEM/STEM).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi kedua teknik disebut mikroskopi korelatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan SEM/EDS untuk memetakan morfologi luas dan menemukan daerah menarik (ROI); (2) angkat lamela tipis tepat di ROI dengan FIB; (3) periksa struktur internal di TEM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah menemukan retak kecil di dekat inklusi karbida dengan SEM, lamela FIB berketebalan 80 nm diangkat tepat melintasi ujung retak untuk melihat apakah dislokasi menumpuk di antarmuka karbida menggunakan TEM. Latihan: Sebutkan 2 informasi yang TIDAK bisa didapat dari pencitraan SE/BSE biasa namun mudah didapat di TEM! Jawaban: Susunan tumpukan bidang atomik resolusi tinggi (HRTEM) dan analisis difraksi elektron area terpilih (SAED).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail instrumen TEM dimulai pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 1; dari Bab 9.D ke Bab 10.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa penggunaan SEM untuk mengidentifikasi vektor Burgers dislokasi individual.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Arsitektur Kolom dan Mode Dasar TEM</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana lensa kondensor, objektif, intermediate, dan proyektor bekerja menghasilkan citra maupun pola difraksi.</p>

  <details>
  <summary><h3>A. Lensa Kondensor, Objektif, Intermediate, dan Proyektor</h3></summary>
  <p><strong>Catatan:</strong> Memetakan fungsi tiap grup lensa dari sumber elektron hingga layar fosfor/kamera CMOS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perpindahan antara Mode Pencitraan (Imaging) dan Mode Difraksi (Diffraction) dengan mengubah arus lensa intermediate.</p>
  <h4>Poin bahasan</h4>
  <p>Kondensor (C1, C2): mengatur ukuran &amp; kesejajaran berkas; Objektif: lensa terkuat pembuat citra pertama; Intermediate &amp; Proyektor: memperbesar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode Imaging: lensa intermediate terfokus ke bidang citra (image plane); Mode Diffraction: terfokus ke bidang fokus belakang (back focal plane, BFP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Sejajarkan berkas paralel dengan C2; (2) tempatkan sampel di bidang eucentric objektif; (3) tekan tombol DIFF untuk memindahkan fokus lensa intermediate ke BFP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat tombol DIFF ditekan pada TEM, pola bintik difraksi yang tadinya tersembunyi di bidang fokus belakang objektif langsung diperbesar ke layar pengamatan tanpa memindahkan sampel sedikit pun. Latihan: Di bidang mana bukaan objektif (objective aperture) ditempatkan untuk membuat citra Bright-Field? Jawaban: Di bidang fokus belakang (back focal plane) lensa objektif.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian desain kamera CMOS deteksi langsung dirujuk ke manual pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 9; lanjut ke Bab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bukaan SAED (selected area aperture) terletak di BFP (sebenarnya SAED terletak di bidang citra pertama objektif!).</p>
  </details>

  <details>
  <summary><h3>B. Posisi Eucentric dan Penyelarasan Goniometer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pentingnya mengatur tinggi z sampel agar tidak bergeser keluar bidang pandang saat dimiringkan (tilted).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan prosedur mencari eucentric height menggunakan mode wobble z.</p>
  <h4>Poin bahasan</h4>
  <p>Pada posisi eucentric, sumbu putar goniometer alpha berpotongan tepat dengan sumbu optik berkas elektron.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan tinggi z membuat fokus dan magnifikasi ikut berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Aktifkan wobbler goniometer (+/- 15 deg); (2) atur tinggi z stage hingga citra berhenti bergeser bolak-balik; (3) fokuskan citra hanya dengan arus objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sampel berada di tinggi eucentric yang benar, memiringkan sampel dari 0 deg ke 30 deg untuk mencari sumbu zona difraksi tetap menahan butir nanometer target di pusat layar. Latihan: Apa dampak memfokuskan sampel menggunakan tombol fokus objektif tanpa memperbaiki tinggi eucentric terlebih dahulu? Jawaban: Rasio skala perbesaran berubah dari kalibrasi standar pabrik dan sampel lari jauh saat dimiringkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Kestabilan holder double-tilt tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 10; dari Bab 10.A ke Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penyetelan tinggi eucentric saat bekerja pada mode SAED dan double-tilt.</p>
  </details>

  <details>
  <summary><h3>C. Bukaan Kondensor, Objektif, dan SAED</h3></summary>
  <p><strong>Catatan:</strong> Membedakan peran fisik ketiga bukaan (apertures) utama di dalam kolom TEM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan posisi penempatan serta efek masing-masing bukaan terhadap citra dan pola difraksi.</p>
  <h4>Poin bahasan</h4>
  <p>Condenser aperture: mengatur arus &amp; sudut konvergensi; Objective aperture: memilih berkas tertransmisi/terdifraksi (kontras); SAED aperture: membatasi area sampel pembentuk pola difraksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukaan objektif yang lebih kecil mempertajam kontras BF tetapi membatasi resolusi transfer frekuensi tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan condenser aperture untuk menyaring sinar luar; (2) masukkan objective aperture di BFP untuk BF/DF; (3) masukkan SAED aperture pada image plane untuk difraksi area lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Anda ingin mendapatkan pola difraksi dari satu nanopartikel berdiameter 50 nm, masukkan SAED aperture terkecil ke sekitar partikel, lalu tekan tombol DIFF (tanpa memasukkan objective aperture!). Latihan: Mengapa objective aperture harus dilepas saat mengambil citra HRTEM resolusi kisi atomik? Jawaban: Karena harus meloloskan baik berkas pusat (000) maupun berkas terdifraksi (hkl) agar keduanya dapat berinterferensi!</p>
  <h4>Batas Cakupan</h4>
  <p>Efek aberasi sferis pada pergeseran SAED disinggung di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 9-10; dari Bab 10.B ke Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan objective aperture terpasang terlalu kecil saat mencoba mengambil citra interferensi HRTEM.</p>
  </details>

  <details>
  <summary><h3>D. Kontras Massa-Tebal (Mass-Thickness Contrast)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme kontras paling dasar untuk sampel amorf (polimer, karbon, biologi) pada mode Bright-Field.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio atenuasi intensitas akibat ketebalan t dan nomor atom Z.</p>
  <h4>Poin bahasan</h4>
  <p>Daerah lebih tebal atau ber-Z lebih tinggi menghamburkan lebih banyak elektron ke luar sudut bukaan objektif sehingga tampak lebih gelap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Berlaku pendekatan eksponensial I / I_0 ~ exp(-N * sigma * t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan dua area dengan ketebalan atau unsur berbeda; (2) kecilkan bukaan objektif untuk memperkuat kontras; (3) amati kontras balik pada Dark-Field.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nanopartikel emas (Z=79, tebal 10 nm) di atas film karbon amorf tipis (Z=6, tebal 10 nm) tampak hitam pekat sangat kontras pada citra TEM Bright-Field akibat hamburan elastis kuat. Latihan: Mengapa pewarnaan berat (heavy metal staining, mis. uranil asetat) sering dipakai pada TEM biologi? Jawaban: Untuk meningkatkan nomor atom lokal Z sehingga memperkuat kontras massa-tebal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pencitraan cryo-EM bebas pewarnaan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 22; dari Bab 10.C ke Bab 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira area gelap pada kristal selalu disebabkan oleh ketebalan lebih besar (pada kristal, kontras difraksi jauh lebih dominan!).</p>
  </details>

  <details>
  <summary><h3>E. Kalibrasi Panjang Kamera (Camera Length, L) dan Pengenalan TEM</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konstanta kalibrasi ruang resiprokal pada mode difraksi TEM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung d-spacing bidang kristal dari jari-jari cincin/bintik difraksi R.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum Bragg sudut kecil: R * d = lambda * L (konstanta kamera).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan: R [mm atau piksel], d [nm atau Angstrom], lambda*L [nm*mm].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil pola difraksi sampel standar emas/aluminium polikristal; (2) ukur jari-jari cincin R_111, R_200; (3) hitung konstanta kalibrasi lambda*L aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada TEM 200 kV (lambda = 2,508 pm) dengan panjang kamera L = 400 mm, konstanta kamera adalah lambda*L = 1,003 nm*mm. Jika bintik difraksi pertama terletak pada R = 4,26 mm dari pusat, maka d = 1,003 / 4,26 = 0,2355 nm (bidang (111) emas!). Latihan: Jika panjang kamera L digandakan, apakah jari-jari pola difraksi R membesar atau mengecil? Jawaban: Membesar dua kali lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail indeksasi SAED dibahas penuh pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 18; dari Bab 10.D ke Bab 11.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai L nominal layar komputer tanpa mengkalibrasi dengan sampel standar polikristal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kontras Difraksi: Bright-Field, Dark-Field, dan Cacat Kristal</h2></summary>
<p><strong>Catatan:</strong> Mengupas metode pencitraan klasik TEM untuk mengungkap orientasi butir, kontur tekukan, batas butir, dan dislokasi.</p>

  <details>
  <summary><h3>A. Bright-Field (BF) vs Dark-Field (DF) dan Tilted DF</h3></summary>
  <p><strong>Catatan:</strong> Membedakan citra yang dibentuk dari berkas pusat tertransmisi (BF) terhadap berkas terdifraksi (DF).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan Centered (Tilted) Dark-Field dibanding Displaced-Aperture DF.</p>
  <h4>Poin bahasan</h4>
  <p>BF: objective aperture meloloskan berkas (000); DF: meloloskan satu berkas terdifraksi (hkl).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Centered DF memiringkan berkas datang agar berkas terdifraksi (hkl) jatuh tepat di sumbu optik (meminimalkan aberasi sferis/astigmatisme!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masuk ke mode difraksi dan pilih satu bintik terang (hkl); (2) gunakan mode Dark-Field tilt agar bintik (hkl) tepat di tengah layar; (3) pasang objective aperture kecil lalu kembali ke mode Imaging.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sampel nanokristalin heterogen, daerah kristal yang sedang memenuhi kondisi Bragg untuk bintik (hkl) tertentu tampak menyala terang menyolok di latar belakang hitam pada citra Dark-Field, memudahkan pengukuran ukuran butir individual. Latihan: Mengapa DF konvensional tanpa tilting menghasilkan citra yang buram dan bergeser? Jawaban: Karena berkas terdifraksi melewati bagian tepi lensa objektif yang beraberasi sferis sangat besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan DF untuk pemetaan ukuran partikel disinggung di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 22; lanjut ke Bab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil citra DF hanya dengan menggeser objective aperture ke bintik pinggir tanpa memiringkan berkas.</p>
  </details>

  <details>
  <summary><h3>B. Kondisi Dua-Berkas (Two-Beam Condition) dan Kesalahan Eksitasi (s)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyetelan goniometer agar hanya satu berkas pusat (000) dan satu berkas terdifraksi (g) yang aktif kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang ekstinsi xi_g dan pengaruh parameter deviasi Bragg s terhadap kontras.</p>
  <h4>Poin bahasan</h4>
  <p>I_g = (pi * t / xi_g)^2 * [sin(pi * t * s_eff) / (pi * t * s_eff)]^2 (teori kinematis/dinamis).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>s_eff = sqrt(s^2 + 1 / xi_g^2); nilai s = 0 berarti kondisi Bragg eksak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Miringkan sampel sampai satu garis Kikuchi memotong tepat satu bintik g; (2) aktifkan kondisi s sedikit positif untuk kontras tajam; (3) amati kontras ketebalan (thickness fringes).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika panjang ekstinsi suatu logam adalah xi_g = 30 nm, maka pada kondisi Bragg tepat (s = 0), garis gelap-terang ketebalan (thickness fringes) berulang setiap selang ketebalan Delta t = 30 nm di bagian tepi sampel berbentuk baji! Latihan: Apa yang dimaksud bend contour (kontur tekukan) pada citra BF TEM? Jawaban: Pita gelap melengkung yang berpindah saat sampel dimiringkan akibat perubahan orientasi lokal yang memotong sudut Bragg.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan persamaan Howie-Whelan lengkap berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 24 dan Bab 26; dari Bab 11.A ke Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bend contour gelap melengkung adalah cacat batas butir atau retakan fisik.</p>
  </details>

  <details>
  <summary><h3>C. Pencitraan Dislokasi dan Weak-Beam Dark-Field (WBDF)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan teori kontras difraksi dengan kemampuan melihat inti dislokasi beresolusi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kondisi WBDF (s besar) mempersempit lebar garis dislokasi dari ~10 nm menjadi ~1-2 nm.</p>
  <h4>Poin bahasan</h4>
  <p>Lebar citra dislokasi pada 2-beam kuat: ~ xi_g / 3 (~10 nm); pada WBDF (g, 3g): ~ 1-2 nm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi umum WBDF: atur (3g) di posisi Bragg sehingga s_g bernilai besar positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Setel dua-berkas awal (g, 0); (2) miringkan hingga bintik 3g memotong garis Kikuchi; (3) ambil citra DF dari bintik lemah g.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tembaga, dua dislokasi parsial Shockley terpisah sekitar ~4-5 nm; pada BF kuat keduanya tampak menyatu sebagai satu garis tebal ~10 nm, namun pada WBDF (g, 3g) keduanya terpisah tajam sehingga energi stacking fault gamma_SF dapat diukur langsung! Latihan: Apa kelemahan utama metode WBDF? Jawaban: Intensitas sinyal sangat lemah sehingga membutuhkan waktu paparan kamera lama dan rentan drift.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan kriteria g . b = 0 diulas ringkas pada Blueprint Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 26; dari Bab 11.B ke Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan intensitas tinggi cepat pada mode weak-beam seperti halnya BF biasa.</p>
  </details>

  <details>
  <summary><h3>D. Fringe Stacking Fault dan Batas Butir Miring</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pola garis-garis sejajar periodik yang muncul akibat bidang cacat 2D yang miring terhadap berkas elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat simetri fringe terluar pada BF (simetris) dan DF (asimetris) untuk menentukan sisi atas/bawah sampel.</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran fasa alpha = 2 pi * g . R (R = vektor translasi stacking fault, mis. (1/6)&lt;112&gt;).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada stacking fault: g . R = +/- 1/3 atau 2/3 (kontras kuat); bila g . R = bulat -&gt; tidak tampak!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Amati pola garis sejajar pada bidang miring; (2) bandingkan warna fringe paling luar (terang/gelap) antara BF dan DF; (3) tentukan arah kemiringan bidang cacat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sepasang fringe terluar tampak sama-sama terang pada citra BF tetapi berlawanan (satu terang, satu gelap) pada citra DF, itu adalah ciri klasik stacking fault miring (alpha-fringe) di dalam foil TEM. Latihan: Apa yang menyebabkan pola moire muncul pada dua kristal bertumpuk? Jawaban: Interferensi dua set bidang kristal yang memiliki sedikit perbedaan parameter kisi (translational moire) atau sedikit rotasi (rotational moire).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis presisi frinji moire dibahas di Bab 11.E.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 25; dari Bab 11.C ke Bab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pola garis-garis stacking fault miring adalah artefak goresan permukaan sampel.</p>
  </details>

  <details>
  <summary><h3>E. Pola Frinji Moire (Translasi dan Rotasi)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembentukan pita lebar periodik saat dua kisi kristal bertumpuk saling berinterferensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung spasi pita moire D_m untuk kasus perbedaan parameter kisi maupun rotasi kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Translasi: D_m = (d_1 d_2) / |d_1 - d_2|; Rotasi: D_m = d / (2 sin(theta/2)) ~ d / theta.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembesaran optik alami: spasi moire jauh lebih besar daripada spasi kisi atomik asli.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi apakah dua kristal tumpang tindih; (2) ukur spasi D_m pita moire; (3) hitung perbedaan jarak bidang atau sudut rotasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika dua lapisan graphene (d = 0,213 nm) bertumpuk dengan rotasi kecil theta = 2 deg (0,0349 rad), maka pola moire yang muncul memiliki spasi super-periodik D_m = 0,213 / 0,0349 = 6,10 nm! Latihan: Mengapa frinji moire sering menipu pemula pada citra HRTEM? Jawaban: Karena pita lebar ~5 nm sering salah dikira sebagai jarak kisi atomik sejati atau bidang dislokasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fisika elektronik twisted bilayer graphene berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 23; dari Bab 11.D ke Bab 12.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap spasi frinji moire langsung sama dengan jarak antar-bidang kristal d_hkl.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Difraksi Elektron di TEM: SAED, CBED, dan Kikuchi</h2></summary>
<p><strong>Catatan:</strong> Membahas metode penentuan fasa kristal, orientasi kristalografi, dan ketebalan lokal menggunakan pola difraksi elektron.</p>

  <details>
  <summary><h3>A. Difraksi Area Terpilih (SAED): Bintik Tunggal vs Cincin Polikristal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pola bintik periodik kristal tunggal, cincin kontinu polikristal, dan cincin halo difus material amorf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengindeks pola SAED kristal tunggal kubik untuk menentukan sumbu zona [uvw].</p>
  <h4>Poin bahasan</h4>
  <p>Aturan perkalian vektor zona: [uvw] = g_1 x g_2; aturan penjumlahan: g_3 = g_1 + g_2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan indeksasi rasio: R_2 / R_1 = d_1 / d_2 dan sudut antar-vektor phi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur jarak R_1, R_2 dari bintik pusat (000) dan sudut phi di antaranya; (2) hitung d_1, d_2 dari konstanta lambda*L; (3) cocokkan dengan rasio kubik FCC/BCC dan sudut teori untuk menemukan (hkl).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kristal FCC dengan rasio R_2 / R_1 = 1,00 dan sudut phi = 70,5 deg antara dua bintik terdekat, keduanya merupakan bidang {111} (karena sudut antara (111) dan (1-11) adalah 70,53 deg), dan perkalian silang memberi sumbu zona [1 0 -1] (keluarga &lt;110&gt;!). Latihan: Apa ciri visual pola SAED dari nanopartikel berukuran sangat kecil (3 nm) yang tersebar acak? Jawaban: Cincin konsentris diskret yang sedikit melebar (efek Scherrer).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan dengan difraksi sinar-X serbuk dirujuk ke Blueprint Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 18; lanjut ke Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pola SAED dari satu sumbu zona kubik sudah bebas ambiguitas antara (110) dan (-1-10).</p>
  </details>

  <details>
  <summary><h3>B. Indeksasi Pola Cincin Polikristal dan Penentuan Struktur</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis urutan rasio jari-jari cincin difraksi untuk mengidentifikasi kisi kubik SC, BCC, dan FCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung parameter kisi a rata-rata dari beberapa cincin sekaligus.</p>
  <h4>Poin bahasan</h4>
  <p>SC: sqrt(1, 2, 3, 4, 5, 6); BCC: sqrt(2, 4, 6, 8, 10, 12); FCC: sqrt(3, 4, 8, 11, 12, 16).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio R_2 / R_1: FCC = sqrt(4/3) = 1,155; BCC = sqrt(4/2) = 1,414; SC = 1,414.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur jari-jari R_i minimal 4 cincin pertama; (2) hitung rasio R_i / R_1 dan kuadratnya; (3) identifikasi kisi Bravais lalu hitung a = d_hkl * sqrt(h^2+k^2+l^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pola cincin polikristal aluminium menghasilkan rasio R_i / R_1 = 1,00; 1,155; 1,633; 1,915 -&gt; kuadrat rasio kali 3 = 3, 4, 8, 11, khas struktur FCC! Latihan: Mengapa cincin (100) tidak muncul pada pola difraksi kristal FCC? Jawaban: Karena aturan pemadaman sistematis FCC menuntut indeks h, k, l seluruhnya genap atau seluruhnya ganjil.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan pemadaman grup ruang lanjut dibahas di Blueprint Buku 01.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 18; dari Bab 12.A ke Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membedakan BCC dari SC hanya dari dua cincin pertama (keduanya sama-sama memiliki rasio R_2/R_1 = sqrt(2)!).</p>
  </details>

  <details>
  <summary><h3>C. Garis Kikuchi dan Navigasi Presisi Orientasi Sampel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan asal-usul pasangan garis terang-gelap Kikuchi akibat hamburan tak-elastik diikuti difraksi Bragg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan peta Kikuchi sebagai kompas 3D untuk memiringkan sampel tepat ke sumbu zona target.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak sudut antar-garis pasangan Kikuchi tepat sama dengan 2 theta_B; garis tengah memotong simpul zona [uvw].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semakin tebal sampel (dalam batas transmisi), semakin jelas garis Kikuchi terbentuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Amati perpotongan pita Kikuchi (peta bintang); (2) gunakan kendali goniometer alpha/beta untuk menggeser simpul zona menuju pusat berkas; (3) kunci posisi saat bintik difraksi simetris sempurna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jarak sudut antara sepasang garis Kikuchi (220) pada Si (d = 0,192 nm) di TEM 200 kV (lambda = 2,508 pm) adalah 2 theta_B = lambda / d = 0,002508 / 0,192 = 0,01306 rad = 0,748 deg. Latihan: Mengapa sampel ultra-tipis (&lt; 10 nm) sulit memunculkan garis Kikuchi tajam? Jawaban: Karena probabilitas hamburan tak-elastik pendahulunya terlalu rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemanfaatan pola Kikuchi otomatis pada EBSD disinggung di Bab 6.E.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 19; dari Bab 12.B ke Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap garis Kikuchi hanya bergerak di layar tanpa mengikuti orientasi fisik kisi kristal (garis Kikuchi terkunci erat ke kristal!).</p>
  </details>

  <details>
  <summary><h3>D. Difraksi Berkas Konvergen (CBED) dan Simetri 3D</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana berkas terfokus kerucut mengubah bintik difraksi menjadi cakram (disk) berisi pola intensitas kaya informasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan pola garis di dalam cakram CBED untuk menentukan ketebalan lokal sampel t dan grup titik 3D.</p>
  <h4>Poin bahasan</h4>
  <p>Metode Kelly (Kossel-Möllenstedt fringes): (s_i / n_i)^2 = (1 / xi_g^2)*(1/n_i^2) - 1/t^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CBED dapat membedakan apakah kristal memiliki pusat inversi (tidak mungkin dibedakan oleh hukum Friedel di SAED biasa!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Fokuskan probe konvergen ke area nanometer; (2) amati cakram (000) dan (hkl) yang tidak tumpang tindih; (3) ukur posisi garis gelap minimum untuk menghitung ketebalan t (akurasi ~2%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sampel silikon berketebalan ~80 nm, pola CBED memungkinkan pengukuran ketebalan lokal di titik tertentu dengan ketelitian +/- 2 nm sekaligus mengonfirmasi simetri 4-lipat pada zona [001]. Latihan: Mengapa cakram CBED dapat melanggar hukum Friedel yang berlaku di SAED? Jawaban: Karena interaksi difraksi dinamis kuat di dalam berkas konvergen peka terhadap fasa struktur 3D.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan Bloch-wave CBED berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 20-21; dari Bab 12.C ke Bab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ukuran sudut diameter cakram CBED ditentukan oleh ukuran butir kristal (sebenarnya ditentukan oleh condenser aperture dan C2!).</p>
  </details>

  <details>
  <summary><h3>E. Difraksi Nano-Beam (NBED) dan Pemetaan Regangan (4D-STEM)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau perkembangan modern memindai ribuan titik pola difraksi nano-beam untuk memetakan regangan kisi lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran regangan elastis eps = -Delta g / g dari posisi bintik difraksi.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep 4D-STEM: setiap piksel (x, y) ruang nyata menyimpan citra difraksi 2D (q_x, q_y).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas regangan mencapai ~ 0,05 - 0,1% dengan resolusi spasial ~1-2 nm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pindai probe paralel berdiameter ~1 nm melintasi area transistor/antarmuka; (2) simpan pola difraksi 2D per piksel; (3) ukur pergeseran pusat massa bintik (hkl) relatif terhadap daerah referensi tak-teregang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam rekayasa transistor FinFET SiGe, pemetaan regangan NBED/4D-STEM mampu memetakan profil regangan tekan sebesar -1,5% di saluran silikon dengan resolusi 1 nm. Latihan: Apa batas utama metode pemetaan regangan berbasis pergeseran posisi bintik? Jawaban: Perubahan ketebalan lokal atau tekukan sampel (bend contour) dapat menggeser posisi pusat bintik secara asimetris.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma pengolahan data 4D-STEM besar (py4DSTEM) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 18 dan Bab 21; dari Bab 12.D ke Bab 13.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai puncak regangan lokal tunggal tanpa memverifikasi daerah referensi bebas-regangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: High-Resolution TEM (HRTEM) dan Kontras Fasa</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana interferensi antara berkas pusat dan berkas terdifraksi membentuk citra bidang kisi atomik serta batas tafsirnya.</p>

  <details>
  <summary><h3>A. Mekanisme Kontras Fasa (Phase Contrast)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran fasa sangat kecil yang dialami gelombang elektron saat melewati potensial atomik kristal sangat tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa sampel HRTEM wajib ultra-tipis (&lt; 20-30 nm) dan mendekati aproksimasi weak phase object (WPOA).</p>
  <h4>Poin bahasan</h4>
  <p>T(x, y) = exp(i * sigma * V_p(x, y)) ~ 1 + i * sigma * V_p(x, y) (untuk sampel tipis).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa perubahan fasa oleh lensa objektif (defokus + C_s), objek fasa murni tidak menghasilkan kontras!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pastikan ketebalan sampel &lt; ~20 nm; (2) lepas objective aperture agar minimal 2 berkas berinterferensi; (3) atur defokus optimal untuk mengubah perbedaan fasa menjadi intensitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Citra HRTEM merupakan pola interferensi kuantum, bukan bayangan fotografi langsung atom: bergantung pada defokus dan ketebalan, kolom atom bisa tampak sebagai titik HITAM maupun titik PUTIH! Latihan: Mengapa menafsirkan posisi titik terang HRTEM langsung sebagai lokasi atom sangat berbahaya? Jawaban: Karena pembalikan kontras (contrast reversal) terjadi akibat osilasi fungsi transfer kontras (CTF) terhadap defokus dan ketebalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi HRTEM multislice wajib digunakan untuk validasi model atomik.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 28; lanjut ke Bab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap titik putih pada setiap foto HRTEM selalu tepat menunjukkan posisi inti atom.</p>
  </details>

  <details>
  <summary><h3>B. Fungsi Transfer Kontras (CTF) dan Defokus Scherzer</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi sin(chi(u)) yang memodulasi amplitudo dan tanda tiap frekuensi spasial u pada lensa objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung defokus Scherzer Delta f_Sch dan resolusi titik (point resolution) d_Sch.</p>
  <h4>Poin bahasan</h4>
  <p>chi(u) = pi * Delta f * lambda * u^2 + (pi / 2) * C_s * lambda^3 * u^4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Defokus Scherzer: Delta f_Sch = -1,2 * sqrt(C_s * lambda) (underfocus); resolusi titik: d_Sch = 0,66 * (C_s * lambda^3)^(1/4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan nilai C_s dan lambda; (2) hitung Delta f_Sch dalam nm; (3) hitung batas titik potong pertama kurva CTF (d_Sch).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk TEM 200 kV (lambda = 2,508 pm) dengan C_s = 1,0 mm, defokus Scherzer adalah Delta f_Sch = -1,2 * sqrt(1e-3 * 2,508e-12) = -60,1 nm, dan resolusi titiknya adalah d_Sch = 0,66 * (1e-3 * (2,508e-12)^3)^(1/4) = 0,234 nm (2,34 Angstrom). Latihan: Mengapa kita tidak pernah memotret HRTEM tepat pada defokus nol (Delta f = 0)? Jawaban: Karena pada defokus nol, suku pertama CTF hilang sehingga kontras frekuensi spasial rendah-menengah sangat lemah.</p>
  <h4>Batas Cakupan</h4>
  <p>Perluasan ke koreksi C_s negatif (NCSI) dirujuk ke literatur khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 28; dari Bab 13.A ke Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda antara underfocus (negatif, Delta f &lt; 0) dan overfocus (positif).</p>
  </details>

  <details>
  <summary><h3>C. Redaman Amplop CTF dan Batas Informasi (Information Limit)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana koherensi parsial (sebaran energi kromatik dan sudut sumber) meredam transfer frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan resolusi titik (point resolution) dari batas informasi (information limit).</p>
  <h4>Poin bahasan</h4>
  <p>Envelope total E(u) = E_s(u) (koherensi spasial) * E_c(u) (koherensi kromatik/redaman energi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada TEM modern FEG 200 kV tanpa korektor: d_Sch ~ 0,23 nm, sedangkan batas informasi mencapai ~ 0,12 nm!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi FFT citra film amorf untuk melihat cincin Thon terjauh; (2) tandai batas lenyapnya cincin (batas informasi); (3) perhatikan redaman asimetris bila ada drift.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah sampel TEM dipotret pada perbesaran tinggi tetapi mengalami getaran mekanis lantai sebesar 0,15 nm, batas informasi pada pola FFT langsung terpotong di ~0,15 nm (tidak bisa menembus 0,10 nm meskipun lensa sempurna!). Latihan: Apa tanda visual drift mekanis satu arah pada pola cincin Thon FFT HRTEM? Jawaban: Cincin Thon terpotong di sepanjang arah drift (mirip kupu-kupu/band terhapus).</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik rekonstruksi exit-wave dari deret defokus (focal series) tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 28; dari Bab 13.B ke Bab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan batas informasi tertinggi di FFT dengan resolusi titik Scherzer bebas-pembalikan-kontras.</p>
  </details>

  <details>
  <summary><h3>D. Analisis FFT Lokal dan Pengukuran Spasi Kisi (d-spacing)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan transformasi Fourier cepat (FFT) pada area nanopartikel kecil (5 nm) di citra HRTEM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jarak antar-bidang d-spacing lokal dan sudut antar-bidang dari pola bintik FFT.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak radial bintik di FFT [nm^(-1)] = 1 / d [nm].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sangat berguna ketika partikel terlalu kecil untuk menghasilkan sinyal SAED bersih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih kotak ROI tepat di atas satu nanopartikel tunggal; (2) jalankan FFT 2D (mis. di ImageJ/DigitalMicrograph); (3) ukur jarak antar-pasangan bintik simetris 2R dan hitung d = 2 / (2R) = 1 / R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sepasang bintik FFT pada sebuah nanopartikel memiliki jarak total 2R = 8,50 nm^(-1), maka R = 4,25 nm^(-1) sehingga jarak bidang kisi atomiknya adalah d = 1 / 4,25 = 0,235 nm (cocok dengan bidang (111) Au atau Ag!). Latihan: Mengapa FFT tidak bisa menggantikan SAED dalam menentukan sudut Bragg eksak? Jawaban: Karena kalibrasi FFT bergantung pada kalibrasi magnifikasi citra (galat umumnya 1-3%, lebih kasar dari SAED).</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan Inverse FFT (IFFT) dengan masking bintik harus dilakukan hati-hati untuk menghindari artefak filter.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 28; dari Bab 13.C ke Bab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan masking IFFT terlalu sempit pada daerah amorf sehingga menciptakan pola kisi atomik palsu.</p>
  </details>

  <details>
  <summary><h3>E. Validasi dengan Simulasi Multislice (Pengantar Konseptual)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep pemotongan kristal menjadi irisan tipis berurutan (slices) untuk memecahkan persamaan Schrodinger dinamis elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan deret citra simulasi vs eksperimen sebagai fungsi ketebalan t dan defokus Delta f.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks peta simulasi (defocus-thickness map) membuktikan keabsahan interpretasi posisi atom.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perangkat lunak standar: JEMS, QSTEM, atau abTEM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bangun model struktur kristal 3D; (2) potong ke lapisan tipis ~0,1-0,2 nm; (3) propagasikan gelombang elektron dan terapkan CTF lensa objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada antarmuka oksida perovskit seperti SrTiO_3, simulasi multislice memastikan apakah kolom titik terang yang teramati adalah kolom Sr (Z=38) atau kolom Ti-O (Z=22+8) pada ketebalan dan defokus tertentu. Latihan: Mengapa teori kinematis sederhana gagal untuk mensimulasikan citra HRTEM sampel &gt; 5 nm? Jawaban: Karena hamburan jamak dinamis elektron (re-diffraction) menjadi sangat kuat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kode komputasi multislice Python penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 28; dari Bab 13.D ke Bab 14.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempublikasikan klaim posisi atomik eksak pada antarmuka rumit dari HRTEM non-koreksi tanpa simulasi validasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: STEM, Kontras Z, dan Spektroskopi Analitik TEM (EDS &amp; EELS)</h2></summary>
<p><strong>Catatan:</strong> Membahas kombinasi unggul probe sub-angstrom STEM dengan pemetaan atomik HAADF, EDS, dan EELS.</p>

  <details>
  <summary><h3>A. Arsitektur STEM dan Detektor Annular (HAADF, ABF, BF)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana berkas terfokus dipindai seperti SEM tetapi mengumpulkan elektron yang menembus sampel tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sudut koleksi detektor BF (&lt;10 mrad), ABF (10-20 mrad), dan HAADF (&gt;50-70 mrad).</p>
  <h4>Poin bahasan</h4>
  <p>HAADF (High-Angle Annular Dark-Field): menangkap hamburan termal difus Rutherford pada sudut tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Intensitas HAADF sebanding dengan t * Z^alpha (alpha ~ 1,6 - 2,0), bebas pembalikan kontras!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Fokuskan probe sekecil mungkin pada sampel; (2) kumpulkan elektron sudut tinggi di detektor cincin HAADF; (3) amati titik terang yang langsung mewakili kolom atom berat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada antarmuka GaN (Z_Ga = 31) / InGaN (Z_In = 49), citra HAADF-STEM menampilkan lapisan kaya indium secara langsung jauh lebih terang tanpa efek osilasi kontras HRTEM! Latihan: Detektor STEM mana yang paling baik untuk melihat kolom atom sangat ringan seperti oksigen (Z=8) atau litium (Z=3)? Jawaban: Detektor ABF (Annular Bright-Field) atau iDPC (integrated Differential Phase Contrast).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori pencitraan iDPC modern dirujuk ke jurnal mikroskopi terbaru.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 22 dan Bab 29; lanjut ke Bab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap citra HAADF tetap bebas distorsi pada sampel yang tidak sejajar tepat di sumbu zona kristal.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan HAADF-STEM vs HRTEM</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbandingan langsung antara kedua metode pencitraan resolusi atomik paling populer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih teknik optimal berdasarkan apakah sampel memuat atom berat/ringan dan kepekaan terhadap defokus.</p>
  <h4>Poin bahasan</h4>
  <p>HRTEM: paralel, cepat (kamera 2D), kontras fasa peka defokus; HAADF-STEM: pindai probe, bebas contrast reversal, peka Z.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keduanya mencapai resolusi sub-angstrom pada alat modern terkoreksi-C_s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cek perbedaan nomor atom Z antar-unsur; (2) cek ketahanan sampel terhadap arus probe lokal tinggi; (3) pilih HAADF untuk Z-contrast atau HRTEM/ABF untuk elemen ringan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk melihat atom katalis tunggal platinum (Pt, Z=78) di atas penyangga karbon ringan (Z=6), HAADF-STEM jauh lebih unggul karena titik Pt tunggal menyala sangat terang di atas latar gelap karbon. Latihan: Apa kelemahan HAADF-STEM pada sampel yang sangat rentan kerusakan radiasi berkas (beam-sensitive)? Jawaban: Kerapatan arus probe yang sangat terfokus di satu kolom atom dapat merusak struktur lokal dengan cepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup cryo-STEM biologis.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 28-29; dari Bab 14.A ke Bab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap STEM tidak dipengaruhi oleh pergeseran (drift) selama pemindaian frame lambat.</p>
  </details>

  <details>
  <summary><h3>C. Spektroskopi EDS di TEM/STEM dan Hukum Cliff-Lorimer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan resolusi spasial EDS pada sampel tipis TEM (tidak ada teardrop volume interaksi besar!).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio konsentrasi dua unsur C_A / C_B menggunakan faktor sensitivitas Cliff-Lorimer k_AB.</p>
  <h4>Poin bahasan</h4>
  <p>C_A / C_B = k_AB * (I_A / I_B) (pendekatan thin-film tanpa koreksi serapan/fluoresensi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi spasial STEM-EDS mencapai skala nanometer hingga atomik pada detektor SDD sudut besar (solid angle ~1 sr).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kumpulkan spektrum pada mode STEM; (2) ukur intensitas bersih puncak A dan B; (3) kalikan dengan faktor k_AB terkalibrasi (atau hitung k-factor teoretis).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sampel tipis paduan Cu-Ni dengan I_Cu / I_Ni = 1,50 dan faktor Cliff-Lorimer k_CuNi = 1,08, rasio beratnya adalah C_Cu / C_Ni = 1,08 * 1,50 = 1,62 -&gt; 61,8 wt% Cu dan 38,2 wt% Ni. Latihan: Kapan asumsi thin-film Cliff-Lorimer mulai gagal? Jawaban: Ketika ketebalan sampel &gt; ~100-150 nm sehingga serapan sinar-X berenergi rendah mulai signifikan (memerlukan koreksi zeta-factor).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan penuh koreksi serapan zeta-factor dirujuk ke Williams &amp; Carter Bab 35.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 35; dari Bab 14.B ke Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan hukum Cliff-Lorimer pada sampel tebal 300 nm tanpa memeriksa serapan unsur ringan.</p>
  </details>

  <details>
  <summary><h3>D. Spektroskopi Rugi Energi Elektron (EELS): Prinsip dan Fitur</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan spektroskopi pelengkap EDS yang sangat unggul untuk unsur ringan (Li, B, C, N, O) dan keadaan valensi kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi tiga wilayah utama spektrum EELS: Zero-Loss Peak, Low-Loss (Plasmon), dan Core-Loss (Edges).</p>
  <h4>Poin bahasan</h4>
  <p>Zero-Loss (E=0 eV); Low-Loss (&lt;50 eV, plasmon -&gt; ketebalan t/lambda_in); Core-Loss (&gt;50 eV, ionisasi tepi K, L, M -&gt; unsur &amp; valensi!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi energi EELS ~0,1-0,7 eV (lebih dari 100 kali lebih tajam dari EDS ~130 eV!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Arahkan berkas tertransmisi ke spektrometer prisma magnetik; (2) ukur t/lambda_in dari rasio logaritmik ln(I_tot / I_ZLP); (3) amati tepi ionisasi unsur dan pergeseran kimia (ELNES).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rasio tinggi dan posisi tepi L_3/L_2 besi pada spektrum EELS core-loss mampu membedakan secara pasti antara Fe^2+ (FeO) dan Fe^3+ (Fe_2O_3) dengan resolusi spasial sub-nanometer! Latihan: Mengapa EELS dapat mengukur ketebalan relatif sampel t / lambda_in tanpa sampel standar? Jawaban: Dari rumus log-ratio t / lambda_in = ln(I_total / I_ZLP) akibat hamburan tak-elastik Poisson.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan multiplet struktur halus ELNES dirujuk ke literatur EELS (Egerton).</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 37-39; dari Bab 14.C ke Bab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan EELS pada sampel terlalu tebal (t / lambda_in &gt; 1,5) sehingga hamburan jamak merusak struktur tepi ionisasi.</p>
  </details>

  <details>
  <summary><h3>E. Komplementaritas EDS vs EELS dalam Karakterisasi Material</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan pemilihan cepat antara EDS dan EELS untuk berbagai masalah penelitian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan keunggulan masing-masing spektroskopi berdasarkan nomor atom Z, ketebalan sampel, dan informasi ikatan kimia.</p>
  <h4>Poin bahasan</h4>
  <p>EDS: unggul Z &gt;= 11, cepat, rentang energi lebar (0-30 keV), tidak terlalu sensitif tebal; EELS: unggul Z = 3-14 (Li, C, N, O), valensi/hibridisasi (sp^2 vs sp^3 karbon!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak instrumen STEM modern menjalankan EDS dan EELS secara simultan (Dual-EELS + EDS).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan unsur target (ringan vs berat); (2) cek apakah informasi keadaan oksidasi/ikatan diperlukan; (3) pilih EDS, EELS, atau keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baterai lithium-ion, EELS adalah satu-satunya teknik yang dapat memetakan distribusi Li (Z=3) dan perubahan valensi Co^3+/Co^4+ sekaligus, sedangkan EDS sangat efektif memetakan rasio Ni:Mn:Co secara cepat. Latihan: Bagaimana membedakan karbon grafit (sp^2) dari intan (sp^3) dengan EELS? Jawaban: Karbon sp^2 memiliki puncak pra-tepi pi* yang tajam pada ~285 eV, sedangkan intan sp^3 murni tidak memilikinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian preparasi sampel agar bebas oksidasi dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 35-38; dari Bab 14.D ke Bab 15.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mendeteksi unsur litium (Li, energi K = 54 eV) menggunakan detektor EDS standar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Preparasi Sampel SEM dan TEM</h2></summary>
<p><strong>Catatan:</strong> Menekankan prinsip emas mikroskopi: kualitas data tidak pernah lebih baik daripada kualitas preparasi sampelnya.</p>

  <details>
  <summary><h3>A. Preparasi Sampel SEM: Pembersihan, Mounting, dan Sputter Coating</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan langkah dasar memastikan sampel konduktif, bersih, dan terikat kuat di stub aluminium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih material pelapis konduktif (Au, Pt, Ir, C) sesuai tujuan pencitraan atau EDS.</p>
  <h4>Poin bahasan</h4>
  <p>Ketebalan pelapisan tipikal: 3-10 nm; pelapisan karbon untuk EDS (menghindari tumpang tindih puncak logam berat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk nanopartikel dari suspensi: teteskan di atas wafer silikon bersih lalu keringkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bersihkan minyak/debu ultrasonik (etanol/aseton); (2) tempelkan di stub dengan pita karbon/pasta perak; (3) lakukan sputter coating bila sampel isolator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sampel keramik oksida akan dianalisis komposisi fosfor atau niobium dengan EDS, hindari pelapisan emas (Au) dan gunakan pelapisan karbon tipis (~10 nm) atau mode VP-SEM. Latihan: Mengapa sampel biologis berair harus melewati pengeringan titik kritis (critical point drying) sebelum dimasukkan ke SEM vakum tinggi? Jawaban: Untuk menghindari tegangan permukaan air yang meruntuhkan struktur sel halus saat menguap.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik freeze-fracture biologis tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 20; lanjut ke Bab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melapisi sampel isolator bertekstur halus terlalu tebal (&gt;30 nm) sehingga menutupi pori-pori asli.</p>
  </details>

  <details>
  <summary><h3>B. Preparasi Sampel TEM: Suspensi Serbuk di Grid Karbon</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode paling cepat dan umum untuk nanopartikel, nanowire, dan serbuk katalis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih grid tembaga/nikel/emas dengan film karbon berlubang (holey/lacey carbon).</p>
  <h4>Poin bahasan</h4>
  <p>Ukuran grid standar: diameter 3,05 mm; mesh 200-400.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dispersi ultrasonik dalam pelarut mudah menguap (etanol/IPA) mencegah aglomerasi berlebih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Dispersikan serbuk sangat encer di pelarut; (2) teteskan 1-2 mikroliter ke atas grid karbon; (3) biarkan kering sempurna di ruang bebas debu (minimal 1 jam/lampu hangat).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menganalisis partikel tembaga dengan EDS di TEM, jangan gunakan grid Cu (akan memunculkan puncak palsu Cu raksasa!); gunakan grid nikel (Ni) atau molibdenum (Mo). Latihan: Mengapa film lacey/holey carbon lebih disukai daripada film karbon kontinu untuk HRTEM? Jawaban: Karena sebagian partikel menggantung melintasi lubang tanpa latar belakang karbon amorf yang mengganggu kontras fasa!</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian penanganan bahan beracun tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 10; dari Bab 15.A ke Bab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat suspensi serbuk terlalu pekat sehingga partikel bertumpuk tebal dan tidak tembus elektron.</p>
  </details>

  <details>
  <summary><h3>C. Penipisan Mekanis, Dimple Grinding, dan Ion Milling (PIPS)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan jalur klasik pembuatan foil logam/keramik ruah hingga ketebalan &lt; 100 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan urutan pemotongan disk 3 mm, penggerindaan cekung (dimpling), dan penembakan ion Ar+.</p>
  <h4>Poin bahasan</h4>
  <p>Disk 3 mm -&gt; poles mekanis ~100 um -&gt; dimple pusat ~15-20 um -&gt; Ar+ ion milling (sudut rendah 4-8 deg) sampai tembus lubang kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah tembus elektron berada tepat di pinggir lubang tipis berbentuk baji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Potong dan gerinda datar hingga 100 um; (2) buat cekungan dimple di pusat disk; (3) lakukan ion milling sudut rendah dengan pendinginan LN_2 hingga muncul lubang mikroskopis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penggunaan sudut tembak ion Ar+ sangat rendah (4-6 deg) dan energi rendah pada tahap pemolesan akhir (&lt;1 keV) meminimalkan ketebalan lapisan amorf permukaan dari ~10 nm menjadi &lt;2 nm. Latihan: Apa tanda visual utama pada foil hasil ion milling bahwa daerah pengamatan telah siap untuk HRTEM? Jawaban: Terdapat tepi tipis bening tembus pandang tepat mengelilingi lubang tengah kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Elektropolishing khusus logam (twin-jet) disinggung singkat pada literatur metalografi.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 10; dari Bab 15.B ke Bab 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan energi ion Ar+ terlalu tinggi (5 keV) sampai akhir sehingga merusak kristal menjadi lapisan amorf tebal.</p>
  </details>

  <details>
  <summary><h3>D. Focused Ion Beam (FIB-SEM) Lift-Out untuk Area Spesifik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik presisi mutakhir menggunakan berkas ion Ga+ (atau plasma Xe+) untuk memotong lamela TEM tepat di lokasi target (mis. satu transistor atau ujung retak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurutkan langkah lift-out: deposisi proteksi Pt, parit (trenching), pengangkatan jarum mikro, penempelan di grid setengah-bulan, dan penipisan akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Lapisan pelindung Pt/C setebal ~1-2 um mencegah kerusakan atas oleh ion Ga+.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penipisan akhir (final polishing) dilakukan pada tegangan rendah (2-5 kV Ga+) untuk menekan lapisan amorf dan implantasi Ga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Deposite strip pelindung Pt di atas lokasi ROI; (2) gali dua parit di depan dan belakang; (3) angkat lamela ke grid Omniprobe lalu tipiskan hingga &lt; 80 nm (transparan di 5 kV SEM!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: FIB-SEM memungkinkan pembuatan lamela lintas-batas tepat di tengah satu butir atau sambungan las berlebar 100 nm yang mustahil dicapai dengan metode dimpling acak. Latihan: Mengapa puncak Ga selalu muncul pada spektrum EDS sampel hasil FIB? Jawaban: Karena ion galium (Ga+) tertanam di lapisan permukaan tipis lamela selama proses pemotongan.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan Cryo-FIB untuk sampel lunak berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 10; Goldstein dkk. (2018), Bab 22; dari Bab 15.C ke Bab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah pembersihan tegangan rendah akhir sehingga lamela ber-mantel amorf tebal yang mengaburkan HRTEM.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi Artefak Preparasi Sampel</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ciri khas artefak mekanis (dislokasi baru), kimia (oksida/sisa etsa), dan ion (amorfisasi/implantasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi dan mengisolasi artefak preparasi sebelum menyimpulkan struktur asli sampel.</p>
  <h4>Poin bahasan</h4>
  <p>Ciri artefak: lapisan amorf seragam di tepi, puncak Ga/Cu/Ar di EDS, kerapatan dislokasi palsu di pinggir retakan mekanis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembandingan minimal dua metode preparasi (bila memungkinkan) meningkatkan kepercayaan hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa tepi sampel pada HRTEM untuk mengukur tebal lapisan amorf; (2) cek spektrum EDS untuk unsur grid/ion/pelapis; (3) dokumentasikan seluruh langkah preparasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika spektrum TEM-EDS sampel baja menunjukkan puncak kecil Ar (2,96 keV), hal tersebut hampir pasti merupakan sisa implantasi argon dari proses ion milling, bukan pengotor asli baja. Latihan: Bagaimana memastikan apakah struktur oksida tipis pada permukaan logam benar-benar asli atau akibat pemanasan saat preparasi? Jawaban: Kurangi suhu preparasi (pakai pendinginan LN_2) dan cek keseragaman ketebalannya di seluruh tepi sampel.</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk kembali ke subbab preparasi masing-masing.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 10; dari Bab 15.D ke Bab 16.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan unsur artefak preparasi (Cu dari grid, Ga dari FIB, C dari film) sebagai hasil penemuan komposisi baru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi Morfologi dan Struktur Material di TEM/STEM</h2></summary>
<p><strong>Catatan:</strong> Menyajikan penerapan praktis TEM/STEM pada nanopartikel, film tipis epitaksial, cacat kristal, dan katalis.</p>

  <details>
  <summary><h3>A. Karakterisasi Nanopartikel Inti-Kulit (Core-Shell)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kombinasi HAADF-STEM, HRTEM, dan EDS/EELS line scan untuk membuktikan arsitektur inti-kulit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur ketebalan kulit (shell) dan memverifikasi tidak adanya pencampuran paduan (alloying).</p>
  <h4>Poin bahasan</h4>
  <p>Profil intensitas HAADF berbentuk topi/lembah (bergantung Z_core vs Z_shell); profil EDS berbentuk M atau U.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji garis (line scan) melintasi diameter partikel jauh lebih jelas daripada foto tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil citra HAADF-STEM atomik satu partikel; (2) jalankan EDS/EELS line scan tepat melewati pusat; (3) bandingkan bentuk profil inti vs kulit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada nanopartikel inti Au (Z=79) berkulit Ag (Z=47), citra HAADF menampilkan pusat putih terang dikelilingi lingkaran abu-abu redup, sedangkan line scan EDS memperlihatkan puncak tunggal Au di tengah dan dua puncak ganda Ag di kedua tepi. Latihan: Mengapa citra BF TEM saja kadang gagal membedakan core-shell dari paduan homogen? Jawaban: Karena kedua material kristal dapat tampak seragam gelap bila memiliki ukuran dan arah difraksi mirip.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian sintesis kimia nanopartikel tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 29 dan Bab 35; lanjut ke Bab 16.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim struktur inti-kulit hanya dari perbedaan kontras tepi pada HRTEM tanpa validasi EDS/EELS line scan.</p>
  </details>

  <details>
  <summary><h3>B. Analisis Antarmuka Film Tipis Epitaksial dan Dislokasi Misfit</h3></summary>
  <p><strong>Catatan:</strong> Mengamati koherensi kisi, kekasaran antarmuka, dan jarak dislokasi misfit pada film tipis semikonduktor/oksida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kerapatan dislokasi misfit eksperimen dan membandingkannya dengan teori misfit kisi.</p>
  <h4>Poin bahasan</h4>
  <p>D_misfit = b / |delta|; misfit delta = (a_film - a_sub) / a_sub.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pencitraan HAADF/HRTEM sejajar sumbu zona [110] atau [100] substrat memperlihatkan pemutusan bidang atomik ekstra.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Potong cross-section FIB tepat sejajar sumbu zona substrat; (2) identifikasi garis antarmuka pada HAADF; (3) lakukan sirkuit Burgers di sekeliling ketidaksesuaian kisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada film epitaksial Ge di atas Si (misfit ~4,2%) yang diiris pada arah [110], citra HRTEM memperlihatkan satu dislokasi misfit Lomer periodik muncul rata-rata setiap ~9-10 nm sepanjang antarmuka. Latihan: Mengapa kualitas antarmuka atomik penting bagi perangkat optoelektronik? Jawaban: Karena dislokasi misfit bertindak sebagai pusat rekombinasi tak-radiatif yang menurunkan efisiensi cahaya LED/laser.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori ketebalan kritis Matthews-Blakeslee dibahas di cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 28; dari Bab 16.A ke Bab 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memiringkan lamela terlalu jauh dari sumbu zona substrat sehingga antarmuka tampak kabur melebar.</p>
  </details>

  <details>
  <summary><h3>C. Karakterisasi Presipitat dan Batas Butir pada Paduan Logam</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan pencitraan BF/DF, SAED, dan STEM-EDS untuk mengidentifikasi fasa presipitat penguat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan hubungan orientasi kristalografi (mis. Baker-Nutting atau Kurdjumov-Sachs) antara matriks dan presipitat.</p>
  <h4>Poin bahasan</h4>
  <p>Bintik difraksi tambahan redup pada SAED mengungkap struktur kristal presipitat koheren.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta EDS menunjukkan pengayaan unsur paduan (Cu, Mg, Cr, Ti, Nb) di dalam presipitat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil pola SAED mencakup matriks + presipitat; (2) buat citra DF dari bintik ekstra presipitat; (3) ukur distribusi ukuran dan lakukan pemetaan EDS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengamatan presipitat theta'' pada paduan Al-Cu menggunakan HRTEM memperlihatkan pelat tipis koheren selebar beberapa lapisan atom tembaga sejajar bidang {001} matriks aluminium. Latihan: Bagaimana citra DF membantu mengukur presipitat halus berdiameter 3 nm? Jawaban: Karena bintik difraksi presipitat menyalakan hanya partikel presipitat tersebut di latar belakang gelap matriks.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme penguatan Orowan dan shearing dirinci pada Blueprint Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 22 dan Bab 28; dari Bab 16.B ke Bab 16.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap bintik difraksi tambahan berasal dari oksida permukaan tanpa memverifikasi dengan citra DF.</p>
  </details>

  <details>
  <summary><h3>D. Analisis Material 2D (Graphene, MoS_2) dan Nanotube</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyesuaian tegangan rendah (60-80 kV) untuk mencegah kerusakan ketuk (knock-on damage) pada atom karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ambang batas energi knock-on dan membedakan jumlah lapisan graphene dari pola SAED.</p>
  <h4>Poin bahasan</h4>
  <p>Energi ambang knock-on graphene ~ 86 keV (maka operasi optimal adalah 60-80 kV!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Graphene monolayer: rasio intensitas bintik {1100} / {2110} &gt; 1; Bilayer: &lt; 1!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Turunkan tegangan TEM ke 60-80 kV; (2) ambil pola SAED di daerah rata; (3) bandingkan rasio intensitas bintik cincin dalam vs luar untuk memastikan monolayer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengoperasikan TEM 200 kV pada graphene bebas akan menembak keluar atom karbon dari kisi dalam hitungan detik (knock-on damage), sedangkan pada 60 kV graphene dapat dipotret stabil selama beberapa menit! Latihan: Bagaimana menentukan ketebalan graphene dari tepi lipatan (folded edge) di HRTEM? Jawaban: Satu garis gelap lurus = monolayer; dua garis gelap sejajar berjarak 0,34 nm = bilayer.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran Raman untuk graphene berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 28; dari Bab 16.C ke Bab 16.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tegangan 300 kV standar untuk mengamati graphene atau karbon nanotube berdinding tunggal.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Alur Kerja Proyek Karakterisasi Korelatif</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh langkah mulai dari pertanyaan penelitian hingga kombinasi data SEM, EDS, TEM, SAED, dan EELS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun rencana eksperimen hemat biaya dan waktu menggunakan urutan penyaringan dari makro ke atomik.</p>
  <h4>Poin bahasan</h4>
  <p>Alur piramida: Optik -&gt; SEM/BSE -&gt; EDS -&gt; FIB Lift-out -&gt; TEM BF/DF/SAED -&gt; STEM-HAADF/EELS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Validasi silang wajib antar-metode (mis. d-spacing SAED vs XRD vs HRTEM).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Saring area luas dengan alat murah/cepat (optik/SEM); (2) pilih ROI paling representatif; (3) dalami hanya titik kritis di TEM/STEM terkoreksi-C_s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum menjadwalkan waktu mahal di STEM terkoreksi-C_s, pastikan keseragaman morfologi dan komposisi awal sampel telah terpetakan bersih melalui SEM-EDS dan XRD ruah. Latihan: Mengapa pemeriksaan sampel selalu dimulai dari perbesaran rendah menuju tinggi? Jawaban: Untuk memastikan fitur yang difoto di skala nanometer benar-benar representatif terhadap keseluruhan material.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rincian biaya sewa instrumen.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009); Goldstein dkk. (2018); dari Bab 16.D ke Bab 17.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menuju STEM atomik tanpa memahami gambaran morfologi makro sampel terlebih dahulu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Perhitungan Optik, Difraksi, dan Interpretasi Data</h2></summary>
<p><strong>Catatan:</strong> Menguji penguasaan kuantitatif seluruh rumus kunci SEM, EDS, TEM, HRTEM, dan EELS melalui soal berjawaban eksplisit.</p>

  <details>
  <summary><h3>A. Latihan Panjang Gelombang de Broglie dan Batas Difraksi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panjang gelombang relativistik elektron pada berbagai tegangan pemercepat serta batas difraksi Rayleigh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih konversi akurat antara kV, pm, nm, dan mrad.</p>
  <h4>Poin bahasan</h4>
  <p>lambda = h / sqrt(2 m_0 e V (1 + e V / (2 m_0 c^2))); d = 0,61 * lambda / beta.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta praktis: 100 kV -&gt; 3,70 pm; 200 kV -&gt; 2,51 pm; 300 kV -&gt; 1,97 pm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi koreksi relativistik; (2) hitung lambda; (3) masukkan sudut bukaan beta dalam radian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada TEM 300 kV (lambda = 1,97 pm) dengan beta = 15 mrad (0,015 rad), batas difraksi Rayleigh adalah 0,61 * 1,97 / 0,015 = 80,1 pm (0,080 nm). Latihan: Bandingkan koreksi relativistik (1 + eV/1022) untuk SEM 20 kV vs TEM 300 kV! Jawaban: 1,020 untuk 20 kV (efek kecil ~1% pada lambda) vs 1,294 untuk 300 kV (efek besar ~12% pada lambda).</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk kembali ke Bab 1.A dan Bab 1.B.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 1; lanjut ke Bab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi sudut bukaan dari miliradian (mrad) ke radian.</p>
  </details>

  <details>
  <summary><h3>B. Latihan Volume Interaksi Kanaya-Okayama dan Sinar-X EDS</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kedalaman penetrasi elektron di SEM dan mengevaluasi kecukupan rasio overvoltage U = E_0 / E_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan tegangan kV minimum untuk mendeteksi unsur target dengan aman.</p>
  <h4>Poin bahasan</h4>
  <p>R_KO = (0,0276 A / (rho Z^0,89)) * E_0^1,67; rasio overvoltage ideal U ~ 2-3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Puncak escape peak silikon muncul di E_peak - 1,74 keV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung R_KO pada 5 kV, 10 kV, dan 20 kV; (2) cek energi eksitasi E_c garis K/L target; (3) pilih kV optimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk tembaga (A=63,55, Z=29, rho=8,96 g/cm^3) pada E_0 = 20 kV, Z^0,89 = 20,03 dan E_0^1,67 = 149,1, sehingga R_KO = (0,0276*63,55 / (8,96*20,03)) * 149,1 = 1,46 mikrometer (jauh lebih kecil dari silikon 4,74 um karena densitas dan Z Cu lebih tinggi!). Latihan: Jika ada puncak besar di 8,04 keV (Cu K-alpha), di mana escape peak silikon akan muncul? Jawaban: Pada 8,04 - 1,74 = 6,30 keV (sangat dekat dengan Fe K-alpha 6,40 keV!).</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk kembali ke Bab 4.B dan Bab 8.B.</p>
  <h4>Keterkaitan</h4>
  <p>Goldstein dkk. (2018), Bab 1 dan Bab 17; dari Bab 17.A ke Bab 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan R_KO dua unsur berbeda tanpa memasukkan faktor rasio massa jenis rho.</p>
  </details>

  <details>
  <summary><h3>C. Latihan Indeksasi SAED dan Konstanta Kamera</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai d-spacing, mengidentifikasi kisi FCC/BCC/SC, dan menentukan sumbu zona [uvw].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kemampuan membaca pola difraksi elektron kuantitatif secara mandiri.</p>
  <h4>Poin bahasan</h4>
  <p>R * d = lambda * L; [uvw] = g_1 x g_2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu periksa konsistensi tiga vektor difraksi g_1, g_2, dan g_3 = g_1 + g_2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung konstanta kamera dari cincin standar; (2) ukur R_i tiap bintik atau cincin; (3) identifikasi (hkl) dan [uvw].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan konstanta kamera lambda*L = 1,20 nm*mm, jika dua bintik ortogonal (90 deg) berjarak R_1 = 5,90 mm dan R_2 = 5,90 mm, maka d_1 = d_2 = 0,203 nm (bidang {200} pada kisi FCC, a = 0,203 * 2 = 0,406 nm ~ Al!), sehingga sumbu zonanya adalah [001]. Latihan: Pada pola cincin BCC, berapa rasio R_3 / R_1? Jawaban: sqrt(6) / sqrt(2) = sqrt(3) = 1,732.</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk kembali ke Bab 10.E dan Bab 12.A-B.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 18; dari Bab 17.B ke Bab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur diameter cincin (2R) lalu langsung memasukkannya ke rumus R * d = lambda * L tanpa dibagi dua.</p>
  </details>

  <details>
  <summary><h3>D. Latihan Defokus Scherzer, Ketebalan EELS, dan Tilt SEM</h3></summary>
  <p><strong>Catatan:</strong> Menghitung parameter inti pencitraan HRTEM, EELS log-ratio, dan koreksi perspektif cross-section.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keakuratan kuantitatif tiga metode pengukuran penting di mikroskopi elektron.</p>
  <h4>Poin bahasan</h4>
  <p>Delta f_Sch = -1,2 sqrt(C_s lambda); d_Sch = 0,66 (C_s lambda^3)^(1/4); t/lambda_in = ln(I_tot/I_ZLP); L_true = L_proj/cos(theta).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan harus konsisten (nm atau m) di dalam akar pangkat dua/empat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung defokus Scherzer; (2) evaluasi logaritma natural rasio EELS; (3) lakukan koreksi cos(theta) pada pengukuran cross-section.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada spektrum EELS suatu lamela, jika luas puncak total I_tot = 10.000 dan luas Zero-Loss Peak I_ZLP = 5.500, maka ketebalan relatifnya adalah t / lambda_in = ln(10000 / 5500) = ln(1,818) = 0,598 (&lt; 1,0, sangat ideal untuk HRTEM dan EELS!). Latihan: Jika sebuah lapisan terukur 120 nm pada kemiringan tilt 60 deg (cos 60 = 0,5), berapa ketebalan tegak sebenarnya? Jawaban: 120 / 0,5 = 240 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk kembali ke Bab 7.D, Bab 13.B, dan Bab 14.D.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009), Bab 28 dan Bab 37; dari Bab 17.C ke Bab 17.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan logaritma basis 10 (log10) alih-alih logaritma natural (ln) pada rumus ketebalan EELS.</p>
  </details>

  <details>
  <summary><h3>E. Daftar Periksa Verifikasi Data Sebelum Publikasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist kendali mutu visual dan numerik gambar SEM, EDS, dan TEM siap terbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kesalahan fatal seperti hilangnya scale bar, klaim artefak, atau salah tafsir kontras.</p>
  <h4>Poin bahasan</h4>
  <p>Checklist 6 butir: scale bar tertanam, laporkan kV &amp; detektor, status pelapisan sputter, kalibrasi lambda*L, verifikasi escape/sum peak, bukti line-scan/DF.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Berlaku untuk seluruh naskah tesis, jurnal, dan buku referensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa metadata tiap gambar; (2) pastikan semua klaim unsur terkonfirmasi; (3) lakukan audit ulang angka terhadap gambar asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pastikan keterangan gambar (caption) selalu mencantumkan mode instrumen lengkap, misalnya: 'Citra HAADF-STEM pada 200 kV menunjukkan partikel inti-kulit Au@Ag (scale bar: 5 nm)'. Latihan: Mengapa tegangan kV wajib dicantumkan di caption citra SEM? Jawaban: Karena tegangan kV menentukan kedalaman interaksi, ketajaman tepi, serta asal sinyal permukaan vs bawah-permukaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk kembali ke seluruh bab buku.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009); Goldstein dkk. (2018); dari Bab 17.D ke Bab 18.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan spektrum EDS tanpa sumbu energi keV atau citra mikroskop tanpa scale bar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Konsep dan Rangkuman Mikroskopi Elektron</h2></summary>
<p><strong>Catatan:</strong> Menyatukan keseluruhan ekosistem karakterisasi SEM/EDS dan TEM/STEM/EELS beserta glosarium dan rujukan utama.</p>

  <details>
  <summary><h3>A. Matriks Pemilihan Mode Pencitraan dan Spektroskopi</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun panduan keputusan cepat dari kebutuhan fisik ke mode instrumen terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memudahkan pembaca memilih kombinasi tepat antara SE, BSE, EDS, BF, DF, SAED, HRTEM, HAADF, dan EELS.</p>
  <h4>Poin bahasan</h4>
  <p>Topografi -&gt; SE; Komposisi Z (ruah) -&gt; BSE+EDS; Fasa kristal lokal -&gt; SAED/CBED; Dislokasi -&gt; WBDF; Kolom atom berat -&gt; HAADF-STEM; Unsur ringan &amp; valensi -&gt; ABF/EELS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu mode tunggal yang menyelesaikan seluruh pertanyaan material.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Definisikan informasi target; (2) cek sifat sampel (konduktivitas, tebal, kepekaan berkas); (3) pilih pasangan pencitraan + spektroskopi terbaik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menganalisis film oksida tipis pada transistor silikon, kombinasi emasnya adalah FIB lift-out -&gt; HAADF-STEM (struktur antarmuka) + EELS (valensi oksigen &amp; logam transisi). Latihan: Mode mana yang paling tepat untuk membedakan distribusi ukuran 500 butir nanopartikel logam pada grid karbon? Jawaban: Dark-Field TEM atau HAADF-STEM (kontras latar gelap sangat tajam).</p>
  <h4>Batas Cakupan</h4>
  <p>Merangkum seluruh isi buku.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009); Goldstein dkk. (2018); lanjut ke Bab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menjawab seluruh pertanyaan struktur, komposisi, dan valensi hanya dari satu foto Bright-Field.</p>
  </details>

  <details>
  <summary><h3>B. Tabel Ringkas Persamaan Kunci Mikroskopi Elektron</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kumpulan rumus inti dalam satu tempat untuk pengecekan cepat saat menulis naskah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin konsistensi simbol dan konstanta di seluruh 18 bab.</p>
  <h4>Poin bahasan</h4>
  <p>lambda_e (de Broglie relativistik); d = 0,61 lambda/beta; R_KO (Kanaya-Okayama); R*d = lambda*L; Delta f_Sch = -1,2 sqrt(C_s lambda); C_A/C_B = k_AB I_A/I_B; t/lambda_in = ln(I_tot/I_ZLP).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh rumus menggunakan satuan eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cocokkan jenis fenomena; (2) ambil persamaan padanannya; (3) periksa syarat aproksimasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ingat selalu bahwa konstanta 3,8 eV adalah energi rata-rata per pasangan e-h pada detektor SDD silikon, sedangkan 86 keV adalah ambang kerusakan knock-on graphene. Latihan: Apa rumus aproksimasi sudut Bragg kecil untuk pola SAED? Jawaban: R * d = lambda * L.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh rumus merujuk ke Bab 1-14.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009); Goldstein dkk. (2018); dari Bab 18.A ke Bab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan rumus resolusi difraksi Rayleigh dengan rumus resolusi titik Scherzer HRTEM.</p>
  </details>

  <details>
  <summary><h3>C. Perkembangan Mutakhir: In-Situ TEM, Cryo-EM, dan 4D-STEM</h3></summary>
  <p><strong>Catatan:</strong> Meninjau sekilas arah masa depan mikroskopi elektron yang mengubah pengamatan statis menjadi film dinamis atomik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami potensi sel lingkungan (gas/cair/pemanasan/tarik) dan detektor elektron langsung (DED).</p>
  <h4>Poin bahasan</h4>
  <p>In-situ TEM: reaksi katalisis dan pertumbuhan kristal real-time; Cryo-EM: resolusi atomik molekul biologi &amp; baterai sensitif; 4D-STEM: pemetaan fasa dan regangan 2D.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemajuan kamera DED meningkatkan SNR drastis pada dosis elektron sangat rendah (low-dose).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi pertanyaan dinamis material; (2) evaluasi kelayakan holder in-situ; (3) kelola volume data terabyte 4D-STEM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan sel cairan (liquid-cell TEM), para ilmuwan dapat merekam video real-time nukleasi dan pertumbuhan dendrit litium pada elektroda baterai selama proses pengisian daya. Latihan: Apa peran utama detektor elektron langsung (DED) pada mikroskopi modern? Jawaban: Menghilangkan proses konversi ke foton (scintillator) sehingga meningkatkan efisiensi kuantum deteksi (DQE) dan kecepatan frame.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian perangkat lunak cryo-EM rekonstruksi 3D protein berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009); dari Bab 18.B ke Bab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sampel selalu harus mati/statis di vakum tinggi pada semua generasi TEM modern.</p>
  </details>

  <details>
  <summary><h3>D. Daftar Glosarium Simbol dan Singkatan Teknis</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan semua singkatan baku dan simbol matematis lintas bab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga konsistensi editorial naskah buku siap terbit Amazon KDP dan Google Play Books.</p>
  <h4>Poin bahasan</h4>
  <p>SE/BSE (elektron sekunder/pantul balik), EDS/SDD, EELS/ZLP/ELNES, BF/DF/WBDF, SAED/CBED/NBED, HRTEM/CTF, HAADF/ABF, FIB-SEM, C_s/C_c, WD, SNR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tulis kepanjangan singkatan pada kemunculan pertama di tiap bab utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa konsistensi indeks bawah; (2) bedakan beta (sudut bukaan vs kecerahan); (3) gunakan satuan SI konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Bab 2 simbol beta dipakai untuk kecerahan sumber [A/(cm^2 sr)], sedangkan pada Bab 1 &amp; 3 beta dipakai untuk sudut semi-bukaan objektif [mrad] (selalu nyatakan konteks satuannya!). Latihan: Apa kepanjangan dari HAADF-STEM? Jawaban: High-Angle Annular Dark-Field Scanning Transmission Electron Microscopy.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar editorial internal buku.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009); Goldstein dkk. (2018); dari Bab 18.C ke Bab 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur singkatan EDX dan EDS secara tak konsisten dalam satu paragraf (gunakan EDS secara baku, sebutkan EDX sekali sebagai sinonim).</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi Sumber Utama dan Hubungan Lintas Buku</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan daftar pustaka primer terverifikasi serta memetakan keterkaitannya dengan Buku 02, Buku 04, dan Buku 05.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan batas cakupan yang bebas tumpang tindih di seluruh kelompok Kristalografi dan Difraksi.</p>
  <h4>Poin bahasan</h4>
  <p>Williams &amp; Carter (2009), Springer, ISBN 978-0-387-76500-6; Goldstein dkk. (2018), Springer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku saudara: XRD (Buku 02), Cacat Kristal (Buku 04), Kuasikristal (Buku 05).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Verifikasi edisi dan ISBN rujukan utama; (2) petakan topik XRD ke Buku 02; (3) siapkan transisi menuju penulisan bab naskah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Topik analisis dislokasi g.b=0 (Buku 04) dan pemiringan zona ikosahedral 5-, 3-, 2-lipat (Buku 05) keduanya ditopang langsung oleh dasar optik, SAED, dan STEM pada Buku 06 ini. Latihan: Buku mana dalam kelompok ini yang membahas teori lengkap difraksi sinar-X (XRD)? Jawaban: Blueprint Buku 02 (Fisika Zat Padat dan Material).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas XRD sesuai batas cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Williams &amp; Carter (2009); Goldstein dkk. (2018); dari Bab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip sumber edisi lama tanpa memverifikasi tahun dan ISBN.</p>
  </details>

</details>
