<h1>Dingin untuk Industri: Ammonia, Cold Storage, dan Blast Freezing</h1>

<p><strong>Identitas Volume:</strong> Blueprint Buku 55 — Bidang 02. TEKNIK MESIN / Cabang 03. Konversi Energi dan Termofluida / Rumpun Refrigerasi dan Tata Udara. Jumlah struktur: <strong>19 bab, 97 subbab</strong>.</p>
<p><strong>Batas Cakupan:</strong> Volume ini berfokus pada refrigerasi industri berbasis amonia (R-717), konfigurasi dua tingkat dan kaskade NH3/CO2, sirkulasi ulang pompa (<em>overfeed</em>), perancangan <em>cold storage</em> (<em>chill</em>, <em>freeze</em>, <em>deep-freeze</em>), perhitungan beban pendinginan, isolasi dan proteksi <em>frost heave</em>, pembekuan cepat (<em>blast freezing</em> dan <em>IQF</em>), produksi es industri, rantai dingin pangan dan farmasi, keselamatan ruang mesin sesuai standar ANSI/IIAR dan ASHRAE, pengantar otomasi kontrol, serta audit energi. Volume ini tidak mengulang penurunan dasar siklus Carnot/Rankine dari Buku 49–50 dan tidak menggantikan buku pemrograman PLC mendalam.</p>

<h2>Daftar Bab Buku 55</h2>
<ol>
  <li>Bab 1: Peta Sistem Refrigerasi Industri dan Kedudukan Buku 55</li>
  <li>Bab 2: Karakteristik Termodinamika dan Klasifikasi Keamanan Amonia (R-717)</li>
  <li>Bab 3: Siklus Kompresi Uap Satu Tingkat, Dua Tingkat, dan Booster pada Suhu Rendah</li>
  <li>Bab 4: Sistem Kaskade NH3/CO2 untuk Pembekuan Suhu Sangat Rendah</li>
  <li>Bab 5: Sirkulasi Ulang Cairan Amonia (Pump-Recirculated Overfeed)</li>
  <li>Bab 6: Bejana Tekan, Intercooler, Surge Drum, dan Pemisahan Minyak</li>
  <li>Bab 7: Kompresor Ulir Industri, Katup Geser, dan Manajemen Oli</li>
  <li>Bab 8: Kondensor Evaporatif dan Pengelolaan Tekanan Kondensasi</li>
  <li>Bab 9: Evaporator Industri, Pemilihan Fin Pitch, dan Metode Defrost Gas Panas</li>
  <li>Bab 10: Perpipaan Amonia, Penurunan Tekanan, dan Pengendalian Liquid Hammer</li>
  <li>Bab 11: Perancangan Cold Storage: Zona Chill, Freeze, dan Deep-Freeze</li>
  <li>Bab 12: Perhitungan Beban Pendinginan Ruang Dingin Industri</li>
  <li>Bab 13: Isolasi Termal, Penghalang Uap, dan Perlindungan Heave Lantai</li>
  <li>Bab 14: Blast Freezing, Terowongan Pembekuan, dan Teknologi IQF</li>
  <li>Bab 15: Produksi Es Industri: Es Keping (Flake), Es Balok (Block), dan Penyimpanan Es</li>
  <li>Bab 16: Rantai Dingin Pangan dan Farmasi: Ikan, Daging, Susu, dan Produk Biologis</li>
  <li>Bab 17: Ruang Mesin, Ventilasi Darurat, Deteksi Kebocoran, dan Katup Pelepas Tekanan</li>
  <li>Bab 18: Kontrol Otomasi Industri, Instrumentasi, dan Prosedur Operasi Aman</li>
  <li>Bab 19: Audit Energi, Pemeliharaan Prediktif, dan Sintesis Keputusan Pabrik Pendingin</li>
</ol>

