<h1>Tekanan yang Diterjemahkan: Piezoresistif, Strain Gauge, dan Kapasitif</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 02. Kontrol Mekatronika dan Robotika | Rumpun: Sensor dan Aktuator | Buku 39</p>
<p><strong>Batas Cakupan Buku:</strong> Blueprint ini mencakup fondasi fisika dan konversi satuan tekanan, referensi absolut/gauge/diferensial, standar pengukur mekanik (ASME B40.100-2022 dan EN 837-1:1996), mekanika diafragma lingkaran terjepit, teknologi strain gauge logam/thin-film, jembatan Wheatstone, piezoresistif silikon (MEMS), kapasitif, piezoelektrik dinamis, pengantar sensor vakum, transmitter vs pressure switch (IEC 61298-1:2026), transmisi sinyal mV/V hingga 4-20 mA/HART, perlindungan overrange dan keselamatan oksigen, efek dinamis/water hammer, error statis/drift, instalasi dan koreksi elevation head, kalibrasi dan anggaran ketidakpastian GUM (JCGM 100:2008), diagnostik lapangan, serta metodologi seleksi dan studi kasus terpadu. Buku ini tidak mengulang dasar umum sensor/aktuator (Buku 37) atau fisika mendalam sensor suhu RTD/termokopel (Buku 38).</p>

<h2>Daftar Bab Buku 39</h2>
<ol>
  <li>Bab 1: Fondasi Fisika dan Satuan Pengukuran Tekanan</li>
  <li>Bab 2: Jenis Referensi Tekanan: Absolut, Gauge, Diferensial, dan Terkompensasi</li>
  <li>Bab 3: Standar Pengukur Tekanan Mekanik dan Elemen Elastis</li>
  <li>Bab 4: Mekanika Pelat dan Diafragma Lingkaran Terjepit</li>
  <li>Bab 5: Sensor Strain Gauge Bondable dan Efek Piezoresistif Logam</li>
  <li>Bab 6: Jembatan Wheatstone dan Kompensasi Suhu pada Strain Gauge</li>
  <li>Bab 7: Sensor Tekanan Piezoresistif Silikon Terdifusi (MEMS)</li>
  <li>Bab 8: Sensor Tekanan Kapasitif Pelat Sejajar dan Pengondisian Sinyal</li>
  <li>Bab 9: Sensor Piezoelektrik untuk Tekanan Dinamis dan Transien</li>
  <li>Bab 10: Pengantar Sensor Tekanan Vakum dan Rentang Rendah</li>
  <li>Bab 11: Arsitektur Pressure Transmitter Industri vs Pressure Switch</li>
  <li>Bab 12: Transmisi Sinyal: Millivolt, Tegangan, Arus 4-20 mA, dan Protokol Digital</li>
  <li>Bab 13: Overrange, Burst Pressure, dan Perlindungan Keamanan Berlebih</li>
  <li>Bab 14: Efek Dinamis, Respons Frekuensi, dan Peredaman Pulsasi Fluida</li>
  <li>Bab 15: Histerisis, Non-Linearitas, Repeatability, dan Temperatur Drift</li>
  <li>Bab 16: Pemasangan Proses, Koreksi Elevation Head, dan Segel Diafragma</li>
  <li>Bab 17: Kalibrasi dan Anggaran Ketidakpastian GUM pada Pengukuran Tekanan</li>
  <li>Bab 18: Diagnostik Gangguan Lapangan dan Pemeliharaan Sensor Tekanan</li>
  <li>Bab 19: Metodologi Pemilihan Sensor dan Studi Kasus Aplikasi Terpadu</li>
</ol>

