<h1>Eksergi: Kualitas Energi yang Sebenarnya</h1>

<h2>Daftar Bab Buku 70</h2>

<p><strong>Batas Cakupan:</strong> Konsep eksergi (exergy): kesetimbangan eksergi — aliran, transfer, dan destruksi eksergi; eksergi fisik (aliran dan dead state); efisiensi eksergi untuk perangkat (turbin, kompresor, penukar panas); neraca eksergi pada plant; analisis termoekonomi pengantar; perbandingan efisiensi Hukum I versus Hukum II; aplikasi pada boiler, penukar panas, dan sistem pengkondisian udara; analisis eksergi pada kendaraan (pengantar). TIDAK membahas analisis eksergoekonomi detail dan optimasi (di luar cakupan seri ini), tidak membahas eksergi di reaktor kimia penuh (di luar cakupan seri ini), dan tidak membahas kimia terperinci (milik Buku 69 (Konversi Energi dan Termofluida)).</p>

<details>
<summary><h2>Bab 1: Hakikat Eksergi, Kerja Maksimum, dan Keadaan Mati</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan kuantitas energi dari kualitasnya melalui konsep kerja berguna maksimum, mendefinisikan lingkungan referensi dan keadaan mati mekanis-termal, serta menempatkan eksergi sebagai ukuran jarak sistem terhadap kesetimbangan lingkungan.</p>

  <details>
  <summary><h3>A. Kualitas Energi dan Keterbatasan Konversi Kalor menjadi Kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa 1 kJ energi listrik bernilai kerja lebih tinggi dibandingkan 1 kJ energi kalor pada temperatur rendah dan merumuskan batas konversi reversibel menurut Hukum Kedua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan energi teratur (kerja poros, listrik) dan energi tak teratur (energi dalam termal) dalam kapasitas produksi kerja.</li>
    <li>Pengaruh temperatur sumber kalor relatif terhadap lingkungan referensi T0 terhadap potensi kerja.</li>
    <li>Hubungan faktor Carnot (1 - T0/T) dengan peringkat kualitas termal dari uap superheat hingga air buang.</li>
    <li>Peran eksergi sebagai metrik universal pembanding berbagai pembawa energi.</li>
    <li>Implikasi praktis bagi audit utilitas pabrik yang mencampur uap proses, bahan bakar, dan listrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksergi kalor B_Q (kJ atau kW); temperatur sumber kalor T (K); temperatur lingkungan T_0 (K); kalor masuk Q (kJ); faktor kualitas Carnot theta = 1 - T_0/T (tak berdimensi); kerja maksimum reversibel W_maks (kJ) (Çengel et al., 2019; Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>W_maks = Q * (1 - T_0 / T) untuk reservoir termal pada temperatur konstan T dengan T > T_0. Langkah: (1) ubah semua temperatur ke Kelvin; (2) hitung faktor Carnot theta = 1 - T_0/T; (3) kalikan theta dengan laju atau jumlah kalor Q; (4) bandingkan B_Q terhadap daya listrik setara.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumber kalor Q = 1.000 kJ tersedia pada T = 500 K dengan lingkungan T_0 = 300 K menghasilkan faktor kualitas theta = 1 - 300/500 = 0,40 sehingga kerja maksimumnya W_maks = 400 kJ, sedangkan 1.000 kJ pada T = 350 K hanya menghasilkan 1.000*(1 - 300/350) = 142,86 kJ (selisih 257,14 kJ). Latihan: hitung W_maks untuk Q = 2.400 kJ pada T = 600 K dan T = 400 K bila T_0 = 298 K, lalu tentukan rasio kualitas keduanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada kalor dari reservoir isotermal tunggal tanpa membahas perubahan temperatur fluida pembawa kalor atau komponen kimiawi lingkungan (Çengel et al., 2019).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi Subbab 1.B tentang kerja poros terhadap tekanan atmosfer serta Bab 2 yang membandingkan efisiensi Hukum Pertama dan Kedua.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan temperatur dalam derajat Celsius ke dalam rasio (1 - T_0/T), yang menghasilkan faktor kualitas keliru secara fisis.</p>

  </details>

  <details>
  <summary><h3>B. Konsep Kerja Berguna dan Koreksi Kerja Lingkungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kerja total batas sistem dari kerja berguna dengan mengurangkan kerja yang habis digunakan untuk mendorong tekanan atmosfer lingkungan P_0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kerja ekspansi batas W_b = integral P dV pada piston-silinder.</li>
    <li>Makna fisis kerja lingkungan W_ling = P_0 * (V_2 - V_1) yang tidak dapat dipanen oleh pengguna.</li>
    <li>Perumusan kerja berguna W_u = W_tot - W_ling pada proses ekspansi dan kompresi.</li>
    <li>Tanda kerja lingkungan saat volume sistem menyusut sehingga atmosfer justru membantu menekan batas.</li>
    <li>Aplikasi pembedaan W_tot dan W_u pada aktuator pneumatik dan silinder motor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerja total W_tot (kJ); kerja berguna W_u (kJ); kerja lingkungan W_ling (kJ); tekanan lingkungan P_0 (kPa); volume awal V_1 dan volume akhir V_2 (m^3) (Çengel et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>W_u = W_tot - P_0*(V_2 - V_1). Langkah: (1) identifikasi arah perubahan volume Delta V = V_2 - V_1; (2) pastikan P_0 dan Delta V menggunakan kPa dan m^3 agar hasil berdimensi kJ; (3) kurangkan P_0*Delta V dari W_tot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Piston-silinder berekspansi dari V_1 = 0,05 m^3 ke V_2 = 0,25 m^3 melawan tekanan atmosfer P_0 = 100 kPa sambil melakukan kerja batas total W_tot = 45 kJ. Kerja lingkungan W_ling = 100*(0,25 - 0,05) = 20 kJ, sehingga kerja berguna W_u = 45 - 20 = 25 kJ. Latihan: jika piston yang sama dikompresi dari 0,30 m^3 ke 0,10 m^3 dengan kerja masuk total 55 kJ pada P_0 = 101,3 kPa, hitung kerja berguna bersih yang dibutuhkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bagi sistem tertutup dengan batas bergerak terhadap lingkungan bertekanan seragam P_0; sistem volume tetap memiliki W_ling = 0 (Moran et al., 2018).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep kualitas energi dari Subbab 1.A dan menyiapkan penurunan rumus eksergi sistem tertutup pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh kerja batas P dV sebagai kerja berguna tanpa mengoreksi tekanan atmosfer yang mengelilingi silinder.</p>

  </details>

  <details>
  <summary><h3>C. Lingkungan Referensi, Keadaan Mati Termomekanis, dan Kesetimbangan Terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan model lingkungan referensi ideal, membedakan keadaan mati terbatas (restricted dead state) dari keadaan mati penuh, dan memetakan properti standar T_0 dan P_0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat lingkungan termodinamika: kapasitas panas sangat besar, temperatur T_0 dan tekanan P_0 konstan, bebas ireversibilitas internal.</li>
    <li>Keadaan mati termomekanis (T = T_0, P = P_0, kecepatan nol, elevasi nol) dibanding kesetimbangan kimia penuh.</li>
    <li>Konvensi nilai referensi teknik umum: T_0 = 25 °C (298,15 K) dan P_0 = 1 atm (101,325 kPa).</li>
    <li>Pengaruh asumsi tidak terjadinya reaksi kimia antara sistem dan lingkungan pada eksergi fisik.</li>
    <li>Kapan keadaan mati terbatas cukup akurat untuk peralatan termomekanis non-reaktif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur keadaan mati T_0 (K); tekanan keadaan mati P_0 (kPa); kecepatan referensi V_0 = 0 (m/s); elevasi referensi z_0 = 0 (m); sifat spesifik pada keadaan mati u_0, h_0, s_0 (kJ/kg atau kJ/kg·K) (Moran et al., 2018; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penetapan keadaan mati: (1) tetapkan T_0 dan P_0 sesuai iklim desain atau standar tabel (298,15 K; 101,325 kPa); (2) nyatakan apakah eksergi kimia diabaikan (restricted dead state); (3) ambil nilai u_0, h_0, v_0, s_0 dari tabel properti pada (T_0, P_0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T_0 = 25 °C dan P_0 = 101,325 kPa, air berada pada fasa cair terkompresi sehingga didekati sifat cairan jenuh pada 25 °C: h_0 ≈ 104,83 kJ/kg, s_0 ≈ 0,3672 kJ/(kg·K), v_0 ≈ 0,001003 m^3/kg. Latihan: tentukan apakah uap air jenuh pada 100 kPa berada pada keadaan mati jika lingkungan adalah 25 °C dan 100 kPa, dan jelaskan selisih entalpi yang tersisa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung potensial kimiawi spesies terhadap atmosfer referensi; eksergi kimia detail berada di luar cakupan buku ini (Szargut et al., 1988).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat penetapan acuan numerik untuk Bab 3 (eksergi sistem tertutup), Bab 4 (eksergi aliran), dan Bab 7 (sensitivitas keadaan mati).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan tekanan lingkungan dengan kondisi jenuh air atau memakai sifat uap jenuh pada T_0 sebagai ganti sifat cair terkompresi.</p>

  </details>

  <details>
  <summary><h3>D. Interpretasi Eksergi sebagai Properti Gabungan Sistem-Lingkungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa eksergi bukanlah properti intrinsik sistem semata melainkan properti gabungan (co-property) dari pasangan sistem dan lingkungan, serta sifat non-negatifnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian bahwa eksergi selalu bernilai >= 0 untuk sistem tertutup maupun aliran bebas.</li>
    <li>Mengapa eksergi berubah ketika T_0 atau P_0 bergeser meskipun keadaan sistem tetap tidak berubah.</li>
    <li>Ketiadaan kekekalan eksergi: eksergi dapat dimusnahkan oleh ireversibilitas namun tidak pernah tercipta.</li>
    <li>Eksergi sebagai jarak termodinamika dari kesetimbangan dengan lingkungan.</li>
    <li>Perbandingan energi yang selalu kekal dengan eksergi yang selalu menurun pada proses nyata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksergi total sistem X (kJ); entropi yang dibangkitkan S_gen (kJ/K); perubahan eksergi Delta X (kJ); kondisi lingkungan (T_0, P_0) (Kotas, 2013; Bejan, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tanda: jika sistem pada (T, P) berada jauh di atas atau di bawah (T_0, P_0), proses reversibel menuju keadaan mati selalu menghasilkan kerja positif sehingga X >= 0. Hanya ketika T = T_0, P = P_0, V = 0, z = 0 maka X = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu tangki terbuka 10 m^3 berisi udara pada 100 kPa dan 25 °C (298,15 K, massa m = 11,686 kg) memiliki X = 0 kJ saat lingkungan bersuhu T_0 = 25 °C. Jika udara luar turun menjadi T_0 = 5 °C (278,15 K, P_0 = 100 kPa), udara tangki memiliki eksergi termal positif X = 11,686*1,005*[(298,15 - 278,15) - 278,15*ln(298,15/278,15)] = 8,06 kJ terhadap lingkungan musim dingin. Latihan: hitung X untuk 1.000 kg air laut dingin (4 °C, c = 4,0 kJ/kg·K) ketika lingkungan udara bersuhu 32 °C (305,15 K).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip konseptual tanpa menurunkan persamaan eksergi spesifik dengan suku energi kinetik dan potensial yang dibahas di Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan definisi keadaan mati (Subbab 1.C) ke perbandingan sifat Hukum I dan Hukum II pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan eksergi bernilai negatif ketika temperatur fluida lebih rendah dari T_0, padahal kemampuan menerima kalor secara reversibel dari lingkungan tetap menghasilkan kerja positif.</p>

  </details>

  <details>
  <summary><h3>E. Rekam Jejak Sejarah Konsep Availability, Eksergi, dan Konvensi Notasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri evolusi istilah available energy (Gibbs), availability (Keenan), hingga exergy (Rant) serta menyeragamkan simbol yang digunakan lintas literatur utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar konsep kerja maksimum oleh Gibbs (1873) dan Carnot (1824).</li>
    <li>Pengenalan istilah exergy oleh Zoran Rant (1956) untuk memisahkan energi yang dapat dikonversi (exergy) dari anergy.</li>
    <li>Perbedaan notasi antara Çengel (X, x, psi), Moran (E, e, e_f), Kotas (E, e), dan Bejan (E_x).</li>
    <li>Hubungan konseptual energi = eksergi + anergi pada proses pembangkitan.</li>
    <li>Aturan konsistensi satuan kJ (ekstensif), kJ/kg (spesifik), dan kW (laju) sepanjang buku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksergi ekstensif X (kJ); eksergi spesifik sistem tertutup phi (kJ/kg); eksergi spesifik aliran psi (kJ/kg); laju eksergi X_dot (kW); anergi B_an = E - X (kJ) (Rant dalam Dincer &amp; Rosen, 2021; Çengel et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan notasi buku ini mengikuti konvensi Çengel et al. (2019): gunakan X untuk eksergi total (kJ), x atau phi untuk spesifik non-aliran, psi untuk spesifik aliran, X_dot untuk laju (kW), dan X_d atau X_dest untuk destruksi eksergi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu ketel uap menerima bahan bakar dengan laju eksergi X_dot_in = 10.000 kW dan menghasilkan aliran uap dengan laju eksergi X_dot_uap = 4.200 kW, sementara destruksi eksergi internal mencapai X_dot_dest = 5.100 kW dan rugi eksergi gas buang 700 kW (total tetap 10.000 kW). Latihan: konversikan notasi persamaan neraca eksergi dari Moran (E_d = T_0*sigma) ke notasi buku ini dan jelaskan arti setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penataan terminologi dan konvensi simbol; biografi sejarah terperinci berada di luar cakupan teknis buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menetapkan tata tulis baku yang akan dipakai konsisten mulai Bab 2 hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan simbol E untuk energi total dan eksergi dalam satu persamaan neraca yang sama sehingga menyulitkan pemeriksaan dimensi.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan Perbedaan Energi, Entropi, dan Eksergi pada Sistem Termomekanis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara berdampingan hukum kekekalan energi, produksi entropi, dan penghancuran eksergi dalam satu tabel konseptual agar pembaca tidak mencampuradukkan ketiganya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat konservasi energi (selalu kekal) dibanding sifat non-konservasi entropi (naik) dan eksergi (turun).</li>
    <li>Hubungan eksergi sebagai besaran relatif terhadap (T_0, P_0) sementara energi dalam dan entropi bergantung pada keadaan sistem.</li>
    <li>Perbedaan satuan dan penggunaan praktis ketiga besaran dalam desain mesin.</li>
    <li>Pemetaan masalah teknik yang cukup diselesaikan Hukum I vs wajib memakai Hukum II.</li>
    <li>Contoh skenario terpadu tangki terisolasi berisi elemen pemanas listrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi total E (kJ); entropi total S (kJ/K); eksergi total X (kJ); pembangkitan entropi S_gen (kJ/K); destruksi eksergi X_dest (kJ) (Çengel et al., 2019; Bejan, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel tiga kolom (Energi, Entropi, Eksergi) untuk satu proses yang sama: (1) periksa kekekalan; (2) periksa arah tanda pada proses nyata; (3) periksa ketergantungan pada lingkungan (T_0, P_0); (4) verifikasi X_dest = T_0*S_gen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elemen pemanas listrik memasok W_in = 100 kJ ke tangki air terisolasi (m = 10 kg, c = 4,18 kJ/kg·K) dari T_1 = 300 K ke T_2 = 302,39 K pada T_0 = 300 K. Energi air naik tepat +100 kJ (kekal); entropi air naik 10*4,18*ln(302,39/300) = 0,3317 kJ/K (S_gen = +0,3317 kJ/K); eksergi air hanya naik 100 - 300*0,3317 = 0,49 kJ karena X_dest = 99,51 kJ! Latihan: ulangi perhitungan apabila pemanasan awal dimulai dari T_1 = 350 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada perbandingan konseptual sistem tertutup non-reaktif tanpa perluasan ke eksergi informasi atau biologi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 secara menyeluruh sebelum masuk ke efisiensi Hukum Pertama vs Kedua di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kenaikan entropi sistem sama dengan pembangkitan entropi tanpa mengoreksi entropi yang masuk bersama kalor.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Perbandingan Efisiensi Hukum Pertama dan Hukum Kedua</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah keterbatasan efisiensi energi (Hukum Pertama) dalam menilai pemanfaatan sumber daya dan merumuskan efisiensi eksergi (Hukum Kedua) untuk siklus daya, refrigerasi, dan proses termal.</p>

  <details>
  <summary><h3>A. Keterbatasan Efisiensi Hukum Pertama pada Evaluasi Sistem Energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi skenario di mana efisiensi energi tinggi (>90%) justru menutupi pemborosan kualitas energi yang besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi efisiensi energi eta_I = keluaran energi berguna / masukan energi.</li>
    <li>Mengapa pemanas resistansi listrik memiliki eta_I mendekati 100% namun sangat boros secara kualitas.</li>
    <li>Bias efisiensi energi pada boiler yang menyamakan nilai 1 kJ uap bertekanan rendah dengan 1 kJ kerja listrik.</li>
    <li>Ketidakmampuan Hukum Pertama mendeteksi lokasi destruksi internal pada peralatan adiabatik.</li>
    <li>Kebutuhan metrik kedua untuk menuntun keputusan penghematan energi primer.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi energi eta_I (tak berdimensi atau %); keluaran kalor Q_out (kW); daya listrik masuk W_in (kW) (Çengel et al., 2019; Bejan, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) hitung eta_I = E_produk / E_masuk; (2) bandingkan bentuk energi masukan dan keluaran (kerja listrik vs kalor bertemperatur rendah); (3) periksa apakah eta_I mengabaikan penurunan temperatur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemanas ruang listrik menyerap W_in = 2,0 kW listrik dan menghasilkan Q_out = 2,0 kW kalor pada T_ruang = 22 °C (295,15 K) saat luar bersuhu T_0 = 5 °C (278,15 K). Efisiensi Hukum I adalah eta_I = 2,0/2,0 = 100%, padahal potensi kerja minimal yang dibutuhkan pompa kalor reversibel hanya W_min = 2,0*(1 - 278,15/295,15) = 0,115 kW, sehingga eta_II = 0,115/2,0 = 5,76%. Latihan: hitung eta_I dan eta_II untuk pemanas air listrik yang memanaskan air hingga 60 °C (333,15 K) pada T_0 = 25 °C (298,15 K).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan elemen pemanas atau tarif listrik; fokus pada diagnosis metrik termodinamika (Moran et al., 2018).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep kualitas energi Bab 1 menjadi perbandingan metrik formal menuju Subbab 2.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa peralatan dengan efisiensi energi 95% sudah optimal secara termodinamika tanpa memeriksa kualitas energinya.</p>

  </details>

  <details>
  <summary><h3>B. Definisi Efisiensi Hukum Kedua (eta_II) untuk Siklus Mesin Kalor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan efisiensi Hukum Kedua sebagai rasio efisiensi termal aktual terhadap efisiensi termal reversibel maksimum (Carnot) di antara batas temperatur yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan eta_II = eta_th / eta_th,rev untuk siklus daya.</li>
    <li>Interpretasi eta_II sebagai fraksi potensi kerja yang benar-benar berhasil dikonversi menjadi kerja bersih.</li>
    <li>Hubungan langsung eta_II = W_net / W_rev pada masukan kalor Q_H yang sama.</li>
    <li>Perbandingan dua pembangkit dengan eta_th berbeda tetapi batas temperatur sumber-sink berbeda.</li>
    <li>Nilai tipikal eta_II pembangkit uap konvensional vs siklus gabungan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi termal aktual eta_th; efisiensi reversibel maksimum eta_th,rev = 1 - T_L/T_H; efisiensi Hukum II eta_II; kerja bersih aktual W_net (kJ); kerja reversibel W_rev (kJ) (Çengel et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>eta_II = eta_th / (1 - T_L/T_H) = W_net / W_rev. Langkah: (1) pastikan T_H dan T_L dalam Kelvin; (2) hitung eta_th,rev; (3) bagi eta_th aktual dengan eta_th,rev; (4) tafsirkan selisih (1 - eta_II) sebagai porsi destruksi dan rugi eksergi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mesin kalor beroperasi antara T_H = 800 K dan T_L = 300 K dengan efisiensi termal aktual eta_th = 0,38. Efisiensi Carnot maksimum adalah eta_th,rev = 1 - 300/800 = 0,625, sehingga eta_II = 0,38 / 0,625 = 0,608 (60,8%). Latihan: bandingkan mesin A (T_H = 1.000 K, T_L = 300 K, eta_th = 0,42) dan mesin B (T_H = 600 K, T_L = 300 K, eta_th = 0,35) dari sisi eta_II.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan temperatur reservoir konstan (T_H, T_L); modifikasi untuk sumber temperatur berubah dibahas pada analisis pembangkit Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi padanan siklus daya sebelum membahas siklus pendingin dan pompa kalor pada Subbab 2.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua pembangkit hanya dari eta_th tanpa memperhatikan perbedaan temperatur sumber panas T_H.</p>

  </details>

  <details>
  <summary><h3>C. Efisiensi Hukum Kedua pada Refrigerasi dan Pompa Kalor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung efisiensi eksergi siklus refrigerasi dan pompa kalor dengan membandingkan COP aktual terhadap COP Carnot.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan COP_R,rev = T_L / (T_H - T_L) dan COP_HP,rev = T_H / (T_H - T_L).</li>
    <li>Persamaan eta_II = COP_aktual / COP_rev untuk mesin pendingin maupun pemanas.</li>
    <li>Mengapa COP aktual bisa lebih besar dari 1 tetapi eta_II selalu berada pada rentang 0 hingga 1.</li>
    <li>Makna destruksi eksergi W_dest = W_in - W_min pada kompresor, kondensor, dan katup ekspansi.</li>
    <li>Sensitivitas eta_II terhadap kenaikan temperatur kondensasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien prestasi aktual COP_R, COP_HP; koefisien reversibel COP_R,rev, COP_HP,rev; efisiensi Hukum II eta_II; daya kerja minimum W_min (kW) (Moran et al., 2018; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk refrigerasi: eta_II = COP_R / [T_L / (T_H - T_L)] = W_min / W_in. Untuk pompa kalor: eta_II = COP_HP / [T_H / (T_H - T_L)]. Pastikan T_H dan T_L dalam Kelvin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pendingin ruang menjaga T_L = 278 K (5 °C) dengan membuang kalor ke luar T_H = 308 K (35 °C) pada beban Q_L = 12 kW dan daya listrik masuk W_in = 3,5 kW. COP_R = 12/3,5 = 3,429; COP_R,rev = 278/(308 - 278) = 9,267; maka eta_II = 3,429/9,267 = 0,370 (37,0%). Kerja minimum hanya 12/9,267 = 1,295 kW. Latihan: hitung eta_II pompa kalor dengan T_L = 280 K, T_H = 315 K, dan COP_HP = 3,2.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada perbandingan COP siklus ideal-aktual; rincian beban ruang lembap dan psikrometrik dibahas di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum siklus dasar dari Subbab 2.B dan menyiapkan perumusan umum berbasis eksergi pada Subbab 2.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus COP_HP = T_H/(T_H-T_L) untuk menilai mesin pendingin, yang selalu menggelembungkan nilai eta_II.</p>

  </details>

  <details>
  <summary><h3>D. Formulasi Umum Efisiensi Eksergi: Pulih vs Dikonsumsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan definisi efisiensi Hukum Kedua untuk seluruh kelas proses melalui rasio eksergi yang diperoleh (produk) terhadap eksergi yang dikorbankan (bahan bakar).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep umum eta_II = X_produk / X_bahan_bakar = 1 - (X_dest + X_rugi) / X_bahan_bakar.</li>
    <li>Perbedaan definisi efisiensi utilitas (menganggap rugi aliran buang sebagai tak terpakai) vs efisiensi eksergi total.</li>
    <li>Mengapa dua peneliti bisa memperoleh nilai eta_II berbeda jika tidak mendefinisikan batas produk dan bahan bakar secara eksplisit.</li>
    <li>Hubungan langsung antara rasio penghancuran eksergi y_D = X_dest / X_BB dan efisiensi eksergi.</li>
    <li>Aturan konsistensi agar eta_II selalu berada pada interval [0, 1].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksergi produk X_P (kW); eksergi bahan bakar X_F (kW); eksergi destruksi X_dest (kW); rugi eksergi ke lingkungan X_L (kW); rasio destruksi y_D = X_dest/X_F (Bejan et al., 1996; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tetapkan tujuan utama perangkat untuk mendefinisikan X_P; (2) identifikasi seluruh sumber eksergi yang harus dibayar untuk mendefinisikan X_F; (3) periksa neraca X_F = X_P + X_dest + X_L; (4) hitung eta_II = X_P / X_F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada penukar kalor dengan aliran panas kehilangan eksergi X_F = 120 kW dan aliran dingin menerima kenaikan eksergi X_P = 84 kW (adiabatik luar, X_L = 0), maka X_dest = 120 - 84 = 36 kW, y_D = 36/120 = 0,30, dan eta_II = 84/120 = 0,70 (70%). Latihan: jika insulasi bocor sehingga X_L = 12 kW dan X_P turun menjadi 72 kW pada X_F = 120 kW, hitung X_dest dan eta_II baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode alokasi biaya moneter dari F dan P yang dibahas khusus pada pengantar termoekonomi Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka kerja payung bagi perumusan efisiensi perangkat aliran spesifik pada Bab 8 sampai Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendefinisikan eta_II = X_keluar / X_masuk secara mekanis pada perangkat yang tujuannya menaikkan eksergi satu aliran (seperti penukar kalor), yang menggelembungkan nilai efisiensi mendekati 100%.</p>

  </details>

  <details>
  <summary><h3>E. Studi Kasus Perbandingan Peringkat Efisiensi pada Sistem Pemanas dan Daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara langsung peringkat teknologi pemanas ruang, boiler industri, pompa kalor, dan kogenerasi menggunakan eta_I dan eta_II secara berdampingan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peringkat teknologi pada T_ruang = 25 °C dan T_0 = 5 °C: pemanas listrik, boiler gas, pompa kalor, kogenerasi.</li>
    <li>Mengapa kogenerasi unggul besar dalam eta_II dibandingkan pembakaran langsung gas alam untuk pemanas ruang.</li>
    <li>Peran grafik perbandingan eta_I vs eta_II dalam komunikasi hasil audit energi kepada manajemen.</li>
    <li>Bahaya mengambil keputusan investasi hanya berdasarkan efisiensi termal tanpa melihat rasio eksergi.</li>
    <li>Ringkasan kriteria pemilihan indikator sesuai tujuan studi (neraca biaya bahan bakar vs optimalisasi termodinamika).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi energi eta_I (%); efisiensi eksergi eta_II (%); faktor kualitas bahan bakar psi_BB/LHV (sekitar 1,04 untuk gas alam) (Dincer &amp; Rosen, 2021; Çengel et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perbandingan: (1) samakan basis keluaran produk (misal 100 kW kalor pada 25 °C); (2) hitung masukan bahan bakar atau listrik untuk tiap opsi; (3) susun tabel eta_I, X_F, X_P, dan eta_II; (4) urutkan dari eta_II tertinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menyuplai 100 kW kalor pada 25 °C (298,15 K) di iklim 5 °C (278,15 K), X_P = 100*(1 - 278,15/298,15) = 6,71 kW. Boiler gas dengan eta_I = 90% membutuhkan 111,1 kW energi gas (X_F ≈ 115,5 kW jika rasio 1,04) sehingga eta_II ≈ 5,8%, sedangkan pompa kalor COP = 3,5 membutuhkan 28,6 kW listrik sehingga eta_II = 6,71/28,6 = 23,5%. Latihan: tambahkan pemanas listrik (eta_I = 100%) ke tabel dan jelaskan mengapa peringkatnya paling rendah pada eta_II.</p>

  <h4>Batas Cakupan</h4>
  <p>Angka rasio eksergi-ke-LHV bahan bakar dikutip sebagai pendekatan kasar; penurunan eksergi kimia bahan bakar detail berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan membuka pembahasan matematis rinci eksergi sistem tertutup pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan bahwa pompa kalor melanggar Hukum Pertama karena keluaran kalornya 3,5 kali daya listrik masukan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Eksergi Fisik Sistem Tertutup dan Potensi Kerja Termal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus eksergi fisik untuk massa tetap (sistem tertutup), menguraikan suku energi dalam, ekspansi tekanan, entropi, kinetik, dan potensial, serta menerapkannya pada proses non-aliran.</p>

  <details>
  <summary><h3>A. Penurunan Eksergi Sistem Tertutup dari Hukum Pertama dan Kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan ungkapan lengkap eksergi non-aliran X = (U - U_0) + P_0(V - V_0) - T_0(S - S_0) + KE + PE melalui lintasan reversibel menuju keadaan mati.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan neraca energi dan neraca entropi untuk sistem tertutup gabungan dengan lingkungan.</li>
    <li>Eliminasi perpindahan kalor Q ke lingkungan sehingga muncul suku -T_0(S - S_0).</li>
    <li>Pengurangan kerja lingkungan P_0(V - V_0) untuk memperoleh kerja berguna maksimum.</li>
    <li>Penambahan suku energi kinetik m*V^2/2 dan potensial m*g*z terhadap acuan diam.</li>
    <li>Pengelompokan eksergi spesifik phi = (u - u_0) + P_0(v - v_0) - T_0(s - s_0) + V^2/2 + gz.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksergi sistem tertutup X (kJ); eksergi spesifik phi (kJ/kg); energi dalam u (kJ/kg); volume spesifik v (m^3/kg); entropi s (kJ/kg·K); kecepatan V (m/s); ketinggian z (m) (Çengel et al., 2019; Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X = m * [(u - u_0) + P_0*(v - v_0) - T_0*(s - s_0) + V^2/(2000) + g*z/1000] dengan hasil dalam kJ apabila u dalam kJ/kg, P_0 dalam kPa, v dalam m^3/kg, dan T_0 dalam K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tangki kaku (v konstan) berisi 2 kg uap air pada 1 MPa dan 300 °C (u = 2.793,7 kJ/kg, s = 7,1246 kJ/kg·K, v = 0,25799 m^3/kg). Dengan T_0 = 298,15 K, P_0 = 101,325 kPa, u_0 = 104,83 kJ/kg, s_0 = 0,3672 kJ/kg·K, v_0 = 0,001003 m^3/kg: phi = (2.793,7-104,83) + 101,325*(0,25799-0,001003) - 298,15*(7,1246-0,3672) = 2.688,87 + 26,04 - 2.014,72 = 700,19 kJ/kg; maka X = 1.400,38 kJ. Latihan: ulangi jika massa uap 5 kg tanpa mengubah keadaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk zat murni non-reaktif; suku energi kinetik dan potensial diabaikan pada tangki stasioner (Çengel et al., 2019).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan definisi kerja berguna (Subbab 1.B) dan keadaan mati (Subbab 1.C) untuk membangun rumus utama sistem tertutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan entalpi h sebagai ganti energi dalam u pada rumus eksergi sistem tertutup, yang menyebabkan kesalahan sebesar P*v - P_0*v.</p>

  </details>

  <details>
  <summary><h3>B. Perubahan Eksergi Sistem Tertutup antara Dua Keadaan Sembarang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selisih eksergi Delta X = X_2 - X_1 saat sistem tertutup berpindah dari keadaan 1 ke keadaan 2 tanpa perlu kembali ke keadaan mati.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembatalan suku referensi u_0, v_0, s_0 saat mengurangkan phi_2 - phi_1.</li>
    <li>Bentuk Delta X = m*[(u_2 - u_1) + P_0*(v_2 - v_1) - T_0*(s_2 - s_1)] + Delta KE + Delta PE.</li>
    <li>Makna fisis tanda positif (eksergi naik akibat kerja/kalor masuk) dan negatif (eksergi turun).</li>
    <li>Konsekuensi untuk proses isokorik di mana suku P_0*(v_2 - v_1) menjadi nol.</li>
    <li>Verifikasi konsistensi hasil Delta X melalui perhitungan X_1 dan X_2 terpisah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan eksergi Delta X (kJ); perubahan energi dalam Delta U (kJ); perubahan volume Delta V (m^3); perubahan entropi Delta S (kJ/K) (Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan kedua keadaan mengacu pada T_0 dan P_0 yang sama; (2) hitung Delta u, Delta v, dan Delta s; (3) substitusikan ke persamaan Delta X; (4) jika T_0 berubah antar waktu, gunakan perhitungan X_1(T_0,1) dan X_2(T_0,2) terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Massa 1,5 kg gas ideal udara (c_v = 0,718 kJ/kg·K, R = 0,287 kJ/kg·K) dipanaskan pada volume tetap (v_2 = v_1) dari T_1 = 300 K ke T_2 = 600 K pada T_0 = 300 K. Delta s = 0,718*ln(600/300) = 0,4977 kJ/(kg·K). Delta X = 1,5*[0,718*(600-300) - 300*0,4977] = 1,5*[215,4 - 149,3] = 99,15 kJ. Latihan: hitung Delta X jika udara yang sama didinginkan dari 600 K ke 300 K pada volume tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas laju perpindahan panas transien; hanya mengevaluasi keadaan awal dan akhir kesetimbangan (Çengel et al., 2019).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari Subbab 3.A ke analisis gas ideal dan zat tak termampatkan pada Subbab 3.C–3.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 1/1000 saat menambahkan suku V^2/2 (m^2/s^2) ke besaran u (kJ/kg).</p>

  </details>

  <details>
  <summary><h3>C. Eksergi Gas Ideal pada Berbagai Lintasan Tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan bentuk analitis eksergi dan perubahan eksergi gas ideal untuk proses isokorik, isobarik, isotermal, dan politropik dengan asumsi kalor spesifik konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi u_2 - u_1 = c_v*(T_2 - T_1) dan s_2 - s_1 = c_v*ln(T_2/T_1) + R*ln(v_2/v_1).</li>
    <li>Ekspresi alternatif berbasis c_p dan rasio tekanan P_2/P_1.</li>
    <li>Bentuk khusus proses isotermal (T = T_0) di mana eksergi sepenuhnya berasal dari tekanan gas terkompresi.</li>
    <li>Evaluasi perubahan eksergi pada langkah kompresi politropik PV^n = konstan.</li>
    <li>Uji validitas asumsi udara standar dingin vs tabel sifat gas ideal pada temperatur tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalor spesifik volume tetap c_v dan tekanan tetap c_p (kJ/kg·K); konstanta gas R (kJ/kg·K); eksponen politropik n (tak berdimensi) (Moran et al., 2018; Bejan, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>phi_gas = c_v*(T - T_0) + R*T_0*(v/v_0 - 1) - T_0*[c_v*ln(T/T_0) + R*ln(v/v_0)]. Untuk proses antara keadaan 1 dan 2, hitung Delta s = c_p*ln(T_2/T_1) - R*ln(P_2/P_1) agar tidak bergantung pada perhitungan v.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tangki 0,5 m^3 menyimpan udara terkompresi pada P_1 = 800 kPa dan T_1 = T_0 = 300 K (P_0 = 100 kPa). Massa m = P_1*V/(R*T_1) = 800*0,5/(0,287*300) = 4,646 kg. Karena T_1 = T_0, phi = R*T_0*(P_0/P_1 - 1 - ln(P_0/P_1)) = 0,287*300*(0,125 - 1 + 2,0794) = 103,70 kJ/kg, sehingga X = 481,8 kJ. Latihan: hitung X jika tekanan tangki dinaikkan menjadi 1.600 kPa pada 300 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan gas ideal tanpa variasi c_p(T) ekstrem; koreksi tabel gas ideal diperlukan di atas 800 K (Çengel et al., 2019).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus umum Subbab 3.B pada fluida gas kompresibel dan menyiapkan perbandingan dengan cairan/padatan di Subbab 3.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus c_p*(T_2-T_1) - T_0*c_p*ln(T_2/T_1) tanpa mengoreksi suku tekanan R*T_0*ln(P_2/P_1) ketika tekanan berubah.</p>

  </details>

  <details>
  <summary><h3>D. Eksergi Cairan dan Padatan Tak Termampatkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan persamaan eksergi sistem tertutup untuk bahan padat dan cair dengan mengasumsikan volume spesifik konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan suku P_0*(v - v_0) hilang pada zat tak termampatkan (v ≈ v_0).</li>
    <li>Bentuk phi = c*[(T - T_0) - T_0*ln(T/T_0)] untuk penyimpanan energi termal sensibel.</li>
    <li>Bukti matematis bahwa phi selalu >= 0 untuk T > T_0 maupun T < T_0.</li>
    <li>Evaluasi kerugian kualitas saat mencampurkan dua blok padatan atau dua massa air panas-dingin.</li>
    <li>Kesesuaian pendekatan untuk tangki penyimpanan air panas, batu bara, dan blok logam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalor spesifik zat tak termampatkan c (kJ/kg·K); massa m (kg); temperatur awal T dan lingkungan T_0 (K) (Çengel et al., 2019; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X = m*c*[(T - T_0) - T_0*ln(T/T_0)]. Untuk proses dari T_1 ke T_2: Delta X = m*c*[(T_2 - T_1) - T_0*ln(T_2/T_1)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Blok baja 20 kg (c = 0,46 kJ/kg·K) berada pada temperatur T = 700 K di ruang T_0 = 300 K. Eksergi termal blok adalah X = 20*0,46*[(700 - 300) - 300*ln(700/300)] = 9,2*[400 - 254,19] = 1.341,5 kJ, sedangkan energi termal relatifnya Q = 9,2*400 = 3.680 kJ (rasio kualitas 36,5%). Latihan: hitung X untuk 100 kg air (c = 4,18 kJ/kg·K) pada 90 °C (363,15 K) dengan T_0 = 25 °C (298,15 K).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perubahan fasa laten (peleburan/penguapan) maupun tekanan hidrostatik ekstrem pada cairan laut dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kelas zat pada Bab 3 sebelum membahas neraca eksergi proses sistem tertutup di Subbab 3.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan energi termal m*c*(T - T_0) langsung dengan faktor Carnot (1 - T_0/T) pada temperatur awal T, yang melebih-lebihkan eksergi karena temperatur benda turun saat melepas kalor.</p>

  </details>

  <details>
  <summary><h3>E. Kesetimbangan Eksergi Sistem Tertutup dan Kerja Berguna Reversibel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan neraca eksergi sistem tertutup lengkap dengan suku transfer kalor, kerja batas, dan destruksi eksergi X_dest.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan X_in - X_out - X_dest = Delta X_sistem untuk massa tetap.</li>
    <li>Penguraian X_in - X_out menjadi sum(1 - T_0/T_k)*Q_k - [W_tot - P_0*(V_2 - V_1)].</li>
    <li>Identifikasi hubungan destruksi eksergi X_dest = T_0 * S_gen.</li>
    <li>Interpretasi kerja reversibel W_rev = W_u + X_dest untuk proses ekspansi dan kompresi.</li>
    <li>Langkah audit energi-eksergi simultan pada proses pemanasan dan pendinginan di tangki kaku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksergi destruksi X_dest (kJ); entropi yang dibangkitkan S_gen (kJ/K); kerja reversibel W_rev (kJ); temperatur batas T_b (K) (Çengel et al., 2019; Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung Delta X sistem; (2) hitung transfer eksergi melalui kalor X_Q = (1 - T_0/T_b)*Q; (3) hitung transfer kerja berguna W_u = W_tot - P_0*Delta V; (4) selesaikan X_dest = X_Q - W_u - Delta X (atau hitung dari T_0*S_gen sebagai uji silang).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah wadah kaku terisolasi membiarkan kipas pengaduk berdaya kerja listrik masuk W_in = 50 kJ memutar udara di dalamnya sehingga suhu naik dan membangkitkan entropi S_gen = 0,15 kJ/K pada T_0 = 300 K. Karena wadah adiabatik dan kaku, X_Q = 0, W_u = -50 kJ, sehingga X_dest = T_0*S_gen = 300*0,15 = 45 kJ dan kenaikan eksergi udara Delta X = 50 - 45 = 5 kJ. Latihan: hitung ulang X_dest jika T_0 turun menjadi 280 K untuk perubahan keadaan udara yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bagi sistem tertutup tanpa aliran massa melintasi batas; perumusan volume atur dibahas pada Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan menyiapkan perluasan ke eksergi aliran (psi) pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda positif/negatif W_u pada proses kompresi sehingga menghasilkan X_dest negatif yang mustahil secara fisis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Eksergi Aliran dan Kesetimbangan Eksergi Volume Atur</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan kerja aliran (flow work) untuk menurunkan eksergi aliran spesifik psi serta menyusun persamaan kesetimbangan eksergi volume atur pada kondisi tunak maupun transien.</p>

  <details>
  <summary><h3>A. Kerja Aliran dan Penurunan Eksergi Aliran Spesifik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan ungkapan eksergi aliran spesifik psi = (h - h_0) - T_0*(s - s_0) + V^2/2 + gz dengan menambahkan kerja aliran (P - P_0)*v pada eksergi non-aliran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti fisis kerja aliran Pv untuk mendorong fluida masuk/keluar batas volume atur.</li>
    <li>Pengurangan kerja lingkungan P_0*v menghasilkan kerja aliran berguna (P - P_0)*v.</li>
    <li>Penjumlahan (u - u_0) + P_0*(v - v_0) + (P - P_0)*v menjadi (h - h_0).</li>
    <li>Penggabungan suku kinetik dan potensial dalam bentuk spesifik aliran psi.</li>
    <li>Perbandingan besar psi dibanding phi untuk uap bertekanan tinggi dan cairan dingin.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksergi aliran spesifik psi (kJ/kg); entalpi spesifik h (kJ/kg); tekanan aliran P (kPa); volume spesifik v (m^3/kg); kecepatan V (m/s) (Çengel et al., 2019; Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>psi = (h - h_0) - T_0*(s - s_0) + V^2/(2000) + g*z/1000. Jika uap berada pada tekanan P jauh di atas P_0, selisih psi - phi = (P - P_0)*v bernilai besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uap air mengalir pada P = 3 MPa dan T = 400 °C (h = 3.231,7 kJ/kg, s = 6,9235 kJ/kg·K, v = 0,09938 m^3/kg) dengan kecepatan V = 60 m/s pada z = 0. Acuan T_0 = 298,15 K (h_0 = 104,83 kJ/kg, s_0 = 0,3672 kJ/kg·K). Maka psi = (3.231,7 - 104,83) - 298,15*(6,9235 - 0,3672) + 60^2/2000 = 3.126,87 - 1.954,76 + 1,80 = 1.173,91 kJ/kg. Latihan: hitung selisih psi - phi akibat kerja aliran berguna.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada aliran satu dimensi yang seragam pada penampang masuk dan keluar tanpa eksergi kimiawi (Moran et al., 2018).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan penurunan sistem tertutup Bab 3 untuk diaplikasikan pada semua peralatan aliran tunak di Bab 8–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menambahkan suku P_0*(v - v_0) setelah mengganti u dengan h, yang berarti menghitung kerja lingkungan secara ganda.</p>

  </details>

  <details>
  <summary><h3>B. Perubahan Eksergi Aliran Spesifik dan Pengaruh Energi Kinetik-Potensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi selisih Delta psi = psi_2 - psi_1 antar penampang volume atur serta menentukan kapan suku kinetik dan potensial dapat diabaikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk Delta psi = (h_2 - h_1) - T_0*(s_2 - s_1) + (V_2^2 - V_1^2)/2 + g*(z_2 - z_1).</li>
    <li>Ambang kecepatan ketika energi kinetik melampaui 1% perubahan entalpi.</li>
    <li>Signifikansi elevasi z pada turbin air hidroelektrik dibandingkan turbin uap.</li>
    <li>Konversi satuan tepat antara m^2/s^2 dan kJ/kg (pembagian 1.000).</li>
    <li>Evaluasi perubahan psi untuk fluida gas ideal dengan tabel atau c_p konstan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan eksergi aliran Delta psi (kJ/kg); laju aliran massa m_dot (kg/s); percepatan gravitasi g = 9,81 m/s^2 (Çengel et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laju perubahan eksergi aliran = m_dot * Delta psi (kW). Periksa besaran (V_2^2 - V_1^2)/2000 dan 9,81*(z_2 - z_1)/1000 terhadap (h_2 - h_1) sebelum memutuskan mengabaikannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air terjun dengan laju massa m_dot = 50 kg/s turun vertikal Delta z = -40 m pada temperatur dan tekanan sama. Perubahan eksergi aliran Delta psi = 9,81*(-40)/1000 = -0,3924 kJ/kg sehingga daya eksergi maksimum yang tersedia adalah 50 * 0,3924 = 19,62 kW. Latihan: hitung perubahan eksergi aliran udara yang dipercepat dari 20 m/s ke 200 m/s secara isentropik dan isotermal.</p>

  <h4>Batas Cakupan</h4>
  <p>Menganggap aliran tunak adiabatik dan inkompresibel pada contoh hidro; kehilangan gesekan pipa dikuantifikasi sebagai destruksi di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat hitung langsung untuk nosel dan difuser (Bab 12) serta perangkat bertekanan (Bab 9–10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku kinetik pada analisis nosel supersonik tempat V_2^2/2000 justru mendominasi perubahan entalpi.</p>

  </details>

  <details>
  <summary><h3>C. Persamaan Laju Kesetimbangan Eksergi Volume Atur Kondisi Tunak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun persamaan laju neraca eksergi aliran tunak (Steady-Flow Exergy Balance) untuk sistem dengan satu maupun banyak saluran masuk-keluar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan umum sum(1 - T_0/T_k)*Q_dot_k - W_dot + sum(m_dot_in*psi_in) - sum(m_dot_out*psi_out) - X_dot_dest = 0.</li>
    <li>Penyederhanaan untuk satu saluran masuk dan satu saluran keluar (SISO): X_dot_dest = X_dot_Q - W_dot + m_dot*(psi_1 - psi_2).</li>
    <li>Interpretasi kerja reversibel W_dot_rev untuk volume atur tunak.</li>
    <li>Kondisi khusus perangkat adiabatik: hubungan langsung W_dot_act = W_dot_rev - X_dot_dest.</li>
    <li>Pemeriksaan silang penutupan neraca energi dan neraca entropi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju kalor Q_dot_k (kW); laju kerja poros W_dot (kW); laju aliran massa m_dot (kg/s); laju destruksi eksergi X_dot_dest (kW) (Moran et al., 2018; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) gambar batas kontrol dan tandai semua aliran massa, Q_dot, dan W_dot; (2) tulis neraca massa dan energi terlebih dahulu; (3) substitusikan nilai h, s, V, z ke neraca eksergi tunak; (4) verifikasi X_dot_dest = T_0 * S_dot_gen >= 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Turbin adiabatik SISO menerima uap m_dot = 10 kg/s dengan Delta h = h_1 - h_2 = 850 kJ/kg dan Delta s = s_2 - s_1 = 0,25 kJ/(kg·K) pada T_0 = 300 K. Daya poros aktual W_dot = 10*850 = 8.500 kW. Destruksi eksergi X_dot_dest = 10*300*0,25 = 750 kW, sehingga kerja reversibel W_dot_rev = 8.500 + 750 = 9.250 kW. Latihan: hitung ulang jika turbin kehilangan kalor 120 kW pada temperatur permukaan rata-rata 450 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kondisi operasi tunak (dX_cv/dt = 0); sistem pengisian dan pengosongan tangki dibahas di Subbab 4.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi neraca sistem tertutup Bab 3 menjadi fondasi analisis seluruh mesin termal pada Bab 8–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan suku W_dot_ling = P_0*dV/dt pada volume atur kaku kondisi tunak, padahal volume batas kontrol tidak berubah.</p>

  </details>

  <details>
  <summary><h3>D. Kesetimbangan Eksergi Volume Atur Transien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis perubahan eksergi di dalam tangki selama proses pengisian (charging) atau pengosongan (discharging) tak tunak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan laju umum: X_dot_in - X_dot_out - X_dot_dest = dX_cv/dt.</li>
    <li>Integrasi waktu selama periode t_1 ke t_2 menghasilkan bentuk integral X_in - X_out - X_dest = X_2 - X_1.</li>
    <li>Perbedaan sifat antara fluida aliran masuk (psi_in) dengan fluida yang tersimpan dalam tangki (phi_cv).</li>
    <li>Analisis pemulihan tekanan dan panas pada tangki penyimpan udara terkompresi (CAES).</li>
    <li>Mengapa pencampuran aliran bertekanan tinggi ke tangki kosong menghasilkan destruksi eksergi besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksergi tersimpan dalam volume atur X_cv (kJ); laju perubahan dX_cv/dt (kW); waktu pengisian t (s) (Çengel et al., 2019; Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Integralkan neraca massa, energi, dan eksergi dari keadaan awal 1 ke akhir 2: X_Q - W_u + m_i*psi_i - m_e*psi_e - X_dest = m_2*phi_2 - m_1*phi_1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tangki kaku terisolasi (V = 1 m^3, awalnya vakum) diisi udara dari jalur suplai 700 kPa dan 300 K (T_0 = 300 K, P_0 = 100 kPa) hingga tekanan tangki mencapai 700 kPa. Dengan model gas ideal k = 1,4 (c_v = 0,718, c_p = 1,005, R = 0,287 kJ/kg·K), temperatur akhir tangki T_2 = k*T_i = 420 K dan massa m_2 = 700*1/(0,287*420) = 5,807 kg. Eksergi aliran masuk psi_i = 0,287*300*ln(700/100) = 167,54 kJ/kg (X_in = 972,9 kJ); pada tangki akhir s_2 - s_0 = 1,005*ln(420/300) - 0,287*ln(700/100) = -0,2203 kJ/(kg·K) sehingga phi_2 = 0,718*(420-300) + 100*(1/5,807 - 0,8610) - 300*(-0,2203) = 83,38 kJ/kg (X_2 = 484,2 kJ). Destruksi eksergi pengisian mencapai X_dest = 972,9 - 484,2 = 488,7 kJ. Latihan: turunkan persamaan massa dan eksergi jika tangki awalnya terisi udara 200 kPa pada 300 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada model uniform-state uniform-flow (USUF) tanpa gradien temperatur spasial di dalam tangki.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem tertutup Bab 3 dengan volume atur tunak Subbab 4.C untuk kasus transien industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan psi_2 sebagai ganti phi_2 untuk menyatakan eksergi massa yang tersimpan diam di dalam tangki akhir.</p>

  </details>

  <details>
  <summary><h3>E. Eksergi Fisik Campuran Gas Ideal dan Udara Lembap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas eksergi aliran spesifik ke campuran gas tak bereaksi dan aliran udara lembap yang menjadi bahan dasar proses pengkondisian udara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan entalpi dan entropi campuran gas ideal berdasarkan fraksi mol y_i atau fraksi massa mf_i.</li>
    <li>Suku pencampuran entropi -R_u*sum(y_i*ln(y_i)) terhadap tekanan parsial masing-masing komponen.</li>
    <li>Konsep eksergi fisik udara lembap per kg udara kering sebagai fungsi T, rasio kelembapan omega, dan T_0, omega_0.</li>
    <li>Pemisahan suku termal sensibel, mekanis tekanan, dan kelembapan uap air.</li>
    <li>Peringatan batas ketika temperatur berada di bawah titik embun lingkungan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi mol y_i; rasio kelembapan omega (kg uap/kg udara kering); konstanta gas udara kering R_a = 0,287 kJ/(kg·K); konstanta gas uap air R_v = 0,4615 kJ/(kg·K) (Dincer &amp; Rosen, 2021; ASHRAE, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk udara lembap terhadap lingkungan (T_0, P_0, omega_0): psi_da = (c_pa + omega*c_pv)*T_0*[T/T_0 - 1 - ln(T/T_0)] + (1 + 1,608*omega)*R_a*T_0*ln(P/P_0) + R_a*T_0*[(1 + 1,608*omega)*ln((1 + 1,608*omega_0)/(1 + 1,608*omega)) + 1,608*omega*ln(omega/omega_0)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P = P_0 = 101,325 kPa, T_0 = 298,15 K, omega_0 = 0,010 kg/kg, udara kering dingin masuk pada T = 288,15 K (15 °C) dengan omega = omega_0 = 0,010 kg/kg. Suku tekanan dan kelembapan nol; c_p,eff = 1,005 + 0,010*1,86 = 1,0236 kJ/(kg·K), sehingga psi_da = 1,0236*298,15*[288,15/298,15 - 1 - ln(288,15/298,15)] = 0,175 kJ/kg udara kering. Latihan: evaluasi peningkatan psi_da ketika omega naik menjadi 0,018 kg/kg pada T = T_0.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup campuran gas non-reaktif dan udara lembap; eksergi kimiawi gas buang pembakaran penuh berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori untuk aplikasi sistem pengkondisian udara pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku rasio kelembapan omega saat membandingkan udara kering dan udara lembap pada temperatur yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Transfer Eksergi melalui Kalor, Kerja, dan Aliran Massa</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme perpindahan eksergi melintasi batas sistem secara kuantitatif melalui kalor, kerja poros, kerja listrik, kerja batas bergerak, dan aliran massa.</p>

  <details>
  <summary><h3>A. Transfer Eksergi Menyertai Perpindahan Kalor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung laju transfer eksergi X_dot_Q untuk batas isotermal maupun batas dengan distribusi temperatur tak seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan dasar X_dot_Q = (1 - T_0/T_b)*Q_dot pada batas isotermal T_b.</li>
    <li>Bentuk integral integral((1 - T_0/T_b) dQ_dot) ketika temperatur dinding berubah sepanjang permukaan.</li>
    <li>Interpretasi fisis saat T_b < T_0: arah transfer eksergi berlawanan dengan arah aliran kalor.</li>
    <li>Pemilihan lokasi batas sistem: permukaan luar dinding vs permukaan fluida dalam.</li>
    <li>Peran temperatur logaritmik rata-rata atau temperatur termodinamika rata-rata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju transfer eksergi kalor X_dot_Q (kW); temperatur batas T_b (K); temperatur lingkungan T_0 (K); laju kalor Q_dot (kW) (Çengel et al., 2019; Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika Q_dot keluar sistem menuju ruang bersuhu T_b = T_0 (misal dinding terinsulasi buruk), maka faktor (1 - T_0/T_0) = 0 sehingga X_dot_Q = 0; seluruh eksergi kalor hancur dalam konduksi melalui dinding.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pipa uap kehilangan kalor Q_dot = 25 kW dari permukaan logam bertemperatur T_b = 450 K ke lingkungan T_0 = 300 K. Di batas permukaan pipa, X_dot_Q = (1 - 300/450)*25 = 8,33 kW. Namun di batas lingkungan jauh (T_b = T_0 = 300 K), X_dot_Q = 0 kW, yang berarti seluruh 8,33 kW hancur pada lapisan konveksi udara sekitar pipa. Latihan: hitung X_dot_Q untuk ruang beku yang menyerap 15 kW kalor pada T_b = 253 K saat T_0 = 300 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan ketebalan insulasi ekonomi; fokus pada perbedaan penempatan batas kontrol saat menghitung X_dot_Q.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas suku kalor dalam persamaan volume atur Bab 4 dan menjadi kunci diagnosis rugi konduksi Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kehilangan eksergi pipa sebagai nol hanya karena suhu udara jauh bernilai T_0, padahal pipa yang melepas kalor pada suhu tinggi menghancurkan eksergi.</p>

  </details>

  <details>
  <summary><h3>B. Transfer Eksergi melalui Kerja Poros, Kerja Listrik, dan Kerja Batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan transfer eksergi 100% pada kerja poros/listrik dari kerja batas bersih pada sistem bertekanan atmosfer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan X_dot_W = W_dot untuk kerja poros, listrik, pegas, dan medan magnet.</li>
    <li>Pengurangan laju kerja lingkungan P_0*dV/dt untuk batas bergerak.</li>
    <li>Mengapa kerja poros bebas dari faktor Carnot (kualitas = 1,0).</li>
    <li>Penggunaan konvensi tanda: positif keluar sistem (produksi daya), negatif masuk sistem (konsumsi daya).</li>
    <li>Analisis kopling mekanis dan gearbox sebagai perangkat transfer eksergi berrugi gesekan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju transfer eksergi kerja X_dot_W (kW); kerja poros W_dot_s (kW); daya listrik W_dot_el (kW); laju perubahan volume dV/dt (m^3/s) (Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X_dot_W = W_dot - P_0*(dV/dt). Pada volume atur kaku (dV/dt = 0) dan motor/generator, X_dot_W = W_dot secara langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Motor listrik menyerap daya listrik W_dot_el = 100 kW dan menggerakkan poros dengan daya W_dot_s = 93 kW sambil melepas kalor 7 kW pada permukaan motor T_b = 330 K (T_0 = 300 K). Transfer eksergi masuk 100 kW, transfer keluar poros 93 kW, eksergi kalor keluar (1 - 300/330)*7 = 0,636 kW, sehingga destruksi eksergi internal motor adalah 100 - 93 - 0,636 = 6,364 kW. Latihan: hitung destruksi eksergi gearbox dengan daya masuk 200 kW dan efisiensi mekanis 96% pada T_b = 325 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada mekanisme transfer energi makroskopis tanpa memodelkan rugi inti magnetik atau gelombang harmonik listrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 5.A dan menyiapkan analisis transfer melalui aliran massa di Subbab 5.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan daya listrik atau poros dengan faktor Carnot (1 - T_0/T_b) seperti pada perpindahan kalor.</p>

  </details>

  <details>
  <summary><h3>C. Transfer Eksergi melalui Aliran Massa dan Pengaruh Tekanan Lingkungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung laju transfer eksergi konvektif X_dot_massa = m_dot*psi untuk aliran tunggal maupun multi-cabang fluida.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk X_dot_massa = m_dot*psi pada setiap saluran masuk dan keluar.</li>
    <li>Pengaruh sifat fasa (cair jenuh, campuran dua fasa, uap superheat) terhadap besarnya psi.</li>
    <li>Eksergi aliran keluar ke cerobong atau saluran buang sebagai rugi eksergi (exergy loss) bukan destruksi internal.</li>
    <li>Penguraian aliran massa menjadi komponen termal (psi_T) dan mekanis (psi_M).</li>
    <li>Sensitivitas laju transfer eksergi terhadap kesalahan pembacaan laju aliran massa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju eksergi massa X_dot_massa (kW); laju aliran massa m_dot (kg/s); komponen eksergi termal psi_T dan mekanis psi_M (kJ/kg) (Kotas, 2013; Bejan et al., 1996).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemisahan fisik: psi_M = v*(P - P_0) untuk fluida inkompresibel, atau psi_M = T_0*(s(T_0,P_0) - s(T_0,P)) + h(T_0,P) - h_0 untuk gas umum; psi_T = psi - psi_M.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aliran gas buang panas m_dot = 25 kg/s keluar cerobong pada 180 °C (453,15 K) dan 101,325 kPa (c_p = 1,05 kJ/kg·K) ke lingkungan 25 °C (298,15 K). Dengan T_0 = 298,15 K dan P = P_0, psi = 1,05*[(453,15 - 298,15) - 298,15*ln(453,15/298,15)] = 31,70 kJ/kg, sehingga rugi eksergi gas buang mencapai X_dot_L = 25*31,70 = 792,5 kW. Latihan: hitung ulang jika gas buang didinginkan hingga 120 °C di economizer sebelum dilepas ke atmosfer.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan suku eksergi kimiawi gas buang (CO2, H2O, SOx) karena batas cakupan non-reaktif buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang langsung bagi pemisahan destruksi internal vs rugi eksergi eksternal di Subbab 5.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rugi eksergi cerobong sebagai selisih entalpi m_dot*c_p*(T - T_0) saja tanpa suku entropi -T_0*c_p*ln(T/T_0).</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan Rugi Eksergi Eksternal (Exergy Loss) dan Destruksi Internal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan secara tegas eksergi yang keluar sia-sia ke lingkungan (loss) dari eksergi yang lenyap akibat ireversibilitas di dalam batas kontrol (destruction).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi X_dot_dest (lenyap permanen akibat gesekan, beda suhu, pencampuran, ekspansi tak tertahan).</li>
    <li>Definisi X_dot_loss (aliran fluida atau kalor yang masih bernilai eksergi namun dibuang tanpa dimanfaatkan).</li>
    <li>Mengapa X_dot_loss dapat dikurangi dengan pemulihan panas (economizer, regenerator) sedangkan X_dot_dest butuh perbaikan proses internal.</li>
    <li>Pengaruh perluasan batas kontrol sistem: saat batas mencakup lingkungan jauh, rugi eksergi berubah menjadi destruksi.</li>
    <li>Contoh penyusunan neraca terpisah X_dot_F = X_dot_P + X_dot_dest + X_dot_loss.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Destruksi eksergi internal X_dot_dest (kW); rugi eksergi eksternal X_dot_loss (kW); rasio rugi y_L = X_dot_loss/X_dot_F (Bejan et al., 1996; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap aliran keluar batas sistem apakah: (a) produk berguna (X_P), (b) diumpankan ke unit lain, atau (c) dibuang ke lingkungan (X_L). Hitung X_dot_dest hanya sebagai residu neraca atau melalui T_0*S_dot_gen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ketel uap, gas buang panas membawa X_dot_loss = 650 kW ke cerobong, sedangkan pembakaran dan perpindahan panas internal menghancurkan X_dot_dest = 4.200 kW dari eksergi bahan bakar X_dot_F = 10.000 kW. Rasio rugi y_L = 6,5% jauh lebih kecil dibanding rasio destruksi y_D = 42,0%, menandakan peluang peningkatan utama ada pada proses internal bukan sekadar memulihkan gas buang. Latihan: evaluasi perubahan X_dot_dest dan X_dot_loss jika batas kontrol diperluas meliputi pencampuran gas buang dengan udara luar.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada taksonomi batas kontrol termodinamika; metode biaya moneter dari y_D dan y_L dibahas pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penafsiran diagram Grassmann pada Bab 14 dan pemetaan prioritas perbaikan pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan gas buang panas dan destruksi internal menjadi satu angka 'rugi total' sehingga menyamarkan potensi heat recovery.</p>

  </details>

  <details>
  <summary><h3>E. Aturan Penentuan Batas Kontrol untuk Analisis Eksergi yang Konsisten</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan protokol penentuan batas kontrol agar nilai X_dot_dest tidak tercampur dengan ireversibilitas di luar peralatan yang dievaluasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas kontrol dinding luar (di mana T_b ≈ T_0) dibanding batas permukaan panas peralatan.</li>
    <li>Dampak penempatan batas terhadap nilai X_dot_Q dan X_dot_dest pada penukar kalor dan ruang turbin.</li>
    <li>Aturan konsistensi bila menghubungkan beberapa peralatan menjadi diagram neraca pabrik.</li>
    <li>Kapan memasukkan katup kontrol atau perpipaan penghubung ke dalam batas kontrol unit utama.</li>
    <li>Daftar periksa batas kontrol sebelum memulai perhitungan numerik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas kontrol CV; temperatur batas T_b (K); perpindahan panas bocor Q_dot_loss (kW); destruksi eksergi X_dot_dest (kW) (Moran et al., 2018; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan tidak ada tumpang tindih batas antar komponen yang dijumlahkan; (2) letakkan batas pada lokasi tempat T, P, dan m_dot benar-benar terukur; (3) cantumkan T_b eksplisit setiap kali ada Q_dot_loss non-nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada boiler yang melepas rugi panas radiasi-konveksi Q_dot_loss = 200 kW, jika batas diletakkan pada selubung isolasi (T_b = 340 K, T_0 = 300 K), tercatat X_dot_Q = 23,5 kW dan destruksi udara luar 23,5 kW berada di luar boiler. Jika batas diperluas sedikit ke udara ruang pada T_b = 300 K, X_dot_Q = 0 dan 23,5 kW masuk ke X_dot_dest total boiler. Latihan: susun batas kontrol bebas tumpang tindih untuk pasangan turbin-kondensor-pompa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas permodelan CFD lapisan batas; terbatas pada penentuan batas kontrol termodinamika lumped.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan analisis kuantitatif sumber ireversibilitas pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan destruksi eksergi antar komponen yang batas kontrolnya saling melingkupi sehingga menghasilkan penghitungan ganda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Destruksi Eksergi, Teorema Gouy–Stodola, dan Ireversibilitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan teorema Gouy–Stodola X_dest = T_0*S_gen, membedah mekanisme fisik pembangkitan entropi (perpindahan kalor beda suhu hingga, gesekan fluida, pencampuran, ekspansi bebas), dan merumuskan prinsip minimisasi destruksi eksergi.</p>

  <details>
  <summary><h3>A. Penurunan dan Interpretasi Teorema Gouy–Stodola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan hubungan langsung antara laju destruksi eksergi dan laju pembangkitan entropi melalui faktor pengali temperatur lingkungan T_0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan X_dot_dest = T_0 * S_dot_gen dari kombinasi Hukum Pertama dan Kedua.</li>
    <li>Makna T_0 sebagai 'nilai tukar' lingkungan yang menerjemahkan entropi menjadi potensi kerja yang hilang.</li>
    <li>Mengapa proses yang sama pada musim dingin (T_0 rendah) memiliki destruksi eksergi lebih kecil dari musim panas.</li>
    <li>Kondisi perlu proses reversibel ideal (S_dot_gen = 0 sehingga X_dot_dest = 0).</li>
    <li>Penggunaan Gouy–Stodola sebagai pemeriksaan silang wajib terhadap hasil neraca eksergi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju destruksi eksergi X_dot_dest (kW); laju pembangkitan entropi S_dot_gen (kW/K); temperatur lingkungan T_0 (K) (Bejan, 2016; Çengel et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X_dot_dest = T_0 * S_dot_gen. Langkah verifikasi: hitung S_dot_gen = sum(m_dot_out*s_out) - sum(m_dot_in*s_in) - sum(Q_dot_k/T_k), kalikan dengan T_0, dan pastikan cocok hingga pembulatan dengan residu neraca eksergi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada proses industri dengan pembangkitan entropi tetap S_dot_gen = 0,45 kW/K, ketika T_0 = 298,15 K (25 °C) destruksi eksergi adalah 298,15*0,45 = 134,17 kW; saat lingkungan turun ke T_0 = 283,15 K (10 °C), destruksi turun menjadi 127,42 kW (selisih 6,75 kW). Latihan: jika suatu perangkat menghancurkan 60 kW eksergi pada T_0 = 300 K, hitung laju pembangkitan entropinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada lingkungan referensi tunggal bertemperatur T_0 konstan; tidak mencakup eksergi kimiawi reaktif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat kuantifikasi utama untuk seluruh sumber ireversibilitas pada Subbab 6.B–6.E dan Bab 9–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan S_dot_gen dengan temperatur fluida lokal T sebagai ganti temperatur lingkungan T_0.</p>

  </details>

  <details>
  <summary><h3>B. Destruksi Eksergi Akibat Perpindahan Kalor pada Beda Temperatur Hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung destruksi eksergi akibat konduksi dan konveksi melintasi gradien temperatur Delta T = T_H - T_L serta membuktikan sifat kuadratiknya saat Delta T kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus laju pembangkitan entropi S_dot_gen = Q_dot*(1/T_L - 1/T_H).</li>
    <li>Bentuk Gouy–Stodola X_dot_dest = Q_dot*T_0*(T_H - T_L)/(T_H*T_L).</li>
    <li>Mengapa beda suhu Delta T = 20 K pada suhu kriogenik (100 K ke 80 K) jauh lebih merusak daripada pada suhu tungku (1.000 K ke 980 K).</li>
    <li>Hubungan dengan pendekatan pinch point dalam desain penukar kalor.</li>
    <li>Strategi pengurangan destruksi kalor melalui perluasan luas permukaan A.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju perpindahan kalor Q_dot (kW); temperatur sisi panas T_H dan sisi dingin T_L (K); beda temperatur Delta T (K) (Bejan, 2016; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X_dot_dest = Q_dot * T_0 * (T_H - T_L) / (T_H * T_L). Jika Delta T << T_H, didekati sebagai Q_dot * T_0 * Delta T / T_avg^2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laju kalor Q_dot = 10 kW mengalir melintasi beda temperatur Delta T = 20 K pada T_0 = 300 K. Pada kondisi suhu tungku (1.000 K ke 980 K), X_dot_dest = 10*300*20/(1.000*980) = 0,0612 kW. Pada kondisi kriogenik (100 K ke 80 K), X_dot_dest = 10*300*20/(100*80) = 7,50 kW (lebih dari 122 kali lipat lebih merusak!). Latihan: hitung X_dot_dest jika Q_dot = 50 kW berpindah dari 500 K ke 350 K pada T_0 = 298 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada perpindahan kalor satu dimensi antar reservoir/dinding isotermal; distribusi kontinu penukar kalor dibahas di Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Teorema Gouy–Stodola (Subbab 6.A) pada mekanisme ireversibilitas termal yang mendominasi boiler dan penukar kalor.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap beda temperatur Delta T yang sama menghasilkan destruksi eksergi yang sama tanpa memperhitungkan tingkat temperatur T_H*T_L.</p>

  </details>

  <details>
  <summary><h3>C. Destruksi Eksergi Akibat Gesekan Fluida dan Penurunan Tekanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan kerugian gesekan viskos dan penurunan tekanan Delta P dalam pipa serta saluran terhadap destruksi eksergi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan laju pembangkitan entropi aliran adiabatik inkompresibel S_dot_gen = m_dot*Delta P/(rho*T).</li>
    <li>Bentuk gas ideal S_dot_gen = m_dot*R*ln(P_1/P_2) untuk aliran isotermal/adiabatik.</li>
    <li>Pengali T_0/T yang menjelaskan mengapa penurunan tekanan pada fluida kriogenik sangat mahal secara eksergi.</li>
    <li>Kombinasi gesekan fluida dan perpindahan kalor pada bilangan Bejan (Be).</li>
    <li>Implikasi praktis terhadap pemilihan diameter pipa dan katup industri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan tekanan Delta P (kPa); densitas fluida rho (kg/m^3); temperatur aliran T (K); bilangan Bejan Be = S_gen,T / (S_gen,T + S_gen,P) (Bejan, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fluida inkompresibel: X_dot_dest = T_0 * (V_dot * Delta P / T) = W_dot_pompa_rugi * (T_0/T). Gas ideal (entalpi konstan): X_dot_dest = m_dot * R * T_0 * ln(P_1/P_2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air panas pada T = 360 K mengalir dengan laju volumetrik V_dot = 0,02 m^3/s mengalami penurunan tekanan gesekan Delta P = 150 kPa pada lingkungan T_0 = 300 K. Daya gesekan V_dot*Delta P = 3,0 kW; destruksi eksergi X_dot_dest = 3,0*(300/360) = 2,50 kW. Latihan: bandingkan destruksi eksergi untuk penurunan tekanan 10 kPa pada udara gas ideal (m_dot = 2 kg/s, R = 0,287 kJ/kg·K) dari 500 kPa ke 490 kPa vs dari 120 kPa ke 110 kPa pada T_0 = 300 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model turbulensi CFD maupun erosi kavitasi; berfokus pada dampak penurunan tekanan makroskopis.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 6.B dan menjadi landasan analisis trade-off gesekan vs perpindahan kalor di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan penurunan tekanan absolut Delta P dengan besarnya destruksi eksergi tanpa memeriksa rasio tekanan P_1/P_2 pada aliran gas.</p>

  </details>

  <details>
  <summary><h3>D. Destruksi Eksergi Akibat Pencampuran Tak Reversibel dan Ekspansi Bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi kehancuran eksergi saat dua aliran fluida dengan temperatur atau tekanan berbeda bercampur langsung dan saat gas mengalami pencekikan (throttling).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Neraca entropi ruang pencampur adiabatik untuk dua aliran m_dot_1 dan m_dot_2.</li>
    <li>Mengapa mencampur air panas dan air dingin untuk memperoleh air hangat selalu menghancurkan eksergi.</li>
    <li>Penurunan X_dot_dest untuk ekspansi bebas (joule) dan katup cekik (h_1 = h_2).</li>
    <li>Pengaruh rasio aliran massa terhadap titik puncak destruksi pencampuran.</li>
    <li>Alternatif rekayasa mengganti pencampuran langsung dengan penukar kalor atau pompa kalor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju aliran massa cabang m_dot_1, m_dot_2 (kg/s); temperatur cabang T_1, T_2 dan campuran T_3 (K); entropi spesifik campuran s_3 (kJ/kg·K) (Çengel et al., 2019; Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>S_dot_gen = m_dot_3*s_3 - m_dot_1*s_1 - m_dot_2*s_2; lalu X_dot_dest = T_0 * S_dot_gen. Untuk cairan c konstan: T_3 = (m_1*T_1 + m_2*T_2)/(m_1+m_2) dan s_3 - s_i = c*ln(T_3/T_i).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air panas m_dot_1 = 2 kg/s pada T_1 = 360 K dicampur adiabatik dengan air dingin m_dot_2 = 2 kg/s pada T_2 = 300 K (c = 4,18 kJ/kg·K, T_0 = 300 K). Temperatur akhir T_3 = 330 K. S_dot_gen = 2*4,18*ln(330/360) + 2*4,18*ln(330/300) = 8,36*(-0,08701 + 0,09531) = 0,0694 kW/K, sehingga X_dot_dest = 300*0,0694 = 20,82 kW. Latihan: hitung ulang X_dot_dest jika rasio aliran diubah menjadi m_dot_1 = 1 kg/s dan m_dot_2 = 3 kg/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pencampuran fluida sejenis non-reaktif; pencampuran gas berbeda spesies hanya disinggung pada batas entropi campuran ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis ruang pencampur di Bab 11 dan katup ekspansi di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ruang pencampur adiabatik tidak memiliki kerugian termodinamika karena efisiensi energinya 100%.</p>

  </details>

  <details>
  <summary><h3>E. Prinsip Minimisasi Pembangkitan Entropi (EGM) dalam Desain Termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep Entropy Generation Minimization (Bejan) sebagai panduan rekayasa menyeimbangkan ireversibilitas termal dan hidrolik menuju ukuran optimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva trade-off antara S_dot_gen,T (turun saat kecepatan/luas naik) dan S_dot_gen,P (naik saat kecepatan naik).</li>
    <li>Pengertian bilangan generasi entropi N_s = T_0*S_dot_gen / X_dot_F.</li>
    <li>Identifikasi parameter desain optimal seperti diameter pipa atau rasio kecepatan fluida.</li>
    <li>Batas prinsip EGM: optimum termodinamika tidak selalu identik dengan optimum biaya finansial.</li>
    <li>Jembatan menuju pendekatan termoekonomi pengantar di Bab 17.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembangkitan entropi total S_dot_gen = S_dot_gen,T + S_dot_gen,P (kW/K); bilangan generasi entropi N_s (tak berdimensi) (Bejan, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur optimasi dasar: (1) tulis S_dot_gen sebagai fungsi satu variabel desain x (misal diameter D atau laju massa); (2) turunkan dS_dot_gen/dx = 0; (3) periksa turunan kedua positif; (4) verifikasi titik minimum memenuhi batas fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pipa pemanas dengan model sederhana S_dot_gen(D) = 0,8/D^4 + 0,05*D (satuan W/K, D dalam cm), turunan -3,2/D^5 + 0,05 = 0 memberi D^5 = 64 sehingga D_opt = 64^(1/5) = 2,297 cm, di mana rugi termal dan gesekan saling menyeimbangkan. Latihan: hitung rasio S_dot_gen,T / S_dot_gen,P pada titik optimal tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada optimasi satu variabel termodinamika konseptual tanpa optimasi termoekonomi multi-objektif kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 (puncak teori dasar) dan membuka blok keadaan mati &amp; efisiensi perangkat pada Bab 7–8.</p>

  <h4>Kesalahan umum</h4>
  <p>Berusaha menurunkan beda temperatur hingga nol tanpa mempertimbangkan lonjakan biaya modal luas permukaan dan daya pemompaan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pemilihan Keadaan Mati dan Sensitivitas Lingkungan Referensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji bagaimana pemilihan temperatur lingkungan T_0, tekanan P_0, variasi iklim musiman, serta kondisi atmosfer lokal memengaruhi nilai eksergi aliran, destruksi eksergi, dan efisiensi Hukum Kedua.</p>

  <details>
  <summary><h3>A. Pengaruh Variasi Temperatur Lingkungan T_0 terhadap Nilai Eksergi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur seberapa besar eksergi suatu aliran uap panas atau air dingin bergeser ketika T_0 berubah dari iklim dingin ke iklim tropis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial dpsi/dT_0 = -(s - s_0) pada asumsi sifat acuan berubah perlahan.</li>
    <li>Mengapa sistem bersuhu dekat T_0 (misal air hangat 50 °C atau HVAC) jauh lebih sensitif terhadap T_0 dibanding uap 540 °C.</li>
    <li>Perbandingan nilai eksergi boiler dan chiller di Jakarta (T_0 = 32 °C) vs Eropa (T_0 = 15 °C).</li>
    <li>Implikasi pelaporan audit eksergi lintas negara dan lintas musim.</li>
    <li>Aturan mencantumkan nilai (T_0, P_0) eksplisit pada setiap tabel hasil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas temperatur dpsi/dT_0 (kJ/kg·K); temperatur lingkungan desain T_0 (K); entropi spesifik aliran s (kJ/kg·K) (Dincer &amp; Rosen, 2021; Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung psi pada dua nilai referensi T_0,A dan T_0,B menggunakan sifat (h_0, s_0) masing-masing, lalu tentukan persen perubahan relatif (psi_B - psi_A)/psi_A * 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air panas pada T = 340 K (66,85 °C, c = 4,18 kJ/kg·K). Pada T_0 = 285 K (12 °C): psi = 4,18*[(340-285) - 285*ln(340/285)] = 19,69 kJ/kg. Pada T_0 = 305 K (32 °C): psi = 4,18*[(340-305) - 305*ln(340/305)] = 7,80 kJ/kg (turun 60,4%!). Latihan: hitung persen perubahan eksergi untuk uap panas T = 800 K saat T_0 bergeser dari 285 K ke 305 K (gunakan c_p = 2,1 kJ/kg·K sebagai estimasi kasar).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada perubahan lingkungan termomekanis tanpa memperhitungkan perubahan kelembapan absolut atau komposisi atmosfer.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep keadaan mati Bab 1.C dan menyiapkan evaluasi efek musiman pada Subbab 7.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka efisiensi eksergi dua laporan pabrik berbeda tanpa menyamakan nilai referensi T_0.</p>

  </details>

  <details>
  <summary><h3>B. Fluktuasi Musiman dan Siklus Harian Lingkungan Referensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun metode pemilihan T_0 yang representatif untuk sistem energi yang beroperasi sepanjang tahun dengan variasi temperatur udara ambien.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilihan acuan: T_0 desain puncak, T_0 rata-rata tahunan, atau T_0 rata-rata tertimbang jam operasi.</li>
    <li>Mengapa sistem pendingin ruangan dapat tampak memiliki eta_II rendah saat temperatur malam turun di bawah T_ruang.</li>
    <li>Penerapan analisis kuasi-tunak bulanan atau per bin temperatur.</li>
    <li>Kelemahan memilih T_0 terlalu tinggi ketika mengevaluasi pembangkit dengan kondensor air laut.</li>
    <li>Praktik dokumentasi standar cuaca lokal (misal data BMKG atau ASHRAE).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur lingkungan rata-rata tahunan T_0,avg (K); temperatur air pendingin T_cw (K); pembobot waktu operasi f_i (ASHRAE, 2021; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Eksergi tahunan X_tahunan = sum(X_dot_i * Delta t_i) dengan T_0,i diambil dari tiap interval jam/bulan (metode bin) untuk menghindari bias nilai tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu chiller bekerja 1.000 jam pada siang (T_0 = 35 °C = 308,15 K, beban 100 kW, COP = 3,5) dan 1.000 jam pada malam (T_0 = 25 °C = 298,15 K, beban 60 kW, COP = 4,2) menjaga T_L = 7 °C (280,15 K). Dengan T_0 aktual per periode, eta_II siang = 3,5*(308,15-280,15)/280,15 = 35,0%, sedangkan malam = 4,2*(298,15-280,15)/280,15 = 27,0%. Latihan: hitung rata-rata tertimbang beban eta_II tahunan sistem tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan cuaca stokastik; menggunakan pendekatan deterministik per bin waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan jembatan praktis bagi neraca pembangkit tahunan (Bab 14) dan sistem HVAC (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan temperatur udara luar T_0 = 35 °C untuk kondensor berpendingin air sungai bersuhu 22 °C sehingga mendistorsi destruksi eksergi kondensor.</p>

  </details>

  <details>
  <summary><h3>C. Sensitivitas terhadap Tekanan Referensi P_0 dan Ketinggian Geografis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai pengaruh perubahan tekanan atmosfer P_0 akibat lokasi dataran tinggi terhadap eksergi gas terkompresi dan uap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variasi tekanan atmosfer standar terhadap ketinggian elevasi (barometrik).</li>
    <li>Mengapa eksergi udara terkompresi dan gas turbin sensitif terhadap P_0 sedangkan cairan tak termampatkan nyaris kebal.</li>
    <li>Pengaruh P_0 pada rasio tekanan P/P_0 dan suku R*T_0*ln(P/P_0).</li>
    <li>Koreksi properti keadaan mati saat pembangkit beroperasi di pegunungan (misal Bandung atau PLTP).</li>
    <li>Kapan P_0 = 101,325 kPa dapat diterima sebagai pendekatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan referensi P_0 (kPa); ketinggian lokasi H (m); konstanta gas R (kJ/kg·K) (Çengel et al., 2019; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perubahan suku tekanan gas ideal: Delta psi_P = R*T_0*ln(P_0,A / P_0,B). Gunakan persamaan barometrik standar P_0(H) ≈ 101,325 * (1 - 2,25577e-5 * H)^5,25588 bila data stasiun cuaca tidak tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ketinggian 1.000 m, P_0 ≈ 89,87 kPa. Untuk udara terkompresi pada P = 600 kPa dan T = T_0 = 300 K (R = 0,287 kJ/kg·K), di permukaan laut (101,325 kPa) suku R*T_0*ln(P/P_0) = 153,14 kJ/kg; di ketinggian 1.000 m nilainya menjadi 163,47 kJ/kg (naik 10,33 kJ/kg atau 6,7%). Latihan: hitung persen selisih eksergi tekanan untuk aliran uap 10 MPa jika P_0 bergeser dari 101,325 kPa ke 90 kPa.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan komposisi atmosfer kering seragam; efek tekanan uap parsial udara lembap diulas pada Subbab 7.D.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis sensitivitas temperatur Subbab 7.A untuk sistem kompresor Bab 10 dan turbin gas Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan tekanan lokal pada audit sistem udara bertekanan di pabrik dataran tinggi.</p>

  </details>

  <details>
  <summary><h3>D. Keadaan Mati Terbatas vs Keadaan Mati Penuh (Catatan Batas Non-Reaktif)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan batas kapan model keadaan mati terbatas cukup akurat dan kapan perubahan komposisi udara/air menuntut kehati-hatian ekstra.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ulang restricted dead state (T_0, P_0) dibanding total dead state (T_0, P_0, mu_0,i).</li>
    <li>Mengapa perhitungan efisiensi turbin, kompresor, dan penukar kalor murni tidak berubah selama aliran tidak bereaksi.</li>
    <li>Pengenalan singkat mengapa bahan bakar memiliki eksergi kimia di atas nilai LHV (pendekatan rasio phi_f).</li>
    <li>Menghindari kesalahan memasukkan suku eksergi kimia pada satu sisi neraca namun menghilangkannya di sisi lain.</li>
    <li>Konsistensi model lingkungan pada seluruh perhitungan pabrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor eksergi bahan bakar phi_f = e_ch,f / LHV (tak berdimensi); potensial kimia mu_0,i (Szargut et al., 1988; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan restricted dead state untuk semua perangkat termomekanis non-reaktif. Pada boiler/mesin bakar (Bab 13 dan 16), nyatakan eksergi bahan bakar secara makro melalui rasio literatur phi_f ≈ 1,04 (gas alam) atau ≈ 1,06 (solar/minyak ringan) tanpa menguraikan potensial kimia spesies.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gas alam dengan LHV = 50.000 kJ/kg dan pendekatan faktor eksergi bahan bakar phi_f = 1,04, laju eksergi bahan bakar adalah 1,04 * 50.000 = 52.000 kJ/kg. Selisih 2.000 kJ/kg (4%) berasal dari perbedaan komposisi dan entropi campuran terhadap lingkungan standar. Latihan: hitung selisih estimasi X_dot_F boiler 10 MW termal (LHV) jika memakai phi_f = 1,00 vs phi_f = 1,04.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan perhitungan eksergi kimia spesies murni dari energi Gibbs pembentukan; topik tersebut berada di luar cakupan seri ini dan merujuk ke literatur khusus (Szargut et al., 1988).</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi batas cakupan buku sebelum masuk ke evaluasi boiler (Bab 13) dan kendaraan (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung efisiensi eksergi boiler dengan membagi eksergi uap oleh LHV murni lalu membandingkannya dengan studi yang memakai eksergi kimia penuh.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Validasi Keadaan Mati Sebelum Audit Peralatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun protokol standar dokumentasi lingkungan referensi dan uji sensitivitas cepat sebelum analisis perangkat dimulai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan satu pasangan (T_0, P_0) tetap untuk seluruh komponen pada satu skenario.</li>
    <li>Uji arah fisik: apakah ada aliran yang menghasilkan destruksi eksergi negatif saat T_0 digeser?</li>
    <li>Verifikasi konsistensi tabel properti air/refrigeran pada kondisi jenuh vs cair terkompresi.</li>
    <li>Format tabel metadata referensi untuk laporan rekayasa profesional.</li>
    <li>Kapan perlu melaporkan pita sensitivitas (+-5 K) pada hasil efisiensi eksergi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang uji sensitivitas Delta T_0 (±5 K); sifat keadaan mati (u_0, h_0, s_0, v_0) (Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah validasi: (1) catat sumber data (T_0, P_0); (2) hitung ulang h_0, s_0; (3) periksa X_dot_dest >= 0 pada seluruh komponen; (4) laporkan perubahan eta_II bila T_0 diubah +-5 K untuk sistem bertemperatur rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada boiler air panas 80 °C (353,15 K, eta_I = 90%, phi_f = 1,04, air masuk pada T_0), ketika T_0 bergeser +-5 K dari acuan 25 °C: pada T_0 = 20 °C (293,15 K) diperoleh eta_ex = 7,81%; pada T_0 = 25 °C (298,15 K) diperoleh eta_ex = 7,12%; dan pada T_0 = 30 °C (303,15 K) diperoleh eta_ex = 6,44% (selisih total 1,37 poin persentase sepanjang rentang 10 K tersebut). Sebaliknya pada turbin uap 540 °C, pergeseran +-5 K mengubah eta_ex kurang dari 0,3 poin persentase. Latihan: susun tabel metadata keadaan mati untuk audit utilitas pabrik tekstil di iklim tropis.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku sebagai prosedur jaminan mutu analisis termodinamika dasar; tidak membahas kalibrasi sensor temperatur lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menjadi gerbang menuju formulasi efisiensi rasional perangkat aliran di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah T_0 di tengah perhitungan antar komponen dalam satu neraca pabrik yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Formulasi Efisiensi Eksergi Rasional untuk Perangkat Aliran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan efisiensi eksergi rasional (berbasis produk-bahan bakar) dari efisiensi universal (keluar/masuk), memformulasikan bentuk baku untuk perangkat kerja, kalor, dan pencampuran, serta membandingkannya terhadap efisiensi isentropik.</p>

  <details>
  <summary><h3>A. Efisiensi Eksergi Universal (Transitif) vs Efisiensi Rasional (Fungsional)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dua definisi efisiensi eksergi paling populer dalam literatur dan menunjukkan mengapa efisiensi rasional lebih sensitif mendeteksi kebocoran kualitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi universal (total): eta_ex,u = sum(X_dot_out) / sum(X_dot_in).</li>
    <li>Definisi rasional (functional/SPECO): eta_ex,r = X_dot_P / X_dot_F = 1 - (X_dot_D + X_dot_L) / X_dot_F.</li>
    <li>Mengapa pada penukar kalor atau turbin dengan ekspansi kecil, eta_ex,u bisa tampak >95% padahal performa sebenarnya buruk.</li>
    <li>Kesamaan nilai eta_ex,r dan eta_ex,u ketika seluruh keluaran merupakan produk dan tidak ada aliran transit.</li>
    <li>Rekomendasi penggunaan eta_ex,r untuk evaluasi rekayasa dan perbandingan desain.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi eksergi universal eta_ex,u; efisiensi eksergi rasional eta_ex,r; eksergi produk X_dot_P (kW); eksergi bahan bakar X_dot_F (kW) (Kotas, 2013; Bejan et al., 1996).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah terdapat aliran yang hanya lewat sambil kehilangan sebagian ekserginya (fuel) atau menerima sebagian (product). Kurangkan bagian transit agar diperoleh eta_ex,r yang murni mencerminkan konversi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Turbin uap kecil menerima X_dot_1 = 5.000 kW, melepas uap keluar X_dot_2 = 3.800 kW, dan menghasilkan daya poros W_dot = 900 kW (X_dot_D = 300 kW). Efisiensi universal tampak tinggi: (900 + 3.800)/5.000 = 94,0%. Sebaliknya, efisiensi rasional menilai produk terhadap penurunan eksergi uap: 900/(5.000 - 3.800) = 900/1.200 = 75,0%. Latihan: hitung eta_ex,u dan eta_ex,r untuk penukar kalor dengan aliran panas masuk 400 kW keluar 250 kW dan aliran dingin masuk 100 kW keluar 210 kW.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada definisi taksonomi efisiensi; tidak mengaitkan ke biaya spesifik moneter (lihat Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam kerangka umum Subbab 2.D menjadi alat pembanding untuk Bab 9–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip angka eta_ex,u = 94% pada turbin kecil untuk mengklaim desain sudah hampir ideal tanpa menyadari sebagian besar eksergi hanya lewat tanpa diubah menjadi kerja.</p>

  </details>

  <details>
  <summary><h3>B. Formulasi Produk (P) dan Bahan Bakar (F) untuk Perangkat Utama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel baku definisi X_dot_F dan X_dot_P bagi turbin, kompresor, pompa, kipas, penukar kalor, kondensor, dan katup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turbin/ekspander: F = X_in - X_out, P = W_dot_out.</li>
    <li>Kompresor/pompa/kipas: F = W_dot_in, P = X_out - X_in.</li>
    <li>Penukar kalor pemanas: F = X_panas,in - X_panas,out, P = X_dingin,out - X_dingin,in.</li>
    <li>Kondensor pembuang panas ke lingkungan: tidak punya produk termal berguna (komponen disipatif).</li>
    <li>Katup cekik: fungsi kontrol tekanan tanpa produk kerja, sehingga dianalisis lewat X_dot_dest.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi komponen produktif vs disipatif; X_dot_F dan X_dot_P (kW) (Bejan et al., 1996; Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa setiap komponen: jika fungsi komponen adalah membuang panas ke lingkungan atau menurunkan tekanan tanpa menghasilkan kerja, klasifikasikan sebagai komponen disipatif dan evaluasi melalui X_dot_dest serta dampaknya pada siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kompresor udara adiabatik berdaya W_dot_in = 150 kW, eksergi udara naik dari X_dot_1 = 20 kW menjadi X_dot_2 = 132 kW. Maka F = 150 kW, P = 132 - 20 = 112 kW, X_dot_dest = 38 kW, dan eta_ex,r = 112/150 = 74,7%. Latihan: susun rumus F, P, dan X_dot_dest untuk pemanas air umpan terbuka (direct-contact feedwater heater).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan produk dan bahan bakar pada reaktor kimia atau sel bahan bakar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta rujukan langsung bagi perhitungan spesifik perangkat di Bab 9, 10, 11, dan 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan definisi produk termal semu pada kondensor pembangkit daya padahal tugas utamanya adalah membuang kalor siklus.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan Efisiensi Eksergi terhadap Efisiensi Isentropik pada Mesin Fluida</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan membandingkan secara matematis perbedaan nilai antara efisiensi isentropik eta_s dan efisiensi eksergi eta_ex pada turbin dan kompresor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pada turbin adiabatik, eta_ex umumnya sedikit lebih tinggi daripada eta_s (pengaruh panas ulang gesekan/reheat factor).</li>
    <li>Mengapa pada kompresor adiabatik, eta_ex juga dapat lebih tinggi daripada eta_s karena entropi naik pada temperatur keluar lebih tinggi.</li>
    <li>Persamaan pendekatan hubungan eta_ex - eta_s = T_0*(s_2 - s_1)/(h_1 - h_2) untuk turbin.</li>
    <li>Konvergensi eta_ex menuju eta_s saat proses mendekati reversibel (eta_s -> 100%).</li>
    <li>Mengapa perubahan tekanan keluar memisahkan kedua metrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi isentropik turbin eta_s,t dan kompresor eta_s,c; efisiensi eksergi eta_ex (Çengel et al., 2019; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk turbin adiabatik: eta_ex,t = (h_1 - h_2) / [(h_1 - h_2) + T_0*(s_2 - s_1)]. Untuk kompresor adiabatik: eta_ex,c = 1 - T_0*(s_2 - s_1)/(h_2 - h_1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Turbin uap adiabatik beroperasi dengan h_1 - h_2 = 720 kJ/kg, h_1 - h_2s = 847 kJ/kg (eta_s,t = 720/847 = 85,0%), dan kenaikan entropi s_2 - s_1 = 0,28 kJ/(kg·K) pada T_0 = 300 K. Maka X_dest = 300*0,28 = 84 kJ/kg, sehingga eta_ex,t = 720/(720 + 84) = 89,6% (4,6 poin lebih tinggi dari eta_s,t!). Latihan: buktikan mengapa selisih eta_ex - eta_s membesar saat temperatur kerja turbin semakin jauh di atas T_0.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi aliran adiabatik tunak tanpa rugi energi kinetik/potensial yang signifikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis mendalam turbin (Bab 9) dan kompresor (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap efisiensi isentropik dan efisiensi eksergi bernilai sama persis pada mesin fluida kompresibel.</p>

  </details>

  <details>
  <summary><h3>D. Indikator Tambahan: Rasio Destruksi (y_D), Rasio Destruksi Relatif (y*_D), dan Potensi Perbaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan indikator diagnostik tingkat sistem untuk memeringkat komponen mana yang paling memboroskan eksergi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rasio destruksi y_D,k = X_dot_D,k / X_dot_F,tot terhadap total bahan bakar pabrik.</li>
    <li>Definisi rasio destruksi relatif y*_D,k = X_dot_D,k / X_dot_D,tot terhadap total destruksi pabrik.</li>
    <li>Konsep potensi perbaikan eksergi (Van Gool) IP_k = (1 - eta_ex,k) * X_dot_D,k.</li>
    <li>Mengapa komponen dengan y*_D terbesar belum tentu paling mudah atau paling murah diperbaiki.</li>
    <li>Perbedaan destruksi eksergi yang dapat dihindari (avoidable) vs tak terhindarkan (unavoidable) secara konseptual.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio destruksi y_D,k; rasio relatif y*_D,k; potensi perbaikan IP_k (kW) (Bejan et al., 1996; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeringkatan: (1) hitung X_dot_D,k untuk setiap komponen k; (2) bagi dengan X_dot_F,tot untuk memperoleh y_D,k; (3) hitung IP_k = (1 - eta_ex,k)*X_dot_D,k; (4) urutkan komponen dari yang terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suatu plant kecil (X_dot_F,tot = 1.000 kW), boiler memiliki X_dot_D = 400 kW (eta_ex = 50%), turbin X_dot_D = 80 kW (eta_ex = 85%), dan pompa X_dot_D = 15 kW (eta_ex = 70%). Maka IP_boiler = (1-0,50)*400 = 200 kW, IP_turbin = (1-0,85)*80 = 12 kW, dan IP_pompa = (1-0,70)*15 = 4,5 kW. Latihan: hitung y_D dan y*_D untuk ketiga komponen tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Penguraian kuantitatif lanjutan avoidable/endogenous exergy destruction berada di luar cakupan pengantar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat seleksi prioritas untuk neraca pabrik Bab 14 dan audit terpadu Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memfokuskan perbaikan hanya pada komponen dengan eta_ex terendah (misal pompa kecil) padahal destruksi absolut terbesar berada pada boiler.</p>

  </details>

  <details>
  <summary><h3>E. Efisiensi Eksergi pada Perangkat Beroperasi pada Temperatur di Bawah T_0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani kasus khusus perangkat kriogenik dan evaporator pendingin di mana arah transfer kalor dan tanda suku entalpi berbalik terhadap lingkungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pada sistem sub-lingkungan (T < T_0), penghilangan kalor dari ruang dingin justru menaikkan eksergi.</li>
    <li>Rumus efisiensi eksergi untuk penukar kalor dingin (refrigeration/cryogenic heat exchanger).</li>
    <li>Penggunaan X_dot_P = Q_dot_L * (T_0/T_L - 1) pada koil evaporator.</li>
    <li>Sensitivitas tinggi eta_ex sub-lingkungan terhadap kenaikan temperatur ambien.</li>
    <li>Uji konsistensi nilai eta_ex tetap di antara 0 dan 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban pendinginan Q_dot_L (kW); temperatur ruang dingin T_L < T_0 (K); efisiensi eksergi sub-lingkungan eta_ex (Kotas, 2013; Bejan, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada evaporator (T_L < T_0): eksergi produk adalah eksergi dingin yang diserap ruang Q_dot_L*(T_0/T_L - 1), sedangkan eksergi bahan bakar adalah penurunan eksergi refrigeran m_dot*(psi_in - psi_out). Hitung eta_ex = X_dot_P / X_dot_F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaporator memindahkan kalor Q_dot_L = 10 kW dari ruang bersuhu T_L = 263 K (-10 °C) di lingkungan T_0 = 300 K sementara eksergi refrigeran turun sebesar 1,90 kW. Nilai eksergi dingin yang diterima ruang X_dot_P = 10*(300/263 - 1) = 1,407 kW, sehingga eta_ex = 1,407/1,90 = 74,1% dan destruksi internal X_dot_dest = 0,493 kW. Latihan: hitung ulang jika temperatur ruang diturunkan menjadi 253 K (-20 °C) pada beban kalor yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada prinsip termodinamika perangkat sub-lingkungan; analisis udara lembap lengkap ada di Bab 15 (Kotas, 2013).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan memastikan seluruh perangkat dingin dan panas siap dianalisis pada Bab 9–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis (1 - T_0/T_L) untuk beban dingin sehingga menghasilkan efisiensi eksergi negatif yang keliru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Analisis Eksergi pada Turbin Uap dan Turbin Gas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan neraca eksergi dan efisiensi rasional pada turbin uap (kondensasi, ekstraksi) dan turbin gas, termasuk dampak kebocoran uap, penurunan tekanan nozzle, dan kehilangan kalor selubung.</p>

  <details>
  <summary><h3>A. Neraca Eksergi Turbin Uap Adiabatik dan Non-Adiabatik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun neraca eksergi lengkap turbin uap satu tingkat dan memisahkan destruksi internal ekspansi dari rugi kalor casing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan laju neraca: W_dot_t = m_dot*(psi_1 - psi_2) - X_dot_Q - X_dot_dest.</li>
    <li>Peran kondisi keluar turbin di daerah uap basah (kualitas uap x_2) terhadap entropi s_2 dan psi_2.</li>
    <li>Dampak kebocoran kelenjar poros (gland seal leakage) pada massa efektif ekspansi.</li>
    <li>Perhitungan faktor kualitas keluaran daya vs daya reversibel.</li>
    <li>Rentang nilai eta_ex tipikal turbin uap industri besar (80%–92%).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya poros turbin W_dot_t (kW); kualitas uap x_2; laju aliran massa m_dot (kg/s); entalpi h_1, h_2 (kJ/kg); entropi s_1, s_2 (kJ/kg·K) (Çengel et al., 2019; Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tentukan (h_1, s_1) dari tabel uap superheat; (2) tentukan (h_2, s_2) dari kondisi aktual (T_2 atau x_2); (3) hitung W_dot_t = m_dot*(h_1 - h_2) - Q_dot_loss; (4) hitung X_dot_dest = m_dot*T_0*(s_2 - s_1) + Q_dot_loss*(T_0/T_b) dan eta_ex = W_dot_t / [m_dot*(psi_1 - psi_2)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Turbin uap adiabatik menerima m_dot = 20 kg/s uap pada h_1 = 3.400 kJ/kg, s_1 = 6,75 kJ/(kg·K) dan melepas uap pada h_2 = 2.450 kJ/kg, s_2 = 7,15 kJ/(kg·K) dengan T_0 = 298,15 K. Daya keluar W_dot_t = 20*(3.400 - 2.450) = 19.000 kW. Laju destruksi X_dot_dest = 20*298,15*(7,15 - 6,75) = 2.385,2 kW. Penurunan eksergi uap X_dot_F = 19.000 + 2.385,2 = 21.385,2 kW, sehingga eta_ex = 19.000/21.385,2 = 88,8%. Latihan: hitung ulang jika turbin melepas rugi panas 300 kW melalui selubung pada T_b = 420 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan geometri sudu turbin atau getaran mekanis poros.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan formulasi Bab 8.B dan 8.C pada mesin ekspansi uap menuju kasus multi-tingkat dan ekstraksi di Subbab 9.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kehilangan kalor casing Q_dot_loss pada turbin kecil yang tidak terinsulasi penuh sehingga menggelembungkan nilai S_dot_gen internal.</p>

  </details>

  <details>
  <summary><h3>B. Turbin Uap Multi-Tahap, Pemanasan Ulang (Reheat), dan Ekstraksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi aliran eksergi pada turbin dengan percabangan ekstraksi uap untuk pemanas air umpan dan tahap reheat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan neraca eksergi volume atur dengan satu masukan dan banyak keluaran (ekstraksi y_i).</li>
    <li>Pengaruh rasio fraksi ekstraksi terhadap produksi kerja bersih dan penurunan eksergi tiap tahap (HP, IP, LP).</li>
    <li>Posisi kerugian tertinggi pada tahap LP akibat kadar uap basah dan kecepatan buang tinggi.</li>
    <li>Cara menentukan eta_ex agregat turbin vs eta_ex tiap blok tekanan.</li>
    <li>Keterkaitan dengan efisiensi siklus Rankine regeneratif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi massa ekstraksi y_i = m_dot_i/m_dot_1; daya blok HP/IP/LP (kW); kecepatan buang uap LP V_2 (m/s) (Moran et al., 2018; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X_dot_F = m_dot_1*psi_1 - sum(m_dot_i*psi_i) - m_dot_akhir*psi_akhir; W_dot_t = m_dot_1*h_1 - sum(m_dot_i*h_i) - m_dot_akhir*h_akhir (adiabatik); eta_ex = W_dot_t / X_dot_F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Turbin menerima 30 kg/s uap masuk (h_1 = 3.350, s_1 = 6,60), mengekstraksi 6 kg/s pada tahap tengah (h_e = 2.950, s_e = 6,70), dan melepas 24 kg/s ke kondensor (h_2 = 2.380, s_2 = 6,95) pada T_0 = 300 K. Daya W_dot_t = 30*3.350 - 6*2.950 - 24*2.380 = 25.680 kW. S_dot_gen = 6*6,70 + 24*6,95 - 30*6,60 = 9,0 kW/K, sehingga X_dot_dest = 300*9,0 = 2.700 kW dan eta_ex = 25.680/(25.680 + 2.700) = 90,5%. Latihan: hitung porsi S_dot_gen yang disumbangkan oleh aliran ekstraksi dibanding aliran ke kondensor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan kontrol bukaan katup governor ekstraksi pada beban parsial.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan analisis turbin tunggal Subbab 9.A ke neraca pembangkit daya terpadu Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung efisiensi turbin ekstraksi memakai selisih (psi_1 - psi_2) dikalikan seluruh massa masuk tanpa memotong fraksi ekstraksi.</p>

  </details>

  <details>
  <summary><h3>C. Analisis Eksergi Turbin Gas pada Siklus Terbuka dan Tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kinerja eksergi turbin gas bersuhu tinggi menggunakan model gas ideal dan mengaitkannya dengan temperatur masuk turbin (TIT).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan tabel gas ideal atau c_p rata-rata untuk udara dan gas buang.</li>
    <li>Rumus S_dot_gen = m_dot*[c_p*ln(T_2/T_1) - R*ln(P_2/P_1)] pada turbin gas.</li>
    <li>Peran pendinginan sudu turbin (film cooling) sebagai sumber destruksi eksergi pencampuran tambahan.</li>
    <li>Perbandingan potensi kerja gas buang turbin gas (masih tinggi, >500 °C) dengan uap keluar turbin kondensasi.</li>
    <li>Keterkaitan langsung dengan potensi HRSG pada siklus gabungan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur masuk turbin T_1 (TIT, K); rasio tekanan ekspansi r_p = P_1/P_2; kalor spesifik gas buang c_p (kJ/kg·K); konstanta gas R (kJ/kg·K) (Çengel et al., 2019; Bejan, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>W_dot_t = m_dot*c_p*(T_1 - T_2); X_dot_dest = m_dot*T_0*[c_p*ln(T_2/T_1) - R*ln(P_2/P_1)]; eta_ex = W_dot_t / (W_dot_t + X_dot_dest).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Turbin gas mengekspansi m_dot = 40 kg/s gas (c_p = 1,15 kJ/kg·K, R = 0,287 kJ/kg·K) dari 1.400 K, 1.200 kPa ke 800 K, 105 kPa pada T_0 = 298,15 K. Daya poros W_dot_t = 40*1,15*(1.400 - 800) = 27.600 kW. Perubahan entropi s_2 - s_1 = 1,15*ln(800/1.400) - 0,287*ln(105/1.200) = -0,6435 + 0,6992 = +0,0556 kJ/(kg·K). X_dot_dest = 40*298,15*0,0556 = 663,2 kW; eta_ex = 27.600/(27.600 + 663,2) = 97,6%. Latihan: ulangi jika T_2 aktual naik menjadi 860 K akibat penurunan efisiensi sudu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan kimia pembakaran di ruang bakar atau desain airfoil pendinginan sudu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan turbin uap (Subbab 9.A) dan mendasari evaluasi gas buang di boiler/HRSG (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan c_p udara dingin 1,005 kJ/(kg·K) pada gas pembakaran 1.400 K sehingga salah memprediksi daya dan entropi.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh Kondisi Beban Parsial dan Kecepatan Buang terhadap Destruksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana operasi turbin di luar titik desain meningkatkan rugi insidensi sudut sudu, rugi gesekan, dan rugi energi kinetik keluar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola kenaikan rasio destruksi y_D saat laju aliran turun dari 100% ke 50% beban.</li>
    <li>Pengaruh rugi kecepatan keluar V_2^2/2 (leaving loss) pada tahap akhir turbin uap.</li>
    <li>Efek pencekikan katup pengatur (governing throttle valve) di hulu turbin pada beban parsial.</li>
    <li>Perbedaan destruksi akibat sliding pressure operation vs throttle control.</li>
    <li>Interpretasi praktis untuk operator pembangkit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi beban operasi; kecepatan buang keluar V_2 (m/s); penurunan tekanan katup kontrol Delta P_th (kPa) (Dincer &amp; Rosen, 2021; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi dengan membandingkan X_dot_dest pada kondisi beban nominal dan parsial (m_dot, T, P dari kurva performa), sambil menyertakan suku (V_2^2 - V_1^2)/2000 pada neraca psi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika uap buang turbin LP (m_dot = 25 kg/s) memiliki kecepatan V_2 = 220 m/s, rugi energi kinetik meninggalkan tahap akhir adalah 25*(220^2/2000) = 605 kW eksergi mekanis murni yang segera berubah menjadi panas tak berguna di kondensor. Latihan: hitung pengurangan rugi eksergi jika perluasan area buang menurunkan V_2 menjadi 160 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model CFD aerodinamika sudu pada sudut serang off-design.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori energi kinetik Bab 4.B dan kerugian pencekikan Bab 12 ke operasi nyata turbin.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kehilangan kecepatan buang turbin uap LP saat menghitung potensi kerja bersih maksimum.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perbandingan Diagnostik Turbin Uap vs Turbin Gas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan karakteristik eksergi antara turbin uap dan turbin gas sebagai panduan audit lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan tingkat temperatur kerja dan sensitivitas terhadap T_0.</li>
    <li>Porsi destruksi internal (relatif kecil, 5%–15%) dibanding komponen pembakaran/boiler.</li>
    <li>Parameter ukur minimum yang dibutuhkan untuk audit eksergi turbin (T, P, m_dot, daya generator).</li>
    <li>Pengaruh efisiensi generator listrik dan rugi bantalan mekanis.</li>
    <li>Kriteria kapan turbin layak direhabilitasi (overhaul sudu atau segel).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi mekanis eta_m; efisiensi generator eta_gen; rasio destruksi y_D (Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan daya listrik neto W_dot_el = eta_m * eta_gen * W_dot_t terhadap X_dot_F fluida kerja untuk memisahkan destruksi termodinamika fluida dari rugi elektromekanis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika turbin uap internal menghasilkan W_dot_t = 20.000 kW (eta_ex = 89%) dengan eta_m = 0,985 dan eta_gen = 0,975, daya listrik terminal adalah 19.207,5 kW (rugi mekanis+listrik 792,5 kW), menurunkan eta_ex terminal menjadi 85,5%. Latihan: tentukan batas pengukuran akurasi sensor temperatur ±2 K terhadap ketidakpastian nilai eta_ex.</p>

  <h4>Batas Cakupan</h4>
  <p>Berbatas pada kerangka audit termomekanis; jadwal perawatan berbasis getaran berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan menyiapkan transisi ke mesin penyerap kerja (kompresor dan pompa) pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan turbin rusak secara termodinamika padahal penurunan daya berasal dari generator atau kebocoran katup pintas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Analisis Eksergi pada Kompresor, Pompa, dan Penggerak Fluida</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah aliran eksergi pada mesin yang mengonsumsi kerja poros untuk menaikkan tekanan fluida (kompresor gas, pompa cair, kipas/blower), termasuk manfaat pendinginan antar-tahap (intercooling).</p>

  <details>
  <summary><h3>A. Neraca Eksergi Kompresor Gas Adiabatik dan Berpendingin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung eksergi produk, daya minimum reversibel, destruksi eksergi, dan efisiensi rasional kompresor udara serta gas industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan neraca: W_dot_c = m_dot*(psi_2 - psi_1) + X_dot_Q,out + X_dot_dest.</li>
    <li>Mengapa daya kompresi nyata selalu lebih besar dari kerja reversibel: W_dot_c = W_dot_rev + X_dot_dest.</li>
    <li>Pengaruh temperatur masuk T_1 yang tinggi terhadap lonjakan kebutuhan daya kompresi.</li>
    <li>Peran pelepasan panas selubung (jacket cooling) dalam menurunkan temperatur akhir dan kerja poros.</li>
    <li>Rentang tipikal eta_ex kompresor sentrifugal vs torak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya poros masuk kompresor W_dot_c (kW); rasio tekanan r_p = P_2/P_1; temperatur keluar T_2 (K); laju pendinginan Q_dot_out (kW) (Çengel et al., 2019; Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X_dot_F = W_dot_c; X_dot_P = m_dot*(psi_2 - psi_1); X_dot_dest = W_dot_c - X_dot_P - Q_dot_out*(1 - T_0/T_b) (pada pendinginan eksternal). Untuk adiabatik, X_dot_dest = m_dot*T_0*(s_2 - s_1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kompresor udara adiabatik memampatkan m_dot = 0,5 kg/s udara (c_p = 1,005, R = 0,287 kJ/kg·K) dari 100 kPa, 300 K ke 600 kPa, 540 K pada T_0 = 300 K. Daya masuk W_dot_c = 0,5*1,005*(540 - 300) = 120,6 kW. Kenaikan entropi s_2 - s_1 = 1,005*ln(540/300) - 0,287*ln(600/100) = 0,5907 - 0,5142 = 0,0765 kJ/(kg·K). X_dot_dest = 0,5*300*0,0765 = 11,48 kW; eta_ex = (120,6 - 11,48)/120,6 = 90,5%. Latihan: hitung kenaikan W_dot_c dan X_dot_dest jika T_1 naik menjadi 315 K pada rasio tekanan sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan mekanisme katup buluh atau pelumasan kompresor sekrup.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi lawan langsung analisis turbin gas Bab 9.C dan dasar kompresi bertahap di Subbab 10.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku R*ln(P_2/P_1) saat menghitung perubahan entropi kompresor, yang akan memberi nilai s_2 - s_1 terlalu besar.</p>

  </details>

  <details>
  <summary><h3>B. Kompresi Multi-Tahap dengan Pendinginan Antar-Tahap (Intercooling)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi bagaimana intercooling memangkas daya poros kompresor sambil memperhitungkan destruksi eksergi pada penukar kalor antar-tahap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio tekanan optimal P_int = sqrt(P_1 * P_2) untuk kompresi dua tahap isotermal.</li>
    <li>Penghematan daya poros dibandingkan kompresi satu tahap adiabatik.</li>
    <li>Peningkatan eksergi yang hilang di intercooler sebagai harga untuk mengurangi daya kompresor.</li>
    <li>Perbandingan X_dot_dest sistem total (kompresor 1 + intercooler + kompresor 2) vs satu tahap.</li>
    <li>Kapan panas buang intercooler layak dipulihkan (heat recovery).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan antar-tahap P_int (kPa); laju kalor intercooler Q_dot_ic (kW); efisiensi eksergi rangkaian kompresi eta_ex,sys (Bejan, 2016; Çengel et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung W_dot_c1, W_dot_c2, X_dot_dest tiap kompresor, serta X_dot_dest,ic = m_dot*(psi_out_c1 - psi_in_c2) jika panas dibuang ke lingkungan. Bandingkan total daya dan eta_ex sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kompresi udara 100 kPa ke 900 kPa (T_1 = 300 K), dua tahap ideal dengan intercooling sempurna ke 300 K menggunakan P_int = sqrt(100*900) = 300 kPa. Kerja isentropik spesifik dua tahap = 2 * 1,005 * 300 * (3^0,2857 - 1) = 222,4 kJ/kg, dibanding satu tahap = 1,005 * 300 * (9^0,2857 - 1) = 263,4 kJ/kg (hemat 41,0 kJ/kg atau 15,6%). Latihan: hitung destruksi eksergi intercooler per kg udara bila gas keluar tahap 1 bersuhu 410,6 K didinginkan kembali ke 300 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengendapan kondensat uap air di dalam intercooler pada kelembapan tropis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kompresor Subbab 10.A dengan penukar kalor Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan penghematan daya poros tanpa memperhitungkan destruksi eksergi dan rugi tekanan pada unit intercooler.</p>

  </details>

  <details>
  <summary><h3>C. Analisis Eksergi Pompa Cairan dan Pengaruh Kavitasi/Gesekan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan neraca eksergi aliran inkompresibel pada pompa air umpan boiler dan pompa distribusi industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk kerja ideal pompa w_p,rev = v*(P_2 - P_1) untuk cairan inkompresibel.</li>
    <li>Hubungan daya masuk aktual dengan efisiensi hidrolik dan kenaikan temperatur cairan akibat gesekan.</li>
    <li>Mengapa kenaikan suhu cairan di dalam pompa hanya beberapa persepuluh Kelvin namun menandakan destruksi eksergi penuh.</li>
    <li>Pengaruh efisiensi penggerak listrik (motor dan VFD) terhadap efisiensi eksergi wire-to-water.</li>
    <li>Skala destruksi pompa dibanding turbin dan boiler pada pembangkit daya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya pompa W_dot_p (kW); beda tekanan Delta P = P_2 - P_1 (kPa); volume spesifik v (m^3/kg); laju aliran volumetrik V_dot (m^3/s) (Moran et al., 2018; Çengel et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X_dot_P = V_dot * (P_2 - P_1) (pada kondisi suhu nyaris tetap di T ≈ T_0); X_dot_F = W_dot_p; X_dot_dest ≈ W_dot_p - V_dot*(P_2 - P_1) jika cairan berada pada T ≈ T_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pompa air umpan mengalirkan m_dot = 25 kg/s air (v = 0,001003 m^3/kg) dari 100 kPa ke 8.100 kPa (Delta P = 8.000 kPa) dengan efisiensi isentropik 78%. Daya ideal = 25*0,001003*8.000 = 200,6 kW; daya poros aktual W_dot_p = 200,6/0,78 = 257,2 kW. Pada T ≈ T_0, destruksi eksergi X_dot_dest ≈ 257,2 - 200,6 = 56,6 kW. Latihan: hitung kenaikan temperatur air akibat 56,6 kW daya gesekan tersebut (c = 4,18 kJ/kg·K).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan kurva NPSH dan mekanisme korosi kavitasi impeler.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum mesin fluida Bab 10 sebelum beralih ke kipas/blower di Subbab 10.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus gas ideal k/(k-1)*R*T untuk pompa cairan, yang menghasilkan kesalahan sangat besar.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Eksergi Kipas (Fan) dan Blower Tekanan Rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kinerja eksergi kipas ventilasi dan blower udara pembakaran dengan pendekatan perubahan densitas kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas rasio tekanan kipas vs blower vs kompresor (kenaikan tekanan < 10% untuk kipas).</li>
    <li>Persamaan daya aerodinamik V_dot*Delta P_tot dan koreksi kenaikan temperatur adiabatik.</li>
    <li>Signifikansi kerugian damper (throttling) dibanding penggunaan Variable Frequency Drive (VFD).</li>
    <li>Keterkaitan laju aliran udara berlebih (excess air) dengan konsumsi daya kipas boiler.</li>
    <li>Nilai tipikal eta_ex sistem kipas dengan kendali damper vs VFD.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan tekanan total Delta P_tot (Pa atau kPa); laju aliran udara V_dot (m^3/s); daya listrik motor kipas W_dot_el (kW) (ASHRAE, 2021; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X_dot_P ≈ V_dot * Delta P_tot (dengan Delta P_tot dalam kPa dan V_dot dalam m^3/s -> kW); X_dot_dest = W_dot_el - X_dot_P (batas kontrol mencakup motor dan penggerak).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kipas suplai AHU mengalirkan V_dot = 8 m^3/s udara melewati kenaikan tekanan 1,2 kPa sambil menyerap daya listrik W_dot_el = 16 kW. Daya eksergi aliran udara X_dot_P = 8*1,2 = 9,6 kW, sehingga destruksi total (motor + kipas) = 6,4 kW dan eta_ex = 9,6/16 = 60,0%. Latihan: jika damper ditutup sehingga aliran turun ke 4 m^3/s namun daya hanya turun ke 13 kW (Delta P naik ke 1,5 kPa), hitung penurunan eta_ex sistem.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada aliran udara tekanan rendah tanpa efek kompresibilitas tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis konsumsi daya bantu pada boiler (Bab 13) dan sistem AHU (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai efisiensi kipas hanya dari kurva pabrik pada titik desain tanpa memperhitungkan rugi damper pada operasi harian.</p>

  </details>

  <details>
  <summary><h3>E. Audit Efisiensi Sistem Udara Bertekanan: Dari Kompresor hingga Kebocoran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan kejatuhan eksergi berantai dari listrik panel hingga udara bertekanan di titik guna, menyoroti betapa mahalnya kebocoran udara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai efisiensi: motor listrik (92%), kompresor (75%), pengering &amp; filter (rugi Delta P), perpipaan, kebocoran.</li>
    <li>Mengapa sistem udara bertekanan sering memiliki eta_ex ujung-ke-ujung di bawah 15%.</li>
    <li>Pengkuantifikasian destruksi eksergi kebocoran lubang kecil secara kontinu.</li>
    <li>Dampak penurunan tekanan kerja dari 7 bar ke 6 bar terhadap penghematan daya kompresor.</li>
    <li>Prioritas perbaikan kebocoran sebelum membeli kompresor baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan suplai P_s (kPa); laju kebocoran V_dot_leak (m^3/s); efisiensi eksergi rantai penuh eta_ex,total (Dincer &amp; Rosen, 2021; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan efisiensi eksergi tiap sub-unit berurutan untuk memperoleh eta_ex,total. Nilai setiap aliran kebocoran langsung sebagai rugi eksergi penuh X_dot_L = m_dot_leak * psi_suplai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kompresor berdaya 100 kW memasok udara 700 kPa (T_0 = 300 K) dengan kebocoran 20% dari aliran. Artinya sekitar 20 kW listrik murni terbuang kontinu ke atmosfer (sekitar 175.200 kWh per tahun untuk operasi 8.760 jam!). Latihan: hitung penghematan persen daya isentropik kompresor udara jika tekanan operasi diturunkan dari 800 kPa ke 700 kPa (P_1 = 100 kPa, k = 1,4).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengevaluasi sisi pembangkitan dan distribusi dasar; pemilihan alat pneumatik spesifik berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan menghubungkan konsep kehilangan energi sistem ke penukar kalor pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kebocoran udara hanya menyebabkan suara bising kecil tanpa menyadari bahwa udara bertekanan membawa energi mekanis berbiaya listrik penuh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Analisis Eksergi pada Penukar Kalor dan Pencampuran Fluida</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah destruksi eksergi dan efisiensi rasional pada penukar kalor tanpa pencampuran (shell-and-tube, aliran berlawanan vs searah) serta ruang pencampuran kontak langsung.</p>

  <details>
  <summary><h3>A. Neraca Eksergi Penukar Kalor Adiabatik dan Efisiensi Rasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan neraca eksergi dan efisiensi Hukum Kedua untuk penukar kalor dengan dua aliran terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan neraca: m_dot_h*(psi_h1 - psi_h2) - m_dot_c*(psi_c2 - psi_c1) - X_dot_dest = 0.</li>
    <li>Pengelompokan bahan bakar X_dot_F = aliran panas melepas eksergi; produk X_dot_P = aliran dingin menerima eksergi.</li>
    <li>Hubungan dengan beda temperatur logaritmik rata-rata (LMTD) dan efektivitas termal epsilon.</li>
    <li>Mengapa penukar kalor adiabatik ber-efisiensi energi 100% tetap memiliki destruksi eksergi tinggi.</li>
    <li>Penguraian X_dot_dest menjadi komponen termal (Delta T) dan komponen gesekan (Delta P).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju kapasitas panas C_dot = m_dot*c_p (kW/K); efektivitas termal epsilon; LMTD (K); laju destruksi X_dot_dest (kW) (Bejan, 2016; Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung perubahan entropi masing-masing aliran: S_dot_gen = m_dot_h*(s_h2 - s_h1) + m_dot_c*(s_c2 - s_c1); X_dot_dest = T_0*S_dot_gen; eta_ex = [m_dot_c*(psi_c2 - psi_c1)] / [m_dot_h*(psi_h1 - psi_h2)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air panas (m_dot_h = 2 kg/s, c = 4,18 kJ/kg·K) didinginkan dari 380 K ke 340 K untuk memanaskan air dingin (m_dot_c = 2 kg/s) dari 300 K ke 340 K pada T_0 = 300 K (abaikan Delta P). X_dot_F = 2*4,18*[(380-340) - 300*ln(380/340)] = 55,45 kW; X_dot_P = 2*4,18*[(340-300) - 300*ln(340/300)] = 20,49 kW; maka X_dot_dest = 34,96 kW dan eta_ex = 20,49/55,45 = 37,0%. Latihan: hitung X_dot_dest melalui S_dot_gen*T_0 untuk verifikasi silang.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup penukar kalor stasioner tanpa perubahan fasa; evaporasi dan kondensasi disinggung pada Subbab 11.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan definisi rasional Bab 8.B dan Gouy–Stodola Bab 6.B pada aplikasi industri nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung efisiensi eksergi penukar kalor sebagai total eksergi keluar dibagi total eksergi masuk sehingga menghasilkan nilai semu di atas 90%.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan Aliran Berlawanan (Counter-Flow) vs Searah (Parallel-Flow)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan keunggulan termodinamika penukar kalor aliran berlawanan dalam menjaga profil beda temperatur yang merata dan menekan destruksi eksergi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi temperatur aksial T_h(x) dan T_c(x) pada counter-flow vs parallel-flow.</li>
    <li>Mengapa parallel-flow mengalami destruksi eksergi besar di sisi masuk akibat lonjakan Delta T lokal.</li>
    <li>Kemampuan counter-flow membuat temperatur keluar dingin melampaui temperatur keluar panas (temperature cross).</li>
    <li>Pengaruh rasio kapasitas panas C_r = C_min / C_max terhadap profil destruksi.</li>
    <li>Kondisi ideal C_r = 1 pada counter-flow yang menghasilkan beda temperatur konstan sepanjang pipa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kapasitas panas C_r = C_min/C_max; beda temperatur ujung panas dan dingin Delta T_1, Delta T_2 (K) (Bejan, 2016; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kapasitas panas dan beban kalor Q_dot yang sama, bandingkan (T_h,out, T_c,out) dan hitung S_dot_gen masing-masing konfigurasi untuk membuktikan selisih X_dot_dest.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua aliran berkapasitas sama C_dot = 10 kW/K (T_h,in = 400 K, T_c,in = 300 K, T_0 = 300 K) menukar kalor Q_dot = 450 kW. Counter-flow menghasilkan T_h,out = 355 K, T_c,out = 345 K (Delta T konstan = 55 K). Parallel-flow menghasilkan T_h,out = 355 K dan T_c,out = 345 K hanya karena C_r = 1, tetapi untuk Q_dot = 600 kW parallel-flow mustahil secara fisis (batas maksimum 500 kW), sedangkan counter-flow masih mudah mencapai T_h,out = 340 K, T_c,out = 360 K. Latihan: hitung X_dot_dest untuk counter-flow pada Q_dot = 600 kW dan Q_dot = 800 kW.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada model 1D ideal dengan koefisien perpindahan panas keseluruhan U konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas pilihan konfigurasi geometris pada Subbab 11.A sebelum menganalisis perubahan fasa di Subbab 11.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih penukar kalor parallel-flow untuk pemulihan panas suhu tinggi padahal batas keluar dinginnya terkunci di bawah suhu keluar panas.</p>

  </details>

  <details>
  <summary><h3>C. Penukar Kalor Perubahan Fasa: Kondensor dan Evaporator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi profil eksergi pada alat dengan temperatur satu sisi konstan (mendidih atau mengembun) dan implikasi pinch point.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk kurva T–Q saat fluida panas mengembun pada T_sat konstan sambil memanaskan cairan.</li>
    <li>Mengapa kondensor pembangkit daya menghancurkan eksergi jika air pendingin masuk jauh di bawah T_sat.</li>
    <li>Keterbatasan efektivitas ketika temperatur satu sisi datar.</li>
    <li>Analisis pemulihan panas laten uap buang tekanan rendah.</li>
    <li>Dampak fouling (kerak) terhadap kenaikan Delta T dan destruksi eksergi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur jenuh T_sat (K); beda temperatur pinch point Delta T_pp (K); faktor pengotoran R_f (m^2·K/W) (Kotas, 2013; Bejan, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>S_dot_gen = m_dot_uap*(s_keluar - s_masuk) + m_dot_cw*c_cw*ln(T_cw,out/T_cw,in); X_dot_dest = T_0*S_dot_gen. Pantau nilai Delta T_pp pada titik mulai penguapan/pengembunan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kondensor uap mengembunkan m_dot_uap = 10 kg/s uap jenuh pada T_sat = 313,15 K (40 °C, h_fg = 2.406 kJ/kg) menggunakan air pendingin yang naik dari 298,15 K ke 308,15 K pada T_0 = 298,15 K. Kalor dilepas Q_dot = 24.060 kW; m_dot_cw = 24.060/(4,18*10) = 575,6 kg/s. Perubahan entropi uap = -24.060/313,15 = -76,83 kW/K; air pendingin = 575,6*4,18*ln(308,15/298,15) = +79,37 kW/K. S_dot_gen = +2,54 kW/K; X_dot_dest = 298,15*2,54 = 757,8 kW. Latihan: hitung ulang X_dot_dest jika kerak memaksa T_sat naik ke 318,15 K (45 °C).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi perpindahan panas dua fasa atau desain pipa sirip.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat analisis kondensor siklus Rankine (Bab 14) dan koil evaporator/kondensor HVAC (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kinerja kondensor hanya dari kestabilan laju perpindahan kalor Q_dot tanpa menyadari bahwa kenaikan T_sat 5 °C akibat fouling menaikkan destruksi eksergi secara drastis.</p>

  </details>

  <details>
  <summary><h3>D. Ruang Pencampuran Kontak Langsung dan Pemanas Air Umpan Terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi eksergi pemanas kontak langsung (OFWH) dengan penukar kalor permukaan (CFWH) pada siklus daya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan neraca massa, energi, dan entropi pada tiga aliran (uap ekstraksi, air umpan dingin, keluaran cair jenuh).</li>
    <li>Mengapa pencampuran kontak langsung tetap menguntungkan pada siklus Rankine meskipun menghasilkan destruksi lokal.</li>
    <li>Pengurangan beda temperatur antara air umpan dan uap untuk menekan destruksi pencampuran.</li>
    <li>Perbandingan ketiadaan hambatan dinding termal pada OFWH vs TTD pada CFWH.</li>
    <li>Implikasi keselamatan dan deaerasi gas terlarut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju massa uap ekstraksi m_dot_1, air dingin m_dot_2, campuran m_dot_3 (kg/s); Terminal Temperature Difference TTD (K) (Moran et al., 2018; Çengel et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan rasio aliran y = m_dot_1/m_dot_3 dari neraca energi: y = (h_3 - h_2)/(h_1 - h_2). Lalu hitung X_dot_dest = T_0*[m_dot_3*s_3 - m_dot_1*s_1 - m_dot_2*s_2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemanas air umpan terbuka beroperasi pada 600 kPa (h_3 = 670,4, s_3 = 1,931 kJ/kg·K). Uap masuk pada h_1 = 2.850, s_1 = 6,95 dan air dingin pada h_2 = 191,8, s_2 = 0,649 kJ/kg·K (T_0 = 298,15 K). Fraksi uap y = (670,4 - 191,8)/(2.850 - 191,8) = 0,1800. Per kg keluaran: s_gen = 1,931 - 0,18*6,95 - 0,82*0,649 = 0,1478 kJ/(kg·K), sehingga X_dest = 298,15*0,1478 = 44,07 kJ/kg. Latihan: hitung efisiensi eksergi rasional OFWH tersebut (X_P = air naik eksergi, X_F = uap turun eksergi).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada neraca termodinamika pencampuran; tidak mencakup perhitungan struktur tangki tekan deaerator.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep pencampuran Bab 6.D dan mendukung analisis regenerasi siklus daya Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap efisiensi termal 100% pada ruang pencampur terisolasi sebagai indikator bebas kerugian kualitas.</p>

  </details>

  <details>
  <summary><h3>E. Pertukaran Termal-Hidrolik: Menghitung Kontribusi Delta P pada Penukar Kalor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan destruksi termal (Delta T) dan destruksi hidrolik (Delta P) untuk mengevaluasi desain kompak dan fouling.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk S_dot_gen,total = S_dot_gen,T + S_dot_gen,P pada kedua sisi aliran.</li>
    <li>Penggunaan bilangan Bejan (Be) untuk menilai apakah desain terlalu 'tercekik' (hidrolik) atau terlalu 'kecil' (termal).</li>
    <li>Efek penyumbatan kerak (fouling) yang menaikkan baik Delta T maupun Delta P sekaligus.</li>
    <li>Strategi penentuan jadwal pembersihan penukar kalor berbasis laju kenaikan X_dot_dest.</li>
    <li>Daftar periksa diagnostik penukar kalor industri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Bejan Be = S_dot_gen,T / S_dot_gen,total; rugi tekanan sisi panas Delta P_h dan sisi dingin Delta P_c (kPa) (Bejan, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung X_dot_dest,total = T_0*S_dot_gen,total termasuk Delta P. Jika Be mendekati 1, prioritas perbaikan adalah memperluas luas perpindahan panas A; jika Be mendekati 0, prioritasnya memperbesar diameter hidraulik atau menurunkan kecepatan aliran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penukar kalor gas-gas memiliki S_dot_gen,T = 0,12 kW/K dan S_dot_gen,P = 0,04 kW/K pada kondisi bersih (Be = 0,75). Akibat fouling, hambatan gesek melonjak sehingga S_dot_gen,P = 0,16 kW/K sementara S_dot_gen,T = 0,18 kW/K (total naik dari 0,16 ke 0,34 kW/K, atau +54 kW destruksi eksergi pada T_0 = 300 K). Latihan: hitung bilangan Bejan baru dan jelaskan apakah penurunan tekanan kini menjadi faktor kritis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan laju kinetika fouling kimiawi atau pembersihan ultrasonik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan melengkapi perangkat termal utama sebelum perangkat kendali aliran Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memantau beda temperatur masuk-keluar penukar kalor tanpa mengukur Delta P di kedua sisi fluida.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Analisis Eksergi pada Katup Ekspansi, Difuser, dan Nosel</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas perangkat aliran tanpa kerja poros: katup ekspansi/cekik (throttling) yang murni mendisipasi eksergi, serta nosel dan difuser yang mengonversi antara entalpi dan energi kinetik.</p>

  <details>
  <summary><h3>A. Destruksi Eksergi pada Katup Ekspansi dan Proses Isentalpik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kehancuran eksergi pada katup pencekik (h_1 = h_2) untuk uap air, gas bertekanan tinggi, dan refrigeran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan W_dot = 0, Q_dot = 0, h_1 = h_2 pada katup cekik adiabatik.</li>
    <li>Rumus langsung X_dot_dest = m_dot*T_0*(s_2 - s_1) tanpa ada kerja berguna yang dihasilkan.</li>
    <li>Mengapa pencekikan uap superheat bertekanan tinggi sangat merugikan dibanding ekspansi melalui turbin mini.</li>
    <li>Pola kehilangan eksergi katup ekspansi dalam siklus refrigerasi kompresi uap.</li>
    <li>Konsep penggantian katup kontrol tekanan dengan expander atau ejectors.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Entalpi tetap h_1 = h_2 (kJ/kg); kenaikan entropi s_2 - s_1 (kJ/kg·K); daya yang hilang X_dot_dest (kW) (Çengel et al., 2019; Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X_dot_dest = m_dot * (psi_1 - psi_2) = m_dot * T_0 * (s_2 - s_1). Efisiensi rasional katup bernilai 0% karena tidak ada keluaran kerja berguna (komponen disipatif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gas nitrogen (dianggap gas ideal R = 0,2968 kJ/kg·K) m_dot = 1,5 kg/s dicekik dari P_1 = 1.000 kPa ke P_2 = 200 kPa pada temperatur tetap (h_1 = h_2) dengan T_0 = 298,15 K. Destruksi eksergi X_dot_dest = 1,5*0,2968*298,15*ln(1.000/200) = 213,63 kW. Latihan: hitung destruksi eksergi katup ekspansi refrigeran R-134a (m_dot = 0,08 kg/s) yang masuk pada h_1 = 100 kJ/kg, s_1 = 0,36 kJ/kg·K dan keluar pada s_2 = 0,40 kJ/kg·K (T_0 = 300 K).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan geometri dudukan katup atau kebisingan aerodinamika choking.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep ekspansi tak tertahan Bab 6.D dan mendukung analisis sistem refrigerasi Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan katup ekspansi bebas kerugian karena entalpi masuk sama dengan entalpi keluar (h_1 = h_2).</p>

  </details>

  <details>
  <summary><h3>B. Analisis Eksergi Nosel Subsonik dan Supersonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung efisiensi eksergi nosel yang mengonversi eksergi termal-tekanan fluida menjadi eksergi energi kinetik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi produk X_dot_P = m_dot*(V_2^2 - V_1^2)/2 dan bahan bakar X_dot_F = m_dot*(psi_1 - psi_2)_termal.</li>
    <li>Hubungan dengan efisiensi adiabatik nosel eta_N = (h_1 - h_2)/(h_1 - h_2s).</li>
    <li>Pengaruh gelombang kejut (normal shock) pada nosel supersonik terhadap lonjakan destruksi eksergi.</li>
    <li>Perbedaan destruksi akibat gesekan dinding batas dibanding shock wave.</li>
    <li>Aplikasi pada ejektor uap dan nosel turbin impuls.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan keluar nosel V_2 (m/s); efisiensi adiabatik nosel eta_N; laju destruksi eksergi X_dot_dest (kW) (Moran et al., 2018; Bejan, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X_dot_dest = m_dot*T_0*(s_2 - s_1) (adiabatik); eta_ex,N = [(V_2^2 - V_1^2)/2000] / [(h_1 - h_2) - T_0*(s_1 - s_2)]. Periksa satuan V^2/2000 (kJ/kg).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uap air m_dot = 2 kg/s masuk nosel adiabatik pada h_1 = 3.000 kJ/kg, s_1 = 6,50 kJ/(kg·K), V_1 ≈ 0 m/s dan keluar pada h_2 = 2.680 kJ/kg, s_2 = 6,58 kJ/(kg·K) pada T_0 = 300 K. Kecepatan keluar V_2 = sqrt(2.000*(3.000 - 2.680)) = 800 m/s; daya kinetik X_dot_P = 2*320 = 640 kW. X_dot_dest = 2*300*0,08 = 48 kW. Maka eta_ex,N = 640/(640 + 48) = 93,0%. Latihan: hitung penurunan eta_ex,N jika s_2 naik ke 6,66 kJ/(kg·K) pada h_2 tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan gas dinamis 2D/3D atau perancangan kontur nosel de Laval terperinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan peran energi kinetik Bab 4.B pada perangkat konversi tanpa poros.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku V_2^2/2000 saat menghitung psi_2 sehingga nosel tampak menghancurkan seluruh perubahan entalpi menjadi rugi.</p>

  </details>

  <details>
  <summary><h3>C. Analisis Eksergi Difuser dan Pemulihan Tekanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kinerja difuser dalam mengubah energi kinetik kecepatan tinggi kembali menjadi entalpi dan tekanan statis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi produk (kenaikan eksergi termomekanis aliran) dan bahan bakar (penurunan energi kinetik) pada difuser.</li>
    <li>Mengapa perlambatan fluida rentan terhadap separasi lapisan batas dan lonjakan pembangkitan entropi.</li>
    <li>Kaitan efisiensi eksergi difuser dengan koefisien pemulihan tekanan.</li>
    <li>Aplikasi pada saluran masuk mesin jet dan diffuser pompa sentrifugal/kompresor.</li>
    <li>Batas kondisi aliran tunak adiabatik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan masuk V_1 dan keluar V_2 (m/s); entalpi masuk h_1 dan keluar h_2 (kJ/kg); koefisien pemulihan tekanan C_p (Çengel et al., 2019; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X_dot_F = m_dot*(V_1^2 - V_2^2)/2000; X_dot_dest = m_dot*T_0*(s_2 - s_1); X_dot_P = X_dot_F - X_dot_dest; eta_ex,D = X_dot_P / X_dot_F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Udara m_dot = 15 kg/s masuk difuser adiabatik pada V_1 = 220 m/s, 80 kPa, 260 K dan keluar pada V_2 = 40 m/s dengan h_2 - h_1 = (220^2 - 40^2)/2000 = 23,4 kJ/kg (T_2 ≈ 283,3 K). Jika tekanan keluar aktual hanya 101 kPa, s_2 - s_1 = 1,005*ln(283,3/260) - 0,287*ln(101/80) = 0,0862 - 0,0669 = 0,0194 kJ/(kg·K). Pada T_0 = 298,15 K, X_dot_dest = 15*298,15*0,0194 = 86,8 kW dari X_dot_F = 15*23,4 = 351,0 kW, sehingga eta_ex,D = 75,4%. Latihan: hitung X_dot_dest jika tekanan keluar berhasil ditingkatkan menjadi 105 kPa.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan penampang seragam satu dimensi tanpa memodelkan sudut difusi dan stall.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pelengkap langsung nosel Subbab 12.B dalam rangkaian mesin termofluida.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan penurunan kecepatan dengan kehilangan eksergi tanpa memeriksa kenaikan entalpi dan tekanan statis aliran.</p>

  </details>

  <details>
  <summary><h3>D. Ejektor Uap dan Pemanfaatan Tekanan Lebih (Pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan analisis eksergi ejektor uap sebagai perangkat hibrida nosel–ruang campur–difuser tanpa komponen bergerak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran motif bertekanan tinggi menarik aliran hisap bertekanan rendah menuju tekanan buang antara.</li>
    <li>Penguraian sumber destruksi utama: ekspansi nosel, pencampuran kecepatan tinggi, dan shock difuser.</li>
    <li>Definisi efisiensi eksergi ejektor berbasis rasio eksergi aliran terkompresi terhadap eksergi aliran motif.</li>
    <li>Mengapa eta_ex ejektor rendah (biasanya 10%–30%) namun tetap disukai untuk memulihkan uap buang bertekanan rendah.</li>
    <li>Perbandingan singkat ejektor vs kompresor mekanis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju aliran motif m_dot_m dan hisap m_dot_s (kg/s); rasio entrainment ER = m_dot_s / m_dot_m (Bejan, 2016; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X_dot_F = m_dot_m*(psi_m - psi_d); X_dot_P = m_dot_s*(psi_d - psi_s); eta_ex,ej = X_dot_P / X_dot_F; X_dot_dest = X_dot_F - X_dot_P.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ejektor menerima 2 kg/s uap motif (psi_m = 950 kJ/kg) dan menghisap 1 kg/s uap buang (psi_s = 320 kJ/kg) untuk menghasilkan 3 kg/s uap keluaran menengah (psi_d = 490 kJ/kg). X_dot_F = 2*(950 - 490) = 920 kW; X_dot_P = 1*(490 - 320) = 170 kW; sehingga X_dot_dest = 750 kW dan eta_ex,ej = 170/920 = 18,5%. Latihan: jelaskan mengapa efisiensi tetap jauh lebih baik daripada membuang uap motif melalui katup cekik murni.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya analisis kotak hitam (black-box) termodinamika; tidak merancang dimensi throat dan mixing chamber.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan konsep nosel (12.B), difuser (12.C), dan pencampuran (11.D) dalam satu perangkat.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung efisiensi ejektor tanpa memisahkan aliran motif dan hisap sehingga mengaburkan tujuan utama perangkat.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Mengganti Pencekikan Industri dengan Pemulihan Kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kriteria teknis untuk mengganti katup penurun tekanan (PRV) berkapasitas besar dengan turbin back-pressure atau expander.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi titik PRV dengan laju aliran massa besar dan rasio tekanan tinggi.</li>
    <li>Estimasi potensi daya listrik yang bisa dipanen W_dot_est = eta_ex_t * m_dot * (psi_1 - psi_2).</li>
    <li>Pengaruh perubahan entalpi/temperatur uap keluar turbin terhadap kebutuhan proses hilir.</li>
    <li>Pertimbangan beban fluktuatif dan ketersediaan katup pintas (bypass) untuk keselamatan.</li>
    <li>Tahap penyaringan awal sebelum studi kelayakan ekonomi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Potensi daya pulih W_dot_est (kW); jam operasi tahunan t_op (jam/tahun); rasio tekanan PRV (Dincer &amp; Rosen, 2021; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyaringan: (1) hitung X_dot_dest pada PRV aktif; (2) kalikan dengan efisiensi rasional turbin mini (~0,65–0,75) untuk mengestimasi daya listrik bersih; (3) periksa apakah kualitas/temperatur uap keluaran masih mencukupi kebutuhan proses.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu pabrik tekstil mencekik 5 kg/s uap jenuh dari 1.200 kPa ke 300 kPa sepanjang 7.000 jam/tahun melalui PRV, menghasilkan destruksi sekitar 1.150 kW (setelah h_1 = h_2 = 2.783 kJ/kg). Dengan memasang turbin back-pressure efisiensi 70%, potensi listrik terpanen sekitar 805 kW (5,635 juta kWh/tahun). Latihan: sebutkan dua alasan non-termodinamika mengapa bypass PRV tetap harus dipasang paralel bersama turbin.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan NPV/IRR terperinci; fokus pada potensi pemulihan eksergi teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok perangkat individu (Bab 9–12) dan membuka analisis sistem pembakaran boiler pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang turbin back-pressure tanpa memastikan pengguna uap hilir mampu menerima entalpi uap keluaran yang lebih rendah dari kondisi PRV.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Analisis Eksergi pada Boiler dan Ketel Uap Industri</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mengapa boiler sering memiliki efisiensi energi 85%–92% tetapi efisiensi eksergi hanya 30%–45%, memisahkan destruksi pembakaran dari perpindahan panas beda suhu, dan mengevaluasi peran economizer serta pemanas udara.</p>

  <details>
  <summary><h3>A. Neraca Eksergi Boiler: Paradoks Efisiensi Energi Tinggi vs Eksergi Rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun neraca eksergi keseluruhan boiler industri dan menjelaskan selisih tajam antara eta_I dan eta_ex.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan X_dot_F = m_dot_bb * e_bb (pendekatan rasio phi_f * LHV); X_dot_P = m_dot_uap * (psi_uap - psi_air_umpan).</li>
    <li>Mengapa boiler air panas 80 °C memiliki eta_ex jauh lebih rendah dibanding boiler uap superheat 540 °C.</li>
    <li>Pengelompokan sumber kerugian utama: ireversibilitas pembakaran, beda suhu api-ke-uap, gas buang cerobong, dan radiasi dinding.</li>
    <li>Perbandingan angka eta_I (~88%) vs eta_ex (~35%–42%) pada boiler uap proses.</li>
    <li>Kesesuaian dengan kerangka uji kinerja ASME PTC 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju eksergi bahan bakar X_dot_F (kW); faktor kualitas bahan bakar phi_f; laju eksergi produk uap X_dot_P (kW); rasio destruksi y_D (ASME PTC 4, 2013; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung X_dot_F = m_dot_bb * phi_f * LHV (phi_f ≈ 1,04 untuk gas alam, ≈ 1,06 untuk minyak/batu bara). Hitung X_dot_P = m_dot_uap*(psi_uap - psi_fw). Lalu eta_ex = X_dot_P / X_dot_F dan X_dot_dest + X_dot_loss = X_dot_F - X_dot_P.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Boiler gas alam membakar bahan bakar Q_dot_LHV = 10.000 kW (X_dot_F = 1,04*10.000 = 10.400 kW) menghasilkan m_dot_uap = 3,5 kg/s uap (h_uap = 2.800, s_uap = 6,60) dari air umpan (h_fw = 350, s_fw = 1,10 kJ/kg·K) pada T_0 = 298,15 K. Q_dot_uap = 3,5*(2.800-350) = 8.575 kW (eta_I = 85,8%). X_dot_P = 3,5*[(2.800-350) - 298,15*(6,60-1,10)] = 3,5*810,18 = 2.835,6 kW. Maka eta_ex = 2.835,6/10.400 = 27,3%! Latihan: hitung ulang X_dot_P dan eta_ex jika uap keluaran dinaikkan menjadi 500 °C, 8 MPa (h = 3.398, s = 6,72 kJ/kg·K).</p>

  <h4>Batas Cakupan</h4>
  <p>Eksergi bahan bakar diestimasi dengan rasio makro phi_f; reaksi kimia pembakaran terperinci berada di luar cakupan seri ini (milik Buku 69).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan dasar Bab 7.D dan Bab 8.B untuk menganalisis komponen destruksi terbesar dalam pabrik termal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan boiler uap proses 10 bar 'sudah sangat efisien' hanya karena efisiensi energi pembakarannya 88%.</p>

  </details>

  <details>
  <summary><h3>B. Pemisahan Destruksi Pembakaran dan Destruksi Perpindahan Kalor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan secara konseptual porsi eksergi yang hilang saat bahan bakar bereaksi di ruang bakar dari porsi yang hilang saat kalor menyeberang ke pipa air-uap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dominasi beda temperatur besar antara temperatur nyala api (~1.800 K) dan temperatur didih air (~450–600 K).</li>
    <li>Mengapa pembakaran adiabatik saja (tanpa penukar panas) biasanya menghancurkan 25%–30% eksergi bahan bakar.</li>
    <li>Kontribusi destruksi perpindahan panas di furnace, superheater, dan bank pipa konveksi.</li>
    <li>Peran pemanasan awal udara pembakaran (air preheater) dalam menaikkan T_nyala dan menekan destruksi.</li>
    <li>Batas material tabung boiler terhadap kenaikan temperatur uap maksimum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur nyala api adiabatik T_af (K); temperatur permukaan air/uap T_s (K); destruksi transfer kalor X_dot_dest,HT (kW) (Kotas, 2013; Bejan et al., 1996).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan terpisah: gunakan estimasi X_dot_dest,HT = Q_dot * T_0 * (T_gas,avg - T_uap,avg)/(T_gas,avg * T_uap,avg) untuk memisahkan porsi perpindahan panas dari porsi pembakaran ruang bakar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kalor Q_dot = 8.000 kW berpindah dari gas pembakaran rata-rata T_gas = 1.200 K ke air/uap pada T_uap = 480 K (T_0 = 300 K), destruksi eksergi perpindahan kalor mencapai 8.000*300*(1.200-480)/(1.200*480) = 3.000 kW. Artinya beda temperatur saja menghancurkan 37,5% dari energi kalor yang dipindahkan. Latihan: hitung pengurangan X_dot_dest,HT jika T_uap dinaikkan dari 480 K ke 580 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis pembakaran diperlakukan sebagai estimasi kotak hitam tanpa menurunkan kesetimbangan disosiasi kimia.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas temuan Subbab 13.A dan mengarahkan ke strategi pemulihan panas gas buang pada Subbab 13.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Berharap menaikkan efisiensi pembakaran mekanis saja dapat menghapus destruksi eksergi boiler tanpa menaikkan tekanan/temperatur uap.</p>

  </details>

  <details>
  <summary><h3>C. Dampak Economizer dan Air Preheater terhadap Rugi Eksergi Cerobong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi seberapa besar penurunan temperatur gas buang melalui economizer dan air preheater mengurangi rugi eksergi eksternal X_dot_L.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan temperatur gas buang T_fg dengan rugi eksergi X_dot_L = m_dot_fg*c_p*[(T_fg-T_0) - T_0*ln(T_fg/T_0)].</li>
    <li>Peningkatan temperatur air umpan oleh economizer untuk mengurangi destruksi perpindahan panas.</li>
    <li>Batas bawah temperatur gas buang untuk menghindari kondensasi asam sulfat (acid dew point).</li>
    <li>Trade-off antara penurunan X_dot_L cerobong dan tambahan daya kipas akibat Delta P kumparan.</li>
    <li>Perbandingan efektivitas penambahan economizer pada boiler bertekanan rendah vs tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur gas buang T_fg (K); titik embun asam T_adp (K); laju rugi eksergi cerobong X_dot_L (kW) (Dincer &amp; Rosen, 2021; ASME PTC 4, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung X_dot_L sebelum dan sesudah pemasangan economizer; kurangkan tambahan destruksi daya kipas (V_dot*Delta P) untuk memperoleh penghematan eksergi bersih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gas buang m_dot_fg = 10 kg/s (c_p = 1,08 kJ/kg·K) meninggalkan boiler pada 523 K (250 °C) dan didinginkan economizer menjadi 423 K (150 °C) dengan T_0 = 298 K. Sebelum economizer, psi_fg = 1,08*[(523-298) - 298*ln(523/298)] = 61,97 kJ/kg (X_dot_L = 619,7 kW). Sesudah economizer, psi_fg = 1,08*[(423-298) - 298*ln(423/298)] = 22,27 kJ/kg (X_dot_L = 222,7 kW) — pengurangan rugi sebesar 397,0 kW. Latihan: hitung ulang penghematan bila bahan bakar gas memungkinkan pendinginan hingga 393 K (120 °C).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan material anti-korosi titik embun asam pada economizer kondensasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan analisis penukar kalor Bab 11 dengan pengurangan rugi eksternal Bab 5.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendinginkan gas buang berbahan bakar batu bara berkadar sulfur tinggi di bawah titik embun asam semata-mata demi mengejar rugi eksergi nol.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh Udara Berlebih (Excess Air) dan Rugi Blowdown</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penalti eksergi akibat kelebihan udara pembakaran yang memanaskan nitrogen inert serta pembuangan air panas blowdown.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa excess air terlalu tinggi menurunkan T_nyala dan menaikkan laju aliran gas buang panas.</li>
    <li>Rugi eksergi langsung pada aliran blowdown air jenuh bertekanan tinggi.</li>
    <li>Pemanfaatan flash steam dan penukar kalor blowdown untuk memulihkan eksergi air buang.</li>
    <li>Pengaruh kebocoran udara palsu (infiltration air) pada saluran buang boiler.</li>
    <li>Batas minimum excess air aman agar tidak terjadi pembakaran tak sempurna (CO).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase udara berlebih EA (%); laju blowdown m_dot_bd (kg/s); rasio blowdown BD = m_dot_bd/m_dot_uap (Çengel et al., 2019; ASME PTC 4, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rugi eksergi blowdown: X_dot_bd = m_dot_bd * [(h_f - h_0) - T_0*(s_f - s_0)]. Nilai rasio BD terhadap laju aliran uap total untuk menilai potensi pemulihan panas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Boiler bertekanan 1 MPa (air jenuh h_f = 762,5, s_f = 2,138 kJ/kg·K) melakukan blowdown m_dot_bd = 0,25 kg/s ke atmosfer (T_0 = 298,15 K, h_0 = 104,83, s_0 = 0,3672 kJ/kg·K). Eksergi spesifik air blowdown psi_bd = (762,5 - 104,83) - 298,15*(2,138 - 0,3672) = 129,7 kJ/kg, sehingga rugi eksergi mencapai 32,4 kW kontinu. Latihan: hitung penghematan jika 70% eksergi blowdown dipulihkan untuk memanaskan awal air make-up.</p>

  <h4>Batas Cakupan</h4>
  <p>Kimia pengolahan air umpan dan batas total dissolved solids (TDS) berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kontrol pembakaran praktis dengan kerugian aliran massa Bab 5.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan blowdown kontinu pada audit boiler pabrik karena massanya hanya 2%–5% dari aliran uap.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Eksergi Heat Recovery Steam Generator (HRSG) pada Pembangkit Gas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan pemanfaatan panas gas buang pada HRSG satu tekanan vs multi-tekanan dari sudut pandang penurunan destruksi eksergi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa HRSG tidak mengalami destruksi pembakaran kimia (suhu gas masuk ~550–650 °C).</li>
    <li>Profil T–Q HRSG satu tekanan yang menyisakan celah besar (area destruksi) dibanding dua/tiga tekanan.</li>
    <li>Pengertian pinch point dan approach point pada evaporator HRSG.</li>
    <li>Perbandingan efisiensi eksergi HRSG (~60%–75%) vs boiler bahan bakar langsung (~30%–45%).</li>
    <li>Keterkaitan langsung dengan daya turbin uap siklus bawah (bottoming cycle).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur gas masuk HRSG T_gt,out (K); beda temperatur pinch point Delta T_pp (K); tekanan uap HP/IP/LP (kPa) (Bejan et al., 1996; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X_dot_F = m_dot_gas*(psi_gas,in - psi_gas,out); X_dot_P = sum(m_dot_uap,i*(psi_uap,i - psi_fw,i)); eta_ex,HRSG = X_dot_P / X_dot_F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: HRSG menerima gas buang turbin gas m_dot = 100 kg/s yang turun ekserginya sebesar 260 kJ/kg (X_dot_F = 26.000 kW) dan menghasilkan uap dengan kenaikan eksergi total X_dot_P = 18.200 kW. Destruksi internal + rugi kecil = 7.800 kW dan eta_ex,HRSG = 18.200/26.000 = 70,0%. Latihan: jelaskan secara grafik mengapa penambahan tingkat tekanan kedua menurunkan area segitiga di antara kurva gas dan air-uap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan mekanis drum uap atau pembakaran tambahan (duct firing).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka integrasi pembangkit daya penuh pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan efisiensi eksergi HRSG langsung dengan boiler konvensional tanpa mencatat bahwa HRSG tidak menanggung destruksi pembakaran.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Neraca Eksergi pada Pembangkit Daya Termal dan Diagram Grassmann</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh komponen utama (boiler/HRSG, turbin, kondensor, pompa, pemanas air umpan) menjadi neraca eksergi tingkat pabrik dan memvisualisasikannya melalui diagram aliran eksergi Grassmann.</p>

  <details>
  <summary><h3>A. Penyusunan Neraca Eksergi Lengkap Siklus Rankine Sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung aliran eksergi, destruksi, dan efisiensi rasional tiap komponen siklus Rankine dasar serta memverifikasi penutupan neraca pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi empat batas kontrol: boiler, turbin, kondensor, dan pompa.</li>
    <li>Uji penjumlahan: X_dot_F,boiler = W_dot_net + sum(X_dot_D,k) + X_dot_L,total.</li>
    <li>Mengapa kondensor membuang kalor terbesar (energi) namun destruksi eksergi terbesar justru berada pada boiler.</li>
    <li>Perhitungan efisiensi Hukum II pembangkit eta_II,plant = W_dot_net / X_dot_F,total.</li>
    <li>Tabel neraca eksergi standar tingkat pabrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya bersih siklus W_dot_net = W_dot_t - W_dot_p (kW); efisiensi pabrik eta_II,plant; kontribusi destruksi y_D,k (%) (Çengel et al., 2019; Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung sifat h dan s pada seluruh titik keadaan 1–4; (2) susun tabel neraca massa/energi; (3) hitung psi setiap titik; (4) evaluasi X_dot_D setiap komponen; (5) verifikasi selisih penutupan neraca < 0,1%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus Rankine 100 MW termal (X_dot_F = 104 MW), jika boiler menghancurkan 52 MW (50%), turbin 7 MW (6,7%), kondensor 9 MW (8,7%), pompa 0,5 MW (0,5%), dan rugi gas buang 3,5 MW (3,4%), maka daya bersih yang tersisa adalah 104 - 72 = 32 MW (eta_II,plant = 30,8%). Latihan: hitung rasio destruksi relatif y*_D untuk setiap komponen di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada kondisi beban desain tunak tanpa rugi listrik transformator pembangkit.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 9 (turbin), Bab 10 (pompa), Bab 11 (kondensor), dan Bab 13 (boiler) dalam satu sistem.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kondensor adalah pemboros utama pembangkit berdasarkan persentase kalor buang energi (Hukum I), padahal destruksi kualitas terbesar terjadi di boiler.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi dan Interpretasi Diagram Grassmann (Exergy Flow Diagram)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan aliran eksergi pabrik dari hulu ke hilir melalui diagram Grassmann yang lebar pitanya sebanding dengan laju eksergi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan diagram Sankey (energi — kekal, pita menyatu) vs diagram Grassmann (eksergi — menyusut oleh destruksi).</li>
    <li>Aturan skala lebar pita, penandaan cabang destruksi ke bawah, dan cabang rugi eksternal.</li>
    <li>Membaca lokasi penyempitan pita terbesar untuk komunikasi cepat kepada pimpinan teknik.</li>
    <li>Penggunaan diagram Grassmann berwarna untuk membedakan bahan bakar, listrik, uap, dan air pendingin.</li>
    <li>Langkah pembuatan diagram di spreadsheet atau skrip visualisasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala laju eksergi (kW/mm atau % dari X_dot_F); cabang X_dot_dest; cabang X_dot_loss (Kotas, 2013; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Normalisasikan seluruh aliran terhadap X_dot_F = 100%. Gambar pita horizontal utama dari sumber ke produk listrik, lalu lepaskan cabang vertikal ke bawah untuk setiap X_dot_D,k dan X_dot_L,k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus Rankine Subbab 14.A, pita masuk dimulai dari lebar 100% (104 MW), langsung menyusut 50% (52 MW) di blok boiler dan 3,4% (3,5 MW) di cerobong, masuk ke turbin pada 46,6%, kehilangan 6,7% di turbin dan 8,7% di kondensor, menyisakan pita keluaran listrik bersih 30,8% (32 MW). Latihan: gambarkan sketsa blok diagram Grassmann untuk pabrik kogenerasi yang menghasilkan 30% listrik dan 25% eksergi uap proses.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mensyaratkan perangkat lunak CAD komersial tertentu; fokus pada kaidah kebenaran skala dan keseimbangan simpul.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan alat visualisasi standar bagi neraca pabrik Subbab 14.A dan laporan audit Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan istilah diagram Sankey dan Grassmann secara tertukar tanpa menggambarkan pita destruksi eksergi internal.</p>

  </details>

  <details>
  <summary><h3>C. Dampak Regenerasi (Pemanas Air Umpan) dan Pemanasan Ulang terhadap Neraca Pabrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi bagaimana penambahan siklus regeneratif dan reheat menekan destruksi eksergi di boiler dan mendongkrak eta_II,plant.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa menaikkan temperatur air umpan masuk boiler memangkas Delta T pembakaran-ke-air.</li>
    <li>Pengurangan fraksi aliran uap ke kondensor sehingga menurunkan X_dot_dest,kondensor.</li>
    <li>Efek reheat terhadap penurunan kadar air di turbin LP dan penurunan destruksi sudu.</li>
    <li>Kompromi munculnya destruksi baru pada setiap unit pemanas air umpan (OFWH/CFWH).</li>
    <li>Tren peningkatan eta_II seiring naiknya jumlah tahap regenerasi (hukum hasil berkurang).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur air umpan masuk boiler T_fw (K); jumlah tahap regenerasi N; efisiensi pabrik eta_II,plant (Moran et al., 2018; Çengel et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai (eta_II,plant, X_dot_D,boiler, X_dot_D,kondensor) siklus dasar vs siklus dengan regenerasi dan reheat pada daya keluaran bersih yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus Rankine dasar dengan W_dot_net = 50 MW, jika satu tahap OFWH menaikkan efisiensi termal dari 34% menjadi 37% pada phi_f = 1,04, konsumsi eksergi bahan bakar turun dari 152,9 MW ke 140,5 MW (hemat 12,4 MW bahan bakar kontinu!). Latihan: jelaskan mengapa penambahan pemanas air umpan ke-6 memberi tambahan efisiensi jauh lebih kecil dibanding pemanas pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi tekanan ekstraksi numerik multiparameter.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan pemanas air umpan (11.D) dan turbin ekstraksi (9.B) dalam perbaikan siklus pembangkit.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penambahan peralatan (pemanas air umpan) pasti menambah destruksi total pabrik karena setiap komponen baru memiliki X_dot_dest > 0.</p>

  </details>

  <details>
  <summary><h3>D. Neraca Eksergi Sistem Kogenerasi (Combined Heat and Power / CHP)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan evaluasi eksergi yang adil pada pembangkit yang menghasilkan listrik dan uap proses secara bersamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa efisiensi energi total CHP (euF) menyamakan 1 kW listrik dengan 1 kW kalor tekanan rendah.</li>
    <li>Rumus efisiensi eksergi CHP: eta_ex,CHP = (W_dot_net + X_dot_uap_proses) / X_dot_F.</li>
    <li>Perbandingan rasio daya terhadap panas (power-to-heat ratio) pada berbagai tipe turbin CHP.</li>
    <li>Mengapa mengekstraksi uap pada tekanan yang tepat (tidak terlalu tinggi) memaksimalkan eta_ex,CHP.</li>
    <li>Penghematan bahan bakar primer dibandingkan produksi listrik dan uap secara terpisah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pemanfaatan energi EUF = (W_dot + Q_dot_proses)/Q_dot_F; efisiensi eksergi CHP eta_ex,CHP; rasio daya-ke-panas PHR = W_dot/Q_dot_proses (Dincer &amp; Rosen, 2021; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung X_dot_uap_proses = m_dot_p*(psi_p - psi_kembali). Bandingkan total eksergi bahan bakar CHP terhadap total eksergi bahan bakar skenario terpisah (PLTU + boiler gas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Unit CHP membakar gas X_dot_F = 10.000 kW menghasilkan listrik W_dot_net = 3.000 kW dan uap proses Q_dot_p = 5.000 kW dengan eksergi uap X_dot_p = 1.400 kW. Nilai EUF tampak sangat tinggi: (3.000+5.000)/9.615 = 83,2%, sedangkan eta_ex,CHP menunjukkan kinerja kualitas sebenarnya: (3.000+1.400)/10.000 = 44,0%. Latihan: bandingkan X_dot_F CHP terhadap sistem terpisah (listrik eta_ex = 38%, boiler uap eta_ex = 28%).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alokasi tarif jual listrik dan uap ke pelanggan eksternal (pengantar biaya di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan evaluasi siklus daya tunggal Subbab 14.A ke sistem energi terintegrasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai EUF 83% untuk mengklaim CHP jauh melampaui efisiensi pembangkit listrik siklus gabungan modern (eta_ex ~55%).</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Pembangkit Siklus Gabungan Gas–Uap (GTCC) Secara Makro</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meringkas distribusi eksergi pada pembangkit GTCC modern untuk memahami mengapa efisiensi ekserginya melampaui pembangkit tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanfaatan panas gas buang turbin gas (~580 °C) sebagai masukan HRSG alih-alih dibuang ke atmosfer.</li>
    <li>Kontribusi destruksi terbesar tetap di ruang bakar turbin gas (~25%–30%), disusul HRSG, turbin gas, dan turbin uap.</li>
    <li>Mengapa efisiensi eksergi GTCC mencapai 52%–58% dibanding Rankine batubara subkritis ~34%–39%.</li>
    <li>Peran kondisi udara masuk kompresor (suhu ambien) terhadap keluaran daya bersih GTCC.</li>
    <li>Ringkasan perbandingan kelas pembangkit daya termal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya blok gas W_dot_GT dan blok uap W_dot_ST (kW); efisiensi eksergi gabungan eta_ex,GTCC (Bejan et al., 1996; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>eta_ex,GTCC = (W_dot_GT + W_dot_ST) / X_dot_F,GT (dengan memperhitungkan daya bantu pompa dan kompresor).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: GTCC menghasilkan W_dot_GT = 200 MW dan W_dot_ST = 100 MW dari bahan bakar gas alam LHV = 500 MW (phi_f = 1,04 -> X_dot_F = 520 MW). Efisiensi termal LHV = 300/500 = 60,0%, sedangkan efisiensi eksergi = 300/520 = 57,7%. Latihan: jika suhu ambien tropis naik sehingga W_dot_GT turun menjadi 184 MW pada konsumsi gas 480 MW LHV, hitung eta_ex,GTCC baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya tinjauan makro tingkat pabrik; analisis detail siklus gabungan ada pada buku khusus pembangkit siklus gabungan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan membuka blok aplikasi terapan: HVAC (Bab 15) dan kendaraan (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap efisiensi termal 60% GTCC berarti ruang bakarnya memiliki efisiensi eksergi 100%.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan Perbandingan Neraca Eksergi PLTU, PLTGU/GTCC, dan CHP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara menyeluruh struktur destruksi eksergi dan potensi efisiensi Hukum II antara pembangkit uap konvensional, siklus gabungan, dan kogenerasi industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi tipikal y_D: ruang bakar/boiler (terbesar), HRSG, turbin, kondensor, dan pompa.</li>
    <li>Perbandingan kisaran eta_ex: PLTU subkritis (34%–39%), PLTGU/GTCC (52%–58%), dan CHP industri (40%–50% bergantung kualitas uap).</li>
    <li>Mengapa pemilihan jenis pembangkit harus mempertimbangkan profil beban panas proses vs listrik murni.</li>
    <li>Peran air pendingin kondensor lokal terhadap kinerja eksergi pembangkit tropis.</li>
    <li>Peta peluang peningkatan efisiensi untuk tiap arsitektur pembangkit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi eksergi pembangkit eta_ex (%); rasio destruksi komponen y_D (%); rasio daya-ke-panas PHR (Dincer &amp; Rosen, 2021; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Normalisasi seluruh pembangkit ke basis X_dot_F = 100 MW untuk membandingkan keluaran produk berguna (W_dot_net + X_dot_p) dan total destruksi masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada basis X_dot_F = 100 MW, PLTU menghasilkan 36 MW listrik (rugi &amp; destruksi 64 MW), GTCC menghasilkan 55 MW listrik (rugi &amp; destruksi 45 MW), sedangkan unit CHP menghasilkan 30 MW listrik + 15 MW eksergi uap proses = 45 MW total produk eksergi (rugi &amp; destruksi 55 MW). Latihan: hitung penghematan bahan bakar tahunan jika beban 50 MW listrik dipindahkan dari PLTU (36%) ke GTCC (55%).</p>

  <h4>Batas Cakupan</h4>
  <p>Angka perbandingan merupakan rentang literatur indikatif untuk kondisi desain, bukan garansi kontrak vendor tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan sintesis makro sebelum beralih ke sistem refrigerasi/HVAC di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan performa pembangkit CHP berbasis EUF energi dengan performa listrik murni PLTGU.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Analisis Eksergi pada Sistem Pengkondisian Udara dan Refrigerasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan analisis eksergi pada siklus refrigerasi kompresi uap dan sistem tata udara (HVAC) gedung, termasuk proses pendinginan, dehumidifikasi udara lembap, serta efisiensi chiller.</p>

  <details>
  <summary><h3>A. Neraca Eksergi Siklus Refrigerasi Kompresi Uap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung destruksi eksergi per komponen pada siklus kompresi uap empat komponen (kompresor, kondensor, katup ekspansi, evaporator).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran eksergi dan X_dot_dest pada kompresor, kondensor, katup ekspansi, dan evaporator.</li>
    <li>Mengapa katup ekspansi sering menyumbang 15%–25% total destruksi meski ukurannya paling kecil.</li>
    <li>Efek subcooling cairan keluar kondensor dan superheat uap masuk kompresor.</li>
    <li>Perbandingan efisiensi eksergi siklus ideal vs aktual.</li>
    <li>Rentang tipikal eta_ex chiller komersial (25%–45%).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya kompresor W_dot_c (kW); beban pendinginan Q_dot_L (kW); temperatur ruang dingin T_L (K); COP_R (Çengel et al., 2019; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X_dot_P = Q_dot_L*(T_0/T_L - 1); X_dot_F = W_dot_c; X_dot_dest,tot = W_dot_c - X_dot_P; eta_ex = X_dot_P / W_dot_c. Verifikasi jumlah destruksi empat komponen sama dengan X_dot_dest,tot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Chiller menjaga ruang pada T_L = 278 K (5 °C) dengan lingkungan T_0 = 308 K (35 °C), beban Q_dot_L = 50 kW, dan daya kompresor W_dot_c = 15 kW (COP = 3,33). Eksergi produk X_dot_P = 50*(308/278 - 1) = 5,396 kW; X_dot_dest,tot = 15 - 5,396 = 9,604 kW; eta_ex = 5,396/15 = 36,0%. Latihan: jika katup ekspansi menyumbang 1,8 kW destruksi, hitung berapa persen porsinya terhadap X_dot_dest,tot.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup refrigerasi kompresi uap satu tahap; siklus absorpsi atau kaskade disinggung terbatas sebagai pembanding.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan kompresor (Bab 10), kondensor/evaporator (Bab 11), dan katup ekspansi (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap COP = 3,33 berarti efisiensi termodinamika sistem sudah sangat tinggi tanpa membandingkannya terhadap COP Carnot.</p>

  </details>

  <details>
  <summary><h3>B. Destruksi Eksergi pada Koil Pendingin dan Dehumidifikasi Udara Lembap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi aliran eksergi udara lembap yang melewati koil pendingin (cooling coil) di bawah titik embun pada iklim tropis lembap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan persamaan eksergi udara lembap psi_da (Bab 4.E) pada masuk-keluar koil.</li>
    <li>Suku tambahan pemisahan air kondensat m_dot_w*psi_w yang keluar dari drain pan.</li>
    <li>Mengapa beban laten (menurunkan omega) membutuhkan daya eksergi signifikan.</li>
    <li>Perbedaan destruksi pada pendinginan sensibel murni vs pendinginan dengan dehumidifikasi.</li>
    <li>Implikasi terhadap pemilihan temperatur air dingin chiller (chilled water supply).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kelembapan masuk omega_1 dan keluar omega_2 (kg/kg); laju kondensat m_dot_w (kg/s); laju udara kering m_dot_da (kg/s) (ASHRAE, 2021; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Neraca koil: m_dot_da*(psi_da1 - psi_da2) - m_dot_w*psi_w + m_dot_cw*(psi_cw1 - psi_cw2) - X_dot_dest = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada AHU di iklim tropis (T_0 = 32 °C = 305,15 K, omega_0 = 0,020 kg/kg), udara 10 kg/s kering didinginkan dari 30 °C/omega 0,018 ke 14 °C/omega 0,010. Laju kondensasi uap air mencapai 10*(0,018 - 0,010) = 0,080 kg/s (288 liter/jam!). Beban laten sendiri menyumbang sekitar 0,080*2.450 = 196 kW dari total beban pendinginan. Latihan: jelaskan mengapa menaikkan suhu air dingin chiller dari 6 °C ke 10 °C hanya aman jika target dehumidifikasi tetap terpenuhi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan geometri fin-and-tube atau kontrol aliran drainase kondensat.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan model udara lembap Bab 4.E secara langsung ke unit tata udara gedung.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung eksergi proses dehumidifikasi hanya dari perubahan temperatur kering (dry-bulb) dengan mengabaikan perubahan kelembapan.</p>

  </details>

  <details>
  <summary><h3>C. Pencampuran Udara Balik dan Udara Segar serta Beban Ventilasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kehancuran eksergi saat udara luar panas-lembap dicampur dengan udara balik ruang sejuk di plenum pencampuran AHU.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan pencampuran adiabatik dua aliran udara lembap berbeda (T, omega).</li>
    <li>Mengapa membuang udara balik dingin langsung sambil menarik udara segar panas tanpa pemulihan energi sangat boros.</li>
    <li>Peran roda pemulih panas/entalpi (energy recovery wheel) dalam menekan destruksi eksergi ventilasi.</li>
    <li>Keseimbangan antara mutu udara dalam ruang (IAQ) dan penghematan eksergi.</li>
    <li>Evaluasi persentase udara segar (outdoor air fraction) terhadap beban total chiller.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi udara segar f_OA; entalpi dan rasio kelembapan campuran h_m, omega_m (ASHRAE, 2021; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung keadaan campuran dengan neraca massa udara kering, air, dan energi. Lalu X_dot_dest = m_dot_OA*psi_OA + m_dot_RA*psi_RA - m_dot_m*psi_m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Udara luar panas (T = 35 °C, h = 95 kJ/kg) sebanyak 2 kg/s dicampur dengan udara balik (T = 24 °C, h = 48 kJ/kg) sebanyak 8 kg/s. Entalpi campuran h_m = (2*95 + 8*48)/10 = 57,4 kJ/kg. Bila udara balik hanya dibuang ke luar, eksergi dingin yang dibawa 2 kg/s udara buang hilang sia-sia. Latihan: sebutkan dampak pemasangan energy recovery wheel efisiensi sensibel-laten 70% terhadap beban pendinginan udara segar 2 kg/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar kesehatan filtrasi partikulat atau kadar CO2 spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep pencampuran fluida Bab 11.D ke tata udara gedung.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peran pemulihan energi udara buang ventilasi pada gedung bertingkat di iklim lembap.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Menara Pendingin (Cooling Tower) dan Kondensor Berpendingin Udara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara eksergi bagaimana pembuangan panas chiller melalui penguapan air (cooling tower) vs udara kering memengaruhi suhu kondensasi dan daya kompresor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa temperatur wet-bulb membatasi cooling tower sedangkan dry-bulb membatasi air-cooled condenser.</li>
    <li>Penurunan suhu kondensasi ~5–8 °C pada water-cooled chiller menekan kerja kompresor secara nyata.</li>
    <li>Pengkuantifikasian destruksi eksergi akibat konsumsi daya kipas, pompa, dan penguapan air make-up.</li>
    <li>Kapan air-cooled condenser tetap lebih unggul (keterbatasan air, kapasitas kecil).</li>
    <li>Sensitivitas kinerja terhadap kelembapan relatif ambien.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur bola basah T_wb (K); temperatur bola kering T_db (K); beda pendekatan (approach) cooling tower (K) (ASHRAE, 2021; Bejan, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan daya total sistem pembuang kalor (kompresor + kipas + pompa) terhadap beban Q_dot_L dan hitung eta_ex sistem keseluruhan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk chiller menjaga T_L = 280 K, sistem berpendingin udara berkondensasi pada 318 K (45 °C), sementara menara pendingin menjaga kondensasi pada 308 K (35 °C) saat T_0 = 303 K (30 °C). Rasio COP Carnot membaik dari 280/(318-280) = 7,37 menjadi 280/(308-280) = 10,0 (+35,7% potensi efisiensi!). Latihan: hitung pengurangan daya kompresor ideal jika beban Q_dot_L = 300 kW.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengolahan air anti-Legionella atau perhitungan laju blowdown menara pendingin secara detail.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rantai penolakan kalor chiller Subbab 15.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai efisiensi chiller hanya dari rating kompresor tanpa menghitung daya pompa air kondensor dan kipas menara pendingin.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Desain HVAC Berbasis Eksergi Rendah (Low-Exergy Buildings)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep pemisahan beban sensibel (temperatur sedang) dan beban laten (temperatur rendah) untuk meminimalkan destruksi eksergi gedung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa mendinginkan ruangan 25 °C menggunakan air dingin 6 °C terlalu 'dingin' secara eksergi.</li>
    <li>Konsep chilled beam/panel radiasi (air 16–18 °C) untuk beban sensibel.</li>
    <li>Pengurangan daya kompresor chiller akibat kenaikan temperatur evaporasi.</li>
    <li>Sinergi dengan dehumidifikasi terdesentralisasi (dedicated outdoor air system / DOAS).</li>
    <li>Batas risiko kondensasi permukaan panel di iklim tropis lembap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur air dingin pasok T_chws (K); rasio panas sensibel SHR; COP chiller (Dincer &amp; Rosen, 2021; ASHRAE, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung perubahan COP Carnot dan kebutuhan daya kompresor saat T_evap naik dari 275 K (2 °C) ke 286 K (13 °C) pada T_cond = 310 K (37 °C).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan T_cond = 310 K, menaikkan temperatur evaporasi chiller dari 275 K ke 286 K meningkatkan COP Carnot dari 275/(310-275) = 7,86 menjadi 286/(310-286) = 11,92 (+51,7%!). Bahkan setelah memperhitungkan efisiensi mekanis, sistem pendingin bertemperatur sedang menghemat listrik secara signifikan. Latihan: sebutkan syarat utama agar panel radiasi 16 °C tidak mengalami pengembunan di ruangan 25 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menyajikan prinsip termodinamika low-exergy; detail instalasi perpipaan panel gedung berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan membuka aplikasi transportasi pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan beban laten dan beban sensibel dalam satu koil bersuhu sangat rendah untuk seluruh udara sirkulasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pengantar Analisis Eksergi pada Kendaraan dan Sistem Penggerak</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan analisis eksergi pengantar pada rantai konversi energi kendaraan bermesin bakar dalam (ICE), sistem hibrida, dan kendaraan listrik baterai (BEV) dari tangki/baterai hingga traksi roda.</p>

  <details>
  <summary><h3>A. Peta Aliran Eksergi Kendaraan Mesin Bakar Dalam (ICE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan bagaimana eksergi bahan bakar di tangki menyusut sepanjang pembakaran, gas buang, sistem pendingin, drivetrain, hingga kerja traksi roda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi eksergi bahan bakar bensin/diesel melalui phi_f ≈ 1,06–1,07 * LHV.</li>
    <li>Destruksi terbesar pada ruang bakar dan perpindahan panas silinder (~50%–60% total eksergi).</li>
    <li>Rugi eksergi aliran gas buang panas dan cairan pendingin radiator.</li>
    <li>Rugi gesekan mekanis transmisi, diferensial, dan hambatan gulir ban.</li>
    <li>Mengapa hanya 15%–25% eksergi bahan bakar yang akhirnya tiba sebagai traksi roda pada siklus kota.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya traksi roda W_dot_wheel (kW); eksergi bahan bakar X_dot_F (kW); efisiensi eksergi tangki-ke-roda eta_ex,TTW (Çengel et al., 2019; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>eta_ex,TTW = W_dot_wheel / (m_dot_bb * phi_f * LHV). Susun neraca: X_dot_F = W_dot_wheel + X_dot_D,mesin + X_dot_L,exhaust + X_dot_L,rad + X_dot_D,drivetrain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mobil bensin mengonsumsi bahan bakar dengan X_dot_F = 40 kW pada kecepatan jalan raya konstan dan hanya membutuhkan 9,6 kW daya traksi roda (hambatan udara + gulir). Efisiensi eksergi tangki-ke-roda adalah 9,6/40 = 24,0%, sementara 30,4 kW sisanya hilang sebagai destruksi pembakaran, gas buang, radiator, dan gesekan drivetrain. Latihan: jika konsumsi naik ke 50 kW pada lalu lintas padat untuk daya rata-rata roda 7 kW, hitung eta_ex,TTW baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar makro tanpa memodelkan dinamika pembakaran dalam silinder atau kontrol injeksi elektronik (milik seri motor bakar).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip siklus daya dan gas buang Bab 9–14 ke sektor transportasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan efisiensi mesin mobil 35% di laboratorium sama dengan efisiensi eksergi kendaraan yang sebenarnya di jalan raya.</p>

  </details>

  <details>
  <summary><h3>B. Rugi Eksergi Pengereman, Aerodinamika, dan Hambatan Gulir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi bagaimana seluruh energi kinetik traksi akhirnya dimusnahkan menjadi panas di rem gesek, pusaran udara, dan deformasi ban.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan daya hambatan aerodinamika F_d * v = 0,5 * rho * C_d * A * v^3.</li>
    <li>Perhitungan daya hambatan gulir F_r * v = C_rr * m * g * v.</li>
    <li>Disipasi energi kinetik 0,5*m*v^2 menjadi panas tak berguna saat pengereman mekanis.</li>
    <li>Dominasi aerodinamika pada kecepatan tinggi (>80 km/jam) vs pengereman pada rute kota.</li>
    <li>Perbandingan potensi pemulihan pengereman regeneratif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien hambat udara C_d; luas frontal A (m^2); koefisien hambatan gulir C_rr; massa kendaraan m (kg); kecepatan v (m/s) (Moran et al., 2018; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daya roda total: W_dot_wheel = 0,5*rho*C_d*A*v^3 + C_rr*m*g*v + m*g*v*sin(alpha) + m*a*v. Pada kondisi gerak tetap datar, seluruh daya traksi langsung berubah menjadi destruksi eksergi luar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mobil bermassa 1.500 kg melaju pada kecepatan 25 m/s (90 km/jam) di jalan datar dengan C_d = 0,30, A = 2,2 m^2, rho = 1,18 kg/m^3, dan C_rr = 0,012. Daya aerodinamika = 0,5*1,18*0,30*2,2*25^3 = 6.084 W; daya gulir = 0,012*1.500*9,81*25 = 4.415 W; total daya roda = 10,50 kW. Latihan: hitung energi kinetik (kJ dan kWh) yang terbuang saat mobil tersebut direm hingga berhenti.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model suspensi atau profil siklus uji standar WLTP/EPA secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas hilir aliran daya dari Subbab 16.A dan menyiapkan analisis BEV/hibrida di Subbab 16.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan kecepatan tidak dianggap berdampak besar pada konsumsi eksergi padahal daya aerodinamika sebanding dengan pangkat tiga kecepatan (v^3).</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan Efisiensi Eksergi ICE, Hibrida (HEV), dan Listrik Baterai (BEV)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi eksergi tangki/baterai-ke-roda (TTW) dan memberi catatan perbandingan hulu-ke-roda (WTW) secara adil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa motor listrik BEV memiliki eta_ex tinggi (~85%–92%) dibandingkan mesin bakar (~20%–30%).</li>
    <li>Kemampuan pengereman regeneratif menangkap ulang 50%–70% energi kinetik kendaraan.</li>
    <li>Pengaruh efisiensi pembangkit listrik hulu pada perhitungan eksergi sumur-ke-roda (WTW) BEV.</li>
    <li>Posisi kendaraan hibrida (HEV) dalam memotong operasi beban rendah yang paling boros.</li>
    <li>Pentingnya membandingkan pada batas kontrol yang sama (WTW vs TTW).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi pengisian baterai eta_chg; efisiensi inverter &amp; motor eta_em; efisiensi pembangkit hulu eta_grid; efisiensi WTW = eta_grid * eta_TTW (Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung WTW untuk BEV: eta_ex,WTW = eta_ex,pembangkit * eta_transmisi * eta_baterai * eta_motor. Bandingkan langsung terhadap eta_ex,WTW bensin (ekstraksi/kilang * eta_ex,TTW).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada batas TTW, BEV dengan eta_baterai = 0,94, eta_inverter = 0,96, eta_motor = 0,92 menghasilkan eta_ex,TTW = 0,83 (83%). Namun jika listriknya dipasok pembangkit batubara (eta_ex = 0,38, transmisi 0,92), maka eta_ex,WTW turun menjadi 0,38*0,92*0,83 = 29,0%, tetap di atas ICE bensin (~20% WTW), dan melonjak jika disuplai GTCC atau surya. Latihan: hitung eta_ex,WTW BEV jika jaringan listrik berasal dari GTCC dengan eta_ex = 0,56.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis pengantar tanpa membahas jejak karbon siklus hidup (LCA) manufaktur baterai.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kinerja pembangkit daya Bab 14 dengan sektor transportasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan efisiensi TTW BEV (83%) langsung dengan efisiensi TTW mobil bensin (22%) tanpa memasukkan batas pembangkitan listrik hulu.</p>

  </details>

  <details>
  <summary><h3>D. Potensi Pemulihan Panas Buang (Waste Heat Recovery) pada Kendaraan Berat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur seberapa realistis pemanfaatan eksergi gas buang truk atau bus diesel menggunakan turbocharger atau siklus Rankine organik (ORC) pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu dan laju aliran gas buang truk diesel saat beban jalan raya stabil.</li>
    <li>Mengapa turbocharger sudah menjadi pemulih eksergi gas buang paling sukses di kendaraan.</li>
    <li>Batas praktis penambahan unit ORC kecil: tambahan massa, volume, dan kompleksitas kondensor.</li>
    <li>Perbandingan potensi eksergi gas buang (~350–500 °C) vs air pendingin radiator (~85–95 °C).</li>
    <li>Kriteria kapan pemulihan panas layak pada angkutan jarak jauh vs mobil kota.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju eksergi gas buang X_dot_exh (kW); massa tambahan sistem pemulih m_add (kg); efisiensi konversi ORC (Kotas, 2013; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasikan X_dot_exh menggunakan rumus gas buang Bab 5.C. Kurangkan tambahan daya gulir akibat massa ekstra sistem dari estimasi daya pulih bersih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Truk diesel melepaskan gas buang m_dot = 0,18 kg/s pada T = 400 °C (673 K, c_p = 1,10 kJ/kg·K) dengan T_0 = 298 K. Eksergi aliran gas buang adalah 0,18*1,10*[(673-298) - 298*ln(673/298)] = 26,2 kW. Jika sistem pemulih hanya mengekstrak 15% secara praktis, daya pulih sekitar 3,9 kW. Latihan: hitung ulang jika gas buang didinginkan saja hingga 150 °C (423 K) dan bandingkan potensi kerja terpanennya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain rinci turbin ekspander ORC mikro atau sistem termoelektrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep kualitas termal Bab 1 dan pemulihan gas buang Bab 13 ke kendaraan berat.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira air radiator bersuhu 90 °C memiliki potensi kerja besar untuk dikonversi ke listrik, padahal faktor Carnot-nya sangat kecil.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Batas dan Kegunaan Audit Eksergi pada Sistem Transportasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyintesiskan temuan Bab 16 menjadi daftar periksa keputusan rekayasa pengurangan pemborosan eksergi armada kendaraan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima pendorong utama pemborosan: pembakaran internal, bobot berlebih, hambatan udara, idle, dan rem gesek.</li>
    <li>Perbandingan strategi efisiensi jangka pendek (aerodinamika, ban rendah hambatan, eco-driving) vs transisi powertrain.</li>
    <li>Data telemetri minimum untuk audit eksergi kendaraan sederhana.</li>
    <li>Keterbatasan model tunak pada kondisi akselerasi-deselerasi cepat.</li>
    <li>Keterkaitan ke analisis biaya energi pada Bab 17.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsumsi eksergi spesifik kendaraan (kJ/km atau MJ/100 km) (Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Standarisasikan perbandingan kendaraan melalui eksergi bahan bakar/listrik yang dibutuhkan per kilometer tempuh (e_km = X_F / jarak).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah mobil bensin menghabiskan 6 L/100 km (LHV bensin ≈ 32 MJ/L, phi_f = 1,06 -> X_F ≈ 203,5 MJ/100 km = 2,035 MJ/km), sedangkan BEV menghabiskan 16 kWh/100 km (57,6 MJ/100 km = 0,576 MJ/km di soket pengisian). Rasio konsumsi TTW berbeda lebih dari 3,5 kali lipat. Latihan: konversikan konsumsi 16 kWh/100 km tersebut ke basis bahan bakar primer jika efisiensi pembangkit jaringan 42%.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga cakupan tetap pada level pengantar termomekanis tanpa merancang sasis atau kendali otonom.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok aplikasi fisik (Bab 15–16) dan membuka pengantar termoekonomi pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan kendaraan menggunakan satuan volume bahan bakar (L/100 km) vs energi listrik (kWh/100 km) tanpa menyamakan basis ekserginya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pengantar Analisis Termoekonomi dan Alokasi Biaya Eksergi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan penggabungan eksergi dengan biaya finansial (tingkat pengantar): mengapa biaya unit sebaiknya dialokasikan berdasarkan eksergi, neraca biaya komponen sederhana, dan perhitungan biaya destruksi eksergi tanpa optimasi eksergoekonomi detail.</p>

  <details>
  <summary><h3>A. Mengapa Alokasi Biaya Berbasis Eksergi Lebih Adil dari Berbasis Energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep dasar bahwa harga bahan bakar sebenarnya dibayar untuk kualitas energi (eksergi), bukan sekadar jumlah kilojoule.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan mengalokasikan biaya pabrik kogenerasi berdasarkan energi (menyamakan harga uap 2 bar dengan listrik).</li>
    <li>Pengertian biaya spesifik eksergi c ($/GJ atau Rp/kWh).</li>
    <li>Hubungan langsung biaya aliran C_dot = c * X_dot.</li>
    <li>Mengapa fluida bertemperatur sangat tinggi lebih mahal per kJ daripada air hangat.</li>
    <li>Pengantar kerangka SPECO (Specific Exergy Costing) secara konseptual.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju biaya aliran C_dot ($/jam atau Rp/jam); biaya spesifik eksergi c ($/kWh atau Rp/kWh); laju eksergi X_dot (kW) (Bejan et al., 1996; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>C_dot = c * X_dot (dengan X_dot dalam kW dan c dalam mata uang/kWh agar langsung berdimensi mata uang/jam).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu pabrik membayar gas alam Rp150.000/MMBtu (≈ Rp492/kWh eksergi pada phi_f = 1,04). Untuk menyuplai X_dot_F = 1.000 kW eksergi ke boiler, biaya aliran bahan bakar adalah C_dot_F = 1.000 * Rp492 = Rp492.000/jam. Jika boiler hanya menghasilkan X_dot_P = 350 kW eksergi uap (tanpa menghitung biaya investasi modal dulu), biaya bahan bakar uap naik menjadi Rp492.000/350 = Rp1.406/kWh eksergi! Latihan: hitung biaya bahan bakar per kWh listrik pada pembangkit dengan eta_ex = 40%.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya pengantar konseptual; optimasi eksergoekonomi detail dan iterasi desain berada di luar cakupan seri ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh neraca eksergi fisik Bab 4–16 dengan bahasa biaya manajemen.</p>

  <h4>Kesalahan umum</h4>
  <p>Membebankan biaya uap buang tekanan rendah dan daya listrik secara proporsional terhadap kW energi (Hukum I).</p>

  </details>

  <details>
  <summary><h3>B. Persamaan Neraca Biaya Tingkat Komponen (C_P = C_F + Z)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun persamaan neraca biaya dasar untuk satu komponen termal yang menggabungkan biaya aliran masuk, keluaran, dan biaya modal investasi Z_dot.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum sum(C_dot_out) + C_dot_W = sum(C_dot_in) + C_dot_Q + Z_dot.</li>
    <li>Makna Z_dot sebagai laju biaya kapital, operasi, dan perawatan (O&amp;M) per jam operasi.</li>
    <li>Penyederhanaan menjadi bentuk produk-bahan bakar: c_P*X_dot_P = c_F*X_dot_F + Z_dot.</li>
    <li>Konsekuensi kenaikan biaya spesifik eksergi dari hulu ke hilir rantai konversi (c_P > c_F).</li>
    <li>Pengaruh jam operasi tahunan terhadap besarnya Z_dot per jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju biaya kapital-OM Z_dot (mata uang/jam); biaya spesifik produk c_P dan bahan bakar c_F (mata uang/kWh) (Bejan et al., 1996; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung c_P = (c_F * X_dot_F + Z_dot) / X_dot_P. Langkah: (1) pastikan semua suku dalam mata uang/jam; (2) periksa X_dot_P > 0; (3) bandingkan kenaikan (c_P - c_F) akibat modal vs akibat destruksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah turbin memiliki X_dot_F = 1.200 kW dengan c_F = Rp1.200/kWh, biaya modal-OM Z_dot = Rp180.000/jam, dan menghasilkan daya listrik X_dot_P = 1.000 kW. Biaya aliran bahan bakar = Rp1.440.000/jam; total biaya produk = Rp1.440.000 + Rp180.000 = Rp1.620.000/jam, sehingga biaya listrik keluar turbin adalah c_P = Rp1.620/kWh. Latihan: hitung c_P baru jika efisiensi turbin turun sehingga X_dot_P menjadi 900 kW pada X_dot_F dan Z_dot tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode depresiasi pajak, amortisasi kompleks, atau persamaan bantu (auxiliary equations) sistem banyak cabang.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 17.A ke analisis satu perangkat agar siap menghitung biaya destruksi di Subbab 17.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi biaya investasi tahunan dengan jam operasi efektif setahun saat menghitung Z_dot per jam.</p>

  </details>

  <details>
  <summary><h3>C. Mengkuantifikasi Biaya Destruksi Eksergi (C_D = c_F * X_dot_D)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan kilowatt destruksi eksergi menjadi angka uang yang terbuang setiap jam atau setiap tahun operasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus sederhana biaya destruksi eksergi: C_dot_D,k = c_F,k * X_dot_D,k.</li>
    <li>Mengapa destruksi di hilir rantai (dekat listrik akhir) lebih mahal per kW daripada destruksi di hulu bahan bakar.</li>
    <li>Konversi laju biaya destruksi per jam menjadi biaya kerugian tahunan.</li>
    <li>Penggunaan C_dot_D untuk membandingkan kelayakan proyek perbaikan (misal ganti isolasi atau bersihkan penukar kalor).</li>
    <li>Peringatan: C_dot_D menggambarkan biaya tersembunyi akibat ireversibilitas, bukan tagihan akuntansi tambahan di luar C_dot_F.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju biaya destruksi eksergi C_dot_D (mata uang/jam); biaya destruksi tahunan (mata uang/tahun) (Bejan et al., 1996; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>C_dot_D,k = c_F,k * X_dot_D,k. Untuk biaya tahunan, kalikan dengan jumlah jam operasi penuh efektif t_op (jam/tahun).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada boiler (c_F = Rp500/kWh) terjadi destruksi 400 kW sehingga C_dot_D,boiler = 400*Rp500 = Rp200.000/jam. Pada motor listrik hilir (c_F = Rp1.500/kWh) terjadi destruksi 100 kW sehingga C_dot_D,motor = 100*Rp1.500 = Rp150.000/jam — hampir setara secara uang walau kW-nya hanya seperempat dari destruksi boiler! Latihan: hitung biaya destruksi tahunan (t_op = 7.500 jam/tahun) untuk kedua komponen tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar evaluasi biaya; tidak menghitung faktor exergoeconomic (f_k) maupun optimasi parameter iteratif penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung temuan destruksi eksergi fisik (Bab 6–14) dengan bahasa finansial pengambil keputusan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan C_dot_D dan C_dot_F sebagai total biaya produksi, yang merupakan penghitungan ganda karena biaya destruksi sudah terkandung di dalam C_dot_F.</p>

  </details>

  <details>
  <summary><h3>D. Indikator Trade-Off Modal vs Destruksi pada Keputusan Pengadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan cara membaca keseimbangan sederhana antara membeli alat murah namun boros eksergi vs alat mahal yang hemat eksergi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola umum: biaya kapital Z_dot naik ketika X_dot_D diturunkan (misal penukar kalor lebih luas atau motor IE4).</li>
    <li>Evaluasi total biaya tahunan (annualized cost) = Z_dot_tahunan + C_dot_energi_tahunan.</li>
    <li>Pengertian waktu balik modal sederhana (simple payback) dari selisih penghematan C_dot_D.</li>
    <li>Pengaruh fluktuasi harga bahan bakar atau tarif listrik terhadap titik optimum.</li>
    <li>Batas akurasi analisis pengantar tanpa bunga majemuk (time value of money).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya investasi awal tambahan Delta I (mata uang); penghematan energi tahunan Delta C_tahunan (mata uang/tahun); payback sederhana PB (tahun) (Bejan et al., 1996).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>PB = Delta I / Delta C_tahunan. Pastikan pembandingan dilakukan pada umur ekonomis dan jam operasi yang sebanding.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penukar kalor A berharga Rp300 juta dengan destruksi eksergi 80 kW; penukar kalor B berharga Rp420 juta (Delta I = Rp120 juta) menekan destruksi menjadi 60 kW (hemat 20 kW). Jika c_F = Rp600/kWh dan t_op = 7.000 jam/tahun, penghematan = 20*600*7.000 = Rp84 juta/tahun, sehingga payback sederhana PB = 120/84 = 1,43 tahun. Latihan: hitung ulang PB jika harga bahan bakar turun menjadi Rp400/kWh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis arus kas terdiskonto (NPV, IRR) atau optimasi multi-variabel termoekonomi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup analisis kuantitatif biaya di Bab 17 sebelum penyusunan audit terpadu Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih peralatan termal semata-mata berdasarkan harga beli terendah tanpa menghitung biaya destruksi eksergi selama 10 tahun operasi.</p>

  </details>

  <details>
  <summary><h3>E. Batas Penerapan Analisis Termoekonomi Pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan secara jujur apa yang bisa disimpulkan dari analisis termoekonomi pengantar dan kapan studi exergoeconomics penuh diperlukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hal yang tercakup: biaya spesifik eksergi komponen tunggal, pemeringkatan C_dot_D, perbandingan opsi biner.</li>
    <li>Hal di luar cakupan: metode iteratif full SPECO, matriks F/P multi-komponen, faktor f_k dan r_k, optimasi nonlinear.</li>
    <li>Ketidakpastian estimasi harga bahan bakar jangka panjang dan suku bunga.</li>
    <li>Pertimbangan non-ekonomi: keselamatan operasi, emisi lingkungan, ketersediaan suku cadang.</li>
    <li>Rekomendasi rujukan lanjutan bagi pembaca yang ingin mendalami optimasi exergoeconomic.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan termoekonomi pengantar vs exergoeconomics detail (Bejan et al., 1996; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan termoekonomi pengantar untuk penyaringan awal proyek penghematan energi; rujuk metodologi formal Bejan et al. (1996) bila merancang pembangkit baru bernilai investasi besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada audit pabrik menengah berbahan bakar gas Rp500/kWh eksergi, tiga proyek awal (perbaikan kebocoran udara 20 kW, economizer 120 kW, VFD kipas 15 kW) menghemat total 155 kW kontinu. Dengan operasi 7.000 jam/tahun, penghematan kotor mencapai 155*500*7.000 = Rp542,5 juta/tahun sebelum biaya modal; proyek berbiaya total di bawah Rp1 miliar langsung memberi payback sederhana < 1,84 tahun tanpa perlu iterasi optimasi SPECO penuh. Latihan: susun tiga batas asumsi yang wajib dicantumkan di laporan ketika mempresentasikan angka C_dot_D kepada direktur keuangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Secara tegas membatasi buku ini dari optimasi eksergoekonomi detail sesuai Batas Cakupan seri.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan menyiapkan sintesis akhir serta protokol audit terpadu pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap angka biaya destruksi pengantar sebagai hasil optimasi matematis final tanpa mempertimbangkan ketidakpastian harga energi dan modal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Audit Eksergi Terpadu, Prioritas Perbaikan, dan Batas Metode</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum alur kerja audit eksergi dari pengumpulan data lapangan hingga penyusunan rekomendasi prioritas perbaikan, menyertakan analisis ketidakpastian pengukuran, dan menegaskan batas metode eksergi.</p>

  <details>
  <summary><h3>A. Alur Kerja Langkah demi Langkah Audit Eksergi Fasilitas Industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur operasional standar (SOP) pelaksanaan audit eksergi mulai dari survei diagram alir proses (PFD) hingga validasi neraca.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: pemetaan batas kontrol pabrik, PFD, dan penetapan keadaan mati (T_0, P_0).</li>
    <li>Tahap 2: pengumpulan data operasi tunak (T, P, m_dot, daya listrik, konsumsi bahan bakar).</li>
    <li>Tahap 3: verifikasi penutupan neraca massa dan Hukum Pertama sebelum masuk ke Hukum Kedua.</li>
    <li>Tahap 4: perhitungan psi, X_dot_F, X_dot_P, X_dot_D, X_dot_L, eta_ex, dan diagram Grassmann.</li>
    <li>Tahap 5: pemeringkatan peluang perbaikan dan pelaporan eksekutif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram alir proses PFD; neraca massa-energi dasar; toleransi penutupan neraca (misal < ±3% data lapangan) (ASME PTC 4, 2013; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan audit secara bertingkat: jangan menghitung eksergi sebelum neraca massa dan energi tertutup secara wajar, karena galat pengukuran laju aliran akan langsung berlipat pada nilai X_dot_dest.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada audit pabrik kertas dengan pasokan uap boiler 10,0 kg/s, jika flowmeter distribusi hilir hanya membaca 9,2 kg/s (selisih neraca massa 0,8 kg/s atau 8,0%), periksa kebocoran steam trap atau kalibrasi orifis terlebih dahulu sebelum mempublikasikan tabel destruksi; galat 0,8 kg/s pada uap ber-psi = 900 kJ/kg akan menciptakan 'destruksi semu' sebesar 720 kW. Latihan: susun daftar 6 instrumen ukur utama yang wajib dikalibrasi sebelum audit eksergi siklus uap.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada metodologi audit termodinamika; tidak membahas protokol K3 memasuki ruang terbatas atau inspeksi bejana tekan (Dincer &amp; Rosen, 2021).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Bab 1–17 menjadi satu panduan eksekusi lapangan.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung destruksi eksergi dari data lapangan mentah tanpa memeriksa penutupan neraca massa dan energi terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>B. Ketidakpastian Pengukuran dan Perambatan Galat pada Nilai Eksergi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung bagaimana ketidakpastian sensor temperatur, tekanan, dan aliran massa merambat ke angka X_dot_dest dan efisiensi eksergi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus perambatan galat akar jumlah kuadrat (RSS) Kline–McClintock untuk dua atau lebih variabel bebas.</li>
    <li>Mengapa perhitungan X_dot_dest sebagai selisih kecil dari dua angka besar sangat rentan terhadap galat sensor.</li>
    <li>Sensitivitas tinggi penukar kalor dan chiller saat Delta T kecil (misal 5 °C) terhadap bias sensor ±0,5 °C.</li>
    <li>Cara menyajikan nilai eksergi disertai pita ketidakpastian (misal 84,2% ± 1,8%).</li>
    <li>Langkah praktis mengurangi galat: pencocokan pasangan sensor Delta T.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakpastian ukur u_x; ketidakpastian gabungan u_R (metode RSS); selisih temperatur Delta T (K) (Moran et al., 2018; Bejan, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>u_R = sqrt( sum( (dR/dx_i * u_xi)^2 ) ). Pada kasus beda temperatur kecil, uji dampak pergeseran ±u_T terhadap Delta T dan psi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada chiller dengan beda temperatur air dingin Delta T = 5,0 °C, jika masing-masing sensor masuk dan keluar memiliki ketidakpastian ±0,5 °C, maka ketidakpastian Delta T adalah sqrt(0,5^2 + 0,5^2) = ±0,71 °C (galat relatif 14,1%!). Akibatnya perhitungan beban dan X_dot_dest menjadi sangat kabur. Latihan: hitung persen galat relatif Delta T jika sensor ditingkatkan akurasinya menjadi ±0,1 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan pendekatan RSS linear tingkat dasar tanpa simulasi Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur verifikasi audit lapangan Subbab 18.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan efisiensi eksergi hingga dua angka di belakang koma (misal 43,78%) padahal ketidakpastian sensor aliran massa mencapai ±5%.</p>

  </details>

  <details>
  <summary><h3>C. Matriks Prioritas Perbaikan Berdasarkan Potensi Eksergi dan Kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan besarnya destruksi (X_dot_D), rasio biaya (C_dot_D), dan kemudahan implementasi teknis ke dalam matriks keputusan prioritas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan tindakan tanpa biaya/biaya rendah (tuning excess air, perbaiki kebocoran, pembersihan kerak) vs investasi besar.</li>
    <li>Pengelompokan kuadran matriks: X_dot_D tinggi vs mudah diperbaiki (quick wins).</li>
    <li>Mengapa boiler memiliki X_dot_D tertinggi namun sebagian besar bersifat tak terhindarkan secara teknologi.</li>
    <li>Menghindari perangkap 'memperbaiki hal kecil' yang eta_ex-nya rendah tetapi kW-nya sangat kecil.</li>
    <li>Penyusunan peta jalan implementasi jangka pendek (0–1 tahun) dan menengah (1–3 tahun).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Potensi perbaikan eksergi IP_k (kW); estimasi payback PB (tahun); skor kelayakan teknis (Dincer &amp; Rosen, 2021; Kotas, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Plot setiap temuan audit pada sumbu (penghematan tahunan estimasi) vs (kemudahan implementasi / biaya investasi) untuk memilih 3–5 tindakan pertama yang realistis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada audit fasilitas industri, perbaikan kebocoran udara bertekanan (hemat 20 kW listrik, biaya kecil, PB < 6 bulan) mengalahkan proyek penggantian pompa baru (hemat 3 kW, PB 6 tahun), meskipun efisiensi pompa semula lebih rendah dari standar. Latihan: urutkan prioritas dari tiga proyek (perbaikan isolasi pipa uap 15 kW/PB 0,8 thn; penggantian motor 4 kW/PB 4 thn; pemasangan economizer 120 kW/PB 2,2 thn).</p>

  <h4>Batas Cakupan</h4>
  <p>Keputusan strategis korporasi akhir tetap berada di luar lingkup analisis termodinamika semata.</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan hasil Bab 8.D dan Bab 17.C menjadi rencana aksi operasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun daftar prioritas hanya dengan mengurutkan nilai X_dot_D terbesar tanpa membedakan destruksi yang dapat dihindari dari yang tak terhindarkan.</p>

  </details>

  <details>
  <summary><h3>D. Batas Metodologi Eksergi dan Peran Pendampingan Analisis Lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum aspek kinerja sistem rekayasa yang tidak ditangkap oleh angka eksergi agar analisis tidak menjadi sepihak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksergi tidak mengukur keandalan mekanis, ketersediaan (availability operasional), atau umur fatik.</li>
    <li>Eksergi tidak secara otomatis menangkap toksisitas lingkungan, emisi NOx/partikulat, atau jejak air.</li>
    <li>Kebutuhan mengombinasikan analisis eksergi dengan audit K3, analisis keekonomian penuh, dan analisis dampak lingkungan (LCA).</li>
    <li>Kapan Hukum Pertama sudah memadai (misal menghitung kapasitas listrik pemanas atau neraca massa uap).</li>
    <li>Sikap rekayasa seimbang: eksergi sebagai kompas kualitas energi, bukan satu-satunya kriteria desain.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kinerja multi-kriteria: termodinamika, ekonomi, lingkungan, keselamatan (Dincer &amp; Rosen, 2021; Moran et al., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum memutuskan desain akhir, uji solusi berefisiensi eksergi tertinggi terhadap empat gerbang: (1) batas keselamatan &amp; material, (2) kepatuhan emisi, (3) keandalan operasi, dan (4) kelayakan finansial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menurunkan temperatur gas buang boiler (m_dot = 10 kg/s, c_p = 1,08 kJ/kg·K, T_0 = 298 K) dari 150 °C (423 K, X_dot_L = 222,7 kW) ke 60 °C (333 K, X_dot_L = 19,2 kW) memang memangkas rugi eksergi sebesar 203,5 kW. Namun jika bahan bakar mengandung sulfur tinggi (titik embun asam ~135 °C), korosi asam akan merusak saluran dalam hitungan bulan dan menimbulkan risiko kebocoran gas berbahaya sehingga suhu buang aman dijaga di atas 140 °C. Latihan: sebutkan satu kasus di industri di mana pilihan dengan eta_ex lebih rendah justru merupakan keputusan teknik yang lebih bijak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode kuantifikasi LCA lengkap atau analisis keandalan RAM.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan batas keilmuan buku sebelum daftar periksa akhir pada Subbab 18.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan efisiensi eksergi maksimum sebagai satu-satunya tujuan absolut perancangan sistem rekayasa.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Penutupan dan Pemetaan Sumber Rujukan Lanjutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan checklist verifikasi akhir bagi pembaca setelah menuntaskan audit eksergi dan memetakan jalur bacaan lanjutan sesuai bidang spesialisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Checklist teknis akhir: konsistensi T_0/P_0, satuan SI, pemeriksaan X_dot_dest >= 0, pemisahan loss vs destruction.</li>
    <li>Rangkuman keterkaitan ke buku tetangga dalam rumpun Termodinamika Teknik.</li>
    <li>Jalur pendalaman eksergi kimia dan proses reaktif (literatur Szargut et al., 1988).</li>
    <li>Jalur pendalaman optimasi exergoeconomic dan desain termal lanjut (Bejan et al., 1996).</li>
    <li>Penutup sintesis: menerjemahkan kualitas energi menjadi keputusan efisiensi nyata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa verifikasi mutu 8 butir; peta literatur inti (Çengel et al., 2019; Moran et al., 2018; Bejan, 2016; Dincer &amp; Rosen, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan tinjauan akhir satu per satu terhadap 8 butir: (1) batas kontrol jelas; (2) T_0 &amp; P_0 tertulis; (3) neraca massa/energi tertutup; (4) satuan konsisten; (5) semua X_dot_dest >= 0; (6) eta_ex memakai definisi rasional; (7) catatan ketidakpastian tersedia; (8) batas non-reaktif dinyatakan eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penerapan checklist 8 butir pada contoh siklus Rankine Bab 14.A (X_dot_F = 104 MW, W_dot_net = 32 MW, boiler D = 52 MW, turbin D = 7 MW, kondensor D = 9 MW, pompa D = 0,5 MW, rugi cerobong = 3,5 MW) langsung memverifikasi neraca tertutup: 32 + 52 + 7 + 9 + 0,5 + 3,5 = 104,0 MW (selisih 0,0%), seluruh X_dot_dest >= 0, dan efisiensi rasional pabrik 32/104 = 30,8%. Latihan: susun satu halaman ringkasan eksekutif hasil audit eksergi lengkap dengan satu rekomendasi utama dan estimasi penghematan tahunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian 18 bab buku; pengembangan perangkat lunak optimasi otomatis dan kimia reaktor tetap berada di luar cakupan seri ini.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh alur belajar dari Bab 1 hingga Bab 18 menjadi pegangan praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan laporan eksergi tanpa menyatakan definisi efisiensi (universal vs rasional) dan nilai lingkungan referensi yang dipakai.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>ASHRAE. (2021). <em>ASHRAE Handbook—Fundamentals</em>. American Society of Heating, Refrigerating and Air-Conditioning Engineers.</li>
  <li>ASME PTC 4. (2013). <em>Fired Steam Generators — Performance Test Codes</em>. American Society of Mechanical Engineers.</li>
  <li>Bejan, A. (2016). <em>Advanced Engineering Thermodynamics</em> (4th ed.). John Wiley &amp; Sons. ISBN: 978-1-119-05209-8.</li>
  <li>Bejan, A., Tsatsaronis, G., &amp; Moran, M. (1996). <em>Thermal Design and Optimization</em>. John Wiley &amp; Sons. ISBN: 978-0-471-58467-4.</li>
  <li>Çengel, Y. A., Boles, M. A., &amp; Kanoğlu, M. (2019). <em>Thermodynamics: An Engineering Approach</em> (9th ed.). McGraw-Hill Education. ISBN: 978-1-260-09268-4.</li>
  <li>Dincer, I., &amp; Rosen, M. A. (2021). <em>Exergy: Energy, Environment and Sustainable Development</em> (3rd ed.). Elsevier. ISBN: 978-0-12-824372-5.</li>
  <li>Kotas, T. J. (2013). <em>The Exergy Method of Thermal Plant Analysis</em>. Butterworth-Heinemann. ISBN: 978-0-408-01350-5 (eBook: 978-1-4831-0036-4).</li>
  <li>Moran, M. J., Shapiro, H. N., Boettner, D. D., &amp; Bailey, M. B. (2018). <em>Fundamentals of Engineering Thermodynamics</em> (9th ed.). John Wiley &amp; Sons. ISBN: 978-1-119-39138-8.</li>
  <li>Szargut, J., Morris, D. R., &amp; Steward, F. R. (1988). <em>Exergy Analysis of Thermal, Chemical, and Metallurgical Processes</em>. Hemisphere Publishing. ISBN: 978-0-89116-574-3.</li>
</ul>