<details>
<summary><h2>Bab 1: Peta Sistem Refrigerasi Industri dan Kedudukan Buku 55</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan ruang lingkup refrigerasi industri berbasis amonia (R-717), gudang beku, dan pembekuan cepat serta memisahkan batas cakupan dari volume dasar refrigerasi sebelumnya (Stoecker (1998); ANSI/IIAR 2-2021).</p>
  <details>
  <summary><h3>A. Skala kapasitas, beban suhu, dan ciri instalasi refrigerasi industri</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan sistem refrigerasi industri pada rentang daya pendinginan dan temperatur evaporasi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan parameter kapasitas, arsitektur distribusi fluida, dan tuntutan keandalan sistem pendingin industri terhadap sistem komersial ringan (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Rentang beban 100 kW hingga puluhan MW; evaporasi −45°C hingga +5°C; operasi kontinu 24/7; sentralisasi ruang mesin dengan banyak ruang evaporator.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q̇</em><sub>evap</sub> = kapasitas pendinginan (kW atau TR, 1 TR = 3,517 kW); <em>T</em><sub>evap</sub> = temperatur evaporasi (°C); COP = koefisien prestasi (−); <em>f</em><sub>load</sub> = faktor beban (−).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan kapasitas dari ton refrigerasi ke kilowatt memakai <em>Q̇</em><sub>kW</sub> = <em>Q̇</em><sub>TR</sub> × 3,517, lalu hitung daya kompresor kasar <em>Ẇ</em><sub>comp</sub> = <em>Q̇</em><sub>evap</sub>/COP. Klasifikasikan pabrik sebagai chill, freeze, atau deep-freeze menurut <em>T</em><sub>evap</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik pengolahan ikan memerlukan 150 TR pada <em>T</em><sub>evap</sub> = −35°C. Kapasitas termalnya 150 × 3,517 = 527,55 kW. Bila COP sistem dua tingkat sebesar 1,90, daya kompresor diperkirakan 527,55/1,90 ≈ 277,66 kW. Latihan: hitung kapasitas kW dan daya listrik kasar untuk gudang beku 80 TR dengan COP = 2,15.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan peralatan HVAC kenyamanan bangunan (Buku 49–54) ataupun detail tata letak arsitektural pabrik secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi klasifikasi beban untuk Bab 3, Bab 11, dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai COP sistem komersial suhu tinggi (+5°C) dengan sistem beku industri (−35°C), sehingga estimasi daya kompresor meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Alasan teknis dan ekonomi dominasi amonia (R-717) di industri besar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan termodinamika, biaya refrigeran, dan jejak lingkungan amonia pada kapasitas besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis rasio entalpi penguapan, biaya pengisian muatan besar, dan dampak lingkungan GWP/ODP R-717 (Stoecker (1998); ISO 817:2024).</p>
  <h4>Poin bahasan</h4><p>Entalpi penguapan tinggi (~1.300 kJ/kg pada −10°C); massa molar 17,03 g/mol; ODP = 0 dan GWP ≈ 0; toleransi tinggi terhadap kandungan air terbatas dibanding HFC; biaya refrigeran per kg rendah.</p>
  <h4>Definisi &amp; notasi</h4><p><em>h</em><sub>fg</sub> = entalpi penguapan (kJ/kg); <em>ṁ</em><sub>ref</sub> = laju alir massa refrigeran (kg/s); <em>M</em> = massa molar (g/mol); ODP/GWP = indeks perusakan ozon/pemanasan global (−).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan laju alir massa refrigeran untuk beban yang sama melalui <em>ṁ</em><sub>ref</sub> = <em>Q̇</em><sub>evap</sub>/Δ<em>h</em><sub>evap</sub>. Nilai Δ<em>h</em><sub>evap</sub> tinggi menghasilkan laju massa dan ukuran pipa cairan lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk beban 500 kW dengan efek refrigerasi bersih Δ<em>h</em><sub>evap</sub> = 1.150 kJ/kg (R-717) vs 160 kJ/kg (refrigeran sintetis ilustratif), laju massa R-717 = 500/1.150 ≈ 0,435 kg/s, sedangkan refrigeran pembanding = 500/160 = 3,125 kg/s (sekitar 7,19× lebih besar). Latihan: hitung laju massa R-717 untuk beban 320 kW bila Δ<em>h</em><sub>evap</sub> = 1.180 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan siklus refrigeran sintetis HFO/HFC secara menyeluruh; perbandingan terbatas pada metrik aliran massa dasar.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke kajian sifat termodinamika dan klasifikasi B2L pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Hanya menilai efisiensi dari COP tanpa mempertimbangkan laju massa, daya pompa, dan biaya pengisian ribuan kilogram refrigeran.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan arsitektur sistem ekspansi langsung, flooded, dan sirkulasi pompa</h3></summary>
  <p><strong>Catatan:</strong> Memberikan peta cepat tiga konfigurasi pasokan cairan ke evaporator industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan mekanisme distribusi cairan DX, <em>gravity flooded</em>, dan <em>pump-recirculated overfeed</em> berdasarkan ukuran instalasi (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Ekspansi langsung (superheat di keluaran evaporator); <em>flooded</em> dengan <em>surge drum</em> gravitasi; <em>overfeed</em> dengan pompa refrigeran dan rasio sirkulasi <em>n</em> > 1.</p>
  <h4>Definisi &amp; notasi</h4><p><em>n</em> = rasio sirkulasi ulang (−) = <em>ṁ</em><sub>total</sub>/<em>ṁ</em><sub>evap</sub>; <em>x</em> = kualitas uap keluar evaporator (−); DX = ekspansi langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan laju sirkulasi pompa melalui <em>ṁ</em><sub>pump</sub> = <em>n</em> · <em>ṁ</em><sub>evap</sub> dengan <em>n</em> lazim 3–4 untuk amonia. Bandingkan kemudahan pemisahan minyak dan kestabilan suhu antar-zona.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika evaporator menguapkan 0,25 kg/s R-717 pada sistem <em>overfeed</em> dengan rasio sirkulasi <em>n</em> = 3,5, pompa wajib menyuplai 0,25 × 3,5 = 0,875 kg/s (kualitas uap keluar ≈ 1/3,5 ≈ 0,286). Latihan: hitung laju alir pompa dan kualitas uap keluar bila <em>ṁ</em><sub>evap</sub> = 0,40 kg/s dan <em>n</em> = 4,0.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan rugi gesekan pipa dan NPSH pompa diuraikan pada Bab 5 dan Bab 10, bukan pada peta pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan awal sebelum pendalaman sirkulasi pompa pada Bab 5 dan bejana tekan pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan evaporator industri R-717 multi-ruang selalu memakai katup ekspansi termostatik seperti unit AC split.</p>
  </details>
  <details>
  <summary><h3>D. Peran standar keselamatan internasional: ANSI/IIAR, ASHRAE, dan ISO</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hierarki standar desain, pemeliharaan, dan klasifikasi bahaya sistem amonia tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan ruang lingkup ANSI/IIAR 2-2021, IIAR 6-2025, IIAR 7-2025, ASHRAE 15-2024, ASHRAE 34-2024, dan ISO 817:2024 (ANSI/IIAR 2-2021; ANSI/ASHRAE Standard 15-2024).</p>
  <h4>Poin bahasan</h4><p>IIAR 2 (desain sistem tertutup R-717); IIAR 6 (inspeksi, pengujian, pemeliharaan); IIAR 7 (prosedur operasi); ASHRAE 15 &amp; ISO 5149 (keselamatan umum); ASHRAE 34 &amp; ISO 817 (klasifikasi toksisitas/flamabilitas).</p>
  <h4>Definisi &amp; notasi</h4><p>B2L = kelas toksisitas tinggi dan flamabilitas rendah; LFL = batas bawah nyala (%); IDLH = konsentrasi langsung berbahaya bagi jiwa dan kesehatan (ppm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan jenis aktivitas rekayasa dengan dokumen acuannya: desain mekanikal → IIAR 2; ITM rutin → IIAR 6; SOP operasi → IIAR 7; klasifikasi refrigeran → ASHRAE 34/ISO 817.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam audit pabrik berisi 4.500 kg R-717, pembagian tugas melibatkan 3 kelompok dokumen: desain perpipaan/ruang mesin (100% acuan IIAR 2-2021), jadwal inspeksi tahunan PRV (IIAR 6-2025), dan SOP <em>pump-down</em> (IIAR 7-2025). Latihan: tentukan standar utama yang dirujuk saat menyusun SOP isolasi kebocoran amonia.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat teks penuh peraturan lokal negara tertentu; penerapan nasional wajib disesuaikan dengan regulasi K3 yurisdiksi setempat.</p>
  <h4>Keterkaitan</h4><p>Diterapkan secara teknis pada Bab 17 (ruang mesin &amp; PRV) dan Bab 18 (prosedur operasi).</p>
  <h4>Kesalahan umum</h4><p>Merujuk ASHRAE 15 secara tunggal untuk detail konstruksi R-717 tanpa memeriksa persyaratan khusus ANSI/IIAR 2-2021.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan Buku 55 terhadap volume refrigerasi dan termodinamika tetangga</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan pagar topik tegas agar tidak mengulang materi Buku 49–54 maupun modul PLC khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan porsi materi Buku 55 (amonia, <em>cold storage</em>, <em>blast freezing</em>, es industri, rantai dingin) dari buku tetangga (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Tidak mengulang penurunan dasar siklus Carnot/Rankine (Buku 49–50) atau pemrograman PLC mendalam (Bidang 04/08); fokus pada rekayasa pabrik dingin industri R-717.</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan = pembagian bab per domain bahasan; antarmuka = parameter serah terima antara Buku 55 dan buku lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung proporsi bab: kelompokkan 19 bab Buku 55 ke dalam 4 blok (fondasi &amp; siklus 4 bab; peralatan &amp; perpipaan 6 bab; cold storage, blast freezing, es &amp; rantai dingin 6 bab; keselamatan, kontrol &amp; audit 3 bab).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 19 bab Buku 55, sebanyak 4 bab (21,1%) membahas fondasi/siklus multi-tingkat, 6 bab (31,6%) peralatan &amp; sirkulasi, 6 bab (31,6%) aplikasi beban/rantai dingin, dan 3 bab (15,8%) keselamatan, kontrol pengantar, serta audit energi (total 19 bab = 100%). Latihan: identifikasi dua parameter antarmuka antara Buku 55 dan buku pemrograman PLC.</p>
  <h4>Batas Cakupan</h4><p>Bila pembaca membutuhkan perancangan sirkuit kontrol digital PLC secara penuh, materi tersebut diserahkan ke referensi otomasi industri.</p>
  <h4>Keterkaitan</h4><p>Mencegah tumpang tindih dengan Bab 18 (pengantar kontrol) dan menjaga fokus keseluruhan volume.</p>
  <h4>Kesalahan umum</h4><p>Menulis ulang penurunan dasar entropi dan diagram <em>p-h</em> dari nol sebagaimana telah dibahas pada volume pengantar.</p>
  </details>
  <details>
  <summary><h3>F. Rantai nilai teknis proyek refrigerasi industri dari spesifikasi hingga operasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur kerja terpadu mulai dari penetapan kebutuhan termal hingga uji komisioning dan audit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang urutan keputusan rekayasa pabrik pendingin industri dari survei produk sampai serah terima operasi (ANSI/IIAR 7-2025; Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Survei produk &amp; jadwal masuk-keluar; perhitungan beban; pemilihan siklus &amp; peralatan; perancangan keselamatan ruang mesin; komisioning &amp; SOP.</p>
  <h4>Definisi &amp; notasi</h4><p><em>t</em><sub>hold</sub> = waktu simpan produk (jam/hari); Δ<em>T</em><sub>prod</sub> = penurunan suhu produk (°C); FAT/SAT = uji terima pabrik/lokasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan tahapan: (1) definisi beban puncak dan kurva pembekuan, (2) pemilihan siklus (1-tingkat/2-tingkat/kaskade), (3) penentuan ukuran bejana, pompa, dan pipa, (4) verifikasi standar keselamatan, (5) penyusunan SOP IIAR 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila gudang menargetkan penurunan 20 ton daging dari +4°C ke −18°C dalam 16 jam (<em>c</em><sub>p</sub> atas beku ≈ 3,2 kJ/(kg·K), panas laten beku ≈ 220 kJ/kg, <em>c</em><sub>p</sub> bawah beku ≈ 1,8 kJ/(kg·K)), energi total ≈ 20.000 × [3,2×4 + 220 + 1,8×18] = 5.304.000 kJ, atau daya rata-rata 5.304.000/(16×3.600) ≈ 92,08 kW (sebelum faktor puncak). Latihan: hitung daya rata-rata bila waktu pembekuan dipercepat menjadi 10 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kelayakan finansial makro, perizinan lahan, atau rekayasa sipil pondasi bangunan pabrik.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan urutan bab 11–16 (aplikasi beban) dengan bab 17–19 (keselamatan &amp; audit).</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran kompresor terlebih dahulu sebelum menyelesaikan profil puncak beban pembekuan dan beban infiltrasi pintu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Karakteristik Termodinamika dan Klasifikasi Keamanan Amonia (R-717)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji sifat fisik, termodinamika, kompatibilitas material, dan risiko toksisitas/flamabilitas amonia sebagai dasar perancangan sistem tertutup yang aman (Stoecker (1998); ANSI/ASHRAE Standard 34-2024; ISO 817:2024).</p>
  <details>
  <summary><h3>A. Profil tekanan-temperatur saturasi dan titik didih normal R-717</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan temperatur evaporasi dan kondensasi dengan tekanan kerja absolut dan relatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan menerapkan hubungan tekanan-temperatur jenuh amonia untuk mendeteksi operasi vakum maupun tekanan tinggi (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Titik didih normal −33,3°C pada 101,3 kPa; di bawah −33,3°C sistem beroperasi pada tekanan vakum; tekanan kondensasi +35°C sekitar 1,35 MPa (abs).</p>
  <h4>Definisi &amp; notasi</h4><p><em>p</em><sub>abs</sub> = tekanan absolut (kPa atau bar); <em>p</em><sub>g</sub> = tekanan terukur/gauge (kPa g); <em>T</em><sub>sat</sub> = temperatur jenuh (°C); <em>p</em><sub>atm</sub> = 101,325 kPa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <em>p</em><sub>abs</sub> = <em>p</em><sub>g</sub> + <em>p</em><sub>atm</sub> saat membaca tabel termodinamika. Evaluasi risiko masuknya udara non-kondensabel apabila sisi hisap berada di bawah tekanan atmosfer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: evaporator beroperasi pada −40°C dengan <em>p</em><sub>sat</sub> ≈ 71,7 kPa (abs). Tekanan <em>gauge</em>-nya adalah 71,7 − 101,3 = −29,6 kPa g (vakum). Sebaliknya pada kondensasi +35°C (<em>p</em><sub>sat</sub> ≈ 1.350 kPa abs), tekanan <em>gauge</em> ≈ 1.248,7 kPa g. Latihan: hitung rasio tekanan <em>p</em><sub>cond</sub>/<em>p</em><sub>evap</sub> untuk −40°C/+35°C dalam satuan absolut.</p>
  <h4>Batas Cakupan</h4><p>Nilai <em>p</em><sub>sat</sub> eksak wajib diambil dari tabel/perangkat lunak NIST REFPROP atau ASHRAE untuk perhitungan final.</p>
  <h4>Keterkaitan</h4><p>Menentukan kebutuhan konfigurasi dua tingkat atau booster pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rasio kompresi menggunakan tekanan <em>gauge</em> sehingga menghasilkan nilai negatif atau tidak masuk akal pada operasi vakum.</p>
  </details>
  <details>
  <summary><h3>B. Efek refrigerasi tinggi, temperatur buang kompresor, dan volume spesifik uap</h3></summary>
  <p><strong>Catatan:</strong> Menilai implikasi sifat termofisika R-717 terhadap temperatur keluar kompresor dan ukuran pipa hisap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efek refrigerasi bersih dan menganalisis risiko temperatur buang tinggi pada rasio tekanan besar (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Temperatur buang isentropik R-717 relatif tinggi (dapat > 120°C); <em>v</em><sub>g</sub> uap meningkat tajam pada tekanan vakum; nilai <em>c</em><sub>p</sub>/<em>c</em><sub>v</sub> ≈ 1,31.</p>
  <h4>Definisi &amp; notasi</h4><p><em>T</em><sub>2s</sub> = temperatur buang isentropik (K); <em>r</em><sub>p</sub> = <em>p</em><sub>2</sub>/<em>p</em><sub>1</sub> (−); γ = <em>c</em><sub>p</sub>/<em>c</em><sub>v</sub> (−); <em>v</em><sub>g</sub> = volume spesifik uap jenuh (m<sup>3</sup>/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir temperatur keluar kompresi isentropik ideal menggunakan <em>T</em><sub>2s</sub> = <em>T</em><sub>1</sub> · <em>r</em><sub>p</sub><sup>(γ−1)/γ</sup> dengan <em>T</em><sub>1</sub> dalam Kelvin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uap hisap R-717 jenuh pada −10°C (263,15 K, <em>p</em><sub>1</sub> = 291 kPa abs) dikompresi ke +35°C (<em>p</em><sub>2</sub> = 1.350 kPa abs), sehingga <em>r</em><sub>p</sub> = 1.350/291 ≈ 4,64. Dengan γ = 1,31, eksponen (γ−1)/γ = 0,2366, maka <em>T</em><sub>2s</sub> = 263,15 × 4,64<sup>0,2366</sup> ≈ 378,2 K (105,1°C). Latihan: hitung <em>T</em><sub>2s</sub> bila <em>T</em><sub>1</sub> = 243,15 K (−30°C, <em>p</em><sub>1</sub> = 120 kPa) ke <em>p</em><sub>2</sub> = 1.350 kPa.</p>
  <h4>Batas Cakupan</h4><p>Estimasi gas ideal tidak mencakup rugi gesekan, perpindahan panas silinder, maupun injeksi oli pendingin kompresor ulir.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan urgensi <em>intercooling</em> pada Bab 3 dan pendinginan oli kompresor ulir pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan °C langsung ke rumus pangkat temperatur isentropik tanpa mengonversi ke Kelvin.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi B2L (ASHRAE 34-2024 &amp; ISO 817:2024): toksisitas dan flamabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas paparan toksik dan batas nyala rendah amonia secara kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasi kelas bahaya B2L, bau peringatan dini, dan batas konsentrasi nyala LFL–UFL R-717 (ANSI/ASHRAE Standard 34-2024; ISO 817:2024).</p>
  <h4>Poin bahasan</h4><p>Kelas B (toksisitas tinggi), 2L (flamabilitas rendah); bau tajam terdeteksi sekitar 5–20 ppm; rentang nyala LFL–UFL sekitar 15%–28% volume di udara.</p>
  <h4>Definisi &amp; notasi</h4><p>ppm = bagian per juta volume; LFL/UFL = batas bawah/atas mudah terbakar (% vol); B2L = kode klasifikasi keselamatan refrigeran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan persen volume ke ppm dengan 1% vol = 10.000 ppm. Bandingkan ambang alarm sensor ruang mesin (mis. 25–50 ppm) terhadap LFL (150.000 ppm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila alarm tahap pertama disetel 25 ppm dan alarm tahap darurat 300 ppm, maka ambang darurat hanya 300/150.000 × 100% = 0,20% dari LFL, menunjukkan bahwa risiko utama kebocoran awal adalah toksisitas akut jauh sebelum konsentrasi mudah terbakar tercapai. Latihan: berapa ppm nilai 15% LFL amonia?</p>
  <h4>Batas Cakupan</h4><p>Ketentuan batas paparan kerja (PEL/TWA/STEL) mengikuti regulasi K3 yurisdiksi masing-masing fasilitas.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan sensor elektrokimia dan laju ventilasi darurat pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap amonia tidak bisa menyala sama sekali hanya karena berstatus <em>lower flammability</em> (2L).</p>
  </details>
  <details>
  <summary><h3>D. Kompatibilitas material perpipaan, gasket, dan pelarangan tembaga/kuningan</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi material logam dan elastomer yang aman maupun yang korosif terhadap amonia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeleksi baja karbon, baja tahan karat, serta gasket/seal tahan R-717 sesuai standar industri (ANSI/IIAR 2-2021; Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Baja karbon (ASTM A53/A106 Grade B) dan stainless steel kompatibel; tembaga, kuningan, perunggu, dan seng dilarang keras bila ada kelembapan; pemilihan PTFE/neoprena/CR.</p>
  <h4>Definisi &amp; notasi</h4><p><em>t</em><sub>min</sub> = tebal dinding pipa minimum (mm); CR = kloroprena; PTFE = politetrafluoroetilena; jadwal pipa = Schedule 40/80.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi daftar material (BOM) setiap katup, instrumen, dan <em>gauge</em> agar bebas komponen tembaga/paduan seng yang bersentuhan dengan R-717. Untuk pipa baja karbon ≤ DN40 lazim digunakan Schedule 80 pada sisi bertekanan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suatu instrumen tekanan berulir memiliki selubung sensor berbahan kuningan (Cu-Zn) untuk dipakai pada saluran cairan 1.350 kPa. Substitusi wajib memakai baja tahan karat 316L dengan diafragma las. Bila laju korosi baja karbon terukur 0,05 mm/tahun selama 20 tahun, kelonggaran korosi minimum = 0,05 × 20 = 1,0 mm. Latihan: hitung kelonggaran korosi untuk umur pakai 25 tahun pada laju 0,04 mm/tahun.</p>
  <h4>Batas Cakupan</h4><p>Ketentuan perhitungan tebal dinding pipa rinci mengacu pada ASME B31.5 dan tidak diturunkan penuh di sini.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke aturan perpipaan Bab 10 dan spesifikasi katup pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup bola berbahan kuningan atau pipa tembaga bekas sistem HFC pada instalasi amonia.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh kontaminasi air dan gas non-kondensabel pada unjuk kerja R-717</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana kelembapan membentuk larutan amonium hidroksida dan bagaimana udara menaikkan tekanan kondensasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi penalti tekanan kondensasi akibat gas non-kondensabel dan risiko korosi/lumpur air dalam sistem (Stoecker (1998); ANSI/IIAR 6-2025).</p>
  <h4>Poin bahasan</h4><p>Amonia larut sangat baik dalam air; kelebihan air menaikkan titik didih efektif di evaporator; udara terjebak di kondensor menaikkan daya kompresor dan menurunkan perpindahan kalor.</p>
  <h4>Definisi &amp; notasi</h4><p><em>p</em><sub>total</sub> = <em>p</em><sub>NH3</sub> + <em>p</em><sub>NCG</sub> (kPa abs); NCG = gas non-kondensabel; <em>Ẇ</em><sub>pen</sub> = tambahan daya akibat kenaikan <em>p</em><sub>cond</sub> (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur selisih <em>p</em><sub>total</sub> terhadap <em>p</em><sub>sat</sub>(<em>T</em><sub>liq,out</sub>). Kelebihan tekanan <em>p</em><sub>NCG</sub> > 20–30 kPa menandakan perlunya <em>auto-purger</em>. Gunakan aturan praktis kenaikan daya ~2%–3% per kenaikan 1°C suhu kondensasi efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suhu cairan keluar kondensor +32°C (<em>p</em><sub>sat</sub> ≈ 1.236 kPa abs), tetapi manometer menunjukkan 1.380 kPa abs. Tekanan parsial gas non-kondensabel <em>p</em><sub>NCG</sub> = 1.380 − 1.236 = 144 kPa (setara kenaikan suhu kondensasi sekitar +3,8°C). Pada penalti 2,5%/°C, kompresor memboroskan sekitar 9,5% daya tambahan. Latihan: hitung <em>p</em><sub>NCG</sub> bila terukur 1.310 kPa abs pada cairan +32°C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pemurnian kimia air/oli laboratorium secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemeliharaan <em>purger</em> pada Bab 8 dan audit energi pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira kenaikan tekanan buang selalu disebabkan oleh kipas kondensor kotor tanpa mengecek keberadaan udara terjebak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Siklus Kompresi Uap Satu Tingkat, Dua Tingkat, dan Booster pada Suhu Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan kinerja termodinamika siklus satu tingkat terhadap dua tingkat dengan intercooling dan economizer untuk beban pembekuan suhu rendah (Stoecker (1998)).</p>
  <details>
  <summary><h3>A. Batas operasi siklus satu tingkat amonia akibat rasio kompresi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ambang praktis saat siklus satu tingkat tidak lagi efisien maupun aman secara termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi penurunan efisiensi volumetrik dan lonjakan temperatur buang kompresor saat rasio tekanan meningkat (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Ambang praktis <em>r</em><sub>p</sub> ≈ 6–8 pada kompresor torak; penurunan efisiensi volumetrik akibat <em>clearance volume</em>; risiko degradasi oli akibat temperatur buang > 130°C.</p>
  <h4>Definisi &amp; notasi</h4><p>η<sub>v</sub> = efisiensi volumetrik (−); <em>c</em> = rasio ruang sisa (−); <em>r</em><sub>p</sub> = <em>p</em><sub>d</sub>/<em>p</em><sub>s</sub> (−); <em>n</em> = eksponen politropik (−).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung taksiran efisiensi volumetrik torak η<sub>v</sub> = 1 − <em>c</em>(<em>r</em><sub>p</sub><sup>1/<em>n</em></sup> − 1). Bila η<sub>v</sub> turun drastis dan <em>T</em><sub>d</sub> melewati batas oli, beralihlah ke siklus dua tingkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor torak dengan <em>c</em> = 0,04 dan <em>n</em> = 1,25 bekerja pada <em>r</em><sub>p</sub> = 10. Maka <em>r</em><sub>p</sub><sup>0,8</sup> = 10<sup>0,8</sup> ≈ 6,31, sehingga η<sub>v</sub> = 1 − 0,04 × (6,31 − 1) ≈ 0,788 (78,8%). Pada <em>r</em><sub>p</sub> = 4, nilai η<sub>v</sub> = 1 − 0,04 × (3,03 − 1) ≈ 0,919 (91,9%). Latihan: hitung η<sub>v</sub> untuk <em>r</em><sub>p</sub> = 8 dengan <em>c</em> = 0,05 dan <em>n</em> = 1,25.</p>
  <h4>Batas Cakupan</h4><p>Persamaan η<sub>v</sub> ideal ini tidak memasukkan efek kebocoran katup isap/buang.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan peralihan ke sistem dua tingkat pada subbab B dan kaskade pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan siklus satu tingkat untuk <em>blast freezer</em> −40°C hanya demi menghemat satu unit kompresor awal.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan tekanan antara (intermediate pressure) optimal dua tingkat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tekanan tengah optimal untuk menyeimbangkan rasio kompresi tahap rendah dan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rata-rata geometrik tekanan absolut dan penyesuaian praktis pada sistem dua tingkat amonia (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Rata-rata geometrik <em>p</em><sub>i</sub> = √(<em>p</em><sub>evap</sub> · <em>p</em><sub>cond</sub>); pembagian kerja seimbang; pengaruh beban sampingan suhu menengah (<em>chill room</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>p</em><sub>i</sub> = tekanan antara absolut (kPa); <em>p</em><sub>evap</sub> = tekanan evaporasi rendah (kPa); <em>p</em><sub>cond</sub> = tekanan kondensasi (kPa); <em>r</em><sub>p,1</sub>, <em>r</em><sub>p,2</sub> = rasio tekanan tahap 1 dan 2 (−).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <em>p</em><sub>i</sub> = √(<em>p</em><sub>evap</sub> · <em>p</em><sub>cond</sub>) dalam satuan absolut, lalu verifikasi kesamaan rasio <em>r</em><sub>p,1</sub> = <em>p</em><sub>i</sub>/<em>p</em><sub>evap</sub> dan <em>r</em><sub>p,2</sub> = <em>p</em><sub>cond</sub>/<em>p</em><sub>i</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: evaporasi −35°C (<em>p</em><sub>evap</sub> = 93,2 kPa abs) dan kondensasi +35°C (<em>p</em><sub>cond</sub> = 1.350 kPa abs). Maka <em>p</em><sub>i</sub> = √(93,2 × 1.350) = √125.820 ≈ 354,7 kPa abs (≈ −5,1°C jenuh). Rasio kedua tahap sama: 354,7/93,2 ≈ 3,81 dan 1.350/354,7 ≈ 3,81. Latihan: hitung <em>p</em><sub>i</sub> dan rasio tiap tahap bila <em>p</em><sub>evap</sub> = 71,7 kPa (−40°C) dan <em>p</em><sub>cond</sub> = 1.236 kPa (+32°C).</p>
  <h4>Batas Cakupan</h4><p>Jika terdapat beban <em>chill</em> signifikan di sisi antara, tekanan <em>p</em><sub>i</sub> aktual ditentukan oleh kebutuhan suhu ruang <em>chill</em>.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain kompresor <em>booster</em> (subbab C) dan bejana <em>intercooler</em> (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menghitung tekanan antara menggunakan tekanan <em>gauge</em> atau rata-rata aritmetika biasa.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi kompresor booster dan high-stage dengan flash-gas intercooling</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan neraca massa dan energi ketika uap keluaran booster didinginkan di intercooler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju massa tahap tinggi dan reduksi temperatur isap melalui pendinginan langsung <em>intercooler</em> (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p><em>Flash gas</em> dari ekspansi tahap tinggi; <em>desuperheating</em> uap buang booster; laju massa <em>high-stage</em> selalu lebih besar daripada <em>booster</em>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>ṁ</em><sub>L</sub> = laju massa tahap rendah (kg/s); <em>ṁ</em><sub>H</sub> = laju massa tahap tinggi (kg/s); <em>h</em><sub>1..6</sub> = entalpi titik keadaan (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan neraca energi pada <em>intercooler</em> tertutup/terbuka: <em>ṁ</em><sub>H</sub>(<em>h</em><sub>4</sub> − <em>h</em><sub>6</sub>) = <em>ṁ</em><sub>L</sub>(<em>h</em><sub>2</sub> − <em>h</em><sub>5</sub>) untuk menentukan <em>ṁ</em><sub>H</sub> dan total daya kompresi <em>Ẇ</em> = <em>Ẇ</em><sub>L</sub> + <em>Ẇ</em><sub>H</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila <em>ṁ</em><sub>L</sub> = 0,40 kg/s, <em>h</em><sub>2</sub> − <em>h</em><sub>5</sub> = 1.480 kJ/kg (energi keluar booster minus entalpi cairan tekanan antara), dan <em>h</em><sub>4</sub> − <em>h</em><sub>6</sub> = 1.180 kJ/kg (uap jenuh keluar intercooler minus cairan kondensor masuk), maka <em>ṁ</em><sub>H</sub> = 0,40 × 1.480/1.180 ≈ 0,502 kg/s (25,4% lebih besar dari <em>ṁ</em><sub>L</sub>). Latihan: hitung <em>ṁ</em><sub>H</sub> bila <em>ṁ</em><sub>L</sub> = 0,60 kg/s dengan selisih entalpi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kehilangan panas selubung bejana dan beban samping ruang <em>chill</em>.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perancangan bejana <em>intercooler</em> pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran kompresor tahap tinggi dengan laju massa yang sama persis dengan kompresor booster.</p>
  </details>
  <details>
  <summary><h3>D. Subcooling cairan oleh economizer dan kenaikan efek refrigerasi evaporator</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh penurunan entalpi cairan menuju evaporator terhadap efisiensi total sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peningkatan kapasitas efek refrigerasi per kilogram aliran saat cairan di-<em>subcool</em> mendekati temperatur antara (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p><em>Subcooling</em> menurunkan fraksi <em>flash gas</em> di katup ekspansi evaporator; meningkatkan COP sistem dua tingkat; pilihan koil <em>internal subcooler</em> vs <em>flash economizer</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ<em>h</em><sub>sub</sub> = penurunan entalpi cairan (kJ/kg); <em>c</em><sub>p,liq</sub> = kalor jenis cairan R-717 (~4,7 kJ/(kg·K)); Δ<em>Q̇</em> = kenaikan kapasitas (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tambahan efek refrigerasi Δ<em>h</em><sub>sub</sub> = <em>c</em><sub>p,liq</sub> · (<em>T</em><sub>cond</sub> − <em>T</em><sub>liq,sub</sub>) lalu bandingkan terhadap efek refrigerasi awal Δ<em>h</em><sub>evap,0</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cairan R-717 didinginkan dari +35°C ke 0°C pada <em>intercooler</em>, dengan <em>c</em><sub>p,liq</sub> ≈ 4,7 kJ/(kg·K). Tambahan efek refrigerasi Δ<em>h</em><sub>sub</sub> = 4,7 × 35 = 164,5 kJ/kg. Bila Δ<em>h</em><sub>evap,0</sub> = 1.100 kJ/kg, kapasitas per kg aliran evaporator meningkat 164,5/1.100 × 100% ≈ 14,95%. Latihan: hitung tambahan efek refrigerasi bila cairan hanya didinginkan ke +10°C.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koil penukar panas membutuhkan selisih suhu pendekatan minimum (<em>approach</em>) sekitar 3–5 K pada kondisi nyata.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan konfigurasi <em>economizer port</em> kompresor ulir pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan cairan jenuh pada +35°C langsung diekspansikan ke −40°C tanpa memperhitungkan besarnya <em>flash gas</em>.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan energi spesifik (kW/TR) satu tingkat vs dua tingkat</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan metrik evaluasi langsung untuk memutuskan arsitektur siklus pabrik baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan membandingkan COP serta konsumsi daya spesifik (kW/TR) kedua konfigurasi (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Metrik kW/TR; hubungan kW/TR = 3,517/COP; titik impas ekonomi energi pada rentang <em>T</em><sub>evap</sub> di bawah −20°C.</p>
  <h4>Definisi &amp; notasi</h4><p>kW/TR = daya kompresor per ton refrigerasi; <em>E</em><sub>tahun</sub> = konsumsi energi tahunan (kWh); <em>t</em><sub>op</sub> = jam operasi/tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan COP menjadi kW/TR = 3,517/COP, lalu hitung penghematan energi tahunan Δ<em>E</em> = (kW/TR<sub>1</sub> − kW/TR<sub>2</sub>) × TR × <em>t</em><sub>op</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik 200 TR beroperasi 7.000 jam/tahun pada −35°C/+35°C. Sistem 1-tingkat memiliki COP = 1,45 (2,426 kW/TR), sedangkan 2-tingkat memiliki COP = 2,05 (1,716 kW/TR). Penghematan daya = (2,426 − 1,716) × 200 = 142,0 kW, atau 142,0 × 7.000 = 994.000 kWh/tahun. Latihan: hitung penghematan tahunan jika kapasitas 120 TR beroperasi 6.000 jam/tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup biaya modal awal investasi kompresor tambahan maupun biaya perawatan.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama evaluasi energi pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan COP teoretis tanpa menghitung jam operasi tahunan beban puncak dan parsial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sistem Kaskade NH3/CO2 untuk Pembekuan Suhu Sangat Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan CO2 (R-744) pada sisi suhu rendah yang digandengkan dengan amonia (R-717) pada sisi tinggi guna menekan muatan amonia dan mengatasi vakum ekstrem (Stoecker (1998); ANSI/IIAR 2-2021).</p>
  <details>
  <summary><h3>A. Motivasi rekayasa kaskade: eliminasi vakum R-717 dan penurunan muatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan teknis CO2 pada sisi suhu −30°C hingga −50°C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tekanan operasi absolut R-744 terhadap R-717 pada suhu evaporasi sangat rendah (Stoecker (1998); ISO 817:2024).</p>
  <h4>Poin bahasan</h4><p>CO2 (kelas A1, tidak mudah terbakar, toksisitas rendah); tekanan −40°C sekitar 1,00 MPa abs (positif, jauh di atas atmosfer); pengurangan muatan amonia terpusat hanya di ruang mesin.</p>
  <h4>Definisi &amp; notasi</h4><p><em>p</em><sub>CO2</sub> = tekanan jenuh CO2 (MPa abs); <em>m</em><sub>NH3</sub> = muatan amonia (kg); <em>T</em><sub>casc</sub> = suhu kaskade (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tekanan absolut dan densitas uap kedua refrigeran pada <em>T</em><sub>evap</sub> yang sama. Verifikasi bahwa sistem sisi rendah beroperasi positif untuk mencegah masuknya udara lembap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada −40°C, R-717 berada di 0,072 MPa abs (vakum −29,6 kPa g), sedangkan R-744 berada di 1,005 MPa abs (positif +903,7 kPa g), yaitu sekitar 13,96× lebih tinggi. Akibatnya diameter pipa hisap CO2 jauh lebih kecil. Latihan: sebutkan dua keuntungan keselamatan saat muatan amonia dibatasi hanya di ruang mesin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas siklus CO2 transkritikal untuk iklim panas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemilihan arsitektur suhu rendah dari Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira CO2 dapat menggantikan R-717 tanpa batas tekanan desain lebih tinggi pada sisi suhu rendah.</p>
  </details>
  <details>
  <summary><h3>B. Neraca energi dan beda suhu (approach) penukar panas kaskade</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban evaporasi sisi tinggi (R-717) yang menampung beban beku ditambah kerja kompresor CO2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan neraca energi kondensor-evaporator kaskade dan memilih Δ<em>T</em> pendekatan ekonomis (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Beban sisi R-717 = <em>Q̇</em><sub>CO2</sub> + <em>Ẇ</em><sub>comp,CO2</sub>; beda suhu pendekatan lazim 3–5 K; jenis penukar panas <em>plate-and-shell</em>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q̇</em><sub>NH3</sub> = beban sisi tinggi (kW); <em>Ẇ</em><sub>CO2</sub> = daya kompresor CO2 (kW); Δ<em>T</em><sub>app</sub> = selisih suhu kondensasi CO2 minus evaporasi R-717 (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung beban kaskade <em>Q̇</em><sub>NH3</sub> = <em>Q̇</em><sub>CO2</sub> + <em>Ẇ</em><sub>CO2</sub> = <em>Q̇</em><sub>CO2</sub>(1 + 1/COP<sub>CO2</sub>), lalu tetapkan <em>T</em><sub>evap,NH3</sub> = <em>T</em><sub>cond,CO2</sub> − Δ<em>T</em><sub>app</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beban beku CO2 sebesar 300 kW dengan COP<sub>CO2</sub> = 3,5. Daya kompresor CO2 = 300/3,5 ≈ 85,71 kW. Beban penukar panas kaskade yang wajib diserap sisi R-717 adalah 300 + 85,71 = 385,71 kW. Jika CO2 berkondensasi pada −5°C dan Δ<em>T</em><sub>app</sub> = 4 K, R-717 menguap pada −9°C. Latihan: hitung <em>Q̇</em><sub>NH3</sub> bila <em>Q̇</em><sub>CO2</sub> = 450 kW dan COP<sub>CO2</sub> = 3,2.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi pengotoran oli di sisi R-717 tidak dimodelkan rinci pada persamaan neraca ideal.</p>
  <h4>Keterkaitan</h4><p>Menentukan kapasitas kompresor R-717 sisi tinggi dan luas permukaan penukar panas kaskade.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan beban <em>Q̇</em><sub>CO2</sub> saja untuk memilih kapasitas sistem R-717 tanpa menambahkan daya kompresor CO2.</p>
  </details>
  <details>
  <summary><h3>C. Batas titik tripel CO2 (−56,6°C) dan pencegahan pembekuan es kering</h3></summary>
  <p><strong>Catatan:</strong> Mencegah bahaya sumbatan padat (<em>dry ice</em>) pada pengosongan atau start dingin sistem CO2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas tekanan dan temperatur titik tripel R-744 serta prosedur pengisian awal yang aman (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Titik tripel CO2: −56,6°C dan 518 kPa abs (416,7 kPa g); risiko pembentukan es kering bila cairan CO2 diekspansikan langsung ke tekanan atmosfer.</p>
  <h4>Definisi &amp; notasi</h4><p><em>T</em><sub>triple</sub> = −56,6°C; <em>p</em><sub>triple</sub> = 518 kPa abs; <em>p</em><sub>fill</sub> = tekanan pengisian gas awal (> 600 kPa abs).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan sistem CO2 diisi dengan fasa uap hingga tekanan melewati 600 kPa abs sebelum cairan CO2 dimasukkan. Pasang pemanas atau katup pelepas terkendali untuk mencegah tekanan turun di bawah 518 kPa abs.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selama komisioning, tekanan bejana CO2 awal 101 kPa abs. Margin minimum menuju titik tripel (518 kPa abs) masih kurang 417 kPa. Pengisian gas CO2 dilakukan hingga minimal 650 kPa abs (margin +132 kPa di atas titik tripel) sebelum katup cairan dibuka. Latihan: mengapa cairan CO2 tidak boleh dilepas langsung dari bejana bertekanan ke atmosfer ruang mesin?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pendinginan kriogenik menggunakan es kering terbuka.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan SOP komisioning aman pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan cairan CO2 langsung ke sistem bertekanan vakum sehingga membeku menjadi sumbatan es kering di pipa.</p>
  </details>
  <details>
  <summary><h3>D. Strategi standstill pressure dan unit pendingin darurat saat listrik padam</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi lonjakan tekanan diam CO2 ketika suhu lingkungan naik saat mati listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tekanan diam potensial dan merancang katup pelepas atau unit <em>auxiliary</em> penjaga tekanan (Stoecker (1998); ANSI/ASHRAE Standard 15-2024).</p>
  <h4>Poin bahasan</h4><p>Tekanan jenuh CO2 mencapai ~5,73 MPa abs pada +20°C; tekanan desain sisi rendah umumnya 40–45 bar; kebutuhan <em>standby chiller</em> atau <em>expansion tank</em>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>p</em><sub>design</sub> = tekanan desain bejana/pipa (bar g); <em>p</em><sub>PRV</sub> = tekanan bukaan katup pelepas (bar g); <em>t</em><sub>hold</sub> = waktu tahan sebelum <em>PRV</em> membuka (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tekanan diam pada suhu maksimum ruang mesin terhadap tekanan desain <em>p</em><sub>design</sub>. Rencanakan daya cadangan genset atau tangki ekspansi uap untuk menjaga tekanan di bawah 90% <em>p</em><sub>PRV</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem CO2 memiliki <em>p</em><sub>design</sub> = 40 bar g (setara suhu jenuh sekitar +6°C). Apabila ruang mesin mencapai +25°C tanpa pendinginan kaskade, tekanan jenuh dapat melampaui 64 bar abs dan memicu bukaan PRV. Jika waktu naik suhu dari −5°C ke +5°C sebesar 8 jam karena isolasi bejana, sistem cadangan wajib aktif dalam < 8 jam. Latihan: hitung margin tekanan bila PRV disetel 40 bar g dan tekanan operasi normal 26 bar g.</p>
  <h4>Batas Cakupan</h4><p>Desain termal isolasi bejana tidak menggantikan kewajiban pemasangan katup pelepas tekanan standar.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke proteksi bejana tekan Bab 6 dan ruang mesin Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan tekanan desain pipa CO2 sama rendah dengan sisi hisap R-717.</p>
  </details>
  <details>
  <summary><h3>E. COP total kaskade NH3/CO2 vs dua tingkat R-717 murni</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi keseluruhan sistem kaskade terhadap dua tingkat amonia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung COP gabungan kaskade dari COP tahap rendah dan tahap tinggi serta menentukan kondisi pilihannya (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Rumus COP<sub>casc</sub> = (COP<sub>L</sub> · COP<sub>H</sub>) / (1 + COP<sub>L</sub> + COP<sub>H</sub>); perbandingan biaya energi vs keselamatan lokasi dekat permukiman.</p>
  <h4>Definisi &amp; notasi</h4><p>COP<sub>L</sub> = COP tahap rendah CO2 (−); COP<sub>H</sub> = COP tahap tinggi NH3 (−); COP<sub>casc</sub> = COP sistem gabungan (−).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi COP<sub>casc</sub> dari COP masing-masing tahap, lalu bandingkan langsung terhadap COP<sub>2-stage</sub> R-717 pada suhu <em>T</em><sub>evap</sub> dan <em>T</em><sub>cond</sub> yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada −40°C/+35°C, sebuah sistem kaskade mencatat COP<sub>L</sub> = 3,40 dan COP<sub>H</sub> = 3,10. Maka COP<sub>casc</sub> = (3,40 × 3,10)/(1 + 3,40 + 3,10) = 10,54/7,50 ≈ 1,41. Bila kaskade teroptimasi mencapai COP<sub>L</sub> = 4,0 dan COP<sub>H</sub> = 3,8, COP<sub>casc</sub> = 15,2/8,8 ≈ 1,73. Latihan: hitung COP<sub>casc</sub> bila COP<sub>L</sub> = 3,80 dan COP<sub>H</sub> = 3,50.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi pemilihan akhir turut dipengaruhi regulasi batas muatan amonia lokal dan biaya konstruksi.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan sintesis pilihan teknologi pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan atau mengalikan langsung COP<sub>L</sub> dan COP<sub>H</sub> tanpa menggunakan persamaan kaskade yang benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sirkulasi Ulang Cairan Amonia (Pump-Recirculated Overfeed)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan sistem overfeed berpompa yang umum dipakai pada cold storage dan blast freezer multi-evaporator untuk meningkatkan koefisien perpindahan kalor dan kestabilan operasi (Stoecker (1998)).</p>
  <details>
  <summary><h3>A. Prinsip overfeed, rasio sirkulasi ulang, dan manfaat perpindahan kalor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa membasahi seluruh dinding pipa evaporator menaikkan kinerja perpindahan kalor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rasio sirkulasi ulang (<em>overfeed rate</em>) ideal amonia dan pengaruhnya terhadap koefisien konveksi dalam pipa (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Nilai <em>n</em> lazim 3–4 untuk amonia; tidak membutuhkan <em>superheat</em> pada ujung evaporator; pembuangan minyak lebih terkendali lewat bejana penerima tekanan rendah.</p>
  <h4>Definisi &amp; notasi</h4><p><em>n</em> = rasio sirkulasi (−); <em>ṁ</em><sub>evap</sub> = laju uap teruapkan (kg/s); <em>ṁ</em><sub>tot</sub> = laju suplai cairan (kg/s); <em>Q̇</em> = beban evaporator (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <em>ṁ</em><sub>evap</sub> = <em>Q̇</em>/<em>h</em><sub>fg</sub>, kemudian laju suplai pompa <em>ṁ</em><sub>tot</sub> = <em>n</em> · <em>ṁ</em><sub>evap</sub>. Jaga agar <em>n</em> tidak terlalu tinggi supaya jatuh tekanan balik uap-cair tetap terkendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: evaporator berkapasitas 180 kW pada −30°C (<em>h</em><sub>fg</sub> ≈ 1.359 kJ/kg) dengan rasio sirkulasi <em>n</em> = 3,5. Laju penguapan <em>ṁ</em><sub>evap</sub> = 180/1.359 ≈ 0,132 kg/s, sehingga laju suplai pompa = 3,5 × 0,132 ≈ 0,464 kg/s. Latihan: hitung <em>ṁ</em><sub>tot</sub> untuk beban 250 kW pada −25°C (<em>h</em><sub>fg</sub> ≈ 1.345 kJ/kg) dengan <em>n</em> = 4,0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi CO2 <em>overfeed</em> meskipun prinsip matematikanya serupa.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan kapasitas pompa refrigeran pada subbab B dan ukuran <em>accumulator</em> pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan rasio sirkulasi menjadi <em>n</em> = 8 dengan anggapan semakin besar aliran selalu semakin efisien.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik pompa refrigeran amonia dan syarat NPSH bebas kavitasi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kavitasi cairan jenuh yang sangat sensitif terhadap penurunan tekanan di sisi hisap pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung <em>Net Positive Suction Head</em> tersedia (NPSHa) dan menentukan tinggi kolom statis cairan minimum (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Cairan R-717 dalam bejana berada tepat di titik didih jenuh; setiap jatuh tekanan isap memicu <em>flashing</em>; pompa sentrifugal <em>canned motor</em> bebas seal mekanis.</p>
  <h4>Definisi &amp; notasi</h4><p>NPSHa = <em>H</em><sub>stat</sub> − <em>h</em><sub>f,s</sub> (m); <em>H</em><sub>stat</sub> = tinggi cairan di atas pusat impeller (m); <em>h</em><sub>f,s</sub> = rugi gesekan pipa isap (m); NPSHr = syarat pabrikan (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan margin NPSHa ≥ NPSHr + 0,5 m. Naikkan elevasi bejana LPR bila rugi gesekan atau percepatan aliran menyebabkan kavitasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tinggi muka cairan minimum di atas poros pompa <em>H</em><sub>stat</sub> = 2,2 m, rugi gesekan pipa isap <em>h</em><sub>f,s</sub> = 0,45 m, dan NPSHr pabrikan = 1,1 m. Maka NPSHa = 2,2 − 0,45 = 1,75 m (margin +0,65 m ≥ 0,5 m, aman). Latihan: berapa <em>H</em><sub>stat</sub> minimum yang dibutuhkan bila <em>h</em><sub>f,s</sub> = 0,60 m dan NPSHr = 1,2 m dengan margin aman 0,5 m?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pompa perpindahan positif roda gigi untuk sirkulasi jarak sangat jauh.</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan tata letak elevasi bejana tekan pada Bab 6 dan pipa isap Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang pipa isap pompa terlalu panjang atau berbelok tajam sehingga cairan mendidih sebelum masuk impeller.</p>
  </details>
  <details>
  <summary><h3>C. Keseimbangan cabang evaporator dan orifice distribusi cairan</h3></summary>
  <p><strong>Catatan:</strong> Menjamin pembagian aliran merata ke beberapa koil dengan panjang dan hambatan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran orifis atau katup penyeimbang pada tiap cabang suplai cairan evaporator (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p><em>Pressure drop</em> orifis sengaja dibuat dominan terhadap beda tinggi/gesekan cabang; mencegah kelaparan refrigeran di evaporator terjauh.</p>
  <h4>Definisi &amp; notasi</h4><p><em>V̇</em> = <em>C</em><sub>d</sub><em>A</em>√(2Δ<em>p</em>/ρ) (m<sup>3</sup>/s); <em>C</em><sub>d</sub> ≈ 0,62 untuk orifis tepi tajam; Δ<em>p</em> = beda tekan (Pa); ρ = massa jenis cairan R-717 (kg/m<sup>3</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan Δ<em>p</em> target orifis (lazim 70–100 kPa), lalu hitung luas lubang <em>A</em> = <em>V̇</em> / [<em>C</em><sub>d</sub>√(2Δ<em>p</em>/ρ)] dan diameter efektif <em>d</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cabang memerlukan <em>V̇</em> = 0,00060 m<sup>3</sup>/s (0,60 L/s) R-717 (ρ = 678 kg/m<sup>3</sup> pada −30°C) dengan Δ<em>p</em> = 80 kPa dan <em>C</em><sub>d</sub> = 0,62. Kecepatan ideal √(2×80.000/678) ≈ 15,36 m/s, maka <em>A</em> = 0,00060/(0,62×15,36) ≈ 6,30 × 10<sup>−5</sup> m<sup>2</sup>, atau diameter <em>d</em> ≈ 8,96 mm. Latihan: hitung luas lubang orifis bila <em>V̇</em> = 0,00040 m<sup>3</sup>/s dan Δ<em>p</em> = 100 kPa.</p>
  <h4>Batas Cakupan</h4><p>Perubahan kecepatan alir akibat pembukaan/penutupan solenoid ruang lain wajib dievaluasi pada katup pengendali pompa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem pompa (Bab 5) dengan konstruksi header evaporator (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ukuran orifis seragam untuk seluruh evaporator meski kapasitasnya berbeda dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>D. Aliran dua fasa di pipa balik basah (wet suction return)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis rugi tekanan dan stabilitas pengembalian campuran uap-cair ke bejana LPR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami dampak rasio sirkulasi terhadap fraksi cair di pipa balik basah dan batas jatuh tekanannya (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Pipa balik basah lebih besar daripada pipa uap kering; risiko <em>slugging</em> pada <em>riser</em> vertikal; batas jatuh tekanan setara Δ<em>T</em> ≤ 0,5–1,0 K.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ<em>p</em><sub>eq</sub> = jatuh tekanan ekuivalen (kPa); Δ<em>T</em><sub>sat</sub> = penurunan suhu jenuh akibat Δ<em>p</em> (K); <em>x</em> = kualitas uap balik (−).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta desain pipa balik basah untuk membatasi penurunan suhu jenuh total ≤ 1 K. Hindari kantong cairan horizontal panjang tanpa kemiringan menuju bejana LPR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada −30°C, sensitivitas <em>p-T</em> R-717 sekitar 5,4 kPa/K. Jika jatuh tekanan pipa balik basah dibatasi setara Δ<em>T</em><sub>sat</sub> ≤ 0,8 K, jatuh tekanan maksimum yang diizinkan hanya 5,4 × 0,8 = 4,32 kPa. Latihan: hitung Δ<em>p</em> maksimum untuk batas 1,0 K pada temperatur −20°C (sensitivitas ≈ 7,6 kPa/K).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan faktor pengali dua fasa Lockhart–Martinelli lengkap berada di luar cakupan ringkas subbab ini.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perancangan detail pipa amonia Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ukuran pipa balik basah dengan asumsi aliran uap kering murni.</p>
  </details>
  <details>
  <summary><h3>E. Perlindungan pompa dari dead-head, aliran minimum, dan kegagalan sensor level</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan mekanisme keselamatan otomatis agar pompa refrigeran tidak rusak akibat panas atau dry-run.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang <em>bypass</em> aliran minimum, sakelar diferensial tekanan, dan <em>interlock</em> level rendah LPR (ANSI/IIAR 2-2021; ANSI/IIAR 7-2025).</p>
  <h4>Poin bahasan</h4><p>Katup <em>minimum-flow bypass</em> kembali ke LPR; proteksi <em>low-level cutout</em>; sensor perbedaan tekanan Δ<em>p</em>; <em>check valve</em> di sisi tekan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>V̇</em><sub>min</sub> = laju alir minimum pompa (m<sup>3</sup>/s); Δ<em>p</em><sub>trip</sub> = ambang trip perbedaan tekanan (kPa); <em>t</em><sub>delay</sub> = waktu tunda trip (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang jalur <em>bypass</em> dengan orifis tetap yang mengalirkan 10%–20% kapasitas nominal saat semua solenoid evaporator tertutup, serta hubungkan sakelar level rendah ke relai pemutus pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa berkapasitas nominal 12 m<sup>3</sup>/h memiliki syarat aliran minimum 15% untuk pendinginan motor <em>canned</em>. Orifis <em>bypass</em> wajib menyalurkan 12 × 0,15 = 1,80 m<sup>3</sup>/h (0,50 L/s) kembali ke ruang uap/cairan LPR. Latihan: hitung aliran <em>bypass</em> minimum 20% untuk pompa 20 m<sup>3</sup>/h.</p>
  <h4>Batas Cakupan</h4><p>Detail pengkabelan logika PLC dijelaskan pada tingkat pengantar di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain bejana tekan LPR pada Bab 6 dan SOP operasi pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pompa tetap berputar saat seluruh katup solenoid ruang dingin menutup tanpa jalur <em>bypass</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Bejana Tekan, Intercooler, Surge Drum, dan Pemisahan Minyak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan fungsi, perhitungan kecepatan pemisahan uap-cair, dan tata letak keselamatan bejana tekan utama pada pabrik refrigerasi amonia (Stoecker (1998); ANSI/IIAR 2-2021).</p>
  <details>
  <summary><h3>A. Low-pressure receiver (LPR) dan sizing zona pemisahan uap-cair</h3></summary>
  <p><strong>Catatan:</strong> Menghitung diameter bejana LPR agar tetesan cairan tidak terbawa ke sisi hisap kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kecepatan pemisahan vertikal/horizontal Souders–Brown untuk menentukan ukuran LPR bebas <em>carryover</em> (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Komponen LPR: volume tampung cairan berlebih, ruang <em>surge</em> fluktuasi beban, zona pemisahan droplet di atas muka cairan maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p><em>v</em><sub>max</sub> = <em>K</em><sub>s</sub>√[(ρ<sub>L</sub> − ρ<sub>V</sub>)/ρ<sub>V</sub>] (m/s); <em>K</em><sub>s</sub> ≈ 0,04–0,06 m/s (vertikal); <em>A</em><sub>sep</sub> = luas penampang pemisahan (m<sup>2</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kecepatan maksimum <em>v</em><sub>max</sub> dari densitas cair/uap pada suhu evaporasi, lalu hitung <em>A</em><sub>sep</sub> = <em>V̇</em><sub>V</sub>/<em>v</em><sub>max</sub> dan diameter minimum <em>D</em> = √(4<em>A</em><sub>sep</sub>/π).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada −30°C, ρ<sub>L</sub> = 678 kg/m<sup>3</sup>, ρ<sub>V</sub> = 1,04 kg/m<sup>3</sup>, <em>K</em><sub>s</sub> = 0,045 m/s, dan laju volume uap <em>V̇</em><sub>V</sub> = 0,40 m<sup>3</sup>/s. Maka <em>v</em><sub>max</sub> = 0,045 × √(676,96/1,04) ≈ 1,15 m/s. Luas penampang <em>A</em><sub>sep</sub> = 0,40/1,15 ≈ 0,348 m<sup>2</sup>, memberi diameter minimum <em>D</em> ≈ 0,666 m (dipilih nominal ≥ 700 mm). Latihan: hitung <em>D</em> minimum bila <em>V̇</em><sub>V</sub> = 0,65 m<sup>3</sup>/s pada parameter sama.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ketebalan plat baja dan sertifikasi ASME Section VIII Div. 1 berada di luar lingkup ringkas bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan desain langsung bagi pompa sirkulasi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menentukan ukuran LPR hanya berdasarkan volume liter cairan tanpa memeriksa kecepatan naik uap.</p>
  </details>
  <details>
  <summary><h3>B. High-pressure receiver (HPR) dan manajemen volume muatan total</h3></summary>
  <p><strong>Catatan:</strong> Menjamin ruang ekspansi aman di HPR untuk menampung cairan hasil kondensasi dan pemompaan darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas pengisian maksimum 80%–85% volume HPR pada kondisi operasi dan <em>pump-down</em> (ANSI/IIAR 2-2021; Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Aturan ruang bebas uap 15%–20% guna mencegah ekspansi hidrostatik cairan; penentuan volume berdasarkan potensi <em>pump-down</em> seluruh evaporator.</p>
  <h4>Definisi &amp; notasi</h4><p><em>V</em><sub>HPR</sub> = volume total bejana (m<sup>3</sup>); <em>f</em><sub>fill</sub> = fraksi isi maksimum (−); <em>m</em><sub>charge</sub> = massa cairan tertampung (kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <em>V</em><sub>HPR</sub> ≥ <em>m</em><sub>charge</sub> / (<em>f</em><sub>fill</sub> · ρ<sub>L</sub>) dengan <em>f</em><sub>fill</sub> ≤ 0,80 pada suhu cairan tertinggi yang mungkin terjadi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: total muatan cairan yang perlu ditampung saat pemeliharaan adalah 1.200 kg pada +35°C (ρ<sub>L</sub> = 588 kg/m<sup>3</sup>). Dengan batas isi <em>f</em><sub>fill</sub> = 0,80, maka volume minimum HPR = 1.200/(0,80 × 588) ≈ 2,55 m<sup>3</sup> (2.550 L). Latihan: hitung kapasitas massa maksimum HPR 3.000 L pada +35°C dengan batas isi 80%.</p>
  <h4>Batas Cakupan</h4><p>Kapasitas PRV ganda pada HPR diatur terpisah pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Melengkapi inventaris muatan amonia untuk analisis risiko pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengisi HPR hingga 100% cairan tanpa menyisakan ruang ekspansi termal.</p>
  </details>
  <details>
  <summary><h3>C. Intercooler terbuka vs tertutup pada sistem dua tingkat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi pendinginan uap antar-tahap dan kemudahan perawatan kedua desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi <em>open flash intercooler</em> atau <em>closed shell-and-coil intercooler</em> berdasarkan kebutuhan tekanan cairan (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Tipe terbuka (cairan turun ke tekanan antara, efisiensi maksimal); tipe tertutup (cairan tetap bertekanan tinggi untuk disalurkan ke evaporator jarak jauh/tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>Δ<em>p</em><sub>avail</sub> = beda tekan tersedia untuk katup ekspansi (kPa); Δ<em>T</em><sub>sub</sub> = derajat pendinginan lanjut (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tipe terbuka bila seluruh evaporator berada dekat/rendah; pilih tipe tertutup bila diperlukan dorongan tekanan cairan tinggi ke lantai atas atau pipa panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila cairan bertekanan kondensasi 1.350 kPa didinginkan di <em>open intercooler</em> (355 kPa), tekanan tersedia di katup evaporator −35°C (93 kPa) hanya 262 kPa. Dengan tipe tertutup, tekanan tersedia tetap ≈ 1.257 kPa (4,8× lebih besar). Latihan: sebutkan satu keunggulan perpindahan kalor tipe terbuka dibanding tipe tertutup.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan koefisien perpindahan panas koil perendam secara numerik rinci.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil tekanan antara dari Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Memasang <em>open intercooler</em> padahal instalasi membutuhkan tekanan tinggi untuk menyuplai koil di menara atas.</p>
  </details>
  <details>
  <summary><h3>D. Surge drum untuk evaporator flooded gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Merancang kolom kepala statis alami tanpa pompa untuk koil kompak dan pendingin cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan elevasi <em>surge drum</em> terhadap sirkulasi termosifon alami di dalam evaporator (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Aliran didorong perbedaan massa jenis antara cairan murni di <em>downcomer</em> dan campuran uap-cair di <em>riser</em>; digunakan pada <em>plate chiller</em> dan <em>flake ice</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ<em>p</em><sub>drive</sub> = (ρ<sub>L</sub> − ρ<sub>mix</sub>) · <em>g</em> · <em>H</em> (Pa); <em>H</em> = tinggi kolom vertikal (m); <em>g</em> = 9,81 m/s<sup>2</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gaya dorong termosifon Δ<em>p</em><sub>drive</sub> dan pastikan nilainya melebihi total rugi gesekan jalur <em>downcomer</em>, evaporator, dan <em>riser</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan tinggi kolom <em>H</em> = 1,8 m, ρ<sub>L</sub> = 665 kg/m<sup>3</sup>, dan densitas campuran keluar evaporator ρ<sub>mix</sub> = 190 kg/m<sup>3</sup>, maka tekanan penggerak alami Δ<em>p</em><sub>drive</sub> = (665 − 190) × 9,81 × 1,8 ≈ 8.388 Pa (8,39 kPa). Latihan: hitung Δ<em>p</em><sub>drive</sub> bila tinggi kolom diturunkan menjadi 1,2 m.</p>
  <h4>Batas Cakupan</h4><p>Efektif untuk evaporator tunggal dekat bejana, bukan gudang multi-ruang berjarak puluhan meter.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada sistem es keping Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang <em>surge drum</em> terlalu rendah terhadap evaporator sehingga sirkulasi alami macet.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan dan pembuangan minyak (oil pot) karena oli tidak larut dalam R-717</h3></summary>
  <p><strong>Catatan:</strong> Mengelola akumulasi oli pelumas yang lebih berat dari amonia cair di titik terendah bejana dan evaporator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang prosedur pengumpulan dan pembuangan oli secara aman melalui <em>oil pot</em> bertekanan (ANSI/IIAR 6-2025; Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Oli mineral/PAO lebih berat daripada R-717 cair dan mengendap di dasar bejana; oli menghambat perpindahan panas bila melapisi pipa; wajib memakai katup <em>dead-man</em> pegas balik.</p>
  <h4>Definisi &amp; notasi</h4><p><em>t</em><sub>oil</sub> = tebal lapisan oli (mm); <em>R</em><sub>oil</sub> = <em>t</em><sub>oil</sub>/<em>k</em><sub>oil</sub> (m<sup>2</sup>·K/W); <em>k</em><sub>oil</sub> ≈ 0,13 W/(m·K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tambahan resistansi termal <em>R</em><sub>oil</sub> dan jadwalkan pengurasan rutin ke <em>oil pot</em> tertutup yang diisolasi dari tekanan tinggi sebelum dibuang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lapisan oli setebal 0,5 mm (0,0005 m) di dinding dalam evaporator memiliki resistansi termal <em>R</em><sub>oil</sub> = 0,0005/0,13 ≈ 3,85 × 10<sup>−3</sup> m<sup>2</sup>·K/W. Bila nilai <em>U</em> awal 500 W/(m<sup>2</sup>·K) (<em>R</em><sub>tot</sub> = 0,0020 m<sup>2</sup>·K/W), resistansi baru menjadi 0,00585 m<sup>2</sup>·K/W, menurunkan <em>U</em> menjadi ≈ 171 W/(m<sup>2</sup>·K) (turun 65,8%). Latihan: hitung <em>R</em><sub>oil</sub> untuk lapisan 0,2 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji laboratorium viskositas dan keasaman oli bekas secara kimiawi.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke manajemen oli kompresor ulir Bab 7 dan prosedur aman Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menguras oli langsung dari dasar bejana bertekanan ke ember terbuka tanpa memakai <em>oil pot</em> dan katup <em>dead-man</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kompresor Ulir Industri, Katup Geser, dan Manajemen Oli</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mekanisme kerja kompresor ulir (screw compressor) berinjeksi oli, penyesuaian rasio volume internal (Vi), pengaturan kapasitas dengan slide valve, serta sistem pendinginan oli (Stoecker (1998)).</p>
  <details>
  <summary><h3>A. Prinsip kerja kompresor ulir berinjeksi oli dan peran penyegelan-pendinginan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan fungsi oli bervolume besar sebagai pendingin, pelumas, dan perapat celah rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan injeksi oli terhadap temperatur buang stabil (~70–90°C) dan rasio kompresi tunggal tinggi (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Rotor jantan-betina; injeksi oli kontinu; temperatur buang jauh lebih rendah dibanding kompresor torak tanpa injeksi oli.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q̇</em><sub>oil</sub> = beban panas yang dibuang di <em>oil cooler</em> (kW); <em>ṁ</em><sub>oil</sub> = laju massa oli (kg/s); <em>c</em><sub>p,oil</sub> ≈ 2,0 kJ/(kg·K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung laju pendinginan oli yang dibutuhkan melalui <em>Q̇</em><sub>oil</sub> = <em>ṁ</em><sub>oil</sub> · <em>c</em><sub>p,oil</sub> · Δ<em>T</em><sub>oil</sub> agar temperatur buang gas tetap terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aliran oli sebesar 2,5 kg/s mengalami penurunan suhu 15 K di <em>oil cooler</em> (<em>c</em><sub>p,oil</sub> = 2,0 kJ/(kg·K)). Beban panas yang dibuang = 2,5 × 2,0 × 15 = 75,0 kW. Latihan: hitung kenaikan suhu oli jika beban panas 90 kW diserap oleh aliran 3,0 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain profil gigi rotor asimetris secara geometris CAD.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan analisis perbandingan siklus Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung beban kondensor tanpa mempertimbangkan apakah panas oli dibuang ke air/udara terpisah atau ke sistem termosifon.</p>
  </details>
  <details>
  <summary><h3>B. Rasio volume internal (Vi) dan kerugian over-/under-compression</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan rasio volume bawaan kompresor dengan rasio tekanan sistem aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung <em>Vi</em> ideal dari rasio tekanan operasi untuk meminimalkan rugi daya mekanis (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Hubungan <em>Vi</em> = <em>r</em><sub>p</sub><sup>1/γ</sup>; rugi <em>under-compression</em> saat tekanan buang eksternal terlalu tinggi; rugi <em>over-compression</em> saat terlalu rendah; fitur <em>variable Vi</em>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Vi</em> = rasio volume internal (−); <em>r</em><sub>p</sub> = <em>p</em><sub>d</sub>/<em>p</em><sub>s</sub> (−); γ ≈ 1,31 untuk R-717.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <em>Vi</em><sub>ideal</sub> = <em>r</em><sub>p</sub><sup>1/γ</sup> dari tekanan operasi absolut musim panas dan musim dingin, lalu cocokkan dengan setelan <em>Vi</em> kompresor (mis. 2,6; 3,6; 5,0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor <em>high-stage</em> beroperasi pada <em>r</em><sub>p</sub> = 4,64 (γ = 1,31). Nilai <em>Vi</em> ideal = 4,64<sup>1/1,31</sup> = 4,64<sup>0,7634</sup> ≈ 3,22 (paling dekat dengan setelan <em>Vi</em> = 3,2–3,6). Bila dipasang <em>Vi</em> = 5,0 tetap, terjadi rugi <em>over-compression</em> sepanjang tahun. Latihan: hitung <em>Vi</em> ideal untuk operasi <em>booster</em> dengan <em>r</em><sub>p</sub> = 3,81.</p>
  <h4>Batas Cakupan</h4><p>Kurva persentase penalti daya aktual mengikuti peta performa pabrikan kompresor.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke optimasi tekanan kondensasi mengambang pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengunci setelan <em>Vi</em> tinggi untuk kondisi musim dingin bertekanan kondensasi rendah.</p>
  </details>
  <details>
  <summary><h3>C. Modulasi kapasitas katup geser (slide valve) vs variable speed drive (VSD)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi beban parsial antara pengendalian mekanikal <em>slide valve</em> dan VSD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi konsumsi daya pada beban 50%–75% antara <em>slide valve</em> dan pengatur kecepatan motor VSD (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p><em>Slide valve</em> mengurangi panjang efektif kompresi namun menurunkan efisiensi pada beban rendah; VSD menurunkan putaran tanpa mengubah rasio <em>Vi</em> secara besar.</p>
  <h4>Definisi &amp; notasi</h4><p><em>PLF</em> = fraksi beban parsial (−); <em>Ẇ</em><sub>part</sub>/<em>Ẇ</em><sub>full</sub> = rasio daya terhadap beban penuh (−); <em>E</em><sub>hemat</sub> = penghematan energi (kWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva konsumsi daya parsial pada 60% kapasitas untuk menghitung penghematan tahunan jam kerja beban ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor 200 kW beroperasi pada beban 60% selama 4.000 jam/tahun. Dengan <em>slide valve</em>, rasio daya = 0,76 (152 kW), sedangkan dengan VSD = 0,62 (124 kW). Penghematan = (152 − 124) × 4.000 = 112.000 kWh/tahun. Latihan: hitung penghematan tahunan pada motor 150 kW bila selisih rasio daya 0,12 selama 3.500 jam/tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis harmonik listrik akibat pemasangan inverter VSD (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan audit efisiensi kompresor pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan kompresor ulir tunggal pada beban 30% dengan <em>slide valve</em> penuh tanpa mempertimbangkan VSD.</p>
  </details>
  <details>
  <summary><h3>D. Port economizer pada kompresor ulir dan integrasi flash tank</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan lubang tengah casing rotor untuk memasukkan uap tekanan antara guna menaikkan kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan efek <em>superfeed/economizer</em> terhadap COP tanpa menambah ukuran kompresor booster (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Uap <em>flash</em> dari <em>subcooling</em> cairan masuk ke port tengah setelah ruang kompresi terpisah dari hisap; menaikkan kapasitas ~10%–20%.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q̇</em><sub>eco</sub> = kapasitas tambahan (kW); <em>Ẇ</em><sub>eco</sub> = kenaikan daya kompresor (kW); COP<sub>eco</sub> = efisiensi marginal tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah kompresor mendukung port economizer aktif pada rentang beban desain; hindari mengandalkan economizer saat <em>slide valve</em> turun di bawah ~70% kapasitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penambahan economizer menaikkan kapasitas dari 400 kW menjadi 468 kW (+17%) sementara daya motor naik dari 190 kW ke 208 kW (+9,5%). COP naik dari 400/190 ≈ 2,11 menjadi 468/208 = 2,25 (+6,9%). Latihan: hitung kenaikan COP persen bila kapasitas naik 15% dan daya naik 8%.</p>
  <h4>Batas Cakupan</h4><p>Desain katup anti-balik port economizer mengikuti rekomendasi spesifik pabrikan.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan siklus <em>subcooling</em> Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap economizer tetap bekerja efektif ketika kompresor beroperasi pada beban parsial sangat rendah.</p>
  </details>
  <details>
  <summary><h3>E. Pendinginan oli termosifon vs pendinginan oli injeksi cairan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua metode utama pembuangan panas oli pada sistem kompresor ulir amonia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis konsumsi daya dan dampak terhadap efisiensi total antara <em>thermosyphon oil cooling</em> dan <em>liquid injection</em> (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Termosifon memakai sirkulasi gravitasi cairan dari kondensor (lebih hemat daya); injeksi cairan menyuntikkan R-717 ke dalam rotor (sederhana tetapi menambah beban daya kompresor).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ẇ</em><sub>pen</sub> = tambahan daya akibat injeksi cairan (kW); <em>H</em><sub>ts</sub> = beda elevasi bejana termosifon di atas <em>oil cooler</em> (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan termosifon untuk kompresor > 75 kW guna menghindari penurunan efisiensi. Pastikan elevasi bejana penerima termosifon memenuhi syarat pabrikan (lazim ≥ 1,8 m).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: injeksi cairan langsung untuk membuang panas oli 60 kW menyebabkan kompresor memproses uap ekstra sehingga daya naik sekitar 8 kW (dari 160 kW ke 168 kW, +5%). Dengan termosifon, panas dibuang langsung ke kondensor tanpa menaikkan kerja kompresi. Latihan: hitung tambahan energi tahunan bila kenaikan 8 kW berlangsung 6.500 jam/tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci tata letak sambungan pipa water-cooled oil cooler untuk daerah berair keras.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan desain kondensor evaporatif Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasang pendingin oli injeksi cairan pada pabrik besar yang beroperasi 8.000 jam/tahun tanpa menghitung biaya listrik ekstra.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kondensor Evaporatif dan Pengelolaan Tekanan Kondensasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perpindahan panas dan massa pada kondensor evaporatif, pengelolaan kualitas air, pengendalian tekanan kondensasi mengambang (floating head pressure), serta pembuangan gas non-kondensabel (Stoecker (1998)).</p>
  <details>
  <summary><h3>A. Prinsip perpindahan panas evaporatif dan ketergantungan pada suhu bola basah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kondensor evaporatif mencapai suhu kondensasi jauh lebih rendah daripada kondensor udara kering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan suhu bola basah (<em>wet-bulb</em>) ambien dan kapasitas penolakan kalor (THR) untuk memilih kondensor (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Penguapan sebagian air sirkulasi menyerap kalor laten; pendekatan suhu terhadap <em>wet-bulb</em> bukan <em>dry-bulb</em>; lebih kompak untuk kapasitas MW.</p>
  <h4>Definisi &amp; notasi</h4><p>THR = <em>Q̇</em><sub>evap</sub> + <em>Ẇ</em><sub>comp</sub> (kW); <em>T</em><sub>wb</sub> = suhu bola basah (°C); <em>T</em><sub>cond</sub> = suhu kondensasi (°C); Δ<em>T</em><sub>wb</sub> = pendekatan <em>T</em><sub>cond</sub> − <em>T</em><sub>wb</sub> (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung THR total, lalu tentukan <em>T</em><sub>cond</sub> = <em>T</em><sub>wb</sub> + Δ<em>T</em><sub>wb</sub> (pendekatan lazim 6–10 K untuk desain ekonomis). Terapkan faktor koreksi <em>T</em><sub>wb</sub> dari tabel pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik membutuhkan <em>Q̇</em><sub>evap</sub> = 600 kW dengan <em>Ẇ</em><sub>comp</sub> = 220 kW, maka THR = 820 kW. Pada iklim tropis dengan <em>T</em><sub>wb</sub> = 27°C dan pendekatan 8 K, suhu kondensasi desain adalah 27 + 8 = 35°C. Latihan: hitung THR bila beban evaporasi 450 kW dengan COP sistem 2,25.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain menara pendingin terpisah pada sistem <em>chiller</em> sekunder air.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan keluaran siklus dari Bab 3 dan pendingin oli termosifon Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Merancang kondensor evaporatif memakai suhu bola kering (<em>dry-bulb</em>) sehingga kapasitas menjadi terlalu kecil di daerah lembap.</p>
  </details>
  <details>
  <summary><h3>B. Neraca air sirkulasi: penguapan, blowdown, drift, dan make-up</h3></summary>
  <p><strong>Catatan:</strong> Mengitung kebutuhan pasokan air bersih dan pembuangan air pekat untuk mencegah kerak pada koil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan siklus konsentrasi (COC) guna menentukan laju <em>blowdown</em> dan total air <em>make-up</em> (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Penguapan murni meninggalkan mineral terlarut; laju penguapan ≈ 0,43 L/s per MW THR; <em>blowdown</em> menjaga TDS dan kesadahan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>ṁ</em><sub>e</sub> = laju penguapan (kg/s); <em>ṁ</em><sub>b</sub> = laju <em>blowdown</em> (kg/s); <em>ṁ</em><sub>m</sub> = <em>make-up</em> (kg/s); COC = siklus konsentrasi (−).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <em>ṁ</em><sub>e</sub> = THR/<em>h</em><sub>fg,air</sub> (<em>h</em><sub>fg,air</sub> ≈ 2.430 kJ/kg), lalu <em>ṁ</em><sub>b</sub> = <em>ṁ</em><sub>e</sub>/(COC − 1), dan <em>ṁ</em><sub>m</sub> = <em>ṁ</em><sub>e</sub> + <em>ṁ</em><sub>b</sub> (mengabaikan <em>drift</em> kecil).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kondensor dengan THR = 1.000 kW menguapkan air <em>ṁ</em><sub>e</sub> = 1.000/2.430 ≈ 0,412 kg/s (1.481 L/h). Pada COC = 4, laju <em>blowdown</em> = 0,412/(4 − 1) ≈ 0,137 kg/s (494 L/h), sehingga air <em>make-up</em> total = 0,412 + 0,137 = 0,549 kg/s (1.975 L/h). Latihan: hitung <em>ṁ</em><sub>b</sub> dan <em>ṁ</em><sub>m</sub> bila COC dinaikkan menjadi 5.</p>
  <h4>Batas Cakupan</h4><p>Program pengolahan kimia biosida untuk pengendalian <em>Legionella</em> merujuk pada pedoman higienis air industri tersendiri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi efisiensi perpindahan panas jangka panjang pada audit energi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menutup saluran <em>blowdown</em> demi menghemat air sehingga kerak kalsium mengisolasi pipa koil kondensor.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian tekanan kondensasi mengambang (floating head pressure)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan penurunan suhu malam atau musim dingin untuk menekan daya kompresor secara nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi penghematan daya kompresor akibat penurunan <em>T</em><sub>cond</sub> menuju batas minimum sistem (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Pengendalian kipas VFD bertahap; penurunan <em>p</em><sub>cond</sub> menghemat ~2%–3% daya per °C; batas bawah dijaga untuk menjamin kerja katup ekspansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ<em>T</em><sub>cond</sub> = penurunan suhu kondensasi (K); Δ<em>Ẇ</em> = penghematan daya (%); <em>p</em><sub>min</sub> = tekanan minimum operasi (kPa g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan <em>setpoint</em> tekanan mengikuti <em>T</em><sub>wb</sub> aktual sambil memantau kecukupan diferensial tekanan pada katup ekspansi dan injeksi oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor 250 kW beroperasi pada malam hari ketika suhu kondensasi dapat turun dari +35°C ke +29°C (Δ<em>T</em> = 6 K). Pada penghematan 2,5%/K, daya turun sekitar 15% (menghemat 37,5 kW). Latihan: hitung penghematan daya kW bila motor 180 kW turun 4 K dengan faktor 2,2%/K.</p>
  <h4>Batas Cakupan</h4><p>Pada suhu ambien di bawah 0°C, kontrol <em>anti-freeze</em> bak penampung air kondensor wajib diaktifkan.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan penyesuaian <em>Vi</em> kompresor ulir pada Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengunci tekanan kondensasi konstan +35°C sepanjang tahun padahal suhu luar malam hari turun ke +22°C.</p>
  </details>
  <details>
  <summary><h3>D. Drainase kondensat koil ganda dan pencegahan gas trap</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penumpukan cairan atau kantong uap pada kondensor paralel berkapasitas berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang <em>equalizer line</em> dan <em>P-trap</em> cairan pada saluran keluar kondensor menuju HPR (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Pipa <em>equalizer</em> tekanan antara puncak HPR dan saluran keluar kondensor; prinsip <em>dropleg</em> vertikal untuk menampung perbedaan jatuh tekanan antar-koil.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ<em>p</em><sub>coil</sub> = beda jatuh tekanan dua koil paralel (Pa); <em>H</em><sub>trap</sub> = tinggi minimum <em>dropleg</em> cairan = Δ<em>p</em><sub>coil</sub>/(ρ<sub>L</sub> · <em>g</em>) (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang jalur <em>equalizer</em> berukuran cukup dan buat <em>dropleg</em> vertikal ke HPR dengan tinggi minimal melebihi perbedaan jatuh tekanan maksimum antar-kondensor paralel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua kondensor paralel mengalami beda jatuh tekanan Δ<em>p</em> = 6,5 kPa dengan ρ<sub>L</sub> = 588 kg/m<sup>3</sup>. Tinggi minimum <em>dropleg</em> cairan adalah 6.500/(588 × 9,81) ≈ 1,13 m (praktis dipilih ≥ 1,5 m untuk margin aman). Latihan: hitung tinggi <em>dropleg</em> minimum bila beda jatuh tekanan mencapai 9,0 kPa.</p>
  <h4>Batas Cakupan</h4><p>Tata letak baja penyangga struktur kondensor di atap berada pada ranah Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Melengkapi koneksi HPR pada Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran dua kondensor paralel langsung ke pipa datar tanpa <em>dropleg</em> atau pipa <em>equalizer</em>.</p>
  </details>
  <details>
  <summary><h3>E. Auto-purger gas non-kondensabel dan titik pengambilan yang tepat</h3></summary>
  <p><strong>Catatan:</strong> Membuang udara terjebak secara kontinu tanpa melepaskan uap amonia berlebih ke lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lokasi pemasangan titik <em>purge</em> pada bagian terdingin/tertenang kondensor dan prosedur pengurasan aman (ANSI/IIAR 6-2025; Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Udara berkumpul di ujung saluran kondensat sebelum menuju HPR; <em>auto-purger</em> mendinginkan campuran uap agar NH3 mengembun kembali dan hanya udara yang keluar lewat perangkap air.</p>
  <h4>Definisi &amp; notasi</h4><p><em>p</em><sub>excess</sub> = <em>p</em><sub>total</sub> − <em>p</em><sub>sat</sub>(<em>T</em><sub>liq</sub>) (kPa); <em>V̇</em><sub>purge</sub> = laju pembuangan udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan titik <em>purge</em> dari puncak <em>dropleg</em> kondensor dan puncak HPR. Alirkan gas buangan ke drum air penyerap sesuai ketentuan lingkungan lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemantauan rutin menunjukkan <em>p</em><sub>total</sub> = 1.390 kPa abs sementara <em>T</em><sub>liq</sub> keluar = +34°C (<em>p</em><sub>sat</sub> = 1.312 kPa abs), berarti terdapat tekanan udara 78 kPa. Setelah <em>auto-purger</em> berjalan 4 jam, <em>p</em><sub>total</sub> turun menjadi 1.318 kPa abs (udara berkurang 92,3%). Latihan: hitung persentase penurunan tekanan udara bila sisa tekanan berlebih turun dari 90 kPa menjadi 15 kPa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur perizinan pembuangan uap kimia setempat.</p>
  <h4>Keterkaitan</h4><p>Menutup masalah kontaminasi gas non-kondensabel dari Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>purging</em> manual langsung ke udara terbuka tanpa drum air penyerap dan alat pelindung pernapasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Evaporator Industri, Pemilihan Fin Pitch, dan Metode Defrost Gas Panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan koil pendingin udara industri, jarak sirip (fin pitch) terhadap penumpukan bunga es, serta perancangan siklus defrost gas panas yang aman (Stoecker (1998)).</p>
  <details>
  <summary><h3>A. Pemilihan evaporator bersirip, TD desain, dan pengendalian kelembapan</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan kapasitas pendinginan dengan laju pengeringan produk di dalam ruang dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan selisih suhu evaporasi-ruang (TD) yang sesuai untuk ruang <em>chill</em> maupun <em>freeze</em> (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>TD = <em>T</em><sub>room</sub> − <em>T</em><sub>evap</sub>; TD kecil (4–6 K) menjaga kelembapan tinggi (sayur/daging segar); TD lebih besar (6–8 K) untuk ruang beku atau <em>blast freezer</em>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q̇</em> = <em>U</em> · <em>A</em> · LMTD (W); TD = <em>T</em><sub>room</sub> − <em>T</em><sub>evap</sub> (K); RH = kelembapan relatif (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih nilai TD sesuai kebutuhan produk terlebih dahulu sebelum menentukan luas permukaan koil <em>A</em>. Evaluasi <em>face velocity</em> udara (lazim 2–3,5 m/s) guna mencegah percikan air kondensat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang dingin memiliki beban <em>Q̇</em> = 45 kW, koefisien <em>U</em> = 25 W/(m<sup>2</sup>·K), dan TD desain 6 K. Luas perpindahan panas minimum adalah <em>A</em> = 45.000/(25 × 6) = 300 m<sup>2</sup>. Jika TD dinaikkan menjadi 8 K, luas turun ke 225 m<sup>2</sup> namun udara menjadi lebih kering. Latihan: hitung luas koil yang dibutuhkan untuk beban 60 kW dengan <em>U</em> = 28 W/(m<sup>2</sup>·K) dan TD = 5 K.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koefisien konveksi detail per baris pipa tidak diturunkan penuh di sini.</p>
  <h4>Keterkaitan</h4><p>Menentukan kebutuhan permukaan untuk beban Bab 11 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengecilkan ukuran evaporator dengan memperbesar TD pada ruang simpan buah/sayur sehingga produk cepat layu.</p>
  </details>
  <details>
  <summary><h3>B. Jarak sirip (fin pitch) dan penumpukan bunga es pada suhu rendah</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penyumbatan aliran udara akibat pembekuan uap air pada sirip evaporator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih <em>fin pitch</em> (mm atau FPI) sesuai temperatur ruang dan frekuensi siklus <em>defrost</em> (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Sirip rapat (3–4 mm) untuk ruang > +2°C; sirip lebar (6–10 mm) untuk ruang beku −18°C hingga −30°C; sirip bertahap (<em>dual fin spacing</em>) di sisi masuk udara.</p>
  <h4>Definisi &amp; notasi</h4><p>FPI = sirip per inci (1 inci = 25,4 mm); <em>s</em><sub>fin</sub> = jarak antar-sirip (mm); Δ<em>p</em><sub>air</sub> = jatuh tekan udara (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan FPI ke milimeter dengan <em>s</em><sub>fin</sub> = 25,4/FPI. Naikkan jarak sirip pada ruangan dengan infiltrasi uap air tinggi agar interval antar-<em>defrost</em> lebih panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: evaporator berkapasitas 3 FPI memiliki jarak sirip 25,4/3 ≈ 8,47 mm (cocok untuk ruang −25°C), sedangkan koil 6 FPI memiliki jarak 25,4/6 ≈ 4,23 mm (rentan tersumbat cepat di bawah −10°C). Latihan: hitung jarak sirip mm untuk koil 4 FPI dan tentukan kecocokannya untuk ruang −20°C.</p>
  <h4>Batas Cakupan</h4><p>Geometri khusus koil <em>bare-tube</em> gravitasi dibahas sebagai alternatif tanpa kipas saja.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan beban laten infiltrasi pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang evaporator bersirip rapat (8 FPI) milik ruang <em>chill</em> di dalam <em>blast freezer</em> −35°C.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip defrost gas panas (hot-gas defrost) dan siklus tekanan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan energi kondensasi uap panas dari sisi tekan kompresor untuk mencairkan es dari dalam pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tahapan <em>pump-out</em>, injeksi gas panas, <em>equalizing</em>, dan <em>bleed-down</em> guna menjaga efisiensi dan keamanan (Stoecker (1998); ANSI/IIAR 2-2021).</p>
  <h4>Poin bahasan</h4><p>Waktu leleh lebih cepat (~15–25 menit) dibanding <em>electric defrost</em>; energi diperoleh dari uap buang kompresor; batas kapasitas simultan ≤ 25%–33% total evaporator.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q̇</em><sub>def</sub> = energi leleh es (kJ); <em>L</em><sub>f</sub> = panas laten lebur es (334 kJ/kg); <em>m</em><sub>frost</sub> = massa bunga es (kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kebutuhan panas pencairan <em>Q̇</em><sub>def</sub> = <em>m</em><sub>frost</sub> · <em>L</em><sub>f</sub> / η<sub>def</sub>, lalu tentukan laju uap panas <em>ṁ</em><sub>hg</sub> = <em>Q̇</em><sub>def</sub> / (<em>t</em><sub>def</sub> · <em>h</em><sub>fg,cond</sub>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: evaporator mengumpulkan 40 kg bunga es dan wajib dicairkan dalam 20 menit (1.200 s) dengan efisiensi termal η<sub>def</sub> = 0,55. Energi diperlukan = 40 × 334 / 0,55 ≈ 24.291 kJ. Dengan <em>h</em><sub>fg</sub> gas panas pada +25°C sebesar 1.166 kJ/kg, laju gas panas = 24.291/(1.200 × 1.166) ≈ 0,0174 kg/s. Latihan: hitung energi leleh untuk 60 kg bunga es pada η<sub>def</sub> = 0,60.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi detail katup <em>relief regulator</em> dan <em>soft-start</em> dibahas sesuai instruksi pabrikan katup.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pencegahan <em>liquid hammer</em> pada Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>defrost</em> gas panas serentak pada lebih dari separuh kapasitas pabrik sehingga tekanan hisap naik tak terkendali.</p>
  </details>
  <details>
  <summary><h3>D. Defrost elektrik vs air vs gas panas: kriteria pemilihan teknis</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebutuhan daya, keamanan, dan kesesuaian skala tiap metode pencairan bunga es.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan metode <em>defrost</em> terbaik berdasarkan ukuran pabrik, ketersediaan air, dan suhu ruang (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Elektrik (instalasi sederhana namun menambah beban panas permanen); air (efektif untuk ruang besar + suhu tinggi tetapi butuh drainase baik); gas panas (paling hemat energi untuk sistem R-717 besar).</p>
  <h4>Definisi &amp; notasi</h4><p><em>E</em><sub>def</sub> = energi listrik/termal per siklus (kWh); <em>N</em><sub>siklus</sub> = jumlah siklus/hari; <em>t</em><sub>off</sub> = waktu henti ruang (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung biaya energi harian <em>E</em><sub>hari</sub> = <em>P</em><sub>def</sub> · <em>t</em><sub>def</sub> · <em>N</em><sub>siklus</sub> untuk dibandingkan terhadap kehilangan kapasitas ruang selama <em>defrost</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang dingin menggunakan pemanas <em>defrost</em> elektrik 12 kW selama 30 menit, 4 kali sehari. Energi langsung = 12 × 0,5 × 4 = 24 kWh/hari (≈ 8.760 kWh/tahun). Sekitar 40%–60% energi tersebut menjadi beban panas tambahan ke dalam ruang dingin yang harus dibuang kompresor kembali. Latihan: hitung energi listrik langsung per tahun bila daya pemanas 18 kW selama 25 menit, 3 kali sehari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan sistem <em>brine defrost</em> glikol khusus.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke audit beban energi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai pemanas elektrik pada pabrik besar R-717 tanpa memperhitungkan penalti beban balik termal.</p>
  </details>
  <details>
  <summary><h3>E. Penghindaran carry-over tetesan air dan pemanasan drainase</h3></summary>
  <p><strong>Catatan:</strong> Mencegah air lelehan membeku kembali di baki penampung maupun lantai ruang beku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kemiringan saluran <em>drain</em>, pemanas pipa buang, dan <em>P-trap</em> di luar ruang dingin (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Kemiringan minimum pipa <em>drain</em> 1%–2%; <em>drain pan</em> dilengkapi pita pemanas; <em>water trap</em> ditempatkan di sisi hangat untuk mencegah infiltrasi udara lembap.</p>
  <h4>Definisi &amp; notasi</h4><p><em>S</em> = kemiringan pipa (%); Δ<em>z</em> = beda elevasi (mm); <em>L</em><sub>d</sub> = panjang pipa buang (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan beda tinggi minimum Δ<em>z</em> = (<em>S</em>/100) · <em>L</em><sub>d</sub> dan pastikan kipas evaporator berhenti penuh selama fase <em>drip time</em> (2–5 menit) setelah <em>defrost</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: panjang saluran buang dari <em>drain pan</em> ke dinding luar adalah <em>L</em><sub>d</sub> = 6,5 m dengan kemiringan desain 2%. Beda elevasi minimum adalah Δ<em>z</em> = 0,02 × 6.500 = 130 mm. Latihan: hitung Δ<em>z</em> minimum untuk pipa sepanjang 9,0 m dengan kemiringan 1,5%.</p>
  <h4>Batas Cakupan</h4><p>Detail pemilihan kapasitas listrik pemanas pita <em>trace heating</em> mengikuti katalog pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek keandalan evaporator sebelum pembahasan perpipaan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan kipas segera setelah gas panas berhenti sehingga sisa air terlempar dan membeku di depan kisi evaporator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Perpipaan Amonia, Penurunan Tekanan, dan Pengendalian Liquid Hammer</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kriteria kecepatan, jatuh tekanan izin, tata letak perpipaan bebas kantong cairan, dan mitigasi bahaya hidraulik liquid hammer pada jaringan R-717 (Stoecker (1998); ANSI/IIAR 2-2021).</p>
  <details>
  <summary><h3>A. Kriteria kecepatan dan jatuh tekanan saluran hisap, buang, dan cairan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan dimensi pipa yang seimbang antara rugi gesekan, biaya baja, dan keamanan aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan fluida dan membatasi jatuh tekanan ekuivalen Δ<em>T</em><sub>sat</sub> pada jalur utama amonia (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Pipa cairan: kecepatan 0,5–1,2 m/s (Δ<em>p</em> rendah agar tidak <em>flashing</em>); pipa hisap kering: Δ<em>T</em><sub>sat</sub> ≤ 0,5–1,0 K; pipa buang: Δ<em>T</em><sub>sat</sub> ≤ 0,5 K.</p>
  <h4>Definisi &amp; notasi</h4><p><em>v</em> = <em>V̇</em>/<em>A</em> (m/s); Δ<em>p</em><sub>f</sub> = <em>f</em>(<em>L</em>/<em>D</em>)(ρ<em>v</em><sup>2</sup>/2) (Pa); <em>D</em> = diameter dalam pipa (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih diameter nominal Schedule 40/80, hitung kecepatan <em>v</em> = 4<em>V̇</em>/(π<em>D</em><sup>2</sup>), lalu evaluasi jatuh tekanan Darcy–Weisbach dan ubah ke Δ<em>T</em><sub>sat</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cairan R-717 mengalir pada <em>V̇</em> = 0,0018 m<sup>3</sup>/s (1,8 L/s) dalam pipa baja berdiameter dalam <em>D</em> = 52,5 mm (<em>A</em> = π×0,0525<sup>2</sup>/4 ≈ 2,165 × 10<sup>−3</sup> m<sup>2</sup>). Kecepatannya <em>v</em> = 0,0018/0,002165 ≈ 0,83 m/s (aman dalam rentang 0,5–1,2 m/s). Latihan: hitung kecepatan bila pipa diperkecil ke <em>D</em> = 40,9 mm.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koefisien gesekan <em>f</em> memakai diagram Moody atau persamaan Colebrook.</p>
  <h4>Keterkaitan</h4><p>Menjadi kelanjutan teknis desain pompa Bab 5 dan bejana Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memperkecil pipa hisap demi menghemat biaya baja hingga jatuh tekanan menaikkan daya kompresor secara permanen.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan ekspansi termal dan penyangga pipa bersuhu dingin</h3></summary>
  <p><strong>Catatan:</strong> Mencegah tegangan lentur berlebih akibat perubahan suhu antara operasi dingin (−40°C) dan perawatan (+30°C).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pemuaian/penyusutan panjang pipa baja karbon serta jarak tumpuan aman (ANSI/IIAR 2-2021).</p>
  <h4>Poin bahasan</h4><p>Koefisien muai termal baja karbon α ≈ 11,7 × 10<sup>−6</sup> /K; kebutuhan <em>expansion loop</em> berbentuk U; pemakaian <em>insulated pipe shoe</em> anti-jembatan termal.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ<em>L</em> = α · <em>L</em> · Δ<em>T</em> (m); α = koefisien muai termal (K<sup>−1</sup>); <em>L</em> = panjang jalur lurus (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penyusutan total antara suhu pemasangan (+30°C) dan suhu operasi terendah (−40°C), lalu tempatkan titik jangkar dan <em>loop</em> ekspansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa lurus baja sepanjang <em>L</em> = 60 m dipasang pada +30°C dan didinginkan hingga −40°C (Δ<em>T</em> = 70 K). Penyusutan panjang Δ<em>L</em> = 11,7 × 10<sup>−6</sup> × 60 × 70 ≈ 0,0491 m (49,1 mm). Latihan: hitung penyusutan pipa sepanjang 45 m dari +28°C ke −25°C.</p>
  <h4>Batas Cakupan</h4><p>Analisis tegangan pipa elemen hingga mengikuti standar ASME B31.5.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan integritas isolasi termal pipa pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengelas tumpuan baja langsung ke pipa dingin tanpa sepatu insulasi sehingga terbentuk jembatan beku dan kondensasi.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme bahaya hydraulic shock / liquid hammer akibat gas panas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana lonjakan tekanan akibat kondensasi cepat uap panas dapat memecahkan katup dan pipa baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besarnya lonjakan tekanan impulsif Joukowsky sebagai pengingat tingkat bahaya <em>liquid hammer</em> (Stoecker (1998); ANSI/IIAR 2-2021).</p>
  <h4>Poin bahasan</h4><p>Penyebab: uap panas bertemu cairan dingin diam; <em>slug</em> cairan melesat lalu membentur katup/siku; urutan pembukaan katup bertahap sangat kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ<em>p</em><sub>surge</sub> = ρ · <em>a</em> · Δ<em>v</em> (Pa); ρ = massa jenis cairan R-717 (kg/m<sup>3</sup>); <em>a</em> = kecepatan gelombang (~1.300 m/s); Δ<em>v</em> = perubahan kecepatan (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan Joukowsky untuk menunjukkan skala lonjakan tekanan bila aliran berhenti mendadak. Pastikan pengeringan cairan koil selesai sebelum katup gas panas membuka penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila sebuah <em>slug</em> cairan R-717 (ρ = 665 kg/m<sup>3</sup>, <em>a</em> = 1.300 m/s) melaju pada Δ<em>v</em> = 5 m/s dan terhenti seketika pada katup, lonjakan tekanan teoretis Δ<em>p</em> = 665 × 1.300 × 5 ≈ 4,32 MPa (43,2 bar) di atas tekanan operasi. Latihan: hitung Δ<em>p</em><sub>surge</sub> bila Δ<em>v</em> = 8 m/s.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ideal mengabaikan elastisitas dinding pipa dan bantalan gas terperangkap.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa <em>soft-start</em> dan urutan katup wajib dipatuhi pada Bab 9C dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membuka katup utama gas panas dengan cepat ke dalam evaporator yang masih penuh cairan amonia dingin.</p>
  </details>
  <details>
  <summary><h3>D. Isolasi katup, jalur double-block-and-bleed, dan pencegahan trapped liquid</h3></summary>
  <p><strong>Catatan:</strong> Melindungi pipa cairan dari ledakan hidrostatik saat dua katup penutup sama-sama tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip ekspansi termal cairan terperangkap dan kewajiban pemasangan katup pelepas hidrostatik (ANSI/IIAR 2-2021).</p>
  <h4>Poin bahasan</h4><p>Cairan R-717 memuai cepat bila suhunya naik; tekanan dalam pipa tertutup penuh cairan melonjak ratusan bar dalam sedikit derajat; wajib memasang <em>hydrostatic relief valve</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ<em>p</em><sub>trap</sub> ≈ (β/κ) · Δ<em>T</em> (Pa); β = koefisien ekspansi termal volumetrik; κ = kompresibilitas isotermal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi setiap segmen pipa cairan di antara dua katup isolasi (termasuk solenoid dan <em>check valve</em>); pasang <em>hydrostatic relief</em> yang bermuara aman ke sisi bertekanan rendah atau bejana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aturan praktis untuk amonia cair terperangkap menunjukkan kenaikan tekanan dapat melampaui 0,7–1,0 MPa per kenaikan 1 K. Kenaikan suhu ruang mesin sebesar 15 K pada segmen terperangkap dapat menghasilkan tambahan 10,5–15 MPa (105–150 bar) yang melampaui rating pipa standar. Latihan: mengapa dua katup solenoid dan satu <em>check valve</em> di antara kondensor dan HPR harus dianalisis untuk risiko <em>trapped liquid</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan gambar P&amp;ID berstempel insinyur terdaftar.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian wajib audit keselamatan ruang mesin Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menutup kedua katup manual pada pipa berisi cairan penuh lalu meninggalkan ruang tanpa melepas tekanan.</p>
  </details>
  <details>
  <summary><h3>E. Identifikasi warna dan penandaan pipa amonia sesuai pedoman IIAR</h3></summary>
  <p><strong>Catatan:</strong> Memastikan operator dan tim tanggap darurat mengenali fasa, tekanan, dan arah aliran seketika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan standar label pipa R-717 berdasarkan warna, fasa (cair/uap), tingkat tekanan, dan panah arah aliran (ANSI/IIAR 2-2021).</p>
  <h4>Poin bahasan</h4><p>Pita warna (kuning/hijau/biru/merah menurut kode fasilitas/IIAR Bulletin 114); label teks 'AMMONIA' jelas; kode <em>HTR/LTR/HGD/CD</em>; panah arah aliran.</p>
  <h4>Definisi &amp; notasi</h4><p>HTR = hisap suhu tinggi; LTR = hisap suhu rendah; HGD = gas panas defrost; LRS = suplai cairan pompa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang label di setiap perubahan arah, kedua sisi dinding/partisi, serta di dekat setiap katup isolasi dan akses tangga dengan jarak maksimum seragam (~6–12 m).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa lurus sepanjang 36 m menembus satu dinding ruang mesin. Dengan penempatan wajib tiap 9 m ditambah dua titik di kedua sisi dinding, dibutuhkan minimum 4 + 2 = 6 set penanda lengkap (nama refrigeran, fasa, status tekanan, panah). Latihan: sebutkan empat informasi wajib pada label penanda pipa amonia.</p>
  <h4>Batas Cakupan</h4><p>Variasi skema warna lokal wajib dipadukan dengan daftar legenda warna yang dipasang di ruang mesin.</p>
  <h4>Keterkaitan</h4><p>Mendukung prosedur inspeksi tahunan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan pipa terisolasi tanpa label sehingga tim darurat salah menutup katup saat terjadi kebocoran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Perancangan Cold Storage: Zona Chill, Freeze, dan Deep-Freeze</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas klasifikasi suhu, kelembapan relatif, tata letak dermaga muat (loading dock), pengendalian infiltrasi, serta kapasitas simpan palet pada gudang berpendingin industri (Stoecker (1998)).</p>
  <details>
  <summary><h3>A. Klasifikasi zona chill, freeze, dan deep-freeze serta target kelembapan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan parameter lingkungan ruang simpan sesuai jenis komoditas dan umur simpan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan zona <em>chill</em> (0°C hingga +4°C), <em>freeze</em> (−18°C hingga −22°C), dan <em>deep-freeze</em> (−25°C hingga −30°C) beserta target RH (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Ruang <em>chill</em> menjaga produk segar tidak membeku; <em>freeze</em> menghentikan aktivitas mikroba utama; <em>deep-freeze</em> menekan degradasi lemak/tekstur ikan bernilai tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>T</em><sub>room</sub> = temperatur udara ruang (°C); RH = kelembapan relatif (%); <em>T</em><sub>dp</sub> = titik embun (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih rentang suhu dan RH menurut jenis komoditas, lalu tetapkan Δ<em>T</em> evaporasi (TD) yang sesuai pada Bab 9A agar susut bobot tetap rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gudang memiliki 3 zona: ruang <em>chill</em> daging segar (+1°C, RH 88%), ruang <em>freeze</em> daging beku (−20°C, RH 85%), dan ruang <em>deep-freeze</em> tuna sashimi (−28°C). Selisih suhu antar-ruang <em>chill</em> ke <em>freeze</em> sebesar 21 K, sedangkan <em>chill</em> ke <em>deep-freeze</em> 29 K. Latihan: tentukan tiga pasangan parameter (suhu dan TD) yang cocok untuk masing-masing zona tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur sertifikasi mutu pangan HACCP secara hukum.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan beban transmisi dinding pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan ruang <em>chill</em> dan <em>freeze</em> di balik satu kontroler suhu tanpa mempertimbangkan perbedaan kelembapan.</p>
  </details>
  <details>
  <summary><h3>B. Kapasitas simpan palet, densitas penyimpanan, dan rasio volume efektif</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi target tonase simpan menjadi luas lantai dan volume ruang dingin yang realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas palet dan volume udara total dengan memperhitungkan lorong forklift dan jarak bebas aliran udara (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Rasio pemanfaatan lantai lazim 45%–60% (tergantung rak selektif vs <em>drive-in</em>); jarak bebas di bawah evaporator dan terhadap dinding luar 150–300 mm.</p>
  <h4>Definisi &amp; notasi</h4><p><em>V</em><sub>tot</sub> = volume kotor ruang (m<sup>3</sup>); <em>m</em><sub>cap</sub> = kapasitas simpan (ton); ρ<sub>bulk</sub> = densitas curah efektif (kg/m<sup>3</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <em>m</em><sub>cap</sub> = <em>N</em><sub>palet</sub> × <em>m</em><sub>palet</sub>, lalu hitung <em>V</em><sub>tot</sub> = <em>A</em><sub>floor</sub> × <em>H</em><sub>clear</sub> dan periksa rasio ton/m<sup>3</sup> terhadap referensi industri (lazim 0,20–0,35 ton/m<sup>3</sup> untuk rak selektif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gudang berukuran 30 m × 20 m × 10 m memiliki <em>V</em><sub>tot</sub> = 6.000 m<sup>3</sup>. Bila menampung 1.600 posisi palet masing-masing 0,90 ton, kapasitas simpan <em>m</em><sub>cap</sub> = 1.440 ton, menghasilkan densitas efektif 1.440/6.000 = 0,24 ton/m<sup>3</sup>. Latihan: hitung kapasitas simpan maksimum untuk gudang 4.500 m<sup>3</sup> dengan densitas efektif 0,28 ton/m<sup>3</sup>.</p>
  <h4>Batas Cakupan</h4><p>Analisis struktur rak baja tahan beban gempa berada pada ranah Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Menjadi data awal ukuran geometri ruang untuk Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengisi gudang hingga menempel ke dinding luar atau menghalangi jalur semburan udara balik evaporator.</p>
  </details>
  <details>
  <summary><h3>C. Desain anteroom dan loading dock berpendingin untuk menekan infiltrasi</h3></summary>
  <p><strong>Catatan:</strong> Meminimalkan masuknya udara panas dan lembap saat aktivitas keluar-masuk truk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran ruang antara (<em>anteroom</em> +5°C hingga +10°C), <em>dock shelter</em>, dan tirai udara terhadap penurunan beban laten (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Beban infiltrasi pintu dapat mencapai 30%–50% total beban gudang ramai; penyekat pintu mekanis menurunkan laju pertukaran udara lembap.</p>
  <h4>Definisi &amp; notasi</h4><p><em>T</em><sub>ante</sub> = temperatur anteroom (°C); <em>f</em><sub>red</sub> = faktor reduksi infiltrasi (−); <em>w</em><sub>air</sub> = kelembapan spesifik udara (kg air/kg udara kering).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan selisih entalpi udara luar vs ruang beku secara langsung dibandingkan udara anteroom vs ruang beku untuk menilai penghematan beban infiltrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara luar +32°C/RH 75% (<em>h</em> ≈ 90 kJ/kg) memasuki ruang −20°C (<em>h</em> ≈ −18 kJ/kg) memberi Δ<em>h</em> = 108 kJ/kg. Dengan adanya <em>anteroom</em> +8°C/RH 60% (<em>h</em> ≈ 18 kJ/kg), selisih entalpi melalui pintu beku turun menjadi 18 − (−18) = 36 kJ/kg (turun 66,7%). Latihan: hitung penurunan persentase Δ<em>h</em> bila <em>anteroom</em> beroperasi pada +12°C (<em>h</em> ≈ 25 kJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan motor tirai udara merujuk pada kurva kecepatan angin pabrikan pintu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan infiltrasi Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Membuka pintu gudang beku −20°C langsung menghadap halaman terbuka beriklim tropis lembap.</p>
  </details>
  <details>
  <summary><h3>D. Pola aliran udara (air throw) dan penghindaran dead zone di rak tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan distribusi suhu merata di seluruh ketinggian rak tanpa titik panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang jangkauan semburan udara (<em>throw</em>) dan laju sirkulasi udara ruang dingin (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Jarak lempar udara evaporator harus mencapai 80%–100% panjang ruang (maks. ~25–30 m per sisi); laju sirkulasi lazim 10–25 ACH untuk ruang simpan.</p>
  <h4>Definisi &amp; notasi</h4><p>ACH = laju pergantian udara ruang per jam (jam<sup>−1</sup>); <em>V̇</em><sub>air</sub> = debit kipas total (m<sup>3</sup>/h); <em>V</em><sub>room</sub> = volume ruang (m<sup>3</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ACH = <em>V̇</em><sub>air</sub>/<em>V</em><sub>room</sub> dan pastikan tidak ada balok struktur yang membelokkan semburan udara langsung kembali ke sisi hisap evaporator (<em>short-circuiting</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang beku bervolume 4.000 m<sup>3</sup> dilayani 4 evaporator masing-masing 18.000 m<sup>3</sup>/h (total <em>V̇</em><sub>air</sub> = 72.000 m<sup>3</sup>/h). Laju sirkulasi = 72.000/4.000 = 18 ACH (sesuai untuk ruang beku stabil). Latihan: hitung jumlah unit evaporator 15.000 m<sup>3</sup>/h yang dibutuhkan untuk mencapai minimum 15 ACH di ruang 5.000 m<sup>3</sup>.</p>
  <h4>Batas Cakupan</h4><p>Simulasi CFD 3D tidak diwajibkan untuk desain ruang persegi standar tetapi berguna pada gudang tinggi kompleks.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan tata letak penempatan koil pada Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Menaruh evaporator di atas pintu dengan arah semburan menghadap balok baja sehingga terjadi arus pendek udara dingin.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian pintu cepat (rapid roll door) dan pencegahan bunga es di ambang</h3></summary>
  <p><strong>Catatan:</strong> Menekan waktu buka pintu otomatis dan menjaga kelancaran operasi forklift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh pengurangan waktu buka pintu harian terhadap penghematan energi infiltrasi (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Sensor radar pembuka cepat; kecepatan pintu 1,5–2,5 m/s; pemanas kusen anti-beku; <em>air curtain</em> horizontal/vertikal.</p>
  <h4>Definisi &amp; notasi</h4><p><em>t</em><sub>open</sub> = total waktu buka efektif (jam/hari); <em>Q̇</em><sub>inf</sub> = laju panas infiltrasi sesaat (kW); <em>E</em><sub>inf</sub> = energi infiltrasi harian (kWh/hari).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi infiltrasi harian <em>E</em><sub>inf</sub> = <em>Q̇</em><sub>inf</sub> · <em>t</em><sub>open</sub> sebelum dan sesudah pemasangan pintu cepat berkecepatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gudang memiliki laju infiltrasi sesaat 35 kW saat pintu terbuka. Pintu geser manual rata-rata terbuka 3,2 jam/hari (112,0 kWh/hari), sedangkan pintu cepat otomatis menurunkan waktu buka efektif menjadi 0,9 jam/hari (31,5 kWh/hari), menghemat 80,5 kWh/hari beban termal (≈ 29.383 kWh/tahun panas termal). Latihan: hitung penghematan beban termal per tahun bila <em>Q̇</em><sub>inf</sub> = 40 kW dan waktu buka turun dari 2,5 menjadi 0,8 jam/hari.</p>
  <h4>Batas Cakupan</h4><p>Konsumsi listrik motor pintu dan pita pemanas kusen relatif kecil namun wajib dimasukkan dalam audit penuh.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke audit energi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pintu geser manual yang dibiarkan terbuka selama operator forklift menata palet di luar.</p>
  </details>
  <details>
  <summary><h3>F. Pengoperasian ruang multipintu dan pencatatan pemetaan suhu (thermal mapping)</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi keseragaman suhu nyata setelah gudang mulai terisi produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur pemetaan suhu multi-titik untuk memastikan seluruh zona mematuhi toleransi simpan (ANSI/IIAR 7-2025; Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Penempatan <em>data logger</em> terkalibrasi pada sudut ruang, dekat pintu, depan evaporator, dan pusat tumpukan; pemantauan minimum 24–72 jam saat beban normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ<em>T</em><sub>spread</sub> = <em>T</em><sub>max</sub> − <em>T</em><sub>min</sub> (K); <em>T</em><sub>set</sub> = suhu sasaran ruang (°C); toleransi farmasi ±2 K atau pangan ±1–2 K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih <em>T</em><sub>max</sub> − <em>T</em><sub>min</sub> di seluruh titik sensor; apabila melampaui toleransi, evaluasi ulang penyetelan kipas, <em>baffle</em>, atau jadwal <em>defrost</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil pemetaan 12 titik sensor di ruang beku −20°C mencatat suhu terendah −21,2°C dan tertinggi −17,4°C (di dekat pintu). Rentang sebaran Δ<em>T</em><sub>spread</sub> = 3,8 K, melampaui toleransi ±1,5 K sehingga perlu penyesuaian tirai udara pintu. Latihan: bila <em>T</em><sub>max</sub> = −18,8°C dan <em>T</em><sub>min</sub> = −21,0°C, apakah memenuhi toleransi sebaran ≤ 2,5 K?</p>
  <h4>Batas Cakupan</h4><p>Validasi kualifikasi OQ/PQ farmasi resmi mengikuti pedoman GDP/WHO tersendiri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain ruang (Bab 11) dengan rantai dingin farmasi (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu sensor suhu dinding di dekat semburan evaporator untuk mewakili seluruh gudang besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Perhitungan Beban Pendinginan Ruang Dingin Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan lima komponen utama beban pendinginan industri (transmisi, produk, infiltrasi, internal, dan faktor keamanan) untuk menentukan kapasitas mesin yang akurat (Stoecker (1998)).</p>
  <details>
  <summary><h3>A. Beban transmisi selubung: dinding, atap, lantai, dan efek radiasi surya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perambatan kalor konduksi-konveksi menembus panel insulasi dari lingkungan ke ruang dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan persamaan transmisi <em>Q̇</em> = <em>U</em> · <em>A</em> · Δ<em>T</em> termasuk koreksi suhu atap akibat radiasi matahari (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Panel sandwich PU/PIR; nilai <em>U</em> = 1/<em>R</em><sub>tot</sub>; tambahan Δ<em>T</em><sub>sol</sub> pada atap dan dinding barat/timur (+5 hingga +10 K di daerah tropis).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q̇</em><sub>trans</sub> = beban transmisi (W); <em>U</em> = koefisien perpindahan panas menyeluruh (W/(m<sup>2</sup>·K)); <em>A</em> = luas permukaan (m<sup>2</sup>); Δ<em>T</em> = beda suhu efektif (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tiap bidang secara terpisah (dinding utara/selatan/timur/barat, atap, lantai) dengan <em>Q̇</em><sub>i</sub> = <em>U</em><sub>i</sub> · <em>A</em><sub>i</sub> · Δ<em>T</em><sub>i</sub>, lalu jumlahkan seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: atap panel PU 150 mm memiliki <em>U</em> = 0,16 W/(m<sup>2</sup>·K) dan luas <em>A</em> = 600 m<sup>2</sup>. Ruang beku −20°C dengan suhu udara luar efektif atap (termasuk efek matahari) +42°C memberi Δ<em>T</em> = 62 K. Beban atap <em>Q̇</em> = 0,16 × 600 × 62 = 5.952 W (5,95 kW). Latihan: hitung beban dinding seluas 200 m<sup>2</sup> dengan <em>U</em> = 0,16 W/(m<sup>2</sup>·K) dan Δ<em>T</em> = 52 K.</p>
  <h4>Batas Cakupan</h4><p>Jembatan termal rangka baja struktural ditambahkan sebagai faktor koreksi terpisah (umumnya 5%–10%).</p>
  <h4>Keterkaitan</h4><p>Menentukan kebutuhan ketebalan insulasi pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai suhu udara teduh (+30°C) untuk atap seng gelap yang terjemur matahari langsung (+45°C–55°C).</p>
  </details>
  <details>
  <summary><h3>B. Beban produk: panas sensibel, panas laten beku, dan panas respirasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi yang dilepas produk saat didinginkan, dibekukan, dan disimpan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan komponen kalor di atas titik beku, kalor laten pembekuan, di bawah titik beku, serta respirasi buah/sayur segar (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Tiga fase penurunan suhu produk pangan; kalor respirasi hanya berlaku pada komoditas segar (buah/sayur) di zona <em>chill</em>; pengaruh kemasan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q</em><sub>prod</sub> = <em>m</em>[<em>c</em><sub>p,1</sub>(<em>T</em><sub>in</sub> − <em>T</em><sub>f</sub>) + <em>L</em><sub>f</sub> + <em>c</em><sub>p,2</sub>(<em>T</em><sub>f</sub> − <em>T</em><sub>out</sub>)] (kJ); <em>t</em><sub>pull</sub> = waktu tarik turun (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi total per batch <em>Q</em><sub>prod</sub> dalam kJ, lalu bagi dengan durasi pendinginan <em>t</em><sub>pull</sub> untuk memperoleh laju beban rata-rata <em>Q̇</em><sub>prod</sub> = <em>Q</em><sub>prod</sub>/<em>t</em><sub>pull</sub> (kW).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebanyak 15.000 kg ikan segar (<em>T</em><sub>f</sub> = −2°C, <em>c</em><sub>p,1</sub> = 3,4 kJ/(kg·K), <em>L</em><sub>f</sub> = 240 kJ/kg, <em>c</em><sub>p,2</sub> = 1,8 kJ/(kg·K)) masuk pada +5°C dan dibekukan ke −20°C dalam 20 jam (72.000 s). Kalor per kg = 3,4×7 + 240 + 1,8×18 = 23,8 + 240 + 32,4 = 296,2 kJ/kg. Energi total = 4.443.000 kJ, sehingga <em>Q̇</em><sub>prod</sub> = 4.443.000/72.000 ≈ 61,71 kW. Latihan: hitung <em>Q̇</em><sub>prod</sub> jika waktu pembekuan 15 jam.</p>
  <h4>Batas Cakupan</h4><p>Nilai <em>c</em><sub>p</sub> dan <em>L</em><sub>f</sub> spesifik wajib merujuk tabel sifat termofisika produk ASHRAE/Stoecker.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke beban cepat pada <em>blast freezer</em> Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghitung beban pembekuan hanya dengan kalor sensibel tanpa memasukkan kalor laten pembekuan air dalam produk.</p>
  </details>
  <details>
  <summary><h3>C. Beban infiltrasi udara melalui pintu dan pertukaran udara terencana</h3></summary>
  <p><strong>Catatan:</strong> Menilai masuknya udara hangat-lembap yang menyumbang beban sensibel sekaligus beban laten bunga es.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan laju aliran udara pintu dan selisih entalpi udara luar-dalam untuk menghitung beban infiltrasi (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Konveksi alami akibat beda massa jenis udara dingin vs hangat (model Gosney–Olama); pengaruh durasi buka dan faktor proteksi pintu.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q̇</em><sub>inf</sub> = <em>ṁ</em><sub>air</sub> · (<em>h</em><sub>out</sub> − <em>h</em><sub>in</sub>) (kW); <em>ṁ</em><sub>air</sub> = ρ · <em>V̇</em><sub>inf</sub> (kg/s); <em>h</em> = entalpi udara lembap (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan laju volume infiltrasi pintu (mis. dari rumus Gosney–Olama atau tabel ukuran pintu), kalikan dengan ρ<sub>in</sub> dan selisih entalpi Δ<em>h</em>, lalu terapkan faktor efisiensi tirai pintu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat pintu terbuka, laju udara masuk <em>V̇</em><sub>inf</sub> = 0,60 m<sup>3</sup>/s (ρ = 1,25 kg/m<sup>3</sup> → <em>ṁ</em> = 0,75 kg/s). Dengan udara luar <em>h</em><sub>out</sub> = 85 kJ/kg dan udara ruang <em>h</em><sub>in</sub> = −15 kJ/kg (Δ<em>h</em> = 100 kJ/kg), beban sesaat tanpa tirai = 0,75 × 100 = 75 kW. Bila tirai PVC/udara mengurangi infiltrasi sebesar 60%, beban efektif menjadi 75 × 0,40 = 30 kW. Latihan: hitung beban efektif bila Δ<em>h</em> = 70 kJ/kg dan reduksi tirai 50%.</p>
  <h4>Batas Cakupan</h4><p>Persamaan Gosney–Olama akurat pada aliran gravitasi tenang tanpa hembusan angin silang kuat dari luar.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan pilihan pintu cepat pada Bab 11E dan frekuensi <em>defrost</em> pada Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Memakai selisih suhu sensibel (<em>c</em><sub>p</sub>Δ<em>T</em>) saja sehingga komponen beban laten pengembunan/bunga es hilang.</p>
  </details>
  <details>
  <summary><h3>D. Beban internal: motor kipas evaporator, lampu, operator, dan forklift</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan seluruh sumber energi listrik dan metabolik yang dilepas di dalam ruang dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi daya input motor kipas, penerangan LED, aktivitas pekerja, dan panas sisa <em>defrost</em> ke beban pendinginan (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>100% daya poros dan rugi motor kipas di dalam ruang berubah menjadi panas; lampu LED jauh lebih hemat panas dibanding lampu pijar/MH; faktor kerja forklift.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q̇</em><sub>int</sub> = Σ(<em>P</em><sub>kipas</sub> + <em>P</em><sub>lampu</sub> + <em>q</em><sub>orang</sub> · <em>N</em><sub>orang</sub> + <em>Q̇</em><sub>forklift</sub>) (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan daya motor yang dipakai adalah daya input listrik (bukan daya poros semata), serta gunakan jam aktif harian rata-rata untuk forklift dan pekerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah ruang beku memiliki 4 evaporator dengan total daya input kipas 4 × 2,2 kW = 8,8 kW (beroperasi 20 jam/hari), lampu LED 0,8 kW (12 jam/hari), serta 3 pekerja masing-masing 0,35 kW (8 jam/hari). Rata-rata harian = (8,8×20 + 0,8×12 + 1,05×8)/24 = (176 + 9,6 + 8,4)/24 ≈ 8,08 kW. Latihan: hitung tambahan beban rata-rata harian bila forklift elektrik melepas 4 kW selama 6 jam/hari.</p>
  <h4>Batas Cakupan</h4><p>Panas motor kompresor tidak termasuk di sini karena berada di luar ruang berpendingin.</p>
  <h4>Keterkaitan</h4><p>Mendorong evaluasi penggunaan kipas EC/VSD pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan daya motor kipas evaporator sehingga pada gudang besar terjadi kekurangan kapasitas hingga 10%–15%.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis total beban, jam operasi mesin, dan faktor keamanan 10%–15%</h3></summary>
  <p><strong>Catatan:</strong> Mengubah beban termal harian menjadi kapasitas desain evaporator dan kompresor yang realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan faktor keamanan serta penyesuaian jam operasi harian (mis. 18–20 jam/hari untuk waktu <em>defrost</em>) guna menentukan beban desain final (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Total beban 24 jam vs beban per jam operasi kompresor; cadangan 10% untuk penuaan insulasi dan fluktuasi produksi; diversitas beban puncak multi-ruang.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q̇</em><sub>des</sub> = [<em>Q</em><sub>total,24h</sub> / <em>t</em><sub>run</sub>] × (1 + <em>f</em><sub>safety</sub>) (kW); <em>t</em><sub>run</sub> = jam operasi efektif/hari (18–22 jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan seluruh beban harian (kWh/hari), bagi dengan <em>t</em><sub>run</sub> agar tersedia waktu istirahat <em>defrost</em>, lalu kalikan dengan faktor keamanan (1,10).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: total beban harian sebuah ruang beku adalah 2.400 kWh/hari. Dengan jam operasi efektif <em>t</em><sub>run</sub> = 20 jam/hari (4 jam untuk <em>defrost</em> dan margin) serta faktor keamanan 10%, kapasitas desain <em>Q̇</em><sub>des</sub> = (2.400/20) × 1,10 = 120 × 1,10 = 132 kW. Latihan: hitung kapasitas desain untuk beban harian 1.800 kWh dengan <em>t</em><sub>run</sub> = 18 jam dan keamanan 10%.</p>
  <h4>Batas Cakupan</h4><p>Faktor keamanan berlebihan (> 25%) justru memperburuk kontrol kelembapan dan menaikkan konsumsi beban parsial.</p>
  <h4>Keterkaitan</h4><p>Menjadi input penentuan ukuran seluruh peralatan pada Bab 3, 5, 6, 8, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Membagi beban total dengan 24 jam penuh tanpa menyisakan alokasi waktu untuk siklus <em>defrost</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Isolasi Termal, Penghalang Uap, dan Perlindungan Heave Lantai</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan material insulasi, pencegahan kondensasi permukaan dan kerusakan uap air, serta sistem proteksi lantai gudang beku terhadap pembekuan tanah (frost heave) (Stoecker (1998)).</p>
  <details>
  <summary><h3>A. Pemilihan insulasi PU/PIR, XPS, dan ketebalan ekonomis</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan biaya investasi awal panel insulasi dengan penghematan energi transmisi jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan konduktivitas termal (<em>k</em>) insulasi umum dan menghitung tebal minimum per rentang suhu (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>PU/PIR (<em>k</em> ≈ 0,022–0,024 W/(m·K)); XPS lantai (kuat tekan tinggi, <em>k</em> ≈ 0,028–0,034 W/(m·K)); ketebalan lazim 75–100 mm (<em>chill</em>), 125–150 mm (<em>freeze</em>), 150–200 mm (<em>deep-freeze</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>R</em> = <em>L</em>/<em>k</em> (m<sup>2</sup>·K/W); <em>U</em> = 1/<em>R</em><sub>tot</sub> (W/(m<sup>2</sup>·K)); <em>L</em> = tebal insulasi (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung resistansi termal <em>R</em> = <em>L</em>/<em>k</em>, tambahkan resistansi konveksi dalam/luar (<em>R</em><sub>si</sub> + <em>R</em><sub>so</sub> ≈ 0,17 m<sup>2</sup>·K/W), lalu evaluasi fluks panas <em>q</em> = Δ<em>T</em>/<em>R</em><sub>tot</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: panel PIR tebal 150 mm (0,15 m) dengan <em>k</em> = 0,023 W/(m·K) memiliki <em>R</em> = 0,15/0,023 ≈ 6,52 m<sup>2</sup>·K/W. Ditambah <em>R</em> permukaan 0,17 m<sup>2</sup>·K/W menjadi <em>R</em><sub>tot</sub> = 6,69 m<sup>2</sup>·K/W (<em>U</em> ≈ 0,149 W/(m<sup>2</sup>·K)). Pada Δ<em>T</em> = 52 K, fluks panas = 52/6,69 ≈ 7,77 W/m<sup>2</sup>. Latihan: hitung <em>U</em> dan fluks panas bila tebal panel dinaikkan menjadi 200 mm.</p>
  <h4>Batas Cakupan</h4><p>Sifat ketahanan api panel (mis. PIR B-s1,d0 atau mineral wool) wajib mengikuti regulasi kebakaran setempat.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter dasar perhitungan transmisi Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Memasang insulasi EPS berdaya tekan rendah di bawah pelat lantai beton gudang yang dilintasi forklift berat.</p>
  </details>
  <details>
  <summary><h3>B. Penghalang uap (vapor barrier) dan arah difusi tekanan parsial uap air</h3></summary>
  <p><strong>Catatan:</strong> Mencegah masuknya kelembapan ke dalam pori insulasi yang dapat membeku dan merusak nilai <em>R</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan <em>vapor barrier</em> selalu pada sisi hangat insulasi dan memeriksa risiko kondensasi interstitial (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Tekanan uap air selalu bergerak dari sisi hangat/lembap (luar) ke sisi dingin/kering (dalam); pelapis aluminium foil atau lembaran HDPE; penyegelan sambungan panel.</p>
  <h4>Definisi &amp; notasi</h4><p><em>p</em><sub>v,out</sub>, <em>p</em><sub>v,in</sub> = tekanan parsial uap air (Pa); permeabilitas uap; <em>T</em><sub>surf</sub> = suhu permukaan luar (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan lapisan kedap uap menerus tanpa celah di sisi luar panel dinding, di atas pelat insulasi atap, dan di bawah insulasi lantai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara luar +32°C/RH 75% memiliki <em>p</em><sub>v,out</sub> ≈ 3.570 Pa, sedangkan udara dalam ruang beku −20°C/RH 85% hanya <em>p</em><sub>v,in</sub> ≈ 88 Pa. Selisih tekanan pendorong difusi uap air = 3.482 Pa (sekitar 40× lebih tinggi di sisi luar). Latihan: mengapa pemasangan <em>vapor barrier</em> di sisi dingin (dalam) justru memperparah kerusakan insulasi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis difusi transien tahunan berbasis perangkat lunak higrotermal.</p>
  <h4>Keterkaitan</h4><p>Melindungi keawetan nilai <em>U</em> jangka panjang pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melubangi selubung luar panel tanpa menutup kembali dengan <em>sealant</em> kedap uap.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan kondensasi permukaan luar dan perhitungan ketebalan anti-sweating</h3></summary>
  <p><strong>Catatan:</strong> Menghindari tetesan air kondensat pada dinding luar ruang dingin atau selubung pipa hisap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tebal insulasi minimum agar suhu permukaan luar selalu di atas titik embun udara sekitar (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Syarat <em>T</em><sub>surf,out</sub> > <em>T</em><sub>dp</sub>; berlaku ketat pada daerah iklim tropis lembap (RH ≥ 80%); pelapis <em>jacketing</em> PVC/aluminium.</p>
  <h4>Definisi &amp; notasi</h4><p><em>T</em><sub>dp</sub> = suhu titik embun (°C); <em>h</em><sub>o</sub> = koefisien konveksi luar (~8–10 W/(m<sup>2</sup>·K)); <em>q</em><sub>max</sub> = <em>h</em><sub>o</sub>(<em>T</em><sub>amb</sub> − <em>T</em><sub>dp</sub>) (W/m<sup>2</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung fluks panas maksimum yang masih mencegah embun <em>q</em><sub>max</sub>, lalu tentukan tebal insulasi minimum agar <em>U</em> · (<em>T</em><sub>amb</sub> − <em>T</em><sub>in</sub>) < <em>q</em><sub>max</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang mesin tropis bersuhu +32°C dengan titik embun <em>T</em><sub>dp</sub> = +27°C dan <em>h</em><sub>o</sub> = 9 W/(m<sup>2</sup>·K). Fluks panas maksimum <em>q</em><sub>max</sub> = 9 × (32 − 27) = 45 W/m<sup>2</sup>. Untuk dinding ruang −20°C (Δ<em>T</em> = 52 K), syaratnya <em>U</em> < 45/52 ≈ 0,865 W/(m<sup>2</sup>·K), yang mudah terpenuhi oleh panel PIR ≥ 100 mm (<em>U</em> ≈ 0,22 W/(m<sup>2</sup>·K)). Latihan: hitung <em>q</em><sub>max</sub> bila <em>T</em><sub>dp</sub> = +29°C pada suhu ambien +32°C.</p>
  <h4>Batas Cakupan</h4><p>Sisi pipa berdiameter kecil memerlukan rumus silinder radial (bukan dinding datar).</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan isolasi pipa dingin Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pipa hisap berisolasi tipis di area berkelembapan tinggi sehingga air menetes dan merusak lapisan pelindung.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme frost heave lantai gudang beku dan pencegahannya</h3></summary>
  <p><strong>Catatan:</strong> Mencegah retak dan terangkatnya pelat lantai beton akibat pembekuan tanah lembap di bawah bangunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip pertumbuhan lensa es di bawah lantai dan menghitung kebutuhan pemanas sub-lantai (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Batas beku 0°C menembus insulasi lantai seiring waktu; air tanah membeku dan memuai ~9%; solusi: <em>glycol loop heating</em>, pipa pemanas elektrik, atau ruang ventilasi udara bawah lantai.</p>
  <h4>Definisi &amp; notasi</h4><p><em>q</em><sub>floor</sub> = (<em>T</em><sub>sub</sub> − <em>T</em><sub>room</sub>)/<em>R</em><sub>floor</sub> (W/m<sup>2</sup>); <em>T</em><sub>sub</sub> ≥ +2°C s.d. +5°C (target aman di atas beku).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kehilangan panas ke lantai ruang beku <em>q</em><sub>floor</sub> dan pasang sumber pemanas sub-lantai (<em>underfloor heating</em>) berkapasitas sedikit di atas <em>q</em><sub>floor</sub> (umumnya 12–20 W/m<sup>2</sup>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lantai ruang beku −25°C diisolasi XPS 150 mm (<em>k</em> = 0,030 W/(m·K), <em>R</em> = 5,0 m<sup>2</sup>·K/W). Untuk menjaga suhu lapisan tanah tepat di bawah insulasi tetap aman pada <em>T</em><sub>sub</sub> = +3°C (Δ<em>T</em> = 28 K), fluks panas yang hilang ke dalam gudang = 28/5,0 = 5,6 W/m<sup>2</sup>. Dengan faktor keamanan desain 2×, daya pemanas terpasang ≥ 11,2 W/m<sup>2</sup> (praktis ~15 W/m<sup>2</sup>). Latihan: hitung total daya pemanas lantai untuk gudang seluas 800 m<sup>2</sup> pada desain 15 W/m<sup>2</sup>.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ketebalan beton dan pembesian lantai mengikuti kaidah rekayasa Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Menjadi kewajiban utama pada desain zona <em>freeze</em> dan <em>deep-freeze</em> Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membangun gudang beku −25°C langsung di atas tanah tanpa pemanas sub-lantai sehingga lantai menggembung setelah 1–2 tahun.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi mekanis panel, bumper forklift, dan penyegelan jembatan termal</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keutuhan insulasi dari benturan alat angkut dan mereduksi kebocoran kalor di sudut bangunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merinci perlindungan fisik dasar dinding dan pemeriksaan titik dingin menggunakan kamera termografi (ANSI/IIAR 6-2025; Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Bumper beton/baja <em>kerb</em> tinggi 200–300 mm; pelapis baja tahan karat pada area basah; inspeksi titik dingin (<em>cold spot</em>) rutin menggunakan kamera inframerah.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ<em>T</em><sub>spot</sub> = selisih suhu titik dingin terhadap rata-rata panel dinding (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa seluruh sambungan dinding-atap dan ambang pintu menggunakan kamera termal minimal setahun sekali; selisih lokal > 3–5 K menandakan kerusakan <em>sealant</em> atau jembatan termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dinding luar gudang beku normalnya bersuhu permukaan +29,5°C, sedangkan satu garis sambungan sudut terbaca +22,0°C (Δ<em>T</em><sub>spot</sub> = 7,5 K) dan terlihat basah berembun. Area ini diprioritaskan untuk pembongkaran <em>sealant</em> dan injeksi busa PU ulang. Latihan: sebutkan dua lokasi paling rawan kebocoran jembatan termal pada gudang beku.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbaikan struktural panel terbakar atau keruntuhan atap.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian inspeksi tahunan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan rak baja tepat menempel pada panel dinding tanpa jarak penyangga bumper sehingga merusak lapisan kulit panel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Blast Freezing, Terowongan Pembekuan, dan Teknologi IQF</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji teknik pembekuan cepat (blast freezing) untuk menjaga kualitas seluler produk pangan, meliputi kecepatan udara, waktu pembekuan Plank, serta perbedaan room blast, tunnel, dan IQF (Stoecker (1998)).</p>
  <details>
  <summary><h3>A. Pengaruh laju pembekuan terhadap ukuran kristal es dan kualitas produk</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan termodinamika antara waktu pembekuan dan keutuhan tekstur daging/ikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan zona kritis kristalisasi (−1°C hingga −5°C) dengan kebutuhan kecepatan transfer panas tinggi (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Pembekuan lambat membentuk kristal es besar yang merusak dinding sel (<em>drip loss</em> tinggi saat pencairan); pembekuan cepat menghasilkan kristal halus dan menjaga tekstur/nutrisi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>t</em><sub>crit</sub> = waktu melintasi zona kristalisasi (menit/jam); <em>v</em><sub>air</sub> = kecepatan udara melalui produk (m/s); <em>h</em><sub>conv</sub> = koefisien konveksi (W/(m<sup>2</sup>·K)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tingkatkan kecepatan udara (lazim 3–6 m/s) dan turunkan suhu udara (lazim −35°C hingga −40°C) untuk memaksimalkan fluks panas permukaan selama melewati rentang −1°C hingga −5°C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila kenaikan kecepatan udara dari 1,5 m/s ke 4,5 m/s menaikkan koefisien konveksi sekitar 2,1× (dari 18 menjadi 38 W/(m<sup>2</sup>·K)), maka resistansi konveksi permukaan 1/<em>h</em> turun dari 0,0556 menjadi 0,0263 m<sup>2</sup>·K/W (−52,6%). Latihan: sebutkan dampak kualitas utama apabila filet ikan terlalu lama tertahan di rentang −1°C hingga −5°C.</p>
  <h4>Batas Cakupan</h4><p>Batas laju penurunan kualitas mikrobiologis diatur dalam ilmu pangan tersendiri.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke estimasi waktu pembekuan Plank pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan gudang simpan biasa (−20°C, udara lambat) untuk membekukan produk segar berton-ton.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi waktu pembekuan dengan persamaan Plank</h3></summary>
  <p><strong>Catatan:</strong> Memberikan perhitungan praktis lama waktu yang dibutuhkan untuk membekukan karton atau balok produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan persamaan Plank untuk geometri pelat, silinder, dan bola dengan faktor bentuk <em>P</em> dan <em>R</em> (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Rumus Plank: <em>t</em><sub>f</sub> = [ρ<em>L</em><sub>f</sub> / (<em>T</em><sub>f</sub> − <em>T</em><sub>a</sub>)] × [<em>Pa</em>/<em>h</em> + <em>Ra</em><sup>2</sup>/<em>k</em>]; untuk pelat tipis (2 sisi): <em>P</em> = 1/2, <em>R</em> = 1/8.</p>
  <h4>Definisi &amp; notasi</h4><p><em>t</em><sub>f</sub> = waktu pembekuan (s); <em>a</em> = tebal total pelat (m); <em>h</em> = koefisien konveksi (W/(m<sup>2</sup>·K)); <em>k</em> = konduktivitas termal produk beku (W/(m·K)); ρ<em>L</em><sub>f</sub> = entalpi beku volumetrik (J/m<sup>3</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan dimensi karton <em>a</em>, <em>h</em> udara, dan <em>k</em> produk beku dalam satuan SI penuh untuk menghitung waktu <em>t</em><sub>f</sub> dalam detik lalu konversikan ke jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karton ikan tebal <em>a</em> = 0,10 m dibekukan dua sisi (<em>P</em> = 0,5; <em>R</em> = 0,125) pada <em>T</em><sub>a</sub> = −35°C (<em>T</em><sub>f</sub> = −2°C → Δ<em>T</em> = 33 K), ρ<em>L</em><sub>f</sub> = 2,5 × 10<sup>8</sup> J/m<sup>3</sup>, <em>k</em> = 1,4 W/(m·K), dan <em>h</em> = 30 W/(m<sup>2</sup>·K). Suku konveksi <em>Pa</em>/<em>h</em> = 0,05/30 = 1,667 × 10<sup>−3</sup>; suku konduksi <em>Ra</em><sup>2</sup>/<em>k</em> = 0,00125/1,4 = 8,929 × 10<sup>−4</sup> (jumlah = 2,560 × 10<sup>−3</sup> m<sup>2</sup>·K/W). Maka <em>t</em><sub>f</sub> = (2,5 × 10<sup>8</sup>/33) × 2,560 × 10<sup>−3</sup> ≈ 19.394 s ≈ 5,39 jam. Latihan: hitung ulang <em>t</em><sub>f</sub> bila <em>h</em> dinaikkan ke 45 W/(m<sup>2</sup>·K).</p>
  <h4>Batas Cakupan</h4><p>Persamaan Plank mengabaikan penurunan panas sensibel awal/akhir sehingga hasil merupakan batas bawah yang perlu ditambah margin ~15%–25%.</p>
  <h4>Keterkaitan</h4><p>Menentukan panjang sabuk konveyor <em>tunnel freezer</em> pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggandakan ketebalan karton tanpa menyadari bahwa suku konduksi <em>a</em><sup>2</sup> membuat waktu pembekuan membengkak tajam.</p>
  </details>
  <details>
  <summary><h3>C. Air-blast freezer tipe batch (room blast): tata letak troli dan penyekat</h3></summary>
  <p><strong>Catatan:</strong> Menjamin seluruh karton menerima aliran udara dingin berkecepatan tinggi tanpa celah bypass.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang susunan rak berjarak (<em>spacer</em>), <em>baffle</em> langit-langit, dan siklus <em>pull-down</em> ruang <em>blast batch</em> (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Aliran udara cenderung memilih jalur hambatan terendah; pemasangan tirai penutup di atas dan samping troli; kecepatan udara antar-tumpukan 4–6 m/s.</p>
  <h4>Definisi &amp; notasi</h4><p><em>A</em><sub>free</sub> = luas celah aliran antar-karton (m<sup>2</sup>); <em>V̇</em><sub>fan</sub> = debit kipas (m<sup>3</sup>/s); <em>v</em><sub>gap</sub> = <em>V̇</em><sub>fan</sub>/<em>A</em><sub>free</sub> (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung luas celah aliran efektif <em>A</em><sub>free</sub> dan pastikan debit kipas memberikan <em>v</em><sub>gap</sub> ≥ 4 m/s sambil memeriksa daya kipas agar tidak menambah panas berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang <em>blast</em> memiliki debit kipas <em>V̇</em><sub>fan</sub> = 24 m<sup>3</sup>/s dan luas bebas antar-rak setelah diberi <em>baffle</em> sebesar <em>A</em><sub>free</sub> = 5,0 m<sup>2</sup>. Kecepatan rata-rata melalui produk adalah 24/5,0 = 4,8 m/s. Bila celah samping terbuka sehingga <em>A</em><sub>free</sub> membengkak menjadi 10 m<sup>2</sup>, kecepatan turun drastis ke 2,4 m/s. Latihan: hitung debit kipas minimum untuk kecepatan 5,0 m/s pada luas celah 4,2 m<sup>2</sup>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rancangan sistem <em>contact plate freezer</em> hidraulik rinci.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perbandingan sistem kontinu Bab 14D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ruang kosong besar di atas tumpukan troli sehingga udara dingin melintas bebas tanpa melewati karton.</p>
  </details>
  <details>
  <summary><h3>D. Tunnel freezer kontinu dan teknologi IQF (Individually Quick Frozen)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kapasitas, waktu tinggal, dan mutu produk terpisah pada pembeku kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang konveyor dan kapasitas produksi per jam untuk <em>tunnel freezer</em> maupun unit <em>IQF fluidized bed</em> (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Produk kecil (udang, polong, filet) melayang di atas aliran udara dingin vertikal (−35°C s.d. −40°C) pada <em>IQF</em> sehingga membeku terpisah tanpa menggumpal; pembekuan 8–20 menit.</p>
  <h4>Definisi &amp; notasi</h4><p><em>L</em><sub>belt</sub> = <em>v</em><sub>belt</sub> · <em>t</em><sub>res</sub> (m); <em>ṁ</em><sub>prod</sub> = kapasitas produksi (kg/h); <em>Q̇</em><sub>IQF</sub> = beban pendinginan (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung laju beban pembekuan <em>Q̇</em><sub>prod</sub> = <em>ṁ</em><sub>prod</sub> · Δ<em>h</em><sub>prod</sub>/3.600 (kW), tambahkan panas kipas besar dan infiltrasi celah masuk/keluar produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin <em>IQF</em> membekukan 1.200 kg/h udang (Δ<em>h</em><sub>prod</sub> = 290 kJ/kg) dengan waktu tinggal 12 menit (720 s). Beban produk = 1.200 × 290/3.600 ≈ 96,7 kW; ditambah daya kipas tinggi (mis. 25 kW) dan infiltrasi celah (12 kW) menjadi ≈ 133,7 kW. Bila kecepatan sabuk 0,025 m/s, panjang efektif konveyor = 0,025 × 720 = 18,0 m. Latihan: hitung panjang sabuk untuk waktu tinggal 15 menit pada kecepatan 0,020 m/s.</p>
  <h4>Batas Cakupan</h4><p>Sistem kriogenik nitrogen cair (LIN) dibahas sebagai pembanding kecepatan, bukan pengganti R-717.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem pembekuan cepat dengan penyimpanan lanjutan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan besarnya beban panas kipas internal pada <em>IQF</em> yang dapat menyumbang 15%–25% total beban.</p>
  </details>
  <details>
  <summary><h3>E. Penyesuaian beban puncak blast freezer terhadap kapasitas kompresor booster</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi lonjakan panas awal saat batch segar dimasukkan ke dalam ruang pembeku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis profil daya puncak jam pertama vs jam akhir dan penerapan pengaturan <em>dual-pressure</em> atau <em>suction regulator</em> (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Saat produk hangat masuk, beban awal bisa mencapai 1,5–2× beban rata-rata; risiko kelebihan arus motor kompresor (<em>overload</em>); proteksi <em>MOP</em> katup hisap.</p>
  <h4>Definisi &amp; notasi</h4><p><em>f</em><sub>peak</sub> = faktor beban puncak (−); <em>Q̇</em><sub>peak</sub> = <em>f</em><sub>peak</sub> · <em>Q̇</em><sub>avg</sub> (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi daya serap motor kompresor pada tekanan hisap tertinggi di awal siklus (<em>pull-down</em>) agar proteksi <em>overload</em> listrik tidak memutus operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: siklus <em>blast</em> 8 jam memiliki beban rata-rata 110 kW, tetapi 2 jam pertama menerima beban puncak 165 kW (<em>f</em><sub>peak</sub> = 1,50). Bila kompresor tunggal disetel tanpa pembatas tekanan isap, arus motor dapat melonjak ~25%–35% di atas beban nominal. Latihan: hitung daya beban puncak bila rata-rata 95 kW dengan <em>f</em><sub>peak</sub> = 1,45.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan pengasutan motor listrik <em>soft-starter</em> dibahas pada disiplin Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan kontrol katup geser dan VSD kompresor Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran motor kompresor hanya dari beban rata-rata 8 jam tanpa memeriksa lonjakan arus awal siklus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Produksi Es Industri: Es Keping (Flake), Es Balok (Block), dan Penyimpanan Es</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan mesin es keping dan es balok industri berbasis amonia, perhitungan kebutuhan energi per ton es, serta sistem penyimpanan es dingin agar tidak menggumpal (Stoecker (1998)).</p>
  <details>
  <summary><h3>A. Kebutuhan energi teoretis dan praktis pembuatan es per ton</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kalor total untuk mendinginkan air baku, membekukannya, dan mendinginkan es di bawah 0°C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi termal dan listrik spesifik (kWh/ton es) pada suhu air baku tropis (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Tiga tahap: pendinginan air (<em>c</em><sub>p,w</sub> = 4,186 kJ/(kg·K)), pembekuan (<em>L</em><sub>f</sub> = 334 kJ/kg), dan <em>subcooling</em> es (<em>c</em><sub>p,i</sub> = 2,09 kJ/(kg·K)).</p>
  <h4>Definisi &amp; notasi</h4><p><em>q</em><sub>ice</sub> = <em>c</em><sub>p,w</sub>(<em>T</em><sub>w</sub> − 0) + <em>L</em><sub>f</sub> + <em>c</em><sub>p,i</sub>(0 − <em>T</em><sub>i</sub>) (kJ/kg); <em>E</em><sub>spec</sub> = kWh listrik per ton es.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <em>q</em><sub>ice</sub> dalam kJ/kg, kalikan 1.000 kg/ton lalu bagi 3.600 untuk memperoleh kWh termal/ton, kemudian bagi COP efektif pabrik es (lazim 1,6–2,2) dan tambahkan kerugian panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air baku tropis +28°C dibekukan menjadi es keping −7°C. Energi termal <em>q</em><sub>ice</sub> = 4,186×28 + 334 + 2,09×7 = 117,2 + 334 + 14,6 = 465,8 kJ/kg, setara 465.800/3.600 ≈ 129,4 kWh<sub>th</sub>/ton. Dengan faktor kerugian 1,15 dan COP efektif = 1,95, konsumsi listrik ≈ (129,4 × 1,15)/1,95 ≈ 76,3 kWh<sub>el</sub>/ton. Latihan: hitung kWh<sub>th</sub>/ton bila air baku didinginkan awal ke +10°C memakai <em>pre-chiller</em>.</p>
  <h4>Batas Cakupan</h4><p>Konsumsi listrik pompa air, penggaruk, dan <em>crusher</em> ditambahkan terpisah (~5–10 kWh/ton).</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter dasar pemilihan kapasitas kompresor pabrik es pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka baku 334 kJ/kg saja tanpa memasukkan beban pendinginan air baku tropis (+28°C s.d. +32°C).</p>
  </details>
  <details>
  <summary><h3>B. Mesin es keping (flake ice): drum vertikal flooded dan pisau pengikis</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme pembekuan cepat film air tipis di permukaan silinder baja/krom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung luas permukaan beku drum dan ketebalan es keping sesuai waktu putar drum (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Ketebalan es 1,5–2,5 mm; suhu evaporasi −20°C hingga −25°C; operasi kontinu tanpa siklus <em>defrost</em>; kontak luas sangat ideal untuk perikanan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q̇</em><sub>ice</sub> = <em>ṁ</em><sub>ice</sub> · <em>q</em><sub>ice</sub> (kW); <em>ṁ</em><sub>ice</sub> = kapasitas ton/hari; <em>A</em><sub>drum</sub> = π<em>DH</em> (m<sup>2</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan beban termal drum <em>Q̇</em><sub>ice</sub> dari kapasitas ton/hari (dibagi 86.400 s/hari), lalu verifikasi bahwa drum tersuplai R-717 secara <em>flooded</em> melalui <em>surge drum</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin es keping berkapasitas 20 ton/hari (20.000/86.400 ≈ 0,2315 kg/s) memproses air +28°C menjadi es −7°C (<em>q</em><sub>ice</sub> = 465,8 kJ/kg). Beban evaporasi bersih = 0,2315 × 465,8 ≈ 107,8 kW (atau ≈ 124 kW dengan faktor kerugian 1,15). Latihan: hitung beban evaporasi bersih untuk mesin es keping 35 ton/hari dengan <em>q</em><sub>ice</sub> yang sama.</p>
  <h4>Batas Cakupan</h4><p>Toleransi mekanik pisau pengikis stainless steel mengikuti dokumentasi pabrikan drum.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan konfigurasi <em>surge drum</em> dari Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan drum es keping pada air baku bersuhu tinggi tanpa unit <em>pre-chiller</em> pada daerah tropis.</p>
  </details>
  <details>
  <summary><h3>C. Mesin es balok (block ice): sistem bak brine vs direct expansion</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pabrik es balok tradisional berbasis larutan garam (NaCl/CaCl2) terhadap pembekuan langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis waktu beku balok es, efisiensi perpindahan kalor <em>brine tank</em>, serta risiko korosi larutan garam (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Balok es 25–50 kg; suhu <em>brine</em> −10°C hingga −12°C; waktu beku 18–24 jam; risiko korosi tinggi bila pH/inhibitor tidak dikontrol; alternatif <em>direct-expansion</em> bebas <em>brine</em>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>t</em><sub>block</sub> = waktu beku balok (jam); ρ<sub>brine</sub> = densitas larutan garam (kg/m<sup>3</sup>); <em>c</em><sub>p,brine</sub> ≈ 3,1–3,4 kJ/(kg·K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung laju aliran sirkulasi pengaduk <em>brine</em> melalui <em>ṁ</em><sub>brine</sub> = <em>Q̇</em><sub>tank</sub>/(<em>c</em><sub>p,brine</sub> · Δ<em>T</em><sub>brine</sub>) dengan Δ<em>T</em><sub>brine</sub> lazim 1–2 K agar seluruh cetakan membeku seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bak es balok berbeban 120 kW memakai <em>brine</em> NaCl (<em>c</em><sub>p</sub> = 3,3 kJ/(kg·K)) dengan batas kenaikan suhu Δ<em>T</em> = 1,5 K. Laju massa sirkulasi <em>brine</em> = 120/(3,3 × 1,5) ≈ 24,24 kg/s. Latihan: hitung laju massa sirkulasi bila Δ<em>T</em> dibatasi 1,0 K pada beban yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kolam sipil anti-bocor bak <em>brine</em> secara rinci.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan pertimbangan beban pompa sekunder pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai air garam tanpa inhibitor korosi sehingga merusak koil evaporator baja karbon dalam beberapa tahun.</p>
  </details>
  <details>
  <summary><h3>D. Kualitas air baku, penghilangan mineral, dan dampak ke umur mesin es</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembentukan kerak kapur di dinding drum dan menjaga kejernihan es balok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas kesadahan, TDS, dan penyaringan dasar air baku sebelum masuk mesin es (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Es keping membutuhkan kesadahan sedang agar es tidak terlalu keras/rapuh bagi pisau; air bersalinitas sangat rendah merusak rasa/struktur es; filtrasi sedimen dan UV.</p>
  <h4>Definisi &amp; notasi</h4><p>TDS = padatan terlarut total (mg/L); kesadahan (mg/L CaCO<sub>3</sub>); <em>V̇</em><sub>bleed</sub> = laju pengurasan air baku (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang sistem filtrasi sedimen 5–20 μm dan <em>water softener</em> bila kesadahan melampaui spesifikasi pabrikan drum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: drum es keping 20 ton/hari beroperasi dengan <em>bleed-off</em> 5% untuk membuang penumpukan mineral dari air baku. Total pasokan air = 20 / 0,95 ≈ 21,05 ton/hari (air terbuang ≈ 1,05 ton/hari). Latihan: hitung pasokan air baku total untuk pabrik 50 ton/hari dengan <em>bleed-off</em> 8%.</p>
  <h4>Batas Cakupan</h4><p>Standar higienitas es konsumsi manusia wajib mengacu pada regulasi BPOM/WHO setempat.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke manajemen mutu rantai dingin perikanan Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan air sumur berkesadahan tinggi langsung ke drum krom tanpa filter sehingga pisau cepat tumpul.</p>
  </details>
  <details>
  <summary><h3>E. Penyimpanan es dingin (ice bin storage) dan sistem pengeruk otomatis</h3></summary>
  <p><strong>Catatan:</strong> Menjaga es keping tetap kering, dingin, dan tidak membeku menjadi bongkahan padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan suhu gudang penyimpanan es (−5°C s.d. −8°C) dan kapasitas penampung terhadap jam puncak pengisian truk (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Ruang penyimpanan es berpendingin wajib bersuhu di bawah 0°C; sistem <em>rake</em> penggaruk dan ulir <em>screw conveyor</em>; rasio volume tampung terhadap produksi harian.</p>
  <h4>Definisi &amp; notasi</h4><p><em>V</em><sub>bin</sub> = <em>m</em><sub>ice</sub> / ρ<sub>bulk,ice</sub> (m<sup>3</sup>); ρ<sub>bulk</sub> es keping ≈ 450–550 kg/m<sup>3</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung volume minimum bak penyimpanan es memakai massa jenis curah es keping (≈ 500 kg/m<sup>3</sup>) ditambah ruang bebas 20% untuk gerakan penggaruk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik ingin menampung stok 30 ton es keping dengan ρ<sub>bulk</sub> = 500 kg/m<sup>3</sup>. Volume es = 30.000/500 = 60 m<sup>3</sup>; ditambah ruang bebas mekanis 20% menjadi 60 × 1,20 = 72 m<sup>3</sup>. Latihan: hitung kapasitas tonase es keping maksimum di dalam gudang bervolume bersih 54 m<sup>3</sup>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail struktur mekanis derek <em>rake</em> baja berat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi alur rantai dingin pelabuhan perikanan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan es keping pada suhu +2°C sehingga es mencair di siang hari lalu membeku ulang menjadi balok keras di malam hari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Rantai Dingin Pangan dan Farmasi: Ikan, Daging, Susu, dan Produk Biologis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kebutuhan suhu, laju pendinginan, dan keandalan rantai dingin pada empat komoditas utama yang dilayani sistem refrigerasi industri (Stoecker (1998)).</p>
  <details>
  <summary><h3>A. Rantai dingin perikanan: es keping di kapal, glazing, dan penyimpanan tuna</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kesegaran ikan bernilai tinggi sejak penangkapan hingga distribusi beku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan rasio es/ikan, proses pelapisan es tipis (<em>glazing</em>), dan suhu simpan terhadap pencegahan degradasi mutu (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Rasio es keping terhadap ikan segar ~1:1 hingga 1:2 di daerah tropis; lapisan <em>glaze</em> 5%–10% mencegah <em>freezer burn</em>; suhu simpan −20°C s.d. −30°C (tuna sashimi hingga −50°C).</p>
  <h4>Definisi &amp; notasi</h4><p><em>f</em><sub>glaze</sub> = persentase massa lapisan es pelindung (%); <em>T</em><sub>core</sub> = suhu pusat produk (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kebutuhan es keping awal dari kalor sensibel ikan ditambah panas masuk palka; hitung tambahan beban beku akibat proses <em>glazing</em> air dingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebanyak 5.000 kg filet ikan beku diberi lapisan <em>glaze</em> 8% menggunakan air +2°C (total air beku 400 kg). Dengan energi pembekuan <em>q</em> = 4,186×2 + 334 + 2,09×20 = 384,2 kJ/kg, tambahan beban termal <em>glazing</em> = 400 × 384,2 = 153.680 kJ (≈ 42,7 kWh<sub>th</sub>). Latihan: hitung massa air <em>glazing</em> dan tambahan energi termal untuk 8.000 kg udang dengan <em>glaze</em> 6%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur uji histamin laboratorium pada ikan tuna.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan es keping dari Bab 15 dan <em>blast freezer</em> Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan ikan berlemak tinggi (tuna/salmon) tanpa <em>glazing</em> sehingga permukaan cepat teroksidasi dan kering.</p>
  </details>
  <details>
  <summary><h3>B. Rantai dingin daging: chilling karkas, aging, dan pembekuan ekspor</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemendekan otot (<em>cold shortening</em>) dan menjaga rendemen berat daging.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jadwal pendinginan karkas 24 jam serta menjaga kelembapan ruang <em>chill</em> untuk menekan susut bobot (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Pendinginan karkas bertahap hingga suhu inti ≤ +7°C; risiko <em>cold shortening</em> bila < +10°C terlalu dini; susut penguapan normal 1,5%–2,5%; pembekuan karton ekspor ke −18°C.</p>
  <h4>Definisi &amp; notasi</h4><p><em>L</em><sub>shrink</sub> = persentase susut bobot (%); <em>m</em><sub>in</sub>, <em>m</em><sub>out</sub> = massa karkas awal dan akhir (kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kerugian finansial susut bobot dengan <em>L</em><sub>shrink</sub> = [(<em>m</em><sub>in</sub> − <em>m</em><sub>out</sub>)/<em>m</em><sub>in</sub>] × 100%, lalu kendalikan TD evaporator (4–5 K) untuk menjaga RH ≥ 88%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rumah potong memproses 40 ton karkas/hari. Menekan susut bobot dari 2,6% menjadi 1,8% (selisih 0,8%) menyelamatkan 40.000 × 0,008 = 320 kg daging/hari (≈ 96 ton/tahun untuk 300 hari kerja). Latihan: hitung massa daging yang terselamatkan bila pabrik 25 ton/hari menekan susut bobot sebesar 0,5%.</p>
  <h4>Batas Cakupan</h4><p>Proses sanitasi karkas dan pemotongan mekanis mengikuti pedoman veteriner.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemilihan TD koil Bab 9A dengan nilai ekonomi operasional.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan suhu ruang <em>chill</em> karkas segar secara agresif memakai TD 10 K sehingga daging mengeras dan susut bobot tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Rantai dingin susu dan olahan: plate chiller dan tangki simpan terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Menekan pertumbuhan bakteri sejak pemerahan hingga pabrik pengolahan melalui pendinginan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban <em>plate heat exchanger</em> susu segar dari +35°C ke +4°C memakai air es (<em>ice water</em>) atau glikol (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Target suhu simpan ≤ +4°C dalam waktu singkat; cairan sekunder glikol/air es mencegah pembekuan lokal susu; CIP (<em>cleaning-in-place</em>) higienis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q̇</em><sub>milk</sub> = <em>ṁ</em><sub>milk</sub> · <em>c</em><sub>p,milk</sub> · Δ<em>T</em> (kW); <em>c</em><sub>p,milk</sub> ≈ 3,93 kJ/(kg·K); ρ<sub>milk</sub> ≈ 1.030 kg/m<sup>3</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung debit massa susu dari laju volume (L/h), lalu tentukan kapasitas beban pendinginan sesaat pada penukar panas pelat <em>PHE</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik susu mendinginkan 10.000 L/h susu (10.300/3.600 ≈ 2,861 kg/s) dari +35°C ke +4°C (Δ<em>T</em> = 31 K) dengan <em>c</em><sub>p</sub> = 3,93 kJ/(kg·K). Beban puncak PHE = 2,861 × 3,93 × 31 ≈ 348,6 kW. Latihan: hitung beban pendinginan bila laju aliran susu 6.000 L/h dari +32°C ke +4°C.</p>
  <h4>Batas Cakupan</h4><p>Proses pasteurisasi suhu tinggi (HTST) berada pada lingkup proses termal pangan.</p>
  <h4>Keterkaitan</h4><p>Dapat dihubungkan dengan sistem bank es (<em>ice bank</em>) yang menyerap beban puncak.</p>
  <h4>Kesalahan umum</h4><p>Memompa susu langsung ke dalam penukar panas yang didinginkan R-717 secara langsung tanpa loop sekunder bila ada risiko kebocoran produk.</p>
  </details>
  <details>
  <summary><h3>D. Rantai dingin farmasi: jendela +2°C s.d. +8°C, redundansi, dan backup daya</h3></summary>
  <p><strong>Catatan:</strong> Memenuhi persyaratan keandalan tinggi penyimpanan vaksin dan produk biologis bernilai tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang redundansi kompresor (N+1), pasokan listrik cadangan, dan sistem alarm terpisah untuk ruang farmasi (Stoecker (1998); ANSI/IIAR 7-2025).</p>
  <h4>Poin bahasan</h4><p>Toleransi ketat +2°C hingga +8°C (vaksin tertentu −20°C); larangan keras pembekuan pada produk sensitif; pemantauan suhu independen dan genset otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>MKT = <em>mean kinetic temperature</em> (°C); <em>t</em><sub>holdover</sub> = waktu tahan suhu saat listrik padam (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir waktu tahan suhu ruang saat pemadaman listrik <em>t</em><sub>holdover</sub> = (<em>C</em><sub>th</sub> · Δ<em>T</em><sub>allow</sub>)/<em>Q̇</em><sub>leak</sub> dan pastikan genset mengambil alih jauh sebelum batas habis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang simpan vaksin memiliki kapasitas termal efektif (udara + produk + rak) <em>C</em><sub>th</sub> = 4.500 kJ/K, kebocoran panas masuk <em>Q̇</em><sub>leak</sub> = 3,5 kW, dan kenaikan suhu izin dari +4°C ke +8°C (Δ<em>T</em> = 4 K). Waktu tahan maksimum = (4.500 × 4)/3,5 ≈ 5.143 s ≈ 1,43 jam. Latihan: hitung waktu tahan bila kebocoran panas ditekan menjadi 2,0 kW.</p>
  <h4>Batas Cakupan</h4><p>Persyaratan regulasi GMP/GDP resmi merujuk pada otoritas obat dan makanan (BPOM/WHO).</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur pemetaan suhu Bab 11F.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu unit kompresor tanpa cadangan N+1 maupun alarm suhu terpisah untuk gudang vaksin.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi titik kritis rantai dingin: ekskursi suhu dan waktu tahan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis risiko kerusakan produk pada tahap pemindahan barang antar-fasilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ambang pencatatan ekskursi suhu dan alur respons cepat ketika sistem pendingin mengalami gangguan (ANSI/IIAR 7-2025).</p>
  <h4>Poin bahasan</h4><p>Titik paling rentan: perpindahan dermaga muat, pemadaman listrik, dan pintu terbuka lama; pencatatan digital <em>time-stamped</em> dan klasifikasi keparahan alarm.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ<em>t</em><sub>exc</sub> = durasi ekskursi di luar batas suhu (menit/jam); <em>T</em><sub>peak</sub> = suhu puncak terukur (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan pencatat suhu independen dari pengendali utama agar bukti data tetap tersedia saat panel kontrol utama mati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selama pemuatan truk, suhu ruang <em>chill</em> naik melewati +8°C selama 18 menit dengan puncak +9,4°C sebelum kembali ke +4,5°C. Prosedur eskalasi mencatat Δ<em>t</em><sub>exc</sub> = 18 menit dan mengecek suhu inti sampel produk sebelum izin kirim dikeluarkan. Latihan: sebutkan tiga data minimum yang wajib terekam pada laporan ekskursi suhu.</p>
  <h4>Batas Cakupan</h4><p>Keputusan pelepasan/penolakan batch farmasi berada pada otoritas penanggung jawab mutu (QA).</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke desain alarm dan sistem pengawasan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghapus log alarm suhu setelah alarm dimatikan tanpa investigasi penyebab akar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ruang Mesin, Ventilasi Darurat, Deteksi Kebocoran, dan Katup Pelepas Tekanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan inti keselamatan pabrik amonia sesuai ANSI/IIAR 2-2021, ANSI/IIAR 6-2025, dan ANSI/ASHRAE Standard 15-2024: ventilasi ruang mesin, deteksi gas, PRV ganda, dan tanggap darurat.</p>
  <details>
  <summary><h3>A. Persyaratan konstruksi ruang mesin amonia sesuai ANSI/IIAR 2-2021</h3></summary>
  <p><strong>Catatan:</strong> Menjamin ruang mesin terisolasi dengan akses keluar darurat yang aman bagi operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi syarat utama pintu keluar darurat, akses dua arah, pembatasan bahan mudah terbakar, serta pancuran bilas mata darurat (ANSI/IIAR 2-2021).</p>
  <h4>Poin bahasan</h4><p>Pintu membuka keluar dengan <em>panic bar</em>; dua jalur keluar terpisah pada ruang luas; sekat tahan api bila disyaratkan; <em>eyewash/safety shower</em> di luar dan dalam area rawan; sakelar darurat <em>E-stop</em> di luar pintu.</p>
  <h4>Definisi &amp; notasi</h4><p><em>t</em><sub>flush</sub> = durasi bilas air darurat (menit); <em>V̇</em><sub>ew</sub> = debit <em>eyewash</em> minimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa daftar periksa ruang mesin: (1) pintu bebas kunci dari dalam, (2) <em>E-stop</em> di luar pintu utama, (3) <em>eyewash</em> berjarak tempuh ≤ 10 detik, (4) tidak ada penyimpanan kardus/solven mudah terbakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit ruang mesin seluas 18 m × 10 m menemukan hanya satu pintu keluar di ujung barat dan jarak menuju <em>safety shower</em> mencapai 22 detik jalan kaki. Temuan diklasifikasikan kritis sesuai ANSI/IIAR 2-2021 karena gagal memenuhi akses ganda dan batas waktu bilas mata/tubuh. Latihan: sebutkan mengapa tombol pemutus daya darurat (<em>E-stop</em>) wajib berada di luar ruang mesin.</p>
  <h4>Batas Cakupan</h4><p>Ketentuan struktur dinding tahan api rinci merujuk pada kode bangunan lokal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan klasifikasi B2L amonia dari Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Mengunci pintu ruang mesin dengan gembok dari dalam atau menaruh barang gudang di depan akses keluar.</p>
  </details>
  <details>
  <summary><h3>B. Laju ventilasi normal dan ventilasi darurat ruang mesin</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsentrasi amonia di bawah batas aman saat operasi normal maupun kebocoran besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju aliran udara ventilasi darurat berdasarkan muatan amonia terbesar sesuai pendekatan standar industri (ANSI/IIAR 2-2021; ANSI/ASHRAE Standard 15-2024).</p>
  <h4>Poin bahasan</h4><p>Ventilasi kontinu normal untuk kontrol suhu ruang mesin; ventilasi darurat kapasitas besar (~30 ACH atau rumus kapasitas berbasis massa muatan <em>G</em>); motor kipas <em>non-sparking</em>/tahan ledak pada level bahaya.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q̇</em><sub>vent</sub> = laju udara darurat (m<sup>3</sup>/s atau L/s); <em>G</em> = massa muatan terbesar (kg); ACH = pergantian udara per jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung laju udara darurat memakai rumus standar ASHRAE 15: <em>Q</em><sub>vent</sub> = 0,07 × <em>G</em><sup>0,5</sup> (dalam m<sup>3</sup>/s, dengan <em>G</em> dalam kg) serta bandingkan terhadap kebutuhan 30 ACH volume ruang; ambil nilai desain yang lebih ketat sesuai regulasi berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem amonia tunggal memiliki muatan terbesar <em>G</em> = 2.500 kg dalam ruang mesin bervolume 1.000 m<sup>3</sup>. Rumus <em>Q</em> = 0,07 × √2.500 = 0,07 × 50 = 3,50 m<sup>3</sup>/s (12.600 m<sup>3</sup>/h). Nilai 30 ACH ruang adalah 30 × 1.000 / 3.600 = 8,33 m<sup>3</sup>/s (30.000 m<sup>3</sup>/h). Desain ruang mesin menggunakan angka yang memenuhi ketentuan lokal tertinggi. Latihan: hitung <em>Q</em> = 0,07 × √<em>G</em> untuk <em>G</em> = 1.600 kg.</p>
  <h4>Batas Cakupan</h4><p>Sistem ventilasi darurat tidak boleh mengambil udara buang ke dekat saluran masuk AC kantor atau jalur evakuasi pekerja.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan sistem detektor gas subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memasang kipas buang dekat lantai padahal uap amonia hangat lebih ringan daripada udara (massa molar 17,03 vs 28,97 g/mol).</p>
  </details>
  <details>
  <summary><h3>C. Detektor gas amonia, penempatan sensor, dan tingkatan alarm</h3></summary>
  <p><strong>Catatan:</strong> Memberikan peringatan dini sebelum konsentrasi mencapai ambang berbahaya atau mudah terbakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan lokasi pemasangan sensor elektrokimia dan respons berjenjang pada ambang 25 ppm, 150 ppm, dan 300 ppm (ANSI/IIAR 2-2021).</p>
  <h4>Poin bahasan</h4><p>Uap amonia ringan sehingga sensor dipasang di langit-langit dekat kompresor/bejana (bukan dekat kisi udara segar); kalibrasi rutin tiap 6 bulan (IIAR 6-2025).</p>
  <h4>Definisi &amp; notasi</h4><p>ppm = bagian per juta volume; LEL = batas nyala bawah (150.000 ppm); IDLH = 300 ppm (acuan historis NIOSH).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan respons otomatis bertingkat: tahap 1 (25–35 ppm) mengaktifkan alarm lokal/BMS; tahap 2 (150 ppm) menyalakan ventilasi darurat penuh; tahap 3 (300 ppm / sesuai IIAR 2) mematikan daya kompresor utama &amp; menutup solenoid cairan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang mesin memiliki 4 sensor terkalibrasi. Pada inspeksi, 1 sensor membaca 28 ppm dan memicu alarm peringatan dini (28 ppm hanya 0,019% dari LFL = 150.000 ppm). Teknisi memakai detektor portabel dan menemukan kebocoran kecil pada <em>packing</em> katup. Latihan: berapa persentase nilai ambang darurat 300 ppm terhadap LFL amonia (150.000 ppm)?</p>
  <h4>Batas Cakupan</h4><p>Pemilihan ambang trip pasti dapat diperketat oleh regulasi K3 daerah setempat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sistem logika pengaman pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor gas amonia tepat di depan kisi udara masuk kipas ventilasi sehingga kebocoran terencerkan dan tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>D. Katup pelepas tekanan (PRV) ganda, kapasitas buang, dan pipa discharge</h3></summary>
  <p><strong>Catatan:</strong> Melindungi bejana tekan dari ledakan akibat tekanan berlebih saat kebakaran atau kegagalan kondensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas minimum PRV dan menerapkan manifold <em>dual-PRV</em> dengan <em>three-way valve</em> (ANSI/IIAR 2-2021; ANSI/IIAR 6-2025).</p>
  <h4>Poin bahasan</h4><p><em>Three-way valve</em> memungkinkan satu PRV diganti tanpa mengosongkan bejana; PRV tidak boleh ditutup kedua-duanya sekaligus; pipa buangan mengarah vertikal di luar gedung (> 4,6 m di atas atap/jendela terdekat); jadwal penggantian/uji setiap 5 tahun (IIAR 6-2025).</p>
  <h4>Definisi &amp; notasi</h4><p><em>C</em> = <em>f</em> · <em>D</em> · <em>L</em> (kapasitas buang udara kg/min atau lb/min, dengan faktor refrigeran <em>f</em> = 0,5 untuk NH3 dalam satuan SI/US IIAR); <em>D</em> = diameter luar bejana (m); <em>L</em> = panjang bejana (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan koefisien desain bejana <em>f</em> · <em>D</em> · <em>L</em> sesuai standar ANSI/IIAR 2-2021 untuk menentukan kapasitas minimum PRV, lalu verifikasi batas jatuh tekanan pipa pembuangan (<em>backpressure</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bejana HPR memiliki diameter luar <em>D</em> = 1,2 m dan panjang <em>L</em> = 4,0 m. Dengan rumus estimasi kapasitas minimum ANSI/IIAR 2 (versi SI kasar <em>C</em> = 0,0816 × <em>f</em> × <em>D</em> × <em>L</em> kg/s, atau <em>C</em><sub>lb/min</sub> = <em>f</em> × <em>D</em><sub>ft</sub> × <em>L</em><sub>ft</sub> dengan <em>f</em> = 0,5 untuk NH3), nilai <em>D</em>·<em>L</em> = 4,8 m<sup>2</sup>; pilih PRV tersertifikasi dengan kapasitas terukur melebihi syarat standar. Latihan: sebutkan alasan wajib digunakannya <em>three-way changeover valve</em> pada bejana tekan.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ukuran pasti PRV dan <em>discharge header</em> gabungan wajib memakai persamaan penuh ANSI/IIAR 2-2021.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan pelindung bagi HPR/LPR Bab 6 dan inspeksi lima tahunan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pipa pembuangan PRV mengarah ke dalam ruang mesin atau melewati tenggat penggantian 5 tahun.</p>
  </details>
  <details>
  <summary><h3>E. Sistem penyerap air (diffusion tank / emergency scrubber) dan tanggap darurat</h3></summary>
  <p><strong>Catatan:</strong> Menetralkan uap amonia hasil pelepas darurat agar tidak mencemari lingkungan permukiman sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep <em>emergency diffusion tank</em> berbasis kelarutan tinggi NH3 dalam air dan kewajiban rencana tanggap darurat (ANSI/IIAR 2-2021; ANSI/IIAR 7-2025).</p>
  <h4>Poin bahasan</h4><p>Kelarutan NH3 sangat tinggi dalam air membentuk NH4OH; perhitungan volume air minimum penyerap; latihan evakuasi berkala; ketersediaan SCBA (<em>self-contained breathing apparatus</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>m</em><sub>NH3,rel</sub> = massa NH3 berpotensi terlepas (kg); <em>V</em><sub>water</sub> = volume air minimum tangki difusi (L).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kebutuhan air minimum menurut rasio penyerapan aman fasilitas (lazim ≥ 8–10 L air per kg amonia pada konsentrasi larutan aman) dan simpan SCBA di luar zona bahaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fasilitas merencanakan tangki difusi darurat untuk menyerap potensi pelepasan 150 kg uap NH3 dengan rasio desain 10 L air/kg NH3. Volume air minimum = 150 × 10 = 1.500 L (1,5 m<sup>3</sup>). Latihan: hitung volume tangki difusi minimum bila potensi pelepasan sebesar 240 kg dengan rasio 10 L/kg.</p>
  <h4>Batas Cakupan</h4><p>Pengolahan dan pembuangan limbah air amonia hasil darurat wajib mematuhi aturan lingkungan setempat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur operasi darurat pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira masker kain biasa atau respirator kartrid ringan cukup untuk memasuki ruang mesin saat kebocoran > 300 ppm.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kontrol Otomasi Industri, Instrumentasi, dan Prosedur Operasi Aman</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konsep pengantar kontrol otomasi pabrik pendingin (tidak menggantikan buku pemrograman PLC mendalam), instrumentasi utama, alarm, serta penyusunan SOP sesuai ANSI/IIAR 7-2025 (Stoecker (1998); ANSI/IIAR 7-2025).</p>
  <details>
  <summary><h3>A. Pengantar arsitektur kontrol industri: sensor, PLC/SCADA, dan loop PID</h3></summary>
  <p><strong>Catatan:</strong> Memberikan peta antarmuka antara peralatan refrigerasi fisik dan sistem kontrol otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran sensor lapangan, pengendali lokal/PLC, antarmuka HMI/SCADA, dan aktuator dalam menjaga suhu serta tekanan stabil (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Sinyal standar 4–20 mA; loop pengendalian kapasitas kompresor berdasarkan tekanan hisap (<em>suction pressure</em>); pengendalian kipas kondensor dari tekanan buang; <em>trending</em> historis.</p>
  <h4>Definisi &amp; notasi</h4><p>PV = nilai terukur proses; SP = nilai sasaran; CV = keluaran kendali (% bukaan katup/VSD); <em>e</em> = SP − PV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap sinyal keselamatan kritis (<em>high pressure cutout</em>, <em>low level LPR</em>) memiliki sakelar mekanis/relai keras (<em>hardwired</em>) yang independen dari perangkat lunak PLC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemancar tekanan hisap 4–20 mA terkalibrasi pada rentang −100 kPa g (4 mA) hingga +300 kPa g (20 mA). Bila terbaca arus 10 mA, nilai tekanan = −100 + [(10 − 4)/(20 − 4)] × 400 = −100 + 150 = +50 kPa g. Latihan: hitung tekanan yang diwakili oleh sinyal 14 mA pada pemancar yang sama.</p>
  <h4>Batas Cakupan</h4><p>Pemrograman <em>ladder logic</em> PLC dan protokol jaringan Modbus/Ethernet-IP dibahas pada literatur otomasi khusus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh pengendali Bab 5, 7, 8, 9, dan 17.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan sakelar proteksi tekanan tinggi mekanis hanya karena PLC sudah membaca pemancar tekanan.</p>
  </details>
  <details>
  <summary><h3>B. Instrumentasi level bejana tekan, tekanan, dan temperatur kritis</h3></summary>
  <p><strong>Catatan:</strong> Memilih sensor yang tahan kondisi dingin dan tidak salah baca akibat pembekuan atau buih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sensor level radar/pelampung/kapasitansi pada LPR serta persyaratan akurasi kalibrasi sensor suhu (ANSI/IIAR 6-2025; Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p><em>Float switch</em> mekanis, radar gelombang terpandu (<em>GWR</em>), kapasitansi; pemancar tekanan tahan getaran; sensor RTD Pt100 untuk akurasi ±0,1–0,3 K di gudang farmasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ<em>h</em><sub>lvl</sub> = rentang level operasi (%); <em>T</em><sub>err</sub> = deviasi kalibrasi sensor (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan verifikasi silang antara pembacaan level elektronik dan <em>frost line</em>/<em>oil column</em> luar, serta jadwalkan kalibrasi RTD tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor suhu RTD ruang farmasi (+2°C s.d. +8°C) dibandingkan terhadap termometer acuan bersertifikat: ruang terbaca +5,4°C sedangkan acuan membaca +6,0°C (<em>offset</em> −0,6 K). Bila batas toleransi kalibrasi ±0,3 K, sensor wajib disetel ulang atau diganti. Latihan: hitung <em>offset</em> bila sensor membaca −19,7°C sementara acuan membaca −20,2°C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian elektronik kondisioner sinyal RTD.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung validasi suhu Bab 11F.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi rutin <em>high-level float switch</em> pada LPR sehingga risiko <em>liquid carryover</em> ke kompresor meningkat.</p>
  </details>
  <details>
  <summary><h3>C. Penyusunan SOP operasi normal, start-up, shut-down, dan pump-down (IIAR 7-2025)</h3></summary>
  <p><strong>Catatan:</strong> Menciptakan panduan kerja tertulis yang dapat diikuti secara konsisten oleh setiap giliran operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur minimum prosedur operasi standar untuk sistem amonia tertutup sesuai ANSI/IIAR 7-2025 (ANSI/IIAR 7-2025).</p>
  <h4>Poin bahasan</h4><p>Enam fase wajib: <em>initial startup</em>, operasi normal, <em>temporary/emergency shutdown</em>, <em>normal shutdown</em>, <em>pump-down</em>, dan operasi setelah perbaikan.</p>
  <h4>Definisi &amp; notasi</h4><p>SOP = prosedur operasi standar; LOTO = penguncian dan pelabelan energi berbahaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan langkah berurutan untuk tiap katup menggunakan nomor tag P&amp;ID aktual, sertakan rentang nilai aman, konsekuensi penyimpangan, dan langkah koreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada SOP <em>pump-down</em> evaporator sebelum perbaikan, urutan verifikasi menetapkan tekanan isap turun bertahap hingga 0–10 kPa g dan dipantau stabil selama 15 menit setelah katup cairan ditutup; apabila tekanan naik kembali > 20 kPa, indikasinya katup isolasi masih bocor atau cairan terperangkap belum menguap penuh. Latihan: sebutkan empat informasi wajib pada tiap lembar SOP IIAR 7.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pelatihan praktik langsung operator bersertifikat di pabrik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keselamatan Bab 17 dengan disiplin pemeliharaan Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan instruksi lisan antar-operator tanpa SOP tertulis bertanda tangan dan bernomor tag katup.</p>
  </details>
  <details>
  <summary><h3>D. Program inspeksi, pengujian, dan pemeliharaan rutin (IIAR 6-2025)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan jadwal preventif untuk mencegah kebocoran, korosi di bawah insulasi (CUI), dan kegagalan PRV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan frekuensi pemeriksaan harian, bulanan, tahunan, dan lima tahunan komponen sistem R-717 (ANSI/IIAR 6-2025).</p>
  <h4>Poin bahasan</h4><p>Harian: catat tekanan, suhu, oli, level LPR; bulanan: uji detektor/<em>eyewash</em>/kipas darurat; tahunan: uji <em>cutout</em> kompresor dan inspeksi CUI; 5 tahunan: ganti/uji PRV.</p>
  <h4>Definisi &amp; notasi</h4><p>CUI = korosi di bawah insulasi; MTBF = waktu rata-rata antar-kegagalan (jam); ITM = inspeksi, pengujian, pemeliharaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat matriks jadwal ITM berbasis ANSI/IIAR 6-2025 lengkap dengan bukti rekaman uji dan tindak lanjut temuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik beroperasi kontinu 8.760 jam/tahun dengan 6 katup PRV yang masing-masing wajib diganti tiap 5 tahun. Untuk meratakan beban anggaran tahunan, jadwal pergantian bergilir dapat dirancang 1–2 unit PRV per tahun tanpa melewati masa pakai 5 tahun masing-masing katup. Latihan: sebutkan dua komponen keselamatan yang wajib diuji minimal bulanan.</p>
  <h4>Batas Cakupan</h4><p>Prosedur NDT ultrasonik tebal dinding pipa merujuk pada standar inspeksi API/ASME terkait.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pemeliharaan prediktif pada Bab 19B.</p>
  <h4>Kesalahan umum</h4><p>Menunggu sampai pipa bocor di bawah insulasi basah baru melakukan pengecekan korosi (CUI).</p>
  </details>
  <details>
  <summary><h3>E. Logika interlock keselamatan dan pencegahan salah operasi manual</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan risiko kesalahan manusia melalui penguncian otomatis dan prosedur LOTO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang urutan <em>interlock</em> dasar antara ventilasi darurat, pompa LPR, dan kompresor utama (ANSI/IIAR 2-2021; ANSI/IIAR 7-2025).</p>
  <h4>Poin bahasan</h4><p><em>Interlock</em> level tinggi LPR mematikan kompresor; <em>interlock</em> level rendah LPR mematikan pompa; <em>interlock</em> tekanan tinggi menghentikan motor; prosedur LOTO saat membuka pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO = <em>Lockout/Tagout</em>; HH/LL = alarm/trip sangat tinggi/sangat rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji simulasi <em>trip</em> (<em>loop check</em>) setiap tahun untuk memastikan setiap kondisi alarm/trip benar-benar memutus aktuator yang dituju.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: simulasi sinyal level sangat tinggi (HH) pada LPR diuji sebelum komisioning; hasil yang wajib teramati dalam ≤ 2 detik adalah kompresor <em>booster</em> berhenti, lampu peringatan merah menyala, dan katup pasokan cairan dari HPR menutup. Latihan: sebutkan dua risiko langsung bila <em>interlock</em> HH pada LPR dinonaktifkan sementara (<em>jumper</em>).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem keselamatan fungsional SIL tingkat tinggi untuk pabrik kimia skala besar.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek keandalan operasional sebelum evaluasi total Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>bypass</em> sementara pada sakelar pengaman lalu lupa mengaktifkannya kembali setelah perbaikan selesai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Audit Energi, Pemeliharaan Prediktif, dan Sintesis Keputusan Pabrik Pendingin</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum metode audit efisiensi energi spesifik pabrik dingin, pemeliharaan prediktif kompresor dan penukar panas, serta kerangka keputusan terpadu dalam memilih arsitektur sistem amonia (Stoecker (1998); ANSI/IIAR 6-2025).</p>
  <details>
  <summary><h3>A. Indikator kinerja energi spesifik (kWh/m³·tahun dan kW/TR) pabrik dingin</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tolok ukur kuantitatif untuk membandingkan kinerja fasilitas antar-tahun maupun antar-pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung SEC (<em>Specific Energy Consumption</em>) per volume gudang dan per ton es/produk guna mengidentifikasi pemborosan (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>SEC gudang beku lazim 30–60 kWh/(m<sup>3</sup>·tahun) tergantung lalu lintas pintu; kW/TR sistem terintegrasi (termasuk kipas kondensor, evaporator, pompa).</p>
  <h4>Definisi &amp; notasi</h4><p>SEC = <em>E</em><sub>tahun</sub> / <em>V</em><sub>room</sub> (kWh/(m<sup>3</sup>·tahun)); kW/TR<sub>tot</sub> = (<em>Ẇ</em><sub>comp</sub> + <em>Ẇ</em><sub>aux</sub>)/TR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan data tagihan listrik total ruang mesin selama 12 bulan, pisahkan dari beban kantor/pengolahan lain, lalu bagi dengan volume bersih gudang atau tonase produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gudang beku bervolume 12.000 m<sup>3</sup> mengonsumsi 660.000 kWh/tahun khusus untuk sistem refrigerasi. Maka SEC = 660.000/12.000 = 55,0 kWh/(m<sup>3</sup>·tahun). Jika audit memperbaiki tekanan kondensasi dan waktu buka pintu sehingga turun ke 45,0 kWh/(m<sup>3</sup>·tahun), penghematannya = 120.000 kWh/tahun (18,2%). Latihan: hitung SEC untuk gudang 8.000 m<sup>3</sup> dengan konsumsi tahunan 384.000 kWh.</p>
  <h4>Batas Cakupan</h4><p>Nilai tolok ukur antar-pabrik harus dinormalisasi terhadap suhu iklim lokal dan rasio pergantian produk.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh peluang penghematan dari Bab 3, 7, 8, 9, dan 11.</p>
  <h4>Kesalahan umum</h4><p>Hanya memantau daya kompresor tanpa memasukkan daya kipas kondensor, pompa sirkulasi, dan pemanas <em>defrost</em>.</p>
  </details>
  <details>
  <summary><h3>B. Pemeliharaan prediktif: analisis getaran, termografi, dan tren performa</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi keausan bantalan kompresor dan pengotoran koil lebih dini sebelum terjadi kegagalan mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan parameter getaran, suhu panel listrik, dan tren pendekatan suhu (<em>approach</em>) kondensor/evaporator sebagai sinyal perawatan (ANSI/IIAR 6-2025).</p>
  <h4>Poin bahasan</h4><p>Spektrum getaran bantalan kompresor ulir; termografi panel MCC dan insulasi dingin; kenaikan Δ<em>T</em><sub>wb</sub> kondensor sebagai indikator kerak.</p>
  <h4>Definisi &amp; notasi</h4><p><em>v</em><sub>rms</sub> = kecepatan getaran efektif (mm/s); Δ<em>T</em><sub>app</sub> = <em>T</em><sub>cond</sub> − <em>T</em><sub>wb</sub> (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat garis dasar (<em>baseline</em>) saat komisioning bersih. Jadwalkan pembersihan koil kondensor apabila Δ<em>T</em><sub>app</sub> naik ≥ 2 K di atas baseline pada beban serupa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kondensor bersih memiliki pendekatan <em>T</em><sub>cond</sub> − <em>T</em><sub>wb</sub> = 7,0 K. Setelah 6 bulan, pada beban dan <em>T</em><sub>wb</sub> sama, nilai pendekatan naik menjadi 10,5 K (deviasi +3,5 K). Pada penalti 2,5%/K, daya kompresor meningkat ≈ 8,8%, memicu jadwal pembersihan kerak segera. Latihan: hitung kenaikan persen daya estimasi bila pendekatan suhu naik dari 8,0 K menjadi 11,0 K.</p>
  <h4>Batas Cakupan</h4><p>Analisis getaran tingkat lanjut (ISO 10816/20816) dikerjakan oleh spesialis getaran bersertifikat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi jadwal ITM preventif Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan kerak kondensor hanya setahun sekali tanpa memantau kenaikan tekanan kondensasi aktual.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa quick-wins penghematan energi tanpa investasi besar</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tindakan optimasi berbiaya rendah dengan masa pengembalian cepat (< 1 tahun).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprioritaskan langkah <em>quick-wins</em> seperti penurunan tekanan kondensasi, <em>auto-purging</em>, penutupan celah pintu, dan jadwal <em>defrost</em> berbasis kondisi (Stoecker (1998)).</p>
  <h4>Poin bahasan</h4><p>Hapus udara terjebak (NCG); aktifkan <em>floating head pressure</em>; kurangi waktu buka pintu; hindari <em>defrost</em> berlebihan; sesuaikan jam beban puncak listrik.</p>
  <h4>Definisi &amp; notasi</h4><p><em>PBP</em> = biaya investasi / penghematan biaya per tahun (tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan peluang perbaikan berdasarkan nilai masa pengembalian sederhana (<em>simple payback</em>) dari tercepat ke terlama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbaikan tirai pintu dan penjadwalan ulang <em>defrost</em> berbiaya Rp25 juta menghasilkan penghematan energi 45.000 kWh/tahun. Dengan tarif listrik Rp1.500/kWh (Rp67,5 juta/tahun), <em>simple payback</em> = 25/67,5 ≈ 0,37 tahun (≈ 4,4 bulan). Latihan: hitung <em>simple payback</em> investasi <em>auto-purger</em> Rp60 juta yang menghemat 55.000 kWh/tahun pada tarif Rp1.500/kWh.</p>
  <h4>Batas Cakupan</h4><p>Tarif listrik industri bersifat ilustratif; analisis finansial final wajib memperhitungkan biaya modal dan tarif lokal.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke matriks sintesis pemilihan sistem pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengusulkan penggantian kompresor baru yang mahal sebelum menuntaskan kebocoran udara dan kerak kondensor.</p>
  </details>
  <details>
  <summary><h3>D. Matriks keputusan pemilihan arsitektur: R-717 1-tingkat, 2-tingkat, vs kaskade NH3/CO2</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh pertimbangan termodinamika, keselamatan, dan biaya ke dalam satu kerangka keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi sistem paling tepat berdasarkan suhu evaporasi, kapasitas pabrik, batas muatan amonia, dan kedekatan dengan permukiman (Stoecker (1998); ANSI/IIAR 2-2021).</p>
  <h4>Poin bahasan</h4><p><em>Chill</em> (0 s.d. +4°C): 1-tingkat R-717; <em>Freeze</em> (−18 s.d. −35°C): 2-tingkat R-717 atau NH3/CO2 bila muatan dibatasi; <em>Deep-freeze</em> (−35 s.d. −45°C): 2-tingkat atau kaskade NH3/CO2.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor terbobot <em>S</em> = Σ(<em>w</em><sub>i</sub> · <em>s</em><sub>i</sub>); bobot Σ<em>w</em><sub>i</sub> = 1,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan bobot pada empat kriteria (efisiensi energi, keselamatan muatan, biaya investasi, kemudahan perawatan) lalu hitung skor total tiap alternatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pabrik dekat kawasan padat (−35°C, kapasitas 400 kW), bobot: efisiensi 0,30; keselamatan 0,40; biaya awal 0,15; perawatan 0,15. Sistem 2-tingkat R-717 (skor 9, 5, 8, 8) → 0,30×9 + 0,40×5 + 0,15×8 + 0,15×8 = 7,10. Kaskade NH3/CO2 (skor 8, 9, 6, 7) → 0,30×8 + 0,40×9 + 0,15×6 + 0,15×7 = 7,95 (unggul karena keselamatan). Latihan: hitung ulang skor keduanya bila bobot efisiensi dinaikkan ke 0,50 dan keselamatan diturunkan ke 0,20.</p>
  <h4>Batas Cakupan</h4><p>Bobot kriteria bergantung pada kebijakan korporasi dan regulasi perizinan daerah.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh perbandingan dari Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan arsitektur yang sama untuk semua lokasi pabrik tanpa menyesuaikan batas risiko kedekatan permukiman.</p>
  </details>
  <details>
  <summary><h3>E. Peta jalan implementasi, komisioning menyeluruh, dan peningkatan berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menutup volume dengan urutan serah terima dari proyek konstruksi ke operasi jangka panjang yang aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum tahapan uji tekanan, vakum-dehidrasi, pengisian awal, SAT, serta siklus tinjauan tahunan IIAR 6 dan IIAR 7 (ANSI/IIAR 6-2025; ANSI/IIAR 7-2025).</p>
  <h4>Poin bahasan</h4><p>Uji kekuatan tekanan nitrogen; evakuasi vakum mendalam; pengisian R-717 bertahap; verifikasi semua <em>interlock</em> dan detektor; pemetaan suhu gudang; evaluasi energi tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>t</em><sub>hold</sub> = durasi uji tahan tekanan/vakum (jam); <em>p</em><sub>test</sub> = tekanan uji desain (bar g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi seluruh dokumen <em>as-built</em> P&amp;ID, sertifikat PRV, SOP IIAR 7, dan log pelatihan operator sudah lengkap sebelum pengisian penuh refrigeran dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji vakum komisioning selesai bila sistem mampu mencapai tekanan absolut ≤ 500 mikron Hg (≈ 67 Pa) dan bertahan dengan kenaikan tidak melebihi batas uji selama 12 jam penuh tanpa kebocoran terdeteksi. Setelah seluruh 5 gerbang pra-start (mekanis, instrumen, PRV, ventilasi, SOP) terverifikasi 100%, barulah izin pengisian amonia diterbitkan. Latihan: sebutkan tiga bukti wajib yang harus diverifikasi sebelum cairan R-717 pertama kali dimasukkan ke HPR.</p>
  <h4>Batas Cakupan</h4><p>Pelaksanaan konstruksi dan pengelasan wajib diawasi kontraktor bersertifikat refrigerasi amonia.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 55 secara utuh dan terpadu.</p>
  <h4>Kesalahan umum</h4><p>Memulai pengisian refrigeran amonia ketika sistem deteksi kebocoran dan ventilasi darurat belum selesai diuji.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Stoecker, W. F. (1998). <em>Industrial Refrigeration Handbook</em> (1st ed.). McGraw-Hill. ISBN 978-0-07-061623-3.</li>
  <li>IIAR. (2021). <em>ANSI/IIAR 2-2021: Standard for Design of Safe Closed-Circuit Ammonia Refrigeration Systems</em>. International Institute of All-Natural Refrigeration.</li>
  <li>IIAR. (2025). <em>ANSI/IIAR 6-2025: Standard for the Inspection, Testing, and Maintenance of Closed-Circuit Ammonia Refrigeration Systems</em>. International Institute of All-Natural Refrigeration.</li>
  <li>IIAR. (2025). <em>ANSI/IIAR 7-2025: Standard for Developing Operating Procedures for Closed-Circuit Ammonia Mechanical Refrigeration Systems</em>. International Institute of All-Natural Refrigeration.</li>
  <li>ASHRAE. (2024). <em>ANSI/ASHRAE Standard 15-2024: Safety Standard for Refrigeration Systems</em>. American Society of Heating, Refrigerating and Air-Conditioning Engineers.</li>
  <li>ASHRAE. (2024). <em>ANSI/ASHRAE Standard 34-2024: Designation and Safety Classification of Refrigerants</em>. American Society of Heating, Refrigerating and Air-Conditioning Engineers.</li>
  <li>ISO. (2024). <em>ISO 817:2024 — Refrigerants — Designation and safety classification</em>. International Organization for Standardization.</li>
  <li>ISO. (2014). <em>ISO 5149-1:2014 — Refrigerating systems and heat pumps — Safety and environmental requirements — Part 1: Definitions, classification and selection criteria</em>. International Organization for Standardization.</li>
</ol>
