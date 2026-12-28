<h1>Generator DC: Seri, Shunt, dan Kompon</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Generator seri (arus tinggi); shunt (tegangan konstan); kompon (kombinasi); karakteristik beban; self-excited vs separately excited. TIDAK membahas generator sinkron (di rumpun Mesin Sinkron dan Generator (Mesin Listrik, Motor, dan Transformator))</p>

<p><strong>Sumber Acuan Utama:</strong></p>
<ul>
<li>[S1] Chapman, S. J. (2012). <em>Electric Machinery Fundamentals</em> (5th ed.). McGraw-Hill.</li>
<li>[S2] IEEE Std 113-1985. <em>IEEE Guide: Test Procedures for Direct-Current Machines</em>. IEEE. https://www.scribd.com/document/799752277/IEEE-std-113-1985</li>
<li>[S3] IEC 60034-1:2017. <em>Rotating Electrical Machines - Part 1: Rating and Performance</em>. IEC.</li>
<li>[S4] IEEE Std 45. <em>Recommended Practice for Electrical Installations on Shipboard</em>. IEEE. https://imlive.s3.amazonaws.com/Federal%20Government/ID124552272918263419272917492654902250151/IEEE.pdf</li>
<li>[S5] Arab Academy for Science, Technology &amp; Maritime Transport (2015). <em>Electrical Machines I: DC Generator Connections and Magnetization Curve</em>. https://www.aast.edu/pheed/staffadminview/pdf_retreive.php?url=45_16255_EE321_2015_1__1_1_week_7_8.pdf&amp;stafftype=staffcourses</li>
<li>[S6] Al-Mustaqbal University College (2024). <em>Characteristics of DC Generator</em>. https://uomus.edu.iq/img/lectures21/MUCLecture_2024_31618557.pdf</li>
<li>[S7] NIT Education (2021). <em>Generator Characteristics (Chapter 28)</em>. https://nit-edu.org/wp-content/uploads/2021/09/ch-28-Generator-characteristics.pdf</li>
<li>[S8] University of Diyala. <em>Characteristics of D.C. Generators</em>. https://engineering.uodiyala.edu.iq/uploads/%D9%85%D8%B9%D9%84%D9%88%D9%85%D8%A7%D8%AA%20%D8%A7%D9%84%D8%A7%D9%82%D8%B3%D8%A7%D9%85/%D9%82%D8%B3%D9%85%20%D8%A7%D9%84%D8%A7%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D9%83/%D8%A7%D9%84%D9%85%D8%AD%D8%A7%D8%B6%D8%B1%D8%A7%D8%AA/%D8%A7%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9%20%D8%A7%D9%84%D8%AB%D8%A7%D9%86%D9%8A%D8%A9/02_ElectricalPowerAndMachines/ELECTRICAL%20MACHINES-2.pdf</li>
</ul>



