<h1>Udara yang Nyaman: Psikrometri untuk Tata Udara</h1>

<h2>Daftar Bab Buku 53</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas psikrometri terapan untuk tata udara: sifat udara lembap (rasio kelembapan, kelembapan relatif, tekanan uap parsial, titik embun, suhu bola basah, entalpi, dan volume spesifik), pembacaan diagram psikrometri ASHRAE, analisis proses HVAC (pemanasan/pendinginan sensibel, humidifikasi, dehumidifikasi, koil pendingin, pendinginan evaporatif, dan pencampuran adiabatik), garis kondisi ruang (RSHR/GSHR/ESHF), kenyamanan termal (ANSI/ASHRAE Standard 55-2023), pemulihan energi udara (ERV/HRV) dan DOAS, koreksi dataran tinggi, ruang khusus, komisioning lapangan, hingga komputasi psikrometri dengan Python. Komponen mekanis siklus refrigerasi (evaporator, kondensor, dan katup ekspansi) dibahas di Buku 52; perancangan sistem HVAC gedung (chiller, ducting, VAV, ventilasi ASHRAE 62.1, dan perhitungan beban pendinginan dinding/jendela) dibahas di Buku 54; sedangkan refrigerasi industri amonia (R-717), cold storage, dan blast freezing dibahas di Buku 55.</p>

<p><strong>Sasaran Pembaca:</strong> Mahasiswa teknik mesin, praktisi rekayasa HVAC pemula hingga menengah, konsultan tata udara, dan teknisi komisioning gedung di iklim tropis maupun dataran tinggi.</p>

