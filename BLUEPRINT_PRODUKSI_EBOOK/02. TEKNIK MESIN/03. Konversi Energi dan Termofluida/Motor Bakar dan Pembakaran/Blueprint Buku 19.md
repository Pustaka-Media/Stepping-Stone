<h1>Bernapas Lebih Dalam: Turbocharger dan Supercharger</h1>

<p><strong>Identitas Buku:</strong> Bidang 02 (Teknik Mesin) &mdash; Cabang 03: Konversi Energi dan Termofluida &mdash; Rumpun: Motor Bakar dan Pembakaran &mdash; Blueprint Buku 19 (ID #180).</p>
<p><strong>Batas Cakupan:</strong> Membahas pengisian paksa (forced induction): alasan densitas udara dan rapat daya; arsitektur turbocharger (kompresor sentrifugal + turbin gas buang); prinsip tekanan boost dan efisiensi isentropik; intercooler; wastegate dan BOV/CBV; turbo lag, twin-scroll, sequential, dan VGT; supercharger (Roots, twin-screw, sentrifugal); perbandingan turbo vs super vs NA; turbocharger diesel dan marine; diagnosis lean/rich dan surge; serta pengaruh terhadap rasio kompresi efektif. <strong>TIDAK</strong> membahas aerodinamika/termodinamika internal bilah kompresor sentrifugal dan turbin gas buang (milik Buku 75 dan 79), emisi turbocharger (milik Buku 20), maupun engine management elektronik/ECU (milik Buku 22).</p>

<details>
<summary><h2>Daftar Bab Buku 19</h2></summary>
<ol>
  <li>Bab 1: Alasan Pengisian Paksa (Forced Induction) dan Densitas Udara (5 subbab)</li>
  <li>Bab 2: Arsitektur Dasar Turbocharger: Kompresor, Turbin, dan Poros (5 subbab)</li>
  <li>Bab 3: Prinsip Tekanan Boost, Temperatur Kompresi, dan Efisiensi Isentropik (5 subbab)</li>
  <li>Bab 4: Intercooler (Charge Air Cooler) dan Manajemen Termal Udara Masuk (5 subbab)</li>
  <li>Bab 5: Kendali Tekanan Boost: Wastegate dan Katup Pelepas (5 subbab)</li>
  <li>Bab 6: Turbo Lag, Sequential Turbo, Twin-Scroll, dan VGT (5 subbab)</li>
  <li>Bab 7: Supercharger Perpindahan Positif: Roots dan Twin-Screw (5 subbab)</li>
  <li>Bab 8: Supercharger Sentrifugal dan Perbandingan dengan Perpindahan Positif (5 subbab)</li>
  <li>Bab 9: Perbandingan Komprehensif: Turbocharger vs Supercharger vs NA (5 subbab)</li>
  <li>Bab 10: Pengaruh Pengisian Paksa terhadap Rasio Kompresi Efektif (5 subbab)</li>
  <li>Bab 11: Detonasi (Knock), Pre-Ignition, dan LSPI pada Mesin Turbo (5 subbab)</li>
  <li>Bab 12: Turbocharger Diesel Tugas Berat dan Marine (Kelautan) (5 subbab)</li>
  <li>Bab 13: Diagnosis Gangguan: Lean/Rich, Kebocoran, Surge, dan Overboost (5 subbab)</li>
  <li>Bab 14: Metodologi Pemilihan dan Pencocokan Turbocharger (Turbo Matching) (5 subbab)</li>
  <li>Bab 15: Instalasi, Fabrikasi Pipa, dan Manajemen Panas Ruang Mesin (5 subbab)</li>
  <li>Bab 16: Pengujian, Validasi, dan Penyetelan Awal di Dynamometer (5 subbab)</li>
  <li>Bab 17: Studi Kasus 1: Perancangan Pengisian Paksa Mesin Bensin Downsized 1,5 L (5 subbab)</li>
  <li>Bab 18: Studi Kasus 2: Turbocharging Mesin Diesel Kargo dan Kapal (6 subbab)</li>
  <li>Bab 19: Studi Kasus 3: Evaluasi Komparatif Sistem Performa &amp; Peta Jalan Lanjutan (6 subbab)</li>
</ol>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ol>
  <li>Heywood, J. B. (2018). <em>Internal Combustion Engine Fundamentals</em> (2nd ed.). McGraw-Hill Education. ISBN-13: 978-1260116106. URL: https://www.mheducation.com/highered/mhp/product/internal-combustion-engine-fundamentals-2e.html</li>
  <li>Watson, N., &amp; Janota, M. S. (1982). <em>Turbocharging the Internal Combustion Engine</em>. Palgrave / Macmillan. ISBN-13: 978-0333242902 (eBook: 978-1349040247). DOI: https://doi.org/10.1007/978-1-349-04024-7</li>
  <li>Stone, R. (2012). <em>Introduction to Internal Combustion Engines</em> (4th ed.). Red Globe Press / SAE International. ISBN-13: 978-0230576636 / 978-0768020847. URL: https://www.sae.org/books/introduction-internal-combustion-engines-fourth-edition-r-391</li>
  <li>Pulkrabek, W. W. (2003). <em>Engineering Fundamentals of the Internal Combustion Engine</em> (2nd ed.). Pearson. ISBN-13: 978-0131405707.</li>
</ol>
</details>

<details>
<summary><h2>Bab 1: Alasan Pengisian Paksa (Forced Induction) dan Densitas Udara</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan motivasi termodinamis dan rekayasa di balik peningkatan tekanan udara masuk untuk menaikkan rapat daya motor bakar tanpa memperbesar kapasitas silinder.</p>
  <details>
  <summary><h3>A. Keterbatasan Mesin Naturally Aspirated (NA) dan Massa Udara per Siklus</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa daya mesin NA dibatasi oleh jumlah oksigen yang dapat diisap pada tekanan atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju aliran massa udara teoritis mesin NA dan mengaitkannya dengan daya maksimum yang mungkin dicapai.</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan daya indikator dengan laju aliran massa udara ṁ_a, AFR, dan nilai kalor bahan bakar Q_LHV.</li><li>Efek tekanan atmosfer dan temperatur lingkungan terhadap rapat massa udara ρ = P/(R·T).</li><li>Konsep efisiensi volumetrik η_v pada mesin empat langkah NA.</li><li>Penurunan performa mesin NA pada dataran tinggi (altitude derating).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ṁ_a laju aliran massa udara (kg/s); ρ_a rapat massa udara (kg/m³); V_d volume langkah total (m³); N putaran poros engkol (rpm); η_v efisiensi volumetrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung laju aliran massa udara 4-langkah: (1) hitung ρ_a = P_a/(R_udara · T_a) dengan R_udara = 287 J/(kg·K); (2) hitung volume isap per detik V̇_d = V_d · (N/60)/2; (3) kalikan ṁ_a = η_v · ρ_a · V̇_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 4-langkah 2,0 L (V_d = 0,002 m³) berputar pada N = 4.000 rpm di kondisi permukaan laut (P = 101,3 kPa, T = 300 K) dengan η_v = 0,85. Rapat massa udara ρ_a = 101.300/(287×300) = 1,1765 kg/m³. Laju volume sapuan V̇_d = 0,002×(4.000/60)/2 = 0,06667 m³/s. Maka ṁ_a = 0,85×1,1765×0,06667 = 0,06667 kg/s (66,67 g/s). Latihan: hitung ulang ṁ_a pada ketinggian 2.000 m dengan P = 79,5 kPa dan T = 285 K.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas laju udara masuk dasar; analisis pembakaran stoikiometri terinci tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik berangkat kebutuhan pengisian paksa di Bab 1B dan perhitungan boost Bab 3. Sumber: Heywood (2018), Internal Combustion Engine Fundamentals, Bab 2; Pulkrabek (2003), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan penambahan bahan bakar saja dapat meningkatkan daya padahal oksigen dalam silinder sudah habis.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Tekanan Boost, Rapat Daya, dan BMEP</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi lonjakan Mean Effective Pressure (BMEP) akibat peningkatan rapat massa udara masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan peningkatan daya dan BMEP ketika tekanan absolut intake naik akibat pengisian paksa.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi Brake Mean Effective Pressure (BMEP) sebagai indikator beban silinder per satuan volume langkah.</li><li>Pengaruh densitas muatan udara terhadap BMEP dan torsi spesifik (N·m/L).</li><li>Mengapa kenaikan tekanan boost 100% tidak selalu menggandakan daya tepat 100% (pengaruh temperatur udara masuk, efisiensi volumetrik, dan kerugian pompa).</li><li>Perbandingan tipikal BMEP: NA bensin (0,9–1,2 MPa) vs turbo bensin (1,8–2,6 MPa).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>BMEP = (4π τ)/(V_d) atau (2 P_b)/(V_d · N/60) untuk mesin 4-langkah (Pa); P_abs tekanan absolut manifold (bar atau kPa); τ torsi poros (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi rasio densitas: DR = (P_2/P_1) · (T_1/T_2). Untuk efisiensi termal dan AFR tetap, rasio BMEP kira-kira sebanding dengan DR dikoreksi faktor efisiensi mekanis dan pemompaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 2,0 L NA menghasilkan torsi puncak 190 N·m pada 4.000 rpm, sehingga BMEP = 4π(190)/0,002 = 1.193.805 Pa ≈ 1,194 MPa. Jika pengisian paksa menaikkan densitas udara efektif sebesar DR = 1,55 dengan efisiensi tetap, torsi teoritis naik menjadi ≈ 294,5 N·m (BMEP ≈ 1,85 MPa). Latihan: hitung daya rem P_b (kW) pada 4.000 rpm untuk kedua kondisi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Estimasi orde pertama; kerugian gesekan mekanis dan detonasi dibahas pada Bab 11 dan Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan densitas udara Bab 1A ke target spesifikasi tekanan boost pada Bab 3. Sumber: Heywood (2018), Bab 2 &amp; Bab 6; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira tekanan boost gauge 1 bar selalu menggandakan daya tanpa memperhitungkan kenaikan temperatur kompresi udara.</p>
  </details>
  <details>
  <summary><h3>C. Downsizing dan Downspeeding untuk Efisiensi Bahan Bakar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana turbocharging memungkinkan mesin berkapasitas kecil menghasilkan daya setara mesin besar dengan rugi gesekan lebih rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan rugi gesekan relatif dan rugi pemompaan beban parsial antara mesin besar NA dan mesin kecil turbo.</p>
  <h4>Poin bahasan</h4><ul><li>Strategi downsizing: mengganti mesin 3,0 L NA dengan 1,5–2,0 L turbo berdaya puncak serupa.</li><li>Pengurangan rugi pemompaan (pumping loss) akibat bukaan katup gas lebih lebar pada beban kota.</li><li>Strategi downspeeding: memanfaatkan torsi tinggi di putaran rendah untuk rasio gigi lebih panjang.</li><li>Risiko pengayaan bahan bakar (enrichment) pada beban penuh tinggi yang menurunkan efisiensi turbo.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>BSFC Brake Specific Fuel Consumption (g/kWh); FMEP Friction Mean Effective Pressure (kPa); PMEP Pumping Mean Effective Pressure (kPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi downsizing: (1) samakan target daya puncak dan kurva torsi jalan; (2) bandingkan luas permukaan gesek piston/silinder dan berat blok; (3) periksa rasio beban parsial (BMEP kerja terhadap BMEP maksimum); (4) identifikasi apakah enrichment pelindung termal aktif pada kecepatan jelajah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah sedan membutuhkan daya 25 kW pada 2.000 rpm saat melaju 100 km/jam. Mesin 3,0 L NA bekerja pada BMEP = 25.000 / (0,003 × (2.000/60)/2) = 500 kPa (sekitar 45% beban maksimum, rugi pencekikan throttle besar). Mesin 1,5 L turbo bekerja pada BMEP = 1.000 kPa (throttle jauh lebih terbuka, rugi pemompaan lebih kecil). Latihan: hitung BMEP kerja mesin 1,2 L pada kebutuhan daya dan putaran yang sama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip efisiensi mekanis downsizing; optimasi emisi NOx dan partikulat berada di Buku 20.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan motivasi ekonomi bahan bakar dengan pemilihan jenis charging di Bab 1E. Sumber: Heywood (2018), Bab 1 &amp; Bab 15; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin turbo kecil selalu lebih irit pada semua kondisi beban, termasuk saat berkendara agresif pada boost penuh.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi Ketinggian (Altitude Recovery) dan Iklim Tropis</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis keuntungan pengisian paksa pada kendaraan tambang, pegunungan, kapal, dan pembangkit listrik dataran tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seberapa besar kenaikan rasio tekanan dibutuhkan untuk memulihkan daya permukaan laut pada ketinggian tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Penurunan tekanan udara standar ISA sekitar 11% per 1.000 m ketinggian awal.</li><li>Turbocharger menaikkan putaran porosnya otomatis untuk mengimbangi rapat massa udara tipis.</li><li>Bahaya overspeed roda kompresor pada ketinggian ekstrem jika batas putaran tidak dikontrol.</li><li>Pengaruh temperatur ambien tinggi (35–40 °C) di iklim tropis terhadap batas knock dan intercooling.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P_alt tekanan atmosfer pada ketinggian h; Π_c = P_2/P_1 rasio tekanan kompresor; N_tc putaran poros turbocharger (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio tekanan pemulihan: Π_req = P_SL / P_alt (untuk menjaga tekanan absolut intake sama dengan permukaan laut), kemudian periksa apakah Π_req × (boost nominal) masih di dalam batas keselamatan turbin/kompresor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lokasi tambang berketinggian 3.000 m (P_alt ≈ 70,1 kPa), mesin NA kehilangan sekitar (1 − 70,1/101,3) = 30,8% densitas udara (jika temperatur tetap). Agar turbocharger memulihkan tekanan 101,3 kPa sebelum masuk silinder, dibutuhkan rasio tekanan minimum Π_req = 101,3/70,1 = 1,445. Jika mesin normalnya bekerja di boost absolut 2,0 bar (200 kPa), maka rasio tekanan naik menjadi 200/70,1 = 2,85. Latihan: hitung rasio tekanan jika mesin harus menghasilkan 220 kPa absolut di ketinggian P_alt = 80 kPa.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dampak ketinggian dan temperatur ambien pada mesin darat/kelautan; turbocharging pesawat piston ketinggian ekstrem tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar aplikasi diesel berat dan kelautan di Bab 12. Sumber: Watson &amp; Janota (1982), Turbocharging the Internal Combustion Engine, Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fakta bahwa turbin berputar lebih kencang pada dataran tinggi sehingga mendekati batas kecepatan keliling maksimum roda kompresor.</p>
  </details>
  <details>
  <summary><h3>E. Taksonomi Sistem Pengisian Paksa: Turbo, Super, dan Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Memetakan klasifikasi utama sistem pengisian paksa berdasarkan sumber tenaga penggeraknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan prinsip penggerak gas buang (turbocharger), penggerak poros engkol (supercharger), dan kombinasi twin-charging/e-turbo.</p>
  <h4>Poin bahasan</h4><ul><li>Turbocharger: memanfaatkan entalpi gas buang yang terbuang melalui turbin dan kompresor sentrifugal.</li><li>Supercharger mekanis: digerakkan sabuk/roda gigi dari poros engkol (Roots, twin-screw, sentrifugal).</li><li>Twin-charging: kombinasi supercharger (torsi bawah instan) dan turbocharger (efisiensi puncak atas).</li><li>Electric turbocharger / e-booster 48 V sebagai pengisi celah turbo lag modern.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P_comp daya yang dibutuhkan kompresor (kW); P_turb daya yang dipasok turbin gas buang (kW); P_parasitic beban poros engkol pada supercharger.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi sistem: (1) cek sumber daya penggerak (poros engkol vs gas buang vs motor listrik); (2) cek prinsip kompresi (perpindahan positif vs dinamik/sentrifugal); (3) cocokkan dengan profil respons transien dan efisiensi bahan bakar target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 2,0 L yang membutuhkan daya kompresor P_comp = 12 kW untuk boost 1,0 bar gauge pada 5.000 rpm. Pada supercharger mekanis dengan efisiensi sabuk-penggerak 95%, daya 12/0,95 = 12,63 kW diambil langsung dari poros engkol sehingga mengurangi daya bersih poros. Pada turbocharger, daya 12 kW diekstrak dari energi gas buang sisa, meski tetap menimbulkan sedikit kenaikan tekanan balik gas buang (backpressure). Latihan: sebutkan satu keunggulan utama supercharger mekanis dibanding turbocharger tunggal.</p>
  <h4>Batas Cakupan</h4><p>Pengantar taksonomi; rincian mekanis masing-masing tipe dibahas pada Bab 2, 7, 8, dan 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan untuk seluruh isi Buku 19. Sumber: Heywood (2018), Bab 6; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyebut turbocharger 'gratis energi' tanpa memperhitungkan kerugian tekanan balik gas buang (exhaust backpressure) pada langkah buang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Arsitektur Dasar Turbocharger: Kompresor, Turbin, dan Poros</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah susunan mekanis unit turbocharger otomotif dan industri tanpa masuk ke derivasi aerodinamika fluida internal mendalam (cakupan Buku 75 dan 79).</p>
  <details>
  <summary><h3>A. Anatomi Unit Turbocharger: Sisi Dingin, Sisi Panas, dan CHRA</h3></summary>
  <p><strong>Catatan:</strong> Mengenali komponen fisik utama turbocharger beserta fungsi dan material dasar masing-masing bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan komponen utama turbocharger dan menjelaskan beban termal serta mekanis pada sisi dingin dan sisi panas.</p>
  <h4>Poin bahasan</h4><ul><li>Sisi dingin (kompresor): rumah kompresor aluminium cor, roda kompresor (aluminium billet/cast atau titanium), diffuser tanpa sudu.</li><li>Sisi panas (turbin): rumah turbin besi cor ulet Ni-Resist atau baja tahan panas, roda turbin superalloy berbasis nikel (Inconel 713C).</li><li>CHRA (Center Housing Rotating Assembly): rumah bantalan besi cor berpendingin oli/air, poros turbin, cincin penyekat tipe piston ring.</li><li>Perbedaan temperatur kerja ekstrem antara sisi kompresor (~100–200 °C) dan sisi turbin (750–1.050 °C pada mesin bensin).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>CHRA Center Housing Rotating Assembly; A/R rasio luas penampang terhadap jari-jari pusat saluran rumah turbin/kompresor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur inspeksi visual unit CHRA: (1) periksa gerak aksial poros (normalnya sangat kecil, &lt; 0,05–0,10 mm sesuai spesifikasi pabrikan); (2) periksa gerak radial (boleh ada kelonggaran film oli kecil tetapi bilah tidak boleh menyentuh dinding rumah); (3) periksa tanda karbonisasi oli atau kebocoran sisi dingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika roda kompresor berdiameter 50 mm berputar pada kecepatan 150.000 rpm (2.500 putaran/s), kecepatan keliling ujung bilahnya mencapai U_tip = π · D · n = π × 0,050 × 2.500 = 392,7 m/s (melampaui kecepatan suara di udara dingin ≈ 343 m/s). Karena gaya sentrifugal sebanding dengan ω²r, sedikit saja ketidakseimbangan massa atau benturan benda asing dapat merusak CHRA seketika. Latihan: hitung kecepatan keliling U_tip jika diameter roda 60 mm pada 120.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada anatomi mekanis dan inspeksi komponen; analisis aliran 3-D kompresor dan turbin berada di Buku 79 dan Buku 75.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar sebelum membahas kesetimbangan daya poros di Subbab C. Sumber: Watson &amp; Janota (1982), Bab 2–3; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan atau memutar roda turbocharger kering dengan udara bertekanan tinggi tanpa aliran oli sehingga merusak bantalan jurnal.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Bantalan Jurnal, Bantalan Bola, dan Pelumasan/Pendinginan</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa sistem pelumasan dan pendinginan sangat menentukan umur pakai turbocharger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan keunggulan dan kebutuhan teknis bantalan jurnal mengambang (floating journal bearing) vs bantalan bola keramik.</p>
  <h4>Poin bahasan</h4><ul><li>Bantalan jurnal mengambang: dua lapisan film oli (luar dan dalam), sangat murah dan tahan beban kejut, tetapi rugi gesekan lebih tinggi di putaran rendah.</li><li>Bantalan bola kontak sudut (ball bearing CHRA): rugi gesekan jauh lebih kecil, spool-up 10–20% lebih cepat, kebutuhan aliran oli lebih kecil (menggunakan restrictor).</li><li>Fenomena oil coking (karbonisasi oli) saat mesin panas dimatikan mendadak tanpa sirkulasi air pendingin.</li><li>Peran pendingin air (coolant jacket) menggunakan prinsip termosifon alami pasca-shutdown.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P_oil tekanan oli pasokan (bar); Q_oil laju aliran oli (L/min); T_coking ambang suhu mulai terurainya oli mineral (~200–250 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur commissioning pasca-pasang turbo baru: (1) pastikan saluran balik oli miring ke bawah tanpa hambatan ke karter; (2) isi oli awal ke lubang suplai CHRA (pre-lube); (3) putar mesin tanpa pengapian/injeksi (crank) hingga tekanan oli terbaca di sensor sebelum menyalakan penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbocharger bantalan jurnal membutuhkan tekanan oli kerja nominal sekitar 2,5–4,0 bar pada putaran kerja menengah, dengan ukuran saluran balik (drain) jauh lebih besar (diameter dalam ≥ 14–19 mm) dibanding saluran masuk (4–6 mm) karena oli keluar dalam bentuk busa tanpa tekanan. Jika saluran balik tertekuk, tekanan menumpuk di CHRA dan memaksa oli merembes melewati cincin penyekat ke pipa knalpot/intake (asap biru). Latihan: sebutkan 2 penyebab utama oil coking pasca-pengendaraan beban berat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan persamaan Reynolds hidrodinamika bantalan secara mendalam (cakupan rumpun Tribologi).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan anatomi CHRA Subbab A dengan prosedur diagnosis kebocoran oli Bab 13. Sumber: Watson &amp; Janota (1982), Bab 2; Heywood (2018), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasang restrictor oli berlubang terlalu kecil pada turbo bantalan jurnal yang seharusnya memerlukan aliran oli deras untuk pendinginan.</p>
  </details>
  <details>
  <summary><h3>C. Kesetimbangan Daya dan Putaran Poros Turbocharger</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan dasar kopling mekanis antara energi gas buang yang diserap turbin dan daya yang dipakai kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung putaran kerja tunak atau laju aliran kerja dari persamaan kesetimbangan daya poros turbocharger.</p>
  <h4>Poin bahasan</h4><ul><li>Tidak ada hubungan mekanis antara poros turbo dan poros engkol; kopling sepenuhnya melalui aliran gas.</li><li>Persamaan daya kompresor: P_c = ṁ_a · c_pa · (T_2 − T_1).</li><li>Persamaan daya turbin: P_t = ṁ_e · c_pe · (T_3 − T_4) dengan ṁ_e = ṁ_a + ṁ_f.</li><li>Kesetimbangan tunak: η_m · P_t = P_c (η_m efisiensi mekanis bantalan CHRA).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ṁ_a, ṁ_e laju aliran massa udara dan gas buang (kg/s); c_pa ≈ 1,005 kJ/(kg·K), c_pe ≈ 1,15 kJ/(kg·K); η_m efisiensi mekanis (~0,90–0,98).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung kesetimbangan: (1) hitung daya kompresor P_c dari kenaikan temperatur aktual ΔT_c = T_2 − T_1; (2) bagi dengan η_m untuk memperoleh daya turbin wajib P_t = P_c/η_m; (3) hitung penurunan temperatur gas buang ΔT_t = P_t/(ṁ_e · c_pe).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin menyedot ṁ_a = 0,10 kg/s udara masuk pada T_1 = 300 K dan keluar kompresor pada T_2 = 405 K (ΔT_c = 105 K). Daya kompresor adalah P_c = 0,10×1,005×105 = 10,55 kW. Dengan η_m = 0,95, turbin wajib memasok P_t = 10,55/0,95 = 11,11 kW. Bila AFR = 14,7 sehingga ṁ_e = 0,10×(1+1/14,7) = 0,1068 kg/s dan c_pe = 1,15 kJ/(kg·K), maka penurunan temperatur melintasi turbin adalah ΔT_t = 11,11/(0,1068×1,15) = 90,4 K. Latihan: hitung ΔT_t bila mesin diesel bekerja lebih kurus pada AFR = 25.</p>
  <h4>Batas Cakupan</h4><p>Analisis termodinamika kontrol volume tingkat sistem; profil kecepatan bilah turbin/kompresor dibahas di Buku 79 dan Buku 75.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan hitungan menuju prinsip tekanan boost di Bab 3. Sumber: Heywood (2018), Bab 6; Watson &amp; Janota (1982), Bab 1 &amp; Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai kalor jenis udara dingin c_pa = 1,005 kJ/(kg·K) untuk gas buang panas padahal nilai c_pe gas buang jauh lebih tinggi (~1,15 kJ/(kg·K)).</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Rasio Geometri Rumah Turbin (A/R) terhadap Karakteristik Spool</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana ukuran saluran masuk rumah turbin mengubah karakter torsi putaran bawah vs daya puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi dampak memperbesar atau memperkecil A/R turbin terhadap kecepatan spool-up dan tekanan balik gas buang.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi A/R: luas penampang saluran volute (A) dibagi jari-jari dari sumbu poros ke titik berat penampang tersebut (R).</li><li>A/R kecil: kecepatan gas masuk roda turbin tinggi → spool-up cepat dan torsi kuat di rpm rendah, tetapi memicu tekanan balik tinggi di rpm atas.</li><li>A/R besar: kapasitas aliran besar dan backpressure rendah di rpm puncak → daya tinggi, tetapi turbo lag lebih panjang di rpm rendah.</li><li>Konsep housing T25, T3, T4, dan V-band dalam praktik pemilihan turbo.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>A luas penampang kritis volute (mm² atau in²); R jarak sentroid penampang ke sumbu poros (mm atau in); A/R rasio geometris (satuan panjang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan pemilihan A/R turbin: (1) aplikasi harian/reli yang mengutamakan respons putaran bawah → pilih A/R lebih kecil (mis. 0,48–0,64); (2) aplikasi balap lintasan panjang atau beban puncak konstan → pilih A/R lebih besar (mis. 0,82–1,06); (3) periksa rasio tekanan balik P_3/P_2 agar tetap idealnya ≤ 1,5–2,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah rumah turbin memiliki luas leher A = 16,0 cm² dan jari-jari sentroid R = 25,0 cm, maka rasio A/R = 16,0/25,0 = 0,64 cm. Jika A diperkecil menjadi 12,0 cm² dengan R tetap, maka A/R turun menjadi 0,48 cm, sehingga kecepatan masuk gas naik sebesar 16/12 = 1,33 kali (mempercepat spool awal). Latihan: sebutkan kerugian utama jika A/R diperkecil berlebihan pada mesin yang sering berputar di redline.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perilaku praktis pemilihan A/R sistem; simulasi CFD saluran volute berada di Buku 79.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemahaman sebelum membahas twin-scroll dan VGT pada Bab 6. Sumber: Stone (2012), Bab 10; Watson &amp; Janota (1982), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka A/R antar-pabrikan tanpa memperhatikan perbedaan satuan (cm vs inci) atau ukuran diameter roda turbin.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan Peta Kompresor (Compressor Map) Dasar dalam Pemilihan Unit</h3></summary>
  <p><strong>Catatan:</strong> Membaca daerah operasi aman pada peta kompresor untuk menghindari surge dan choke.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memplot satu titik beban mesin (laju aliran udara terkoreksi dan rasio tekanan) ke atas peta kompresor.</p>
  <h4>Poin bahasan</h4><ul><li>Sumbu peta kompresor: laju aliran massa terkoreksi ṁ_corr vs rasio tekanan Π_c = P_2/P_1.</li><li>Garis efisiensi isentropik pulau-pulau (efficiency islands), garis kecepatan putaran poros konstan.</li><li>Batas kiri: garis surge (aliran berbalik/pulsasi merusak bantalan dan bilah).</li><li>Batas kanan: garis choke (aliran sonik terhambat, efisiensi jatuh tajam dan suhu udara melonjak).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Π_c = P_2/P_1 rasio tekanan total absolut; ṁ_corr = ṁ_a √(T_1/T_ref)/(P_1/P_ref) laju aliran terkoreksi (kg/s atau lb/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur plotting 4 langkah: (1) hitung ṁ_a pada beberapa titik putaran (2.000, 4.000, 6.000 rpm); (2) hitung rasio tekanan target Π_c = (P_atm + P_boost − ΔP_filter)/P_atm; (3) koreksi ke suhu/tekanan standar peta; (4) pastikan kurva operasi seluruhnya berada di dalam pulau efisiensi ≥ 65–72% dan jauh dari garis surge.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin berkebutuhan udara puncak ṁ_a = 0,20 kg/s pada kondisi standar (T_1 = 298 K, P_1 = 101,3 kPa) dengan rugi filter ΔP_filter = 3 kPa, dan tekanan boost absolut target P_2 = 200 kPa. Maka tekanan masuk kompresor adalah P_1,c = 101,3 − 3 = 98,3 kPa, sehingga rasio tekanan kerja Π_c = 200/98,3 = 2,035. Jika peta kompresor menunjukkan garis surge pada ṁ = 0,08 kg/s dan choke pada ṁ = 0,26 kg/s pada Π_c = 2,0, titik kerja 0,20 kg/s berada aman di dekat efisiensi puncak. Latihan: hitung ulang Π_c bila filter udara kotor menyebabkan ΔP_filter naik ke 12 kPa.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan terapan peta kompresor untuk pencocokan mesin; penurunan kurva karakteristik fluida kompresor ada di Buku 75.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi perancangan intercooler Bab 4 dan diagnosis surge Bab 13. Sumber: Heywood (2018), Bab 6; Watson &amp; Janota (1982), Bab 2 &amp; Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rugi tekan filter udara dan intercooler saat menghitung rasio tekanan Π_c yang harus dihasilkan kompresor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Prinsip Tekanan Boost, Temperatur Kompresi, dan Efisiensi Isentropik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah konvensi pengukuran tekanan boost (gauge vs absolut), kenaikan temperatur akibat kompresi adiabatik tak ideal, dan hubungannya dengan densitas muatan udara.</p>
  <details>
  <summary><h3>A. Tekanan Boost Gauge vs Tekanan Absolut Manifold (MAP)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerancuan umum antara pembacaan boost gauge dengan tekanan absolut dalam perhitungan rasio tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi satuan tekanan (bar, psi, kPa) antara gauge dan absolut untuk perhitungan kompresor.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi tekanan absolut P_abs = P_gauge + P_atm.</li><li>Tekanan vakum pada mesin bensin beban parsial (katup gas sebagian tertutup).</li><li>Konversi praktis: 1 bar = 100 kPa ≈ 14,504 psi; tekanan atmosfer standar = 1,013 bar (14,696 psi).</li><li>Mengapa rasio tekanan kompresor Π_c selalu dihitung dengan tekanan absolut, bukan gauge.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P_abs tekanan absolut (kPa/bar/psi); P_boost tekanan gauge positif di atas atmosfer; P_atm tekanan atmosfer lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi: (1) pastikan apakah pembacaan berupa gauge (relatif) atau absolut (MAP); (2) tambahkan P_atm bila berbentuk gauge; (3) hitung Π_c = (P_2,abs)/(P_1,abs).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah boost gauge menunjukkan +1,2 bar (≈ 17,4 psi) di permukaan laut (P_atm = 1,013 bar). Tekanan absolutnya adalah P_2,abs = 1,2 + 1,013 = 2,213 bar, sehingga rasio tekanan kompresor (bila P_1 = 1,013 bar tanpa rugi filter) adalah Π_c = 2,213/1,013 = 2,185. Jika boost diturunkan menjadi +0,6 bar, maka Π_c = 1,613/1,013 = 1,592. Latihan: konversi boost +15 psi di ketinggian P_atm = 13,0 psi menjadi Π_c.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konvensi satuan dan perhitungan dasar boost; kalibrasi sensor MAP elektronik berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar wajib untuk rumus temperatur keluar kompresor di Subbab B. Sumber: Pulkrabek (2003), Bab 2; Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membagi langsung angka boost gauge (misalnya 0,5 bar → 1,0 bar) lalu menyimpulkan rasio tekanan naik dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Kenaikan Temperatur Udara Keluar Kompresor (Efisiensi Isentropik)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panas yang dihasilkan proses kompresi dan membandingkan kompresor efisien vs tidak efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung temperatur aktual keluar kompresor T_2 menggunakan rasio tekanan dan efisiensi isentropik η_c.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan kenaikan suhu isentropik ideal: T_2s = T_1 · (Π_c)^{(γ−1)/γ} dengan γ_udara ≈ 1,4 sehingga (γ−1)/γ = 0,2857.</li><li>Definisi efisiensi isentropik kompresor: η_c = (T_2s − T_1)/(T_2 − T_1).</li><li>Persamaan temperatur aktual: T_2 = T_1 + T_1[(Π_c)^{0,2857} − 1]/η_c.</li><li>Mengapa efisiensi kompresor rendah (mis. 55%) menaikkan suhu udara drastis tanpa menambah tekanan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>T_1, T_2 temperatur absolut masuk dan keluar kompresor (K); η_c efisiensi isentropik kompresor (0,55–0,78 tipikal); γ = c_p/c_v = 1,4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung T_2: (1) pastikan T_1 dalam Kelvin (T_K = T_C + 273,15); (2) hitung faktor rasio Π_c^{0,2857}; (3) hitung kenaikan isentropik ΔT_s = T_1(Π_c^{0,2857} − 1); (4) bagi ΔT_s dengan η_c untuk mendapatkan kenaikan aktual ΔT_c = T_2 − T_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara masuk T_1 = 27 °C (300,15 K) dikompresi dengan Π_c = 2,0 pada efisiensi kompresor η_c = 0,72. Faktor rasio: 2,0^{0,2857} = 1,2190. Kenaikan ideal ΔT_s = 300,15×0,2190 = 65,7 K. Kenaikan aktual ΔT_c = 65,7/0,72 = 91,3 K, sehingga temperatur keluar kompresor adalah T_2 = 300,15 + 91,3 = 391,45 K (118,3 °C). Jika η_c turun ke 0,55 (area choke), maka ΔT_c melonjak ke 119,5 K (T_2 = 146,6 °C). Latihan: hitung T_2 bila Π_c = 2,5 dan η_c = 0,70 pada T_1 = 300 K.</p>
  <h4>Batas Cakupan</h4><p>Menganggap gas ideal berkalor jenis konstan (cukup akurat di bawah 200 °C). Analisis aliran fluida internal ada di Buku 75.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi perhitungan kebutuhan pendinginan intercooler pada Bab 4. Sumber: Heywood (2018), Bab 6; Watson &amp; Janota (1982), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan temperatur dalam satuan derajat Celsius ke dalam persamaan T_2s = T_1 · Π_c^{0,2857} sehingga menghasilkan angka yang sama sekali keliru.</p>
  </details>
  <details>
  <summary><h3>C. Rasio Densitas Udara Tanpa Intercooler vs Dengan Intercooler</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa tekanan boost tinggi tanpa pendingin udara masuk kehilangan sebagian besar manfaat densitasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan membandingkan densitas muatan udara masuk silinder antara sistem non-intercooled dan intercooled.</p>
  <h4>Poin bahasan</h4><ul><li>Hukum gas ideal menunjukkan densitas ρ ∝ P/T.</li><li>Pengaruh pemanasan kompresi: sebagian kenaikan tekanan 'dimakan' oleh kenaikan temperatur absolut.</li><li>Efek ganda intercooler: meningkatkan densitas udara sekaligus menurunkan risiko ketukan (knock).</li><li>Batas kepraktisan boost tanpa intercooler pada mesin bensin (biasanya ≤ 0,4–0,5 bar gauge).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>DR = ρ_2/ρ_1 = (P_2/P_1) · (T_1/T_2) rasio densitas; η_IC efektivitas termal intercooler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) hitung T_2 keluar kompresor (Subbab B); (2) hitung DR_tanpa_IC = Π_c · (T_1/T_2); (3) hitung temperatur keluar intercooler T_3 (Bab 4); (4) hitung DR_dengan_IC = (P_3/P_1)·(T_1/T_3) dengan memperhitungkan rugi tekan intercooler.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melanjutkan Subbab B (Π_c = 2,0, T_1 = 300 K, T_2 = 391,4 K). Tanpa intercooler, rasio densitas hanya DR = 2,0 × (300/391,4) = 1,533 (bukan 2,0!). Dengan intercooler berefektivitas 75% (T_3 ≈ 322,9 K) dan rugi tekan ΔP = 5 kPa (P_3 = 197,6 kPa, P_3/P_1 = 1,951), maka DR = 1,951 × (300/322,9) = 1,812. Latihan: hitung selisih persentase massa udara per siklus akibat pemasangan intercooler tersebut.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada densitas di manifold masuk; efek panas dinding silinder dan residual gas buang dibahas terpisah di Buku 15/18.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan argumen kuantitatif untuk Bab 4 (Intercooler). Sumber: Heywood (2018), Bab 6; Pulkrabek (2003), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rugi tekan intercooler 0,1 bar selalu merugikan padahal penurunan suhu udara 50–70 °C jauh lebih menguntungkan bagi densitas total.</p>
  </details>
  <details>
  <summary><h3>D. Profil Tekanan Manifold dan Pulsasi Gas Buang</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sistem pengisian turbo tekanan konstan (constant-pressure) dengan sistem pulsa (pulse turbocharging).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan keuntungan energi pulsa gas buang pada respons transien melawan efisiensi tunak turbin.</p>
  <h4>Poin bahasan</h4><ul><li>Pada mesin multi-silinder, pembukaan katup buang menghasilkan gelombang energi tekanan tinggi (blowdown pulse).</li><li>Pulse turbocharging: pipa buang pendek dan sempit menjaga energi kinetik pulsa sampai ke turbin → spool-up cepat.</li><li>Constant-pressure turbocharging: manifold bervolume besar meredam pulsa → tekanan masuk turbin stabil dan efisiensi turbin puncak lebih tinggi.</li><li>Urutan pengapian (firing order) dan interferensi antar-silinder pada manifold buang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P_3 tekanan statis sebelum turbin; P_4 tekanan setelah turbin; ΔP_pulse amplitudo pulsa tekanan gas buang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemisahan cabang manifold: pada sistem pulsa untuk mesin 4-silinder (1–3–4–2), pasangkan silinder yang terpaut 360° sudut engkol (1 dengan 4, 2 dengan 3) ke dua saluran terpisah menuju rumah turbin twin-scroll agar tidak saling mengganggu proses pembilasan (scavenging).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin 4-silinder 1–3–4–2 dengan durasi buka katup buang 240° CA, bila keempat silinder digabung dalam satu manifold pendek, pulsa buang silinder #3 dapat mengalir balik ke silinder #1 saat katup buang #1 belum menutup (overlapping). Pemisahan cabang 1–4 dan 2–3 memperpanjang jarak sudut antar-pulsa dalam satu saluran menjadi tepat 360° CA sehingga interferensi hilang. Latihan: sebutkan pasangan saluran terbaik untuk mesin 6-silinder segaris dengan urutan pengapian 1–5–3–6–2–4.</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar interaksi manifold-turbin; analisis dinamika gelombang 1-D penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi pembahasan twin-scroll turbocharger di Bab 6. Sumber: Watson &amp; Janota (1982), Bab 10; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan manifold buang berdiameter terlalu besar pada mesin bensin jalan raya dengan harapan aliran bebas, yang justru melambatkan spool-up.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran dan Logging Parameter Boost yang Akurat</h3></summary>
  <p><strong>Catatan:</strong> Menyusun praktik instrumentasi yang benar untuk membaca boost, temperatur intake, dan backpressure saat pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan lokasi pemasangan sensor tekanan/temperatur dan mengenali artefak pembacaan palsu.</p>
  <h4>Poin bahasan</h4><ul><li>Lokasi pengukuran MAP yang tepat: plenum intake setelah katup gas (bukan sebelum throttle).</li><li>Pengukuran backpressure gas buang (EMAP) menggunakan pipa pendingin tembaga (pigtail) untuk melindungi sensor.</li><li>Pengukuran temperatur keluar kompresor (sebelum intercooler) dan IAT (setelah intercooler) untuk menghitung efektivitas nyata.</li><li>Risiko selang vakum berdiameter terlalu kecil atau terjepit yang meredam dinamika lonjakan boost (boost spike).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>MAP Manifold Absolute Pressure; EMAP Exhaust Manifold Absolute Pressure; IAT Intake Air Temperature.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur logging uji akselerasi: (1) rekam RPM, bukaan throttle, MAP, EMAP, T_2, IAT, dan AFR minimal pada 20–50 Hz; (2) lakukan penarikan beban penuh gigi 3 atau 4 dari rpm rendah ke puncak; (3) hitung rasio EMAP/MAP dan penurunan suhu intercooler pada beban tunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sensor MAP mencatat 200 kPa absolut dan sensor EMAP mencatat 240 kPa absolut pada daya puncak, maka rasio EMAP/MAP = 1,20 (sangat sehat untuk turbin berukuran pas). Bila EMAP melonjak ke 420 kPa (rasio 2,10), hal ini menandakan rumah turbin terlalu sempit atau catalytic converter tersumbat, yang memicu panas silinder tinggi. Latihan: tentukan tiga titik wajib pemasangan sensor termokopel/RTD untuk menguji efektivitas intercooler.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada instrumentasi pengujian mekanis; kalibrasi kontrol ECU dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Mendukung verifikasi kinerja intercooler Bab 4 dan diagnosis lean/rich Bab 13. Sumber: Stone (2012), Bab 10; Heywood (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor tekanan gas buang langsung pada manifold panas tanpa pipa koil pendingin sehingga diafragma sensor rusak akibat panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Intercooler (Charge Air Cooler) dan Manajemen Termal Udara Masuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan terapan, jenis, efektivitas termal, serta trade-off rugi tekan pada intercooler untuk mempertahankan densitas udara tinggi dan mencegah detonasi.</p>
  <details>
  <summary><h3>A. Efektivitas Termal Intercooler dan Keseimbangan Kalor</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa baik intercooler membuang panas kompresi ke media pendingin (udara atau air).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efektivitas termal ε_IC dan laju pembuangan panas Q̇_IC dari data temperatur masuk-keluar.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi efektivitas termal: ε_IC = (T_2 − T_3)/(T_2 − T_amb).</li><li>Laju perpindahan panas: Q̇_IC = ṁ_a · c_pa · (T_2 − T_3).</li><li>Rentang efektivitas tipikal: intercooler udara-ke-udara (65–80%) dan air-ke-udara (70–85% pada kondisi transien).</li><li>Mengapa ε_IC = 100% mustahil dicapai pada dimensi dan anggaran ruang kendaraan terbatas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ε_IC efektivitas termal intercooler; T_2 suhu udara masuk IC (keluar kompresor); T_3 suhu udara keluar IC; T_amb suhu udara/air pendingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi termal: (1) ukur T_2, T_3, dan T_amb pada kondisi beban penuh tunak; (2) hitung ε_IC = (T_2 − T_3)/(T_2 − T_amb); (3) hitung Q̇_IC = ṁ_a · 1,005 · (T_2 − T_3) dalam kW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara keluar kompresor bersuhu T_2 = 130 °C, keluar intercooler T_3 = 52 °C, dan suhu udara luar T_amb = 30 °C. Efektivitas intercooler adalah ε_IC = (130 − 52)/(130 − 30) = 78/100 = 0,78 (78%). Jika laju aliran udara mesin ṁ_a = 0,15 kg/s, panas yang dibuang mencapai Q̇_IC = 0,15×1,005×78 = 11,76 kW. Latihan: hitung suhu keluar T_3 yang diharapkan bila suhu lingkungan naik ke 40 °C dengan efektivitas tetap 78%.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada evaluasi kinerja sistem; analisis desain sirip penukar kalor terinci berada pada rumpun Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Meneruskan perhitungan temperatur kompresi dari Bab 3B–C. Sumber: Heywood (2018), Bab 6; Watson &amp; Janota (1982), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengukur efektivitas intercooler pada saat mobil diam (idle) tanpa aliran udara depan yang cukup sehingga hasil tampak buruk palsu.</p>
  </details>
  <details>
  <summary><h3>B. Intercooler Udara-ke-Udara (Air-to-Air) vs Air-ke-Udara (Air-to-Water)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan arsitektur pendingin udara masuk berdasarkan kemasan kendaraan, bobot, dan stabilitas termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis intercooler yang paling tepat untuk aplikasi harian, mesin tengah/belakang, kapal, atau balap pendek.</p>
  <h4>Poin bahasan</h4><ul><li>Air-to-Air (FMIC/TMIC): sederhana, ringan, tanpa pompa/radiator tambahan, tetapi pipa panjang menambah volume mati dan butuh aliran udara kendaraan.</li><li>Air-to-Water (AWIC): pipa udara sangat pendek (respons throttle cepat), kapasitas termal air tinggi untuk tarikan pendek, namun butuh pompa listrik, tangki, dan heat exchanger depan.</li><li>Risiko heat soak pada TMIC (Top-Mount Intercooler) di atas mesin saat berhenti di kemacetan.</li><li>Penerapan air laut sebagai pendingin tak terbatas pada AWIC kapal/marine.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>FMIC Front-Mount Intercooler; TMIC Top-Mount Intercooler; AWIC Air-to-Water Intercooler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria seleksi arsitektur: (1) jika mesin di depan dengan ruang bumper luas dan mengutamakan kesederhanaan → pilih FMIC air-to-air; (2) jika ruang pipa sempit (mesin tengah, ruang mesin padat, atau kapal) → pilih AWIC; (3) jika beban puncak terus-menerus, pastikan heat exchanger depan AWIC cukup besar agar air tidak jenuh panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aplikasi mesin kapal diesel berdaya 300 kW dengan ruang mesin tertutup tanpa angin kendaraan, air-to-air hampir mustahil bekerja. Sistem AWIC memakai air laut dingin bersuhu ~28 °C untuk mendinginkan udara masuk secara kontinu sepanjang pelayaran. Pada mobil jalan raya harian 150 kW, FMIC air-to-air lebih hemat bobot dan bebas risiko kerusakan pompa listrik. Latihan: sebutkan satu keunggulan utama AWIC pada uji akselerasi drag jarak pendek.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan tingkat sistem pengisian; detail desain pompa pendingin dan radiator dibahas di rumpun Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip termal Subbab A dengan keputusan instalasi fisik kendaraan/kapal. Sumber: Stone (2012), Bab 10; Watson &amp; Janota (1982), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasang AWIC dengan heat exchanger terlalu kecil untuk penggunaan sirkuit berkelanjutan sehingga suhu air naik terus dan memicu heat soak.</p>
  </details>
  <details>
  <summary><h3>C. Rugi Tekan (Pressure Drop) dan Trade-Off Densitas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa inti intercooler yang terlalu padat bisa menaikkan tekanan kerja kompresor tanpa untung bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu modifikasi intercooler benar-benar meningkatkan densitas bersih udara masuk silinder.</p>
  <h4>Poin bahasan</h4><ul><li>Sumber rugi tekan: desain end-tank tajam, panjang pipa, belokan siku 90°, serta kerapatan sirip inti (bar-and-plate vs tube-and-fin).</li><li>Batas praktis rugi tekan intercooler yang baik: ΔP_IC ≤ 0,05–0,10 bar (5–10 kPa) pada aliran maksimum.</li><li>Efek rugi tekan: memaksa kompresor menghasilkan rasio tekanan lebih tinggi untuk mempertahankan boost yang sama di manifold.</li><li>Perbandingan tipe inti: bar-and-plate (tahan tekanan tinggi, berat) vs tube-and-fin (lebih ringan, aliran udara luar mudah menembus ke radiator).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ΔP_IC = P_2 − P_3 rugi tekan melintasi intercooler (kPa); η_den rasio densitas bersih masuk silinder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji untung-rugi intercooler: bandingkan DR_lama = (P_3,lama/P_1)(T_1/T_3,lama) terhadap DR_baru = (P_3,baru/P_1)(T_1/T_3,baru). Modifikasi hanya menguntungkan bila DR_baru &gt; DR_lama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: intercooler lama memiliki T_3 = 340 K dan P_3 = 192 kPa (ΔP = 8 kPa dari P_2 = 200 kPa). Intercooler baru jauh lebih tebal: menurunkan suhu ke T_3 = 325 K, tetapi menaikkan rugi tekan menjadi ΔP = 18 kPa (P_3 = 182 kPa). Rasio P_3/T_3 lama = 192/340 = 0,5647, sedangkan baru = 182/325 = 0,5600 (turun 0,8%!). Artinya inti terlalu padat justru sedikit merugikan meski udara terasa lebih dingin. Latihan: berapa suhu T_3 maksimum yang diperlukan agar intercooler baru (P_3 = 182 kPa) tepat menyamai densitas lama?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada evaluasi performa udara masuk; pemodelan CFD end-tank tidak dicakup.</p>
  <h4>Keterkaitan</h4><p>Melengkapi hitungan rasio densitas Bab 3C. Sumber: Heywood (2018), Bab 6; Watson &amp; Janota (1982), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memilih intercooler terbesar dan tertebal semata-mata demi angka penurunan suhu tanpa memeriksa lonjakan rugi tekan.</p>
  </details>
  <details>
  <summary><h3>D. Posisi Pemasangan, Aliran Udara Eksternal, dan Pemblokiran Radiator</h3></summary>
  <p><strong>Catatan:</strong> Memastikan efisiensi pendinginan mesin keseluruhan tidak terganggu oleh penempatan intercooler di depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi dampak pemasangan FMIC terhadap suhu udara masuk radiator dan kondensor AC.</p>
  <h4>Poin bahasan</h4><ul><li>Susunan tumpuk pendingin (cooling stack): intercooler, kondensor AC, dan radiator utama.</li><li>Penggunaan pengarah udara (air duct/shroud) agar udara tidak memintas (bypass) sisi inti intercooler.</li><li>Risiko overheating mesin saat kecepatan rendah/tanjakan akibat terhambatnya aliran udara ke radiator.</li><li>Dampak penumpukan serangga, lumpur, dan sirip penyok terhadap perpindahan panas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ΔT_rad kenaikan suhu udara setelah melewati intercooler sebelum mencapai radiator utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa instalasi depan: (1) pastikan bukaan bumper memberi tekanan dinamis langsung; (2) beri celah pemisah memadai (≥ 10–15 mm) antar-inti atau segel keliling shroud; (3) pantau temperatur cairan pendingin mesin saat uji tanjakan beban penuh di cuaca panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila udara luar 35 °C melewati FMIC dan membuang panas sehingga suhu udara di belakang FMIC naik menjadi 50 °C, maka selisih suhu efektif radiator (air-mesin 95 °C terhadap udara) turun dari 60 K menjadi 45 K (penurunan kapasitas pendinginan ≈ 25% bila aliran udara sama). Karena itu, ketebalan FMIC wajib diseimbangkan agar tidak mengganggu pendinginan mesin. Latihan: sebutkan dua langkah mekanis murah untuk menaikkan aliran udara melewati FMIC tanpa memperbesar ukurannya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada integrasi ruang mesin kendaraan; analisis aerodinamika eksternal kendaraan berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori intercooler dengan keandalan termal kendaraan nyata. Sumber: Stone (2012), Bab 10; Pulkrabek (2003), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang FMIC tebal tanpa segel pengarah udara samping sehingga aliran udara berbelok melewati celah kosong.</p>
  </details>
  <details>
  <summary><h3>E. Sistem Pendukung: Semprotan Air (Water Spray) dan Injeksi Air-Metanol</h3></summary>
  <p><strong>Catatan:</strong> Mengulas metode pendinginan tambahan untuk mencegah detonasi pada beban puncak tinggi atau iklim panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip pendinginan laten penguapan pada semprotan air eksternal maupun injeksi air-metanol internal.</p>
  <h4>Poin bahasan</h4><ul><li>Intercooler water spray eksternal: menyemprotkan kabut air ke sirip luar untuk memanfaatkan kalor laten penguapan air (h_fg ≈ 2.260 kJ/kg).</li><li>Injeksi air-metanol (WMI) ke pipa intake: menurunkan temperatur udara dalam saluran dan menambah ketahanan oktan.</li><li>Risiko kegagalan pompa WMI jika mapping pengapian/boost disetel agresif bergantung penuh pada injeksi tersebut.</li><li>Batas kepraktisan dan perawatan tangki air suling/demineralisasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>h_fg kalor laten penguapan air (~2.260 kJ/kg pada 100 °C); WMI Water-Methanol Injection.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung potensi pendinginan penguapan: Q̇_evap = ṁ_air · h_fg. Bandingkan nilai Q̇_evap terhadap beban panas total Q̇_IC untuk menilai seberapa signifikan efek pendinginannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah sistem water spray menguapkan air murni sebanyak 1,0 g/s (0,001 kg/s) secara sempurna pada permukaan inti intercooler, daya pendinginan laten yang dihasilkan mencapai Q̇_evap = 0,001 × 2.260 = 2,26 kW. Bandingkan dengan beban panas 11,76 kW pada Subbab A — artinya penguapan tersebut mampu membantu hampir 20% kapasitas pembuangan panas pada tarikan singkat. Latihan: hitung kebutuhan volume air untuk 60 detik penyemprotan kontinu pada laju 1,5 g/s.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan prinsip fisik pendingin tambahan; modifikasi bahan bakar dan mapping ECU berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum manajemen termal udara masuk sebelum masuk ke kendali tekanan boost Bab 5. Sumber: Heywood (2018), Bab 6 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan air keran berkapur untuk penyemprotan atau injeksi sehingga menyumbat nosel dan melapisi sirip dengan kerak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kendali Tekanan Boost: Wastegate dan Katup Pelepas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme pengaturan batas atas tekanan boost agar mesin tidak mengalami overboost, serta penanganan lonjakan tekanan kompresor saat katup gas ditutup mendadak.</p>
  <details>
  <summary><h3>A. Fungsi Wastegate: Pengalihan Gas Buang dan Batas Overboost</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana wastegate menjaga tekanan boost tetap stabil sesuai target dengan memotong aliran gas ke turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan urutan kerja diafragma, pegas, dan katup bypass wastegate pada kondisi di bawah maupun di atas tekanan target.</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa turbocharger tanpa wastegate terus meningkatkan tekanan boost hingga mesin/turbo rusak.</li><li>Cara kerja wastegate: mengalihkan sebagian gas buang melewati turbin (bypass) langsung ke pipa knalpot.</li><li>Peran gaya tekan diafragma (P_boost · A_diafragma) melawan gaya pegas (k·x + F_0).</li><li>Pengaruh tekanan balik gas buang (EMAP) yang mendorong katup wastegate terbuka lebih awal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P_set tekanan pegas awal (base boost); A_d luas efektif diafragma aktuator; F_spring gaya prategang pegas; EMAP tekanan gas buang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keseimbangan gaya statis katup wastegate sederhana (sebelum dibuka penuh): P_boost · A_d + EMAP · A_katup = F_spring. Pengaturan pegas hanya menentukan batas bawah tekanan (base boost); kontrol di atas itu memakai boost controller.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aktuator wastegate memiliki diafragma berdiameter 60 mm (A_d = π(0,03)² = 2,827×10⁻³ m²) dan pegas prategang F_spring = 226 N (abaikan gaya EMAP sejenak). Tekanan boost gauge yang tepat mulai membuka katup adalah P_set = 226 / 0,002827 = 79.943 Pa ≈ 0,80 bar. Jika ditambahkan tekanan kontrol melalui solenoid, katup baru membuka pada boost lebih tinggi. Latihan: hitung F_spring yang dibutuhkan bila P_set target dinaikkan ke 1,2 bar dengan diafragma yang sama.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada mekanika aktuasi wastegate; algoritma kontrol PID boost elektronik berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kesetimbangan daya turbin Bab 2C ke aspek kendali keselamatan boost. Sumber: Watson &amp; Janota (1982), Bab 11; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memperpendek batang aktuator secara berlebihan untuk menaikkan boost tanpa ruang gerak buka katup penuh, memicu overboost liar (boost creep).</p>
  </details>
  <details>
  <summary><h3>B. Internal Wastegate vs External Wastegate</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua desain mekanis utama wastegate berdasarkan kapasitas aliran, stabilitas termal, dan ruang kemasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara internal dan external wastegate sesuai daya target dan konfigurasi manifold buang.</p>
  <h4>Poin bahasan</h4><ul><li>Internal wastegate: katup ayun (flapper) menyatu di rumah turbin; kompak, murah, umum di mobil produksi massal.</li><li>External wastegate: katup poppet terpisah di manifold buang; aliran bypass lebih besar dan akurat, tahan suhu tinggi, dipakai di aplikasi daya besar.</li><li>Risiko boost creep pada internal wastegate berdiameter lubang kecil saat pipa knalpot terlalu bebas (free-flow).</li><li>Pengaliran gas buang external wastegate: recirculated (masuk kembali ke downpipe) vs screamer pipe (terbuang ke udara — bising).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>D_wg diameter efektif katup bypass wastegate; boost creep kenaikan tekanan boost tak terkendali di rpm tinggi meski katup terbuka penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan pemilihan: (1) aplikasi standar/modifikasi ringan dengan ruang mesin rapat → internal wastegate; (2) target rasio daya tinggi atau boost rendah pada turbo besar (butuh aliran bypass besar) → external wastegate yang ditempatkan dengan sudut aliran cabang mulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 2,0 L yang ingin menjaga boost rendah 0,7 bar memakai turbo besar justru harus membypass porsi gas buang yang sangat besar di rpm puncak (6.500 rpm). Lubang internal wastegate berdiameter 25 mm (luas 4,91 cm²) sering tidak cukup sehingga terjadi boost creep hingga 1,3 bar. Menggantinya dengan external wastegate 44 mm (luas 15,21 cm² — lebih dari 3 kali lipat!) mengembalikan kendali boost stabil. Latihan: hitung rasio luas aliran bypass antara katup 38 mm dan katup 28 mm.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perancangan mekanis penempatan katup; aspek emisi kebisingan screamer pipe tunduk pada regulasi lokal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri rumah turbin Bab 2D dengan stabilitas tekanan di rpm puncak. Sumber: Watson &amp; Janota (1982), Bab 11; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang external wastegate tegak lurus 90° terhadap aliran utama manifold sehingga gas buang enggan membelok menuju katup.</p>
  </details>
  <details>
  <summary><h3>C. Manual Boost Controller (MBC) vs Electronic Boost Controller (EBC)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kendali boost pneumatik sederhana dengan sistem katup solenoid termodulasi PWM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kelebihan respons spool dan koreksi keselamatan pada EBC dibanding MBC.</p>
  <h4>Poin bahasan</h4><ul><li>MBC tipe ball-and-spring: menahan sinyal tekanan ke aktuator sampai ambang tertentu → spool sedikit lebih cepat namun rentan spike dan tidak adaptif.</li><li>MBC tipe bleed valve: membuang sebagian tekanan udara kontrol → murah tetapi kurang akurat terhadap perubahan suhu/ketinggian.</li><li>EBC (solenoid 3-port / 4-port dengan sinyal PWM): memungkinkan kurva boost berbeda per gigi, rpm, dan proteksi suhu/knock.</li><li>Batas bahwa boost controller hanya bisa menaikkan boost di atas tekanan pegas dasar (base boost), tidak menurunkannya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>PWM Pulse Width Modulation (% duty cycle); base boost tekanan minimum dari pegas mekanis wastegate.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyetelan aman: (1) pastikan base boost pegas tercapai stabil tanpa controller aktif (duty cycle 0%); (2) naikkan target secara bertahap sambil memantau AFR dan tanda detonasi; (3) batasi overshoot awal (boost spike) di bawah 0,1–0,15 bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah aktuator memiliki pegas base boost 0,6 bar. Dengan EBC 3-port, pada rpm rendah (2.500–3.500 rpm) solenoid menahan tekanan kontrol (duty tinggi) agar wastegate tetap tertutup rapat demi spool-up cepat; begitu mendekati target 1,4 bar, duty cycle diturunkan sesuai tabel/PID agar tekanan tidak melonjak melewati 1,55 bar. Latihan: mengapa seorang mekanik tidak dapat menyetel boost ke 0,4 bar bila pegas dasar wastegate bernilai 0,8 bar?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pada tingkat prinsip aktuasi pneumatik-elektronik; logika kendali loop tertutup ECU dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Melengkapi mekanisme wastegate Subbab A–B. Sumber: Stone (2012), Bab 10; Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengatur MBC terlalu ketat sekaligus tanpa memantau lonjakan boost awal (boost spike) pada gigi tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Blow-Off Valve (BOV) dan Compressor Bypass Valve (CBV / Diverter Valve)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah fenomena compressor surge saat katup gas mesin bensin ditutup mendadak pada boost tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kerja BOV atmosferik vs CBV resirkulasi serta dampaknya pada sensor MAF.</p>
  <h4>Poin bahasan</h4><ul><li>Saat throttle menutup mendadak, aliran udara terhenti sementara roda kompresor masih berputar kencang → lonjakan tekanan balik memicu surge.</li><li>BOV/CBV dibuka oleh beda tekanan antara pipa boost (tekanan tinggi) dan intake manifold di belakang throttle (vakum).</li><li>CBV (resirkulasi): mengembalikan udara terkompresi ke pipa sebelum kompresor (aman untuk mesin bersensor MAF).</li><li>BOV (atmosferik): membuang udara ke luar (menimbulkan bunyi desis); pada mesin bersensor MAF tanpa relokasi memicu campuran terlalu kaya sesaat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>BOV Blow-Off Valve; CBV Compressor Bypass Valve / Diverter Valve; MAF Mass Air Flow sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi kerja BOV/CBV: (1) pastikan selang vakum diambil dari plenum setelah katup gas; (2) periksa pegas BOV tidak terlalu keras (harus langsung membuka saat lepas gas ringan di boost rendah) dan tidak bocor saat boost puncak; (3) pada mesin MAF, wajib gunakan CBV resirkulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin bensin 2,0 L yang memakai sensor MAF di dekat kotak filter menghisap udara 150 g/s saat boost 1,0 bar. Bila pengguna memasang BOV atmosferik lalu melepas gas saat pindah gigi, udara 150 g/s tersebut terbuang keluar tetapi sudah terhitung oleh MAF, sehingga ECU tetap menyuntikkan bahan bakar untuk udara yang hilang → campuran menjadi sangat kaya (AFR sesaat jatuh ke ~9–10:1), memicu asap hitam atau letupan di knalpot. Latihan: sebutkan jenis mesin yang tidak memerlukan BOV/CBV sama sekali.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada proteksi mekanis kompresor pada mesin bensin; efek mapping bahan bakar lanjutan dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menghindari kerusakan bantalan akibat batas surge Bab 2E. Sumber: Heywood (2018), Bab 6; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang pegas BOV terlalu kaku demi suara flutter (compressor surge) yang berisiko merusak poros dan bilah kompresor.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Overboost dan Analisis Kegagalan Sistem Kendali Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun mekanisme pengaman mekanis dan pemeriksaan cepat saat terjadi kehilangan boost atau overboost.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis lima penyebab umum kegagalan regulasi boost menggunakan pemeriksaan vakum/tekanan sederhana.</p>
  <h4>Poin bahasan</h4><ul><li>Selang vakum aktuator robek atau lepas → wastegate tidak pernah membuka → overboost berbahaya.</li><li>Diafragma wastegate bocor → gejala sama seperti selang lepas.</li><li>Katup internal macet terbuka → boost tidak pernah naik (underboost).</li><li>Penggunaan fuel cut/ignition cut pelindung overboost di sistem manajemen mesin.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>boost cut pemutusan bahan bakar/pengapian darurat saat MAP melampaui batas aman (mis. target + 0,25 bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnosis boost: (1) lakukan uji kebocoran sistem intake dengan udara bertekanan rendah (1,0–1,5 bar); (2) uji buka aktuator wastegate memakai pompa tangan ber-gauge untuk memastikan tekanan base boost sesuai spesifikasi; (3) periksa kebebasan gerak tuas katup flapper.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika mobil dengan base boost 0,7 bar tiba-tiba melonjak ke 1,8 bar sebelum mesin tersentak (boost cut), pemeriksaan paling awal adalah selang vakum kecil menuju aktuator wastegate. Bila selang tersebut terlepas atau meleleh akibat panas knalpot, tekanan boost tidak sampai ke diafragma sehingga katup bypass tertutup penuh sepanjang waktu. Latihan: sebutkan gejala yang muncul bila batang aktuator wastegate terlepas dari lengan katup flapper.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagnosis mekanis/pneumatis dasar; kode DTC elektronik ECU berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan kendali boost dan menghubungkannya ke diagnosis Bab 13. Sumber: Stone (2012), Bab 10; Watson &amp; Janota (1982), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi selang silikon kecil di sekitar rumah turbin yang panas saat mengejar masalah boost tidak stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Turbo Lag, Sequential Turbo, Twin-Scroll, dan VGT</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah fenomena keterlambatan respons turbocharger (turbo lag) dan beragam solusi mekanis-elektronik modern untuk menghasilkan torsi lebar di seluruh rentang putaran.</p>
  <details>
  <summary><h3>A. Fisika Turbo Lag dan Perbedaannya dengan Boost Threshold</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan secara tegas dua konsep yang kerap tertukar: boost threshold (berbasis RPM) dan turbo lag (berbasis waktu).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penyebab keterlambatan respons waktu (inersia + volume) dari ambang putaran minimum turbin.</p>
  <h4>Poin bahasan</h4><ul><li>Boost threshold: putaran mesin minimum (rpm) saat energi aliran gas buang cukup untuk mulai menghasilkan tekanan boost positif.</li><li>Turbo lag: jeda waktu (detik) antara injakan penuh pedal gas di atas boost threshold hingga tekanan boost mencapai target.</li><li>Faktor utama lag: momen inersia rotasi CHRA (I_tc), volume pipa intake/intercooler, energi gas buang awal, dan gesekan bantalan.</li><li>Persamaan percepatan sudut poros: I_tc · (dω/dt) = τ_turbin − τ_kompresor − τ_gesekan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>I_tc momen inersia total poros+roda turbin+roda kompresor (kg·m²); ω kecepatan sudut (rad/s); dω/dt percepatan sudut spool-up (rad/s²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnosis keluhan 'lambat respons': (1) uji pada rpm tinggi (di atas threshold) untuk mengukur waktu jeda boost (murni lag); (2) uji pada rpm rendah (2.000 rpm) untuk melihat kapan boost mulai menembus 0 bar gauge (boost threshold).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah turbo besar memiliki momen inersia I_tc = 1,2×10⁻⁴ kg·m² dan perlu berakselerasi dari ω_1 = 3.142 rad/s (30.000 rpm) ke ω_2 = 12.566 rad/s (120.000 rpm) dengan torsi bersih rata-rata τ_net = 1,13 N·m, maka waktu spool-up murni rotasi adalah Δt = I_tc · (ω_2 − ω_1)/τ_net = (1,2×10⁻⁴ × 9.424)/1,13 = 1,00 s. Memangkas inersia 30% dengan roda kompresor lebih ringan atau bantalan bola langsung memangkas jeda tersebut secara nyata. Latihan: hitung Δt jika torsi bersih gas buang naik menjadi 1,50 N·m.</p>
  <h4>Batas Cakupan</h4><p>Analisis dinamika rotasi orde pertama; pemodelan transien 1-D penuh sistem gas tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur performa bagi semua solusi teknologi pada Subbab B–E. Sumber: Watson &amp; Janota (1982), Bab 12; Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan ukuran intercooler semata-mata ketika sesungguhnya turbo yang dipilih terlalu besar untuk kapasitas mesin (boost threshold terlalu tinggi).</p>
  </details>
  <details>
  <summary><h3>B. Teknologi Twin-Scroll Turbocharger</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pemisahan saluran pulsa gas buang pada satu unit turbocharger untuk mempercepat spool-up.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan termodinamis mengapa twin-scroll mereduksi interferensi pulsa dan menurunkan boost threshold.</p>
  <h4>Poin bahasan</h4><ul><li>Rumah turbin dibagi menjadi dua saluran terpisah (divided housing) yang mengarahkan gas ke roda turbin tanpa saling memotong.</li><li>Pasangan silinder 1–4 dan 2–3 pada mesin 4-silinder (1–3–4–2) menjaga jarak sudut antar-pulsa 360° CA.</li><li>Memungkinkan bukaan katup tumpang tindih (overlap) lebih besar untuk pembilasan sisa gas buang lebih bersih.</li><li>Kompleksitas pipa manifold lebih tinggi tetapi masih jauh lebih ringan daripada dua turbo terpisah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>divided housing rumah turbin bersekat ganda; pulse separation pemisahan gelombang tekanan gas buang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah desain/cek sistem twin-scroll: (1) pastikan manifold buang terbagi penuh sampai ke bibir flange turbin; (2) verifikasi urutan pengapian agar pasangan silinder terpaut tepat 360° CA (4-silinder) atau 240° CA (6-silinder); (3) gunakan dua buah external wastegate kecil atau satu internal twin-port agar gas tidak bercampur di ruang bypass.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dibanding single-scroll pada mesin 2,0 L yang sama, twin-scroll umumnya memajukan boost threshold sekitar 400–600 rpm lebih awal tanpa mengorbankan kapasitas aliran daya puncak di rpm atas. Latihan: sebutkan kerugian jika pengguna memasang external wastegate tunggal yang menyatukan kedua pipa saluran sebelum katup bypass.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip pemisahan pulsa; desain geometri volute detail berada di Buku 79.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip pulsasi gas buang Bab 3D secara langsung. Sumber: Stone (2012), Bab 10; Watson &amp; Janota (1982), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan gasket atau flange yang tidak tersekat penuh antara dua saluran sehingga pulsa gas tetap bocor silang.</p>
  </details>
  <details>
  <summary><h3>C. Sequential Turbo dan Twin-Turbo Paralel</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan strategi memakai dua turbo kecil sejajar dengan sistem bertahap (kecil di rpm bawah, besar di rpm atas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tujuan performa dan kerumitan katup pengalih antara parallel twin-turbo dan sequential twin-turbo.</p>
  <h4>Poin bahasan</h4><ul><li>Parallel twin-turbo: dua turbo identik kecil melayani masing-masing separuh silinder (umum di mesin V6/V8) → menurunkan inersia per turbo dan pipa pendek.</li><li>Sequential turbo: turbo kecil aktif di rpm rendah untuk torsi cepat, lalu katup pengalih membuka aliran ke turbo besar (atau turbo kedua) di rpm menengah-atas.</li><li>Masalah peralihan (torque dip / transition hiccup) pada sistem sequential jika pre-spooling turbo kedua kurang tepat.</li><li>Compound turbocharging (seri): satu turbo kecil tekanan tinggi seri dengan turbo besar tekanan rendah untuk rasio boost sangat tinggi (≥ 3,5–5 bar).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>parallel twin-turbo dua turbo paralel identik; sequential switching katup pengalih gas buang/udara antar-tahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan arsitektur dua turbo: (1) konfigurasi mesin V6/V8/Flat-6 → parallel twin-turbo paling rapi kemasannya; (2) mesin diesel tugas berat berboost sangat tinggi → compound (two-stage series); (3) mesin sport yang mengejar torsi bawah sekaligus daya puncak ekstrem dengan ruang kontrol memadai → sequential.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem compound diesel dengan rasio tekanan tahap tekanan rendah Π_LP = 2,2 dan tahap tekanan tinggi Π_HP = 2,0, rasio tekanan total efektifnya adalah hasil kali Π_total = 2,2 × 2,0 = 4,4 (boost absolut ~4,4 bar atau 3,4 bar gauge!) sementara masing-masing kompresor tetap bekerja nyaman di puncak efisiensi tanpa mendekati batas choke atau surge. Latihan: hitung rasio tekanan total bila Π_LP = 1,8 dan Π_HP = 2,1.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arsitektur sistem multi-turbo; perancangan aktuator katup pengalih elektronik berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menjawab keterbatasan rentang operasi peta kompresor tunggal Bab 2E. Sumber: Watson &amp; Janota (1982), Bab 10 &amp; Bab 12; Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua turbo kecil paralel selalu menghasilkan rasio boost dua kali lipat dibanding satu turbo besar (tekanan tidak dijumlahkan pada konfigurasi paralel!).</p>
  </details>
  <details>
  <summary><h3>D. Variable Geometry Turbine (VGT / VNT)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah sudut sudu pengarah (nozzle vanes) secara aktif agar A/R turbin seolah-olah selalu ideal di setiap putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kerja sudu VGT pada rpm rendah vs rpm tinggi serta alasan penggunaannya lebih dominan di mesin diesel.</p>
  <h4>Poin bahasan</h4><ul><li>Sudu pengarah berengsel (guide vanes) mengelilingi roda turbin.</li><li>RPM rendah: sudu menutup sebagian → celah sempit → kecepatan gas tinggi (A/R kecil) → spool cepat dan torsi bawah tinggi.</li><li>RPM tinggi: sudu membuka lebar → aliran lega (A/R besar) → mencegah overboost dan menurunkan backpressure.</li><li>Mengapa VGT jauh lebih banyak di mesin diesel (suhu gas buang 600–850 °C) daripada mesin bensin (900–1.050 °C membutuhkan material eksotik mahal).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>VGT Variable Geometry Turbine; VNT Variable Nozzle Turbine; EGT Exhaust Gas Temperature (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perawatan dan diagnosis VGT: (1) pantau kehalusan gerak lengan aktuator (vakum atau motor listrik); (2) bersihkan jelaga karbon pada mekanisme cincin sudu bila timbul gejala underboost/overboost (sudu macet); (3) periksa suhu EGT agar tidak melebihi batas material.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin diesel 2,5 L ber-VGT, sudu pengarah mengatur bukaan dari hanya 20% saat akselerasi 1.400 rpm (memangkas lag) hingga 85% pada beban penuh 3.800 rpm (tanpa perlu wastegate konvensional terpisah). Jika jelaga membuat sudu macet pada posisi tertutup 20%, tekanan boost akan melonjak liar (limp mode) begitu mesin melewati 2.500 rpm. Latihan: sebutkan mengapa VGT berbiaya tinggi saat diterapkan pada mesin bensin modern.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip operasional dan batas termal VGT; aerodinamika kaskade sudu dibahas di Buku 79.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep A/R variabel dengan pembahasan mesin diesel Bab 12. Sumber: Stone (2012), Bab 10; Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan mesin diesel VGT hanya beroperasi di kecepatan rendah terus-menerus tanpa sesekali beban penuh sehingga jelaga menumpuk dan memacetkan mekanisme sudu.</p>
  </details>
  <details>
  <summary><h3>E. Solusi Elektronik Modern: E-Turbo dan Anti-Lag System (ALS)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas teknologi terdepan penghilang lag dengan bantuan motor listrik 48 V atau pembakaran tunda di manifold buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan efektivitas dan efek samping termal antara electric turbocharger (e-turbo) dan anti-lag reli.</p>
  <h4>Poin bahasan</h4><ul><li>E-turbo (MGU-H / 48 V e-turbo): motor listrik di poros turbo memutar kompresor dalam &lt; 0,3 detik sebelum gas buang cukup kuat, serta memulihkan energi listrik saat beban tinggi.</li><li>Anti-Lag System (ALS) reli: memundurkan pengapian drastis dan menyuntikkan udara/bahan bakar ke manifold buang agar pembakaran terjadi tepat di depan turbin.</li><li>Keunggulan e-turbo: nol panas berlebih, efisiensi tinggi, dan tidak merusak keandalan jalan raya.</li><li>Kelemahan ALS konvensional: lonjakan suhu EGT ekstrem (&gt;1.000 °C), keausan cepat roda turbin dan katup buang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>e-turbo electrically assisted turbocharger; ALS Anti-Lag System; EGT Exhaust Gas Temperature.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelayakan solusi anti-lag: (1) kendaraan harian/hybrid modern → pilih e-turbo 48 V atau twin-scroll; (2) kendaraan balap/reli khusus dengan jadwal rebuild rutin → ALS dapat dipertimbangkan dengan pemantauan EGT ketat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor listrik 48 V berdaya 4 kW yang terpasang langsung pada poros e-turbo mampu mengatasi torsi inersia 1,13 N·m pada Subbab A tanpa menunggu aliran gas buang, memangkas waktu boost dari 1,0 s menjadi sekitar 0,25–0,35 s pada saat akselerasi awal dari putaran idle. Latihan: sebutkan dua konsekuensi termal buruk bila sistem ALS reli diaktifkan pada mobil harian standar.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan konseptual; desain elektronika daya motor 48 V dibahas di Bidang 04 (Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Menutup blok turbocharger (Bab 2–6) sebelum beralih ke keluarga Supercharger mekanis di Bab 7–9. Sumber: Heywood (2018), Bab 6; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap anti-lag suara 'pop-and-bang' knalpot belakang di jalan raya selalu memberikan peningkatan tekanan boost di roda turbin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Supercharger Perpindahan Positif: Roots dan Twin-Screw</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dua arsitektur supercharger perpindahan positif yang digerakkan langsung oleh poros engkol dan terkenal karena torsi instan tanpa jeda lag.</p>
  <details>
  <summary><h3>A. Prinsip Kompresor Perpindahan Positif dan Kurva Boost Datar</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa supercharger Roots dan twin-screw memberikan tekanan boost instan sejak putaran bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung aliran volume teoretis supercharger perpindahan positif berdasarkan volume sapuan dan rasio puli.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap satu putaran rotor memindahkan volume udara tetap (V_sc, mis. 1,3 L/putaran atau 2,3 L/putaran).</li><li>Kecepatan rotor berbanding lurus dengan putaran poros engkol melalui rasio puli R_p = D_crank / D_sc.</li><li>Aliran udara naik linear terhadap RPM sehingga tekanan boost cenderung datar dan tersedia seketika saat pedal gas ditekan.</li><li>Nol turbo lag tetapi mengambil daya parasitik terus-menerus dari poros engkol.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>V_sc kapasitas perpindahan udara per putaran (L/rev); R_p rasio puli; N_sc = R_p · N_engine putaran rotor supercharger (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung laju aliran udara supercharger: (1) hitung rasio puli R_p = D_crank/D_sc; (2) hitung putaran supercharger N_sc = R_p · N_engine; (3) hitung laju volume teoritis V̇_sc = V_sc · (N_sc/60); (4) koreksi dengan efisiensi volumetrik η_v,sc (tipikal 0,75–0,95).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: supercharger berkapasitas V_sc = 1,9 L/putaran dipasang dengan puli poros engkol D_crank = 150 mm dan puli supercharger D_sc = 75 mm (R_p = 2,0). Pada putaran mesin N_engine = 3.000 rpm, putaran rotor adalah N_sc = 6.000 rpm (100 putaran/s). Aliran volume teoretisnya V̇_sc = 1,9×100 = 190 L/s (0,19 m³/s). Latihan: hitung rasio tekanan boost perkiraan jika mesin 4-langkah 3,0 L (V̇_d = 0,075 m³/s pada 3.000 rpm) menerima aliran tersebut dengan η_v,sc = 0,85 dan η_v,mesin = 0,90.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kinematika dan karakter sistem; profil kurva geometris rotor tidak diturunkan secara matematis.</p>
  <h4>Keterkaitan</h4><p>Memulai blok supercharger mekanis (Bab 7–9) dan membedakannya dari turbocharger Bab 2. Sumber: Heywood (2018), Bab 6; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengganti puli supercharger lebih kecil tanpa memeriksa batas kecepatan putaran maksimum rotor yang ditetapkan pabrikan.</p>
  </details>
  <details>
  <summary><h3>B. Supercharger Tipe Roots (Lobe Blower)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis desain klasik dua atau tiga/empat lobus (TVS) yang memindahkan udara tanpa kompresi internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa tipe Roots memiliki efisiensi isentropik lebih rendah pada tekanan tinggi dan menghasilkan panas buang lebih besar.</p>
  <h4>Poin bahasan</h4><ul><li>Tidak terjadi kompresi di dalam rumah blower: udara sekadar dipindahkan ke sisi keluaran dan baru terkompresi oleh tekanan balik manifold.</li><li>Desain lobus modern (helical 4-lobe Eaton TVS) memperbaiki efisiensi volumetrik dan menekan kebisingan dibanding 2-lobe klasik.</li><li>Efisiensi termal/adiabatik tipikal 45–60% (terendah pada tekanan boost tinggi &gt; 0,8–1,0 bar).</li><li>Sangat andal, tahan lama, dan berbiaya produksi relatif rendah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>η_ad efisiensi adiabatik blower Roots; TVS Twin Vortices Series (rotor 4-lobus terpuntir).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan operasional blower Roots: (1) ideal untuk rasio tekanan rendah-menengah (Π_c ≤ 1,6–1,8 atau boost ≤ 0,8 bar gauge); (2) gunakan katup bypass vakum saat idle/cruising agar udara bersirkulasi tanpa beban parasitik berat; (3) wajib pertimbangkan intercooler di bawah blower pada boost di atas 0,5 bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada rasio tekanan Π_c = 1,7 dengan T_1 = 300 K, blower Roots berefisiensi η_ad = 0,55 menghasilkan kenaikan temperatur aktual ΔT_c = 300(1,7^{0,2857} − 1)/0,55 = 300(0,1637)/0,55 = 89,3 K (udara keluar 116,1 °C!). Bandingkan dengan turbocharger berefisiensi 0,72 yang hanya memanaskan udara sebesar 68,2 K. Latihan: hitung penghematan temperatur bila menggunakan rotor TVS berefisiensi 0,65 pada kondisi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat termal dan aplikasi blower Roots; analisis mekanika celah mikro rotor tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung terhadap kompresi internal twin-screw pada Subbab C. Sumber: Stone (2012), Bab 10; Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memacu blower Roots klasik 2-lobe pada boost tinggi (&gt;1,2 bar) tanpa intercooler sehingga suhu udara masuk merusak piston akibat detonasi.</p>
  </details>
  <details>
  <summary><h3>C. Supercharger Tipe Twin-Screw (Lysholm)</h3></summary>
  <p><strong>Catatan:</strong> Membedah kompresor ulir kembar yang memampatkan udara secara internal di antara alur rotor jantan dan betina.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan kompresi internal twin-screw terhadap Roots dari sisi efisiensi termal dan suhu udara keluar.</p>
  <h4>Poin bahasan</h4><ul><li>Terdiri dari rotor jantan (male) dan betina (female) berprofil heliks asimetris yang tidak bersentuhan (disinkronkan roda gigi timing).</li><li>Volume ruang antar-alur menyempit secara kontinu sepanjang panjang rotor → kompresi internal nyata.</li><li>Efisiensi adiabatik lebih tinggi (65–75%) dibanding Roots, cocok hingga boost 1,0–1,8 bar.</li><li>Kelemahan: toleransi manufaktur sangat ketat (lebih mahal) dan lebih berisik saat udara menguap di tekanan rendah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>V_i rasio volume internal bawaan kompresor ulir (built-in volume ratio); η_ad efisiensi adiabatik twin-screw.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip kecocokan tekanan: (1) pastikan rasio tekanan bawaan dari V_i mendekati target boost operasi; (2) hindari over-compression (boost terlalu rendah untuk V_i besar) karena memboroskan daya parasitik saat idle/beban ringan kecuali katup bypass terbuka penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada rasio tekanan Π_c = 1,7 dan T_1 = 300 K yang sama dengan Subbab B, supercharger twin-screw berefisiensi η_ad = 0,70 memanaskan udara sebesar ΔT_c = 300(0,1637)/0,70 = 70,2 K (keluar 97,0 °C) — lebih dingin hampir 20 K dibanding Roots! Pada daya mesin tinggi, penurunan suhu dan daya parasitik ini menghasilkan penghematan daya bersih signifikan. Latihan: sebutkan satu keunggulan biaya Roots atas twin-screw untuk produksi massal.</p>
  <h4>Batas Cakupan</h4><p>Pengantar arsitektur dan performa termodinamis; detail geometri profil rotor Lysholm berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memperjelas perbedaan Roots vs twin-screw sebelum beralih ke tipe sentrifugal di Bab 8. Sumber: Heywood (2018), Bab 6; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan supercharger twin-screw dengan Roots hanya karena bentuk kotak atas mesinnya tampak serupa.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Penggerak Sabuk, Katup Bypass, dan Rugi Daya Parasitik</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kehilangan daya mekanis pada sabuk serpentine dan mekanisme kopling/bypass saat cruising.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya parasitik total yang diambil supercharger dan menjelaskan peran katup bypass beban parsial.</p>
  <h4>Poin bahasan</h4><ul><li>Daya parasitik: P_parasitic = P_kompresi / η_drive (dengan efisiensi sabuk 0,92–0,97).</li><li>Penggunaan sabuk multi-rib lebar (6–10 rib) atau cogged/gilmer belt untuk mencegah selip pada boost tinggi.</li><li>Katup bypass berbasis vakum membuka saluran resirkulasi saat beban ringan sehingga blower hanya 'memutar bebas' (rugi turun drastis).</li><li>Beban radial tambahan pada ujung poros engkol (snout crankshaft) akibat tegangan sabuk tinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>η_drive efisiensi transmisi sabuk/gigi; P_parasitic daya poros engkol yang terserap supercharger (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya parasitik pada beban penuh: (1) hitung daya kompresi udara P_c = ṁ_a · c_pa · ΔT_c; (2) bagi dengan efisiensi transmisi sabuk η_drive (mis. 0,94) untuk memperoleh daya poros terserap P_parasitic; (3) kurangkan dari daya indikator untuk menilai daya bersih roda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin V8 besar dengan supercharger twin-screw mengalirkan ṁ_a = 0,45 kg/s dengan kenaikan suhu kompresor ΔT_c = 80 K. Daya kompresi murni P_c = 0,45 × 1,005 × 80 = 36,18 kW. Bila efisiensi sabuk 0,95, maka mesin kehilangan P_parasitic = 36,18/0,95 = 38,08 kW (≈ 51 hp) hanya untuk memutar blower! Latihan: hitung besar daya parasitik yang dihemat bila efisiensi rotor diperbaiki sehingga ΔT_c turun dari 80 K ke 68 K.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada beban mekanis dan energi poros; analisis kelelahan sabuk rinci dibahas di rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penting untuk perbandingan efisiensi turbo vs super di Bab 9. Sumber: Heywood (2018), Bab 6; Pulkrabek (2003), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasang puli sangat kecil untuk boost ekstrem pada sabuk sempit sehingga sabuk selip dan suhu karet melonjak.</p>
  </details>
  <details>
  <summary><h3>E. Pemasangan, Pelumasan Internal, dan Perawatan Supercharger</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist perawatan rutin unit supercharger perpindahan positif yang berumur panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sistem oli mandiri tertutup (self-contained) pada supercharger dari suplai oli mesin pada turbocharger.</p>
  <h4>Poin bahasan</h4><ul><li>Sebagian besar unit Roots/twin-screw modern memakai bak oli gigi mandiri (biasanya oli sintetis khusus ~100–250 mL).</li><li>Penggantian oli gearbox supercharger dilakukan berkala (mis. setiap 50.000–100.000 km) berbeda dari jadwal oli mesin.</li><li>Pemeriksaan kopling elastis (coupler) antara poros puli dan roda gigi untuk mengatasi bunyi ketuk (rattle) saat idle.</li><li>Pemeriksaan celah dan tegangan tensioner sabuk agar bebas selip.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>coupler kopling peredam kejut torsi; tensioner penegang sabuk otomatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perawatan berkala: (1) periksa level dan bau oli gearbox mandiri; (2) dengarkan suara bearing atau coupler saat putaran idle dingin; (3) inspeksi keretakan rib sabuk dan keselarasan (alignment) puli menggunakan garis lurus/laser.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kapasitas oli mandiri pada sebuah unit blower Roots TVS hanya sekitar 150 mL. Karena volumenya kecil dan bekerja pada suhu panas di puncak mesin V8, kebocoran kecil 50 mL pada seal depan dapat memicu keausan cepat pada roda gigi sinkronisasi. Pengecekan level rutin menjaga usia pakai melampaui 150.000 km. Latihan: sebutkan perbedaan utama konsekuensi oli bocor pada supercharger mandiri vs turbocharger.</p>
  <h4>Batas Cakupan</h4><p>Panduan perawatan umum mekanis; jadwal spesifik wajib merujuk manual pabrikan unit.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tinjauan praktis Bab 7 sebelum beralih ke supercharger sentrifugal di Bab 8. Sumber: Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap supercharger 'bebas perawatan seumur hidup' sehingga tidak pernah mengganti oli gearbox mandiri yang sudah teroksidasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Supercharger Sentrifugal dan Perbandingan dengan Perpindahan Positif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur supercharger sentrifugal yang menggabungkan roda kompresor turbo dengan penggerak sabuk poros engkol, menghasilkan kurva boost yang naik tajam terhadap RPM.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Supercharger Sentrifugal dan Step-Up Gearbox</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana roda kompresor sentrifugal diputar hingga puluhan ribu rpm dari sabuk mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung putaran impeler dari rasio puli dan rasio roda gigi internal (step-up ratio).</p>
  <h4>Poin bahasan</h4><ul><li>Menggunakan roda impeler dan rumah volute serupa sisi dingin turbocharger.</li><li>Karena kecepatan impeler harus sangat tinggi (35.000–65.000 rpm), digunakan transmisi gigi atau planetary traction drive internal (rasio 3,5:1 hingga 5,5:1).</li><li>Tekanan boost meningkat kira-kira sebanding dengan kuadrat kecepatan putaran impeler (ΔP ∝ N²).</li><li>Efisiensi adiabatik puncak tinggi (70–78%) dan suhu udara masuk relatif rendah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>r_gear rasio internal step-up gearbox; N_imp = R_p · r_gear · N_engine putaran impeler (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung kecepatan impeler: (1) hitung rasio puli R_p = D_crank/D_sc; (2) kalikan dengan rasio gigi internal r_gear; (3) kalikan dengan N_engine; (4) pastikan N_imp ≤ N_imp,max pabrikan pada redline mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah supercharger sentrifugal memiliki rasio internal r_gear = 4,1:1, puli poros engkol 170 mm, dan puli blower 85 mm (R_p = 2,0). Pada putaran mesin redline 6.500 rpm, kecepatan impeler mencapai N_imp = 2,0 × 4,1 × 6.500 = 53.300 rpm. Jika batas aman impeler adalah 55.000 rpm, puli sudah mendekati batas puncak. Latihan: hitung N_imp pada 3.250 rpm dan perkirakan berapa rasio kenaikan tekanan relatifnya dibanding 6.500 rpm (gunakan aturan kuadrat).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada integrasi penggerak mekanis; detail fluida internal impeler ada di Buku 75.</p>
  <h4>Keterkaitan</h4><p>Memperkaya keluarga supercharger setelah Roots dan twin-screw pada Bab 7. Sumber: Heywood (2018), Bab 6; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang puli kecil demi boost tambahan di putaran bawah tanpa menyadari kecepatan impeler akan melampaui batas aman di redline.</p>
  </details>
  <details>
  <summary><h3>B. Karakter Kurva Boost Progresif dan Keunggulan Traksi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa kurva boost naik linear-eksponensial cocok untuk mobil penggerak roda depan atau tenaga puncak tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kurva torsi mesin dengan supercharger sentrifugal terhadap Roots/twin-screw dan turbocharger.</p>
  <h4>Poin bahasan</h4><ul><li>Pada putaran rendah (2.000 rpm), boost sangat kecil (0,1–0,2 bar) sehingga terasa seperti mesin NA besar dan mudah mengendalikan traksi ban.</li><li>Di putaran menengah ke puncak (4.500–7.000 rpm), boost terus menanjak hingga puncak (0,8–1,5 bar).</li><li>Mengurangi beban torsi kejut pada transmisi dan ban di putaran bawah.</li><li>Kurang cocok untuk kendaraan berat/towing yang menuntut torsi puncak di putaran rendah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ΔP_boost(N) karakteristik kenaikan boost terhadap putaran mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kecocokan kurva boost: (1) jika boost puncak hanya 1,0 bar di 7.000 rpm, pada 3.500 rpm (separuh putaran) boost kira-kira hanya ≈ (1/2)² × 1,0 = 0,25 bar; (2) cocokkan apakah profil torsi tersebut sesuai tujuan kendaraan (sport/track vs utilitas berat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 3,0 L dengan supercharger sentrifugal menghasilkan boost +0,9 bar pada 6.600 rpm. Berdasarkan hukum afininitas kompresor sentrifugal (ΔP ∝ N²), pada 3.300 rpm boost yang dihasilkan hanya sekitar +0,225 bar, dan pada 2.200 rpm hanya sekitar +0,10 bar. Sifat progresif ini sangat ramah bagi pengemudi saat keluar tikungan licin. Latihan: perkirakan boost pada putaran 4.950 rpm untuk sistem tersebut.</p>
  <h4>Batas Cakupan</h4><p>Estimasi afininitas orde pertama; kurva aktual dipengaruhi efisiensi volumetrik mesin dan peta kompresor.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan tiga arah turbo vs super vs NA pada Bab 9. Sumber: Stone (2012), Bab 10; Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengeluh 'boost terlambat masuk' setelah memilih supercharger sentrifugal padahal kurva progresif memang sifat alaminya.</p>
  </details>
  <details>
  <summary><h3>C. Pemasangan Intercooler dan BOV pada Supercharger Sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa supercharger sentrifugal juga wajib dilengkapi blow-off valve / bypass valve dan intercooler depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan jalur pipa udara masuk-keluar antara unit sentrifugal, intercooler FMIC, dan throttle body.</p>
  <h4>Poin bahasan</h4><ul><li>Berbeda dari Roots yang biasanya menyatu di intake manifold, unit sentrifugal dipasang di sisi samping blok dengan pipa bertekanan menuju depan.</li><li>Sangat mudah dipasangi intercooler depan (FMIC) air-to-air berefisiensi tinggi.</li><li>Wajib memakai BOV/bypass valve terbuka lebar saat throttle menutup atau idle agar impeler yang terus berputar tidak mengalami surge.</li><li>Kelebihan kemudahan kemasan di ruang mesin sempit (tidak menambah tinggi kap mesin).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>FMIC Front-Mount Intercooler; bypass valve katup pelepas aliran saat idle dan tutup gas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist instalasi sentrifugal: (1) pastikan katup bypass terbuka di posisi vakum idle (sumber vakum dari manifold setelah throttle); (2) gunakan filter udara dingin jauh dari knalpot; (3) arahkan jalur pipa dengan radius tekuk mulus menuju FMIC dan throttle body.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena impeler supercharger sentrifugal terus digerakkan sabuk bahkan saat pedal gas dilepas penuh, pada 3.000 rpm tanpa katup bypass terbuka, impeler terus menekan udara ke pintu throttle yang tertutup dan langsung memasuki area surge. Katup bypass besar (38–50 mm) yang membuka saat vakum tinggi membuang tekanan tersebut secara kontinu. Latihan: sebutkan mengapa katup bypass supercharger sentrifugal jauh lebih sering terbuka dibanding turbocharger.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perancangan jalur udara masuk; kalibrasi sensor MAF/MAP berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknologi FMIC Bab 4 dan BOV Bab 5D ke sistem sentrifugal. Sumber: Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan katup BOV berpegas terlalu keras sehingga tetap tertutup pada saat idle dan menyebabkan panas berlebih di dalam pipa.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Pelumasan: Traction Fluid vs Suplai Oli Mesin</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua jenis transmisi internal pada unit sentrifugal modern (gigi heliks vs planetary traction drive).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan perawatan dan suara operasi antara supercharger sentrifugal ber-oli mesin dan ber-oli mandiri.</p>
  <h4>Poin bahasan</h4><ul><li>Sistem suplai oli mesin (mis. desain lama): memakai oli mesin bertekanan dan membutuhkan saluran bor drain ke karter.</li><li>Sistem mandiri tertutup (self-contained) dengan oli transmisi sintetis khusus (traction fluid pada planetary roller).</li><li>Keunggulan traction drive: sangat senyap karena tidak memakai gigi tajam, tetapi wajib menggunakan cairan traksi asli pabrikan.</li><li>Risiko selip roller dan kerusakan instan jika traction fluid diganti oli mesin biasa.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>traction drive transmisi gesek rol planetari tanpa gigi; traction fluid fluida khusus berkoefisien gesek tinggi di bawah tekanan kontak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist keamanan pelumasan: (1) verifikasi spesifikasi cairan dari kode model blower; (2) bila tipe self-contained, jangan pernah mencampur atau mengganti dengan oli mesin biasa; (3) ganti fluida dan filter kecil sesuai interval pabrikan (biasanya tiap 20.000–40.000 km).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada planetary traction drive modern, torsi ratusan N·m diteruskan melalui lapisan tipis traction fluid yang sesaat mengeras (elastohidrodinamik) pada titik kontak baja. Jika pengguna menuang oli mesin sintetis rendah gesekan (low-friction), rol langsung selip, suhu naik cepat, dan unit rusak parah. Latihan: sebutkan keuntungan utama instalasi sistem self-contained bagi pemilik kendaraan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pedoman pemakaian fluida; teori pelumasan elastohidrodinamik rinci berada di rumpun Tribologi.</p>
  <h4>Keterkaitan</h4><p>Menjadi catatan keandalan praktis penting di Bab 8 sebelum komparasi penuh di Bab 9. Sumber: Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengganti traction fluid dengan oli transmisi otomatis (ATF) atau oli mesin demi menghemat biaya.</p>
  </details>
  <details>
  <summary><h3>E. Pembatasan Boost Mekanis dan Kombinasi dengan Wastegate</h3></summary>
  <p><strong>Catatan:</strong> Mengulas trik rekayasa membatasi boost puncak pada rpm tinggi agar kurva torsi tengah dapat dipertebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan konsep memasang puli kecil (spool cepat) yang dipadukan wastegate pada pipa intake dingin.</p>
  <h4>Poin bahasan</h4><ul><li>Kelemahan sentrifugal adalah boost puncak hanya tercapai di redline.</li><li>Solusi kreatif: gunakan puli kecil agar boost naik cepat di 3.000–4.000 rpm, lalu pasang wastegate/relief valve di pipa bertekanan untuk membuang kelebihan tekanan di atas batas (mis. 0,8 bar) pada 5.000–7.000 rpm.</li><li>Hasilnya: kurva boost lebih datar mendekati karakter twin-screw/turbo.</li><li>Harga yang dibayar: daya parasitik ekstra di putaran atas tetap ada karena impeler memutar lebih kencang dan membuang udara terkompresi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>intake boost relief pembuangan udara bertekanan berlebih untuk meratakan kurva boost.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi teknik pembatasan boost: (1) pastikan kecepatan impeler di redline tetap di bawah batas maksimum pabrikan; (2) ukur kenaikan temperatur udara dan beban parasitik tambahan; (3) tentukan apakah pengorbanan efisiensi sepadan dengan perbaikan torsi menengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah blower dengan puli standar mencapai 0,9 bar di 6.600 rpm (0,225 bar di 3.300 rpm), memperkecil puli 20% menaikkan putaran impeler 1,25× sehingga boost teoritis pada 3.300 rpm melonjak menjadi ≈ 0,35 bar (+56% lebih kuat!). Namun di 6.600 rpm boost akan melebihi 1,4 bar sehingga relief valve diatur membuang kelebihan di atas 0,9 bar. Latihan: sebutkan dampak konsumsi bahan bakar teknik ini saat sering memacu rpm puncak.</p>
  <h4>Batas Cakupan</h4><p>Trik rekayasa aplikasi khusus; tidak menggantikan desain turbo/twin-screw jika efisiensi puncak menjadi prioritas utama.</p>
  <h4>Keterkaitan</h4><p>Menutup blok supercharger Bab 7–8 dan menuju matriks perbandingan Bab 9. Sumber: Heywood (2018), Bab 6; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengecilkan puli secara ekstrem demi torsi tengah tanpa mengecek batas overspeed impeler pada redline.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Perbandingan Komprehensif: Turbocharger vs Supercharger vs NA</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh parameter termodinamis, mekanis, akustik, kemasan, dan biaya ke dalam matriks pengambilan keputusan objektif antar-arsitektur pengisian udara.</p>
  <details>
  <summary><h3>A. Perbandingan Efisiensi Termal dan Konsumsi Bahan Bakar</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi keseluruhan sistem berdasarkan pemanfaatan energi gas buang vs beban parasitik poros engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi mengapa turbocharger unggul di efisiensi bahan bakar tunak dan cruising dibanding supercharger.</p>
  <h4>Poin bahasan</h4><ul><li>Turbocharger memanfaatkan kembali sebagian entalpi gas buang → efisiensi termal sistem tertinggi.</li><li>Supercharger mengambil daya langsung dari poros engkol → rugi parasitik permanen saat beban penuh.</li><li>Mesin NA terbaik dalam kesederhanaan, tetapi pada ukuran besar mengalami rugi pemompaan dan gesekan lebih tinggi di beban parsial.</li><li>Pengaruh enrichment bahan bakar saat boost tinggi terhadap efisiensi nyata jalan raya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>η_b efisiensi termal rem (brake thermal efficiency); BSFC Brake Specific Fuel Consumption (g/kWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah komparasi efisiensi: (1) bandingkan pada daya sama di beban jelajah (mis. 30% beban) dan beban penuh (100%); (2) sertakan nilai daya parasitik supercharger atau rugi backpressure turbo; (3) perhatikan bobot total sistem terhadap massa kendaraan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mencapai daya keluaran bersih 250 kW pada mesin bensin, supercharger twin-screw mungkin harus menghasilkan daya indikator ekstra ~22 kW (total ~272 kW) untuk memutar rotornya, sehingga BSFC beban penuh lebih tinggi daripada turbocharger yang memperoleh sebagian besar daya kompresor dari energi sisa gas buang. Pada beban jelajah ringan, mesin NA kecil tetap sangat efisien karena tidak ada beban ekstra selain gesekan internal. Latihan: sebutkan kondisi operasi di mana mesin turbo kecil paling mengungguli mesin NA besar.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan bersifat komparatif tingkat sistem; peta BSFC spesifik tiap mesin berbeda.</p>
  <h4>Keterkaitan</h4><p>Merangkum aspek termal dari Bab 1, 2, 7, dan 8. Sumber: Heywood (2018), Bab 1 &amp; Bab 6; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan turbocharger tidak memengaruhi efisiensi pada semua putaran tanpa memperhitungkan rugi pemompaan saat backpressure tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Kurva Torsi, Respons Transien, dan Kemampuan Berkendara</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rasa berkendara (drivability) dari idle hingga redline antara keempat arsitektur utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan bentuk kurva torsi dan kecepatan respons dengan kebutuhan jenis kendaraan.</p>
  <h4>Poin bahasan</h4><ul><li>Mesin NA: respons throttle instan paling linear dan dapat diprediksi, tetapi torsi rendah untuk kapasitas sama.</li><li>Roots/twin-screw: respons instan setara NA dengan lonjakan torsi kuat langsung dari idle.</li><li>Turbocharger: kurva torsi meja (flat torque plateau) tebal di putaran menengah, namun memiliki jeda lag kecil.</li><li>Sentrifugal supercharger: kurva linear-progresif yang makin kuat mendekati redline.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>time-to-torque waktu yang dibutuhkan torsi mencapai 90% target pasca-injakan gas penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeringkatan respons: urutkan (1) respons instan awal (&lt; 0,2 s): NA, Roots/twin-screw, sentrifugal; (2) respons turbo modern twin-scroll/e-turbo: 0,3–0,8 s; (3) turbo tunggal besar klasik: &gt; 1,0–2,0 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kendaraan off-road/penarik beban berat di tanjakan curam pada 1.500 rpm membutuhkan torsi segera saat gas disentuh sedikit → twin-screw atau diesel VGT sangat unggul. Sebaliknya, mobil balap sirkuit kecepatan tinggi atau sedan jalan tol lebih menikmati efisiensi dan tenaga atas turbo twin-scroll modern atau sentrifugal. Latihan: pilih arsitektur terbaik untuk mobil kompak harian irit berdaya 130 kW.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi kualitatif-kuantitatif karakteristik torsi; penyetelan pedal throttle elektronik dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menyatukan temuan lag Bab 6 dan karakteristik blower Bab 7–8. Sumber: Stone (2012), Bab 10; Watson &amp; Janota (1982), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka daya puncak (horsepower) di brosur satu-satunya ukuran kelincahan kendaraan di jalan raya.</p>
  </details>
  <details>
  <summary><h3>C. Beban Termal, Kompleksitas Kemasan, dan Bobot Total</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi ruang mesin, perpipaan, kebutuhan pendingin tambahan, dan distribusi bobot depan kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi hambatan kemasan fisik utama saat memilih antara turbo dan supercharger.</p>
  <h4>Poin bahasan</h4><ul><li>Turbocharger: pipa panas di sekitar mesin, butuh heat shield, saluran oli/air masuk-keluar, downpipe besar, dan intercooler depan.</li><li>Roots/twin-screw: kompak duduk di atas V-valley (tidak ada pipa panas panjang), tetapi menambah tinggi mesin dan bobot di atas titik berat.</li><li>Sentrifugal: mudah dipasang dengan braket samping mesin, tidak perlu memodifikasi knalpot/manifold buang.</li><li>Dampak panas ruang mesin terhadap keandalan kabel, selang karet, dan oli mesin.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>heat shielding pelindung panas radiasi; engine bay packaging penataan ruang mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist kemasan fisik: (1) periksa jarak bebas antara rumah turbin dan komponen plastik/rem/kabel; (2) pastikan ketinggian kap mesin cukup jika memakai Roots/twin-screw; (3) evaluasi panjang pipa bertekanan dan ruang penempatan FMIC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada konversi retrofit mesin V8 klasik dengan kap mesin rapat dan sistem knalpot header sudah bagus, memasang supercharger sentrifugal di sisi depan jauh lebih sederhana dan murah dibanding merakit manifold buang kustom untuk dua unit turbocharger lengkap dengan jalur drain oli ke karter. Latihan: sebutkan satu keunggulan kemasan twin-turbo paralel dibanding single-turbo besar pada mesin V8.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pertimbangan tata letak mekanis; simulasi aliran udara bawah kap tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek teknis desain sistem. Sumber: Stone (2012), Bab 10; Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pemasangan pelindung panas (heat shield) dan pelapis termal saat menata jalur pipa turbin di dekat master rem atau kabel kelistrikan.</p>
  </details>
  <details>
  <summary><h3>D. Aspek Biaya Awal, Perawatan, dan Umur Pakai</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbandingan ekonomi siklus hidup antara sistem NA, turbocharger, dan supercharger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan komponen biaya investasi awal, interval servis, dan risiko kerusakan mahal antar-sistem.</p>
  <h4>Poin bahasan</h4><ul><li>Mesin NA: biaya awal terendah dan komponen bergerak paling sedikit → keandalan tertinggi.</li><li>Turbocharger OEM: sangat ekonomis pada produksi massal modern, umur pakai 150.000–250.000 km jika pelumasan/pendinginan terjaga.</li><li>Supercharger kit aftermarket: biasanya lebih mahal di awal (unit + braket + puli + injektor), tetapi bebas masalah oli panas/jelaga knalpot.</li><li>Risiko biaya perbaikan jika terjadi kegagalan katastropik (serpihan roda kompresor masuk ke ruang bakar).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>TCO Total Cost of Ownership (biaya beli + bahan bakar + perawatan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis biaya sederhana: bandingkan selisih biaya pembelian/pemasangan terhadap potensi penghematan bahan bakar tahunan dan biaya perawatan rutin (oli lebih sering untuk turbo, oli mandiri + sabuk untuk supercharger).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mobil penumpang 1,5 L turbo vs 2,0 L NA dengan jarak tempuh 20.000 km/tahun, jika turbo menghemat 1,0 L/100 km (200 L/tahun ≈ Rp2.400.000/tahun pada harga Rp12.000/L), maka keunggulan efisiensi harus dibandingkan dengan biaya penggantian oli sintetis berkualitas tinggi yang lebih disiplin dan risiko penggantian CHRA pada usia pakai lanjut. Latihan: sebutkan dua kebiasaan pengemudi yang paling efektif memperpanjang umur turbocharger.</p>
  <h4>Batas Cakupan</h4><p>Estimasi ilustratif ekonomi rekayasa; harga suku cadang aktual bervariasi menurut merek dan wilayah.</p>
  <h4>Keterkaitan</h4><p>Membantu pengambilan keputusan praktis bagi insinyur produk maupun pemilik armada. Sumber: Heywood (2018), Bab 1 &amp; Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghemat biaya dengan memakai oli mineral kualitas rendah pada mesin turbo modern yang bekerja pada suhu CHRA sangat tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Keputusan Pemilihan Arsitektur untuk Berbagai Aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh parameter Bab 9A–D ke dalam tabel keputusan untuk 5 skenario aplikasi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan dan membenarkan pilihan arsitektur pengisian udara terbaik untuk kendaraan penumpang, truk diesel, kapal, dan balap.</p>
  <h4>Poin bahasan</h4><ul><li>Mobil penumpang harian/ekonomi: turbocharger tunggal kecil atau twin-scroll (efisiensi + downsizing).</li><li>Truk kargo berat &amp; alat berat: diesel turbo VGT atau compound (torsi bawah + efisiensi + altitude recovery).</li><li>Kapal laut &amp; genset stasioner: turbocharger tunggal efisiensi tinggi (beban tunak kontinu).</li><li>Mobil sport/track &amp; modifikasi klasik: tergantung prioritas (twin-screw untuk torsi, sentrifugal untuk progresif, turbo untuk tenaga puncak).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>matriks skor berbobot kriteria rekayasa (efisiensi, respons, bobot, biaya, keandalan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: (1) tetapkan bobot kriteria sesuai profil misi (mis. kapal laut: efisiensi &amp; keandalan 70%, respons transien 10%); (2) beri skor 1–5 setiap arsitektur; (3) pilih skor total tertinggi sambil memeriksa apakah syarat kemasan dan batas anggaran terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin kapal penumpang yang berjalan 85% waktu pada beban konstan 75% rpm nominal, turbocharger tunggal ber-A/R besar unggul mutlak karena efisiensi termal tertinggi dan bebas lag berarti pada pelayaran tunak. Sebaliknya, mesin mobil drag balap tanpa batas biaya bahan bakar dapat memilih twin-screw besar atau twin-turbo besar sesuai regulasi kelas. Latihan: buat matriks skor sederhana untuk memilih antara NA, turbo twin-scroll, dan Roots pada kendaraan pickup pekerja perkebunan.</p>
  <h4>Batas Cakupan</h4><p>Panduan keputusan tingkat arsitektur; detail spesifik mesin diesel dan kapal diperdalam di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menutup blok perbandingan sistem sebelum masuk ke topik dampak kompresi efektif (Bab 10–11). Sumber: Watson &amp; Janota (1982), Bab 1; Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Meniru konfigurasi kendaraan balap untuk dipakai pada kendaraan komuter harian atau beban berat tanpa menyesuaikan profil misi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengaruh Pengisian Paksa terhadap Rasio Kompresi Efektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa mesin bertekanan boost tinggi hampir selalu memakai rasio kompresi geometris lebih rendah daripada mesin NA serta konsep rasio kompresi efektif (ECR).</p>
  <details>
  <summary><h3>A. Rasio Kompresi Geometris (CR) vs Rasio Kompresi Efektif (ECR)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan rasio volume silinder statis dengan tekanan kompresi akhir sesungguhnya saat udara sudah bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio kompresi efektif (ECR) sebagai indikator awal beban tekanan silinder.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi CR geometris: r_c = V_max / V_min (sama dengan volume total dibagi volume ruang bakar).</li><li>Pengaruh tekanan boost absolut P_boost (dalam atmosfer/bar) terhadap massa udara awal sebelum langkah kompresi.</li><li>Rumus pendekatan ECR praktis (berbasis tekanan awal): ECR ≈ r_c · (P_2/P_atm) atau pendekatan politropik berbasis penutupan katup isap (IVC).</li><li>Mengapa mesin bensin NA memakai CR 10:1–12:1 sedangkan turbo konvensional memakai 8,5:1–10,5:1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>r_c rasio kompresi geometris; ECR Effective Compression Ratio; P_2 tekanan absolut intake (bar); θ_IVC sudut penutupan katup isap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi ECR sederhana (basis rasio tekanan absolut): ECR = r_c × (P_abs_intake / P_atm). Untuk evaluasi lebih teliti dengan waktu tutup katup isap (Miller/Atkinson), ganti r_c dengan r_dinamis dari volume silinder saat IVC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin bensin NA memiliki r_c = 10,5:1 pada 1,0 bar absolut (ECR = 10,5). Mesin turbo disetel dengan r_c = 9,0:1 pada boost +1,0 bar gauge (P_abs = 2,0 bar), maka ECR ≈ 9,0 × 2,0 = 18,0 (beban tekanan akhir jauh lebih tinggi!). Bandingkan dengan turbo pada boost +0,5 bar (P_abs = 1,5 bar) dan r_c = 9,5:1 yang menghasilkan ECR ≈ 14,25. Latihan: hitung ECR bila mesin bensin r_c = 8,5:1 diberi boost +1,5 bar gauge di permukaan laut.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan komparatif cepat untuk desain awal; simulasi pembakaran 3-D silinder berada di Buku 15 dan Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemahaman sebelum menganalisis batas ketukan (knock) pada Bab 11. Sumber: Heywood (2018), Bab 2 &amp; Bab 9; Pulkrabek (2003), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa menurunkan CR statis membuat tekanan akhir ruang bakar lebih rendah bahkan setelah boost besar ditambahkan.</p>
  </details>
  <details>
  <summary><h3>B. Tekanan dan Temperatur Akhir Langkah Kompresi (TDC)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kondisi termodinamis campuran udara-bahan bakar sesaat sebelum busi memercik pada mesin turbo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung P_TDC dan T_TDC politropik serta membandingkan pengaruh menaikkan CR vs menaikkan boost.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan politropik kompresi: P_TDC = P_2 · r_c^n dan T_TDC = T_2 · r_c^{n−1} (dengan eksponen politropik n ≈ 1,30–1,35 untuk campuran udara-bahan bakar).</li><li>Sensitivitas tinggi T_TDC terhadap suhu udara masuk keluar intercooler (T_2).</li><li>Mengapa menaikkan boost +0,5 bar sering memberi densitas lebih besar dengan kenaikan T_TDC lebih kecil (jika ber-intercooler) daripada menaikkan CR statis.</li><li>Pengaruh batas tekanan puncak silinder (P_max) terhadap kekuatan mekanis gasket kepala silinder dan baut blok.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>n eksponen politropik (~1,32); P_TDC tekanan akhir kompresi (tanpa pembakaran); T_TDC temperatur akhir kompresi (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung kondisi TDC: (1) tentukan P_2 (absolut) dan T_2 (K) setelah intercooler; (2) hitung P_TDC = P_2 · r_c^{1,32}; (3) hitung T_TDC = T_2 · r_c^{0,32}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin turbo r_c = 9,0:1 dengan P_2 = 2,0 bar absolut dan T_2 = 325 K (52 °C pasca-intercooler), menggunakan n = 1,32. Maka r_c^{1,32} = 9,0^{1,32} = 18,18 dan r_c^{0,32} = 2,020. Diperoleh P_TDC = 2,0×18,18 = 36,36 bar dan T_TDC = 325×2,020 = 656,5 K (383,4 °C). Bila intercooler dilepas sehingga T_2 naik ke 390 K, maka T_TDC melonjak menjadi 787,8 K (514,7 °C — sangat rawan detonasi!). Latihan: hitung T_TDC bila r_c diturunkan dari 9,0 menjadi 8,0 pada T_2 = 325 K.</p>
  <h4>Batas Cakupan</h4><p>Analisis kompresi adiabatik/politropik sederhana sebelum pembakaran; puncak tekanan pembakaran aktual jauh lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisika mengapa intercooler Bab 4 krusial bagi ketahanan knock Bab 11. Sumber: Heywood (2018), Bab 5 &amp; Bab 9; Pulkrabek (2003), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek kenaikan T_2 pasca-kompresor dan hanya fokus menurunkan CR statis demi menghindari ketukan.</p>
  </details>
  <details>
  <summary><h3>C. Siklus Miller dan Atkinson pada Mesin Turbo Modern</h3></summary>
  <p><strong>Catatan:</strong> Memahami teknik menutup katup isap lebih awal (EIVC) atau lambat (LIVC) untuk menurunkan kompresi efektif tanpa mengorbankan rasio ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan prinsip siklus Miller (EIVC/LIVC + boost) dengan penurunan rasio kompresi geometris biasa.</p>
  <h4>Poin bahasan</h4><ul><li>Pada mesin konvensional, menurunkan CR otomatis menurunkan rasio ekspansi → efisiensi termal merosot.</li><li>Siklus Miller mempertahankan CR geometris tinggi (11:1–12,5:1) namun menutup katup isap lebih awal/lambat sehingga volume kompresi efektif lebih kecil (r_dinamis ≈ 8:1–9:1).</li><li>Pengisian paksa turbo/supercharger mengkompensasi penurunan udara masuk akibat penutupan katup isap tersebut.</li><li>Hasilnya: T_TDC lebih rendah (tahan knock) sekaligus rasio ekspansi tetap panjang (efisiensi termal tinggi!).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>EIVC Early Intake Valve Closing; LIVC Late Intake Valve Closing; r_e rasio ekspansi geometris; r_c,eff rasio kompresi dinamis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip verifikasi Miller: pastikan r_e &gt; r_c,eff (ekspansi lebih panjang daripada kompresi efektif) dan kompensasikan densitas udara dengan rasio tekanan boost lebih tinggi melalui VVT (Variable Valve Timing).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah mesin bensin turbo modern memakai r_e = 12,0:1 secara geometris, namun katup isap ditutup lambat (LIVC) sehingga volume udara yang mulai terkompresi hanya tersisa 70% dari langkah penuh → rasio kompresi efektif dinamisnya hanya r_c,eff ≈ 1 + 0,70×(12−1) = 8,7:1. Karena ekspansi tetap 12,0:1 sementara kompresi efektif hanya 8,7:1, efisiensi termal naik signifikan pada beban parsial. Latihan: hitung r_c,eff bila LIVC menyisakan 75% volume langkah pada r_e = 11,5:1.</p>
  <h4>Batas Cakupan</h4><p>Pengantar prinsip termodinamika siklus; perancangan profil bubungan (cam lobe) rinci berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kemajuan VVT dengan efisiensi downsizing Bab 1C. Sumber: Heywood (2018), Bab 5 &amp; Bab 6; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan rasio kompresi geometris secara drastis pada mesin turbo modern padahal efisiensi beban parsial akan memburuk tajam.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Desain Piston, Cincin, dan Ruang Bakar untuk Mesin Boost</h3></summary>
  <p><strong>Catatan:</strong> Meninjau adaptasi mekanis utama dalam silinder yang menerima tekanan dan panas pengisian paksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan penggunaan piston cekung (dish piston), celah ring lebih lebar, dan gasket MLS pada mesin turbo.</p>
  <h4>Poin bahasan</h4><ul><li>Piston cekung (dished piston) menurunkan CR statis sekaligus menjaga bentuk ruang bakar kompak.</li><li>Celah ujung cincin piston atas (top ring end gap) dibuat sedikit lebih lebar karena suhu puncak piston lebih tinggi; celah terlalu rapat menyebabkan ujung ring bertemu (ring butting) dan memecahkan ring land.</li><li>Penggunaan gasket kepala silinder Multi-Layer Steel (MLS) dan baut kepala silinder berkekuatan tinggi (head studs).</li><li>Jet oli pendingin bawah mahkota piston (piston oil squirter).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ring end gap celah sambungan cincin piston (mm); MLS Multi-Layer Steel head gasket; quench/squish area celah tepi ruang bakar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist kesiapan blok internal mesin turbo: (1) pastikan rasio kompresi sesuai bahan bakar (RON/oktan); (2) sesuaikan celah ring piston sesuai spesifikasi pabrikan untuk aplikasi boost; (3) periksa kerataan permukaan blok dan kepala silinder untuk gasket MLS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin NA berdiameter bore 86 mm sering memakai celah ring atas sekitar 0,25–0,30 mm. Saat dikonversi menjadi turbo beban tinggi, ekspansi termal cincin atas meningkat sehingga celah ring atas umum diperlebar ke sekitar 0,45–0,55 mm guna mencegah ring butting akibat panas berlebih. Latihan: jelaskan mengapa suhu piston bagian atas pada mesin turbo meningkat signifikan dibanding mesin NA pada RPM sama.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan dasar modifikasi mekanis internal; perhitungan tegangan elemen hingga piston berada di rumpun Perancangan Mekanikal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan beban tekanan TDC Bab 10B dengan keandalan struktural mesin. Sumber: Pulkrabek (2003), Bab 2; Heywood (2018), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan tekanan boost besar pada blok NA tanpa memeriksa lebar celah ring piston dan kekuatan gasket kepala silinder.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan Rasio Kompresi Mesin Bensin Turbo vs Diesel Turbo</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa mesin diesel tetap mempertahankan CR tinggi (15:1–18:1) meski memakai tekanan boost sangat besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan fundamental kebutuhan pengapian otomatis diesel vs pencegahan detonasi bensin.</p>
  <h4>Poin bahasan</h4><ul><li>Mesin bensin (SI): udara + bahan bakar dikompresi bersamaan → CR wajib dibatasi agar campuran tidak menyala sendiri sebelum busi memercik (knock).</li><li>Mesin diesel (CI): hanya udara murni yang dikompresi → bahan bakar disuntikkan menjelang TDC → CR harus tinggi agar udara cukup panas untuk auto-ignition saat start dingin.</li><li>Namun diesel turbo modern tetap sedikit menurunkan CR (dari ~20–22:1 di NA menjadi ~15–17:1 di turbo) guna menahan tekanan puncak silinder P_max.</li><li>Konsekuensi struktur: blok mesin diesel jauh lebih berat dan kokoh daripada mesin bensin seukuran.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>SI Spark Ignition (bensin); CI Compression Ignition (diesel); P_max tekanan pembakaran puncak maksimum (bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan cepat: (1) jika SI → batas utama adalah detonasi (knock) sehingga CR diturunkan + oktan tinggi; (2) jika CI → batas utama adalah tekanan mekanis puncak P_max dan emisi NOx sehingga CR tetap tinggi namun sedikit dikurangi saat boost naik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin diesel common-rail turbo modern dengan r_c = 16,0:1 diberi boost absolut 2,8 bar dan T_2 = 330 K (n = 1,35). Tekanan TDC tanpa pembakaran saja mencapai P_TDC = 2,8 × 16^{1,35} = 2,8 × 42,22 = 118,2 bar! Ketika solar disuntikkan dan terbakar, tekanan puncak P_max dengan mudah melampaui 160–200 bar. Latihan: hitung T_TDC pada kondisi diesel tersebut (gunakan T_2 · 16^{0,35}).</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan perbedaan konseptual utama; detail pembakaran injeksi langsung diesel dibahas di Buku 15/17.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar teknis bagi Bab 12 (Turbocharger Diesel dan Marine). Sumber: Heywood (2018), Bab 1 &amp; Bab 10; Watson &amp; Janota (1982), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin diesel turbo tidak dapat mengalami batas tekanan mekanis karena tidak mengenal fenomena knock busi seperti mesin bensin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Detonasi (Knock), Pre-Ignition, dan LSPI pada Mesin Turbo</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan batasan pembakaran paling kritis pada mesin bensin bertekanan boost, termasuk fenomena modern Low-Speed Pre-Ignition (LSPI).</p>
  <details>
  <summary><h3>A. Mekanisme Ketukan (Knock) dan Batas Oktan pada Mesin Turbo</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pengisian paksa meningkatkan risiko auto-ignition gas akhir (end-gas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi faktor utama pemicu knock (tekanan, suhu, waktu tunggu, dan kualitas oktan bahan bakar).</p>
  <h4>Poin bahasan</h4><ul><li>Ketukan terjadi saat end-gas menyala serentak sendiri sebelum muka nyala busi mencapainya.</li><li>Pengisian paksa menaikkan tekanan sekaligus suhu awal end-gas → waktu tunda penyalaan (ignition delay) memendek drastis.</li><li>Peran Research Octane Number (RON) dalam menahan auto-ignition.</li><li>Dampak fisik knock berulang: erosi mahkota piston, patah ring land, dan kerusakan bantalan batang piston.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>RON Research Octane Number; end-gas campuran sisa yang belum terbakar di tepi ruang bakar; τ_id ignition delay.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi knock berurutan: (1) pastikan efisiensi intercooler baik agar IAT rendah; (2) gunakan bahan bakar beroktan sesuai spesifikasi pabrikan; (3) jika perlu, mundurkan sudut pengapian (timing retard) atau turunkan boost target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin turbo modern bensin yang dirancang untuk RON 95 (mis. oktan 95) saat diisi bahan bakar RON 90 di cuaca 35 °C dapat mengalami sensor knock mendeteksi getaran 6–8 kHz. ECU terpaksa memundurkan pengapian 6°–8° CA sehingga tenaga turun dan suhu EGT naik. Latihan: sebutkan dua kerugian termal akibat terlalu banyak memundurkan sudut pengapian.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada batasan pembakaran terkait pengisian paksa; kimia rinci pembakaran hidrokarbon berada di Buku 15 dan Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan temperatur TDC Bab 10B dengan keselamatan ruang bakar. Sumber: Heywood (2018), Bab 9; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan boost tinggi pada bahan bakar oktan rendah hanya karena suara ketukan tidak terdengar di dalam kabin.</p>
  </details>
  <details>
  <summary><h3>B. Low-Speed Pre-Ignition (LSPI) pada Mesin Turbo Injeksi Langsung</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pre-ignition putaran rendah (LSPI) yang merusak dari knock konvensional pasca-percik busi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mekanisme pemicu tetesan oli-bensin pada LSPI dan tindakan pencegahannya.</p>
  <h4>Poin bahasan</h4><ul><li>LSPI terjadi pada beban sangat tinggi di putaran rendah (1.200–2.500 rpm) sebelum busi memercik.</li><li>Pemicu umum: tetesan campuran oli pelumas dan bahan bakar (spray wall-wetting) yang lepas dari dinding silinder.</li><li>Dapat memicu super-knock dengan lonjakan tekanan puncak ekstrem (&gt;150–200 bar dalam satu siklus).</li><li>Solusi industri: oli API SP / ILSAC GF-6 (kandungan kalsium lebih rendah), kontrol downshifting, dan injeksi bertahap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>LSPI Low-Speed Pre-Ignition; API SP standar oli pelumas modern untuk perlindungan LSPI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencegahan LSPI bagi operator: (1) hindari menginjak gas penuh (WOT) di gigi tinggi pada putaran sangat rendah (lugging); (2) gunakan oli bersertifikasi API SP / ILSAC GF-6 sesuai viskositas pabrikan; (3) pastikan injektor tidak bocor atau menetes.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menginjak pedal gas 100% saat melaju 40 km/jam di gigi 5 (putaran 1.400 rpm) pada mesin 1,5 L turbo GDI menghasilkan beban BMEP tinggi dengan waktu tinggal campuran lama di dalam silinder — kondisi puncak terjadinya LSPI. Menurunkan satu gigi ke gigi 3 (2.400 rpm) segera menurunkan risiko tersebut secara drastis. Latihan: sebutkan perbedaan waktu terjadinya LSPI dibanding knock biasa relatif terhadap percikan busi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gejala operasional dan pencegahan praktis; studi kimia aditif oli rinci berada di rumpun Tribologi.</p>
  <h4>Keterkaitan</h4><p>Menjawab risiko khusus downsizing dan downspeeding Bab 1C. Sumber: Heywood (2018), Bab 9; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan oli mobil lama beraditif kalsium sangat tinggi pada mesin bensin turbo GDI modern.</p>
  </details>
  <details>
  <summary><h3>C. Pengayaan Bahan Bakar (Fuel Enrichment) dan Suhu EGT</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa mesin turbo bensin memakai campuran kaya (λ &lt; 1) saat beban penuh tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek pendinginan penguapan bahan bakar terhadap perlindungan komponen turbin dan katalis.</p>
  <h4>Poin bahasan</h4><ul><li>Berbeda dari kondisi cruising stoikiometri (AFR 14,7:1, λ = 1,0), pada boost penuh mesin bensin sering berjalan di λ = 0,78–0,88 (AFR 11,5–12,9:1).</li><li>Kelebihan bensin yang tidak terbakar menyerap panas melalui kalor laten penguapan dan menurunkan suhu puncak pembakaran serta EGT.</li><li>Melindungi katup buang, rumah turbin, dan catalytic converter dari kelelahan termal.</li><li>Konsekuensi: konsumsi bahan bakar naik pada beban penuh (aspek emisi dibahas di Buku 20).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>λ = AFR_aktual / AFR_stoik rasio udara berlebih; EGT Exhaust Gas Temperature (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi keamanan termal beban penuh: (1) pantau pembacaan sensor wideband O2 (λ); (2) pastikan EGT sebelum turbin tetap di bawah batas pabrikan (umumnya ≤ 900–980 °C untuk bensin standar); (3) koreksi bila campuran terlihat terlalu kurus (λ &gt; 0,92 pada boost tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin bensin dengan AFR stoikiometri 14,7:1, target aman saat boost +1,2 bar umumnya sekitar AFR 11,8:1 (λ = 11,8/14,7 = 0,803). Artinya ada kelebihan bahan bakar sekitar 24,6% dibanding stoikiometri yang berfungsi menurunkan suhu gas buang hingga 80–120 °C. Latihan: hitung nilai λ bila pembacaan wideband pada beban penuh menunjukkan AFR 12,5:1.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsi proteksi termal sisi turbin; optimasi tabel injeksi berada di Buku 22 dan dampak emisi di Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi diagnosis lean/rich Bab 13. Sumber: Heywood (2018), Bab 9; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyetel mesin turbo bensin berjalan kurus (λ = 1,0) pada boost penuh demi menghemat bensin, yang berujung pada melelehnya katup buang dan turbin.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Pendingin Udara dan Pengapian terhadap Margin Knock</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana perubahan IAT, temperatur cairan pendingin, dan sudut pengapian menggeser batas ketukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun hubungan kualitatif antara penurunan IAT dan ruang gerak pengapian aman (timing margin).</p>
  <h4>Poin bahasan</h4><ul><li>Kenaikan IAT setiap 10 °C mempersempit margin knock dan memaksa ECU memundurkan pengapian beberapa derajat.</li><li>Pengapian terlalu maju (over-advanced) menaikkan tekanan puncak tepat di dekat TDC → rawan knock dan beban baut kepala silinder.</li><li>Penggunaan busi ber-heat range satu tingkat lebih dingin (colder spark plug) pada modifikasi boost tinggi untuk mencegah hot spot.</li><li>Jarak celah busi (spark plug gap) yang sedikit dipersempit agar percikan tidak 'padam' (spark blowout) oleh kerapatan udara tinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>MBT Minimum advance for Best Torque; spark blowout kegagalan loncatan bunga api akibat densitas gas sangat tinggi; heat range tingkat disipasi panas busi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pengapian mesin turbo: (1) periksa kondisi busi dan koil setiap 20.000–40.000 km; (2) bila terjadi misfire hanya saat boost puncak (spark blowout), periksa celah busi terhadap spesifikasi boost; (3) jaga sistem pendingin mesin dan intercooler optimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin bensin NA sering memakai celah busi 1,0–1,1 mm. Pada mesin turbo berboost tinggi (+1,5 bar), densitas udara saat TDC berlipat ganda sehingga tegangan tembus listrik naik drastis; celah busi kerap dipersempit menjadi 0,65–0,75 mm agar bunga api tetap stabil. Latihan: sebutkan gejala fisik khas saat terjadi spark blowout pada uji akselerasi beban penuh.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interaksi termal/elektrik ruang bakar mesin turbo; rangkaian koil pengapian dibahas di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan pengamanan mekanis Bab 10D. Sumber: Heywood (2018), Bab 9; Pulkrabek (2003), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai busi standar ber-heat range terlalu panas untuk penggunaan boost tinggi berkepanjangan di sirkuit.</p>
  </details>
  <details>
  <summary><h3>E. Batas Tekanan Silinder dan Proteksi Fail-Safe</h3></summary>
  <p><strong>Catatan:</strong> Merangkum strategi berlapis pabrikan untuk mencegah kerusakan fatal saat terjadi anomali pembakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan hierarki respons fail-safe dari pengurangan pengapian hingga pembatasan boost (limp mode).</p>
  <h4>Poin bahasan</h4><ul><li>Tahap 1: sensor knock mendeteksi anomali → mundurkan sudut pengapian cepat pada silinder terkait.</li><li>Tahap 2: bila knock berlanjut → turunkan target boost (turunkan duty cycle wastegate / buka VGT).</li><li>Tahap 3: kondisi ekstrem (overboost/overheat) → aktifkan limp mode dengan membatasi bukaan throttle dan putaran mesin.</li><li>Pentingnya tidak mematikan sensor knock atau batas fail-safe pada modifikasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>limp mode mode perlindungan darurat pembatasan torsi dan daya mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi kejadian limp mode: (1) periksa riwayat kondisi saat terjadi (kecepatan, gigi, suhu luar, bahan bakar); (2) catat parameter terakhir (boost puncak, AFR, IAT); (3) perbaiki akar masalah mekanis sebelum menghapus peringatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika selang intercooler pecah di jalan tol, udara terbuang namun turbo berputar melebihi batas (overspeed) demi mengejar target tekanan yang tidak tercapai. Sistem proteksi modern akan memutus mode boost dan masuk limp mode guna menyelamatkan poros turbo dari kerusakan. Latihan: urutkan tiga tindakan proteksi berjenjang ketika mesin turbo mendeteksi knock berat berkelanjutan.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan strategi perlindungan sistem; logika firmware ECU berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan pembakaran/kompresi (Bab 10–11) sebelum masuk ke aplikasi diesel berat &amp; kelautan (Bab 12). Sumber: Stone (2012), Bab 10; Heywood (2018), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghapus kode gangguan limp mode berulang kali dan langsung memacu mesin kembali tanpa memeriksa kebocoran atau oktan bahan bakar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Turbocharger Diesel Tugas Berat dan Marine (Kelautan)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas karakteristik khusus turbocharging pada mesin diesel komersial, alat berat, pembangkit stasioner, dan kapal laut yang bekerja pada beban tinggi terus-menerus.</p>
  <details>
  <summary><h3>A. Karakteristik Aliran Gas Buang dan Suhu Mesin Diesel</h3></summary>
  <p><strong>Catatan:</strong> Membedakan syarat desain turbocharger diesel dari mesin bensin berdasarkan AFR kurus dan suhu gas buang lebih rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa turbocharger diesel tidak memerlukan throttle body maupun BOV konvensional.</p>
  <h4>Poin bahasan</h4><ul><li>Mesin diesel beroperasi dengan udara berlebih (lean, λ &gt; 1,2–3,0) dan daya diatur oleh jumlah bahan bakar, bukan throttle.</li><li>Tidak adanya throttle body berarti tidak terjadi lonjakan vakum penutup gas → tidak memerlukan BOV/CBV.</li><li>Suhu gas buang diesel lebih rendah (550–800 °C pada beban penuh) sehingga material turbin lebih awet dan VGT sangat ekonomis.</li><li>Tekanan boost diesel umumnya jauh lebih tinggi (1,5–3,5 bar gauge) dibanding bensin harian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>AFR_diesel rasio udara-bahan bakar diesel (tipikal 18–50:1); BOV tidak dibutuhkan karena aliran ke silinder selalu terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan parameter diesel vs bensin: bandingkan (1) keberadaan throttle; (2) suhu EGT maksimum; (3) rentang rasio tekanan kompresor Π_c; (4) mekanisme kontrol boost (VGT/wastegate vs internal wastegate).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin diesel 4,5 L dengan boost absolut 3,0 bar (Π_c ≈ 3,0), suhu gas buang keluar silinder hanya berkisar 680–750 °C meskipun bekerja 100% beban sepanjang hari. Sebagai perbandingan, mesin bensin pada boost 1,2 bar dapat dengan mudah melampaui 920 °C jika tidak diperkaya. Latihan: mengapa mesin diesel turbo umumnya mengalami suara 'compressor surge' jauh lebih jarang dibanding mesin bensin turbo?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interaksi turbo-diesel dasar; emisi partikulat dan SCR/DPF dibahas di Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rasio kompresi diesel Bab 10E dengan aplikasi lapangan. Sumber: Watson &amp; Janota (1982), Bab 1 &amp; Bab 9; Heywood (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan resep penempatan BOV mesin bensin ke mesin diesel tanpa menyadari tidak adanya katup gas (throttle) penahan udara.</p>
  </details>
  <details>
  <summary><h3>B. Turbocharger Kapal Laut (Marine) dan Sistem Air Pendingin Laut</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan adaptasi khusus turbocharger kapal: efisiensi tunak tinggi, rumah turbin berpendingin air, dan AWIC air laut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi perbedaan sistem pelumasan, pendinginan, dan beban operasional antara turbo otomotif dan turbo marine.</p>
  <h4>Poin bahasan</h4><ul><li>Beban kapal mengikuti hukum baling-baling (propeller law: daya ∝ N³), sangat berbeda dari beban jalan raya.</li><li>Rumah turbin marine sering dilengkapi water jacket atau insulasi termal tebal untuk memenuhi aturan keselamatan kebakaran ruang mesin (SOLAS).</li><li>Penggunaan intercooler air-ke-udara (AWIC) dengan air laut atau air tawar sirkuit tertutup (jacket water).</li><li>Unit turbo berukuran besar (axial turbine pada mesin 2-langkah raksasa kapal kargo) dengan sistem pelumasan oli tersendiri.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>propeller law P ∝ N³ hubungan daya terhadap putaran poros baling-baling; SOLAS aturan keselamatan suhu permukaan ruang mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist evaluasi operasi marine: (1) pastikan tidak ada korosi garam pada sisi masuk kompresor dan heat exchanger AWIC; (2) periksa suhu permukaan rumah turbin terlindung insulasi; (3) pantau beda tekan melintasi saringan udara ruang mesin dan intercooler secara berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin kapal kargo yang dirancang berdaya 1.000 kW pada 1.800 rpm, saat kecepatan putaran diturunkan ke 1.440 rpm (80% rpm), hukum baling-baling memperkirakan kebutuhan daya hanya 1.000 × (0,8)³ = 512 kW (turun hampir separuh!). Oleh sebab itu, titik pencocokan turbocharger marine dioptimalkan agar efisiensi puncak berada pada rentang pelayaran ekonomis 75–85% beban. Latihan: hitung perkiraan kebutuhan daya jika putaran turun ke 70% rpm nominal.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan rekayasa sistem marine tingkat menengah; desain turbin aksial raksasa kapal kontainer berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep AWIC Bab 4B dan hukum efisiensi beban tunak Bab 9E. Sumber: Watson &amp; Janota (1982), Bab 9 &amp; Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kebocoran air laut kecil di sisi AWIC masuk ke ruang bakar sehingga memicu korosi silinder dan hydro-lock.</p>
  </details>
  <details>
  <summary><h3>C. Turbocharging Dua-Tahap (Two-Stage / Compound) pada Diesel Berat</h3></summary>
  <p><strong>Catatan:</strong> Membedah alasan penggunaan dua turbo seri untuk mencapai rasio tekanan di atas 3,5–5,0 bar dengan efisiensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio tekanan total dan pentingnya interstage cooler pada sistem turbo dua-tahap.</p>
  <h4>Poin bahasan</h4><ul><li>Satu kompresor tunggal kesulitan menjaga efisiensi di atas Π_c &gt; 3,5–4,0 tanpa mengorbankan rentang kerja (surging di rpm rendah).</li><li>Sistem seri: tahap tekanan rendah (LP) memberi udara terkompresi awal ke tahap tekanan tinggi (HP).</li><li>Interstage cooler di antara kompresor LP dan HP menurunkan suhu udara sebelum tahap kedua → menurunkan kerja kompresi total secara drastis.</li><li>Katup bypass HP dibuka di putaran atas agar aliran besar langsung melalui turbo LP tanpa mencekik gas buang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>LP Low-Pressure stage; HP High-Pressure stage; Π_total = Π_LP · Π_HP; interstage cooler pendingin antara dua kompresor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung seri dua-tahap: (1) tentukan Π_LP dan Π_HP (sering dibagi hampir seimbang, mis. √Π_total); (2) hitung suhu masuk HP setelah interstage cooler; (3) pastikan efisiensi kerja tiap tahap tetap di pulau efisiensi puncak (≥ 75%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin diesel lokomotif membutuhkan rasio tekanan total Π_total = 4,0. Dengan dua tahap seri seimbang, masing-masing tahap hanya perlu bekerja di Π_LP = Π_HP = √4,0 = 2,0. Dengan T_1 = 300 K dan η_c = 0,75, bila ada interstage cooler sempurna (mengembalikan suhu ke 310 K sebelum HP), daya kompresi total jauh lebih kecil dibanding memaksa satu kompresor tunggal bekerja di Π_c = 4,0. Latihan: hitung rasio tekanan per tahap bila target Π_total = 4,84.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip pembagian kerja seri; kendali katup bypass pneumatik/elektronik detail di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep compound turbo Bab 6C ke aplikasi industri berat. Sumber: Watson &amp; Janota (1982), Bab 10; Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasang dua turbo seri tanpa interstage cooler atau katup bypass pada mesin putaran lebar sehingga udara tahap kedua terlalu panas.</p>
  </details>
  <details>
  <summary><h3>D. Genset Stasioner dan Operasi Beban Langkah (Step Load)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis tantangan respons turbocharger pada mesin diesel genset saat beban listrik masuk secara mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa asap hitam sesaat dan penurunan frekuensi (frequency dip) terjadi saat beban langkah masuk pada genset turbo.</p>
  <h4>Poin bahasan</h4><ul><li>Genset beroperasi pada putaran konstan (1.500 rpm untuk 50 Hz atau 1.800 rpm untuk 60 Hz).</li><li>Saat beban listrik mendadak naik dari 20% ke 80%, injektor langsung menyuntikkan solar lebih banyak sementara turbocharger masih berputar pelan (kekurangan udara sesaat).</li><li>Akibatnya terjadi AFR terlalu kaya sementara → asap hitam pekat dan penurunan putaran/frekuensi listrik sesaat.</li><li>Penggunaan pembatas bahan bakar berbasis tekanan boost (boost-compensated fuel limiter / smoke limiter) untuk membatasi asap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>step load kenaikan beban listrik mendadak (%); frequency droop penurunan frekuensi sesaat; smoke limiter pembatas injeksi berbasis MAP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi kesiapan genset turbo: (1) uji beban langkah 0%→50%→100% sesuai standar penerimaan; (2) ukur penurunan frekuensi maksimum dan waktu pemulihan (recovery time); (3) periksa batas opasitas asap buang selama transien.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin diesel genset 500 kW sedang berjalan ringan (beban 100 kW, boost 0,2 bar). Saat beban 250 kW masuk tiba-tiba, dibutuhkan waktu 1,5–2,5 detik bagi turbocharger untuk menaikkan boost ke 1,2 bar guna memasok oksigen yang cukup. Selama jeda itu, smoke limiter menahan sedikit pasokan solar agar asap terkendali tanpa memicu mati mesin. Latihan: sebutkan mengapa mesin NA lebih tangkas menerima beban langkah 0–100% dibanding turbo tunggal besar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interaksi turbo-beban genset; pengaturan tegangan generator listrik dibahas di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fisika turbo lag Bab 6A ke aplikasi pembangkit darurat. Sumber: Watson &amp; Janota (1982), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyetel genset turbo menerima beban langkah 100% sekaligus tanpa memperhatikan batas smoke limiter dan pemulihan putaran.</p>
  </details>
  <details>
  <summary><h3>E. Pencucian Kompresor dan Turbin (Water Washing) pada Mesin Industri</h3></summary>
  <p><strong>Catatan:</strong> Meninjau prosedur pemeliharaan khusus untuk menjaga efisiensi turbocharger industri tetap prima dari kerak dan garam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tujuan serta prosedur keselamatan dry cleaning (kulit kenari/granul) dan wet washing (air tawar).</p>
  <h4>Poin bahasan</h4><ul><li>Penumpukan debu berminyak pada bilah kompresor menurunkan rasio tekanan dan efisiensi hingga 5–10%.</li><li>Deposit karbon/vanadium/natrium dari bahan bakar berat (HFO) di sisi turbin menyebabkan ketidakseimbangan dan getaran.</li><li>Kompresor dicuci secara berkala dengan semprotan air tawar halus saat mesin berputar beban sedang (sekitar 20–50%).</li><li>Turbin dicuci menggunakan air tawar saat putaran diturunkan aman (suhu &lt; ~300–400 °C) agar tidak terjadi kejut termal (thermal shock), atau memakai dry grit blasting.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>HFO Heavy Fuel Oil; thermal shock keretakan akibat pendinginan mendadak logam panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keselamatan dasar water washing: (1) pastikan saluran buang kondensat terbuka sebelum pencucian; (2) jangan pernah menyemprotkan air dingin ke rumah turbin yang sedang membara di beban penuh; (3) setelah selesai, jalankan mesin beberapa saat untuk mengeringkan sisa kelembaban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kapal laut berbahan bakar HFO, endapan tebal di roda turbin meningkatkan backpressure dan suhu EGT sebesar 30–50 °C. Pencucian rutin terjadwal mengembalikan suhu EGT normal dan menghemat beberapa persen konsumsi bahan bakar pelayaran. Latihan: sebutkan risiko utama bila air disemprotkan terlalu banyak sekaligus pada sisi masuk kompresor.</p>
  <h4>Batas Cakupan</h4><p>Prinsip perawatan umum mesin industri/kapal; volume dan interval wajib mengikuti buku manual pabrikan turbo (mis. ABB/MAN).</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan aplikasi diesel dan marine sebelum beralih ke diagnosis gangguan Bab 13. Sumber: Watson &amp; Janota (1982), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan cairan pembersih keras korosif pada roda kompresor aluminium sehingga memicu erosi permukaan bilah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Diagnosis Gangguan: Lean/Rich, Kebocoran, Surge, dan Overboost</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun panduan diagnostik lapangan untuk melacak akar masalah campuran udara-bahan bakar yang menyimpang serta gejala mekanis khas mesin berpengisian paksa.</p>
  <details>
  <summary><h3>A. Diagnosis Campuran Kurus (Lean) pada Mesin Turbo</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri penyebab utama dan bahaya fatal kondisi terlalu kurus (λ &gt; target) saat tekanan boost tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penyebab lean akibat sistem bahan bakar dari penyebab lean akibat kebocoran udara tak terukur.</p>
  <h4>Poin bahasan</h4><ul><li>Gejala utama: suhu EGT melonjak cepat, suara knocking/detonasi, tenaga terasa tertahan di boost puncak, busi tampak putih kering/melepuh.</li><li>Penyebab bahan bakar: pompa bahan bakar lemah, filter bensin tersumbat, regulator tekanan bahan bakar gagal naik 1:1 terhadap boost.</li><li>Penyebab sensor/udara: sensor MAF kotor membaca terlalu rendah, kebocoran vakum (false air) di beban parsial.</li><li>Perbedaan kritis: kebocoran pipa boost bertekanan pada mesin bersensor MAF biasanya membuat campuran KAYA (bukan kurus!), sedangkan kebocoran vakum sebelum turbo membuat campuran KURUS.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>FPR Fuel Pressure Regulator (rasio 1:1 terhadap boost); false air udara tak terukur masuk intake.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnosis lean 4 langkah: (1) periksa tekanan bahan bakar dinamis saat boost naik (wajib naik 1:1 pada sistem port-injection standar: P_fuel = P_base + P_boost); (2) periksa fuel trim jangka panjang (LTFT) saat idle vs beban; (3) periksa kebersihan elemen sensor MAF; (4) verifikasi tegangan listrik pompa bahan bakar di beban penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah sistem bahan bakar memiliki tekanan dasar P_base = 3,0 bar (relatif terhadap vakum/atmosfer). Saat mesin masuk boost +1,2 bar, tekanan rel bahan bakar absolut terhadap atmosfer wajib naik ke P_fuel = 3,0 + 1,2 = 4,2 bar agar beda tekanan melintasi ujung injektor tetap konstan 3,0 bar. Jika selang referensi vakum FPR terlepas sehingga tekanan rel tertahan di 3,0 bar, maka beda tekanan efektif jatuh ke 3,0 − 1,2 = 1,8 bar → aliran bensin anjlok √(1,8/3,0) = 0,775 (kurus 22,5% — sangat berbahaya!). Latihan: hitung beda tekanan injektor jika boost naik ke 1,5 bar saat selang FPR lepas.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagnosis mekanis/hidrolik aliran udara dan tekanan bahan bakar; kalibrasi peta injeksi ECU berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menggunakan target λ beban penuh dari Bab 11C sebagai tolok ukur diagnosis. Sumber: Heywood (2018), Bab 7 &amp; Bab 9; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencari masalah lean beban penuh hanya di ruang sensor padahal penyebabnya adalah tegangan aki/pompa bahan bakar yang drop atau FPR tersumbat.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis Campuran Kaya (Rich) dan Efek Kebocoran Pipa Boost</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa kebocoran kecil pada klem selang intercooler dapat memicu asap hitam pekat dan mesin tersendat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak sumber kondisi kaya akibat kebocoran udara terukur (boost leak) pada mesin bersensor MAF.</p>
  <h4>Poin bahasan</h4><ul><li>Gejala utama: asap hitam di knalpot saat akselerasi, bau bensin menyengat, busi berjelaga hitam basah, tenaga hilang, dan bunyi desis kencang.</li><li>Mekanisme boost leak pada mesin MAF: udara telah diukur oleh MAF di dekat filter, tetapi kabur keluar lewat klem selang intercooler longgar → bensin berlebih tidak mendapat udara.</li><li>Penyebab lain: injektor bocor/menetes, BOV atmosferik pada mesin MAF, sensor O2 rusak membaca terlalu kurus palsu.</li><li>Risiko lanjutan: bensin berlebih membilas lapisan oli dinding silinder (fuel wash) dan merusak catalytic converter.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>boost leak kebocoran udara bertekanan antara keluaran kompresor dan kepala silinder; fuel wash pengenceran oli oleh bensin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji kebocoran boost (boost leak test): (1) pasang tutup uji bertekanan pada mulut masuk kompresor (setelah filter/MAF); (2) beri tekanan udara terkompresi rendah (1,0–1,5 bar, atur regulator!); (3) dengarkan desis atau semprotkan air sabun di setiap sambungan selang, intercooler, BOV, dan gasket throttle; (4) periksa jarum tekanan agar turun perlahan, bukan jatuh seketika.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat mesin berboost 1,0 bar, sebuah klem selang intercooler retak dan membocorkan 20% udara menuju atmosfer. Pada mesin bersensor MAF, bila target normal AFR = 12,0:1, maka udara aktual yang masuk silinder hanya 80%, sehingga AFR aktual jatuh menjadi 12,0 × 0,80 = 9,6:1 (terlalu kaya berat, tenaga anjlok, dan turbo berputar makin kencang karena kompensasi!). Latihan: bagaimana cara membedakan kebocoran pipa boost dari kerusakan pompa bahan bakar dengan hanya mengamati warna asap knalpot?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada uji fisik sistem udara masuk; perbaikan kode kesalahan ECU berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnosis lean Subbab A dan fungsi CBV Bab 5D. Sumber: Stone (2012), Bab 10; Heywood (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan klem selang sekuat tenaga sampai memotong pipa silikon tanpa memeriksa apakah permukaan pipa logam memiliki bibir penahan (bead roll).</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis Gejala Mekanis: Asap Biru, Asap Putih, dan Bunyi Asing</h3></summary>
  <p><strong>Catatan:</strong> Membedakan asal kebocoran oli atau air pendingin pada turbocharger dari kerusakan internal mesin (ring piston/valve seal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai petunjuk warna asap dan kondisi pipa intake/knalpot untuk melokalisasi kerusakan CHRA turbocharger.</p>
  <h4>Poin bahasan</h4><ul><li>Asap biru (oli terbakar): jika muncul kuat saat boost lepas atau setelah idle lama → cek drain oli CHRA tersumbat, ventilasi karter (PCV) buntu, atau seal turbo aus.</li><li>Asap putih tebal manis: kebocoran air pendingin melalui retakan jacket air CHRA atau gasket kepala silinder.</li><li>Bunyi siulan melengking tajam (siren noise): ketidakseimbangan poros, bilah kompresor sompal akibat benda asing (FOD), atau kontak bilah dengan rumah.</li><li>Bunyi getaran/dengungan logam: keausan parah bantalan jurnal atau baut downpipe/manifold kendor.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>FOD Foreign Object Damage (kerusakan akibat benda asing masuk roda kompresor); PCV Positive Crankcase Ventilation.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pemeriksaan asap biru sebelum mengganti turbo: (1) pastikan filter udara tidak mampat (vakum tinggi menarik oli melewati seal dingin); (2) periksa tekanan bak engkol/PCV (tekanan tinggi menahan aliran balik oli turbo); (3) periksa pipa balik oli (drain) bersih dan tidak tertekuk; (4) baru lepas pipa intake untuk memeriksa gerak poros dan jejak oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah pemasangan knalpot bebas hambatan (catless), terkadang muncul asap biru sesaat di waktu idle meski CHRA turbo baru. Ini bisa terjadi karena hilangnya tekanan balik knalpot yang semula membantu menahan oli tipis di sisi cincin turbin, ditambah saluran drain oli yang terlalu kecil. Memeriksa sistem PCV dan diameter drain menghemat biaya penggantian turbo yang tidak perlu. Latihan: sebutkan penyebab paling umum bilah kompresor aluminium tampak bengkok atau tergerus di tepi depan.</p>
  <h4>Batas Cakupan</h4><p>Panduan isolasi masalah mekanis dasar; pembongkaran presisi dan penyeimbangan ulang CHRA wajib dilakukan bengkel spesialis balancer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan anatomi bantalan dan seal Bab 2B dengan troubleshooting lapangan. Sumber: Watson &amp; Janota (1982), Bab 2 &amp; Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti unit turbocharger baru saat melihat asap biru tanpa mencari tahu penyebab utama (mis. tekanan oli berlebih atau PCV mampat) sehingga turbo baru ikut rusak.</p>
  </details>
  <details>
  <summary><h3>D. Compressor Surge, Choke, dan Overspeed di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali gejala suara dan data log ketika titik kerja kompresor keluar dari area aman petanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan bunyi 'flutter' lepas gas (lift-off surge) dari surge saat beban penuh (on-throttle surge).</p>
  <h4>Poin bahasan</h4><ul><li>Lift-off surge (tutup gas mendadak): bunyi 'stu-tu-tu' akibat BOV/CBV macet atau tidak dipasang.</li><li>On-throttle surge (beban penuh putaran rendah): bunyi berdengung/menghentak berirama di rpm rendah-menengah saat boost sudah tinggi namun aliran udara mesin masih kecil (turbo terlalu besar atau rasio tekanan berlebih).</li><li>Choke (rpm atas): boost mulai jatuh perlahan (boost drop), suhu udara keluar kompresor melonjak tinggi, meski duty cycle wastegate maksimal.</li><li>Overspeed: risiko fatal pada dataran tinggi atau kebocoran selang intercooler.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>on-throttle surge ketidakstabilan aliran balik saat katup gas terbuka penuh; boost drop penurunan boost di rpm puncak akibat choke.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan perbaikan cepat: (1) lift-off surge → perbaiki/lunakkan pegas BOV/CBV; (2) on-throttle surge → turunkan target boost di rpm rendah tempat surge terjadi atau gunakan rumah kompresor anti-surge (ported shroud); (3) choke → turunkan target boost puncak atau tingkatkan ukuran rumah kompresor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang pengguna mengganti mesin 1,8 L dengan turbo yang memiliki rumah kompresor sangat besar namun disetel mencoba boost +1,8 bar sejak 3.000 rpm. Pada putaran itu laju aliran udara mesin hanya sekitar 0,08 kg/s — berada di sebelah kiri garis surge pada peta kompresor untuk Π_c = 2,8. Hasilnya mobil tersendat hebat disertai bunyi dentuman di kotak filter. Menurunkan target boost di 3.000 rpm ke +1,0 bar langsung menghilangkan gejala tersebut. Latihan: sebutkan perbedaan paling jelas antara gejala choke dan gejala boost leak di rpm puncak.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi praktis pembacaan peta kompresor Bab 2E di pengujian lapangan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas kiri dan kanan peta kompresor Bab 2E ke gejala nyata. Sumber: Watson &amp; Janota (1982), Bab 2; Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bunyi 'stu-tu-tu' berulang saat beban penuh di rpm rendah adalah hal normal.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Pemecahan Masalah Terstruktur (Troubleshooting Flowchart)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua gejala diagnosis Bab 13A–D menjadi alur periksa cepat dan sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih urutan pemeriksaan paling hemat waktu untuk empat keluhan utama mesin turbo.</p>
  <h4>Poin bahasan</h4><ul><li>Keluhan 1 (Boost rendah / loyo): cek boost leak → cek selang &amp; batang wastegate → cek filter udara &amp; sumbatan knalpot/katalis → cek gerak poros turbo.</li><li>Keluhan 2 (Overboost / tersentak): cek selang aktuator wastegate → cek solenoid EBC → cek gerak flapper/sudu VGT macet.</li><li>Keluhan 3 (Asap hitam): cek boost leak (MAF) → cek filter udara mampat → cek injektor/target AFR.</li><li>Keluhan 4 (Asap biru / bunyi siulan): cek PCV &amp; drain oli → cek jejak oli intake → cek clearance poros dan FOD.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>flowchart urutan eliminasi gangguan dari pemeriksaan termurah/termudah ke pembongkaran berat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pendekatan eliminasi: mulai dari pemeriksaan visual dan uji tekanan sederhana sebelum membuka manifold atau melepas unit CHRA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika pelanggan mengeluh mobil turbo kehilangan tenaga disertai suara desis dan asap hitam di atas 3.000 rpm, alur cepat langsung mengarahkan ke uji kebocoran pipa boost (10 menit kerja) ketimbang membongkar injektor atau mengganti turbo. Dalam banyak kasus, satu klem selang seharga kecil yang terlepas menjadi penyebab tunggal seluruh gejala tersebut. Latihan: susun 4 langkah berurutan untuk mendiagnosis keluhan boost yang baru muncul 1.000 rpm lebih lambat dari biasanya.</p>
  <h4>Batas Cakupan</h4><p>Panduan diagnostik mekanis praktis; pembacaan kode DTC spesifik pabrikan berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menutup blok diagnosis lapangan sebelum beralih ke studi perancangan terpadu (Bab 14–19). Sumber: Stone (2012), Bab 10; Watson &amp; Janota (1982), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar komponen mahal secara acak (parts cannon) tanpa melakukan uji tekanan dan inspeksi dasar terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Metodologi Pemilihan dan Pencocokan Turbocharger (Turbo Matching)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan langkah sistematis mencocokkan ukuran kompresor dan turbin dengan kebutuhan target daya, kapasitas mesin, dan profil putaran kerja.</p>
  <details>
  <summary><h3>A. Menghitung Kebutuhan Aliran Massa Udara dari Target Daya</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan target daya rem mesin (kW atau hp) menjadi kebutuhan aliran udara puncak dalam kg/s atau lb/min.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju aliran massa udara target menggunakan nilai BSFC dan AFR yang realistis.</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan dasar: ṁ_fuel = P_target · BSFC.</li><li>Hubungan aliran udara: ṁ_a = ṁ_fuel · AFR (dalam satuan konsisten kg/s).</li><li>Aturan praktis cepat untuk mesin bensin turbo (AFR ≈ 12:1, BSFC ≈ 0,34–0,38 kg/kWh): sekitar 0,0008–0,0010 kg/s per kW (≈ 0,10 lb/min per 10 hp).</li><li>Pentingnya menyisakan margin 10–15% dari batas choke peta kompresor.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>BSFC Brake Specific Fuel Consumption (kg/kWh atau lb/(hp·h)); P_target daya rem target (kW atau hp).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung target aliran udara: (1) tentukan P_target (kW); (2) pilih BSFC realistis (bensin turbo ≈ 0,36 kg/kWh, diesel turbo ≈ 0,24 kg/kWh); (3) hitung ṁ_fuel = (P_target × BSFC)/3.600 (kg/s); (4) kalikan AFR beban penuh untuk memperoleh ṁ_a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target daya mesin bensin 2,0 L adalah P_target = 220 kW (≈ 295 hp) dengan BSFC = 0,36 kg/kWh dan AFR = 12,0:1. Maka ṁ_fuel = (220×0,36)/3.600 = 0,0220 kg/s. Aliran udara wajibnya adalah ṁ_a = 0,0220×12,0 = 0,264 kg/s (≈ 34,9 lb/min). Dengan aturan praktis 0,10 lb/min per 10 hp, diperoleh ≈ 29,5–35 lb/min (sangat konsisten!). Latihan: hitung kebutuhan aliran udara ṁ_a untuk mesin diesel 220 kW dengan BSFC = 0,24 kg/kWh dan AFR = 22:1.</p>
  <h4>Batas Cakupan</h4><p>Estimasi desain awal; nilai aktual dipengaruhi efisiensi pembakaran dan pengayaan suhu.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan sumbu horizontal untuk plotting peta kompresor Bab 2E. Sumber: Heywood (2018), Bab 2; Watson &amp; Janota (1982), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih turbo berdasarkan 'angka maksimum hp di brosur' tanpa mengecek rasio tekanan yang diperlukan untuk mencapai angka tersebut.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Rasio Tekanan yang Dibutuhkan pada Target Aliran</h3></summary>
  <p><strong>Catatan:</strong> Menentukan posisi sumbu vertikal (Π_c) pada peta kompresor untuk mesin berkapasitas tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio tekanan absolut yang diperlukan guna memasukkan ṁ_a target ke dalam volume silinder pada putaran puncak.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan kapasitas udara mesin: ṁ_a = η_v · ρ_manifold · (V_d · N/120) untuk mesin 4-langkah.</li><li>Selesaikan untuk rapat massa manifold yang dibutuhkan: ρ_manifold = ṁ_a / (η_v · V_d · N/120).</li><li>Gunakan hukum gas ideal P_manifold = ρ_manifold · R_udara · T_manifold (dengan T_manifold setelah intercooler).</li><li>Tambahkan rugi tekan intercooler untuk memperoleh P_2 dan bagi dengan P_1 (setelah rugi filter) untuk mendapatkan Π_c.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>V_d volume langkah (m³); T_manifold temperatur udara keluar intercooler (K); ΔP_IC rugi tekan intercooler; ΔP_filter rugi tekan filter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung Π_c: (1) hitung V̇_d pada putaran daya puncak N; (2) hitung ρ_manifold target; (3) hitung P_manifold = ρ_manifold · 287 · T_manifold; (4) hitung Π_c = (P_manifold + ΔP_IC)/(P_atm − ΔP_filter).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 4-langkah 2,0 L (V_d = 0,002 m³) pada N = 6.000 rpm dengan η_v = 0,90 dan target ṁ_a = 0,264 kg/s. Laju volume V̇_d = 0,002×(6.000/120) = 0,10 m³/s. Maka ρ_manifold = 0,264/(0,90×0,10) = 2,933 kg/m³. Dengan T_manifold = 325 K, diperoleh P_manifold = 2,933×287×325 = 273.600 Pa (2,736 bar absolut). Bila ΔP_IC = 8 kPa dan ΔP_filter = 4 kPa (P_1 = 97,3 kPa), maka rasio tekanan wajib adalah Π_c = (273,6+8)/97,3 = 2,894. Latihan: hitung ulang Π_c bila η_v kepala silinder ditingkatkan ke 0,96.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan stasioner untuk pencocokan awal; pengaruh pulsasi gelombang intake dinamis diabaikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi hitungan Subbab A untuk plotting garis beban lengkap di peta kompresor. Sumber: Watson &amp; Janota (1982), Bab 6; Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan penurunan tekanan filter udara dan intercooler sehingga turbo yang dipilih kurang mampu mencapai boost target di rpm puncak.</p>
  </details>
  <details>
  <summary><h3>C. Memetakan Kurva Beban Mesin (Load Line) pada Peta Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Memplot minimal 3–4 titik RPM penting untuk memastikan turbo bebas surge di bawah dan bebas choke di atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah sebuah unit kompresor cocok di seluruh rentang putaran dari torsi puncak hingga daya puncak.</p>
  <h4>Poin bahasan</h4><ul><li>Satu titik daya puncak saja tidak cukup; wajib plot titik torsi puncak (mis. 3.000 rpm), menengah (4.500 rpm), dan daya puncak (6.000 rpm).</li><li>Pastikan titik 3.000 rpm memiliki margin jarak aman ke kanan dari garis surge (≥ 10–15% aliran).</li><li>Pastikan titik daya puncak masih di dalam pulau efisiensi ≥ 62–68% (jauh dari batas choke).</li><li>Pastikan putaran poros turbo N_tc pada daya puncak masih di bawah batas merah pabrikan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>surge margin jarak persentase aliran dari titik kerja ke garis surge pada Π_c sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi kurva beban: (1) hitung pasangan (ṁ_corr, Π_c) pada 3.000, 4.500, dan 6.000 rpm; (2) hubungkan menjadi garis kurva operasi di atas peta; (3) jika titik bawah memotong surge → perketat rasio kompresor bawah atau pilih roda kompresor lebih kecil; (4) jika titik atas masuk choke → pilih roda lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila pada Π_c = 2,0 titik kerja putaran rendah adalah ṁ = 0,12 kg/s dan garis surge berada pada ṁ_surge = 0,09 kg/s, maka surge margin adalah (0,12 − 0,09)/0,12 = 25% (sangat aman!). Jika pada mesin lain ṁ = 0,095 kg/s, margin hanya 5,3% — terlalu mepet dan berisiko on-throttle surge saat perubahan suhu udara. Latihan: hitung surge margin jika ṁ_surge = 0,11 kg/s pada titik kerja 0,14 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Metodologi pencocokan tingkat aplikasi; detail pembuatan peta eksperimen di rig uji dibahas di Buku 75.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan pembacaan peta kompresor Bab 2E. Sumber: Watson &amp; Janota (1982), Bab 6; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih turbo hanya berdasarkan posisi daya puncak tepat di tengah pulau efisiensi tanpa memeriksa posisi titik torsi rendah terhadap garis surge.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Ukuran Roda Turbin dan Rumah A/R yang Seimbang</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan kapasitas aliran sisi panas agar tekanan balik (EMAP) tidak mencekik mesin saat kompresor bekerja efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi ukuran roda turbin dan A/R yang sepadan dengan target aliran udara mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Roda turbin terlalu kecil dibanding kompresor → kompresor efisien tetapi turbin mencekik gas buang (EMAP tinggi, rawan knock).</li><li>Roda turbin terlalu besar → tekanan balik sangat rendah tetapi respons spool lambat di putaran bawah.</li><li>Gaya desain umum: untuk rasio daya bensin harian sehat, targetkan rasio EMAP/MAP ≈ 1,0–1,5 pada rpm puncak.</li><li>Menyesuaikan pemilihan A/R dengan konfigurasi manifold (single-scroll vs twin-scroll).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>EMAP/MAP rasio tekanan balik gas buang terhadap tekanan intake absolut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pedoman cek keseimbangan sisi panas-dingin: (1) pastikan diameter eksducer turbin tidak terlalu jauh lebih kecil dari inducer kompresor untuk aplikasi bensin rpm tinggi; (2) mulai dari A/R menengah (mis. 0,64 atau 0,82) sesuai ukuran rangka turbo; (3) verifikasi data log EMAP setelah pemasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasangan kompresor besar (58 mm inducer) pada turbin sangat kecil (45 mm exducer) dengan A/R 0,48 akan memberikan spool awal cepat, namun pada 6.000 rpm EMAP dapat melampaui 3,5 bar sementara MAP hanya 1,8 bar (rasio EMAP/MAP ≈ 1,94). Resirkulasi gas panas kembali ke silinder saat overlap katup memicu detonasi dini. Latihan: sebutkan dampak mengganti A/R 0,48 ke 0,82 pada contoh di atas terhadap EMAP dan boost threshold.</p>
  <h4>Batas Cakupan</h4><p>Panduan rekayasa terapan; kurva efisiensi turbin detail berada di Buku 79.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep A/R Bab 2D dengan pencocokan kompresor Subbab C. Sumber: Watson &amp; Janota (1982), Bab 6 &amp; Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ukuran roda turbin dan hanya terpaku pada ukuran kompresor saat mencari turbo 'hybrid'.</p>
  </details>
  <details>
  <summary><h3>E. Penyesuaian Sistem Pendukung (Injektor, Pompa, Pipa, dan Kopling)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kemacetan sistem pendukung ketika kapasitas pengisian udara mesin ditingkatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran minimum injektor bahan bakar dan diameter dasar pipa intake untuk target daya tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Kapasitas injektor: jangan mengoperasikan injektor melampaui duty cycle ~80–85% pada daya puncak.</li><li>Pompa bahan bakar harus menjaga tekanan rel konstan pada aliran maksimum ditambah cadangan keamanan.</li><li>Diameter pipa intercooler yang proporsional (biasanya 2,0–2,5 inci untuk 150–300 kW; 3,0 inci untuk daya sangat tinggi) agar tidak menambah volume lag atau rugi tekan.</li><li>Kesiapan transmisi dan kopling menahan lonjakan torsi tengah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>IDC Injector Duty Cycle (%); N_inj jumlah injektor; Q_inj laju aliran injektor (cc/min atau lb/hr).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus estimasi kapasitas injektor (cc/min per silinder): Q_inj ≈ (ṁ_fuel_g_per_s × 60) / (ρ_fuel × N_inj × IDC_max), dengan massa jenis bensin ρ_fuel ≈ 0,74 g/cm³ dan IDC_max = 0,80–0,85.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk target ṁ_fuel = 22,0 g/s (dari Subbab A, daya 220 kW) pada mesin 4-silinder (N_inj = 4) dengan IDC_max = 0,80 dan ρ_fuel = 0,74 g/cm³: aliran per menit = 22,0 × 60 = 1.320 g/min = 1.784 cm³/min total. Per silinder dibutuhkan 1.784 / (4 × 0,80) = 557,4 cc/min (pilih injektor standar 550–650 cc/min). Latihan: hitung ukuran injektor minimum bila mesin beralih memakai bahan bakar E85 yang memerlukan aliran ≈ 30% lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perhitungan ukuran komponen pendukung dasar; kalibrasi latency injektor dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain turbocharger dengan kesiapan sistem bahan bakar dan mencegah kondisi lean Bab 13A. Sumber: Pulkrabek (2003), Bab 5; Heywood (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasang turbocharger lebih besar tanpa meningkatkan ukuran injektor sehingga duty cycle menyentuh 100% dan mesin mengalami lean berbahaya di rpm puncak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Instalasi, Fabrikasi Pipa, dan Manajemen Panas Ruang Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas praktik rekayasa pemasangan fisik unit turbocharger dan supercharger agar tahan getaran, pemuaian termal, dan kebocoran dalam penggunaan jangka panjang.</p>
  <details>
  <summary><h3>A. Desain Manifold Buang, Ekspansi Termal, dan Penyangga Beban</h3></summary>
  <p><strong>Catatan:</strong> Mencegah keretakan las akibat siklus panas dingin ekstrem dan bobot berat unit turbocharger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih material manifold, ketebalan dinding pipa, dan penempatan penyangga mekanis (brace).</p>
  <h4>Poin bahasan</h4><ul><li>Material umum: besi cor (murah, tahan retak, sangat awet OEM), baja tahan karat 304/321 (schedule 10 atau 40 untuk ketahanan panas dan bobot).</li><li>Manifold baja tahan karat memuai panjang sekitar 1,6 mm per 100 mm pada kenaikan suhu 800 °C → butuh celah ekspansi/relief cut pada flange.</li><li>Penggunaan flexible bellows/flex pipe pada downpipe agar getaran mesin tidak mematahkan baut turbin.</li><li>Penyangga beban (support bracket) untuk menopang berat turbocharger besar agar tidak bertumpu penuh pada pipa las.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>α_exp koefisien muai panas termal baja tahan karat (~16–18×10⁻⁶ K⁻¹); relief cut belahan penurun tegangan di flange.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cek mekanis manifold: (1) pastikan flange cukup tebal (≥ 10–12 mm) dan rata; (2) beri celah potong antar-port pada flange untuk meredam melengkungnya besi akibat panas; (3) pastikan selalu ada penyangga dan pipa fleksibel pada downpipe.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: manifold tubular stainless steel 304 sepanjang L = 400 mm memanas dari 25 °C ke 825 °C (ΔT = 800 K). Dengan α ≈ 17×10⁻⁶ K⁻¹, pemuaian panjangnya mencapai ΔL = 17×10⁻⁶ × 400 × 800 = 5,44 mm! Jika baut flange dipasang kaku tanpa desain pipa fleksibel atau slot ekspansi, tegangan termal dapat meretakkan sambungan las dalam hitungan ratusan jam. Latihan: hitung pemuaian panjang pipa besi cor (α ≈ 11×10⁻⁶ K⁻¹) dengan panjang dan ΔT yang sama.</p>
  <h4>Batas Cakupan</h4><p>Praktik mekanis pemasangan manifold; analisis tegangan termo-mekanis elemen hingga berada di rumpun Perancangan Mekanikal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan beban termal Bab 9C ke keandalan instalasi. Sumber: Stone (2012), Bab 10; Watson &amp; Janota (1982), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai pipa knalpot stainless tipis berdinding 1,2 mm tanpa bracing untuk menahan bobot turbocharger 10 kg.</p>
  </details>
  <details>
  <summary><h3>B. Tata Letak Saluran Oli Masuk (Feed) dan Oli Balik (Drain)</h3></summary>
  <p><strong>Catatan:</strong> Menjamin pasokan oli bersih bebas hambatan dan pembuangan gravitasi lancar dari CHRA ke karter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan sudut kemiringan, diameter dalam, dan ketinggian lubang balik oli turbocharger.</p>
  <h4>Poin bahasan</h4><ul><li>Orientasi CHRA: saluran oli masuk wajib menghadap atas dan saluran drain menghadap bawah (toleransi kemiringan maksimum biasanya ±15°–20°).</li><li>Gunakan selang braided PTFE/stainless tahan panas (bukan karet biasa) untuk saluran feed dekat manifold.</li><li>Saluran drain wajib lebih tinggi dari permukaan oli maksimum di dalam karter (oil pan) agar oli tidak terbendung.</li><li>Hindari tikungan tajam, posisi menanjak (trap), atau diameter dalam sempit pada jalur drain.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>gravity drain pembuangan oli berbasis gravitasi murni; PTFE polytetrafluoroethylene (lapisan dalam selang tahan panas &amp; oli).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist instalasi oli turbo: (1) pastikan sumbu poros turbo mendatar horizontal; (2) ukur sudut turun selang drain terus-menerus ke bawah tanpa tekukan naik; (3) pastikan sambungan karter berada di atas garis maksimum tongkat ukur oli (dipstick); (4) pasang restrictor sesuai tipe bantalan (jurnal vs bola).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila selang drain dipasang terlalu rendah hingga ujungnya terendam di bawah permukaan oli karter (mis. 3 cm di bawah garis penuh), maka saat mesin hidup busa oli yang mengalir keluar CHRA harus melawan tekanan statis oli karter. Tekanan kecil ini cukup untuk membuat oli merembes melewati cincin penyekat ke pipa knalpot. Latihan: sebutkan dampak memasang CHRA miring 45° dari posisi vertikal tegak lurus.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tata letak hidrolik saluran eksternal; desain pompa oli utama berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mencegah penyebab utama asap biru pada Bab 13C. Sumber: Watson &amp; Janota (1982), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai selang karet radiator biasa atau sealant silikon berlebihan (yang terlepas lalu menyumbat saluran oli kecil CHRA).</p>
  </details>
  <details>
  <summary><h3>C. Jalur Perpipaan Intake Bertekanan, Coupler, dan Klem</h3></summary>
  <p><strong>Catatan:</strong> Memilih sambungan pipa udara masuk yang tahan tekanan tinggi, getaran mesin, dan temperatur ruang mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jenis bibir pipa (bead roll), coupler silikon, dan klem penahan agar bebas boost leak.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap ujung pipa logam bertekanan wajib memiliki bibir penahan (bead roll) atau lipatan tepi agar selang tidak melesat keluar saat boost tinggi.</li><li>Gunakan coupler silikon berlapis 4-ply (tahan tekanan dan suhu ~180 °C) atau sambungan V-band/HD-clamp untuk boost &gt; 2 bar.</li><li>Klem T-bolt atau constant-tension clamp lebih merata tekanan jepitnya daripada klem cacing tipis biasa.</li><li>Beri sambungan fleksibel (silikon hump hose) agar pergerakan torsi mesin tidak mematahkan pipa aluminium atau leher intercooler.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>bead roll alur timbul melingkar di ujung pipa; hump hose selang silikon berlipat penyerap gerak relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur rakit pipa intake: (1) bersihkan residu oli pada ujung pipa logam dan bagian dalam silikon (agar tidak licin); (2) pastikan posisi klem berada tepat di belakang bibir bead roll; (3) kencangkan sesuai torsi aman; (4) lakukan uji tekanan boost leak sebelum menyalakan mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah pipa aluminium berdiameter 2,5 inci (63,5 mm, luas penampang A = 31,67 cm²) bekerja pada tekanan boost gauge +1,5 bar (150 kPa). Gaya dorong aksial yang mencoba melepas selang coupler dari ujung pipa mencapai F = P · A = 150.000 × 0,003167 = 475 N (setara beban ~48 kg!). Tanpa bead roll dan klem yang benar, selang pasti terlepas seketika saat akselerasi. Latihan: hitung gaya dorong aksial pada pipa 3,0 inci (76,2 mm) di boost yang sama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perpipaan udara dingin-hangat bertekanan rendah (&lt; 4 bar); instalasi hidrolik bertekanan tinggi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Mencegah penyebab utama boost leak pada Bab 13B. Sumber: Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pelumas atau sabun saat memasang selang silikon pipa boost, membuat selang sangat mudah meleset saat tekanan naik.</p>
  </details>
  <details>
  <summary><h3>D. Pelindung Panas (Heat Shielding), Turbo Blanket, dan Isolasi Termal</h3></summary>
  <p><strong>Catatan:</strong> Menjaga panas gas buang tetap berada di dalam jalur turbin sekaligus melindungi komponen sensitif di ruang mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan perlindungan panas radiasi yang tepat tanpa menjebak oli panas atau merusak integritas manifold.</p>
  <h4>Poin bahasan</h4><ul><li>Panas berlebih di ruang mesin memanaskan kotak filter udara, mempercepat keausan selang karet/kabel, dan mendidihkan minyak rem.</li><li>Heat shield logam reflektif (aluminium/stainless tipis dengan celah udara) sangat efektif memblokir radiasi panas.</li><li>Turbo blanket (selimut serat silika/titanium) menahan panas agar energi gas buang masuk turbin lebih tinggi dan ruang mesin lebih dingin.</li><li>Peringatan exhaust wrap: pada baja lunak mudah menahan kelembaban dan memicu karat; pada mesin sangat panas dapat mempercepat kelelahan termal pipa tipis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>radiasi termal perpindahan panas gelombang elektromagnetik yang sebanding dengan T⁴.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi isolasi aman: (1) prioritaskan heat shield logam berjarak celah udara untuk melindungi tangki minyak rem, aki, dan kabel harness; (2) bungkus downpipe dekat ruang kaki atau saluran oli; (3) pastikan turbo blanket tidak menutup celah sirkulasi udara di area selang oli/air.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika suhu permukaan rumah turbin turun dari 700 °C (973 K) menjadi 250 °C (523 K) akibat pemakaian turbo blanket/heat shield, laju radiasi panas sebanding dengan T⁴ turun sebesar (523/973)⁴ = 0,083 (pengurangan radiasi panas lebih dari 90%!). Ruang mesin menjadi jauh lebih dingin dan IAT di filter udara ikut turun. Latihan: sebutkan satu kerugian pemakaian exhaust wrap kain pada pipa manifold tipis baja karbon biasa.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tata letak proteksi panas ruang mesin; rumus emisivitas radiasi detail dibahas pada rumpun Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek kemasan termal Bab 9C. Sumber: Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan isolasi langsung di sekitar selang karet tanpa celah udara sehingga panas merambat secara konduksi.</p>
  </details>
  <details>
  <summary><h3>E. Sistem Knalpot (Downpipe) dan Pengaruh Tekanan Balik Setelah Turbin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa desain pipa knalpot setelah roda turbin sangat menentukan kecepatan spool-up dan daya puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan manfaat downpipe berdiameter lega dan radius tekuk mulus pada efisiensi ekspansi turbin.</p>
  <h4>Poin bahasan</h4><ul><li>Turbin mengekstrak energi dari beda tekanan (P_3 − P_4) melintasi roda turbin; makin rendah P_4 (tekanan setelah turbin), makin besar daya turbin yang tersedia.</li><li>Pada mesin NA, sedikit desain resonansi pipa knalpot membantu scavenging; pada mesin turbo, tugas penyetelan pulsa selesai di manifold sebelum turbin — setelah turbin yang terpenting adalah hambatan sekecil mungkin.</li><li>Gunakan pipa bellmouth atau belokan mandrel bend halus tepat di keluaran turbin agar gas berputar (swirl) dapat lurus mulus.</li><li>Perhatian pada catalytic converter berhambatan rendah yang memenuhi standar emisi (aturan emisi dibahas di Buku 20).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P_4 tekanan buang tepat setelah turbin; mandrel bend pembengkokan pipa tanpa mengecilkan diameter dalam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist downpipe baik: (1) pastikan diameter sesuai target daya (umumnya 2,5–3,0 inci untuk 150–350 kW); (2) beri ruang lurus/mulus tepat di belakang exducer turbin sebelum belokan 90° pertama; (3) sediakan bung sensor wideband O2 pada jarak aman (≥ 30–50 cm dari turbin agar sensor tidak kepanasan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila sumbatan pada knalpot/katalis menaikkan tekanan setelah turbin P_4 dari 115 kPa menjadi 160 kPa (naik 45 kPa), maka rasio ekspansi turbin turun drastis sehingga spool-up melambat dan panas gas tertahan di ruang bakar. Memastikan jalur knalpot lega langsung menurunkan beban kerja turbin. Latihan: mengapa sensor wideband O2 tidak boleh dipasang tepat 5 cm di belakang rumah turbin?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip aliran buang mekanis setelah turbin; sistem aftertreatment emisi (DPF/SCR/TWC) berada di Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan instalasi fisik Bab 15 menuju strategi pengujian &amp; komisioning Bab 16. Sumber: Watson &amp; Janota (1982), Bab 10; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang downpipe dengan sambungan siku las tajam (pie-cut ekstrem) tepat di bibir keluaran roda turbin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengujian, Validasi, dan Penyetelan Awal di Dynamometer</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu proses verifikasi keselamatan, uji tekanan, perekaman data, dan pemetaan dasar setelah pemasangan sistem pengisian paksa selesai.</p>
  <details>
  <summary><h3>A. Checklist Pra-Start dan Prosedur First-Start Mesin Turbo</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh koneksi fluida, oli, pendingin, dan kelistrikan aman sebelum mesin pertama kali dihidupkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan verifikasi pra-start dan pre-lubing yang benar untuk mencegah kerusakan awal CHRA.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa level oli mesin, cairan pendingin, dan kekencangan semua baut flange, klem pipa, dan jalur oli/air.</li><li>Lepas sekring injektor/pengapian (atau putus koil) lalu crank mesin 10–15 detik hingga lampu tekanan oli padam (pre-lube).</li><li>Nyalakan mesin di idle sambil memantau langsung kebocoran oli, air, asap panas, dan tekanan oli stabil.</li><li>Jangan langsung memacu putaran tinggi; biarkan udara terperangkap keluar dari sistem pendingin (bleeding).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>pre-lubing pengisian awal jalur oli bantalan sebelum pembakaran pertama; coolant bleeding pembuangan kantong udara pendingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah wajib pra-start: (1) uji tekanan boost leak dingin; (2) isi awal CHRA sedikit oli bersih; (3) crank tanpa api hingga tekanan oli muncul; (4) hidupkan idle 10 menit sambil mengecek suhu dan kebocoran bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sekitar 30–50% kegagalan sangat dini pada unit turbocharger aftermarket terjadi dalam 60 detik pertama akibat bantalan kering (dry start) karena pemilik lupa melakukan pre-lubing jalur feed oli baru. Latihan: sebutkan 3 tanda kebocoran berbahaya yang wajib diinspeksi saat mesin idle 5 menit pertama.</p>
  <h4>Batas Cakupan</h4><p>Panduan operasional keselamatan bengkel; prosedur khusus mesin industri besar merujuk manual OEM.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang keamanan pasca-instalasi Bab 15 sebelum pengujian jalan/dyno. Sumber: Stone (2012), Bab 10; Watson &amp; Janota (1982), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung menginjak pedal gas tinggi begitu mesin menyala pertama kali untuk 'mencoba bunyi turbo'.</p>
  </details>
  <details>
  <summary><h3>B. Pengujian Jalan Bertahap pada Tekanan Base Boost</h3></summary>
  <p><strong>Catatan:</strong> Melakukan verifikasi awal karakteristik spool, kebocoran, dan kestabilan temperatur sebelum boost controller diaktifkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan uji jalan aman pada tekanan pegas wastegate paling rendah dan memeriksa parameter log utama.</p>
  <h4>Poin bahasan</h4><ul><li>Nonaktifkan EBC/MBC terlebih dahulu agar turbo bekerja murni pada base boost pegas.</li><li>Lakukan akselerasi bertahap (mis. 50% throttle hingga 4.000 rpm, baru penuh bertahap sambil memantau AFR dan knock).</li><li>Periksa kurva kenaikan boost halus tanpa spike liar, suhu air stabil, dan tekanan oli sehat.</li><li>Verifikasi respons BOV/CBV saat lepas gas di boost ringan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>base boost tekanan minimum yang diatur oleh kekuatan pegas mekanis wastegate.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan uji jalan: (1) cek pembacaan MAP vs atmosfer saat kontak ON mesin mati (harus ~100 kPa di permukaan laut); (2) uji jalan beban ringan untuk memastikan kelayakan idle/cruising; (3) lakukan satu tarikan beban sedang gigi 3 dan evaluasi log AFR, IAT, serta MAP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika target akhir adalah +1,2 bar, uji awal pada base boost +0,6 bar memastikan jika ada klem kurang kencang atau kesalahan wiring sensor, beban tekanan masih rendah sehingga risiko kerusakan piston sangat kecil. Latihan: berapa pembacaan sensor MAP absolut yang normal saat kunci kontak ON dan mesin mati di permukaan laut?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada protokol pengujian mekanis aman; penyetelan akhir dilakukan di fasilitas dyno tertutup sesuai regulasi lalu lintas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prosedur base boost Bab 5C. Sumber: Heywood (2018), Bab 2; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menguji sistem turbo rakitan baru langsung dengan tekanan boost target penuh di jalan raya umum tanpa log data.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian di Dynamometer: Koreksi Daya, Suhu, dan Simulasi Aliran Udara</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara membaca hasil dyno secara akurat termasuk peran kipas pendingin depan dan faktor koreksi atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pengaruh aliran udara kipas dyno terhadap pembacaan IAT dan mengoreksi daya terhadap kondisi standar.</p>
  <h4>Poin bahasan</h4><ul><li>Tiga tipe dyno umum: chassis dyno (mengukur daya roda), engine dyno (daya poros engkol), dan hub dyno.</li><li>Peran kipas blower dyno: kipas terlalu lemah menyebabkan intercooler heat soak palsu dan pembacaan daya lebih rendah dari kondisi jalan.</li><li>Faktor koreksi standar (SAE J1349, DIN 70020) untuk menormalkan daya terhadap tekanan, suhu, dan kelembaban ruangan.</li><li>Mengapa faktor koreksi mesin turbo berbeda dari mesin NA (turbo sebagian mengkompensasi penurunan tekanan udara otomatis!).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>WHP Wheel Horsepower; BHP Brake Horsepower; SAE J1349 standar koreksi daya mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist kesiapan uji dyno: (1) pastikan tekanan ban dan pengikatan tali mobil aman; (2) tempatkan kipas berkecepatan tinggi tepat di depan FMIC dan radiator; (3) pantau jeda pendinginan antar-tarikan (cool-down) agar hasil antar-kurva dapat dibandingkan secara adil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah uji chassis dyno menunjukkan daya roda 190 kW. Bila rugi transmisi penggerak (drivetrain loss) sekitar 15% untuk penggerak roda belakang/depan manual, maka estimasi daya poros engkolnya kira-kira 190 / (1 − 0,15) = 223,5 kW (≈ 300 hp). Namun selalu bandingkan angka 'sebelum dan sesudah' dari dyno yang sama, bukan mencampur angka WHP dan BHP. Latihan: sebutkan mengapa hasil dyno ketiga berturut-turut tanpa jeda pendinginan sering menunjukkan penurunan tenaga pada mobil turbo.</p>
  <h4>Batas Cakupan</h4><p>Panduan dasar interpretasi pengujian dyno; detail algoritma kalibrasi ECU berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori densitas Bab 1–4 dengan hasil ukur aktual. Sumber: Heywood (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor koreksi ketinggian mesin NA secara penuh pada mesin turbo yang sudah diatur target MAP absolut tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Pemantauan Parameter Kritis: Wideband AFR, EGT, EMAP, dan Knock</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ambang peringatan aman saat mengevaluasi log penarikan dyno atau balap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca korelasi tanda bahaya dari empat parameter utama selama penarikan beban penuh.</p>
  <h4>Poin bahasan</h4><ul><li>Wideband AFR/λ: melacak kondisi lean berbahaya di boost puncak.</li><li>EGT (Exhaust Gas Temperature): mengawasi batas termal katup buang dan roda turbin.</li><li>EMAP (Exhaust Manifold Absolute Pressure): mengidentifikasi kecekikan turbin atau knalpot.</li><li>Deteksi knock (sensor/det-can): mengidentifikasi batas oktan dan pengapian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>det-can alat pendengar akustik mekanis untuk menangkap bunyi detonasi blok silinder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang batas pandu umum mesin bensin turbo harian: (1) λ beban penuh ≈ 0,78–0,85; (2) EGT sebelum turbin ≤ 900–950 °C (bensin standar); (3) rasio EMAP/MAP ≤ 1,5–1,8; (4) IAT tetap terkendali (&lt; 60–65 °C di cuaca panas bila intercooler sehat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat tarikan dyno di 5.500 rpm, log menunjukkan boost stabil +1,0 bar, namun AFR perlahan merangkak naik dari 11,8 ke 13,2 (makin kurus) sementara EGT naik cepat ke 960 °C. Tarikan wajib segera dihentikan untuk memeriksa suplai pompa bahan bakar dan injektor sebelum menaikkan boost. Latihan: jika EGT terlalu tinggi padahal AFR sudah kaya (11,5:1), sebutkan satu kemungkinan penyebab lain pada sisi pengapian.</p>
  <h4>Batas Cakupan</h4><p>Angka ambang bersifat panduan awal umum; spesifikasi pasti bergantung desain material dan bahan bakar tiap mesin.</p>
  <h4>Keterkaitan</h4><p>Menyatukan semua parameter perlindungan Bab 3E, 11C, dan 13A–D. Sumber: Stone (2012), Bab 10; Heywood (2018), Bab 2 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan tarikan dyno penuh hanya demi mencapai angka daya target meski sensor menunjukkan kondisi lean atau knock berulang.</p>
  </details>
  <details>
  <summary><h3>E. Laporan Evaluasi Performa dan Dokumentasi Baseline</h3></summary>
  <p><strong>Catatan:</strong> Menyusun arsip data dasar (baseline log) yang berguna untuk memantau degradasi atau kebocoran di masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum kurva boost, torsi, efisiensi intercooler, dan parameter aman dalam satu lembar baseline.</p>
  <h4>Poin bahasan</h4><ul><li>Simpan berkas log dyno asli beserta kondisi atmosfer (suhu, tekanan, kelembaban, oktan bahan bakar).</li><li>Catat tekanan base boost aktual, duty cycle EBC, diameter puli (jika supercharger), dan celah busi.</li><li>Gunakan grafik baseline sebagai acuan pembanding apabila tenaga terasa turun 6–12 bulan kemudian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>baseline data referensi sehat awal setelah komisioning tuntas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Format catatan baseline 5 baris: tanggal &amp; kondisi ambien | konfigurasi hardware (turbo/puli/IC/injektor) | boost puncak &amp; boost threshold | AFR &amp; IAT puncak | daya &amp; torsi puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyimpan catatan baseline bahwa boost +1,0 bar tercapai pada 3.200 rpm dengan duty cycle EBC 48% dan IAT puncak 49 °C memudahkan diagnosis di masa mendatang: jika satu tahun kemudian dibutuhkan duty cycle 68% hanya untuk mencapai +1,0 bar, mekanik langsung tahu ada kebocoran boost atau wastegate mulai lelah. Latihan: sebutkan dua parameter lingkungan yang wajib dicatat agar perbandingan hasil dyno antar-musim tetap valid.</p>
  <h4>Batas Cakupan</h4><p>Praktik dokumentasi rekayasa pengujian; manajemen kalibrasi perangkat lunak ECU berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menutup blok metodologi pengujian sebelum masuk ke studi kasus terpadu (Bab 17–19). Sumber: Heywood (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyimpan data log baseline saat mesin baru selesai dirakit sehat sehingga sulit mendeteksi penurunan bertahap di kemudian hari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus 1: Perancangan Pengisian Paksa Mesin Bensin Downsized 1,5 L</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh rumus dan prinsip pemilihan dari Bab 1–16 pada studi kasus nyata mobil penumpang harian bermesin bensin downsized 1,5 L.</p>
  <details>
  <summary><h3>A. Spesifikasi Misi, Target Daya, dan Sasaran Efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan target performa mesin 1,5 L turbo agar mampu menggantikan mesin 2,4 L NA dengan konsumsi bahan bakar lebih baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan target kendaraan penumpang harian menjadi spesifikasi kurva torsi, daya puncak, dan boost threshold.</p>
  <h4>Poin bahasan</h4><ul><li>Target penggantian mesin 2,4 L NA (135 kW @ 6.000 rpm, 225 N·m @ 4.000 rpm).</li><li>Mesin baru: 1,5 L (4-silinder, 16-katup, r_c = 10,0:1 dengan siklus Miller ringan/VVT), target 140 kW @ 5.500 rpm dan torsi datar 250 N·m @ 1.800–4.200 rpm.</li><li>Kebutuhan bahan bakar harian: RON 95 (oktan umum).</li><li>Sasaran utama: nol keluhan lag harian dan rugi gesekan rendah di kecepatan jelajah kota.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>target torque plateau rentang putaran saat torsi maksimum bertahan datar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah definisi misi: (1) tetapkan target torsi rendah dan daya puncak; (2) hitung BMEP target = 4π·τ/V_d; (3) pilih arsitektur pengisian yang paling ekonomis dan kompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menghasilkan torsi datar 250 N·m pada mesin 1,5 L (V_d = 0,0015 m³), beban BMEP target adalah 4π(250)/0,0015 = 2.094.395 Pa ≈ 2,09 MPa. Angka ini jauh lebih tinggi daripada mesin NA (~1,15 MPa) tetapi sangat wajar dan aman bagi mesin bensin turbo injeksi langsung modern ber-intercooler. Latihan: hitung BMEP saat daya puncak 140 kW dicapai pada 5.500 rpm (torsi ≈ 243 N·m).</p>
  <h4>Batas Cakupan</h4><p>Studi kasus perancangan awal tingkat sistem; validasi struktural blok berada di rumpun Perancangan Mekanikal.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan konsep downsizing Bab 1C dan BMEP Bab 1B. Sumber: Heywood (2018), Bab 1 &amp; Bab 6; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan boost threshold tinggi (mis. 3.500 rpm) pada mobil keluarga downsized yang sebagian besar hidup di bawah 2.500 rpm.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Arsitektur: Turbo Kecil Twin-Scroll dengan Internal Wastegate</h3></summary>
  <p><strong>Catatan:</strong> Memilih konfigurasi pengisian terbaik untuk memenuhi target torsi sejak 1.800 rpm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membenarkan pemilihan turbocharger tunggal twin-scroll ber-wastegate internal dibanding supercharger atau turbo besar.</p>
  <h4>Poin bahasan</h4><ul><li>Supercharger twin-screw dinilai terlalu berat, mahal, dan kalah efisiensi bahan bakar cruising.</li><li>Turbo tunggal single-scroll besar meleset dari target torsi di 1.800 rpm.</li><li>Turbo kecil twin-scroll (A/R kecil, bantalan bola/jurnal gesekan rendah, integrated exhaust manifold di kepala silinder) memberikan spool cepat dan biaya produksi rendah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>IEM Integrated Exhaust Manifold (saluran buang terintegrasi di kepala silinder berpendingin air).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kecocokan arsitektur: periksa skor efisiensi cruising, respons transien di 1.800 rpm, kemasan ruang mesin kompak, dan target biaya OEM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: integrasi saluran buang di kepala silinder (IEM) memungkinkan gas buang dingin lebih cepat pada beban puncak (mengurangi kebutuhan pengayaan bensin berlebih) sekaligus memangkas jarak antara katup buang dan roda turbin sehingga volume mati sebelum turbin sangat kecil dan spool-up lebih cepat. Latihan: sebutkan satu kekurangan termal IEM bagi kapasitas radiator utama kendaraan.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus pemilihan konsep; analisis kekuatan coran kepala silinder di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan matriks Bab 9E dan twin-scroll Bab 6B. Sumber: Stone (2012), Bab 10; Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih external wastegate mahal pada desain OEM 140 kW di mana internal wastegate beraktuator elektronik sudah sangat mencukupi.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Aliran Udara, Rasio Tekanan, dan Margin Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan langkah turbo matching kuantitatif untuk target 140 kW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pasangan (ṁ_a, Π_c) pada titik daya puncak dan torsi bawah untuk memverifikasi ukuran kompresor.</p>
  <h4>Poin bahasan</h4><ul><li>Target daya 140 kW dengan BSFC beban penuh ≈ 0,34 kg/kWh dan AFR = 12,5:1.</li><li>Perhitungan ṁ_a puncak dan ρ_manifold pada 5.500 rpm.</li><li>Verifikasi rasio tekanan Π_c dengan memperhitungkan rugi tekan filter (3 kPa) dan intercooler (6 kPa).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ṁ_a target aliran udara (kg/s); Π_c rasio tekanan absolut target.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus Bab 14A–B secara berurutan untuk memperoleh koordinat titik daya puncak di peta kompresor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ṁ_fuel = (140×0,34)/3.600 = 0,01322 kg/s, sehingga ṁ_a = 0,01322×12,5 = 0,1653 kg/s (≈ 21,9 lb/min). Pada 5.500 rpm, V̇_d = 0,0015×(5.500/120) = 0,06875 m³/s. Dengan η_v = 0,90, ρ_manifold = 0,1653/(0,90×0,06875) = 2,671 kg/m³. Pada T_manifold = 325 K, P_manifold = 2,671×287×325 = 249,2 kPa. Menambah ΔP_IC = 6 kPa dan P_1 = 98,3 kPa memberi Π_c = 255,2/98,3 = 2,596 (boost gauge ≈ +1,5 bar di manifold!). Latihan: hitung ṁ_a pada titik torsi bawah 2.000 rpm bila target torsi 250 N·m.</p>
  <h4>Batas Cakupan</h4><p>Estimasi desain awal; verifikasi akhir wajib memakai peta kompresor resmi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metodologi Bab 14A–C secara utuh. Sumber: Watson &amp; Janota (1982), Bab 6; Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih kompresor berukuran terlalu besar (mis. 45 lb/min) untuk mesin 140 kW (22 lb/min) sehingga titik 2.000 rpm terjebak di daerah surge.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Intercooler, Kontrol Boost, dan Pencegahan LSPI</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi desain dengan manajemen termal, katup pelepas, dan strategi oli/pengoperasian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan spesifikasi inti intercooler, CBV, dan proteksi LSPI untuk mesin 1,5 L harian.</p>
  <h4>Poin bahasan</h4><ul><li>Gunakan FMIC air-to-air kompak atau AWIC kecil (karena mesin kecil di ruang mesin modern padat) dengan efektivitas ≥ 72% dan ΔP ≤ 6 kPa.</li><li>Gunakan CBV resirkulasi elektronik (bila memakai MAF) atau katup bypass terintegrasi di rumah kompresor.</li><li>Tentukan wajib oli API SP / ILSAC GF-6 dan batas waktu penekanan WOT di gigi tinggi pada rpm sangat rendah (anti-LSPI).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>integrated CBV katup bypass menyatu di sisi dingin turbocharger.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist kelengkapan subsistem: pastikan (1) pendinginan udara pasca-kompresi efektif di cuaca 35 °C; (2) kendali boost memakai wastegate elektronik cepat; (3) perlindungan termal dan anti-LSPI aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Π_c = 2,60, T_1 = 303 K (30 °C), dan η_c = 0,70, suhu keluar kompresor mencapai T_2 = 303 + 303(2,60^{0,2857} − 1)/0,70 = 303 + 303(0,3138)/0,70 = 438,8 K (165,7 °C!). Dengan intercooler berefektivitas 75% (T_amb = 303 K), suhu udara masuk turun ke T_3 = 438,8 − 0,75(438,8 − 303) = 337,0 K (63,8 °C), memangkas suhu lebih dari 100 °C! Latihan: hitung ulang T_3 bila efektivitas intercooler naik menjadi 82%.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perancangan tingkat komponen; pemetaan software ECU dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 4, 5D, dan 11B ke satu desain utuh. Sumber: Heywood (2018), Bab 6 &amp; Bab 9; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan intercooler pada boost +1,5 bar yang memicu suhu masuk 165 °C dan knock parah.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Hasil Rancangan dan Kompromi Akhir</h3></summary>
  <p><strong>Catatan:</strong> Meninjau keseimbangan antara efisiensi, kenyamanan berkendara, emisi dasar, dan keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi trade-off desain akhir mesin 1,5 L turbo terhadap mesin 2,4 L NA acuan.</p>
  <h4>Poin bahasan</h4><ul><li>Keunggulan: torsi bawah lebih tebal 11%, bobot blok turun ~20–30 kg, konsumsi bahan bakar kota membaik akibat rugi gesekan/pemompaan lebih kecil.</li><li>Kompromi: sensitivitas lebih tinggi terhadap kualitas bahan bakar (wajib RON 95) dan disiplin servis oli sintetis.</li><li>Ruang pengembangan lanjutan: penambahan e-turbo 48 V untuk memangkas jeda lag awal lebih jauh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>trade-off keseimbangan antara sasaran efisiensi, respons, biaya, dan daya tahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun ringkasan uji kelayakan membandingkan angka target vs hasil hitung di 4 kriteria utama: torsi puncak, daya puncak, BSFC jelajah, dan batas termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pada uji cuaca tropis 38 °C suhu T_3 melewati 70 °C sehingga ECU memundurkan pengapian 4° dan torsi turun sedikit dari 250 N·m ke 232 N·m, tim desain memiliki dua opsi: memperbesar luas muka FMIC atau beralih ke AWIC yang lebih tahan heat soak. Latihan: sebutkan satu alasan mengapa pengisian paksa sangat penting untuk memenuhi target efisiensi kendaraan modern dibanding memperbesar kapasitas silinder.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi akhir konseptual studi kasus 1; data pengujian emisi regulasi berada di Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus 1 sebelum beralih ke aplikasi diesel berat pada Bab 18. Sumber: Heywood (2018), Bab 1 &amp; Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menilai sukses desain downsizing hanya dari angka tenaga puncak tanpa memeriksa stabilitas torsi saat uji cuaca panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus 2: Turbocharging Mesin Diesel Kargo dan Kapal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan prinsip pengisian paksa dua-tahap (compound) dan sistem marine berpendingin air laut pada mesin diesel tugas berat berdaya kontinu.</p>
  <details>
  <summary><h3>A. Profil Misi Diesel Kargo vs Mesin Kapal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan siklus beban kerja (duty cycle) truk kargo di jalan bergelombang dari mesin propulsi kapal di beban kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kebutuhan rentang rpm, cadangan torsi (torque backup), dan durabilitas kedua aplikasi.</p>
  <h4>Poin bahasan</h4><ul><li>Truk kargo: variasi beban dan rpm luas, menanjak di dataran tinggi, butuh torsi bawah kuat di 1.100–1.500 rpm.</li><li>Kapal laut: operasi 80–90% waktu di satu rentang rpm pelayaran konstan (hukum baling-baling P ∝ N³), ruang mesin tertutup.</li><li>Target umur pakai jauh lebih panjang (B10 life &gt; 10.000–25.000 jam operasi).</li><li>Penggunaan bahan bakar solar atau marine gas oil (MGO) dengan AFR kurus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>duty cycle profil beban terhadap waktu; torque backup kenaikan torsi (%) saat rpm turun dari daya puncak ke torsi puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis misi: (1) tentukan persentase jam kerja pada beban ringan/sedang/penuh; (2) tentukan kondisi lingkungan ekstrem (ketinggian gunung vs air laut panas); (3) pilih skema pendinginan udara masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin truk diesel 10 L menghasilkan 300 kW pada 1.900 rpm (torsi 1.508 N·m) dan torsi puncak 1.900 N·m pada 1.200 rpm. Cadangan torsi (torque backup) adalah (1.900 − 1.508)/1.508 = 26,0%. Nilai tinggi ini membantu truk mendaki tanjakan tanpa sering memindahkan gigi. Latihan: hitung torsi pada 1.900 rpm jika daya dinaikkan menjadi 350 kW.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan spesifikasi aplikasi diesel; emisi gas buang diesel berat (DPF/SCR) berada di Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 12A–B ke studi kasus kuantitatif. Sumber: Watson &amp; Janota (1982), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mencocokkan turbocharger kapal laut pada truk kargo sehingga truk kesulitan berakselerasi dari berhenti di tanjakan.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Dua-Tahap (Compound) untuk Truk Dataran Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memecah rasio tekanan tinggi Π_total = 4,0 ke dalam dua turbocharger seri lengkap dengan interstage cooler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pembagian rasio tekanan dan penurunan suhu antar-tahap untuk menjaga efisiensi puncak.</p>
  <h4>Poin bahasan</h4><ul><li>Kebutuhan boost absolut tinggi di pegunungan (P_alt = 75 kPa, target intake 300 kPa absolut → Π_total = 4,0).</li><li>Pembagian seimbang: tahap LP (Π_LP = 2,0) dan tahap HP (Π_HP = 2,0).</li><li>Interstage cooler membuang panas kompresi LP sebelum udara masuk tahap HP.</li><li>Keunggulan: putaran masing-masing poros lebih rendah dan jauh dari batas overspeed di ketinggian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Π_total = Π_LP · Π_HP rasio tekanan gabungan; T_inter suhu masuk kompresor HP pasca-interstage cooler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung seri: (1) hitung T_2,LP keluar tahap LP; (2) terapkan efektivitas interstage cooler; (3) hitung T_2,HP keluar tahap HP; (4) bandingkan suhu akhir terhadap kompresi 1-tahap Π = 4,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan T_1 = 290 K, η_c = 0,75, Π_LP = Π_HP = 2,0. Keluar LP: ΔT_LP = 290(2^{0,2857} − 1)/0,75 = 84,7 K (T_2,LP = 374,7 K). Dengan interstage cooler menurunkan suhu ke 320 K, keluar HP: ΔT_HP = 320(0,2190)/0,75 = 93,4 K (T_2,HP = 413,4 K = 140,3 °C). Bandingkan dengan kompresi 1-tahap Π = 4,0 (η_c = 0,65) yang memanaskan udara hingga 290 + 290(4^{0,2857} − 1)/0,65 = 506,8 K (233,7 °C!). Latihan: hitung penghematan temperatur (°C) yang dicapai oleh sistem dua-tahap ber-interstage cooler tersebut.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada efisiensi kompresi udara seri; desain saluran bypass dikendalikan katup aktuator Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 12C dan Bab 1D pada skenario altitude recovery nyata. Sumber: Watson &amp; Janota (1982), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai turbo tunggal kecil di truk pegunungan tanpa menyadari putaran porosnya akan melewati batas merah saat naik ke 3.000 m.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Aliran Udara dan Daya Kompresor Total</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan aliran massa udara dan beban turbin untuk mesin diesel 300 kW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ṁ_a diesel dan daya kompresi gabungan tahap LP + HP.</p>
  <h4>Poin bahasan</h4><ul><li>Gunakan BSFC diesel modern ≈ 0,21–0,23 kg/kWh dan AFR beban penuh ≈ 20:1–24:1.</li><li>Hitung total daya kompresor P_c,total = ṁ_a · c_pa · (ΔT_LP + ΔT_HP).</li><li>Verifikasi apakah suhu gas buang diesel cukup untuk memasok daya turbin total (menggunakan η_m).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P_c,total jumlah daya kedua kompresor seri (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung daya: (1) ṁ_fuel = P·BSFC/3.600; (2) ṁ_a = ṁ_fuel · AFR; (3) P_c,total = ṁ_a · 1,005 · (ΔT_LP + ΔT_HP); (4) P_t,req = P_c,total / η_m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 300 kW, BSFC = 0,22 kg/kWh, AFR = 22:1. Maka ṁ_fuel = (300×0,22)/3.600 = 0,01833 kg/s dan ṁ_a = 0,01833×22 = 0,4033 kg/s. Menggunakan hasil Subbab B (ΔT_LP + ΔT_HP = 84,7 + 93,4 = 178,1 K), daya kompresor total mencapai P_c,total = 0,4033 × 1,005 × 178,1 = 72,2 kW! Bila η_m = 0,94, turbin wajib mengekstrak ≈ 76,8 kW dari gas buang. Latihan: hitung penurunan temperatur gas buang ΔT_t bila ṁ_e = 0,4216 kg/s dan c_pe = 1,15 kJ/(kg·K).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan orde pertama tingkat sistem; kurva turbin ekspansi spesifik ada di Buku 79.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2C dan Bab 14A untuk aplikasi berat. Sumber: Watson &amp; Janota (1982), Bab 1 &amp; Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan besarnya daya termal yang berpindah pada mesin diesel berboost tinggi sehingga ukuran turbin dan pipa buang kekecilan.</p>
  </details>
  <details>
  <summary><h3>D. Adaptasi Sistem Pendinginan dan Insulasi pada Mesin Kapal</h3></summary>
  <p><strong>Catatan:</strong> Merancang antarmuka pendingin udara masuk AWIC air laut dan proteksi kebakaran ruang mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih bahan tahan korosi air laut dan memverifikasi suhu permukaan aman ruang mesin kapal.</p>
  <h4>Poin bahasan</h4><ul><li>Gunakan inti penukar panas paduan cupro-nickel (CuNi 90/10) atau titanium pada sirkuit air laut agar bebas korosi galvanik dan biofouling.</li><li>Pasang anoda korban (sacrificial zinc anode) di tutup ujung (end-cap) pendingin AWIC.</li><li>Lapisi rumah turbin dengan jaket air atau insulasi tahan api agar suhu permukaan luar ≤ 220 °C (kepatuhan keselamatan kebakaran ruang mesin).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>CuNi 90/10 paduan tembaga-nikel tahan air laut; sacrificial anode logam pelindung korosi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist instalasi marine: (1) pastikan aliran air laut tersaring sea-strainer; (2) periksa kondisi anoda seng tiap jadwal dock/servis; (3) verifikasi suhu permukaan semua pipa gas buang dengan termometer inframerah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ruangan mesin kapal tertutup yang penuh uap bahan bakar potensial, batas suhu permukaan luar ≤ 220 °C mencegah pengapian otomatis jika terjadi kebocoran selang solar menyemprot ke rumah turbin. Insulasi yang baik juga mengurangi beban kipas ventilasi ruang mesin. Latihan: mengapa inti aluminium biasa cepat hancur jika dialiri air laut langsung tanpa sistem sirkuit tawar tertutup?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada antarmuka pendingin udara masuk; standar konstruksi kapal lengkap berada di regulasi maritim terkait.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 12B pada detail instalasi nyata. Sumber: Watson &amp; Janota (1982), Bab 9 &amp; Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasang atau mengganti anoda korban pada AWIC air laut sehingga keropos terjadi dari dalam dalam waktu singkat.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Risiko Overspeed dan Perlindungan Ketinggian</h3></summary>
  <p><strong>Catatan:</strong> Memastikan turbocharger tidak melampaui kecepatan aman saat truk beroperasi di ketinggian atau saat beban turun cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan peran sensor kecepatan poros turbo (turbo speed sensor) dan kontrol wastegate/VGT.</p>
  <h4>Poin bahasan</h4><ul><li>Sensor kecepatan eddy-current/hall di rumah kompresor membaca putaran bilah langsung.</li><li>Di dataran tinggi, udara lebih tipis → hambatan kompresor turun → poros berputar lebih cepat untuk mencapai Π_c sama.</li><li>Pembatasan bahan bakar dan bukaan wastegate/VGT memotong daya turbin saat putaran mendekati 95% batas merah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>turbo speed sensor sensor putaran poros turbocharger (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur proteksi overspeed: (1) ukur N_tc langsung; (2) bandingkan dengan peta batas aman pabrikan; (3) turunkan perintah boost/bahan bakar otomatis sebelum melewati batas kecepatan mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ketinggian 3.000 m, densitas udara turun sekitar 30%. Tanpa kontrol kecepatan poros, sebuah turbocharger tunggal yang berusaha mengejar tekanan absolut permukaan laut dapat berputar 10–15% lebih cepat dari batas nominalnya dan berisiko pecah. Latihan: sebutkan manfaat tambahan memasang sensor kecepatan poros selain mencegah overspeed.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada proteksi mekanis; logika kendali elektronik dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan ketinggian Bab 1D dan diagnosis overspeed Bab 13D. Sumber: Watson &amp; Janota (1982), Bab 9 &amp; Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghapus atau mengabaikan batasan derating ketinggian pada armada tambang daratan tinggi.</p>
  </details>
  <details>
  <summary><h3>F. Jadwal Perawatan Preventif dan Indikator Overhaul</h3></summary>
  <p><strong>Catatan:</strong> Menyusun indikator berbasis kondisi (condition-based maintenance) untuk turbocharger industri berjam kerja panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan turbocharger harus dijadwalkan overhaul berdasarkan tren EGT, tekanan boost, dan getaran.</p>
  <h4>Poin bahasan</h4><ul><li>Pemantauan tren mingguan: kenaikan EGT, penurunan boost nominal, naiknya beda tekan air/udara intercooler.</li><li>Jadwal water washing kompresor/turbin untuk menjaga efisiensi.</li><li>Pengukuran clearance aksial dan radial poros secara berkala.</li><li>Penggantian bantalan, cincin seal, dan balancing ulang pada interval pabrikan (mis. 8.000–16.000 jam).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>CBM Condition-Based Maintenance; overhaul pembongkaran penuh dan penggantian kit bantalan/seal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan tindakan: apabila boost nominal turun &gt; 10% atau EGT naik &gt; 35–40 °C pada kondisi beban sama setelah filter dan intercooler dibersihkan, jadwalkan inspeksi dalam dan pengukuran clearance unit turbocharger.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kapal penyeberangan mencatat EGT normal pada 80% beban adalah 490 °C (pasca-turbin). Setelah 1.500 jam, EGT perlahan naik ke 535 °C. Pemeriksaan filter menunjukkan normal, sehingga pencucian kompresor dan turbin dijadwalkan dan berhasil menurunkan kembali EGT ke 498 °C sebelum terjadi kerusakan termal lebih lanjut. Latihan: sebutkan 3 parameter yang wajib dicatat dalam buku log mesin harian kapal untuk memantau kesehatan turbocharger.</p>
  <h4>Batas Cakupan</h4><p>Kerangka perawatan preventif umum; jam interval wajib merujuk manual asli pabrikan turbocharger.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus 2 sebelum masuk ke bab penutup sintesis (Bab 19). Sumber: Watson &amp; Janota (1982), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan turbocharger industri melewati jadwal overhaul hingga bantalan macet total dan menghancurkan rumah kompresor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus 3: Evaluasi Komparatif Sistem Performa &amp; Peta Jalan Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh spektrum Buku 19 melalui studi perbandingan proyek modifikasi mesin 3,0 L (turbo vs twin-screw vs sentrifugal) dan menyusun peta jalan pendalaman lintas buku.</p>
  <details>
  <summary><h3>A. Skenario Proyek: Meningkatkan Mesin 3,0 L NA Menjadi 320 kW</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan satu tolok ukur yang sama untuk membandingkan ketiga sistem pengisian paksa utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun spesifikasi target seragam (daya puncak, kurva torsi, ruang mesin, dan anggaran) bagi evaluasi objektif.</p>
  <h4>Poin bahasan</h4><ul><li>Basis mesin: 3,0 L 6-silinder NA (175 kW @ 6.200 rpm, r_c = 10,0:1, bahan bakar RON 98).</li><li>Target akhir: ~320 kW (~430 hp) pada putaran puncak, tetap aman dipakai harian/track day.</li><li>Kebutuhan peningkatan aliran udara hampir 1,85× dibanding kondisi NA.</li><li>Kandidat 1: Single-Turbo Twin-Scroll; Kandidat 2: Twin-Screw Supercharger; Kandidat 3: Sentrifugal Supercharger.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>power ratio rasio target daya terhadap daya NA awal (320/175 ≈ 1,83×).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur benchmark: tetapkan batas wajib yang sama (bahan bakar RON 98, wajib intercooler, rasio tekanan sekitar Π_c ≈ 1,85–2,0) lalu evaluasi setiap kandidat pada aspek teknis dan biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mencapai daya 320 kW dari basis 175 kW dengan efisiensi mekanis serupa, rasio densitas bersih udara masuk wajib mendekati DR ≈ 1,83 (dengan sedikit kompensasi rugi parasitik lebih tinggi pada kandidat supercharger). Latihan: berapa target rasio densitas kasar jika mesin NA awalnya menghasilkan 200 kW?</p>
  <h4>Batas Cakupan</h4><p>Studi kasus konseptual perbandingan; detail desain rangka dan penggerak mobil tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kembali seluruh bab 1–18 dalam satu proyek akhir. Sumber: Heywood (2018), Bab 6; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kandidat turbo ber-intercooler dengan kandidat supercharger tanpa intercooler sehingga perbandingan tidak adil.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Kandidat 1: Single-Turbo Twin-Scroll</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kinerja, efisiensi, dan tantangan pemasangan kandidat turbocharger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merinci kelebihan efisiensi puncak dan kompleksitas fabrikasi pipa panas pada proyek turbo retrofit.</p>
  <h4>Poin bahasan</h4><ul><li>Kelebihan: efisiensi bahan bakar terbaik, daya puncak paling mudah dicapai/dinaikkan lewat boost controller, torsi tengah sangat tebal.</li><li>Tantangan: butuh fabrikasi manifold buang baru, downpipe, jalur oli/air, dan isolasi termal ruang mesin yang cermat.</li><li>Membutuhkan external wastegate atau twin-scroll internal wastegate akurat plus FMIC depan.</li><li>Terdapat jeda spool-up kecil dibanding supercharger.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>turbo retrofit pemasangan sistem turbocharger pada mesin yang awalnya naturally aspirated.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung titik aliran target untuk 320 kW (bensin, BSFC ≈ 0,36, AFR = 12,0) untuk memilih ukuran turbo yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aliran udara yang dibutuhkan adalah ṁ_a = (320×0,36/3.600)×12,0 = 0,384 kg/s (≈ 50,8 lb/min). Pada mesin 3,0 L dengan 6.200 rpm (V̇_d = 0,155 m³/s, η_v = 0,90), ρ_manifold = 2,753 kg/m³ → pada T = 325 K diperoleh P_manifold ≈ 256,8 kPa absolut (Π_c ≈ 2,65 termasuk rugi tekan). Latihan: sebutkan satu keunggulan penggunaan external wastegate pada target daya 320 kW ini.</p>
  <h4>Batas Cakupan</h4><p>Estimasi desain retrofit; kepatuhan regulasi jalan raya wajib diverifikasi di yurisdiksi lokal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metodologi Bab 14 dan instalasi Bab 15. Sumber: Watson &amp; Janota (1982), Bab 6; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Meremehkan waktu dan biaya fabrikasi jalur oli, manifold tahan retak, dan heat shielding pada proyek turbo retrofit.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi Kandidat 2: Twin-Screw Supercharger</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis respons instan, batas daya parasitik, dan kemasan tinggi kandidat twin-screw.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung beban daya parasitik ekstra untuk mencapai daya bersih 320 kW pada kandidat twin-screw.</p>
  <h4>Poin bahasan</h4><ul><li>Kelebihan: respons torsi instan di semua putaran seperti mesin V8 besar, tidak ada modifikasi knalpot/manifold buang, tidak butuh saluran oli mesin.</li><li>Tantangan: bobot tinggi di puncak mesin, butuh ruang kap mesin (clearance), dan menyerap daya parasitik poros cukup besar.</li><li>Untuk menghasilkan daya bersih 320 kW di roda/poros, mesin sebenarnya harus bekerja pada daya kotor ~350–355 kW.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>gross indicated/engine power daya total sebelum dikurangi beban parasitik supercharger.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi daya kotor: (1) hitung daya kompresi P_c = ṁ_a · c_pa · ΔT_c; (2) bagi dengan efisiensi sabuk η_drive ≈ 0,95; (3) tambahkan ke target daya bersih 320 kW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila twin-screw berefisiensi 0,70 menaikkan suhu udara sebesar ΔT_c = 100 K pada laju ṁ_a = 0,415 kg/s (sedikit lebih tinggi karena daya kotor lebih besar), maka P_c = 0,415×1,005×100 = 41,7 kW, dan beban poros P_parasitic = 41,7/0,95 = 43,9 kW! Artinya blok mesin bekerja pada daya kotor ≈ 364 kW hanya untuk memberi output bersih 320 kW. Latihan: sebutkan dampak konsumsi bahan bakar beban penuh akibat beban parasitik 44 kW tersebut.</p>
  <h4>Batas Cakupan</h4><p>Estimasi orde pertama; efisiensi adiabatik aktual bervariasi sesuai peta unit blower.</p>
  <h4>Keterkaitan</h4><p>Menerapkan perhitungan daya parasitik Bab 7D. Sumber: Heywood (2018), Bab 6; Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan beban parasitik ekstra saat menghitung ukuran injektor dan pompa bahan bakar pada proyek supercharger.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Kandidat 3: Supercharger Sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kemudahan instalasi, efisiensi tinggi, dan karakter tenaga linear-progresif kandidat sentrifugal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kelebihan kemasan dan karakter traksi sentrifugal terhadap dua kandidat lainnya.</p>
  <h4>Poin bahasan</h4><ul><li>Kelebihan: paling mudah dipasang (braket samping), tanpa ubah knalpot, suhu udara masuk sejuk dengan FMIC, karakter tenaga progresif ramah traksi.</li><li>Tantangan: torsi putaran bawah (2.000–3.000 rpm) jauh lebih tipis daripada turbo twin-scroll maupun twin-screw.</li><li>Tetap memiliki beban parasitik di rpm puncak namun umumnya lebih ringan daripada Roots/twin-screw.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>power band rentang putaran mesin tempat torsi dan daya bekerja paling optimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kesesuaian karakter: sangat cocok untuk pengguna sirkuit/jalan tol yang lebih banyak menjaga putaran di 4.000–6.500 rpm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila unit sentrifugal disetel untuk boost puncak +1,0 bar di 6.200 rpm, maka pada 3.100 rpm boost yang tersedia kira-kira hanya +0,25 bar. Ini membuat mobil terasa santai dan sangat mudah dikemudikan di lalu lintas kota, namun saat menyalip mendadak dari rpm rendah pengemudi harus menurunkan satu hingga dua gigi. Latihan: sebutkan satu cara mekanis untuk meningkatkan torsi tengah pada kandidat sentrifugal (rujuk Bab 8E).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan tingkat arsitektur; perawatan traction fluid merujuk Bab 8D.</p>
  <h4>Keterkaitan</h4><p>Menerapkan sifat afininitas Bab 8B ke skenario nyata. Sumber: Stone (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih supercharger sentrifugal dengan harapan mendapat lonjakan torsi instan di 2.000 rpm seperti twin-screw.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Skor Akhir dan Kesimpulan Pemilihan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan side-by-side ketiga kandidat pada tujuh kriteria utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengambil keputusan berbasis bobot prioritas pengguna (efisiensi vs respons vs kemudahan pasang).</p>
  <h4>Poin bahasan</h4><ul><li>Kriteria pembanding: (1) torsi bawah; (2) daya puncak &amp; potensi ekspansi; (3) efisiensi bahan bakar; (4) kemudahan instalasi; (5) beban panas ruang mesin; (6) perawatan; (7) biaya total.</li><li>Pemenang efisiensi &amp; potensi tenaga puncak: Turbocharger twin-scroll.</li><li>Pemenang torsi instan &amp; rasa NA besar: Twin-screw.</li><li>Pemenang kemudahan pemasangan &amp; karakter progresif ramah traksi: Sentrifugal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>skala perbandingan 1–5 terbobot sesuai profil misi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel skor: kalikan nilai (1–5) tiap kriteria dengan bobot prioritas pengguna (total bobot 100%) untuk memperoleh pilihan rasional yang terdokumentasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bagi pengemudi harian yang mengutamakan torsi menengah tebal dan efisiensi bahan bakar (bobot gabungan 50%), turbo twin-scroll memperoleh skor tertinggi meskipun instalasinya paling menantang. Bagi pemilik mobil klasik yang mengutamakan kemudahan pemasangan tanpa memotong kap atau knalpot kustom, sentrifugal unggul mutlak. Latihan: tentukan kandidat pemenang bila bobot prioritas 'respons instan di 1.500 rpm' ditetapkan 60%.</p>
  <h4>Batas Cakupan</h4><p>Keputusan rekayasa bergantung konteks pengguna; tidak ada satu arsitektur terbaik mutlak untuk semua misi.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh perbandingan sistem dari Bab 9 dan Bab 17–19. Sumber: Heywood (2018), Bab 6; Watson &amp; Janota (1982), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menilai pilihan arsitektur secara dogmatis ('turbo selalu lebih baik' atau 'supercharger selalu lebih baik') tanpa konteks aplikasi.</p>
  </details>
  <details>
  <summary><h3>F. Penutup dan Peta Jalan Pembelajaran Lanjutan Lintas Buku</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan batas cakupan Buku 19 ke buku tetangga dalam rumpun Motor Bakar dan cabang Konversi Energi dan Termofluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan buku lanjutan yang tepat bila ingin mendalami aerodinamika kompresor/turbin, emisi, atau kendali ECU.</p>
  <h4>Poin bahasan</h4><ul><li>Bila ingin mendalami aerodinamika/termodinamika internal bilah kompresor sentrifugal → lanjut ke Buku 75 (Konversi Energi dan Termofluida).</li><li>Bila ingin mendalami aerodinamika/termodinamika internal sudu turbin gas buang → lanjut ke Buku 79 (Konversi Energi dan Termofluida).</li><li>Bila ingin mendalami emisi turbocharger (NOx, PM, EGR, DPF, SCR) → lanjut ke Buku 20 (Motor Bakar dan Pembakaran).</li><li>Bila ingin mendalami engine management elektronik, algoritma PID boost, dan pemetaan bahan bakar/pengapian → lanjut ke Buku 22 (Motor Bakar dan Pembakaran).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>peta navigasi kurikulum antar-buku dalam cabang Konversi Energi dan Termofluida.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah belajar mandiri pasca-Buku 19: (1) latih seluruh contoh perhitungan ṁ_a, Π_c, T_2, dan DR dengan spreadsheet; (2) plot 1 kasus nyata pada peta kompresor pabrikan resmi; (3) lanjutkan ke buku tetangga sesuai minat spesifik (fluida internal, emisi, atau kalibrasi ECU).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang insinyur pengujian yang sudah menguasai Buku 19 untuk memilih ukuran turbocharger dapat segera melompat ke Buku 22 untuk merancang logika kendali wastegate elektronik PWM loop tertutup, lalu ke Buku 20 untuk mengevaluasi pengaruh rasio EGR terhadap suhu EGT dan emisi NOx. Latihan: sebutkan dua buku tetangga yang wajib dipelajari bila Anda ingin merancang geometri sudut bilah impeler kompresor dari nol.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan batas cakupan resmi Buku 19 agar tidak tumpang tindih dengan Buku 20, 22, 75, dan 79.</p>
  <h4>Keterkaitan</h4><p>Menutup secara utuh rangkaian 19 bab Buku 19. Sumber: Heywood (2018); Watson &amp; Janota (1982); Stone (2012); Pulkrabek (2003).</p>
  <h4>Kesalahan umum</h4><p>Mencari rumus desain 3-D sudu kompresor atau detail algoritma PID ECU di dalam buku sistem pengisian paksa pengantar seperti Buku 19.</p>
  </details>
</details>
