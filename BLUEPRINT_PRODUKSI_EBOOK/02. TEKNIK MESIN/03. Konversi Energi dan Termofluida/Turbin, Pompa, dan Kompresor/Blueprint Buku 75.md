<h1>Turbin Gas: Dari Kompresor ke Nozzle Guide Vane</h1>

<h2>Daftar Bab Buku 75</h2>

<p><strong>Batas Cakupan:</strong> Turbin gas sebagai mesin: urutan proses di dalam gas turbine (kompresor–combustor–turbin); komposisi (inlet plenum, compressor stage, combustor, nozzle guide vane, turbin stage, exhaust); konfigurasi aero-derivative versus industrial; tekanan dan temperatur stage; coatings dan cooling sudu sekilas (blade cooling — impingement/film cooling); single-shaft versus two-shaft (power turbine); power augmentation; starting system pengantar; turbocharger sebagai sistem mesin ada di Buku 19 (Konversi Energi dan Termofluida). TIDAK membahas siklus Brayton dan termodinamika turbin (milik Buku 66 (Konversi Energi dan Termofluida)), tidak membahas PLTG/PLTGU operasi (milik Buku 26 (Konversi Energi dan Termofluida)), dan tidak membahas desain aerodinamika sudu detail (di luar cakupan seri ini).</p>

<p><strong>Pustaka Acuan Utama:</strong> [S1] Saravanamuttoo, H. I. H., Rogers, G. F. C., Cohen, H., Straznicky, P. V., &amp; Nix, A. (2017). <em>Gas Turbine Theory</em> (7th ed.). Pearson Education. ISBN 978-1-292-09309-3; [S2] Boyce, M. P. (2011). <em>Gas Turbine Engineering Handbook</em> (4th ed.). Butterworth-Heinemann. ISBN 978-0-12-383842-1; [S3] International Organization for Standardization (2023). <em>ISO 3977-2:2023 — Gas Turbines — Procurement — Part 2: Standard Reference Conditions and Ratings</em>. ISO; [S4] American Petroleum Institute (2011). <em>API Standard 616: Gas Turbines for the Petroleum, Chemical, and Gas Industry Services</em> (5th ed.). API; [S5] Zhao, D., Dixon, S. L., &amp; Hall, C. (2025). <em>Fluid Mechanics and Thermodynamics of Turbomachinery</em> (8th ed.). Butterworth-Heinemann. ISBN 978-0-443-29831-8.</p>