<details>
<summary><h2>Bab 1: Fondasi, Persamaan GGL, dan Klasifikasi Generator DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan prinsip pembangkitan tegangan searah dan klasifikasi topologi eksitasi generator DC sebagai dasar analitis seluruh buku.</p>
  <details>
  <summary><h3>A. Persamaan Dasar GGL Jangkar (E_g)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antara fluks kutub, jumlah konduktor, kecepatan putar, dan jalur paralel jangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar gaya gerak listrik (GGL) induksi E_g generator DC dari parameter konstruksi dan kecepatan putarnya.</p>
  <h4>Poin bahasan</h4><p>Hukum Faraday menghasilkan GGL rata-rata per konduktor sebanding dengan laju pemotongan fluks magnetik per kutub. Sumber: [S1] Chapman 2012.<br/>Persamaan baku generator DC adalah E_g = (P x Phi x Z x N) / (60 x A) dalam satuan Volt. Sumber: [S6] Al-Mustaqbal 2024.<br/>Konstanta konstruksi mesin K = (P x Z) / (60 x A) menyederhanakan analisis menjadi E_g = K x Phi x N. Sumber: [S5] AAST 2015.<br/>Pada belitan gelung (lap), jumlah jalur paralel A sama dengan jumlah kutub P; pada belitan gelombang (wave), A selalu bernilai 2. Sumber: [S1] Chapman 2012.</p>
  <h4>Definisi &amp; notasi</h4><p>E_g adalah GGL induksi jangkar (V), P jumlah kutub, Phi fluks per kutub (Wb), Z jumlah total konduktor aktif, N kecepatan (rpm), dan A jumlah jalur paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan A dari jenis belitan (lap: A = P; wave: A = 2). 2) Substitusi ke E_g = (P x Phi x Z x N) / (60 x A). 3) Verifikasi perubahan kecepatan proporsional E_g2 / E_g1 = (Phi_2 x N_2) / (Phi_1 x N_1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator DC 4 kutub belitan gelombang (A = 2) memiliki Z = 480 konduktor, Phi = 0,025 Wb, dan diputar pada N = 1.200 rpm. Maka E_g = (4 x 0,025 x 480 x 1.200) / (60 x 2) = 57.600 / 120 = 480,0 V. Latihan: Hitung E_g apabila rotor yang sama diikat ulang menjadi belitan lap (A = 4) pada kecepatan 1.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan hukum Maxwell diferensial atau perancangan alur laminasi jangkar.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi kurva magnetisasi Bab 2 dan seluruh perhitungan regulasi tegangan Bab 4 hingga Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan A = P untuk belitan gelombang sehingga hasil tegangan terhitung meleset sebesar faktor P/2.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Daya dan Rangkaian Ekivalen Generator</h3></summary>
  <p><strong>Catatan:</strong> Membedakan arah arus jangkar dan polaritas jatuh tegangan antara mode generator dan motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan tegangan terminal V_t = E_g - I_a R_a - V_brush dan neraca daya konversi mekanis ke listrik.</p>
  <h4>Poin bahasan</h4><p>Pada mode generator, arus jangkar I_a mengalir keluar dari terminal positif sehingga tegangan terminal V_t lebih kecil dari E_g. Sumber: [S1] Chapman 2012.<br/>Jatuh tegangan sikat arang karbon umumnya dimodelkan konstan sekitar 2,0 V total (1,0 V per sikat positif dan negatif). Sumber: [S2] IEEE Std 113-1985.<br/>Daya elektromagnetik yang dikonversi adalah P_conv = E_g x I_a = T_ind x omega dalam satuan Watt. Sumber: [S5] AAST 2015.<br/>Panjang jalur sikat dan perubahan resistansi tembaga terhadap suhu wajib diperhitungkan pada verifikasi beban penuh. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>V_t adalah tegangan terminal (V), I_a arus jangkar (A), R_a resistansi jangkar total (Ohm), dan V_brush jatuh tegangan kontak sikat (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan arus jangkar I_a dari beban dan arus medan. 2) Hitung jatuh tegangan total Delta V = I_a x R_a + V_brush. 3) Hitung V_t = E_g - Delta V dan daya konversi P_conv = E_g x I_a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator dengan E_g = 232,0 V, R_a = 0,20 Ohm, dan V_brush = 2,0 V memasok arus jangkar I_a = 50 A. Tegangan terminal V_t = 232,0 - (50 x 0,20) - 2,0 = 220,0 V. Daya konversi P_conv = 232,0 x 50 = 11.600 W. Latihan: Jika arus jangkar naik menjadi 80 A pada E_g tetap, berapa tegangan terminal baru dan rugi tembaga jangkarnya?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan transien induktansi L_a dI_a/dt saat hubung singkat mendadak.</p>
  <h4>Keterkaitan</h4><p>Digunakan di setiap analisis karakteristik internal dan eksternal pada Bab 5, Bab 7, Bab 9, dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan jatuh tegangan I_a R_a ke V_t dengan tanda negatif (seperti rumus motor) sehingga E_g terbaca lebih kecil dari V_t.</p>
  </details>
  <details>
  <summary><h3>C. Taksonomi Eksitasi: Terpisah vs Eksitasi Sendiri</h3></summary>
  <p><strong>Catatan:</strong> Memetakan pohon klasifikasi generator DC berdasarkan sumber arus belitan medan stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan arsitektur rangkaian dan keunggulan operasional generator penguatan terpisah terhadap seri, shunt, dan kompon.</p>
  <h4>Poin bahasan</h4><p>Generator penguatan terpisah (separately excited) memperoleh arus medan I_f dari sumber DC eksternal independen seperti baterai atau penyearah. Sumber: [S5] AAST 2015.<br/>Generator eksitasi sendiri (self-excited) menyuplai belitan medan langsung dari tegangan terminal jangkarnya sendiri melalui sisa magnetisme kutub. Sumber: [S6] Al-Mustaqbal 2024.<br/>Klasifikasi eksitasi sendiri meliputi generator shunt (paralel), generator seri, dan generator kompon (gabungan seri dan shunt). Sumber: [S4] IEEE Std 45.<br/>Topologi kompon selanjutnya terbagi menjadi sambungan shunt pendek (short-shunt) dan shunt panjang (long-shunt) serta eksitasi kumulatif atau diferensial. Sumber: [S1] Chapman 2012.</p>
  <h4>Definisi &amp; notasi</h4><p>I_f adalah arus medan (A), I_sh arus medan shunt (A), I_se arus medan seri (A), dan I_L arus beban eksternal (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa apakah belitan medan terhubung ke sumber luar (terpisah) atau ke terminal jangkar (sendiri). 2) Identifikasi hubungan paralel (shunt), seri, atau keduanya (kompon). 3) Terapkan Hukum Kirchhoff Arus (KCL) sesuai topologi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah generator memiliki dua belitan medan: R_sh = 110 Ohm dan R_se = 0,05 Ohm. Pada mode shunt panjang V_t = 220 V dan beban I_L = 40 A, arus shunt adalah I_sh = 220 / 110 = 2,0 A sehingga arus jangkar sekaligus arus medan seri menjadi I_a = I_se = 40 + 2,0 = 42,0 A. Latihan: Gambarkan secara naratif perbedaan jalur arus I_se pada sambungan shunt pendek dibanding shunt panjang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas generator magnet permanen (PMDC) ukuran mikro.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan yang mengarahkan pembahasan mendalam Bab 4 (terpisah), Bab 6 (shunt), Bab 8 (seri), dan Bab 10 (kompon).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan arus jangkar I_a dengan arus beban I_L pada generator shunt dan kompon sehingga mengabaikan konsumsi arus eksitasi I_sh.</p>
  </details>
  <details>
  <summary><h3>D. Peran Penggerak Mula dan Kestabilan Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh penurunan kecepatan (droop) penggerak mula mekanis terhadap keluaran listrik generator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efek penurunan rpm turbin atau mesin diesel dari kondisi tanpa beban ke beban penuh terhadap GGL E_g.</p>
  <h4>Poin bahasan</h4><p>Generator DC praktis digerakkan oleh penggerak mula (prime mover) seperti mesin diesel, turbin uap, atau motor induksi yang memiliki regulasi kecepatan mekanis. Sumber: [S1] Chapman 2012.<br/>Penurunan kecepatan (speed droop) tipikal penggerak mula sebesar 2 persen hingga 5 persen menurunkan E_g secara linear pada fluks tetap. Sumber: [S3] IEC 60034-1:2017.<br/>Pada generator eksitasi sendiri, penurunan kecepatan turut memperlemah arus medan dan memperparah jatuh tegangan terminal. Sumber: [S7] NIT Education 2021.<br/>Uji karakteristik standar mewajibkan pencatatan rpm aktual di setiap titik beban untuk normalisasi data ke kecepatan nominal. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>N_0 adalah kecepatan tanpa beban (rpm), N_FL kecepatan beban penuh (rpm), dan SR_pm regulasi kecepatan penggerak mula (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung SR_pm = ((N_0 - N_FL) / N_FL) x 100 persen. 2) Pada fluks konstan, hitung E_g,FL = E_g,0 x (N_FL / N_0). 3) Evaluasi selisih tegangan akibat speed droop sebelum memperhitungkan I_a R_a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator penguatan terpisah membangkitkan E_g,0 = 240,0 V pada 1.500 rpm tanpa beban. Saat beban penuh, kecepatan diesel turun menjadi 1.440 rpm (speed droop 4,17 persen). Maka pada fluks tetap, E_g,FL = 240,0 x (1.440 / 1.500) = 230,4 V (turun 9,6 V murni akibat kecepatan). Latihan: Jika regulasi kecepatan dijaga hanya 1,5 persen dari 1.500 rpm, hitung nilai E_g,FL pada fluks tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika governor hidrolik atau kontrol injeksi bahan bakar mesin diesel.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan sifat mekanis penggerak mula ke penurunan kurva eksternal Bab 5 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kecepatan rotor selalu konstan 100 persen saat menguji regulasi tegangan generator berpenggerak mesin bakar.</p>
  </details>
  <details>
  <summary><h3>E. Definisi Standar Regulasi Tegangan (VR)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan metrik baku untuk membandingkan kekakuan tegangan antara generator seri, shunt, dan kompon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase regulasi tegangan (VR) dan menafsirkan makna nilai positif, nol, serta negatif.</p>
  <h4>Poin bahasan</h4><p>Regulasi tegangan (Voltage Regulation, VR) didefinisikan sebagai perubahan tegangan dari tanpa beban ke beban penuh dibagi tegangan beban penuh. Sumber: [S1] Chapman 2012.<br/>Generator shunt dan terpisah memiliki VR positif karena tegangan terminal turun saat arus beban bertambah. Sumber: [S6] Al-Mustaqbal 2024.<br/>Generator kompon datar (flat-compounded) dirancang memiliki VR mendekati 0 persen, sedangkan kompon lebih (over-compounded) menghasilkan VR negatif. Sumber: [S4] IEEE Std 45.<br/>IEC 60034-1 menetapkan batas toleransi tegangan dan metode pelaporan performa termal pada titik rating S1 kontinu. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>V_NL adalah tegangan terminal tanpa beban (V), V_FL tegangan terminal beban penuh (V), dan VR adalah persentase regulasi tegangan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur V_NL pada I_L = 0 dan kecepatan nominal. 2) Ukur V_FL pada I_L = I_rated dan suhu kerja stabil. 3) Hitung VR = ((V_NL - V_FL) / V_FL) x 100 persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt memiliki V_NL = 231,0 V dan V_FL = 220,0 V. Regulasi tegangannya adalah VR = ((231,0 - 220,0) / 220,0) x 100 = 5,00 persen. Sebaliknya, generator over-compounded dengan V_NL = 220,0 V dan V_FL = 235,0 V memiliki VR = ((220,0 - 235,0) / 235,0) x 100 = -6,38 persen. Latihan: Tentukan nilai V_NL jika sebuah generator ber-rating 110 V memiliki regulasi tegangan +8,0 persen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas indeks regulasi tegangan dinamis transien akibat pelepasan beban mendadak (load rejection).</p>
  <h4>Keterkaitan</h4><p>Menjadi indikator pembanding utama lintas seluruh topologi generator pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membagi selisih tegangan dengan V_NL alih-alih V_FL yang merupakan penyebut standar untuk perhitungan VR.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kurva Magnetisasi (OCC), Saturasi, dan Reaksi Jangkar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perilaku nonlinear inti magnetik kutub generator DC serta efek distorsi dan pelemahan fluks akibat arus beban.</p>
  <details>
  <summary><h3>A. Karakteristik Rangkaian Terbuka (OCC)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan eksperimental antara arus eksitasi I_f dan GGL tanpa beban E_0 pada kecepatan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar dan menafsirkan kurva OCC termasuk bagian linear, titik lutut saturasi, dan perpotongan sumbu tegangan sisa.</p>
  <h4>Poin bahasan</h4><p>Open-Circuit Characteristic (OCC) adalah grafik E_0 terhadap arus medan I_f saat arus jangkar nol dan kecepatan rotor dijaga konstan. Sumber: [S6] Al-Mustaqbal 2024.<br/>Pada arus medan nol, tetap terukur tegangan sisa (residual voltage) kecil sekitar 2 persen hingga 5 persen tegangan nominal akibat magnetisme remanensi kutub. Sumber: [S5] AAST 2015.<br/>Di bawah titik lutut, kenaikan E_0 hampir linear terhadap I_f karena reluktansi utama berada pada celah udara. Sumber: [S1] Chapman 2012.<br/>Di atas titik lutut, baja kutub mengalami saturasi magnetik sehingga kenaikan I_f yang besar hanya menambah fluks sedikit. Sumber: [S7] NIT Education 2021.</p>
  <h4>Definisi &amp; notasi</h4><p>E_0 adalah GGL tanpa beban (V), E_res tegangan magnetisme sisa (V), dan I_f arus eksitasi medan (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jalankan generator tanpa beban pada kecepatan N_1. 2) Naikkan I_f bertahap dan catat E_0. 3) Untuk menggeser kurva OCC ke kecepatan baru N_2, kalikan seluruh nilai E_0 dengan faktor N_2 / N_1 pada setiap I_f yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada I_f = 1,5 A dan N_1 = 1.500 rpm, kurva OCC menunjukkan E_01 = 225,0 V. Apabila kecepatan penggerak mula diturunkan menjadi N_2 = 1.200 rpm pada I_f yang sama, tegangan tanpa beban baru adalah E_02 = 225,0 x (1.200 / 1.500) = 180,0 V. Latihan: Jelaskan mengapa celah udara (air gap) mendominasi kelinieran bagian bawah kurva OCC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan kurva B-H menggunakan fungsi Langevin atau metode elemen hingga.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat grafis wajib bagi analisis tegangan build-up dan resistansi kritis di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan dan menurunkan I_f secara acak saat mengambil data OCC sehingga efek histeresis mengaburkan kurva.</p>
  </details>
  <details>
  <summary><h3>B. Efek Histeresis Magnetik pada Generator</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan jalur naik dan jalur turun kurva OCC akibat memori magnetik inti besi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak histeresis terhadap tegangan sisa dan strategi pengukuran rata-rata untuk akurasi analisis.</p>
  <h4>Poin bahasan</h4><p>Saat arus medan dinaikkan dari nol, kurva OCC menaik sedikit lebih rendah dibanding kurva saat arus medan diturunkan kembali dari saturasi. Sumber: [S1] Chapman 2012.<br/>Selisih antara cabang naik dan turun disebabkan oleh energi rugi histeresis domain magnetik baja kutub. Sumber: [S2] IEEE Std 113-1985.<br/>Dalam perancangan dan kalkulasi manual, dipakai kurva rata-rata antara cabang naik dan turun agar estimasi resistansi medan lebih konsisten. Sumber: [S7] NIT Education 2021.<br/>Arah residu magnetisme kutub sangat menentukan polaritas awal tegangan yang terbangun pada generator eksitasi sendiri. Sumber: [S6] Al-Mustaqbal 2024.</p>
  <h4>Definisi &amp; notasi</h4><p>B_r adalah kerapatan fluks remanensi (T), dan H_c adalah kuat medan koersif (A/m) pada lup histeresis inti.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat E_0 saat I_f dinaikkan monoton ke nilai maksimum (E_naik). 2) Catat E_0 saat I_f diturunkan monoton ke nol (E_turun). 3) Hitung nilai representatif E_avg = (E_naik + E_turun) / 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada titik I_f = 1,0 A, pengukuran cabang naik menghasilkan E_naik = 148,0 V sedangkan cabang turun menghasilkan E_turun = 156,0 V. Nilai OCC rata-rata yang dipakai untuk desain adalah E_avg = (148,0 + 156,0) / 2 = 152,0 V (selisih histeresis 8,0 V atau 5,26 persen). Latihan: Sebutkan dua tindakan praktis yang dapat memulihkan magnetisme sisa yang hilang akibat getaran atau penyimpanan lama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penurunan model Steinmetz untuk rugi inti frekuensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kondisi prasyarat utama keberhasilan self-excitation di Bab 6 Subbab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fakta bahwa pembalikan arah putaran generator tanpa membalik sambungan medan akan menghapus magnetisme sisa.</p>
  </details>
  <details>
  <summary><h3>C. Reaksi Jangkar: Magnetisasi Silang dan Demagnetisasi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis interaksi GGM jangkar terhadap GGM kutub utama ketika arus beban mulai mengalir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung komponen lilitan ampere demagnetisasi dan magnetisasi silang akibat pergeseran sudut sikat arang.</p>
  <h4>Poin bahasan</h4><p>Arus beban yang mengalir di jangkar menciptakan medan magnet tegak lurus terhadap sumbu kutub utama (cross-magnetization). Sumber: [S1] Chapman 2012.<br/>Saturasi pada ujung kutub penarik menyebabkan penurunan fluks bersih rata-rata meskipun sikat berada pada garis netral geometris. Sumber: [S6] Al-Mustaqbal 2024.<br/>Apabila sikat digeser maju searah putaran generator sebesar sudut mekanis theta_m (derajat listrik theta_e = (P/2) x theta_m), timbul komponen demagnetisasi murni yang melemahkan kutub utama. Sumber: [S7] NIT Education 2021.<br/>Besar gaya gerak magnetik (GGM) demagnetisasi per kutub dihitung sebagai AT_d = Z x I_c x (2 theta_m / 360), di mana I_c = I_a / A. Sumber: [S8] Univ. of Diyala.</p>
  <h4>Definisi &amp; notasi</h4><p>AT_d adalah lilitan-ampere demagnetisasi per kutub (At), AT_c adalah lilitan-ampere magnetisasi silang, I_c arus per konduktor (A), dan theta_m sudut geser sikat mekanis (derajat).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung arus per konduktor I_c = I_a / A. 2) Hitung AT_d = (Z x I_c x theta_m) / 180. 3) Hitung AT_c = Z x I_c x ((1 / (2 P)) - (theta_m / 180)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator 4 kutub lap (A = 4) memiliki Z = 400 konduktor, arus jangkar I_a = 160 A (I_c = 40 A), dan sikat digeser maju theta_m = 5 derajat mekanis. Maka AT_d = (400 x 40 x 5) / 180 = 444,4 At/kutub, dan AT_c = 400 x 40 x (1/8 - 5/180) = 16.000 x 0,09722 = 1.555,6 At/kutub. Latihan: Berapa tambahan lilitan medan shunt yang dibutuhkan per kutub agar membatalkan AT_d jika I_sh = 2,5 A?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas geometri profil chamfer sepatu kutub (pole shoe) secara manufaktur.</p>
  <h4>Keterkaitan</h4><p>Menjadi penyebab langsung penurunan karakteristik internal di bawah E_0 pada Bab 5, Bab 7, dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sudut derajat listrik langsung dalam rumus berbasis derajat mekanis theta_m sehingga nilai AT_d terlalu besar sebesar faktor P/2.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi Reaksi Jangkar dengan Belitan Kompensasi dan Interpol</h3></summary>
  <p><strong>Catatan:</strong> Memahami mitigasi distorsi medan dan tegangan reaktansi komutasi pada generator beban berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan fungsi dan hubungan pengawatan belitan interpol serta belitan kompensasi seri terhadap jangkar.</p>
  <h4>Poin bahasan</h4><p>Belitan interpol (commutating poles) dipasang seri dengan jangkar di zona netral untuk membangkitkan fluks penetral tegangan reaktansi dan reaksi jangkar lokal. Sumber: [S1] Chapman 2012.<br/>Pada generator arus tinggi dengan perubahan beban sangat cepat, belitan kompensasi ditanam pada permukaan sepatu kutub secara seri dengan jangkar. Sumber: [S2] IEEE Std 113-1985.<br/>Polaritas kutub interpol pada generator harus sama dengan polaritas kutub utama berikutnya searah putaran rotor (ahead in direction of rotation). Sumber: [S6] Al-Mustaqbal 2024.<br/>Jumlah lilitan belitan kompensasi per kutub dirancang mendekati AT_comp = AT_a x (busur kutub / kisar kutub). Sumber: [S8] Univ. of Diyala.</p>
  <h4>Definisi &amp; notasi</h4><p>Z_c/kutub adalah jumlah konduktor kompensasi per kutub, alpha_p rasio busur sepatu kutub terhadap kisar kutub (umumnya 0,65 hingga 0,72).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung GGM jangkar total per kutub AT_a = (Z x I_a) / (2 x A x P). 2) Hitung kebutuhan kompensasi AT_comp = alpha_p x AT_a. 3) Tentukan jumlah lilitan seri per kutub N_comp = AT_comp / I_a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator 4 kutub lap (A = 4) memiliki Z = 640 konduktor, arus beban 200 A (I_c = 50 A), dan rasio busur kutub alpha_p = 0,70. Maka AT_a = (640 x 200) / (2 x 4 x 4) = 4.000 At/kutub. GGM kompensasi AT_comp = 0,70 x 4.000 = 2.800 At/kutub. Karena dihubungkan seri (membawa 200 A), jumlah lilitan per kutub adalah 2.800 / 200 = 14 lilitan (atau 28 konduktor sepatu kutub). Latihan: Sebutkan perbedaan urutan polaritas kutub interpol antara generator DC dan motor DC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi celah udara interpol menggunakan Black Band Test (dibahas di Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memastikan linearitas karakteristik eksternal generator seri dan kompon arus tinggi pada Bab 8 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membalik polaritas belitan interpol atau memasangnya paralel alih-alih seri dengan jangkar sehingga memperburuk percikan api saat beban meningkat.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan Jatuh Tegangan Beban: Ohmik vs Reaksi Jangkar</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis selisih antara tegangan tanpa beban E_0 dan tegangan terminal terbebani V_t secara kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontribusi terpisah dari jatuh tegangan resistansi jangkar, kontak sikat, dan kehilangan tegangan akibat reaksi jangkar.</p>
  <h4>Poin bahasan</h4><p>Selisih total E_0 - V_t pada generator penguatan terpisah terdiri atas tiga komponen: rugi ohmik I_a R_a, jatuh sikat V_brush, dan jatuh ekuivalen reaksi jangkar V_AR. Sumber: [S6] Al-Mustaqbal 2024.<br/>Pada generator shunt, terdapat efek keempat berupa penurunan arus medan I_sh akibat melemahnya V_t. Sumber: [S7] NIT Education 2021.<br/>Uji kurva karakteristik eksternal V_t vs I_L memisahkan kurva internal (E_g vs I_a) dari kurva eksternal dengan mengurangkan I_a R_a + V_brush. Sumber: [S2] IEEE Std 113-1985.<br/>Data pemisahan rugi tegangan ini penting untuk menentukan ukuran kumparan seri pada desain generator kompon. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>V_AR adalah kehilangan tegangan akibat reaksi jangkar (V), dan E_g adalah GGL internal aktual setelah dipotong reaksi jangkar (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Baca E_0 dari kurva OCC sesuai arus medan aktual. 2) Hitung E_g = V_t + I_a x R_a + V_brush. 3) Hitung kehilangan reaksi jangkar V_AR = E_0 - E_g.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt bekerja pada V_t = 200 V, I_L = 96 A, R_sh = 50 Ohm (I_sh = 4,0 A), sehingga I_a = 100 A. Resistansi jangkar R_a = 0,10 Ohm dan V_brush = 2,0 V. Dari kurva OCC, I_sh = 4,0 A seharusnya membangkitkan E_0 = 225,0 V. Maka E_g = 200 + (100 x 0,10) + 2,0 = 212,0 V, sehingga jatuh tegangan reaksi jangkar V_AR = 225,0 - 212,0 = 13,0 V. Latihan: Berapa persentase kontribusi I_a R_a dibanding V_AR terhadap penurunan tegangan total?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengukuran lokal kerapatan fluks celah udara memakai probe Hall.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori magnetik Bab 2 langsung ke pembacaan grafik karakteristik beban Bab 4 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh penurunan E_0 - V_t hanya berasal dari I_a R_a sehingga nilai R_a yang dihitung tidak cocok dengan pengukuran jembatan Ohm.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konstruksi Fisik Belitan Medan Seri, Shunt, dan Kompon</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan rancangan fisik kawat, dimensi lilitan, resistansi, serta mekanisme kendali rheostat pada tiap jenis belitan medan generator DC.</p>
  <details>
  <summary><h3>A. Desain Belitan Medan Shunt (Tegangan Tinggi, Arus Kecil)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa belitan shunt memakai banyak lilitan kawat berpenampang kecil dengan resistansi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus eksitasi, daya rugi medan shunt, dan rentang resistansi rheostat pengatur tegangan.</p>
  <h4>Poin bahasan</h4><p>Belitan shunt dipasang paralel langsung terhadap tegangan terminal sehingga harus memiliki resistansi tinggi guna membatasi arus I_sh sekitar 1 persen hingga 5 persen arus nominal. Sumber: [S5] AAST 2015.<br/>Kawat tembaga halus berjumlah ribuan lilitan menghasilkan GGM (N_sh x I_sh) memadai meskipun arusnya kecil. Sumber: [S1] Chapman 2012.<br/>Rheostat medan (field rheostat) dipasang seri dengan belitan shunt untuk mengatur arus I_sh dan mengompensasi jatuh tegangan beban maupun kenaikan suhu belitan. Sumber: [S6] Al-Mustaqbal 2024.<br/>Kenaikan suhu belitan tembaga sebesar 50 K menaikkan resistansi sekitar 20 persen sehingga arus eksitasi akan menurun tanpa kompensasi rheostat. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>R_sh adalah resistansi belitan medan shunt (Ohm), R_rh resistansi rheostat medan (Ohm), dan P_sh = I_sh^2 x R_sh rugi daya eksitasi (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung arus medan nominal I_sh = V_t / (R_sh + R_rh). 2) Hitung rugi daya eksitasi P_sh = V_t x I_sh. 3) Koreksi R_sh terhadap suhu kerja memakai koefisien tembaga 234,5 derajat C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt 25 kW, 250 V (I_L = 100 A) memiliki R_sh dingin 100 Ohm pada 25 derajat C. Pada suhu kerja 75 derajat C, R_sh,panas = 100 x (234,5 + 75) / (234,5 + 25) = 119,27 Ohm. Tanpa rheostat, I_sh = 250 / 119,27 = 2,10 A (sekitar 2,1 persen arus beban) dengan daya rugi eksitasi 250 x 2,10 = 525 W. Latihan: Tentukan nilai maksimum R_rh agar I_sh dapat diturunkan hingga 1,50 A pada suhu kerja panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur penggulungan koil bobin stator secara mekanis.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi pemodelan shunt generator Bab 6 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasang belitan shunt di dalam kotak terminal tanpa memisahkan polaritas F1-F2 terhadap polaritas jangkar A1-A2.</p>
  </details>
  <details>
  <summary><h3>B. Desain Belitan Medan Seri (Arus Besar, Resistansi Sangat Rendah)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa belitan seri memakai sedikit lilitan kawat tembaga tebal agar jatuh tegangan dan rugi daya minimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jatuh tegangan I_se R_se, daya rugi seri, serta kebutuhan luas penampang konduktor belitan seri.</p>
  <h4>Poin bahasan</h4><p>Belitan medan seri dipasang berderet dengan jangkar sehingga membawa seluruh arus beban I_L atau arus jangkar I_a. Sumber: [S1] Chapman 2012.<br/>Agar jatuh tegangan dan rugi daya I_se^2 R_se tetap rendah, belitan seri hanya terdiri dari beberapa lilitan pita tembaga tebal beresistansi kurang dari 0,1 Ohm. Sumber: [S6] Al-Mustaqbal 2024.<br/>Untuk mengatur kontribusi fluks medan seri secara halus, dipasang resistor pengalih paralel (diverter) di sepanjang belitan seri. Sumber: [S4] IEEE Std 45.<br/>Pelepasan sambungan medan seri pada beban penuh dapat menimbulkan busur energi tinggi karena induktansi seri dan arus besar. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>R_se adalah resistansi belitan medan seri (Ohm), R_div resistansi diverter paralel (Ohm), dan P_se = I_se^2 x R_se rugi daya seri (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung I_se yang melewati belitan seri tanpa diverter. 2) Bila diverter paralel terpasang, hitung fraksi arus medan seri I_se,coil = I_total x R_div / (R_se + R_div). 3) Hitung rugi daya gabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Belitan seri generator 220 V membawa arus beban 150 A dan memiliki R_se = 0,04 Ohm. Jatuh tegangan seri adalah 150 x 0,04 = 6,0 V dengan rugi daya 150^2 x 0,04 = 900 W. Apabila dipasang diverter R_div = 0,12 Ohm paralel dengan R_se, arus yang benar-benar mengalir di koil seri turun menjadi 150 x (0,12 / 0,16) = 112,5 A (75 persen fluks). Latihan: Hitung daya yang terdisipasi pada resistor diverter 0,12 Ohm tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan gaya Lorentz mekanis antarbatang tembaga saat hubung singkat.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perancangan generator seri Bab 8 dan penalaan tingkat kompon Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengatur arus medan seri memakai rheostat seri seperti pada generator shunt yang justru menyebabkan rugi panas masif.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Kumparan Kompon pada Satu Inti Kutub</h3></summary>
  <p><strong>Catatan:</strong> Meninjau penempatan fisik kumparan shunt dan seri secara konsentris pada sepatu kutub stator yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaturan polaritas kumulatif versus diferensial serta distribusi termal antar-kumparan.</p>
  <h4>Poin bahasan</h4><p>Pada generator kompon, kumparan shunt dan kumparan seri dililitkan pada inti kutub utama yang sama sehingga fluks magnetiknya menjumlah atau mengurang langsung. Sumber: [S4] IEEE Std 45.<br/>Kumparan seri berpenampang tebal umumnya ditempatkan di sisi terluar atau terpisah oleh sekat isolasi kelas F/H agar mudah didinginkan dan tidak memanaskan kawat halus shunt. Sumber: [S3] IEC 60034-1:2017.<br/>Pada kompon kumulatif (cumulative), GGM seri searah dan memperkuat GGM shunt; pada kompon diferensial (differential), GGM seri melawan GGM shunt. Sumber: [S1] Chapman 2012.<br/>Penandaan terminal standar NEMA/IEC (A1-A2 jangkar, F1-F2 shunt, S1-S2 seri) wajib diikuti agar polaritas kutub tidak tertukar saat perawatan. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>F_total = N_sh I_sh +/- N_se I_se adalah total GGM efektif per kutub (At).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung GGM shunt F_sh = N_sh x I_sh. 2) Hitung GGM seri F_se = N_se x I_se. 3) Tambahkan untuk kompon kumulatif atau kurangkan untuk kompon diferensial guna memperoleh F_total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kutub generator kompon memiliki N_sh = 1.200 lilitan (I_sh = 2,0 A) dan N_se = 6 lilitan (I_se = 100 A). Pada sambungan kumulatif, F_total = (1.200 x 2,0) + (6 x 100) = 2.400 + 600 = 3.000 At/kutub. Pada sambungan diferensial, F_total = 2.400 - 600 = 1.800 At/kutub. Latihan: Mengapa generator kompon diferensial tidak pernah digunakan untuk sistem distribusi tegangan konstan?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup detail cetakan isolasi mika/nomex antar-lapisan koil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fisik belitan dengan analisis kompon kumulatif dan diferensial di Bab 10 hingga Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menukar ujung terminal S1 dan S2 saat pemasangan ulang sehingga generator kompon kumulatif berubah tanpa sengaja menjadi diferensial yang anjlok tegangannya.</p>
  </details>
  <details>
  <summary><h3>D. Diverter Medan Seri dan Penalaan Derajat Komponisasi</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari metode penyesuaian tingkat penguatan tegangan beban penuh (flat vs over-compound) tanpa menggulung ulang stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resistansi diverter R_div yang diperlukan untuk menggeser generator over-compounded menjadi flat-compounded.</p>
  <h4>Poin bahasan</h4><p>Pabrikan sering merancang lilitan seri sedikit berlebih (over-compounded) agar dapat diturunkan secara presisi di lapangan memakai resistor diverter paralel. Sumber: [S6] Al-Mustaqbal 2024.<br/>Diverter menurunkan arus efektif I_se sesuai pembagian arus paralel I_se = I_total x R_div / (R_se + R_div). Sumber: [S1] Chapman 2012.<br/>Karena nilai R_se sangat kecil (puluhan miliOhm), kabel sambungan ke diverter wajib pendek dan berpenampang besar agar resistansi kontak tidak merusak pembagian arus. Sumber: [S2] IEEE Std 113-1985.<br/>Penalaan diverter harus dilakukan pada suhu kerja panas stabil karena resistansi tembaga berubah terhadap suhu lebih besar dibanding elemen paduan diverter. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>k_div = R_div / (R_se + R_div) adalah rasio fraksi arus yang benar-benar mengalir ke kumparan seri.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan rasio pengurangan arus seri yang diinginkan k_div = I_se,baru / I_total. 2) Hitung R_div = R_se x (k_div / (1 - k_div)). 3) Hitung arus dan daya minimum rating resistor diverter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator kompon memiliki R_se = 0,030 Ohm dan membutuhkan pengurangan arus kumparan seri menjadi 70 persen dari arus beban penuh 200 A (k_div = 0,70). Maka R_div = 0,030 x (0,70 / 0,30) = 0,070 Ohm. Arus lewat diverter = 200 x 0,30 = 60 A, sehingga rating daya diverter minimal (60^2) x 0,070 = 252 W (dipilih minimal 400 W untuk margin termal). Latihan: Jika R_div dipilih 0,030 Ohm sama dengan R_se, berapa persen arus yang melewati kumparan seri?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan bahan pita resistor konstan-suhu (Manganin/Constantan).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada prosedur komisioning dan penalaan karakteristik Bab 10 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan resistansi kabel sambungan diverter yang jika mencapai 0,01 Ohm saja sudah menggeser akurasi pembagian arus secara signifikan.</p>
  </details>
  <details>
  <summary><h3>E. Perlindungan Rangkaian Medan dari Lonjakan Induktif</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan isolasi akibat tegangan tinggi sesaat saat sakelar medan shunt dibuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan puncak induktif dan memilih resistor pembuangan (field discharge resistor).</p>
  <h4>Poin bahasan</h4><p>Belitan medan shunt memiliki ribuan lilitan sehingga induktansi L_f sangat besar (dapat mencapai beberapa Henry). Sumber: [S1] Chapman 2012.<br/>Memutus arus medan I_f secara tiba-tiba menghasilkan lonjakan tegangan e = -L_f (dI_f / dt) hingga ribuan Volt yang mampu menembus isolasi belitan. Sumber: [S2] IEEE Std 113-1985.<br/>Field discharge resistor (umumnya 5 hingga 10 kali R_sh) dihubungkan sesaat sebelum kontak utama medan terbuka untuk menyediakan jalur pelepasan energi magnetik (0,5 L_f I_f^2). Sumber: [S4] IEEE Std 45.<br/>Sebagai alternatif modern pada sistem polaritas tetap, dioda freewheeling dipasang antiparalel di terminal medan F1-F2. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>L_f adalah induktansi belitan medan (H), E_mag = 0,5 x L_f x I_f^2 energi magnetik tersimpan (J), dan R_fd resistor discharge (Ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung energi magnetik tersimpan E_mag = 0,5 x L_f x I_f^2. 2) Untuk resistor discharge R_fd, tegangan puncak maksimum saat pemutusan adalah V_peak = I_f x (R_sh + R_fd). 3) Pastikan V_peak di bawah batas uji isolasi belitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Belitan medan shunt (R_sh = 100 Ohm, L_f = 8 H, I_f = 2,2 A) diputus melalui resistor discharge R_fd = 500 Ohm. Energi magnetik yang dilepas adalah E_mag = 0,5 x 8 x (2,2)^2 = 19,36 Joule. Tegangan puncak sesaat V_peak = 2,2 x (100 + 500) = 1.320 V (terkendali dan aman bagi isolasi uji 1.500 V+). Latihan: Mengapa menggunakan dioda freewheeling memberikan V_peak lebih rendah tetapi waktu peluruhan arus lebih lama?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain arester surja zinc-oxide (MOV) untuk jaringan AC penggerak.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan keselamatan wajib saat mengoperasikan dan menguji generator pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membuka sakelar medan secara langsung di bawah arus nominal tanpa resistor pembuangan atau dioda freewheeling.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Generator DC Penguatan Terpisah (Separately Excited)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis rangkaian, pengoperasian tegangan variabel penuh, dan regulasi presisi dari generator dengan sumber eksitasi eksternal independen.</p>
  <details>
  <summary><h3>A. Persamaan Rangkaian dan Independensi Arus Medan</h3></summary>
  <p><strong>Catatan:</strong> Memahami kebebasan total dalam mengatur fluks kutub tanpa terpengaruh oleh jatuh tegangan terminal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung E_g, V_t, dan daya eksitasi terpisah pada berbagai titik beban.</p>
  <h4>Poin bahasan</h4><p>Pada generator penguatan terpisah, arus beban sama persis dengan arus jangkar (I_a = I_L) karena rangkaian medan terisolasi secara elektrik. Sumber: [S5] AAST 2015.<br/>Fluks kutub tetap konstan meskipun tegangan terminal turun drastis akibat beban besar atau hubung singkat eksternal. Sumber: [S1] Chapman 2012.<br/>Sangat ideal sebagai sumber tegangan DC variabel dari nol hingga rating penuh (0 hingga V_rated) pada sistem kendali Ward-Leonard klasik. Sumber: [S6] Al-Mustaqbal 2024.<br/>Kekurangan utamanya adalah ketergantungan mutlak pada ketersediaan catu daya eksitasi eksternal (baterai atau penyearah terpisah). Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>V_f adalah tegangan sumber eksitasi luar (V), R_f resistansi rangkaian medan (Ohm), dan I_f = V_f / R_f arus medan independen (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung I_f = V_f / (R_f + R_rh). 2) Baca E_0 dari kurva OCC sesuai I_f. 3) Hitung V_t = E_0 - V_AR - I_a x R_a - V_brush.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator penguatan terpisah 20 kW, 200 V (R_a = 0,15 Ohm, V_brush = 2,0 V) dijalankan dengan I_f tetap sehingga E_0 = 217,0 V. Pada beban penuh I_L = I_a = 100 A (asumsi V_AR = 0 untuk pendekatan ideal), V_t = 217,0 - (100 x 0,15) - 2,0 = 200,0 V. Latihan: Jika V_AR sebenarnya bernilai 6,0 V pada beban 100 A, hitung kenaikan E_0 yang diperlukan untuk mempertahankan V_t = 200,0 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain penyearah thyristor pengatur V_f.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik acuan perbandingan bagi generator eksitasi sendiri di Bab 5 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan I_f ke dalam I_a = I_L + I_f sebagaimana rumus generator shunt.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik Internal dan Eksternal Beban</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kurva E_g terhadap I_a dan kurva V_t terhadap I_L pada kecepatan serta I_f konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kelandaian kurva tegangan generator penguatan terpisah akibat reaksi jangkar dan resistansi jangkar.</p>
  <h4>Poin bahasan</h4><p>Karena I_f konstan, kurva karakteristik internal (E_g vs I_a) hanya menurun perlahan akibat reaksi jangkar V_AR. Sumber: [S6] Al-Mustaqbal 2024.<br/>Kurva eksternal (V_t vs I_L) berada tepat di bawah kurva internal dengan selisih linear sebesar I_a R_a + V_brush. Sumber: [S1] Chapman 2012.<br/>Bentuk kurva hampir berupa garis lurus miring ringan sehingga stabil pada rentang beban luas hingga melampaui rating arus. Sumber: [S7] NIT Education 2021.<br/>Tidak pernah mengalami fenomena keruntuhan eksitasi (voltage collapse) seperti generator shunt saat dibebani hubung singkat. Sumber: [S5] AAST 2015.</p>
  <h4>Definisi &amp; notasi</h4><p>Slope m = Delta V_t / Delta I_L menyatakan kemiringan turun karakteristik eksternal (V/A atau Ohm efektif).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil dua titik beban stabil (I_L1, V_t1) dan (I_L2, V_t2). 2) Hitung kemiringan efektif m = (V_t1 - V_t2) / (I_L2 - I_L1). 3) Bandingkan m terhadap nilai R_a; selisihnya merepresentasikan efek reaksi jangkar per Ampere.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator penguatan terpisah mencatat V_t = 220,0 V pada I_L = 0 A (setelah V_brush) dan V_t = 204,0 V pada I_L = 80 A. Kemiringan total adalah m = (220,0 - 204,0) / 80 = 0,20 Ohm. Jika R_a = 0,14 Ohm, maka efek reaksi jangkar menyumbang penurunan ekuivalen 0,06 Ohm per Ampere beban (4,8 V pada 80 A). Latihan: Estimasi V_t pada arus beban 120 A dengan asumsi kemiringan konstan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas respon osilasi arus akibat beban motor dengan inersia tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi perbandingan langsung terhadap karakteristik melengkung tajam milik generator shunt di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira kurva tegangan terminal selalu datar sempurna 0 persen tanpa adanya jatuh tegangan internal.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Kendali Tegangan Variabel (Sistem Ward-Leonard)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kemampuan pengaturan tegangan halus dari nol hingga polaritas terbalik untuk penggerak motor DC besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus medan yang dibutuhkan generator untuk menghasilkan rentang kecepatan maju-mundur pada motor beban.</p>
  <h4>Poin bahasan</h4><p>Sistem Ward-Leonard menggunakan penggerak mula AC yang memutar generator DC penguatan terpisah untuk mencatu jangkar motor DC beban. Sumber: [S1] Chapman 2012.<br/>Membalik arah arus medan generator (I_f) langsung membalik polaritas V_t tanpa kontaktor daya tinggi di rangkaian jangkar. Sumber: [S5] AAST 2015.<br/>Kelebihannya adalah transisi kecepatan sangat halus, pengereman regeneratif alami kembali ke jala AC, dan faktor daya tinggi bila memakai motor sinkron. Sumber: [S3] IEC 60034-1:2017.<br/>Pada instalasi modern, fungsi ini digantikan oleh penggerak elektronika daya empat kuadran (dual converter/VFD) yang lebih ringkas dan efisien. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>P_regen adalah daya regeneratif yang dikembalikan motor ke generator saat perlambatan (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung tegangan E_g yang dibutuhkan agar motor berputar pada kecepatan target n. 2) Cari I_f padanan dari kurva OCC generator. 3) Untuk arah mundur, balik polaritas V_f menjadi negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator penguatan terpisah (R_a = 0,10 Ohm) mencatu motor DC beban (R_a = 0,12 Ohm). Saat motor beroperasi di 600 rpm membutuhkan E_b = 110 V dan arus I_a = 50 A, tegangan terminal generator harus V_t = 110 + (50 x 0,12) = 116,0 V, dan GGL generator E_g = 116,0 + (50 x 0,10) + 2,0 = 123,0 V. Latihan: Tentukan nilai E_g bila motor diperlambat secara regeneratif dengan arus balik I_a = -40 A pada E_b = 110 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penalaan regulator PID eksitasi thyristor modern.</p>
  <h4>Keterkaitan</h4><p>Mengilustrasikan mengapa generator penguatan terpisah unggul dalam kendali tegangan penuh dibanding generator eksitasi sendiri.</p>
  <h4>Kesalahan umum</h4><p>Membalik arah putaran penggerak mula AC untuk membalik tegangan keluaran DC generator padahal yang jauh lebih cepat dan aman adalah membalik polaritas arus medan I_f.</p>
  </details>
  <details>
  <summary><h3>D. Respon Hubung Singkat Arus Mantap dan Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bahaya arus gangguan besar yang terus mengalir karena fluks kutub tidak runtuh saat V_t = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus hubung singkat kondisi tunak pada generator penguatan terpisah.</p>
  <h4>Poin bahasan</h4><p>Ketika terminal generator penguatan terpisah terhubung singkat (V_t = 0), E_g tetap dipertahankan penuh oleh sumber eksitasi eksternal. Sumber: [S1] Chapman 2012.<br/>Arus hubung singkat kondisi tunak hanya dibatasi oleh resistansi jangkar internal sehingga I_sc = (E_g - V_brush) / R_a yang bisa mencapai 10 hingga 20 kali arus nominal. Sumber: [S6] Al-Mustaqbal 2024.<br/>Berbeda dengan generator shunt yang arus hubung singkatnya kecil (karena eksitasi mati), generator penguatan terpisah wajib diproteksi pemutus tenaga DC cepat dan sekering HRC. Sumber: [S4] IEEE Std 45.<br/>Pemutusan otomatis rangkaian medan secara simultan saat trip utama sangat membantu memadamkan busur api. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>I_sc adalah arus hubung singkat mantap terminal jangkar (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan V_t = 0 pada kondisi gangguan bolted short circuit. 2) Hitung I_sc = (E_g - V_brush) / R_a. 3) Verifikasi rasio I_sc / I_rated untuk menentukan rating pemutusan pemutus tenaga DC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator penguatan terpisah 220 V, 100 A memiliki R_a = 0,15 Ohm, E_g = 237 V, dan V_brush = 2,0 V. Apabila terjadi hubung singkat langsung pada terminal (V_t = 0) sementara eksitasi tetap aktif, arus mantap menjadi I_sc = (237 - 2,0) / 0,15 = 1.566,7 A (15,7 kali arus nominal). Latihan: Bandingkan risiko kerusakan termal hubung singkat ini dengan generator shunt murni ber-rating sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung arus transien sub-milidetik akibat induktansi jangkar L_a.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar kritis bagi perbandingan keselamatan proteksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pemutus daya AC biasa atau membiarkan eksitasi tetap menyala setelah terjadi trip hubung singkat jangkar.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi Sistem dengan Memperhitungkan Daya Eksitasi Luar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efisiensi menyeluruh generator penguatan terpisah dengan memasukkan daya input eksitasi terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan neraca daya lengkap P_in = P_mekanis + P_eksitasi dan menentukan efisiensi total eta.</p>
  <h4>Poin bahasan</h4><p>Dalam evaluasi efisiensi yang jujur, daya listrik sumber eksitasi eksternal P_f = V_f x I_f wajib dijumlahkan ke total daya masukan. Sumber: [S2] IEEE Std 113-1985.<br/>Rugi total meliputi rugi mekanis/gesek-angin, rugi inti, rugi tembaga jangkar I_a^2 R_a, rugi kontak sikat V_brush x I_a, dan rugi medan P_f. Sumber: [S3] IEC 60034-1:2017.<br/>Generator penguatan terpisah unggul dalam pengujian efisiensi presisi karena rugi medan dan fluks dapat dikendalikan terpisah dari tegangan beban. Sumber: [S1] Chapman 2012.<br/>Batas efisiensi maksimum terjadi saat rugi variabel (jangkar) menyamai jumlah rugi konstan (inti, mekanis, dan medan). Sumber: [S6] Al-Mustaqbal 2024.</p>
  <h4>Definisi &amp; notasi</h4><p>eta = P_out / (P_out + P_cu,a + P_brush + P_rot + P_f) adalah efisiensi total tanpa satuan atau persen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung daya keluaran P_out = V_t x I_L. 2) Hitung semua rugi daya: I_a^2 R_a, V_brush x I_a, P_f = V_f x I_f, dan P_rot. 3) Hitung eta = P_out / (P_out + P_loss,total).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator penguatan terpisah menyuplai beban 200 V, 100 A (P_out = 20.000 W). Diketahui R_a = 0,12 Ohm (P_cu,a = 1.200 W), V_brush = 2,0 V (P_brush = 200 W), rugi rotasi P_rot = 800 W, dan suplai eksitasi V_f = 100 V, I_f = 4,0 A (P_f = 400 W). Total rugi = 2.600 W, sehingga efisiensi eta = 20.000 / 22.600 = 88,50 persen. Latihan: Jika arus beban turun menjadi 50 A (asumsi V_t = 200 V, P_rot dan P_f tetap), hitung efisiensi baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan rugi penggerak mula diesel atau efisiensi konverter penyearah eksitasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan standar perhitungan efisiensi untuk generator shunt, seri, dan kompon di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melupakan penambahan daya eksitasi P_f di penyebut sehingga efisiensi generator terhitung tampak lebih tinggi daripada kenyataan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Prinsip Kerja dan Rangkaian Ekivalen Generator DC Shunt</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan listrik paralel belitan medan terhadap jangkar serta perhitungan arus cabang pada generator DC shunt.</p>
  <details>
  <summary><h3>A. Topologi Rangkaian Paralel dan Persamaan Kirchhoff</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan arus beban, arus eksitasi shunt, dan arus jangkar secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus jangkar I_a, GGL internal E_g, dan daya konversi pada generator shunt berbeban.</p>
  <h4>Poin bahasan</h4><p>Pada generator DC shunt, belitan medan terhubung paralel tepat di seberang terminal jangkar dan beban. Sumber: [S5] AAST 2015.<br/>Hukum Kirchhoff Arus menghasilkan hubungan wajib I_a = I_L + I_sh sehingga arus jangkar selalu lebih besar daripada arus beban eksternal. Sumber: [S1] Chapman 2012.<br/>Tegangan terminal V_t = E_g - I_a R_a - V_brush sekaligus menjadi tegangan eksitasi bagi belitan medan (I_sh = V_t / R_f,total). Sumber: [S6] Al-Mustaqbal 2024.<br/>Pada kondisi tanpa beban (I_L = 0), jangkar tetap mengalirkan arus kecil I_a = I_sh untuk menyuplai medannya sendiri. Sumber: [S7] NIT Education 2021.</p>
  <h4>Definisi &amp; notasi</h4><p>I_a arus jangkar (A), I_L arus beban (A), I_sh arus medan shunt (A), dan R_f,total = R_sh + R_rh (Ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung I_sh = V_t / (R_sh + R_rh). 2) Hitung I_a = I_L + I_sh. 3) Hitung E_g = V_t + I_a x R_a + V_brush.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt 25 kW, 250 V (R_a = 0,10 Ohm, R_sh = 125 Ohm, V_brush = 2,0 V) bekerja pada beban penuh. Arus beban I_L = 25.000 / 250 = 100 A. Arus medan I_sh = 250 / 125 = 2,0 A. Arus jangkar I_a = 100 + 2,0 = 102 A. Maka E_g = 250 + (102 x 0,10) + 2,0 = 262,2 V. Latihan: Tentukan E_g generator yang sama saat menyuplai setengah beban (12,5 kW) pada tegangan terminal 250 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika pemanasan bertahap selama siklus transien start.</p>
  <h4>Keterkaitan</h4><p>Membangun dasar analisis numerik bagi fenomena build-up tegangan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan I_sh saat menghitung E_g dan rugi tembaga jangkar I_a^2 R_a.</p>
  </details>
  <details>
  <summary><h3>B. Tegangan Maksimum Daya Keluaran pada Generator Shunt</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik operasi beban yang memberikan daya maksimum sebelum tegangan terminal runtuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan antara resistansi beban R_L dan resistansi jangkar R_a pada batas pemindahan daya maksimum.</p>
  <h4>Poin bahasan</h4><p>Untuk GGL E_g konstan sementara, daya keluaran ke beban meningkat hingga resistansi beban mendekati resistansi internal jangkar. Sumber: [S1] Chapman 2012.<br/>Pada generator shunt praktis, batas daya maksimum selalu dibatasi oleh batas termal arus nominal (I_a,rated) jauh sebelum titik transfer daya maksimum dicapai. Sumber: [S3] IEC 60034-1:2017.<br/>Penurunan resistansi beban terlalu rendah menyebabkan tegangan V_t anjlok sehingga I_sh turut turun dan memicu keruntuhan tegangan. Sumber: [S6] Al-Mustaqbal 2024.<br/>Pencocokan kapasitas beban nominal menjaga efisiensi tinggi sekitar 85 persen hingga 92 persen. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>P_out = V_t x I_L adalah daya keluaran listrik ke beban (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung daya beban P_out = V_t x (E_g - V_t) / R_a (pendekatan abaikan I_sh). 2) Batasi arus operasi I_L tidak melebihi arus nominal pelat nama. 3) Cek regulasi tegangan pada titik kerja tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt 220 V, R_a = 0,20 Ohm dengan E_g = 230 V mempunyai rating arus nominal 50 A (P_rated = 11 kW). Secara matematis teoritis pada E_g konstan, daya maksimum terjadi di V_t = 115 V (I_a = 575 A), jauh melebihi batas termal 50 A! Pada batas aman 50 A (abaikan I_sh), V_t = 220 V dan P_out = 11.000 W. Latihan: Mengapa titik daya maksimum teoritis tidak pernah digunakan pada pengoperasian generator nyata?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi relay daya balik (reverse power relay).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman batas operasi arus-tegangan sebelum kurva karakteristik penuh Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap titik daya maksimum teoritis pada E_g/2 sebagai titik efisiensi maksimum generator.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas Terhadap Perubahan Suhu Belitan Medan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi hanyutan tegangan terminal (voltage drift) dari kondisi start dingin ke kondisi operasi panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase kenaikan resistansi medan tembaga dan penurunan arus eksitasi akibat kenaikan suhu kerja.</p>
  <h4>Poin bahasan</h4><p>Saat generator beroperasi beberapa jam, suhu belitan medan shunt naik dari sekitar 25 derajat C ke 75 derajat C atau lebih. Sumber: [S3] IEC 60034-1:2017.<br/>Kenaikan suhu 50 K meningkatkan resistansi tembaga sebesar 20 persen sehingga arus eksitasi I_sh menurun apabila posisi rheostat tidak diubah. Sumber: [S1] Chapman 2012.<br/>Penurunan I_sh menyebabkan tegangan terminal tanpa beban maupun berbeban ikut turun secara perlahan. Sumber: [S6] Al-Mustaqbal 2024.<br/>Untuk mengatasi voltage drift, rheostat medan disetel ulang atau diganti regulator tegangan otomatis (AVR) elektronik. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_Cu = 0,00393 per derajat C (pada 20 derajat C) atau konstanta suhu absolut T_k = 234,5 derajat C untuk tembaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung R_sh,panas = R_sh,dingin x (234,5 + T_panas) / (234,5 + T_dingin). 2) Hitung arus medan baru I_sh,panas = V_t / (R_sh,panas + R_rh). 3) Tentukan penurunan tegangan dari kurva OCC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt memiliki R_sh dingin 80,0 Ohm pada 20 derajat C dan R_rh = 20,0 Ohm (total 100 Ohm). Pada suhu belitan panas 85 derajat C, R_sh,panas = 80,0 x (234,5 + 85) / (234,5 + 20) = 100,43 Ohm. Total resistansi menjadi 120,43 Ohm (+20,4 persen), sehingga I_sh pada V_t = 220 V turun dari 2,20 A menjadi 1,83 A. Latihan: Berapa nilai R_rh yang harus dikurangi agar I_sh kembali tepat 2,20 A pada kondisi panas?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model termal transient RC belitan stator.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan teknis mengapa pengujian regulasi tegangan wajib dilakukan pada kondisi stabil panas (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menyetel tegangan tepat nominal saat mesin baru dinyalakan dingin tanpa menyisakan margin putaran rheostat.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Penurunan Kecepatan Penggerak Mula pada Shunt</h3></summary>
  <p><strong>Catatan:</strong> Memahami efek umpan balik ganda ketika rpm turun pada generator eksitasi sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan tegangan berlipat ganda akibat turunnya kecepatan sekaligus turunnya arus eksitasi.</p>
  <h4>Poin bahasan</h4><p>Pada generator penguatan terpisah, penurunan kecepatan 5 persen hanya menurunkan tegangan sekitar 5 persen. Sumber: [S5] AAST 2015.<br/>Sebaliknya pada generator shunt, turunnya V_t akibat turunnya rpm juga memperkecil I_sh = V_t / R_f sehingga fluks ikut melemah. Sumber: [S7] NIT Education 2021.<br/>Umpan balik negatif ini menyebabkan penurunan tegangan total jauh lebih besar daripada persentase penurunan kecepatan penggerak mula. Sumber: [S6] Al-Mustaqbal 2024.<br/>Jika kecepatan turun mencapai kecepatan kritis (N_c), tegangan generator shunt runtuh drastis ke tegangan sisa. Sumber: [S1] Chapman 2012.</p>
  <h4>Definisi &amp; notasi</h4><p>N_c adalah kecepatan kritis (rpm) di mana garis resistansi medan tepat menyinggung kurva OCC.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Skalakan kurva OCC dengan rasio N_2 / N_1. 2) Plot garis lurus V_t = I_sh x R_f pada grafik yang sama. 3) Baca titik potong baru yang selalu turun lebih tajam dari proporsi N_2 / N_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt 220 V bekerja pada 1.500 rpm (R_f = 100 Ohm, I_sh = 2,20 A). Jika kecepatan turun 10 persen menjadi 1.350 rpm, tegangan awal pada I_sh = 2,20 A turun ke 198 V. Arus medan ikut turun ke 1,98 A, yang pada daerah tak jenuh menurunkan tegangan lagi hingga sekitar 178 V sampai tercapai titik potong baru dengan garis 100 Ohm. Latihan: Jelaskan secara fisik mengapa efek penurunan ini paling tajam bila generator bekerja di bagian linear OCC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika torsi governor mesin diesel.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kuantitatif kecepatan kritis di Bab 6 Subbab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung tegangan baru generator shunt memakai rumus proporsional E_2 = E_1 x (N_2 / N_1) seolah-olah fluksnya konstan.</p>
  </details>
  <details>
  <summary><h3>E. Rangkaian Ekivalen Komputasi untuk Simulasi Numerik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun model aljabar iteratif generator shunt menggunakan pendekatan fungsi saturasi Frohlich.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan persamaan empiris Frohlich untuk memprediksi E_0 tanpa pembacaan grafik manual.</p>
  <h4>Poin bahasan</h4><p>Kurva OCC sering didekati secara analitis memakai persamaan hiperbolik Frohlich E_0 = (a x I_f) / (b + I_f) + E_res. Sumber: [S1] Chapman 2012.<br/>Konstanta a dan b diperoleh dari dua titik data uji OCC di daerah lutut dan saturasi. Sumber: [S8] Univ. of Diyala.<br/>Dengan model ini, titik perpotongan self-excitation dapat dihitung secara aljabar tepat tanpa kesalahan baca grafik. Sumber: [S6] Al-Mustaqbal 2024.<br/>Metode numerik memudahkan pemrograman perhitungan regulasi tegangan generator shunt pada spreadsheet rekayasa. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>a (V) dan b (A) adalah konstanta empiris kurva Frohlich; a merepresentasikan batas asimtotik saturasi tegangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih dua titik (I_f1, E_1) dan (I_f2, E_2) di atas daerah tegangan sisa. 2) Selesaikan sistem dua persamaan linear untuk a dan b. 3) Substitusikan E_0 = I_f x R_f untuk mencari titik potong tanpa beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kurva OCC generator pada 1.500 rpm dimodelkan E_0 = (300 x I_f) / (0,5 + I_f). Untuk garis resistansi medan R_f = 100 Ohm (E_0 = 100 I_f), maka 100 I_f = 300 I_f / (0,5 + I_f), sehingga 0,5 + I_f = 3,0 yang memberikan I_f = 2,50 A dan V_NL = 250,0 V. Latihan: Tentukan nilai V_NL model yang sama jika R_f dinaikkan menjadi 150 Ohm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencocokan kurva polinomial derajat tinggi atau interpolasi spline.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori grafis Bab 5 dengan analisis eksitasi kritis Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan titik data di daerah linier sangat rendah dekat I_f = 0 saat menentukan konstanta a dan b sehingga gagal merepresentasikan saturasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Mekanisme Self-Excitation, Resistansi Kritis, dan Kegagalan Build-Up</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan fisika umpan balik positif yang membangun tegangan generator DC shunt, syarat batas resistansi/kecepatan kritis, serta prosedur troubleshooting gagal eksitasi.</p>
  <details>
  <summary><h3>A. Empat Syarat Wajib Terjadinya Voltage Build-Up</h3></summary>
  <p><strong>Catatan:</strong> Memahami proses iteratif bertahap dari tegangan sisa menuju titik potong stabil kurva OCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keempat prasyarat fisik agar generator DC shunt mampu membangun tegangan secara mandiri.</p>
  <h4>Poin bahasan</h4><p>Proses voltage build-up dimulai dari fluks sisa (residual magnetism) kutub stator yang membangkitkan tegangan kecil E_res saat rotor diputar. Sumber: [S5] AAST 2015.<br/>Arus kecil I_f = E_res / R_f mengalir ke kumparan medan dan wajib memperkuat (bukan melawan) magnetisme sisa. Sumber: [S6] Al-Mustaqbal 2024.<br/>Total resistansi rangkaian medan R_f harus lebih kecil daripada resistansi medan kritis R_c pada kecepatan operasi tersebut. Sumber: [S7] NIT Education 2021.<br/>Kecepatan putar penggerak mula harus melampaui kecepatan kritis N_c, dan beban luar berimpedansi rendah sebaiknya dilepas saat start awal. Sumber: [S1] Chapman 2012.</p>
  <h4>Definisi &amp; notasi</h4><p>E_res tegangan sisa (V), R_c resistansi medan kritis (Ohm), dan N_c kecepatan kritis (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek keberadaan E_res minimal 3 V hingga 10 V saat medan dibuka. 2) Cek polaritas sambungan medan agar menaikkan tegangan saat ditutup. 3) Verifikasi R_f < R_c dan N > N_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt 220 V memperlihatkan E_res = 6,0 V saat medan terbuka di 1.500 rpm. Ketika sakelar medan ditutup (R_f = 95 Ohm, di bawah R_c = 140 Ohm), arus awal 6,0 / 95 = 0,063 A menaikkan E_0 ke 20 V, lalu arus naik ke 0,21 A, terus bertingkat hingga stabil di titik potong 228 V. Latihan: Apa yang terjadi pada voltase terminal jika sakelar medan ditutup namun tegangan malah turun mendekati 0 V?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan konstanta waktu kenaikan eksponensial tegangan transien.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan dasar sebelum mengukur nilai eksak R_c dan N_c di Subbab 6.B dan 6.C.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyalakan generator shunt sambil langsung memikul beban resistif besar sehingga tegangan awal gagal terbangun.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Grafis Resistansi Medan Kritis (R_c)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas maksimum resistansi rangkaian medan yang masih mengizinkan terjadinya self-excitation.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung R_c dari garis singgung bagian awal kurva OCC pada kecepatan tertentu.</p>
  <h4>Poin bahasan</h4><p>Garis resistansi medan adalah garis lurus dari titik asal (0,0) dengan kemiringan dE/dI_f = R_f. Sumber: [S7] NIT Education 2021.<br/>Bila R_f dinaikkan terus, titik potong dengan kurva OCC bergeser turun hingga garis lurus hanya menyinggung bagian linear awal kurva. Sumber: [S6] Al-Mustaqbal 2024.<br/>Kemiringan garis singgung tersebut didefinisikan sebagai resistansi medan kritis R_c. Sumber: [S8] Univ. of Diyala.<br/>Jika R_f melebihi atau sama dengan R_c, generator tidak akan mampu membangun tegangan meskipun magnetisme sisa ada. Sumber: [S5] AAST 2015.</p>
  <h4>Definisi &amp; notasi</h4><p>R_c = (Delta E_0 / Delta I_f) pada bagian linear garis singgung awal kurva OCC (Ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Plot kurva OCC (E_0 vs I_f) pada kecepatan nominal. 2) Tarik garis lurus dari (0,0) menyinggung kurva bagian bawah. 3) Pilih satu titik (I_f, E_0) pada garis singgung tersebut lalu hitung R_c = E_0 / I_f.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kurva OCC generator pada 1.500 rpm menyinggung garis lurus dari titik asal melalui titik (1,5 A; 225 V). Maka resistansi kritis R_c = 225 / 1,5 = 150,0 Ohm. Bila belitan shunt memiliki R_sh = 100 Ohm, maka tambahan rheostat maksimum yang aman sebelum gagal eksitasi adalah 150,0 - 100 = 50,0 Ohm (praktiknya dijaga jauh di bawah itu). Latihan: Jika kecepatan dinaikkan menjadi 1.800 rpm, hitung nilai R_c yang baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas variasi nonlinear R_c akibat kejenuhan parsial gigi jangkar.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengaturan batas atas rheostat medan pada panel kontrol generator.</p>
  <h4>Kesalahan umum</h4><p>Menghitung R_c menggunakan titik potong di puncak daerah saturasi alih-alih kemiringan garis singgung bagian linear awal.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan Kecepatan Kritis (N_c)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kecepatan minimum penggerak mula agar nilai resistansi medan terpasang dapat membangkitkan tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung N_c menggunakan proporsionalitas linier terhadap resistansi kritis pada kecepatan uji.</p>
  <h4>Poin bahasan</h4><p>Karena E_0 pada setiap arus medan I_f berbanding lurus dengan kecepatan N, nilai resistansi kritis R_c juga berbanding lurus dengan kecepatan (R_c proporsional terhadap N). Sumber: [S6] Al-Mustaqbal 2024.<br/>Kecepatan kritis N_c didefinisikan sebagai kecepatan ketika garis resistansi medan terpasang R_f tepat menjadi garis singgung kurva OCC. Sumber: [S7] NIT Education 2021.<br/>Hubungan praktis yang berlaku adalah N_c = N_uji x (R_f / R_c,uji). Sumber: [S8] Univ. of Diyala.<br/>Mengoperasikan generator shunt pada rentang kecepatan jauh di atas N_c menjamin stabilitas eksitasi terhadap gangguan kecil. Sumber: [S1] Chapman 2012.</p>
  <h4>Definisi &amp; notasi</h4><p>N_uji adalah kecepatan saat R_c,uji diperoleh (rpm), dan N_c adalah kecepatan kritis untuk nilai R_f terpasang (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan R_c,uji pada kecepatan N_uji dari garis singgung OCC. 2) Identifikasi total resistansi medan aktual R_f = R_sh + R_rh. 3) Hitung N_c = N_uji x (R_f / R_c,uji).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kecepatan uji 1.500 rpm, resistansi kritis generator adalah R_c = 150,0 Ohm. Jika rangkaian medan terpasang memiliki R_f = 120,0 Ohm, maka kecepatan kritisnya adalah N_c = 1.500 x (120,0 / 150,0) = 1.200 rpm. Apabila penggerak mula berputar di 1.150 rpm, generator akan gagal membangun tegangan. Latihan: Jika R_f dikurangi menjadi 90,0 Ohm dengan memutar rheostat ke posisi minimum, berapakah N_c baru?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas respon dinamis torsi starter penggerak mula.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 6.B dan menjadi tolok ukur alarm kecepatan rendah (underspeed).</p>
  <h4>Kesalahan umum</h4><p>Membalik rasio menjadi N_uji x (R_c / R_f) sehingga kecepatan kritis terbaca lebih tinggi daripada kecepatan nominal.</p>
  </details>
  <details>
  <summary><h3>D. Peran Penting Saturasi Magnetik dalam Menstabilkan Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa kurva magnetisasi yang melengkung adalah syarat mutlak kestabilan titik operasi eksitasi sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisik mengapa inti magnetik yang linear murni akan membuat tegangan terus melonjak tak terbatas.</p>
  <h4>Poin bahasan</h4><p>Dalam sistem eksitasi sendiri, saturasi baja kutub bukan kelemahan melainkan penyelamat yang membatasi pertumbuhan tegangan tanpa batas. Sumber: [S5] AAST 2015.<br/>Selama kemiringan OCC lebih curam daripada garis R_f, setiap kelebihan tegangan akan memicu kenaikan fluks lebih besar lagi. Sumber: [S1] Chapman 2012.<br/>Begitu masuk ke zona saturasi, kemiringan kurva melandai sehingga garis lurus R_f memotong kurva di satu titik kesetimbangan stabil. Sumber: [S6] Al-Mustaqbal 2024.<br/>Semakin dalam titik operasi berada di atas titik lutut saturasi, semakin kaku tegangan tanpa beban terhadap perubahan kecil kecepatan. Sumber: [S7] NIT Education 2021.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik operasi stabil V_NL memenuhi syarat dE_0 / dI_f < R_f pada titik perpotongan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan gradien lokal kurva OCC terhadap R_f di titik potong. 2) Pastikan titik potong berada di atas titik lutut saturasi. 3) Verifikasi tidak ada operasi di daerah linear tak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika generator shunt memiliki titik lutut saturasi di 180 V dan beroperasi pada titik potong V_NL = 230 V, maka saat ada gangguan naik tegangan sesaat menjadi 235 V, arus medan naik ke 2,35 A namun E_0 yang dihasilkan OCC hanya 232 V (lebih kecil dari 235 V), sehingga tegangan otomatis ditarik kembali stabil ke 230 V. Latihan: Mengapa generator shunt yang disetel tepat di daerah linear sangat sensitif terhadap perubahan kecil rheostat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kestabilan Lyapunov non-linear.</p>
  <h4>Keterkaitan</h4><p>Mendasari alasan praktis mengapa generator seri dan shunt selalu dioperasikan di dekat zona saturasi.</p>
  <h4>Kesalahan umum</h4><p>Merancang generator shunt agar selalu bekerja di bagian lurus bawah kurva OCC sehingga tegangan berayun tidak stabil.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Field Flashing untuk Memulihkan Magnetisme Sisa</h3></summary>
  <p><strong>Catatan:</strong> Memulihkan magnetisme remanensi yang hilang akibat penyimpanan lama, getaran keras, atau polaritas terbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan langkah field flashing secara aman memakai baterai DC eksternal tanpa merusak sikat atau kumparan.</p>
  <h4>Poin bahasan</h4><p>Jika tegangan sisa terukur nol atau di bawah 1 V pada kecepatan penuh, generator kehilangan magnetisme remanensi. Sumber: [S1] Chapman 2012.<br/>Prosedur field flashing dilakukan dengan menyambungkan sumber DC luar (baterai 12 V atau 24 V) sesaat ke terminal belitan medan F1-F2 dalam polaritas yang benar. Sumber: [S4] IEEE Std 45.<br/>Saat melakukan flashing, pastikan belitan medan dipisahkan dari jangkar atau arus dibatasi resistor pengaman agar tidak merusak sikat. Sumber: [S2] IEEE Std 113-1985.<br/>Setelah beberapa detik, sumber DC dilepas perlahan (dengan resistor discharge bila perlu) dan putaran diuji ulang untuk memverifikasi munculnya E_res. Sumber: [S6] Al-Mustaqbal 2024.</p>
  <h4>Definisi &amp; notasi</h4><p>Field flashing adalah injeksi arus searah singkat dari sumber luar untuk menanam kembali fluks remanensi B_r pada inti kutub.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Matikan penggerak mula dan isolasi beban. 2) Lepas sambungan F1-F2 dari jangkar. 3) Sentuhkan baterai 12 V/24 V sesuai polaritas selama 2 hingga 5 detik. 4) Sambungkan kembali dan uji tegangan tanpa beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt 220 V (R_sh = 110 Ohm) gagal membangun tegangan (E_res = 0,2 V). Field flashing dilakukan memakai baterai 24 V yang menghasilkan arus injeksi I_flash = 24 / 110 = 0,22 A (aman tanpa panas berlebih) selama 4 detik. Setelah disambung ulang dan diputar 1.500 rpm, E_res naik menjadi 7,5 V dan tegangan langsung terbangun ke 224 V. Latihan: Apa bahaya jika baterai 24 V disambungkan dengan polaritas terbalik terhadap spesifikasi terminal F1-F2?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik demagnetisasi inti besi AC.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke matriks diagnostik kegagalan build-up di Subbab 6.F.</p>
  <h4>Kesalahan umum</h4><p>Melakukan field flashing langsung menggunakan tegangan tinggi 220 V atau saat sakelar beban masih tertutup.</p>
  </details>
  <details>
  <summary><h3>F. Diagnostik Sistematis Kegagalan Build-Up di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan bagan alur pemecahan masalah cepat bagi empat penyebab klasik generator shunt gagal eksitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi akar penyebab kegagalan build-up berdasarkan gejala pembacaan voltmeter dan arah putaran.</p>
  <h4>Poin bahasan</h4><p>Penyebab pertama: hilangnya magnetisme sisa (voltmeter diam di 0 V bahkan saat medan dibuka). Sumber: [S6] Al-Mustaqbal 2024.<br/>Penyebab kedua: polaritas belitan medan terbalik atau arah putaran terbalik (tegangan justru turun saat sakelar medan ditutup). Sumber: [S5] AAST 2015.<br/>Penyebab ketiga: total resistansi medan melebihi R_c akibat rheostat di posisi maksimum, kontak sikat kotor, atau sambungan kendor. Sumber: [S7] NIT Education 2021.<br/>Penyebab keempat: kecepatan penggerak mula di bawah N_c atau beban hubung singkat masih terhubung ke terminal keluaran. Sumber: [S1] Chapman 2012.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji buka-tutup medan adalah metode membandingkan tegangan terminal saat sakelar medan terbuka (E_open) vs tertutup (E_closed).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Lepas semua beban eksternal. 2) Ukur E_open: jika mendekati 0 V, lakukan field flashing. 3) Tutup medan dan amati E_closed: jika turun dari E_open, balik koneksi F1-F2. 4) Jika sama dengan E_open, cek putus kabel/R_f > R_c/N < N_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat generator shunt diputar 1.500 rpm tanpa beban, E_open terbaca 8,0 V. Begitu sakelar medan ditutup, tegangan justru anjlok ke 1,5 V. Diagnosis langsung menunjukkan polaritas sambungan medan melawan magnetisme sisa sehingga perbaikan cukup menukar ujung F1 dan F2. Latihan: Susun diagnosis bila E_open = 8,0 V dan E_closed tetap 8,5 V (tidak mau naik ke 220 V).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kerusakan hubung singkat lilitan internal jangkar (growler test).</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan self-excitation Bab 6 sebelum masuk ke karakteristik beban Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menukar arah putaran rotor sekaligus menukar sambungan medan secara bersamaan sehingga keduanya saling meniadakan dan tetap gagal build-up.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Karakteristik Beban, Keruntuhan Tegangan, dan Aplikasi Generator Shunt</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis perilaku tegangan terminal generator shunt dari beban nol hingga hubung singkat (efek tekuk balik/droopback) serta aplikasi praktisnya.</p>
  <details>
  <summary><h3>A. Karakteristik Internal dan Eksternal Generator Shunt</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kurva E_g terhadap I_a dan kurva V_t terhadap I_L termasuk fenomena penurunan balik arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tiga penyebab penurunan tegangan terminal pada generator shunt dibanding dua penyebab pada penguatan terpisah.</p>
  <h4>Poin bahasan</h4><p>Penurunan tegangan terminal generator shunt saat beban naik disebabkan oleh tiga efek serentak: jatuh I_a R_a + V_brush, reaksi jangkar V_AR, dan penurunan arus eksitasi I_sh. Sumber: [S6] Al-Mustaqbal 2024.<br/>Akibat efek umpan balik ketiga tersebut, kurva eksternal generator shunt lebih curam dibandingkan generator penguatan terpisah. Sumber: [S5] AAST 2015.<br/>Pada arus beban sangat besar (melewati arus kritis I_breakdown), resistansi beban yang makin kecil justru menurunkan arus I_L menuju nilai arus hubung singkat kecil. Sumber: [S1] Chapman 2012.<br/>Pada rentang kerja normal (0 hingga I_rated), penurunan tegangan tipikal dijaga sekitar 5 persen hingga 12 persen. Sumber: [S7] NIT Education 2021.</p>
  <h4>Definisi &amp; notasi</h4><p>I_breakdown adalah arus beban maksimum absolut pada kurva tekuk balik (droopback) karakteristik eksternal generator shunt (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil data V_t dan I_L bertahap dari tanpa beban ke beban penuh. 2) Hitung I_sh = V_t / R_f dan I_a = I_L + I_sh. 3) Hitung E_g = V_t + I_a R_a + V_brush untuk memplot kurva internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt 220 V (R_a = 0,15 Ohm, R_f = 110 Ohm, V_brush = 2,0 V) memiliki V_NL = 240 V. Pada beban penuh I_L = 80 A, tegangan turun menjadi V_t = 220 V. Maka I_sh = 2,0 A, I_a = 82 A, dan E_g = 220 + (82 x 0,15) + 2,0 = 234,3 V. Regulasi tegangan VR = ((240 - 220) / 220) x 100 = 9,09 persen. Latihan: Mengapa kurva eksternal shunt berbalik melengkung ke kiri menuju sumbu nol saat beban terus ditambah melebihi I_breakdown?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengukuran kurva transien menggunakan osiloskop digital.</p>
  <h4>Keterkaitan</h4><p>Memperluas analisis kurva eksternal penguatan terpisah Bab 4 ke perilaku self-excited.</p>
  <h4>Kesalahan umum</h4><p>Menggambar kurva V_t vs I_L generator shunt sebagai garis lurus miring tak berujung hingga memotong sumbu X di arus raksasa.</p>
  </details>
  <details>
  <summary><h3>B. Efek Tekuk Balik (Foldback) dan Arus Hubung Singkat Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis keamanan bawaan (inherent self-protection) generator shunt terhadap hubung singkat terminal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai arus hubung singkat sisa I_sc akibat magnetisme remanensi kutub.</p>
  <h4>Poin bahasan</h4><p>Saat terminal generator shunt terhubung singkat langsung (V_t = 0), tegangan pada belitan medan shunt ikut jatuh ke nol sehingga I_sh = 0. Sumber: [S1] Chapman 2012.<br/>Akibatnya eksitasi utama mati dan hanya tersisa fluks remanensi kecil yang membangkitkan E_res. Sumber: [S6] Al-Mustaqbal 2024.<br/>Arus hubung singkat kondisi tunak menjadi sangat kecil, yaitu I_sc = (E_res - V_brush) / R_a, sering kali lebih rendah daripada arus nominalnya. Sumber: [S7] NIT Education 2021.<br/>Sifat proteksi mandiri ini membuat generator shunt relatif aman dibanding generator penguatan terpisah saat terjadi gangguan hubung singkat mendadak. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>I_sc,shunt = (E_res - V_brush) / R_a adalah arus hubung singkat mantap akibat tegangan sisa (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan V_t = 0 sehingga I_sh = 0. 2) Substitusi tegangan sisa E_res ke persamaan jangkar. 3) Bandingkan I_sc terhadap I_rated.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt 220 V, 100 A memiliki R_a = 0,15 Ohm, E_res = 8,0 V, dan V_brush = 2,0 V. Saat terjadi hubung singkat terminal permanen, eksitasi runtuh dan arus tunak hanya I_sc = (8,0 - 2,0) / 0,15 = 40,0 A (40 persen dari arus nominalnya!). Bandingkan dengan penguatan terpisah Bab 4 yang mencapai 1.566,7 A. Latihan: Jelaskan mengapa lonjakan arus sesaat (transien milidetik pertama) tetap tinggi meskipun arus tunaknya hanya 40 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung arus puncak transien sub-siklus akibat energi induktansi medan.</p>
  <h4>Keterkaitan</h4><p>Menjadi kontras langsung terhadap respon hubung singkat generator penguatan terpisah (Bab 4.D).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemutus daya arus lebih bisa dilewati seluruhnya hanya karena arus hubung singkat tunak generator shunt kecil.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik Pengaturan Medan (Load-Excitation Curve)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan seberapa besar arus medan I_sh yang harus dinaikkan saat beban bertambah demi menjaga V_t tetap konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak kebutuhan penguatan arus medan untuk kompensasi beban penuh pada kecepatan nominal.</p>
  <h4>Poin bahasan</h4><p>Untuk menjaga V_t tetap konstan dari tanpa beban ke beban penuh, operator atau AVR harus menaikkan I_sh dengan menurunkan nilai rheostat medan. Sumber: [S6] Al-Mustaqbal 2024.<br/>Grafik I_f terhadap I_L pada V_t konstan disebut karakteristik pengaturan (armature/load regulation curve). Sumber: [S2] IEEE Std 113-1985.<br/>Selisih arus medan Delta I_f = I_f,FL - I_f,NL menjadi data kunci untuk menghitung jumlah lilitan kumparan seri bila mesin hendak diubah menjadi generator kompon datar. Sumber: [S8] Univ. of Diyala.<br/>Kenaikan I_f yang terlalu besar menandakan efek reaksi jangkar dan resistansi jangkar yang tinggi. Sumber: [S1] Chapman 2012.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta I_f = I_f,FL - I_f,NL adalah tambahan arus eksitasi shunt yang dibutuhkan untuk mempertahankan V_t nominal pada beban penuh (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur I_f,NL agar V_t = V_rated pada I_L = 0. 2) Ukur I_f,FL agar V_t = V_rated pada I_L = I_rated. 3) Hitung kebutuhan kompensasi GGM tambahan = N_sh x (I_f,FL - I_f,NL).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt 220 V (N_sh = 1.000 lilitan) membutuhkan I_f,NL = 2,00 A pada beban nol dan I_f,FL = 2,55 A pada beban penuh I_L = 110 A untuk mempertahankan 220 V. Tambahan GGM yang dibutuhkan adalah 1.000 x (2,55 - 2,00) = 550 At/kutub. Bila ditambahkan lilitan seri yang dilewati 110 A, cukup 550 / 110 = 5 lilitan/kutub untuk menjadi kompon datar. Latihan: Mengapa kurva I_f vs I_L sedikit melengkung ke atas di dekat beban penuh?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian pengatur AVR berbasis MOSFET/PWM.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan perancangan langsung dari generator shunt menuju generator kompon datar di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung tambahan lilitan seri hanya dari jatuh tegangan I_a R_a tanpa memperhitungkan kebutuhan GGM penyeimbang reaksi jangkar.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi Generator Shunt: Pengisian Baterai dan Eksitasi</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan generator shunt sangat sesuai untuk mengisi bank baterai dan menjadi eksiter mesin sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kesesuaian karakteristik tegangan agak menurun (drooping) generator shunt terhadap profil arus pengisian baterai.</p>
  <h4>Poin bahasan</h4><p>Karakteristik tegangan yang sedikit turun saat arus meningkat secara alami mencegah arus pengisian awal melonjak merusak baterai kosong. Sumber: [S1] Chapman 2012.<br/>Apabila penggerak mula berhenti tiba-tiba saat mengisi baterai, polaritas arus balik di belitan shunt tetap searah sehingga generator berubah menjadi motor searah putaran yang sama (bukan terbalik). Sumber: [S6] Al-Mustaqbal 2024.<br/>Meski begitu, dioda pemblokir atau relai arus balik (reverse current cutout) wajib dipasang agar baterai tidak terkuras habis memutar generator. Sumber: [S4] IEEE Std 45.<br/>Generator shunt juga luas digunakan sebagai pilot/main exciter pada pembangkit listrik sinkron konvensional. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>V_float tegangan pengisian mengambang baterai (V), dan V_boost tegangan pengisian cepat (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung arus pengisian awal I_chg = (V_gen - V_bat) / (R_a + R_kabel). 2) Pastikan I_chg tidak melebihi batas C-rate baterai maupun I_rated generator. 3) Pasang proteksi arus balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bank baterai 110 V memiliki tegangan kosong 105 V dan resistansi internal total termasuk kabel 0,25 Ohm. Generator shunt disetel pada V_t = 120 V (ber-rating 80 A). Arus pengisian awal adalah (120 - 105) / 0,25 = 60 A (aman di bawah 80 A). Saat baterai penuh (118 V), arus turun halus ke 8 A. Latihan: Mengapa generator seri murni tidak aman digunakan untuk mengisi baterai?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pengisian multi-tahap (bulk/absorption/float) BMS lithium.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan aplikasi nyata dari kurva jatuh lembut Bab 7 sebelum beranjak ke generator seri Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan generator shunt paralel ke baterai dengan polaritas terbalik yang memicu arus hubung singkat ganda.</p>
  </details>
  <details>
  <summary><h3>E. Operasi Paralel Dua Generator Shunt dan Pembagian Beban</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa dua generator shunt secara alami berbagi beban secara stabil tanpa kabel pemerata (equalizer).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pembagian arus beban di antara dua generator shunt dengan regulasi tegangan berbeda.</p>
  <h4>Poin bahasan</h4><p>Dua generator shunt dapat diparalel dengan syarat tegangan terminal sama, polaritas sama, dan keduanya memiliki karakteristik tegangan menurun (drooping). Sumber: [S1] Chapman 2012.<br/>Apabila satu generator cenderung mengambil beban lebih besar, tegangan terminalnya turun lebih banyak sehingga beban otomatis kembali terbagi ke generator lainnya. Sumber: [S6] Al-Mustaqbal 2024.<br/>Berbeda dengan generator kompon, generator shunt paralel tidak memerlukan busbar pemerata (equalizer bar). Sumber: [S4] IEEE Std 45.<br/>Penyetelan rheostat medan masing-masing mesin mengatur rasio pembagian arus beban sesuai kapasitas ratingnya. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta V adalah selisih tegangan dari beban nol ke beban saat ini (V); V_bus tegangan busbar bersama (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Susun persamaan garis lurus masing-masing generator: V_bus = V_NL1 - m_1 I_1 = V_NL2 - m_2 I_2. 2) Gunakan kendala I_1 + I_2 = I_total. 3) Selesaikan untuk I_1, I_2, dan V_bus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua generator shunt disetel V_NL = 240 V dan diparalel menyuplai total beban I_total = 150 A. Gen 1 (kemiringan m_1 = 0,20 V/A) dan Gen 2 (m_2 = 0,10 V/A). Dari 0,20 I_1 = 0,10 I_2 diperoleh I_2 = 2 I_1. Karena I_1 + I_2 = 150 A, maka I_1 = 50 A, I_2 = 100 A, dan V_bus = 240 - (0,20 x 50) = 230,0 V. Latihan: Tentukan arus masing-masing generator jika V_NL Gen 1 dinaikkan ke 243 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur sinkronisasi sudut fasa (hanya berlaku untuk generator AC).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan perbandingan penting terhadap kebutuhan equalizer bar generator kompon di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan generator kedua ke busbar bertegangan sebelum tegangan tanpa beban keduanya disamakan terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Generator DC Seri: Arus Tinggi dan Karakteristik Tegangan Naik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi, mekanisme build-up khusus beban terhubung, serta karakteristik tegangan menaik generator DC seri.</p>
  <details>
  <summary><h3>A. Persamaan Rangkaian dan Kesamaan Arus (I_a = I_se = I_L)</h3></summary>
  <p><strong>Catatan:</strong> Memahami perilaku generator di mana fluks kutub sepenuhnya dikendalikan oleh arus beban eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung E_g, V_t, dan daya keluaran generator DC seri pada berbagai nilai beban.</p>
  <h4>Poin bahasan</h4><p>Pada generator DC seri, belitan medan seri dihubungkan berderet dengan jangkar dan beban luar sehingga I_a = I_se = I_L. Sumber: [S1] Chapman 2012.<br/>Saat tanpa beban (I_L = 0), tidak ada arus medan yang mengalir sehingga generator hanya menghasilkan tegangan sisa kecil E_res. Sumber: [S6] Al-Mustaqbal 2024.<br/>Tegangan terminal dihitung dari V_t = E_g - I_a (R_a + R_se) - V_brush. Sumber: [S7] NIT Education 2021.<br/>Karena seluruh arus beban melewati kumparan medan, jumlah lilitan seri sedikit namun berpenampang tebal. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>R_total,int = R_a + R_se adalah resistansi dalam gabungan jangkar dan medan seri (Ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan arus beban I_L = I_a = I_se. 2) Baca E_g pada I_se dari kurva OCC. 3) Hitung V_t = E_g - I_a x (R_a + R_se) - V_brush.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator seri memiliki R_a = 0,20 Ohm, R_se = 0,10 Ohm, dan V_brush = 2,0 V. Ketika menyuplai beban I_L = 50 A, kurva OCC pada I_se = 50 A menunjukkan E_g = 135,0 V. Maka V_t = 135,0 - 50 x (0,20 + 0,10) - 2,0 = 135,0 - 15,0 - 2,0 = 118,0 V. Latihan: Hitung V_t jika beban dilepas total (I_L = 0) dan tegangan sisa E_res = 5,0 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas motor DC seri (dibahas di Buku 01).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman karakteristik menaik (rising characteristic) di Subbab 8.B dan 8.C.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menguji kenaikan tegangan generator seri dalam kondisi rangkaian terbuka (open-circuit) tanpa beban terpasang.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Build-Up dan Resistansi Beban Kritis Generator Seri</h3></summary>
  <p><strong>Catatan:</strong> Memahami kebalikan logika antara generator shunt dan seri dalam hal resistansi beban eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas maksimum resistansi total rangkaian (R_L + R_a + R_se) agar generator seri dapat membangkitkan tegangan.</p>
  <h4>Poin bahasan</h4><p>Berbeda dengan generator shunt yang build-up saat tanpa beban, generator seri wajib dihubungkan ke beban agar arus eksitasi mengalir. Sumber: [S6] Al-Mustaqbal 2024.<br/>Total resistansi rangkaian adalah R_tot = R_L + R_a + R_se. Sumber: [S7] NIT Education 2021.<br/>Resistansi kritis R_c adalah kemiringan garis singgung bagian linear awal kurva OCC (E_0 vs I_se). Sumber: [S8] Univ. of Diyala.<br/>Jika resistansi beban R_L terlalu besar sehingga R_tot > R_c, generator seri gagal membangun tegangan. Sumber: [S1] Chapman 2012.</p>
  <h4>Definisi &amp; notasi</h4><p>R_L,max = R_c - (R_a + R_se) adalah resistansi beban maksimum agar generator seri tetap tereksitasi (Ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan R_c dari garis singgung awal kurva OCC terhadap arus seri. 2) Kurangkan resistansi dalam R_a + R_se. 3) Verifikasi resistansi beban R_L lebih kecil daripada R_L,max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator seri memiliki R_a = 0,25 Ohm, R_se = 0,15 Ohm, dan kemiringan garis singgung awal OCC sebesar R_c = 4,0 Ohm (misal 80 V pada 20 A). Maka resistansi beban maksimum yang diperbolehkan adalah R_L,max = 4,0 - (0,25 + 0,15) = 3,60 Ohm. Bila dihubungkan ke beban lampu beresistansi 5,0 Ohm, generator hanya mengeluarkan tegangan sisa! Latihan: Tentukan nilai R_L agar generator seri beroperasi di atas titik kritis dengan margin 50 persen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas respon transien ketika sakelar beban resistif besar ditutup mendadak.</p>
  <h4>Keterkaitan</h4><p>Mengontraskan syarat build-up Bab 6 (shunt) dengan syarat beban tertutup generator seri.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan resistansi kritis R_c generator seri dengan R_L murni tanpa mengurangkan R_a + R_se.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik Internal dan Eksternal Menaik hingga Saturasi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kurva tegangan terminal yang justru naik tajam saat arus beban bertambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan zona kenaikan linear, titik puncak tegangan, serta zona penurunan tajam akibat saturasi dan reaksi jangkar.</p>
  <h4>Poin bahasan</h4><p>Pada beban ringan hingga menengah, peningkatan arus I_L memperkuat fluks kutub sehingga tegangan terminal V_t naik curam (rising characteristic). Sumber: [S1] Chapman 2012.<br/>Setelah inti besi memasuki saturasi magnetik, fluks tidak lagi bertambah proporsional sedangkan jatuh I_a (R_a + R_se) dan reaksi jangkar V_AR terus membesar. Sumber: [S6] Al-Mustaqbal 2024.<br/>Pada titik beban puncak tertentu, V_t mencapai maksimum lalu mulai melandai dan akhirnya turun curam mendekati nol. Sumber: [S7] NIT Education 2021.<br/>Daerah melandai turun di kanan titik puncak inilah yang dimanfaatkan sebagai sumber arus hampir konstan (constant-current characteristic). Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>I_peak adalah arus beban di mana tegangan terminal V_t mencapai puncak tertingginya (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung E_g dari OCC pada titik I_L. 2) Kurangkan V_AR dan I_L(R_a + R_se) + V_brush untuk memperoleh V_t. 3) Plot V_t vs I_L guna menemukan titik puncak I_peak dan daerah jatuh arus konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada beban 20 A, generator seri menghasilkan V_t = 70 V; di 40 A naik ke 125 V; di 60 A mencapai puncak 142 V; dan di 80 A (saturasi kuat) turun kembali ke 128 V. Di antara 60 A dan 80 A, perubahan beban besar hanya mengubah arus relatif kecil sehingga cocok untuk aplikasi las busur atau seri lampu. Latihan: Mengapa generator seri tidak cocok untuk sistem penerangan rumah tangga paralel tegangan konstan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi dinamis busur api las DC.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi penerapan generator seri sebagai booster saluran transmisi DC di Subbab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan beban paralel rumah tangga yang mengharapkan tegangan konstan 220 V ke keluaran generator seri.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi Generator Seri: Booster Tegangan Saluran DC</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan karakteristik menaik generator seri untuk mengompensasi jatuh tegangan I_L R_line pada kabel feeder panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang parameter kemiringan tegangan generator booster seri agar tegangan di ujung beban jauh tetap konstan.</p>
  <h4>Poin bahasan</h4><p>Karena tegangan terminal generator seri naik proporsional terhadap arus beban, mesin ini dipasang seri di saluran feeder DC panjang untuk melawan jatuh tegangan I_L x R_line. Sumber: [S1] Chapman 2012.<br/>Bila kemiringan tegangan booster (sebelum saturasi) tepat sama dengan resistansi saluran R_line, tegangan di ujung beban tetap konstan dari beban ringan ke penuh. Sumber: [S6] Al-Mustaqbal 2024.<br/>Generator seri booster wajib dioperasikan pada daerah linear kurva magnetisasi (di bawah titik lutut saturasi). Sumber: [S7] NIT Education 2021.<br/>Resistor diverter paralel digunakan untuk menyetel halus gradien kenaikan tegangan booster agar tepat menyamai R_line. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>R_line adalah resistansi total saluran bolak-balik feeder DC (Ohm); k_b adalah gradien kenaikan tegangan booster (V/A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jatuh tegangan saluran pada beban penuh: Delta V_line = I_max x R_line. 2) Pilih booster yang menghasilkan tegangan bersih V_b = Delta V_line pada arus I_max. 3) Pasang diverter jika gradien booster terlalu tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Feeder DC 250 V sepanjang 1 km memiliki resistansi bolak-balik R_line = 0,15 Ohm. Pada beban penuh 200 A, jatuh tegangan saluran adalah 200 x 0,15 = 30,0 V (ujung beban anjlok ke 220 V). Dipasang generator seri booster berdaya 200 A x 30 V = 6 kW yang memberikan +30 V bersih pada 200 A sehingga ujung beban terjaga di 250 V konstan. Latihan: Jika arus beban turun menjadi 100 A, berapa kenaikan tegangan booster ideal yang dibutuhkan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas booster elektronika daya DC-DC boost converter.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti aplikasi praktis kurva menaik generator seri sebelum digabung menjadi generator kompon Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memilih booster seri yang sudah jenuh di setengah beban sehingga tegangan ujung beban tetap anjlok pada beban penuh.</p>
  </details>
  <details>
  <summary><h3>E. Operasi Paralel Generator Seri dan Bahaya Arus Sirkulasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketidakstabilan inheren generator seri paralel tanpa kabel equalizer dan cara mengatasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa generator seri yang terganggu naik arus akan terus merebut beban dari pasangannya.</p>
  <h4>Poin bahasan</h4><p>Pada karakteristik menaik, jika Gen 1 menerima sedikit tambahan beban, arusnya naik sehingga E_g1 ikut melonjak melampaui E_g2. Sumber: [S1] Chapman 2012.<br/>Akibatnya Gen 1 mengambil beban lebih besar lagi sementara arus Gen 2 turun hingga akhirnya terbalik arah menjadi motor! Sumber: [S6] Al-Mustaqbal 2024.<br/>Agar stabil saat diparalel, sambungan kedua ujung belitan medan seri wajib dijembatani kabel pemerata (equalizer bar) beresistansi sangat rendah. Sumber: [S4] IEEE Std 45.<br/>Kabel equalizer membuat kedua belitan seri terhubung paralel sehingga membagi arus eksitasi sesuai proporsi kebalikan resistansinya. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>Equalizer bar adalah konduktor berpenampang besar yang menghubungkan titik sambung jangkar-medan seri antargenerator paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hubungkan kedua kumparan seri secara paralel melalui equalizer bar. 2) Pastikan rasio resistansi seri memenuhi I_se1 / I_se2 = R_se2 / R_se1. 3) Tambahkan relai arus balik sebagai proteksi cadangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua generator seri paralel identik memiliki R_se1 = R_se2 = 0,04 Ohm dan dipasangi equalizer bar (R_eq mendekati 0). Saat total beban 200 A, walaupun arus jangkar Gen 1 sesaat naik ke 110 A, equalizer bar membagi arus medan tetap 100 A ke Gen 1 dan 100 A ke Gen 2 sehingga GGL keduanya seimbang dan tidak terjadi pelarian beban. Latihan: Apa yang terjadi jika kedua generator memiliki kapasitas berbeda (100 A dan 200 A) tetapi R_se dibuat sama besar?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem paralel droop digital inverter surya.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar mutlak bagi pembahasan paralel generator kompon di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan generator seri atau kompon paralel tanpa equalizer bar atau memakai kabel equalizer tipis beresistansi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Topologi Generator DC Kompon: Short-Shunt vs Long-Shunt</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara matematis kedua konfigurasi sambungan fisik belitan shunt dan seri pada generator DC kompon.</p>
  <details>
  <summary><h3>A. Persamaan Rangkaian Kompon Shunt Pendek (Short-Shunt)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis topologi di mana belitan shunt hanya terhubung paralel dengan jangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus shunt, arus jangkar, dan GGL internal E_g pada generator kompon short-shunt.</p>
  <h4>Poin bahasan</h4><p>Pada sambungan short-shunt, belitan medan shunt dipasang langsung di terminal jangkar, sedangkan belitan seri berada di luar (seri dengan beban). Sumber: [S1] Chapman 2012.<br/>Akibatnya arus medan seri sama persis dengan arus beban eksternal (I_se = I_L). Sumber: [S6] Al-Mustaqbal 2024.<br/>Tegangan yang menggerakkan belitan shunt lebih besar daripada tegangan terminal sebesar jatuh tegangan seri: V_sh = V_t + I_L x R_se. Sumber: [S4] IEEE Std 45.<br/>Arus jangkar mengikuti hubungan I_a = I_L + I_sh. Sumber: [S7] NIT Education 2021.</p>
  <h4>Definisi &amp; notasi</h4><p>V_sh adalah tegangan melintasi belitan shunt (V); I_sh = V_sh / R_sh (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung tegangan di ujung belitan shunt V_sh = V_t + I_L x R_se. 2) Hitung arus shunt I_sh = V_sh / R_sh. 3) Hitung arus jangkar I_a = I_L + I_sh. 4) Hitung E_g = V_sh + I_a x R_a + V_brush.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator kompon short-shunt menyuplai beban 220 V, I_L = 100 A dengan R_a = 0,10 Ohm, R_se = 0,04 Ohm, R_sh = 112 Ohm, dan V_brush = 2,0 V. Maka V_sh = 220 + (100 x 0,04) = 224,0 V. Arus shunt I_sh = 224,0 / 112 = 2,00 A. Arus jangkar I_a = 100 + 2,00 = 102,0 A. Jadi E_g = 224,0 + (102,0 x 0,10) + 2,0 = 236,2 V. Latihan: Tentukan rugi daya tembaga total gabungan jangkar, seri, dan shunt pada contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan efisiensi mekanis antara kedua topologi.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung saat membandingkan dengan sambungan long-shunt di Subbab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung I_sh = V_t / R_sh pada konfigurasi short-shunt sehingga mengabaikan jatuh tegangan I_L x R_se.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Rangkaian Kompon Shunt Panjang (Long-Shunt)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis topologi di mana belitan shunt terhubung paralel melintasi kombinasi seri jangkar dan medan seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus cabang dan E_g generator kompon long-shunt serta menilai selisihnya terhadap short-shunt.</p>
  <h4>Poin bahasan</h4><p>Pada sambungan long-shunt, belitan shunt terpasang di seberang terminal beban sehingga V_sh = V_t. Sumber: [S1] Chapman 2012.<br/>Arus yang melewati belitan seri sama persis dengan arus jangkar (I_se = I_a = I_L + I_sh). Sumber: [S6] Al-Mustaqbal 2024.<br/>Persamaan GGL internal menjadi E_g = V_t + I_a (R_a + R_se) + V_brush. Sumber: [S7] NIT Education 2021.<br/>Dalam praktik rekayasa, perbedaan kinerja listrik antara short-shunt dan long-shunt sangat kecil (umumnya di bawah 0,5 persen) sehingga sering dipilih berdasarkan kemudahan pengawatan fisik. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>I_se = I_a = I_L + I_sh adalah karakteristik arus unik sambungan long-shunt.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung I_sh = V_t / R_sh. 2) Hitung I_a = I_L + I_sh. 3) Hitung E_g = V_t + I_a x (R_a + R_se) + V_brush.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan mesin yang sama dari Subbab 9.A (220 V, I_L = 100 A, R_a = 0,10 Ohm, R_se = 0,04 Ohm, R_sh = 112 Ohm, V_brush = 2,0 V) disambung long-shunt: I_sh = 220 / 112 = 1,96 A, I_a = 101,96 A. Maka E_g = 220 + 101,96 x (0,10 + 0,04) + 2,0 = 236,27 V (hanya berselisih 0,07 V terhadap short-shunt!). Latihan: Jelaskan mengapa pada beban sangat kecil perbedaan E_g kedua sambungan makin tidak signifikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian isolasi belitan ganda.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 9.A sebelum melangkah ke perbandingan fluks kumulatif vs diferensial di Subbab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus medan seri long-shunt tetap sama dengan I_L tanpa menambahkan I_sh.</p>
  </details>
  <details>
  <summary><h3>C. Kompon Kumulatif vs Kompon Diferensial</h3></summary>
  <p><strong>Catatan:</strong> Membedakan arah penjumlahan GGM antara belitan shunt dan seri serta dampak drastisnya pada tegangan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fluks bersih per kutub dan mengidentifikasi profil tegangan kurva beban untuk kedua polaritas kompon.</p>
  <h4>Poin bahasan</h4><p>Pada kompon kumulatif, fluks medan seri searah dengan fluks shunt (Phi_total = Phi_sh + Phi_se) sehingga menaikkan GGL saat beban bertambah. Sumber: [S1] Chapman 2012.<br/>Pada kompon diferensial, fluks medan seri melawan fluks shunt (Phi_total = Phi_sh - Phi_se) sehingga tegangan terminal anjlok curam saat arus beban meningkat. Sumber: [S6] Al-Mustaqbal 2024.<br/>Kompon kumulatif mendominasi hampir seluruh aplikasi distribusi DC tegangan stabil. Sumber: [S4] IEEE Std 45.<br/>Kompon diferensial secara khusus hanya dipakai pada aplikasi pembatasan arus ekstrem seperti mesin las busur DC listrik. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>Phi_total = Phi_sh +/- Phi_se adalah fluks resultan bersih per kutub (Wb).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung GGM shunt F_sh = N_sh x I_sh. 2) Hitung GGM seri F_se = N_se x I_se. 3) Tambahkan untuk kumulatif atau kurangkan untuk diferensial lalu baca fluks pada kurva magnetisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator kompon memiliki F_sh = 2.400 At dan F_se = 600 At pada beban penuh. Pada sambungan kumulatif, F_net = 3.000 At (+25 persen penguatan). Pada sambungan diferensial, F_net = 1.800 At (-25 persen pelemahan), membuat tegangan anjlok tajam begitu arus naik. Latihan: Sebutkan bahaya jika polaritas kumparan seri tertukar pada generator distribusi bangunan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain dinamis reaktor seri pembatas arus las.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke klasifikasi tingkat komponisasi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kedua polaritas memberikan dampak positif pada stabilitas tegangan.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Resistansi Seri dan Saturasi terhadap Penguatan Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pertarungan antara kenaikan fluks seri melawan rugi I_a(R_a + R_se) dan saturasi inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah penambahan lilitan seri pada kondisi jenuh benar-benar efektif menaikkan tegangan terminal.</p>
  <h4>Poin bahasan</h4><p>Penambahan lilitan seri menaikkan GGL E_g secara efektif apabila inti kutub belum jenuh dalam (di sekitar lutut saturasi). Sumber: [S1] Chapman 2012.<br/>Bila inti sudah sangat jenuh, tambahan GGM seri tidak banyak menambah fluks sedangkan resistansi tambahan R_se tetap menimbulkan jatuh tegangan ohmik I_a R_se. Sumber: [S6] Al-Mustaqbal 2024.<br/>Desain ideal generator kompon menyeimbangkan jumlah lilitan seri N_se agar kenaikan GGL bersih tepat mengompensasi rugi dalam dan reaksi jangkar. Sumber: [S8] Univ. of Diyala.<br/>Penyesuaian akhir di pabrik selalu diverifikasi pada uji panas penuh karena kenaikan suhu mengubah R_sh dan R_se secara berbeda proporsi. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta E_se adalah kenaikan GGL akibat tambahan fluks seri (V); Delta V_drop = I_a R_se + V_AR adalah kerugian tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung kenaikan GGL Delta E_se dari kemiringan lokal OCC terhadap Delta F_se. 2) Bandingkan dengan jatuh tegangan ohmik I_se x R_se. 3) Jika Delta E_se > I_se R_se, maka tegangan bersih tetap naik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada beban 100 A, tambahan 4 lilitan seri (R_se = 0,04 Ohm) memberi Delta F_se = 400 At. Dari kemiringan OCC lokal sebesar 0,04 V/At, kenaikan GGL Delta E_se = 16,0 V, sementara rugi ohmik seri hanya 100 x 0,04 = 4,0 V. Kompensasi bersih positif sebesar +12,0 V! Latihan: Apa yang terjadi bila kemiringan OCC di daerah jenuh ekstrem turun menjadi 0,008 V/At?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi dimensi slot sepatu kutub secara CAD.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan bagi perhitungan presisi tingkat komponisasi di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menambah lilitan seri secara berlebihan pada inti yang sudah jenuh berat hanya memperbesar panas I^2 R tanpa menaikkan tegangan.</p>
  </details>
  <details>
  <summary><h3>E. Rugi Daya dan Efisiensi Relatif Konfigurasi Kompon</h3></summary>
  <p><strong>Catatan:</strong> Menghitung neraca rugi daya total generator kompon dan pengaruh pemakaian diverter paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi generator kompon pada beban penuh dengan memasukkan rugi belitan seri dan diverter.</p>
  <h4>Poin bahasan</h4><p>Total rugi tembaga generator kompon adalah jumlah rugi jangkar (I_a^2 R_a), rugi shunt (I_sh^2 R_sh), dan rugi seri (I_se^2 R_se atau gabungan diverter). Sumber: [S2] IEEE Std 113-1985.<br/>Apabila digunakan diverter R_div paralel dengan R_se, resistansi ekivalen seri turun menjadi R_eq = (R_se x R_div) / (R_se + R_div). Sumber: [S1] Chapman 2012.<br/>Rugi kontak sikat dan rugi rotasi (inti plus gesek-angin) dihitung serupa dengan generator shunt. Sumber: [S3] IEC 60034-1:2017.<br/>Efisiensi beban penuh generator kompon tipikal berada pada kisaran 85 persen hingga 93 persen tergantung kapasitas daya. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>R_se,eq = (R_se x R_div) / (R_se + R_div) adalah resistansi paralel ekivalen kumparan seri dan diverter (Ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung P_out = V_t x I_L. 2) Hitung P_cu,a = I_a^2 R_a, P_cu,sh = V_sh x I_sh, dan P_cu,se = I_total^2 x R_se,eq. 3) Tambahkan P_brush dan P_rot lalu hitung eta = P_out / (P_out + P_loss).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator kompon long-shunt 22 kW, 220 V (I_L = 100 A, I_sh = 2,0 A, I_a = 102 A) memiliki R_a = 0,10 Ohm, R_se = 0,04 Ohm tanpa diverter, V_brush = 2,0 V, dan P_rot = 700 W. Rugi: jangkar 1.040,4 W, seri 416,2 W, shunt 440,0 W, sikat 204,0 W, rotasi 700,0 W (total 2.800,6 W). Efisiensi = 22.000 / 24.800,6 = 88,71 persen. Latihan: Hitung pengurangan rugi daya seri apabila dipasang diverter R_div = 0,12 Ohm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rugi tambahan akibat riak harmonisa beban elektronika daya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis perbandingan efisiensi penuh lintas topologi di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melupakan perhitungan daya yang terbuang di dalam resistor diverter eksternal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Derajat Komponisasi: Under-, Flat-, dan Over-Compounded</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan, kurva tegangan, dan kriteria pemilihan tiga tingkat komponisasi kumulatif utama serta cara penalaannya.</p>
  <details>
  <summary><h3>A. Generator Under-Compounded (Tegangan Turun Ringan)</h3></summary>
  <p><strong>Catatan:</strong> Memahami karakter tegangan yang sedikit melandai turun di antara generator shunt dan kompon datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung regulasi tegangan dan menjelaskan kelebihan kestabilan paralel generator under-compounded.</p>
  <h4>Poin bahasan</h4><p>Pada generator under-compounded, lilitan seri tidak sepenuhnya mengompensasi jatuh tegangan I_a(R_a + R_se) dan reaksi jangkar. Sumber: [S1] Chapman 2012.<br/>Tegangan beban penuh sedikit lebih rendah dari tegangan tanpa beban (VR positif kecil, sekitar 1 persen hingga 4 persen). Sumber: [S6] Al-Mustaqbal 2024.<br/>Karakteristik sedikit menurun (drooping) membuat mesin ini sangat mudah dan stabil dioperasikan paralel. Sumber: [S4] IEEE Std 45.<br/>Cocok bagi beban lokal dekat ruang generator yang sensitif terhadap lonjakan tegangan sesaat. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat under-compounded: V_FL < V_NL namun lebih kaku (VR lebih kecil) daripada mode shunt murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur V_NL dan V_FL pada kondisi panas stabil. 2) Hitung VR = ((V_NL - V_FL) / V_FL) x 100 persen. 3) Verifikasi VR berada di rentang positif kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator kompon memiliki V_NL = 225,0 V dan V_FL = 220,0 V pada beban penuh 150 A. Regulasi tegangan adalah VR = ((225,0 - 220,0) / 220,0) x 100 = +2,27 persen (jauh lebih baik daripada mode shunt murni yang mencapai +10 persen). Latihan: Mengapa generator under-compounded memiliki kecenderungan pembagian beban paralel lebih baik dibanding over-compounded?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi tegangan digital dengan pengatur eksitasi PWM.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik awal spektrum tingkat komponisasi menuju flat- dan over-compounded.</p>
  <h4>Kesalahan umum</h4><p>Menyetel tegangan beban penuh di atas V_NL padahal spesifikasi instalasi meminta drooping stabil untuk beban baterai.</p>
  </details>
  <details>
  <summary><h3>B. Generator Flat-Compounded (Level-Compounded, VR = 0%)</h3></summary>
  <p><strong>Catatan:</strong> Memahami desain di mana tegangan beban penuh tepat sama dengan tegangan tanpa beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan lilitan seri per kutub agar V_FL = V_NL tercapai dan memetakan punuk lengkungan tengah.</p>
  <h4>Poin bahasan</h4><p>Pada generator flat-compounded, V_FL tepat sama dengan V_NL sehingga regulasi tegangan VR = 0 persen. Sumber: [S1] Chapman 2012.<br/>Akibat bentuk lengkungan saturasi kurva OCC, tegangan pada setengah beban (50 persen I_rated) umumnya sedikit naik (punuk/hump) sekitar 1 persen hingga 3 persen di atas V_NL. Sumber: [S6] Al-Mustaqbal 2024.<br/>Sangat ideal untuk menyuplai beban pencahayaan, gedung, dan panel kontrol jarak dekat tanpa kabel feeder panjang. Sumber: [S4] IEEE Std 45.<br/>IEC 60034-1 mensyaratkan deviasi maksimum punuk tegangan di tengah rentang beban dilaporkan pada lembar data uji. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Flat-compounded: V_FL = V_NL sehingga VR = 0 persen (meski V_50% biasanya sedikit di atas V_NL).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Dari uji beban shunt (Subbab 7.C), dapatkan tambahan GGM Delta AT = N_sh x (I_f,FL - I_f,NL). 2) Bagi dengan arus beban penuh I_se,FL untuk memperoleh jumlah lilitan seri N_se = Delta AT / I_se,FL. 3) Bulatkan ke atas dan haluskan dengan diverter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator 220 V, 100 A memiliki N_sh = 1.000 lilitan. Uji beban menunjukkan I_f harus naik dari 2,10 A (tanpa beban) ke 2,60 A (beban penuh) agar V_t tetap 220 V. Kebutuhan GGM seri = 1.000 x (2,60 - 2,10) = 500 At/kutub. Jumlah lilitan seri = 500 / 100 = 5 lilitan/kutub. Latihan: Jelaskan mengapa pada beban 50 A tegangan generator flat-compounded biasanya terbaca sekitar 224 V, bukan tepat 220 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain kurva magnetisasi inti paduan khusus untuk menghilangkan punuk tengah.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar acuan untuk distribusi DC jarak pendek gedung dan kapal laut.</p>
  <h4>Kesalahan umum</h4><p>Menghitung N_se = 5 lilitan hanya dari nilai teori tanpa memasang diverter untuk koreksi pembulatan lilitan bulat.</p>
  </details>
  <details>
  <summary><h3>C. Generator Over-Compounded (Kompensasi Feeder Panjang)</h3></summary>
  <p><strong>Catatan:</strong> Mendesain generator dengan tegangan beban penuh sengaja lebih tinggi daripada tegangan tanpa beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai V_FL yang tepat agar tegangan di ujung saluran feeder jarak jauh tetap konstan nominal.</p>
  <h4>Poin bahasan</h4><p>Generator over-compounded menghasilkan V_FL lebih tinggi daripada V_NL (VR negatif, umumnya -5 persen hingga -12 persen). Sumber: [S1] Chapman 2012.<br/>Kenaikan tegangan ekstra ini dirancang tepat menyamai jatuh tegangan kabel feeder panjang (I_L x R_line) menuju pusat beban jauh. Sumber: [S6] Al-Mustaqbal 2024.<br/>Sebagai contoh klasik, tegangan tanpa beban disetel 220 V dan tegangan beban penuh di terminal generator naik menjadi 242 V sehingga di ujung beban tetap tepat 220 V. Sumber: [S4] IEEE Std 45.<br/>Peralatan yang dipasang tepat di sebelah ruang generator harus tahan terhadap kenaikan tegangan maksimum V_FL tersebut. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta V_line = I_rated x R_line adalah jatuh tegangan total kabel saluran pergi-pulang menuju beban jauh (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jatuh tegangan kabel Delta V_line = I_rated x R_line. 2) Tetapkan target terminal beban penuh generator V_FL = V_beban_nom + Delta V_line. 3) Hitung lilitan seri atau penyetelan diverter yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban DC jauh (nominal 250 V, arus penuh 120 A) dihubungkan lewat kabel feeder dengan resistansi bolak-balik R_line = 0,15 Ohm. Jatuh tegangan saluran = 120 x 0,15 = 18,0 V. Generator disetel over-compounded dengan V_NL = 250 V dan V_FL = 250 + 18,0 = 268 V (VR = ((250 - 268) / 268) x 100 = -6,72 persen). Latihan: Hitung tegangan aktual di ujung beban pada beban penuh dan setengah beban.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi tegangan pada feeder dengan percabangan beban terdistribusi tidak merata.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep booster seri Bab 8 ke solusi tunggal generator kompon Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang beban lampu lokal ber-rating 220 V langsung di busbar generator over-compounded yang naik ke 250 V saat beban penuh.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Kebutuhan Lilitan Seri (Metode Amp-Turn)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan prosedur kalkulasi presisi untuk mengonversi generator shunt menjadi kompon kumulatif sesuai target VR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah lilitan seri N_se per kutub dan kebutuhan resistor diverter berdasarkan data uji OCC dan beban.</p>
  <h4>Poin bahasan</h4><p>Jumlah lilitan seri selalu lebih ekonomis jika dirancang sedikit berlebih (over-designed sekitar 10 persen hingga 20 persen) lalu disesuaikan turun dengan diverter paralel. Sumber: [S6] Al-Mustaqbal 2024.<br/>Pada sambungan short-shunt, arus penggerak seri adalah I_L; pada long-shunt, arus penggerak seri adalah I_a = I_L + I_sh. Sumber: [S1] Chapman 2012.<br/>Bila tersedia data uji arus medan beban I_f,NL dan I_f,FL dari mode shunt, jumlah lilitan seri dihitung langsung dari selisih GGM. Sumber: [S8] Univ. of Diyala.<br/>Pendekatan ini jauh lebih akurat daripada sekadar menghitung jatuh I_a R_a karena secara otomatis memuat efek reaksi jangkar dan saturasi. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>AT_se,req = N_sh x (I_f,FL - I_f,NL) adalah tambahan lilitan-ampere per kutub pada beban penuh (At).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan V_NL dan target V_FL. 2) Cari arus medan shunt yang diperlukan untuk V_NL (I_f,NL) dan untuk V_FL pada beban penuh (I_f,FL). 3) Hitung N_se = (N_sh x (I_f,FL - I_f,NL)) / I_se,FL.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator short-shunt 240 V, 150 A memiliki N_sh = 1.200 lilitan. Agar tetap 240 V pada tanpa beban butuh I_f = 2,00 A; agar mencapai target over-compounded 258 V pada beban penuh 150 A butuh I_f = 2,75 A (termasuk kompensasi reaksi jangkar). Maka AT_se = 1.200 x (2,75 - 2,00) = 900 At/kutub, sehingga N_se = 900 / 150 = 6 lilitan/kutub. Latihan: Jika hanya tersedia belitan seri pabrikan 8 lilitan/kutub (R_se = 0,04 Ohm), hitung resistansi diverter paralel agar arus efektif setara 6 lilitan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan dimensi kawat pita tembaga dan ruang jendela kutub stator.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara langsung konsep diverter Bab 3 Subbab 3.D dan kurva beban Bab 7 Subbab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai pembulatan lilitan ke bawah sehingga generator gagal mencapai target tegangan beban penuh tanpa cara perbaikan mudah.</p>
  </details>
  <details>
  <summary><h3>E. Komponisasi Diferensial untuk Aplikasi Khusus (Las Busur DC)</h3></summary>
  <p><strong>Catatan:</strong> Memahami pemanfaatan sengaja efek demagnetisasi kumparan seri untuk menciptakan sifat arus terbatas aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan profil kurva tegangan jatuh curam (drooping ekstrem) pada generator las busur listrik DC.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari distribusi daya umum, mesin las busur membutuhkan tegangan terbuka tinggi (60 V hingga 80 V) untuk menyalakan busur lalu turun cepat ke 20 V hingga 30 V saat arus las mengalir. Sumber: [S1] Chapman 2012.<br/>Generator kompon diferensial memenuhi sifat ini secara alami karena arus besar saat elektroda menyentuh benda kerja langsung melawan fluks shunt. Sumber: [S6] Al-Mustaqbal 2024.<br/>Bahkan saat hubung singkat penuh (elektroda menempel), tegangan turun mendekati nol sehingga arus las tetap aman terbatas di kisaran rating mesin. Sumber: [S2] IEEE Std 113-1985.<br/>Variasi pengaturan rheostat shunt atau tap lilitan seri mengatur batas arus maksimum pengelasan. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>V_OC adalah tegangan rangkaian terbuka penyaalan busur (V), dan V_arc tegangan kerja stabil saat pengelasan (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Verifikasi koneksi kumparan seri berlawanan polaritas terhadap shunt. 2) Plot V_t vs I_L hingga titik hubung singkat I_sc. 3) Pastikan arus maksimum pengelasan sesuai kapasitas termal duty cycle mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator las kompon diferensial memiliki V_OC = 75 V. Saat mengelas pada arus I_arc = 200 A, fluks seri mengurangi GGM bersih sehingga tegangan terminal turun ke 28 V (daya busur 5,6 kW). Jika elektroda lengket (V_t = 0), arus hubung singkat tertahan aman di 260 A. Latihan: Mengapa generator shunt murni atau over-compounded tidak aman untuk mengelas busur manual?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mesin las inverter IGBT frekuensi tinggi modern.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan variasi derajat komponisasi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menyambung generator las sebagai kumulatif sehingga arus hubung singkat saat elektroda menempel langsung meledakkan kumparan jangkar.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Perbandingan Kurva V-I Seluruh Derajat Komponisasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan sintesis visual dan kuantitatif dari over-, flat-, under-, shunt, hingga diferensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi relatif kelima kurva eksternal terhadap sumbu arus beban dan memilih tipe terbaik untuk kasus nyata.</p>
  <h4>Poin bahasan</h4><p>Pada titik awal tanpa beban yang sama (V_NL), urutan kurva dari tertinggi ke terendah saat beban naik adalah: over-compounded, flat-compounded, under-compounded, shunt murni, dan diferensial. Sumber: [S1] Chapman 2012.<br/>Semakin kuat rasio lilitan seri kumulatif, semakin kaku atau menaik tegangan terminalnya namun makin rendah kestabilan paralel tanpa equalizer. Sumber: [S6] Al-Mustaqbal 2024.<br/>Kesesuaian beban selalu menentukan pilihan: kabel panjang butuh over-compounded, distribusi lokal butuh flat-compounded, paralel tanpa equalizer butuh shunt/under-compounded, dan las butuh diferensial. Sumber: [S4] IEEE Std 45.<br/>Data uji pabrikan umumnya dicantumkan dalam persentase komponisasi relatif terhadap tegangan nominal. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks komponisasi menyatakan ((V_FL - V_NL) / V_NL) x 100 persen (nilai positif berarti over-compounded).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Samakan titik acuan V_NL. 2) Plot nilai V_FL masing-masing konfigurasi pada I_L = I_rated. 3) Cocokkan kemiringan kurva dengan kebutuhan regulasi beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lima konfigurasi ber-V_NL = 220 V pada beban penuh 100 A menghasilkan: over-compounded (238 V), flat-compounded (220 V), under-compounded (214 V), shunt murni (198 V), dan diferensial (110 V). Latihan: Pilih konfigurasi paling tepat untuk masing-masing aplikasi: (a) panel lampu lokal 50 m, (b) beban tambang kabel 800 m, dan (c) las busur manual.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis perbandingan biaya material tembaga stator antar-varian.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar keputusan bagi Bab 12 (operasi paralel) dan Bab 14 (panduan seleksi aplikasi).</p>
  <h4>Kesalahan umum</h4><p>Memilih derajat komponisasi hanya dari klaim VR = 0 persen tanpa memeriksa tinggi punuk tegangan pada setengah beban.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Analisis Transien Beban, Pelepasan Beban, dan Rugi-Rugi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas respon dinamis generator DC saat beban masuk atau dilepas mendadak serta pemetaan seluruh komponen rugi daya.</p>
  <details>
  <summary><h3>A. Respon Tegangan Saat Penambahan Beban Mendadak (Load Acceptance)</h3></summary>
  <p><strong>Catatan:</strong> Memahami urutan kejadian fisik dari milidetik pertama hingga stabil termal ketika sakelar beban besar ditutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan lonjakan turun tegangan sesaat akibat induktansi/resistansi jangkar dari respon lambat fluks medan.</p>
  <h4>Poin bahasan</h4><p>Saat beban berat dimasukkan seketika, arus jangkar melonjak cepat sementara fluks kutub berubah lebih lambat karena konstanta waktu induktansi medan tau_f = L_f / R_f. Sumber: [S1] Chapman 2012.<br/>Penurunan tegangan seketika didominasi oleh I_a R_a dan induktansi bocor jangkar sebelum efek penurunan kecepatan penggerak mula masuk. Sumber: [S3] IEC 60034-1:2017.<br/>Pada generator kompon kumulatif, arus beban mendadak juga masuk ke belitan seri sehingga memberi respon pemulihan fluks lebih cepat daripada AVR lambat. Sumber: [S4] IEEE Std 45.<br/>Waktu pemulihan (recovery time) bergantung pada kecepatan governor mekanis dan konstanta waktu eksitasi. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>tau_f = L_f / R_f adalah konstanta waktu magnetik belitan medan (detik).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung konstanta waktu medan tau_f = L_f / R_f. 2) Estimasi penurunan tegangan sesaat Delta V_inst = Delta I_a x R_a. 3) Verifikasi pemulihan penuh setelah 3 hingga 5 kali tau_f.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Belitan medan shunt generator memiliki L_f = 10 H dan R_f = 100 Ohm, maka konstanta waktu tau_f = 10 / 100 = 0,10 detik. Respon eksitasi membutuhkan sekitar 3 x 0,10 = 0,30 hingga 0,50 detik untuk mencapai keadaan tunak baru pasca perubahan beban. Latihan: Mengapa konstanta waktu belitan seri jauh lebih cepat daripada belitan shunt?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan ruang keadaan (state-space) orde penuh dengan saturasi dinamis.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke fenomena kebalikannya, yaitu pelepasan beban (load rejection) di Subbab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan terminal langsung berpindah ke titik tunak kurva eksternal dalam waktu nol milidetik.</p>
  </details>
  <details>
  <summary><h3>B. Pelepasan Beban Mendadak (Load Rejection) dan Lonjakan Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bahaya kenaikan tegangan lebih (overvoltage) saat pemutus beban trip pada arus penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi kenaikan tegangan puncak pasca-pelepasan beban pada generator over-compounded.</p>
  <h4>Poin bahasan</h4><p>Ketika beban penuh tiba-tiba putus akibat trip pemutus tenaga, jatuh tegangan I_a R_a dan reaksi jangkar V_AR langsung menghilang seketika. Sumber: [S1] Chapman 2012.<br/>Pada saat bersamaan, penggerak mula yang kehilangan beban mekanis mengalami lonjakan kecepatan sementara (overspeed transient) sekitar 5 persen hingga 15 persen sebelum governor menutup katup. Sumber: [S3] IEC 60034-1:2017.<br/>Gabungan hilangnya jatuh tegangan dan kenaikan kecepatan menghasilkan lonjakan tegangan terminal tinggi yang berbahaya bagi beban sensitif paralel lainnya. Sumber: [S4] IEEE Std 45.<br/>Generator over-compounded yang memiliki V_FL tinggi tetap berisiko mengalami overshoot tegangan saat perpindahan cepat dari beban penuh ke beban ringan. Sumber: [S6] Al-Mustaqbal 2024.</p>
  <h4>Definisi &amp; notasi</h4><p>V_peak,lr adalah tegangan puncak sesaat akibat pelepasan beban mendadak (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung GGL E_g sesaat sebelum trip (E_g = V_FL + I_a R_a + V_brush). 2) Kalikan dengan faktor kenaikan kecepatan sementara k_os = N_peak / N_rated. 3) Verifikasi V_peak,lr tidak melewati batas isolasi sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt 220 V sedang membawa beban penuh dengan E_g = 238 V. Saat pemutus utama trip mendadak, kecepatan diesel naik sesaat 10 persen (k_os = 1,10) sebelum governor bereaksi. Tegangan terminal sesaat dapat melonjak ke sekitar 238 x 1,10 = 261,8 V (+19 persen di atas nominal!). Latihan: Sebutkan dua alat proteksi yang dapat melindungi peralatan sensitif dari lonjakan tegangan pelepasan beban.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain peredam surja RC pada papan distribusi.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan teknis pentingnya penyetelan proteksi overvoltage pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan peralatan elektronik tanpa proteksi overvoltage terhubung di busbar yang sama dengan beban motor industri besar yang sering trip.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Lengkap Rugi Daya pada Generator DC</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan rugi konstan (tidak bergantung arus beban) dan rugi variabel (sebanding kuadrat arus beban).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kelima kategori rugi daya generator DC untuk persiapan analisis efisiensi maksimum.</p>
  <h4>Poin bahasan</h4><p>Rugi tembaga variabel meliputi rugi jangkar (I_a^2 R_a), rugi medan seri (I_se^2 R_se), dan rugi interpol/kompensasi. Sumber: [S2] IEEE Std 113-1985.<br/>Rugi kontak sikat (V_brush x I_a) meningkat linear terhadap arus jangkar (bukan kuadratik bila V_brush diasumsikan konstan 2 V). Sumber: [S1] Chapman 2012.<br/>Rugi konstan meliputi rugi eksitasi shunt (V_t x I_sh pada V_t tetap), rugi inti besi (histeresis dan arus eddy), serta rugi gesek-angin (windage dan bantalan). Sumber: [S3] IEC 60034-1:2017.<br/>Rugi stray-load mencakup rugi harmonisa gigi jangkar dan arus eddy lokal yang biasanya diestimasi 1 persen dari daya keluaran penuh. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>P_const = P_core + P_fw + P_sh adalah rugi tetap (W); P_var = I_a^2 R_tot adalah rugi kuadratik terhadap arus (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kelompokkan rugi konstan P_const. 2) Kelompokkan rugi variabel P_var = I_a^2 (R_a + R_se). 3) Hitung rugi sikat P_brush = V_brush x I_a dan stray-load bila dipersyaratkan standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator kompon 50 kW, 250 V memiliki P_core = 900 W, P_fw = 700 W, P_sh = 500 W (total P_const = 2.100 W). Pada I_a = 202 A dengan R_a + R_se = 0,06 Ohm, rugi variabel = (202^2) x 0,06 = 2.448,2 W, dan rugi sikat = 2 x 202 = 404 W. Total seluruh rugi adalah 4.952,2 W. Latihan: Tentukan berapa persen kontribusi rugi tembaga variabel terhadap total rugi mesin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengukuran terpisah rugi windage melalui uji deselerasi mekanis.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk menghitung titik efisiensi maksimum di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan rugi medan seri sebagai rugi konstan padahal ia berubah kuadratik terhadap arus beban.</p>
  </details>
  <details>
  <summary><h3>D. Kondisi Efisiensi Maksimum pada Generator DC</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan titik beban optimal di mana rugi konstan tepat sama dengan rugi variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus beban efisiensi maksimum I_L,opt dan membandingkannya dengan rating arus nominal.</p>
  <h4>Poin bahasan</h4><p>Diferensiasi rumus efisiensi terhadap arus beban (d(eta)/dI_L = 0) menunjukkan efisiensi maksimum terjadi tepat ketika rugi variabel menyamai rugi konstan (I_a^2 R_eq = P_const). Sumber: [S1] Chapman 2012.<br/>Arus optimal teoritisnya adalah I_a,opt = akar(P_const / R_eq). Sumber: [S6] Al-Mustaqbal 2024.<br/>Generator distribusi yang sering beroperasi di beban parsial (60 persen hingga 80 persen) sengaja dirancang agar efisiensi maksimumnya jatuh di rentang beban tersebut. Sumber: [S3] IEC 60034-1:2017.<br/>Kurva efisiensi terhadap beban bersifat landai di sekitar puncak sehingga operasi 50 persen hingga 100 persen tetap sangat efisien. Sumber: [S7] NIT Education 2021.</p>
  <h4>Definisi &amp; notasi</h4><p>I_a,opt = akar(P_const / R_eq) adalah arus jangkar saat efisiensi mencapai puncak tertinggi (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jumlah rugi konstan P_const. 2) Identifikasi resistansi ekivalen seri/jangkar R_eq = R_a (+ R_se untuk kompon). 3) Hitung I_a,opt = akar(P_const / R_eq). 4) Hitung efisiensi puncak pada titik tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt 250 V memiliki P_const = 2.000 W dan R_a = 0,125 Ohm (abaikan V_brush). Maka arus efisiensi maksimum adalah I_a,opt = akar(2.000 / 0,125) = akar(16.000) = 126,5 A. Pada titik ini rugi variabel = 2.000 W, daya keluaran sekitar 250 x 124,5 = 31.125 W (dengan I_sh = 2 A), sehingga efisiensi puncak = 31.125 / 35.125 = 88,61 persen. Latihan: Tentukan nilai P_const baru agar efisiensi puncak terjadi tepat pada arus jangkar 100 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode optimasi ekonomis jadwal bahan bakar penggerak mula.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemisahan rugi Bab 11 ke perbandingan efisiensi aplikasi Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap generator DC selalu mencapai efisiensi maksimum pada beban 100 persen nominal tanpa menghitung perbandingan P_const dan P_var.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Rugi Daya dan Koreksi Suhu Uji</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan standar koreksi suhu IEEE Std 113 agar data pengujian efisiensi dingin dan panas dapat dibandingkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi data rugi tembaga yang diukur di suhu ruang ke suhu operasi acuan 75 derajat C atau 115 derajat C.</p>
  <h4>Poin bahasan</h4><p>Resistansi tembaga diukur pada suhu ruang (misalnya 25 derajat C) harus dikoreksi ke suhu referensi kelas isolasi sebelum dimasukkan dalam kalkulasi efisiensi resmi. Sumber: [S2] IEEE Std 113-1985.<br/>Standar IEC 60034-1 menetapkan suhu referensi standar untuk Kelas B dan F agar perbandingan antar-pabrikan bersifat adil. Sumber: [S3] IEC 60034-1:2017.<br/>Rugi inti dan rugi gesek-angin diasumsikan tetap terhadap koreksi resistansi belitan tembaga. Sumber: [S1] Chapman 2012.<br/>Perhitungan yang tidak dikoreksi suhu akan menghasilkan angka efisiensi semu yang lebih tinggi sekitar 1 persen hingga 2 persen dari nilai kerja sebenarnya. Sumber: [S6] Al-Mustaqbal 2024.</p>
  <h4>Definisi &amp; notasi</h4><p>R_ref = R_uji x (234,5 + T_ref) / (234,5 + T_uji) adalah resistansi terkoreksi (Ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur R_a dan R_se pada suhu T_uji. 2) Koreksi keduanya ke T_ref = 75 derajat C (atau 115 derajat C untuk kelas H). 3) Hitung ulang rugi I^2 R menggunakan nilai resistansi terkoreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada suhu ruang 25 derajat C, R_a = 0,100 Ohm dan R_se = 0,030 Ohm (total 0,130 Ohm). Pada suhu acuan 75 derajat C, faktor koreksi = (234,5 + 75) / (234,5 + 25) = 309,5 / 259,5 = 1,1927. Total resistansi terkoreksi menjadi 0,155 Ohm. Pada I_a = 150 A, rugi tembaga sebenarnya adalah 150^2 x 0,155 = 3.487,5 W (naik 562,5 W dari pembacaan dingin!). Latihan: Hitung persentase perbedaan efisiensi generator 40 kW akibat koreksi suhu tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian dengan dinamometer presisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi prosedur pengujian akhir di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hasil uji efisiensi beban penuh memakai nilai resistansi dingin hasil pengukuran ohmmeter sebelum mesin dipanaskan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Operasi Paralel Generator DC Kompon dan Equalizer Bar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas syarat keamanan, peran vital busbar pemerata (equalizer bar), serta tata cara menghubungkan dan melepas generator kompon dari busbar paralel.</p>
  <details>
  <summary><h3>A. Syarat Wajib dan Prosedur Paralelisasi ke Busbar</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak terjadi lonjakan arus sirkulasi atau pembalikan arah daya saat memasukkan generator baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan urutan penyamaan tegangan dan polaritas sebelum menutup pemutus utama (breaker) generator ke busbar.</p>
  <h4>Poin bahasan</h4><p>Syarat mutlak operasi paralel generator DC adalah polaritas terminal yang identik (+ ke + dan - ke -) serta kesamaan tegangan terminal (V_gen = V_bus). Sumber: [S1] Chapman 2012.<br/>Apabila V_gen sedikit lebih tinggi daripada V_bus saat breaker ditutup, generator langsung memikul beban kecil dengan aman; sebaliknya bila terlalu rendah, ia akan mengambil arus balik sebagai motor. Sumber: [S6] Al-Mustaqbal 2024.<br/>Pada generator kompon, penyamaan sakelar equalizer wajib dilakukan sebelum atau bersamaan dengan penutupan pemutus daya utama. Sumber: [S4] IEEE Std 45.<br/>Berbeda dengan generator AC, operasi paralel DC tidak membutuhkan sinkronisasi frekuensi ataupun sudut fasa. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>V_gen tegangan terminal generator yang akan masuk (V); V_bus tegangan busbar aktif (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jalankan penggerak mula ke kecepatan nominal. 2) Atur rheostat medan hingga V_gen sekitar 0,5 V hingga 2,0 V di atas V_bus. 3) Tutup sakelar equalizer (bila kompon) lalu tutup circuit breaker utama. 4) Atur pembagian arus beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Busbar DC beroperasi di 220,0 V. Generator 2 (R_a = 0,10 Ohm) masuk pada tegangan 222,0 V (margin +2,0 V). Arus awal yang langsung dikirim ke busbar adalah sekitar (222,0 - 220,0) / 0,10 = 20,0 A (halus dan aman). Sebaliknya bila masuk pada 200,0 V, arus balik masuk sebesar -200 A! Latihan: Mengapa sangat dianjurkan menyetel V_gen sedikit di atas V_bus (bukan tepat di bawahnya) saat masuk paralel?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sinkronisasi otomatis generator AC (synchroscope).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembahasan paralel shunt (Bab 7.E) dan seri (Bab 8.E) menuju aturan khusus kompon.</p>
  <h4>Kesalahan umum</h4><p>Menutup breaker paralel tanpa memeriksa kesamaan polaritas sehingga kedua tegangan menjumlah ganda (2 x 220 V = 440 V) dalam hubung singkat langsung.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Ketidakstabilan Paralel Generator Kompon</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa dua generator kompon (terutama flat/over-compounded) akan berebut beban tanpa equalizer bar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rantai umpan balik positif perebutan arus beban dan risiko motoring pada unit yang kalah beban.</p>
  <h4>Poin bahasan</h4><p>Jika dua generator over-compounded diparalel tanpa equalizer bar dan arus beban Gen 1 naik sedikit, fluks serinya menguat sehingga E_g1 melonjak naik. Sumber: [S1] Chapman 2012.<br/>Lonjakan E_g1 memaksa Gen 1 merebut porsi beban lebih besar lagi sementara arus Gen 2 terus merosot. Sumber: [S6] Al-Mustaqbal 2024.<br/>Ketika arus Gen 2 turun melewati nol dan berbalik arah, belitan serinya justru melemahkan medan shunt (berubah menjadi motor diferensial) yang dapat memicu pelarian kecepatan atau trip pemutus daya. Sumber: [S4] IEEE Std 45.<br/>Ketidakstabilan ini hanya dapat dihentikan dengan memasang koneksi equalizer bar di antara belitan seri kedua mesin. Sumber: [S7] NIT Education 2021.</p>
  <h4>Definisi &amp; notasi</h4><p>Motoring adalah kondisi di mana generator berubah fungsi menyerap daya listrik dari busbar karena E_g < V_bus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah karakteristik generator bersifat menaik atau datar. 2) Identifikasi titik temu antara kedua kumparan seri dan jangkar masing-masing mesin. 3) Hubungkan titik-titik tersebut melalui equalizer bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua generator flat-compounded 100 A berbagi beban 160 A (masing-masing 80 A) tanpa equalizer bar. Gangguan governor membuat Gen 1 naik ke 95 A dan Gen 2 turun ke 65 A. Tanpa equalizer, kenaikan fluks seri Gen 1 memicu kenaikan +4 V sedangkan Gen 2 turun -4 V, sehingga dalam hitungan detik Gen 1 kelebihan beban melewati 160 A dan trip overload! Latihan: Mengapa generator shunt murni kebal terhadap fenomena perebutan beban ini?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika osilasi kecepatan poros mekanis mesin diesel paralel.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan eksistensi desain equalizer bar di Subbab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Memasang equalizer bar pada sisi terminal beban di luar kumparan seri yang justru membuat kedua mesin terhubung pendek tanpa menyamakan arus seri.</p>
  </details>
  <details>
  <summary><h3>C. Desain Fisik dan Rasio Arus Equalizer Bar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran resistansi equalizer dan syarat proporsionalitas resistansi belitan seri untuk unit berbeda kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pembagian arus medan seri paralel ketika dua generator kompon berkapasitas berbeda dihubungkan.</p>
  <h4>Poin bahasan</h4><p>Agar arus medan seri selalu terbagi sesuai perbandingan kapasitas rating kedua mesin (I_se1 / I_se2 = I_rated1 / I_rated2), resistansi belitan seri keduanya harus berbanding terbalik terhadap rating arusnya (R_se1 x I_rated1 = R_se2 x I_rated2). Sumber: [S1] Chapman 2012.<br/>Luas penampang equalizer bar umumnya dirancang minimal 50 persen dari kapasitas kabel utama jangkar dengan panjang sependek mungkin. Sumber: [S4] IEEE Std 45.<br/>Resistansi equalizer bar wajib jauh lebih kecil daripada resistansi belitan seri (R_eq < 0,1 x R_se) agar pembagian tegangan paralel tetap presisi. Sumber: [S2] IEEE Std 113-1985.<br/>Bila resistansi seri unit baru terlalu kecil, dapat ditambahkan resistor ballast kecil seri dengannya untuk mencocokkan jatuh tegangan I_se R_se. Sumber: [S6] Al-Mustaqbal 2024.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kesetaraan pembagian beban: jatuh tegangan beban penuh belitan seri semua unit sama (I_rated1 R_se1 = I_rated2 R_se2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jatuh tegangan beban penuh belitan seri masing-masing unit: V_se = I_rated x R_se. 2) Jika tidak sama, tambahkan resistor penyeimbang pada unit dengan V_se lebih kecil. 3) Pilih ukuran kabel equalizer bar minimal setengah arus jangkar unit terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gen 1 (rating 200 A, R_se1 = 0,030 Ohm) diparalel dengan Gen 2 (rating 100 A, R_se2 = 0,050 Ohm). Jatuh tegangan penuh Gen 1 adalah 200 x 0,030 = 6,0 V; Gen 2 adalah 100 x 0,050 = 5,0 V. Agar seimbang di 6,0 V, Gen 2 membutuhkan tambahan resistor ballast seri sebesar (6,0 - 5,0) / 100 = 0,010 Ohm (menjadi 0,060 Ohm total). Latihan: Jika Gen 1 dan Gen 2 tidak diberi ballast, hitung arus medan seri masing-masing saat total beban 300 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi arus lebih lokal pada kabel equalizer.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan pemasangan panel paralel kapal laut dan gardu DC industri.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat kesamaan jatuh tegangan I_rated x R_se saat memaralel dua generator kompon berbeda kapasitas atau berbeda pabrikan.</p>
  </details>
  <details>
  <summary><h3>D. Konfigurasi Sakelar Pemutus pada Panel Generator Kompon</h3></summary>
  <p><strong>Catatan:</strong> Memahami penggunaan pemutus daya tiga kutub (3-pole) atau susunan ammeter yang benar pada panel paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memposisikan amperemeter dan relai arus balik di sisi jangkar yang tidak dilewati arus equalizer.</p>
  <h4>Poin bahasan</h4><p>Pada generator kompon paralel, amperemeter dan relai arus balik wajib dipasang di kabel kutub jangkar yang TIDAK terhubung ke equalizer bar. Sumber: [S1] Chapman 2012.<br/>Apabila amperemeter dipasang di sisi kabel seri luar, pembacaannya hanya menampilkan arus kiriman ke beban tanpa mendeteksi arus sirkulasi balik melalui equalizer. Sumber: [S4] IEEE Std 45.<br/>Sakelar pemutus tiga kutub (positif, negatif, dan equalizer) sering dipakai sehingga pemutusan dan penutupan ketiga jalur terkoordinasi. Sumber: [S2] IEEE Std 113-1985.<br/>Untuk pemutusan aman, arus generator diturunkan mendekati nol terlebih dahulu memakai rheostat medan sebelum membuka breaker. Sumber: [S6] Al-Mustaqbal 2024.</p>
  <h4>Definisi &amp; notasi</h4><p>Kutub non-equalizer adalah kabel terminal jangkar murni yang selalu membawa arus jangkar aktual I_a.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi terminal positif (sisi seri-equalizer) dan negatif (sisi jangkar murni). 2) Pasang shunt amperemeter dan koil relai arus balik di sisi jangkar murni. 3) Verifikasi interlock pemutus equalizer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gen 1 (rating 150 A) mengirim arus beban 120 A namun equalizer sedang menarik arus koreksi 20 A dari Gen 1 ke Gen 2. Pembacaan amperemeter di sisi non-equalizer tepat menunjukkan arus jangkar sebenarnya 140 A sehingga proteksi beban lebih bekerja akurat. Latihan: Jelaskan bahaya yang terjadi apabila relai arus balik diletakkan di jalur keluaran luar sesudah percabangan equalizer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain diagram skematik pengawatan panel switchgear berstandar IEC 61439.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan paralel mekanis dengan sistem proteksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang satu amperemeter tunggal di sisi seri yang membuat operator gagal mendeteksi kondisi motoring pada salah satu generator.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Pelepasan Beban dan Penghentian Generator Paralel</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan urutan aman mengeluarkan satu unit generator dari busbar tanpa mengganggu tegangan beban bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan arus beban unit yang akan dimatikan secara bertahap hingga mendekati nol sebelum membuka breaker.</p>
  <h4>Poin bahasan</h4><p>Untuk mengeluarkan satu generator dari busbar paralel, arus bebannya dialihkan perlahan ke generator lain dengan menurunkan rheostat medan (menaikkan R_rh) unit keluar dan menaikkan eksitasi unit tetap. Sumber: [S1] Chapman 2012.<br/>Saat amperemeter unit yang akan berhenti terbaca mendekati 0 A hingga 2 A, circuit breaker utama dan sakelar equalizer dibuka secara aman tanpa busur api besar. Sumber: [S6] Al-Mustaqbal 2024.<br/>Memutus breaker saat generator masih memikul arus beban penuh dapat menimbulkan lonjakan tegangan transien di busbar dan mengaktifkan proteksi beban lebih unit yang tersisa. Sumber: [S4] IEEE Std 45.<br/>Setelah terisolasi dari busbar, barulah kecepatan penggerak mula diturunkan bertahap hingga berhenti penuh. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>Off-loading adalah proses pengalihan bertahap arus beban dari unit yang akan dimatikan ke unit lain yang tetap aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Turunkan eksitasi generator keluar sambil jaga V_bus tetap konstan dengan menaikkan eksitasi unit tetap. 2) Amati amperemeter hingga mendekati nol. 3) Buka breaker utama dan sakelar equalizer. 4) Matikan penggerak mula.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua generator masing-masing memikul 100 A pada beban bersama 200 A (rating tiap unit 250 A). Untuk mematikan Gen 2, rheostat medan Gen 2 ditambah perlahan hingga arusnya turun ke 0 A sementara Gen 1 naik halus ke 200 A menjaga V_bus tetap 220 V. Setelah 0 A tercapai, breaker Gen 2 dibuka tanpa percikan berarti. Latihan: Apa risikonya jika operator langsung mematikan mesin diesel penggerak mula Gen 2 ketika breaker masih tertutup?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian pemutus tenaga DC menggunakan injeksi arus sekunder.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian operasional paralel Bab 12 sebelum perbandingan efisiensi dan seleksi di Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Membuka sakelar equalizer terlebih dahulu saat kedua generator masih memikul beban penuh sehingga memicu perebutan beban sesaat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perbandingan Kinerja, Regulasi Tegangan, dan Efisiensi Lintas Topologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara kuantitatif metrik kinerja utama (VR, arus hubung singkat, efisiensi, dan kestabilan paralel) di antara keempat jenis generator DC.</p>
  <details>
  <summary><h3>A. Matriks Perbandingan Regulasi Tegangan (VR)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan kekakuan tegangan dari nilai negatif terbesar hingga positif paling curam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan angka VR teoritis dan praktis untuk generator over-compounded, flat-compounded, under-compounded, shunt, terpisah, seri, dan diferensial.</p>
  <h4>Poin bahasan</h4><p>Generator seri memiliki VR negatif sangat besar (tegangan naik tajam dari mendekati nol ke rating penuh) sehingga tidak digunakan untuk busbar tegangan konstan. Sumber: [S1] Chapman 2012.<br/>Generator over-compounded memiliki VR negatif terukur (-5 persen hingga -12 persen) untuk kompensasi saluran panjang; flat-compounded memiliki VR mendekati 0 persen. Sumber: [S6] Al-Mustaqbal 2024.<br/>Generator penguatan terpisah memiliki VR positif kecil (+2 persen hingga +6 persen), lebih kaku daripada generator shunt (+5 persen hingga +12 persen). Sumber: [S7] NIT Education 2021.<br/>Generator kompon diferensial sengaja dirancang memiliki VR positif ekstrem (+100 persen atau lebih) untuk membatasi arus las. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>VR = ((V_NL - V_FL) / V_FL) x 100 persen adalah indikator baku perbandingan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur V_NL dan V_FL pada kondisi panas stabil dan kecepatan nominal. 2) Hitung VR masing-masing unit. 3) Urutkan dari yang paling negatif hingga paling positif sesuai profil beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rating beban 220 V: Over-compound (V_NL = 205 V, VR = -6,82 persen); Flat-compound (V_NL = 220 V, VR = 0,00 persen); Terpisah (V_NL = 230 V, VR = +4,55 persen); Shunt (V_NL = 242 V, VR = +10,00 persen); Diferensial las (V_NL = 75 V, V_FL = 25 V, VR = +200,0 persen). Latihan: Mengapa VR bernilai negatif bukan berarti rugi daya di dalam generator menjadi negatif?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan regulasi tegangan alternator sinkron AVR.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh hasil karakteristik Bab 4 hingga Bab 10 menjadi tabel keputusan kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Menganggap VR = 0 persen selalu paling baik untuk semua jenis beban tanpa memeriksa kebutuhan pengisian baterai atau saluran feeder panjang.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Arus Hubung Singkat Kondisi Tunak</h3></summary>
  <p><strong>Catatan:</strong> Memetakan tingkat bahaya gangguan hubung singkat terminal pada masing-masing tipe eksitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan arus hubung singkat mantap dan kebutuhan proteksi switchgear untuk tiap topologi generator DC.</p>
  <h4>Poin bahasan</h4><p>Generator penguatan terpisah menghasilkan arus hubung singkat mantap sangat tinggi (10 hingga 20 kali I_rated) karena fluks eksitasi eksternal tidak padam saat V_t = 0. Sumber: [S1] Chapman 2012.<br/>Generator kompon kumulatif juga berbahaya saat hubung singkat karena arus besar mengalir ke belitan seri dan tetap mempertahankan eksitasi kuat meskipun shunt padam. Sumber: [S6] Al-Mustaqbal 2024.<br/>Generator shunt murni memiliki arus hubung singkat mantap paling kecil (sering di bawah 0,5 x I_rated) karena kehilangan eksitasi paralel seketika. Sumber: [S7] NIT Education 2021.<br/>Generator kompon diferensial membatasi arus hubung singkatnya secara alami di sekitar 1,2 hingga 1,5 kali arus las nominal. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>I_sc / I_rated adalah rasio arus hubung singkat tunak terhadap arus beban penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek sumber fluks saat V_t = 0 (tetap ada pada terpisah dan kumulatif seri; runtuh pada shunt; berlawanan pada diferensial). 2) Estimasi I_sc = (E_tersisa - V_brush) / R_int. 3) Tetapkan rating pemutus daya DC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk rating 220 V, 100 A (R_a = 0,15 Ohm): Terpisah I_sc sekitar 1.567 A (15,7x); Shunt I_sc akibat E_res = 8 V hanya 40 A (0,4x); Diferensial las dibatasi sekitar 130 A (1,3x). Perbedaan hampir 40 kali lipat ini menuntut pemilihan sekering/breaker yang berbeda jauh! Latihan: Mengapa generator kompon kumulatif tidak memiliki proteksi mandiri hubung singkat seperti shunt murni?</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung komponen arus puncak transien sub-siklus L/R.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi pemilihan pengaman arus lebih Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai pemutus arus berkapasitas putus rendah pada generator kompon kumulatif dengan asumsi ia seaman generator shunt.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Kurva Efisiensi Beban Parsial hingga Penuh</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perbedaan bentuk kurva efisiensi antara eksitasi shunt, terpisah, seri, dan kompon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi pada 25 persen, 50 persen, 75 persen, dan 100 persen beban untuk memilih mesin paling hemat energi.</p>
  <h4>Poin bahasan</h4><p>Pada beban sangat ringan (di bawah 25 persen), efisiensi semua generator DC didominasi oleh rugi tetap (gesek, inti, dan eksitasi shunt). Sumber: [S3] IEC 60034-1:2017.<br/>Generator seri memiliki rugi eksitasi nol saat tanpa beban karena I_se = I_L, tetapi pada beban penuh rugi I_se^2 R_se tetap setara belitan seri kompon. Sumber: [S1] Chapman 2012.<br/>Generator penguatan terpisah memiliki efisiensi sedikit lebih baik di laboratorium bila memakai catu daya eksitasi bertegangan optimal, namun rugi konverter penyearah luar wajib dihitung. Sumber: [S2] IEEE Std 113-1985.<br/>Pada generator kapasitas besar (> 100 kW), efisiensi puncak umumnya menembus 90 persen hingga 94 persen di kisaran beban 70 persen hingga 85 persen. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>eta_avg adalah efisiensi rata-rata berbobot profil beban harian (jam operasi per tingkat beban).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung daya keluaran P_out di tiap tingkat beban (25, 50, 75, 100 persen). 2) Hitung total rugi P_loss = P_const + P_var + P_brush. 3) Hitung efisiensi eta dan energi terbuang tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt 40 kW (P_const = 1.600 W, R_a = 0,08 Ohm pada 200 V, abaikan V_brush). Pada 50 persen beban (I_L = 100 A, P_out = 20 kW): P_var = 100^2 x 0,08 = 800 W, eta = 20.000 / 22.400 = 89,29 persen. Pada 100 persen beban (200 A, 40 kW): P_var = 3.200 W, eta = 40.000 / 44.800 = 89,29 persen. Efisiensi puncak jatuh di 70,7 persen beban! Latihan: Hitung efisiensi pada 25 persen beban (50 A, 10 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rugi pembakaran bahan bakar pada penggerak mula diesel.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara langsung penurunan Bab 11 Subbab 11.C dan 11.D.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan efisiensi dua generator dari angka katalog 100 persen beban padahal profil operasi harian berada di 40 persen beban.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Kestabilan Paralel dan Kompleksitas Panel</h3></summary>
  <p><strong>Catatan:</strong> Menilai kemudahan pemasangan paralel dari jumlah kabel hingga biaya sakelar pemutus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi paralel paling sederhana dan aman untuk sistem dua atau lebih unit generator.</p>
  <h4>Poin bahasan</h4><p>Generator shunt dan under-compounded paling sederhana diparalel karena karakteristik turunnya menstabilkan pembagian beban secara otomatis tanpa equalizer. Sumber: [S1] Chapman 2012.<br/>Generator flat- dan over-compounded membutuhkan equalizer bar berpenampang tebal, sakelar 3-kutub, dan penyamaan jatuh tegangan I_rated x R_se. Sumber: [S4] IEEE Std 45.<br/>Generator penguatan terpisah sangat stabil bila diparalel selama sumber eksitasi masing-masing unit diatur presisi oleh AVR terkoordinasi. Sumber: [S6] Al-Mustaqbal 2024.<br/>Generator seri murni sangat jarang diparalel di luar aplikasi khusus karena membutuhkan equalizer dan rawan kehilangan kestabilan. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>Droop paralel adalah penurunan tegangan (persen) dari beban nol ke beban penuh yang mendorong pembagian beban otomatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek kemiringan kurva V-I masing-masing unit. 2) Bila negatif/datar, wajib tambahkan biaya equalizer bar dan relai arus balik. 3) Evaluasi kompleksitas pengawatan panel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sistem cadangan dua unit 50 kW paralel di kapal kerja, memilih generator under-compounded (VR = +3 persen) atau shunt + AVR modern menghilangkan kebutuhan kabel equalizer tembaga mahal dan memperkecil risiko salah prosedur penutupan sakelar operator. Latihan: Sebutkan dua alasan mengapa kapal perang atau instalasi kritis masa lalu tetap memilih kompon kumulatif dengan equalizer bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol komunikasi digital load-sharing CAN bus modern.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh temuan Bab 7.E, Bab 8.E, dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perhitungan biaya dan ruang busbar equalizer saat merencanakan penambahan unit kedua di ruang mesin sempit.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Rekayasa Memilih Generator DC vs Alternator + Penyearah</h3></summary>
  <p><strong>Catatan:</strong> Memberikan sudut pandang strategis kapan generator DC masih relevan di era penyearah semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya kepemilikan, perawatan sikat/komutator, dan kualitas riak DC antara generator DC murni dan alternator sinkron + penyearah.</p>
  <h4>Poin bahasan</h4><p>Generator DC menghasilkan tegangan searah alami dengan riak frekuensi komutator sangat kecil tanpa filter harmonisa jaringan besar. Sumber: [S1] Chapman 2012.<br/>Sebaliknya, alternator sinkron tanpa sikat (brushless) yang dipadukan penyearah jembatan 6-pulse/12-pulse jauh lebih murah, bebas perawatan sikat, dan lebih ringan per kW. Sumber: [S3] IEC 60034-1:2017.<br/>Generator DC masih dipilih pada sistem retrofit warisan industri, pengujian laboratorium kalibrasi bebas noise penyaklaran, dan pengajaran fundamental mesin listrik. Sumber: [S4] IEEE Std 45.<br/>Keputusan modern wajib menimbang biaya penggantian sikat, jadwal pembubutan komutator, dan ketersediaan suku cadang jangka panjang. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>TCO (Total Cost of Ownership) = biaya modal awal + total biaya energi + total biaya perawatan sepanjang masa pakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung kebutuhan riak tegangan maksimum beban. 2) Hitung biaya pemeliharaan sikat/komutator tahunan generator DC. 3) Bandingkan TCO 10 tahun terhadap paket alternator + penyearah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengadaan catu 100 kW 220 V DC baru: Generator DC (harga Rp350 juta, perawatan sikat/komutator Rp22 juta/tahun) dibanding Alternator brushless + penyearah 12-pulse (harga Rp260 juta, perawatan Rp4 juta/tahun). Dalam 10 tahun, selisih biaya akuisisi dan perawatan mencapai Rp270 juta menguntungkan alternator + penyearah (kecuali jika beban menuntut riak sangat halus tanpa filter). Latihan: Sebutkan satu situasi khusus di mana generator DC murni tetap unggul dibanding penyearah SCR.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis perpajakan atau amortisasi pembukuan aset.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh buku generator DC ini ke rumpun mesin sinkron dan generator berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Memilih generator DC baru berdaya besar tanpa mempertimbangkan ketersediaan teknisi ahli komutator dan sikat arang di lokasi terpencil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus Aplikasi Spesifik Generator DC di Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan penerapan praktis keempat jenis generator DC dalam skenario industri, kelautan, pengelasan, dan pengujian laboratorium.</p>
  <details>
  <summary><h3>A. Distribusi Daya DC Kapal Laut dan Bangunan Historis</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemanfaatan generator kompon datar dan under-compounded untuk menjaga stabilitas pencahayaan dan beban bantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kebutuhan daya, regulasi tegangan, serta pemilihan topologi untuk sistem busbar DC terisolasi.</p>
  <h4>Poin bahasan</h4><p>Pada instalasi kapal laut klasik dan fasilitas terpencil DC, generator kompon kumulatif menjadi pilihan utama guna memasok beban lampu dan motor winch secara stabil. Sumber: [S4] IEEE Std 45.<br/>Penerapan standar IEEE Std 45 mengatur ketat pemisahan panel distribusi, ukuran kabel equalizer, serta proteksi arus balik. Sumber: [S4] IEEE Std 45.<br/>Bila beban motor winch besar sering start-stop, karakteristik kompon mencegah tegangan lampu meredup tajam dibandingkan generator shunt. Sumber: [S1] Chapman 2012.<br/>Sistem isolasi ganda dan pemantauan resistansi isolasi ke lambung (ground fault detector) wajib dipasang. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Load factor adalah rasio beban rata-rata terhadap kapasitas puncak terpasang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jumlahkan seluruh daya beban kontinu dan intermiten. 2) Pilih kapasitas generator dengan margin 20 persen. 3) Tentukan derajat komponisasi sesuai jarak kabel terpanjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kapal kerja membutuhkan daya kontinu 30 kW dan start puncak pompa 12 kW pada sistem 110 V DC (total 42 kW). Dipilih dua unit generator flat-compounded masing-masing 30 kW (30.000 / 110 = 272,7 A) yang diparalel dengan equalizer bar sehingga satu unit tetap dapat melayani beban kritis saat unit lain dirawat. Latihan: Mengapa generator flat-compounded lebih disukai daripada shunt murni saat pompa 12 kW dinyalakan berulang kali?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem jaringan DC kapal modern berbasis konverter daya SiC (MVDC).</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip paralel Bab 12 dan regulasi Bab 10 ke domain kelautan.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan sistem DC kapal ke struktur lambung tanpa detektor gangguan tanah (earth fault monitor).</p>
  </details>
  <details>
  <summary><h3>B. Generator Pengisian Bank Baterai Cadangan (Gardu Terpencil)</h3></summary>
  <p><strong>Catatan:</strong> Memahami pemanfaatan generator shunt dengan regulator tegangan untuk mengisi baterai timbal-asam atau nikel-kadmium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas pengisian, waktu isi ulang, dan proteksi arus balik pada sistem baterai cadangan.</p>
  <h4>Poin bahasan</h4><p>Generator shunt dipilih karena tegangan turun lembut saat arus beban tinggi sehingga mencegah arus pengisian berlebih di awal pengisian baterai kosong. Sumber: [S1] Chapman 2012.<br/>Tegangan pengisian float umumnya 2,23 V/sel dan boost 2,35 V/sel hingga 2,40 V/sel untuk baterai timbal-asam. Sumber: [S6] Al-Mustaqbal 2024.<br/>Relai arus balik (cutout relay) wajib dipasang untuk memutus generator otomatis saat penggerak mula melambat atau berhenti. Sumber: [S4] IEEE Std 45.<br/>Pemanfaatan rheostat medan halus mengendalikan transisi aman dari mode boost ke float. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>C-rate adalah rasio arus pengisian terhadap kapasitas nominal Ampere-jam (Ah) baterai.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung tegangan total bank baterai saat float dan boost. 2) Batasi arus pengisian awal pada 0,1 C hingga 0,2 C. 3) Pilih daya generator DC P_gen = V_boost x I_chg,max x 1,15.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bank baterai timbal-asam 48 sel (nominal 96 V) berkapasitas 500 Ah membutuhkan pengisian boost 2,35 x 48 = 112,8 V pada arus 0,1 C = 50 A. Daya pengisian adalah 112,8 x 50 = 5.640 W (margin 15 persen menjadi 6,5 kW). Waktu pengisian dari 50 persen SoC sekitar 250 / (50 x 0,85) = 5,9 jam. Latihan: Hitung arus balik berbahaya yang mungkin muncul jika penggerak mula berhenti tanpa relai arus balik saat baterai penuh di 108 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain BMS lithium-ion atau sistem pengisian kendaraan listrik cepat.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan karakteristik jatuh lembut Bab 7 Subbab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Mengatur tegangan generator langsung pada nilai boost 112,8 V secara permanen yang merusak baterai akibat overcharging dan penguapan elektrolit.</p>
  </details>
  <details>
  <summary><h3>C. Generator Las Busur Listrik DC (Kompon Diferensial)</h3></summary>
  <p><strong>Catatan:</strong> Menelaah kebutuhan kurva jatuh curam (drooping) untuk kestabilan busur api manual dan keamanan elektroda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan daya kerja, duty cycle las, dan kapasitas arus hubung singkat aman mesin las generator DC.</p>
  <h4>Poin bahasan</h4><p>Generator kompon diferensial mengubah tegangan rangkaian terbuka 65 V hingga 80 V menjadi tegangan busur stabil 22 V hingga 30 V saat elektroda menyala. Sumber: [S1] Chapman 2012.<br/>Sifat respon arus terbatas secara alami mencegah kerusakan fatal ketika elektroda menempel (short-circuit) ke baja kerja. Sumber: [S6] Al-Mustaqbal 2024.<br/>Siklus kerja (duty cycle) las standar umumnya 60 persen (6 menit las, 4 menit pendinginan dalam periode 10 menit). Sumber: [S3] IEC 60034-1:2017.<br/>Pengaturan tap lilitan seri dan rheostat shunt memfasilitasi penyetelan arus sesuai diameter elektroda. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>Duty cycle las menyatakan persentase waktu busur menyala dalam siklus 10 menit tanpa melampaui batas suhu isolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung daya busur rata-rata P_arc = V_arc x I_arc. 2) Koreksi kapasitas arus kontinu bila duty cycle meningkat: I_2 = I_1 x akar(DC_1 / DC_2). 3) Verifikasi batas arus hubung singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator las DC memiliki rating 300 A pada duty cycle 60 persen dan tegangan busur 30 V (daya keluaran 9,0 kW). Apabila digunakan pada pengelasan kontinu 100 persen (DC_2 = 100 persen), arus maksimum yang aman tanpa panas berlebih adalah I_2 = 300 x akar(60 / 100) = 232,4 A. Latihan: Mengapa operator las sering memakai sakelar pembalik polaritas (DCEP vs DCEN) pada terminal mesin las generator?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik metalurgi pengelasan atau gas pelindung TIG/MIG.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara langsung Bab 10 Subbab 10.E pada studi kasus produksi logam.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan mesin las ber-duty cycle 60 persen pada arus penuh terus-menerus hingga belitan jangkar terbakar.</p>
  </details>
  <details>
  <summary><h3>D. Eksiter Utama untuk Generator Sinkron Besar</h3></summary>
  <p><strong>Catatan:</strong> Memahami fungsi generator DC penguatan terpisah atau shunt sebagai pemasok arus eksitasi rotor alternator pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya eksitasi DC yang dibutuhkan oleh alternator sinkron berdasarkan persentase kapasitas MVA.</p>
  <h4>Poin bahasan</h4><p>Generator DC penguatan terpisah atau shunt sering dikopel satu poros (direct-coupled) dengan alternator sinkron pembangkit listrik skala menengah hingga besar sebagai main exciter. Sumber: [S1] Chapman 2012.<br/>Kebutuhan daya eksitasi alternator tipikal berada pada kisaran 0,5 persen hingga 2,0 persen dari daya aktif nominal generator utama. Sumber: [S3] IEC 60034-1:2017.<br/>Respon cepat perubahan tegangan eksiter menentukan kemampuan alternator utama menjaga tegangan jaringan saat terjadi gangguan beban atau hubung singkat. Sumber: [S4] IEEE Std 45.<br/>Pada pembangkit modern, sistem ini mulai digantikan oleh brushless AC exciter dengan rotating rectifier dioda. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>Ceiling voltage adalah tegangan DC puncak maksimum yang mampu dihasilkan eksiter saat sistem meminta penguatan darurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung daya medan rotor alternator P_ex = V_f,alt x I_f,alt. 2) Tambahkan margin ceiling voltage (umumnya 1,3 hingga 1,5 kali tegangan nominal medan). 3) Pilih generator DC eksiter sesuai rating tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Alternator sinkron 10 MW membutuhkan eksitasi nominal 120 V DC, 500 A (P_ex = 60 kW, yaitu 0,6 persen dari kapasitas alternator). Dengan margin ceiling voltage 1,4 kali, eksiter DC dirancang mampu mencapai 168 V sementara untuk pemulihan tegangan jaringan. Latihan: Sebutkan dua kelemahan sistem eksiter DC bersikat dibanding brushless AC exciter pada pembangkit berkecepatan 3.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain AVR digital berbasis PID atau Power System Stabilizer (PSS).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumpun mesin arus searah langsung ke rumpun Mesin Sinkron dan Generator berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan margin ceiling voltage sehingga sistem eksitasi tidak mampu memaksa kenaikan fluks saat terjadi voltage dip jaringan.</p>
  </details>
  <details>
  <summary><h3>E. Sumber Tegangan dan Arus Kalibrasi Laboratorium Presisi</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan generator DC penguatan terpisah yang dikopel motor sinkron untuk pengujian tanpa riak penyaklaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan persyaratan kestabilan kecepatan, filter riak komutator, dan regulasi arus eksitasi laboratorium.</p>
  <h4>Poin bahasan</h4><p>Dalam pengujian alat ukur arus searah presisi, sensor Hall, dan pemutus tenaga DC, riak tinggi frekuensi PWM dari drive elektronik dapat mengganggu pengukuran. Sumber: [S2] IEEE Std 113-1985.<br/>Pasangan motor-generator (M-G set) penguatan terpisah memberikan isolasi galvanik sempurna terhadap jala-jala AC serta bentuk gelombang DC yang sangat bersih. Sumber: [S1] Chapman 2012.<br/>Penyetelan rheostat halus multiturn pada rangkaian medan memungkinkan perubahan tegangan mulus dari 0 V hingga 110 persen rating. Sumber: [S3] IEC 60034-1:2017.<br/>Kestabilan tegangan sangat bergantung pada kestabilan frekuensi jaringan AC yang memutar motor sinkron penggeraknya. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>Ripple factor adalah rasio nilai efektif komponen AC sisa terhadap nilai rata-rata tegangan DC keluaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung frekuensi riak dasar komutator f_rip = (N / 60) x jumlah_segmen. 2) Ukur tegangan V_ac,rms sisa memakai voltmeter true-RMS kopling AC. 3) Hitung faktor riak r = V_ac,rms / V_dc.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator DC laboratorium 1.500 rpm memiliki 48 segmen komutator. Frekuensi riak komutasi adalah f_rip = (1.500 / 60) x 48 = 1.200 Hz. Jika tegangan keluaran 100 V DC memiliki komponen riak efektif 0,35 Vrms, maka faktor riaknya hanya 0,0035 (0,35 persen), jauh lebih bersih daripada penyearah satu fasa tanpa filter. Latihan: Mengapa motor sinkron lebih baik daripada motor induksi untuk memutar generator kalibrasi laboratorium?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kalibrator elektronik presisi tinggi berbasis referensi Zener.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus Bab 14 sebelum memasuki pengujian resmi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek keausan sikat dan getaran mekanis yang dapat mendongkrak faktor riak komutator di atas spesifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengujian Standar IEEE Std 113 dan Komisioning Generator DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan prosedur pengujian pabrik (FAT) dan komisioning lapangan untuk memvalidasi karakteristik tanpa beban, regulasi beban, dan proteksi generator DC.</p>
  <details>
  <summary><h3>A. Uji Resistansi Belitan dan Resistansi Isolasi (Megger/PI)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kesehatan isolasi dan kesesuaian resistansi ketiga belitan sebelum putaran pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur R_a, R_sh, R_se serta menghitung Indeks Polarisasi (PI) sebagai gerbang keselamatan komisioning.</p>
  <h4>Poin bahasan</h4><p>Sebelum diberi putaran mekanis bertegangan, resistansi isolasi jangkar, medan shunt, dan medan seri terhadap massa rangka wajib diuji memakai insulation tester 500 V/1.000 V DC. Sumber: [S2] IEEE Std 113-1985.<br/>Nilai Polarization Index (PI = R_10min / R_1min) minimal 2,0 menandakan belitan kering dan siap komisioning. Sumber: [S3] IEC 60034-1:2017.<br/>Resistansi dingin R_a, R_sh, dan R_se dicatat beserta suhu ruang sebagai nilai baseline koreksi uji panas. Sumber: [S1] Chapman 2012.<br/>Kabel dan terminal wajib di-grounding setelah pengujian Megger guna membuang muatan kapasitif sisa. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>PI = R_10min / R_1min adalah rasio tahanan isolasi menit ke-10 terhadap menit ke-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Isolasi seluruh kabel luar. 2) Ukur tahanan isolasi selama 10 menit dan catat R_1min serta R_10min. 3) Ukur R_a (empat kawat Kelvin bila rendah), R_se, dan R_sh beserta suhu ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji isolasi generator DC 220 V menghasilkan R_1min = 85 MOhm dan R_10min = 204 MOhm, sehingga PI = 204 / 85 = 2,40 (lulus). Resistansi seri R_se pada 25 derajat C terbaca 0,032 Ohm menggunakan jembatan Kelvin empat kawat agar resistansi kabel uji tidak mengganggu pembacaan. Latihan: Mengapa ohmmeter digital biasa dua kawat tidak akurat untuk mengukur resistansi belitan seri 0,03 Ohm?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji hipot AC/DC tegangan tinggi merusak (destructive dielectric test).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat keselamatan sebelum uji OCC di Subbab 15.B.</p>
  <h4>Kesalahan umum</h4><p>Mengukur R_a dengan memasukkan resistansi kontak sikat tinggi pada kondisi diam sehingga nilai terbaca tidak stabil.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Uji Karakteristik Rangkaian Terbuka (OCC)</h3></summary>
  <p><strong>Catatan:</strong> Mengambil data kurva magnetisasi standar di laboratorium dengan eksitasi terpisah dan kecepatan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan pengambilan data OCC bebas histeresis acak serta menentukan R_c dan N_c.</p>
  <h4>Poin bahasan</h4><p>Uji OCC dijalankan dengan membuka sakelar beban dan memisahkan belitan medan dari jangkar agar dapat diatur oleh sumber DC eksternal. Sumber: [S2] IEEE Std 113-1985.<br/>Kecepatan penggerak mula dijaga konstan pada nilai nominal memakai takometer presisi di setiap titik pengukuran. Sumber: [S6] Al-Mustaqbal 2024.<br/>Arus medan dinaikkan bertahap monoton hingga tegangan mencapai sekitar 120 persen hingga 125 persen tegangan nominal, lalu diturunkan monoton kembali ke nol. Sumber: [S7] NIT Education 2021.<br/>Hasil grafik OCC dipakai memvalidasi tegangan sisa, resistansi kritis R_c, dan margin saturasi. Sumber: [S1] Chapman 2012.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik lutut (knee point) adalah lokasi di mana kenaikan 10 persen GGM tidak lagi menaikkan tegangan secara proporsional.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan medan shunt ke suplai DC variabel. 2) Jaga rpm konstan nominal. 3) Rekam E_0 dan I_f menaik monoton lalu menurun monoton. 4) Normalisasi bila rpm menyimpang: E_norm = E_ukur x (N_nom / N_ukur).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat mengambil data OCC untuk kecepatan acuan 1.500 rpm, terbaca N_ukur = 1.480 rpm dan E_ukur = 217,0 V pada I_f = 2,0 A. Nilai E_0 ternormalisasi ke 1.500 rpm adalah 217,0 x (1.500 / 1.480) = 219,9 V. Latihan: Mengapa tidak diperbolehkan menurunkan sedikit arus medan bila saat pengujian melewati titik target sebelum mencatat data?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekstraksi kurva B-H material baja kutub dari sampel laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data kurva baku bagi verifikasi build-up Bab 6 dan regulasi Bab 15.C.</p>
  <h4>Kesalahan umum</h4><p>Mencatat data OCC tanpa memantau drift kecepatan penggerak mula sehingga bentuk kurva terdistorsi.</p>
  </details>
  <details>
  <summary><h3>C. Uji Beban Penuh (Load Test) dan Verifikasi Regulasi Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menguji performa tegangan terminal V_t terhadap arus beban I_L hingga rating nominal pada kondisi panas stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan pengujian eksternal generator dan menghitung VR aktual dibandingkan kontrak spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Uji beban dilakukan memakai bank resistor beban (load bank) atau beban regeneratif yang mampu menyerap daya nominal penuh. Sumber: [S2] IEEE Std 113-1985.<br/>Data V_t, I_L, I_sh, N, dan suhu diukur pada titik beban 0, 25, 50, 75, dan 100 persen tanpa mengubah posisi rheostat medan. Sumber: [S6] Al-Mustaqbal 2024.<br/>Untuk generator flat-compounded, dicatat deviasi punuk tegangan maksimum di sekitar 50 persen beban serta selisih akhir V_FL terhadap V_NL. Sumber: [S3] IEC 60034-1:2017.<br/>Bila perlu, nilai diverter disetel ulang setelah generator mencapai keseimbangan termal panas. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>Load bank adalah susunan resistor pendingin udara berkapasitas daya besar yang menyimulasikan arus beban murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Panaskan generator hingga suhu kerja stabil. 2) Atur tegangan tanpa beban V_NL sesuai spesifikasi. 3) Tambahkan beban bertahap tanpa menyentuh rheostat. 4) Catat V_t, I_L, dan hitung VR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji beban generator flat-compounded 220 V, 100 A menghasilkan V_0% = 220,0 V, V_25% = 223,0 V, V_50% = 224,5 V, V_75% = 222,5 V, dan V_100% = 220,2 V. Regulasi tegangan adalah VR = ((220,0 - 220,2) / 220,2) x 100 = -0,09 persen dengan punuk tengah +2,05 persen (lulus batas toleransi). Latihan: Mengapa rheostat medan tidak boleh diubah-ubah selama pengambilan titik kurva regulasi alami?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian harmonisa beban non-linear elektronik.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi secara fisik seluruh teori Bab 7, Bab 8, dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung regulasi tegangan memakai data uji saat mesin masih dingin sehingga meleset saat dioperasikan berjam-jam.</p>
  </details>
  <details>
  <summary><h3>D. Uji Kenaikan Suhu (Heat Run) dan Komutasi pada Beban Penuh</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak terjadi pemanasan berlebih belitan maupun percikan api komutator merusak selama operasi kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kelulusan kenaikan suhu belitan memakai metode resistansi terhadap batas kelas isolasi B/F/H.</p>
  <h4>Poin bahasan</h4><p>Generator dijalankan pada beban nominal S1 kontinu hingga laju kenaikan suhu tidak melampaui 1 K hingga 2 K per jam (umumnya 4 hingga 8 jam). Sumber: [S3] IEC 60034-1:2017.<br/>Segera setelah mesin dihentikan, resistansi panas jangkar dan medan diukur guna menghitung kenaikan suhu rata-rata Delta T. Sumber: [S2] IEEE Std 113-1985.<br/>Kualitas komutasi diamati secara visual pada beban 100 persen dan uji beban lebih singkat (125 persen selama 2 menit atau sesuai kontrak). Sumber: [S1] Chapman 2012.<br/>Suhu bantalan dan rumah komutator dicatat untuk memverifikasi kelancaran sistem pendinginan. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kenaikan suhu metode resistansi ambien 40 derajat C: Kelas B = 80 K, Kelas F = 105 K, Kelas H = 125 K.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat R_c dan T_c dingin. 2) Operasikan beban penuh hingga stabil termal dan catat T_amb akhir. 3) Hentikan dan ukur R_h. 4) Hitung Delta T = ((R_h/R_c) x (234,5 + T_c) - 234,5) - T_amb.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Belitan shunt isolasi Kelas B memiliki R_c = 100,0 Ohm pada 25 derajat C. Setelah uji beban 6 jam (T_amb akhir 30 derajat C), R_h terukur 128,0 Ohm. Suhu panas T_h = (1,28 x 259,5) - 234,5 = 97,66 derajat C. Kenaikan suhu Delta T = 97,66 - 30 = 67,66 K (lulus jauh di bawah batas 80 K Kelas B). Latihan: Evaluasi kelulusan jika R_h terukur 138,0 Ohm pada kondisi ambien yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji kebisingan akustik dBA ruang mesin.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi standar termal yang dirujuk pada Bab 3 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengukur suhu permukaan luar casing memakai termometer inframerah lalu menganggapnya sama dengan suhu hotspot belitan bagian dalam.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Komisioning Akhir dan Serah Terima Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan verifikasi menyeluruh sebelum generator DC diizinkan memasok beban produksi utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan mekanis, elektris, proteksi, dan pengujian paralel pada berita acara komisioning.</p>
  <h4>Poin bahasan</h4><p>Tahap akhir komisioning meliputi verifikasi arah putaran, polaritas tegangan keluaran, uji fungsi field flashing (jika perlu), dan uji trip semua relai proteksi. Sumber: [S4] IEEE Std 45.<br/>Uji trip wajib mencakup overvoltage, arus lebih, relai arus balik (reverse current), dan interlock pemutus equalizer (untuk kompon). Sumber: [S2] IEEE Std 113-1985.<br/>Uji operasi paralel dilakukan dengan memasukkan kedua generator bergantian dan memverifikasi pembagian beban stabil. Sumber: [S1] Chapman 2012.<br/>Seluruh data uji baseline (PI, R dingin, OCC, VR, getaran) diarsipkan untuk acuan pemeliharaan tahunan. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>SAT (Site Acceptance Test) adalah pengujian akhir terpadu di lokasi instalasi nyata bersama sistem proteksi dan beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Verifikasi LOTO dilepas dan area poros bebas hambatan. 2) Cek polaritas dan urutan proteksi. 3) Jalankan uji beban tunggal dan uji paralel. 4) Tandatangani berita acara hasil baseline SAT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Berita acara komisioning dua unit generator kompon 50 kW paralel mencatat: PI > 2,2, polaritas terverifikasi, VR = +0,4 persen, relai arus balik trip di -15 A (kurang dari 10 persen rating), pembagian beban seimbang 50/50 persen dengan equalizer aktif, dan suhu bantalan stabil di 62 derajat C. Latihan: Sebutkan tiga dokumen wajib yang harus ada di buku log komisioning sebelum serah terima operasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persyaratan sertifikasi hukum SLO ketenagalistrikan nasional (dibahas di Cabang 02).</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang transisi menuju pengoperasian dan pemeliharaan harian di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji fungsi trip relai arus balik dengan menganggap arus balik tidak akan pernah terjadi selama penggerak mula terawat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Proteksi, Pemeliharaan, dan Troubleshooting Generator DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sistem pengaman khusus generator DC, perawatan rutin komponen aus (sikat dan komutator), serta diagnostik gangguan operasional.</p>
  <details>
  <summary><h3>A. Sistem Proteksi Generator DC: Arus Balik, Overvoltage, dan Overload</h3></summary>
  <p><strong>Catatan:</strong> Menentukan fungsi tiap relai pengaman yang wajib melindungi generator DC tunggal maupun paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ambang penyetelan (setting) relai arus balik, arus lebih, dan tegangan lebih sesuai kapasitas generator.</p>
  <h4>Poin bahasan</h4><p>Relai arus balik (reverse current relay, ANSI 32/76) melindungi generator paralel dan pengisi baterai dari perubahan fungsi menjadi motor saat penggerak mula berhenti. Sumber: [S4] IEEE Std 45.<br/>Ambang trip relai arus balik umumnya disetel antara 5 persen hingga 15 persen dari arus nominal dengan sedikit tunda waktu agar tidak salah trip saat ayunan transien paralelisasi. Sumber: [S2] IEEE Std 113-1985.<br/>Proteksi tegangan lebih (ANSI 59) melindungi beban dari lonjakan saat pelepasan beban mendadak atau kegagalan regulator medan. Sumber: [S3] IEC 60034-1:2017.<br/>Pemutus tenaga DC wajib memiliki rating pemutusan busur DC memadai karena tidak adanya titik nol alami arus searah. Sumber: [S1] Chapman 2012.</p>
  <h4>Definisi &amp; notasi</h4><p>ANSI 32 adalah kode fungsi relai arah daya/arus balik; ANSI 59 proteksi tegangan lebih.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung setting arus balik: I_rc = 0,08 hingga 0,12 x I_rated. 2) Tetapkan setting overvoltage di 1,10 hingga 1,15 x V_rated. 3) Verifikasi rating kA pemutusan DC pemutus utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator kompon 220 V, 200 A paralel dipasangi relai arus balik di sisi non-equalizer dengan setting 10 persen (-20 A, tunda 0,5 detik) serta relai tegangan lebih 112 persen (246,4 V). Saat mesin diesel mendadak kehabisan bahan bakar, arus berbalik mencapai -20 A dan breaker langsung terbuka menyelamatkan generator dari motoring parah. Latihan: Mengapa relai arus balik membutuhkan tunda waktu singkat (sekitar 0,5 s)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema proteksi busbar tegangan tinggi gardu induk.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti analisis hubung singkat Bab 13.B dan load rejection Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Memasang relai arus balik pada jalur sesudah percabangan equalizer yang dapat membuatnya gagal mendeteksi kondisi motoring.</p>
  </details>
  <details>
  <summary><h3>B. Perawatan Rutin Sikat, Komutator, dan Filter Udara</h3></summary>
  <p><strong>Catatan:</strong> Menjaga stabilitas kontak listrik dan pendinginan agar generator beroperasi tanpa downtime tak terencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun jadwal inspeksi preventif mingguan, bulanan, dan tahunan untuk komponen mekanis-elektris generator DC.</p>
  <h4>Poin bahasan</h4><p>Inspeksi rutin memantau keausan panjang sikat arang, keseragaman tekanan pegas pemegang sikat (15 kPa hingga 25 kPa), serta warna patina cokelat halus komutator. Sumber: [S1] Chapman 2012.<br/>Debu karbon konduktif yang menumpuk di alur mika komutator dan dudukan sikat harus dibersihkan secara berkala dengan vakum kering (bukan semprot udara tekanan tinggi yang mendorong debu masuk ke belitan). Sumber: [S2] IEEE Std 113-1985.<br/>Pembersihan filter udara masuk mencegah kenaikan suhu belitan yang memperpendek umur isolasi tembaga. Sumber: [S3] IEC 60034-1:2017.<br/>Pencatatan rutin nilai PI tahunan memungkinkan deteksi dini penurunan kualitas isolasi akibat kelembapan atau kontaminasi oli. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>Patina komutator adalah lapisan tipis cuprous oxide dan grafit yang berfungsi sebagai pelumas dan pengurang percikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek visual percikan api dan suhu komutator saat beroperasi. 2) Saat berhenti dan LOTO aktif, ukur sisa panjang sikat dan tekanan pegas. 3) Bersihkan debu karbon dan periksa kekencangan baut terminal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Program PM bulanan generator DC 50 kW mencatat panjang sikat tersisa 14 mm dari panjang awal 32 mm (batas minimum ganti adalah 12 mm). Teknisi menjadwalkan penggantian seluruh sikat satu set lengkap disertai proses seating sebelum panjang jatuh di bawah batas kritis. Latihan: Mengapa mengganti hanya satu sikat yang aus di antara beberapa sikat paralel dalam satu lengan dapat menimbulkan distribusi arus tidak merata?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teknik pembubutan bubut CNC presisi atau penggantian V-ring.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan praktis perawatan dengan aspek khusus generator DC.</p>
  <h4>Kesalahan umum</h4><p>Meniup debu karbon dengan kompresor udara basah yang justru menanam partikel konduktif ke sela dalam belitan jangkar.</p>
  </details>
  <details>
  <summary><h3>C. Troubleshooting Polaritas Terbalik dan Tegangan Turun Abnormal</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kasus klasik generator DC yang mendadak membangkitkan tegangan terbalik atau tidak mencapai tegangan nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi penyebab polaritas terbalik, turunnya tegangan pada beban, atau ketidakstabilan tegangan paralel.</p>
  <h4>Poin bahasan</h4><p>Polaritas terbalik (polarity reversal) kerap terjadi setelah gangguan arus balik baterai atau field flashing dengan kabel terbalik. Sumber: [S1] Chapman 2012.<br/>Tegangan turun drastis saat beban masuk padahal tanpa beban normal biasanya disebabkan putusnya salah satu koneksi lilitan seri, diverter hubung singkat, atau sikat bergeser dari netral. Sumber: [S6] Al-Mustaqbal 2024.<br/>Ketidakstabilan tegangan berkala sering kali berasal dari governor penggerak mula yang berayun (hunting) atau kontak rheostat medan yang kotor/aus. Sumber: [S2] IEEE Std 113-1985.<br/>Panas berlebih pada satu sisi kutub menandakan kemungkinan hubung singkat antar-lilitan kumparan medan kutub tersebut. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Polarity reversal adalah perubahan tanda (+ dan -) terminal keluaran akibat pembalikan arah fluks remanensi kutub.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur polaritas dan nilai tegangan tanpa beban. 2) Bila polaritas terbalik, matikan mesin, pisahkan beban, dan lakukan field flashing ulang dengan polaritas benar. 3) Bila tegangan anjlok hanya saat berbeban, periksa sambungan seri, diverter, dan posisi sikat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah perawatan baterai, generator shunt 110 V masih terbangun penuh namun voltmeter menunjukkan -110 V (terbalik). Teknisi segera mengisolasi beban, melepas medan shunt, dan menyuntikkan baterai 12 V pada polaritas benar selama 3 detik; setelah dihidupkan kembali, polaritas kembali tepat +110 V. Latihan: Jika generator flat-compounded tiba-tiba berperilaku seperti kompon diferensial pasca-overhaul, sambungan kabel mana yang tertukar?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagnosis board AVR mikrokontroler digital.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teori magnetik Bab 2, build-up Bab 6, dan komponisasi Bab 10 menjadi langkah perbaikan lapangan.</p>
  <h4>Kesalahan umum</h4><p>Langsung menukar kabel beban luar untuk mengakali polaritas terbalik alih-alih memperbaiki magnetisme remanensi kutubnya.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Hubung Singkat Internal dan Gangguan Tanah (Ground Fault)</h3></summary>
  <p><strong>Catatan:</strong> Memahami langkah menemukan kegagalan isolasi belitan jangkar, medan, atau komutator ke sasis besi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan uji drop tegangan bar-to-bar dan uji tahanan isolasi tersegmentasi untuk melokalisir titik gangguan.</p>
  <h4>Poin bahasan</h4><p>Bila pembacaan Megger jatuh di bawah 1 MOhm, lakukan pemisahan kabel jangkar, medan shunt, dan medan seri untuk mengisolasi komponen yang rusak. Sumber: [S2] IEEE Std 113-1985.<br/>Gangguan pada jangkar sering berupa debu tembaga atau mika terbakar di sela segmen komutator yang dapat dideteksi lewat uji drop tegangan bar-to-bar. Sumber: [S1] Chapman 2012.<br/>Bila resistansi isolasi turun merata akibat kelembapan lembab, pengeringan oven (baking) 100 hingga 120 derajat C selama 8 hingga 24 jam dapat memulihkan nilai PI. Sumber: [S3] IEC 60034-1:2017.<br/>Kerusakan fisik isolasi kabel atau hangus lilitan memerlukan perbaikan profesional atau penggulungan ulang (rewinding). Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>Segmentasi uji isolasi adalah metode melepas jumper terminal untuk menguji jangkar, shunt, dan seri secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan LOTO dan lepas seluruh sambungan eksternal. 2) Ukur tahanan isolasi masing-masing bagian terhadap rangka tanah. 3) Untuk bagian bermasalah, lakukan inspeksi visual dan uji drop tegangan antarsegmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator 250 V menunjukkan tahanan isolasi total 0,3 MOhm. Setelah jumper dilepas: jangkar 180 MOhm, medan seri 120 MOhm, sedangkan medan shunt hanya 0,3 MOhm. Gangguan terlokalisir akurat pada belitan shunt yang ternyata lembab akibat kebocoran pipa air pendingin; setelah dikeringkan di oven 10 jam, isolasi naik ke 150 MOhm. Latihan: Mengapa pengujian Megger harus dipisahkan antar-belitan sebelum menyimpulkan seluruh generator harus digulung ulang?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teknik penggulungan ulang pabrik atau vakum pernis VPI.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur pengujian isolasi Bab 15.A dengan skenario penanganan gangguan.</p>
  <h4>Kesalahan umum</h4><p>Menghidupkan generator dengan tahanan isolasi rendah di bawah 0,5 MOhm dengan harapan panas operasi akan mengeringkannya sendiri.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Kerja Listrik, LOTO, dan Bahaya Busur DC</h3></summary>
  <p><strong>Catatan:</strong> Menekankan aturan keselamatan jiwa saat menangani mesin DC berputar dan sirkuit busbar arus searah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur isolasi aman untuk mencegah sengatan listrik, lonjakan induktif medan, dan busur api DC.</p>
  <h4>Poin bahasan</h4><p>Busur listrik arus searah jauh lebih sulit padam dibandingkan AC karena tidak adanya titik lintasan nol (zero-crossing) arus sehingga menimbulkan luka bakar parah. Sumber: [S4] IEEE Std 45.<br/>Seluruh sumber energi penggerak mula, busbar paralel, baterai cadangan, dan eksitasi luar wajib dikunci dengan LOTO sebelum membuka tutup terminal atau ruang sikat. Sumber: [S3] IEC 60034-1:2017.<br/>Teknisi wajib melepas perhiasan logam, menggunakan alat berisolasi penuh, serta memakai APD sesuai tingkat energi insiden busur DC. Sumber: [S2] IEEE Std 113-1985.<br/>Pengujian tegangan tanpa beban maupun berbeban wajib memakai voltmeter kategori CAT III/IV yang sesuai rentang tegangan DC. Sumber: [S1] Chapman 2012.</p>
  <h4>Definisi &amp; notasi</h4><p>Zero energy state adalah kondisi terverifikasi di mana seluruh sumber listrik, mekanis putar, dan energi kapasitif/induktif bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Matikan beban dan penggerak mula. 2) Isolasi breaker busbar, eksitasi luar, dan sakelar equalizer. 3) Pasang gembok dan tag LOTO. 4) Uji ketiadaan tegangan (test-before-touch). 5) Pasang grounding pengaman sementara bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat akan membersihkan komutator generator 250 V paralel, teknisi memastikan breaker utama, sakelar equalizer, dan suplai bahan bakar diesel dikunci LOTO. Pengujian multimeter memastikan tegangan terminal ke terminal dan ke rangka tepat 0,0 V sebelum penutup jaring sikat dibuka. Latihan: Sebutkan dua bahaya spesifik saat seorang teknisi menyentuh terminal medan shunt ketika sakelar eksitasi baru saja diputus tanpa resistor discharge.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis insiden arc-flash kalori/cm^2 menurut IEEE 1584 DC secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan keselamatan mutlak sepanjang pengoperasian dan perawatan seluruh Bab 15 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan DC 110 V atau 220 V aman dipegang tanpa sarung tangan isolasi karena tidak terasa menyengat sama seperti listrik AC rumah tangga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Regulator Tegangan Otomatis (AVR) dan Sistem Eksitasi Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas modernisasi kendali tegangan generator DC shunt dan penguatan terpisah menggunakan AVR elektronik dan sensor umpan balik.</p>
  <details>
  <summary><h3>A. Prinsip Kerja AVR Elektronik untuk Generator DC</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana pengendalian otomatis arus medan I_f menggantikan penyetelan rheostat manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan blok diagram loop tertutup AVR mulai dari penginderaan tegangan terminal hingga penguatan daya PWM/thyristor.</p>
  <h4>Poin bahasan</h4><p>AVR membaca tegangan terminal V_t melalui pembagi tegangan terisolasi lalu membandingkannya dengan referensi V_ref untuk menghasilkan sinyal galat e = V_ref - V_t. Sumber: [S1] Chapman 2012.<br/>Pengatur proporsional-integral (PI) mengolah sinyal galat guna menyesuaikan siklus kerja (duty cycle) MOSFET/IGBT atau sudut penyalaan thyristor pada belitan medan. Sumber: [S3] IEC 60034-1:2017.<br/>Dengan AVR, regulasi tegangan generator shunt murni dapat diperbaiki dari +10 persen menjadi di bawah +1 persen tanpa lilitan seri fisik. Sumber: [S4] IEEE Std 45.<br/>AVR modern dilengkapi fitur pembatas arus medan (overexcitation limiter) untuk mencegah panas berlebih saat beban sangat berat. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>e(t) = V_ref - V_t(t) adalah sinyal galat tegangan (V); D adalah duty cycle pengatur arus medan PWM.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan rasio pembagi tegangan sensor V_fb = k_s x V_t. 2) Hitung galat e = V_ref - V_fb. 3) Verifikasi tegangan maksimum keluaran AVR terhadap batas tegangan nominal medan dan margin ceiling voltage.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt 220 V (R_sh = 110 Ohm, I_f nominal 2,0 A) dipasangi AVR chopper 240 V DC. Pada kondisi dingin, AVR menahan D = 0,80 sehingga V_f rata-rata 192 V (2,0 A pada R_sh dingin 96 Ohm). Saat belitan panas naik ke 115 Ohm, AVR otomatis menaikkan D menjadi 0,958 (230 V) sehingga I_f tetap presisi 2,0 A dan V_t stabil 220 V. Latihan: Mengapa fitur pembatas arus medan wajib aktif saat terminal beban mengalami hubung singkat?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain tata letak PCB mikrokontroler AVR secara elektronik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan solusi klasik komponisasi Bab 10 dengan pendekatan kendali modern.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan AVR tanpa resistor pembuangan atau dioda freewheeling pada terminal medan induktif.</p>
  </details>
  <details>
  <summary><h3>B. Kompensasi Droop Reaktif/Aktif untuk Paralelisasi dengan AVR</h3></summary>
  <p><strong>Catatan:</strong> Menyiasati kaku-nya tegangan keluaran AVR agar dua generator tetap mampu berbagi beban secara stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kemiringan droop tegangan buatan (virtual droop) pada AVR untuk operasi paralel dua generator DC.</p>
  <h4>Poin bahasan</h4><p>Generator yang dikendalikan AVR murni (VR mendekati 0 persen) menjadi tidak stabil bila diparalel tanpa kompensasi karena perbedaan kecil 0,5 V saja membuat satu unit merebut seluruh beban. Sumber: [S1] Chapman 2012.<br/>AVR modern menambahkan umpan balik arus beban negatif (voltage droop compensation) sehingga V_ref,eff = V_ref0 - k_droop x I_L. Sumber: [S4] IEEE Std 45.<br/>Dengan droop buatan sebesar 3 persen hingga 5 persen pada arus penuh, kedua generator berbagi beban secara otomatis serupa karakteristik shunt alami. Sumber: [S3] IEC 60034-1:2017.<br/>Sebagai alternatif, kabel komunikasi load-sharing antar-AVR menyamakan persentase arus kedua unit tanpa menurunkan tegangan busbar. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>k_droop adalah koefisien penurunan tegangan buatan (V/A) yang diprogram dalam pengendali AVR.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan persentase droop target (misal 4 persen dari V_nom). 2) Hitung k_droop = (0,04 x V_nom) / I_rated. 3) Verifikasi pembagian arus beban seimbang antara dua unit paralel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua generator 220 V (Gen 1 rating 100 A, Gen 2 rating 200 A) memakai droop 4 persen (8,8 V pada arus penuh). Maka k_droop1 = 8,8 / 100 = 0,088 V/A dan k_droop2 = 8,8 / 200 = 0,044 V/A. Saat total beban 150 A, tegangan turun bersama sebesar 4,4 V (V_bus = 215,6 V) dan beban terbagi proporsional tepat 50 A (Gen 1) dan 100 A (Gen 2). Latihan: Apa yang terjadi bila kedua AVR dipasang dengan droop 0 persen?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas droop daya reaktif (Q-V droop) pada inverter grid-forming AC.</p>
  <h4>Keterkaitan</h4><p>Membandingkan solusi elektronik terhadap equalizer bar mekanis Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyetel nilai persentase droop yang berbeda jauh antara dua generator paralel tanpa mengimbangi perbedaan rating.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi Kehilangan Penginderaan (Loss of Sensing) dan Over-Excitation</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan fatal beban akibat AVR memaksa arus medan ke puncak karena kabel sensor tegangan putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang logika fail-safe ketika kabel umpan balik sensor tegangan AVR terputus saat operasi.</p>
  <h4>Poin bahasan</h4><p>Jika kabel sensor V_t ke AVR putus, pembacaan V_fb jatuh ke nol sehingga AVR mengira tegangan generator runtuh dan langsung memacu arus medan hingga 100 persen maksimum (field forcing). Sumber: [S1] Chapman 2012.<br/>Tanpa proteksi loss of sensing, tegangan terminal generator melonjak ke puncak saturasi (sering melampaui 135 persen nominal) dan merusak seluruh beban. Sumber: [S4] IEEE Std 45.<br/>Detektor loss of sensing membandingkan tegangan V_fb dengan sinyal cadangan atau memantau batas waktu arus medan tinggi dan langsung men-trip eksitasi. Sumber: [S3] IEC 60034-1:2017.<br/>Relai overvoltage independen (ANSI 59) di luar sistem AVR selalu dipasang sebagai pertahanan lapis kedua. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>Field forcing adalah pemaksaan tegangan/arus eksitasi ke nilai ceiling maksimum oleh AVR saat mendeteksi tegangan rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Verifikasi jalur sensor terpisah dari jalur daya utama. 2) Tetapkan ambang trip overvoltage independen pada 115 persen V_nom. 3) Uji simulasi lepas kabel sensor saat uji komisioning tanpa beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator 220 V DC memiliki tegangan saturasi puncak tanpa batas sebesar 310 V saat I_f maksimum. Jika kabel sensing AVR putus tanpa proteksi loss of sensing, seluruh peralatan 220 V terpapar 310 V (+41 persen!). Dengan relai ANSI 59 independen disetel pada 250 V (0,2 s), kontaktor eksitasi terputus sebelum kerusakan meluas. Latihan: Mengapa relai ANSI 59 tidak boleh mengambil sinyal dari kabel sensor yang sama dengan AVR?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain redundansi triple-modular pada pembangkit nuklir.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sistem proteksi generator DC Bab 16 Subbab 16.A.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan proteksi perangkat lunak internal AVR satu-satunya untuk menangani kegagalan perangkat kerasnya sendiri.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi Battery-Backed Start (Self-Excitation Assist)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan generator shunt selalu berhasil membangun tegangan tanpa bergantung pada magnetisme sisa semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian field flashing otomatis singkat berbasis baterai start penggerak mula.</p>
  <h4>Poin bahasan</h4><p>Pada unit genset DC otomatis, kehilangan magnetisme sisa akan menyebabkan kegagalan start darurat. Sumber: [S4] IEEE Std 45.<br/>Rangkaian self-excitation assist menyuntikkan arus awal dari baterai 12 V/24 V melalui dioda pemblokir dan resistor pembatas saat starter berputar. Sumber: [S1] Chapman 2012.<br/>Begitu tegangan terminal generator naik melewati tegangan baterai, dioda pemblokir otomatis bias mundur (terputus) sehingga generator beralih penuh ke self-excitation. Sumber: [S3] IEC 60034-1:2017.<br/>Skema sederhana ini menjamin keandalan start 100 persen tanpa perlu flashing manual teknisi. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>Dioda pemblokir adalah komponen penyearah seri yang mencegah arus balik dari generator 220 V masuk merusak baterai 24 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih resistor pembatas arus I_flash = (V_bat - 0,7) / (R_sh + R_lim). 2) Pastikan rating tegangan balik puncak (PIV) dioda pemblokir minimal 2 x V_nom generator. 3) Tambahkan kontak relai putus otomatis saat tegangan mencapai 50 persen nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt 220 V (R_sh = 110 Ohm) dibantu baterai starter 24 V lewat dioda PIV 600 V dan resistor seri 10 Ohm. Arus bantuan awal adalah (24 - 0,7) / (110 + 10) = 0,194 A, cukup kuat membangun eksitasi dari nol volt. Begitu V_t melewati 24,7 V, dioda langsung memblokir arus balik dari generator. Latihan: Apa akibatnya bila dioda pemblokir tersebut gagal hubung singkat saat V_t sudah mencapai 220 V?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain charger otomatis untuk baterai starter diesel.</p>
  <h4>Keterkaitan</h4><p>Mengotomatisasi prosedur field flashing manual yang dibahas di Bab 6 Subbab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Memasang dioda ber-PIV rendah (misalnya 50 V) yang langsung jebol saat tegangan generator naik ke 220 V.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan Digital dan Akuisisi Data Telemetri</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sensor arus Hall, pembagi tegangan, dan pencatatan log otomatis untuk pemeliharaan prediktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan parameter kunci yang harus dipantau secara kontinu pada sistem SCADA/HMI generator DC.</p>
  <h4>Poin bahasan</h4><p>Pemantauan parameter V_t, I_L, I_sh, N (rpm), suhu bantalan, dan suhu belitan memungkinkan deteksi tren degradasi jauh sebelum kegagalan terjadi. Sumber: [S3] IEC 60034-1:2017.<br/>Perubahan bertahap rasio I_sh terhadap V_t pada beban yang sama menandakan kenaikan resistansi akibat panas atau mulai terjadinya hubung singkat antar-lilitan medan. Sumber: [S2] IEEE Std 113-1985.<br/>Pencatatan lonjakan arus puncak dan durasi beban lebih menyediakan bukti objektif untuk penjadwalan inspeksi sikat dan komutator. Sumber: [S1] Chapman 2012.<br/>Sistem SCADA dapat memicu alarm dini jika laju kenaikan suhu bantalan melewati batas toleransi harian. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor Hall adalah transduser arus tanpa kontak yang mengukur medan magnet konduktor untuk arus DC maupun AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan laju sampling minimum (1 Hz untuk termal, 100 Hz+ untuk transien beban). 2) Tetapkan ambang alarm awal (warning) dan batas trip (critical). 3) Pantau tren mingguan parameter kesehatan utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Log telemetri generator 220 V menunjukkan I_sh normal untuk beban 100 A adalah 2,15 A (suhu belitan 75 derajat C). Dalam dua bulan, nilai I_sh pada beban sama naik perlahan ke 2,60 A (+21 persen) padahal tegangan dan kecepatan tidak berubah. Analisis tren langsung mengarahkan teknisi memeriksa potensi kebocoran isolasi/short-turn di salah satu kutub medan. Latihan: Sebutkan dua keunggulan sensor arus Hall dibanding shunt resistor konvensional pada pengukuran arus busbar DC besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol jaringan komunikasi industri Modbus TCP/OPC-UA.</p>
  <h4>Keterkaitan</h4><p>Menjembatani sistem proteksi tradisional ke pengelolaan aset industri modern.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan data log tanpa menetapkan nilai garis dasar (baseline) komisioning sebagai pembanding.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Integrasi Penggerak Mula, Kopling Mekanis, dan Torsi Generator</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas keselarasan mekanis antara mesin diesel/turbin/motor AC sebagai penggerak mula dengan kebutuhan torsi elektromagnetik generator DC.</p>
  <details>
  <summary><h3>A. Hubungan Daya Listrik Keluaran dan Kebutuhan Torsi Penggerak Mula</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban torsi mekanis poros yang wajib disediakan penggerak mula pada berbagai kondisi beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung torsi poros total dan daya pengereman penggerak mula dari daya listrik keluaran serta efisiensi generator.</p>
  <h4>Poin bahasan</h4><p>Torsi elektromagnetik melawan arah putaran generator sebanding dengan hasil kali fluks dan arus jangkar (T_ind = K_t x Phi x I_a). Sumber: [S1] Chapman 2012.<br/>Saat tanpa beban (I_L = 0), penggerak mula tetap harus menyediakan torsi kecil untuk mengatasi rugi gesek, angin, inti besi, dan eksitasi shunt. Sumber: [S3] IEC 60034-1:2017.<br/>Daya mekanis poros minimum dihitung P_mech = P_out / eta_gen = T_shaft x omega. Sumber: [S6] Al-Mustaqbal 2024.<br/>Kapasitas kontinu penggerak mula sebaiknya diberi margin 10 persen hingga 20 persen di atas daya mekanis beban penuh generator. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>omega = (2 x pi x N) / 60 adalah kecepatan sudut poros (rad/s); T_shaft adalah torsi mekanis poros (N m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung daya listrik keluaran P_out = V_t x I_L. 2) Bagi dengan efisiensi generator eta_gen untuk memperoleh P_mech. 3) Hitung T_shaft = P_mech / omega.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator DC 50 kW (eta = 0,88) diputar pada 1.500 rpm (omega = 157,08 rad/s). Daya mekanis poros yang dibutuhkan pada beban penuh adalah P_mech = 50.000 / 0,88 = 56.818 W (56,82 kW). Torsi poros yang wajib disuplai mesin diesel adalah T_shaft = 56.818 / 157,08 = 361,7 N m. Dengan margin 15 persen, dipilih penggerak mula berdaya minimal 65,3 kW. Latihan: Hitung kenaikan torsi poros jika generator yang sama dioperasikan pada beban lebih 120 persen selama 2 menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva konsumsi bahan bakar spesifik (SFC) mesin diesel.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung kuantitatif antara aspek mekanis penggerak mula dan efisiensi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih daya mesin diesel persis sama dengan angka kW pelat nama generator tanpa membagi efisiensi generator.</p>
  </details>
  <details>
  <summary><h3>B. Penyesuaian Kurva Speed-Droop Governor dengan Karakteristik Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis interaksi gabungan governor mekanis dan eksitasi listrik dalam menjaga stabilitas busbar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dampak penurunan kecepatan governor terhadap tegangan terminal generator penguatan terpisah, shunt, dan kompon.</p>
  <h4>Poin bahasan</h4><p>Penurunan kecepatan penggerak mula 3 persen hingga 5 persen dari beban nol ke beban penuh mengurangi tegangan E_g generator penguatan terpisah secara proporsional. Sumber: [S1] Chapman 2012.<br/>Pada generator shunt, penurunan rpm diperkuat oleh penurunan I_sh sehingga total VR memburuk lebih tajam. Sumber: [S7] NIT Education 2021.<br/>Pada generator kompon kumulatif, tambahan lilitan seri dapat mengompensasi baik jatuh ohmik, reaksi jangkar, maupun speed droop governor secara serentak! Sumber: [S6] Al-Mustaqbal 2024.<br/>Untuk operasi paralel yang baik, seluruh penggerak mula unit paralel wajib disetel pada kurva speed-droop yang serupa. Sumber: [S4] IEEE Std 45.</p>
  <h4>Definisi &amp; notasi</h4><p>Droop governor adalah penurunan persentase kecepatan poros dari tanpa beban ke beban penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan rasio kecepatan beban penuh terhadap tanpa beban (N_FL / N_0). 2) Kalikan E_0 pada OCC dengan rasio tersebut. 3) Tambahkan GGM seri yang diperlukan jika merancang generator kompon.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator penguatan terpisah 220 V (E_0 = 230 V di 1.500 rpm) digerakkan diesel dengan droop 4 persen (turun ke 1.440 rpm di beban penuh). Penurunan tegangan akibat rpm adalah 230 x (1 - 1.440 / 1.500) = 9,2 V. Ditambah jatuh I_a R_a = 10 V, total penurunan menjadi 19,2 V (tegangan turun ke 210,8 V jika tanpa kompensasi eksitasi). Latihan: Berapa tambahan GGM medan yang dibutuhkan bila kecepatan tidak bisa dinaikkan kembali?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penalaan katup aktuator elektronik isokronus (isochronous governor).</p>
  <h4>Keterkaitan</h4><p>Memperluas diskusi kecepatan penggerak mula dari Bab 1.D dan Bab 5.D ke sistem terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan cacat lilitan generator ketika tegangan anjlok padahal penyebab sebenarnya adalah filter udara atau bahan bakar mesin diesel yang tersumbat.</p>
  </details>
  <details>
  <summary><h3>C. Kopling Poros, Inersia Rotasional, dan Risiko Resonansi Torsi</h3></summary>
  <p><strong>Catatan:</strong> Memilih kopling fleksibel yang mampu meredam getaran torsi mesin piston serta menyelaraskan poros secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi kinetik rotasi rotor gabungan dan memeriksa kesesuaian rating torsi puncak kopling.</p>
  <h4>Poin bahasan</h4><p>Mesin diesel silinder sedikit menghasilkan pulsa torsi siklis yang dapat memicu keausan bantalan dan lonjakan arus kecil bila dikopling kaku ke generator DC. Sumber: [S3] IEC 60034-1:2017.<br/>Kopling elastis/fleksibel dipilih dengan faktor layanan (service factor) minimal 1,5 hingga 2,0 untuk meredam kejut torsi dan mengakomodasi sedikit ketidaksejajaran termal. Sumber: [S4] IEEE Std 45.<br/>Momen inersia gabungan (J_tot = J_pm + J_gen) menentukan seberapa kecil lonjakan kecepatan sesaat (overspeed) ketika beban penuh dilepas mendadak. Sumber: [S1] Chapman 2012.<br/>Penyelarasan (alignment) laser memastikan simpangan sejajar dan sudut kopling berada dalam toleransi pabrikan sebelum start penuh. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>E_k = 0,5 x J x omega^2 adalah energi kinetik rotasi rotor (Joule); J adalah momen inersia (kg m^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung torsi nominal poros T_nom. 2) Kalikan dengan faktor layanan kopling (SF = 1,75 untuk diesel, 1,25 untuk motor listrik). 3) Hitung energi kinetik rotasi tersimpan pada kecepatan nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Set motor-generator berputar di 1.500 rpm (omega = 157,08 rad/s) dengan inersia gabungan J = 4,5 kg m^2. Energi kinetik tersimpan adalah E_k = 0,5 x 4,5 x (157,08)^2 = 55.517 Joule (55,5 kJ). Jika beban 50 kW dilepas total, energi tersebut dapat menyumbang kenaikan kecepatan cepat bila governor lambat bereaksi. Latihan: Mengapa generator DC yang digerakkan motor induksi dapat memakai kopling dengan faktor layanan lebih rendah dibanding mesin diesel 2 silinder?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis elemen hingga frekuensi natural torsional poros (Campbell diagram).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas mekanis dengan fenomena load rejection Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Memasang kopling langsung tanpa pelindung pagar mekanis atau mengabaikan pemuaian termal poros saat menyetel celah kopling dingin.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan Arah Putaran Penggerak Mula dan Dampaknya</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa membalik arah putaran rotor menghancurkan proses self-excitation generator shunt dan kompon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan perubahan polaritas GGL dan prosedur penyesuaian wajib apabila arah putaran dibalik.</p>
  <h4>Poin bahasan</h4><p>Ketika arah putaran rotor dibalik, GGL induksi dari fluks remanensi berubah polaritas. Sumber: [S6] Al-Mustaqbal 2024.<br/>Arus kecil yang mengalir ke belitan medan kini melawan magnetisme sisa sehingga fluks kutub malah musnah dan tegangan gagal terbangun. Sumber: [S5] AAST 2015.<br/>Agar generator eksitasi sendiri tetap berfungsi pada arah putaran baru, sambungan belitan medan shunt (F1-F2) wajib ditukar DAN (untuk kompon) ujung medan seri (S1-S2) serta sumbu sikat interpol perlu diperiksa. Sumber: [S1] Chapman 2012.<br/>Generator yang dirancang searah putaran memiliki kipas pendingin miring yang efisiensinya merosot bila diputar terbalik. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Arah putaran standar dilihat dari sisi ujung penggerak (drive end, DE) dinyatakan searah jarum jam (CW) atau berlawanan (CCW).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Verifikasi panah arah putaran pada bodi generator. 2) Jika wajib dibalik, tukar koneksi F1-F2 (serta S1-S2 untuk kompon) dan cek arah aliran udara kipas pendingin. 3) Lakukan field flashing ulang bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Teknisi memasang generator shunt bekas ke motor penggerak baru namun lupa memeriksa arah putaran sehingga berputar CCW (seharusnya CW). Saat dinyalakan, voltmeter jatuh ke 0 V meski sebelumnya normal. Setelah arah putaran motor dikoreksi menjadi CW dan dilakukan flashing 12 V sebentar, tegangan kembali terbangun sempurna ke 220 V. Latihan: Mengapa generator DC dengan sikat digeser maju sudut netralnya tidak boleh dibalik putarannya tanpa menggeser ulang rocker ring sikat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kipas sentrifugal dua arah (bi-directional blades).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis kegagalan build-up Bab 6 Subbab 6.F.</p>
  <h4>Kesalahan umum</h4><p>Menganggap generator DC dapat diputar ke dua arah dengan bebas seperti alternator sinkron tanpa dampak pada polaritas eksitasi atau komutasi.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi Sistem Total dari Bahan Bakar / Sumber ke Busbar DC</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rantai efisiensi menyeluruh dari masukan penggerak mula hingga daya listrik bersih di ujung beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konsumsi energi tahunan dan mengevaluasi potensi penghematan dari peningkatan efisiensi tiap tahap.</p>
  <h4>Poin bahasan</h4><p>Efisiensi total rantai konversi adalah hasil kali efisiensi penggerak mula, efisiensi kopling/transmisi, efisiensi generator DC, dan efisiensi saluran feeder. Sumber: [S1] Chapman 2012.<br/>Sebagai contoh, M-G set dengan motor AC (eta = 0,92) dan generator DC (eta = 0,88) hanya mencapai efisiensi gabungan 0,92 x 0,88 = 80,96 persen sebelum rugi kabel. Sumber: [S3] IEC 60034-1:2017.<br/>Menggunakan kabel feeder terlalu kecil meningkatkan rugi I^2 R_line sehingga menurunkan efisiensi ujung beban dan memaksa komponisasi berlebih. Sumber: [S4] IEEE Std 45.<br/>Evaluasi biaya siklus hidup (LCC) membantu menilai apakah investasi pemeliharaan atau penggantian kabel besar layak dilakukan. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>eta_total = eta_pm x eta_kopling x eta_gen x eta_feeder adalah efisiensi sistem ujung-ke-ujung.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi efisiensi tiap subsistem pada titik beban aktual. 2) Kalikan seluruh efisiensi untuk memperoleh eta_total. 3) Hitung daya input kotor P_in = P_beban / eta_total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban DC ujung membutuhkan 40 kW bersih. Efisiensi kabel feeder 0,96, generator DC 0,88, kopling langsung 0,99, dan motor induksi penggerak 0,93. Efisiensi total adalah 0,96 x 0,88 x 0,99 x 0,93 = 0,7778 (77,78 persen). Daya listrik AC yang ditarik dari jaringan PLN adalah 40 / 0,7778 = 51,43 kW (rugi gabungan 11,43 kW). Latihan: Hitung penghematan daya input (kW) bila efisiensi generator ditingkatkan dari 0,88 menjadi 0,91.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas neraca entalpi termodinamika ruang bakar mesin diesel.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan biaya kepemilikan strategis Bab 13.E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung biaya energi hanya berdasarkan kapasitas bersih beban tanpa memperhitungkan rugi berjenjang tiap tahap konversi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Perancangan dan Rekonstruksi Karakteristik Generator</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan dua studi kasus numerik ujung-ke-ujung yang menggabungkan OCC, perhitungan lilitan seri, penalaan diverter, efisiensi, dan ukuran pengaman.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Konversi Generator Shunt Menjadi Flat-Compounded</h3></summary>
  <p><strong>Catatan:</strong> Menghitung langkah demi langkah modifikasi unit generator shunt 30 kW agar mencapai regulasi tegangan mendekati nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan N_se per kutub, ukuran resistor diverter, serta verifikasi efisiensi dan suhu kerja pasca-modifikasi.</p>
  <h4>Poin bahasan</h4><p>Langkah awal adalah membaca data uji beban shunt (V_NL, I_f,NL, I_f,FL, R_a, dan R_sh) pada suhu kerja panas. Sumber: [S6] Al-Mustaqbal 2024.<br/>Tambahan GGM seri dihitung dari selisih arus eksitasi shunt dikali jumlah lilitan shunt N_sh. Sumber: [S8] Univ. of Diyala.<br/>Jumlah lilitan seri dibulatkan ke bilangan bulat atas (atau setengah lilitan sesuai koneksi kutub), lalu dihaluskan memakai diverter paralel. Sumber: [S1] Chapman 2012.<br/>Evaluasi akhir memverifikasi ulang rugi tembaga tambahan dan kenaikan suhu kumparan utama. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>N_se,bulat adalah jumlah lilitan seri praktis yang dipasang; k_div rasio arus yang dipertahankan diverter.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung AT_req = N_sh x (I_f,FL - I_f,NL). 2) Hitung N_se,teori = AT_req / I_rated. 3) Bulatkan ke atas menjadi N_se,bulat. 4) Hitung diverter R_div = R_se x (N_se,teori / (N_se,bulat - N_se,teori)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator shunt 30 kW, 250 V (I_rated = 120 A, N_sh = 1.500 lilitan) membutuhkan I_f,NL = 2,00 A dan I_f,FL = 2,42 A agar V_t tetap 250 V. Maka AT_req = 1.500 x 0,42 = 630 At/kutub, sehingga N_se,teori = 630 / 120 = 5,25 lilitan. Dipasang N_se,bulat = 6 lilitan/kutub (R_se = 0,030 Ohm). Fraksi arus = 5,25 / 6 = 0,875, sehingga diverter R_div = 0,030 x (0,875 / 0,125) = 0,210 Ohm. Latihan: Hitung daya disipasi di dalam resistor diverter 0,210 Ohm pada beban penuh 120 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas revisi gambar mekanis jendela sepatu kutub stator.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan perhitungan Bab 3.D, Bab 7.C, dan Bab 10.D dalam satu studi kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan 5,25 lilitan menjadi 5 lilitan tanpa diverter sehingga tegangan beban penuh masih turun beberapa Volt di bawah 250 V.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Desain Over-Compounded Feeder Tambang 600 m</h3></summary>
  <p><strong>Catatan:</strong> Menghitung spesifikasi generator DC over-compounded untuk menyuplai pompa dan penerangan tambang di ujung kabel panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ukuran penampang kabel, target V_FL, derajat komponisasi, dan proteksi overvoltage lokal.</p>
  <h4>Poin bahasan</h4><p>Jarak kabel bolak-balik sejauh 1.200 m (600 m pergi-pulang) pada arus besar menghasilkan jatuh tegangan signifikan yang harus dihitung terlebih dahulu. Sumber: [S1] Chapman 2012.<br/>Penentuan V_FL = V_beban + I_rated x R_line memastikan tegangan ujung beban tetap tepat 250 V pada arus nominal. Sumber: [S6] Al-Mustaqbal 2024.<br/>Kabel yang terlalu tipis membuat derajat over-compounding terlalu tinggi dan membahayakan peralatan lokal dekat ruang mesin. Sumber: [S4] IEEE Std 45.<br/>Pemeriksaan rugi daya kabel membantu menyeimbangkan biaya tembaga kabel terhadap ukuran generator. Sumber: [S3] IEC 60034-1:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>R_line = (rho x 2 L) / A_kabel adalah resistansi total kabel pergi-pulang (Ohm); rho tembaga panas sekitar 0,021 Ohm mm^2/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung resistansi total kabel pergi-pulang R_line. 2) Hitung Delta V_line = I_rated x R_line. 3) Tetapkan target V_NL = V_beban dan V_FL = V_beban + Delta V_line. 4) Cek rugi daya saluran P_line = I_rated^2 x R_line.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban tambang 250 V, 100 A berjarak 600 m (2L = 1.200 m) memakai kabel tembaga 120 mm^2. Resistansi panas R_line = (0,021 x 1.200) / 120 = 0,210 Ohm. Jatuh tegangan = 100 x 0,210 = 21,0 V (rugi saluran 2.100 W). Generator dirancang over-compounded dengan V_NL = 250 V dan V_FL = 271 V (VR = -7,75 persen). Latihan: Jika ukuran kabel dinaikkan ke 185 mm^2, hitung nilai V_FL baru dan penghematan rugi daya saluran.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan impedansi tanah atau proteksi petir sepanjang jalur kabel luar ruangan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara komprehensif Bab 10.C dan Bab 13.A.</p>
  <h4>Kesalahan umum</h4><p>Memakai panjang kabel satu arah L saja (600 m) tanpa mengalikan 2 untuk kabel pergi dan pulang.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Evaluasi Sistem Paralel Dua Kapasitas Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan perhitungan ballast resistansi seri dan pembagian beban untuk unit 100 kW dan 50 kW paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai resistor ballast seri, setting relai arus balik, dan ukuran minimum kabel equalizer.</p>
  <h4>Poin bahasan</h4><p>Dua generator kompon paralel berbeda kapasitas (2:1) menuntut kesamaan jatuh tegangan penuh belitan seri agar arus terbagi tepat 2:1. Sumber: [S1] Chapman 2012.<br/>Penambahan resistor ballast kecil berdaya tinggi menyetarakan jatuh tegangan tanpa harus menggulung ulang stator unit kecil. Sumber: [S6] Al-Mustaqbal 2024.<br/>Kabel equalizer dirancang minimal 50 persen rating arus unit terbesar untuk menjamin impedansi sambungan sangat rendah. Sumber: [S4] IEEE Std 45.<br/>Relai arus balik masing-masing unit disetel independen sesuai 10 persen dari kapasitas rating masing-masing. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>V_se,FL = I_rated x R_se adalah jatuh tegangan referensi beban penuh belitan seri.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung V_se,FL1 dan V_se,FL2. 2) Tentukan nilai ballast pada unit ber-V_se lebih kecil: R_bal = (V_se,tinggi - V_se,rendah) / I_rated,unit. 3) Hitung rating arus minimum kabel equalizer dan relai arus balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem 250 V paralel menggabungkan Gen 1 (100 kW, 400 A, R_se1 = 0,015 Ohm) dan Gen 2 (50 kW, 200 A, R_se2 = 0,025 Ohm). V_se1 = 400 x 0,015 = 6,0 V; V_se2 = 200 x 0,025 = 5,0 V. Gen 2 diberi ballast R_bal = (6,0 - 5,0) / 200 = 0,005 Ohm (disipasi 200^2 x 0,005 = 200 W). Equalizer minimum dirancang untuk 200 A (50 persen Gen 1). Relai arus balik Gen 1 = -40 A, Gen 2 = -20 A. Latihan: Jika total beban busbar adalah 450 A, berapa arus ideal yang dipikul masing-masing unit?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak fisik busbar tembaga berlubang pada switchgear.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 12.C dan Bab 16.A.</p>
  <h4>Kesalahan umum</h4><p>Mengatur kedua relai arus balik pada nilai angka Ampere sama besar (-40 A) padahal kapasitas Gen 2 hanya separuh Gen 1.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Analisis Ekonomi Perawatan vs Konversi Brushless</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kelayakan finansial mempertahankan generator DC eksisting versus menggantinya dengan alternator + penyearah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan energi, biaya perawatan sikat, dan simple payback period konversi.</p>
  <h4>Poin bahasan</h4><p>Evaluasi objektif membandingkan biaya pemeliharaan rutin sikat/komutator serta efisiensi generator DC lama terhadap investasi baru alternator sinkron brushless + penyearah. Sumber: [S3] IEC 60034-1:2017.<br/>Biaya henti produksi (downtime) akibat perawatan komutator wajib dimasukkan bila fasilitas beroperasi 24 jam penuh. Sumber: [S4] IEEE Std 45.<br/>Sebaliknya, pada instalasi yang jarang beroperasi (standby darurat), biaya modal tinggi sering membuat unit DC terawat lebih ekonomis dipertahankan. Sumber: [S1] Chapman 2012.<br/>Audit kualitas riak beban harus memastikan penyearah baru tidak memicu gangguan interferensi pada instrumen lama. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>Payback Period = Biaya Investasi Baru / Penghematan Bersih Tahunan (tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung selisih biaya energi tahunan akibat beda efisiensi. 2) Hitung selisih biaya perawatan tahunan. 3) Jumlahkan menjadi penghematan bersih tahunan lalu bagi biaya investasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator DC 80 kW (eta = 0,86, perawatan Rp28 juta/tahun) bekerja 6.000 jam/tahun (tarif Rp1.500/kWh). Opsi baru: alternator brushless + penyearah (eta = 0,92, perawatan Rp5 juta/tahun, investasi Rp240 juta). Biaya energi lama = (80/0,86) x 6.000 x 1.500 = Rp837,2 juta; baru = (80/0,92) x 6.000 x 1.500 = Rp782,6 juta. Penghematan energi = Rp54,6 juta + perawatan Rp23 juta = Rp77,6 juta/tahun. Payback = 240 / 77,6 = 3,09 tahun (sangat layak). Latihan: Hitung payback jika unit hanya dipakai sebagai cadangan 300 jam/tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas insentif pajak atau pembiayaan sewa guna usaha (leasing).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan analisis teknis Bab 13.E dengan pengambilan keputusan manajemen pabrik.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jam operasi tahunan (utilization factor) sehingga mengambil keputusan ganti baru pada genset darurat yang hampir tidak pernah menyala.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Kesalahan Perhitungan Klasik dan Pengecekan Kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Melatih kepekaan rekayasa dalam mendeteksi hasil hitungan yang tidak masuk akal secara fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan lima pemeriksaan cepat kewajaran (sanity check) pada setiap soal atau laporan desain generator DC.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan 1: Pada mode generator, E_g wajib selalu lebih besar daripada V_t. Sumber: [S1] Chapman 2012.<br/>Pemeriksaan 2: Pada generator shunt dan kompon, arus jangkar I_a wajib lebih besar daripada arus beban I_L. Sumber: [S6] Al-Mustaqbal 2024.<br/>Pemeriksaan 3: Arus medan shunt I_sh umumnya hanya berkisar 1 persen hingga 5 persen arus nominal; nilai 30 persen jelas salah satuan atau salah rumus. Sumber: [S5] AAST 2015.<br/>Pemeriksaan 4: Efisiensi selalu kurang dari 100 persen (tipikal 80 persen hingga 94 persen), dan pada R_c/N_c nilai R_f wajib < R_c serta N > N_c agar build-up terjadi. Sumber: [S7] NIT Education 2021.</p>
  <h4>Definisi &amp; notasi</h4><p>Sanity check adalah verifikasi batas fisik cepat untuk menangkap kekeliruan aljabar atau konversi satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek E_g > V_t. 2) Cek I_a > I_L (untuk shunt/kompon). 3) Cek 0,01 < I_sh/I_L < 0,05. 4) Cek 0,75 < eta < 0,96. 5) Cek R_f < R_c untuk self-excitation.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seorang teknisi menghitung generator shunt 25 kW, 250 V (I_L = 100 A) dan memperoleh E_g = 238 V, I_sh = 25 A, dan eta = 104 persen. Ketiga hasil langsung gagal sanity check: E_g tidak mungkin di bawah V_t, I_sh 25 persen terlalu besar (kemungkinan salah ketik R_sh = 10 Ohm bukan 100 Ohm), dan efisiensi di atas 100 persen melanggar hukum kekekalan energi. Latihan: Sebutkan dua sanity check spesifik untuk hasil perhitungan generator kompon diferensial.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas validasi simulasi perangkat lunak elemen hingga.</p>
  <h4>Keterkaitan</h4><p>Menjadi saringan mutu akhir sebelum menyusun dokumen pengadaan di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan hasil kalkulator ke dalam laporan desain tanpa memverifikasi tanda, satuan, dan kewajaran fisiknya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Panduan Spesifikasi Teknis, Seleksi Akhir, dan Peta Lanjut</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum daftar periksa pengadaan generator DC yang siap pakai serta menjembatani pembaca menuju rumpun Mesin Sinkron dan Generator.</p>
  <details>
  <summary><h3>A. Daftar Periksa Spesifikasi Elektris dan Topologi Eksitasi</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan lembar spesifikasi pengadaan generator DC yang tegas tanpa ruang salah tafsir pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun parameter elektris lengkap mencakup daya, tegangan, arus, tipe eksitasi, dan target regulasi VR.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi elektris wajib menyebut daya keluaran kontinu (kW), tegangan terminal nominal (V), arus nominal (A), kecepatan putar (rpm), dan arah putaran standar (CW/CCW dilihat dari DE). Sumber: [S3] IEC 60034-1:2017.<br/>Jenis eksitasi wajib dinyatakan eksplisit: terpisah, shunt, seri, atau kompon (short/long-shunt, kumulatif/diferensial) lengkap dengan derajat komponisasi (misalnya flat 0 persen atau over-compounded +8 persen). Sumber: [S4] IEEE Std 45.<br/>Cantumkan batas maksimum faktor riak komutator bila dipakai untuk laboratorium atau beban elektronik sensitif. Sumber: [S2] IEEE Std 113-1985.<br/>Persyaratan penyediaan rheostat medan atau AVR lengkap dengan resistor pembuangan (discharge resistor) harus tertulis jelas. Sumber: [S1] Chapman 2012.</p>
  <h4>Definisi &amp; notasi</h4><p>Nameplate rating adalah nilai kontinu terjamin pabrikan yang tercetak pada pelat nama fisik mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan P_out, V_nom, I_nom, dan N_nom. 2) Tetapkan tipe eksitasi dan target VR (termasuk toleransi punuk tengah untuk flat-compounded). 3) Spesifikasikan aksesori kendali medan (rheostat/AVR/diverter).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Spesifikasi inti pengadaan berbunyi: Generator DC 50 kW kontinu (S1), 250 V, 200 A, 1.500 rpm CW (DE), kompon kumulatif long-shunt, over-compounded 6 persen (V_NL = 250 V, V_FL = 265 V), dilengkapi diverter paralel, field discharge resistor, dan interpol. Latihan: Tambahkan dua parameter penting apabila unit tersebut direncanakan bekerja paralel dengan generator lama berkapasitas 25 kW.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pasal hukum kontrak pengadaan atau syarat garansi perbankan.</p>
  <h4>Keterkaitan</h4><p>Menyimpulkan seluruh kebutuhan desain dari Bab 1 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memesan generator kompon tanpa mencantumkan apakah sambungannya kumulatif atau diferensial serta berapa persentase over-compounding-nya.</p>
  </details>
  <details>
  <summary><h3>B. Spesifikasi Termal, Kelas Isolasi, Kode IP, dan Pendinginan IC</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan konstruksi fisik pelindung dan pendinginan terhadap kondisi suhu ambien serta debu lokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kelas isolasi, kode IP, kode IC, dan faktor derating elevasi pada dokumen teknis.</p>
  <h4>Poin bahasan</h4><p>Cantumkan kelas isolasi (umumnya Kelas F dengan kenaikan suhu Kelas B agar memiliki cadangan umur pakai panjang) serta suhu ambien lokasi maksimum. Sumber: [S3] IEC 60034-1:2017.<br/>Untuk instalasi di atas 1.000 m dpl atau suhu ambien melebihi 40 derajat C, wajib cantumkan kewajiban derating pabrikan. Sumber: [S2] IEEE Std 113-1985.<br/>Pilih kode perlindungan selungkup IP23 untuk ruang mesin bersih berventilasi atau IP54/IP55 untuk lokasi lembab/berdebu. Sumber: [S4] IEEE Std 45.<br/>Metode pendinginan IC01 (terbuka kipas poros) atau IC416 (tertutup dengan blower paksa) disesuaikan dengan kebutuhan kecepatan dan lingkungan. Sumber: [S1] Chapman 2012.</p>
  <h4>Definisi &amp; notasi</h4><p>Duty cycle S1 adalah operasi kontinu beban konstan hingga tercapai kesetimbangan termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat suhu ambien maksimum dan elevasi lokasi. 2) Pilih kelas isolasi dan batas kenaikan suhu. 3) Tentukan IP dan IC sesuai kontaminan udara dan variasi kecepatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator DC di ruang mesin tambang berdebu pada ketinggian 1.800 m dpl dan suhu ambien 45 derajat C dispesifikasikan memakai isolasi Kelas H (batas kenaikan Kelas F), selungkup IP55, pendinginan IC416, dilengkapi filter udara ganti cepat dan sensor suhu Pt100 di alur jangkar serta bantalan. Latihan: Hitung perkiraan faktor derating elevasi sederhana untuk ketinggian 1.800 m dpl.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi area eksplosif gas/debu tambang bawah tanah (Ex d).</p>
  <h4>Keterkaitan</h4><p>Melengkapi persyaratan lingkungan kerja yang dibahas pada Bab 3 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memesan generator standar IP23 ambien 40 derajat C untuk dipasang di ruang mesin panas berdebu tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Persyaratan Pengujian FAT, SAT, dan Dokumentasi Wajib</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan klausul verifikasi mutu pabrik dan lapangan sebelum pembayaran akhir dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar uji penerimaan wajib sesuai IEEE Std 113 dan IEC 60034-1.</p>
  <h4>Poin bahasan</h4><p>Klausul Factory Acceptance Test (FAT) wajib mencakup: uji tahanan isolasi/PI, pengukuran resistansi dingin, uji OCC, uji beban penuh dan regulasi VR, uji heat run, serta uji komutasi. Sumber: [S2] IEEE Std 113-1985.<br/>Pengujian Site Acceptance Test (SAT) mencakup verifikasi alignment, polaritas, fungsi proteksi (arus balik dan overvoltage), serta uji pembagian beban paralel bila lebih dari satu unit. Sumber: [S4] IEEE Std 45.<br/>Pabrikan wajib menyerahkan gambar pengawatan terminal (A1-A2, F1-F2, S1-S2, equalizer), kurva OCC resmi, buku panduan perawatan sikat, dan daftar suku cadang kritis. Sumber: [S3] IEC 60034-1:2017.<br/>Suku cadang wajib awal meliputi minimal satu set sikat arang cadangan, pegas pemegang sikat, dan bantalan utama. Sumber: [S1] Chapman 2012.</p>
  <h4>Definisi &amp; notasi</h4><p>FAT (Factory Acceptance Test) adalah uji terima pabrik; SAT (Site Acceptance Test) adalah uji terima lokasi instalasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cantumkan daftar uji FAT dan standar acuannya (IEEE Std 113 / IEC 60034-1). 2) Tentukan kriteria lulus numerik (PI >= 2,0, Delta T <= batas kelas, VR sesuai toleransi). 3) Minta dokumentasi baseline lengkap sebelum pengiriman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dokumen kontrak mencantumkan kriteria lulus FAT: PI minimal 2,0 pada 1.000 V DC, regulasi tegangan 6 persen plus-minus 1 persen pada kondisi panas, kenaikan suhu maksimal 80 K (Kelas B), dan komutasi bebas percikan berbahaya hingga beban 125 persen selama 2 menit. Latihan: Mengapa penyerahan diagram penandaan terminal asli (A1-A2, F1-F2, S1-S2) sangat krusial sebelum pengiriman unit?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur inspeksi pihak ketiga independen internasional.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali seluruh proses pengujian Bab 15 dalam bentuk klausul pengadaan.</p>
  <h4>Kesalahan umum</h4><p>Membayar penuh unit tanpa menahan klausul uji panas dan uji regulasi beban di pabrik.</p>
  </details>
  <details>
  <summary><h3>D. Matriks Seleksi Cepat Berbasis Kasus Pengguna</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alat bantu keputusan cepat untuk memilih tipe generator DC tepat dalam hitungan detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan lima kebutuhan umum industri langsung ke topologi generator DC yang paling sesuai.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan tegangan variabel penuh dari 0 V hingga polaritas terbalik (Ward-Leonard/lab): pilih Penguatan Terpisah. Sumber: [S5] AAST 2015.<br/>Kebutuhan pengisian baterai atau sistem paralel sederhana tanpa equalizer: pilih Shunt (atau under-compounded). Sumber: [S1] Chapman 2012.<br/>Kebutuhan distribusi tegangan sangat stabil jarak dekat (kapal/gedung): pilih Flat-Compounded. Sumber: [S4] IEEE Std 45.<br/>Kebutuhan kompensasi kabel feeder panjang: pilih Over-Compounded atau Booster Seri; kebutuhan las busur manual arus terbatas: pilih Kompon Diferensial. Sumber: [S6] Al-Mustaqbal 2024.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks seleksi memetakan batasan beban utama langsung ke rekomendasi arsitektur mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi profil tegangan beban (tetap, variabel, naik, atau turun curam). 2) Cek kebutuhan operasi paralel dan jarak kabel. 3) Pilih topologi yang paling sedikit membutuhkan peralatan tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kasus (1) Sistem las lapangan: Kompon Diferensial. Kasus (2) Pengisi baterai gardu terpencil 48 V: Shunt dengan relai arus balik. Kasus (3) Feeder tambang 700 m tegangan ujung tetap 250 V: Over-Compounded. Kasus (4) Sumber kalibrasi arus murni 0-300 V lab: Penguatan Terpisah. Latihan: Tentukan pilihan terbaik untuk busbar kapal kecil 110 V dengan dua unit paralel dan beban lampu jarak dekat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan mesin motor DC (dibahas pada Buku 01 dan buku selanjutnya di rumpun ini).</p>
  <h4>Keterkaitan</h4><p>Menyajikan sintesis akhir seluruh Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Memilih generator over-compounded untuk pengisian baterai yang justru menyebabkan arus melonjak makin besar saat baterai meminta daya.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Menuju Mesin Sinkron, Alternator, dan Penyearah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan posisi pengetahuan generator DC dalam peta besar kelistrikan modern sebelum beralih ke rumpun mesin AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi konsep fundamental generator DC yang tetap berlaku penuh pada alternator sinkron.</p>
  <h4>Poin bahasan</h4><p>Meskipun alternator sinkron menggantikan generator DC di pembangkitan tenaga modern karena tidak memerlukan komutator arus beban besar, konsep dasar seperti kurva OCC, saturasi, reaksi jangkar, regulasi tegangan, speed droop, dan operasi paralel tetap identik. Sumber: [S1] Chapman 2012.<br/>Peran generator DC masih bertahan sebagai sistem eksitasi lama, pengisi baterai khusus, dan perangkat pembelajaran fundamental konversi energi elektromagnetik. Sumber: [S3] IEC 60034-1:2017.<br/>Pada rumpun Mesin Sinkron dan Generator berikutnya, konsep arus searah hanya berpindah ke belitan rotor medan sementara daya utama keluar dari stator sebagai tegangan AC tiga fasa. Sumber: [S4] IEEE Std 45.<br/>Penguasaan menyeluruh terhadap seri, shunt, dan kompon memberi pondasi kuat untuk memahami AVR sinkron dan penyearah terkendali daya besar. Sumber: [S2] IEEE Std 113-1985.</p>
  <h4>Definisi &amp; notasi</h4><p>Alternator sinkron adalah generator AC yang menghasilkan arus bolak-balik di stator dengan eksitasi arus searah di rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan letak belitan jangkar dan medan (generator DC: jangkar di rotor; alternator: jangkar di stator). 2) Petakan kesamaan kurva OCC dan VR. 3) Lanjutkan studi ke rumpun Mesin Sinkron dan Generator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konsep kecepatan kritis dan kurva OCC generator DC Bab 2 langsung diterapkan kembali saat melakukan pengujian karakteristik tanpa beban (open-circuit test) alternator sinkron 50 Hz untuk mencari impedansi sinkron Z_s. Latihan: Sebutkan dua keunggulan konstruksi menempatkan jangkar tegangan tinggi pada stator (seperti alternator) dibanding pada rotor (seperti generator DC).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan impedansi sinkron X_d dan X_q (dibahas di rumpun Mesin Sinkron).</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 02 dan menjadi jembatan konseptual menuju buku selanjutnya di Bidang 04.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh teori mesin DC usang padahal prinsip magnetik, saturasi, dan paralelisasi droopnya menjadi inti teknologi pembangkitan AC modern.</p>
  </details>
</details>