<details>
<summary><h2>Bab 1: Fondasi Fisika dan Satuan Pengukuran Tekanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan definisi fisik tekanan hidrostatis dan dinamis, hierarki satuan SI beserta faktor konversi terverifikasi, serta peta struktur buku sebelum memasuki jenis referensi tekanan pada Bab 2.</p>
  <details>
  <summary><h3>A. Definisi Tekanan sebagai Gaya Normal per Satuan Luas</h3></summary>
  <p><strong>Catatan:</strong> Hubungan besaran skalar tekanan terhadap vektor gaya normal pada permukaan fluida maupun padatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konsep gaya normal, tegangan dalam benda padat, dan tekanan fluida dalam satuan SI pascal (Pa).</p>
  <h4>Poin bahasan</h4><p>Definisi formal P = F_n / A; sifat isotropis tekanan dalam fluida diam (Hukum Pascal); perbedaan tekanan fluida (skalar) dengan tensor tegangan pada diafragma padat; relevansi luas efektif membran sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan (P) adalah gaya normal (F_n) yang bekerja tegak lurus per satuan luas permukaan (A). Satuan SI resminya adalah pascal (Pa), dengan 1 Pa = 1 N/m².</p>
  <h4>Rumus &amp; prosedur</h4><p>P = F_n / A. Untuk permukaan bergradien, gaya total diperoleh melalui integral F = ∫ P dA.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya normal 500 N yang tersebar merata pada permukaan piston seluas 0,005 m² menghasilkan tekanan 100.000 Pa = 100 kPa = 1 bar. Latihan: hitung gaya yang mendorong tutup bejana berdiameter 100 mm pada tekanan gauge 2 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi tegangan geser fluida kental (dibahas pada mekanika fluida lanjutan) atau tekanan mikroskopik skala statistik molekuler.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi konversi satuan pada Bab 1B dan analisis defleksi diafragma pada Bab 4. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan satuan gaya (newton atau kilogram-gaya) dengan satuan tekanan tanpa membagi dengan luas penampang efektif.</p>
  </details>
  <details>
  <summary><h3>B. Konversi Satuan Tekanan SI, Bar, PSI, mmH2O, dan mmHg</h3></summary>
  <p><strong>Catatan:</strong> Standardisasi konversi satuan antar-industri tanpa kehilangan presisi signifikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi nilai tekanan secara akurat antara Pa, kPa, MPa, bar, atm, psi, mH2O, dan mmHg menggunakan konstanta baku.</p>
  <h4>Poin bahasan</h4><p>Faktor konversi eksak untuk 1 bar = 100.000 Pa; 1 atm = 101.325 Pa = 14,696 psi; 1 psi = 6.894,76 Pa; 1 mmH2O (pada 4 °C) = 9,80665 Pa; 1 mmHg = 133,322 Pa; aturan pembulatan sesuai resolusi instrumen.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor konversi tekanan adalah rasio tetap terhadap pascal (Pa) pada kondisi referensi gravitasi standar g_0 = 9,80665 m/s² dan densitas fluida uji yang ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_target = P_asal × faktor_konversi_ke_Pa / faktor_target_ke_Pa. Contoh: P_bar = P_psi × 6.894,76 / 100.000.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekanan sistem pneumatik sebesar 100 psi setara dengan 689,476 kPa atau 6,895 bar; tekanan atmosfer standar 101.325 Pa setara dengan 760 mmHg. Latihan: konversikan 2,5 bar ke dalam psi, kPa, dan mH2O.</p>
  <h4>Batas Cakupan</h4><p>Kolom air (mmH2O) dan kolom raksa (mmHg) bergantung pada temperatur densitas fluida; variasi densitas di luar suhu acuan 4 °C/0 °C tidak dibahas rinci di sini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk menafsirkan spesifikasi lembar data pabrikan global pada Bab 11 dan perhitungan koreksi kolom cairan pada Bab 16B. Sumber: (JCGM 200:2012; ASME B40.100-2022).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan 1 bar dengan 1 atm atau 1 kgf/cm² secara mutlak tanpa menyadari selisih sekitar 1,3–2% pada kalibrasi presisi.</p>
  </details>
  <details>
  <summary><h3>C. Tekanan Hidrostatis, Densitas Fluida, dan Pengaruh Ketinggian</h3></summary>
  <p><strong>Catatan:</strong> Persamaan dasar kolom fluida sebagai sumber tekanan sekaligus sumber error pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tekanan hidrostatis dari densitas fluida, percepatan gravitasi, dan kedalaman vertikal kolom cairan.</p>
  <h4>Poin bahasan</h4><p>Persamaan hidrostatis P = ρ·g·h; kemandirian tekanan hidrostatis dari bentuk geometri tangki (paradoks hidrostatis); perbedaan densitas air (1.000 kg/m³) terhadap minyak industri (850 kg/m³); aplikasi pada pengukuran level tangki terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan hidrostatis (P_h) adalah tekanan yang dihasilkan oleh berat kolom fluida diam setinggi (h) di atas titik pengukuran dengan massa jenis (ρ).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_h = ρ × g × h, dengan g = 9,80665 m/s², ρ dalam kg/m³, h dalam m, menghasilkan P_h dalam Pa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kedalaman air 1,0 m, P_h = 9,807 kPa; pada 2,5 m, P_h = 24,517 kPa; pada 5,0 m, P_h = 49,033 kPa. Untuk minyak dengan ρ = 850 kg/m³ setinggi 4,0 m, P_h = 33,343 kPa. Latihan: tentukan tekanan hidrostatis pada dasar tangki air 3,2 m.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan fluida inkompresibel dan memiliki densitas seragam sepanjang kedalaman kolom.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi analisis koreksi elevation head saat transmitter dipasang di bawah atau di atas titik tap pada Bab 16B. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan panjang jalur pipa miring sebagai nilai h alih-alih tinggi vertikal tegak lurus antara permukaan fluida dan membran sensor.</p>
  </details>
  <details>
  <summary><h3>D. Tekanan Statis, Dinamis, dan Total dalam Aliran Fluida</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan komponen energi tekanan dan energi kinetik sepanjang garis arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tekanan statis, tekanan dinamis, dan tekanan stagnasi (total) menggunakan prinsip Bernoulli sederhana.</p>
  <h4>Poin bahasan</h4><p>Posisi lubang tap tegak lurus arah aliran untuk membaca tekanan statis; tekanan dinamis 0,5·ρ·v²; pembacaan tabung Pitot terhadap tekanan total; dampak kecepatan aliran tinggi terhadap kesalahan baca sensor yang salah orientasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan total (P_total) adalah jumlah tekanan statis (P_statis) yang bekerja pada dinding pipa dan tekanan dinamis (P_dinamis = 1/2·ρ·v²) akibat energi kinetik aliran fluida.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_total = P_statis + 1/2 × ρ × v² (untuk aliran tunak, tak mampat, dan rugi gesek diabaikan).</p>
  <h4>Contoh &amp; latihan</h4><p>Air (ρ = 1.000 kg/m³) yang mengalir pada v = 4 m/s menghasilkan tekanan dinamis 0,5 × 1.000 × 16 = 8 kPa. Bila lubang tap menghadap langsung ke arah datang aliran, bacaan akan meleset naik sebesar 8 kPa. Latihan: hitung tekanan dinamis aliran udara pada v = 25 m/s dengan ρ = 1,2 kg/m³.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aliran kompresibel supersonik (angka Mach &gt; 0,3) atau rancangan lengkap orifice plate/Venturi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dasar tekanan ke tata letak lubang tap proses pada Bab 16A serta gangguan pulsasi fluida pada Bab 14. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memasang tap tekanan statis tepat di belakang belokan siku atau katup sehingga turbulensi lokal mendistorsi nilai tekanan.</p>
  </details>
  <details>
  <summary><h3>E. Peta Arsitektur Sensor Tekanan dan Ruang Lingkup Buku</h3></summary>
  <p><strong>Catatan:</strong> Navigasi terpadu lintas prinsip transduksi mekanik, piezoresistif, strain gauge, kapasitif, dan piezoelektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan antara blok transduksi mekanik-elektrik, pengondisian sinyal, kalibrasi, dan pemilihan aplikasi di seluruh buku.</p>
  <h4>Poin bahasan</h4><p>Rantai transduksi tekanan (fluida -&gt; elemen elastis -&gt; transduser elektrik -&gt; pengondisi sinyal -&gt; keluaran standar); perbandingan sekilas posisi piezoresistif MEMS, strain gauge bondable, kapasitif, dan piezoelektrik; pemisahan ruang lingkup terhadap Buku 37 (pengantar umum) dan Buku 38 (sensor suhu).</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor tekanan adalah perangkat yang mengubah besaran gaya fluida per satuan luas menjadi sinyal listrik analog atau digital yang terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta alur buku: Bab 1-2 (fisika &amp; referensi) -&gt; Bab 3-4 (elemen mekanik) -&gt; Bab 5-10 (teknologi transduser) -&gt; Bab 11-15 (elektronika, keamanan &amp; error) -&gt; Bab 16-19 (instalasi, GUM, diagnostik &amp; studi kasus).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresor industri, sensor diafragma silikon piezoresistif memantau tekanan keluar 8 bar dengan keluaran 4-20 mA, sedangkan sensor piezoelektrik dipasang pada jalur katup hanya untuk menangkap lonjakan transien milidetik. Latihan: susun diagram blok untuk sistem pemantau tekanan hidrolik 200 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian sensor suhu kompensasi internal secara mendalam (rujuk Buku 38) atau teori kontrol PID tekanan.</p>
  <h4>Keterkaitan</h4><p>Membuka seluruh rangkaian pembahasan teknis Buku 39 dimulai dari referensi tekanan pada Bab 2. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memilih teknologi transduser semata berdasarkan harga terendah tanpa mencocokkan rentang tekanan, media korosif, dan dinamika sinyal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Jenis Referensi Tekanan: Absolut, Gauge, Diferensial, dan Terkompensasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan titik nol referensi yang menentukan arti setiap pembacaan tekanan beserta risiko kesalahan akibat perubahan tekanan barometrik lokal.</p>
  <details>
  <summary><h3>A. Tekanan Absolut dan Referensi Vakum Sempurna</h3></summary>
  <p><strong>Catatan:</strong> Konstruksi ruang tertutup hampa sebagai acuan mutlak yang bebas fluktuasi cuaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur sensor tekanan absolut serta kondisi proses yang mewajibkan referensi vakum sempurna.</p>
  <h4>Poin bahasan</h4><p>Ruang referensi tertutup bertekanan mendekati 0 Pa absolut; satuan bara/psia/kPa abs; kebebasan dari perubahan ketinggian lokasi dan cuaca atmosfer; aplikasi pada distilasi vakum, altimeter barometrik, dan meteorologi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan absolut (P_abs) adalah tekanan yang diukur relatif terhadap ruang hampa sempurna (nol mutlak).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_abs = P_gauge + P_atm.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika barometer setempat menunjukkan P_atm = 101,3 kPa dan pengukur tangki membaca P_gauge = 150 kPa, maka tekanan absolut di dalam tangki adalah 251,3 kPa abs. Latihan: tentukan tekanan absolut ketika sensor gauge membaca -30 kPa pada lokasi bertekanan atmosfer 98 kPa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknologi pompa vakum tinggi atau kalibrasi vakum ultra-tinggi (dibahas ringkas pada pengantar Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung bagi definisi tekanan gauge pada Bab 2B dan sensor vakum pada Bab 10. Sumber: (Fraden, 2016; ASME B40.100-2022).</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor absolut untuk memantau tangki terbuka tanpa menyadari bahwa bacaan akan ikut bergeser saat tekanan udara turun akibat cuaca.</p>
  </details>
  <details>
  <summary><h3>B. Tekanan Gauge (Relatif) dan Lubang Ventilasi Atmosfer</h3></summary>
  <p><strong>Catatan:</strong> Ketergantungan sensor gauge terhadap patokan udara sekitar dan risiko kondensasi di port referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan mekanisme ventilasi belakang membran pada sensor gauge serta langkah perlindungan terhadap masuknya uap air.</p>
  <h4>Poin bahasan</h4><p>Lubang vent yang menghubungkan sisi belakang diafragma ke udara ambien; satuan barg/psig; bahaya tersumbatnya lubang vent oleh es, debu, atau air kondensasi; penggunaan tabung vent dengan filter hidrofobik/desikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan gauge (P_gauge) adalah selisih antara tekanan proses dan tekanan atmosfer lokal yang masuk melalui port ventilasi sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_gauge = P_proses - P_atm_lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Ban kendaraan yang terbaca 32 psig berada pada tekanan sekitar 46,7 psia di permukaan laut. Jika saluran vent tersumbat pada saat suhu ruang naik, udara terperangkap memuai dan menggeser titik nol sensor. Latihan: jelaskan efek penyumbatan lubang vent pada sensor level tangki air selam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peringkat perlindungan ledakan flameproof untuk jalur vent di area berbahaya.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan varian sealed gauge pada Bab 2C dan masalah kelembapan lapangan pada Bab 18. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menutup atau mengecat lubang vent kecil pada bodi transmitter gauge sehingga sensor berubah menjadi sensor absolut tak terkalibrasi.</p>
  </details>
  <details>
  <summary><h3>C. Tekanan Sealed Gauge untuk Aplikasi Tekanan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Kompromi desain saat lingkungan korosif atau basah menghalangi ventilasi terbuka ke atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan sensor sealed gauge dipilih dibandingkan gauge berventilasi maupun absolut.</p>
  <h4>Poin bahasan</h4><p>Ruang referensi disegel permanen pada tekanan sekitar 1 atm (101,3 kPa); perlindungan total terhadap masuknya air/debu/kimia pada sisi belakang; besarnya error barometrik relatif pada tekanan rendah vs tekanan tinggi (&gt;10 bar).</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan sealed gauge adalah pengukuran terhadap rongga referensi yang ditutup rapat pada tekanan atmosfer nominal standar pabrik (umumnya ~101,3 kPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat relatif akibat pergeseran atmosfer ΔP_atm sebesar ±3 kPa adalah e_rel = (ΔP_atm / FS) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rentang ukur 0-400 bar, variasi atmosfer ±3 kPa (0,03 bar) hanya menyumbang 0,0075% FS (dapat diabaikan). Sebaliknya, pada rentang 0-1 bar, variasi yang sama memicu galat 3% FS. Latihan: hitung galat relatif ΔP_atm = 2 kPa pada sensor sealed gauge rentang 0-5 bar dan 0-200 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk pengukuran level tangki terbuka dangkal atau kalibrasi vakum presisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan perbandingan absolut (Bab 2A) dan gauge (Bab 2B) sebelum masuk ke diferensial (Bab 2D). Sumber: (Fraden, 2016; IEC 61298-1:2026).</p>
  <h4>Kesalahan umum</h4><p>Memilih sealed gauge pada sensor tekanan rendah (0-2 bar) di dataran tinggi sehingga titik nol bergeser puluhan persen.</p>
  </details>
  <details>
  <summary><h3>D. Tekanan Diferensial (DP) dan Batas Tekanan Statis Garis</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran selisih kecil di atas tekanan jalur bersama (common-mode line pressure) yang tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan rentang ukur diferensial (ΔP) dari rating tekanan statis maksimum (static line pressure) dan risiko efek line pressure.</p>
  <h4>Poin bahasan</h4><p>Dua port masukan High (H) dan Low (L); satuan ΔP; aplikasi pemantau filter tersumbat, laju aliran orifice, dan level tangki bertekanan; bahaya menerapkan tekanan statis tinggi hanya pada satu sisi tanpa manifold penyeimbang (equalizing valve).</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan diferensial (ΔP) adalah selisih tekanan antara dua titik terpisah pada proses: ΔP = P_H - P_L, sedangkan tekanan statis jalur adalah tekanan rata-rata yang menekan kedua sisi membran secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔP = P_H - P_L; batas aman menuntut P_H &lt;= P_static_max dan P_L &lt;= P_static_max serta |P_H - P_L| &lt;= P_overrange_satu_sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter DP memantau beda tekan 0-50 kPa melintasi filter oli pada saluran bertekanan statis 20 bar (2.000 kPa). Jika katup sisi L ditutup mendadak saat start-up tanpa manifold 3-valve, selaput sensor dapat rusak. Latihan: sebutkan fungsi tiga katup pada manifold standar 3-valve.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan koefisien buang orifice ISO 5167 secara penuh.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan perlindungan overrange pada Bab 13 dan konfigurasi koreksi elevation head pada Bab 16B. Sumber: (Doebelin, 2003; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sensor DP rentang 0-100 kPa hanya tahan tekanan statis 100 kPa atau sebaliknya memasang sensor tanpa rating statis memadai.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Perubahan Tekanan Barometrik dan Ketinggian Lokasi</h3></summary>
  <p><strong>Catatan:</strong> Koreksi titik nol untuk peralatan yang dikalibrasi di permukaan laut tetapi dioperasikan di pegunungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan penurunan tekanan atmosfer berdasarkan elevasi dan menilai pengaruhnya terhadap kalibrasi sensor absolut dan sealed gauge.</p>
  <h4>Poin bahasan</h4><p>Gradien penurunan tekanan atmosfer sekitar 12 Pa/m (1,2 kPa per 100 m) pada lapisan bawah troposfer; kompensasi barometrik pada kalibrator otomatis; prosedur re-zeroing di lokasi pemasangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan barometrik lokal adalah tekanan aktual kolom udara atmosfer di atas titik instalasi yang berubah mengikuti elevasi geografis dan kondisi cuaca.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan linear ketinggian rendah: P_atm(z) ≈ 101,325 - 0,012 × z (P_atm dalam kPa, z dalam meter dpl).</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun pompa pada elevasi 1.000 m dpl memiliki tekanan atmosfer sekitar 89,3 kPa (selisih ~12 kPa terhadap permukaan laut). Sensor absolut akan membaca 89,3 kPa saat terpapar udara terbuka, bukan 101,3 kPa. Latihan: hitung perkiraan tekanan atmosfer di kota berketinggian 750 m dpl.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan linear hanya cukup akurat di bawah elevasi 1.500 m dan mengabaikan variasi suhu udara harian yang ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan langsung terpakai dalam prosedur kalibrasi lapangan pada Bab 17. Sumber: (Fraden, 2016; JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembacaan sensor absolut 90 kPa di daerah pegunungan sebagai tanda kerusakan sensor padahal nilai atmosfer lokal memang turun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Standar Pengukur Tekanan Mekanik dan Elemen Elastis</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau standar pengukur mekanik ASME B40.100-2022 dan EN 837-1:1996 sebagai referensi penting sebelum beralih ke elemen sensor elektronik.</p>
  <details>
  <summary><h3>A. Tabung Bourdon: Bentuk C, Spiral, dan Heliks</h3></summary>
  <p><strong>Catatan:</strong> Prinsip perubahan kelengkungan tabung logam berpenampang pipih saat diberi tekanan dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan geometri tabung Bourdon tipe C, spiral, dan heliks terhadap rentang tekanan dan besarnya perpindahan ujung mekanik.</p>
  <h4>Poin bahasan</h4><p>Tabung berpenampang elips/pipih melengkung yang cenderung melurus saat bertekanan; bentuk C (umumnya hingga ~40-60 bar); bentuk spiral dan heliks untuk tekanan sangat tinggi dan gerak ujung lebih besar tanpa mekanisme roda gigi rumit.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabung Bourdon adalah elemen pengindra elastis berbentuk tabung logam berpenampang non-lingkaran yang ujung bebasnya mengalami defleksi mekanik proporsional terhadap tekanan dalam.</p>
  <h4>Rumus &amp; prosedur</h4><p>θ_defleksi = K_bourdon × (P_dalam - P_luar), dengan K_bourdon bergantung pada modulus elastisitas E, ketebalan dinding, dan geometri penampang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengukur tekanan uap standar tipe C, tekanan 10 bar mendorong ujung tabung bergerak beberapa milimeter, lalu diperbesar oleh sektor roda gigi menjadi rotasi jarum 270°. Latihan: pilih geometri tabung Bourdon yang sesuai untuk sistem hidrolik 600 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan elemen hingga (FEA) non-linear penuh dari penampang tabung pipih.</p>
  <h4>Keterkaitan</h4><p>Menyediakan konteks pembanding mekanik terhadap sensor diafragma elektronik pada Bab 4. Sumber: (ASME B40.100-2022; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan gas atau cairan yang mengkristal ke dalam tabung Bourdon tanpa segel diafragma sehingga ruang buntu tersumbat permanen.</p>
  </details>
  <details>
  <summary><h3>B. Elemen Kapsul dan Bellows untuk Tekanan Rendah</h3></summary>
  <p><strong>Catatan:</strong> Sensitivitas gerak aksial besar pada rentang milibar hingga beberapa bar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konstruksi kapsul ganda dan bellows logam serta menentukan batas penggunaannya pada pengukuran tekanan rendah.</p>
  <h4>Poin bahasan</h4><p>Kapsul dari dua diafragma bergelombang yang dilas di tepi; penumpukan beberapa kapsul untuk meningkatkan langkah (stroke); bellows lipatan banyak untuk pengukur tekanan rendah dan sakelar tekanan mekanik.</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen kapsul dan bellows adalah struktur membran logam bergelombang tipis yang berekspansi secara aksial ketika menerima perbedaan tekanan kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δx = P × A_eff / k_ekivalen, di mana k_ekivalen adalah kekakuan aksial gabungan pegas logam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengukur tekanan gas bakar berentang 0-60 mbar, elemen kapsul perunggu fosfor memberikan langkah aksial cukup besar tanpa memerlukan tekanan tinggi. Latihan: sebutkan dua keuntungan dan dua kelemahan bellows dibandingkan diafragma rata.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk lonjakan tekanan tinggi atau media bergetar hebat karena kelelahan lipatan tipis.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembahasan sifat kelenturan pelat datar pada Bab 4 dan pengukur vakum pada Bab 10. Sumber: (EN 837-1:1996; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memasang elemen kapsul pada jalur uap air atau cairan kotor yang mudah menumpuk di lipatan gelombang.</p>
  </details>
  <details>
  <summary><h3>C. Kelas Akurasi ASME B40.100-2022 (Grade 4A hingga D)</h3></summary>
  <p><strong>Catatan:</strong> Interpretasi toleransi persen rentang penuh pada standar Amerika Utara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kelas akurasi ASME B40.100 (Grade 4A, 3A, 2A, 1A, A, B, C, D) menjadi batas kesalahan maksimum yang diizinkan dalam satuan tekanan.</p>
  <h4>Poin bahasan</h4><p>Grade 4A (±0,1% FS) dan 3A (±0,25% FS) untuk pengukur uji/kalibrasi; Grade 2A (±0,5% FS); Grade A (±1% di rentang tengah); Grade B (±2% di tengah, ±3% di tepi); penentuan zona operasional ideal di 25%-75% rentang.</p>
  <h4>Definisi &amp; notasi</h4><p>Grade akurasi ASME B40.100 menyatakan batas kesalahan indikasi maksimum sebagai persentase dari span penuh pengukur tekanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Error_maks = ±(Persen_Grade / 100) × Span_Penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukur tekanan Grade 2A (±0,5% FS) berentang 0-20 bar memiliki toleransi maksimum ±0,10 bar. Pada pengukur Grade B berentang sama, toleransi di sepertiga tengah adalah ±0,40 bar. Latihan: tentukan batas error Grade 3A pada rentang 0-100 psi.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pengukur tekanan analog mekanik elemen elastis, bukan transmitter elektronik.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung saat membandingkan standar Eropa EN 837-1 pada Bab 3D dan kalibrasi pada Bab 17. Sumber: (ASME B40.100-2022).</p>
  <h4>Kesalahan umum</h4><p>Membaca akurasi ±1% FS sebagai ±1% dari nilai bacaan aktual pada tekanan rendah (di 10% FS, error relatif bisa mencapai 10%).</p>
  </details>
  <details>
  <summary><h3>D. Standar Eropa EN 837-1:1996 dan Kelas Akurasi (0,1 hingga 4)</h3></summary>
  <p><strong>Catatan:</strong> Pencocokan kelas EN 837-1 terhadap ukuran dial nominal dan syarat keselamatan blow-out.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur kelas akurasi EN 837-1 serta fitur casing pengaman (solid front/blow-out back) untuk perlindungan operator.</p>
  <h4>Poin bahasan</h4><p>Kelas 0,1; 0,25; 0,6; 1,0; 1,6; 2,5; dan 4,0 (persen span penuh); hubungan ukuran nominal dial (63 mm, 100 mm, 160 mm) dengan resolusi pembacaan; perbedaan casing standar (S1), safety pattern dengan blow-out back (S2), dan solid front (S3).</p>
  <h4>Definisi &amp; notasi</h4><p>EN 837-1:1996 adalah standar Eropa untuk pengukur tekanan tabung Bourdon yang mencakup dimensi, akurasi, dan persyaratan keselamatan casing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Resolusi baca ideal &lt;= batas toleransi kelas. Error_maks = ±(Kelas_EN / 100) × Span.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukur tekanan EN 837-1 kelas 1,0 dengan rentang 0-16 bar memiliki toleransi ±0,16 bar di seluruh skala; untuk layanan gas bertekanan tinggi (&gt;25 bar), disarankan tipe casing solid front (S3). Latihan: bandingkan kelas 1,6 EN 837-1 dengan Grade A/B ASME B40.100.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci standar pengukur diafragma EN 837-3 atau persyaratan transmitter pintar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi ASME B40.100 (Bab 3C) dan menjadi panduan keselamatan visual lapangan pada Bab 13. Sumber: (EN 837-1:1996).</p>
  <h4>Kesalahan umum</h4><p>Memasang pengukur tekanan tanpa casing S3 (solid front) pada tabung gas oksigen atau nitrogen bertekanan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Cairan Pengisi (Glycerin dan Silicone) untuk Peredaman Getaran</h3></summary>
  <p><strong>Catatan:</strong> Memperpanjang umur mekanisme roda gigi di lingkungan pompa dan kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan casing pengukur tekanan wajib diisi cairan peredam serta memilih gliserin versus oli silikon.</p>
  <h4>Poin bahasan</h4><p>Fungsi redaman getaran jarum dan pelumasan mekanisme; batas suhu kerja gliserin (umumnya -20 hingga +60 °C) vs silikon (-40 hingga +100 °C); larangan keras memakai cairan organik/gliserin pada layanan oksigen (risiko ledakan); ventilasi karet kecil untuk menyamakan tekanan akibat ekspansi cairan.</p>
  <h4>Definisi &amp; notasi</h4><p>Cairan pengisi casing (case fill) adalah fluida viskos inert yang meredam osilasi mekanis jarum dan mencegah kondensasi internal pada pengukur tekanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan cairan: oksigen/oksidator -&gt; WAJIB kering (oil-free); suhu ruang normal bergetar -&gt; gliserin; suhu ekstrem rendah/tinggi -&gt; silikon.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada saluran keluar pompa torak bergetar hebat, pengukur kering kehilangan keakuratan dalam hitungan minggu akibat keausan sektor roda gigi, sedangkan pengukur terisi gliserin tetap stabil selama bertahun-tahun. Latihan: tentukan pilihan pengisi casing untuk kompresor oksigen medis.</p>
  <h4>Batas Cakupan</h4><p>Cairan pengisi hanya melindungi mekanisme casing; peredaman pulsasi hidrolik cepat memerlukan snubber di jalur proses (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan keamanan media proses dan pencegahan efek temperatur pada Bab 15. Sumber: (ASME B40.100-2022; EN 837-1:1996).</p>
  <h4>Kesalahan umum</h4><p>Mengisi ulang atau menggunakan gauge berisi gliserin pada layanan oksigen murni bertekanan tinggi.</p>
  </details>
  <details>
  <summary><h3>F. Batas Operasional Pengukur Mekanik dan Transisi ke Sensor Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Mengenali batas pembacaan analog sebelum beralih ke elemen silikon dan kapasitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keterbatasan pengukur mekanik dalam hal otomasi, pencatatan data, dan akurasi jangka panjang.</p>
  <h4>Poin bahasan</h4><p>Tidak ada keluaran elektrik untuk PLC/SCADA; keausan roda gigi akibat pulsasi; kesalahan paralaks operator saat membaca jarum; keunggulan tetap pengukur mekanik (tidak butuh catu daya, verifikasi visual lokal saat listrik padam).</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi mekanik-ke-elektronik adalah titik keputusan rekayasa ketika kebutuhan otomasi, laju pencuplikan cepat, atau ketidakpastian rendah melampaui kapabilitas pengukur tabung Bourdon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist transisi: jika butuh sinyal 4-20 mA, respons &lt;50 ms, atau akurasi &lt;=0,25% FS secara kontinu, gunakan transmitter elektronik dengan gauge lokal sebagai cadangan visual.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit hidrolik tetap memasang gauge analog EN 837-1 untuk inspeksi aman saat daya mati, berdampingan dengan transmitter piezoresistif untuk kontrol otomatis PLC. Latihan: usulkan kombinasi instrumen lokal dan elektronik pada header udara tekan pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem akuisisi data terdistribusi (SCADA).</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan pengukur mekanik dan membuka analisis kuantitatif diafragma sensor pada Bab 4. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menghapus seluruh gauge analog lokal saat memperbarui sistem ke transmitter elektronik sehingga teknisi tidak memiliki indikasi independen saat loop daya mati.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Mekanika Pelat dan Diafragma Lingkaran Terjepit</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan teori lentur pelat tipis terjepit (clamped circular diaphragm) untuk menghubungkan tekanan proses ke defleksi dan distribusi regangan mekanik.</p>
  <details>
  <summary><h3>A. Kekakuan Lentur Pelat dan Asumsi Teori Kirchoff-Love</h3></summary>
  <p><strong>Catatan:</strong> Syarat validitas teori defleksi kecil pada diafragma sensor tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kekakuan lentur (D) pelat lingkaran isotropis dari modulus Young, rasio Poisson, dan ketebalan pelat.</p>
  <h4>Poin bahasan</h4><p>Parameter material E (baja tahan karat ~200 GPa, silikon ~130-169 GPa tergantung orientasi kristal) dan rasio Poisson ν (~0,3 untuk logam); pengaruh pangkat tiga ketebalan h³ terhadap kekakuan pelat; batas asumsi defleksi kecil (w_max &lt; 0,2-0,3 h).</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan lentur pelat (D) adalah parameter resistansi diafragma tipis terhadap momen lentur akibat tekanan merata.</p>
  <h4>Rumus &amp; prosedur</h4><p>D = E × h³ / [12 × (1 - ν²)], dengan E dalam Pa, h dalam m, dan D dalam N·m.</p>
  <h4>Contoh &amp; latihan</h4><p>Diafragma baja tahan karat (E = 200 GPa, ν = 0,3) berketebalan h = 0,8 mm memiliki D = (200×10⁹ × 0,0008³) / [12 × (1 - 0,09)] = 9,377 N·m. Latihan: hitung kenaikan kekakuan D jika ketebalan h dinaikkan menjadi 1,0 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pelat tipis isotropis seragam; membran bergelombang (corrugated) memerlukan faktor koreksi khusus.</p>
  <h4>Keterkaitan</h4><p>Menjadi konstanta utama dalam perhitungan defleksi maksimum (Bab 4B) dan tegangan tepi (Bab 4C). Sumber: (Bentley, 2005; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan ketebalan h dalam milimeter ke rumus SI sehingga nilai D meleset sebesar faktor 10⁹.</p>
  </details>
  <details>
  <summary><h3>B. Defleksi Maksimum di Pusat Diafragma Terjepit</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan antara sensitivitas tinggi dan linearitas perpindahan pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung defleksi pusat (w_max) diafragma terjepit dan memverifikasi kondisi linearitas defleksi kecil.</p>
  <h4>Poin bahasan</h4><p>Hubungan sebanding antara defleksi dan P·R⁴/D; dampak dramatis radius R⁴ terhadap sensitivitas; aturan batas linearitas (w_max sebaiknya di bawah 25-30% dari ketebalan h agar efek peregangan membran tidak mendominasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Defleksi maksimum (w_max) adalah simpangan lentur terbesar yang terjadi tepat di titik tengah (r = 0) diafragma lingkaran terjepit tepi.</p>
  <h4>Rumus &amp; prosedur</h4><p>w_max = P × R⁴ / (64 × D) = [3 × P × R⁴ × (1 - ν²)] / (16 × E × h³).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk diafragma baja R = 15 mm, h = 0,8 mm, D = 9,377 N·m pada P = 1 bar (100 kPa): w_max = (100.000 × 0,015⁴) / (64 × 9,377) = 8,44 µm, atau 1,05% dari ketebalan h (sangat linear). Latihan: hitung w_max jika tekanan ditingkatkan menjadi 10 bar.</p>
  <h4>Batas Cakupan</h4><p>Jika w_max melebihi ~0,3 h, teori linear gagal karena kekakuan tarik membran menyebabkan kurva respons menjadi non-linear (stiffening).</p>
  <h4>Keterkaitan</h4><p>Langsung menentukan celah awal yang dibutuhkan sensor kapasitif pada Bab 8. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Merancang diafragma terlalu tipis demi sinyal besar hingga w_max mendekati h dan merusak linearitas sensor.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi Regangan Radial dan Tangensial untuk Pemasangan Sensor</h3></summary>
  <p><strong>Catatan:</strong> Menentukan zona tarik (tensile) di pusat dan zona tekan (compressive) di tepi jepit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi letak tegangan radial maksimum pada diafragma untuk memposisikan elemen strain gauge atau resistor silikon secara optimal.</p>
  <h4>Poin bahasan</h4><p>Tegangan radial terbesar muncul tepat di tepi terjepit (berlawanan tanda dengan pusat); tegangan radial dan tangensial bernilai sama di titik pusat; titik nol tegangan radial (r ≈ 0,63 R untuk ν = 0,3) yang harus dihindari saat menempelkan gauge.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan radial (σ_r) adalah tegangan sepanjang jari-jari diafragma; nilainya positif/negatif berlawanan antara tepi jepit dan pusat pelat sehingga ideal untuk konfigurasi full Wheatstone bridge.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tepi (r = R): σ_r,edge = (3 × P × R²) / (4 × h²). Pada pusat (r = 0): σ_r,ctr = σ_t,ctr = [3 × P × R² × (1 + ν)] / (8 × h²).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus R = 15 mm, h = 0,8 mm, ν = 0,3, P = 1 bar: σ_r,edge = 26,37 MPa (tekan/tarik berlawanan sisi), sedangkan σ_r,ctr = 17,14 MPa. Latihan: hitung perbandingan σ_r,edge / σ_r,ctr untuk ν = 0,3.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan jepitan tepi kaku sempurna (zero slope dan zero displacement pada r = R).</p>
  <h4>Keterkaitan</h4><p>Menentukan pola penempatan empat elemen pada jembatan penuh strain gauge (Bab 6) dan implan piezoresistif MEMS (Bab 7). Sumber: (Bentley, 2005; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan gauge terlalu dekat ke titik nol regangan (sekitar 0,63 R) sehingga sinyal keluaran jembatan menjadi sangat lemah.</p>
  </details>
  <details>
  <summary><h3>D. Faktor Keamanan Luluh (Yield) dan Pemilihan Material Diafragma</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan antara elastisitas mekanik, batas lelah siklus, dan ketahanan korosi media.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sifat baja tahan karat 316L, 17-4PH, Hastelloy C-276, dan silikon kristal tunggal terhadap batas tegangan aman.</p>
  <h4>Poin bahasan</h4><p>Batas luluh (yield strength) dan ketahanan lelah siklus (fatigue life); sifat tahan korosi media kimia (chlorides/acids); keunggulan elastisitas hampir sempurna dari silikon kristal tunggal (tidak ada histerisis plastis hingga patah rapuh); perhitungan faktor keamanan desain.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan luluh (SF_y) adalah rasio antara kekuatan luluh material diafragma (σ_y) dan tegangan maksimum yang bekerja pada tekanan desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>SF_y = σ_y / σ_maks_tepi. Untuk operasi jangka panjang berulang, umumnya dipilih SF_y &gt;= 2 hingga 4 terhadap batas luluh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada diafragma baja 17-4PH (σ_y ≈ 1.000 MPa) dengan tegangan tepi 26,37 MPa per bar, operasi pada 10 bar menimbulkan σ = 263,7 MPa sehingga SF_y ≈ 3,79. Latihan: tentukan apakah baja 316L (σ_y ≈ 205 MPa) aman untuk kasus tekanan 10 bar tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korosi retak tegang (stress corrosion cracking) secara mendalam untuk setiap paduan kimia khusus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas mekanik Bab 4C menuju definisi proof pressure dan burst pressure pada Bab 13. Sumber: (Doebelin, 2003; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memilih baja 316L lunak untuk diafragma beban siklus tinggi dengan asumsi sama kuatnya dengan baja presipitasi 17-4PH.</p>
  </details>
  <details>
  <summary><h3>E. Diafragma Bergelombang (Corrugated) dan Isolasi Fluida</h3></summary>
  <p><strong>Catatan:</strong> Teknik memperluas rentang gerak linear dan melindungi sel silikon dari media korosif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan penggunaan gelombang konsentris pada diafragma metal serta pemakaian fluida pengisi oli silikon.</p>
  <h4>Poin bahasan</h4><p>Penambahan gelombang (corrugations) untuk meningkatkan linearitas defleksi besar; isolasi membran baja tahan karat 316L yang menyalurkan tekanan ke chip silikon MEMS melalui cairan pengisi inkompresibel (silicone oil); kompensasi volume minyak terhadap pemuaian termal.</p>
  <h4>Definisi &amp; notasi</h4><p>Diafragma isolasi bergelombang adalah selaput pelindung tipis yang memisahkan media proses korosif dari chip pengindra elektronik menggunakan transmisi tekanan fluida pengisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip Pascal tertutup: P_chip = P_proses - ΔP_kekakuan_seal - ΔP_termal_minyak.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter proses makanan atau kimia menggunakan diafragma isolasi 316L bergelombang yang sangat lentur agar hampir seluruh tekanan langsung diteruskan ke die silikon di dalam ruang minyak tertutup. Latihan: sebutkan dampak gelembung udara mikro yang terperangkap di dalam ruang minyak pengisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengisian vakum oli silikon pada fasilitas manufaktur semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju kemasan sensor MEMS pada Bab 7 dan segel diafragma eksternal pada Bab 16C. Sumber: (Fraden, 2016; IEC 61298-1:2026).</p>
  <h4>Kesalahan umum</h4><p>Menusuk atau menggores membran isolasi bergelombang tipis saat membersihkan endapan dengan benda logam tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sensor Strain Gauge Bondable dan Efek Piezoresistif Logam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan fisika perubahan resistansi kawat atau foil logam di bawah regangan serta tata cara penempelan pada diafragma elastis.</p>
  <details>
  <summary><h3>A. Faktor Gauge (GF) Logam: Komponen Geometri dan Piezoresistif</h3></summary>
  <p><strong>Catatan:</strong> Mengapa faktor gauge foil logam standar bernilai mendekati 2,0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan faktor gauge (GF) dari turunan resistansi konduktor R = ρ·L/A.</p>
  <h4>Poin bahasan</h4><p>Efek perubahan panjang (+1), efek penyempitan penampang akibat rasio Poisson (+2ν), dan kontribusi piezoresistif intrinsik logam (dρ/ρ)/ε; alasan nilai GF ≈ 2,0 pada Constantan dan Karma; perbandingan drastis terhadap semikonduktor (GF ~100-170 pada Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor gauge (GF) adalah perbandingan perubahan resistansi relatif (ΔR/R) terhadap regangan mekanis aksial (ε = ΔL/L).</p>
  <h4>Rumus &amp; prosedur</h4><p>GF = (ΔR / R) / ε = 1 + 2ν + [(Δρ / ρ) / ε]. Untuk ν ≈ 0,3 dan kontribusi piezoresistif kecil, GF ≈ 2,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah strain gauge 350 Ω dengan GF = 2,0 yang mengalami regangan ε = 500 µε (5×10⁻⁴) menghasilkan ΔR/R = 2,0 × 5×10⁻⁴ = 0,001 (0,1000%) atau ΔR = 0,3500 Ω. Latihan: hitung ΔR untuk gauge 120 Ω, GF = 2,1 pada regangan 300 µε.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku dalam rentang regangan elastis kecil; regangan plastis mengubah GF dan menyisakan pergeseran permanen.</p>
  <h4>Keterkaitan</h4><p>Menyambung distribusi regangan Bab 4C menuju perhitungan tegangan jembatan pada Bab 6. Sumber: (Alciatore, 2018; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan betapa kecilnya nilai ΔR (pecahan ohm) sehingga mencobanya dibaca langsung dengan ohmmeter standar 2-kawat.</p>
  </details>
  <details>
  <summary><h3>B. Material Foil: Constantan, Karma, dan Paduan Suhu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Karakteristik stabilitas termal, kelelahan siklus, dan self-temperature compensation.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan paduan foil strain gauge logam berdasarkan koefisien suhu, batas suhu operasi, dan kemudahan kompensasi.</p>
  <h4>Poin bahasan</h4><p>Constantan (Cu-Ni): paling umum, linear, stabil untuk suhu sedang dan tersedia dengan kompensasi termal cocok baja/aluminium (STC); Karma (Ni-Cr): ketahanan lelah siklus tinggi dan suhu lebih lebar; ketahanan korosi dan penyolderan terminal.</p>
  <h4>Definisi &amp; notasi</h4><p>Self-Temperature Compensation (STC) adalah penyesuaian komposisi logam foil agar perubahan resistansi termal gauge saling meniadakan dengan muai termal substrat logam tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>ε_app = (ΔR/R)_termal / GF ≈ [β_G / GF + (α_S - α_G)] × ΔT.</p>
  <h4>Contoh &amp; latihan</h4><p>Gauge Constantan berkode STC cocok untuk baja (α_S ≈ 11 µε/°C) dapat meminimalkan regangan semu saat suhu naik beberapa puluh derajat, namun tetap menimbulkan galat besar jika ditempelkan pada aluminium (α_S ≈ 23 µε/°C). Latihan: jelaskan mengapa kode STC wajib dicocokkan dengan material diafragma.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strain gauge optik berbasis serat Bragg grating (FBG).</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek material diafragma pada Bab 4D dan mendasari kompensasi jembatan pada Bab 6C. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menempelkan foil gauge kompensasi aluminium pada diafragma baja tahan karat.</p>
  </details>
  <details>
  <summary><h3>C. Jenis Kisi Foil: Linear, Rosette, dan Pola Diafragma Lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Kesesuaian geometri kisi pengindra terhadap medan regangan aksial dan biaxial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih pola kisi strain gauge yang tepat untuk diafragma lingkaran tekanan dibandingkan balok lentur satu arah.</p>
  <h4>Poin bahasan</h4><p>Gauge linear tunggal untuk arah utama diketahui; pola rosette (0°/45°/90°) saat arah tegangan utama belum diketahui; pola foil diafragma khusus yang menyatukan empat segmen radial-tangensial dalam satu film tipis agar penyelarasan mekanik presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Strain gauge pola diafragma adalah susunan foil terintegrasi melingkar yang dirancang menempatkan elemen tengah di zona tarik dan elemen tepi di zona tekan secara konsentris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemanfaatan 4 elemen aktif dengan arah berlawanan memaksimalkan sensitivitas jembatan penuh sekaligus meniadakan ekspansi termal bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pola foil diafragma 4-elemen memudahkan perakitan sensor industri 0-100 bar dalam satu kali proses penempelan dibandingkan menyelaraskan 4 gauge kecil terpisah secara manual. Latihan: gambar tata letak 4 elemen gauge pada diafragma lingkaran terjepit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan transformasi lingkaran Mohr untuk rosette tiga arah.</p>
  <h4>Keterkaitan</h4><p>Menerapkan peta zona regangan Bab 4C dan mempersiapkan konfigurasi full-bridge Bab 6B. Sumber: (Alciatore, 2018; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan gauge kisi panjang pada diafragma berdiameter kecil sehingga satu grid merata-ratakan zona tarik dan tekan sekaligus.</p>
  </details>
  <details>
  <summary><h3>D. Adhesif, Penyiapan Permukaan, dan Penyebab Creep Bondable Gauge</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kualitas lem dan curing menentukan stabilitas jangka panjang lebih dari sekadar spesifikasi foil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan langkah penyiapan permukaan dan dampak sifat viskoelastik perekat terhadap creep dan histerisis sensor.</p>
  <h4>Poin bahasan</h4><p>Pembersihan minyak/oksida dan pengasaran mikro terkendali; perekat cyanoacrylate (cepat, suhu ruang) vs epoxy thermoset (stabil jangka panjang, butuh curing panas); fenomena creep akibat relaksasi lapisan lem tebal; lapisan pelindung kelembapan (moisture barrier).</p>
  <h4>Definisi &amp; notasi</h4><p>Creep mekanis pada bonded gauge adalah pergeseran perlahan bacaan sinyal pada tekanan konstan akibat deformasi viskoelastik perekat di antara foil dan substrat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemasangan inti: (1) degreasing; (2) pengamplasan halus &amp; netralisasi pH; (3) aplikasi perekat tipis merata; (4) klem tekanan curing sesuai temperatur jadwal epoxy; (5) uji resistansi isolasi ke bodi (&gt;1.000 MΩ).</p>
  <h4>Contoh &amp; latihan</h4><p>Lapisan lem terlalu tebal akibat tekanan klem kurang membuat pembacaan sensor tekanan 50 bar merangkak turun 0,5% setelah ditahan 30 menit. Latihan: sebutkan dua tanda kerusakan lapisan perekat akibat kelembapan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknologi sputtered thin-film (yang tanpa perekat organik).</p>
  <h4>Keterkaitan</h4><p>Menjadi akar fisis dari kesalahan histerisis dan drift pada Bab 15. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lem cyanoacrylate biasa untuk sensor tekanan industri bersuhu tinggi dan beban kontinu bertahun-tahun.</p>
  </details>
  <details>
  <summary><h3>E. Transisi ke Thin-Film Sputtered Gauge untuk Beban Ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan perekat organik dengan deposisi film tipis molekuler langsung di atas baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan bonded foil gauge terhadap sputtered thin-film gauge dalam hal stabilitas suhu, tekanan tinggi, dan keandalan.</p>
  <h4>Poin bahasan</h4><p>Lapisan isolator SiO2/Al2O3 dan pola resistor logam yang dideposisikan langsung secara vakum pada diafragma baja tahan karat; hilangnya creep perekat; kemampuan bertahan di rentang 100-4.000 bar dan suhu &gt;125 °C; biaya manufaktur awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Sputtered thin-film strain gauge adalah sensor regangan yang terikat secara molekuler pada substrat logam tanpa lapisan lem organik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan: prototipe/biaya rendah &amp; tekanan sedang -&gt; bonded foil; tekanan sangat tinggi/getaran ekstrem/stabilitas jangka panjang -&gt; sputtered thin-film.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter bahan bakar common-rail diesel (&gt;1.500 bar) hampir selalu menggunakan sensor thin-film sputtered untuk menghindari kegagalan perekat akibat lonjakan tekanan berjuta siklus. Latihan: bandingkan keunggulan thin-film terhadap MEMS silikon terisolasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas parameter proses vakum magnetron sputtering secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan strain gauge logam dan mengantar ke jembatan Wheatstone (Bab 6) serta sensor silikon (Bab 7). Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memilih bonded foil gauge berbiaya rendah untuk sistem injeksi hidrolik bertekanan pulsasi ekstrem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Jembatan Wheatstone dan Kompensasi Suhu pada Strain Gauge</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan keluaran jembatan seperempat, setengah, dan penuh beserta kompensasi suhu dan efek pemanasan mandiri.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Jembatan Wheatstone Seimbang dan Tidak Seimbang</h3></summary>
  <p><strong>Catatan:</strong> Mengubah fraksi perubahan resistansi kecil (miliohm) menjadi beda tegangan diferensial terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan tegangan keluaran jembatan Wheatstone dalam mode defleksi (unbalanced) dan memeriksa batas linearitasnya.</p>
  <h4>Poin bahasan</h4><p>Arsitektur empat resistor R1-R4; tegangan eksitasi V_ex; syarat keseimbangan (R1·R4 = R2·R3); persamaan linearisasi untuk ΔR &lt;&lt; R; ketidaklinearan bawaan pada konfigurasi quarter-bridge bila regangan besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Jembatan Wheatstone adalah rangkaian pembagi tegangan paralel ganda yang menghasilkan beda potensial keluaran (V_out) nol saat seimbang dan proporsional terhadap perubahan resistansi kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_out = V_ex × [R3 / (R3 + R4) - R2 / (R1 + R2)]. Saat R1=R2=R3=R4=R dan ΔR &lt;&lt; R, satu lengan aktif menghasilkan V_out ≈ (V_ex / 4) × (ΔR / R).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jembatan dengan R = 350 Ω, V_ex = 5,0 V, dan ΔR = 0,3500 Ω (ε = 500 µε, GF = 2,0), keluaran quarter-bridge bernilai V_out = (5/4) × 0,001 = 1,2500 mV. Latihan: hitung V_out bila V_ex dinaikkan menjadi 10,0 V.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan impedansi masukan penguat diferensial sangat tinggi (&gt;&gt; 100 kΩ) sehingga arus beban keluaran dapat diabaikan.</p>
  <h4>Keterkaitan</h4><p>Langsung menerapkan hasil ΔR/R Bab 5A menuju perbandingan quarter/half/full-bridge pada Bab 6B. Sumber: (Alciatore, 2018; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tegangan keluaran yang diukur terhadap ground tunggal (single-ended) alih-alih diferensial antar dua node tengah jembatan.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Konfigurasi Quarter, Half, dan Full Bridge</h3></summary>
  <p><strong>Catatan:</strong> Kenaikan sensitivitas, linearitas, dan penolakan derau termal saat elemen aktif ditambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan besarnya sinyal keluaran dan kemampuan kompensasi suhu dari konfigurasi quarter-bridge, half-bridge, dan full-bridge.</p>
  <h4>Poin bahasan</h4><p>Quarter-bridge (1 aktif, sensitivitas 1×, rentan drift termal dan non-linearitas kecil); Half-bridge (2 aktif berlawanan tanda, sensitivitas 2×, menolak drift termal bersama); Full-bridge (4 aktif: 2 tarik + 2 tekan, sensitivitas 4×, linear penuh terhadap ΔR).</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi jembatan menunjukkan jumlah lengan aktif (1, 2, atau 4) yang berubah resistansinya secara simultan saat tekanan dikenakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Quarter: V_out ≈ (V_ex/4)·(ΔR/R). Half (push-pull): V_out ≈ (V_ex/2)·(ΔR/R). Full (push-pull): V_out = V_ex·(ΔR/R).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk parameter yang sama (R = 350 Ω, GF = 2,0, ε = 500 µε, V_ex = 5 V): quarter-bridge menghasilkan 1,2500 mV, half-bridge menghasilkan 2,5000 mV, dan full-bridge menghasilkan 5,0000 mV. Latihan: hitung keluaran full-bridge dalam satuan mV/V.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan seluruh lengan aktif mengalami besar regangan |ε| yang setara (kondisi ideal untuk analisis perbandingan).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan hampir seluruh sensor tekanan komersial memakai topologi full-bridge. Sumber: (Alciatore, 2018; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memasang dua gauge aktif bertanda regangan sama pada lengan bersebelahan sehingga keduanya saling meniadakan (keluaran mendekati nol).</p>
  </details>
  <details>
  <summary><h3>C. Kompensasi Suhu Nol (Zero Shift) dan Rentang (Span Shift)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga akurasi jembatan pada rentang suhu ambien industri yang berubah-ubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme terjadinya zero thermal shift dan span thermal shift serta teknik kompensasi resistor seri/paralel.</p>
  <h4>Poin bahasan</h4><p>Zero shift akibat ketidakcocokan TCR atau regangan termal antar lengan; span shift akibat penurunan modulus Young E diafragma saat suhu naik; resistor kompensasi zero (di lengan jembatan) dan kompensasi span (resistor seri pada jalur eksitasi V_ex dengan TCR terukur).</p>
  <h4>Definisi &amp; notasi</h4><p>Zero shift adalah pergeseran sinyal pada P = 0 akibat perubahan suhu, sedangkan span shift adalah perubahan kemiringan sensitivitas (mV/V/bar) akibat suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>TC_zero = (ΔV_0 / V_FS) / ΔT; TC_span = (ΔSpan / Span) / ΔT.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sensor tanpa kompensasi, kenaikan suhu 50 °C menurunkan modulus E baja sebesar ~1,5% sehingga bacaan tekanan penuh ikut naik ~1,5%. Menambahkan resistor seri NTC/tembaga di jalur eksitasi menurunkan V_ex efektif sebanding untuk mengimbangi kenaikan tersebut. Latihan: bedakan lokasi pemasangan resistor kompensasi zero dan span.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi digital berbasis polinomial dua dimensi dalam mikrokontroler modern.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan analisis temperatur drift dalam Bab 15 dan anggaran ketidakpastian Bab 17. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghilangkan kesalahan suhu dengan sekadar menambah penguatan penguat instrumen tanpa memperbaiki zero/span shift.</p>
  </details>
  <details>
  <summary><h3>D. Arus Eksitasi, Pemanasan Mandiri (Self-Heating), dan Stabilitas Daya</h3></summary>
  <p><strong>Catatan:</strong> Batas daya listrik pada tiap elemen agar tidak menghasilkan regangan termal palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung disipasi daya pada setiap resistor jembatan dan memilih tegangan eksitasi aman sesuai bahan diafragma.</p>
  <h4>Poin bahasan</h4><p>Keterkaitan I_lengan = V_ex / (2R); disipasi daya P_R = V_ex² / (4R); perbedaan pelepasan panas pada diafragma logam tebal (disipasi baik) terhadap membran tipis/plastik/silikon kecil; penggunaan eksitasi arus konstan vs tegangan konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemanasan mandiri (self-heating) adalah kenaikan suhu lokal elemen strain gauge akibat daya Joule (I²R) dari arus eksitasi jembatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_total_jembatan = V_ex² / R; daya per lengan P_R = V_ex² / (4R).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jembatan 350 Ω dengan V_ex = 5 V, daya total sekitar 71,4 mW (17,9 mW per lengan); pada V_ex = 10 V, daya melonjak 4 kali lipat menjadi 285,7 mW (71,4 mW per lengan) yang dapat memicu drift termal bila pendinginan buruk. Latihan: hitung daya per lengan jika memakai gauge 1.000 Ω pada 5 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan konveksi transien mikro di dalam chip MEMS vakum.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pilihan tegangan eksitasi transmitter pada Bab 12A dan kesalahan nol pada Bab 15. Sumber: (Bentley, 2005; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan V_ex melampaui batas daya pabrikan hanya untuk memperbesar sinyal mV keluaran.</p>
  </details>
  <details>
  <summary><h3>E. Penguatan Sinyal Diferensial dan Pengkabelan 4-Kawat/6-Kawat</h3></summary>
  <p><strong>Catatan:</strong> Mempertahankan rasio ratiometrik V_out / V_ex saat kabel penghubung panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penggunaan penguat instrumentasi (INA) berimpedansi tinggi serta fungsi kabel sense pada arsitektur 6-kawat.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan CMRR tinggi (&gt;100 dB) untuk menolak derau common-mode 50/60 Hz; kerugian drop tegangan pada kabel eksitasi panjang (4-kawat); fungsi dua kabel sense pada sistem 6-kawat untuk mengukur tegangan aktual tepat di terminal jembatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukuran ratiometrik adalah pembacaan keluaran sensor secara proporsional terhadap tegangan eksitasi aktual yang diterima jembatan (V_out / V_ex).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_out_ukur = G_INA × (V_+ - V_-), dengan penguatan tipikal G_INA = 100 hingga 1.000.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada instalasi jarak 30 m menggunakan kabel kecil, penurunan tegangan eksitasi 0,2 V akibat resistansi kabel menurunkan skala keluaran jembatan 4-kawat sebesar 4% pada V_ex = 5 V. Penambahan jalur sense (6-kawat) mengeliminasi kesalahan tersebut. Latihan: hitung penguatan INA yang diperlukan untuk mengubah 5 mV full-scale menjadi 5,0 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan PCB penguat rendah derau tingkat transistor.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk bahasan keluaran mV/V dan transmitter 4-20 mA pada Bab 12. Sumber: (Alciatore, 2018; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kabel sinyal mV berjalan sejajar dengan kabel motor VFD tanpa perisai twisted-pair.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Sensor Tekanan Piezoresistif Silikon Terdifusi (MEMS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggali efek piezoresistif raksasa pada silikon kristal tunggal, fabrikasi diafragma mikro, dan tantangan kemasan terhadap suhu serta media korosif.</p>
  <details>
  <summary><h3>A. Efek Piezoresistif Raksasa pada Silikon Kristal Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Mengapa faktor gauge silikon jauh melampaui logam standar (GF ~80-150 vs ~2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asal fisis perubahan mobilitas pembawa muatan akibat tegangan kisi kristal silikon.</p>
  <h4>Poin bahasan</h4><p>Perubahan struktur pita energi semikonduktor saat tertekan; sensitivitas sangat tinggi terhadap doping (tipe-p vs tipe-n) dan orientasi kristalografis (misalnya &lt;110&gt; pada wafer (100)); besarnya GF 40-75 kali lebih tinggi dibanding foil logam.</p>
  <h4>Definisi &amp; notasi</h4><p>Efek piezoresistif semikonduktor adalah perubahan resistivitas intrinsik (ρ) yang sangat besar akibat pergeseran energi pita valensi/konduksi di bawah regangan mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δρ / ρ_0 = π_l · σ_l + π_t · σ_t, dengan π_l dan π_t adalah koefisien piezoresistif longitudinal dan transversal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada silikon tipe-p orientasi &lt;110&gt;, koefisien π_l dan π_t bernilai besar tetapi berlawanan tanda (+71,8 dan -66,3 × 10⁻¹¹ Pa⁻¹), sangat ideal untuk membentuk jembatan penuh pada satu sisi diafragma. Latihan: sebutkan perbedaan sumber utama GF logam dan GF silikon.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan mekanika kuantum mobilitas hole/elektron secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kontras terhadap sensor logam pada Bab 5A dan menjelaskan ukuran die yang sangat kompak. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sensitivitas tinggi silikon otomatis berarti stabilitas suhu yang lebih baik dibanding logam.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Die MEMS dan Pembentukan Diafragma Mikromachined</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan etsa anisotropis KOH/DRIE untuk menciptakan membran tipis presisi mikrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeskripsikan penampang fisik die sensor tekanan MEMS beserta penempatan empat resistor terdifusi pada tepi diafragma.</p>
  <h4>Poin bahasan</h4><p>Wafer silikon (100); rongga etsa belakang (bulk micromachining); penempatan resistor difusi tepat di zona tegangan maksimum dekat tepi jepit; ikatan anodik (anodic bonding) die silikon ke substrat kaca borosilikat (Pyrex) untuk meredam stres kemasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Die MEMS (Micro-Electro-Mechanical Systems) adalah chip silikon terintegrasi yang menggabungkan membran mekanik tipis dan resistor piezoresistif dalam skala milimeter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Orientasi kristal menentukan sudut dinding etsa (~54,7° pada etsa basah KOH untuk wafer (100)).</p>
  <h4>Contoh &amp; latihan</h4><p>Satu wafer silikon 6 inci dapat menghasilkan ribuan die sensor tekanan berdiameter diafragma efektif hanya 1-2 mm dengan ketebalan beberapa puluh mikrometer. Latihan: jelaskan fungsi lapisan kaca Pyrex di bawah die silikon.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci resep kimia ruang bersih (cleanroom) atau fotolitografi semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hasil tegangan tepi Bab 4C pada skala mikro. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan stres mekanis dari perekat casing luar yang langsung diteruskan ke die silikon dan menggeser titik nol.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Topologi Doping dan Ketergantungan Suhu Kuat</h3></summary>
  <p><strong>Catatan:</strong> Trade-off antara sensitivitas tinggi dan koefisien suhu resistivitas (TCR) silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik konsentrasi doping rendah versus tinggi terhadap sensitivitas dan kestabilan suhu.</p>
  <h4>Poin bahasan</h4><p>Piezoresistor doping rendah: sensitivitas sangat tinggi tetapi sangat sensitif terhadap suhu; doping tinggi: menurunkan GF namun menstabilkan kurva suhu; eksitasi arus konstan vs tegangan konstan untuk menyeimbangkan TCR positif dan penurunan GF terhadap suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketergantungan suhu intrinsik adalah perubahan nilai resistansi dan koefisien piezoresistif silikon secara non-linear saat temperatur sambungan berubah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sensitivitas jembatan V_out/P sebanding dengan GF(T) × V_ex(T). Dengan eksitasi arus konstan I_ex, V_ex = I_ex × R(T) ikut naik bersama suhu sehingga sebagian mengompensasi turunnya GF(T).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor silikon tanpa kompensasi dapat menunjukkan perubahan sensitivitas hingga -0,2%/°C pada eksitasi tegangan konstan, namun menyusut drastis ketika digerakkan dengan sumber arus konstan yang tepat. Latihan: jelaskan mengapa eksitasi arus konstan populer pada die OEM silikon.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi drift mobilitas doping dengan perangkat lunak TCAD.</p>
  <h4>Keterkaitan</h4><p>Menyambung teknik kompensasi suhu Bab 6C dan mendorong perlunya kalibrasi digital Bab 15. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memakai sensor silikon mentah di lingkungan suhu berubah tanpa kompensasi aktif maupun pasif.</p>
  </details>
  <details>
  <summary><h3>D. Kemasan Die MEMS: Gel-Filled, Dry Back, dan Oil-Filled SS 316L</h3></summary>
  <p><strong>Catatan:</strong> Melindungi chip silikon rapuh dari kelembapan, debu, dan cairan korosif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis proteksi kemasan MEMS yang tepat sesuai media gas kering, udara lembap, atau fluida proses kimia.</p>
  <h4>Poin bahasan</h4><p>Kemasan terbuka/gel silikon (hanya untuk udara/gas bersih non-korosif, biaya rendah); teknologi back-side pressure exposure (fluida hanya mengenai sisi kaca belakang, menghindari kabel bondwire); sel terisolasi minyak silikon dengan diafragma SS 316L (standar industri proses).</p>
  <h4>Definisi &amp; notasi</h4><p>Kemasan isolasi media adalah penghalang fisik yang mencegah cairan konduktif atau korosif menyentuh bondwire dan permukaan silikon die.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan: udara kering bersih -&gt; kemasan gel; air/oli/kimia korosif -&gt; isolasi membran baja tahan karat berisi minyak silikon.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan modul sensor MEMS ekonomis berpelindung gel tipis pada saluran air berklorin menyebabkan korosi bondwire aluminium dalam hitungan hari; transmitter terisolasi 316L mampu bekerja bertahun-tahun. Latihan: jelaskan keunggulan back-side exposure dibandingkan front-side exposure pada gas lembap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan segel elastomer O-ring kompatibilitas kimia secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep diafragma isolasi bergelombang dari Bab 4E menuju pemasangan proses Bab 16. Sumber: (Fraden, 2016; IEC 61298-1:2026).</p>
  <h4>Kesalahan umum</h4><p>Mencelupkan board sensor tekanan PCB berpelindung gel ke dalam tangki air limbah.</p>
  </details>
  <details>
  <summary><h3>E. Kompensasi Digital On-Chip dan ASIC Pemroses Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Mengubah chip piezoresistif non-linear menjadi keluaran analog/digital terkalibrasi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan arsitektur ASIC kompensasi modern yang membaca tekanan dan suhu die secara bersamaan.</p>
  <h4>Poin bahasan</h4><p>Pembacaan ganda jembatan tekanan + sensor suhu internal; ADC 16-24 bit; algoritma polinomial koreksi orde 2/3 di EEPROM; keluaran terstandar 0,5-4,5 V ratiometrik, 4-20 mA, atau bus digital I2C/SPI.</p>
  <h4>Definisi &amp; notasi</h4><p>ASIC pengondisi sinyal (Application-Specific Integrated Circuit) adalah chip pendukung yang menyatukan penguatan, konversi ADC, dan koreksi matematis non-linearitas/suhu dari pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_koreksi = c_0(T) + c_1(T)·V_raw + c_2(T)·V_raw² + ... (koefisien disimpan selama uji multi-titik suhu-tekanan pabrik).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor tekanan otomotif MEMS modern mengemas die piezoresistif bersama ASIC dalam satu paket sehingga akurasi total ±1% FS terjaga sepanjang rentang -40 hingga +125 °C. Latihan: sebutkan dua keuntungan menyimpan koefisien kalibrasi di EEPROM internal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan firmware mikrokontroler untuk komunikasi SPI/I2C.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknologi MEMS menuju arsitektur transmitter pintar pada Bab 11 dan 12. Sumber: (Fraden, 2016; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Membaca nilai digital mentah sensor ASIC tanpa memverifikasi rentang kalibrasi dan format endianness pada lembar data.</p>
  </details>
  <details>
  <summary><h3>F. Keterbatasan Suhu Maksimum Silikon PN-Junction dan Solusi SOI</h3></summary>
  <p><strong>Catatan:</strong> Mengapa junction difusi biasa bocor di atas ~125-150 °C dan bagaimana Silicon-on-Insulator mengatasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fenomena arus bocor termal pada sensor MEMS konvensional serta keunggulan substrat SOI hingga &gt;200 °C.</p>
  <h4>Poin bahasan</h4><p>Isolasi junction p-n yang mengalami lonjakan arus bocor eksponensial di atas ~125 °C; keterbatasan elastomer/solder kemasan; penggunaan Silicon-on-Insulator (SOI) yang memisahkan resistor secara dielektrik oleh lapisan oksida SiO2; pemakaian di lubang bor migas dan turbin.</p>
  <h4>Definisi &amp; notasi</h4><p>Silicon-on-Insulator (SOI) adalah wafer berlapis isolator oksida terkubur (buried oxide) yang mencegah arus bocor listrik antar piezoresistor pada suhu tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas operasional praktis: MEMS difusi p-n standar (~ -40 hingga +125 °C); MEMS SOI suhu tinggi (~ -55 hingga +250 °C atau lebih).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengukuran tekanan mesin turbin atau sumur panas bumi 200 °C, sensor MEMS konvensional gagal total karena arus bocor p-n membuat tegangan jembatan jenuh; sensor SOI tetap mempertahankan resolusi stabil. Latihan: usulkan dua solusi jika hanya tersedia transmitter silikon standar untuk jalur uap 180 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas semikonduktor celah pita lebar (SiC/GaN) secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan piezoresistif dan menghubungkan ke pendinginan pipa siphon pada Bab 16A. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memasang transmitter silikon standar secara langsung tanpa siphon pada jalur uap jenuh bersuhu tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sensor Tekanan Kapasitif Pelat Sejajar dan Pengondisian Sinyal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan prinsip transduksi berbasis perubahan jarak antar-elektroda, non-linearitas hiperbolik, keunggulan daya ultra-rendah, dan sensitivitas kapasitansi parasitik.</p>
  <details>
  <summary><h3>A. Prinsip Kapasitor Pelat Sejajar dan Sensitivitas Terhadap Celah</h3></summary>
  <p><strong>Catatan:</strong> Mengapa perubahan jarak kecil (mikrometer) menghasilkan perubahan kapasitansi yang besar namun non-linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitansi awal (C_0) dan perubahan kapasitansi (ΔC) akibat defleksi diafragma pelat sejajar.</p>
  <h4>Poin bahasan</h4><p>Persamaan C = ε_0·ε_r·A / d; sifat non-linear berbanding terbalik terhadap jarak d; sensitivitas sangat tinggi pada celah mikro (d_0 ~ 10-50 µm); perbandingan terhadap strain gauge dalam hal disipasi daya dan histerisis rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor tekanan kapasitif adalah transduser yang memanfaatkan diafragma fleksibel sebagai salah satu elektroda kapasitor yang jaraknya terhadap elektroda tetap berubah saat ditekan.</p>
  <h4>Rumus &amp; prosedur</h4><p>C = (ε_0 × ε_r × A) / d, dengan ε_0 = 8,854×10⁻¹² F/m. Saat celah berubah dari d_0 menjadi d_0 - w, maka C(w) = C_0 / (1 - w/d_0).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sensor udara (ε_r ≈ 1) dengan luas A = 1 cm² (10⁻⁴ m²) dan celah awal d_0 = 10 µm, kapasitansi awal C_0 = 88,54 pF. Jika tekanan menurunkan jarak menjadi d = 9 µm (-10%), maka C_1 = 98,38 pF (+11,11%). Latihan: hitung kapasitansi saat celah menyempit menjadi 8 µm.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek tepi medan listrik (fringing field) dan kelengkungan non-seragam diafragma terjepit.</p>
  <h4>Keterkaitan</h4><p>Menyambung perhitungan defleksi pelat Bab 4B menuju konfigurasi diferensial Bab 8B. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kenaikan kapasitansi bersifat linear terhadap besarnya perpindahan diafragma pada defleksi besar (&gt;10% celah).</p>
  </details>
  <details>
  <summary><h3>B. Topologi Kapasitor Diferensial (Push-Pull) untuk Linearisasi</h3></summary>
  <p><strong>Catatan:</strong> Dua celah simetris yang melenyapkan non-linearitas orde genap dan efek permitivitas bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ekspresi rasio diferensial (C1 - C2)/(C1 + C2) dan menunjukkan bagaimana linearitas dicapai.</p>
  <h4>Poin bahasan</h4><p>Diafragma tengah terletak di antara dua elektroda tetap berjarak sama d_0; saat C1 naik, C2 turun; sifat ratiometrik (C1-C2)/(C1+C2) = w/d_0 yang secara matematis linear penuh terhadap perpindahan w dan bebas dari perubahan konstanta dielektrik ε_r.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor kapasitif diferensial adalah arsitektur tiga elektroda yang mengubah perubahan celah menjadi rasio simetris bebas gangguan temperatur dielektrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_1 = εA / (d_0 - w), C_2 = εA / (d_0 + w) =&gt; (C_1 - C_2) / (C_1 + C_2) = w / d_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter tekanan diferensial (DP) presisi tinggi berbasis sel kapasitif minyak menggunakan membran tengah di antara dua pelat cekung berlapis kaca/logam sehingga tahan perubahan suhu dan kelebihan tekanan satu sisi. Latihan: buktikan secara aljabar bahwa faktor ε·A saling hilang dalam rasio tersebut.</p>
  <h4>Batas Cakupan</h4><p>Kondisi ideal mengasumsikan pergeseran pelat paralel seragam.</p>
  <h4>Keterkaitan</h4><p>Mengatasi keterbatasan non-linearitas Bab 8A dan melengkapi arsitektur DP Bab 2D. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan sensor kapasitif tunggal sederhana langsung dengan stabilitas sel kapasitif diferensial.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Permitivitas Dielektrik, Kelembapan, dan Gas Proses</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana perubahan media di dalam celah menggeser bacaan kapasitansi jika ruang tidak disegel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan risiko kontaminasi cairan atau uap air di antara pelat elektroda pada sensor kapasitif celah terbuka.</p>
  <h4>Poin bahasan</h4><p>Perbedaan nilai ε_r antara udara kering (~1,0006), uap air, minyak silikon (~2,5-2,8), dan air cair (~80); keharusan menjaga celah pengindra tertutup rapat (sealed/oil-filled) dari kondensasi; bahaya kondensasi embun di dalam sensor diferensial gas.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta dielektrik relatif (ε_r) adalah faktor pengali kapasitansi yang menggambarkan kemampuan medium di dalam celah dalam menyimpan medan listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>C = ε_r × C_vakum; masuknya air (ε_r ≈ 80) ke sebagian celah udara langsung membuat nilai kapasitansi melonjak ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila uap air mengembun di celah sensor tekanan diferensial gas tanpa isolasi, sinyal keluaran akan melenceng jauh melebihi rentang penuh meski tekanan sesungguhnya nol. Latihan: sebutkan alasan pengisian oli silikon lebih stabil untuk celah kapasitif proses industri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemanfaatan sengaja sifat dielektrik tersebut untuk sensor kelembapan kapasitif.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pemilihan referensi sealed/gauge Bab 2 dan media pengisi Bab 4E. Sumber: (Bentley, 2005; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Mencuci bagian dalam port sensor kapasitif terbuka menggunakan pelarut atau air bertekanan.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitansi Parasitik Kabel dan Elektronika Pembaca (C-to-V / CDC)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa rangkaian pengondisi sinyal harus ditempatkan sedekat mungkin dengan elemen sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan gangguan kapasitansi kabel paralel (50-100 pF/m) serta peran rangkaian capacitance-to-digital converter (CDC).</p>
  <h4>Poin bahasan</h4><p>Kapasitansi kabel koaksial tipikal (~50-100 pF/m) yang jauh lebih besar dibanding ΔC sensor (beberapa pikofarad); arsitektur driven-shield (guard electrode); jembatan AC eksitasi frekuensi tinggi (kHz-MHz), deteksi sinkron (demodulasi), dan CDC terintegrasi di dalam rumah sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi parasitik (C_p) adalah kapasitansi tak diinginkan dari kabel penghubung dan papan PCB yang berada paralel dengan kapasitor pengindra.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_ukur = C_sensor + C_p; untuk menjaga galat rendah, elektronika konversi (CDC/oscillator) dipasang langsung di dekat elektroda sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor dengan C_0 = 88 pF dan perubahan penuh ΔC = 10 pF akan langsung tertutup derau bila disambungkan memakai kabel 2 meter (~150 pF) yang bergerak dan mengubah C_p terus-menerus. Latihan: jelaskan fungsi perisai aktif (guard) pada pengukuran kapasitansi mikro.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang tata letak PCB osilator frekuensi radio RF secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan impedansi sensor terhadap pengondisian jembatan Bab 6E. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memotong atau memperpanjang kabel koaksial mentah di antara elemen kapasitif dan modul elektronika pabrik.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan Daya Ultra-Rendah dan Ketahanan Tekanan Rendah</h3></summary>
  <p><strong>Catatan:</strong> Posisi strategis teknologi kapasitif untuk perangkat baterai, HVAC, dan vakum menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelebihan dan kekurangan sensor kapasitif terhadap piezoresistif dan strain gauge logam.</p>
  <h4>Poin bahasan</h4><p>Arus eksitasi DC hampir nol (tidak ada disipasi self-heating berarti); sensitivitas sangat tinggi pada tekanan rendah (Pa hingga mbar); kestabilan jangka panjang tinggi pada diafragma keramik (alumina Al2O3); kerentanan relatif terhadap getaran mekanis bila pelat tipis besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor tekanan kapasitif keramik adalah konstruksi elektroda yang dicetak pada pelat alumina tahan korosi dengan celah udara terkendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan aplikasi: daya baterai ultra-rendah, tekanan sangat rendah (&lt;100 mbar), atau stabilitas jangka panjang dengan media korosif ringan -&gt; kapasitif/keramik sangat unggul.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak pemantau tekanan ruang bersih (cleanroom) dan filter HVAC gedung bertingkat memakai sensor kapasitif rentang ±250 Pa yang beroperasi bertahun-tahun dengan konsumsi arus beberapa miliampere atau kurang. Latihan: bandingkan tiga keunggulan sensor kapasitif keramik terhadap die silikon piezoresistif.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk pengukuran gelombang ledakan berkecepatan mikrodetik (ranah piezoelektrik Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan kapasitif dan mempersiapkan kontras menuju sensor piezoelektrik dinamis pada Bab 9. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memilih sensor strain gauge logam 350 Ω untuk memantau beda tekan ruang 50 Pa karena sinyal regangannya terlalu kecil terhadap derau termal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sensor Piezoelektrik untuk Tekanan Dinamis dan Transien</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan sensor pembangkit muatan mandiri untuk melacak ledakan, pulsasi pembakaran, dan kavitasi cepat serta menjelaskan mengapa sensor ini tidak dapat membaca tekanan statis murni.</p>
  <details>
  <summary><h3>A. Efek Piezoelektrik dan Kristal Pengindra (Kuarsa dan PZT)</h3></summary>
  <p><strong>Catatan:</strong> Pembangkitan muatan listrik seketika dari deformasi kisi kristal non-sentrosimetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sifat kuarsa kristal tunggal dan keramik piezoelektrik (PZT) untuk aplikasi sensor tekanan dinamis.</p>
  <h4>Poin bahasan</h4><p>Muatan Q = d_ij · F; kuarsa (stabilitas suhu sangat baik, sensitivitas sedang, tahan &gt;300 °C) vs PZT (sensitivitas muatan jauh lebih tinggi, batas suhu dibatasi titik Curie); sifat self-generating tanpa daya eksitasi luar untuk elemen charge-mode.</p>
  <h4>Definisi &amp; notasi</h4><p>Efek piezoelektrik langsung adalah pembangkitan muatan listrik permukaan pada material dielektrik tertentu ketika mengalami tekanan mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q = d_p × F = d_p × A × P, dengan Q dalam coulomb (C) dan koefisien muatan d_p dalam pC/N.</p>
  <h4>Contoh &amp; latihan</h4><p>Kristal kuarsa dengan sensitivitas 4 pC/bar yang ditekan cepat sebesar 50 bar menghasilkan muatan 200 pC. Latihan: sebutkan alasan kuarsa lebih disukai daripada PZT untuk sensor tekanan silinder mesin pembakaran dalam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek piezoelektrik balik yang digunakan pada aktuator ultrasonik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kontras transduksi dinamis terhadap sensor statis pada Bab 5-8. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memakai sensor piezoelektrik PZT di atas titik Curie-nya sehingga sifat polarisasi kristal hilang secara permanen.</p>
  </details>
  <details>
  <summary><h3>B. Ketidakmampuan Mengukur Tekanan Statis Murni dan Konstanta Waktu RC</h3></summary>
  <p><strong>Catatan:</strong> Kebocoran muatan elektrik yang menghasilkan respons high-pass bawaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konstanta waktu peluruhan sinyal (τ = RC) dan menentukan frekuensi batas bawah sensor piezoelektrik.</p>
  <h4>Poin bahasan</h4><p>Arus bocor melalui resistansi isolasi sensor dan penguat masukan; kurva respons peluruhan eksponensial pada beban tangga (step pressure); definisi respons kuasi-statis (τ sangat panjang untuk kalibrasi lambat); perhitungan f_low = 1 / (2π·R·C).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu listrik (τ) adalah durasi hingga muatan/tegangan sensor piezoelektrik meluruh menjadi 36,8% (1/e) dari nilai awal di bawah tekanan konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>τ = R_tot × C_tot; frekuensi potong bawah f_c = 1 / (2π × R_tot × C_tot).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah sistem sensor memiliki R_tot = 10¹⁰ Ω dan C_tot = 100 pF, maka τ = 1,0 detik dan f_c ≈ 0,159 Hz. Tekanan statis yang ditahan 5 detik akan meluruh hampir habis. Latihan: hitung nilai R_tot minimal agar sensor dapat menangkap frekuensi rendah hingga 0,05 Hz dengan C_tot = 200 pF.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik reset elektronik pada penguat muatan laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas aplikasi transien terhadap tekanan proses konstan pada Bab 14 dan 19. Sumber: (Bentley, 2005; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor tekanan piezoelektrik untuk memantau level tangki air statis.</p>
  </details>
  <details>
  <summary><h3>C. Mode Muatan (Charge Mode) vs Mode Tegangan Terintegrasi (IEPE/ICP)</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan penguat muatan eksternal berimpedansi ultra-tinggi dengan elektronika bawaan arus konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara sensor charge-mode dan sensor IEPE berdasarkan suhu operasi dan panjang kabel.</p>
  <h4>Poin bahasan</h4><p>Charge-mode: tanpa elektronika di dalam probe sehingga tahan suhu sangat tinggi (&gt;300 °C), namun wajib kabel low-noise khusus berimpedansi sangat tinggi; IEPE/ICP: menyematkan MOSFET/IC penguat di dalam sensor dengan catu arus konstan (2-20 mA, 18-30 V), kebal terhadap panjang kabel standar, tetapi suhu terbatas (&lt;125-175 °C).</p>
  <h4>Definisi &amp; notasi</h4><p>IEPE (Integrated Electronics Piezo-Electric) adalah standar antarmuka dua kawat yang menyalurkan daya arus konstan sekaligus mengangkut sinyal tegangan AC termodulasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada charge amplifier ideal, V_out = -Q / C_f (tidak bergantung pada kapasitansi kabel paralel).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengujian ketukan ruang bakar mesin bensin (suhu &gt;250 °C), dipilih sensor kuarsa charge-mode dengan kabel low-noise pendek ke penguat muatan. Untuk uji pulsasi pompa hidrolik suhu ruang jarak jauh, dipilih sensor IEPE. Latihan: sebutkan dampak menggerakkan kabel sensor charge-mode secara keras saat perekaman data.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan penguat muatan (charge amplifier) tingkat komponen op-amp.</p>
  <h4>Keterkaitan</h4><p>Menyambung kebutuhan pengondisian sinyal jarak jauh dari Bab 8D dan 12. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan sensor IEPE langsung ke tegangan DC 24 V tanpa sumber arus konstan pembatas (menghancurkan elektronika internal).</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas Getaran (Acceleration Sensitivity) dan Kompensasi</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan lonjakan tekanan fluida dari sinyal guncangan mekanis mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sinyal tekanan semu akibat getaran casing sensor piezoelektrik dan teknik reduksi mekanisnya.</p>
  <h4>Poin bahasan</h4><p>Massa diafragma dan elemen internal yang menimbulkan gaya inersia F = m·a; spesifikasi acceleration sensitivity (bar/g atau psi/g); penambahan kristal akselerometer kompensator internal; pemasangan peredam getaran non-kaku.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas percepatan adalah besarnya bacaan tekanan palsu yang dihasilkan sensor per satu satuan percepatan getaran (g = 9,81 m/s²).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_semu = S_accel × a_getaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sensor memiliki S_accel = 0,005 bar/g dan mengalami getaran struktur sebesar 40 g, timbul sinyal gangguan semu sebesar ±0,20 bar yang dapat menutupi pulsasi tekanan kecil. Latihan: sebutkan dua cara membedakan sinyal getaran bodi dari sinyal tekanan fluida murni.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain penuh akselerometer getaran triaxial.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek efek dinamis dan resonansi pada Bab 14. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan getaran tinggi bodi mesin ketika memasang sensor piezoelektrik tanpa kompensasi percepatan.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Utama: Pembakaran, Ledakan, Water Hammer, dan Kavitasi</h3></summary>
  <p><strong>Catatan:</strong> Rentang mikrodetik hingga milidetik di mana sensor diafragma elektronik biasa tertinggal jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kasus industri yang secara khusus membutuhkan frekuensi resonansi tinggi sensor piezoelektrik.</p>
  <h4>Poin bahasan</h4><p>Frekuensi resonansi diafragma piezoelektrik yang mencapai puluhan hingga ratusan kHz; pemetaan kurva P-V silinder mesin; deteksi lonjakan kejut water hammer saat katup menutup seketika; pengukuran gelombang kejut ledakan udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu naik (rise time) adalah durasi sinyal naik dari 10% ke 90% nilai puncak yang umumnya hanya 1-5 µs pada sensor piezoelektrik cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk merekam sinyal kejut dengan distorsi minimal, frekuensi resonansi sensor sebaiknya minimal 5× frekuensi harmonik tertinggi yang diamati.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada analisis water hammer pipa air, lonjakan tekanan puncak dapat terjadi dalam 2 ms dan jauh melampaui tekanan kerja pompa; sensor transmitter 4-20 mA terfilter tidak sempat menangkap puncaknya, sedangkan sensor piezoelektrik merekam seluruh profil kejutnya. Latihan: tentukan batas frekuensi pencuplikan minimal DAQ untuk menangkap pulsasi 2 kHz tanpa aliasing.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis akustik bawah air (hidrofon) skala kelautan.</p>
  <h4>Keterkaitan</h4><p>Menutup rumpun sensor transien sebelum memasuki sensor tekanan sangat rendah/vakum pada Bab 10. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memakai filter low-pass berat pada DAQ saat menangkap fenomena water hammer sehingga puncak bahaya hilang dari rekaman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengantar Sensor Tekanan Vakum dan Rentang Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan rentang vakum kasar hingga tinggi serta memperkenalkan sensor kapasitif manometer, Pirani, dan ionisasi pada batas mekanika molekuler.</p>
  <details>
  <summary><h3>A. Klasifikasi Rentang Vakum: Kasar, Menengah, Tinggi, dan Ultra-Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Transisi rezim aliran fluida kontinu menuju aliran molekuler bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan rentang tekanan vakum dari atmosfer hingga ultra-high vacuum (UHV) beserta satuannya (mbar, Torr, Pa).</p>
  <h4>Poin bahasan</h4><p>Vakum kasar (1000-1 mbar), menengah (1-10⁻³ mbar), tinggi (10⁻³-10⁻⁷ mbar), ultra-tinggi (&lt;10⁻⁷ mbar); konversi cepat 1 Torr ≈ 1,333 mbar ≈ 133,3 Pa; konsep lintasan bebas rata-rata molekul gas.</p>
  <h4>Definisi &amp; notasi</h4><p>Rezim vakum menunjukkan kondisi di mana kerapatan molekul gas jauh di bawah tekanan atmosfer sehingga interaksi dinding dan transfer panas konveksi berubah drastis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1 atm = 1.013,25 mbar = 760 Torr = 101.325 Pa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengemasan makanan vakum bekerja di vakum kasar (~5-20 mbar), sedangkan pelapisan film tipis optik (sputtering) membutuhkan vakum tinggi (10⁻⁵ mbar). Latihan: konversikan 1×10⁻³ Torr ke satuan pascal (Pa) dan milibar (mbar).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan pompa turbomolekuler atau pompa difusi vakum tinggi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pengenalan tekanan absolut Bab 2A menuju prinsip pengukur vakum termal dan kapasitif pada Bab 10B-10C. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pengukur tabung Bourdon standar untuk menilai keberhasilan pompa vakum di bawah 1 mbar.</p>
  </details>
  <details>
  <summary><h3>B. Capacitance Diaphragm Gauge (CDG) Bebas Ketergantungan Jenis Gas</h3></summary>
  <p><strong>Catatan:</strong> Standar akurasi tinggi pada vakum kasar hingga menengah tanpa koreksi komposisi gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan CDG untuk pengukuran tekanan gas absolut murni di lingkungan kimia dan semikonduktor.</p>
  <h4>Poin bahasan</h4><p>Diafragma logam tegangan tinggi (Inconel/SS) dan rongga referensi getter tervakum (&lt;10⁻⁷ mbar); pembacaan gaya mekanik murni sehingga bebas dari jenis gas (gas-independent); varian berventilasi panas (heated CDG) untuk mencegah kondensasi prekursor kimia.</p>
  <h4>Definisi &amp; notasi</h4><p>Capacitance Diaphragm Gauge (CDG) adalah sensor tekanan absolut kapasitif presisi tinggi yang dirancang khusus untuk rentang sub-atmosfer.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔC hanya bergantung pada gaya normal total P_abs × A, tidak bergantung pada massa molekul atau konduktivitas termal gas.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam reaktor etsa plasma yang berganti-ganti memakai gas argon, oksigen, dan SF6, satu unit CDG tetap memberikan bacaan tekanan absolut yang sah tanpa mengganti faktor koreksi gas. Latihan: sebutkan dua alasan diafragma CDG sering dipanaskan pada suhu 45-100 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk pengukuran vakum ultra-tinggi di bawah ~10⁻⁵ mbar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip kapasitif Bab 8A pada rentang tekanan sub-atmosfer. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengenakan tekanan lebih di atas 1-2 bar pada CDG berentang 1 Torr sehingga membran tipisnya melengkung permanen.</p>
  </details>
  <details>
  <summary><h3>C. Sensor Vakum Termal: Pirani dan Termokopel Vakum</h3></summary>
  <p><strong>Catatan:</strong> Mengukur tekanan tak langsung melalui perubahan konduktivitas termal gas sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip pendinginan filamen panas pada sensor Pirani dan batas ketergantungannya terhadap jenis gas.</p>
  <h4>Poin bahasan</h4><p>Filamen kawat panas (Pt/W) dalam jembatan Wheatstone suhu konstan; penurunan konduktivitas termal gas saat tekanan turun dari 1 mbar ke 10⁻³ mbar; sifat bergantung kuat pada jenis gas (gas-dependent, misalnya helium vs nitrogen vs argon); ketidakpekaan di atas ~100 mbar.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor Pirani adalah pengukur vakum tidak langsung yang memetakan tekanan berdasarkan daya listrik yang dibutuhkan untuk menjaga filamen tetap pada suhu konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_baca_aktual = P_baca_N2 × k_gas (misalnya faktor koreksi helium atau argon berbeda jauh dari nitrogen/udara).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika gauge Pirani dikalibrasi untuk nitrogen tetapi dipakai membaca gas argon murni pada rentang transisi, bacaannya dapat meleset drastis hingga lebih dari 50%. Latihan: jelaskan mengapa sensor Pirani tidak lagi sensitif pada tekanan 1 bar atmosfer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan teori kinetik konduktivitas gas Knudsen secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan konsep jembatan suhu dari Buku 38 pada domain vakum rendah. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Membaca langsung tampilan sensor Pirani berkalibrasi N2 untuk gas proses helium atau hidrogen tanpa koreksi.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Gauge Ionisasi (Hot-Cathode dan Cold-Cathode)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi molekul tersisa di ruang vakum tinggi dengan mengukur arus ion positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara konseptual cara kerja gauge ionisasi katoda panas dan katoda dingin untuk rentang &lt;10⁻³ mbar.</p>
  <h4>Poin bahasan</h4><p>Emisi elektron termionik (hot-cathode Bayard-Alpert) vs pelucutan medan magnet (cold-cathode Penning/inverted magnetron); arus ion sebanding dengan kepadatan gas; bahaya terbakarnya filamen panas bila dinyalakan pada tekanan atmosfer.</p>
  <h4>Definisi &amp; notasi</h4><p>Gauge ionisasi adalah sensor vakum tinggi yang mengionisasi molekul gas sisa lalu mengukur arus ion (pA-µA) sebagai representasi tekanan absolut.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_ion = S_sens × I_emisi × P_abs (pada rentang kerja linear vakum tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang pelapisan vakum tinggi menggabungkan sensor Pirani (1000-10⁻³ mbar) sebagai interlock agar gauge ionisasi hot-cathode hanya dihidupkan setelah tekanan turun di bawah 10⁻³ mbar. Latihan: sebutkan dampak menyalakan katoda panas saat ruang vakum mendadak bocor.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar tingkat sistem; tidak membahas detail kurva emisi elektron atau sputtering elektroda cold-cathode.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum pengukuran tekanan terendah buku sebelum masuk ke transmitter industri pada Bab 11. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan interlock keamanan antara Pirani dan ion gauge saat perawatan ruang vakum.</p>
  </details>
  <details>
  <summary><h3>E. Penggabungan Multi-Sensor Vakum dan Pemilihan Flange Standar</h3></summary>
  <p><strong>Catatan:</strong> Menutup seluruh rentang 1 bar hingga 10⁻⁹ mbar menggunakan kombinasi sensor yang saling melengkapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang skema instrumen vakum gabungan beserta standar sambungan mekanis KF, ISO, dan CF.</p>
  <h4>Poin bahasan</h4><p>Peralihan otomatis antara sensor Pirani/piezo dan ion gauge dalam satu controller; sambungan quick-flange KF/NW (O-ring elastomer, vakum kasar-tinggi) vs ConFlat CF (gasket tembaga tajam, vakum ultra-tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>Flange vakum standar adalah sambungan mekanis kedap bocor yang membatasi laju kebocoran helium hingga skala 10⁻⁹ mbar·L/s atau lebih ketat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi pembacaan kontinu: 1.000-10 mbar (piezo/CDG) -&gt; 10-10⁻³ mbar (Pirani) -&gt; &lt;10⁻³ mbar (ion gauge).</p>
  <h4>Contoh &amp; latihan</h4><p>Jalur vakum kasar menuju pompa diafragma memakai klem KF-25 dengan seal Viton yang mudah dibongkar, sedangkan ruang analisis UHV memakai flange CF dengan gasket tembaga sekali pakai. Latihan: pilih jenis flange dan sensor untuk oven pengering vakum 5 mbar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik deteksi kebocoran spektrometer massa helium.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan sensor vakum dan membuka arsitektur perangkat industri pada Bab 11. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan gemuk silikon tebal pada O-ring vakum tinggi yang justru memicu outgassing dan mengontaminasi sensor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Arsitektur Pressure Transmitter Industri vs Pressure Switch</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan fungsi pengukuran kontinu pada transmitter dan fungsi aksi ambang batas biner pada pressure switch menurut standar IEC 61298-1:2026.</p>
  <details>
  <summary><h3>A. Anatomi Pressure Transmitter Industri Modern</h3></summary>
  <p><strong>Catatan:</strong> Integrasi sel sensor, membran isolasi, elektronika pengondisi, dan rumah proteksi IP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan blok penyusun internal pressure transmitter dari koneksi proses hingga terminal keluaran listrik.</p>
  <h4>Poin bahasan</h4><p>Koneksi ulir/flange proses; membran isolasi baja tahan karat + oli silikon; sel sensor MEMS/kapasitif; papan elektronika (ADC, kompensasi suhu, DAC 4-20 mA); casing tahan cuaca/ledakan (IP65/IP67/Ex d); layar lokal dan tombol konfigurasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pressure transmitter adalah instrumen pengukur terintegrasi yang mengonversi tekanan proses menjadi sinyal listrik standar yang terkalibrasi dan kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_proses -&gt; membran isolasi -&gt; sel sensor -&gt; kompensasi digital -&gt; keluaran kontinu 4-20 mA / HART.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter proses standar memiliki bodi 316L berulir 1/2 inci NPT, membran isolasi internal, kompensasi suhu terpadu, dan rumah aluminium IP67 yang mampu bekerja langsung di luar ruangan tropis. Latihan: identifikasi blok mana yang paling rentan rusak akibat lonjakan tekanan vs lonjakan tegangan listrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain casing bersertifikasi kelautan DNV secara khusus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknologi sel (Bab 5-8) ke standar antarmuka sinyal pada Bab 12. Sumber: (IEC 61298-1:2026; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memilih transmitter berkelas laboratorium terbuka untuk dipasang langsung di area pencucian bertekanan tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Pressure Switch Mekanik dan Elektronik: Setpoint dan Deadband</h3></summary>
  <p><strong>Catatan:</strong> Perangkat kontrol biner ON/OFF untuk alarm, interlock pompa, dan penghentian darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan parameter setpoint, reset point, dan deadband (histerisis sakelar) pada pressure switch.</p>
  <h4>Poin bahasan</h4><p>Elemen piston/diafragma + pegas penyetel + microswitch (SPDT/DPDT); perbedaan switch mekanik dan solid-state elektronik; fungsi deadband untuk mencegah osilasi kontak cepat (chattering) di sekitar titik setpoint.</p>
  <h4>Definisi &amp; notasi</h4><p>Deadband (histerisis sakelar) adalah selisih tekanan antara titik pemicu aktivasi (setpoint) dan titik kembali ke kondisi semula (reset point).</p>
  <h4>Rumus &amp; prosedur</h4><p>Deadband = |P_setpoint - P_reset|. Untuk switch naik (rising): P_reset = P_setpoint - Deadband.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor udara memakai switch dengan setpoint mati di 8,0 bar dan deadband 1,5 bar; pompa baru menyala kembali saat tekanan turun ke 6,5 bar sehingga motor tidak hidup-mati berulang kali setiap detik. Latihan: hitung reset point untuk switch batas rendah yang aktif di 2,0 bar dengan deadband 0,4 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian pengaman logika relay SIL-3 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alternatif hemat dan cepat untuk fungsi interlock dibanding transmitter plus PLC. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menyetel deadband terlalu sempit pada sistem pompa berfluktuasi sehingga kontaktor motor terbakar akibat chattering.</p>
  </details>
  <details>
  <summary><h3>C. Matriks Keputusan: Kapan Memakai Transmitter vs Switch</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan biaya, kemampuan diagnostik, dan kebutuhan keselamatan independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pilihan antara pressure transmitter dan pressure switch berdasarkan tujuan pemantauan dan keandalan.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan tren historis dan kontrol PID -&gt; transmitter; proteksi keras independen (hardwired safety trip) -&gt; switch atau transmitter terdedikasi; kemampuan mendeteksi kerusakan kabel putus pada sinyal 4-20 mA (live zero) dibanding switch kontak kering biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Live zero adalah rentang batas bawah sinyal aktif (4 mA) yang membedakan tekanan nol sah (4 mA) dari kondisi kabel putus atau mati daya (0 mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan transmitter untuk kendali/observasi kontinu; gunakan switch mekanik/elektronik independen sebagai lapisan pengaman kedua (backup trip).</p>
  <h4>Contoh &amp; latihan</h4><p>Boiler industri tetap memasang pressure switch pengaman batas tinggi independen di samping transmitter 4-20 mA; jika PLC macet atau transmitter gagal, switch langsung memutus katup bahan bakar. Latihan: pilih jenis instrumen untuk tangki hidrofor gedung, pompa pemadam, dan reaktor kimia kontinu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis Layers of Protection Analysis (LOPA) secara penuh.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan protokol keselamatan pada Bab 13 dan metode seleksi Bab 19. Sumber: (IEC 61298-1:2026; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu transmitter tunggal yang sama untuk kontrol PID sekaligus penghentian darurat keselamatan.</p>
  </details>
  <details>
  <summary><h3>D. Rasio Turndown (Rangeability) dan Akurasi Terskala</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana mempersempit rentang ukur transmitter pintar memengaruhi nilai error absolut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio turndown dan dampak re-ranging terhadap spesifikasi akurasi URL (Upper Range Limit).</p>
  <h4>Poin bahasan</h4><p>Definisi URL (batas atas perangkat keras sel), LRL, dan calibrated span; rumus turndown = URL / Span; peningkatan ketidakpastian relatif ketika span diperkecil jauh di bawah URL (misalnya 10:1 atau 50:1).</p>
  <h4>Definisi &amp; notasi</h4><p>Turndown (rangeability) adalah rasio antara batas rentang atas maksimum sel sensor (URL) dan rentang ukur aktual yang dikonfigurasikan (span).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turndown = URL / Span. Akurasi pada span kecil sering meningkat mengikuti rumus pabrik, misalnya ±(a + b × URL / Span) % dari span.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter ber-URL 100 bar yang dikonfigurasi hanya untuk 0-10 bar memiliki turndown 10:1. Jika spesifikasi pabrik ±0,075% pada 1:1 dan ±(0,025 + 0,05×TD)% untuk TD tinggi, kesalahan absolut dalam bar tetap perlu diperiksa cermat pada 10 bar. Latihan: hitung rasio turndown jika sel URL 40 bar disetel untuk rentang 0-8 bar.</p>
  <h4>Batas Cakupan</h4><p>Rumus akurasi spesifik bergantung pada masing-masing model pabrikan.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pembaca memverifikasi lembar data saat melakukan kalibrasi (Bab 17) dan seleksi (Bab 19). Sumber: (IEC 61298-1:2026).</p>
  <h4>Kesalahan umum</h4><p>Memakai satu model sel URL 400 bar untuk seluruh pabrik termasuk tangki bertekanan 2 bar demi keseragaman stok.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Lingkungan: Rating IP, Korosi Casing, dan Area Berbahaya</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi proteksi debu/air dan pengantar keselamatan ledakan untuk industri migas dan kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca kode IP (IP65, IP67, IP68) serta membedakan konsep proteksi area berbahaya Intrinsic Safety (Ex i) dan Flameproof (Ex d).</p>
  <h4>Poin bahasan</h4><p>Arti dua digit kode IP (debu padat vs semprotan/celupan air); konsep Ex d (menahan ledakan di dalam rumah kokoh) vs Ex i (membatasi energi listrik agar tak memicu percikan, wajib safety barrier); kesesuaian material baut/casing di atmosfer laut.</p>
  <h4>Definisi &amp; notasi</h4><p>Perlindungan lingkungan dan area berbahaya adalah spesifikasi rumah dan rangkaian transmitter agar tetap aman di lokasi basah, berdebu, atau mudah meledak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan area gas mudah meledak: zona 0/1 dengan perawatan hidup -&gt; prioritaskan Ex i; zona 1/2 tanpa barrier eksternal -&gt; Ex d (ikuti sertifikat ATEX/IECEx sah).</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter level selam di dasar bak penampungan air limbah wajib memiliki rating IP68 dan kabel tahan rendaman dengan ventilasi berfilter, bukan sekadar IP65. Latihan: sebutkan perbedaan cara pemasangan fisik kabel pada rumah Ex d dibanding Ex i.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar spesifikasi; perancangan sistem keselamatan area berbahaya wajib mengikuti standar IEC 60079 resmi dan tenaga bersertifikat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi parameter lembar data pada Bab 19B. Sumber: (IEC 61298-1:2026; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Membuka penutup rumah transmitter Ex d di area gas aktif tanpa izin kerja panas (hot work permit).</p>
  </details>
  <details>
  <summary><h3>F. Parameter Kinerja Standar Menurut IEC 61298-1:2026</h3></summary>
  <p><strong>Catatan:</strong> Acuan uji kondisi referensi untuk membandingkan kinerja transmitter secara objektif antar-merek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kondisi pengujian standar IEC 61298-1:2026 untuk mengevaluasi klaim lembar data transmitter proses.</p>
  <h4>Poin bahasan</h4><p>Kondisi referensi lingkungan (suhu ruang terkendali, kelembapan, tegangan catu nominal); perbedaan kinerja referensi vs kinerja terpasang (Total Probable Error / HPE); metodologi uji linieritas, histerisis, dan pengulangan.</p>
  <h4>Definisi &amp; notasi</h4><p>IEC 61298-1:2026 (edisi ke-3) adalah standar internasional metode evaluasi kinerja perangkat pengukuran dan kontrol proses industri secara umum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembandingan adil antar-merek menuntut penyamaan kondisi acuan (reference accuracy, suhu, waktu pemanasan, dan beban loop).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua transmitter sama-sama menulis akurasi 0,1%, tetapi merek A mencantumkannya pada rentang suhu lebar sedangkan merek B hanya pada kondisi referensi 20 °C tanpa drift; mengacu ke IEC 61298-1 membantu membongkar perbedaan tersebut. Latihan: sebutkan tiga parameter uji di luar akurasi referensi yang perlu diminta dalam dokumen tender.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan seluruh tabel pengujian spesifik pada seri IEC 61298-2 hingga 61298-4.</p>
  <h4>Keterkaitan</h4><p>Menyambung perbandingan error pada Bab 15 dan evaluasi GUM pada Bab 17. Sumber: (IEC 61298-1:2026; JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka akurasi referensi pabrikan sebagai akurasi aktual lapangan di bawah variasi suhu ±30 °C.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Transmisi Sinyal: Millivolt, Tegangan, Arus 4-20 mA, dan Protokol Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan keandalan transmisi sinyal dari level sensor mentah hingga loop arus industri dan komunikasi digital pintar.</p>
  <details>
  <summary><h3>A. Keluaran Millivolt (mV/V) Mentah dan Batas Jarak Kabel</h3></summary>
  <p><strong>Catatan:</strong> Karakteristik sensor OEM tanpa penguat internal untuk pengujian laboratorium dekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti spesifikasi sensitivitas mV/V serta menghitung drop sinyal dan kerentanan derau pada kabel panjang.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas tipikal 2-3 mV/V (strain gauge) hingga 10-30 mV/V (MEMS mentah); keharusan kabel pendek berpelindung twisted-pair; kebutuhan penguat instrumentasi eksternal.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran mV/V adalah tegangan diferensial penuh jembatan yang dinormalisasi terhadap tiap volt tegangan eksitasi (misalnya 2 mV/V × 10 V = 20 mV FS).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_FS = Sensitivitas (mV/V) × V_ex (V).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor tekanan jembatan ber-rating 2,0 mV/V dengan eksitasi 5 V hanya menghasilkan 10 mV pada tekanan penuh. Interferensi elektromagnetik 1 mV dari motor terdekat langsung menghasilkan error 10% FS. Latihan: hitung tegangan pada 40% tekanan penuh untuk sensor 3 mV/V dengan V_ex = 10 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan langsung untuk transmisi pabrik jarak ratusan meter tanpa konversi lokal ke arus atau digital.</p>
  <h4>Keterkaitan</h4><p>Menyambung perhitungan jembatan Bab 6E menuju kebutuhan pengondisian tegangan/arus pada Bab 12B-12C. Sumber: (Alciatore, 2018; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memperpanjang kabel sensor mV mentah melewati baki kabel daya 380 V.</p>
  </details>
  <details>
  <summary><h3>B. Keluaran Tegangan Standar: 0-5 V, 0-10 V, dan 0,5-4,5 V Ratiometrik</h3></summary>
  <p><strong>Catatan:</strong> Praktis untuk jarak menengah dan akuisisi mikrokontroler/PLC lokal di dalam panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keuntungan dan risiko keluaran tegangan 0-10 V dan 0,5-4,5 V ratiometrik pada transmisi kabel.</p>
  <h4>Poin bahasan</h4><p>Resistansi kabel dan arus ground loop yang menimbulkan kesalahan tegangan (ΔV = I·R); keunggulan ratiometrik 0,5-4,5 V untuk sensor otomotif/OEM berdaya 5 V (menolak variasi kecil tegangan catu); tidak cocok untuk kabel sangat panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran ratiometrik 0,5-4,5 V adalah sinyal analog yang bernilai 10%-90% dari tegangan catu (V_cc = 5 V) secara proporsional terhadap tekanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>P = P_min + [(V_out - 0,5) / 4,0] × (P_max - P_min) pada V_cc = 5,0 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor 0-10 bar dengan keluaran 0,5-4,5 V membaca 2,5 V tepat di titik tengah 5,0 bar. Jika kabel sinyal terputus dan terbaca 0 V, sistem segera mengetahui terjadinya gangguan. Latihan: hitung tekanan untuk keluaran 3,3 V pada sensor 0-16 bar 0,5-4,5 V.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan impedansi masukan ADC/PLC cukup tinggi agar tidak membebani keluaran sensor.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan peralihan menuju loop arus 4-20 mA untuk jarak jauh pada Bab 12C. Sumber: (Fraden, 2016; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran 0-10 V langsung ke pin ADC mikrokontroler 3,3 V atau 5 V tanpa pembagi tegangan.</p>
  </details>
  <details>
  <summary><h3>C. Loop Arus Industri 4-20 mA dan Perhitungan Beban Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Standar de facto transmisi jarak jauh yang kebal penurunan tegangan kabel dan derau resistif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan arus-tekanan linear serta batas resistansi beban maksimum (R_load_max) pada loop 24 V DC.</p>
  <h4>Poin bahasan</h4><p>Transmisi dua kawat (catu daya dan sinyal menyatu); kekebalan tinggi terhadap resistansi kabel selama tegangan compliance terpenuhi; kemampuan deteksi putus kabel (&lt;3,6 mA atau &gt;21 mA sesuai NAMUR NE 43); batas daya resistor beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop arus 4-20 mA adalah sistem transmisi analog di mana nilai arus konstan mewakili 0%-100% rentang ukur secara independen dari resistansi saluran hingga batas maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>P = P_min + [(I - 4) / 16] × (P_max - P_min). Batas beban: R_load_max = (V_supply - V_min_transmitter) / 0,020 A.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada catu 24 V DC dan tegangan kerja minimum transmitter 12 V DC: R_load_max = (24 - 12) / 0,020 = 600 Ω. Jika PLC memakai resistor beban presisi 250 Ω, tegangan jatuh pada 20 mA adalah 5,0 V (aman di bawah 12 V margin). Latihan: tentukan nilai arus loop pada tekanan 7,5 bar untuk transmitter 0-10 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan barrier intrinsik aktif Zener/galvanik secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep live zero Bab 11C dengan pengujian multimeter lapangan pada Bab 18. Sumber: (Alciatore, 2018; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan tegangan 24 V langsung ke input transmitter 2-kawat tanpa resistor beban seri sehingga memicu arus hubung singkat.</p>
  </details>
  <details>
  <summary><h3>D. Protokol Digital Industri: HART, IO-Link, dan Fieldbus</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan diagnostik jarak jauh, re-ranging tanpa membongkar, dan multi-variabel di atas kabel yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan fitur utama HART, IO-Link, dan I2C/SPI terhadap kebutuhan otomasi pabrik modern.</p>
  <h4>Poin bahasan</h4><p>HART (sinyal FSK digital ditumpangkan di atas analog 4-20 mA, butuh beban minimal ~250 Ω); IO-Link (komunikasi titik-ke-titik 24 V murah untuk mesin OEM); Modbus/RS-485 dan Ethernet industri untuk integrasi multi-drop.</p>
  <h4>Definisi &amp; notasi</h4><p>HART (Highway Addressable Remote Transducer) adalah protokol hibrida yang memadukan sinyal kontrol analog 4-20 mA dengan komunikasi digital dua arah untuk konfigurasi dan status kesehatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konfigurasi HART minimum membutuhkan R_loop &gt;= 250 Ω agar modem dapat membaca modulasi frekuensi digital (1.200/2.200 Hz).</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi mengubah rentang transmitter dari 0-10 bar menjadi 0-6 bar serta membaca suhu sel internal cukup dengan komunikator HART di ruang panel tanpa mematikan proses. Latihan: sebutkan dua keuntungan IO-Link dibandingkan sinyal analog 4-20 mA pada mesin pengemasan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi jaringan PROFIBUS/PROFINET atau keamanan siber OT tingkat pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kapabilitas turndown transmitter pintar pada Bab 11D. Sumber: (IEC 61298-1:2026; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan komunikator HART pada loop berbeban kurang dari 250 Ω sehingga komunikasi gagal tersambung.</p>
  </details>
  <details>
  <summary><h3>E. Perlindungan Derau EMI, Pembumian Perisai, dan Isolasi Loop</h3></summary>
  <p><strong>Catatan:</strong> Menghindari lonjakan palsu akibat motor VFD, relai, dan perbedaan potensial tanah antar panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan praktik pengkabelan aman untuk menjaga integritas sinyal tekanan dari gangguan elektromagnetik.</p>
  <h4>Poin bahasan</h4><p>Penggunaan kabel twisted-pair berperisai (STP); pembumian perisai di satu sisi saja (single-point grounding) untuk memutus ground loop; pemisahan baki kabel sinyal vs daya; penambahan surge arrestor pada instalasi luar ruangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Single-point grounding adalah teknik menghubungkan layar pelindung kabel sinyal ke bumi referensi hanya pada satu ujung (biasanya di panel PLC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak pemisah praktis kabel sinyal analog dari kabel daya AC tegangan rendah sebaiknya &gt;= 20-30 cm (atau di dalam konduit terpisah).</p>
  <h4>Contoh &amp; latihan</h4><p>Menyatukan kabel transmitter 4-20 mA sejajar dengan kabel motor pompa inverter sejauh 40 m dapat menyisipkan derau frekuensi switching yang membuat tampilan tekanan bergoyang ±0,5 bar. Latihan: jelaskan risiko menghubungkan perisai kabel ke ground di kedua ujung sekaligus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perlindungan petir struktural bangunan menurut IEC 62305.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan transmisi sinyal sebelum beralih ke batas keselamatan overrange pada Bab 13. Sumber: (Doebelin, 2003; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kabel perisai terpotong terbuka tanpa terminasi atau membumikannya pada bodi pompa sekaligus bodi panel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Overrange, Burst Pressure, dan Perlindungan Keamanan Berlebih</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan batas operasi nominal, proof/overrange pressure, dan burst pressure untuk menjaga keselamatan personel serta umur pakai sensor.</p>
  <details>
  <summary><h3>A. Tiga Batas Tekanan: Operating Range, Proof/Overrange, dan Burst</h3></summary>
  <p><strong>Catatan:</strong> Hierarki batas tekanan dari akurasi normal hingga kerusakan fisik katastropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara tepat arti operating range, proof/overrange pressure, dan burst pressure pada lembar data sensor.</p>
  <h4>Poin bahasan</h4><p>Operating/nominal range (akurasi dijamin); Proof/overrange pressure (umumnya 1,5×-2× FS, tidak rusak permanen walau sinyal jenuh); Burst pressure (umumnya &gt;= 3×-4× FS, batas hancur mekanis atau kebocoran selubung berbahaya).</p>
  <h4>Definisi &amp; notasi</h4><p>Proof pressure adalah tekanan maksimum sesaat yang dapat diterapkan tanpa menimbulkan pergeseran permanen melebihi batas spesifikasi setelah tekanan kembali ke nol, sedangkan burst pressure adalah batas tekanan pecah komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hierarki wajib: P_kerja_maks &lt;= P_nominal &lt; P_proof &lt; P_burst.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor 0-10 bar dengan proof 20 bar dan burst 40 bar tetap selamat jika lonjakan start-up pompa mencapai 15 bar, namun berisiko pecah bila katup buntu terpapar tekanan 45 bar. Latihan: sebutkan dampak jangka panjang jika sensor berulang kali dipaksa bekerja di dekat nilai proof pressure.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan perhitungan kode bejana tekan ASME Section VIII.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas luluh material Bab 4D dengan skenario proteksi lapangan pada Bab 13B-13E. Sumber: (ASME B40.100-2022; IEC 61298-1:2026).</p>
  <h4>Kesalahan umum</h4><p>Memilih sensor berdasarkan nilai burst pressure sebagai batas tekanan kerja normal.</p>
  </details>
  <details>
  <summary><h3>B. Perlindungan Overrange Satu Sisi pada Sensor Diferensial (DP)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kondisi ekstrem ketika satu sisi bertekanan penuh jalur sementara sisi lain terbuka ke atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme diafragma penyangga internal (overrange stop/diaphragm seat) pada transmitter DP.</p>
  <h4>Poin bahasan</h4><p>Profil dudukan logam berlekuk yang menopang membran saat selisih tekanan ekstrem; penggunaan fluida pengisi sebagai bantal pengaman; pentingnya katup penyeimbang (equalizing valve) pada manifold 3-valve/5-valve.</p>
  <h4>Definisi &amp; notasi</h4><p>Single-sided overrange rating adalah tekanan jalur statis maksimum yang boleh diberikan hanya ke port H atau port L saja tanpa merusak sel pengindra DP.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_single_side_safe &gt;= P_static_line_max (untuk layanan kritis).</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter DP rentang 0-30 kPa yang memantau filter pada jalur pipa 100 bar memiliki dudukan internal khusus agar jika satu sisi tiba-tiba mengosong, membran bersandar aman pada dinding logam. Latihan: urutkan langkah aman pembukaan katup manifold 3-valve saat mengoperasikan transmitter DP.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan manifold flange 5-valve untuk Custody Transfer gas alam.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti definisi DP pada Bab 2D dan tata letak pemasangan Bab 16A. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membuka katup blok sisi High secara mendadak sementara katup equalizing dalam keadaan tertutup rapat.</p>
  </details>
  <details>
  <summary><h3>C. Katup Pelindung Tekanan Lebih (Gauge Protector / Pressure Limiter)</h3></summary>
  <p><strong>Catatan:</strong> Aksesori mekanis eksternal yang menutup jalur seketika saat tekanan melonjak melampaui ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan katup pembatas tekanan mekanis dipasang di depan sensor rentang rendah.</p>
  <h4>Poin bahasan</h4><p>Mekanisme piston berpemandu pegas yang menutup otomatis saat P &gt; P_set_limiter; kegunaan saat mengukur tekanan rendah pada sistem yang terkadang mengalami lonjakan tinggi; penurunan waktu respons kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Pressure limiter (gauge saver) adalah katup penutup otomatis berbasis pegas yang mengisolasi sensor berentang kecil dari lonjakan tekanan merusak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel ambang penutupan sekitar 1,1× hingga 1,2× tekanan nominal sensor (di bawah proof pressure).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor uji kebocoran 0-2 bar dilindungi gauge saver yang disetel 2,2 bar agar tidak pecah apabila saluran udara uji 8 bar keliru dibuka operator. Latihan: bedakan fungsi gauge saver dari relief valve pembuang tekanan ke atmosfer.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan perangkat pengaman katup pelepas (PSV/PRV) pada bejana tekan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perangkat peredam kejut snubber pada Bab 14C. Sumber: (ASME B40.100-2022; EN 837-1:1996).</p>
  <h4>Kesalahan umum</h4><p>Memasang gauge saver tanpa menguji ulang titik tutupnya setelah servis cairan kental.</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan Layanan Oksigen dan Media Berbahaya (Oil-Free)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sisa oli atau gemuk mikro dapat memicu pembakaran spontan di dalam port sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur pemilihan dan penanganan sensor khusus oksigen murni serta media korosif/beracun.</p>
  <h4>Poin bahasan</h4><p>Persyaratan pembersihan bebas hidrokarbon/oli (oxygen-cleaned); larangan pemakaian pita PTFE yang terurai atau pelumas organik; kompatibilitas elastomer (Viton/PTFE/Kalrez); label khusus 'USE NO OIL'.</p>
  <h4>Definisi &amp; notasi</h4><p>Layanan bebas oli (oil-free/oxygen service) adalah standar manufaktur dan penanganan yang memastikan seluruh permukaan basah (wetted parts) bebas dari residu bahan bakar hidrokarbon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan absolut: untuk O2 bertekanan, wajib pilih sensor bertanda 'Cleaned for Oxygen Service' dengan casing solid front (EN 837-1 S3 / ASME B40.100 safety pattern).</p>
  <h4>Contoh &amp; latihan</h4><p>Satu tetes oli mesin di dalam tabung uji bertekanan oksigen 150 bar dapat menyala spontan dan meledakkan rumah pengukur tekanan seketika akibat kompresi adiabatik. Latihan: sebutkan tiga hal yang tidak boleh digunakan saat mengkalibrasi gauge oksigen.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan standar lengkap CGA G-4.1 atau ASTM G93.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan larangan cairan pengisi gliserin pada layanan oksigen di Bab 3E. Sumber: (ASME B40.100-2022; EN 837-1:1996).</p>
  <h4>Kesalahan umum</h4><p>Menguji gauge oksigen baru memakai pompa uji hidrolik beroli lalu memasangnya kembali ke tabung oksigen.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Isolasi Aman dan Pelepasan Tekanan Sebelum Pembongkaran</h3></summary>
  <p><strong>Catatan:</strong> Langkah Lockout-Tagout (LOTO) dasar untuk mencegah cedera semprotan fluida bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa pelepasan tekanan sisa (bleed/vent) sebelum melepas sensor dari pipa aktif.</p>
  <h4>Poin bahasan</h4><p>Penutupan katup isolasi proses; pembukaan katup bleed/vent perlahan untuk membuang tekanan terperangkap; verifikasi nol pada indikator lokal; APD pelindung mata/wajah; kehati-hatian terhadap fluida panas atau kimia beracun.</p>
  <h4>Definisi &amp; notasi</h4><p>Depresurisasi aman adalah pengurasan penuh tekanan terperangkap di antara katup isolasi dan membran sensor hingga setara tekanan atmosfer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan dasar: (1) isolasi proses -&gt; (2) alihkan loop kontrol ke mode manual -&gt; (3) buka bleed perlahan -&gt; (4) pastikan bacaan 0 -&gt; (5) longgarkan ulir secara bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum mengganti transmitter tekanan pada pipa air panas 10 bar, teknisi menutup katup isolasi, membuka katup buang ke saluran aman, dan menunggu hingga tidak ada uap keluar serta suhu mendingin. Latihan: mengapa ulir sensor tidak boleh dilepas langsung begitu katup isolasi ditutup tanpa katup vent?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur hot-tapping pipa bertekanan aktif.</p>
  <h4>Keterkaitan</h4><p>Menutup bab keamanan dan langsung diterapkan pada pemeliharaan lapangan Bab 18. Sumber: (Doebelin, 2003; ASME B40.100-2022).</p>
  <h4>Kesalahan umum</h4><p>Melepaskan baut atau ulir sensor bertekanan sisa langsung sambil berdiri tepat di garis semburan port.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Efek Dinamis, Respons Frekuensi, dan Peredaman Pulsasi Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelaah perilaku transien diafragma, resonansi rongga pipa kapiler (organ-pipe effect), serta penggunaan snubber untuk meredam pulsasi pompa.</p>
  <details>
  <summary><h3>A. Model Orde Dua Diafragma dan Frekuensi Resonansi Alami</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi batas frekuensi atas sebelum amplitudo pembacaan melonjak akibat resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kekakuan diafragma dan massa efektifnya terhadap frekuensi alami tak teredam (f_n).</p>
  <h4>Poin bahasan</h4><p>Model pegas-massa-peredam (ω_n = √(k/m_eff)); zona operasi datar (&lt; 0,2 f_n); lonjakan resonansi di dekat f_n saat redaman rendah; perbedaan besar antara diafragma baja besar vs die silikon MEMS mungil.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi resonansi alami (f_n) adalah frekuensi getaran bebas membran sensor yang membatasi seberapa cepat sinyal tekanan dinamis dapat diikuti tanpa distorsi amplitudo.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_n = [1 / (2π)] × √(k_eff / m_eff). Batas bandwidth akurat (±5%) umumnya &lt;= 0,2 × f_n untuk redaman ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Die piezoresistif MEMS kecil memiliki f_n ratusan kHz sehingga mudah menangkap fluktuasi milidetik, sedangkan tabung Bourdon besar memiliki frekuensi kerja rendah di bawah beberapa Hz. Latihan: sebutkan dampak menambah ketebalan diafragma terhadap f_n dan sensitivitas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis modal 3D elemen hingga untuk geometri rumah sensor kompleks.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep kecepatan respons sensor piezoelektrik Bab 9E. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sensor berakurasi statis 0,05% otomatis mampu melacak pulsasi 500 Hz secara akurat.</p>
  </details>
  <details>
  <summary><h3>B. Efek Rongga Udara dan Panjang Pipa Impulse (Resonansi Helmholtz)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa pemasangan sensor di ujung pipa panjang dapat mendistorsi sinyal cepat jauh di bawah f_n sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana volume mati di depan membran dan pipa sambungan panjang menurunkan bandwidth sistem.</p>
  <h4>Poin bahasan</h4><p>Efek kolom fluida panjang bertindak sebagai resonator; perbedaan drastis antara fluida cair inkompresibel yang terbebas dari gelembung vs cairan berisi udara terperangkap (penurunan modulus bulk tajam); keunggulan pemasangan flush-mounted untuk tekanan dinamis.</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi saluran impulse adalah osilasi akustik kolom fluida di dalam tabung penghubung antara titik tap pipa dan membran sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan frekuensi fundamental pipa tertutup satu ujung: f_1 ≈ c / (4 × L), dengan c kecepatan suara dalam fluida dan L panjang pipa impulse.</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran udara sepanjang 0,5 m (c ≈ 343 m/s) memunculkan resonansi akustik pertama sekitar 171 Hz yang dapat merusak pembacaan fluktuasi mesin di atas 30 Hz. Latihan: hitung f_1 untuk pipa berisi udara sepanjang 1,0 m.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan gesekan kental dinding pipa pada diameter kapiler sangat kecil.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar teknis mengapa sensor dinamis dipasang rata dinding (flush) pada Bab 16A. Sumber: (Doebelin, 2003; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor tekanan cepat di ujung pipa siphon panjang lalu menyalahkan sensor ketika muncul osilasi palsu.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan Snubber, Restrictor, dan Filter Mekanik Pulsasi</h3></summary>
  <p><strong>Catatan:</strong> Melindungi pengukur mekanik dan transmitter kontrol dari pukulan tekanan pompa torak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis pressure snubber (pori sinter, piston, atau jarum) sesuai viskositas fluida dan risiko penyumbatan.</p>
  <h4>Poin bahasan</h4><p>Cara kerja hambatan aliran mikro sebagai filter low-pass hidrolik/pneumatik; sintered porous metal (bagus untuk gas/cairan bersih); piston/needle snubber (dapat disesuaikan, lebih tahan kotoran ringan); risiko penyumbatan yang membuat sensor tampak macet.</p>
  <h4>Definisi &amp; notasi</h4><p>Pressure snubber adalah elemen pembatas aliran yang dipasang di antara pipa proses dan sensor untuk meredam puncak pulsasi cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Efek peredaman meningkat seiring turunnya ukuran pori atau bukaan jarum, menghasilkan konstanta waktu respons τ_hidrolik yang lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada saluran keluar pompa diafragma industri yang berdenyut kuat 3 kali per detik, pemasangan snubber logam sinter membuat pembacaan gauge stabil dan mudah diamati tanpa mematahkan mekanisme jarum. Latihan: sebutkan kerugian memasang snubber pori halus pada jalur oli berat atau bubur slurry.</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh dipasang jika tujuan utama adalah merekam lonjakan water hammer atau tekanan pembakaran.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peredaman cairan pengisi casing pada Bab 3E dan troubleshooting macet pada Bab 18. Sumber: (ASME B40.100-2022; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan snubber jarum hingga tertutup rapat sehingga sensor membeku pada satu angka tekanan.</p>
  </details>
  <details>
  <summary><h3>D. Filter Elektronik Low-Pass dan Damping Digital Transmitter</h3></summary>
  <p><strong>Catatan:</strong> Menghaluskan fluktuasi tampilan tanpa mengorbankan kesadaran terhadap lonjakan bahaya nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetel waktu damping elektronik transmitter secara proporsional terhadap kebutuhan loop kontrol.</p>
  <h4>Poin bahasan</h4><p>Damping orde satu (misalnya 0,1-30 detik); trade-off antara tampilan tenang dan keterlambatan tanggapan loop PID; bahaya damping terlalu tinggi yang menyamarkan alarm tekanan rendah/tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Damping elektronik adalah penapisan digital rata-rata bergerak atau RC orde satu di dalam transmitter untuk menghaluskan derau sinyal keluaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencapai 95% nilai tangga baru, diperlukan sekitar 3 × τ_damping.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyetel damping 10 detik pada pompa pengaman bertekanan tinggi membuat perubahan mendadak baru terlihat 95% setelah 30 detik, jauh terlambat untuk mematikan pompa. Latihan: tentukan damping wajar untuk tampilan level tangki lambat vs kontrol tekanan kompresor cepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rancangan filter digital FIR/IIR tingkat kode DSP.</p>
  <h4>Keterkaitan</h4><p>Menyambung konfigurasi HART (Bab 12D) dan diagnosis pembacaan lamban (Bab 18). Sumber: (IEC 61298-1:2026; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memakai damping tinggi (15-30 detik) untuk menutupi masalah kavitasi atau kontrol PID yang tidak stabil.</p>
  </details>
  <details>
  <summary><h3>E. Fenomena Water Hammer dan Lonjakan Tekanan Katup Cepat</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan besarnya lonjakan kejut fluida saat aliran pipa mendadak berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung orde besar lonjakan tekanan Joukowsky akibat penutupan katup cepat untuk pemilihan rating sensor.</p>
  <h4>Poin bahasan</h4><p>Energi kinetik aliran yang berubah menjadi gelombang tekanan; persamaan Joukowsky ΔP = ρ·c·Δv; penutupan katup bertahap vs seketika; implikasi terhadap pemilihan proof pressure sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Water hammer (pukulan air) adalah gelombang lonjakan tekanan transien besar yang merambat di dalam pipa akibat perubahan kecepatan aliran yang sangat cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔP_maks = ρ × c × Δv (untuk penutupan katup lebih cepat dari 2L/c).</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran air (ρ = 1.000 kg/m³, c ≈ 1.200 m/s dalam pipa baja) yang melaju 2 m/s dan dihentikan seketika memicu lonjakan ΔP ≈ 2,4 MPa = 24 bar di atas tekanan kerja normal. Latihan: hitung ΔP untuk kecepatan aliran 1,5 m/s dengan c = 1.000 m/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi metode karakteristik penuh jaringan perpipaan bercabang.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan penyebab utama rusaknya diafragma akibat melebihi burst pressure Bab 13A. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor 0-10 bar tanpa perlindungan atau rating proof tinggi di hulu katup solenoid yang menutup cepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Histerisis, Non-Linearitas, Repeatability, dan Temperatur Drift</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah seluruh komponen kesalahan statis yang menentukan ketidakpastian intrinsik sensor tekanan.</p>
  <details>
  <summary><h3>A. Non-Linearitas: BFSL vs Terminal-Based Straight Line</h3></summary>
  <p><strong>Catatan:</strong> Dua cara berbeda menghitung garis lurus acuan yang dapat membuat lembar data tampak berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan metode Best-Fit Straight Line (BFSL) dan Terminal-Based (End-Point) saat membaca spesifikasi non-linearitas.</p>
  <h4>Poin bahasan</h4><p>Kurva respons melengkung sensor; garis lurus melalui titik (0%, 100%) vs garis regresi optimal; fakta bahwa nilai error BFSL umumnya hampir setengah dari nilai Terminal-Based untuk kurva yang sama; pentingnya memeriksa basis definisi saat membandingkan merek.</p>
  <h4>Definisi &amp; notasi</h4><p>Non-linearitas adalah penyimpangan maksimum kurva kalibrasi aktual dari garis lurus referensi yang dinyatakan sebagai persen span penuh (% FS).</p>
  <h4>Rumus &amp; prosedur</h4><p>Non-linearitas (%) = (ΔP_dev_maks / Span_FS) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor dengan kurva lengkung yang memiliki galat 0,2% FS terhadap garis lurus Terminal-Based dapat diiklankan hanya 0,1% FS menurut metode BFSL. Latihan: jelaskan mengapa metode BFSL sering lebih rendah daripada metode Terminal-Based.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fitting polinomial spline tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan kesalahan gabungan (Bab 15D) dan perbandingan standar IEC 61298-1 (Bab 11F). Sumber: (Bentley, 2005; IEC 61298-1:2026).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka BFSL milik merek A secara langsung terhadap angka Terminal-Based milik merek B.</p>
  </details>
  <details>
  <summary><h3>B. Histerisis Mekanik dan Pengulangan (Repeatability)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan arah siklus naik-turun tekanan dibandingkan penyebaran acak pembacaan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kesalahan histerisis dari kesalahan repeatability serta mengidentifikasi penyebab fisisnya.</p>
  <h4>Poin bahasan</h4><p>Kurva naik (upscale) vs turun (downscale); sumber histerisis (gesekan mekanik, relaksasi lem perekat, deformasi mikro elastomer); repeatability sebagai batas sebaran untuk arah siklus yang sama; keunggulan silikon kristal tunggal (histerisis sangat rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>Histerisis adalah selisih maksimum pembacaan pada nilai tekanan yang sama ketika didekati dari arah naik dibanding arah turun; repeatability adalah kedekatan hasil antar pengukuran berulang pada kondisi dan arah yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Histerisis (%) = [max(|P_naik - P_turun|) / Span_FS] × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada siklus naik-turun 0-10 bar, titik 5 bar terbaca 5,02 bar saat naik dan 5,06 bar saat turun, sehingga histerisis bernilai 0,04 bar (0,4% FS). Latihan: mengapa repeatability buruk jauh lebih sulit dikoreksi dengan kalibrasi perangkat lunak dibandingkan non-linearitas?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas histerisis magnetik atau sakelar deadband (Bab 11B).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat perekat Bab 5D ke evaluasi ketidakpastian Tipe A Bab 17. Sumber: (Doebelin, 2003; JCGM 200:2012).</p>
  <h4>Kesalahan umum</h4><p>Melakukan kalibrasi hanya pada arah tekanan naik sehingga histerisis tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>C. Temperatur Drift: Zero Thermal Error dan Span Thermal Error</h3></summary>
  <p><strong>Catatan:</strong> Kontributor error terbesar pada instalasi luar ruangan atau dekat peralatan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kesalahan tambahan akibat perubahan suhu ambien dari suhu referensi kalibrasi (biasanya 20-25 °C).</p>
  <h4>Poin bahasan</h4><p>Spesifikasi koefisien suhu nol (TC_zero) dan rentang (TC_span) dalam % FS/°C atau % FS/10 °C; sifat gabungan dengan selisih suhu ΔT = |T_operasi - T_ref|; dominasi drift suhu dibanding akurasi referensi pada banyak sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Temperatur drift adalah pergeseran sistematis titik nol dan kemiringan keluaran sensor ketika suhu lingkungan atau media menyimpang dari suhu acuan kalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_temp (%) = (TC_zero + TC_span) × ΔT (estimasi terburuk linear) atau digabung secara RSS bila independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor 0-10 bar dengan akurasi ruang 0,1% FS dan drift suhu 0,01% FS/°C yang bekerja pada selisih suhu ΔT = 15 °C mengalami tambahan batas galat 0,15% FS (0,015 bar), lebih besar daripada akurasi ruangnya sendiri. Latihan: hitung galat suhu bila ΔT mencapai 40 °C.</p>
  <h4>Batas Cakupan</h4><p>Berlaku di dalam rentang suhu terkompensasi (compensated temperature range) yang tertera di lembar data.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan langsung mengapa kontribusi suhu mendominasi anggaran GUM pada Bab 17C. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Membaca batas suhu operasi (-40 hingga +125 °C) seolah-olah seluruh rentang tersebut terkompensasi penuh secara akurat.</p>
  </details>
  <details>
  <summary><h3>D. Akurasi Gabungan (Static Accuracy) vs Total Error Band (TEB)</h3></summary>
  <p><strong>Catatan:</strong> Menilai kinerja terburuk menyeluruh dalam satu angka realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kombinasi Root-Sum-Square (RSS) terhadap Total Error Band (TEB) yang sudah mencakup seluruh faktor.</p>
  <h4>Poin bahasan</h4><p>Akurasi statik (RSS non-linearitas + histerisis + repeatability pada suhu ruang); Total Error Band (mencakup non-linearitas, histerisis, repeatability, zero/span offset, dan seluruh rentang suhu terkompensasi); kewaspadaan terhadap klaim pemasaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Total Error Band (TEB) adalah selubung kesalahan maksimum total sensor terhadap tekanan sebenarnya melintasi seluruh rentang tekanan dan suhu terkompensasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Akurasi_RSS = √(e_lin² + e_hist² + e_rep²). Sedangkan TEB umumnya dinyatakan langsung sebagai ±% FS.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika e_lin = 0,15%, e_hist = 0,10%, dan e_rep = 0,05%, maka Akurasi_RSS = √(0,0225 + 0,01 + 0,0025) = 0,187% FS pada suhu ruang. Jika drift suhu tidak ditambahkan, pengguna akan terlalu optimistis di lapangan. Latihan: jelaskan keunggulan spesifikasi TEB bagi perancang sistem.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan anggaran ketidakpastian formal GUM (Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca mengevaluasi spesifikasi lembar data pada Bab 19B. Sumber: (IEC 61298-1:2026; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan komponen akurasi secara sembarangan atau mengira akurasi RSS sudah mencakup perubahan suhu ekstrem.</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas Jangka Panjang (Long-Term Drift) dan Efek Penuaan</h3></summary>
  <p><strong>Catatan:</strong> Mengapa jadwal rekalibrasi berkala wajib ditetapkan bahkan untuk sensor digital modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan pergeseran jangka panjang tahunan dan dampaknya pada penentuan interval kalibrasi.</p>
  <h4>Poin bahasan</h4><p>Relaksasi tegangan sisa diafragma, penuaan resistor/perekat, serta perubahan kecil volume fluida pengisi; satuan tipikal % URL per tahun atau % FS per 5 tahun; cara membaca drift terhadap rasio turndown.</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas jangka panjang (long-term drift) adalah perubahan perlahan pembacaan sensor pada kondisi referensi konstan seiring berlalunya waktu operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_drift(t) ≈ spes_drift_tahunan × t (estimasi konservatif untuk perencanaan interval kalibrasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter proses dengan drift 0,05% FS per tahun yang belum dikalibrasi selama 3 tahun perlu memperhitungkan cadangan kesalahan sekitar 0,15% FS (0,015 bar pada rentang 10 bar). Latihan: tentukan batas interval kalibrasi ulang bila proses menuntut kesalahan total tidak melebihi 0,5% FS.</p>
  <h4>Batas Cakupan</h4><p>Drift dapat dipercepat drastis oleh lonjakan suhu atau tekanan di atas batas nominal.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung pada perencanaan interval kalibrasi Bab 17. Sumber: (IEC 61298-1:2026; JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Menganggap transmitter digital baru bebas dari kebutuhan verifikasi berkala seumur hidup.</p>
  </details>
  <details>
  <summary><h3>F. Posisi Pemasangan (Mounting Effect) dan Torsi Pengencangan</h3></summary>
  <p><strong>Catatan:</strong> Pergeseran titik nol akibat gravitasi internal minyak pengisi dan stres ulir mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi pergeseran titik nol akibat orientasi pemasangan berbeda dari saat kalibrasi pabrik.</p>
  <h4>Poin bahasan</h4><p>Berat kolom minyak pengisi internal saat transmitter dimiringkan 90° (paling terasa pada rentang tekanan rendah &lt;100 mbar); distorsi ulir bodi akibat pengencangan torsi berlebih pada sensor kompak; prosedur zero-trim pasca pemasangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Mounting position effect adalah pergeseran titik nol akibat gaya gravitasi internal fluida pengisi maupun tegangan pemasangan casing saat orientasi sensor berubah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koreksi nol pasca-instalasi: jalankan re-zero (zero-trim) saat kedua port terpapar tekanan referensi atmosfer aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter DP rentang 0-25 mbar yang dikalibrasi vertikal di bangku uji dapat bergeser nol sekitar 0,3-0,5 mbar ketika dipasang miring 90° di dinding panel. Latihan: kapan zero-trim boleh dilakukan vs kapan span-trim harus dilakukan?</p>
  <h4>Batas Cakupan</h4><p>Zero-trim hanya menggeser offset titik nol, tidak memperbaiki kerusakan kemiringan span.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan error statis menuju teknik instalasi fisik pada Bab 16. Sumber: (IEC 61298-1:2026; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menekan tombol zero-trim saat pipa proses masih menyimpan tekanan sisa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pemasangan Proses, Koreksi Elevation Head, dan Segel Diafragma</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan teori sensor ke praktik perpipaan lapangan, orientasi lubang tap, koreksi tinggi kolom cairan, dan perlindungan media ekstrem.</p>
  <details>
  <summary><h3>A. Lokasi Tap Pipa: Gas, Cairan, Uap, dan Pipa Siphon</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kantong udara pada jalur cairan dan mencegah uap panas langsung menyentuh membran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan orientasi pemasangan lubang tap proses yang benar untuk layanan gas, cairan, dan uap air.</p>
  <h4>Poin bahasan</h4><p>Gas: tap di bagian atas pipa (12 jam) agar kondensat mengalir balik ke pipa; Cairan: tap di samping (3 atau 9 jam) agar sedimen jatuh ke bawah dan gelembung gas tidak terjebak; Uap: pemasangan pipa siphon/pigtail berisi air dingin sebagai bantal termal pelindung.</p>
  <h4>Definisi &amp; notasi</h4><p>Pipa siphon (loop/pigtail) adalah lekukan pipa melingkar yang menahan kondensat air dingin di depan sensor agar uap jenuh bersuhu tinggi tidak merusak membran atau elektronika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan dasar orientasi tap: Gas -&gt; atas (12 jam); Cairan -&gt; samping (3/9 jam); Uap -&gt; wajib siphon/kondensat terisi air sebelum dijalankan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tap cairan diletakkan di bagian bawah (6 jam), pasir dan karat menumpuk di dalam port sensor hingga tersumbat; jika diletakkan di atas (12 jam), kantong udara mengurangi keakuratan dinamis. Latihan: gambar posisi pemasangan transmitter untuk pipa gas basah dan pipa uap 160 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemanasan kabel pipa (heat tracing) untuk iklim sub-nol secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan batas suhu MEMS Bab 7F dan gangguan rongga gas Bab 14B. Sumber: (Doebelin, 2003; ASME B40.100-2022).</p>
  <h4>Kesalahan umum</h4><p>Memasang gauge atau transmitter langsung pada pipa uap panas tanpa pipa siphon berisi air.</p>
  </details>
  <details>
  <summary><h3>B. Koreksi Elevation Head pada Pengukuran Tekanan Cairan</h3></summary>
  <p><strong>Catatan:</strong> Mengompensasi selisih ketinggian vertikal antara titik tap pipa dan lokasi pemasangan transmitter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koreksi offset elevation head (ΔP = ρ·g·Δh) ketika transmitter diletakkan di bawah atau di atas titik tap.</p>
  <h4>Poin bahasan</h4><p>Tanda positif (+ρ·g·h) saat transmitter lebih rendah dari titik tap (beban kolom cairan tambahan menekan sensor); tanda negatif (-ρ·g·h) saat lebih tinggi; pemanfaatan fitur LRV/URV offset atau zero suppression/elevation pada transmitter.</p>
  <h4>Definisi &amp; notasi</h4><p>Elevation head adalah tekanan hidrostatis statis yang timbul pada jalur pipa impulse akibat perbedaan elevasi vertikal antara titik tap proses dan diafragma sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_koreksi = P_terbaca - (ρ_fluida × g × Δh), dengan Δh positif bila sensor di bawah tap.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter yang dipasang 2,5 m di bawah titik tap pipa air menerima tambahan tekanan hidrostatis sebesar 1.000 × 9,80665 × 2,5 = 24,52 kPa (0,2452 bar). Tanpa koreksi nol, pembacaan akan selalu ketinggian 0,2452 bar. Latihan: hitung koreksi jika sensor dipasang 1,8 m di bawah tangki minyak (ρ = 850 kg/m³).</p>
  <h4>Batas Cakupan</h4><p>Perubahan suhu ambien di sepanjang pipa impulse yang mengubah densitas fluida akan menyebabkan sedikit drift residual.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung persamaan hidrostatis Bab 1C pada konfigurasi lapangan transmitter Bab 11. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak lurus miring pipa impulse alih-alih beda ketinggian vertikal murni.</p>
  </details>
  <details>
  <summary><h3>C. Segel Diafragma (Chemical Seal) dan Pipa Kapiler</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi sensor dari fluida korosif, kental, mudah membeku, atau bersuhu sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tipe segel diafragma dan fluida pengisi kapiler berdasarkan suhu proses serta waktu respons.</p>
  <h4>Poin bahasan</h4><p>Segel membran berlapis PTFE, Hastelloy, atau Tantalum; sambungan langsung (direct mount) vs remote via kapiler berlapis baja fleksibel; efek suhu ambien pada pemuaian oli kapiler yang menggeser bacaan; kenaikan waktu respons akibat viskositas oli dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Segel diafragma (diaphragm seal) adalah pemisah mekanis berisi fluida pengisi inert yang melindungi port sensor dari kontak langsung dengan media agresif atau bersuhu ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih fluida pengisi berdasarkan suhu proses minimum-maksimum serta kecocokan industri (misalnya oli food-grade untuk makanan/farmasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran tekanan pada saluran bubur kertas atau asam sulfat pekat memakai segel flush-diaphragm agar tidak terjadi penyumbatan maupun korosi pada lubang ulir sempit. Latihan: sebutkan dampak panjang kapiler berlebih terhadap kesalahan suhu ambien.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan ekspansi termal volumetrik detail untuk masing-masing merek oli kapiler.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip membran bergelombang Bab 4E menuju keandalan operasional Bab 18. Sumber: (ASME B40.100-2022; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memotong atau menekuk tajam pipa kapiler segel diafragma sehingga oli bocor dan transmitter rusak total.</p>
  </details>
  <details>
  <summary><h3>D. Koneksi Ulir dan Flange: NPT, BSP/G, Metric, dan Kebersihan Ulir</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kebocoran dan kerusakan ulir akibat mencampur standar Amerika (tirus) dan Eropa (paralel).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme penyegelan ulir NPT (tirus), BSPT, BSPP/G (paralel dengan gasket), dan koneksi sanitary tri-clamp.</p>
  <h4>Poin bahasan</h4><p>NPT (sudut 60°, tirus, disegel dengan pita PTFE/sealant pada ulir); G/BSPP (sudut 55°, paralel, disegel oleh O-ring/bonded seal washer di muka bahu); bahaya mencampur NPT dan BSPT; koneksi higienis flush tri-clamp tanpa celah bakteri.</p>
  <h4>Definisi &amp; notasi</h4><p>Sambungan proses mekanis adalah antarmuka ulir atau flange yang menahan tekanan dan mencegah kebocoran media di sekitar port sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah memasang pita PTFE di ujung depan ulir NPT (cegah serpihan menyumbat port sensor); gunakan torsi sesuai ukuran dan material.</p>
  <h4>Contoh &amp; latihan</h4><p>Memaksa memasukkan sensor ulir G1/2 paralel ke port 1/2 NPT tirus dapat menyebabkan ulir mengikat semu, bocor pada tekanan tinggi, dan merusak ulir manifold secara permanen. Latihan: sebutkan tempat penyegelan utama pada sambungan BSPP/G.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar torsi baut flange kelas ANSI 150-2500 secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi standar koneksi vakum KF/CF pada Bab 10E. Sumber: (EN 837-1:1996; ASME B40.100-2022).</p>
  <h4>Kesalahan umum</h4><p>Melilit pita PTFE melampaui ujung ulir pertama hingga potongan pita terlepas masuk ke lubang kapiler sensor.</p>
  </details>
  <details>
  <summary><h3>E. Peredaman Getaran Pipa dan Pemasangan Bracket Remote</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan elektronika transmitter dari getaran kuat pompa dan panas konduksi pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teknik pemasangan terpisah (remote mounting) untuk memperpanjang umur komponen elektronik sensor.</p>
  <h4>Poin bahasan</h4><p>Pemasangan bracket pada tiang kaku terpisah dari pipa bergetar; penggunaan selang fleksibel bertekanan tinggi atau koil pipa impulse; menjaga suhu kepala elektronik tetap di bawah batas maksimum lembar data (umumnya &lt;85 °C).</p>
  <h4>Definisi &amp; notasi</h4><p>Remote mounting adalah pemasangan bodi utama transmitter di struktur stabil yang terpisah dari titik tap pipa bergetar atau panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika suhu pipa &gt; batas suhu ambien elektronik atau getaran melebihi spesifikasi g-RMS, pindahkan transmitter ke bracket terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada saluran keluar kompresor sekrup bergetar hebat, memindahkan transmitter ke dinding penyangga dengan pipa koil kecil menurunkan kegagalan solder papan PCB secara drastis. Latihan: sebutkan dua keuntungan memisahkan transmitter dari pipa panas 140 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan isolator seismik struktural gedung.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan pemasangan proses dan mengantar ke prosedur kalibrasi GUM pada Bab 17. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menggantung transmitter berat hanya pada satu pipa impulse kecil yang mudah patah akibat kelelahan getaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kalibrasi dan Anggaran Ketidakpastian GUM pada Pengukuran Tekanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan standar referensi kalibrasi tekanan dan menyusun anggaran ketidakpastian penuh menurut pedoman internasional JCGM 100:2008 (GUM).</p>
  <details>
  <summary><h3>A. Peralatan Standar Kalibrasi: Deadweight Tester dan Calibrator Digital</h3></summary>
  <p><strong>Catatan:</strong> Keterlacakan metrologi dari standar primer beban-luas menuju kalibrator lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan prinsip kerja Deadweight Tester (DWT) piston-silinder terhadap digital pressure calibrator berbasis modul referensi.</p>
  <h4>Poin bahasan</h4><p>DWT membangkitkan tekanan standar dari gaya gravitasi massa terkalibrasi di atas luas piston efektif (P = m·g / A_eff); koreksi gravitasi lokal dan buoyancy udara pada DWT; kemudahan portabilitas pompa tangan + calibrator digital untuk lapangan; rasio TUR minimal 4:1.</p>
  <h4>Definisi &amp; notasi</h4><p>Deadweight Tester (DWT) adalah standar primer/sekunder tekanan yang menghasilkan tekanan referensi akurat tinggi menggunakan himpunan anak timbangan presisi di atas piston yang berputar bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_DWT = (m × g_lokal) / A_eff (sebelum koreksi kecil suhu/buoyancy).</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi transmitter 0,1% FS sebaiknya menggunakan standar referensi berakurasi minimal 0,025% FS (rasio TUR 4:1) seperti modul referensi digital presisi atau DWT terkalibrasi. Latihan: jelaskan alasan piston pada DWT harus diputar selama pembacaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi elastisitas deformasi piston bertekanan ultra-tinggi (&gt;100 MPa).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip P = F/A Bab 1A ke ketertelusuran metrologi internasional. Sumber: (JCGM 200:2012; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi transmitter berakurasi tinggi memakai pengukur analog Grade A yang akurasinya justru lebih buruk.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Kalibrasi 5-Titik Naik-Turun (As-Found dan As-Left)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap offset, non-linearitas, dan histerisis dalam satu urutan uji sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan uji kalibrasi 5-titik (0%, 25%, 50%, 75%, 100%) naik dan turun serta mendokumentasikan data as-found dan as-left.</p>
  <h4>Poin bahasan</h4><p>Stabilisasi suhu sebelum pengujian; pemeriksaan kebocoran jalur uji sebelum membaca titik pertama; pencatatan data awal (as-found) sebelum penyetelan; siklus naik dan turun penuh; penyesuaian zero/span dan pengujian ulang (as-left).</p>
  <h4>Definisi &amp; notasi</h4><p>Data as-found adalah hasil pembacaan instrumen sebelum dilakukan penyetelan ulang, sedangkan data as-left adalah hasil setelah penyetelan/perbaikan selesai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Titik uji standar 5-titik untuk 0-10 bar: 0,0; 2,5; 5,0; 7,5; 10,0 bar (naik) dan 10,0; 7,5; 5,0; 2,5; 0,0 bar (turun).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kalibrasi transmitter 0-10 bar, ditemukan pergeseran as-found +0,06 bar di seluruh titik (kesalahan zero murni). Setelah zero-trim, seluruh titik as-left berada di dalam batas ±0,01 bar. Latihan: susun tabel pencatatan kalibrasi 5-titik naik-turun beserta kolom sinyal mA ideal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas otomatisasi perangkat lunak kalibrasi pabrik.</p>
  <h4>Keterkaitan</h4><p>Mengukur langsung parameter non-linearitas dan histerisis yang dibahas pada Bab 15A-15B. Sumber: (IEC 61298-1:2026; JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Langsung menekan tombol zero-trim sebelum mencatat nilai as-found sehingga riwayat drift sensor hilang.</p>
  </details>
  <details>
  <summary><h3>C. Anggaran Ketidakpastian GUM Transmitter 0-10 Bar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ketidakpastian baku gabungan dan diperluas secara terverifikasi langkah demi langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun anggaran ketidakpastian Tipe A dan Tipe B menurut JCGM 100:2008 untuk transmitter tekanan industri.</p>
  <h4>Poin bahasan</h4><p>Konversi batas persegi panjang (a/√3) untuk akurasi, drift tahunan, dan efek suhu; ketidakpastian Tipe A dari pengulangan; kombinasi akar jumlah kuadrat (u_c); faktor cakupan k = 2 (~95% tingkat kepercayaan); identifikasi penyumbang dominan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian diperluas (U) adalah rentang di sekitar hasil ukur yang diyakini memuat nilai benar dengan tingkat kepercayaan tertentu: U = k × u_c.</p>
  <h4>Rumus &amp; prosedur</h4><p>u_c = √(u_acc² + u_drift² + u_temp² + u_rep²); U = 2 × u_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk transmitter 0-10 bar dengan akurasi 0,1% FS (a = 0,010 bar -&gt; u_acc = 0,00577 bar), drift 0,05% FS (a = 0,005 bar -&gt; u_dr = 0,00289 bar), efek suhu 0,01%/°C × 15 °C (a = 0,015 bar -&gt; u_t = 0,00866 bar), dan pengulangan u_rep = 0,00300 bar: diperoleh u_c = 0,01121 bar dan U(k=2) = 0,0224 bar (kontribusi varians: suhu 59,7%, akurasi 26,5%, pengulangan 7,2%, drift 6,6%). Latihan: hitung penurunan U bila ruang operasi dijaga sehingga ΔT turun menjadi 5 °C.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan semua sumber ketidakpastian tidak saling berkorelasi (koefisien korelasi = 0).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan secara kuantitatif mengapa kontrol suhu (Bab 15C) berdampak jauh lebih besar daripada membeli sensor sedikit lebih mahal. Sumber: (JCGM 100:2008; JCGM 200:2012).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan batas akurasi ruang dengan efek suhu tanpa membagi distribusi persegi panjang dengan √3.</p>
  </details>
  <details>
  <summary><h3>D. Membaca Sertifikat Kalibrasi dan Penentuan Interval Ulang</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kelengkapan dokumen kalibrasi terakreditasi ISO/IEC 17025.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa elemen wajib sertifikat kalibrasi serta menentukan interval rekalibrasi berbasis bukti drift.</p>
  <h4>Poin bahasan</h4><p>Identitas alat dan nomor seri; kondisi lingkungan saat uji; tabel as-found/as-left lengkap beserta ketidakpastian diperluas U; pernyataan keterlacakan standar acuan; penyesuaian interval kalibrasi (diperpanjang bila stabil, diperpendek bila sering keluar toleransi).</p>
  <h4>Definisi &amp; notasi</h4><p>Interval kalibrasi adalah jangka waktu maksimum antar kalibrasi berturut-turut untuk memastikan probabilitas alat masih berada dalam batas toleransi tetap tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keputusan penerimaan (guard band): hasil dapat dinyatakan LULUS jika |Error| + U &lt;= Toleransi_Proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika proses menuntut toleransi ±0,050 bar, pembacaan error +0,035 bar dengan U = 0,0224 bar berada di zona abu-abu (0,0574 &gt; 0,050 bar) dan perlu dikoreksi atau dijadwalkan ulang lebih sering. Latihan: sebutkan empat informasi penting yang wajib ada pada sertifikat kalibrasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit manajemen mutu laboratorium ISO/IEC 17025 secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menyambung catatan drift jangka panjang Bab 15E ke pemeliharaan preventif Bab 18. Sumber: (JCGM 100:2008; JCGM 200:2012).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan sertifikat kalibrasi di laci tanpa pernah meninjau nilai error dan ketidakpastiannya.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Uji Bangku vs Verifikasi Lapangan Tanpa Bongkar</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan praktis antara kepastian metrologi dan biaya waktu henti pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan cukup dilakukan verifikasi titik nol/perbandingan lapangan versus kalibrasi penuh di laboratorium.</p>
  <h4>Poin bahasan</h4><p>Uji perbandingan in-situ dengan gauge uji referensi di port tee; verifikasi loop arus 4-20 mA dengan multimeter seri; pemeriksaan titik nol saat penghentian proses; keharusan melepas dan menguji penuh jika ditemukan anomali.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi lapangan (field check) adalah pemeriksaan cepat keterkelolaan sensor tanpa pembongkaran penuh untuk mendeteksi kegagalan kasar atau pergeseran besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika |P_uji - P_sensor| &gt; batas_peringatan (misalnya 0,7 × Toleransi), jadwalkan pembongkaran untuk kalibrasi 5-titik penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi menghubungkan calibrator saku ke port bleed transmitter selama pompa berhenti singkat; bila beda bacaan hanya 0,01 bar terhadap batas 0,10 bar, alat dinyatakan layak lanjut operasi tanpa downtime lama. Latihan: sebutkan dua keterbatasan verifikasi in-situ dibanding kalibrasi 5-titik.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi satu titik tidak dapat mendeteksi non-linearitas di tengah rentang.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung menuju diagnostik gangguan lapangan pada Bab 18. Sumber: (IEC 61298-1:2026; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Mengganti kalibrasi periodik penuh hanya dengan cek titik nol atmosfer selamanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Diagnostik Gangguan Lapangan dan Pemeliharaan Sensor Tekanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan langkah pemecahan masalah praktis saat sensor membeku, bergeser nol, mengeluarkan sinyal tidak masuk akal, atau bocor.</p>
  <details>
  <summary><h3>A. Matriks Gejala Gangguan: Nol Macet, Jenuh 20 mA, dan &lt;3,6 mA</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kode diagnostik arus loop secara cepat untuk memisahkan masalah proses dari kerusakan sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan sinyal arus anomali (&lt;3,6 mA, 4,0 mA konstan, 20,0 mA konstan, &gt;21 mA) ke dalam kemungkinan akar masalah.</p>
  <h4>Poin bahasan</h4><p>Arus 0 mA (kabel putus, daya hilang, sekering putus); &lt;3,6 mA / &gt;21 mA (mode alarm kegagalan internal NAMUR NE 43); arus macet di satu nilai saat proses berubah (port impulse tersumbat, snubber tertutup, katup isolasi masih tertutup); pembacaan jenuh di 20 mA (overrange atau sel rusak).</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik loop arus adalah pemeriksaan sistematis tingkat arus DC dan tegangan terminal untuk mengisolasi gangguan sensor, kabel, atau proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat multimeter: ukur tegangan terminal transmitter (harus 12-30 V DC) dan ukur arus seri (atau tegangan di atas resistor 250 Ω: 1,00 V = 4 mA, 5,00 V = 20 mA).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pompa dinyalakan dan pembacaan SCADA tetap membeku di 4,2 mA, pemeriksaan pertama bukan mengganti transmitter, melainkan membuka katup bleed untuk melihat apakah port impulse tersumbat endapan. Latihan: tafsirkan gejala arus transmitter yang langsung melonjak ke 22,5 mA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman ulang firmware kartu analog PLC.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan prinsip loop 4-20 mA Bab 12C dan NAMUR NE 43 untuk mempercepat perbaikan. Sumber: (IEC 61298-1:2026; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Langsung memesan sensor pengganti baru sebelum memeriksa apakah katup isolasi lupa dibuka.</p>
  </details>
  <details>
  <summary><h3>B. Diagnostik Port Tersumbat, Gelembung Udara, dan Kebocoran Impulse</h3></summary>
  <p><strong>Catatan:</strong> Masalah hidromekanis yang paling sering menyerupai kerusakan elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi penyumbatan saluran, udara terperangkap, atau kebocoran kecil pada jalur impulse transmitter.</p>
  <h4>Poin bahasan</h4><p>Tanda penyumbatan (respons sangat lamban atau membeku meski proses berfluktuasi); tanda gelembung udara (sinyal berosilasi aneh saat pompa berganti kecepatan); tanda kebocoran kecil pada fitting (pembacaan turun perlahan saat katup blok ditutup).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji isolasi kebocoran adalah penutupan sementara katup proses sambil memantau apakah nilai tekanan terperangkap tetap konstan atau meluruh turun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju peluruhan ΔP/Δt &gt; 0 setelah katup isolasi ditutup menandakan adanya kebocoran di fitting, manifold, atau diafragma.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada transmitter level tangki terbuka, pembacaan turun 0,05 bar sepanjang hari meski isi tangki penuh; uji kebocoran menemukan rembesan kecil di sambungan ulir pipa impulse. Latihan: jelaskan langkah aman mengeluarkan gelembung udara dari jalur impulse cairan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencucian kimia pipa beracun atau bertekanan tinggi.</p>
  <h4>Keterkaitan</h4><p>Mengatasi kegagalan lapangan yang berasal dari tata letak pemasangan Bab 16A. Sumber: (ASME B40.100-2022; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menyodok port sensor dengan kawat baja tajam yang langsung melubangi membran isolasi di dalamnya.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan Kerusakan Kelembapan dan Penyumbatan Ventilasi Gauge</h3></summary>
  <p><strong>Catatan:</strong> Melindungi rongga referensi udara dan papan terminal elektronik dari kondensasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala masuknya air ke terminal atau saluran vent dan menerapkan langkah penyegelan yang benar.</p>
  <h4>Poin bahasan</h4><p>Korosi terminal sekrup yang menambah resistansi loop; masuknya air melalui cable gland yang menghadap ke atas tanpa drip loop; membekunya uap air di lubang vent sensor gauge; penggunaan desikan atau penutup gland berperingkat IP67/IP68.</p>
  <h4>Definisi &amp; notasi</h4><p>Drip loop adalah tekukan kabel ke bawah tepat sebelum masuk ke kelenjar kabel (cable gland) agar tetesan air hujan jatuh menjauhi rumah instrumen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan orientasi cable gland selalu menghadap ke bawah atau samping dengan lengkungan drip loop minimal 10-15 cm.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter yang sering gagal setelah hujan lebat ternyata menggunakan cable gland yang menghadap ke atas sehingga air merembes masuk sepanjang jaket kabel hingga menggenangi papan elektronik. Latihan: sebutkan dua gejala korosi kelembapan pada sensor tekanan gauge.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas restorasi PCB elektronik yang sudah terendam air limbah korosif.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti fungsi lubang vent Bab 2B dan rating IP Bab 11E. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Melepas gasket karet penutup rumah transmitter lalu lupa memasangnya kembali.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Kerusakan Membran Isolasi dan Drift Akibat Overrange</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan sensor masih bisa dikalibrasi ulang versus wajib diganti permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji tanda fisik dan elektrik kerusakan diafragma atau pergeseran titik nol besar akibat lonjakan tekanan.</p>
  <h4>Poin bahasan</h4><p>Deformasi tampak cekung/cembung permanen pada membran; rembesan oli silikon keluar dari sisi proses; offset nol sangat besar (&gt;5-10% FS) yang tidak hilang setelah dibersihkan; kegagalan uji resistansi isolasi elemen ke bodi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan permanen sel sensor adalah deformasi plastis atau pecahnya diafragma/elemen yang menyebabkan pergeseran kalibrasi di luar kapasitas zero-trim.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika zero offset melebihi batas koreksi pabrikan (biasanya 1-5% URL) setelah kejadian overrange, lepaskan dan ganti sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah insiden water hammer parah, transmitter 0-10 bar membaca 1,8 bar pada tekanan atmosfer terbuka dan tetap meleset saat dikalibrasi; hal ini menandakan deformasi permanen diafragma. Latihan: mengapa sensor yang pernah mengalami overrange hingga bocor oli tidak boleh diperbaiki hanya dengan re-zeroing?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembongkaran ulang dan pengisian ulang minyak sel pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menyambung risiko overrange Bab 13A dan water hammer Bab 14E. Sumber: (IEC 61298-1:2026; ASME B40.100-2022).</p>
  <h4>Kesalahan umum</h4><p>Memaksa melakukan zero-trim berulang kali pada sensor yang sudah retak atau mengalami deformasi plastis.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Pemeliharaan Preventif Berkala</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keandalan seluruh populasi instrumen tekanan melalui inspeksi terjadwal ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun jadwal inspeksi visual, uji kebocoran, pembersihan lubang vent, dan verifikasi kalibrasi tahunan.</p>
  <h4>Poin bahasan</h4><p>Inspeksi visual bulanan/triwulanan (kaca gauge buram/retak, cairan pengisi berkurang, jarum tidak kembali nol, korosi ulir); pemeriksaan kekencangan bracket; pencatatan tren drift tahunan untuk pemeliharaan prediktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeliharaan preventif instrumen tekanan adalah rangkaian inspeksi dan verifikasi berkala yang mencegah kegagalan mendadak sebelum berdampak ke produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tingkatkan frekuensi inspeksi untuk layanan kritis, media korosif, suhu tinggi, atau pompa bergetar kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Program inspeksi bulanan yang mendeteksi segel oli bocor halus pada gauge proses memungkinkan penggantian terjadwal saat maintenance rutin tanpa memicu penghentian jalur produksi mendadak. Latihan: buat checklist 5 butir inspeksi visual untuk transmitter tekanan di area luar ruangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem manajemen pemeliharaan CMMS tingkat korporat.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan pemeliharaan dan membuka sintesis pemilihan penuh pada Bab 19. Sumber: (Doebelin, 2003; ASME B40.100-2022).</p>
  <h4>Kesalahan umum</h4><p>Menunggu instrumen rusak total di tengah operasi produksi baru melakukan pengecekan fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Metodologi Pemilihan Sensor dan Studi Kasus Aplikasi Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum alur pemilihan sistematis dari spesifikasi proses hingga verifikasi lembar data serta lima studi kasus rekayasa nyata.</p>
  <details>
  <summary><h3>A. Alur Pemilihan 6 Langkah dari Kondisi Proses ke Teknologi Sensor</h3></summary>
  <p><strong>Catatan:</strong> Kerangka keputusan ringkas agar pemilihan teknologi selalu berlandaskan data teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alur seleksi terstruktur yang mempertimbangkan referensi tekanan, rentang, media, suhu, dinamika, dan keluaran.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: jenis referensi (Abs/Gauge/DP/Vakum); Langkah 2: rentang kerja normal + proof/burst; Langkah 3: kompatibilitas kimia &amp; suhu media; Langkah 4: dinamika sinyal (statis vs transien cepat); Langkah 5: akurasi/TEB yang dibutuhkan; Langkah 6: antarmuka listrik &amp; area berbahaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Metodologi seleksi terstruktur adalah urutan penyaringan kriteria proses yang meminimalkan kesalahan pemilihan sensor maupun pemborosan anggaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan 1/3-2/3: pilih rentang penuh sensor sehingga tekanan operasi normal berada di sekitar 40%-75% dari FS untuk keseimbangan akurasi dan umur pakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tekanan kerja pompa normal 6 bar dengan lonjakan start-up 9 bar, rentang sensor ideal adalah 0-10 bar atau 0-16 bar dengan proof &gt;= 20 bar. Latihan: terapkan 6 langkah tersebut pada permintaan pengukuran tekanan saluran udara tekan 7 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas evaluasi biaya pengadaan tender lintas vendor secara spesifik.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh prinsip dari Bab 1 hingga Bab 18 menjadi prosedur siap pakai. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memilih rentang sensor tepat sama dengan tekanan kerja maksimum (tanpa margin keamanan) atau terlalu besar 10× lipat.</p>
  </details>
  <details>
  <summary><h3>B. Audit Lembar Data (Datasheet) Sebelum Pemesanan</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi catatan kaki tersembunyi pada dokumen spesifikasi pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kelengkapan spesifikasi kritis lintas teknologi (MEMS, strain gauge, kapasitif, piezoelektrik, mekanik).</p>
  <h4>Poin bahasan</h4><p>Periksa basis akurasi (BFSL vs Terminal-Based vs TEB); periksa rentang suhu terkompensasi vs suhu operasi; cek material wetted parts (316L, Hastelloy, keramik, elastomer); cek rating IP, proof/burst, serta sertifikat kalibrasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit lembar data adalah verifikasi sistematis apakah setiap klaim kinerja memenuhi kondisi proses aktual termasuk suhu ambien dan korosivitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist wajib 5 butir: (1) definisi referensi &amp; satuan; (2) basis akurasi &amp; TEB; (3) wetted parts &amp; seal; (4) suhu kompensasi &amp; batas media; (5) proof/burst &amp; rating IP/Ex.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lembar data menulis akurasi ±0,1% FS, namun catatan kaki menyatakan nilai tersebut hanya berlaku pada 25 °C untuk BFSL tanpa drift suhu; di luar ruangan tropis dengan ΔT = 20 °C, total error sebenarnya dapat melebihi ±0,3% FS. Latihan: temukan dua parameter yang sering tidak tertera di katalog penjual umum.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas negosiasi garansi komersial atau waktu pengiriman logistik.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan pemahaman standar ASME/EN/IEC dari Bab 3, 11, dan 15. Sumber: (IEC 61298-1:2026; ASME B40.100-2022).</p>
  <h4>Kesalahan umum</h4><p>Membeli sensor hanya dengan membandingkan baris 'Accuracy' pertama di halaman sampul katalog.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 1: Sistem Hidrolik Tekanan Tinggi (250 Bar)</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan sensor thin-film sputtered tahan getaran dan pulsasi pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang spesifikasi pengukuran tekanan saluran hidrolik industri 250 bar yang mengalami pulsasi berulang.</p>
  <h4>Poin bahasan</h4><p>Referensi gauge/sealed gauge (efek atmosfer tak signifikan di 250 bar); pilihan sel thin-film sputtered SS 17-4PH tanpa lem organik; rentang 0-400 bar (proof &gt;= 800 bar, burst &gt;= 1.200 bar); snubber ringan + keluaran 4-20 mA.</p>
  <h4>Definisi &amp; notasi</h4><p>Studi kasus hidrolik berfokus pada ketahanan lelah siklus (fatigue life) dan perlindungan lonjakan tekanan tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_kerja = 250 bar -&gt; 250 / 400 = 62,5% FS (berada tepat di zona ideal 40%-75%).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor sputtered thin-film dengan koneksi proses baja tahan karat terintegrasi dan casing IP67 bertahan jutaan siklus hidrolik tanpa mengalami creep maupun retak sambungan las. Latihan: jelaskan mengapa bonded foil gauge murah kurang disarankan untuk aplikasi ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol proporsional katup hidrolik servo.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2C, Bab 5E, Bab 13A, dan Bab 14C. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memilih rentang tepat 0-250 bar tanpa margin untuk lonjakan pembukaan katup cepat.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 2: Pemantauan Beda Tekan Ruang Bersih Farmasi (±250 Pa)</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan teknologi kapasitif ultra-sensitif untuk tekanan diferensial sangat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sensor dan prosedur pemasangan untuk menjaga gradien tekanan antar ruang steril.</p>
  <h4>Poin bahasan</h4><p>Rentang ±250 Pa (diferensial, udara kering); teknologi kapasitif/MEMS aliran rendah; koreksi orientasi pemasangan vertikal saat instalasi; keluaran 4-20 mA ke sistem BMS; akurasi ±0,5-1% FS.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemantauan cleanroom menjaga aliran udara selalu bergerak dari ruang paling bersih menuju ruang tekanan lebih rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan rentang ±250 Pa (span 500 Pa), akurasi 0,5% FS menghasilkan batas toleransi ±2,5 Pa.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknologi strain gauge logam tidak layak karena regangan pada 250 Pa hampir nol; transmitter kapasitif diferensial mampu mendeteksi perubahan 1 Pa secara stabil dengan konsumsi daya rendah. Latihan: sebutkan dampak memasang transmitter DP tekanan rendah secara miring tanpa melakukan zero-trim.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar GMP tata udara HVAC ruang kelas A/B secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2D, Bab 8E, dan Bab 15F. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memilih sensor sealed gauge berentang 0-1 bar untuk memantau beda tekan ruang 20 Pa.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus 3: Tangki Air Terbuka dan Koreksi Elevation Head</h3></summary>
  <p><strong>Catatan:</strong> Penerapan persamaan hidrostatis untuk mengubah tekanan gauge menjadi pengukuran level terkalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rentang kalibrasi transmitter level tangki air 5 m dengan offset ketinggian pemasangan.</p>
  <h4>Poin bahasan</h4><p>Tangki terbuka berdiameter bebas (ρ = 1.000 kg/m³, g = 9,80665 m/s²); tekanan penuh 5,0 m = 49,033 kPa (0,4903 bar); bila transmitter dipasang 1,0 m di bawah dasar tangki, LRV = 9,807 kPa dan URV = 58,840 kPa.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukuran level hidrostatis memanfaatkan tekanan kolom cairan di atas titik tap untuk merepresentasikan tinggi permukaan fluida.</p>
  <h4>Rumus &amp; prosedur</h4><p>LRV = ρ·g·h_offset; URV = ρ·g·(h_offset + h_tangki).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan transmitter terpasang 1,0 m di bawah dasar tangki air 5,0 m, nilai 4 mA dikalibrasi pada 9,807 kPa dan 20 mA pada 58,840 kPa; lubang vent gauge dijaga bebas embun agar variasi atmosfer tidak mengacaukan bacaan. Latihan: tentukan LRV dan URV baru jika cairan diganti minyak dengan ρ = 850 kg/m³.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan densitas cairan tetap seragam tanpa perubahan suhu ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1C, Bab 2B, dan Bab 16B secara terpadu. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Melupakan koreksi LRV 9,807 kPa sehingga tangki kosong terbaca masih berisi 1 m air.</p>
  </details>
  <details>
  <summary><h3>F. Studi Kasus 4: Deteksi Lonjakan Tekanan Water Hammer &amp; Analisis Ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Integrasi sensor piezoelektrik cepat untuk diagnosis kejut bersama verifikasi anggaran GUM untuk transmitter kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan perekaman transien cepat dengan sistem pemantauan proses kontinu dalam satu instalasi pipa air industri.</p>
  <h4>Poin bahasan</h4><p>Transmitter piezoresistif 4-20 mA (0-10 bar, U(k=2) = 0,0224 bar dari Bab 17C) untuk pemantauan rutin; sensor IEPE piezoelektrik flush-mounted sementara untuk menangkap puncak water hammer milidetik; penentuan langkah mitigasi penutupan katup.</p>
  <h4>Definisi &amp; notasi</h4><p>Instrumentasi hibrida adalah penggunaan simultan sensor kontinu terkalibrasi dan sensor dinamis sementara untuk menyelesaikan masalah transien pipa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam profil ΔP(t) cepat dengan sensor IEPE (laju cuplik &gt;= 10 kS/s), lalu verifikasi tekanan kerja tunak menggunakan transmitter terkalibrasi GUM.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamatan sementara menggunakan sensor IEPE mengungkap lonjakan water hammer mencapai 24 bar saat solenoid menutup, menjelaskan mengapa dua transmitter 0-10 bar sebelumnya mengalami drift permanen; penggantian ke katup penutup bertahap menghilangkan kejut tersebut. Latihan: rangkum seluruh hasil yang perlu dicatat dalam laporan audit keandalan instrumen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan tangki peredam kejut (surge vessel) ukuran besar.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 39 dengan menyatukan sensor transien (Bab 9), water hammer (Bab 14E), overrange (Bab 13), dan ketidakpastian GUM (Bab 17). Sumber: (JCGM 100:2008; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendiagnosis kejut milidetik memakai log data SCADA berinterval 1 detik.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>ASME. (2022). <em>ASME B40.100-2022 - Pressure Gauges and Gauge Attachments</em>. American Society of Mechanical Engineers. ISBN 978-0-7918-7528-5. https://www.intertekinform.com/en-au/standards/asme-b40-100-2022-138535_saig_asme_asme_3210720/.</li>
  <li>CEN. (1996). <em>EN 837-1:1996 - Pressure gauges - Part 1: Bourdon tube pressure gauges - Dimensions, metrology, requirements and testing</em>. European Committee for Standardization. https://sigi.sic.gov.co/SIGI/files/mod_documentos/documentos/normas/DIN_EN_837_1.pdf.</li>
  <li>IEC. (2026). <em>IEC 61298-1:2026 - Process measurement and control devices - General methods and procedures for evaluating performance - Part 1: General considerations</em> (ed. ke-3). International Electrotechnical Commission. ISBN 978-2-8327-1301-3.</li>
  <li>Fraden, J. (2016). <em>Handbook of Modern Sensors: Physics, Designs, and Applications</em> (ed. ke-5). Springer. ISBN 978-3-319-19302-1.</li>
  <li>Bentley, J. P. (2005). <em>Principles of Measurement Systems</em> (ed. ke-4). Pearson Prentice Hall. ISBN 978-0-13-043028-1.</li>
  <li>Doebelin, E. O. (2003). <em>Measurement Systems: Application and Design</em> (ed. ke-5). McGraw-Hill. ISBN 978-0-07-243886-4.</li>
  <li>Alciatore, D. G. (2018). <em>Introduction to Mechatronics and Measurement Systems</em> (ed. ke-5). McGraw-Hill Education. ISBN 978-1-259-89234-9.</li>
  <li>JCGM. (2008). <em>JCGM 100:2008 - Evaluation of measurement data - Guide to the expression of uncertainty in measurement (GUM)</em>. BIPM. https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf.</li>
  <li>JCGM. (2012). <em>JCGM 200:2012 - International vocabulary of metrology - Basic and general concepts and associated terms (VIM)</em> (ed. ke-3). BIPM. DOI: 10.59161/JCGM200-2012.</li>
</ol>