<details>
<summary><h2>Bab 1: Arsitektur Dasar Turbin Gas sebagai Mesin Penggerak Mula dan Standar Acuan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan kedudukan turbin gas sebagai mesin aliran kontinu pembakaran internal, memetakan urutan komponen dari inlet hingga exhaust, menetapkan standar kondisi referensi ISO 3977-2, dan menegaskan batas cakupan terhadap buku tetangga.</p>
  <details>
  <summary><h3>A. Urutan Proses Fisik: Kompresor, Ruang Bakar, dan Turbin</h3></summary>
  <p><strong>Catatan:</strong> Memetakan aliran udara dan gas panas secara berurutan di dalam mesin turbin gas tanpa membahas analisis siklus Brayton ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri jalur aliran udara-gas dari flensa masuk hingga flensa buang beserta peran mekanis tiap seksi utama.</p>
  <h4>Poin bahasan</h4>
  <p>Di dalam mesin turbin gas terbuka, udara ambien dihisap melalui inlet plenum ke kompresor aksial atau sentrifugal untuk dinaikkan tekanannya, kemudian sebagian udara masuk ke ruang bakar (combustor) untuk pembakaran bahan bakar dan sebagian lagi mendinginkan dinding ruang bakar serta mengencerkan gas panas. Gas hasil pembakaran bertekanan dan bertemperatur tinggi melewati nozzle guide vane (NGV) untuk berekspansi melalui barisan sudu turbin, menghasilkan kerja poros yang sekitar 55–65% dipakai menggerakkan kompresor itu sendiri dan 35–45% menjadi daya poros berguna [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stasiun mesin standar (1: inlet, 2: masuk kompresor, 3: keluar kompresor, 4: masuk turbin/NGV, 5: keluar turbin); daya kompresor P_comp (kW); daya turbin P_turb (kW); daya poros bersih P_net = P_turb - P_comp (kW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Neraca kerja poros mekanis sederhana: P_net = η_m × P_turb - P_comp. Verifikasi kondisi batas mesin pada setiap stasiun (tekanan total p_0, suhu total T_0, dan laju aliran massa m_dot) termasuk porsi udara bleed pendingin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin gas menghasilkan daya ekspansi turbin P_turb = 62 MW, membutuhkan P_comp = 36 MW untuk memutar kompresor, dan memiliki efisiensi mekanis bantalan η_m = 0,985. Daya poros bersihnya adalah P_net = 0,985 × 62 - 36 = 25,07 MW. Latihan: hitung fraksi daya turbin yang dikonsumsi kembali oleh kompresor (36 / 62 ≈ 58,1%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efisiensi termal ideal atau modifikasi siklus Brayton regeneratif/intercooled (milik Buku 66, Konversi Energi dan Termofluida). Pembahasan terfokus pada mesin fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta sistem untuk seksi inlet (Bab 2), kompresor (Bab 3–4), combustor (Bab 5–6), dan turbin (Bab 7–8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh daya yang dihasilkan oleh roda turbin dapat langsung diserap oleh generator atau kompresor beban luar.</p>
  </details>
  <details>
  <summary><h3>B. Komposisi Modul Mesin dan Penomoran Stasiun Internasional</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan penamaan komponen utama dan konvensi stasiun termodinamika industri agar komunikasi teknis seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas fisik inlet plenum, seksi kompresor, combustor, NGV, seksi turbin, dan exhaust diffuser.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen inti turbin gas terdiri atas: inlet plenum dan ducting, bellmouth/inlet casing, rotor dan stator kompresor, compressor discharge diffuser, casing ruang bakar dan liner, transition piece, nozzle guide vane (NGV) tingkat 1, rotor dan stator turbin (serta shroud), bantalan, dan exhaust diffuser. Penomoran stasiun yang konsisten memudahkan penelusuran parameter sensor suhu, tekanan, dan aliran udara pendingin [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan total p_0 (kPa atau bar abs); suhu total T_0 (K atau °C); rasio tekanan kompresor PR = p_03 / p_02; Turbine Inlet Temperature TIT / T_04 (°C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi parameter utama pada tiap batas antarmuka: PR = p_03 / p_02 dan rasio ekspansi turbin ER = p_04 / p_05. Perhatikan bahwa akibat rugi tekan di ruang bakar (3–5%), nilai ER selalu sedikit lebih kecil daripada PR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika udara masuk pada p_02 = 100 kPa abs dan keluar kompresor pada p_03 = 1.600 kPa abs, maka PR = 16,0. Bila jatuh tekan ruang bakar adalah 4% (64 kPa), maka tekanan masuk NGV menjadi p_04 = 1.536 kPa abs. Latihan: hitung rasio ekspansi ER bila tekanan buang p_05 = 104 kPa abs (1.536 / 104 ≈ 14,77).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak gedung pembangkit listrik PLTG/PLTGU secara keseluruhan (milik Buku 26).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas fisik tiap komponen dengan pembahasan detail di Bab 2 hingga Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan suhu gas di ujung pembakaran (firing temperature) dengan suhu gas buang (EGT) atau suhu metal sudu.</p>
  </details>
  <details>
  <summary><h3>C. Kondisi Referensi Standar ISO 3977-2:2023 dan Nilai Rating</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan basis cuaca standar internasional untuk membandingkan kinerja berbagai mesin turbin gas secara adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perbedaan kondisi udara standar ISO terhadap kondisi lokasi tropis beserta arah pengaruhnya pada daya.</p>
  <h4>Poin bahasan</h4>
  <p>Karena turbin gas adalah mesin penghirup udara (air-breathing engine) bervolume aliran relatif tetap, massa udara yang dihisap berbanding terbalik dengan suhu ambien absolut. ISO 3977-2:2023 [S3] menetapkan kondisi referensi standar: tekanan total masuk 101,325 kPa, suhu total 15 °C (288,15 K), kelembapan relatif 60%, dan tekanan statis buang 101,325 kPa (tanpa rugi tekan inlet/exhaust). Rating bahan bakar gas alam murni memakai LHV metana 50.033 kJ/kg, bahan bakar cair 42.000 kJ/kg, dan hidrogen 119.907,4 kJ/kg [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu standar ISO T_ISO = 15 °C (288,15 K); tekanan standar p_ISO = 101,325 kPa; RH = 60%; Lower Heating Value LHV (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan cepat densitas udara ideal ρ = p / (R_air × T_K). Kenaikan suhu udara lokal di atas 15 °C menurunkan densitas udara sehingga daya poros turun roughly 0,5–0,8% untuk setiap kenaikan 1 °C (tergantung model mesin).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di lokasi tropis bersuhu 35 °C (308,15 K) pada tekanan 101,325 kPa, densitas udara kering dibanding 15 °C (288,15 K) turun sebesar 288,15 / 308,15 ≈ 0,935 (-6,5%). Untuk turbin dengan rating ISO 40 MW, penurunan akibat suhu tinggi ini memotong kapasitas sekitar 12–16% (daya aktual ≈ 33,6–35,2 MW) bila faktor elevasi nol. Latihan: hitung rasio densitas pada ketinggian yang memiliki tekanan 92 kPa dan suhu 25 °C terhadap ISO (0,877).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan kurva koreksi aerotermal spesifik masing-masing OEM.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan kuat untuk pembahasan inlet cooling dan power augmentation di Bab 14 serta uji penerimaan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan daya rating situs tropis dengan daya katalog ISO tanpa melakukan koreksi suhu dan tekanan atmosfer.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Layanan: Pembangkit Listrik, Penggerak Mekanis, dan Turbin Khusus</h3></summary>
  <p><strong>Catatan:</strong> Membedakan persyaratan teknis turbin gas untuk layanan generator sinkron, penggerak kompresor/pompa industri, dan propulsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih standar acuan API 616 atau ISO 3977 sesuai aplikasi pembangkit vs industri migas.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin gas untuk pembangkit listrik beroperasi pada kecepatan konstan sinkron (3.000 rpm untuk 50 Hz atau 3.600 rpm untuk 60 Hz). Sebaliknya turbin penggerak kompresor atau pompa di industri migas sering membutuhkan kecepatan variabel (70–105% rpm) sehingga memakai poros ganda dan tunduk pada API Standard 616 [S4]. Sebagai pembanding mesin tetangga, turbocharger otomotif/diesel yang memanfaatkan prinsip dasar serupa dibahas tersendiri pada Buku 19 [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang kecepatan operasi variabel; standar API 616 (5th ed., 2011) [S4]; standar pengadaan ISO 3977 [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih klasifikasi berdasarkan beban: (1) generator beban dasar → kecepatan tetap, utamakan efisiensi dan interval overhaul panjang; (2) penggerak mekanis migas → kecepatan variabel, utamakan keandalan dan kesesuaian API 616.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah stasiun kompresi gas alam memakai turbin dua poros yang menggerakkan kompresor sentrifugal pada rentang 4.200–6.300 rpm sesuai tekanan pipa. Spesifikasi pengadaannya wajib merujuk API 616. Latihan: sebutkan mengapa turbin poros tunggal kurang cocok untuk beban kompresor kecepatan variabel (penurunan rpm turut menurunkan aliran udara kompresor turbin gas dan daya secara tajam).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas turbocharger sebagai sistem penggerak mesin torak (milik Buku 19, Konversi Energi dan Termofluida).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pembahasan perbedaan heavy-duty industrial vs aero-derivative (Bab 11) dan poros tunggal vs ganda (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan spesifikasi generator sinkron satu poros untuk penggerak pompa berkecepatan variabel tanpa gearbox atau kopling hidrolik.</p>
  </details>
  <details>
  <summary><h3>E. Peran Turbin Gas terhadap Turbin Uap sebagai Mesin Ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara ringkas perbedaan kondisi operasi, rasio kerja balik, dan tantangan material antara turbin gas dan turbin uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga perbedaan rekayasa utama antara mesin turbin gas dan turbin uap.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin uap beroperasi pada fluida satu komponen tanpa pembakaran internal dengan suhu masuk lazim 500–600 °C namun bertekanan sangat tinggi (10–25 MPa) dan rasio kerja balik pompa kecil (di bawah 2%). Sebaliknya turbin gas bekerja pada tekanan lebih rendah (1–4 MPa) tetapi suhu gas masuk NGV jauh lebih tinggi (1.100–1.600 °C), dengan rasio kerja balik kompresor sangat besar (55–65%) sehingga sensitif terhadap efisiensi komponen dan menuntut pendinginan sudu canggih [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kerja balik (back-work ratio, BWR = P_comp / P_turb); suhu masuk turbin TIT (°C); tekanan masuk p_04 (MPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan BWR dan margin suhu terhadap titik leleh logam: pada turbin gas modern, TIT bahkan melampaui titik leleh superalloy nikel (~1.350 °C) sehingga wajib mengandalkan pendinginan aktif dan TBC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika efisiensi kompresor turbin gas turun 2 poin persen saja (dari 88% ke 86%), daya yang diserap kompresor naik signifikan dan memangkas daya bersih keluaran jauh lebih tajam dibanding penurunan 2% efisiensi pompa air umpan di turbin uap. Latihan: hitung kenaikan daya kompresor kira-kira bila kebutuhan awal 35 MW naik proporsional 0,88/0,86 (+0,81 MW langsung mengurangi daya bersih).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang konstruksi silinder HP/IP/LP turbin uap (milik Buku 74).</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan konteks disiplin rumpun Turbin, Pompa, dan Kompresor setelah Buku 74.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan intuisi material baja 12% Cr turbin uap ke baris pertama turbin gas tanpa superalloy nikel dan pendinginan internal.</p>
  </details>
  <details>
  <summary><h3>F. Peta Kinerja Utama: Heat Rate, Efisiensi Komponen, dan Turndown</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan metrik unjuk kerja mesin turbin gas yang digunakan di seluruh lembar data industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi antara efisiensi termal mesin dan Heat Rate (kJ/kWh) dari data bahan bakar.</p>
  <h4>Poin bahasan</h4>
  <p>Unjuk kerja praktis mesin turbin gas dilaporkan melalui daya bersih (MW), efisiensi termal/poros (η_th = P_net / Q_fuel), atau Heat Rate (HR = 3.600 / η_th dalam kJ/kWh). Pada beban parsial, suhu gas masuk dan rasio tekanan turun sehingga efisiensi turbin gas merosot lebih cepat dibanding mesin piston. Oleh sebab itu penting menjaga suhu pembakaran tinggi pada beban parsial memakai kontrol IGV [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju kalor bahan bakar Q_fuel = m_fuel × LHV (kW); efisiensi η_th = P_net / Q_fuel; Heat Rate HR = Q_fuel × 3.600 / P_net (kJ/kWh).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung HR = 3.600 / η_th (dalam desimal). Semakin kecil nilai HR, semakin hemat bahan bakar mesin tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin gas industrial memiliki efisiensi poros 36% (0,36) berbasis LHV. Nilai Heat Rate-nya adalah HR = 3.600 / 0,36 = 10.000 kJ/kWh. Latihan: hitung HR sebuah turbin aero-derivative dengan efisiensi 42% (3.600 / 0,42 ≈ 8.571 kJ/kWh).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup evaluasi efisiensi siklus gabungan (PLTGU / combined cycle).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metrik acuan saat mengevaluasi peningkatan daya (Bab 14) dan pengujian kinerja (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan nilai Heat Rate berbasis HHV (High Heating Value) dari satu vendor dengan LHV dari vendor lain secara langsung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Inlet Plenum, Sistem Filtrasi Udara Masuk, dan Kerugian Tekanan Masuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jalur udara masuk sebelum menyentuh baris kompresor pertama, meliputi sistem filtrasi bertingkat, anti-icing, peredam suara (silencer), dan sensitivitas rugi tekan inlet.</p>
  <details>
  <summary><h3>A. Arsitektur Filter House dan Tahapan Filtrasi Udara</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana udara luar dibersihkan dari debu, garam laut, dan kabut minyak agar tidak mengikis atau mengotori sudu kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi filter pre-filter, coalescer, dan high-efficiency cartridge (EPA/HEPA) sesuai kondisi lingkungan situs.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin gas menelan ribuan kilogram udara tiap menit. Partikel debu &gt; 10 μm mengikis tepi depan sudu kompresor, sedangkan partikel halus di bawah 2 μm dan uap minyak menempel membentuk kerak (fouling) yang menurunkan efisiensi dan rasio tekanan. Sistem filtrasi modern menggunakan tiga tahap: weather louvers/hood, coalescer atau pre-filter penahan kabut air/garam (penting di lepas pantai/pesisir), dan cartridge filter efisiensi tinggi (kelas E10–E12 atau F9 sesuai EN 779/ISO 16890) [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi filtrasi partikel (%); kelas filter (M6, F9, E10–E12); jatuh tekan bersih vs kotor Δp_filter (Pa atau mbar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tiga parameter situs: (1) konsentrasi debu gurun/tambang, (2) kadar garam laut dan kelembapan pantai, (3) partikel karbon/jelaga kawasan industri. Pasang sensor tekanan diferensial (dP) dengan alarm penggantian filter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada instalasi lepas pantai, garam laut berukuran submikron yang lolos ke zona ruang bakar panas dapat bereaksi dengan belerang bahan bakar membentuk natrium sulfat yang memicu korosi panas (hot corrosion) berat pada NGV. Latihan: sebutkan batas tipikal dP akhir untuk penggantian elemen cartridge filter (umumnya 1.000–1.500 Pa sebelum bypass terbuka).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak struktur baja penopang filter house eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas udara masuk dengan jadwal pencucian kompresor (Bab 18) dan korosi panas (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kebocoran bingkai/gasket di rumah filter sehingga udara kotor memintas elemen efisiensi tinggi langsung masuk ke kompresor.</p>
  </details>
  <details>
  <summary><h3>B. Inlet Plenum, Turning Vane, dan Keseragaman Profil Aliran</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan fungsi ruang transisi (inlet plenum) yang membelokkan udara 90° dari saluran vertikal ke arah aksial bellmouth kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahaya distorsi aliran udara masuk dan fungsi turning vane di tikungan inlet duct.</p>
  <h4>Poin bahasan</h4>
  <p>Karena kompresor aksial sangat sensitif terhadap ketidakseragaman kecepatan dan tekanan udara masuk (inlet distortion), udara dari rumah filter dialirkan melalui saluran besar berisi turning vane dan inlet plenum berbentuk halus menuju bellmouth. Aliran yang berpusar (swirl) atau terpisah di belokan tajam memicu stall awal pada baris sudu pertama kompresor serta getaran aerodinamis [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan udara di dalam plenum v_plenum (m/s, lazim 8–15 m/s); sudut belok; indeks distorsi tekanan total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga kecepatan udara di dalam saluran masuk rendah (di bawah 15 m/s) guna menekan rugi gesekan karena Δp_loss ∝ v^2. Pastikan pintu inspeksi (manway) rapat dan bebas benda asing (Foreign Object Damage, FOD) sebelum start-up.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kecepatan udara di saluran naik dari 10 m/s menjadi 20 m/s akibat penyempitan desain, rugi tekanan dinamisnya meningkat (20/10)^2 = 4 kali lipat. Latihan: sebutkan satu risiko fatal jika baut atau kain lap tertinggal di dalam inlet plenum (terhisap ke dalam kompresor dan merusak seluruh baris sudu/FOD).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan simulasi CFD distribusi kecepatan 3D di dalam ducting.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kestabilan kerja kompresor aksial di Bab 3 dan pencegahan surge di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang tikungan siku tajam 90° tanpa vane pengarah tepat di depan bellmouth kompresor untuk menghemat ruang.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas Rugi Tekanan Inlet terhadap Daya dan Heat Rate</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi dampak penurunan tekanan di saringan udara terhadap keluaran daya bersih mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kehilangan daya poros akibat naiknya rugi tekan inlet (inlet pressure drop).</p>
  <h4>Poin bahasan</h4>
  <p>Setiap pascal jatuh tekan di rumah filter, silencer, dan ducting menurunkan tekanan masuk kompresor p_02 sehingga mengurangi massa jenis udara dan menaikkan rasio tekanan kerja efektif. Kaidah praktis industri menyatakan bahwa setiap kenaikan rugi tekan inlet sebesar 10 mbar (1,0 kPa) memangkas daya output turbin gas sekitar 1,2–1,5% dan memperburuk Heat Rate sekitar 0,4–0,5% [S2] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi tekan inlet total Δp_in (Pa atau mbar); daya rating dasar P_base (MW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio kehilangan relatif Δp_in / 101.325, atau gunakan kaidah pendekatan pabrikan (~1,4% daya hilang per 1,0 kPa rugi tekan masuk tambahan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin gas 50 MW dirancang dengan rugi tekan inlet bersih 1,0 kPa. Bila filter kotor menaikkan Δp_in menjadi 2,5 kPa (kenaikan +1,5 kPa), daya mesin turun kira-kira 1,5 × 1,4% ≈ 2,1% → kehilangan daya ≈ 1,05 MW secara kontinu! Latihan: hitung kerugian daya bila Δp_in hanya naik 0,5 kPa (≈ 0,35 MW).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai koefisien eksak sedikit berbeda antara desain aero-derivative dan heavy-duty industrial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembenaran ekonomis penggantian filter tepat waktu dan perancangan ducting pendek.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan filter beroperasi mendekati batas buntu demi menghemat biaya cartridge padahal kerugian daya dan bahan bakar jauh lebih mahal.</p>
  </details>
  <details>
  <summary><h3>D. Peredam Suara Inlet (Inlet Silencer) dan Proteksi Akustik</h3></summary>
  <p><strong>Catatan:</strong> Membahas pengendalian kebisingan frekuensi tinggi yang dipancarkan oleh putaran sudu kompresor baris pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara kerja baffle penyerap suara pada inlet silencer dan batas tekanan balik akustiknya.</p>
  <h4>Poin bahasan</h4>
  <p>Kompresor aksial menghasilkan kebisingan nada murni frekuensi tinggi (blade passing frequency, biasanya 1–4 kHz) yang sangat nyaring melalui bukaan inlet. Inlet silencer menggunakan deretan pelat baffle sejajar berisi material penyerap akustik (mineral wool berlapis kain kaca tahan erosi dan pelat berlubang) yang memotong tingkat kebisingan 20–35 dB tanpa menciptakan rugi tekan berlebih [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak celah antar-baffle; tingkat atenuasi suara (dB); rugi tekan silencer (lazim 100–250 Pa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa lapisan perforasi baffle tidak robek agar serat insulasi tidak terhisap masuk ke dalam kompresor. Pertimbangkan rasio luas bebas (open area) minimum 40–50% untuk menjaga rugi tekan tetap rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tekanan suara inlet awal 115 dB(A) dan target batas lingkungan 85 dB(A) pada jarak tertentu, inlet silencer perlu menyumbang peredaman minimum sekitar 30 dB(A). Latihan: sebutkan dampak jika baffle disusun terlalu rapat demi meredam lebih kuat (kecepatan udara naik, memicu lonjakan rugi tekan inlet dan kehilangan daya).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi perambatan akustik lingkungan tiga dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan exhaust silencer yang dibahas pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai perekat atau pelindung serat biasa yang lapuk akibat kelembapan tinggi lalu terlepas masuk ke kompresor.</p>
  </details>
  <details>
  <summary><h3>E. Sistem Anti-Icing dan Pencegahan Pembentukan Es di Bellmouth</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya pembekuan uap air di tenggorokan bellmouth saat suhu udara lembap dingin meski suhu ambien masih di atas 0 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi zona risiko icing (suhu 0–10 °C dan RH tinggi) serta mekanisme pemanasan udara masuk.</p>
  <h4>Poin bahasan</h4>
  <p>Percepatan aliran udara di leher bellmouth menurunkan suhu statisnya sebesar 4–8 °C (efek konversi entalpi ke energi kinetik). Akibatnya, saat udara luar bersuhu +5 °C dengan kelembapan &gt; 70%, air dapat membeku di permukaan bellmouth dan struts IGV. Pecahan es yang terlepas dapat merusak sudu kompresor seketika. Mitigasi dilakukan dengan menyuntikkan sebagian udara panas bleed kompresor (anti-icing bleed) ke depan rumah filter saat ambang suhu/kelembapan terdeteksi [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu statis leher inlet T_s = T_0 - v^2 / (2 c_p); kelembapan relatif RH (%); aliran bleed anti-icing (% aliran massa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung penurunan suhu statis di bellmouth: ΔT_drop = v^2 / (2 × 1.005). Aktifkan anti-icing bila (T_amb - ΔT_drop) ≤ 1–2 °C dan RH ≥ 65–70%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kecepatan udara di leher bellmouth v = 120 m/s, penurunan suhu statisnya adalah ΔT_drop = 120^2 / 2.010 ≈ 7,16 °C. Jika suhu udara luar +5 °C, suhu lokal permukaan bisa turun ke -2,16 °C dan memicu pembekuan es! Latihan: hitung ΔT_drop jika v = 90 m/s (≈ 4,03 °C).</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem ini umumnya tidak diperlukan di situs dataran rendah tropis khatulistiwa kecuali fasilitas dataran tinggi dingin atau kapal laut lintang tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan pengaturan udara bleed kompresor di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bahaya es hanya muncul ketika suhu termometer luar sudah turun di bawah 0 °C.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Seksi Kompresor Aksial: Geometri, Rasio Tekanan Tingkat, dan IGV/VGV</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi dan prinsip kerja kompresor aksial bertingkat di bagian depan turbin gas, mencakup batas kenaikan tekanan per tingkat, peran IGV/VGV, serta profil konvergen anulus.</p>
  <details>
  <summary><h3>A. Konstruksi Rotor, Stator, dan Anulus Konvergen Kompresor Aksial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa luas lintasan udara kompresor aksial menyempit dari depan ke belakang seiring kenaikan tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penyusutan tinggi sudu kompresor dari tingkat pertama ke tingkat akhir akibat kompresi.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dari turbin yang melebar ke arah buang, kompresor aksial menaikkan densitas udara sepanjang aliran sehingga luas anulus aliran A = π D_m L_b wajib menyempit dari tingkat 1 ke tingkat akhir (umumnya 10–22 tingkat pada heavy-duty industrial) agar kecepatan aksial c_x tetap stabil. Rotor umumnya berupa tumpukan cakram yang diikat tie-bolt panjang atau drum berlubang guna menyeimbangkan kekakuan dan bobot [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio tekanan total PR; densitas masuk ρ_2 dan keluar ρ_3 (kg/m^3); tinggi sudu tingkat 1 L_b1 dan akhir L_bN (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan kontinuitas m_dot = ρ A c_x. Jika c_x dan D_m hampir konstan, maka rasio tinggi sudu L_bN / L_b1 ≈ ρ_2 / ρ_3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika udara dikompresi dengan rasio tekanan PR = 16 dan rasio suhu absolut T_3/T_2 = 2,35, maka rasio densitas ρ_3 / ρ_2 = PR / (T_3/T_2) = 16 / 2,35 ≈ 6,81. Jika tinggi sudu tingkat 1 adalah 340 mm (D_m tetap), tinggi sudu tingkat akhir menjadi sekitar 340 / 6,81 ≈ 50 mm. Latihan: hitung rasio tinggi sudu jika PR = 12 dan T_3/T_2 = 2,10 (ρ_3/ρ_2 ≈ 5,71).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain profil airfoil 3D NACA/DCA secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perbandingan langsung dengan anulus divergen turbin pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kompresor memiliki saluran lurus berdiameter tetap dari depan ke belakang.</p>
  </details>
  <details>
  <summary><h3>B. Rasio Tekanan per Tingkat (PR_stage) dan Alasan Banyaknya Tingkat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa menaikkan tekanan udara melawan gradien tekanan balik jauh lebih sulit daripada mengekspansi uap/gas di turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah tingkat kompresor aksial dari rasio tekanan total dan rasio tekanan rata-rata per tingkat.</p>
  <h4>Poin bahasan</h4>
  <p>Di dalam saluran kompresor, aliran bergerak melawan gradien tekanan yang naik (adverse pressure gradient) sehingga mudah mengalami pemisahan lapisan batas (boundary layer separation/stall). Oleh karena itu, kenaikan tekanan tiap tingkat dibatasi kecil (lazim PR_stage = 1,15–1,28 pada tingkat subsonik, lebih tinggi pada tingkat transonik depan), membutuhkan 12–20 tingkat untuk mencapai PR total 15–30. Sebaliknya satu tingkat turbin mampu menyerap rasio ekspansi 2:1 atau lebih [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio tekanan rata-rata per tingkat PR_stage; jumlah tingkat kompresor z_c; rasio tekanan total PR = (PR_stage)^z_c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi jumlah tingkat kompresor: z_c = ln(PR) / ln(PR_stage).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencapai rasio tekanan total PR = 18 dengan rata-rata PR_stage = 1,21, jumlah tingkat kompresor yang dibutuhkan adalah z_c = ln(18) / ln(1,21) ≈ 2,890 / 0,1906 ≈ 15,2 → 16 tingkat. Latihan: hitung z_c untuk kompresor aero-derivative bertekanan tinggi PR = 30 dengan PR_stage = 1,24 (ln 30 / ln 1,24 ≈ 15,8 → 16 tingkat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus difusi faktor Lieblein untuk setiap baris sudu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa kompresor turbin gas selalu memiliki lebih banyak baris tingkat daripada seksi turbinnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba merancang kompresor aksial dengan rasio tekanan 15 hanya dalam 4 tingkat seperti turbin uap.</p>
  </details>
  <details>
  <summary><h3>C. Inlet Guide Vane (IGV) dan Variable Guide Vane (VGV)</h3></summary>
  <p><strong>Catatan:</strong> Membahas fungsi sudu pengarah masuk yang dapat diputar sudutnya untuk mengatur aliran udara dan mencegah surge pada putaran rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua fungsi IGV/VGV: kontrol aliran beban parsial (menjaga suhu gas buang) dan proteksi stall saat start-up.</p>
  <h4>Poin bahasan</h4>
  <p>Inlet Guide Vane (IGV) adalah deretan sudu diam di depan tingkat 1 yang sudut kemiringannya dapat diputar secara serempak oleh aktuator ring. Pada saat start-up dan kecepatan rendah, IGV dan beberapa baris stator depan (VGV) ditutup sebagian (modulated closed) untuk menyesuaikan sudut datang aliran agar tingkat depan tidak stall sementara tingkat belakang tidak tersedak. Pada beban parsial generator (putaran konstan), penutupan IGV memangkas aliran udara sehingga suhu pembakaran/exhaust tetap tinggi demi efisiensi siklus gabungan [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut bukaan IGV θ_igv (°, misalnya 30° saat start-up hingga 86–90° terbuka penuh); pengurangan aliran udara (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Koordinasikan jadwal sudut IGV terhadap putaran terkoreksi (N / √T_02) saat start-up, serta terhadap beban atau suhu gas buang (EGT) pada operasi beban parsial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada turbin gas 50 MW berputaran tetap, penutupan IGV ke posisi minimum saat beban turun ke 65% memangkas aliran udara sekitar 25–30%, sehingga suhu gas keluar turbin (EGT) tetap terjaga di kisaran 530–560 °C alih-alih jatuh ke 420 °C. Latihan: sebutkan dampak kegagalan aktuator IGV yang macet terbuka penuh saat turbin sedang start-up (risiko rotating stall dan lonjakan arus start).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang mekanisme cincin penggerak unison ring dan bushing IGV secara mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pengendalian surge di Bab 4 dan sistem starting di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kalibrasi umpan balik posisi IGV (LVDT) sehingga jadwal sudut aktual menyimpang dari kurva kontroler.</p>
  </details>
  <details>
  <summary><h3>D. Kenaikan Suhu Kompresi dan Batas Material Tingkat Belakang Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana udara yang dikompresi memanas drastis hingga melampaui 400–550 °C sehingga mengubah kebutuhan material dari depan ke belakang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung suhu keluar kompresor T_03 dari rasio tekanan dan efisiensi politropik/isentropik.</p>
  <h4>Poin bahasan</h4>
  <p>Akibat kerja kompresi dan ketakmurnian isentropik, udara keluar kompresor (compressor discharge air) bisa mencapai 380–550 °C pada PR 15–35. Oleh sebab itu, baris tingkat depan dingin cukup memakai baja tahan karat 12% Cr (seperti AISI 403) atau paduan titanium (pada aero-derivative), sedangkan baris tingkat akhir yang panas wajib beralih ke paduan tahan panas berbasis nikel seperti Inconel 718 [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu total masuk T_02 (K); efisiensi isentropik kompresor η_c; eksponen rasio kalor spesifik udara γ = 1,40; suhu keluar T_03 = T_02 × [1 + (PR^((γ-1)/γ) - 1) / η_c].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio isentropik ideal τ_s = PR^(0,2857). Lalu hitung T_03 = T_02 × [1 + (τ_s - 1) / η_c] dalam Kelvin dan konversi kembali ke Celsius.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Udara masuk pada T_02 = 288,15 K (15 °C) dikompresi hingga PR = 18 dengan efisiensi isentropik η_c = 0,87. Maka τ_s = 18^0,2857 ≈ 2,283. Kenaikan suhu aktual factor = 1 + (1,283 / 0,87) ≈ 2,475, menghasilkan T_03 = 288,15 × 2,475 ≈ 713,1 K (≈ 440,0 °C). Latihan: hitung T_03 bila suhu udara ambien naik menjadi 35 °C (308,15 K → T_03 ≈ 489,5 °C).</p>
  <h4>Batas Cakupan</h4>
  <p>Perubahan nilai c_p dan γ udara pada suhu tinggi di atas 400 °C diabaikan untuk taksiran cepat satu langkah ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan batas suhu udara pendingin yang diambil dari compressor discharge untuk mendinginkan sudu turbin (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap udara keluar kompresor tetap dingin untuk mendinginkan sudu; suhu udara bleed sendiri sudah 400–500 °C namun masih jauh lebih dingin daripada gas 1.400 °C.</p>
  </details>
  <details>
  <summary><h3>E. Batas Celah Ujung (Tip Clearance) dan Pengaruh Fouling pada Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Membahas kerugian aliran bocor di ujung sudu kompresor serta dampak penumpukan kotoran di permukaan sudu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kehilangan efisiensi reversibel akibat fouling dari kehilangan permanen akibat erosi dan keausan tip clearance.</p>
  <h4>Poin bahasan</h4>
  <p>Kotoran lengket (debu halus + kabut oli/garam) paling banyak menumpuk pada tingkat 1 hingga 5 kompresor (fouling), mengubah bentuk airfoil dan menaikkan kekasaran sehingga memangkas aliran massa dan efisiensi hingga 3–7% dalam ribuan jam operasi. Penurunan ini bersifat reversibel (dapat dipulihkan lewat pencucian kompresor online/offline). Sebaliknya, erosi pasir dan pelebaran celah ujung sudu (tip rub) bersifat permanen dan baru pulih saat overhaul [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju fouling (% penurunan daya/aliran); celah radial tip δ_tip (mm); tinggi sudu L_b (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau tren efisiensi isentropik kompresor dan tekanan keluar p_03 pada kondisi ISO terkoreksi. Jika aliran massa terkoreksi turun &gt; 2–3%, jadwalkan offline crank wash.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu studi operasional menunjukkan bahwa fouling tingkat awal yang memangkas efisiensi kompresor dari 87% ke 84% pada mesin 30 MW dapat menurunkan daya output bersih sekitar 5–6%. Latihan: sebutkan perbedaan antara online wash dan offline crank wash (online dilakukan saat beban jalan untuk menjaga tren; offline dilakukan saat poros diputar starter untuk pembersihan menyeluruh).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail prosedur dan jadwal pencucian kompresor diuraikan pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem filtrasi udara masuk (Bab 2) dengan strategi pemeliharaan (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melakukan online water wash tanpa pernah menjadwalkan offline wash sehingga kotoran yang rontok dari tingkat depan justru menumpuk di tingkat belakang panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kompresor Sentrifugal, Bleed Valve, dan Pencegahan Surge/Stall</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi pemahaman kompresor turbin gas dengan membahas kompresor sentrifugal pada unit daya kecil, fenomena ketidakstabilan rotating stall dan surge, serta sistem katup bleed.</p>
  <details>
  <summary><h3>A. Peran Kompresor Sentrifugal pada Turbin Gas Daya Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan kekompakan dan rasio tekanan per tingkat tinggi kompresor sentrifugal untuk unit mikro dan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara kompresor sentrifugal dan aksial berdasarkan kapasitas aliran massa dan target daya.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk turbin gas kecil (di bawah 5 MW, termasuk unit APU dan turbin industri mikro), tinggi sudu kompresor aksial menjadi terlalu kecil dan didominasi rugi ujung. Kompresor sentrifugal (radial) menawarkan rasio tekanan tinggi per tingkat (PR = 3,5–6,0 dalam satu impeller!), lebih tahan terhadap FOD serta fouling, dan biaya manufaktur lebih rendah meskipun efisiensi puncaknya sedikit di bawah kompresor aksial besar (80–85% vs 86–90%) [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio tekanan per impeller PR_imp; kecepatan ujung impeller u_2 (m/s, lazim 400–550 m/s); rasio hub/tip.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kaidah ukuran: aliran massa kecil → pilih sentrifugal (1 atau 2 tingkat seri); aliran massa sedang hingga besar (&gt; 15–20 kg/s) → pilih aksial atau kombinasi aksial–sentrifugal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin gas kecil 2 MW mencapai PR = 10 hanya dengan 2 impeller sentrifugal seri (masing-masing PR ≈ 3,16), dibandingkan 12–14 tingkat jika memakai kompresor aksial penuh. Latihan: sebutkan mengapa kombinasi beberapa tingkat aksial di depan diikuti satu tingkat sentrifugal di belakang (axi-centrifugal) sering dipakai pada turbin helikopter/industri 1–5 MW.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain geometri diffuser baling-baling (vaned diffuser) secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi seksi kompresor aksial pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai satu impeller sentrifugal tunggal untuk mesin pembangkit listrik 100 MW yang akan menghasilkan diameter terlalu besar dan efisiensi lebih rendah.</p>
  </details>
  <details>
  <summary><h3>B. Rotating Stall vs Surge: Mekanisme Fisik Ketidakstabilan Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fenomena lokal pemisahan aliran berputar (rotating stall) dari osilasi aliran balik global berenergi tinggi (surge).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi gejala tekanan, suara, dan getaran saat kompresor mendekati garis surge.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika aliran massa udara berkurang melampaui batas tertentu pada rasio tekanan tinggi, sudut datang aliran pada sudu kompresor membesar drastis hingga aliran terlepas. Pada rotating stall, sel kantong udara diam terbentuk dan berputar mengelilingi rotor pada ~30–60% kecepatan poros, menurunkan performa namun aliran total tetap maju. Pada surge (lebih parah), seluruh aliran massa berosilasi maju–mundur dengan ledakan balik bertekanan tinggi ke arah inlet, memicu lonjakan suhu gas buang (EGT) dan getaran mekanis hebat yang dapat merusak mesin dalam hitungan detik [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju aliran massa terkoreksi m_dot_corr = m_dot × √(T_02/T_ref) / (p_02/p_ref); rasio tekanan PR; frekuensi osilasi surge (lazim 1–10 Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot titik operasi pada peta kompresor (compressor map). Hitung margin surge terhadap titik kerja normal: SM = [(PR_surge / m_corr,surge) / (PR_op / m_corr,op) - 1] × 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada putaran konstan tertentu, titik operasi normal berada di PR = 14 dan m_corr = 40 kg/s, sedangkan titik batas surge berada di PR = 16 dan m_corr = 36 kg/s. Margin surge = [(16/36) / (14/40) - 1] × 100% = (0,4444 / 0,3500 - 1) × 100% ≈ 27,0% (sangat aman). Latihan: hitung SM jika titik operasi bergeser ke PR = 15 dan m_corr = 37 kg/s (≈ 9,6% — mendekati batas bahaya!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan model matematis dinamis sistem Moore-Greitzer.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi utama pemasangan VGV (Bab 3.C) dan bleed valve (Subbab 4.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda awal surge saat start-up dengan terus menambah suplai bahan bakar yang justru mendorong tekanan belakang dan memperparah surge.</p>
  </details>
  <details>
  <summary><h3>C. Katup Bleed Antar-Tingkat (Interstage Bleed Valve) saat Start-Up</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pembuangan sebagian udara dari tengah kompresor melindungi tingkat depan dari stall pada putaran rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi dan logika buka-tutup bleed valve sepanjang urutan percepatan start-up hingga beban penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Pada kecepatan rendah saat start-up (misalnya 30–80% rpm), densitas udara belum naik cukup tinggi di tingkat belakang sehingga ruang sempit di bagian akhir kompresor mencekik aliran masuk (choking), memaksa tingkat depan beroperasi di aliran sangat rendah dan rawan stall. Katup bleed antar-tingkat (air bleed valve / ABV) sengaja dibuka untuk membuang 10–25% udara ke atmosfer atau exhaust duct agar aliran melalui tingkat depan naik dan aman. Begitu putaran mendekati nominal (lazim 85–95% rpm), katup menutup rapat penuh agar tidak membuang efisiensi [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lokasi port bleed (umumnya di tingkat ke-4 hingga ke-8); kapasitas buang bleed (% aliran); ambang putaran tutup N_close (% rpm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi urutan interlock: sebelum starter memutar rotor, semua katup ABV wajib terkonfirmasi posisi terbuka penuh (fail-safe open saat kehilangan daya/udara instrumen).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin gas industrial memiliki 2 katup bleed di tingkat ke-5 dan 1 katup di tingkat ke-10. Jika salah satu katup bleed gagal menutup saat beban penuh, sekitar 8–10% udara bertekanan terbuang sia-sia dan daya mesin turun drastis sambil suhu ruang bakar/EGT melonjak mencoba mengejar beban. Latihan: sebutkan mengapa katup bleed dirancang fail-open (agar lebih aman terhadap risiko surge destruktif bila kontrol gagal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem katup anti-surge eksternal untuk kompresor proses yang digerakkan turbin.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan prosedur start-up aman pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunci katup bleed dalam posisi tertutup paksa saat pengujian tanpa menyelesaikan penyebab alarm posisi.</p>
  </details>
  <details>
  <summary><h3>D. Pemasokan Udara Pendingin Sekunder (Bleed Extraction untuk Turbin)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan udara bleed start-up yang dibuang ke luar dari udara bleed internal yang terus dialirkan untuk pendinginan sudu dan perapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri lokasi pengambilan udara pendingin kompresor sesuai kebutuhan tekanan tiap baris turbin.</p>
  <h4>Poin bahasan</h4>
  <p>Selain udara start-up bleed, kompresor menyuplai sekitar 15–22% aliran udaranya secara permanen melalui saluran internal (secondary air system) untuk: (1) mendinginkan NGV dan sudu turbin tingkat awal (diambil dari tingkat akhir / compressor discharge), (2) mendinginkan cakram turbin dan rongga tengah (diambil dari tingkat menengah), serta (3) menyegel bantalan oli dan balance piston. Pengambilan pada tekanan yang tepat menjaga rugi kerja kompresor serendah mungkin [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi udara pendingin total f_cool (15–22%); tekanan sumber bleed p_bleed (MPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tekanan udara bleed selalu memiliki margin positif di atas tekanan gas panas lokal (Δp_margin ≥ 10–15%) agar tidak terjadi ingesti gas panas (hot gas ingestion) masuk ke rongga cakram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tekanan gas panas di depan cakram turbin tingkat 2 adalah 0,65 MPa, maka udara bleed pendingin yang disalurkan ke ruang tersebut wajib diambil dari tingkat kompresor yang menghasilkan minimal ~0,75 MPa setelah dikurangi rugi tekan saluran. Latihan: sebutkan konsekuensi fatal bila tekanan bleed turun di bawah tekanan gas panas (gas 900 °C masuk menyapu cakram rotor yang bukan superalloy tingkat 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail desain seal internal dan rongga cakram dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pemasok utama udara bagi sistem pendinginan sudu di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh udara pendingin diambil dari keluar kompresor (discharge) bertekanan maksimum padahal baris turbin belakang cukup disuplai dari tingkat tengah.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Mekanis Kompresor terhadap FOD dan Uji Keseimbangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketahanan mekanis baris sudu depan kompresor terhadap benturan benda asing dan keharusan keseimbangan dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kerusakan FOD di sisi inlet dari DOD (domestic object damage) akibat pelepasan komponen internal.</p>
  <h4>Poin bahasan</h4>
  <p>Sudu kompresor baris awal (stage 1) berputar sangat cepat dan tipis sehingga sangat rentan retak atau gompal jika menghisap baut, serpihan filter, atau potongan es (FOD). Kerusakan ini mengubah karakteristik aliran dan memicu ketidakseimbangan rotor tinggi secara mendadak. Setiap inspeksi borescope wajib memeriksa tepi depan tingkat 1 untuk nick/dent melampaui batas blending perbaikan pabrikan [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran cacat batas blending (mm); tingkat vibrasi alarm poros (mm/s atau μm pp).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan protokol housekeeping ketat (tool control) sebelum menutup inlet plenum. Pastikan kawat pengunci (safety wire) dan mur pada rumah filter terkunci ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah potongan baut M6 seberat 10 gram yang jatuh di leher bellmouth dan menghantam sudu tingkat 1 berkecepatan ujung 380 m/s menghasilkan energi tumbukan ekivalen sekitar 0,5 × 0,01 × 380^2 ≈ 722 J — cukup untuk mematahkan sudu dan memicu kerusakan berantai ke belakang. Latihan: hitung energi tumbukan jika serpihan es 50 g menghantam pada kecepatan relatif 300 m/s (2.250 J).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengelasan rekonstruksi airfoil sudu kompresor di bengkel.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan inspeksi borescope pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup casing inlet tanpa melakukan pencocokan daftar perkakas kerja (foreign material exclusion check).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Arsitektur Ruang Bakar (Can, Can-Annular, Annular) dan Stabilisasi Nyala</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi fisik ruang bakar turbin gas, fungsi masing-masing zona aliran udara, serta cara menjaga nyala api tetap stabil di dalam aliran udara berkecepatan tinggi.</p>
  <details>
  <summary><h3>A. Perbandingan Tiga Arsitektur Combustor: Can, Can-Annular, dan Annular</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keuntungan ukuran, kemudahan perawatan, dan keseragaman suhu keluar dari ketiga konfigurasi ruang bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih arsitektur combustor berdasarkan kelas mesin (heavy-duty industrial vs aero-derivative) dan tuntutan perawatan.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin gas memakai tiga jenis ruang bakar: (1) can/tubular (beberapa tabung terpisah, sangat mudah dirawat tetapi besar dan berat), (2) can-annular / tubo-annular (banyak liner silinder tersusun melingkar di dalam satu casing bersama — dominan pada heavy-duty industrial besar karena mudah diakses dan diuji penuh per kaleng), dan (3) annular (satu ruang cincin kontinu — dominan pada aero-derivative dan turbin modern kompak karena luas permukaan dingin lebih kecil, jatuh tekan rendah, dan profil suhu merata) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah kaleng/nozzle bahan bakar n_can; rasio luas permukaan dinding terhadap volume; jatuh tekan ruang bakar Δp_comb / p_03 (lazim 3–5%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi pilihan: jika prioritasnya kemudahan penggantian liner tanpa membuka casing utama dan operasi dual-fuel fleksibel → can-annular; jika prioritasnya bobot ringan, panjang kompak, dan emisi/jatuh tekan minimum → annular.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Banyak turbin industrial kelas 100–300 MW menggunakan 10 hingga 18 kaleng can-annular yang dihubungkan tabung penyala silang (cross-fire tubes) sehingga cukup 2 penyala (igniter) untuk menyalakan seluruh ruang bakar. Latihan: sebutkan satu kelemahan utama ruang bakar annular saat terjadi kerusakan liner lokal (perbaikan umumnya menuntut pembongkaran lebih besar pada casing mesin).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ruang bakar tipe silo tunggal raksasa klasik secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi wadah fisik bagi sistem pembakaran rendah emisi dan transition piece pada Bab 6 dan 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ruang bakar can-annular hanya dapat menggunakan satu nozzle bahan bakar per kaleng; desain DLN modern memasang 5–7 nozzle dalam satu kaleng.</p>
  </details>
  <details>
  <summary><h3>B. Pembagian Aliran Udara: Primary, Secondary, dan Dilution Zone</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa hanya sekitar 20–30% udara kompresor yang langsung membakar bahan bakar sedangkan sisanya mengatur pencampuran dan pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan distribusi persentase udara masuk ke zona primer, sekunder, dan pengenceran (dilution).</p>
  <h4>Poin bahasan</h4>
  <p>Udara yang keluar dari kompresor masih jauh melebihi kebutuhan stoikiometris bahan bakar (overall air-fuel ratio lazim 45:1 hingga 60:1, dibanding stoikiometris ~15–17:1). Jika seluruh udara dicampur sekaligus, api akan padam (lean blowout). Oleh sebab itu aliran dipecah: (1) zona primer (~20–30% udara) membentuk kondisi mendekati stoikiometris dan pusaran resirkulasi untuk menjaga api hidup, (2) zona sekunder (~20–30%) menuntaskan oksidasi CO menjadi CO2, dan (3) zona pengenceran (~40–50%) menurunkan suhu gas dari ~2.000 °C menjadi target masuk NGV (1.100–1.500 °C) serta mendinginkan dinding liner [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio udara–bahan bakar AFR (massa udara / massa bahan bakar); rasio ekuivalensi φ = AFR_stoic / AFR_act; suhu nyala adiabatik lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan neraca pembagian aliran liner: pastikan m_primary + m_secondary + m_dilution + m_liner_cool = m_total_air.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin gas membakar gas alam (AFR_stoic ≈ 17,2) dengan aliran udara 100 kg/s dan bahan bakar 2,0 kg/s, sehingga AFR keseluruhan = 50:1 (φ ≈ 0,34 — sangat kurus). Agar nyala tetap stabil, hanya sekitar 30–35 kg/s udara masuk ke zona primer. Latihan: hitung kelebihan udara total dalam persen ((50 / 17,2 - 1) × 100% ≈ 191%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kinetika reaksi kimia radikal pembentukan polutan secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman desain pembakaran premixed rendah NOx pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap udara yang tidak ikut bereaksi di zona primer adalah udara terbuang sia-sia; justru udara itulah fluida kerja utama dan pelindung suhu turbin.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Stabilisasi Nyala: Swirler dan Zona Resirkulasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana nyala api ditahan agar tidak terhembus padam oleh arus udara yang melaju puluhan hingga ratusan meter per detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi swirl vane dan pusaran balik toroidal (recirculation zone) di depan nosel bahan bakar.</p>
  <h4>Poin bahasan</h4>
  <p>Kecepatan nyala laminar bahan bakar gas alam hanya sekitar 0,4 m/s (turbulen beberapa m/s), jauh lebih lambat daripada kecepatan udara keluar diffuser kompresor (30–100 m/s). Untuk menahan api, setiap nosel dilengkapi swirler (baling-baling pemutar) yang memutar udara masuk dan menciptakan penurunan tekanan di sumbu tengah sehingga gas panas tersedot berbalik arah (central toroidal recirculation zone). Zona balik ini terus menyalakan campuran bahan bakar–udara segar yang baru masuk [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan pusaran (swirl number, S_w, lazim 0,6–1,2); kecepatan udara aksial ruang bakar v_ref (m/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah sudut swirler cukup kuat (S_w &gt; 0,6) untuk membentuk titik stagnasi balik yang stabil tanpa memicu nyala balik (flashback) ke dalam mulut nosel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan menahan gas panas pada recirculation zone bersuhu &gt; 1.600 °C tepat di mulut nosel, waktu tinggal (residence time) gas di zona primer meningkat menjadi beberapa milidetik sehingga pembakaran berlangsung kontinu bahkan pada kecepatan udara masuk 60 m/s. Latihan: sebutkan risiko jika terjadi flashback pada nosel premixed (api mundur ke dalam saluran pencampur dan melelehkan ujung nosel).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi LES turbulensi pembakaran.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan dinamika pembakaran thermoacoustic di Subbab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperkecil sudut swirler semata untuk menekan jatuh tekan hingga zona resirkulasi hilang dan api mengalami flame-out.</p>
  </details>
  <details>
  <summary><h3>D. Transition Piece dan Koneksi ke Nozzle Guide Vane (NGV)</h3></summary>
  <p><strong>Catatan:</strong> Membahas saluran transisi yang mengubah penampang bulat kaleng ruang bakar menjadi segmen busur anulus tepat di depan NGV tingkat 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi mekanis dan aerodinamis transition piece serta segel fleksibel di sambungannya.</p>
  <h4>Poin bahasan</h4>
  <p>Pada ruang bakar can-annular, transition piece menghubungkan mulut silinder liner menuju segmen busur melingkar masukan NGV. Karena menerima suhu gas paling panas di seluruh mesin sekaligus mengalami pemuaian termal berbeda terhadap casing luar, sambungan hulu dan hilirnya dilengkapi segel mengambang (hula seals, leaf seals, atau cloth seals) yang meredam kebocoran udara kompresor tanpa mengunci gerak muai termal [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beda tekanan melintasi dinding transition piece Δp_tp (kPa); celah muai termal; ketebalan lapisan TBC internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat inspeksi HGPI, periksa keretakan termal di sudut belokan transition piece, keausan hula seal akibat getaran akustik, dan kelupasan lapisan TBC bagian dalam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika hula seal pada transition piece aus parah dan membiarkan udara kompresor dingin bocor masuk memintas zona primer ke ujung NGV, maka pencampuran bahan bakar di zona primer menjadi terlalu kaya (memicu lonjakan NOx) dan suhu keliling NGV menjadi tidak rata. Latihan: sebutkan dua fungsi utama lapisan TBC di dalam dinding transition piece (menurunkan suhu logam dasar dan mengurangi jumlah udara pendingin dinding).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengelasan perbaikan retak nikel superalloy.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani ruang bakar langsung ke pintu masuk NGV tingkat 1 (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengelas kaku sambungan transition piece ke rangka NGV sehingga memicu retak lelah termal saat mesin start-up.</p>
  </details>
  <details>
  <summary><h3>E. Jatuh Tekan Ruang Bakar dan Tabung Penyala Silang (Cross-Fire Tubes)</h3></summary>
  <p><strong>Catatan:</strong> Membahas alasan dibutuhkannya sedikit jatuh tekan terukur di ruang bakar serta mekanisme perambatan api antar-kaleng saat penyalaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kompromi antara jatuh tekan ruang bakar untuk kualitas pencampuran vs kehilangan daya mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang bakar membutuhkan jatuh tekan sekitar 3–5% dari tekanan keluar kompresor agar kecepatan jet udara melalui lubang-lubang liner cukup tinggi untuk menembus arus utama dan mencampur bahan bakar dengan baik. Jika jatuh tekan terlalu kecil, pencampuran buruk dan suhu keluar pincang; jika terlalu besar, efisiensi turbin langsung turun. Pada ruang bakar can dan can-annular, tabung cross-fire menghubungkan seluruh kaleng agar api dari 1–2 kaleng berbusi merambat merata ke semua kaleng dalam hitungan detik [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jatuh tekan relatif Δp_b / p_03 (lazim 3–5%); waktu perambatan api cross-fire (detik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau perbedaan suhu gas buang (EGT spread) antar-termokopel melingkar saat start-up. Lonjakan suhu di sebagian sektor dan dingin di sektor lain menandakan satu kaleng gagal menyala (missed light-off) akibat sumbatan cross-fire tube atau nosel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada p_03 = 1,8 MPa (1.800 kPa), target jatuh tekan ruang bakar 4% setara Δp_b = 72 kPa. Setiap kenaikan Δp_b sebesar 1% tambahan kira-kira menurunkan daya bersih mesin sekitar 0,5–0,8%. Latihan: hitung jatuh tekan 3,5% untuk kompresor dengan p_03 = 2,4 MPa (84 kPa).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang dimensi lubang pengenceran liner secara empiris.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan prosedur pengapian dan deteksi flame-out di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tabung cross-fire retak atau tersumbat yang menyebabkan keterlambatan penyalaan (hard light-off) dan ledakan tekanan kecil di satu kaleng.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sistem Bahan Bakar, Pembakaran Premixed Rendah Emisi (DLN/DLE), dan Pendinginan Liner</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan injeksi bahan bakar gas maupun cair, peralihan teknologi menuju pembakaran Dry Low NOx (DLN/DLE), osilasi termoakustik, dan pendinginan dinding liner ruang bakar.</p>
  <details>
  <summary><h3>A. Perbandingan Bahan Bakar Gas Alam, Cair (Distilat), dan Dual-Fuel</h3></summary>
  <p><strong>Catatan:</strong> Membahas perbedaan sistem nosel penyemprotan untuk bahan bakar gas, solar/distilat cair, dan kompatibilitas bahan bakar hidrogen masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kebutuhan atomisasi bahan bakar cair dibanding pencampuran cepat bahan bakar gas.</p>
  <h4>Poin bahasan</h4>
  <p>Gas alam (dominan metana) langsung bercampur dengan udara melalui lubang injeksi sederhana tanpa atomisasi. Bahan bakar cair (solar/diesel) wajib diatomisasi menjadi kabut tetes halus (di bawah 50–80 μm) lewat pressure-swirl atau air-assist atomizer sebelum menguap dan terbakar. Banyak turbin industri bersifat dual-fuel agar dapat beralih mulus saat pasokan gas terganggu, dilengkapi sistem purge udara agar sisa bahan bakar cair tidak mengerak (coking) di dalam nosel saat memakai gas [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks Wobbe gas WI = LHV_vol / √SG (MJ/m^3); ukuran tetes Sauter Mean Diameter (SMD, μm); tekanan suplai gas (lazim 20–40 bar abs).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tekanan suplai gas selalu berada di atas tekanan ruang bakar p_03 dengan margin cukup (~5–10 bar lebih tinggi) agar katup kontrol gas bekerja di rentang stabil. Periksa kestabilan Wobbe Index bila komposisi gas berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tekanan keluar kompresor p_03 = 1,8 MPa abs (18 bar abs), sistem kompresor penguat gas (fuel gas booster) biasanya diatur memasok gas pada ~25–28 bar abs agar jatuh tekan melintasi katup kontrol dan nosel memadai. Latihan: sebutkan dampak utama jika air kondensat atau cairan hidrokarbon berat terbawa masuk ke nosel gas (lonjakan panas mendadak, retak liner, atau flashback).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengolahan gas asam H2S atau pemanasan bahan bakar berat (heavy fuel oil).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan untuk perbandingan mode pembakaran DLN pada Subbab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan saluran bahan bakar cair diam tanpa purge udara saat beroperasi penuh dengan gas sehingga terjadi kokas dan penyumbatan nosel.</p>
  </details>
  <details>
  <summary><h3>B. Pembakaran Difusi vs Dry Low NOx (DLN / DLE Lean-Premixed)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pembakaran kurus tercampur awal memangkas pembentukan NOx termal tanpa penyemprotan air atau uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan batas suhu pembentukan NOx termal dan mekanisme penurunan emisi pada pembakaran lean-premixed.</p>
  <h4>Poin bahasan</h4>
  <p>Pembakaran difusi klasik mencampur bahan bakar dan udara di dalam api sehingga zona lokal selalu mencapai suhu stoikiometris (&gt; 2.000 °C), tempat nitrogen dan oksigen udara bereaksi cepat membentuk NOx termal (&gt; 150 ppm). Untuk memenuhi regulasi lingkungan tanpa injeksi air/uap, sistem DLN/DLE mencampur bahan bakar dan udara berlebih (φ ≈ 0,45–0,60) terlebih dahulu di luar zona api agar suhu nyala turun di bawah ~1.550–1.600 °C, menekan NOx ke kisaran 9–25 ppmv (pada 15% O2 kering) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsentrasi emisi NOx (ppmv @ 15% O2 dry); CO (ppmv); ambang suhu pembentukan NOx termal (~1.550–1.600 °C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga jendela operasi suhu api di antara dua batas: batas atas (NOx melonjak drastis di atas ~1.600 °C) dan batas bawah (pembakaran tak sempurna meningkatkan CO dan memicu lean blowout di bawah ~1.350 °C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pembakar DLN modern menjaga suhu zona api primer di sekitar 1.480 °C sehingga menghasilkan emisi NOx ~15 ppmv dan CO ~10 ppmv pada beban dasar. Latihan: sebutkan mengapa sistem DLN umumnya memakai beberapa tahap mode pembakaran (pilot/diffusion saat start-up lalu berpindah ke lean-premixed saat beban naik di atas ~40–60%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem reduksi katalitik selektif (SCR) di cerobong gas buang.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan tantangan getaran pembakaran pada Subbab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan rasio bahan bakar tanpa batas untuk memotong NOx hingga api justru melepaskan lonjakan emisi CO dan padam.</p>
  </details>
  <details>
  <summary><h3>C. Injeksi Air dan Uap untuk Kontrol NOx dan Tambahan Daya</h3></summary>
  <p><strong>Catatan:</strong> Membahas alternatif klasik pengendalian NOx pada pembakar difusi maupun bahan bakar cair dengan menginjeksi air demin atau uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keuntungan pengendalian emisi lewat injeksi air/uap terhadap potensi kerugian efisiensi atau korosi.</p>
  <h4>Poin bahasan</h4>
  <p>Pada turbin lama atau saat membakar bahan bakar cair di pembangkit industri, injeksi air demineralisasi (atau uap bertekanan) langsung ke zona primer menyerap panas laten dan kalor sensibel untuk menurunkan puncak suhu api stoikiometris, memangkas NOx dari &gt; 150 ppm ke di bawah 42 ppm. Injeksi ini juga menambah laju massa melewati turbin sehingga menaikkan daya poros sebesar 3–8%, tetapi air wajib super murni (di bawah 1 μS/cm) guna mencegah kerak dan korosi panas [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio massa air terhadap bahan bakar WFR (lazim 0,5–1,0); konduktivitas air demin (di bawah 1 μS/cm); kenaikan daya (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kualitas air secara kontinu sebelum menyuntikkan. Pastikan batas torsi kopling dan suhu logam turbin tetap dalam batas desain ketika tambahan massa meningkatkan daya poros.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika turbin membakar bahan bakar 2,5 kg/s dengan rasio injeksi air WFR = 0,8, maka laju air demin yang dibutuhkan adalah 2,0 kg/s (7,2 ton/jam). Latihan: sebutkan satu dampak negatif pemakaian injeksi air pada siklus sederhana tanpa pemulihan panas (panas laten penguapan air membuang energi bahan bakar sehingga efisiensi termal sedikit turun).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem instalasi pengolahan air demineralisasi (RO/EDI).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem pembakaran dengan metode power augmentation basah pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai air pendingin biasa atau air sumur untuk injeksi ruang bakar sehingga deposit garam langsung menghancurkan TBC dan NGV.</p>
  </details>
  <details>
  <summary><h3>D. Dinamika Pembakaran (Combustion Dynamics / Thermoacoustic Instability)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena dengung tekanan tinggi di dalam ruang bakar lean-premixed yang dapat meremukkan liner dalam waktu singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali penyebab osilasi termoakustik dan instrumen pemantauannya.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang bakar DLN bekerja dekat batas padam kurus sehingga fluktuasi kecil aliran udara atau bahan bakar langsung mengubah laju pelepasan panas yang sefase dengan gelombang akustik di dalam kaleng (kriteria Rayleigh). Osilasi tekanan (combustion humming/rumble) ini memiliki frekuensi puluhan hingga ratusan Hz dan dapat meretakkan liner, transition piece, dan hula seal secara cepat. Mitigasi dilakukan melalui sensor tekanan dinamis piezoelektrik, penyesuaian rasio pilot/main fuel (tuning), dan peredam Helmholtz resonator [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Amplitudo pulsa tekanan dinamis p'_rms (kPa atau psi); frekuensi dominan f_dyn (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau terus-menerus spektrum frekuensi p'_rms setiap kaleng combustor. Jika amplitudo melampaui batas alarm, sistem otomatis melakukan penyesuaian split bahan bakar atau menurunkan beban guna keluar dari zona resonansi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ruang bakar DLN, batas operasi normal pulsa tekanan umumnya dijaga di bawah 2–5 kPa rms (0,3–0,7 psi rms). Jika terjadi pergeseran suhu ambien musim dingin yang menaikkan pulsa menjadi 20 kPa rms pada 180 Hz, retak lelah pada dinding liner bisa terjadi dalam beberapa ratus jam saja. Latihan: sebutkan satu cara paling cepat untuk menstabilkan osilasi DLN saat tuning (menaikkan porsi bahan bakar pilot difusi beberapa persen).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan gelombang akustik tiga dimensi di dalam rongga annular.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan kewaspadaan resonansi mekanis sudu di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan alarm combustion dynamics karena tidak terlihat langsung dari suhu gas buang rata-rata (EGT).</p>
  </details>
  <details>
  <summary><h3>E. Pendinginan Dinding Liner Combustor (Film, Effusion, dan Impingement)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara logam liner yang hanya setebal beberapa milimeter bertahan menghadapi api &gt; 1.800 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan slot film cooling, louver cooling, dan effusion/multi-hole cooling pada liner ruang bakar.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk mencegah pelelehan dinding liner, digunakan kombinasi pendinginan: (1) impingement cooling di sisi luar dengan menyemprotkan jet udara ke dinding belakang liner, (2) film/louver cooling yang menyelipkan selaput udara tipis di permukaan dalam dinding sejajar aliran api, dan (3) effusion cooling (ribuan lubang kecil miring) yang membentuk lapisan udara dingin kontinu. Lapisan TBC di permukaan dalam membantu menurunkan beban panas radiasi [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu logam dinding liner T_liner (°C); fraksi udara pendingin liner (% aliran total); diameter lubang effusion (~0,5–1,5 mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan lubang-lubang kecil cooling tidak tersumbat kerak karbon bahan bakar cair maupun debu halus; periksa perubahan warna (hot spot/discoloration) saat inspeksi borescope.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika liner ruang bakar baja paduan nikel memiliki suhu batas kerja 900 °C sementara suhu api dalam 1.900 °C, kombinasi lapisan TBC setebal ~0,3 mm ditambah film cooling mampu mempertahankan suhu logam di kisaran 800–850 °C. Latihan: sebutkan keuntungan utama effusion cooling dibanding slot louver tradisional (distribusi suhu lebih seragam dengan konsumsi udara pendingin lebih hemat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengeboran laser untuk ribuan lubang effusion.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke teknik pendinginan sudu turbin pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghambat aliran udara anulus di sekeliling luar liner dengan kabel instrumen atau selubung salah pasang yang menciptakan hot spot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Nozzle Guide Vane (NGV) Tingkat Pertama dan Distribusi Profil Temperatur</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas komponen statis paling kritis di jalur gas panas turbin gas: Nozzle Guide Vane (NGV) tingkat pertama yang menerima gas langsung dari ruang bakar pada tekanan dan suhu puncak.</p>
  <details>
  <summary><h3>A. Fungsi Aerotermal dan Geometri Nozzle Guide Vane (NGV) Tingkat 1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran NGV sebagai pemercepat aliran gas panas bertekanan tinggi sekaligus pengarah sudut datang ke barisan sudu jalan pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan beban termal dan mekanis NGV (statis) dibandingkan sudu jalan pertama (berputar).</p>
  <h4>Poin bahasan</h4>
  <p>NGV tingkat pertama (disebut juga first-stage vane/nozzle) mengubah sebagian entalpi dan tekanan statis gas keluar ruang bakar menjadi kecepatan tinggi terarah agar sudu jalan pertama dapat mengekstrak kerja poros secara efisien. Karena diam, NGV tidak menanggung tegangan sentrifugal seperti rotor, tetapi ia menanggung suhu gas stagnasi puncak paling ekstrem (belum mengalami ekspansi kerja!) ditambah tegangan lentur aerodinamis dan kejut termal saat trip [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu stagnasi masuk turbin TIT / T_04 (°C); rasio tekanan NGV; bilangan Mach keluar NGV (umumnya 0,80–1,05).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kondisi batas NGV: verifikasi luas tenggorokan total (effective throat area, A_throat) karena parameter ini mengendalikan rasio tekanan kompresor dan kapasitas aliran seluruh mesin turbin gas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada turbin gas bertekanan 18 bar dengan suhu masuk NGV 1.400 °C, saluran NGV tingkat 1 sering bekerja mendekati kondisi tercekik (choked, Mach ≈ 0,95–1,0) untuk mempercepat gas dari ~100 m/s menjadi &gt; 550 m/s. Latihan: sebutkan dampak jika erosi atau deformasi memperluas A_throat NGV sebesar 3% (rasio tekanan kompresor PR turun dan aliran bahan bakar perlu dinaikkan untuk mempertahankan daya).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi kontur 3D airfoil NGV menggunakan simulasi CFD.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keluaran ruang bakar (Bab 5–6) langsung ke rotor turbin (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap NGV paling aman dari kerusakan hanya karena tidak berputar; nyatanya retak termal dan oksidasi NGV tingkat 1 adalah temuan tersering dalam inspeksi jalur gas panas.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Pola Suhu (Pattern Factor / OTDF) dan Profil Radial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketidakseragaman suhu gas keluar ruang bakar dan cara mengendalikan puncak titik panas (hot streak) agar tidak membakar NGV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Overall Temperature Distribution Factor (OTDF) dan menjelaskan pentingnya profil suhu radial.</p>
  <h4>Poin bahasan</h4>
  <p>Gas panas yang keluar dari ruang bakar tidak memiliki suhu seragam. Nilai puncak lokal T_max dapat melampaui suhu rata-rata T_4,avg sebesar 80–200 °C. Parameter OTDF (pattern factor) = (T_max - T_4,avg) / (T_4,avg - T_03) mengukur keparahan ketidakseragaman tersebut (target desain baik ≤ 0,25–0,35). Untuk sudu jalan berputar, distribusi suhu radial (RTDF) dijaga agar bagian terpanas berada di tengah bentang sudu (50–70% tinggi), sedikit lebih dingin di akar yang bertegangan tinggi dan ujung yang rawan oksidasi [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu puncak lokal T_max (°C); suhu rata-rata keluar combustor T_4,avg (°C); suhu keluar kompresor T_03 (°C); OTDF (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung OTDF = (T_max - T_4,avg) / (T_4,avg - T_03). Jika OTDF membesar saat operasi (indikasi satu nosel bocor/tersumbat), umur pakai NGV di sektor tersebut anjlok tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika T_03 = 440 °C, T_4,avg = 1.340 °C (kenaikan 900 °C), dan T_max lokal terukur 1.565 °C, maka OTDF = (1.565 - 1.340) / 900 = 225 / 900 = 0,25. Latihan: hitung T_max lokal bila OTDF memburuk menjadi 0,35 pada data sama (1.340 + 0,35 × 900 = 1.655 °C — melompat +90 °C!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan metode pengukuran pyrometer optik pada lapangan pengujian.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan mengapa pendinginan sudu dan TBC (Bab 9–10) dirancang berdasarkan T_max lokal, bukan T_4,avg.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang ketahanan material NGV hanya memakai suhu rata-rata T_4,avg sehingga segmen di depan hot streak meleleh lebih dini.</p>
  </details>
  <details>
  <summary><h3>C. Pendinginan Endwall (Platform) dan Segmen Ganda/Tunggal NGV</h3></summary>
  <p><strong>Catatan:</strong> Membahas tantangan pendinginan platform bagian dalam dan luar NGV serta alasan pemecahan cincin NGV menjadi segmen kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi pembagian cincin NGV menjadi segmen 1–2 bilah dan penyegelan celah antar-segmen.</p>
  <h4>Poin bahasan</h4>
  <p>Jika NGV dibuat sebagai satu cincin baja utuh 360°, pemuaian termal saat dipanaskan ke &gt; 1.300 °C akan menimbulkan tegangan melingkar ekstrem dan retak fatal. Oleh karena itu NGV dicetak dalam segmen terpisah (masing-masing 1 atau 2 bilah airfoil) yang bebas memuai di dalam alur casing. Celah sempit antar-segmen ditutup menggunakan strip seal tipis (feather seal) yang dibilas udara pendingin guna mencegah kebocoran gas panas masuk ke belakang casing [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah bilah per segmen (1 atau 2); celah muai antar-segmen (mm); aliran udara purge seal (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat inspeksi HGPI, periksa hilangnya atau retaknya feather seal antar-platform serta cek keausan lubang penyangganya. Pastikan platform dalam dan luar memiliki pendinginan impingement yang memadai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada cincin NGV berdiameter 1,6 m (keliling ≈ 5.027 mm) yang dibagi menjadi 40 segmen (125 mm per segmen), pemuaian termal lokal dari 20 °C ke 850 °C hanya sekitar 1,5 mm per segmen — mudah diserap celah feather seal tanpa mengunci cincin. Latihan: sebutkan dampak jika udara purge antar-platform terlalu rendah (gas panas masuk dan merusak dudukan casing luar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengecoran investment casting untuk platform kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan pendinginan sudu di Bab 9 dan inspeksi jalur gas panas di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi feather seal yang hilang saat perakitan sehingga terjadi kebocoran gas panas ke rongga casing luar.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Turbine Inlet Temperature (TIT) vs Firing Temperature vs EGT</h3></summary>
  <p><strong>Catatan:</strong> Menjernihkan ketiga istilah suhu yang sering disalahartikan dalam lembar data pabrikan Eropa dan Amerika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan definisi RIT/TIT (masuk NGV 1), firing temperature (masuk rotor 1), dan EGT (keluar turbin).</p>
  <h4>Poin bahasan</h4>
  <p>Istilah suhu sangat menentukan kelas turbin (E-class, F-class, H/J-class). Secara umum: Turbine Inlet Temperature (TIT / T_04, sering dipakai standar ISO/Eropa) didefinisikan sebagai suhu gas teoritis tepat di depan NGV tingkat 1 (atau rata-rata total); Rotor Inlet Temperature / Firing Temperature (T_RIT, sering dipakai pabrikan AS) didefinisikan sebagai suhu gas tepat di depan sudu jalan tingkat 1 setelah tercampur udara pendingin NGV 1 (lazim 80–150 °C lebih rendah dari TIT); sedangkan Exhaust Gas Temperature (EGT) adalah suhu aktual yang terukur sensor di diffuser buang (450–650 °C) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TIT / T_04 (°C); Firing Temp / T_RIT (°C); Exhaust Gas Temperature EGT (°C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa definisi kontrak sebelum membandingkan angka suhu antar-merek mesin. Pengontrol mesin harian tidak dapat mengukur TIT 1.500 °C langsung secara tahan lama, melainkan mengestimasi TIT dari pengukuran EGT dikombinasikan dengan rasio tekanan kompresor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin kelas F memiliki suhu gas keluar combustor ~1.480 °C (TIT), tetapi setelah bercampur udara pendingin NGV 1 (~8% aliran), suhu masuk sudu jalan pertama (Firing Temp) turun ke ~1.360 °C, lalu berekspansi keluar menjadi EGT ~600 °C. Latihan: sebutkan mengapa EGT naik saat mesin kotor (fouling) meskipun beban dijaga tetap (efisiensi kompresor dan turbin turun sehingga rasio ekspansi berkurang dan energi tersisa di gas buang).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail algoritma model pengamat suhu di dalam kontroler OEM.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan terminologi suhu untuk seluruh Bab 8 hingga 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan secara langsung angka TIT (ISO) satu merek turbin gas dengan angka Firing Temp (rotor inlet) merek lain seolah-olah keduanya sama.</p>
  </details>
  <details>
  <summary><h3>E. Mekanisme Kegagalan Khas NGV: Oksidasi, Retak Termal, dan Creep Bowing</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi cacat operasional yang paling sering muncul pada NGV tingkat 1 saat overhaul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan retak lelah termal tepi depan, pelengkungan belakang (trailing edge bowing), dan erosi/oksidasi TBC.</p>
  <h4>Poin bahasan</h4>
  <p>Akibat siklus start–stop berulang (low-cycle thermal fatigue), tepi depan (leading edge) dan tepi belakang tipis NGV sering mengalami retak rambut tegak lurus tepi. Selain itu, gradien suhu dan beda tekanan dapat melengkungkan tepi belakang (bowing) yang mengubah luas tenggorokan aliran. Oksidasi lokal terjadi tepat di titik TBC terkelupas akibat benturan partikel keras atau hot corrosion [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang retak izin (mm); deformasi bukaan throat (%); persentase kehilangan luas TBC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasi kerusakan saat HGPI: (1) retak ringan dalam batas izin → dibiarkan hingga overhaul berikutnya; (2) retak sedang/TBC rontok lokal → perbaikan las &amp; recoat di bengkel khusus; (3) melampaui batas repairable → ganti segmen NGV baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pembukaan trailing edge NGV menyebabkan luas tenggorokan meningkat 2% di satu sektor saja, laju aliran gas lokal melenceng dan menimbulkan osilasi eksitasi pada sudu jalan baris 1 yang berputar melewatinya. Latihan: sebutkan penyebab tersering pemendekan umur NGV dari yang direncanakan (frekuensi trip/start-up mendadak yang mempercepat retak lelah termal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar repair welding khusus milik pabrik OEM.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung inspeksi jalur gas panas (HGPI) di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan turbin terlalu lama setelah alarm suhu EGT spread tinggi tanpa memeriksa kemungkinan penyumbatan lubang pendingin NGV.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Seksi Turbin Aksial: Geometri, Tingkat Ekspansi, Kerja Poros, dan Material Panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagian pengekstrak energi gas panas (umumnya 1 hingga 4 tingkat aksial), meliputi alasan jumlah tingkat turbin lebih sedikit daripada kompresor, pemilihan superalloy, dan metode pengikatan sudu.</p>
  <details>
  <summary><h3>A. Alasan Jumlah Tingkat Turbin Jauh Lebih Sedikit dari Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan gradien tekanan menguntungkan (favorable pressure gradient) pada ekspansi turbin dibanding kompresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio ekspansi per tingkat dan membandingkan jumlah tingkat turbin (2–4) terhadap kompresor (12–20).</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dari kompresor yang rawan separasi aliran akibat melawan tekanan naik, turbin gas mengekspansi gas searah penurunan tekanan (favorable pressure gradient) sehingga lapisan batas tetap menempel stabil walaupun aliran dibelokkan sangat tajam (&gt; 90–110°). Oleh sebab itu, satu tingkat turbin sanggup menangani rasio ekspansi 2,0–3,0:1 — jauh lebih besar dari PR 1,2:1 pada kompresor. Akibatnya turbin gas modern hanya memerlukan 2–4 tingkat untuk memutar 14–18 tingkat kompresor sekaligus memberi daya keluar bersih [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio ekspansi per tingkat ER_stage; jumlah tingkat turbin z_t (lazim 2–4); pembelokan aliran (turning angle, °).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi jumlah tingkat: z_t = ln(ER_total) / ln(ER_stage). Periksa pula beban kerja tingkat (loading coefficient ψ = Δh / u^2) agar tetap dalam batas efisiensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk turbin gas dengan rasio ekspansi total ER = 14,5, jika rata-rata rasio ekspansi tiap tingkat ER_stage = 2,44, maka jumlah tingkat yang dibutuhkan adalah z_t = ln(14,5) / ln(2,44) ≈ 2,674 / 0,892 ≈ 3,0 tingkat! Bandingkan dengan kompresornya yang membutuhkan ~15–16 tingkat. Latihan: hitung ER_stage rata-rata bila ER = 16 ditangani 4 tingkat turbin (16^0,25 = 2,00).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi aliran transonik 3D atau kerugian shock wave tepi belakang sudu.</p>
  <h4>Keterkaitan</h4>
  <p>Kontras langsung terhadap desain kompresor aksial pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jumlah tingkat turbin harus sama banyak dengan jumlah tingkat kompresor hanya karena keduanya terpasang di satu poros.</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi Anulus Divergen dan Persamaan Kerja Euler Turbin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pelebaran lintasan aliran dari tingkat 1 menuju tingkat akhir serta kalkulasi kerja spesifik tiap tingkat turbin gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja spesifik dan daya satu tingkat turbin gas menggunakan persamaan Euler.</p>
  <h4>Poin bahasan</h4>
  <p>Seiring penurunan tekanan gas dari 1.500 kPa ke ~105 kPa, volume spesifiknya melonjak lebih dari 6–10 kali lipat sehingga tinggi sudu turbin melebar tajam dari tingkat 1 hingga tingkat akhir (flare angle). Kerja spesifik tingkat dihitung dari persamaan Euler: w_s = u × (c_θ1 - c_θ2) / 1.000 (kJ/kg) dengan kecepatan absolut keluar tingkat akhir diarahkan sedekat mungkin ke arah aksial (c_θ2 ≈ 0) guna meminimalkan rugi pusaran di exhaust diffuser [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan keliling rata-rata u (m/s, lazim 350–500 m/s); komponen tangensial c_θ1, c_θ2 (m/s); kerja spesifik w_s (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan w_s = u × (c_θ1 - c_θ2) / 1.000. Perhatikan bahwa untuk laju aliran massa m_dot, daya tingkat adalah P_stage = m_dot × w_s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tingkat turbin gas bekerja dengan u = 420 m/s, c_θ1 = 680 m/s, dan c_θ2 = -120 m/s. Kerja spesifiknya adalah w_s = 420 × (680 - (-120)) / 1.000 = 336,0 kJ/kg. Untuk laju aliran 120 kg/s, satu tingkat tunggal ini menghasilkan daya 40,32 MW! Latihan: hitung w_s jika c_θ2 = 0 (aliran keluar aksial murni; jawaban: 285,6 kJ/kg).</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat gas panas (c_p ≈ 1,148 kJ/kg·K, γ ≈ 1,33) berbeda dari udara dingin (c_p ≈ 1,005 kJ/kg·K, γ ≈ 1,40).</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan teori dasar persamaan Euler pada Bab 4 Buku 74 namun pada suhu jauh lebih tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai c_p udara dingin 1,005 kJ/kg·K untuk menghitung penurunan suhu gas panas turbin di atas 1.000 °C.</p>
  </details>
  <details>
  <summary><h3>C. Struktur Cakram Turbin, Tie-Bolt, dan Pendinginan Ruang Roda</h3></summary>
  <p><strong>Catatan:</strong> Membahas sambungan mekanis antar-cakram turbin serta perlindungan suhu pada rim cakram agar kekuatannya tidak runtuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi alur fir-tree, tie-bolt/curvic coupling, dan udara purge rongga cakram.</p>
  <h4>Poin bahasan</h4>
  <p>Seksi turbin umumnya terdiri atas beberapa cakram tempa baja paduan nikel/krom tinggi (seperti Inconel 718 atau Waspaloy) yang dirapatkan secara aksial menggunakan tie-bolt pusat besar atau rangkaian baut keliling serta curvic coupling (gigi saling mengunci presisi) untuk mentransmisikan torsi tanpa selip. Rongga di antara cakram (wheelspace) terus dibilas oleh udara pendingin agar suhu logam rim tetap di bawah batas creep [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu ruang roda (wheelspace temperature, °C, umumnya dijaga ≤ 450–550 °C); jumlah gigi curvic coupling; gaya klem tie-bolt.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau termokopel ganda di setiap rongga wheelspace (depan dan belakang tiap cakram). Kenaikan mendadak suhu wheelspace merupakan indikasi kebocoran seal atau ingesti gas panas (hot gas ingestion).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suhu gas utama di belakang NGV adalah 1.150 °C tetapi termokopel wheelspace menunjukkan 420 °C, berarti aliran udara purge berhasil mencegah ingesti gas panas. Bila suhu tersebut melonjak tiba-tiba ke 580 °C, segel rim (rim seal) kemungkinan besar aus atau patah. Latihan: sebutkan mengapa curvic coupling sangat digemari pada rotor turbin gas aero-derivative (mampu menjaga konsentrisitas presisi sekaligus mentransmisikan torsi tinggi meski mengalami muai termal radial).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang distribusi tegangan kontak di dalam gigi curvic coupling secara FEA.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan sistem udara sekunder (Bab 16) dan pemantauan suhu saat operasi (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tren kenaikan perlahan suhu wheelspace selama berbulan-bulan karena belum melewati ambang trip.</p>
  </details>
  <details>
  <summary><h3>D. Evolusi Metalurgi Superalloy: Equiaxed, DS, hingga Single Crystal</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan alasan sudu turbin tingkat 1 membutuhkan struktur kristal khusus guna menahan rangkak (creep) pada suhu ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan ketahanan creep dan batas suhu antara pengecoran equiaxed, directionally solidified (DS), dan single crystal (SX).</p>
  <h4>Poin bahasan</h4>
  <p>Pada suhu di atas 850 °C di bawah gaya sentrifugal ratusan kilonewton, batas butir (grain boundaries) melintang pada logam biasa menjadi jalur utama deformasi rangkak dan retak. Evolusi superalloy berbasis nikel mengatasi ini dalam tiga tahap: (1) equiaxed (butir acak, batas suhu logam ~850–900 °C), (2) Directionally Solidified / DS (butir memanjang sejajar sumbu sudu, meniadakan batas butir melintang, tambahan ketahanan ~30–50 °C), dan (3) Single Crystal / SX (tanpa batas butir sama sekali, tambahan lagi ~30–50 °C dan bebas unsur penguat batas butir yang menurunkan titik leleh) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi penguat fase γ' (gamma prime, Ni_3Al/Ti, ~55–70%); batas suhu logam kontinu T_metal (°C); parameter creep Larson-Miller.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih kelas pengecoran berdasarkan suhu logam efektif dan umur desain: baris terakhir yang lebih dingin umumnya cukup equiaxed/DS, sedangkan baris tingkat 1 F/H-class memakai DS atau SX.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu peningkatan kelas dari equiaxed ke SX ditambah lapisan TBC modern memungkinkan pabrikan menaikkan Firing Temperature lebih dari 100–150 °C tanpa mengurangi umur creep 25.000–50.000 jam operasi setara (EOH). Latihan: sebutkan mengapa satu sudu SX jauh lebih mahal daripada sudu equiaxed (proses pembekuan lambat terkontrol di dalam tungku vakum untuk menumbuhkan satu kristal tunggal utuh).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram fasa metalurgi biner Ni-Al secara akademis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung bagi sistem pendinginan sudu (Bab 9) dan pelapisan TBC (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan perbaikan las konvensional pada sudu Single Crystal yang justru membentuk batas butir baru dan merusak sifat SX-nya.</p>
  </details>
  <details>
  <summary><h3>E. Pengikatan Akar Sudu (Fir-Tree), Shroud, dan Kontrol Celah Ujung</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketahanan mekanis akar fir-tree pada suhu panas dan cara mencegah kebocoran ujung sudu turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sudu turbin unshrouded (ujung terbuka) pada tingkat 1 panas dari shrouded blade pada tingkat belakang.</p>
  <h4>Poin bahasan</h4>
  <p>Sudu turbin gas hampir selalu diikat dengan akar fir-tree bertingkat banyak yang memiliki sedikit kelonggaran (cold clearance) saat diam agar mudah memuai tanpa mengunci atau meretakkan cakram saat panas. Pada tingkat 1 yang sangat panas, banyak pabrikan memilih sudu unshrouded (tanpa penutup ujung berat) agar gaya sentrifugal lebih kecil dan cukup diberi alur pendingin ujung (squealer tip) yang berjalan di atas ring segmen abradable. Pada tingkat 2–4 yang lebih dingin, interlocked tip shroud sering dipakai untuk menekan kebocoran dan meredam vibrasi [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Celah ujung radial panas (hot tip clearance, mm); jenis akar fir-tree; jumlah gigi kontak (umumnya 3–5 lobe).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa perubahan ukuran casing akibat suhu saat start-up (kasus pinch point ketika rotor panas lebih cepat atau lambat daripada casing) tidak membuat ujung sudu menggesek keras ring shroud luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat turbin dimatikan lalu dinyalakan ulang cepat (hot restart), casing luar yang lebih tebal mungkin masih dingin atau baru menyusut sehingga celah radial menyempit sesaat. Jika tidak ada sistem pendinginan casing terkendali (active clearance control), terjadi tip rub yang memperbesar celah permanen. Latihan: sebutkan fungsi squealer tip pada ujung sudu tingkat 1 (melindungi tepi atas airfoil dan meminimalkan luas kontak jika terjadi rub sesaat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail pemodelan kontak plastis pada alur fir-tree.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan pengawasan vibrasi dan clearance di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap celah ujung yang diukur saat mesin dingin di bengkel sama besarnya dengan celah aktual saat turbin beroperasi penuh.</p>
  </details>
  <details>
  <summary><h3>F. Turbin Daya Bebas (Free Power Turbine) dan Seksi Ekspansi Terpisah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara awal perbedaan mekanis antara tingkat turbin penggerak kompresor (gas generator turbine) dan tingkat penggerak beban luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri pembagian rasio ekspansi antara HP turbine (memutar kompresor) dan power turbine (memutar beban).</p>
  <h4>Poin bahasan</h4>
  <p>Pada konfigurasi dua poros (two-shaft), seksi gas generator turbine (biasanya 1–2 tingkat awal) hanya mengekstrak cukup energi agar dayanya tepat sama dengan daya yang dibutuhkan kompresor. Sisa gas bertekanan menengah dialirkan ke free power turbine (1–3 tingkat hilir) yang tidak terhubung mekanis dengan poros kompresor untuk menggerakkan generator atau kompresor pipa [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_HPT = P_comp / η_m; daya bersih output P_FPT (MW); tekanan antara p_inter (kPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung penurunan entalpi yang wajib diambil oleh HP turbine dari kesetimbangan daya kompresor, kemudian hitung sisa rasio ekspansi yang tersedia bagi power turbine.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kompresor membutuhkan 30 MW dan efisiensi mekanis 0,98, maka HP turbine wajib menyerap 30 / 0,98 ≈ 30,6 MW dari gas panas; sisa energi gas dialirkan ke free power turbine untuk menghasilkan 22 MW daya poros keluar. Latihan: sebutkan keuntungan operasional utama pemisahan ini saat menggerakkan kompresor gas alam (kecepatan power turbine bebas menyesuaikan beban sementara gas generator tetap beroperasi efisien).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan rinci single-shaft vs two-shaft dibahas utuh pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri seksi turbin (Bab 8) langsung ke tata letak poros (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kedua poros pada mesin two-shaft terhubung melalui gearbox internal tersembunyi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sistem Pendinginan Sudu (Internal Convective, Impingement, dan Film Cooling)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik pendinginan aktif yang memungkinkan sudu dan NGV turbin gas bertahan hidup terus-menerus di dalam gas yang suhunya jauh melampaui titik leleh logam.</p>
  <details>
  <summary><h3>A. Neraca Panas Sudu dan Definisi Efektivitas Pendinginan (η_cool)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep dasar efektivitas pendinginan untuk menghubungkan suhu gas panas, suhu udara pendingin, dan suhu logam sudu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efektivitas pendinginan yang dibutuhkan ketika Turbine Inlet Temperature dinaikkan.</p>
  <h4>Poin bahasan</h4>
  <p>Tanpa pendinginan aktif, sudu turbin akan cepat meleleh atau gagal creep saat TIT melampaui ~900–950 °C. Udara bertekanan yang diambil dari kompresor (T_c ≈ 400–500 °C) dialirkan ke dalam saluran berongga di dalam sudu. Efektivitas pendinginan didefinisikan sebagai η_cool = (T_gas - T_metal) / (T_gas - T_c). Untuk turbin kelas F/H dengan T_gas ≈ 1.450–1.600 °C dan batas logam T_metal ≈ 880–930 °C, efektivitas harus mencapai 0,55–0,70 [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu gas panas efektif T_gas (°C); suhu udara pendingin masuk T_c (°C); suhu permukaan logam rata-rata T_metal (°C); efektivitas pendinginan η_cool.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: η_cool = (T_gas - T_metal) / (T_gas - T_c). Jika η_cool naik, kita dapat menaikkan T_gas untuk menambah daya/efisiensi atau menurunkan T_metal untuk memperpanjang umur creep sudu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu sudu menerima gas panas T_gas = 1.450 °C, didinginkan udara kompresor T_c = 450 °C, dengan target suhu logam maksimum T_metal = 900 °C. Efektivitas pendinginan yang wajib dicapai adalah η_cool = (1.450 - 900) / (1.450 - 450) = 550 / 1.000 = 0,55 (55%). Latihan: hitung T_metal baru jika η_cool ditingkatkan menjadi 0,65 (1.450 - 0,65×1.000 = 800 °C).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan perpindahan panas konduksi-konveksi satu dimensi lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi target kuantitatif bagi teknik pendinginan internal dan film pada Subbab 9.B–9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap udara pendingin 450 °C terlalu panas untuk mendinginkan turbin; perbedaan suhu 1.000 °C terhadap gas 1.450 °C justru memberikan kapasitas serap panas yang besar.</p>
  </details>
  <details>
  <summary><h3>B. Pendinginan Konveksi Internal (Serpentine Passages &amp; Turbulator)</h3></summary>
  <p><strong>Catatan:</strong> Membahas saluran berliku di dalam airfoil sudu yang dilengkapi rusuk pengganggu aliran (rib turbulators) untuk mendongkrak perpindahan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi alur serpentine dan rusuk miring (ribs/pins) di dalam sudu jalan berputar.</p>
  <h4>Poin bahasan</h4>
  <p>Metode pendinginan dasar mengalirkan udara melalui saluran berkelok-kelok (multi-pass serpentine) di dalam tubuh sudu dari akar menuju ujung. Untuk meningkatkan koefisien perpindahan panas konveksi tanpa memakai terlalu banyak udara, dinding dalam saluran diberi rusuk miring kecil (rib turbulators/trip strips) di tengah airfoil dan deretan tiang kecil (pin fins) di tepi belakang yang tipis agar lapisan batas terpecah dan turbulensi meningkat [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Nusselt relatif (Nu / Nu_0); rasio panjang-jarak rusuk; jatuh tekan aliran dalam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih kombinasi: (1) rusuk miring pada saluran tengah yang tebal, (2) pin fins padat di dekat trailing edge yang tipis tempat aliran keluar dibuang ke gas utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan rib turbulator bersudut 45° di dalam saluran serpentine mampu mendongkrak koefisien perpindahan panas konveksi sekitar 2,0–2,8 kali lipat dibandingkan dinding saluran polos, meski dengan tambahan jatuh tekan yang masih terjangkau. Latihan: sebutkan mengapa pin fins lebih disukai di tepi belakang sudu (menambah luas permukaan perpindahan panas sekaligus memperkuat struktur tepi tipis yang rawan melengkung).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup korelasi perpindahan panas efek rotasi Coriolis di dalam saluran.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tahap pertama sebelum penambahan impingement dan film cooling.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan saluran internal tersumbat debu halus/kerak yang memutus aliran konveksi sehingga suhu logam melonjak dalam hitungan detik.</p>
  </details>
  <details>
  <summary><h3>C. Pendinginan Tumbuk (Impingement Cooling) di Tepi Depan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan semprotan jet udara berkecepatan tinggi langsung ke dinding dalam leading edge yang menerima beban panas tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keunggulan impingement cooling pada NGV terhadap keterbatasannya pada sudu jalan berputar.</p>
  <h4>Poin bahasan</h4>
  <p>Tepi depan (leading edge) airfoil merupakan titik stagnasi gas panas sehingga menerima fluks kalor tertinggi. Di dalam NGV (diam), sebuah tabung pelat berlubang (impingement insert/baffle) dipasang di bagian dalam airfoil untuk menyemprotkan jet udara pendingin secara tegak lurus menumbuk dinding dalam leading edge. Efek tumbukan ini menghasilkan perpindahan panas sangat lokal dan ekstrem tinggi. Metode ini sangat lazim pada NGV, tetapi lebih jarang dipakai di sudu jalan berputar karena insert tipis rawan gagal akibat gaya sentrifugal [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio jarak nozzle-ke-dinding terhadap diameter lubang (z/d, lazim 2–5); bilangan Reynolds jet.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan rasio z/d tepat agar jet tidak kehilangan momentum sebelum menumbuk dinding dan beri lubang keluar agar udara bekas tumbukan tidak menahan jet berikutnya (cross-flow degradation).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Impingement insert pada NGV tingkat 1 menyemprotkan puluhan jet berdiameter 0,6–1,0 mm langsung ke dinding dalam tepi depan untuk menjaga gradien suhu tepi depan tetap aman dari retak termal. Latihan: sebutkan satu alasan mengapa impingement lebih mudah diterapkan pada NGV daripada sudu jalan (NGV diam sehingga tidak mengalami beban sentrifugal yang dapat merusak insert berlubang).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan korelasi empiris Florschuetz untuk array jet.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pendinginan internal serpentine pada Subbab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap impingement hanya bekerja pada bagian tengah airfoil padahal manfaat terbesarnya ada pada leading edge dan platform.</p>
  </details>
  <details>
  <summary><h3>D. Pendinginan Film (Film Cooling) dan Geometri Lubang Berbentuk</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara penyuntikan udara pendingin keluar melewati lubang-lubang mikro permukaan untuk membentuk selimut pelindung tipis di atas logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan lubang silinder biasa dari lubang berbentuk (shaped/fan-shaped holes) dalam mempertahankan selaput udara dingin.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika udara pendingin internal sudah cukup panas, ia dikeluarkan melalui deretan lubang miring halus (laser-drilled / EDM) di permukaan depan dan sisi tekan/isap airfoil agar menyebar membentuk lapisan film udara pelindung tipis (film cooling) di antara gas panas dan logam. Lubang silinder biasa pada kecepatan jet tinggi rentan terangkat (lift-off) ke arus gas utama. Desain modern memakai lubang berbentuk kipas (fan-shaped / diffused holes) yang memperlambat dan melebarkan udara keluar agar tetap menempel melindungi dinding lebih jauh ke belakang [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio hembusan (blowing ratio M = ρ_c v_c / ρ_g v_g, lazim 0,5–1,5); efektivitas film adiabatik η_film; sudut miring lubang (20–35°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi rasio hembusan M: nilai terlalu kecil membuat gas panas langsung menyapu permukaan; nilai terlalu besar membuat jet menembus keluar (lift-off). Geometri fan-shaped memperlebar rentang aman M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada permukaan leading edge NGV, beberapa baris lubang miring disusun rapat (showerhead cooling) agar menyelimuti titik stagnasi tempat tekanan gas paling tinggi. Latihan: sebutkan kerugian termodinamika utama apabila porsi udara film cooling dinaikkan terus-menerus (udara tidak ikut dipanaskan optimal di ruang bakar dan pencampuran di kanal menurunkan efisiensi aerodinamika turbin).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan numerik pusaran ginjal (kidney vortices) di belakang jet.</p>
  <h4>Keterkaitan</h4>
  <p>Bekerja sinergis dengan lapisan keramik TBC yang dibahas pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semakin besar tekanan dan kecepatan semprotan lubang film cooling selalu semakin dingin dindingnya; jet terlalu kuat justru mengalami lift-off.</p>
  </details>
  <details>
  <summary><h3>E. Pendinginan Uap Tertutup (Closed-Loop Steam Cooling) pada Kelas H/J</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep mutakhir di pembangkit gabungan di mana uap digunakan sebagai pendingin tertutup tanpa dibuang ke aliran gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keunggulan termodinamika pendinginan uap tertutup dibanding udara terbuka pada turbin gas efisiensi puncak.</p>
  <h4>Poin bahasan</h4>
  <p>Pada turbin gas kelas H tertentu di siklus gabungan, udara pendingin terbuka digantikan oleh uap jenuh/superheat yang mengalir dalam sirkuit tertutup di dalam NGV dan sudu jalan lalu dikembalikan ke turbin uap. Karena tidak ada udara dingin yang mencampuri dan menurunkan suhu gas panas utama, selisih antara suhu ruang bakar dan Firing Temperature menyempit tajam sehingga efisiensi pembangkit melonjak (menembus &gt; 60% combined cycle), meski menuntut kontrol start-up dan perapatan sangat rumit [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas panas spesifik uap (~2,0 kJ/kg·K dibanding udara ~1,0 kJ/kg·K); rugi pencampuran (nol pada closed-loop).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi trade-off sistem: bandingkan kenaikan efisiensi bersih terhadap kompleksitas pipa uap putar, waktu start-up yang lebih lambat, dan ketergantungan pada ketersediaan uap bantu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena kapasitas kalor spesifik uap hampir dua kali lipat udara pada suhu kerja serupa, laju massa pendingin yang dibutuhkan lebih kecil untuk menyerap fluks panas yang sama. Latihan: sebutkan mengapa pendinginan uap tertutup hampir tidak pernah dipakai pada unit simple-cycle gas turbine (tidak ada boiler pemulih panas/HRSG yang memasok uap).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operasi siklus gabungan PLTGU lengkap (milik Buku 26).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok teknik pendinginan sebelum masuk ke lapisan pelindung permukaan di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pendinginan uap tertutup dapat diterapkan tanpa sistem pemurni air boiler kelas ultra-tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Lapisan Penghalang Termal (TBC) dan Pelapisan Tahan Oksidasi/Korosi Panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan sistem pelapisan permukaan pelindung pada komponen jalur gas panas: bond coat tahan oksidasi/korosi dan lapisan keramik penghalang termal (TBC) untuk menurunkan suhu logam dasar.</p>
  <details>
  <summary><h3>A. Arsitektur Sistem Thermal Barrier Coating (TBC) Empat Lapis</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan struktur mikroskopis TBC yang mengisolasi superalloy nikel dari fluks panas ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan fungsi masing-masing lapisan: substrat superalloy, bond coat, TGO, dan keramik top coat (YSZ).</p>
  <h4>Poin bahasan</h4>
  <p>Sistem TBC modern terdiri dari empat lapisan utama: (1) substrat superalloy nikel (memikul beban mekanis/creep), (2) metallic bond coat (MCrAlY atau aluminida difusi untuk ketahanan oksidasi dan jembatan adhesi), (3) Thermally Grown Oxide (TGO, lapisan tipis Al2O3 yang tumbuh alami selama operasi panas), dan (4) keramik top coat (lazim Yttria-Stabilized Zirconia / YSZ ~7–8% wt Y2O3, berpori rendah konduktivitas termal ~1–2 W/m·K) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan bond coat (100–250 μm); ketebalan top coat YSZ (200–500 μm pada turbin gas industrial); konduktivitas termal k_TBC (W/m·K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung penurunan suhu melintasi lapisan keramik dengan hukum Fourier 1D: ΔT_TBC = q'' × (t_TBC / k_TBC).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika fluks panas ke permukaan sudu mencapai q'' = 500 kW/m^2, ketebalan TBC t_TBC = 300 μm (0,0003 m), dan konduktivitas termalnya k_TBC = 1,2 W/(m·K), maka beda suhu melintasi lapisan keramik tipis tersebut adalah ΔT_TBC = 500.000 × (0,0003 / 1,2) = 125 °C! Latihan: hitung ΔT_TBC jika tebal lapisan 400 μm pada fluks sama (≈ 166,7 °C).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan mekanika fraktur antarmuka lapisan oksida TGO.</p>
  <h4>Keterkaitan</h4>
  <p>Bekerja berpasangan dengan sistem pendinginan udara internal di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lapisan keramik TBC mampu menahan panas sendirian tanpa pendinginan udara di bagian dalam sudu; tanpa pendinginan, logam dan keramik tetap mencapai suhu gas penuh.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Teknik Pelapisan: APS vs EB-PVD</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua metode aplikasi industri utama TBC terhadap ketahanan guncangan termal dan kekasaran permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara Air Plasma Spray (APS) dan Electron Beam Physical Vapor Deposition (EB-PVD) sesuai kelas mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Air Plasma Spray (APS) menyemprotkan serbuk keramik leleh membentuk struktur lamellar berlapis horizontal yang murah, berkonduktivitas termal sangat rendah, dan ideal untuk komponen besar heavy-duty industrial (transition piece, liner, NGV besar). EB-PVD menguapkan keramik di ruang vakum membentuk struktur kolom vertikal (columnar) yang jauh lebih halus secara aerodinamis dan sangat tahan terhadap guncangan termal start–stop pada sudu jalan berputar aero-derivative [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekasaran permukaan Ra (μm); ketahanan siklus termal (thermal shock life); konduktivitas termal efektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih metode aplikasi berdasarkan trade-off biaya vs umur siklus: gunakan APS untuk ketebalan tinggi berbiaya efisien di komponen stasioner/industrial; gunakan EB-PVD pada sudu jalan berkecepatan dan berfrekuensi siklus tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Struktur kolom EB-PVD memiliki celah mikro vertikal antar-kolom yang sanggup mengembang dan menyusut bebas saat suhu berubah drastis selama start–stop, sehingga tahan mengelupas jauh lebih baik daripada APS. Latihan: sebutkan mengapa kekasaran permukaan APS yang lebih tinggi dapat menurunkan efisiensi aerodinamis bila tidak dipoles pada sudu jalan tingkat 1 (menaikkan rugi gesekan lapisan batas).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas parameter arus plasma atau vakum ruang EB-PVD secara detail bengkel.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemilihan pemeliharaan recoat pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan pelapisan APS terlalu tebal (&gt; 600 μm) pada tepi depan sudu jalan berputar cepat yang memperbesar risiko spallation akibat tegangan sentrifugal.</p>
  </details>
  <details>
  <summary><h3>C. Pelapisan Tahan Oksidasi dan Korosi Panas (Hot Corrosion Tipe I &amp; II)</h3></summary>
  <p><strong>Catatan:</strong> Membahas perbedaan degradasi kimia oleh garam laut/belerang serta fungsi bond coat MCrAlY.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan hot corrosion suhu tinggi (Tipe I) dari suhu rendah (Tipe II) serta memilih unsur pelindung Cr/Al.</p>
  <h4>Poin bahasan</h4>
  <p>Gas buang panas mengandung oksigen sisa, uap air, dan sering pengotor garam (Na/K) atau belerang (S) dari udara pesisir atau bahan bakar cair. Hot corrosion Tipe I (820–950 °C) menyerang akibat endapan lelehan Na2SO4 yang melarutkan lapisan oksida pelindung; Tipe II (650–750 °C) membentuk sumuran korosi cepat di zona lebih dingin. Pelapisan MCrAlY (M = Ni/Co) membentuk oksida Al2O3 padat tahan oksidasi tinggi sekaligus Cr2O3 tahan korosi panas [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang suhu Tipe I (820–950 °C) vs Tipe II (650–750 °C); komposisi dasar MCrAlY (NiCoCrAlY).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan pelapisan dengan kualitas lingkungan: mesin pesisir/bahan bakar cair berisiko sulfur memprioritaskan kadar kromium lebih tinggi (tahan korosi panas Tipe II), sedangkan mesin gas bersih bersuhu tinggi memprioritaskan kadar aluminium (pembentuk TGO Al2O3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin gas lepas pantai yang memakai bahan bakar cair berkadar sulfur 0,2% mengalami pengikisan cepat pada platform NGV bersuhu 720 °C akibat Tipe II hot corrosion bila hanya memakai pelapis aluminida murni tanpa kandungan Cr tinggi. Latihan: sebutkan tindakan pencegahan hulu terbaik selain coating (filtrasi garam coalescer pada inlet dan pembatasan sulfur/natrium bahan bakar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian kimia laboratorium kadar natrium dalam bahan bakar cair.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan sistem filtrasi udara pantai di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lapisan TBC keramik kebal terhadap deposit garam cair; garam cair dapat merembes lewat pori-pori TBC dan merusak bond coat di bawahnya.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme Pengelupasan TBC (Spallation) dan Efek Penebalan TGO</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyebab utama kegagalan dini lapisan TBC selama operasi siklik dan bahaya debu silikat (CMAS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa penebalan TGO di atas batas kritis memicu lepasnya keramik top coat.</p>
  <h4>Poin bahasan</h4>
  <p>Seiring jam operasi panas, lapisan oksida TGO (Al2O3) terus menebal di antara bond coat dan top coat. Ketika ketebalannya melampaui ~5–10 μm, tegangan sisa tekan saat pendinginan memicu retak horizontal yang melepaskan kepingan keramik (spallation). Pada lingkungan gurun berdebu, partikel silikat halus (Calcium-Magnesium-Alumino-Silicate, CMAS) yang meleleh di atas 1.200 °C dapat meresap ke pori TBC dan mengeraskannya hingga pecah saat dingin [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan kritis TGO (μm); suhu leleh CMAS (~1.200–1.250 °C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Inspeksi visual borescope memantau persentase luas permukaan airfoil yang mengalami TBC spallation. Area terkelupas di zona panas tinggi memperpendek umur substrat secara eksponensial sehingga menuntut jadwal perbaikan lebih cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hilangnya TBC seluas beberapa milimeter persegi di tepi depan sudu jalan tingkat 1 menaikkan suhu logam dasar lokal sekitar 100–130 °C, yang menurut aturan creep kasar dapat memangkas umur sisa area tersebut hingga separuh lebih cepat. Latihan: sebutkan gejala operasional apabila terjadi serangan CMAS pada turbin di area gurun (penyumbatan sebagian lubang film cooling dan pengelupasan keramik kaca).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik kimia pelapisan anti-CMAS generasi terbaru secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung penetapan kriteria batas perbaikan saat inspeksi HGPI pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap TBC yang mulai mengelupas hanya masalah estetika permukaan tanpa menghitung lonjakan suhu logam substrat di bawahnya.</p>
  </details>
  <details>
  <summary><h3>E. Pelapisan Pengendalian Celah (Abradable Coating) dan Rejuvenasi</h3></summary>
  <p><strong>Catatan:</strong> Membahas fungsi pelapisan khusus pada ring shroud luar yang aman tergores ujung sudu serta konsep strip-and-recoat saat overhaul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan peran abradable coating dalam mempertahankan celah ujung sudu tetap rapat.</p>
  <h4>Poin bahasan</h4>
  <p>Pada dinding dalam casing di seberang ujung sudu kompresor dan turbin, sering diaplikasikan lapisan berpori lunak (abradable coating). Jika terjadi pemuaian sesaat sehingga ujung sudu menyentuh dinding, sudu memotong alur halus di lapisan tersebut tanpa memicu kerusakan panas atau patahnya ujung sudu, sehingga celah operasi tetap serapat mungkin. Saat overhaul besar, komponen jalur gas panas dapat melalui proses chemical stripping, pemeriksaan logam, dan pelapisan ulang (recoat) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Celah radial terpotong; ketahanan erosi abradable; jumlah siklus stripping-recoat izin (lazim 2–3×).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi ketebalan sisa abradable dan permukaan bekas gesekan saat pembongkaran casing untuk memastikan keselarasan termal rotor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan ring abradable yang mampu mempertahankan celah ujung turbin 0,5 mm lebih rapat dibandingkan ring kaku konservatif dapat menaikkan efisiensi seksi turbin sekitar 0,5–1,0 poin persen. Latihan: sebutkan mengapa ujung sudu kadang dilapisi partikel abrasif keras (cubic boron nitride) saat berpasangan dengan shroud abradable (agar sudu memotong abradable dengan bersih tanpa ujung sudu sendiri tergerus).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas formulasi kimia larutan stripping asam di bengkel coating.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan integritas celah ujung Bab 8 dengan efisiensi komponen Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap komponen yang TBC-nya rontok selalu wajib dibuang ganti baru padahal selama substrat belum retak/creep berlebih sering dapat di-recoat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Konfigurasi Heavy-Duty Industrial versus Aero-Derivative Gas Turbine</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara menyeluruh kedua keluarga besar mesin turbin gas di pasar global berdasarkan konstruksi, bobot, rasio tekanan, kecepatan start-up, dan strategi pemeliharaan.</p>
  <details>
  <summary><h3>A. Filosofi Desain Heavy-Duty Industrial (Frame) Gas Turbine</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan karakteristik mesin darat bertubuh berat yang dirancang khusus untuk keandalan operasi beban dasar jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi ciri konstruksi heavy-duty frame (bantalan jurnal, casing tebal horizontal split, dan kemudahan inspeksi lapangan).</p>
  <h4>Poin bahasan</h4>
  <p>Turbin gas heavy-duty industrial (sering disebut frame machine) dirancang sejak awal untuk pemasangan darat tanpa kendala bobot. Cirinya mencakup casing besi cor/baja tebal berbelahan horizontal (mudah dibuka di tempat), bantalan jurnal hidrodinamik (journal bearing) berumur panjang, rotor berat solid, rasio tekanan moderat hingga tinggi (PR 12–24), serta interval pemeliharaan panjang (25.000–50.000 jam). Unit ini mendominasi pembangkit listrik beban dasar dan siklus gabungan [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang rasio tekanan PR (12–24); efisiensi simple-cycle (32–42%); daya unit (10–500+ MW); umur bantalan jurnal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kecocokan heavy-duty: utamakan ketika operasi berlangsung &gt; 6.000–8.000 jam/tahun dengan tuntutan perbaikan di lokasi dan fleksibilitas bahan bakar lebih luas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin gas industrial 150 MW membutuhkan fondasi beton masif serta crane kapasitas tinggi di turbin hall karena berat total casing dan rotor mencapai ratusan ton, namun mudah diinspeksi langsung di tempat tanpa harus mengirim seluruh mesin ke bengkel pabrikan. Latihan: sebutkan dua alasan mengapa bantalan jurnal hidrodinamik cocok untuk frame machine (kapasitas beban sangat tinggi dan umur pakai hampir tanpa batas selama oli bersih).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan merek dagang spesifik secara komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur komparasi terhadap keluarga aero-derivative pada Subbab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung waktu start-up turbin industrial secepat mesin pesawat terbang tanpa memperhitungkan massa termal casing tebalnya.</p>
  </details>
  <details>
  <summary><h3>B. Filosofi Desain Aero-Derivative Gas Turbine</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan turbin gas darat/lepas pantai yang diturunkan langsung dari mesin jet pesawat terbang dengan modifikasi beban industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan ciri konstruksi aero-derivative (ringan, modular, bantalan gelinding, PR tinggi, dan start cepat).</p>
  <h4>Poin bahasan</h4>
  <p>Turbin gas aero-derivative berasal dari core engine pesawat jet (kompresor, combustor annular, HPT) yang disesuaikan untuk bahan bakar gas/cair darat dan dipasangkan dengan free power turbine. Karena didesain untuk terbang, bobotnya jauh lebih ringan (1/5 hingga 1/10 bobot frame), memakai casing tipis tak terbelah horizontal (ring modular), bantalan gelinding (rolling-element bearing) dengan oli sintetis khusus, rasio tekanan sangat tinggi (PR 20–40+), dan efisiensi simple-cycle unggul (38–44%) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang rasio tekanan PR (20–40+); efisiensi simple-cycle (38–44%); daya unit tipikal (1–100 MW); waktu start-up penuh (~5–10 menit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kecocokan aero-derivative: utamakan untuk anjungan lepas pantai (keterbatasan ruang/bobot), pembangkit beban puncak (peaking) dengan start–stop cepat, atau fasilitas yang memprioritaskan efisiensi simple-cycle tertinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di anjungan minyak lepas pantai yang ruang deknya sangat mahal, sebuah paket aero-derivative 30 MW dapat dilepas modul gas generator-nya dan diganti unit cadangan (lease engine swap) hanya dalam 24–48 jam sehingga waktu henti produksi sangat minimal. Latihan: sebutkan kelemahan utama aero-derivative terkait kualitas bahan bakar (celah sempit dan suhu/tekanan sangat tinggi membuatnya sangat sensitif terhadap kontaminan bahan bakar maupun garam udara).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mesin jet pesawat untuk propulsi udara (thrust turbofan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pilihan arsitektur mesin dengan strategi pemeliharaan modular di Subbab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka casing aero-derivative di ruang terbuka berdebu seperti membuka frame machine; penggantian dan perbaikan besar dilakukan di depot khusus.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Start-Up, Fleksibilitas Beban, dan Efek Suhu Ambien</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan respons transien kedua tipe terhadap kebutuhan jaringan listrik modern yang fluktuatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kecepatan ramp-up dari start dingin hingga beban penuh dan fleksibilitas cycling.</p>
  <h4>Poin bahasan</h4>
  <p>Karena massa logam lebih tipis dan seragam, aero-derivative sanggup mencapai beban penuh dalam 5–10 menit tanpa masalah tegangan termal berat (ideal untuk mengimbangi fluktuasi energi surya/angin). Frame machine tradisional membutuhkan 15–30 menit (fast-start modern bisa 10–15 menit) karena flensa tebalnya memanas lebih lambat. Sebaliknya, pada suhu panas ekstrem atau beban parsial tinggi, efisiensi keduanya perlu dikoreksi sesuai kurva kompresor masing-masing [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu start ke beban penuh t_start (menit); laju ramp beban (MW/menit); penalti start–stop (equivalent operating hours, EOH).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kebutuhan respons frekuensi jaringan dan jumlah start–stop tahunan. Jika siklus &gt; 200–300 start/tahun, aero-derivative atau fast-start industrial modern lebih hemat biaya fatigue.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam sistem kelistrikan dengan penetrasi PLTS besar, saat awan menutup mendadak, unit aero-derivative 50 MW dapat dinaikkan dari posisi mati ke beban penuh dalam ~8 menit dibandingkan frame tua ~25 menit. Latihan: sebutkan dampak termal dari start–stop yang terlalu sering pada mesin casing tebal (retak lelah siklus rendah pada baut flensa, casing, dan NGV).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan simulasi stabilitas grid kelistrikan nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan prosedur start-up pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih unit berdasarkan harga beli per kW termurah saja tanpa memperhitungkan biaya penalti start–stop tahunan.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Pemeliharaan: In-Situ Overhaul vs Engine Swap Modular</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pendekatan perawatan lapangan heavy-duty terhadap strategi tukar-modul aero-derivative.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan implikasi waktu henti (downtime) dan fasilitas bengkel pada kedua strategi pemeliharaan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada heavy-duty frame, teknisi membuka belahan casing horizontal di lokasi untuk mengganti atau memperbaiki komponen jalur gas panas (combustion inspection, hot gas path inspection, major overhaul). Waktu henti berlangsung 1–4 minggu tergantung cakupan. Pada aero-derivative, bila terdeteksi kerusakan berat lewat borescope, seluruh modul gas generator diangkat keluar dan diganti unit pengganti (spare/lease engine) sehingga produksi kembali berjalan dalam 2–4 hari sambil modul lama diperbaiki di depot OEM [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu henti overhaul (hari); kebutuhan ruang crane (ton); interval inspeksi CI / HGPI / Major.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai kehilangan produksi harian (value of lost production). Jika biaya downtime sangat besar (seperti kilang atau anjungan lepas pantai), kecepatan swap modular sering lebih ekonomis walau biaya sewa modul mahal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Anjungan produksi gas dengan nilai pendapatan terhenti besar tidak dapat menoleransi henti 3 minggu untuk major overhaul in-situ; oleh sebab itu kontrak engine swap aero-derivative menjadi standar industri lepas pantai. Latihan: sebutkan satu syarat agar swap modular berjalan mulus (jalur rel/crane angkat cepat dan akses pembongkaran akustik enclosure yang sudah dirancang sejak awal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi kontrak layanan jangka panjang (LTSA).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan metode pemeliharaan dan borescope di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang ruangan mesin aero-derivative terlalu sempit tanpa jalur tarik horizontal untuk pengeluaran modul gas generator.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Keputusan Pemilihan Heavy-Duty vs Aero-Derivative</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis kriteria teknis pemilihan kelas turbin gas untuk beragam proyek industri dan pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih keluarga mesin yang tepat untuk empat skenario industri berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan pemilihan: (1) Pembangkit beban dasar besar (&gt; 100 MW) atau PLTGU → heavy-duty frame; (2) Anjungan lepas pantai, kapal, dan ruang terbatas → aero-derivative; (3) Pembangkit peaking start cepat (di bawah 10 menit) → aero-derivative; (4) Pabrik proses terpencil dengan kualitas bahan bakar variabel → heavy-duty frame karena ketangguhan ruang bakar dan toleransi kontaminan lebih baik [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria: bobot/tapak, efisiensi simple-cycle, waktu start, bahan bakar, interval/gaya perawatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri bobot pada kelima kriteria sesuai prioritas proyek, lalu cocokkan dengan rentang spesifikasi masing-masing keluarga mesin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pembangkit beban dasar siklus gabungan 450 MW di darat dengan pasokan gas pipa bersih, heavy-duty frame kelas F/H/J unggul mutlak karena suhu gas buang tinggi (ideal bagi HRSG) dan biaya modal per kW lebih rendah. Latihan: tentukan pilihan paling tepat untuk unit pompa injeksi air laut 20 MW di anjungan lepas pantai (aero-derivative dua poros).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup turbin gas mikro (&lt; 1 MW) berbasis regenerator.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar sebelum menentukan konfigurasi poros tunggal atau ganda pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap aero-derivative selalu lebih unggul karena efisiensi simple-cycle lebih tinggi, mengabaikan sensitivitas bahan bakar dan kapasitas maksimum unit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Poros Tunggal (Single-Shaft) versus Poros Ganda (Two-Shaft / Free Power Turbine)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan susunan mekanis transmisi poros di dalam turbin gas, membandingkan kesederhanaan single-shaft terhadap fleksibilitas kecepatan two-shaft.</p>
  <details>
  <summary><h3>A. Konfigurasi Single-Shaft: Keunggulan Stabilitas Kecepatan Konstan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa turbin gas satu poros sangat dominan pada pembangkit listrik sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua keunggulan dinamis utama single-shaft pada saat pelepasan beban listrik (load rejection).</p>
  <h4>Poin bahasan</h4>
  <p>Pada mesin single-shaft, kompresor, seksi turbin, dan kopling beban semuanya terikat kaku pada satu poros bersama. Untuk penggerak generator sinkron yang selalu berputar 3.000/3.600 rpm, desain ini sangat sederhana, murah, dan tangguh. Saat terjadi pelepasan beban mendadak (load rejection), inersia polar total jauh lebih besar dan beban parasit kompresor tetap aktif mengerem poros sehingga risiko overspeed ekstrem jauh lebih mudah dikendalikan [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inersia gabungan J_total (kg·m^2); putaran sinkron N (rpm); torsi pengereman kompresor T_comp (N·m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa beban memiliki kecepatan operasi konstan (generator sinkron). Gunakan torsi awal start lebih besar karena motor starter harus memutar kompresor sekaligus seluruh poros turbin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat pemutus generator terbuka mendadak pada unit single-shaft 100 MW, kompresor tetap menyerap ~140 MW daya pengereman instan sementara katup bahan bakar langsung ditutup; hal ini menahan lonjakan kecepatan rotor hanya di sekitar 104–107% rpm (sering tidak sampai trip). Latihan: sebutkan dampak jika poros single-shaft dipaksa turun ke 70% rpm (aliran udara dan rasio tekanan kompresor anjlok sehingga daya maksimum ikut merosot tajam).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema multi-shaft tiga poros kelas aviasi khusus (twin-spool + FPT).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemetaan seksi free power turbine dari Bab 8.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap mesin single-shaft cocok menggerakkan kompresor sentrifugal gas alam yang putarannya wajib mengikuti variasi aliran pipa.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Two-Shaft (Free Power Turbine) untuk Kecepatan Variabel</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pemisahan rotor gas generator (GG) dari rotor free power turbine (FPT) agar keduanya dapat berputar pada kecepatan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan torsi kecepatan rendah dan kemudahan start-up pada turbin two-shaft.</p>
  <h4>Poin bahasan</h4>
  <p>Pada konfigurasi two-shaft, poros pertama (gas generator) berisi kompresor dan HP turbine yang bebas menyesuaikan putaran paling efisien sesuai permintaan bahan bakar. Poros kedua (power turbine) hanya terhubung secara aerodinamis oleh arus gas panas dan menggerakkan beban (kompresor, pompa, atau generator lewat gearbox). Keunggulannya: (1) motor starter jauh lebih kecil karena hanya memutar poros gas generator tanpa beban luar, (2) kurva torsi naik tajam saat putaran beban melambat (stall torque ≈ 2× torsi nominal), dan (3) efisien di rentang kecepatan beban lebar [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan gas generator N_GG (rpm); kecepatan power turbine N_PT (rpm); rasio torsi stall T_stall / T_rated (≈ 1,8–2,1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa beban luar tidak terhubung mekanis dengan starter. Gunakan sensor kecepatan independen pada kedua poros (GG dan PT) dengan batas trip overspeed masing-masing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah turbin two-shaft memutar pompa injeksi air yang membutuhkan kecepatan antara 65% hingga 105% rpm, poros gas generator tetap mampu bekerja pada 92–100% rpm di zona efisiensi puncak tanpa risiko surge kompresor. Latihan: sebutkan mengapa motor starter pada unit two-shaft jauh lebih kecil daripada single-shaft berdaya sama (tidak perlu memutar inersia power turbine dan beban luar saat start).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variasi twin-spool (LP + HP compressor terpisah).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem penggerak awal (Bab 15) dengan pengawasan kecepatan ganda (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pemutusan beban listrik pada poros PT juga direm oleh kompresor; tanpa kopling mekanis, poros PT memiliki inersia kecil dan sangat cepat mengalami overspeed.</p>
  </details>
  <details>
  <summary><h3>C. Dinamika Load Rejection pada Poros Ganda vs Poros Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan laju percepatan rotor saat beban lepas mendadak untuk menjelaskan tuntutan waktu tutup katup bahan bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung percepatan awal poros power turbine saat beban hilang seketika.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dari single-shaft yang direm oleh beban kompresornya sendiri, poros power turbine (PT) pada mesin two-shaft tidak memiliki pengereman beban aerodinamis besar. Jika kopling patah atau pemutus generator terbuka mendadak, energi gas bertekanan di ruang antara (inter-turbine duct) terus mendorong poros PT sehingga percepatannya bisa melampaui 50–100%/detik! Oleh sebab itu katup bahan bakar wajib menutup dalam hitungan milidetik (≤ 100–200 ms) [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inersia rotor PT J_PT (kg·m^2); daya nominal PT P_PT (W); laju percepatan α = P_PT / (J_PT × ω_PT) (rad/s^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dN/dt = (60 / 2π) × P_PT / (J_PT × ω_PT) dan periksa waktu hingga mencapai 110–115% rpm terhadap waktu tutup katup trip bahan bakar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah power turbine 25 MW berputar pada 5.000 rpm (ω ≈ 523,6 rad/s) memiliki inersia kecil J_PT = 150 kg·m^2. Bila beban hilang seketika, percepatan awal porosnya mencapai α = 25×10^6 / (150 × 523,6) ≈ 318,3 rad/s^2, setara dN/dt ≈ 3.040 rpm/detik (60,8%/detik!). Waktu mencapai 110% (5.500 rpm) hanya 500 / 3.040 ≈ 0,16 detik! Latihan: hitung waktu tersebut jika inersia rotor dinaikkan menjadi 300 kg·m^2 (≈ 0,33 detik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan volume gas terperangkap dalam inter-turbine duct secara simulasi transien.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi utama kecepatan respons sistem proteksi overspeed di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel waktu respons katup bahan bakar turbin two-shaft selambat turbin uap atau single-shaft tanpa menghitung inersia kecil poros PT.</p>
  </details>
  <details>
  <summary><h3>D. Arah Pemasangan Beban: Cold-End Drive vs Hot-End Drive</h3></summary>
  <p><strong>Catatan:</strong> Membahas penempatan kopling beban di sisi dingin depan kompresor vs di sisi panas belakang exhaust.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keuntungan keselarasan (alignment) pada cold-end drive dibanding desain exhaust aksial pada hot-end drive.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin single-shaft modern (terutama pembangkit listrik besar) umumnya menggunakan cold-end drive: generator dipasang di ujung depan sisi masuk kompresor sehingga kopling berada di zona suhu dingin (pemuaian termal minimal, alignment stabil) dan gas buang dapat keluar lurus aksial ke HRSG tanpa belokan. Sebaliknya pada hot-end drive (sering pada two-shaft dan unit kecil), beban dipasang di belakang turbin sehingga exhaust duct wajib dibelokkan ke samping/atas, menambah rugi tekan buang dan menuntut penyangga termal kopling [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran alignment termal (mm); sudut belok ducting exhaust (°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tiga aspek tata letak: (1) ruang panjang total paket, (2) keharusan belokan ducting exhaust menuju HRSG/stack, dan (3) batas suhu rumah kopling serta pelindung poros.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan memakai cold-end drive pada unit PLTGU 300 MW, ducting exhaust diffuser mengarah lurus horizontal ke boiler HRSG sehingga memangkas rugi tekan exhaust dan memudahkan akses inspeksi generator tanpa membongkar pipa gas panas. Latihan: sebutkan mengapa mesin two-shaft selalu bertipe hot-end drive (karena rotor free power turbine berada di bagian paling belakang setelah gas generator).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang kopling fleksibel diafragma atau cakram baja secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan tata letak exhaust diffuser di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pergeseran termal vertikal/aksial saat melakukan cold alignment laser pada mesin hot-end drive.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan Gearbox Reduksi pada Turbin Kecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membahas peran kotak roda gigi presisi ketika kecepatan putar optimal turbin tidak cocok dengan putaran generator atau beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio reduksi gearbox dan estimasi kerugian daya mekanisnya.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin gas kecil hingga menengah (1–30 MW) sering berputar optimal pada 6.000–15.000+ rpm demi efisiensi aerodinamis dan ukuran kompak, sedangkan generator sinkron tetap wajib berputar pada 1.500/1.800 rpm (4 kutub) atau 3.000/3.600 rpm (2 kutub). Di sinilah gearbox reduksi tipe double-helical atau epicyclic (planetary) dibutuhkan. Efisiensi gearbox presisi ini berkisar 97,5–98,5% dan memerlukan suplai oli pelumas bertekanan dari sistem utama turbin [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio gigi r_g = N_in / N_out; efisiensi mekanis gearbox η_gb (0,975–0,985); kerugian kalor P_loss = P_in × (1 - η_gb) (kW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio gigi, torsi keluaran T_out = η_gb × r_g × T_in, dan beban pendingin tambahan pada oil cooler sebesar P_loss.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin gas 10 MW berputar pada 12.000 rpm dihubungkan melalui gearbox reduksi (η_gb = 0,98) ke generator 4 kutub 1.500 rpm (50 Hz). Rasio reduksinya r_g = 12.000 / 1.500 = 8:1, dan rugi panas gearbox adalah P_loss = 10.000 × (1 - 0,98) = 200 kW yang seluruhnya wajib dibuang lewat oil cooler. Latihan: hitung rasio gigi jika generator bertipe 2 kutub 3.000 rpm (4:1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang profil gigi involute atau standar API 613 secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem transmisi dengan beban pendinginan tangki oli pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan beban panas tambahan 1,5–2,5% dari gearbox saat menghitung kapasitas oil cooler turbin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Exhaust Diffuser, Silencer, dan Manajemen Tekanan Balik Gas Buang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jalur keluar gas panas setelah baris sudu turbin terakhir: pemulihan tekanan di diffuser, peredam kebisingan frekuensi rendah, sambungan ekspansi, dan penalti tekanan balik.</p>
  <details>
  <summary><h3>A. Fungsi Aerodinamis Exhaust Diffuser dan Pemulihan Tekanan Statis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana saluran buang yang melebar memperlambat gas keluar turbin untuk menurunkan tekanan tepat di belakang sudu akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pemulihan tekanan statis ideal dan koefisien pemulihan diffuser (C_p).</p>
  <h4>Poin bahasan</h4>
  <p>Gas panas meninggalkan baris sudu turbin terakhir pada kecepatan tinggi (150–250 m/s). Exhaust diffuser dirancang melebar perlahan (sudut total ≤ 10–14°) agar energi kinetik ini diubah kembali menjadi tekanan statis. Pemulihan tekanan membuat tekanan tepat di belakang sudu turbin berada sedikit DI BAWAH tekanan atmosfer/cerobong, sehingga menaikkan rasio ekspansi berguna dan daya poros mesin [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien pemulihan tekanan C_p = (p_out - p_in) / (0,5 ρ v_in^2); rasio luas AR = A_out / A_in; sudut divergensi (°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pemulihan tekanan statis aktual Δp_rec = C_p × 0,5 × ρ × v_in^2. Diffuser yang baik umumnya mencapai C_p = 0,50–0,70 dengan tetap mencegah separasi aliran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika gas keluar sudu akhir berdensitas ρ = 0,40 kg/m^3 memiliki kecepatan v_in = 180 m/s dan diffuser mencapai C_p = 0,60, maka tekanan dinamis masuk q = 0,5 × 0,40 × 180^2 = 6.480 Pa dan pemulihan tekanan statisnya Δp_rec = 0,60 × 6.480 = 3.888 Pa (≈ 3,9 kPa). Latihan: hitung Δp_rec jika v_in = 200 m/s pada ρ dan C_p sama (4,8 kPa).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis CFD pemulihan swirl pada struts penyangga bantalan belakang.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi seksi turbin (Bab 8) dan batas tekanan balik pada Subbab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat saluran diffuser melebar terlalu curam (&gt; 20°) untuk menghemat panjang sehingga aliran terlepas dan pemulihan tekanan runtuh.</p>
  </details>
  <details>
  <summary><h3>B. Sensitivitas Tekanan Balik Exhaust (Back-Pressure) terhadap Daya</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penurunan kinerja turbin gas akibat hambatan aliran di ducting exhaust, silencer, atau boiler HRSG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerugian daya poros akibat kenaikan tekanan balik gas buang.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap hambatan di hilir diffuser (exhaust silencer, damper, belokan tajam, atau tumpukan pipa HRSG) menaikkan tekanan balik (back-pressure) yang langsung memangkas rasio ekspansi efektif turbin. Kaidah praktis industri menyatakan bahwa setiap kenaikan tekanan balik sebesar 10 mbar (1,0 kPa) memangkas daya output sekitar 0,4–0,6% (sekitar separuh dari dampak rugi tekan inlet pada besar tekanan yang sama) [S2] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan balik exhaust Δp_ex (Pa atau mbar); daya rating P_base (MW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai Δp_ex aktual terhadap batas maksimum desain (lazim 1,0–1,5 kPa pada simple-cycle; 3,0–4,0 kPa pada HRSG). Gunakan kaidah ~0,5% kehilangan daya per 1,0 kPa back-pressure.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada instalasi simple-cycle 50 MW dengan tekanan balik desain 1,0 kPa, bila peredam suara tersumbat atau belokan buruk menaikkan Δp_ex menjadi 3,0 kPa (tambahan +2,0 kPa), daya turbin turun kira-kira 2,0 × 0,5% = 1,0% (hilang ≈ 0,50 MW). Latihan: bandingkan dampak kenaikan 2,0 kPa di sisi inlet (~1,4 MW hilang) vs sisi exhaust (~0,5 MW hilang) — rugi inlet jauh lebih kritis.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai koefisien eksak sedikit berbeda tergantung rasio tekanan desain masing-masing mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan analisis sensitivitas rugi tekan inlet pada Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ukuran ducting exhaust dapat diperkecil sesuka hati selama tidak ada peringatan alarm tekanan tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Struts Penyangga, Ekspansi Termal Ducting, dan Expansion Joint</h3></summary>
  <p><strong>Catatan:</strong> Membahas penyangga mekanis struktur belakang turbin di dalam arus gas 500–650 °C serta sambungan lentur penahan muai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi fairing aerodinamis pada exhaust struts dan jenis sambungan ekspansi kain (fabric expansion joint).</p>
  <h4>Poin bahasan</h4>
  <p>Di dalam diffuser mengalir gas buang 500–650 °C yang membungkus rangka penyangga (struts) rumah bantalan belakang. Struts ini dilapisi selubung aerodinamis dan sering dibilas udara pendingin agar tidak melengkung. Antara casing turbin dan ducting/stack eksternal wajib dipasang sambungan ekspansi lentur (non-metallic fabric expansion joint dari serat kaca/PTFE berlapis insulasi) agar beban pemuaian puluhan milimeter dari ducting tidak membengkokkan casing turbin [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu operasi gas buang (500–650 °C); gerak aksial/lateral maksimum joint (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa baut pengiriman (shipping bars) pada expansion joint telah dilepas sebelum start-up pertama, serta cek kondisi kain/bantal insulasi terhadap kebocoran gas panas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah ducting exhaust baja sepanjang 10 m yang memanas dari 30 °C ke 530 °C (ΔT = 500 °C, α = 12 × 10^-6 /°C) memuai sebesar ΔL = 12 × 10^-6 × 10.000 × 500 = 60,0 mm. Tanpa expansion joint fleksibel, gaya dorong ini akan menggeser keselarasan poros turbin! Latihan: hitung pemuaian jika panjang segmen 6 m pada ΔT sama (36,0 mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi tegangan struktur rangka baja penyangga cerobong.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan konsep batas beban nosel dan keselarasan poros pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kebocoran kecil pada expansion joint gas panas tanpa diperbaiki karena dianggap tidak berbahaya di dekat ruang kontrol atau kabel instrumen.</p>
  </details>
  <details>
  <summary><h3>D. Peredam Suara Gas Buang (Exhaust Silencer) dan Diverter Damper</h3></summary>
  <p><strong>Catatan:</strong> Membahas pengendalian kebisingan frekuensi rendah (low-frequency rumble) dan pengalihan aliran gas menuju cerobong bypass atau HRSG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan baffle exhaust silencer dari inlet silencer serta fungsi guillotine/flap diverter damper.</p>
  <h4>Poin bahasan</h4>
  <p>Kebisingan gas buang didominasi suara gemuruh frekuensi rendah (30–250 Hz) hasil turbulensi pembakaran dan ekspansi. Exhaust silencer memakai baffle jauh lebih tebal dengan pelapisan baja tahan karat (AISI 409/304) tahan suhu tinggi dan korosi. Pada unit dengan pemulih panas (HRSG), diverter damper tipe flap besar mengalihkan aliran gas dari cerobong bypass ke HRSG saat start-up [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang frekuensi dominan exhaust (30–250 Hz); laju kebocoran damper (lazim di bawah 0,05–0,5% dengan seal air).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi sistem udara perapat (seal air fan) pada diverter damper agar gas buang panas tidak merembes masuk saat personel sedang memeriksa bagian dalam HRSG.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencegah panas buang 550 °C merusak selaput isolasi akustik, baffle exhaust silencer dibungkus kain kaca suhu tinggi dan pelat baja berlubang yang bebas mengembang secara termal tanpa melengkung. Latihan: sebutkan mengapa baffle exhaust dipasang lebih tebal daripada inlet (gelombang suara frekuensi rendah memiliki panjang gelombang besar sehingga memerlukan jarak atenuasi lebih dalam).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain termodinamika boiler HRSG.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan inlet silencer di Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan satu flap diverter damper tanpa udara perapat dan sistem isolasi tambahan saat ada pekerjaan manusia di dalam HRSG.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan Suhu Gas Buang (EGT Rake) untuk Diagnostik Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemasangan cincin termokopel (EGT thermocouples) melingkar di dalam diffuser sebagai mata utama operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan lonjakan penyimpangan suhu (EGT spread) antar-termokopel sebagai indikasi awal kerusakan ruang bakar.</p>
  <h4>Poin bahasan</h4>
  <p>Karena suhu masuk NGV (&gt; 1.400 °C) terlalu panas untuk sensor kontak jangka panjang, turbin gas menempatkan 12 hingga 30+ termokopel (biasanya tipe K) melingkar di sekeliling diffuser exhaust. Kontroler menghitung rata-rata EGT dan selisih maksimum–minimum (spread = T_max - T_min). Kenaikan spread mendadak (&gt; 30–60 °C tergantung model) menjadi alarm paling efektif untuk mendeteksi satu kaleng/nosel bahan bakar tersumbat, retak transition piece, atau kegagalan segmen NGV sebelum kerusakan merambat [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah termokopel melingkar n_tc; EGT spread = T_max - T_min (°C); batas alarm/trip spread.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak pola pergeseran sektor panas (swirl angle) dari ruang bakar ke lokasi sensor EGT. Saat satu termokopel membaca sangat rendah konstan di tengah pola normal, periksa kemungkinan kerusakan sensor; bila dua–tiga sensor bersebelahan turun/naik bersama, curigai kerusakan aktual combustor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin 14 kaleng mencatat EGT rata-rata 585 °C dengan spread normal 22 °C. Tiba-tiba tiga termokopel bersebelahan turun ke 520 °C dan spread melonjak menjadi 95 °C — indikasi kuat satu nosel bahan bakar tersumbat atau padam parsial (cold streak). Latihan: sebutkan mengapa sudut posisi hot/cold streak di EGT tidak berada tepat di garis lurus belakang kaleng ruang bakarnya (karena gas berputar/swirl sepanjang ekspansi melewati seksi turbin).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail algoritma kompensasi cold-junction pada kartu DCS.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi instrumen pengawasan inti dalam sistem kontrol Bab 17 dan diagnosis pra-HGPI Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung me-reset atau mengabaikan alarm EGT spread tinggi hanya karena suhu rata-rata (average EGT) masih terlihat normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Sistem Peningkatan Daya (Power Augmentation): Inlet Cooling, Fogging, dan Wet Compression</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik rekayasa praktis untuk memulihkan daya turbin gas yang merosot akibat cuaca panas tropis dengan mendinginkan udara masuk atau menambah aliran massa.</p>
  <details>
  <summary><h3>A. Dampak Suhu Ambien Panas dan Prinsip Dasar Pendinginan Udara Masuk</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kuantitatif mengapa pendinginan udara masuk sebelum kompresor merupakan metode paling langsung memulihkan kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase pemulihan daya yang diperoleh dari penurunan suhu masuk kompresor (T_02).</p>
  <h4>Poin bahasan</h4>
  <p>Di wilayah tropis (30–38 °C), densitas udara turun drastis dibandingkan standar ISO 15 °C sehingga daya turbin gas sering terpotong 10–20%. Pendinginan udara masuk menaikkan kembali massa jenis udara (ρ = p/RT) sehingga turbin menghisap lebih banyak massa udara per detik pada putaran konstan. Terdapat tiga keluarga metode: (1) evaporative cooling, (2) inlet fogging / overspray (wet compression), dan (3) inlet air chilling (coil pendingin) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu bola kering T_db (°C); suhu bola basah T_wb (°C); depresi bola basah ΔT_wb = T_db - T_wb (°C); kenaikan daya (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa data psikrometrik tahunan lokasi (T_db dan RH). Pilih metode berdasarkan selisih T_db - T_wb: bila iklim kering (RH rendah), evaporative/fogging sangat efektif; bila iklim lembap pesisir, hanya inlet chilling yang sanggup menembus di bawah T_wb.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika penurunan suhu masuk sebesar 10 °C menaikkan daya turbin gas sekitar 6–8%, maka pada unit rating 50 MW yang sedang terpotong panas menjadi 42 MW (35 °C), pendinginan udara ke 25 °C dapat memulihkan sekitar 2,5–3,4 MW. Latihan: sebutkan mengapa metode evaporative cooling bekerja lebih baik di daerah gurun (38 °C, RH 20%) daripada pantai tropis (32 °C, RH 80%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus keseimbangan psikrometrik lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung kondisi referensi ISO 3977-2 di Bab 1.C dengan solusi operasional di lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang evaporative cooler mahal di lokasi dengan kelembapan relatif rata-rata 90% tanpa menghitung batas minimum T_wb.</p>
  </details>
  <details>
  <summary><h3>B. Evaporative Cooling (Media Basah / Wetted Media)</h3></summary>
  <p><strong>Catatan:</strong> Membahas sistem pendinginan adiabatik paling sederhana menggunakan panel selulosa basah di dalam filter house.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung suhu udara keluar cooler dari suhu bola kering, bola basah, dan efektivitas media.</p>
  <h4>Poin bahasan</h4>
  <p>Evaporative cooler mengalirkan air ke panel media berpori (wetted rigid media) yang dilalui udara masuk. Penguapan air menyerap panas sensibel udara sehingga suhu udara turun mendekati suhu bola basah (efektivitas tipikal ε = 80–90%). Keunggulannya adalah biaya investasi murah, tanpa tekanan tinggi, dan menyaring sedikit debu. Kelemahannya: terbatas oleh T_wb, butuh tambahan ruang, dan menambah sedikit rugi tekan inlet (50–150 Pa) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efektivitas evaporatif ε = (T_db,in - T_db,out) / (T_db,in - T_wb); konsumsi air make-up (L/min); rugi tekan tambahan (Pa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung T_db,out = T_db,in - ε × (T_db,in - T_wb). Periksa bahwa panel bebas lumut dan endapan garam mineral (bleed-off water rutin).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Udara masuk bersuhu T_db,in = 36 °C dan T_wb = 24 °C (ΔT_wb = 12 °C). Dengan efektivitas media ε = 0,85, suhu udara keluar turun menjadi T_db,out = 36 - 0,85 × 12 = 25,8 °C. Latihan: hitung T_db,out jika cuaca menjadi lebih lembap sehingga T_wb = 30 °C (30,9 °C — pendinginan hanya 5,1 °C).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem kimia biosida penekan pertumbuhan ganggang di bak air.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding paling sederhana terhadap fogging pada Subbab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penambahan rugi tekan media basah saat musim hujan lembap ketika pendinginan dimatikan tetapi panel tetap terpasang.</p>
  </details>
  <details>
  <summary><h3>C. Inlet Fogging dan High-Pressure Overspray (Wet Compression)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan penyemprotan kabut air demineralisasi bertekanan sangat tinggi ke dalam saluran masuk udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan saturated fogging (menguap 100% sebelum kompresor) dari wet compression (overspray masuk ke kompresor).</p>
  <h4>Poin bahasan</h4>
  <p>Inlet fogging menyemprotkan air super murni (demin) pada tekanan 100–200 bar melalui ratusan nosel mikro membentuk kabut sangat halus (SMD di bawah 15–20 μm). Pada saturated fogging, kabut menguap sempurna di ducting mendekati 100% efektivitas evaporatif dengan rugi tekan hampir nol. Pada overspray (wet compression), tetes air berlebih (biasanya 0,5–2% aliran massa udara) sengaja masuk ke dalam kompresor untuk terus menguap selama proses kompresi (intercooling kontinu), memangkas daya kompresor dan mendongkrak output hingga 10–20% [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan pompa fogging (100–200 bar); ukuran tetes (μm); fraksi overspray (% massa udara); konduktivitas air (di bawah 0,5–1,0 μS/cm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan air demin berkualitas tinggi (bebas mineral silika/garam) guna mencegah penumpukan kerak kompresor dan erosi. Pasang drainase bawah ducting untuk mencegah genangan air tertarik ke bellmouth.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin gas berkapasitas aliran udara 100 kg/s menerapkan wet compression dengan overspray 1,0% sehingga menyuntikkan 1,0 kg/s air demin murni (3,6 ton/jam) ke dalam aliran udara. Latihan: sebutkan dua risiko teknis jika ukuran tetes nosel fogging membesar (&gt; 50 μm) akibat keausan (erosi tepi depan sudu kompresor tingkat 1 dan penumpukan air di dasar ducting).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan termodinamika dua fasa di dalam tingkat kompresor.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pencegahan erosi kompresor (Bab 4.E) dan korosi panas (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan sistem overspray tanpa persetujuan pabrikan karena beban torsi poros dan pergeseran garis surge kompresor dapat melampaui batas.</p>
  </details>
  <details>
  <summary><h3>D. Inlet Air Chilling (Mechanical Chiller vs Thermal Energy Storage)</h3></summary>
  <p><strong>Catatan:</strong> Membahas pendinginan udara masuk melewati koil penukar kalor air dingin sehingga mampu menurunkan suhu di bawah batas bola basah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keunggulan daya pasti chiller pada iklim tropis lembap terhadap biaya listrik parasit dan investasinya.</p>
  <h4>Poin bahasan</h4>
  <p>Saat kelembapan udara sangat tinggi, evaporative/fogging tidak berdaya. Inlet air chilling mengalirkan air dingin atau glikol (dari chiller listrik/absorpsi) melalui koil sirip di rumah filter untuk mendinginkan udara langsung ke 7–12 °C tanpa terikat T_wb. Karena menembus titik embun, uap air mengembun keluar (dehumidifikasi). Untuk menghindari potongan daya listrik parasit chiller saat beban puncak siang hari, sistem besar memakai tangki penyimpan es/air dingin (Thermal Energy Storage, TES) yang diisi malam hari [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu target udara masuk chiller (7–12 °C); konsumsi daya parasit chiller (MW); kapasitas tangki TES (MWh_th).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi daya bersih tambahan: ΔP_net = ΔP_turbin_gain - P_chiller_parasitic. Gunakan koefisien efisiensi pendinginan (COP) chiller untuk menghitung beban daya listrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin gas 100 MW di iklim panas lembap (34 °C, RH 75%) memperoleh tambahan daya bruto 18 MW ketika udara didinginkan ke 10 °C. Jika chiller listrik menyerap 4 MW secara langsung, daya bersih naik +14 MW; bila memakai tangki TES yang diisi malam hari, seluruh +18 MW tersedia saat puncak siang. Latihan: sebutkan mengapa tangki penampung air kondensasi dan eliminator tetes wajib dipasang di hilir koil chiller (mencegah air embun ikut terhisap ke kompresor).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang siklus refrigerasi chiller uap-kompresi atau absorpsi secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pilihan pendinginan udara masuk pada Subbab 14.B dan 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa risiko pembentukan es di permukaan koil dan struts inlet jika suhu keluar koil diturunkan mendekati 0–4 °C.</p>
  </details>
  <details>
  <summary><h3>E. Peak Firing dan Pemulihan Daya Melalui Injeksi Uap</h3></summary>
  <p><strong>Catatan:</strong> Membahas opsi peningkatan daya sementara tanpa pendinginan inlet dengan menaikkan Firing Temperature atau menginjeksi uap ke ruang bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi penalti umur pakai (life consumption) saat mengoperasikan turbin pada mode peak firing.</p>
  <h4>Poin bahasan</h4>
  <p>Selain mendinginkan udara masuk, daya puncak sesaat dapat diraih melalui mode peak firing (menaikkan suhu gas masuk NGV beberapa puluh derajat di atas batas base load) atau steam injection (STIG) yang menambah massa gas melalui seksi turbin. Peringatannya: peak firing meningkatkan laju creep dan oksidasi secara eksponensial sehingga setiap jam operasi dihitung sebagai beberapa jam operasi setara (EOH factor 2–5×) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan suhu peak firing ΔT_peak (°C); faktor penalti umur pakai (EOH multiplier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan mode peak firing hanya pada kondisi darurat/beban puncak terbatas sesuai kuota jam kontrak pabrikan, serta catat akumulasi EOH di dalam kontroler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menjalankan mode peak firing (+25 °C di atas base load) selama 100 jam/tahun dengan faktor penalti umur 4× membebani komponen jalur gas panas setara 400 jam operasi normal. Latihan: sebutkan dua keuntungan utama membandingkan inlet fogging terhadap peak firing (fogging tidak memperpendek umur creep jalur gas panas karena suhu api tetap dijaga pada batas base load).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup modifikasi siklus penuh STIG/Cheng.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan pengelolaan jadwal pemeliharaan HGPI di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan mode peak firing sebagai operasi harian kontinu untuk mengejar target produksi listrik tanpa menyiapkan anggaran overhaul dipercepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Sistem Penggerak Awal (Starting System), Ignition, dan Urutan Start-Up</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa turbin gas tidak mampu menyala sendiri dari keadaan diam, pilihan penggerak awal (starter), sistem pengapian, dan urutan waktu aman dari zero speed hingga beban penuh.</p>
  <details>
  <summary><h3>A. Kebutuhan Starter dan Klasifikasi Penggerak Awal Turbin Gas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kebutuhan daya eksternal untuk memutar kompresor hingga tercapai kecepatan self-sustaining.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan starter motor listrik/VFD, static frequency converter (SFC), diesel, dan pneumatic/hydraulic starter.</p>
  <h4>Poin bahasan</h4>
  <p>Pada putaran nol, kompresor tidak menghasilkan tekanan udara sehingga pembakaran tidak dapat berlangsung. Penggerak awal (starter) wajib memutar poros hingga sekitar 20–30% rpm untuk pembersihan (purge) dan penyalaan api (ignition), lalu terus membantu percepatan hingga ~50–65% rpm di mana daya turbin sudah sanggup menggerakkan kompresor sendiri (self-sustaining speed). Jenis starter meliputi: motor listrik AC dengan torque converter, Static Frequency Converter (SFC — memakai generator itu sendiri sebagai motor pada unit besar), mesin diesel, serta starter udara/gas bertekanan (pada anjungan lepas pantai) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan penyalaan N_ign (20–30% rpm); kecepatan self-sustaining N_ss (50–65% rpm); torsi breakaway; daya starter (lazim 1–3% daya nominal turbin).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih sistem starter berdasarkan ketersediaan energi saat mati total (black start): jika pembangkit tidak memiliki suplai listrik luar, wajib memakai starter mesin diesel, baterai/DC, atau gas bertekanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin gas 150 MW heavy-duty yang memakai generator sebagai motor penggerak awal melalui SFC hanya membutuhkan sekitar 2–3 MW daya awal (~1,5–2% rating mesin) untuk berakselerasi lembut ke putaran self-sustaining. Latihan: sebutkan mengapa unit two-shaft di kilang sering memilih gas expansion starter (sumber gas bertekanan tinggi tersedia dan aman untuk area berbahaya/explosion-proof tanpa listrik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang rangkaian elektronika daya thyristor di dalam SFC.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman torsi start two-shaft vs single-shaft pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melepas bantuan starter tepat setelah api menyala (pada 25% rpm) — pada kecepatan itu turbin belum cukup kuat sehingga putaran akan jatuh dan memicu hot start.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Purge Ruang Bakar Sebelum Pengapian (Safety Interlock)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kewajiban pembilasan udara segar ke seluruh ruang bakar dan ducting exhaust untuk mencegah ledakan akumulasi gas sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu purge minimum berdasarkan volume saluran dan syarat volume pergantian (air changes).</p>
  <h4>Poin bahasan</h4>
  <p>Jika bahan bakar gas atau kabut cair sempat merembes ke ruang bakar dan HRSG saat turbin berhenti, menyalakan busi secara langsung akan memicu ledakan destruktif (furnace explosion). Standar keselamatan (NFPA 85 / API 616 [S4]) mewajibkan purge sequence: rotor diputar pada 20–30% rpm selama beberapa menit hingga seluruh volume ruang bakar + exhaust duct + HRSG tergantikan minimal 3 hingga 5 kali volume penuh (air changes) sebelum katup bahan bakar diizinkan terbuka [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume total jalur gas buang V_tot (m^3); laju aliran udara volumetrik saat purge Q_purge (m^3/s); jumlah pergantian n_change (lazim ≥ 4–5×).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung waktu purge minimum: t_purge = (n_change × V_tot) / Q_purge. Kunci interlock wajib membatalkan seluruh urutan start dan mengulang purge bila penyalaan gagal (failed ignition).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika total volume ruang bakar + diffuser + cerobong adalah 180 m^3 dan laju udara saat putaran purge 20% rpm adalah 30 m^3/s dengan syarat 5 kali pergantian, maka waktu purge minimum adalah t_purge = (5 × 180) / 30 = 30 detik (lazim ditambah margin konservatif menjadi 2–5 menit bila ada HRSG besar). Latihan: hitung t_purge jika V_tot = 1.200 m^3 (dengan HRSG) pada Q_purge = 40 m^3/s (150 detik = 2,5 menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail instrumen deteksi gas bocor (LEL detector) di dalam enclosure.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang keselamatan wajib sebelum tahapan pengapian di Subbab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati (bypass) timer purge saat melakukan restart ulang sesudah kegagalan nyala api pertama.</p>
  </details>
  <details>
  <summary><h3>C. Sistem Pengapian (Igniters) dan Deteksi Nyala (Flame Scanners)</h3></summary>
  <p><strong>Catatan:</strong> Membahas jenis busi berenergi tinggi dan sensor optik ultraviolet (UV) yang memastikan nyala api berhasil hidup di semua ruang bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi retractable igniter dan mengapa flame scanner wajib bersifat fail-safe.</p>
  <h4>Poin bahasan</h4>
  <p>Pengapian dilakukan oleh dua busi energi tinggi (high-energy spark igniter) yang sering ditarik mundur (retractable) oleh tekanan udara setelah api hidup agar tidak terbakar. Keberhasilan pengapian dipantau oleh minimal dua sensor UV (ultraviolet flame detector) yang tidak peka terhadap cahaya merah logam panas (hanya membaca spektrum UV api). Bila tidak ada sinyal api dalam ~5–15 detik sejak katup bahan bakar dibuka, kontroler langsung menutup katup (trip) dan mengulangi purge [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jendela waktu percobaan pengapian t_ign (detik, lazim 5–15 s); spektrum UV detektor (185–260 nm); logika redundansi 2× atau 1oo2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang sensor UV dengan kaca jendela berbilas udara pendingin (air-purged sight glass) agar tidak tertutup jelaga bahan bakar cair. Uji respons trip sinyal loss-of-flame secara periodik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika salah satu busi gagal memercik namun busi kedua menyalakan kaleng pasangannya, cross-fire tube memastikan perambatan api ke seluruh kaleng. Jika kedua sensor UV tidak membaca api dalam 10 detik setelah gas dibuka, katup shut-off wajib menutup penuh seketika. Latihan: sebutkan mengapa sensor fotodioda inframerah biasa tidak cocok untuk flame scanner turbin gas (dinding liner panas 850 °C turut memancarkan radiasi inframerah yang menipu sensor).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang sirkuit pengubah tegangan tinggi pada transformator pengapian.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan cross-fire tube di Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kaca jendela flame scanner kotor berjelaga yang memicu trip palsu saat beban puncak.</p>
  </details>
  <details>
  <summary><h3>D. Urutan Akselerasi: Dari Ignition Menuju Full Speed No Load (FSNL)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan lintasan suhu, putaran, dan penutupan katup bleed sejak api menyala hingga turbin siap menerima sinkronisasi beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri empat tonggak kecepatan utama: purge → ignition → self-sustaining → FSNL (100% rpm).</p>
  <h4>Poin bahasan</h4>
  <p>Urutan start normal berlangsung dalam empat segmen: (1) pemutaran ke kecepatan purge lalu konfirmasi purge selesai, (2) penurunan ke kecepatan ignition (20–25% rpm) + penyalaan api (pantau lonjakan EGT agar tidak melebihi batas hot-start), (3) percepatan terpadu (starter + bahan bakar) melewati kecepatan kritis hingga starter dilepas di 55–65% rpm (self-sustaining), dan (4) akselerasi ke 100% rpm (FSNL) diikuti penutupan katup bleed kompresor serta pembukaan IGV sesuai jadwal [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas suhu EGT start-up; laju percepatan dN/dt (%/detik); ambang lepas starter (% rpm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau terus dua parameter utama selama ramp-up: EGT (jangan melampaui batas hot start) dan vibrasi poros saat melewati kecepatan kritis. Jika laju akselerasi melambat (hung start), sistem wajib trip otomatis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada fenomena hung start, api menyala tetapi bahan bakar kurang atau kompresor sangat kotor sehingga putaran terhenti di 40% rpm sementara suhu EGT terus merangkak naik tanpa pendinginan aliran udara memadai. Latihan: sebutkan dua penyebab tersering terjadinya hot start (injeksi bahan bakar terlalu banyak saat ignition atau kelemahan daya starter memutar kompresor).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema sinkronisasi otomatis generator listrik ke grid.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan peran IGV (Bab 3), bleed valve (Bab 4), dan starter (Subbab 15.A).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda awal hung start dengan menambah aliran bahan bakar secara manual yang justru melelehkan NGV.</p>
  </details>
  <details>
  <summary><h3>E. Turning Gear, Cooldown Spin, dan Pencegahan Thermal Bow</h3></summary>
  <p><strong>Catatan:</strong> Membahas pemutaran poros lambat sebelum start-up dan sesudah shut-down agar rotor tidak melengkung akibat perbedaan suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi jeda cooldown pada kecepatan rendah sebelum menghentikan mesin sepenuhnya.</p>
  <h4>Poin bahasan</h4>
  <p>Saat turbin dimatikan mendadak dari panas penuh, udara panas terkumpul di bagian atas casing sementara bagian bawah lebih cepat dingin, memicu pelengkungan rotor dan casing (thermal bow). Oleh sebab itu, prosedur shut-down mencakup tahap cooldown (menjalankan mesin tanpa beban beberapa menit lalu mematikan api), diikuti pemutaran lambat kontinu memakai turning gear atau motor starter (ratcheting/barring) hingga suhu logam casing turun di bawah ~100–150 °C [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu lepas turning gear T_cool (°C); durasi cooldown (menit); batas eksentrisitas poros sebelum start.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan memutus daya turning gear dan pompa oli bantu selama suhu jalur gas panas masih tinggi. Jika listrik padam saat pendinginan, gunakan pemutaran berkala darurat begitu daya pulih dan verifikasi vibrasi saat restart.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah rotor heavy-duty dibiarkan diam selama 4 jam setelah mati panas, bagian atasnya bisa lebih panas 40 °C dari bagian bawah sehingga poros melengkung &gt; 0,1 mm — cukup untuk memicu rub dan trip vibrasi saat dinyalakan kembali. Latihan: sebutkan mengapa mesin aero-derivative umumnya cukup menggunakan cooldown spin singkat (massa logamnya sangat tipis sehingga lebih cepat mencapai suhu seragam).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem jacking oil bertekanan tinggi khusus (serupa dengan konsep Bab 15 Buku 74).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kesiapan keandalan sistem pelumasan di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melakukan start cepat (hot restart) setelah poros diam lama dalam kondisi panas tanpa memutar perlahan terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Sistem Pelumasan, Perapat Bantalan, dan Udara Pendingin Sekunder (SAS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pendukung mekanis penunjang keandalan rotor: oli pelumas (mineral vs sintetis), perapat rumah bantalan terhadap gas panas, dan manajemen udara sekunder.</p>
  <details>
  <summary><h3>A. Oli Mineral vs Oli Sintetis untuk Bantalan Turbin Gas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kebutuhan pelumas antara heavy-duty frame (bantalan jurnal) dan aero-derivative (bantalan gelinding suhu tinggi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis oli pelumas yang sesuai serta mengawasi batas keasaman, viskositas, dan kebersihannya.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin heavy-duty industrial memakai bantalan jurnal hidrodinamik dengan oli mineral turbin standar ISO VG 32/46 yang murah, berkapasitas beban tinggi, dan suhu drainase normal 60–75 °C. Sebaliknya, turbin aero-derivative memakai bantalan gelinding (ball/roller bearing) yang dekat dengan zona panas sehingga mewajibkan oli sintetis ester tahan panas (MIL-PRF-23699) yang mampu bekerja hingga suhu 150–180 °C tanpa membentuk kerak karbon [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat viskositas ISO VG 32 / 46; suhu operasi drainase oli (°C); kode kebersihan ISO 4406.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah mencampurkan oli mineral dengan oli sintetis ester aero-derivative. Pastikan pendingin oli (fin-fan atau shell-and-tube cooler) sanggup menjaga suhu suplai stabil di rentang desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada bantalan belakang turbin aero-derivative di tengah saluran gas buang 550 °C, kebocoran oli sintetis tidak boleh dibiarkan menetes ke permukaan panas karena tetap menimbulkan risiko kebakaran meski titik nyalanya lebih tinggi dari oli mineral. Latihan: sebutkan dua parameter laboratorium oli yang rutin dipantau pada predictive maintenance (viskositas, kadar air, Total Acid Number/TAN, dan partikel logam keausan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian spektrometri partikel aus oli secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan arsitektur heavy-duty vs aero-derivative di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi ulang oli mineral VG 32 ke dalam sistem aero-derivative yang membutuhkan oli sintetis ester.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Perapat Rumah Bantalan (Bearing Sump Seals)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana udara bertekanan menyegel rumah bantalan agar oli pelumas tidak bocor ke jalur gas dan gas panas tidak masuk membakar oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan fungsi labirin berpenyangga udara (buffer air) dan carbon ring seal di sekitar rumah bantalan.</p>
  <h4>Poin bahasan</h4>
  <p>Rumah bantalan (bearing sump) di tengah mesin dikelilingi gas panas bertekanan. Agar oli tidak keluar dan asap panas tidak masuk mengokidasi oli menjadi kokas/api, dipasang seal labirin ganda atau carbon ring seal yang rongga tengahnya disuplai udara bertekanan positif (buffer/sealing air dari tingkat tengah kompresor). Sedikit udara bersih merembes ke dalam sump menahan kabut oli tetap di dalam lalu dibuang lewat oil mist eliminator [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beda tekanan penyegelan Δp_seal (kPa, positif terhadap sump); efisiensi mist eliminator (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tren kebocoran konsumsi oli harian dan pastikan ventilasi breather/mist eliminator tangki oli bebas hambatan (tekanan tangki sedikit negatif atau nol).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tekanan udara perapat di bantalan belakang turbin turun di bawah tekanan gas panas akibat sumbatan saluran, asap gas 500 °C menyusup masuk ke sump, membentuk kerak hitam (coking) yang cepat menghancurkan bantalan dan bahkan memicu kebakaran internal. Latihan: sebutkan gejala pertama di luar mesin jika oil mist eliminator tersumbat (tekanan tangki oli naik dan kabut oli mulai keluar dari celah bantalan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang mekanisme pegas carbon face seal secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan udara sekunder kompresor pada Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penurunan konsumsi udara perapat saat mengevaluasi kenaikan suhu drainase oli bantalan belakang.</p>
  </details>
  <details>
  <summary><h3>C. Jalur Udara Pendingin Sekunder (Secondary Air System / SAS)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum distribusi udara internal yang menyegel rongga cakram, meniadakan gaya dorong aksial, dan mendinginkan casing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri tiga fungsi utama SAS: pendinginan jalur panas, purge rongga cakram, dan penyeimbangan gaya aksial.</p>
  <h4>Poin bahasan</h4>
  <p>Hingga 15–22% udara yang dikompresi tidak melewati ruang bakar melainkan diarahkan ke Secondary Air System (SAS). Selain mendinginkan airfoil sudu (Bab 9), SAS: (1) menciptakan tekanan balik di rongga cakram agar gaya dorong aksial netto pada thrust bearing tetap kecil dan stabil, (2) menyegel rim seal agar gas panas tidak masuk ke wheelspace, dan (3) mendinginkan dinding casing luar agar bentuknya tetap bulat seragam [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi aliran SAS (%); beda tekanan balance piston/disk (kPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau seluruh sensor suhu dan tekanan rongga SAS pada setiap uji kinerja; setiap perubahan drastis menandakan kerusakan labirin internal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin gas heavy-duty modern menggunakan saluran bor langsung di sepanjang poros atau pipa eksternal berinsulasi menuju seksi belakang guna memastikan suhu udara SAS tetap terkendali. Latihan: sebutkan konsekuensi bila seal labirin balance piston aus melampaui batas (aliran udara SAS melonjak membuang efisiensi dan gaya dorong aksial bergeser membebani thrust bearing).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung jaringan aliran kompleks 1D internal cooling.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep balance piston turbin uap (Bab 7 Buku 74) ke konstruksi rotor turbin gas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup atau mengecilkan katup udara pendingin eksternal secara manual demi menghemat udara saat suhu wheelspace mendekati batas atas.</p>
  </details>
  <details>
  <summary><h3>D. Ventilasi Enclosure dan Sistem Deteksi Kebakaran Gas</h3></summary>
  <p><strong>Catatan:</strong> Membahas ruang kedap suara (acoustic enclosure) penutup mesin yang menampung potensi kebocoran gas bahan bakar dan panas radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pentingnya laju ventilasi enclosure kontinu serta interlock detektor gas (LEL) dan sistem pemadam CO2/FM-200.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin gas hampir selalu dipasang di dalam kotak peredam suara (acoustic enclosure) untuk meredam kebisingan di bawah 85 dB(A). Karena pipa bahan bakar gas bertekanan tinggi dan permukaan 500 °C berada di dalam kotak tertutup ini, ventilasi paksa kipas ganda wajib menjaga aliran udara kontinu (tekanan sedikit negatif atau positif terkendali sesuai klasifikasi zona) sehingga kebocoran gas kecil tidak terakumulasi. Detektor gas (LEL), detektor api optik, dan sistem pemadam otomatis (CO2 / gas bersih / water mist) wajib terpasang penuh [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju pergantian udara enclosure (air changes per hour); ambang alarm gas LEL (biasanya 10–20% LEL alarm, 25–40% LEL trip).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pintu enclosure tertutup rapat saat operasi normal agar arah ventilasi dan konsentrasi gas pemadam tetap efektif jika terjadi pelepasan darurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila satu kipas ventilasi enclosure mati saat beban penuh, suhu udara di dalam kotak melesat di atas batas instrumen (bahkan memicu trip panas), dan kipas cadangan (standby) wajib langsung menyala otomatis. Latihan: sebutkan tindakan otomatis bila sensor gas mendeteksi 40% LEL di dalam enclosure (trip mesin, tutup katup isolasi gas utama di luar enclosure, dan matikan/atur damper sesuai prosedur keselamatan kebakaran).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang dimensi pipa nozel sistem pemadam CO2 secara hidraulik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi standar keselamatan fasilitas API 616 pada Bab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka pintu enclosure saat mesin beroperasi penuh dengan alasan mendinginkan ruangan yang justru merusak efektivitas pemadam dan membahayakan pendengaran.</p>
  </details>
  <details>
  <summary><h3>E. Arsitektur Suplai Oli Redundan dan Baterai Darurat</h3></summary>
  <p><strong>Catatan:</strong> Memastikan aliran pelumas tetap mengalir selama masa coast-down poros ketika listrik pembangkit padam total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi pompa oli utama, bantu AC, dan darurat DC pada turbin gas.</p>
  <h4>Poin bahasan</h4>
  <p>Sama seperti turbin uap, rotor turbin gas yang berputar ribuan rpm membutuhkan pelumasan tanpa putus saat berhenti darurat (blackout). Sistem memiliki pompa utama (poros/AC), pompa bantu AC (untuk pre-lube start-up dan cadangan), serta pompa darurat DC bertenaga bank baterai yang otomatis hidup jika tekanan header jatuh di bawah ambang aman selama poros masih berputar [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu otonomi baterai DC (lazim ≥ 30–60 menit untuk coast-down penuh); ambang tekanan cut-in pompa cadangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji periodik auto-start pompa bantu AC dan DC serta periksa kapasitas baterai agar siap bekerja seketika saat blackout.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada turbin aero-derivative, poros gas generator dapat berhenti dalam beberapa menit tetapi tetap memiliki panas rendaman (soak-back) ekstrem; oleh sebab itu post-lube pump wajib tetap mengalir selama 15–30 menit sesudah poros berhenti untuk mencegah oli mendidih (coking) di dalam bantalan panas. Latihan: sebutkan dampak jika pompa post-lube gagal menyala setelah trip beban penuh (kerak karbon merusak bantalan gelinding panas).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengisian baterai rectifier/UPS listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prosedur cooldown (Bab 15.E) dengan keandalan pelumasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji fungsi pompa DC dengan asumsi listrik pabrik tidak pernah padam total.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kontrol Kecepatan, Proteksi Overspeed, Surveillansi Suhu Gas Buang, dan Vibrasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan otak elektronik pengatur dan penjaga keselamatan turbin gas: logika kontrol multi-loop, proteksi overspeed independen, pengendalian EGT, dan pemantauan vibrasi.</p>
  <details>
  <summary><h3>A. Arsitektur Kontrol Multi-Loop: Low-Value Select (Speed, Load, Temp, Accel)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kontroler digital memilih perintah bahan bakar terkecil dari empat loop pengatur demi menjaga seluruh batas aman secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi logika minimum-select (low-value gate) pada kontroler bahan bakar turbin gas.</p>
  <h4>Poin bahasan</h4>
  <p>Sebuah turbin gas tidak boleh hanya dikendalikan oleh satu loop kecepatan saja. Kontroler digital modern menjalankan beberapa loop secara paralel: (1) speed/load control, (2) temperature control (membatasi EGT/TIT maksimum), (3) acceleration control (mencegah lonjakan bahan bakar/surge saat start-up), dan (4) minimum fuel/deceleration limit (mencegah api padam saat beban turun cepat). Output keempat loop masuk ke gerbang pemilih nilai terkecil (low-value select) sehingga batas paling ketat selalu menang otomatis [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal perintah bahan bakar (Fuel Stroke Reference / FSR, 0–100%); loop aktif (Speed, Temp, Accel, Manual).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri loop mana yang sedang aktif memegang kendali: saat start-up umumnya acceleration control; saat beban parsial speed/load control; saat cuaca panas atau beban penuh temperature control.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di siang hari terik, operator memerintahkan beban 40 MW lewat speed/load control (FSR diminta = 82%), tetapi suhu EGT telah menyentuh batas aman 605 °C sehingga temperature control hanya mengizinkan FSR = 74%. Gerbang low-value select memilih 74% untuk melindungi sudu turbin agar tidak meleleh. Latihan: sebutkan dampak bila loop temperature control dinonaktifkan (mesin memaksakan daya 40 MW dengan melampaui batas suhu logam dan merusak jalur gas panas).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman detail fungsi transfer PID di dalam kontroler OEM.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas fisik EGT (Bab 13.E) dengan sistem regulasi bahan bakar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan mode temperature control dengan gangguan mesin padahal itu adalah fitur proteksi termal normal pada beban dasar.</p>
  </details>
  <details>
  <summary><h3>B. Proteksi Overspeed Independen (GG dan PT)</h3></summary>
  <p><strong>Catatan:</strong> Membahas sistem pemutus bahan bakar secepat kilat yang terpisah dari kontroler normal guna menahan lonjakan putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan proteksi overspeed elektronik 2oo3 pada poros gas generator maupun poros free power turbine.</p>
  <h4>Poin bahasan</h4>
  <p>Sesuai API 616 [S4], proteksi overspeed harus independen sepenuhnya dari governor normal dengan logika voting 2-out-of-3 (2oo3) dari tiga sensor pickup magnetik khusus. Ambang trip umumnya disetel pada ~108–112% dari kecepatan maksimum kontinu (dengan trip darurat terpisah jika ada). Pada turbin two-shaft, baik poros gas generator maupun poros power turbine masing-masing memiliki sirkuit proteksi overspeed tersendiri [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik trip overspeed (lazim 108–112% rpm); waktu respons total katup shut-off (≤ 100–200 ms).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji simulasi elektronik overspeed dan uji kebebasan gerak (stroke test) katup penutup cepat bahan bakar sesuai jadwal pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena katup shut-off gas memiliki aktuator pegas balik cepat yang dikendalikan solenoid dump trip, kehilangan arus listrik langsung menutup rapat pasokan bahan bakar dalam di bawah 0,15 detik (fail-safe close). Latihan: sebutkan mengapa katup shut-off darurat dipasang seri dengan katup kontrol bahan bakar utama (memberikan proteksi ganda bila katup pengatur macet terbuka).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi integritas keamanan SIL-3 secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan dinamika load rejection di Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan satu kanal sensor kecepatan rusak tanpa mengembalikan ke status proteksi penuh dalam batas waktu toleransi.</p>
  </details>
  <details>
  <summary><h3>C. Pengawasan Vibrasi: Probe Jarak Poros vs Akselerometer Casing</h3></summary>
  <p><strong>Catatan:</strong> Membedakan alat ukur vibrasi yang sesuai untuk bantalan jurnal (heavy-duty) vs bantalan gelinding (aero-derivative).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sensor vibrasi tepat (eddy-current proximity probe vs accelerometer/velocity pickup) berdasarkan tipe bantalan mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin heavy-duty dengan bantalan jurnal menggunakan probe proximity (eddy-current) berpasangan X–Y untuk mengukur gerak relatif poros terhadap bantalan (dalam μm peak-to-peak), dilengkapi pengukuran posisi aksial. Sebaliknya, turbin aero-derivative dengan bantalan gelinding kaku memiliki perpindahan poros relatif sangat kecil sehingga menggunakan akselerometer casing (dalam mm/s rms atau g) untuk menangkap getaran frekuensi tinggi bantalan dan ketidakseimbangan [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vibrasi relatif poros s_pp (μm pp); kecepatan vibrasi casing v_rms (mm/s rms); standar evaluasi ISO 20816-2/4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pencatatan garis dasar (baseline spectrum) saat komisioning baru. Lonjakan tajam amplitudo 1×N mengindikasikan unbalance/bent shaft; frekuensi subsinkron (~0,45×N) mengindikasikan oil whirl; harmonik tinggi mengindikasikan kerusakan bantalan gelinding atau klonggaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesin heavy-duty 3.000 rpm, alarm vibrasi poros biasanya disetel sekitar 100–125 μm pp dan trip di sekitar 150–200 μm pp. Pada aero-derivative, alarm casing berkisar 6–8 mm/s rms dan trip sekitar 10–12 mm/s rms (selalu ikuti nilai resmi OEM). Latihan: sebutkan satu penyebab kenaikan tiba-tiba vibrasi 1×N saat beban jalan normal tanpa riwayat rubbing (kehilangan satu kepingan kecil/debris dari sudu atau patahnya shroud/lacing).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode balancing lapangan multi-bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi pemantauan kesehatan mekanis bantalan di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai probe proximity saja untuk memantau kesehatan elemen gelinding bola/rol pada turbin aero-derivative.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Suhu Gas Buang Lebih (Over-Temperature Trip) dan Spread Trip</h3></summary>
  <p><strong>Catatan:</strong> Membahas lapis terakhir penjaga komponen panas bila sistem pengendalian bahan bakar gagal membatasi suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan alarm bias suhu akibat beban berlebih dari alarm spread akibat ketidakseimbangan pembakaran.</p>
  <h4>Poin bahasan</h4>
  <p>Di atas kontroler temperature control normal, terdapat lapis trip independen untuk suhu gas buang rata-rata (EGT over-temperature, umumnya +15–30 °C di atas batas alarm) dan batas spread ekstrem (EGT spread trip). Selain itu, jika terjadi kegagalan sistem yang memicu lonjakan suhu sangat cepat saat start-up (hot start), trip otomatis langsung menutup bahan bakar guna menyelamatkan NGV dan sudu turbin [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin EGT alarm vs trip (°C); ambang EGT spread alarm vs trip (°C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Atur logika penolakan sensor rusak (bad-quality thermocouple rejection) agar satu kabel termokopel putus tidak memicu trip palsu, namun tetap berikan alarm operator untuk segera diperbaiki.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 2 termokopel di sektor berdekatan mencatat kenaikan suhu serempak hingga melampaui batas spread trip (misalnya &gt; 100 °C selama &gt; 10 detik), hal tersebut mengonfirmasi kondisi bakar tidak merata berbahaya dan mesin diputus otomatis. Latihan: sebutkan tindakan operator segera setelah terjadi trip EGT spread tinggi (lakukan inspeksi borescope ruang bakar sebelum mencoba restart berulang).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi fisik konektor termokopel mineral insulated.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan pembacaan EGT rake dari Bab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan nilai setpoint trip EGT hanya untuk mengatasi alarm gangguan tanpa memeriksa akar masalah fouling atau kerusakan nosel.</p>
  </details>
  <details>
  <summary><h3>E. Sistem Deteksi Partikel Logam (Magnetic Chip Detector) dan Trending Kinerja</h3></summary>
  <p><strong>Catatan:</strong> Membahas instrumen pemantau keausan dini pada bantalan gelinding dan evaluasi penurunan kinerja berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi chip detector magnetik dan tren parameter ISO terkoreksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pada turbin aero-derivative yang memakai bantalan gelinding dan gearbox, setiap saluran drainase oli dilengkapi magnetic chip detector yang menarik serpihan besi halus akibat pengelupasan awal (spalling) lintasan bantalan sebelum terjadi kehancuran fatal. Di tingkat pabrik, pemantauan tren parameter terkoreksi ISO (daya, efisiensi kompresor, EGT, dan heat rate) membantu merencanakan jadwal pencucian dan perbaikan secara prediktif [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter tren: corrected power, corrected airflow, corrected EGT, Δp filter, jumlah serpihan chip.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat data kondisi tunak mingguan lalu koreksi ke kondisi ISO. Periksa chip detector pada tiap inspeksi terjadwal; partikel halus abu-abu kecil (fuzz) lazim normal, tetapi serpihan pelat berkilau menandakan keausan aktif parah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila tren daya terkoreksi turun 3% disertai kenaikan EGT 12 °C pada kondisi beban sama dan parameter chip bersih, masalah paling mungkin ialah fouling kompresor yang dapat dipulihkan lewat offline crank wash. Latihan: sebutkan perbedaan tanda visual antara chip normal (fuzz halus) vs bahaya (serpihan serpih/flakes keras).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model kecerdasan buatan predictive analytics cloud.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penutup menuju strategi pemeliharaan di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan pembacaan daya mentah antar-musim tanpa mengoreksi perubahan suhu ambien.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemeliharaan Jalur Gas Panas (HGPI), Borescope, Pencucian Kompresor, dan Uji Penerimaan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum pemeliharaan praktis dan verifikasi akhir turbin gas: inspeksi borescope, interval overhaul berbasis EOH, pencucian kompresor, dan uji penerimaan kinerja ISO 2314 / ASME PTC 22.</p>
  <details>
  <summary><h3>A. Konsep Equivalent Operating Hours (EOH) dan Interval Overhaul</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara pabrikan menghitung umur kelelahan mesin dengan menggabungkan jam jalan normal dan penalti jumlah start–stop serta trip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total EOH tahunan untuk menentukan jadwal CI, HGPI, dan Major Overhaul.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen jalur gas panas menua bukan hanya akibat lamanya jam berjalan (creep dan oksidasi), tetapi terutama akibat kejut termal saat start–stop dan trip beban penuh (low-cycle thermal fatigue). Karena itu jadwal perawatan dihitung memakai Equivalent Operating Hours: EOH = OH_base + (n_start × F_start) + (n_trip × F_trip) + (OH_peak × F_peak). Siklus inspeksi lazim dibagi menjadi Combustion Inspection (CI, ~8.000–12.000 EOH), Hot Gas Path Inspection (HGPI, ~24.000–32.000 EOH), dan Major Overhaul (~48.000–64.000 EOH) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jam operasi aktual OH; jumlah start n_start dan trip n_trip; faktor penalti F_start (lazim 10–20 EOH/start) dan F_trip (lazim 50–100+ EOH/trip).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung EOH kumulatif bulanan untuk memproyeksikan tanggal overhaul jauh sebelumnya sehingga pemesanan suku cadang jalur gas panas (long-lead items) tidak terlambat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin gas beroperasi 7.000 jam setahun dengan 40 start normal (F_start = 15 EOH), 2 trip beban penuh (F_trip = 80 EOH), dan 0 jam peak. Total EOH tahunannya = 7.000 + (40×15) + (2×80) = 7.000 + 600 + 160 = 7.760 EOH. Latihan: hitung tambahan EOH jika terjadi 100 start/tahun pada unit peaking (+1.500 EOH dibanding operasi kontinu).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka tepat faktor penalti F_start dan F_trip wajib mengikuti manual OEM masing-masing model mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan dampak operasional mode peak firing (Bab 14.E) dan trip darurat (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan overhaul hanya memakai jam kalender jam jalan mentah tanpa memasukkan penalti jumlah start–stop dan trip.</p>
  </details>
  <details>
  <summary><h3>B. Inspeksi Borescope: Titik Akses dan Evaluasi Cacat Jalur Gas Panas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemeriksaan visual internal tanpa harus membuka casing mesin dengan kamera serat optik fleksibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merencanakan area wajib inspeksi borescope beserta kategori tingkat keparahan temuannya.</p>
  <h4>Poin bahasan</h4>
  <p>Lubang akses borescope tersedia pada casing kompresor, ruang bakar, NGV, dan turbin untuk memasukkan kamera video fleksibel beresolusi tinggi saat mesin dingin. Inspeksi ini memeriksa: (1) FOD dan fouling tingkat 1–akhir kompresor, (2) retak, hot spot, dan kelupasan TBC pada liner/transition piece, serta (3) retak, oksidasi, dan hilangnya TBC pada NGV dan sudu jalan turbin [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas cacat repairable vs rejectable (mm); frekuensi inspeksi (lazim setiap 4.000–8.000 jam atau pasca-trip ekstrem).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemotretan digital terarsip pada setiap bilah bernomor urut (mark index #1) agar laju pertumbuhan retak atau pengelupasan TBC dapat dibandingkan secara presisi antar-periode inspeksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penemuan retak melintang 4 mm di permukaan TBC tipis yang belum menembus logam substrat dapat dicatat dan dipantau ulang 2.000 jam kemudian, sedangkan ditemukannya tepi sudu jalan gompal atau kepingan logam di diffuser langsung menghentikan restart hingga perbaikan dilakukan. Latihan: sebutkan syarat suhu casing sebelum kamera borescope boleh dimasukkan (umumnya di bawah ~60–80 °C agar serat optik tidak rusak).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat keras optik borescope video 3D stereo.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi gejala kerusakan dari EGT spread (Bab 13.E) dan vibrasi (Bab 17.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pencatatan posisi nomor bilah (indexing) sehingga sulit menentukan apakah retak di foto baru adalah retak lama atau retak baru.</p>
  </details>
  <details>
  <summary><h3>C. Pencucian Kompresor: Online Wash vs Offline Crank Wash</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prosedur teknis pembersihan kerak fouling sudu kompresor untuk memulihkan daya dan efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tujuan, kondisi kecepatan, dan pemilihan cairan pembersih pada online vs offline wash.</p>
  <h4>Poin bahasan</h4>
  <p>Online wash menyemprotkan air demin (atau sedikit deterjen khusus) saat turbin beroperasi beban penuh untuk menahan laju penumpukan kotoran di tingkat 1–3; tidak dapat membersihkan tingkat belakang karena air langsung menguap. Offline crank wash dilakukan saat mesin dingin (casing di bawah 65 °C) dan diputar perlahan oleh motor starter (~15–25% rpm) menggunakan larutan pembersih biodegradabel yang diikuti pembilasan air demin bersih (rinse) dan pengeringan udara, mampu memulihkan 90–100% kehilangan daya akibat fouling [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu maksimum logam saat offline wash (di bawah 60–65 °C); waktu perendaman (soak time, 15–30 menit); batas konduktivitas air bilas keluar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan offline wash: dinginkan mesin → buka saluran drainase casing bawah → semprot larutan pembersih → rendam (soak) → bilas dengan air demin berulang kali hingga air drainase jernih dan konduktivitas rendah → keringkan (spin dry) → pasang ulang drainase sebelum restart.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah 3.000 jam operasi kawasan industri, daya terkoreksi turun 4,5%. Pelaksanaan offline crank wash dengan air bilas demin berhasil memulihkan 4,1% daya (hanya 0,4% sisa penurunan permanen akibat erosi). Latihan: sebutkan mengapa seluruh drainase casing dan pipa sensor tekanan wajib diisolasi atau dibuka dengan tepat saat offline wash (mencegah air sabun masuk merusak pemancar tekanan atau menggenang di dasar ruang bakar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang formulasi kimia deterjen pembersih kompresor.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung mengatasi fenomena fouling pada Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan offline crank wash pada casing panas (&gt; 100 °C) yang dapat menimbulkan kejutan termal dan meretakkan casing atau sudu.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian Penerimaan Kinerja (ISO 2314 &amp; ASME PTC 22)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan standar uji lapangan untuk memverifikasi garansi daya, Heat Rate, dan emisi turbin gas baru maupun pasca-overhaul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan koreksi kondisi uji ambien ke kondisi standar ISO guna menilai lulus/tidaknya garansi.</p>
  <h4>Poin bahasan</h4>
  <p>Pengujian penerimaan kinerja turbin gas diatur oleh ISO 2314:2009 [S3] atau ASME PTC 22. Karena suhu, tekanan atmosfer, kelembapan, dan nilai kalor bahan bakar (LHV) saat uji di situs berbeda dari kontrak ISO, hasil pengukuran mentah wajib dikoreksi menggunakan kurva pabrikan resmi. Sebelum uji dimulai, lakukan pembersihan kompresor (offline wash) dan pastikan semua katup bleed dalam posisi tertutup rapat normal [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya terkoreksi P_corr; Heat Rate terkoreksi HR_corr (kJ/kWh); ketidakpastian pengukuran U_95 (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan mesin mencapai kestabilan termal penuh (steady-state ≥ 60–90 menit). Rekam aliran bahan bakar (mass flow + analisis kromatografi gas untuk LHV), daya listrik di terminal generator, suhu/tekanan/RH ambien, dan Δp inlet/exhaust, lalu terapkan faktor koreksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin gas berdaya garansi 40,0 MW (ISO) diuji pada suhu panas 32 °C sehingga menghasilkan daya mentah terukur 35,2 MW. Karena faktor koreksi suhu ambien dan kelembapan menaikkan daya uji sebesar 1,142, maka daya terkoreksinya adalah P_corr = 35,2 × 1,142 ≈ 40,20 MW (lulus garansi!). Latihan: sebutkan dampak bila komposisi gas alam saat uji berbeda LHV-nya namun tetap dihitung dengan LHV katalog (perhitungan Heat Rate salah besar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus statistik propagasi ketidakpastian instrumen secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus verifikasi spesifikasi mesin yang dimulai dari ISO 3977-2 pada Bab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaksanakan uji penerimaan kinerja tepat sebelum pencucian kompresor pada mesin yang sudah kotor berbulan-bulan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Operasi Aman dan Ringkasan Arsitektur Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menyintesiskan praktik terbaik keselamatan mekanis dan keandalan operasi sepanjang siklus hidup mesin turbin gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum lima pilar pengendalian risiko mekanis utama dalam mengoperasikan turbin gas.</p>
  <h4>Poin bahasan</h4>
  <p>Keandalan jangka panjang turbin gas bertumpu pada lima pilar disiplin mesin: (1) kualitas udara masuk bersih dan terkawal dP filter, (2) kestabilan bahan bakar dan pencegahan pulsa pembakaran DLN, (3) perlindungan jalur gas panas melalui pendinginan aktif dan TBC yang utuh, (4) sistem pelumasan, perapat bantalan, dan redundansi pompa DC tanpa kompromi, serta (5) proteksi overspeed, purge, EGT spread, dan vibrasi yang teruji berkala [S1] [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar parameter inti operasi: N_GG/PT, EGT/spread, PR, p_03, suhu wheelspace, vibrasi, dP filter, tekanan oli.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadikan lima pilar sebagai daftar periksa audit operasional bulanan dan tinjauan kesiapan start-up (pre-start readiness review).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit operasional rutin yang disiplin menjaga kebersihan filter, mendeteksi dini anomali EGT spread, dan mematuhi cooldown turning gear secara konsisten dapat menaikkan ketersediaan (availability) unit turbin gas melampaui 96–98%. Latihan: sebutkan urutan tindakan pengamatan paling kritis saat terjadi trip mendadak (identifikasi pemicu trip pertama/first-out alarm, pastikan katup bahan bakar tertutup dan pompa post-lube aktif, lalu catat waktu coast-down).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manajemen bisnis pembangkit atau perdagangan listrik pasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian bahasan Blueprint Buku 75 dari kompresor hingga pemeliharaan akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan restart ulang berulang kali (repeated restart attempts) pasca-trip tanpa terlebih dahulu mengidentifikasi dan menyelesaikan alarm first-out.</p>
  </details>
</details>