<p><strong>Daftar Ringkas Bab:</strong></p>
<ol>
<li>Bab 1: Fondasi Udara Lembap dan Model Campuran Gas Ideal (5 subbab)</li>
<li>Bab 2: Tekanan Jenuh, Titik Embun, dan Suhu Bola Basah (5 subbab)</li>
<li>Bab 3: Entalpi dan Volume Spesifik Udara Lembap (5 subbab)</li>
<li>Bab 4: Membaca dan Memetakan Diagram Psikrometri (6 subbab)</li>
<li>Bab 5: Proses Pemanasan dan Pendinginan Sensibel (5 subbab)</li>
<li>Bab 6: Proses Humidifikasi dan Dehumidifikasi (5 subbab)</li>
<li>Bab 7: Pengukuran Psikrometri Lanjutan dan Kalibrasi Lapangan (5 subbab)</li>
<li>Bab 8: Pendinginan dan Dehumidifikasi pada Koil (6 subbab)</li>
<li>Bab 9: Pendinginan Evaporatif Langsung dan Tidak Langsung (5 subbab)</li>
<li>Bab 10: Pencampuran Adiabatik Dua Aliran Udara (5 subbab)</li>
<li>Bab 11: Garis Kondisi Ruang dan Penentuan Udara Suplai (5 subbab)</li>
<li>Bab 12: Kenyamanan Termal dan Standar ANSI/ASHRAE 55-2023 (5 subbab)</li>
<li>Bab 13: Pemulihan Energi Udara dan Sistem DOAS (5 subbab)</li>
<li>Bab 14: Psikrometri pada Dataran Tinggi dan Variasi Tekanan (5 subbab)</li>
<li>Bab 15: Psikrometri Terapan pada Ruang Khusus (5 subbab)</li>
<li>Bab 16: Komisioning, Audit, dan Pemecahan Masalah Psikrometri (5 subbab)</li>
<li>Bab 17: Komputasi Psikrometri dengan Python dan Spreadsheet (5 subbab)</li>
<li>Bab 18: Sintesis Proyek Desain: Pengondisian Udara Gedung Tropis (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Fondasi Udara Lembap dan Model Campuran Gas Ideal</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan definisi udara kering, uap air superpanas, dan hukum Dalton sebagai dasar seluruh perhitungan psikrometri pada buku ini.</p>
  <details>
  <summary><h3>A. Komposisi Udara Kering dan Tekanan Barometrik Standar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1A adalah penguasaan teknis tentang komposisi udara kering dan tekanan barometrik standar untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menguraikan massa molar efektif udara kering (28,966 g/mol), konstanta gas spesifik R_da, serta hubungan ketinggian terhadap tekanan atmosfer lokal P.</p>
  <h4>Poin bahasan</h4><p>Pembahasan komposisi udara kering dan tekanan barometrik standar meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Udara kering (dry air) mengandung ~78,08% N2, 20,95% O2, 0,93% Ar, dan 0,04% CO2; P adalah tekanan barometrik total (kPa); P_0 = 101,325 kPa pada permukaan laut.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan elevasi z (m) lokasi instalasi. 2) Hitung tekanan lokal P = 101,325*(1 - 2,25577e-5*z)^5,2559. 3) Tetapkan basis massa udara kering (kg_da) agar neraca tidak berubah saat uap air mengembun.</p>
  <h4>Contoh &amp; latihan</h4><p>Di Jakarta (z = 0 m), P = 101,325 kPa. Di Bandung (z = 768 m), P ~ 92,4 kPa sehingga massa jenis udara turun ~8,8%. Latihan: hitung tekanan barometrik pada elevasi z = 1.500 m. (Kunci: 84,56 kPa.)</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup campuran gas atmosfer kering hingga tekanan 150 kPa; reaksi kimia dan polutan gas berada di luar cakupan (lihat Buku 54 untuk kualitas udara/ventilasi).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat untuk Subbab 1B (hukum Dalton) dan Bab 14 (psikrometri dataran tinggi).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan P = 101,325 kPa secara membabi buta untuk proyek HVAC dataran tinggi seperti Bandung atau Lembang.</p>
  </details>
  <details>
  <summary><h3>B. Hukum Dalton dan Tekanan Parsial Uap Air</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1B adalah penguasaan teknis tentang hukum dalton dan tekanan parsial uap air untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menghubungkan tekanan total udara lembap P dengan jumlah tekanan parsial udara kering p_da dan tekanan parsial uap air p_w.</p>
  <h4>Poin bahasan</h4><p>Pembahasan hukum dalton dan tekanan parsial uap air meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>P = p_da + p_w (kPa); p_w adalah tekanan parsial uap air yang ikut menentukan titik embun dan laju penguapan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi suhu bola kering T dan kelembapan relatif RH. 2) Cari tekanan jenuh p_ws(T) pada tabel uap atau korelasi Tetens. 3) Hitung p_w = RH * p_ws dan p_da = P - p_w.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T = 24,0 degC dan RH = 50% (P = 101,325 kPa), p_ws = 2,984 kPa sehingga p_w = 1,492 kPa dan p_da = 99,833 kPa. Latihan: hitung p_da bila p_w = 3,373 kPa pada P = 101,325 kPa. (Kunci: 97,952 kPa.)</p>
  <h4>Batas Cakupan</h4><p>Asumsi gas ideal valid pada tekanan atmosfer rendah (RH <= 100%) sesuai ASHRAE Handbook Fundamentals 2021 Bab 1.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi rasio kelembapan W (Subbab 1C) dan titik embun (Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan persentase volumetrik dengan fraksi massa saat menghitung kontribusi uap air.</p>
  </details>
  <details>
  <summary><h3>C. Rasio Kelembapan (Humidity Ratio) dan Fraksi Massa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1C adalah penguasaan teknis tentang rasio kelembapan (humidity ratio) dan fraksi massa untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip mendefinisikan rasio kelembapan W (kg_w/kg_da atau g_w/kg_da) sebagai ukuran absolut kandungan air yang kekal pada proses sensibel.</p>
  <h4>Poin bahasan</h4><p>Pembahasan rasio kelembapan (humidity ratio) dan fraksi massa meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>W = m_w / m_da = 0,621945 * p_w / (P - p_w); konstanta 0,621945 berasal dari perbandingan massa molar M_w/M_da = 18,015/28,966.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusi p_w (kPa) dan P (kPa) pada rumus W. 2) Konversi ke satuan praktis g/kg_da dengan mengalikan 1.000. 3) Bandingkan W sebelum dan sesudah proses untuk menilai ada tidaknya kondensasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang kantor T = 24,0 degC, RH = 50% (p_w = 1,492 kPa, P = 101,325 kPa), diperoleh W = 9,29 g/kg_da. Udara luar 35,0 degC, RH = 60% memiliki W = 21,42 g/kg_da. Latihan: hitung W saat p_w = 1,348 kPa dan P = 101,325 kPa. (Kunci: 8,39 g/kg_da.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas higrometer atau sensor kapasitif (dibahas di Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar neraca massa air pada koil pendingin (Bab 8) dan pencampuran udara (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai RH tetap konstan saat udara dipanaskan padahal yang konstan adalah rasio kelembapan W.</p>
  </details>
  <details>
  <summary><h3>D. Kelembapan Relatif dan Derajat Kejenuhan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1D adalah penguasaan teknis tentang kelembapan relatif dan derajat kejenuhan untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip membedakan kelembapan relatif (RH atau phi) dari derajat kejenuhan (mu) serta menjelaskan batas penggunaannya pada rekayasa tata udara.</p>
  <h4>Poin bahasan</h4><p>Pembahasan kelembapan relatif dan derajat kejenuhan meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>RH = p_w / p_ws(T) * 100%; mu = W / W_s(T,P) * 100%, di mana W_s adalah rasio kelembapan jenuh pada suhu T yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan p_ws pada suhu bola kering T. 2) Hitung RH = p_w/p_ws. 3) Untuk presisi tinggi pada suhu tinggi (>50 degC), hitung mu = RH * (1 - p_ws/P)/(1 - RH*p_ws/P).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T = 35,0 degC dan RH = 60% (p_ws = 5,622 kPa, P = 101,325 kPa), diperoleh p_w = 3,373 kPa dan mu = 58,7%. Latihan: berapa RH udara dengan W = 9,29 g/kg_da jika dipanaskan hingga T = 40,0 degC (p_ws = 7,375 kPa, p_w = 1,492 kPa)? (Kunci: 20,2%.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kesetimbangan air dalam material higroskopis atau makanan (lihat Buku 55 untuk cold storage).</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 2 (titik embun) dan Bab 12 (batas kenyamanan RH ASHRAE 55).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan angka RH 60% pada 20 degC dengan RH 60% pada 35 degC dari sisi beban laten.</p>
  </details>
  <details>
  <summary><h3>E. Basis Massa Udara Kering dalam Sistem Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1E adalah penguasaan teknis tentang basis massa udara kering dalam sistem terbuka untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan mengapa seluruh laju aliran massa HVAC dinyatakan per kilogram udara kering (kg_da/s) bukan per kilogram campuran lembap.</p>
  <h4>Poin bahasan</h4><p>Pembahasan basis massa udara kering dalam sistem terbuka meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>m_da = V_dot / v, di mana V_dot adalah laju aliran volumetrik (m3/s) dan v adalah volume spesifik udara lembap (m3/kg_da).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur atau tetapkan debit volumetrik V_dot (m3/s). 2) Baca volume spesifik v pada kondisi lokal. 3) Hitung m_da = V_dot / v dan gunakan m_da yang sama di hulu dan hilir koil.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan V_dot = 2,136 m3/s pada v = 0,8544 m3/kg_da (24,0 degC, 50% RH), diperoleh m_da = 2,50 kg_da/s. Latihan: hitung m_da untuk V_dot = 1,806 m3/s pada udara luar 35,0 degC, 60% RH (v = 0,9030 m3/kg_da). (Kunci: 2,00 kg_da/s.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kerugian tekan saluran udara atau pemilihan kipas (dibahas di Buku 54).</p>
  <h4>Keterkaitan</h4><p>Mengikat seluruh perhitungan daya kalor Q = m_da * delta_h pada Bab 4 sampai Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan debit udara m3/s dengan kerapatan udara standar 1,2 kg/m3 pada kondisi suhu rendah atau tinggi tanpa koreksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Tekanan Jenuh, Titik Embun, dan Suhu Bola Basah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas parameter kunci kondensasi dan pendinginan evaporatif: tekanan uap jenuh, dew-point temperature, dan wet-bulb temperature.</p>
  <details>
  <summary><h3>A. Korelasi Tekanan Uap Jenuh (Tetens dan Hyland–Wexler)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2A adalah penguasaan teknis tentang korelasi tekanan uap jenuh (tetens dan hyland–wexler) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menyediakan persamaan analitik tekanan jenuh uap air di atas air cair (T >= 0 degC) dan es (T < 0 degC) yang kompatibel dengan lembar kerja rekayasa.</p>
  <h4>Poin bahasan</h4><p>Pembahasan korelasi tekanan uap jenuh (tetens dan hyland–wexler) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>p_ws(T) = 0,61078 * exp(17,27*T / (T + 237,3)) kPa untuk 0 <= T <= 100 degC (Tetens); ASHRAE 2021 menggunakan Hyland–Wexler untuk presisi standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan suhu dalam derajat Celsius. 2) Substitusi T ke korelasi Tetens untuk perhitungan lapangan cepat. 3) Bandingkan dengan tabel uap ASHRAE bila selisih >0,2% memengaruhi audit energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T = 32,0 degC, Tetens memberi p_ws = 4,755 kPa; pada T = 13,0 degC memberi p_ws = 1,498 kPa. Latihan: hitung p_ws pada T = 25,0 degC dengan Tetens. (Kunci: 3,168 kPa.)</p>
  <h4>Batas Cakupan</h4><p>Persamaan di atas tidak berlaku untuk permukaan es di bawah 0 degC tanpa koefisien sublimasi (21,875 dan 265,5).</p>
  <h4>Keterkaitan</h4><p>Menjadi input bagi Subbab 2B (titik embun) dan pemodelan psikrometri di Python (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu dalam Kelvin ke persamaan Tetens yang mensyaratkan derajat Celsius.</p>
  </details>
  <details>
  <summary><h3>B. Titik Embun (Dew-Point Temperature) dan Risiko Kondensasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2B adalah penguasaan teknis tentang titik embun (dew-point temperature) dan risiko kondensasi untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip mendefinisikan T_dp sebagai suhu saat udara lembap mulai mengembun jika didinginkan pada tekanan total dan W konstan.</p>
  <h4>Poin bahasan</h4><p>Pembahasan titik embun (dew-point temperature) dan risiko kondensasi meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>T_dp = 237,3 * ln(p_w / 0,61078) / (17,27 - ln(p_w / 0,61078)) dalam degC.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung p_w dari kondisi ruang atau udara luar. 2) Masukkan p_w ke invers Tetens. 3) Bandingkan suhu permukaan kaca/pipa T_surf dengan T_dp; jika T_surf < T_dp, kondensasi terjadi.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara ruang 24,0 degC, 50% RH (p_w = 1,492 kPa) memiliki T_dp = 12,9 degC. Udara luar 35,0 degC, 60% RH (p_w = 3,373 kPa) memiliki T_dp = 26,1 degC. Latihan: apakah pipa air dingin 14,0 degC akan berembun di udara luar 32,0 degC, 70% RH (T_dp = 25,8 degC)? (Kunci: ya, karena 14,0 < 25,8 degC.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan ketebalan insulasi pipa anti-kondensasi secara rinci (lihat Buku 41/42 perpindahan kalor).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada Bab 8 (coil surface temperature) dan Bab 16 (pencegahan jamur pada selubung gedung).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan suhu permukaan koil dengan titik embun udara keluar tanpa memperhitungkan bypass factor.</p>
  </details>
  <details>
  <summary><h3>C. Suhu Bola Basah Termodinamik vs Psikrometer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2C adalah penguasaan teknis tentang suhu bola basah termodinamik vs psikrometer untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip membedakan adiabatic saturation temperature (T*) dari pembacaan wet-bulb temperature (T_wb) termometer bersumbu basah dengan ventilasi udara.</p>
  <h4>Poin bahasan</h4><p>Pembahasan suhu bola basah termodinamik vs psikrometer meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>T_wb (degC) diukur pada termometer berlapis kain basah berkecepatan aliran udara >= 3,5 m/s; untuk sistem udara–uap air pada tekanan atmosfer, T_wb ~ T* (Bilangan Lewis Le ~ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan aliran udara melalui sumbu basah cukup agar konveksi mendominasi radiasi. 2) Tunggu pembacaan stabil (30–60 s). 3) Gunakan pasangan (T_db, T_wb) untuk membaca kondisi udara pada grafik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada udara luar tropis 35,0 degC dan T_dp = 26,1 degC (RH 60%), T_wb mendekati 28,2 degC. Pada ruang 24,0 degC, 50% RH, T_wb mendekati 17,1 degC. Latihan: kapan T_db = T_wb = T_dp? (Kunci: saat udara jenuh, RH = 100%.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain menara pendingin (cooling tower) yang memanfaatkan T_wb sebagai batas dingin (lihat Buku 54).</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk Bab 9 (pendinginan evaporatif) dan Bab 15 (pengukuran sling psychrometer).</p>
  <h4>Kesalahan umum</h4><p>Membaca termometer bola basah di udara diam sehingga nilai T_wb terbaca terlalu tinggi akibat radiasi sekitar.</p>
  </details>
  <details>
  <summary><h3>D. Depresi Bola Basah dan Potensi Pendinginan Evaporatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2D adalah penguasaan teknis tentang depresi bola basah dan potensi pendinginan evaporatif untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip mengukur jarak suhu (T_db - T_wb) untuk menilai seberapa efektif penguapan air menurunkan suhu bola kering udara di iklim kering vs tropis lembap.</p>
  <h4>Poin bahasan</h4><p>Pembahasan depresi bola basah dan potensi pendinginan evaporatif meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Depresi bola basah D_wb = T_db - T_wb (K atau degC); semakin besar D_wb, semakin besar potensi penurunan suhu sensibel melalui humidifikasi adiabatik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil pasangan (T_db, T_wb) lokasi pada jam puncak. 2) Hitung D_wb = T_db - T_wb. 3) Bandingkan kelayakan pendinginan evaporatif langsung (DEC) terhadap sistem kompresi uap.</p>
  <h4>Contoh &amp; latihan</h4><p>Iklim kering 40,0 degC, 20% RH (W = 9,19 g/kg_da, T_dp = 12,8 degC) memiliki D_wb jauh lebih besar daripada Jakarta 35,0 degC, 60% RH (W = 21,42 g/kg_da). Latihan: hitung selisih suhu T_db - T_dp untuk udara 40,0 degC, 20% RH. (Kunci: 27,2 K.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan laju konsumsi air make-up evaporatif industri.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada Bab 9 (direct/indirect evaporative cooling).</p>
  <h4>Kesalahan umum</h4><p>Merekomendasikan evaporative cooler ruangan terbuka di kota pesisir lembap dengan RH > 75%.</p>
  </details>
  <details>
  <summary><h3>E. Tekanan Uap di Atas Es dan Aplikasi Suhu Rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2E adalah penguasaan teknis tentang tekanan uap di atas es dan aplikasi suhu rendah untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan perbedaan tekanan jenuh di atas air cair lewat dingin (supercooled water) versus es padat di bawah 0 degC serta implikasinya bagi frost coil.</p>
  <h4>Poin bahasan</h4><p>Pembahasan tekanan uap di atas es dan aplikasi suhu rendah meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>T_fp (frost point) adalah suhu saat uap air langsung mengembun menjadi es (deposisi) pada T < 0 degC.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah suhu koil atau permukaan berada di bawah 0 degC. 2) Gunakan persamaan tekanan jenuh di atas es. 3) Rencanakan siklus defrost jika W udara masuk melebihi W_s permukaan es.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara dingin 2,0 degC, 90% RH memiliki p_w = 0,635 kPa dan W = 3,92 g/kg_da dengan T_dp = 0,5 degC; bila masuk koil bersuhu -5 degC, uap segera membentuk bunga es. Latihan: berapa perbedaan W antara 24,0 degC/50% RH (9,29 g/kg_da) dan 2,0 degC/90% RH (3,92 g/kg_da)? (Kunci: 5,37 g/kg_da.)</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail defrost amonia dan blast freezer dibahas di Buku 55.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2 sebelum masuk ke sifat entalpi dan volume spesifik (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tabel air cair untuk menghitung kondensasi pada evaporator bersuhu -10 degC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Entalpi dan Volume Spesifik Udara Lembap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus entalpi spesifik (kJ/kg_da) dan volume spesifik (m3/kg_da) yang dipakai untuk seluruh perhitungan beban daya kalor dan kapasitas kipas.</p>
  <details>
  <summary><h3>A. Komponen Entalpi Sensibel Udara Kering dan Uap Air</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3A adalah penguasaan teknis tentang komponen entalpi sensibel udara kering dan uap air untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip memisahkan kontribusi kalor sensibel udara kering c_p,da*T dari kalor laten penguapan h_fg,0*W dan kalor sensibel uap air c_p,w*T.</p>
  <h4>Poin bahasan</h4><p>Pembahasan komponen entalpi sensibel udara kering dan uap air meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>h = c_p,da*T + W*(h_fg,0 + c_p,w*T) = 1,006*T + W*(2501 + 1,86*T) dalam kJ/kg_da (basis 0 degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan T dalam degC dan W dalam kg_w/kg_da (bukan g/kg_da). 2) Hitung suku udara kering 1,006*T. 3) Tambahkan suku uap air W*(2501 + 1,86*T).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk udara ruang 24,0 degC, 50% RH (W = 0,00929 kg/kg_da), diperoleh h = 1,006*24 + 0,00929*(2501 + 1,86*24) = 47,80 kJ/kg_da. Latihan: hitung entalpi udara luar 35,0 degC, 60% RH (W = 0,02142 kg/kg_da). (Kunci: 90,18 kJ/kg_da.)</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rentang HVAC umum -10 degC hingga 60 degC; untuk udara pembakaran suhu tinggi gunakan tabel gas ideal termodinamika.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar persamaan Q_tot = m_da*(h_in - h_out) pada Bab 6–10.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan W dalam g/kg_da langsung ke rumus entalpi sehingga nilai h meleset 1.000 kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Volume Spesifik dan Kerapatan Campuran Udara Lembap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3B adalah penguasaan teknis tentang volume spesifik dan kerapatan campuran udara lembap untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan hubungan volume spesifik v (m3/kg_da) terhadap suhu, rasio kelembapan, dan tekanan barometrik lokal.</p>
  <h4>Poin bahasan</h4><p>Pembahasan volume spesifik dan kerapatan campuran udara lembap meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>v = R_da*(T + 273,15)*(1 + 1,607858*W) / P, dengan R_da = 0,287042 kJ/(kg.K); kerapatan udara lembap rho = (1 + W)/v.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Konversi T ke Kelvin (T + 273,15). 2) Masukkan W (kg/kg_da) dan P (kPa). 3) Hitung v untuk mengonversi debit CFM atau m3/s menjadi massa udara kering kg_da/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 24,0 degC, 50% RH (W = 0,00929, P = 101,325 kPa), v = 0,8544 m3/kg_da. Pada udara suplai 13,0 degC, 90% RH (W = 0,00839), v = 0,8216 m3/kg_da. Latihan: hitung v pada udara luar 32,0 degC, 70% RH (W = 0,02112, P = 101,325 kPa). (Kunci: 0,8938 m3/kg_da.)</p>
  <h4>Batas Cakupan</h4><p>Koreksi ketinggian ekstrem dan aliran terkompresi kecepatan tinggi (>Ma 0,3) berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk mengonversi debit udara pada Bab 14 (dataran tinggi) dan Buku 54 (sizing ducting).</p>
  <h4>Kesalahan umum</h4><p>Mengira udara lembap lebih berat daripada udara kering pada suhu dan tekanan yang sama (padahal massa molar uap air 18 < 29 g/mol).</p>
  </details>
  <details>
  <summary><h3>C. Faktor Kalor Sensibel (SHR) dan Kemiringan Proses</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3C adalah penguasaan teknis tentang faktor kalor sensibel (shr) dan kemiringan proses untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menurunkan definisi Sensible Heat Ratio (SHR) serta menghubungkannya dengan kemiringan garis proses di diagram psikrometri.</p>
  <h4>Poin bahasan</h4><p>Pembahasan faktor kalor sensibel (shr) dan kemiringan proses meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>SHR = Q_sen / Q_tot = Q_sen / (Q_sen + Q_lat) = (c_p,m * delta_T) / delta_h.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung beban sensibel Q_sen = m_da*1,006*delta_T. 2) Hitung beban total Q_tot = m_da*delta_h. 3) Bagi Q_sen/Q_tot untuk memperoleh SHR dan cek rentang tipikal gedung tropis (0,65–0,80).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah koil mendinginkan 2,5 kg_da/s dari kondisi campuran (27,35 degC, h = 60,52 kJ/kg_da) ke suplai (13,0 degC, h = 34,25 kJ/kg_da): Q_tot = 65,66 kW, Q_sen = 36,09 kW, Q_lat = 29,57 kW, SHR = 0,550. Latihan: bila Q_sen = 42 kW dan Q_lat = 18 kW, berapa SHR? (Kunci: 0,700.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas estimasi beban puncak dinding/kaca/penghuni (lihat Buku 54 untuk perhitungan cooling load).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada Bab 8 (coil line) dan Bab 11 (penentuan titik suplai udara).</p>
  <h4>Kesalahan umum</h4><p>Menghitung kapasitas AC hanya dari beban sensibel tanpa mempertimbangkan porsi laten besar pada iklim tropis lembap.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitas Kalor Udara Lembap (c_p,m) dan Pendekatan 1,21 kJ/(m3.K)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3D adalah penguasaan teknis tentang kapasitas kalor udara lembap (c_p,m) dan pendekatan 1,21 kj/(m3.k) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menurunkan nilai c_p,m = 1,006 + 1,86*W dan menjelaskan asal rumus praktis Q_sen = 1,21 * V_dot * delta_T (kW dengan V_dot m3/s).</p>
  <h4>Poin bahasan</h4><p>Pembahasan kapasitas kalor udara lembap (c_p,m) dan pendekatan 1,21 kj/(m3.k) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>c_p,m ~ 1,02 kJ/(kg_da.K) untuk udara ruang tipikal; pada kondisi standar (v ~ 0,84 m3/kg_da), rho*c_p ~ 1,21 kJ/(m3.K).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung c_p,m aktual dari W. 2) Untuk estimasi cepat di permukaan laut, gunakan Q_sen = 1,21 * V_dot * delta_T (kW). 3) Koreksi faktor 1,21 dengan perbandingan P/101,325 di dataran tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V_dot = 2,0 m3/s dan delta_T = 10 K di Jakarta, Q_sen = 1,21 * 2,0 * 10 = 24,2 kW. Latihan: hitung Q_sen untuk 3,0 m3/s dengan delta_T = 8 K menggunakan faktor standar 1,21. (Kunci: 29,04 kW.)</p>
  <h4>Batas Cakupan</h4><p>Faktor 1,21 hanya berlaku untuk suhu sekitar 20–25 degC dan P = 101,325 kPa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori psikrometri Buku 53 dengan perhitungan debit udara ruangan di Buku 54.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai konstanta 1,21 pada ruang dingin -20 degC (di mana kerapatan jauh lebih tinggi) atau di ketinggian 1.500 m.</p>
  </details>
  <details>
  <summary><h3>E. Entalpi Air Cair dan Kondensat dalam Neraca Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3E adalah penguasaan teknis tentang entalpi air cair dan kondensat dalam neraca energi untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip memasukkan suku energi kecil h_w = c_p,liq * T_cond yang dibawa keluar oleh aliran air kondensat dari koil pendingin.</p>
  <h4>Poin bahasan</h4><p>Pembahasan entalpi air cair dan kondensat dalam neraca energi meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Q_coil = m_da*(h_1 - h_2) - m_cond*h_f(T_cond), di mana m_cond = m_da*(W_1 - W_2) dan h_f ~ 4,186*T_cond kJ/kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung laju kondensat m_cond (kg/s). 2) Tentukan entalpi air cair h_f pada suhu keluar koil. 3) Evaluasi apakah suku m_cond*h_f signifikan (<1% pada HVAC biasa).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada koil m_da = 2,5 kg_da/s dengan m_cond = 40,92 kg/h (0,01137 kg/s) dan T_cond = 13 degC (h_f = 54,4 kJ/kg), energi terbawa kondensat hanya 0,62 kW (~0,94% dari Q_tot 65,66 kW). Latihan: hitung energi kondensat jika m_cond = 0,02 kg/s pada T_cond = 10 degC (h_f = 41,9 kJ/kg). (Kunci: 0,84 kW.)</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk aliran air cair jenuh; energi pompa kondensat dibahas di desain instalasi plumbing/HVAC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi neraca massa–energi penuh pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan drainase kondensat fisik meskipun suku energinya kecil; air 40,9 L/jam tetap butuh pipa drain yang memadai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Membaca dan Memetakan Diagram Psikrometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih navigasi cepat dan akurat pada psychrometric chart standar ASHRAE (101,325 kPa) melalui tujuh garis properti utamanya.</p>
  <details>
  <summary><h3>A. Geometri Dasar Diagram Mollier vs ASHRAE</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4A adalah penguasaan teknis tentang geometri dasar diagram mollier vs ashrae untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip membandingkan orientasi sumbu diagram ASHRAE (T_db horizontal, W vertikal) terhadap diagram Mollier h–x Eropa.</p>
  <h4>Poin bahasan</h4><p>Pembahasan geometri dasar diagram mollier vs ashrae meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram ASHRAE menggunakan sumbu absis T_db (degC) dan ordinat W (g/kg_da), dibatasi kurva kejenuhan RH = 100% di sisi kiri atas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan tekanan referensi diagram tercetak (umumnya 101,325 kPa). 2) Identifikasi rentang suhu (normal: 0–50 degC). 3) Tandai batas atas W (umumnya 30 g/kg_da).</p>
  <h4>Contoh &amp; latihan</h4><p>Titik ruang 24,0 degC, 50% RH terletak di tengah diagram pada koordinat (24,0 degC; 9,29 g/kg_da). Latihan: sebutkan dua properti independen minimum selain P untuk mengunci satu titik pada diagram. (Kunci: pasangan seperti T_db–RH, T_db–T_wb, T_db–T_dp, atau T_db–W.)</p>
  <h4>Batas Cakupan</h4><p>Diagram suhu rendah (<0 degC) dan suhu tinggi (>50 degC) hanya dirujuk sekilas.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan visual seluruh proses Bab 5 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membaca diagram ASHRAE permukaan laut untuk analisis ruang di ketinggian 1.000 m tanpa koreksi.</p>
  </details>
  <details>
  <summary><h3>B. Garis Suhu Bola Kering, Bola Basah, dan Titik Embun</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4B adalah penguasaan teknis tentang garis suhu bola kering, bola basah, dan titik embun untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip melatih pembacaan tiga garis suhu utama yang saling berpotongan di sepanjang kurva kejenuhan RH = 100%.</p>
  <h4>Poin bahasan</h4><p>Pembahasan garis suhu bola kering, bola basah, dan titik embun meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Garis T_db hampir vertikal; garis T_dp horizontal (sejajar W konstan); garis T_wb miring turun dari kiri atas ke kanan bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Plot titik dari dua variabel yang diketahui. 2) Tarik garis lurus ke bawah untuk T_db, ke kiri untuk T_dp/W, dan sepanjang garis miring ke kurva jenuh untuk T_wb.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari titik (24,0 degC; 50% RH), tarik horizontal ke kiri memotong kurva jenuh tepat di T_dp = 12,9 degC, dan tarik miring mengikuti garis T_wb ke 17,1 degC. Latihan: ke arah mana garis T_dp harus ditarik pada diagram ASHRAE? (Kunci: horizontal ke kiri menuju kurva jenuh.)</p>
  <h4>Batas Cakupan</h4><p>Fokus pada grafik tekanan atmosfer standar ASHRAE 2021.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pemahaman praktis dari definisi analitik Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara garis entalpi konstan dan garis suhu bola basah konstan saat membaca pada daerah RH rendah.</p>
  </details>
  <details>
  <summary><h3>C. Garis Kelembapan Relatif dan Kurva Kejenuhan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4C adalah penguasaan teknis tentang garis kelembapan relatif dan kurva kejenuhan untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan bentuk eksponensial garis RH 10%–100% yang mencerminkan kenaikan tajam p_ws(T).</p>
  <h4>Poin bahasan</h4><p>Pembahasan garis kelembapan relatif dan kurva kejenuhan meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva kejenuhan (RH = 100%) adalah batas kiri atas wilayah udara tak jenuh; area di sebelah kiri kurva merupakan daerah kabut (fog).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Baca nilai RH dari kurva melengkung terdekat. 2) Lakukan interpolasi linier bila titik berada di antara kurva 50% dan 60%. 3) Tandai zona kabut bila campuran dua titik melintasi kurva jenuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada W konstan 9,29 g/kg_da, menurunkan suhu dari 24,0 degC (50% RH) ke 12,9 degC menggeser titik ke kiri hingga menyentuh kurva 100% RH. Latihan: jika W = 8,39 g/kg_da dan T = 21,0 degC (p_ws = 2,486 kPa), berapa RH? (Kunci: 54,2%.)</p>
  <h4>Batas Cakupan</h4><p>Area kabut hanya dibahas secara konseptual (pembentukan uap tampak/condensate mist).</p>
  <h4>Keterkaitan</h4><p>Digunakan pada Bab 10 (pencampuran udara yang berisiko menimbulkan kabut).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan jarak vertikal antar kurva RH adalah sama pada semua suhu.</p>
  </details>
  <details>
  <summary><h3>D. Garis Entalpi Konstan dan Koreksi Deviasi Entalpi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4D adalah penguasaan teknis tentang garis entalpi konstan dan koreksi deviasi entalpi untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan cara membaca skala entalpi miring di luar kurva jenuh beserta kurva koreksi deviasi entalpi (delta_h) pada RH < 100%.</p>
  <h4>Poin bahasan</h4><p>Pembahasan garis entalpi konstan dan koreksi deviasi entalpi meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>h_aktual = h_jenuh(T_wb) + delta_h_deviasi (kJ/kg_da); pada suhu HVAC normal, delta_h biasanya antara -0,1 hingga -0,8 kJ/kg_da.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan penggaris lurus sejajar garis indeks entalpi menuju skala luar. 2) Baca h pada skala jenuh. 3) Tambahkan koreksi deviasi entalpi bila presisi tinggi dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada udara panas kering 40,0 degC, 20% RH (W = 9,19 g/kg_da), koreksi deviasi entalpi bersifat negatif kecil terhadap garis T_wb konstan. Latihan: mengapa garis h konstan dan T_wb konstan tidak persis berimpit? (Kunci: karena adanya kontribusi entalpi air cair jenuh pada suhu T_wb yang berbeda dari entalpi uap.)</p>
  <h4>Batas Cakupan</h4><p>Untuk sebagian besar estimasi tata udara gedung, nilai h dihitung langsung via rumus Bab 3.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan ketepatan pembacaan beban total pada koil pendingin (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi deviasi entalpi pada audit laboratorium berpresisi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Garis Volume Spesifik Konstan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4E adalah penguasaan teknis tentang garis volume spesifik konstan untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menggunakan garis v miring curam (0,80–0,95 m3/kg_da) untuk menentukan kebutuhan kapasitas volumetrik kipas dan koil.</p>
  <h4>Poin bahasan</h4><p>Pembahasan garis volume spesifik konstan meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Garis v miring lebih curam daripada garis T_wb/h dengan interval umum 0,01 atau 0,02 m3/kg_da.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Temukan dua garis v yang mengapit titik kondisi udara. 2) Lakukan interpolasi jarak tegak lurus. 3) Gunakan v untuk menghitung V_dot = m_da * v.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara suplai dingin 13,0 degC, 90% RH berada di dekat garis v = 0,8216 m3/kg_da; udara luar 35,0 degC, 60% RH berada dekat v = 0,9030 m3/kg_da. Latihan: berapa debit volumetrik (m3/s) untuk m_da = 2,5 kg_da/s pada udara suplai 13,0 degC, 90% RH? (Kunci: 2,054 m3/s.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup hukum afinitas kipas (lihat Buku 54).</p>
  <h4>Keterkaitan</h4><p>Menutup pembacaan semua tujuh garis properti utama diagram psikrometri.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan garis volume spesifik (miring curam) dengan garis bola kering (vertikal).</p>
  </details>
  <details>
  <summary><h3>F. Protraktor Faktor Kalor Sensibel (SHR) dan Garis Referensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4F adalah penguasaan teknis tentang protraktor faktor kalor sensibel (shr) dan garis referensi untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip melatih penggunaan busur derajat SHR di tepi diagram psikrometri dengan titik referensi (umumnya 24 degC, 50% RH atau 26 degC, 50% RH).</p>
  <h4>Poin bahasan</h4><p>Pembahasan protraktor faktor kalor sensibel (shr) dan garis referensi meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Garis referensi SHR memetakan sudut kemiringan proses delta_h/delta_T terhadap titik acuan diagram.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hubungkan titik pusat busur (reference point) ke nilai SHR di skala busur. 2) Geser garis sejajar itu melewati titik kondisi ruang. 3) Perpotongannya dengan kurva ~90% RH menentukan kondisi suplai.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan SHR = 0,70 dan kondisi ruang 24,0 degC, 50% RH, geser garis sejajar dari busur SHR = 0,70 melewati (24 degC; 50%) ke kiri bawah. Latihan: ke arah mana kemiringan garis bergeser bila beban laten ruangan bertambah (SHR turun)? (Kunci: garis menjadi lebih curam.)</p>
  <h4>Batas Cakupan</h4><p>Beberapa diagram memakai titik referensi 25 degC/50% atau 26 degC/50%; selalu cek cetakan grafik.</p>
  <h4>Keterkaitan</h4><p>Diterapkan secara penuh pada desain garis kondisi ruang (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menarik garis langsung dari titik busur ke titik ruang tanpa memindahkannya sejajar melalui titik pusat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Proses Pemanasan dan Pendinginan Sensibel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis proses dasar HVAC pada rasio kelembapan W konstan (garis horizontal pada diagram psikrometri).</p>
  <details>
  <summary><h3>A. Pemanasan Sensibel (Sensible Heating) pada W Konstan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5A adalah penguasaan teknis tentang pemanasan sensibel (sensible heating) pada w konstan untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menghitung daya pemanas Q_sh dan perubahan kelembapan relatif saat udara dipanaskan melewati koil listrik atau air panas.</p>
  <h4>Poin bahasan</h4><p>Pembahasan pemanasan sensibel (sensible heating) pada w konstan meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>W_2 = W_1; Q_sh = m_da*(h_2 - h_1) = m_da*c_p,m*(T_2 - T_1) dalam kW.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan kondisi masuk (T_1, RH_1) dan suhu keluar T_2. 2) Tarik garis horizontal ke kanan hingga T_2. 3) Hitung h_2 atau pakai c_p,m untuk memperoleh Q_sh dan RH_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemanasan ulang (reheat) 1,5 kg_da/s udara dari 13,0 degC, 90% RH (W = 8,39 g/kg_da, h = 34,25 kJ/kg_da) ke 21,0 degC menghasilkan h_2 = 42,43 kJ/kg_da, Q_reheat = 12,26 kW, dan RH turun dari 90% ke 54,2%. Latihan: hitung Q_sh untuk m_da = 2,0 kg_da/s dari 13,0 degC ke 21,0 degC. (Kunci: 16,35 kW.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain perpindahan kalor sirip koil (fin efficiency dibahas di Buku 41/52).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengendalian reheat untuk menjaga RH ruang tetap rendah (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemanasan udara mengurangi kandungan air absolut (padahal hanya RH yang turun).</p>
  </details>
  <details>
  <summary><h3>B. Pendinginan Sensibel (Sensible Cooling) di Atas Titik Embun</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5B adalah penguasaan teknis tentang pendinginan sensibel (sensible cooling) di atas titik embun untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menganalisis pendinginan tanpa kondensasi selama suhu permukaan koil tetap berada di atas T_dp udara masuk.</p>
  <h4>Poin bahasan</h4><p>Pembahasan pendinginan sensibel (sensible cooling) di atas titik embun meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat: T_surf > T_dp,1; W_2 = W_1; Q_sc = m_da*(h_1 - h_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung T_dp udara masuk. 2) Pastikan suhu permukaan koil T_surf >= T_dp,1 + 1 K untuk margin aman. 3) Tarik garis horizontal ke kiri dari T_1 ke T_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara 40,0 degC, 20% RH (T_dp = 12,8 degC) didinginkan ke 25,0 degC tetap tanpa kondensasi karena 25,0 > 12,8 degC; RH naik dari 20% ke 46,6%. Latihan: pada suhu berapakah kondensasi mulai terjadi jika udara 40,0 degC, 20% RH terus didinginkan? (Kunci: 12,8 degC.)</p>
  <h4>Batas Cakupan</h4><p>Pendinginan di bawah titik embun masuk ke Bab 8 (cooling &amp; dehumidification).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung sebelum masuk ke koil dehumidifikasi aktif.</p>
  <h4>Kesalahan umum</h4><p>Merancang koil chilled beam kering dengan suhu air pasok di bawah titik embun ruang sehingga terjadi tetesan air plafon.</p>
  </details>
  <details>
  <summary><h3>C. Pemanasan Ulang (Reheat) untuk Kontrol Kelembapan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5C adalah penguasaan teknis tentang pemanasan ulang (reheat) untuk kontrol kelembapan untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan fungsi reheat pada ruang berbeban laten tinggi (ruang operasi, museum, hotel tropis) serta penalti energi yang menyertainya.</p>
  <h4>Poin bahasan</h4><p>Pembahasan pemanasan ulang (reheat) untuk kontrol kelembapan meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Penalti reheat = Q_cooling_over + Q_reheat; energi dapat ditekan dengan memanfaatkan panas buang kondensor (heat recovery).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Dinginkan udara ke titik embun suplai yang cukup rendah untuk menarik uap air. 2) Panaskan ulang secara sensibel ke suhu suplai nyaman. 3) Hitung konsumsi energi gabungan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 1,5 kg_da/s didinginkan berlebih ke 13,0 degC/90% RH lalu di-reheat ke 21,0 degC (Q_reheat = 12,26 kW), total daya pendinginan ekstra di koil juga meningkat ~12,3 kW. Latihan: sebutkan satu cara menekan energi reheat di gedung tropis. (Kunci: gunakan desiccant wheel atau kondensor reheat/heat recovery.)</p>
  <h4>Batas Cakupan</h4><p>Regulasi energi bangunan (misalnya larangan reheat listrik langsung tanpa heat recovery) dibahas di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5 dengan sistem tata udara ruang khusus (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menyalakan pemanas listrik terus-menerus pada sistem VAV saat beban ruang sebenarnya hanya butuh penurunan debit udara.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan Kerapatan dan Pengaruhnya pada Pengendalian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5D adalah penguasaan teknis tentang perubahan kerapatan dan pengaruhnya pada pengendalian untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menghitung perubahan debit volumetrik saat udara dipanaskan atau didinginkan pada tekanan konstan.</p>
  <h4>Poin bahasan</h4><p>Pembahasan perubahan kerapatan dan pengaruhnya pada pengendalian meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>V_dot,2 / V_dot,1 = v_2 / v_1 ~ (T_2 + 273,15) / (T_1 + 273,15).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan m_da konstan. 2) Hitung v_1 dan v_2. 3) Kalikan m_da*v untuk membandingkan kecepatan udara hulu dan hilir koil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemanasan 1,5 kg_da/s dari 13,0 degC (v = 0,8216 m3/kg_da) ke 21,0 degC (v = 0,8446 m3/kg_da) menaikkan debit dari 1,232 menjadi 1,267 m3/s (+2,8%). Latihan: berapa persentase perubahan volume jika T naik dari 20 degC (293,15 K) ke 40 degC (313,15 K) pada tekanan dan W konstan? (Kunci: +6,8%.)</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan penurunan tekanan lokal melintasi koil (<300 Pa).</p>
  <h4>Keterkaitan</h4><p>Penting untuk akurasi penempatan sensor aliran udara di sisi dingin vs sisi panas.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan pengukur laju massa berbasis volumetrik tanpa kompensasi suhu.</p>
  </details>
  <details>
  <summary><h3>E. Keseimbangan Beban Sensibel Ruang Tanpa Sumber Uap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5E adalah penguasaan teknis tentang keseimbangan beban sensibel ruang tanpa sumber uap untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menerapkan model sensibel murni untuk ruang server data center atau gudang kering dengan hampir tanpa penghuni.</p>
  <h4>Poin bahasan</h4><p>Pembahasan keseimbangan beban sensibel ruang tanpa sumber uap meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>m_da = Q_sen,room / (1,006 * (T_room - T_supply)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan laju infiltrasi dan sumber laten mendekati nol. 2) Tetapkan delta_T suplai (umumnya 10–12 K pada ruang server). 3) Hitung laju aliran massa m_da.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang server dengan Q_sen = 50 kW, T_room = 24 degC, T_supply = 14 degC memerlukan m_da = 50 / (1,006*10) = 4,97 kg_da/s (~4,1 m3/s). Latihan: hitung m_da untuk Q_sen = 30 kW dengan delta_T = 12 K. (Kunci: 2,49 kg_da/s.)</p>
  <h4>Batas Cakupan</h4><p>Sistem CRAH/CRAC khusus dan kontainmen lorong panas/dingin berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Peralihan menuju proses campuran sensibel–laten (Bab 6–8).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan AC kenyamanan biasa (SHR 0,70) di ruang server (SHR 0,98) sehingga energi terbuang untuk kondensasi tak perlu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Proses Humidifikasi dan Dehumidifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas proses perubahan rasio kelembapan W melalui injeksi uap, penyemprotan air, maupun penyerapan desikan.</p>
  <details>
  <summary><h3>A. Humidifikasi dengan Uap Air (Steam Humidification)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6A adalah penguasaan teknis tentang humidifikasi dengan uap air (steam humidification) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menganalisis penambahan uap air bertekanan atau uap boiler ke aliran udara yang menghasilkan garis proses hampir vertikal ke atas.</p>
  <h4>Poin bahasan</h4><p>Pembahasan humidifikasi dengan uap air (steam humidification) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>m_da*(W_2 - W_1) = m_s; m_da*(h_2 - h_1) = m_s*h_s; kenaikan T_db umumnya sangat kecil (<0,5 K).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan kebutuhan tambahan kelembapan m_s = m_da*(W_2 - W_1). 2) Tentukan entalpi uap h_s (~2.676 kJ/kg untuk uap jenuh 100 degC). 3) Hitung h_2 dan T_2 baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan m_s = 0,01 kg/s uap jenuh (2.676 kJ/kg) ke 2,0 kg_da/s udara (W_1 = 4,0 g/kg_da, T_1 = 20 degC) menaikkan W menjadi 9,0 g/kg_da dengan kenaikan suhu sangat kecil. Latihan: hitung laju uap (kg/h) untuk menaikkan W sebesar 4 g/kg_da pada 1,0 kg_da/s udara. (Kunci: 14,4 kg/h.)</p>
  <h4>Batas Cakupan</h4><p>Kualitas air umpan boiler humidifier dan risiko korosi pipa dibahas di buku utilitas uap (Buku 36).</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan humidifikasi adiabatik air cair (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jarak penyerapan (absorption distance) sehingga uap mengembun di siku saluran udara dan memicu jamur.</p>
  </details>
  <details>
  <summary><h3>B. Humidifikasi dengan Semprotan Air Panas vs Dingin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6B adalah penguasaan teknis tentang humidifikasi dengan semprotan air panas vs dingin untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip membedakan arah garis proses pada diagram psikrometri berdasarkan entalpi air semprot h_w yang diinjeksikan.</p>
  <h4>Poin bahasan</h4><p>Pembahasan humidifikasi dengan semprotan air panas vs dingin meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan proses: delta_h / delta_W = h_w (kJ/kg_w).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan suhu dan entalpi air semprot (h_w = 4,186*T_w). 2) Tarik garis dari kondisi masuk mengikuti kemiringan busur h_w. 3) Verifikasi posisi titik keluar tidak melampaui kurva jenuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Air dingin 10 degC (h_w = 41,9 kJ/kg) mengarahkan proses miring ke kiri atas (mendekati garis T_wb), sedangkan uap 100 degC (2.676 kJ/kg) mengarah hampir lurus ke atas. Latihan: jika T_w = 25 degC, berapa kemiringan proses delta_h/delta_W? (Kunci: ~104,7 kJ/kg_w.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup atomisasi ultrasonik atau desain nosel bertekanan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara umum keluarga proses injeksi massa air.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua proses humidifikasi menaikkan RH tanpa menurunkan suhu bola kering.</p>
  </details>
  <details>
  <summary><h3>C. Dehumidifikasi Kimia dengan Desikan Padat (Silica Gel/Zeolit)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6C adalah penguasaan teknis tentang dehumidifikasi kimia dengan desikan padat (silica gel/zeolit) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan penyerapan uap air secara adsorpsi eksotermik yang bergerak sepanjang garis mendekati entalpi konstan ke kanan bawah.</p>
  <h4>Poin bahasan</h4><p>Pembahasan dehumidifikasi kimia dengan desikan padat (silica gel/zeolit) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Saat uap air diserap desikan, kalor adsorpsi dilepaskan ke udara sehingga T_db naik tajam sementara W turun.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek kebutuhan T_dp sangat rendah (<-10 degC) yang tak terjangkau koil air dingin. 2) Alirkan udara proses melalui rotor desikan. 3) Hitung kenaikan suhu sensibel dan beban regenerasi rotor.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara tropis 30 degC, W = 20 g/kg_da masuk rotor desikan dapat keluar pada ~48 degC dan W = 10 g/kg_da, lalu didinginkan sensibel oleh koil. Latihan: mengapa koil pendingin konvensional sulit mencapai T_dp = -15 degC? (Kunci: karena uap akan membeku menjadi es di permukaan koil pada suhu < 0 degC.)</p>
  <h4>Batas Cakupan</h4><p>Kinetika adsorpsi isoterm detail berada di rumpun teknik kimia/perpindahan massa.</p>
  <h4>Keterkaitan</h4><p>Alternatif kunci untuk ruang farmasi, litium baterai, dan museum tropis (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Memasang dehumidifier desikan tanpa pendingin lanjutan (post-cooler) di ruang kerja sehingga ruangan menjadi sangat panas.</p>
  </details>
  <details>
  <summary><h3>D. Dehumidifier Kondensasi Portabel (DX Kecil)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6D adalah penguasaan teknis tentang dehumidifier kondensasi portabel (dx kecil) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menganalisis siklus udara melewati evaporator (pendinginan + kondensasi) lalu kondensor (pemanasan ulang sensibel) di dalam satu unit.</p>
  <h4>Poin bahasan</h4><p>Pembahasan dehumidifier kondensasi portabel (dx kecil) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh daya listrik kompresor W_comp ditambahkan sebagai kalor sensibel bersih ke udara ruangan: delta_h = W_comp / m_da > 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Plot proses dingin-dehumidifikasi melalui evaporator. 2) Lanjutkan horizontal ke kanan melewati kondensor. 3) Hitung suhu keluar yang selalu lebih tinggi dari suhu masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit 20 L/hari (~0,00023 kg/s kondensat) dengan daya 350 W membuang kalor laten kondensasi ~0,58 kW ditambah daya kompresor 0,35 kW = ~0,93 kW kalor sensibel ke ruang. Latihan: apakah dehumidifier portabel mendinginkan ruangan tertutup? (Kunci: tidak, justru memanaskan ruangan.)</p>
  <h4>Batas Cakupan</h4><p>Perhitungan siklus refrigerasi internal kompresor/kapiler ada di Buku 51–52.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan fenomena praktis sehari-hari menggunakan garis diagram psikrometri.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan dehumidifier portabel sambil berharap suhu ruangan ikut turun.</p>
  </details>
  <details>
  <summary><h3>E. Kontrol Kelembapan dan Risiko Mikrobiologis (ASHRAE)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6E adalah penguasaan teknis tentang kontrol kelembapan dan risiko mikrobiologis (ashrae) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menetapkan rentang kelembapan relatif aman 30%–60% RH untuk menekan pertumbuhan jamur, tungau debu, serta listrik statis.</p>
  <h4>Poin bahasan</h4><p>Pembahasan kontrol kelembapan dan risiko mikrobiologis (ashrae) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>RH > 60% jangka panjang pada permukaan dingin memicu spora jamur; RH < 30% memicu iritasi saluran napas dan muatan elektrostatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Audit area rawan kondensasi (siku ducting, di belakang lemari dinding luar). 2) Pastikan T_surf selalu > T_dp + 2 K. 3) Jaga titik setel RH di rentang 45%–55%.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang arsip dijaga 22 degC, 45% RH (T_dp = 9,5 degC). Jika suhu ruang naik ke 26 degC tanpa pengaturan W, RH turun ke 35%. Latihan: pada suhu permukaan dinding 16 degC, apakah udara 24 degC/65% RH (T_dp ~ 17,0 degC) berisiko berembun? (Kunci: ya, karena 16 < 17,0 degC.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup mikrobiologi medis atau standar cleanroom ISO 14644 kelas 1–5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 dengan Bab 12 (kenyamanan termal ASHRAE 55).</p>
  <h4>Kesalahan umum</h4><p>Mematikan AC sepenuhnya di malam hari pada gedung pesisir lembap sehingga RH dalam ruang melonjak >80%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pengukuran Psikrometri Lanjutan dan Kalibrasi Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini diletakkan sebelum aplikasi koil agar pembaca memahami kualitas data udara lapangan serta ketidakpastian sensor.</p>
  <details>
  <summary><h3>A. Psikrometer Ayun (Sling) dan Aspirasi Assmann</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7A adalah penguasaan teknis tentang psikrometer ayun (sling) dan aspirasi assmann untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menguraikan prosedur pengukuran lapangan (T_db, T_wb) dengan akurasi ±0,2 K hingga ±0,5 K memakai termometer basah–kering.</p>
  <h4>Poin bahasan</h4><p>Pembahasan psikrometer ayun (sling) dan aspirasi assmann meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan aliran udara minimum melewati kain basah: 3,5–5,0 m/s; gunakan air suling (distilled water) agar tidak meninggalkan kerak mineral.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Basahi sumbu katun dengan air suling. 2) Putar sling psychrometer 20–30 detik di area bebas sinar matahari langsung. 3) Baca T_wb terlebih dahulu sebelum T_db karena nilainya cepat naik saat putaran berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T_db = 28,0 degC dan T_wb = 22,0 degC, maka depresi bola basah adalah 6,0 K. Latihan: mengapa harus membaca T_wb lebih dulu daripada T_db? (Kunci: karena tanpa aliran udara, pembacaan T_wb segera naik mendekati T_db.)</p>
  <h4>Batas Cakupan</h4><p>Alat elektronik presisi tinggi dan logger IoT dibahas lebih lanjut di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Memberikan data input terpercaya bagi proses koil (Bab 8) dan uji komisioning (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memakai air keran berkapur pada sumbu kain basah sehingga kapilaritas terhambat dan pembacaan T_wb bias tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Kelembapan Kapasitif dan Drift Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7B adalah penguasaan teknis tentang sensor kelembapan kapasitif dan drift kalibrasi untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan prinsip kerja polimer higroskopis dielektrik serta sumber kesalahan drift akibat kontaminasi debu, VOC, dan kondensasi.</p>
  <h4>Poin bahasan</h4><p>Pembahasan sensor kelembapan kapasitif dan drift kalibrasi meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi komersial tipikal: ±2% hingga ±3% RH pada rentang 20%–80% RH; drift tahunan ±0,5%–1% RH.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pasang sensor jauh dari diffuser suplai langsung dan sumber panas. 2) Jadwalkan kalibrasi tahunan dengan larutan garam jenuh (NaCl 75,3% RH, MgCl2 32,8% RH pada 25 degC). 3) Catat koreksi offset di DDC.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan +3% RH pada 24 degC (p_ws = 2,984 kPa) menggeser pembacaan p_w sebesar ~0,09 kPa (W ~0,55 g/kg_da, h ~1,4 kJ/kg_da). Latihan: hitung selisih entalpi jika T_db bias +1,0 K pada W konstan 9,29 g/kg_da. (Kunci: ~1,02 kJ/kg_da.)</p>
  <h4>Batas Cakupan</h4><p>Desain rangkaian ADC dan elektronik pengkondisi sinyal ada di bidang Kelistrikan (04).</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur verifikasi komisioning pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor RH ruang di belakang layar monitor komputer yang mengeluarkan panas lokal.</p>
  </details>
  <details>
  <summary><h3>C. Higrometer Cermin Dingin (Chilled-Mirror) sebagai Standar Acuan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7C adalah penguasaan teknis tentang higrometer cermin dingin (chilled-mirror) sebagai standar acuan untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan prinsip deteksi optik titik embun langsung pada cermin logam yang didinginkan elemen Peltier.</p>
  <h4>Poin bahasan</h4><p>Pembahasan higrometer cermin dingin (chilled-mirror) sebagai standar acuan meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi acuan laboratorium: ±0,1 hingga ±0,2 K pada T_dp.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Alirkan sampel udara melalui ruang cermin. 2) Turunkan suhu cermin hingga pantulan optik turun akibat embun tipis. 3) Stabilkan suhu cermin sebagai pembacaan T_dp sejati.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kalibrasi ruang standar 24,0 degC dan T_dp = 12,9 degC, deviasi 0,2 K pada T_dp setara deviasi RH ~0,6%. Latihan: apa keunggulan utama chilled-mirror dibanding sensor kapasitif? (Kunci: mengukur fenomena fisik kondensasi langsung tanpa drift polimer.)</p>
  <h4>Batas Cakupan</h4><p>Hanya dipakai sebagai standar kalibrasi laboratorium, bukan sensor ruang masal.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penelusuran metrologi bagi sensor HVAC.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan debu minyak menumpuk di permukaan cermin sehingga sistem optik salah mendeteksi kotoran sebagai embun.</p>
  </details>
  <details>
  <summary><h3>D. Perambatan Ketidakpastian pada Pengukuran Beban Koil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7D adalah penguasaan teknis tentang perambatan ketidakpastian pada pengukuran beban koil untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menerapkan metode Root-Sum-Square (RSS) untuk mengestimasi ketidakpastian Q_tot = m_da*(h_1 - h_2).</p>
  <h4>Poin bahasan</h4><p>Pembahasan perambatan ketidakpastian pada pengukuran beban koil meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>u_Q / Q = sqrt( (u_m / m)^2 + (u_dh / delta_h)^2 ).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan ketidakpastian laju aliran u_m dan beda entalpi u_dh. 2) Hitung kontribusi relatif masing-masing. 3) Gabungkan secara kuadratik untuk mendapatkan toleransi audit kinerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika u_m/m = 5% dan u_dh/delta_h = 4%, maka u_Q/Q = sqrt(0,05^2 + 0,04^2) = 6,4%. Latihan: berapa ketidakpastian total jika u_m/m = 6% dan u_dh/delta_h = 8%? (Kunci: 10,0%.)</p>
  <h4>Batas Cakupan</h4><p>Pengukuran debit udara pitot traverse dibahas lebih lengkap di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menjamin keputusan audit energi koil memiliki margin kesalahan yang realistis.</p>
  <h4>Kesalahan umum</h4><p>Menjanjikan klaim penghematan energi 2% menggunakan instrumen dengan ketidakpastian pengukuran 8%.</p>
  </details>
  <details>
  <summary><h3>E. Penempatan Titik Pengukuran dan Stratifikasi Udara</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7E adalah penguasaan teknis tentang penempatan titik pengukuran dan stratifikasi udara untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menganalisis kesalahan representasi akibat stratifikasi vertikal, aliran balik tidak merata, serta kebocoran saluran.</p>
  <h4>Poin bahasan</h4><p>Pembahasan penempatan titik pengukuran dan stratifikasi udara meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Traverse multi-titik diperlukan bila luas penampang saluran > 0,2 m2 agar rata-rata tertimbang aliran akurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bagi penampang saluran menjadi grid sama luas. 2) Ambil pembacaan T_db dan RH di tiap titik. 3) Hitung rata-rata tertimbang massa sebelum menghitung entalpi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika separuh penampang udara keluar koil bersuhu 12 degC dan separuhnya lagi 16 degC (laju sama), rata-rata campurannya 14 degC; sensor tunggal di sisi dingin menghasilkan estimasi beban koil yang terlalu tinggi. Latihan: sebutkan penyebab umum ketidakseragaman suhu keluar koil. (Kunci: bypass udara tepi koil atau distribusi air dingin yang timpang.)</p>
  <h4>Batas Cakupan</h4><p>Simulasi CFD pola distribusi udara ruang dibahas pada rumpun Mekanika Fluida/HVAC lanjutan.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan validitas pengujian Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengambil satu titik pembacaan tepat di dekat sudut saluran yang terkena aliran mati (dead zone).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pendinginan dan Dehumidifikasi pada Koil</h2></summary>
<p><strong>Catatan:</strong> Bab ini adalah inti aplikasi psikrometri di iklim tropis: menurunkan suhu sekaligus menyingkirkan uap air pada koil pendingin.</p>
  <details>
  <summary><h3>A. Garis Kondisi Koil dan Apparatus Dew Point (ADP)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8A adalah penguasaan teknis tentang garis kondisi koil dan apparatus dew point (adp) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan konsep suhu permukaan efektif koil (ADP) sebagai perpotongan perpanjangan garis proses (1–2) dengan kurva jenuh RH = 100%.</p>
  <h4>Poin bahasan</h4><p>Pembahasan garis kondisi koil dan apparatus dew point (adp) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>ADP (degC) adalah suhu permukaan rata-rata efektif koil; seluruh uap air kondensasi dihitung menuju kondisi jenuh ADP.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Plot kondisi udara masuk (1) dan keluar (2) pada diagram psikrometri. 2) Tarik garis lurus dari (1) melewati (2) hingga memotong kurva RH = 100%. 3) Baca titik potong itu sebagai ADP.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kondisi campuran (27,35 degC; 12,93 g/kg_da) dan udara keluar (13,0 degC; 8,39 g/kg_da), perpanjangan garis proses memotong kurva jenuh di kisaran ADP ~ 10,5 degC. Latihan: apakah suhu air pasok chiller (CHWS) umumnya lebih tinggi atau lebih rendah dari ADP? (Kunci: lebih rendah, umumnya 5–7 degC agar ADP ~10 degC tercapai.)</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koefisien perpindahan kalor dua fasa di dalam pipa tembaga dibahas di Buku 52.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat untuk bypass factor (Subbab 8B) dan penentuan suhu chilled water.</p>
  <h4>Kesalahan umum</h4><p>Mengira ADP dapat lebih rendah dari suhu air masuk chiller (melanggar hukum kedua termodinamika).</p>
  </details>
  <details>
  <summary><h3>B. Bypass Factor (BF) dan Contact Factor (CF)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8B adalah penguasaan teknis tentang bypass factor (bf) dan contact factor (cf) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip memodelkan fraksi udara yang melewati celah sirip tanpa menyentuh permukaan dingin efektif koil.</p>
  <h4>Poin bahasan</h4><p>Pembahasan bypass factor (bf) dan contact factor (cf) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>BF = (T_2 - T_ADP) / (T_1 - T_ADP) = (W_2 - W_ADP) / (W_1 - W_ADP); CF = 1 - BF.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan T_1, T_2, dan T_ADP. 2) Hitung BF sebagai rasio panjang segmen (2–ADP)/(1–ADP). 3) Cek nilai tipikal koil AHU (4–6 baris sirip): BF ~ 0,05–0,20.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan T_1 = 27,35 degC, T_2 = 13,0 degC, dan T_ADP = 10,5 degC, diperoleh BF = (13,0 - 10,5) / (27,35 - 10,5) = 0,148 (CF = 85,2%). Latihan: hitung BF jika T_1 = 28 degC, T_2 = 14 degC, dan T_ADP = 10 degC. (Kunci: 0,222.)</p>
  <h4>Batas Cakupan</h4><p>Nilai BF eksak dari pabrikan bergantung pada geometri sirip, jumlah baris, dan kecepatan muka (face velocity).</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 11 untuk mencocokkan garis kondisi ruang dengan kinerja koil.</p>
  <h4>Kesalahan umum</h4><p>Mempercepat kecepatan udara melewati koil terlalu tinggi sehingga BF naik dan kemampuan dehumidifikasi anjlok.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan Beban Total, Sensibel, dan Laten Koil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8C adalah penguasaan teknis tentang pemisahan beban total, sensibel, dan laten koil untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menghitung Q_tot, Q_sen, Q_lat, dan SHR secara eksak dari pasangan titik masuk dan keluar koil.</p>
  <h4>Poin bahasan</h4><p>Pembahasan pemisahan beban total, sensibel, dan laten koil meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Q_tot = m_da*(h_1 - h_2); Q_sen = m_da*1,006*(T_1 - T_2); Q_lat = Q_tot - Q_sen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan m_da (kg_da/s). 2) Hitung Q_tot dari selisih entalpi. 3) Hitung Q_sen dari selisih T_db dan kurangkan untuk mendapat Q_lat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m_da = 2,5 kg_da/s dari (27,35 degC; h=60,52 kJ/kg_da) ke (13,0 degC; h=34,25 kJ/kg_da): Q_tot = 65,66 kW, Q_sen = 36,09 kW, Q_lat = 29,57 kW, dan SHR = 0,550. Latihan: berapa porsi beban laten dalam persen pada koil tersebut? (Kunci: 45,0%.)</p>
  <h4>Batas Cakupan</h4><p>Untuk kondisi air dingin/DX spesifik pabrikan, verifikasi silang dengan lembar seleksi koil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan psikrometri langsung dengan pemilihan kapasitas chiller pada Buku 54.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu masuk–keluar air tanpa memeriksa laju kondensat saat mengaudit performa dehumidifikasi AHU.</p>
  </details>
  <details>
  <summary><h3>D. Laju Aliran Air Kondensat dan Kapasitas Drainase</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8D adalah penguasaan teknis tentang laju aliran air kondensat dan kapasitas drainase untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menghitung debit air kondensat (L/h) yang dihasilkan koil untuk ukuran pipa drain dan P-trap yang benar.</p>
  <h4>Poin bahasan</h4><p>Pembahasan laju aliran air kondensat dan kapasitas drainase meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>m_cond = m_da * (W_1 - W_2) dalam kg/s; konversi ke L/h dengan mengalikan 3.600.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung delta_W = W_1 - W_2 (kg/kg_da). 2) Kalikan dengan m_da (kg_da/s). 3) Ubah ke L/h (rho air ~ 1 kg/L) untuk merancang pan dan P-trap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada koil m_da = 2,5 kg_da/s dengan W_1 = 12,93 g/kg_da dan W_2 = 8,39 g/kg_da, diperoleh m_cond = 2,5*(0,00454)*3.600 = 40,92 kg/h (~40,9 L/h). Latihan: hitung laju kondensat (L/h) untuk m_da = 4,0 kg_da/s dan delta_W = 5,0 g/kg_da. (Kunci: 72,0 L/h.)</p>
  <h4>Batas Cakupan</h4><p>Sizing kemiringan pipa drainase plumbing ada di standar instalasi pipa.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat operasi higienis AHU di iklim tropis lembap.</p>
  <h4>Kesalahan umum</h4><p>Tidak memasang P-trap cukup dalam pada sisi hisap (negative pressure) kipas sehingga air kondensat tersedot ke saluran udara.</p>
  </details>
  <details>
  <summary><h3>E. Kecepatan Muka Koil dan Risiko Carryover Air</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8E adalah penguasaan teknis tentang kecepatan muka koil dan risiko carryover air untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip membatasi face velocity udara melintasi koil dingin agar tetesan air kondensat tidak terbawa terbang masuk ke ducting.</p>
  <h4>Poin bahasan</h4><p>Pembahasan kecepatan muka koil dan risiko carryover air meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas tipikal face velocity koil pendingin basah tanpa eliminator: <= 2,5 m/s (500 fpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung v_face = V_dot / A_coil. 2) Pastikan v_face berada di rentang 2,0–2,5 m/s. 3) Tambahkan eliminator kabut jika desain ruang sempit memaksa v_face > 2,5 m/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Koil dengan V_dot = 2,05 m3/s dan luas muka A_coil = 0,90 m2 memiliki v_face = 2,28 m/s (aman). Latihan: berapa luas muka minimum untuk V_dot = 3,5 m3/s pada batas v_face = 2,5 m/s? (Kunci: 1,40 m2.)</p>
  <h4>Batas Cakupan</h4><p>Penurunan tekanan udara pada sisi kering vs basah mengacu pada kurva pabrikan.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan pencegahan jamur dan korosi di saluran suplai (Buku 54).</p>
  <h4>Kesalahan umum</h4><p>Memilih koil berukuran terlalu kecil untuk menekan biaya modal hingga air kondensat membasahi insulasi ducting.</p>
  </details>
  <details>
  <summary><h3>F. Kondisi Beban Parsial dan Fenomena Sensible Only di Musim Hujan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8F adalah penguasaan teknis tentang kondisi beban parsial dan fenomena sensible only di musim hujan untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan mengapa pada saat suhu udara luar turun tetapi RH tinggi (hujan tropis), termostat ruang mematikan koil terlalu cepat sehingga ruang terasa lembap dingin.</p>
  <h4>Poin bahasan</h4><p>Pembahasan kondisi beban parsial dan fenomena sensible only di musim hujan meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Saat Q_sen turun drastis sementara Q_lat tetap tinggi, SHR ruang jatuh (<0,50) sehingga kendali suhu saja gagal menjaga kenyamanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi jam lembap dengan T_db moderat (26–28 degC) dan RH > 80%. 2) Evaluasi perlunya VFD kipas (menurunkan aliran udara untuk menurunkan ADP) atau reheat/dedicated outdoor air system (DOAS).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T_db luar 27 degC dan RH 85%, beban sensibel dinding turun tetapi beban laten udara segar tetap tinggi. Latihan: sebutkan satu dampak menurunkan kecepatan kipas AHU pada koil pendingin. (Kunci: menurunkan suhu permukaan koil/ADP sehingga rasio dehumidifikasi meningkat.)</p>
  <h4>Batas Cakupan</h4><p>Kontrol DDC multi-loop dan logika VFD dibahas terpadu di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Mengarah ke strategi DOAS di Bab 13 dan ruang khusus di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang satu unit AC berkapasitas terlalu besar (oversized) sehingga siklus on–off terlalu singkat untuk mengembunkan uap air.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pendinginan Evaporatif Langsung dan Tidak Langsung</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan proses pendinginan hemat energi berbasis penguapan air secara adiabatik pada garis T_wb/h konstan.</p>
  <details>
  <summary><h3>A. Pendinginan Evaporatif Langsung (DEC) Adiabatik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9A adalah penguasaan teknis tentang pendinginan evaporatif langsung (dec) adiabatik untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menganalisis aliran udara melewati media basah (pad) tanpa suplai kalor eksternal sehingga T_db turun dan W naik mendekati T_wb.</p>
  <h4>Poin bahasan</h4><p>Pembahasan pendinginan evaporatif langsung (dec) adiabatik meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Efektivitas saturasi eta_evap = (T_1 - T_2) / (T_1 - T_wb,1); umumnya 0,70–0,90 untuk media selulosa.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Plot titik masuk (1) pada diagram. 2) Gerakkan sepanjang garis T_wb konstan ke kiri atas. 3) Hitung T_2 = T_1 - eta_evap*(T_1 - T_wb,1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada iklim kering 40,0 degC, 20% RH (T_wb ~ 21,9 degC), dengan eta_evap = 0,80 diperoleh T_2 = 40,0 - 0,80*(40,0 - 21,9) = 25,5 degC, namun W melonjak tinggi mendekati jenuh. Latihan: berapa suhu keluar teoritis maksimum (eta = 100%) pada DEC? (Kunci: sama dengan suhu bola basah T_wb,1.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem misting tekanan tinggi ruang terbuka.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep depresi bola basah dari Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan DEC pada area tertutup tanpa pembuangan udara (exhaust) sehingga RH ruangan naik mendekati 95%.</p>
  </details>
  <details>
  <summary><h3>B. Pendinginan Evaporatif Tidak Langsung (IEC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9B adalah penguasaan teknis tentang pendinginan evaporatif tidak langsung (iec) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan penukar kalor pelat/tabung yang memanfaatkan pendinginan evaporatif di aliran sekunder untuk mendinginkan udara primer tanpa menambah W udara primer.</p>
  <h4>Poin bahasan</h4><p>Pembahasan pendinginan evaporatif tidak langsung (iec) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Udara primer bergerak horizontal (W konstan) menuju kiri pada diagram; tidak ada tambahan uap air ke ruang huni.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Semprotkan air pada sisi sekunder penukar kalor. 2) Alirkan udara primer melalui kanal kering terpisah. 3) Hitung penurunan suhu primer memakai efektivitas IEC (0,55–0,75).</p>
  <h4>Contoh &amp; latihan</h4><p>Udara primer 40,0 degC, 20% RH didinginkan dengan IEC (eta = 0,65 terhadap T_wb = 21,9 degC) menghasilkan T_2 = 28,2 degC dengan W tetap konstan 9,19 g/kg_da. Latihan: apakah kelembapan relatif udara primer naik atau turun setelah melewati IEC? (Kunci: naik, karena T_db turun sementara W tetap.)</p>
  <h4>Batas Cakupan</h4><p>Geometri kanal dan material polimer penukar kalor dibahas di teknologi heat exchanger.</p>
  <h4>Keterkaitan</h4><p>Alternatif pra-pendingin sebelum koil DX di wilayah panas kering.</p>
  <h4>Kesalahan umum</h4><p>Mengira IEC sama hematnya di kota pesisir lembap dengan depresi bola basah sangat kecil.</p>
  </details>
  <details>
  <summary><h3>C. Sistem Hibrida Dua Tahap (IEC + DEC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9C adalah penguasaan teknis tentang sistem hibrida dua tahap (iec + dec) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menggabungkan pra-pendinginan sensibel IEC dengan pendinginan adiabatik DEC untuk menembus batas suhu bola basah tunggal.</p>
  <h4>Poin bahasan</h4><p>Pembahasan sistem hibrida dua tahap (iec + dec) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>T_2,final dapat mendekati suhu titik embun awal T_dp udara luar pada kondisi iklim sangat kering.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Lakukan langkah IEC (horizontal ke kiri) dari titik 1 ke titik 1'. 2) Karena T_1' turun pada W konstan, T_wb,1' juga turun. 3) Lanjutkan langkah DEC dari 1' menuju kurva jenuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 40,0 degC, 20% RH (T_dp = 12,8 degC), gabungan IEC + DEC mampu menghasilkan udara suplai di bawah 20 degC dengan beban listrik jauh lebih rendah daripada chiller. Latihan: mengapa tahap IEC selalu diletakkan di hulu DEC, bukan sebaliknya? (Kunci: agar kelembapan udara primer tidak naik lebih dulu sebelum didinginkan sensibel.)</p>
  <h4>Batas Cakupan</h4><p>Rekomendasi iklim terbatas pada zona kering dan semi-kering (T_wb rendah).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5 dan Bab 9A–9B.</p>
  <h4>Kesalahan umum</h4><p>Membalik urutan menjadi DEC lalu IEC sehingga suhu akhir menjadi jauh lebih hangat dan pengap.</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan Air Make-Up dan Pengendalian Mineral</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9D adalah penguasaan teknis tentang kebutuhan air make-up dan pengendalian mineral untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menghitung konsumsi air murni yang menguap plus air bleed-off untuk mencegah penumpukan kerak kapur pada media evaporatif.</p>
  <h4>Poin bahasan</h4><p>Pembahasan kebutuhan air make-up dan pengendalian mineral meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>m_evap = m_da*(W_2 - W_1); m_makeup = m_evap + m_bleed (umumnya bleed-off 10%–25% dari m_evap).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung massa air menguap m_evap (kg/h). 2) Tentukan siklus konsentrasi mineral maksimum. 3) Tambahkan bleed-off untuk memperoleh kebutuhan total pipa air bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m_da = 2,0 kg_da/s dengan kenaikan W sebesar 5,0 g/kg_da, m_evap = 36,0 L/h; dengan bleed-off 20%, total air make-up adalah 43,2 L/h. Latihan: hitung m_evap (L/h) jika m_da = 1,5 kg_da/s dan delta_W = 4,0 g/kg_da. (Kunci: 21,6 L/h.)</p>
  <h4>Batas Cakupan</h4><p>Pengolahan air RO/softener rinci berada di disiplin kimia air.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kelayakan teknis selain perhitungan daya listrik.</p>
  <h4>Kesalahan umum</h4><p>Menutup katup bleed-off demi menghemat air sehingga kerak garam menyumbat media selulosa dalam beberapa minggu.</p>
  </details>
  <details>
  <summary><h3>E. Risiko Legionella dan Higienitas Media Basah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9E adalah penguasaan teknis tentang risiko legionella dan higienitas media basah untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menyoroti batas suhu air kolam (20–45 degC) yang mendukung bakteri Legionella serta keharusan pembersihan dan pengeringan rutin.</p>
  <h4>Poin bahasan</h4><p>Pembahasan risiko legionella dan higienitas media basah meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Pedoman higienitas: hindari stagnasi air, sediakan siklus drain otomatis, dan jadwalkan disinfeksi berkala sesuai ASHRAE 188.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan sumber air bersih bebas kontaminasi. 2) Jadwalkan pembuangan dan pengeringan tangki harian bila sistem mati. 3) Cek keberadaan eliminator kabut pada sisi udara keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit evaporatif yang mati setiap malam dengan kolam air tergenang pada 28 degC menjadi media pertumbuhan biofilm ideal. Latihan: sebutkan satu tindakan desain yang menekan risiko aerosol bakteri. (Kunci: pasang drift/mist eliminator efektif dan sistem flush/drain otomatis.)</p>
  <h4>Batas Cakupan</h4><p>Bukan panduan medis atau sertifikasi hukum kesehatan kerja; ikuti ASHRAE Guideline 12 / Standard 188.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain psikrometri dengan keselamatan operasional gedung.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan air bak evaporatif bersirkulasi tanpa penggantian selama berbulan-bulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pencampuran Adiabatik Dua Aliran Udara</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan hukum tuas pencampuran udara segar luar ruang (OA) dan udara balik (RA) pada kotak pencampur (mixing box).</p>
  <details>
  <summary><h3>A. Neraca Massa dan Energi Pencampuran Adiabatik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10A adalah penguasaan teknis tentang neraca massa dan energi pencampuran adiabatik untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menurunkan koordinat keadaan campuran (W_m, h_m, T_m) dari fraksi aliran massa dua arus udara.</p>
  <h4>Poin bahasan</h4><p>Pembahasan neraca massa dan energi pencampuran adiabatik meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>W_m = f*W_o + (1-f)*W_r; h_m = f*h_o + (1-f)*h_r; di mana f = m_da,o / (m_da,o + m_da,r).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan m_da udara luar dan udara balik. 2) Hitung fraksi massa f. 3) Evaluasi W_m dan h_m, lalu hitung T_m = (h_m - 2501*W_m)/(1,006 + 1,86*W_m).</p>
  <h4>Contoh &amp; latihan</h4><p>Pencampuran 30% udara luar Jakarta (35,0 degC, 60% RH, W = 21,42 g/kg_da, h = 90,18 kJ/kg_da) dengan 70% udara balik (24,0 degC, 50% RH, W = 9,29 g/kg_da, h = 47,80 kJ/kg_da) menghasilkan W_m = 12,93 g/kg_da, h_m = 60,52 kJ/kg_da, T_m = 27,35 degC, dan RH_m = 56,7%. Latihan: hitung h_m bila fraksi udara luar dinaikkan menjadi 50%. (Kunci: 68,99 kJ/kg_da.)</p>
  <h4>Batas Cakupan</h4><p>Asumsi kotak pencampur terisolasi sempurna (tanpa transfer kalor dinding dan tanpa kebocoran).</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung kondisi masuk koil pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan nilai RH secara linier (0,3*60% + 0,7*50%) yang salah karena p_ws bersifat nonlinier.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Tuas (Lever Rule) pada Diagram Psikrometri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10B adalah penguasaan teknis tentang aturan tuas (lever rule) pada diagram psikrometri untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip memetakan posisi titik campuran M tepat pada garis lurus yang menghubungkan titik O dan R dengan perbandingan panjang jarak massa.</p>
  <h4>Poin bahasan</h4><p>Pembahasan aturan tuas (lever rule) pada diagram psikrometri meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang segmen (R–M) / panjang (R–O) = m_da,o / m_da,total.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Plot titik R dan O pada diagram. 2) Tarik garis lurus penghubung. 3) Ukur proporsi jarak f dari titik R menuju titik O untuk menandai posisi M.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan 30% OA dan 70% RA, titik M terletak 30% panjang garis menjauhi R menuju O. Latihan: bila M berada tepat di tengah garis R–O, berapa perbandingan aliran massa OA terhadap RA? (Kunci: 1:1 atau 50% OA dan 50% RA.)</p>
  <h4>Batas Cakupan</h4><p>Garis lurus di diagram ASHRAE merupakan pendekatan sangat akurat pada rentang HVAC normal.</p>
  <h4>Keterkaitan</h4><p>Mempercepat pengecekan grafis lapangan tanpa kalkulator.</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak tuas dari titik O bukannya dari titik R untuk porsi fraksi udara luar.</p>
  </details>
  <details>
  <summary><h3>C. Pembentukan Kabut (Fogging) pada Pencampuran Udara</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10C adalah penguasaan teknis tentang pembentukan kabut (fogging) pada pencampuran udara untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menganalisis kasus saat garis lurus penghubung O–R memotong kurva jenuh RH = 100% masuk ke daerah kabut dua fasa.</p>
  <h4>Poin bahasan</h4><p>Pembahasan pembentukan kabut (fogging) pada pencampuran udara meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Terjadi saat udara hangat sangat lembap bercampur dengan udara sangat dingin jenuh (misalnya udara dapur atau kolam renang bertemu udara musim dingin/chiller).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tarik garis penghubung antara dua kondisi udara. 2) Periksa apakah ada bagian garis di sebelah kiri kurva 100% RH. 3) Bila ya, kurangi selisih suhu atau lakukan pra-pemanasan udara dingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Pencampuran udara luar dingin 2,0 degC, 90% RH (W = 3,92 g/kg_da) dengan udara ruang hangat sangat lembap 32,0 degC, 70% RH (W = 21,12 g/kg_da) rentan menembus kurva jenuh di dekat suhu tengah. Latihan: sebutkan dampak operasional munculnya kabut di dalam kotak pencampur AHU. (Kunci: air menetes membasahi filter dan memicu jamur/kerusakan fan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi penyebaran kabut di atmosfer terbuka.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4C dan Bab 16 (kolam renang dalam ruang).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan cek garis potong kurva jenuh pada ventilasi ruang basah atau dapur komersial.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Fraksi Udara Segar terhadap Beban Chiller Tropis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10D adalah penguasaan teknis tentang dampak fraksi udara segar terhadap beban chiller tropis untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip mengkuantifikasi lonjakan beban laten dan total koil saat rasio ventilasi udara luar tropis dinaikkan dari 15% menjadi 30% atau 50%.</p>
  <h4>Poin bahasan</h4><p>Pembahasan dampak fraksi udara segar terhadap beban chiller tropis meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>delta_Q_OA = delta_m_da,o * (h_o - h_r).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung selisih entalpi (h_o - h_r) antara udara luar dan ruang. 2) Kalikan dengan tambahan laju aliran udara luar. 3) Bandingkan terhadap kapasitas chiller terpasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Jakarta (h_o = 90,18 kJ/kg_da) vs ruang (h_r = 47,80 kJ/kg_da), selisihnya 42,38 kJ/kg_da; tambahan 0,5 kg_da/s udara segar menambah beban koil sebesar 21,19 kW! Latihan: berapa beban ekstra (kW) bila 1,0 kg_da/s udara luar tropis ditambahkan langsung tanpa ERV? (Kunci: 42,38 kW.)</p>
  <h4>Batas Cakupan</h4><p>Standar kebutuhan minimum udara segar per orang/m2 (ASHRAE 62.1) dibahas di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan urgensi energi recovery ventilation (ERV) pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membuka damper udara luar penuh pada sistem AHU gedung tropis saat pagi hari yang ternyata sudah ber-enthalpy tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pencampuran Tak Sempurna dan Pengaruh Damper</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10E adalah penguasaan teknis tentang pencampuran tak sempurna dan pengaruh damper untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menganalisis risiko stratifikasi udara panas–dingin di belakang kotak pencampur akibat bukaan damper paralel vs opposed blade.</p>
  <h4>Poin bahasan</h4><p>Pembahasan pencampuran tak sempurna dan pengaruh damper meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Pencampuran buruk menimbulkan variasi suhu >3 K di muka koil dan dapat membekukan sebagian pipa koil di iklim dingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih konfigurasi damper opposed-blade untuk linearitas kontrol yang lebih baik. 2) Sediakan sekat/baffle pencampur jika ruang pendek. 3) Verifikasi dengan traverse suhu di hulu koil.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila aliran udara luar 35 degC tidak bercampur merata dengan udara balik 24 degC, bagian atas koil menerima beban 33 degC sedangkan bawahnya hanya 25 degC sehingga efisiensi perpindahan kalor turun. Latihan: jenis bilah damper mana yang lebih disarankan untuk modulasi pencampuran udara, parallel atau opposed? (Kunci: opposed-blade.)</p>
  <h4>Batas Cakupan</h4><p>Mekanika aktuator damper dan kabel DDC dibahas di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori campuran ideal ke kendala fisik kotak AHU.</p>
  <h4>Kesalahan umum</h4><p>Memasang bukaan udara segar tepat berseberangan tanpa ruang pencampuran yang memadai sebelum koil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Garis Kondisi Ruang dan Penentuan Udara Suplai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh konsep sebelumnya untuk menentukan titik suplai udara (S) yang tepat agar ruang tetap berada di kondisi target (R).</p>
  <details>
  <summary><h3>A. Persamaan Sensible Heat Ratio Ruang (RSHR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11A adalah penguasaan teknis tentang persamaan sensible heat ratio ruang (rshr) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menghitung RSHR dari beban sensibel dan laten internal ruangan (penghuni, pencahayaan, peralatan, infiltrasi).</p>
  <h4>Poin bahasan</h4><p>Pembahasan persamaan sensible heat ratio ruang (rshr) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>RSHR = Q_sen,room / (Q_sen,room + Q_lat,room).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kumpulkan estimasi beban sensibel dan laten ruang. 2) Hitung RSHR. 3) Plot titik R pada diagram dan tarik garis melalui R dengan kemiringan RSHR.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah ruang kelas memiliki Q_sen,room = 21 kW dan Q_lat,room = 9 kW sehingga RSHR = 0,700. Latihan: hitung RSHR jika beban laten penghuni naik menjadi 14 kW sementara sensibel tetap 21 kW. (Kunci: 0,600.)</p>
  <h4>Batas Cakupan</h4><p>Metode CLTD/RTS/Heat Balance untuk menghitung beban dinding/jendela dibahas di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan beban ruang ke titik suplai S pada Subbab 11B.</p>
  <h4>Kesalahan umum</h4><p>Menukar RSHR (beban ruang saja) dengan GSHR (beban ruang ditambah beban udara segar luar).</p>
  </details>
  <details>
  <summary><h3>B. Grand Sensible Heat Ratio (GSHR) untuk Sistem Campuran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11B adalah penguasaan teknis tentang grand sensible heat ratio (gshr) untuk sistem campuran untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip memasukkan beban udara luar ventilasi ke dalam rasio kalor sensibel total yang harus ditangani koil AHU.</p>
  <h4>Poin bahasan</h4><p>Pembahasan grand sensible heat ratio (gshr) untuk sistem campuran meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>GSHR = (Q_sen,room + Q_sen,OA) / (Q_tot,room + Q_tot,OA).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung beban ventilasi sensibel dan laten udara luar. 2) Jumlahkan masing-masing dengan beban ruang. 3) Gambar garis dari titik campuran M menuju ADP dengan kemiringan GSHR.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang dengan RSHR = 0,70 ditambah ventilasi tropis (SHR udara luar ~ 0,26) menurunkan GSHR koil ke ~0,55. Latihan: mengapa GSHR pada gedung tropis selalu lebih rendah daripada RSHR? (Kunci: karena udara luar tropis membawa porsi beban laten yang sangat besar.)</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sistem satu koil gabungan (bukan DOAS terpisah yang dibahas di Bab 13).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8C dan Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Memilih AHU hanya berdasarkan RSHR ruangan tanpa memasukkan udara segar pada perhitungan SHR koil.</p>
  </details>
  <details>
  <summary><h3>C. Effective Sensible Heat Factor (ESHF) dan Bypass Factor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11C adalah penguasaan teknis tentang effective sensible heat factor (eshf) dan bypass factor untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip memodifikasi rumus beban ruang dengan menambahkan porsi udara luar yang melewati celah koil tanpa terkondisi (BF*OA).</p>
  <h4>Poin bahasan</h4><p>Pembahasan effective sensible heat factor (eshf) dan bypass factor meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Q_sen,eff = Q_sen,room + BF*Q_sen,OA; Q_lat,eff = Q_lat,room + BF*Q_lat,OA; ESHF = Q_sen,eff / (Q_sen,eff + Q_lat,eff).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan nilai BF awal koil (misalnya 0,15). 2) Tambahkan BF*beban OA ke beban ruang. 3) Tarik garis dari titik R melalui busur ESHF untuk menemukan T_ADP langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Q_sen,room = 21 kW, Q_lat,room = 9 kW, BF = 0,15, dan Q_sen,OA = 5,5 kW, Q_lat,OA = 15,7 kW, maka Q_sen,eff = 21,83 kW, Q_lat,eff = 11,36 kW, dan ESHF = 0,658. Latihan: jika BF = 0 (koil ideal 100% kontak), sama dengan apa nilai ESHF? (Kunci: sama dengan RSHR.)</p>
  <h4>Batas Cakupan</h4><p>Metode klasik Carrier/ASHRAE untuk seleksi koil manual; simulasi perangkat lunak juga memakai iterasi serupa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8B (bypass factor) ke desain titik suplai.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek udara bypass saat beban ventilasi tropis tinggi sehingga titik ruang bergeser lebih lembap.</p>
  </details>
  <details>
  <summary><h3>D. Penentuan Laju Aliran Udara Suplai (m_da) dan Delta-T</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11D adalah penguasaan teknis tentang penentuan laju aliran udara suplai (m_da) dan delta-t untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menghitung massa udara suplai minimum yang dibutuhkan untuk menyerap beban sensibel ruang pada beda suhu (T_r - T_s).</p>
  <h4>Poin bahasan</h4><p>Pembahasan penentuan laju aliran udara suplai (m_da) dan delta-t meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>m_da = Q_sen,room / (1,006 * (T_r - T_s)) = Q_sen,eff / (1,006 * (1 - BF) * (T_r - T_ADP)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan suhu suplai aman (umumnya 12–15 degC agar tidak menimbulkan cold draft). 2) Hitung m_da. 3) Konversi ke debit volumetrik V_dot = m_da*v_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang dengan Q_sen,room = 21 kW, T_r = 24 degC, dan T_s = 13 degC (v_s = 0,8216 m3/kg_da) membutuhkan m_da = 21 / (1,006*11) = 1,898 kg_da/s (~1,56 m3/s). Latihan: hitung m_da bila delta_T suplai dipersempit menjadi 8 K untuk Q_sen,room = 24 kW. (Kunci: 2,98 kg_da/s.)</p>
  <h4>Batas Cakupan</h4><p>Pemilihan ukuran diffuser dan jarak lempar (throw) dibahas di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian desain koil–ruang (Bab 8–11).</p>
  <h4>Kesalahan umum</h4><p>Menentukan suhu suplai 8 degC pada sistem kenyamanan yang berisiko memicu kondensasi pada diffuser logam.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Kasus Ketika Garis RSHR Tidak Memotong Kurva Jenuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11E adalah penguasaan teknis tentang analisis kasus ketika garis rshr tidak memotong kurva jenuh untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip mengenali situasi beban laten sangat tinggi (RSHR < 0,55) saat garis kondisi ruang memotong sumbu bawah sebelum menyentuh kurva 100% RH.</p>
  <h4>Poin bahasan</h4><p>Pembahasan analisis kasus ketika garis rshr tidak memotong kurva jenuh meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Menandakan pendinginan langsung saja tidak mampu menjaga kondisi R; wajib menggunakan reheat atau dehumidifikasi terpisah (desikan/DOAS).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Perpanjang garis RSHR dari R ke kiri bawah. 2) Bila garis tidak memotong kurva jenuh (0–50 degC), nyatakan kebutuhan sistem reheat/DOAS. 3) Hitung selisih kelembapan yang harus ditarik tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang arsip dingin berbeban laten tinggi dengan RSHR = 0,40, garis proses jatuh sangat curam ke bawah sehingga koil standar tidak mungkin mencapainya tanpa pembekuan atau reheat. Latihan: sebutkan dua solusi rekayasa saat garis RSHR tidak memotong kurva jenuh. (Kunci: dehumidifikasi desikan atau overcooling + reheat.)</p>
  <h4>Batas Cakupan</h4><p>Integrasi sistem DOAS penuh dilanjutkan pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan desain fatal sebelum masuk ke tahap spesifikasi peralatan.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pemilihan unit DX standar pada ruang ber-RSHR 0,45 lalu mengeluh ruang tetap lembap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kenyamanan Termal dan Standar ANSI/ASHRAE 55-2023</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaitkan angka psikrometri (T_db, RH, T_r, v) dengan persepsi kenyamanan manusia menurut standar internasional mutakhir.</p>
  <details>
  <summary><h3>A. Enam Faktor Utama Kenyamanan Termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12A adalah penguasaan teknis tentang enam faktor utama kenyamanan termal untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menguraikan empat faktor lingkungan (T_a, T_mrt, RH, v) dan dua faktor personal (aktivitas met, insulasi pakaian clo).</p>
  <h4>Poin bahasan</h4><p>Pembahasan enam faktor utama kenyamanan termal meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>1 met = 58,2 W/m2 (duduk santai); 1 clo = 0,155 m2.K/W (setelan jas ringan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur/estimasi keempat parameter lingkungan. 2) Tentukan tingkat aktivitas (met) dan pakaian (clo) penghuni. 3) Pastikan perbedaan aktivitas antar penghuni yang dirata-ratakan <= 0,1 met sesuai ASHRAE 55-2023.</p>
  <h4>Contoh &amp; latihan</h4><p>Pekerja kantor duduk membaca (1,0 met) dan duduk mengetik/mengarsip (1,2 met) berselisih 0,2 met sehingga menurut ANSI/ASHRAE 55-2023 harus dievaluasi terpisah. Latihan: berapa nilai W/m2 untuk aktivitas 1,5 met? (Kunci: 87,3 W/m2.)</p>
  <h4>Batas Cakupan</h4><p>Standar ASHRAE 55 tidak menggantikan persyaratan keselamatan, kesehatan medis, atau proses industri kritis.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi suhu operatif (Subbab 12B) dan indeks PMV–PPD (Subbab 12C).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan suhu setel kantor 22 degC ke ruang gym beraktivitas 4 met atau sebaliknya.</p>
  </details>
  <details>
  <summary><h3>B. Suhu Operatif (T_op) dan Radiasi Rata-Rata (T_mrt)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12B adalah penguasaan teknis tentang suhu operatif (t_op) dan radiasi rata-rata (t_mrt) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan mengapa penghuni dekat jendela kaca yang panas merasa gerah meskipun termometer dinding menunjukkan 24 degC.</p>
  <h4>Poin bahasan</h4><p>Pembahasan suhu operatif (t_op) dan radiasi rata-rata (t_mrt) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>T_op = (T_a + T_mrt)/2 bila kecepatan udara v < 0,2 m/s (pendekatan ASHRAE 55).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur suhu bola kering udara T_a. 2) Ukur atau estimasi suhu radiasi rata-rata T_mrt dengan globe thermometer. 3) Hitung rata-rata T_op untuk menilai kenyamanan sejati.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang kerja T_a = 24,0 degC dekat dinding kaca bersuhu radiasi efektif T_mrt = 28,0 degC (v < 0,2 m/s), diperoleh T_op = 26,0 degC. Latihan: hitung T_op jika T_a = 23,0 degC dan T_mrt = 25,0 degC pada v = 0,1 m/s. (Kunci: 24,0 degC.)</p>
  <h4>Batas Cakupan</h4><p>Untuk v >= 0,2 m/s gunakan pembobotan koefisien radiasi vs konveksi sesuai Lampiran A ASHRAE 55-2023.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan efek selubung gedung pada beban kenyamanan ruang.</p>
  <h4>Kesalahan umum</h4><p>Menilai kenyamanan ruangan hanya dari pembacaan termostat udara tanpa mempertimbangkan suhu kaca jendela.</p>
  </details>
  <details>
  <summary><h3>C. Indeks PMV dan PPD (Model Fanger)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12C adalah penguasaan teknis tentang indeks pmv dan ppd (model fanger) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip memetakan skala sensasi termal 7 titik PMV (-3 dingin hingga +3 panas) ke persentase penghuni tak puas (PPD).</p>
  <h4>Poin bahasan</h4><p>Pembahasan indeks pmv dan ppd (model fanger) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Zona kenyamanan tipikal ASHRAE 55: -0,5 <= PMV <= +0,5 yang setara dengan PPD <= 10%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Masukkan enam parameter kenyamanan ke persamaan Fanger atau kalkulator resmi ASHRAE 55. 2) Periksa nilai PMV dan PPD. 3) Sesuaikan T_op atau kecepatan udara hingga PPD <= 10%.</p>
  <h4>Contoh &amp; latihan</h4><p>Bahkan pada kondisi termal paling ideal (PMV = 0), PPD minimum adalah 5% karena variasi biologis antarmanusia. Latihan: berapa batas maksimum PMV (nilai mutlak) agar PPD tetap <= 10%? (Kunci: 0,5.)</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bagi penghuni dengan pakaian dan aktivitas seragam pada kondisi tunak (steady state).</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan model adaptif pada Subbab 12E.</p>
  <h4>Kesalahan umum</h4><p>Menargetkan 0% ketidakpuasan (mustahil secara statistik) dengan terus menurunkan suhu setel AC hingga pemborosan listrik terjadi.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan Udara Tinggi (Elevated Air Speed) untuk Hemat Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12D adalah penguasaan teknis tentang kecepatan udara tinggi (elevated air speed) untuk hemat energi untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip memanfaatkan kipas langit-langit (ceiling fan) untuk menggeser batas suhu kenyamanan lebih tinggi di negara tropis.</p>
  <h4>Poin bahasan</h4><p>Pembahasan kecepatan udara tinggi (elevated air speed) untuk hemat energi meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan kecepatan udara dari 0,1 m/s ke 0,8 m/s dapat mengimbangi kenaikan suhu udara sekitar 2–3 K pada PMV yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Naikkan suhu setel AC (misalnya dari 23 degC menjadi 26 degC). 2) Tambah aliran udara lokal terarah 0,5–0,8 m/s dengan ceiling fan. 3) Verifikasi batas draft lokal agar tidak mengganggu kertas kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kantor tropis dengan v = 0,6 m/s dan pakaian 0,5 clo, penghuni tetap nyaman pada 26,0 degC sehingga kebutuhan daya kompresor AC turun signifikan. Latihan: mengapa kipas angin membantu pada suhu ruang 26 degC? (Kunci: meningkatkan perpindahan kalor konveksi dan penguapan keringat kulit.)</p>
  <h4>Batas Cakupan</h4><p>Tidak efektif di atas suhu kulit (~35 degC) saat udara panas justru mempercepat perolehan kalor.</p>
  <h4>Keterkaitan</h4><p>Strategi kunci efisiensi energi bangunan di Indonesia.</p>
  <h4>Kesalahan umum</h4><p>Mengarahkan semburan diffuser dingin tepat ke tengkuk pekerja yang diam sehingga menimbulkan keluhan kaku/draft.</p>
  </details>
  <details>
  <summary><h3>E. Model Adaptif untuk Bangunan Berventilasi Alami</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12E adalah penguasaan teknis tentang model adaptif untuk bangunan berventilasi alami untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan zona kenyamanan dinamis pada gedung tanpa AC aktif berdasarkan suhu rata-rata luar ruang (T_pma,out).</p>
  <h4>Poin bahasan</h4><p>Pembahasan model adaptif untuk bangunan berventilasi alami meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Berlaku pada ruang yang dapat dikondisikan secara alami oleh penghuni (jendela dapat dibuka, 10 <= T_pma,out <= 33,5 degC); ASHRAE 55-2023 memperluasnya ke gedung ber-AC selama AC sedang mati.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung suhu rata-rata berjalan luar ruang T_pma,out. 2) Cek rentang 80% atau 90% acceptability pada grafik adaptif ASHRAE 55. 3) Desain bukaan jendela dan peneduh surya agar suhu ruang tetap di pita tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T_pma,out = 28,0 degC (iklim tropis), batas tengah suhu operatif adaptif lebih tinggi (~26,5 degC) dibandingkan ruang ber-AC tertutup kaku. Latihan: syarat utama apa agar gedung ber-AC boleh memakai model adaptif menurut ASHRAE 55-2023? (Kunci: sistem pendingin mekanis sedang tidak dijalankan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup bangunan tertutup rapat dengan jendela terkunci permanen.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan desain arsitektur hijau di luar HVAC mekanis.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pita kenyamanan sempit musim dingin negara subtropis (20–22 degC) di seluruh gedung di Indonesia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pemulihan Energi Udara dan Sistem DOAS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan psikrometri pada teknologi pemulihan panas/kelembapan (ERV/HRV) dan Dedicated Outdoor Air System (DOAS) yang krusial di iklim tropis.</p>
  <details>
  <summary><h3>A. Heat Recovery Ventilator (HRV) — Pemulihan Sensibel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13A adalah penguasaan teknis tentang heat recovery ventilator (hrv) — pemulihan sensibel untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menganalisis penukar kalor pelat tanpa perpindahan uap air untuk mendinginkan udara luar panas menggunakan udara buang (exhaust).</p>
  <h4>Poin bahasan</h4><p>Pembahasan heat recovery ventilator (hrv) — pemulihan sensibel meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Efektivitas sensibel: eps_s = (T_o - T_s,oa) / (T_o - T_ea); W_s,oa = W_o (konstan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi suhu udara luar (T_o) dan udara buang ruang (T_ea). 2) Kalikan selisih suhu dengan eps_s (0,60–0,75). 3) Hitung penghematan sensibel Q_saved = m_da,o*1,006*(T_o - T_s,oa).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T_o = 35,0 degC, T_ea = 24,0 degC, dan eps_s = 0,70, maka udara luar turun ke T_s,oa = 27,3 degC, namun W tetap tinggi 21,42 g/kg_da. Latihan: berapa penghematan sensibel untuk 1,0 kg_da/s dengan eps_s = 0,70? (Kunci: 7,75 kW.)</p>
  <h4>Batas Cakupan</h4><p>Di iklim tropis lembap, HRV sensibel hanya memangkas sebagian kecil beban total karena beban laten tidak ikut dipulihkan.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan langsung dengan ERV entalpi total pada Subbab 13B.</p>
  <h4>Kesalahan umum</h4><p>Membeli HRV sensibel murni untuk gedung tropis pesisir dengan harapan penghematan energi sama seperti ERV.</p>
  </details>
  <details>
  <summary><h3>B. Energy Recovery Ventilator (ERV) — Pemulihan Entalpi Total</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13B adalah penguasaan teknis tentang energy recovery ventilator (erv) — pemulihan entalpi total untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menganalisis roda entalpi (enthalpy wheel) dan membran polimer yang memindahkan kalor sensibel sekaligus uap air (laten) dari udara luar ke udara buang.</p>
  <h4>Poin bahasan</h4><p>Pembahasan energy recovery ventilator (erv) — pemulihan entalpi total meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Efektivitas entalpi total: eps_t = (h_o - h_s,oa) / (h_o - h_ea); tipikal 0,65–0,80.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung entalpi udara luar (h_o) dan udara buang (h_ea). 2) Hitung entalpi udara keluar ERV: h_s,oa = h_o - eps_t*(h_o - h_ea). 3) Hitung penghematan daya chiller Q_saved = m_da,o*(h_o - h_s,oa).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kondisi Jakarta (h_o = 90,18 kJ/kg_da) dan udara buang (h_ea = 47,80 kJ/kg_da) dengan eps_t = 0,75, entalpi udara segar turun ke h_s,oa = 58,40 kJ/kg_da. Untuk m_da,o = 1,0 kg_da/s, energi yang dihemat mencapai 31,79 kW (~4 kali lipat HRV!). Latihan: hitung Q_saved (kW) jika eps_t = 0,70 pada aliran 1,0 kg_da/s yang sama. (Kunci: 29,67 kW.)</p>
  <h4>Batas Cakupan</h4><p>Evaluasi risiko cross-contamination (kebocoran udara buang toilet ke udara segar) wajib dilakukan melalui purge sector.</p>
  <h4>Keterkaitan</h4><p>Langsung mengurangi ukuran chiller di Buku 54.</p>
  <h4>Kesalahan umum</h4><p>Memasang ERV pada aliran udara buang dapur berminyak atau laboratorium kimia yang korosif.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Dedicated Outdoor Air System (DOAS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13C adalah penguasaan teknis tentang konsep dedicated outdoor air system (doas) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip memisahkan penanganan beban laten ventilasi udara luar (unit DOAS) dari penanganan beban sensibel ruangan (chilled beam, FCU, atau VRF).</p>
  <h4>Poin bahasan</h4><p>Pembahasan konsep dedicated outdoor air system (doas) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Koil DOAS didinginkan hingga T_dp,supply <= T_dp,room (misalnya 12–13 degC jenuh) agar udara segar masuk dalam keadaan cukup kering.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung aliran udara segar ventilasi saja. 2) Pilih koil DOAS yang sanggup mengondisikan udara dari titik luar tropis ke titik embun target. 3) Gunakan FCU/VRF sensibel kering untuk sisanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan DOAS memasok 100% udara segar ter-dehumidifikasi (T_dp = 11,4 degC), unit VRF ruang bekerja pada SHR mendekati 1,0 tanpa risiko meneteskan air. Latihan: sebutkan satu keuntungan memisahkan beban laten ke DOAS. (Kunci: kontrol kelembapan ruang menjadi akurat meski beban sensibel ruang rendah.)</p>
  <h4>Batas Cakupan</h4><p>Kontrol aliran VRF/chilled beam terperinci dibahas di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Solusi ideal untuk kasus RSHR sangat rendah pada Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Mengirim udara segar DOAS pada 18 degC, 85% RH (terlalu lembap) ke ruang kerja dengan asumsi sudah terasa cukup sejuk.</p>
  </details>
  <details>
  <summary><h3>D. Wrap-Around Heat Pipe untuk Peningkatan Dehumidifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13D adalah penguasaan teknis tentang wrap-around heat pipe untuk peningkatan dehumidifikasi untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip memanfaatkan heat pipe pasif di sekeliling koil pendingin: sisi hulu melakukan pra-pendinginan sensibel, sisi hilir melakukan pemanasan ulang sensibel gratis.</p>
  <h4>Poin bahasan</h4><p>Pembahasan wrap-around heat pipe untuk peningkatan dehumidifikasi meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Efek bersih: beban sensibel koil berkurang sehingga suhu permukaan koil lebih rendah dan rasio dehumidifikasi meningkat tanpa pemanas listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tempatkan seksi evaporator heat pipe di hulu koil dingin dan kondensor di hilir. 2) Plot penurunan T sensibel sebelum koil dan kenaikan T sensibel sesudah koil. 3) Hitung penurunan energi reheat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pra-pendinginan 4 K di hulu dan pemanasan ulang gratis 4 K di hilir menggeser kapasitas pendinginan koil sebesar ~4 kW per kg_da/s dari sensibel ke laten tanpa tambahan listrik. Latihan: apakah heat pipe wrap-around memerlukan pompa atau kompresor? (Kunci: tidak, bekerja pasif berdasarkan siklus penguapan–kondensasi gravitasi/kapiler.)</p>
  <h4>Batas Cakupan</h4><p>Batas instalasi menuntut orientasi tabung horizontal/miring sesuai instruksi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Pelengkap Bab 5C (alternatif reheat hemat energi).</p>
  <h4>Kesalahan umum</h4><p>Memasang heat pipe wrap-around terbalik sehingga arah aliran kalor melawan fungsi pra-pendinginan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Ekonomi Sederhana Pemulihan Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13E adalah penguasaan teknis tentang evaluasi ekonomi sederhana pemulihan energi untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip membandingkan penghematan energi tahunan (kWh) terhadap biaya investasi tambahan ERV dalam tahun pengembalian sederhana (simple payback).</p>
  <h4>Poin bahasan</h4><p>Pembahasan evaluasi ekonomi sederhana pemulihan energi meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Payback (tahun) = Biaya Tambahan ERV / (Penghematan kWh/tahun * Tarif Listrik).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Estimasi rata-rata jam operasi per tahun (misalnya 3.000 jam/tahun kantor). 2) Konversi penghematan termal ke listrik melalui COP chiller (misalnya 4,0). 3) Hitung waktu balik modal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ERV menghemat termal 31,8 kW (daya listrik ~7,95 kW pada COP 4,0) selama 3.000 jam/tahun, penghematannya 23.850 kWh/tahun (~Rp35,8 juta/tahun pada Rp1.500/kWh). Latihan: hitung payback sederhana bila tambahan biaya ERV adalah Rp107,4 juta. (Kunci: 3,0 tahun.)</p>
  <h4>Batas Cakupan</h4><p>Analisis NPV/IRR dan proyeksi tarif energi menyeluruh ada di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menjembatani analisis teknis psikrometri dengan keputusan investasi gedung.</p>
  <h4>Kesalahan umum</h4><p>Menghitung payback memakai beban jam puncak 35 degC sepanjang 8.760 jam/tahun tanpa faktor profil cuaca.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Psikrometri pada Dataran Tinggi dan Variasi Tekanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas koreksi tekanan barometrik P < 101,325 kPa yang esensial bagi proyek tata udara di Bandung, Bogor, Malang, atau daerah pegunungan.</p>
  <details>
  <summary><h3>A. Pengaruh Ketinggian terhadap Rasio Kelembapan W</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14A adalah penguasaan teknis tentang pengaruh ketinggian terhadap rasio kelembapan w untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menunjukkan bagaimana penurunan P meningkatkan nilai W secara signifikan pada T dan RH yang sama.</p>
  <h4>Poin bahasan</h4><p>Pembahasan pengaruh ketinggian terhadap rasio kelembapan w meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>W = 0,621945 * p_w / (P - p_w); karena penyebut mengecil, W naik saat ketinggian meningkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung P lokal dari elevasi z. 2) Gunakan nilai p_w = RH*p_ws(T) (hanya tergantung T, tidak tergantung P). 3) Substitusikan P lokal ke rumus W.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 24,0 degC, 50% RH (p_w = 1,492 kPa), di permukaan laut (101,325 kPa) W = 9,29 g/kg_da, sedangkan di Bandung (~768 m, P = 92,4 kPa) W melonjak menjadi 10,21 g/kg_da (+9,8%). Latihan: mengapa p_w tidak ikut berubah saat elevasi naik? (Kunci: karena p_ws hanya merupakan fungsi suhu T.)</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ekstrem atmosfer atas (>5.000 m) berada di luar lingkup HVAC gedung.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti peringatan tekanan lokal pada Bab 1A.</p>
  <h4>Kesalahan umum</h4><p>Memakai tabel udara lembap 101,325 kPa untuk mendesain dehumidifier di pegunungan.</p>
  </details>
  <details>
  <summary><h3>B. Koreksi Volume Spesifik dan Pemilihan Kipas (Fan Sizing)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14B adalah penguasaan teknis tentang koreksi volume spesifik dan pemilihan kipas (fan sizing) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menghitung kenaikan debit volumetrik (m3/s) yang diperlukan untuk menghasilkan aliran massa udara kering (kg_da/s) yang sama di dataran tinggi.</p>
  <h4>Poin bahasan</h4><p>Pembahasan koreksi volume spesifik dan pemilihan kipas (fan sizing) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>v = R_da*T_K*(1 + 1,607858*W) / P; udara lebih tipis menuntut kipas lebih besar untuk kapasitas termal yang setara.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung v lokal dari P aktual. 2) Gunakan laju massa m_da konstan untuk menyerap beban ruang. 3) Hitung V_dot = m_da * v lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Di Bandung (92,4 kPa, 24,0 degC, 50% RH), v = 0,9383 m3/kg_da dibandingkan 0,8544 m3/kg_da di Jakarta (+9,8%). Untuk membawa 2,5 kg_da/s, debit kipas harus 2,346 m3/s bukan 2,136 m3/s. Latihan: hitung rasio volume spesifik P=85 kPa terhadap P=101,325 kPa pada suhu dan W hampir sama. (Kunci: 1,192 atau +19,2%.)</p>
  <h4>Batas Cakupan</h4><p>Kurva kinerja dan daya motor kipas rinci dibahas di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi persamaan debit kipas dari Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran AHU berdasarkan debit katalog permukaan laut sehingga kapasitas termal di dataran tinggi kurang ~10%–15%.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran Garis Entalpi dan Koreksi Faktor 1,21</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14C adalah penguasaan teknis tentang pergeseran garis entalpi dan koreksi faktor 1,21 untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip memperbarui faktor sensibel praktis 1,21 kJ/(m3.K) terhadap tekanan barometrik lokal agar estimasi beban sensibel tetap akurat.</p>
  <h4>Poin bahasan</h4><p>Pembahasan pergeseran garis entalpi dan koreksi faktor 1,21 meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor koreksi: C_alt = P_lokal / 101,325; Q_sen = 1,21 * C_alt * V_dot * delta_T.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung rasio C_alt = P_lokal / 101,325. 2) Kalikan faktor 1,21 dengan C_alt. 3) Pakai faktor baru pada persamaan Q_sen cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Di Bandung (92,4 kPa), C_alt = 0,912 sehingga faktor Q_sen turun menjadi 1,10 kJ/(m3.K). Latihan: hitung faktor sensibel cepat pada elevasi dengan P = 84,56 kPa. (Kunci: 1,01 kJ/(m3.K).)</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada suhu HVAC normal 15–30 degC.</p>
  <h4>Keterkaitan</h4><p>Menghindari under-sizing beban ruangan di kota pegunungan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor 1,21 baku di kota berelevasi 1.500 m yang mengakibatkan galat beban ~17%.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Elevasi pada Titik Embun vs Suhu Bola Basah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14D adalah penguasaan teknis tentang pengaruh elevasi pada titik embun vs suhu bola basah untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan mengapa titik embun tidak banyak bergeser oleh elevasi pada RH tetap, sementara suhu bola basah turun nyata.</p>
  <h4>Poin bahasan</h4><p>Pembahasan pengaruh elevasi pada titik embun vs suhu bola basah meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena kerapatan udara berkurang, panas laten yang menguap dari kain basah lebih efektif menurunkan T_wb.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan kalkulator atau grafik psikrometri khusus elevasi. 2) Bandingkan nilai T_wb dan T_dp terhadap permukaan laut. 3) Terapkan T_wb lokal saat menilai kinerja menara pendingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 24,0 degC dan 50% RH, T_dp tetap 12,9 degC di semua elevasi, sedangkan T_wb sedikit turun di dataran tinggi. Latihan: sifat suhu mana yang tidak bergantung pada tekanan barometrik jika T dan RH diketahui? (Kunci: titik embun T_dp.)</p>
  <h4>Batas Cakupan</h4><p>Pola perubahan cuaca pegunungan ekstrem berada di ilmu meteorologi.</p>
  <h4>Keterkaitan</h4><p>Menutup perbedaan antara sifat parsial uap dan sifat energi campuran.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai T_wb pantai untuk merancang ukuran cooling tower pegunungan.</p>
  </details>
  <details>
  <summary><h3>E. Alat Hitung Psikrometri Digital untuk Tekanan Bebas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14E adalah penguasaan teknis tentang alat hitung psikrometri digital untuk tekanan bebas untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menguraikan keuntungan menghitung psikrometri langsung secara algoritmik dibanding mencetak belasan grafik tekanan berbeda.</p>
  <h4>Poin bahasan</h4><p>Pembahasan alat hitung psikrometri digital untuk tekanan bebas meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Input minimum: (T_db, salah satu dari RH/T_wb/T_dp/W, dan P aktual).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Siapkan fungsi p_ws(T), W(p_w,P), h(T,W), v(T,W,P). 2) Validasi fungsi terhadap tabel ASHRAE 2021 untuk P=101,325 dan P=85 kPa. 3) Terapkan langsung pada spreadsheet desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada P = 92,4 kPa, 24 degC, 50% RH, skrip langsung menghasilkan h = 50,13 kJ/kg_da (naik dari 47,80 kJ/kg_da di permukaan laut). Latihan: sebutkan satu keunggulan kalkulasi digital dibanding grafik cetak di proyek dataran tinggi. (Kunci: bebas galat interpolasi mata dan mendukung nilai P aktual apa pun.)</p>
  <h4>Batas Cakupan</h4><p>Implementasi kode Python dasar disajikan di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan ketepatan rekayasa dari grafik kertas ke alat komputasi.</p>
  <h4>Kesalahan umum</h4><p>Mencetak grafik standar permukaan laut lalu menggunakannya sebagai dasar klaim garansi performa di ketinggian 1.200 m.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Psikrometri Terapan pada Ruang Khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau tantangan psikrometri non-kantor: ruang operasi rumah sakit, kolam renang dalam ruang, gudang dingin, dan museum.</p>
  <details>
  <summary><h3>A. Ruang Operasi Rumah Sakit (Kontrol Ganda Suhu &amp; RH)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15A adalah penguasaan teknis tentang ruang operasi rumah sakit (kontrol ganda suhu &amp; rh) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menguraikan kebutuhan udara dingin sekaligus kering (umumnya 18–22 degC, 45%–55% RH) untuk mencegah infeksi dan kondensasi instrumen bedah.</p>
  <h4>Poin bahasan</h4><p>Pembahasan ruang operasi rumah sakit (kontrol ganda suhu &amp; rh) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>T_dp ruang operasi sangat rendah (sekitar 9–12 degC) sehingga memerlukan air dingin rendah atau sistem desikan/reheat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan persyaratan tekanan positif dan debit udara segar tinggi. 2) Cek apakah koil air dingin tunggal sanggup mencapai T_dp <= 9 degC tanpa membeku. 3) Rancang reheat terkontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 20,0 degC dan 50% RH (p_w = 1,17 kPa), titik embun ruang adalah 9,3 degC. Latihan: mengapa reheat sering dibutuhkan di ruang operasi saat operasi tidak berlangsung? (Kunci: beban sensibel rendah sementara udara segar lembap terus dipasok untuk menjaga tekanan positif.)</p>
  <h4>Batas Cakupan</h4><p>Standar filtrasi HEPA dan distribusi laminar dibahas pada pedoman fasilitas kesehatan (ASHRAE 170).</p>
  <h4>Keterkaitan</h4><p>Contoh penerapan nyata Bab 5C (reheat) dan Bab 13 (DOAS).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan suhu ruang operasi ke 16 degC hanya demi mengendalikan kelembapan yang memicu hipotermia pasien.</p>
  </details>
  <details>
  <summary><h3>B. Kolam Renang Dalam Ruang (Indoor Pool)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15B adalah penguasaan teknis tentang kolam renang dalam ruang (indoor pool) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menganalisis beban penguapan terus-menerus dari permukaan air hangat (28–30 degC) yang membuat udara ruang mudah mencapai RH > 80%.</p>
  <h4>Poin bahasan</h4><p>Pembahasan kolam renang dalam ruang (indoor pool) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan laju evaporasi kolam ASHRAE: m_evap berbanding lurus dengan luas kolam dan selisih (p_w,air - p_w,udara).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung selisih tekanan uap antara permukaan air dan udara target (misalnya 29 degC, 55% RH). 2) Jaga suhu udara ~1–2 K di atas suhu air untuk menekan penguapan. 3) Gunakan dehumidifier heat recovery.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suhu air 28 degC (p_ws = 3,78 kPa) dan udara ruang 29 degC, 55% RH (p_w = 2,20 kPa), gradien tekanan uap tetap besar sehingga penguapan berlangsung 24 jam penuh. Latihan: mengapa suhu udara kolam renang tidak sebaiknya jauh lebih dingin dari suhu air? (Kunci: memperbesar beda tekanan uap sehingga evaporasi melonjak dan perenang kedinginan.)</p>
  <h4>Batas Cakupan</h4><p>Pemilihan bahan anti-korosi klorin di ducting dibahas pada standar mekanikal gedung.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep beda tekanan uap (Bab 1B) dan risiko kondensasi selubung kaca (Bab 2B).</p>
  <h4>Kesalahan umum</h4><p>Mencampur udara ruang kolam yang lembap dengan udara luar dingin musim hujan hingga memicu kabut (fogging).</p>
  </details>
  <details>
  <summary><h3>C. Museum, Perpustakaan, dan Ruang Arsip</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15C adalah penguasaan teknis tentang museum, perpustakaan, dan ruang arsip untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menekankan kestabilan perubahan RH harian (<= ±5% RH/hari) untuk mencegah penyusutan dan keretakan kayu, kertas, maupun kanvas lukisan.</p>
  <h4>Poin bahasan</h4><p>Pembahasan museum, perpustakaan, dan ruang arsip meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Material higroskopis bereaksi langsung terhadap fluktuasi RH dan T_dp sepanjang siklus siang–malam.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan batas setel konservasi (umumnya 20–22 degC, 45%–50% RH). 2) Rancang sistem HVAC kontinu 24/7 dengan kontrol PID stabil. 3) Pasang logger terkalibrasi independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Kertas tua menyerap air saat RH > 60% dan menjadi rapuh saat RH < 35%. Latihan: apa bahaya mematikan sistem kontrol kelembapan arsip pada akhir pekan? (Kunci: siklus kelembapan naik–turun mempercepat deformasi dan pertumbuhan jamur pada koleksi.)</p>
  <h4>Batas Cakupan</h4><p>Standar pencahayaan UV dan kualitas gas polutan berada di disiplin konservasi museum.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas psikrometri Bab 6E ke perlindungan aset bernilai tinggi.</p>
  <h4>Kesalahan umum</h4><p>Mengubah setpoint malam hari (night setback) secara drastis pada gedung museum.</p>
  </details>
  <details>
  <summary><h3>D. Ruang Kering Industri (Baterai Litium &amp; Farmasi Tablet)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15D adalah penguasaan teknis tentang ruang kering industri (baterai litium &amp; farmasi tablet) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan kebutuhan titik embun ekstrem rendah (T_dp = -30 hingga -40 degC) yang hanya dapat dicapai oleh dehumidifikasi desikan bertahap.</p>
  <h4>Poin bahasan</h4><p>Pembahasan ruang kering industri (baterai litium &amp; farmasi tablet) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada T_dp = -40 degC, rasio kelembapan W turun jauh di bawah 0,1 g/kg_da.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung beban infiltrasi uap air melalui pintu/personel (sangat dominan!). 2) Pasang unit desikan ganda (pre-cooling + rotor desikan regenerasi tinggi). 3) Kendalikan tekanan positif ketat.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu orang pekerja bernapas dan berkeringat di dry room menyumbang puluhan gram uap air per jam yang dapat merusak seluruh produksi baterai. Latihan: mengapa pintu airlock mutlak diperlukan pada dry room? (Kunci: mencegah infiltrasi udara luar ber-T_dp +26 degC masuk seketika.)</p>
  <h4>Batas Cakupan</h4><p>Kinetika reaksi elektrolit litium dengan uap air ada di bidang Kimia (07).</p>
  <h4>Keterkaitan</h4><p>Ekstrem bawah dari rentang aplikasi grafik psikrometri ASHRAE.</p>
  <h4>Kesalahan umum</h4><p>Mengira koil refrigerasi bertingkat dapat menggantikan desikan pada T_dp = -40 degC.</p>
  </details>
  <details>
  <summary><h3>E. Pendinginan Ruang Data Center (ASHRAE TC 9.9)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15E adalah penguasaan teknis tentang pendinginan ruang data center (ashrae tc 9.9) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menunjukkan pergeseran desain data center modern ke rentang suhu lebih hangat (18–27 degC) dan rentang RH lebar (hingga 60% RH) untuk penghematan energi.</p>
  <h4>Poin bahasan</h4><p>Pembahasan pendinginan ruang data center (ashrae tc 9.9) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas rekomendasi ASHRAE TC 9.9 kelas A1–A4 menekankan kombinasi T_dp (5,5–15 degC) dan RH maksimum (60%–80%).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan kelas lingkungan perangkat server. 2) Hindari overcooling di bawah 20 degC. 3) Manfaatkan pendinginan ekonomis (free cooling) bila entalpi udara luar memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan suhu udara masuk rak server dari 20 degC menjadi 25 degC memangkas konsumsi energi pendinginan secara signifikan tanpa melanggar batas aman TC 9.9. Latihan: sebutkan dua risiko bila kelembapan data center terlalu rendah (<20% RH). (Kunci: pelepasan listrik statis/ESD yang dapat merusak papan sirkuit.)</p>
  <h4>Batas Cakupan</h4><p>Topologi lorong panas/dingin dan pendinginan cair (liquid cooling) berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi contoh beban sensibel murni pada Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Menjaga seluruh ruang server tetap 18 degC, 50% RH sepanjang tahun tanpa meninjau panduan TC 9.9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Komisioning, Audit, dan Pemecahan Masalah Psikrometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan panduan praktis mendiagnosis anomali kelembapan dan kapasitas di lapangan menggunakan neraca psikrometri.</p>
  <details>
  <summary><h3>A. Uji Keseimbangan Energi Udara vs Sisi Air (Air-Side vs Water-Side)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16A adalah penguasaan teknis tentang uji keseimbangan energi udara vs sisi air (air-side vs water-side) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip memverifikasi keandalan pengukuran dengan membandingkan Q_air = m_da*(h_1 - h_2) terhadap Q_water = m_w*c_p*(T_wr - T_ws).</p>
  <h4>Poin bahasan</h4><p>Pembahasan uji keseimbangan energi udara vs sisi air (air-side vs water-side) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi uji lapangan yang baik: selisih |Q_air - Q_water| / Q_avg <= 10%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur aliran dan suhu air chilled water (CHWS/CHWR). 2) Ukur laju aliran udara dan kondisi (T_db, RH/T_wb) di hulu–hilir koil. 3) Bandingkan kedua nilai daya tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Q_air = 65,7 kW dan Q_water = 62,0 kW, selisihnya 5,8% (lulus). Bila Q_air = 65 kW tetapi Q_water = 40 kW, terdapat kebocoran sensor atau bypass udara tak terukur. Latihan: sebutkan dua penyebab Q_water jauh lebih kecil daripada Q_air. (Kunci: laju aliran air lebih rendah dari desain atau kesalahan kalibrasi sensor suhu air.)</p>
  <h4>Batas Cakupan</h4><p>Prosedur Balancing (TAB) lengkap jaringan air dan saluran dibahas di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan ketidakpastian RSS (Bab 7D) dan rumus daya koil (Bab 8C).</p>
  <h4>Kesalahan umum</h4><p>Menerima laporan komisioning AHU yang hanya mencantumkan suhu udara keluar tanpa pembacaan kelembapan.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis Keluhan 'Ruangan Dingin Tetapi Lembap (Clammy)'</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16B adalah penguasaan teknis tentang diagnosis keluhan 'ruangan dingin tetapi lembap (clammy)' untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menggunakan plot diagram psikrometri untuk mengidentifikasi penyebab RH tinggi (>65%) pada suhu ruang 22–23 degC.</p>
  <h4>Poin bahasan</h4><p>Pembahasan diagnosis keluhan 'ruangan dingin tetapi lembap (clammy)' meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Akar masalah umum: koil oversized, kecepatan kipas terlalu tinggi (BF besar), atau infiltrasi udara luar tanpa dehumidifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur T_db dan RH ruang, udara suplai, serta udara luar. 2) Hitung SHR aktual koil. 3) Periksa apakah air chilled water masuk terlalu hangat (>10 degC) atau debit udara terlalu besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang 22,0 degC, 70% RH terasa pengap dan dingin; jika udara suplai hanya 16 degC, 85% RH, maka koil gagal menarik uap air. Latihan: apa langkah korektif cepat pertama untuk menurunkan RH ruang? (Kunci: turunkan kecepatan kipas/debit udara agar ADP koil turun atau periksa suhu pasok air dingin.)</p>
  <h4>Batas Cakupan</h4><p>Perbaikan katup modulasi kontrol DDC dibahas pada Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan gejala lapangan dengan teori ADP/BF (Bab 8A–8B).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan setpoint termostat ke 19 degC saat ruang terasa lembap sehingga keluhan dingin dan pemborosan justru memburuk.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis Penurunan Laju Dehumidifikasi pada Musim Hujan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16C adalah penguasaan teknis tentang diagnosis penurunan laju dehumidifikasi pada musim hujan untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip memetakan pergeseran titik udara campuran dan penurunan beban sensibel akibat cuaca hujan berkelembapan sangat tinggi.</p>
  <h4>Poin bahasan</h4><p>Pembahasan diagnosis penurunan laju dehumidifikasi pada musim hujan meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Saat cuaca mendung 26 degC/90% RH, W udara luar masih ~19,2 g/kg_da hampir sama dengan hari terik 35 degC/60% RH.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Plot kondisi udara luar saat hujan. 2) Cek nilai RSHR ruang yang anjlok. 3) Pastikan sistem ventilasi tidak otomatis meningkatkan debit OA saat cuaca sejuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Economizer berbasis suhu (dry-bulb economizer) yang aktif saat hujan 26 degC justru menyuntikkan uap air melimpah ke dalam gedung tropis! Latihan: jenis economizer apa yang lebih aman di iklim tropis? (Kunci: enthalpy-based economizer.)</p>
  <h4>Batas Cakupan</h4><p>Logika economizer penuh berada di sistem kontrol BAS/DDC (Buku 54).</p>
  <h4>Keterkaitan</h4><p>Aplikasi nyata kesalahan logika berbasis T_db semata.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan dry-bulb economizer di Indonesia pada jam pagi yang sejuk namun ber-RH 90%.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Infiltrasi Udara Luar Tidak Terkontrol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16D adalah penguasaan teknis tentang deteksi infiltrasi udara luar tidak terkontrol untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menggunakan perbandingan nilai W udara dalam vs udara koridor/luar sebagai pelacak (tracer) alami kebocoran pintu dan jendela.</p>
  <h4>Poin bahasan</h4><p>Pembahasan deteksi infiltrasi udara luar tidak terkontrol meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika W_room >> W_supply tanpa sumber uap dalam ruang, infiltrasi udara lembap luar pasti terjadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur W tepat di diffuser suplai dan di tengah ruangan. 2) Bila selisih (W_room - W_supply) jauh melebihi beban laten penghuni, inspeksi seal pintu dan tekanan gedung.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang kantor dengan tekanan negatif menyedot udara lobi panas lembap (W = 19 g/kg_da) lewat celah bawah pintu sehingga RH ruang terus di atas 65%. Latihan: bagaimana cara mencegah infiltrasi udara lembap ke dalam gedung ber-AC? (Kunci: jaga tekanan ruangan sedikit positif terhadap luar.)</p>
  <h4>Batas Cakupan</h4><p>Pengukuran kebocoran blower-door gedung dibahas dalam audit selubung bangunan.</p>
  <h4>Keterkaitan</h4><p>Menggunakan rasio kelembapan W sebagai indikator konservasi massa langsung.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan kapasitas koil AHU saat masalah sebenarnya berasal dari pintu darurat yang selalu diganjal terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Pemeliharaan Preventif Terkait Psikrometri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16E adalah penguasaan teknis tentang daftar periksa pemeliharaan preventif terkait psikrometri untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menyusun inspeksi berkala komponen yang langsung memengaruhi titik kondisi udara: filter, sirip koil, P-trap, damper, dan sensor RH.</p>
  <h4>Poin bahasan</h4><p>Pembahasan daftar periksa pemeliharaan preventif terkait psikrometri meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Filter kotor menurunkan aliran udara (bisa membekukan koil DX); sirip koil tersumbat menaikkan tahanan kalor dan menurunkan kapasitas laten.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa beda tekanan filter. 2) Bersihkan sirip koil dan baki kondensat secara terjadwal. 3) Uji kebocoran aliran balik damper udara segar dan kalibrasi sensor RH tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kotoran pada sirip evaporator dapat memangkas kapasitas perpindahan kalor 15%–25% sekaligus menaikkan konsumsi daya kipas. Latihan: mengapa baki kondensat kering perlu diisi air saat komisioning P-trap? (Kunci: agar segel air terbentuk sejak awal sehingga udara luar tidak terhisap masuk lewat pipa drain.)</p>
  <h4>Batas Cakupan</h4><p>Prosedur LOTO keselamatan kerja listrik dan mekanik tetap mengikuti SOP keselamatan fasilitas.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus operasional Bab 1–17 sebelum masuk ke otomasi komputasi (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembersihan baki kondensat sehingga lendir menyumbat pipa drain dan menyebabkan plafon bocor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Komputasi Psikrometri dengan Python dan Spreadsheet</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum formula perhitungan numerik siap pakai agar pembaca dapat mengotomatiskan verifikasi seluruh proses psikrometri.</p>
  <details>
  <summary><h3>A. Implementasi Fungsi Dasar Psikrometri di Python</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17A adalah penguasaan teknis tentang implementasi fungsi dasar psikrometri di python untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menyediakan struktur fungsi bersih untuk p_ws, W, h, v, T_dp, dan RH dengan argumen tekanan barometrik P yang fleksibel.</p>
  <h4>Poin bahasan</h4><p>Pembahasan implementasi fungsi dasar psikrometri di python meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta utama: P_0 = 101,325 kPa; R_da = 0,287042 kJ/(kg.K); 0,621945 = M_w/M_da; c_p,da = 1,006 kJ/(kg.K).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis fungsi p_ws(T_c) berbasis Tetens (atau Hyland–Wexler untuk akurasi tinggi). 2) Definisikan fungsi W, h, dan v berparameter P. 3) Lakukan unit test terhadap contoh terverifikasi di Bab 1–3.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji fungsi pada (24,0 degC, 50% RH, 101,325 kPa) wajib mengembalikan W = 9,29 g/kg_da, h = 47,80 kJ/kg_da, v = 0,8544 m3/kg_da, dan T_dp = 12,9 degC. Latihan: sebutkan pustaka Python open-source standar untuk psikrometri ASHRAE. (Kunci: PsychroLib.)</p>
  <h4>Batas Cakupan</h4><p>Fokus pada logika persamaan fisik, bukan pengembangan aplikasi GUI web penuh.</p>
  <h4>Keterkaitan</h4><p>Mengotomatiskan seluruh tabel perhitungan Bab 1 hingga Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan konstanta RH sebagai persen (50) bukan fraksi desimal (0,50) di dalam kode sehingga p_w meledak 100 kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Iterasi Numerik untuk Mencari Suhu Bola Basah (T_wb)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17B adalah penguasaan teknis tentang iterasi numerik untuk mencari suhu bola basah (t_wb) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjelaskan penyelesaian persamaan implisit untuk mencari T_wb dari pasangan (T_db, W) menggunakan metode biseksi atau Newton–Raphson.</p>
  <h4>Poin bahasan</h4><p>Pembahasan iterasi numerik untuk mencari suhu bola basah (t_wb) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan keseimbangan adiabatik jenuh menghubungkan h(T_db, W) dengan h_s(T_wb) dan selisih air cair (W_s(T_wb) - W)*h_f(T_wb).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan batas bawah T_dp dan batas atas T_db. 2) Lakukan biseksi untuk mencari T_wb yang menyamakan fungsi residu energi menjadi 0. 3) Hentikan saat toleransi |delta_T| < 1e-4 K.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 35,0 degC, 60% RH (T_dp = 26,1 degC), akar T_wb pasti berada di antara 26,1 dan 35,0 degC (konvergen mendekati 28,2 degC dalam ~15 iterasi biseksi). Latihan: mengapa T_dp <= T_wb <= T_db selalu berlaku? (Kunci: karena saturasi adiabatik menambah uap air sekaligus menurunkan suhu menuju jenuh.)</p>
  <h4>Batas Cakupan</h4><p>Untuk suhu di bawah 0 degC, gunakan fungsi entalpi es (h_sublimasi) di dalam loop iterasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi paket fungsi digital bila hanya tersedia sensor T_db dan RH.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan T_wb adalah rata-rata aritmetika antara T_db dan T_dp (hanya kebetulan mendekati pada RH sedang).</p>
  </details>
  <details>
  <summary><h3>C. Otomasi Pemetaan Kurva Proses di Matplotlib</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17C adalah penguasaan teknis tentang otomasi pemetaan kurva proses di matplotlib untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menggambarkan kurva kejenuhan RH 100%, keluarga kurva RH 20%–80%, dan garis proses segitiga R–O–M–S secara terprogram.</p>
  <h4>Poin bahasan</h4><p>Pembahasan otomasi pemetaan kurva proses di matplotlib meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Sumbu x = T_db (0–50 degC), sumbu y = W (0–30 g/kg_da); setiap titik proses diplot dengan penanda dan label entalpi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bangun vektor suhu 0–50 degC. 2) Hitung dan plot kurva W_s(T, P) untuk tiap nilai RH. 3) Tambahkan segmen garis R–O, titik M, dan panah M–S.</p>
  <h4>Contoh &amp; latihan</h4><p>Visualisasi terprogram langsung memperlihatkan apakah garis campuran R–O memotong area kabut di atas kurva RH 100%. Latihan: sumbu apa yang digambar sebagai garis horizontal di diagram psikrometri ASHRAE? (Kunci: rasio kelembapan W dan titik embun T_dp.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup antarmuka CAD/BIM Revit.</p>
  <h4>Keterkaitan</h4><p>Menyajikan visualisasi akurat untuk laporan desain rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Memakai rentang sumbu yang salah pada data suhu rendah atau tinggi sehingga titik proses terpotong di luar bingkai.</p>
  </details>
  <details>
  <summary><h3>D. Validasi Silang Lembar Kerja Spreadsheet</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17D adalah penguasaan teknis tentang validasi silang lembar kerja spreadsheet untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip membangun template cek cepat di Google Sheets/Excel berisi neraca massa dan energi koil dengan perlindungan input satuan.</p>
  <h4>Poin bahasan</h4><p>Pembahasan validasi silang lembar kerja spreadsheet meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan tegas antara sel input (T_db, RH, P, V_dot), sel antara (p_ws, p_w, W, h, v), dan sel output (Q_tot, Q_sen, Q_lat, SHR, m_cond).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Beri kode warna khusus pada sel input yang boleh diubah. 2) Kunci satuan di header kolom (degC, %, kPa, g/kg_da, kJ/kg_da). 3) Pasang uji otomatis agar RH <= 100% dan P > 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyalakan peringatan otomatis bila T_surf > T_dp + 1 K mencegah salah hitung kondensasi pada koil. Latihan: sebutkan satu keunggulan mengunci satuan pada header kolom spreadsheet. (Kunci: mencegah galat konversi g/kg vs kg/kg oleh pengguna lain.)</p>
  <h4>Batas Cakupan</h4><p>Bukan panduan pemrograman makro VBA tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Mempermudah kolaborasi tim konsultan mekanikal dan kontraktor.</p>
  <h4>Kesalahan umum</h4><p>Menulis angka konstanta mentah (hardcode) di dalam rumus panjang tanpa memisahkan parameter elevasi P.</p>
  </details>
  <details>
  <summary><h3>E. Studi Verifikasi Nilai Ekstrem (Sanity Check)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17E adalah penguasaan teknis tentang studi verifikasi nilai ekstrem (sanity check) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menjalankan skenario batas ekstrem (udara sangat kering 0% RH, udara jenuh 100% RH, dan suhu 0 degC) untuk memastikan kestabilan rumus.</p>
  <h4>Poin bahasan</h4><p>Pembahasan studi verifikasi nilai ekstrem (sanity check) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada RH = 0%: p_w = 0, W = 0, h = 1,006*T; pada RH = 100%: T_db = T_wb = T_dp.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Uji input batas bawah dan atas. 2) Pastikan tidak terjadi pembagian nol atau logaritma angka negatif (terutama saat menghitung T_dp pada RH = 0%). 3) Cek kesinambungan hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat RH = 0%, rumus T_dp dengan ln(p_w/0,61078) akan memicu kesalahan domain matematika jika tidak dilindungi cabang kondisi if p_w <= 0. Latihan: berapa entalpi udara kering murni (RH = 0%) pada T = 25 degC? (Kunci: 25,15 kJ/kg_da.)</p>
  <h4>Batas Cakupan</h4><p>Pengujian perangkat lunak produksi lengkap mengikuti standar rekayasa perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan kalkulator internal sebelum digunakan pada proyek komersial.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan rumus invers Tetens gagal (NaN/#NUM!) ketika pengguna memasukkan RH = 0%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Proyek Desain: Pengondisian Udara Gedung Tropis</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh keterampilan Buku 53 dalam satu studi kasus terpadu sebagai jembatan menuju Buku 54 (ducting, VAV, dan ventilasi).</p>
  <details>
  <summary><h3>A. Penetapan Basis Desain Iklim dan Ruang Target</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18A adalah penguasaan teknis tentang penetapan basis desain iklim dan ruang target untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip merumuskan pasangan kondisi desain udara luar tropis (Jakarta: 35,0 degC, 60% RH) dan target ruang nyaman (24,0 degC, 50% RH).</p>
  <h4>Poin bahasan</h4><p>Pembahasan penetapan basis desain iklim dan ruang target meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>OA: T = 35,0 degC, RH = 60%, W = 21,42 g/kg_da, h = 90,18 kJ/kg_da; RA/R: T = 24,0 degC, RH = 50%, W = 9,29 g/kg_da, h = 47,80 kJ/kg_da.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Verifikasi zona elevasi P proyek. 2) Pilih data cuaca puncak ASHRAE sesuai persentil desain (0,4% atau 1%). 3) Pastikan target ruang memenuhi zona kenyamanan ASHRAE 55-2023.</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih entalpi luar–dalam Jakarta sebesar 42,38 kJ/kg_da (lebih dari separuhnya berasal dari beda rasio kelembapan 12,13 g/kg_da). Latihan: mengapa data cuaca persentil 0,4% atau 1% dipakai alih-alih rekor suhu tertinggi sepanjang masa? (Kunci: untuk menghindari oversizing sistem yang boros biaya dan buruk di beban parsial.)</p>
  <h4>Batas Cakupan</h4><p>Data klimatologi statistik lengkap >9.000 stasiun mengacu pada suplemen cuaca ASHRAE Fundamentals.</p>
  <h4>Keterkaitan</h4><p>Mengikat seluruh parameter kanonik dari Bab 1 sampai Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Merancang AC gedung di Jakarta dengan asumsi udara luar kering 35 degC, 30% RH.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi Pencampuran dan Perhitungan Koil AHU</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18B adalah penguasaan teknis tentang integrasi pencampuran dan perhitungan koil ahu untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip mengerjakan perhitungan penuh mulai dari kotak pencampur 30% OA / 70% RA hingga kapasitas koil pendingin pada m_da = 2,5 kg_da/s.</p>
  <h4>Poin bahasan</h4><p>Pembahasan integrasi pencampuran dan perhitungan koil ahu meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>M: 27,35 degC, 56,7% RH, W = 12,93 g/kg_da, h = 60,52 kJ/kg_da; S: 13,0 degC, 90% RH, W = 8,39 g/kg_da, h = 34,25 kJ/kg_da.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung kondisi M dengan aturan campuran (Bab 10). 2) Tentukan Q_tot, Q_sen, Q_lat, dan SHR koil (Bab 8). 3) Hitung laju air kondensat m_cond untuk sistem drainase.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil lengkap proyek: Q_tot = 65,66 kW, Q_sen = 36,09 kW, Q_lat = 29,57 kW, SHR = 0,550, dan laju kondensat = 40,92 L/h. Latihan: berapa kapasitas pendinginan koil tersebut dalam satuan Ton Refrigerasi (1 TR = 3,517 kW)? (Kunci: 18,67 TR.)</p>
  <h4>Batas Cakupan</h4><p>Perhitungan penurunan tekanan jaringan pipa air dingin dan saluran udara dilanjutkan di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Sintesis langsung Bab 8, Bab 10, dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pemisahan kapasitas laten sehingga unit yang dibeli tidak mampu mengembunkan 40,9 L/h uap air.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi Opsi Penambahan ERV untuk Efisiensi Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18C adalah penguasaan teknis tentang evaluasi opsi penambahan erv untuk efisiensi energi untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip membandingkan kapasitas koil dasar tanpa ERV terhadap skenario pra-pengondisian udara segar memakai ERV (eps_t = 0,75).</p>
  <h4>Poin bahasan</h4><p>Pembahasan evaluasi opsi penambahan erv untuk efisiensi energi meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>m_da,o = 0,30 * 2,5 = 0,75 kg_da/s; penghematan entalpi per kg udara luar = 0,75 * 42,38 = 31,79 kJ/kg_da.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung aliran udara luar m_da,o. 2) Hitung penghematan Q_saved = m_da,o * eps_t * (h_o - h_r). 3) Kurangkan dari Q_tot awal untuk memperoleh kapasitas koil baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan ERV memangkas beban koil sebesar 0,75 * 31,79 = 23,84 kW sehingga Q_tot turun dari 65,66 kW menjadi 41,82 kW (-36,3%!). Latihan: hitung sisa beban koil jika efektivitas ERV hanya 0,60. (Kunci: 46,59 kW.)</p>
  <h4>Batas Cakupan</h4><p>Konsumsi daya kipas tambahan akibat jatuh tekan roda ERV wajib dihitung di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan nilai ekonomi pemulihan energi Bab 13 secara langsung pada kasus proyek.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan konsumsi daya kipas jika penukar kalor ERV yang dipilih bertekanan jatuh terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan Kinerja Beban Parsial dan Risiko Pengap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18D adalah penguasaan teknis tentang pemeriksaan kinerja beban parsial dan risiko pengap untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip menguji desain koil pada kondisi mendung/hujan tropis (27 degC, 85% RH) dan jam pagi hari untuk menjamin RH ruang tetap <= 60%.</p>
  <h4>Poin bahasan</h4><p>Pembahasan pemeriksaan kinerja beban parsial dan risiko pengap meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kondisi beban parsial, kontrol kelembapan menuntut pemantauan RH ruang bersamaan dengan T_db.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Plot kondisi udara luar beban parsial. 2) Hitung ulang RSHR dan GSHR. 3) Verifikasi apakah penyesuaian VFD kipas atau DOAS mampu menjaga T_dp suplai di bawah T_dp ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan RSHR jatuh ke 0,50 saat hujan deras, menurunkan debit kipas sebesar 20% menjaga permukaan koil tetap dingin dan kondensasi aktif. Latihan: mengapa pemeriksaan beban parsial penting selain beban puncak? (Kunci: karena sistem HVAC beroperasi pada beban parsial selama mayoritas jam dalam setahun.)</p>
  <h4>Batas Cakupan</h4><p>Strategi pengendalian DDC dan katup dua arah/tiga arah dibahas rinci di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 8F dan Bab 17C.</p>
  <h4>Kesalahan umum</h4><p>Menutup studi desain hanya pada kondisi jam puncak pukul 14.00 tanpa mengecek kondisi lembap pagi atau malam hari.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Menuju Desain Sistem Gedung (Buku 54)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18E adalah penguasaan teknis tentang jembatan menuju desain sistem gedung (buku 54) untuk analisis dan desain tata udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menerapkan prinsip merangkum seluruh output psikrometri (m_da, V_dot, Q_tot, Q_sen, Q_lat, T_s, T_dp) yang diserahkan ke tahap perhitungan ducting, VAV, dan ventilasi di Buku 54.</p>
  <h4>Poin bahasan</h4><p>Pembahasan jembatan menuju desain sistem gedung (buku 54) meliputi parameter utama, mekanisme fisik, penerapan operasional pada sistem tata udara, serta rujukan ke ASHRAE Handbook Fundamentals 2021 (SI) atau McQuiston dkk. (2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Data serah terima minimum: V_dot = 2,054 m3/s (pada v_s = 0,8216 m3/kg_da), Q_tot = 65,66 kW (atau 41,82 kW dengan ERV), kondensat = 40,92 L/h.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Susun tabel jadwal kapasitas (coil schedule) lengkap. 2) Pastikan seluruh angka bersatuan SI konsisten. 3) Rujuk ke Buku 54 untuk distribusi saluran udara, pemilihan kipas, dan standar ventilasi ASHRAE 62.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan jadwal koil lengkap dari psikrometri ini, insinyur HVAC di Buku 54 dapat langsung menentukan ukuran saluran utama (duct sizing) dan unit chiller. Latihan: sebutkan tiga besaran utama keluaran psikrometri yang dibutuhkan untuk merancang sistem distribusi udara di Buku 54. (Kunci: debit volumetrik suplai m3/s, suhu suplai T_s, dan beban total/sensibel koil kW.)</p>
  <h4>Batas Cakupan</h4><p>Seluruh perangkat keras distribusi udara (ducting, diffuser, VAV box, chiller, cooling tower) merupakan ranah Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menutup estafet Buku 53 secara tuntas menuju Buku 54 dalam rumpun Refrigerasi dan Tata Udara.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke gambar denah ducting tanpa menuntaskan perhitungan psikrometri dan kondensasi.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>ASHRAE (2021).</strong> <em>2021 ASHRAE Handbook — Fundamentals (SI Edition)</em>. Peachtree Corners, GA: American Society of Heating, Refrigerating and Air-Conditioning Engineers. ISBN <code>978-1-947192-90-4</code>. (Rujukan utama sifat termodinamika udara lembap, diagram psikrometri, dan standar perhitungan beban; edisi revisi 2025 telah menggantikan edisi 2021.)</li>
<li><strong>McQuiston, F. C., Parker, J. D., &amp; Spitler, J. D. (2005).</strong> <em>Heating, Ventilating, and Air Conditioning: Analysis and Design</em> (6th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN <code>978-0-471-47015-1</code>. (Rujukan utama analisis proses psikrometri, garis kondisi ruang, koil pendingin, dan pendinginan evaporatif.)</li>
<li><strong>ANSI/ASHRAE Standard 55-2023.</strong> <em>Thermal Environmental Conditions for Human Occupancy</em>. Peachtree Corners, GA: American Society of Heating, Refrigerating and Air-Conditioning Engineers. (Standar utama suhu operatif, PMV/PPD, batas kecepatan udara tinggi, dan model adaptif kenyamanan termal.)</li>
</ul>