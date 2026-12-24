<h1>Karburator hingga Injeksi: Sistem Suplai Bahan Bakar</h1>
<p>Cetak biru ini merancang buku <strong>Karburator hingga Injeksi: Sistem Suplai Bahan Bakar</strong> (Buku 15, Bidang 02. Teknik Mesin, Cabang 03. Konversi Energi dan Termofluida, Rumpun Motor Bakar dan Pembakaran). Fokus buku ini adalah rekayasa penghantaran, penakaran, atomisasi, dan kendali bahan bakar untuk mesin SI dan CI: hidrodinamika Venturi, orifis, dan atomisasi; karburator mekanis Venturi tetap dan vakum konstan; tangki bahan bakar, filtrasi bertingkat, sistem <em>returnless</em>, dan EVAP; pompa tekanan rendah hingga pompa tekanan tinggi GDI (200&ndash;350 bar) dan diesel common-rail (1.600&ndash;2.500 bar); sensor penentu massa udara dan umpan balik lambda (MAF, MAP, CKP/CMP, ECT, narrowband/UEGO); injeksi bensin port (PFI), injeksi langsung (GDI), dan diesel common-rail (CRS) solenoid/piezo; strategi kontrol ECU (<em>open-loop</em>, <em>closed-loop</em>, STFT/LTFT, <em>flex-fuel</em>); sistem bahan bakar gas (LPG dan CNG); perancangan pipa dan kompatibilitas material; pengujian bangku aliran, <em>back-leak</em>, osiloskop, diagnostik gejala, retrofit E85/B40, pemeliharaan preventif, empat studi kasus terpadu, serta keselamatan kerja tekanan ekstrem.</p>
<p><strong>Batas Cakupan:</strong> sistem penghantar, penakar, dan injeksi bahan bakar sebelum penyalaan serta diagnostik terkait; sifat fisikokimia bahan bakar, stoikiometri, dan nilai kalor LHV/HHV dirujuk dari Buku 14, siklus termodinamika Otto/Diesel/Atkinson berada di Buku 13, dan dinamika pembakaran, waktu tunda penyalaan, serta fenomena <em>knocking</em> di dalam silinder menjadi milik Buku 16.</p>
<p><strong>Profil Pembaca &amp; Prasyarat:</strong> mahasiswa S1 teknik mesin/otomotif, teknisi diagnostik modern, insinyur pengujian, serta pembelajar mandiri yang sudah memahami mekanika fluida dasar dan materi bahan bakar/AFR dari Buku 14.</p>
<h2>Daftar Bab Buku 15</h2>
<ol>
<li>Bab 1: Peran dan Evolusi Sistem Suplai Bahan Bakar (5 subbab)</li>
<li>Bab 2: Dasar Hidrodinamika Orifis, Venturi, dan Atomisasi (5 subbab)</li>
<li>Bab 3: Arsitektur dan Prinsip Kerja Karburator Mekanis (5 subbab)</li>
<li>Bab 4: Tangki Bahan Bakar, Filtrasi, dan Sistem EVAP (5 subbab)</li>
<li>Bab 5: Pompa Bahan Bakar dan Regulator Tekanan (5 subbab)</li>
<li>Bab 6: Sensor Penentu Massa Udara, Beban, dan Umpan Balik Lambda (5 subbab)</li>
<li>Bab 7: Injeksi Bensin Port (PFI / MPI): Prinsip dan Perhitungan (6 subbab)</li>
<li>Bab 8: Injeksi Langsung Bensin (GDI / SIDI) (5 subbab)</li>
<li>Bab 9: Sistem Injeksi Diesel: Mekanis hingga Common-Rail (CRS) (6 subbab)</li>
<li>Bab 10: Strategi Kontrol ECU: Open-Loop, Closed-Loop, dan Fuel Trim (5 subbab)</li>
<li>Bab 11: Sistem Suplai Bahan Bakar Gas: LPG dan CNG (5 subbab)</li>
<li>Bab 12: Perancangan Pipa, Rail, dan Kompatibilitas Material Sistem Suplai (5 subbab)</li>
<li>Bab 13: Pengujian Injektor, Pompa, dan Uji Tekanan Bahan Bakar (5 subbab)</li>
<li>Bab 14: Diagnostik Gejala dan Pemecahan Masalah Sistem Suplai (5 subbab)</li>
<li>Bab 15: Retrofit, Peningkatan Performa, dan Konversi Bahan Bakar (5 subbab)</li>
<li>Bab 16: Pemeliharaan Preventif dan Umur Pakai Sistem Suplai (5 subbab)</li>
<li>Bab 17: Studi Kasus Terpadu: Perancangan dan Audit Sistem Suplai (6 subbab)</li>
<li>Bab 18: Keselamatan Tekanan Tinggi, Kepatuhan, dan Transisi ke Buku 16 (5 subbab)</li>
</ol>
<details>
<summary><h2>Bab 1: Peran dan Evolusi Sistem Suplai Bahan Bakar</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan fungsi utama sistem suplai bahan bakar dari karburator mekanis hingga injeksi elektronik bertekanan tinggi.</p>
  <details>
  <summary><h3>A. Lima Fungsi Pokok Sistem Suplai Bahan Bakar</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tugas utama sistem penghantar bahan bakar di seluruh rentang beban dan putaran mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan lima fungsi pokok sistem suplai beserta parameter terukur yang mengontrolnya.</p>
  <h4>Poin bahasan</h4><ul><li>Penyimpanan aman dan pemompaan kontinu dari tangki ke unit penakar.</li><li>Filtrasi kotoran padat dan pemisahan air untuk melindungi komponen presisi.</li><li>Penakaran laju aliran bahan bakar sesuai massa udara masuk dan target <em>&lambda;</em>.</li><li>Atomisasi dan distribusi merata ke setiap silinder.</li><li>Kompensasi transien: start dingin, akselerasi cepat, deselerasi, dan variasi ketinggian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>m&#775;</em><sub>f</sub> laju massa bahan bakar (kg/s), <em>&lambda;</em> rasio udara berlebih, tekanan rail <em>p</em><sub>rail</sub> (bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit fungsi sistem: evaluasi tiap subsistem terhadap lima syarat di atas (pasokan, filtrasi, penakaran, atomisasi, kompensasi transien).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 4-silinder 120 kW (<em>BSFC</em> = 260 g/kWh, <em>&rho;</em> = 0,74 g/cm<sup>3</sup>) menuntut laju total 520 g/min atau 130 g/min (175,7 cm<sup>3</sup>/min) per silinder. Latihan: tentukan laju aliran total (L/jam) bila daya meningkat menjadi 150 kW pada BSFC sama.</p>
  <h4>Batas Cakupan</h4><p>Sifat kimia bahan bakar dan perhitungan nilai kalor LHV/HHV dibahas terpisah di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan luaran Buku 14 (target AFR, densitas, viskositas) menuju desain sistem mekanis-elektronik. Sumber: Heywood (2018) Ch. 7; Bosch Automotive Handbook (2018) Fuel Supply.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ukuran injektor hanya ditentukan oleh volume silinder (cc) tanpa memperhitungkan daya puncak dan BSFC.</p>
  </details>
  <details>
  <summary><h3>B. Peta Evolusi: Karburator, TBI, PFI, GDI, dan Common-Rail</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pendorong teknis peralihan dari sistem mekanis menuju elektronik terkendali mikroprosesor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan tekanan kerja dan akurasi penakaran lima generasi sistem suplai.</p>
  <h4>Poin bahasan</h4><ul><li>Karburator: vakum Venturi pasif (~0 bar tekanan injeksi), akurasi <em>&lambda;</em> terbatas.</li><li>TBI/SPI (<em>Throttle Body Injection</em>): satu injektor sentral bertekanan rendah (~1 bar).</li><li>PFI/MPI (<em>Port Fuel Injection</em>): satu injektor per silinder (~3&ndash;4 bar).</li><li>GDI (<em>Gasoline Direct Injection</em>): semprot langsung ke silinder (~150&ndash;350 bar).</li><li>Diesel Common-Rail (CRS): injeksi langsung bertekanan sangat tinggi (~1.600&ndash;2.500 bar).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>TBI, PFI/MPI, GDI, CRS (<em>Common-Rail System</em>), tekanan kerja <em>p</em><sub>inj</sub> (bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tiga atribut evolusi: lokasi penyemprotan, rentang tekanan kerja, dan kendali umpan balik tertutup (<em>closed-loop</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peralihan dari karburator ke PFI memungkinkan kontrol <em>closed-loop</em> <em>&lambda;</em> = 1,00 &plusmn; 0,01 yang menjadi syarat wajib katalis tiga arah (TWC). Latihan: urutkan karburator, PFI, GDI, dan common-rail menurut tekanan kerja tipikal.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci merek dagang tertentu secara historis; fokus pada arsitektur teknik umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan struktur Bab 3 hingga Bab 11 buku ini. Sumber: Heywood (2018) Ch. 7; Bosch Automotive Handbook (2018) Fuel Supply.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan GDI bensin (200&ndash;350 bar) dengan common-rail diesel (1.600&ndash;2.500 bar) dalam persyaratan material pompa.</p>
  </details>
  <details>
  <summary><h3>C. Persyaratan Berbeda Mesin SI versus Mesin CI</h3></summary>
  <p><strong>Catatan:</strong> Membedakan arsitektur penyaluran bahan bakar berdasarkan kebutuhan penyalaan busi dan kompresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa pompa diesel bekerja satu orde lebih tinggi dibanding pompa bensin.</p>
  <h4>Poin bahasan</h4><ul><li>Mesin SI: kontrol beban memakai katup throttle udara, bahan bakar mengikuti udara.</li><li>Mesin CI: tanpa throttle udara penuh; kontrol beban dilakukan langsung oleh massa bahan bakar terinjeksi.</li><li>Diesel memerlukan penetrasi semprotan kuat ke udara silinder terkompresi (~40&ndash;80 bar).</li><li>Lubrisitas diesel melumasi elemen pompa tekanan tinggi; bensin berpelumas rendah sehingga butuh desain pompa berbeda.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Throttling</em>, kontrol kuantitatif (CI) vs kontrol kualitas/kuantitas (SI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi prinsip kontrol beban: bila pedal gas ditekan pada mesin SI, bukaan throttle naik lebih dulu; pada mesin CI, durasi injeksi bertambah langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa diesel modern Bosch CRS3-25 mencapai 2.500 bar untuk memecah droplet solar di udara silinder bertekanan tinggi dan menekan asap hitam. Latihan: jelaskan mengapa bensin tidak dapat langsung digunakan pada pompa injeksi diesel tanpa aditif pelumas.</p>
  <h4>Batas Cakupan</h4><p>Dinamika <em>swirl/tumble</em> detail ruang bakar dan <em>knocking</em> dibahas di Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat viskositas/setana Buku 14 dengan mekanisme perangkat keras Buku 15. Sumber: Heywood (2018) Ch. 7; Bosch Automotive Handbook (2018) Fuel Supply.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin diesel selalu memiliki katup kupu-kupu (<em>throttle body</em>) untuk membatasi tenaga seperti mesin bensin.</p>
  </details>
  <details>
  <summary><h3>D. Batas Cakupan Buku 15 dalam Rumpun Motor Bakar</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan garis batas antara sistem suplai (Buku 15), bahan bakar/stoikiometri (Buku 14), dan pembakaran/knocking (Buku 16).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi topik yang masuk cakupan Buku 15 dan topik yang dialihkan ke buku tetangga.</p>
  <h4>Poin bahasan</h4><ul><li>Cakupan Buku 15: karburator, pompa, filter, rail, regulator, injektor PFI/GDI/CRS, sensor MAF/MAP/UEGO, dan kontrol ECU dasar.</li><li>Stoikiometri, LHV/HHV, dan standar mutu BBM tetap dirujuk dari Buku 14.</li><li>Fenomena <em>knocking</em>, waktu tunda penyalaan Arrhenius, dan gelombang tekanan silinder menjadi milik Buku 16.</li><li>Pemodelan siklus Otto/Diesel/Atkinson berada di Buku 13.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>In-scope</em> vs <em>out-of-scope</em>, rujukan silang seri Motor Bakar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah suatu bahasan berfokus pada penghantaran, penakaran, dan atomisasi bahan bakar sebelum penyalaan (Buku 15).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghitung pergeseran debit injektor saat tekanan rail naik dari 3 ke 4 bar termasuk Buku 15; menghitung <em>AFR</em><sub>s</sub> etanol termasuk Buku 14. Latihan: tentukan buku rujukan untuk topik (a) kurva distilasi ASTM D86 dan (b) ukuran <em>main jet</em> karburator.</p>
  <h4>Batas Cakupan</h4><p>Mengikuti struktur katalog rumpun Motor Bakar dan Pembakaran saat ini.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke prinsip dasar fluida dan atomisasi di Bab 2. Sumber: Heywood (2018) Ch. 7; Bosch Automotive Handbook (2018) Fuel Supply.</p>
  <h4>Kesalahan umum</h4><p>Mengulang penurunan stoikiometri lengkap atau teori angka oktan dari Buku 14 di bab injeksi.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Kinerja: Respons Transien, Emisi, dan Efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan metrik evaluasi mutu sistem suplai bahan bakar dalam rekayasa otomotif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan empat indikator kuantitatif performa sistem suplai bahan bakar.</p>
  <h4>Poin bahasan</h4><ul><li>Kestabilan deviasi <em>&lambda;</em> pada kondisi tunak (&plusmn;1%) dan transien (&plusmn;5%).</li><li>Keseragaman distribusi aliran antar silinder (variasi &lt; 3&ndash;5%).</li><li>Rentang dinamis injektor (rasio debit beban penuh terhadap idle).</li><li>Kepatuhan konsumsi energi parasitik pompa bahan bakar (terutama GDI dan CRS).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Dynamic range</em> (DR), <em>cylinder-to-cylinder maldistribution</em>, daya parasitik pompa <em>P</em><sub>pompa</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya hidrolik ideal pompa: <em>P</em><sub>hid</sub> = <em>Q</em> &middot; &Delta;<em>p</em> / <em>&eta;</em><sub>pompa</sub> (W, dengan <em>Q</em> dalam m<sup>3</sup>/s dan &Delta;<em>p</em> dalam Pa).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa common-rail mengalirkan 0,00004 m<sup>3</sup>/s (2,4 L/min) pada tekanan 2.000 bar (2&times;10<sup>8</sup> Pa) dengan <em>&eta;</em> = 0,70; daya penggeraknya = 8.000 / 0,70 = 11,4 kW. Latihan: bandingkan dengan pompa PFI bertekanan 3,5 bar pada laju alir sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci siklus uji emisi homologasi WLTP/EPA lengkap.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mempersiapkan dasar aliran orifis pada Bab 2. Sumber: Heywood (2018) Ch. 7; Bosch Automotive Handbook (2018) Fuel Supply.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan daya parasitik mekanis pompa tekanan tinggi saat mengevaluasi efisiensi total sistem injeksi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Dasar Hidrodinamika Orifis, Venturi, dan Atomisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyiapkan persamaan Bernoulli, debit orifis, dan mekanisme pemecahan jet cairan yang digunakan oleh seluruh karburator dan injektor.</p>
  <details>
  <summary><h3>A. Persamaan Bernoulli dan Efek Venturi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antara kecepatan aliran udara dan penurunan tekanan statis di leher Venturi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung beda tekanan vakum Venturi untuk kecepatan udara tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Aliran udara subsonik kecepatan rendah dapat didekati tak termampatkan (<em>Ma</em> &lt; 0,3).</li><li>Kontinuitas mempercepat aliran saat luas penampang menyempit di leher Venturi.</li><li>Penurunan tekanan statis menarik bahan bakar naik dari ruang pelampung karburator.</li><li>Rugi tekanan permanen pada Venturi yang menurunkan efisiensi volumetrik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>p</em><sub>1</sub> + &frac12;<em>&rho;</em><em>v</em><sub>1</sub><sup>2</sup> = <em>p</em><sub>2</sub> + &frac12;<em>&rho;</em><em>v</em><sub>2</sub><sup>2</sup>, &Delta;<em>p</em> = <em>p</em><sub>1</sub> &minus; <em>p</em><sub>2</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Abaikan kecepatan masuk <em>v</em><sub>1</sub> yang kecil dibanding <em>v</em><sub>t</sub> di leher: &Delta;<em>p</em> &approx; &frac12;<em>&rho;</em><sub>a</sub><em>v</em><sub>t</sub><sup>2</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara (<em>&rho;</em> = 1,18 kg/m<sup>3</sup>) mengalir di leher Venturi dengan kecepatan <em>v</em><sub>t</sub> = 65 m/s. Vakum yang tercipta adalah &Delta;<em>p</em> = 0,5 &times; 1,18 &times; 65<sup>2</sup> = 2.492,8 Pa (2,49 kPa). Latihan: hitung &Delta;<em>p</em> bila kecepatan naik dua kali lipat menjadi 130 m/s.</p>
  <h4>Batas Cakupan</h4><p>Pada <em>Ma</em> &gt; 0,3 koreksi kompresibilitas gas wajib diterapkan.</p>
  <h4>Keterkaitan</h4><p>Dasar kerja langsung seluruh karburator di Bab 3. Sumber: Heywood (2018) Ch. 7 &amp; Ch. 10; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap vakum Venturi berbanding lurus dengan kecepatan udara padahal sebanding dengan kuadrat kecepatannya.</p>
  </details>
  <details>
  <summary><h3>B. Aliran Bahan Bakar Melalui Orifis dan Koefisien Debit (C<sub>d</sub>)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju aliran cairan melewati lubang jet karburator atau lubang nosel injektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan persamaan orifis untuk menghitung debit massa maupun volume bahan bakar.</p>
  <h4>Poin bahasan</h4><ul><li>Koefisien debit <em>C</em><sub>d</sub> merangkum penyempitan vena kontrakta dan rugi gesekan.</li><li>Laju aliran massa sebanding dengan akar beda tekanan lintas orifis (&radic;&Delta;<em>p</em>).</li><li>Pengaruh densitas dan viskositas bahan bakar terhadap <em>C</em><sub>d</sub>.</li><li>Perubahan laju alir injektor ketika tekanan rail dimodifikasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>m&#775;</em><sub>f</sub> = <em>C</em><sub>d</sub><em>A</em>&radic;(2<em>&rho;</em><sub>f</sub>&Delta;<em>p</em>), <em>Q</em><sub>2</sub> = <em>Q</em><sub>1</sub>&radic;(&Delta;<em>p</em><sub>2</sub> / &Delta;<em>p</em><sub>1</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan kuadrat akar saat menghitung ulang rating debit injektor akibat perubahan tekanan bahan bakar terhadap tekanan manifold.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: injektor berkapasitas 250 cm<sup>3</sup>/min pada &Delta;<em>p</em> = 3 bar dinaikkan ke &Delta;<em>p</em> = 4 bar. Debit barunya <em>Q</em><sub>2</sub> = 250 &times; &radic;(4/3) = 288,7 cm<sup>3</sup>/min (+15,5%). Latihan: hitung tekanan yang dibutuhkan agar injektor 250 cm<sup>3</sup>/min mengalirkan 310 cm<sup>3</sup>/min.</p>
  <h4>Batas Cakupan</h4><p>Persamaan berlaku untuk aliran satu fasa tanpa kavitasi kuat di dalam lubang nosel.</p>
  <h4>Keterkaitan</h4><p>Digunakan di Bab 3 (ukuran jet karburator) dan Bab 7 (pemilihan injektor PFI). Sumber: Heywood (2018) Ch. 7 &amp; Ch. 10; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan tekanan rail sebesar 33% juga menaikkan debit injektor sebesar 33% (melupakan akar kuadrat).</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Atomisasi Primer dan Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana jet cairan berkecepatan tinggi terpecah menjadi jutaan droplet halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan peran bilangan Weber dan Ohnesorge dalam rezim pemecahan semprotan.</p>
  <h4>Poin bahasan</h4><ul><li>Atomisasi primer: ketidakstabilan permukaan jet cair di ujung nosel membentuk ligamen dan droplet awal.</li><li>Atomisasi sekunder: gaya aerodinamis memecah droplet besar menjadi butiran lebih halus.</li><li>Bilangan Weber (<em>We</em>): rasio gaya aerodinamis terhadap tegangan permukaan.</li><li>Bilangan Ohnesorge (<em>Oh</em>): pengaruh redaman viskositas cairan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>We</em> = <em>&rho;</em><sub>g</sub><em>v</em><sub>rel</sub><sup>2</sup><em>d</em> / <em>&sigma;</em>, <em>Oh</em> = <em>&mu;</em><sub>f</sub> / &radic;(<em>&rho;</em><sub>f</sub><em>&sigma;</em><em>d</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tren: peningkatan &Delta;<em>p</em> injeksi menaikkan <em>v</em><sub>rel</sub> sehingga <em>We</em> melonjak kuadratik dan ukuran droplet (SMD) turun tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: injektor common-rail diesel beroperasi pada tekanan 2.000 bar menciptakan kecepatan jet di atas 500 m/s sehingga cepat membentuk semprotan kabut halus di dalam silinder bertekanan tinggi. Latihan: sebutkan dampak kenaikan viskositas biodiesel terhadap bilangan <em>Oh</em> dan SMD.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan numerik Lagrangian droplet tidak dibahas secara mendalam di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat tegangan permukaan Buku 14 dengan desain lubang nosel di Bab 8&ndash;9. Sumber: Heywood (2018) Ch. 7 &amp; Ch. 10; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ukuran droplet tetap konstan ketika tekanan rail diturunkan pada putaran idle.</p>
  </details>
  <details>
  <summary><h3>D. Geometri Semprotan: Sudut Kerucut, Penetrasi, dan SMD</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter geometris semprotan injektor yang menentukan kualitas pencampuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan trade-off antara panjang penetrasi semprotan dan pembasahan dinding silinder.</p>
  <h4>Poin bahasan</h4><ul><li>Sudut semprotan (<em>spray cone angle</em>) memengaruhi penyebaran uap di ruang bakar.</li><li>Panjang penetrasi (<em>spray tip penetration</em>): terlalu pendek menyisakan udara tak terpakai; terlalu panjang membasahi dinding silinder.</li><li><em>Sauter Mean Diameter</em> (SMD): diameter droplet dengan rasio volume-ke-luas permukaan sama dengan total semprotan.</li><li>Jumlah dan susunan lubang nosel (<em>multi-hole injector</em>).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>SMD (<em>d</em><sub>32</sub>), penetrasi <em>S</em>(<em>t</em>), sudut semprotan <em>&theta;</em><sub>spray</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan desain dasar: sesuaikan jumlah lubang nosel dan sudut semprotan dengan geometri mangkuk piston (CI) atau dinding ruang bakar (GDI) agar tidak terjadi <em>wall impingement</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: injektor GDI multi-lubang (6 lubang) dirancang untuk menyeimbangkan pendinginan muatan dan mencegah bensin menempel di dinding liner yang memicu pengenceran oli dan partikulat (PN). Latihan: apa akibatnya jika nosel injektor tersumbat sebagian oleh deposit karbon?</p>
  <h4>Batas Cakupan</h4><p>Korelasi empiris panjang penetrasi Hiroyasu hanya dirujuk secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada perbandingan PFI, GDI, dan common-rail (Bab 7&ndash;9). Sumber: Heywood (2018) Ch. 7 &amp; Ch. 10; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan penetrasi semprotan yang paling jauh selalu menghasilkan pembakaran paling bersih.</p>
  </details>
  <details>
  <summary><h3>E. Kavitasi dan Fluks Kritis pada Saluran Bahan Bakar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya pembentukan gelembung uap di dalam pompa atau nosel saat tekanan lokal turun di bawah tekanan uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kondisi pemicu kavitasi dan <em>vapor lock</em> beserta mitigasinya.</p>
  <h4>Poin bahasan</h4><ul><li>Kavitasi terjadi ketika tekanan statis lokal jatuh di bawah <em>p</em><sub>sat</sub> bahan bakar.</li><li>Kolaps gelembung uap memicu erosi permukaan logam pompa dan nosel.</li><li><em>Vapor lock</em> pada saluran bensin panas menghentikan pemompaan cairan.</li><li>Strategi pencegahan: tekanan dorong tangki positif (<em>lift pump</em>) dan pendinginan saluran balik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>NPSH (<em>Net Positive Suction Head</em>), <em>p</em><sub>sat</sub>(<em>T</em>), erosi kavitasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tekanan isap absolut pada pompa tekanan tinggi selalu melampaui <em>p</em><sub>sat</sub> bahan bakar pada suhu operasi maksimum dengan margin keamanan memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memindahkan pompa bensin dari ruang mesin panas ke dalam tangki (<em>in-tank electric pump</em>) memberi tekanan dorong positif sepanjang saluran ke mesin sehingga mencegah <em>vapor lock</em>. Latihan: mengapa bensin ber-RVP tinggi lebih rentan mengalami <em>vapor lock</em> di jalur macet?</p>
  <h4>Batas Cakupan</h4><p>Analisis struktur gelombang kejut mikroskopis kavitasi berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan RVP Buku 14 dengan desain pompa di Bab 5. Sumber: Heywood (2018) Ch. 7 &amp; Ch. 10; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang pompa bahan bakar listrik hisap jauh di atas tangki tanpa pompa primer pada kendaraan modern.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Arsitektur dan Prinsip Kerja Karburator Mekanis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi klasik karburator Venturi tetap, sistem pelampung, rangkaian idle, utama, akselerasi, dan choke.</p>
  <details>
  <summary><h3>A. Anatomi Karburator Venturi Tetap dan Ruang Pelampung</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan komponen dasar penyimpan level bahan bakar tetap dan penghasil vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi <em>float bowl</em>, jarum pelampung, <em>main jet</em>, dan katup throttle.</p>
  <h4>Poin bahasan</h4><ul><li>Ruang pelampung menjaga tinggi permukaan bahan bakar konstan agar tekanan hidrostatik ke nosel stabil.</li><li>Ventilasi ruang pelampung menyamakan tekanan di atas cairan dengan tekanan atmosfer atau intake.</li><li>Nosel utama diletakkan sedikit di atas level pelampung (~1&ndash;3 mm) untuk mencegah kebocoran saat mesin mati.</li><li>Katup kupu-kupu (throttle) mengatur aliran massa udara masuk.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Float level</em>, <em>needle &amp; seat valve</em>, <em>main jet</em>, <em>throttle butterfly</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kewajaran level pelampung: bila terlalu tinggi, campuran cenderung kaya dan rawan banjir; bila terlalu rendah, bahan bakar terlambat naik dan campuran menjadi kurus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbedaan tinggi permukaan pelampung sebesar beberapa milimeter mengubah gaya dorong hidrostatik yang dibutuhkan vakum Venturi untuk memulai pengabutan. Latihan: jelaskan mengapa katup jarum pelampung sering bocor menyebabkan bensin keluar lewat saluran buang udara karburator.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada karburator <em>fixed-venturi</em>; variasi <em>constant-vacuum</em> disinggung singkat pada 3E.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan rangkaian bahan bakar tambahan di 3B&ndash;3D. Sumber: Heywood (2018) Ch. 7; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi saringan ventilasi ruang pelampung saat mendiagnosis campuran yang tiba-tiba terlalu kaya.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian Idle, Transisi (Slow Jet), dan Pengaturan Putaran Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana karburator menyuplai bahan bakar saat katup throttle hampir tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa nosel utama tidak aktif pada putaran idle dan peran <em>idle mixture screw</em>.</p>
  <h4>Poin bahasan</h4><ul><li>Pada idle, aliran udara di Venturi terlalu lambat sehingga vakum di nosel utama hampir nol.</li><li>Vakum tinggi justru terbentuk di hilir katup throttle dekat lubang <em>idle port</em>.</li><li><em>Pilot/slow jet</em> dan sekrup udara/bahan bakar menakar campuran saat putaran rendah.</li><li>Lubang progresi (<em>transfer slots</em>) menjembatani transisi dari idle ke rangkaian utama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Idle port</em>, <em>pilot jet</em>, <em>transfer port</em>, vakum manifold tinggi (~50&ndash;70 kPa vakum).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyetelan idle dasar: setel kecepatan idle mekanis dan sekrup campuran secara bergantian pada suhu kerja normal hingga diperoleh putaran stabil dan emisi CO sesuai batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tersumbatnya <em>pilot jet</em> kecil oleh residu gum membuat mesin tidak mau hidup saat idle, tetapi masih dapat menyala ketika throttle dibuka lebar. Latihan: jelaskan perbedaan lokasi kerja vakum antara rangkaian idle dan rangkaian utama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur pembongkaran spesifik per merek karburator sepeda motor/mobil.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan fungsi dasar 3A ke pengayaan beban penuh dan akselerasi di 3C&ndash;3D. Sumber: Heywood (2018) Ch. 7; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Memutar sekrup udara idle saat mesin masih dingin sehingga setelan menjadi tidak akurat setelah mesin panas.</p>
  </details>
  <details>
  <summary><h3>C. Rangkaian Utama (Main Circuit), Air Bleed, dan Emulsion Tube</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pengayaan berlebihan pada aliran udara tinggi akibat sifat kompresibilitas udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan dibutuhkannya tabung emulsi (<em>air bleed</em>) untuk menjaga AFR mendekati konstan.</p>
  <h4>Poin bahasan</h4><ul><li>Pada Venturi sederhana, saat aliran udara meningkat, densitas udara turun sementara densitas bensin tetap sehingga campuran cenderung makin kaya.</li><li><em>Air bleed</em> menyuntikkan udara kecil ke dalam tabung emulsi untuk mencampur gelembung udara dengan bensin.</li><li>Emulsi cairan-gas menurunkan densitas efektif campuran dan mempercepat pengkabutan awal.</li><li><em>Power valve</em> membuka jalur pengayaan ekstra saat vakum manifold jatuh (beban penuh).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Emulsion tube</em>, <em>air bleed jet</em>, <em>power valve</em>, kompensasi AFR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit sifat aliran: pada laju udara tinggi, lebih banyak lubang tabung emulsi terbuka untuk udara, sehingga kenaikan debit bensin diredam agar AFR tidak jatuh terlalu kaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tersumbatnya <em>air bleed</em> menyebabkan campuran di putaran tinggi menjadi sangat kaya (asap hitam, busi menghitam) meskipun ukuran <em>main jet</em> tetap benar. Latihan: sebutkan dua fungsi utama <em>emulsion tube</em> di dalam karburator.</p>
  <h4>Batas Cakupan</h4><p>Analisis dua fasa gelembung di dalam tabung emulsi tidak diturunkan secara matematis.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan bagaimana karburator mekanis berusaha meniru kurva AFR ideal dari Buku 14. Sumber: Heywood (2018) Ch. 7; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Hanya memperkecil <em>main jet</em> saat campuran terlalu kaya di rpm tinggi tanpa memeriksa sumbatan <em>air bleed</em>.</p>
  </details>
  <details>
  <summary><h3>D. Pompa Akselerasi dan Sistem Choke (Start Dingin)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan dua kendala klasik karburator: jeda akselerasi cepat dan penguapan buruk saat dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi <em>accelerator pump</em> dan katup <em>choke</em> secara mekanis.</p>
  <h4>Poin bahasan</h4><ul><li>Saat throttle dibuka mendadak, udara langsung mengalir cepat sedangkan bensin yang lebih berat tertinggal (campuran sesaat terlalu kurus).</li><li>Pompa akselerasi (diafragma/plunger) menyemprotkan tambahan bensin sesaat ke Venturi.</li><li>Katup <em>choke</em> di hulu Venturi membatasi udara masuk untuk menciptakan vakum tinggi dan memperkaya campuran saat start dingin.</li><li>Bahaya banjir (<em>flooding</em>) bila <em>choke</em> lupa dibuka setelah mesin panas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Accelerator pump</em>, <em>choke plate</em>, <em>hesitation</em> (tersendat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagnostik gejala: jika mesin tersendat sesaat hanya ketika gas dibuka cepat tetapi normal pada kecepatan tetap, periksa kerja pompa akselerasi dan nosel penyemprotnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme <em>choke</em> otomatis bimetal menutup katup saat dingin lalu membukanya perlahan seiring pemanasan air pendingin atau elemen pemanas listrik. Latihan: jelaskan mengapa saat start dingin dibutuhkan campuran sangat kaya (mis. AFR 2:1 hingga 5:1 di luar silinder) agar uap di silinder bisa menyala.</p>
  <h4>Batas Cakupan</h4><p>Kontrol elektronik start dingin dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup komponen pokok karburator Venturi tetap. Sumber: Heywood (2018) Ch. 7; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan fungsi <em>choke</em> (menurunkan pasokan udara) dengan membuka throttle (menaikkan pasokan udara dan bahan bakar).</p>
  </details>
  <details>
  <summary><h3>E. Karburator Venturi Variabel (CV) dan Keterbatasan Karburator</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan karburator vakum konstan (CV) dan merangkum alasan ditinggalkannya karburator pada mobil modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan karburator CV serta tiga keterbatasan mendasar karburator terhadap standar emisi modern.</p>
  <h4>Poin bahasan</h4><ul><li>Karburator CV memakai piston/diafragma vakum yang mengangkat jarum tirus (<em>tapered needle</em>) sesuai permintaan udara.</li><li>Keunggulan CV: kecepatan udara di Venturi lebih stabil sehingga atomisasi lebih baik pada transisi.</li><li>Keterbatasan utama karburator: variasi AFR antar silinder akibat panjang manifold tak sama.</li><li>Tidak dapat menjalankan kontrol <em>closed-loop</em> <em>&lambda;</em> = 1,00 untuk katalis tiga arah (TWC) atau mengkompensasi ketinggian secara otomatis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>CV (<em>Constant Vacuum</em>), <em>tapered jet needle</em>, rugi tekanan Venturi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva rugi tekanan dan kemampuan koreksi AFR antara karburator mekanis dan injeksi elektronik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karburator masih bertahan pada peralatan kecil (genset portabel, gergaji mesin) karena biaya rendah dan tidak memerlukan aki/ECU, tetapi tidak dipakai pada mobil penumpang Euro 4/5. Latihan: sebutkan tiga alasan utama karburator digantikan sistem injeksi elektronik pada mobil modern.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci penyetelan karburator balap multi-barrel.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan menjadi jembatan menuju arsitektur tangki, pompa, dan filtrasi Bab 4&ndash;5. Sumber: Heywood (2018) Ch. 7; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap karburator selalu lebih bertenaga daripada injeksi karena respons throttle mekanisnya terasa langsung.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Tangki Bahan Bakar, Filtrasi, dan Sistem EVAP</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas subsistem penyimpanan, penyaringan kontaminan, pengendalian uap hidrokarbon, serta keselamatan saluran tangki.</p>
  <details>
  <summary><h3>A. Desain Tangki Bahan Bakar, Baffle, dan Pompa Dalam Tangki</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan komponen internal tangki yang menjaga pasokan tak terputus saat bermanuver.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi <em>baffle</em>, <em>swirl pot</em>, dan sensor pelampung level bahan bakar.</p>
  <h4>Poin bahasan</h4><ul><li>Material tangki modern: baja berlapis tahan korosi atau plastik polietilena densitas tinggi (HDPE) multi-lapis.</li><li><em>Baffle</em> internal mencegah kocokan cairan (<em>sloshing</em>) yang dapat membuat pompa menghisap udara saat menikung atau mengerem.</li><li><em>Swirl pot</em> menjaga sumur cairan penuh di sekitar saringan hisap pompa saat isi tangki rendah.</li><li>Keunggulan pompa listrik terendam: pendinginan kontinu oleh bahan bakar dan penurunan kebisingan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>HDPE, <em>baffle</em>, <em>swirl pot</em>, <em>fuel sender unit</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi desain tangki: pastikan volume mati (<em>unusable fuel</em>) diminimalkan tanpa mengorbankan pendinginan motor pompa listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menjalankan mobil terus-menerus dengan tangki hampir kosong meningkatkan risiko motor pompa listrik terpanaskan dan mempercepat keausan sikat/bantalan. Latihan: mengapa tangki plastik HDPE modern memiliki lapisan penghalang permeasi (<em>barrier layer</em>)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis benturan crash-test tangki bahan bakar secara struktural.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan emisi evaporatif dari Buku 14 Bab 14C. Sumber: Bosch Automotive Handbook (2018) Fuel Supply &amp; EVAP; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pompa bensin terendam di dalam tangki berbahaya karena bensin dapat terbakar di dalam pompa (tidak ada oksigen bebas di bawah LFL/di atas UFL).</p>
  </details>
  <details>
  <summary><h3>B. Sistem Filtrasi Bensin vs Diesel dan Pemisah Air</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tingkat kehalusan penyaringan yang dituntut pompa injeksi bensin dan common-rail diesel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih urutan filtrasi dan menjelaskan batas mikron filter modern.</p>
  <h4>Poin bahasan</h4><ul><li>Filter kasar (<em>strainer</em>) di mulut pompa dalam tangki menahan partikel besar (~40&ndash;100 &mu;m).</li><li>Filter utama bensin (PFI/GDI): umumnya sekitar 10&ndash;20 &mu;m.</li><li>Filter diesel common-rail modern: filtrasi bertingkat hingga 2&ndash;5 &mu;m untuk melindungi celah jarum injektor.</li><li><em>Water separator</em> wajib pada sistem diesel untuk membuang air bebas sebelum masuk pompa tekanan tinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peringkat mikron (&mu;m), <em>water separator</em>, rasio efisiensi filtrasi (&beta;<sub>x</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan perawatan: pantau selisih tekanan lintas filter; ganti elemen filter sesuai jadwal atau lebih cepat jika menggunakan solar B35/B40 dengan potensi endapan lebih tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: partikel keras berukuran 5 &mu;m yang lolos ke injektor common-rail 2.000 bar mampu mengikis dudukan katup bola kecil sehingga memicu kebocoran balik berlebih. Latihan: sebutkan dampak fatal bila air bebas masuk ke pompa common-rail bertekanan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Analisis media filter kertas selulosa vs serat sintetis di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan sifat kontaminasi air biodiesel Buku 14 Bab 5D. Sumber: Bosch Automotive Handbook (2018) Fuel Supply &amp; EVAP; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan filter diesel kasar generasi lama (30 &mu;m) pada mesin common-rail bertekanan 2.000 bar.</p>
  </details>
  <details>
  <summary><h3>C. Saluran Bahan Bakar, Return vs Returnless System</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sistem bersaluran balik ke tangki dengan sistem tanpa saluran balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan penurunan suhu bahan bakar dan emisi evaporatif pada sistem <em>returnless</em>.</p>
  <h4>Poin bahasan</h4><ul><li>Sistem dengan <em>return line</em>: regulator di ujung rail mengembalikan kelebihan bahan bakar panas ke tangki.</li><li>Kekurangan <em>return line</em>: memanaskan bahan bakar di tangki sehingga meningkatkan penguapan uap HC.</li><li>Sistem <em>returnless</em>: regulator diletakkan di dalam tangki (atau kecepatan pompa diatur PWM sesuai permintaan sensor tekanan rail).</li><li>Manfaat <em>returnless</em>: beban EVAP lebih ringan dan konsumsi listrik pompa lebih hemat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Return system</em>, <em>returnless system</em>, PWM (<em>Pulse Width Modulation</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua arsitektur dari sisi jumlah pipa ke kolong kendaraan, kenaikan suhu tangki, dan kompleksitas kontrol elektronik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem <em>returnless</em> mekanis, tekanan rail bersifat tetap relatif terhadap atmosfer sehingga ECU harus mengoreksi waktu buka injektor memakai pembacaan sensor MAP manifold. Latihan: mengapa sistem <em>returnless</em> menurunkan emisi evaporatif tangki?</p>
  <h4>Batas Cakupan</h4><p>Koreksi durasi pulsa injektor rinci dibahas di Bab 7 dan Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem pompa Bab 5 dengan rail injeksi Bab 7. Sumber: Bosch Automotive Handbook (2018) Fuel Supply &amp; EVAP; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tekanan rail pada sistem <em>returnless</em> lalu bingung karena tidak ada selang vakum manifold menuju regulator.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol Emisi Evaporatif (EVAP) dan Carbon Canister</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme penangkapan uap hidrokarbon dari tangki dan pembakarannya kembali di mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri jalur aliran uap tangki menuju <em>carbon canister</em> dan katup <em>purge solenoid</em>.</p>
  <h4>Poin bahasan</h4><ul><li>Uap bensin dari ruang atas tangki dialirkan melalui katup pengaman terguling (<em>rollover valve</em>) ke tabung karbon aktif.</li><li>Karbon aktif mengadsorpsi molekul hidrokarbon dan membiarkan udara bersih keluar.</li><li>Saat mesin bekerja pada suhu normal, ECU membuka <em>purge solenoid valve</em> agar vakum manifold menarik uap untuk dibakar.</li><li>Umpan balik sensor lambda mengompensasi uap bahan bakar ekstra selama proses <em>purge</em>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>EVAP, <em>carbon canister</em>, <em>purge solenoid</em>, <em>rollover valve</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagnostik dasar: jika katup <em>purge</em> macet terbuka, campuran idle akan menjadi terlalu kaya dan mesin sulit distarter setelah mengisi bensin penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengisi bensin melebihi bunyi klik otomatis nozzle (<em>topping off</em>) dapat memasukkan cairan bensin ke tabung karbon aktif sehingga merusak kemampuan adsorpsinya. Latihan: jelaskan kapan ECU tidak mengizinkan <em>purge</em> aktif.</p>
  <h4>Batas Cakupan</h4><p>Prosedur uji kebocoran tekanan rendah OBD-II (EVAP monitor) hanya disinggung sebagai gambaran.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep regulasi emisi evaporatif dari Buku 14 Bab 14C. Sumber: Bosch Automotive Handbook (2018) Fuel Supply &amp; EVAP; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mencabut selang EVAP dan membuang uap ke atmosfer tidak memengaruhi kinerja sensor atau lingkungan.</p>
  </details>
  <details>
  <summary><h3>E. Pemutus Bahan Bakar Darurat dan Keselamatan Saluran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fitur keselamatan pasif dan aktif untuk mencegah kebakaran akibat kebocoran saat tabrakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan tiga mekanisme pengamanan otomatis aliran bahan bakar saat terjadi kecelakaan.</p>
  <h4>Poin bahasan</h4><ul><li>Sakelar inersia (<em>inertia cut-off switch</em>) memutus arus pompa listrik saat benturan keras.</li><li>Logika ECU modern mematikan pompa otomatis jika sinyal putaran mesin (CKP) hilang meski kunci kontak masih ON.</li><li>Katup anti-tumpah (<em>rollover valve</em>) menutup saluran ventilasi saat kendaraan terbalik.</li><li>Penempatan pipa bahan bakar jauh dari knalpot panas dan jalur deformasi benturan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Inertia switch</em>, sinyal CKP, <em>quick-connect coupling</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa keselamatan: setiap melakukan servis sistem bertekanan, lepaskan tekanan rail terlebih dahulu sebelum melepas sambungan <em>quick-connect</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika kendaraan terlibat tabrakan dan mesin mati, pompa listrik tidak boleh terus memompa bensin keluar dari pipa yang mungkin pecah. Latihan: sebutkan dua bahaya serius bila tekanan rail GDI 200 bar tidak diturunkan sebelum pembongkaran.</p>
  <h4>Batas Cakupan</h4><p>Standar regulasi uji tabrak FMVSS 301 tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan mengantar ke pompa bahan bakar tekanan rendah dan tinggi di Bab 5. Sumber: Bosch Automotive Handbook (2018) Fuel Supply &amp; EVAP; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pompa bensin listrik langsung ke tegangan aki permanen (bypass relai ECU) pada kendaraan harian.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Pompa Bahan Bakar dan Regulator Tekanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknologi pemompaan perpindahan positif, pompa elektrik dalam tangki, pompa tekanan tinggi GDI/CRS, dan pengaturan tekanan.</p>
  <details>
  <summary><h3>A. Pompa Mekanis Diafragma vs Pompa Elektrik Dalam Tangki</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pompa pengumpan klasik berpenggerak poros nok dengan pompa elektrik modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip kerja pompa rol, gerotor, dan turbin listrik pada sistem PFI.</p>
  <h4>Poin bahasan</h4><ul><li>Pompa diafragma mekanis: tekanan rendah (~0,2&ndash;0,4 bar), cukup untuk mengisi ruang pelampung karburator.</li><li>Pompa elektrik perpindahan positif (rol/gerotor) atau turbin regeneratif: tekanan 3&ndash;6 bar untuk PFI dan pengumpan GDI.</li><li>Katup periksa (<em>check valve</em>) menahan tekanan sisa (<em>residual pressure</em>) agar start ulang panas bebas <em>vapor lock</em>.</li><li>Katup pelepas tekanan (<em>pressure relief valve</em>) melindungi pompa jika saluran tersumbat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pompa turbin/gerotor, <em>check valve</em>, <em>relief valve</em>, laju alir bebas (L/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kapasitas pompa: pastikan pompa masih mampu memasok debit puncak mesin ditambah margin ~20&ndash;30% pada tegangan sistem minimum (mis. 12 V saat beban listrik tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa turbin regeneratif menghasilkan aliran halus tanpa denyut tekanan besar dibandingkan pompa rol sehingga lebih senyap di dalam tangki. Latihan: mengapa tekanan sisa rail harus tetap terjaga beberapa menit setelah mesin dimatikan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penggulungan motor listrik DC tanpa sikat (BLDC) secara detail kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Dasar pengumpan tekanan rendah bagi sistem GDI (Bab 8) dan CRS (Bab 9). Sumber: Bosch Mobility (2025) CRS3-20/25; Delphi Technologies GDi 350 bar.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tegangan suplai pompa tanpa beban sehingga tidak menyadari adanya penurunan tegangan akibat soket terbakar.</p>
  </details>
  <details>
  <summary><h3>B. Regulator Tekanan Bahan Bakar Berbasis Vakum Manifold</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana regulator menjaga beda tekanan lintas injektor PFI tetap konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tekanan rail absolut saat katup throttle tertutup versus terbuka penuh.</p>
  <h4>Poin bahasan</h4><ul><li>Debit injektor PFI bergantung pada &Delta;<em>p</em> = <em>p</em><sub>rail</sub> &minus; <em>p</em><sub>manifold</sub>.</li><li>Saat idle, vakum manifold tinggi (~&minus;0,6 bar gauge), sehingga regulator menurunkan <em>p</em><sub>rail</sub> agar &Delta;<em>p</em> tetap konstan (mis. 3,0 bar).</li><li>Saat beban penuh (WOT), <em>p</em><sub>manifold</sub> mendekati 0 bar gauge sehingga <em>p</em><sub>rail</sub> naik ke ~3,0 bar gauge.</li><li>Pada mesin turbo, <em>boost</em> positif menaikkan <em>p</em><sub>rail</sub> sebanding tekanan dorong agar &Delta;<em>p</em> tetap konstan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&Delta;<em>p</em> = <em>p</em><sub>rail</sub> &minus; <em>p</em><sub>man</sub>, regulator diafragma pegas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tekanan rail target: <em>p</em><sub>rail,gauge</sub> = &Delta;<em>p</em><sub>set</sub> + <em>p</em><sub>man,gauge</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan regulator ber-setelan 3,0 bar, saat idle (<em>p</em><sub>man</sub> = &minus;0,6 bar gauge) tekanan rail yang terbaca adalah 2,4 bar gauge; saat <em>boost</em> turbo +0,8 bar gauge, tekanan rail naik ke 3,8 bar gauge. Latihan: mengapa bila selang vakum regulator terlepas, campuran idle menjadi terlalu kaya?</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada sistem dengan selang referensi manifold; pada sistem <em>returnless</em> koreksi dilakukan di perangkat lunak ECU.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kestabilan kurva debit injektor di Bab 7. Sumber: Bosch Mobility (2025) CRS3-20/25; Delphi Technologies GDi 350 bar.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tekanan rail turun saat idle sebagai tanda pompa bahan bakar lemah pada sistem ber-selang vakum.</p>
  </details>
  <details>
  <summary><h3>C. Pompa Tekanan Tinggi (HPFP) untuk GDI (200&ndash;350 bar)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme pompa plunger cam-driven dan katup pengatur aliran masuk (IMV/spill valve).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara HPFP mengendalikan tekanan rail GDI secara aktif dari puluhan hingga 350 bar.</p>
  <h4>Poin bahasan</h4><ul><li>Digerakkan oleh lobus nok khusus (tri-lobe atau quad-lobe) pada poros nok mesin.</li><li>Diumpani pompa listrik tangki bertekanan rendah (~4&ndash;6 bar) untuk mencegah kavitasi.</li><li>Katup solenoid pengatur (<em>spill/metering valve</em>) mengatur volume bahan bakar yang benar-benar dikompresi ke rail.</li><li>Tekanan rail modern naik dari ~150&ndash;200 bar menuju 350 bar untuk memperkecil droplet dan emisi partikulat (PN).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>HPFP (<em>High-Pressure Fuel Pump</em>), <em>spill valve</em>, lobus nok pompa, 200&ndash;350 bar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pahami prinsip kontrol: alih-alih membuang kelebihan bahan bakar bertekanan tinggi lewat katup pelepas, katup masuk menutup di waktu tepat sehingga hanya massa yang diperlukan saja yang dikompresi (menghemat daya).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem GDI 350 bar Delphi/Bosch mampu memutus ukuran droplet secara signifikan dibandingkan generasi 200 bar, membantu kepatuhan batas emisi partikulat modern. Latihan: sebutkan dampak fatal jika bensin bocor ke dalam ruang oli lewat seal poros HPFP.</p>
  <h4>Batas Cakupan</h4><p>Desain tribologi cam follower/roller tappet dibahas pada bidang Tribologi.</p>
  <h4>Keterkaitan</h4><p>Menjadi subsistem utama bagi Bab 8 (GDI). Sumber: Bosch Mobility (2025) CRS3-20/25; Delphi Technologies GDi 350 bar.</p>
  <h4>Kesalahan umum</h4><p>Melepas pipa tekanan tinggi GDI sesaat setelah mesin mati tanpa memantau pembacaan sensor tekanan rail ke nilai aman.</p>
  </details>
  <details>
  <summary><h3>D. Pompa Tekanan Tinggi Diesel Common-Rail (1.600&ndash;2.500 bar)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pompa radial-piston dan unit pengaturan tekanan SCV/PCV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan fungsi katup kontrol isap (SCV) dan katup kontrol tekanan rail (PCV).</p>
  <h4>Poin bahasan</h4><ul><li>Pompa multi-plunger radial atau V-type menghasilkan tekanan hingga 1.600&ndash;2.500 bar.</li><li>SCV/IMV (<em>Suction Control Valve</em>) di sisi tekanan rendah membatasi aliran masuk ke elemen plunger sesuai permintaan ECU.</li><li>PCV/DRV (<em>Pressure Control Valve</em>) di ujung rail melepas kelebihan tekanan dengan presisi tinggi.</li><li>Sistem pompa ganda (SCV + PCV) menyeimbangkan efisiensi daya dan respons cepat terhadap perubahan beban.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>SCV/IMV, PCV/DRV, <em>rail pressure sensor</em> (RPS), 1.600&ndash;2.500 bar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit kebocoran balik: bila mesin susah distarter karena tekanan rail gagal melampaui ambang minimum (~200&ndash;300 bar), periksa laju balik injektor dan kerja PCV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem Bosch CRS3-25 (2.500 bar), sensor tekanan rail memantau tekanan aktual setiap milidetik untuk mengoreksi arus PWM pada SCV/PCV. Latihan: mengapa SCV lebih hemat energi daripada membiarkan pompa bekerja penuh lalu membuang tekanan lewat PCV?</p>
  <h4>Batas Cakupan</h4><p>Detail kode kerusakan spesifik pabrikan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi subsistem utama bagi Bab 9 (Diesel Common-Rail). Sumber: Bosch Mobility (2025) CRS3-20/25; Delphi Technologies GDi 350 bar.</p>
  <h4>Kesalahan umum</h4><p>Mengganti injektor baru tanpa memeriksa serpihan logam pompa tekanan tinggi yang dapat langsung merusak injektor baru.</p>
  </details>
  <details>
  <summary><h3>E. Pulsasi Tekanan Rail dan Peredam (Fuel Damper)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sumber osilasi tekanan di dalam rail injeksi dan pengaruhnya pada keseragaman aliran antar silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi peredam pulsasi dan volume minimum rail bersama.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap kali injektor membuka atau plunger pompa menekan, muncul gelombang tekanan di dalam rail.</li><li>Pulsasi besar menyebabkan satu silinder mendapat lebih banyak bahan bakar dari silinder lain pada durasi pulsa sama.</li><li>Volume rail yang memadai berfungsi sebagai akumulator hidrolik peredam.</li><li><em>Fuel pulsation damper</em> (diafragma pegas) dipasang pada sistem PFI/GDI sensitif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Fuel rail</em>, <em>pulsation damper</em>, gelombang tekanan (<em>water hammer</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria desain: rasio volume rail terhadap volume injeksi tunggal harus cukup besar agar penurunan tekanan selama satu kejadian injeksi tetap kecil (mis. &lt; 1&ndash;2%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasangan <em>fuel rail</em> bervolume terlalu kecil atau selang kaku yang sempit menimbulkan suara ketukan hidrolik di ruang mesin dan pembacaan <em>fuel trim</em> tidak merata. Latihan: jelaskan mengapa injeksi sekuensial mengurangi pulsasi dibandingkan injeksi serentak.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan gelombang transmisi pipa metode karakteristik (MOC) berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan mengantar ke sensor penentu beban udara di Bab 6. Sumber: Bosch Mobility (2025) CRS3-20/25; Delphi Technologies GDi 350 bar.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi peredam pulsasi saat mendiagnosis variasi AFR ringan pada satu silinder tertentu.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Sensor Penentu Massa Udara, Beban, dan Umpan Balik Lambda</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas instrumen yang menyediakan data masukan utama bagi ECU untuk menghitung durasi injeksi yang tepat.</p>
  <details>
  <summary><h3>A. Sensor Aliran Udara Massa (MAF Hot-Wire / Hot-Film)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur langsung laju aliran massa udara masuk untuk mengendalikan AFR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip jembatan Wheatstone termal dan kelebihan pengukuran massa langsung.</p>
  <h4>Poin bahasan</h4><ul><li>Elemen kawat/film panas dijaga pada selisih suhu tetap terhadap suhu udara masuk.</li><li>Semakin besar aliran massa udara, semakin besar arus listrik yang dibutuhkan untuk mempertahankan suhu elemen.</li><li>MAF otomatis memperhitungkan perubahan densitas akibat suhu dan ketinggian.</li><li>Kelemahan: peka terhadap kotoran debu/uap oli dan kebocoran udara di hilir sensor (<em>unmetered air</em>).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>MAF (<em>Mass Air Flow</em>), g/s, <em>unmetered air leak</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagnostik dasar: jika terjadi kebocoran selang intake setelah sensor MAF, udara tambahan tak terukur membuat campuran kurus dan menaikkan <em>fuel trim</em> positif saat idle.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: oli berlebih dari filter udara <em>aftermarket</em> dapat melapisi film panas MAF sehingga pembacaan aliran udara lebih rendah dari aktual dan mesin kehilangan tenaga. Latihan: mengapa kebocoran di hilir MAF lebih terasa saat idle dibanding beban penuh?</p>
  <h4>Batas Cakupan</h4><p>Rangkaian elektronik pengondisi sinyal digital frekuensi/tegangan tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode perhitungan beban utama pada sistem L-Jetronic/Motronic modern. Sumber: Bosch Automotive Handbook (2018) Sensors; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan elemen film panas MAF dengan semprotan pelarut agresif yang merusak lapisan sensor.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Tekanan Absolut Manifold (MAP) dan Metode Speed-Density</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan estimasi massa udara masuk secara tak langsung dari tekanan manifold, suhu udara, dan putaran mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan <em>speed-density</em> untuk menghitung laju aliran massa udara silinder.</p>
  <h4>Poin bahasan</h4><ul><li>Mengukur tekanan absolut <em>p</em><sub>man</sub> (kPa) di dalam plenum intake menggunakan piezoresistif silikon.</li><li>Dipadukan dengan sensor suhu udara masuk (IAT) dan putaran mesin (RPM) untuk menghitung densitas udara.</li><li>Memerlukan tabel efisiensi volumetrik (<em>&eta;</em><sub>v</sub>) yang dipetakan terhadap RPM dan MAP di memori ECU.</li><li>Tahan terhadap kotoran dan tidak menghambat aliran udara masuk seperti venturi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>MAP, IAT, <em>speed-density</em>: <em>m&#775;</em><sub>a</sub> = [<em>&eta;</em><sub>v</sub> &middot; <em>p</em><sub>man</sub> &middot; <em>V</em><sub>d</sub> &middot; <em>N</em>] / [<em>n</em><sub>R</sub> &middot; <em>R</em><sub>a</sub> &middot; <em>T</em><sub>man</sub>].</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan <em>p</em><sub>man</sub> (Pa), <em>T</em><sub>man</sub> (K), <em>V</em><sub>d</sub> (m<sup>3</sup>), <em>N</em> (rev/s), dan <em>R</em><sub>a</sub> = 287 J/(kg&middot;K) untuk memperoleh kg/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 4-langkah 2,0 L pada 3.000 rpm (50 rev/s) dengan <em>p</em><sub>man</sub> = 50 kPa, <em>T</em> = 310 K, dan <em>&eta;</em><sub>v</sub> = 0,80 menghasilkan <em>m&#775;</em><sub>a</sub> = (0,80&times;50.000&times;0,002&times;50) / (2&times;287&times;310) = 0,0225 kg/s. Latihan: berapa <em>m&#775;</em><sub>a</sub> saat katup throttle dibuka penuh (<em>p</em><sub>man</sub> = 100 kPa)?</p>
  <h4>Batas Cakupan</h4><p>Modifikasi poros nok atau knalpot mengubah <em>&eta;</em><sub>v</sub> sehingga peta <em>speed-density</em> wajib dikalibrasi ulang.</p>
  <h4>Keterkaitan</h4><p>Membandingkan strategi pengukuran MAF (6A) dengan estimasi MAP (6B). Sumber: Bosch Automotive Handbook (2018) Sensors; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap metode <em>speed-density</em> otomatis mengoreksi modifikasi turbo/noken as tanpa pemetaan ulang tabel <em>&eta;</em><sub>v</sub>.</p>
  </details>
  <details>
  <summary><h3>C. Sensor Posisi Throttle (TPS), Putaran (CKP), dan Fase (CMP)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan sensor sinkronisasi waktu dan deteksi transien pedal gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan fungsi CKP dan CMP pada penyemprotan bahan bakar sekuensial.</p>
  <h4>Poin bahasan</h4><ul><li>TPS (atau APP pada <em>drive-by-wire</em>): mendeteksi bukaan katup dan laju perubahan bukaan (dTPS/dt) untuk pengayaan akselerasi.</li><li>CKP (<em>Crankshaft Position</em>): membaca putaran mesin dan titik mati atas (TDC) melalui roda gigi bergigi hilang (mis. 60&minus;2).</li><li>CMP (<em>Camshaft Position</em>): membedakan langkah kompresi dan langkah buang agar injeksi sekuensial tepat waktu.</li><li>Hilangnya sinyal CKP umumnya langsung menghentikan pengapian dan penyemprotan bahan bakar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>TPS/APP, CKP, CMP, roda gigi 60&minus;2, <em>sequential injection</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi urutan: tanpa sinyal CMP, beberapa ECU mundur ke mode darurat (<em>batch/semi-sequential</em>) dengan konsumsi bahan bakar sedikit lebih boros.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem <em>drive-by-wire</em>, dua jalur sinyal potensiometer/Hall redundan dipakai pada pedal gas untuk keselamatan; perbedaan kedua sinyal memicu mode <em>limp home</em>. Latihan: mengapa sinyal CKP saja tidak cukup untuk menentukan langkah kompresi silinder 1?</p>
  <h4>Batas Cakupan</h4><p>Pemrosesan sinyal gelombang Hall vs induktif VR dirujuk ke buku elektronika otomotif.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada logika penjadwalan sudut injeksi Bab 7 dan Bab 10. Sumber: Bosch Automotive Handbook (2018) Sensors; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira sensor TPS saja dapat menggantikan MAP atau MAF untuk mengukur massa udara pada seluruh kondisi ketinggian.</p>
  </details>
  <details>
  <summary><h3>D. Sensor Suhu Pendingin (ECT) dan Udara Masuk (IAT)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran termistor NTC dalam kompensasi pengayaan start dingin dan koreksi densitas udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan dampak pembacaan ECT yang meleset terhadap konsumsi bahan bakar.</p>
  <h4>Poin bahasan</h4><ul><li>ECT (<em>Engine Coolant Temperature</em>) memakai termistor NTC (resistansi turun saat suhu naik).</li><li>Saat dingin, ECT memicu pengayaan bahan bakar, kenaikan idle, dan penundaan masuk ke <em>closed-loop</em>.</li><li>IAT (<em>Intake Air Temperature</em>) mengoreksi densitas udara pada metode <em>speed-density</em>.</li><li>Sensor ECT yang terbaca dingin terus-menerus membuat mesin boros bahan bakar dan melumuri katalis dengan HC.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>NTC (<em>Negative Temperature Coefficient</em>), ECT, IAT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: bandingkan pembacaan suhu ECT dan IAT saat mesin benar-benar dingin di pagi hari; keduanya harus bernilai mendekati suhu ruang (&plusmn;3&deg;C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika soket ECT putus sehingga terbaca &minus;40&deg;C pada suhu ruang 30&deg;C, ECU akan menyuntikkan bahan bakar jauh lebih banyak dari kebutuhan sehingga busi basah dan asap hitam. Latihan: sebutkan dua fungsi utama sensor ECT bagi sistem suplai bahan bakar.</p>
  <h4>Batas Cakupan</h4><p>Karakteristik kurva Steinhart-Hart penuh tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke strategi start dingin di Bab 10. Sumber: Bosch Automotive Handbook (2018) Sensors; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembacaan data langsung ECT saat mendiagnosis konsumsi bahan bakar yang tiba-tiba sangat boros.</p>
  </details>
  <details>
  <summary><h3>E. Sensor Oksigen Narrowband (O<sub>2</sub>) vs Wideband (UEGO)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sensor switching biner sekitar <em>&lambda;</em> = 1 dengan sensor linear pita lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kurva tegangan narrowband dan sinyal arus pompa UEGO pada rentang <em>&lambda;</em>.</p>
  <h4>Poin bahasan</h4><ul><li><em>Narrowband</em> (zirkonia/titania): tegangan melonjak tajam antara ~0,1 V (kurus) dan ~0,9 V (kaya) tepat di sekitar <em>&lambda;</em> = 1,0.</li><li>Hanya akurat untuk memantau titik stoikiometris <em>&lambda;</em> = 1,0; tidak dapat mengukur nilai eksak <em>&lambda;</em> = 0,85 atau 1,35.</li><li><em>Wideband</em> (UEGO/LAF): menggunakan sel pompa oksigen untuk membaca <em>&lambda;</em> kontinu (mis. 0,65 hingga kurus udara bebas).</li><li>Pemanas internal (<em>heater element</em>) mempercepat waktu aktif sensor (<em>light-off</em>) saat start dingin.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Narrowband</em> (O<sub>2</sub>), <em>wideband</em> (UEGO/LAF), <em>closed-loop lambda</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seleksi sensor: gunakan sensor <em>narrowband</em> untuk pemantauan biaya rendah mesin TWC stoikiometris; gunakan UEGO untuk kontrol presisi beban penuh, mesin diesel, dan pemetaan dinamometer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor oksigen kedua di hilir katalis memantau efisiensi penyimpanan oksigen TWC dan mengoreksi pergeseran halus sensor utama. Latihan: mengapa sensor <em>narrowband</em> tidak cocok untuk menyetel AFR daya puncak (<em>&lambda;</em> = 0,88)?</p>
  <h4>Batas Cakupan</h4><p>Elektrokimia ion oksigen keramik ZrO<sub>2</sub> tingkat dalam tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar umpan balik <em>fuel trim</em> (STFT/LTFT) di Bab 10. Sumber: Bosch Automotive Handbook (2018) Sensors; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai tegangan sensor <em>narrowband</em> 0,85 V untuk menyimpulkan angka eksak AFR = 12,5.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Injeksi Bensin Port (PFI / MPI): Prinsip dan Perhitungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sistem injeksi saluran masuk elektronik, pemilihan ukuran injektor, waktu buka (dead time), dan duty cycle.</p>
  <details>
  <summary><h3>A. Arsitektur PFI: Batch, Semi-Sequential, dan Sequential</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga mode penjadwalan semprotan injektor pada mesin multi-silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan keunggulan injeksi sekuensial terhadap emisi HC dan respons transien.</p>
  <h4>Poin bahasan</h4><ul><li><em>Batch injection</em>: seluruh injektor menyemprot bersamaan (1&ndash;2 kali per siklus).</li><li><em>Semi-sequential</em>: injektor dibagi berpasangan (mis. silinder 1-4 dan 2-3 pada 4-silinder).</li><li><em>Sequential injection</em>: tiap silinder disemprot mandiri pada sudut engkol tertentu (biasanya menghadap katup masuk tertutup atau baru mulai membuka).</li><li>Kelebihan sekuensial: keseragaman AFR antar silinder dan waktu penguapan seragam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Batch</em>, <em>semi-sequential</em>, <em>sequential multi-port injection</em> (SFI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kebutuhan sensor: injeksi sekuensial penuh wajib menerima sinyal sinkronisasi CKP dan CMP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin 4-silinder sekuensial, menyemprotkan bensin ke belakang katup masuk yang panas sebelum katup terbuka memberi waktu ekstra untuk penguapan tanpa membekukan uap pada dinding intake. Latihan: sebutkan dampak yang muncul bila sensor CMP gagal pada mesin sekuensial.</p>
  <h4>Batas Cakupan</h4><p>Strategi penjadwalan injeksi langsung GDI dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti fungsi sensor CKP/CMP dari Bab 6C. Sumber: Bosch Automotive Handbook (2018) PFI; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap injeksi <em>batch</em> memiliki emisi HC sama rendah dengan injeksi sekuensial penuh.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Injektor Solenoid, Dead Time, dan Kurva Linier</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan anatomi injektor elektromagnetik dan keterlambatan mekanis pembukaan/penutupan jarum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan massa bahan bakar terinjeksi sebagai fungsi durasi pulsa dikurangi <em>dead time</em>.</p>
  <h4>Poin bahasan</h4><ul><li>Komponen utama: kumparan solenoid, pegas pengembali, inti besi/pintle atau bola, dan pelat orifis multi-lubang.</li><li><em>Injector dead time</em> (<em>latency</em>): jeda waktu pembukaan dan penutupan mekanis yang bergantung tegangan aki.</li><li>Pada tegangan aki rendah (mis. 10 V saat starter), <em>dead time</em> memanjang signifikan.</li><li>Rentang linear injektor terletak di atas ambang minimum (umumnya &gt; 1,5&ndash;2,0 ms).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>PW</em> (<em>pulse width</em>, ms), <em>t</em><sub>dead</sub> (<em>latency</em>, ms), <em>m</em><sub>inj</sub> = <em>m&#775;</em><sub>stat</sub> &middot; (<em>PW</em> &minus; <em>t</em><sub>dead</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu buka efektif: <em>PW</em><sub>eff</sub> = <em>PW</em><sub>total</sub> &minus; <em>t</em><sub>dead</sub>(<em>V</em><sub>batt</sub>). Pada idle, porsi <em>t</em><sub>dead</sub> bisa mencapai 30&ndash;50% dari total <em>PW</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: injektor memiliki debit statis 3,0 g/s dan <em>t</em><sub>dead</sub> = 0,8 ms pada 14 V. Untuk menyuntikkan 0,012 g (12 mg), dibutuhkan <em>PW</em><sub>eff</sub> = 12/3 = 4,0 ms sehingga <em>PW</em><sub>total</sub> = 4,8 ms. Latihan: bila tegangan aki turun sehingga <em>t</em><sub>dead</sub> naik menjadi 1,3 ms tanpa koreksi, berapa persen kekurangan bahan bakar yang terjadi?</p>
  <h4>Batas Cakupan</h4><p>Koreksi arus <em>peak-and-hold</em> (low-Z) versus <em>saturated</em> (high-Z) disinggung ringkas di 7E.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan <em>duty cycle</em> pada 7C. Sumber: Bosch Automotive Handbook (2018) PFI; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka <em>t</em><sub>dead</sub> konstan tanpa memetakan ketergantungannya terhadap tegangan aki.</p>
  </details>
  <details>
  <summary><h3>C. Duty Cycle Injektor dan Pemilihan Ukuran (Injector Sizing)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapasitas injektor agar tidak jenuh pada daya puncak namun tetap stabil pada putaran idle.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung <em>duty cycle</em> (DC) dan kapasitas injektor (cm<sup>3</sup>/min) untuk target daya dan BSFC tertentu.</p>
  <h4>Poin bahasan</h4><ul><li><em>Cycle time</em> mesin 4-langkah adalah dua putaran engkol: <em>t</em><sub>cycle</sub> (ms) = 120.000 / <em>N</em><sub>rpm</sub>.</li><li><em>Duty cycle</em>: <em>DC</em> = (<em>PW</em> / <em>t</em><sub>cycle</sub>) &times; 100%.</li><li>Batas desain aman: <em>DC</em> &le; 80&ndash;85% pada daya puncak agar injektor sempat menutup penuh.</li><li>Injektor terlalu besar sulit dikontrol akurat pada putaran idle (<em>PW</em> masuk area non-linear).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>t</em><sub>cycle</sub> = 120.000 / <em>N</em><sub>rpm</sub> (ms), <em>DC</em> = (<em>PW</em> / <em>t</em><sub>cycle</sub>) &times; 100%, <em>Q</em><sub>req</sub> (cm<sup>3</sup>/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah <em>sizing</em>: (1) hitung kebutuhan massa per silinder pada daya puncak: <em>m&#775;</em><sub>inj</sub> = (<em>P</em><sub>b</sub> &middot; <em>BSFC</em>) / (60 &middot; <em>n</em><sub>sil</sub>); (2) konversi ke cm<sup>3</sup>/min via densitas; (3) bagi dengan batas <em>DC</em><sub>max</sub> (mis. 0,80).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 4-silinder 4-langkah pada 6.000 rpm memiliki <em>t</em><sub>cycle</sub> = 20,0 ms. Bila <em>PW</em> = 14,5 ms, maka <em>DC</em> = 72,5%. Untuk <em>P</em><sub>b</sub> = 120 kW dan <em>BSFC</em> = 260 g/kWh (<em>&rho;</em> = 0,74 g/cm<sup>3</sup>), kebutuhan adalah 175,7 cm<sup>3</sup>/min per silinder; pada <em>DC</em> 80% pilih injektor minimal 219,6 cm<sup>3</sup>/min. Latihan: hitung ulang kapasitas minimum jika bahan bakar diganti E85 (kenaikan alir ~40%).</p>
  <h4>Batas Cakupan</h4><p>Angka <em>BSFC</em> beban penuh harus diambil dari data uji atau estimasi realistis (umumnya lebih tinggi ~10&ndash;15% dari titik hemat terbaik).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data Buku 14 (BSFC, densitas) langsung ke spesifikasi perangkat keras injektor. Sumber: Bosch Automotive Handbook (2018) PFI; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Memilih injektor dengan <em>DC</em> 100% (terbuka terus-menerus) pada daya puncak sehingga tak ada margin kontrol.</p>
  </details>
  <details>
  <summary><h3>D. Dinamika Wall Wetting (Model X-&tau;) pada PFI</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterlambatan respons transien akibat genangan film bahan bakar di dinding saluran masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan konsep fraksi penguapan langsung (<em>X</em>) dan konstanta waktu penguapan film (<em>&tau;</em>).</p>
  <h4>Poin bahasan</h4><ul><li>Tidak semua bahan bakar dari injektor PFI langsung masuk ke silinder; sebagian menempel menjadi <em>fuel puddle</em>.</li><li>Model klasik Aquino (<em>X-&tau;</em>): fraksi (1&minus;<em>X</em>) langsung terhisap, fraksi <em>X</em> masuk ke film dinding yang menguap dengan konstanta waktu <em>&tau;</em>.</li><li>Saat akselerasi mendadak, ECU menambahkan bahan bakar ekstra untuk mengisi film dinding (<em>AE</em>).</li><li>Saat deselerasi mendadak, kelebihan film menguap sehingga ECU harus memangkas bahan bakar sesaat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Model <em>X-&tau;</em>, <em>fuel puddle</em>, <em>AE</em> (<em>Acceleration Enrichment</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis tren suhu: saat mesin masih dingin, <em>X</em> dan <em>&tau;</em> membesar tajam sehingga kebutuhan pengayaan transien jauh lebih besar daripada saat panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: injektor yang terlalu tua dengan pola semprotan menempel pada dinding port (buruk atomisasi) menaikkan <em>X</em> sehingga respons gas terasa tertahan dan emisi HC melonjak. Latihan: mengapa masalah <em>wall wetting</em> hampir hilang sepenuhnya pada mesin injeksi langsung (GDI)?</p>
  <h4>Batas Cakupan</h4><p>Persamaan diferensial orde satu waktu diskrit model <em>X-&tau;</em> tidak diimplementasikan ke kode ECU penuh di sini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori penguapan Buku 14 Bab 13B ke strategi kompensasi transien Bab 10. Sumber: Bosch Automotive Handbook (2018) PFI; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Menghapus fitur pengayaan akselerasi saat menala mesin PFI sehingga campuran tersendat kurus tiap kali gas dibuka cepat.</p>
  </details>
  <details>
  <summary><h3>E. Penggerak Injektor High-Z (Saturated) vs Low-Z (Peak-and-Hold)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan impedansi kumparan injektor dan metode penggerak elektronik pada ECU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis penggerak listrik yang aman agar kumparan injektor atau transistor ECU tidak terbakar.</p>
  <h4>Poin bahasan</h4><ul><li>Injektor <em>High-Z</em> (12&ndash;16 &Omega;): memakai penggerak <em>saturated</em> sederhana (arus kontinu ~0,8&ndash;1,1 A).</li><li>Injektor <em>Low-Z</em> (2&ndash;4 &Omega;): memakai penggerak <em>peak-and-hold</em> (arus puncak tinggi untuk buka cepat, lalu diturunkan untuk menahan).</li><li>Keunggulan <em>Low-Z</em>: respons bukaan sangat cepat untuk injektor berdebit besar.</li><li>Risiko: memasang injektor <em>Low-Z</em> langsung ke sirkuit <em>High-Z</em> tanpa resistor ballast membakar driver ECU.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>High-Z (<em>saturated</em>), Low-Z (<em>peak-and-hold</em>), <em>flyback voltage</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur hambatan DC kedua pin injektor dengan multimeter sebelum menyambungkan ke ECU agar kecocokan impedansi terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat menguji injektor <em>High-Z</em> 14 &Omega; pada 14 V, arus tunaknya tepat 1,0 A (hukum Ohm), sedangkan injektor <em>Low-Z</em> 2,5 &Omega; akan menarik 5,6 A bila tidak dibatasi. Latihan: mengapa tegangan balik induktif (<em>flyback</em>) wajib diamankan pada rangkaian penggerak solenoid?</p>
  <h4>Batas Cakupan</h4><p>Detail skematik PCB driver MOSFET tidak dibahas di luar prinsip dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum melangkah ke injeksi langsung GDI di Bab 8. Sumber: Bosch Automotive Handbook (2018) PFI; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satu injektor <em>Low-Z</em> di antara tiga injektor <em>High-Z</em> tanpa memperhatikan perbedaan arus dan <em>dead time</em>.</p>
  </details>
  <details>
  <summary><h3>F. Pengujian Flow-Bench dan Pencocokan Set Injektor Port</h3></summary>
  <p><strong>Catatan:</strong> Memahami prosedur pengujian statis, pola semprotan, dan pencocokan debit antar-injektor PFI sebelum pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi keseragaman debit dan pola semprotan injektor port serta menilai apakah satu set injektor layak dipasang.</p>
  <h4>Poin bahasan</h4><ul><li>Pengujian statis (<em>static flow test</em>) pada tekanan diferensial referensi 3,0 bar untuk membandingkan debit antar-silinder.</li><li>Pengujian dinamis pada durasi pulsa pendek (2&ndash;4 ms) guna mendeteksi penyimpangan waktu mati (<em>dead time</em>).</li><li>Inspeksi pola kerucut semprotan (<em>spray pattern</em>) dan uji kebocoran tetes (<em>leak-down test</em>) di bawah tekanan kerja.</li><li>Toleransi pencocokan set injektor (umumnya &plusmn;1&ndash;3% antar-silinder pada unit presisi; penyimpangan lebih besar memicu ketidakseimbangan rasio udara-bahan bakar).</li><li>Pengaruh pengotoran ujung nosel (<em>injector fouling</em>) terhadap debit aktual dan koreksi trim bahan bakar jangka panjang (<em>LTFT</em>).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Flow-bench, <em>static flow</em>, <em>dynamic flow</em>, <em>leak-down test</em>, LTFT (<em>Long-Term Fuel Trim</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekan rel uji pada tekanan konstan <em>&Delta;P</em> = 3,0 bar menggunakan fluida uji non-flammable berviskositas setara bensin; catat volume tiap injektor selama 60 detik penuh, lalu bandingkan deviasi relatif: <code>dev_i = (Q_i &minus; Q_rata) / Q_rata &times; 100%</code>. Lanjutkan dengan 1.000 pulsa 3,0 ms untuk menguji respons katup dinamis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: empat injektor diukur selama 60 detik pada 3,0 bar menghasilkan debit [251, 250, 249, 232] cc/menit. Rata-rata tiga unit sehat adalah 250 cc/menit; unit keempat menyimpang &minus;7,2%, jauh melampaui batas &plusmn;3%, sehingga wajib dibersihkan ultrasonik atau diganti. Latihan: bila setelah pembersihan debit unit keempat naik menjadi 246 cc/menit, hitung deviasi barunya terhadap rata-rata keempat injektor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi internal pabrik injektor atau uji atomisasi laser Doppler.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan desain dan penggerak injektor di Bab 7 sebelum beralih ke injeksi langsung GDI di Bab 8. Sumber: Bosch Automotive Handbook (10th ed., Wiley, 2018). Sumber: Bosch Automotive Handbook (2018) PFI; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji debit statis tanpa pengujian pulsa pendek, sehingga injektor yang pegasnya mulai lemah lolos padahal menyebabkan pincang pada putaran stasioner.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Injeksi Langsung Bensin (GDI / SIDI)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyemprotan bensin langsung ke dalam silinder bertekanan tinggi, mode homogen vs bertingkat, serta tantangan deposit dan partikulat.</p>
  <details>
  <summary><h3>A. Prinsip Kerja GDI dan Pendinginan Muatan (Charge Cooling)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan efisiensi termal dan ketahanan ketuk akibat penguapan bensin langsung di dalam silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa mesin GDI dapat memakai rasio kompresi lebih tinggi daripada PFI pada oktan sama.</p>
  <h4>Poin bahasan</h4><ul><li>Bensin disemprotkan langsung ke dalam silinder (tekanan 150&ndash;350 bar) tanpa melewati katup masuk.</li><li>Seluruh panas laten penguapan diserap langsung dari udara silinder, menurunkan suhu akhir kompresi.</li><li>Pendinginan muatan memperbolehkan kenaikan rasio kompresi (~0,5&ndash;1,5 unit) atau <em>boost</em> turbo lebih besar.</li><li>Efisiensi volumetrik meningkat karena uap bensin tidak menggusur udara di manifold.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>GDI/SIDI (<em>Spark-Ignition Direct Injection</em>), <em>charge cooling</em>, rasio kompresi <em>r</em><sub>c</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dampak terhadap <em>&eta;</em><sub>v</sub> dan batas ketuk antara penyemprotan port (PFI) dan penyemprotan dalam silinder (GDI).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin turbo kecil (<em>downsizing</em>) modern mengandalkan GDI untuk menghasilkan torsi tinggi di putaran rendah tanpa cepat memicu <em>knocking</em>. Latihan: sebutkan dua alasan mengapa penguapan langsung di silinder menaikkan densitas udara masuk.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan batas ketuk dan pembakaran abnormal LSPI dibahas di Buku 16.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perkembangan dari PFI (Bab 7) ke injeksi tekanan tinggi silinder. Sumber: Delphi Technologies GDi 350 bar; Bosch Mobility GDI; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin GDI tidak memerlukan udara masuk dingin atau <em>intercooler</em> karena sudah memiliki efek pendinginan muatan.</p>
  </details>
  <details>
  <summary><h3>B. Mode Operasi: Homogen, Stratified-Charge, dan Multi-Injection</h3></summary>
  <p><strong>Catatan:</strong> Membedakan strategi waktu penyemprotan selama langkah isap dan langkah kompresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan waktu injeksi GDI pada beban rendah, beban penuh, dan pemanasan katalis.</p>
  <h4>Poin bahasan</h4><ul><li>Mode homogen (beban menengah/tinggi): semprotan pada langkah isap (<em>early injection</em>) memberi waktu bercampur merata (<em>&lambda;</em> = 1,0).</li><li>Mode bertingkat/kurus (<em>stratified-charge</em>): semprotan akhir langkah kompresi membentuk awan kaya kecil dekat busi di tengah udara kurus.</li><li><em>Split/multi-injection</em>: membagi massa bahan bakar ke 2&ndash;3 semprotan untuk mengurangi pembasahan dinding silinder.</li><li>Strategi <em>catalyst heating</em> saat start dingin: injeksi tunda guna menaikkan suhu gas buang cepat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Early injection</em>, <em>late/stratified injection</em>, <em>split injection</em>, <em>lean-NOx trap</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kompatibilitas katalis: mode <em>stratified</em> kurus menonaktifkan fungsi reduksi NO<sub>x</sub> TWC sehingga memerlukan perangkap NO<sub>x</sub> (LNT) khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: banyak pabrikan modern memilih mode homogen <em>&lambda;</em> = 1 dengan <em>split injection</em> dibanding mode <em>stratified</em> demi memenuhi standar emisi NO<sub>x</sub> tanpa biaya LNT mahal. Latihan: mengapa semprotan tunggal besar pada langkah isap berisiko menabrak puncak piston?</p>
  <h4>Batas Cakupan</h4><p>Pemetaan sudut semprotan spesifik mesin tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan fleksibilitas waktu injeksi dibanding PFI. Sumber: Delphi Technologies GDi 350 bar; Bosch Mobility GDI; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua mesin GDI selalu berjalan pada campuran sangat kurus di jalan tol.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Geometri: Wall-Guided, Air-Guided, dan Spray-Guided</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga generasi tata letak injektor dan busi di ruang bakar GDI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan arsitektur <em>spray-guided</em> berinjektor sentral.</p>
  <h4>Poin bahasan</h4><ul><li><em>Wall-guided</em>: injektor samping mengarahkan semprotan memantul di kontur piston menuju busi.</li><li><em>Air-guided</em>: mengandalkan aliran udara <em>tumble</em> untuk membawa uap bensin ke busi.</li><li><em>Spray-guided</em>: injektor bertekanan tinggi dipasang sangat dekat busi di tengah atap ruang bakar.</li><li><em>Spray-guided</em> meminimalkan pembasahan piston dan menekan emisi HC/PM.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Wall-guided</em>, <em>air-guided</em>, <em>spray-guided</em>, <em>outward-opening piezo</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tata letak: periksa jarak ujung injektor terhadap elektroda busi dan risiko penumpukan jelaga pada elektroda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: arsitektur <em>spray-guided</em> memerlukan waktu sinkronisasi penyemprotan dan percikan busi yang sangat presisi (orde ratusan mikrodetik) agar nyala stabil. Latihan: sebutkan satu kelemahan utama desain <em>wall-guided</em> terkait emisi hidrokarbon.</p>
  <h4>Batas Cakupan</h4><p>Analisis CFD struktur pusaran <em>tumble</em> tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman geometri ruang bakar dari Bab 2D. Sumber: Delphi Technologies GDi 350 bar; Bosch Mobility GDI; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap injektor GDI dapat dipasang di sudut sembarang asalkan menembus ke dalam silinder.</p>
  </details>
  <details>
  <summary><h3>D. Tantangan Khas GDI: Deposit Katup Masuk, Partikulat (PN), dan LSPI</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji tiga masalah praktis yang muncul akibat tiadanya semprotan bensin di katup masuk dan tekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan akar penyebab deposit katup masuk pada GDI dan solusi sistem dual-injection (PFI+GDI).</p>
  <h4>Poin bahasan</h4><ul><li>Deposit katup masuk (IVD): uap oli dari PCV/EGR menempel pada katup masuk panas tanpa ada bensin yang membilasnya.</li><li>Emisi jumlah partikulat (PN): terbentuk bila droplet bensin belum sempat menguap sempurna atau membasahi piston.</li><li>Kenaikan tekanan rail (200 &rarr; 350 bar) dan pemasangan filter GPF (<em>Gasoline Particulate Filter</em>) menekan emisi PN.</li><li>Sistem kombinasi <em>Dual Injection</em> (PFI + GDI) membilas katup masuk sekaligus mempertahankan efisiensi GDI.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>IVD (<em>Intake Valve Deposit</em>), PN (<em>Particulate Number</em>), GPF, <em>dual injection</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar mitigasi: (1) gunakan oli berspesifikasi rendah penguapan (NOACK rendah); (2) gunakan bensin berdeterjen tinggi untuk menjaga ujung injektor; (3) terapkan pembersihan berkala bila IVD menebal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebagian mesin modern menggunakan injektor PFI pada beban rendah untuk membilas katup masuk dan mengurangi kebisingan, lalu beralih ke GDI pada beban tinggi. Latihan: mengapa GPF mulai diwajibkan pada banyak mesin GDI berstandar emisi ketat (Euro 6)?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam mekanisme pra-penyalaan kecepatan rendah (LSPI) berada di Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan mutu bahan bakar Buku 14 dengan keandalan perangkat keras Buku 15. Sumber: Delphi Technologies GDi 350 bar; Bosch Mobility GDI; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deposit karbon katup masuk pada mesin GDI dapat dibersihkan hanya dengan menuangkan aditif pembersih ke tangki bensin (bensin tidak menyentuh bagian atas katup).</p>
  </details>
  <details>
  <summary><h3>E. Injektor Solenoid vs Piezo pada GDI Modern</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kecepatan aktuasi, tegangan kerja, dan fleksibilitas <em>multi-injection</em> kedua teknologi injektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan perbedaan utama tegangan kerja dan kecepatan reaksi injektor solenoid dan piezo GDI.</p>
  <h4>Poin bahasan</h4><ul><li>Injektor solenoid GDI bekerja pada tegangan pulsa tinggi (~60&ndash;90 V <em>boost voltage</em>) untuk membuka cepat melawan tekanan 200&ndash;350 bar.</li><li>Injektor piezoelektrik memakai tumpukan kristal keramik yang memuai saat diberi tegangan (~100&ndash;200 V) tanpa pegas solenoid lambat.</li><li>Piezo mampu melakukan pembukaan/penutupan sangat rapat untuk injeksi mikro berulang.</li><li>Faktor biaya dan kepekaan terhadap kontaminasi membuat solenoid 350 bar tetap mendominasi pasar massal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Booster voltage</em>, aktuator piezoelektrik, <em>minimum injection quantity</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keselamatan kelistrikan: jangan pernah mengukur kabel injektor GDI aktif dengan tangan telanjang atau multimeter mode arus karena lonjakan tegangan pulsa tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mengendalikan pembukaan cepat pada tekanan rail 350 bar, driver ECU menaikkan tegangan aki 12 V menggunakan konverter DC-DC internal. Latihan: sebutkan dua keunggulan injektor piezo dibanding solenoid pada GDI.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema elektronika konverter <em>flyback</em> internal ECU.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengantar menuju sistem injeksi diesel bertekanan sangat tinggi (Bab 9). Sumber: Delphi Technologies GDi 350 bar; Bosch Mobility GDI; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira injektor GDI dapat diuji dengan menyentuhkan langsung ke tegangan aki 12 V secara kontinu seperti beberapa uji PFI lama (risiko panas berlebih/rusak).</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Sistem Injeksi Diesel: Mekanis hingga Common-Rail (CRS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas evolusi injeksi diesel dari pompa inline/distributor dan unit injector menuju sistem common-rail modern bertekanan 2.500 bar.</p>
  <details>
  <summary><h3>A. Sistem Diesel Klasik: Pompa Inline, Distributor (VE), dan Unit Injector</h3></summary>
  <p><strong>Catatan:</strong> Merangkum arsitektur mekanis di mana pembangkitan tekanan masih terikat pada putaran mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keterbatasan utama sistem injeksi diesel konvensional dibandingkan common-rail.</p>
  <h4>Poin bahasan</h4><ul><li>Pompa inline (PE): satu elemen plunger per silinder dengan alur heliks (<em>helix groove</em>) pengatur volume.</li><li>Pompa distributor (VE): satu plunger berputar melayani seluruh silinder.</li><li>EUI/HEUI (<em>Unit Injector</em>): pompa dan injektor menyatu per silinder, digerakkan poros nok.</li><li>Keterbatasan utama sistem klasik: tekanan injeksi jatuh tajam pada putaran mesin rendah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pompa PE/VE, alur heliks, <em>Unit Injector</em>, ketergantungan tekanan pada RPM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan sifat tekanan injeksi pada 1.000 rpm vs 3.500 rpm antara pompa inline mekanis dan sistem common-rail.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pompa mekanis lama, torsi putaran rendah sering disertai asap hitam karena tekanan semprotan belum cukup tinggi untuk mengkabutkan solar dengan baik. Latihan: apa keunggulan utama memisahkan pembangkitan tekanan dari waktu penyemprotan?</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi mekanis <em>governor</em> sentrifugal di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi latar belakang lahirnya arsitektur Common-Rail pada 9B. Sumber: Bosch Mobility CRI2-25 &amp; CRS3-25; Heywood (2018) Ch. 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pompa injeksi inline tua masih memiliki fleksibilitas <em>multi-injection</em> seperti common-rail.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Common-Rail (CRS): Pemisahan Tekanan dan Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep akumulator bertekanan tinggi bersama yang memberi kebebasan penuh pada profil injeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan aliran bahan bakar dari tangki hingga pipa balik injektor pada sistem CRS.</p>
  <h4>Poin bahasan</h4><ul><li>Sisi tekanan rendah: tangki, <em>pre-filter/water separator</em>, pompa pengumpan, filter halus 2&ndash;5 &mu;m.</li><li>Sisi tekanan tinggi: pompa HP, sensor tekanan rail (RPS), pipa rail bersama, dan injektor elektronik per silinder.</li><li>Sisi balik (<em>return line</em>): mengembalikan bahan bakar kontrol katup dari injektor dan PCV ke tangki.</li><li>Tekanan injeksi dapat diatur bebas (mis. 300 bar saat idle hingga 2.000&ndash;2.500 bar saat beban penuh) tanpa bergantung RPM.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>CRS (<em>Common-Rail System</em>), <em>rail accumulator</em>, <em>leak-off/return line</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keselamatan mutlak: jangan pernah memeriksa kebocoran pipa common-rail 2.000 bar dengan jari tangan karena semprotan mikroskopis mampu menembus kulit (cedera injeksi tekanan tinggi fatal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bosch CRS3-20 (2.000 bar) dan CRS3-25 (2.500 bar) melayani mesin 4 hingga 12 silinder dengan kendali tekanan rail independen dari kecepatan mesin. Latihan: gambar diagram blok sederhana dari tangki sampai injektor dengan membedakan jalur tekanan rendah, tinggi, dan balik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbaikan presisi ruang bersih (<em>cleanroom</em>) komponen dalam injektor.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan integrasi pompa Bab 5D dengan injektor common-rail di 9C. Sumber: Bosch Mobility CRI2-25 &amp; CRS3-25; Heywood (2018) Ch. 10.</p>
  <h4>Kesalahan umum</h4><p>Mengendurkan mur pipa bertekanan tinggi saat mesin hidup seperti cara membuang angin (<em>bleeding</em>) pada diesel mekanis tua.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Kerja Injektor Common-Rail Solenoid dan Piezo</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme keseimbangan gaya hidrolik di ruang kontrol atas jarum nosel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa injektor common-rail tidak dibuka langsung oleh gaya listrik solenoid.</p>
  <h4>Poin bahasan</h4><ul><li>Tekanan 2.000 bar terlalu besar untuk diangkat langsung oleh gaya pegas/magnet solenoid kecil.</li><li>Gaya listrik hanya membuka katup bola pembuang kecil di <em>control chamber</em> atas.</li><li>Turunnya tekanan di ruang kontrol membiarkan tekanan rail di bawah mengangkat jarum nosel (<em>servo-hydraulic amplification</em>).</li><li>Injektor piezo memiliki gaya aktuasi jauh lebih tinggi dan respons lebih cepat dibanding solenoid (waktu pemisahan injeksi &ge; 150&ndash;200 &mu;s).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Control chamber</em>, <em>bleed orifice</em>, <em>servo-hydraulic</em>, interval pisah injeksi (&mu;s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagnostik laju balik (<em>back-leak test</em>): bila volume balik satu injektor jauh melampaui tiga silinder lain, katup bola kontrolnya aus sehingga tekanan rail drop saat start.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sesuai spesifikasi teknis Bosch CRS3-25, injektor piezo memungkinkan hingga 8 kali injeksi per siklus dengan jarak pemisahan minimum sekitar 150 &mu;s, sedangkan generasi terbaru solenoid CRI2 mencapai hingga 10 injeksi pada 2.500 bar. Latihan: mengapa keausan mikro pada katup kontrol membuat mesin susah hidup di pagi hari?</p>
  <h4>Batas Cakupan</h4><p>Geometri celah mikroskopis dudukan katup bola tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke strategi pembentukan laju injeksi (<em>rate shaping</em>) di 9D. Sumber: Bosch Mobility CRI2-25 &amp; CRS3-25; Heywood (2018) Ch. 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira kumparan solenoid common-rail secara fisik menarik jarum nosel melawan 2.000 bar tanpa bantuan hidrolik.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Multi-Injection: Pilot, Main, dan Post Injection</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan manfaat membagi satu siklus penyemprotan diesel ke beberapa pulsa berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan fungsi masing-masing pulsa pilot, utama, dan pasca-injeksi.</p>
  <h4>Poin bahasan</h4><ul><li><em>Pilot injection</em> (1&ndash;2 pulsa kecil sebelum TDC): menaikkan suhu awal dan memperpendek waktu tunda nyala sehingga suara mesin halus dan NO<sub>x</sub> turun.</li><li><em>Main injection</em>: memasok energi utama penghasil torsi.</li><li><em>Post injection</em> dekat: membantu membakar ulang partikulat jelaga di dalam silinder.</li><li><em>Late post injection</em>: memasok HC ke knalpot untuk regenerasi termal filter partikulat (DPF).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Pilot injection</em>, <em>main injection</em>, <em>post injection</em>, <em>rate shaping</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi risiko: terlalu sering melakukan <em>late post injection</em> (karena perjalanan jarak pendek) meningkatkan risiko pengenceran oli oleh solar/biodiesel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penambahan 1&ndash;2 mg <em>pilot injection</em> menghilangkan bunyi ketukan keras khas diesel lama dengan menjaga kenaikan tekanan silinder lebih landai. Latihan: sebutkan dua fungsi berbeda dari <em>post injection</em> dekat dan <em>late post injection</em>.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan peta kalibrasi DPF lengkap berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasan <em>oil dilution</em> Buku 14 Bab 13E dengan sistem common-rail. Sumber: Bosch Mobility CRI2-25 &amp; CRS3-25; Heywood (2018) Ch. 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua pulsa setelah injeksi utama selalu menambah torsi poros mesin.</p>
  </details>
  <details>
  <summary><h3>E. Kode Kalibrasi Injektor (IMA/QR) dan Kompensasi Aliran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara pabrik mengoreksi toleransi manufaktur mikro antar unit injektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan wajibnya memasukkan kode IMA/QR ke ECU setelah mengganti injektor common-rail.</p>
  <h4>Poin bahasan</h4><ul><li>Toleransi lubang nosel dan celah katup seukuran mikrometer tetap menimbulkan selisih debit kecil antar unit.</li><li>Setiap injektor diuji di pabrik dan diberi kode koreksi alfanumerik (IMA/IQA pada Bosch, QR pada Denso).</li><li>ECU memakai kode tersebut untuk mengoreksi durasi pulsa di beberapa titik tekanan agar debit aktual identik antar silinder.</li><li>Penggantian injektor tanpa memperbarui kode dapat memicu suara kasar, getaran idle, atau selisih koreksi silinder tinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>IMA/IQA/QR code, <em>injector flow balancing</em>, <em>learning function</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penggantian: (1) catat kode IMA/QR injektor baru; (2) pasang dengan ring tembaga baru dan torsi tepat; (3) daftarkan kode ke ECU via alat diagnostik; (4) lakukan uji jalan kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila injektor silinder 3 diganti tanpa <em>coding</em>, ECU terus mengompensasi berdasarkan karakteristik injektor lama sehingga keseimbangan idle (<em>smoothness correction</em>) melebar. Latihan: mengapa injektor diesel tidak disarankan ditukar posisi antar silinder tanpa memperbarui kodenya di ECU?</p>
  <h4>Batas Cakupan</h4><p>Algoritma koreksi penuaan injektor tertutup pabrikan tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengantar ke arsitektur kontrol elektronik ECU (Bab 10). Sumber: Bosch Mobility CRI2-25 &amp; CRS3-25; Heywood (2018) Ch. 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kode QR di kepala injektor hanya berfungsi sebagai nomor seri pelacak garansi pabrik.</p>
  </details>
  <details>
  <summary><h3>F. Penanganan Udara Terjebak dan Prosedur Bleeding Common-Rail</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak udara terperangkap pada sistem common-rail bertekanan tinggi dan urutan pembuangan udara yang aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan langkah <em>priming</em> dan <em>bleeding</em> tanpa merusak pompa tekanan tinggi atau membahayakan teknisi.</p>
  <h4>Poin bahasan</h4><ul><li>Sifat kompresibilitas udara yang menghambat pembentukan tekanan rel di atas ambang start ECU (umumnya 150&ndash;300 bar).</li><li>Risiko pelumasan kering (<em>dry running</em>) pada pompa tekanan tinggi (mis. Bosch CP3/CP4) saat bahan bakar tidak mengalir.</li><li>Peran pompa angkat listrik di tangki dan fungsi <em>priming</em> otomatis/manual melalui pemindai diagnostik.</li><li>Prosedur keselamatan: larangan keras melonggarkan pipa tekanan tinggi saat mesin berputar karena risiko cedera penetrasi fluida (<em>hydraulic injection injury</em>).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Air-lock</em>, <em>priming</em>, <em>bleeding</em>, <em>dry running</em>, <em>hydraulic injection injury</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan filter solar baru terisi penuh bahan bakar bersih sebelum start; aktifkan pompa angkat listrik selama 30&ndash;60 detik (atau gunakan pompa tangan hingga terasa berat) untuk membuang udara di sisi tekanan rendah. Jika masih sulit start, verifikasi tekanan rel aktual melalui data langsung ECU, jangan mengandalkan pembukaan pipa tekanan tinggi secara manual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah penggantian filter solar, tekanan rel saat <em>cranking</em> tertahan di 80 bar sementara target start ECU 250 bar. Setelah siklus <em>priming</em> pompa angkat selama 3 &times; 30 detik, tekanan rel naik ke 280 bar dan mesin hidup normal. Latihan: identifikasi dua komponen yang paling rentan aus bila teknisi terus memaksa <em>cranking</em> kering selama 30 detik berulang-ulang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbaikan internal katup pembatas tekanan rel atau rekondisi pompa CP4.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman hidraulik common-rail di Bab 9 dan terhubung langsung dengan keselamatan kerja serta diagnostik di Bab 15 dan 16. Sumber: Bosch Mobility, Solenoid-Valve Injector CRI2 (https://www.bosch-mobility.com/en/solutions/injectors/solenoid-valve-injector-cri2/). Sumber: Bosch Mobility CRI2-25 &amp; CRS3-25; Heywood (2018) Ch. 10.</p>
  <h4>Kesalahan umum</h4><p>Melonggarkan mur pipa common-rail saat mesin distarter mengikuti kebiasaan lama diesel mekanis; semburan solar bertekanan tinggi dapat menembus kulit dan menyebabkan kerusakan jaringan serius.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Strategi Kontrol ECU: Open-Loop, Closed-Loop, dan Fuel Trim</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas algoritma perangkat lunak dasar ECU untuk menghitung durasi pulsa injektor dan melakukan koreksi adaptif jangka pendek/panjang.</p>
  <details>
  <summary><h3>A. Persamaan Perhitungan Base Pulse Width di ECU</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur perhitungan massa udara ke durasi buka injektor dalam satu siklus kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan perhitungan <em>base pulse width</em> dari laju aliran udara hingga durasi milidetik.</p>
  <h4>Poin bahasan</h4><ul><li>Hitung massa udara per silinder per siklus dari MAF atau persamaan <em>speed-density</em> MAP.</li><li>Bagi dengan <em>AFR</em><sub>target</sub> (berasal dari peta beban/RPM) untuk mendapat massa bahan bakar target.</li><li>Bagi dengan debit massa injektor statis untuk memperoleh durasi efektif.</li><li>Kalikan faktor koreksi (suhu ECT, akselerasi, pengayaan start) lalu tambahkan <em>dead time</em> tegangan aki.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>PW</em> = [<em>m</em><sub>a,sil</sub> / (<em>AFR</em><sub>target</sub> &middot; <em>m&#775;</em><sub>inj</sub>)] &times; <em>K</em><sub>kor</sub> + <em>t</em><sub>dead</sub>(<em>V</em><sub>batt</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan perhitungan berlangkah untuk memastikan semua satuan konsisten (gram ke miligram, detik ke milidetik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika massa udara per silinder = 0,450 g, <em>AFR</em><sub>target</sub> = 14,5, debit injektor = 3,5 g/s, faktor koreksi = 1,0, dan <em>t</em><sub>dead</sub> = 0,75 ms, maka <em>m</em><sub>f</sub> = 0,0310 g, <em>PW</em><sub>eff</sub> = 8,87 ms, dan <em>PW</em><sub>total</sub> = 9,62 ms. Latihan: hitung <em>PW</em><sub>total</sub> saat beban penuh bila <em>AFR</em><sub>target</sub> diubah ke 12,8.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan detail tabel koreksi suhu transien per pabrikan tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 6 (sensor) dan Bab 7B (injektor) dalam satu rumus perangkat lunak. Sumber: Bosch Automotive Handbook (2018) Engine Management; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan faktor pengayaan suhu ke dalam <em>t</em><sub>dead</sub> alih-alih hanya mengalikan <em>PW</em><sub>eff</sub>.</p>
  </details>
  <details>
  <summary><h3>B. Mode Open-Loop vs Closed-Loop Control</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kondisi saat ECU berjalan buta berdasarkan peta saja versus saat mengandalkan sensor oksigen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan tiga kondisi operasi yang memaksa ECU masuk ke mode <em>open-loop</em>.</p>
  <h4>Poin bahasan</h4><ul><li><em>Open-loop</em>: ECU hanya mengikuti tabel dasar tanpa koreksi sensor oksigen (dipakai saat start dingin, pemanasan sensor, dan beban penuh/WOT bila memakai narrowband).</li><li><em>Closed-loop</em>: ECU menyesuaikan <em>PW</em> secara terus-menerus berdasarkan umpan balik sensor O<sub>2</sub>/UEGO agar <em>&lambda;</em> tepat pada target.</li><li>Penggunaan sensor UEGO memungkinkan <em>closed-loop</em> dipertahankan hingga beban penuh.</li><li><em>Deceleration Fuel Cut-Off</em> (DFCO): memutus injeksi saat deselerasi tertutup throttle untuk hemat bahan bakar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Open-loop</em>, <em>closed-loop</em>, DFCO, kontrol PI (<em>Proportional-Integral</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa status <em>Fuel System Status</em> pada pemindai OBD-II saat mesin panas idle; sistem normal wajib berada pada <em>closed-loop</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat pedal gas dilepas di turunan panjang pada putaran di atas ambang (mis. &gt; 1.500 rpm), DFCO memotong pulsa injektor menjadi 0 ms sehingga konsumsi bahan bakar turun ke nol hingga putaran mendekati idle. Latihan: mengapa mode <em>closed-loop</em> tidak aktif segera pada 10 detik pertama setelah start dingin?</p>
  <h4>Batas Cakupan</h4><p>Penyetelan matematis penguatan PID kontinu berada di mata kuliah sistem kendali.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke diagnostik STFT dan LTFT pada 10C. Sumber: Bosch Automotive Handbook (2018) Engine Management; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin yang terus berada di mode <em>open-loop</em> saat sudah panas adalah kondisi normal.</p>
  </details>
  <details>
  <summary><h3>C. Short-Term (STFT) dan Long-Term Fuel Trim (LTFT)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan angka koreksi bahan bakar adaptif OBD-II sebagai alat diagnostik utama sistem suplai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan nilai STFT dan LTFT positif maupun negatif untuk melacak kebocoran udara atau tekanan bahan bakar.</p>
  <h4>Poin bahasan</h4><ul><li>STFT: koreksi instan dari sensor oksigen (bergerak cepat sekitar &minus;25% hingga +25%).</li><li>LTFT: koreksi memori adaptif jangka panjang yang mempelajari pergeseran rata-rata STFT.</li><li>Total trim = STFT + LTFT; rentang sehat tipikal berada di dalam &plusmn;5% hingga &plusmn;10%.</li><li>Trim positif tinggi (&gt; +15%) berarti kondisi asli kurus (kebocoran vakum, pompa lemah, injektor mampat); trim negatif tinggi berarti kondisi asli kaya (injektor bocor, tekanan rail tinggi, MAF kotor).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>STFT, LTFT, <em>total trim</em> = STFT + LTFT, kode OBD-II P0171/P0172.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji beda beban: jika trim positif tinggi pada idle tetapi turun mendekati 0% pada 2.500 rpm tanpa beban, curigai kebocoran udara (vakum) di hilir MAF; bila tetap tinggi di semua putaran, curigai kurang tekanan bahan bakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah mesin mencatat LTFT = +18% dan STFT = +4% saat idle (total +22%, memicu kode P0171 <em>System Too Lean</em>), namun pada 3.000 rpm turun ke total +3%. Pola ini kuat mengarah pada kebocoran selang vakum manifold. Latihan: interpretasikan pola LTFT = &minus;18% pada seluruh rentang putaran.</p>
  <h4>Batas Cakupan</h4><p>Ambang pemicu kode MIL P0171/P0172 sedikit bervariasi antar pabrikan (umumnya &plusmn;20&ndash;25%).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat diagnostik terpenting pada Bab 17. Sumber: Bosch Automotive Handbook (2018) Engine Management; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti sensor oksigen saat muncul kode P0171 tanpa memeriksa kebocoran vakum atau tekanan bahan bakar.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Start Dingin, Pemanasan, dan Pemanfaatan ECT</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan urutan kompensasi saat suhu mesin masih jauh di bawah suhu operasi normal (~85&ndash;95&deg;C).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan fase <em>cranking enrichment</em>, <em>after-start enrichment</em>, dan <em>warm-up enrichment</em>.</p>
  <h4>Poin bahasan</h4><ul><li><em>Cranking enrichment</em>: penyemprotan ekstra besar selama putaran starter agar cukup fraksi uap terbakar.</li><li><em>After-start enrichment</em> (ASE): pengayaan sementara beberapa detik segera setelah mesin hidup.</li><li><em>Warm-up enrichment</em> (WUE): pengayaan landai yang meluruh menuju 0% saat suhu ECT mencapai ~70&ndash;85&deg;C.</li><li><em>Idle Air Control</em> (IAC/electronic throttle) menaikkan putaran idle dingin untuk mencegah mesin mati.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Cranking</em>, ASE, WUE, <em>fast idle</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit start dingin: jika mesin susah hidup saat dingin tetapi mudah hidup saat panas, periksa pembacaan sensor ECT dan tekanan bahan bakar awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu 0&deg;C dengan bahan bakar bensin, hanya sebagian kecil fraksi ringan (T10) yang langsung menguap, sehingga ECU dapat melipatgandakan pulsa awal beberapa kali lipat dibanding suhu 85&deg;C. Latihan: mengapa masalah start dingin menjadi jauh lebih kentara pada bahan bakar E85?</p>
  <h4>Batas Cakupan</h4><p>Pemanasan <em>glow plug</em> mesin diesel diuraikan singkat sebagai perbandingan fungsional.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat volatilitas Buku 14 Bab 3C dengan logika kontrol ECU. Sumber: Bosch Automotive Handbook (2018) Engine Management; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Menyetel peta <em>base fuel</em> utama saat mesin belum mencapai suhu operasi normal sehingga setelan menjadi terlalu kurus saat panas.</p>
  </details>
  <details>
  <summary><h3>E. Kompensasi Ketinggian, Tegangan Aki, dan Bahan Bakar Flex-Fuel</h3></summary>
  <p><strong>Catatan:</strong> Mengulas koreksi otomatis terhadap variasi kondisi luar dan kadar etanol campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara kerja sensor komposisi etanol (<em>flex-fuel sensor</em>) dalam menyesuaikan AFR.</p>
  <h4>Poin bahasan</h4><ul><li>Sensor tekanan barometrik (BARO) mengoreksi perubahan tekanan atmosfer di dataran tinggi.</li><li>Sensor tegangan aki memperbarui <em>dead time</em> injektor ketika beban listrik (AC, lampu, kipas) aktif.</li><li>Sensor <em>flex-fuel</em> membaca kandungan etanol (mis. E0&ndash;E85) lewat perubahan konstanta dielektrik bahan bakar.</li><li>Alternatif tanpa sensor khusus: algoritma adaptif ECU memakai <em>long-term trim</em> setelah pengisian tangki.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>BARO, <em>flex-fuel sensor</em>, konstanta dielektrik, <em>stoichiometric interpolation</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan interpolasi linear <em>AFR</em><sub>target</sub> antara bensin (14,5) dan etanol (8,9) menggunakan fraksi massa etanol yang terdeteksi sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika kendaraan <em>flex-fuel</em> diisi ulang dari E10 ke E85, ECU menaikkan laju aliran bahan bakar sekitar 30&ndash;40% dan dapat memajukan waktu pengapian untuk memanfaatkan angka oktan lebih tinggi. Latihan: sebutkan dampak kegagalan membaca tegangan aki turun menjadi 11 V pada putaran idle.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan pengapian optimal (MBT) etanol dibahas lebih lanjut di Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan mengantar ke sistem suplai bahan bakar gas (Bab 11). Sumber: Bosch Automotive Handbook (2018) Engine Management; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Mengisi E85 ke mobil non-<em>flex-fuel</em> dengan harapan sensor oksigen standar mampu mengompensasi penuh di atas batas LTFT (+25%).</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Sistem Suplai Bahan Bakar Gas: LPG dan CNG</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas komponen khusus penyimpanan bertekanan, regulator penguap, mixer venturi, dan injeksi gas berurutan untuk autogas LPG serta CNG.</p>
  <details>
  <summary><h3>A. Arsitektur Konversi LPG: Generasi Mixer vs Sequential Vapor Injection</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sistem pengumpan gas mekanis klasik dan injeksi gas elektronik modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan peralihan dari sistem mixer venturi ke injeksi gas sekuensial.</p>
  <h4>Poin bahasan</h4><ul><li>Sistem mixer: gas LPG diuapkan regulator lalu dihisap melalui cincin venturi di depan throttle.</li><li>Kelemahan mixer: risiko <em>backfire</em> di manifold plastik dan penurunan efisiensi volumetrik.</li><li>Injeksi gas sekuensial (SGI): setiap silinder memiliki injektor gas mandiri yang dikendalikan ECU gas terpisah.</li><li>Sinyal injeksi gas diturunkan dari pembacaan durasi pulsa injektor bensin (<em>slave ECU</em>).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Vaporizer/reducer</em>, mixer venturi, SGI (<em>Sequential Gas Injection</em>), <em>backfire</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi prinsip <em>slave ECU</em>: saat beralih ke mode LPG, sinyal injektor bensin diputus secara elektrik ke mesin namun tetap dibaca sebagai referensi kalkulasi waktu buka injektor gas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin dengan manifold intake plastik wajib menggunakan sistem SGI (bukan mixer venturi) untuk menghindari ledakan balik yang dapat memecahkan manifold. Latihan: mengapa injektor gas umumnya berukuran lubang jauh lebih besar daripada injektor bensin?</p>
  <h4>Batas Cakupan</h4><p>Detail regulasi sertifikasi pemasangan tangki lokal mengikuti standar perhubungan/SNI.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat LPG Buku 14 Bab 7A ke perangkat keras nyata. Sumber: Heywood (2018) Ch. 7; Pulkrabek (2004) Ch. 4 &amp; Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menyetel peta gas SGI sebelum peta bensin mesin dipastikan sehat dan bebas kode kesalahan.</p>
  </details>
  <details>
  <summary><h3>B. Regulator/Vaporizer LPG dan Pendinginan Ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penurunan tekanan dari 6&ndash;15 bar cair menjadi ~1&ndash;1,5 bar uap serta kebutuhan panas pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa regulator penguap LPG wajib dihubungkan ke sirkuit air pendingin mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Perubahan fasa LPG dari cair ke gas menyerap panas laten penguapan yang besar.</li><li>Tanpa pasokan panas air pendingin, regulator akan membeku (<em>frosting</em>) sehingga aliran gas tersumbat.</li><li>Di dalam regulator terdapat katup pengatur tekanan bertahap yang menjaga tekanan kerja stabil.</li><li>Sensor suhu gas dipasang di rail untuk mengoreksi densitas gas saat suhu berubah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Vaporizer</em>, panas laten penguapan, efek Joule-Thomson, <em>frosting</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa aliran air hangat ke <em>vaporizer</em> dan suhu minimum perpindahan bensin-ke-gas (biasanya diatur 30&ndash;40&deg;C ECT).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengemudi yang memaksa mobil langsung beralih ke gas pada suhu sangat dingin sebelum sirkuit air hangat mengalir ke regulator berisiko membuat diafragma regulator beku dan mesin mati mendadak. Latihan: sebutkan dua gejala fisik saat regulator LPG kekurangan aliran air pendingin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem injeksi LPG fasa cair (LPI) secara rinci (disinggung di 11E).</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen inti sebelum injektor gas di 11A. Sumber: Heywood (2018) Ch. 7; Pulkrabek (2004) Ch. 4 &amp; Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi selang air pemanas regulator yang tersumbat saat mendiagnosis kehilangan tenaga di mode gas.</p>
  </details>
  <details>
  <summary><h3>C. Sistem Suplai CNG: Regulator Multi-Tahap (200&ndash;250 bar)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tantangan penurunan tekanan sangat besar pada gas alam terkompresi tanpa fase cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan tekanan penyimpanan dan tahapan reduksi antara LPG dan CNG.</p>
  <h4>Poin bahasan</h4><ul><li>Tangki CNG menyimpan gas bertekanan sangat tinggi (200&ndash;250 bar) dalam tabung baja atau komposit (Type 3/4).</li><li>Regulator reduksi menurunkan tekanan secara bertahap (mis. 200 bar &rarr; 8&ndash;10 bar &rarr; 2&ndash;4 bar).</li><li>Pendinginan ekspansi Joule-Thomson sangat kuat saat laju alir tinggi sehingga tetap memerlukan pemanas air.</li><li>Pipa dan fitting wajib memakai baja tahan karat berperingkat tekanan tinggi (bukan selang karet biasa di sisi hulu).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>CNG, 200&ndash;250 bar, tabung Type 1&ndash;4, <em>pressure relief device</em> (PRD).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan keselamatan: lakukan uji kebocoran dengan cairan detektor gelembung atau sensor metana elektronik pada setiap sambungan bertekanan tinggi; dilarang memakai nyala api.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selama pengisian cepat CNG di SPBG, suhu tabung meningkat akibat kompresi gas; saat gas dipakai laju tinggi, suhu regulator turun tajam akibat ekspansi. Latihan: sebutkan perbedaan paling mencolok antara sifat tangki penyimpan LPG dan CNG.</p>
  <h4>Batas Cakupan</h4><p>Standar konstruksi bejana tekan ISO 11439 dirujuk sebatas informasi keselamatan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat CNG Buku 14 Bab 7B dengan desain regulator. Sumber: Heywood (2018) Ch. 7; Pulkrabek (2004) Ch. 4 &amp; Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan klem selang model cacing biasa pada sisi tekanan tinggi atau menengah CNG.</p>
  </details>
  <details>
  <summary><h3>D. Injektor Gas, Kompensasi Tekanan &amp; Suhu, serta Penyetelan Peta</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa perhitungan massa gas sangat peka terhadap variasi tekanan rail dan suhu gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan koreksi densitas gas saat suhu gas meningkat di ruang mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Gas bersifat termampatkan: pada volume injeksi sama, kenaikan suhu gas menurunkan massa gas yang masuk.</li><li>Rail gas dilengkapi sensor ganda (MAP/tekanan gas dan suhu gas).</li><li>Injektor gas bekerja dengan tekanan diferensial rendah (~1&ndash;2 bar) dan waktu buka lebih lama dibanding bensin.</li><li>Posisi pemasangan nosel di manifold harus sedekat mungkin dengan katup masuk dan berjarak sama untuk semua silinder.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Koreksi gas ideal: <em>&rho;</em><sub>g</sub> &prop; <em>p</em><sub>g</sub> / <em>T</em><sub>g</sub>, panjang selang injektor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keseragaman: pastikan panjang selang dari tiap injektor gas ke lubang manifold identik (mis. maksimal 15&ndash;20 cm) agar jeda waktu masuk gas sama antar silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan suhu gas di dalam rail dari 300 K ke 330 K (+30 K) menurunkan densitas massa gas sebesar 9,1%, sehingga ECU gas wajib memperpanjang durasi pulsa bila tidak ada koreksi suhu. Latihan: mengapa pemasangan nosel gas terlalu jauh dari katup masuk menurunkan respons akselerasi?</p>
  <h4>Batas Cakupan</h4><p>Koreksi non-linear waktu respons kumparan injektor gas berkecepatan rendah hanya disinggung.</p>
  <h4>Keterkaitan</h4><p>Menutup komponen penyetelan sistem gas sekuensial. Sumber: Heywood (2018) Ch. 7; Pulkrabek (2004) Ch. 4 &amp; Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Memotong selang injektor gas dengan panjang berbeda jauh (mis. silinder 1 = 10 cm, silinder 4 = 35 cm).</p>
  </details>
  <details>
  <summary><h3>E. Injeksi LPG Fasa Cair (LPI) dan Sistem Dual-Fuel Diesel-Gas</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua arsitektur lanjutan untuk mengatasi hilangnya daya volumetrik bahan bakar gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan efisiensi volumetrik pada LPI dan prinsip penyalaan pilot pada <em>dual-fuel</em>.</p>
  <h4>Poin bahasan</h4><ul><li>LPI menyemprotkan LPG tetap dalam fasa cair langsung ke port intake memakai pompa dalam tangki.</li><li>Penguapan LPG cair di saluran masuk mendinginkan udara sehingga daya justru naik mendekati bensin.</li><li>Sistem <em>dual-fuel</em> diesel-CNG mengisap gas alam lewat intake lalu menyemprotkan sedikit solar sebagai pemantik penyalaan.</li><li>Cocok untuk armada truk berat/genset guna menekan biaya bahan bakar dan emisi partikulat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>LPI (<em>Liquid Phase Injection</em>), <em>dual-fuel</em>, rasio substitusi diesel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan trade-off sistem uap (biaya rendah, daya turun sedikit) versus LPI (pompa tangki rumit, daya optimal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin <em>dual-fuel</em> CNG-diesel stasioner, substitusi gas dapat mencapai sebagian besar energi masuk pada beban menengah, sementara pada beban sangat rendah mesin kembali ke proporsi solar lebih besar agar nyala tetap stabil. Latihan: mengapa LPI menghilangkan kebutuhan regulator pemanas air pendingin?</p>
  <h4>Batas Cakupan</h4><p>Kendali knocking metana pada <em>dual-fuel</em> dibahas lebih jauh di Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan mengantar ke studi integrasi material/pipa dan diagnostik (Bab 12&ndash;18). Sumber: Heywood (2018) Ch. 7; Pulkrabek (2004) Ch. 4 &amp; Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin diesel konvensional dapat langsung memakai CNG 100% tanpa busi atau tanpa injeksi pilot solar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Perancangan Pipa, Rail, dan Kompatibilitas Material Sistem Suplai</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemilihan diameter pipa, batas kecepatan aliran, rugi tekanan gesekan, serta ketahanan elastomer dan logam terhadap berbagai bahan bakar.</p>
  <details>
  <summary><h3>A. Ukuran Diameter Pipa dan Rugi Tekanan Gesekan (Darcy-Weisbach)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan tekanan di sepanjang saluran bahan bakar dari tangki menuju mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih diameter dalam pipa agar kecepatan aliran dan jatuh tekanan tetap dalam batas wajar.</p>
  <h4>Poin bahasan</h4><ul><li>Kecepatan aliran cairan terlalu tinggi memperbesar rugi tekanan dan risiko kavitasi/bising.</li><li>Rentang kecepatan praktis saluran suplai bensin/diesel: ~0,5&ndash;1,5 m/s.</li><li>Rumus Darcy-Weisbach mengaitkan jatuh tekanan terhadap panjang pipa, diameter, faktor gesek, dan kecepatan kuadrat.</li><li>Rugi minor pada belokan tajam, katup, dan sambungan <em>quick-connect</em>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&Delta;<em>p</em> = <em>f</em>(<em>L</em>/<em>D</em>)(&frac12;<em>&rho;</em><em>v</em><sup>2</sup>), <em>v</em> = <em>Q</em> / (&pi;<em>D</em><sup>2</sup>/4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) hitung debit puncak <em>Q</em><sub>max</sub> (m<sup>3</sup>/s); (2) pilih diameter <em>D</em> yang memberi kecepatan sekitar 1 m/s; (3) periksa &Delta;<em>p</em> total pada kondisi bahan bakar dingin (viskositas tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa berdiameter dalam 8 mm (<em>A</em> = 5,03&times;10<sup>&minus;5</sup> m<sup>2</sup>) yang mengalirkan 180 L/jam (5,0&times;10<sup>&minus;5</sup> m<sup>3</sup>/s) memiliki kecepatan <em>v</em> = 0,995 m/s (sangat ideal). Latihan: berapa kenaikan kecepatan aliran bila diameter diperkecil dari 8 mm ke 6 mm?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan korelasi Colebrook penuh untuk kekasaran relatif pipa.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perancangan pompa Bab 5 dengan dimensi saluran. Sumber: Bosch Automotive Handbook (2018) Fuel Lines; SAE J30R9; ISO 4406.</p>
  <h4>Kesalahan umum</h4><p>Memakai pipa berdiameter terlalu kecil saat meningkatkan daya mesin sehingga tekanan rail turun di putaran puncak.</p>
  </details>
  <details>
  <summary><h3>B. Perancangan Pipa Tekanan Tinggi GDI dan Common-Rail</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan persyaratan ketebalan dinding, kekakuan, dan segel konus baja pada tekanan 200&ndash;2.500 bar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan material dan sambungan pipa tekanan rendah versus tekanan sangat tinggi.</p>
  <h4>Poin bahasan</h4><ul><li>Pipa baja mulus (<em>seamless cold-drawn steel</em>) ber-dinding tebal digunakan pada sisi tekanan tinggi.</li><li>Sambungan kerucut logam-ke-logam (<em>metal-to-metal flare/cone seal</em>) wajib menggantikan selang karet dan klem.</li><li>Pipa tekanan tinggi GDI dan CRS umumnya sekali pakai atau berspesifikasi torsi kencang ketat sesuai manual pabrikan.</li><li>Panjang pipa antar silinder dibuat seragam agar gelombang tekanan tiba seimbang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Seamless steel tubing</em>, tegangan <em>hoop stress</em> &sigma; = <em>pD</em>/(2<em>t</em>), <em>metal-to-metal seal</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi keamanan: gunakan torsi kunci pas standar pabrikan (<em>torque wrench</em>) dan ganti pipa bila terlihat goresan pada permukaan segel kerucut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengencangkan mur pipa common-rail secara berlebihan dapat merusak bentuk dudukan konus sehingga justru memicu kebocoran tekanan 2.000 bar saat mesin panas. Latihan: mengapa selang bahan bakar fleksibel tidak boleh dipasang pada jalur antara HPFP dan rail GDI?</p>
  <h4>Batas Cakupan</h4><p>Analisis kelelahan siklik dinding tebal (<em>autofrettage</em>) tidak diturunkan di sini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem pompa Bab 5C&ndash;5D dengan rail Bab 8&ndash;9. Sumber: Bosch Automotive Handbook (2018) Fuel Lines; SAE J30R9; ISO 4406.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kembali pipa baja ber-segel tergores atau memakai sealant pita PTFE pada sambungan konus common-rail.</p>
  </details>
  <details>
  <summary><h3>C. Material Elastomer, Selang, dan Ketahanan Biofuel</h3></summary>
  <p><strong>Catatan:</strong> Merangkum standar pemilihan karet dan polimer saluran bahan bakar untuk bensin, etanol, dan biodiesel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kode selang tahan bahan bakar modern dan mencegah keretakan akibat etanol/FAME.</p>
  <h4>Poin bahasan</h4><ul><li>Standar selang otomotif (mis. SAE J30R9 untuk injeksi bahan bakar bertekanan dengan lapisan dalam FKM).</li><li>Karet nitril standar (NBR) rentan mengembang dan getas saat terpapar E85 atau B35/B40 jangka panjang.</li><li>PTFE berlapis anyaman baja tahan karat menawarkan ketahanan kimia hampir universal dan permeasi sangat rendah.</li><li>Pencegahan permeasi uap HC menembus dinding selang untuk memenuhi regulasi evaporatif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>SAE J30R9, FKM (Viton), PTFE, NBR, permeasi bahan bakar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa cetakan spesifikasi di dinding luar selang sebelum memasang; pastikan rating tekanan dan kompatibilitas bahan bakar sesuai aplikasi (injeksi vs karburator).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti selang bensin injeksi 3 bar menggunakan selang karburator ber-rating tekanan rendah (SAE J30R7) berisiko pecah dan menyemprotkan bensin ke blok mesin panas. Latihan: mengapa selang berlapiskan FKM/PTFE direkomendasikan untuk kendaraan berbahan bakar B40?</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci metode uji kimia permeasi SHED lengkap.</p>
  <h4>Keterkaitan</h4><p>Selaras langsung dengan standar kompatibilitas material Buku 14 Bab 14D. Sumber: Bosch Automotive Handbook (2018) Fuel Lines; SAE J30R9; ISO 4406.</p>
  <h4>Kesalahan umum</h4><p>Memakai selang vakum atau selang air biasa untuk saluran bensin atau jalur balik diesel.</p>
  </details>
  <details>
  <summary><h3>D. Pemasangan Bracket, Peredam Getaran, dan Perlindungan Panas</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kelelahan logam akibat getaran mesin dan mencegah <em>vapor lock</em> akibat radiasi panas knalpot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan praktik penataan jalur (<em>routing</em>) pipa bahan bakar yang aman di ruang mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Saluran kaku harus dipasang dengan klem karet peredam getaran agar tidak patah akibat resonansi.</li><li>Beri kelonggaran gerak relatif (<em>flex loop</em>) antara rangka bodi dan mesin yang bergetar.</li><li>Jauhkan jalur bahan bakar dari manifold buang dan turbocharger; gunakan pelindung panas (<em>heat shield</em>) bila perlu.</li><li>Hindari titik gesekan (<em>chafing</em>) antara pipa bahan bakar dengan kabel atau ujung baut tajam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Heat shield</em>, <em>chafing</em>, <em>vibration damping clamp</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inspeksi visual jalur: pastikan setiap bagian pipa berjarak aman dari sumber panas ekstrem dan tidak bergesekan langsung dengan tepi logam tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lepasnya satu klem penahan pipa tekanan tinggi diesel bergetar sering menyebabkan retak lelah (<em>fatigue crack</em>) di leher mur sambungan dalam ribuan kilometer. Latihan: sebutkan dua bahaya jika pipa bensin diletakkan menempel pada dinding firewall tanpa pelindung di atas knalpot.</p>
  <h4>Batas Cakupan</h4><p>Analisis modal getaran elemen hingga pipa tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan jangka panjang instalasi pompa dan rail. Sumber: Bosch Automotive Handbook (2018) Fuel Lines; SAE J30R9; ISO 4406.</p>
  <h4>Kesalahan umum</h4><p>Menarik lurus pipa baja kaku langsung dari sasis ke blok mesin tanpa segmen fleksibel.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Kontaminasi saat Perakitan dan Standar Kebersihan</h3></summary>
  <p><strong>Catatan:</strong> Menekankan disiplin kebersihan bengkel terutama untuk sistem injeksi GDI dan diesel common-rail.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan prosedur penutupan port dan pembersihan area sebelum membuka saluran bertekanan.</p>
  <h4>Poin bahasan</h4><ul><li>Satu butir pasir atau serpihan kain majun cukup untuk mengganjal katup kontrol injektor 2.000 bar.</li><li>Bersihkan area luar konektor dengan udara kering/pembersih cepat menguap sebelum melepas pipa.</li><li>Tutup seluruh port rail, pompa, dan injektor yang terbuka memakai tutup plastik bersih (<em>dust caps</em>).</li><li>Jangan pernah menggunakan kain majun berserat saat menyeka bagian dalam konektor injeksi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Cleanliness control</em>, <em>dust caps</em>, ISO 4406 (kebersihan fluida).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan kerja bengkel: buka bungkus plastik injektor atau filter baru tepat pada detik komponen akan dipasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi yang mengampelas dudukan pipa atau membiarkan rail terbuka semalaman tanpa tutup sering mengalami kegagalan injektor baru beberapa hari pasca-servis. Latihan: sebutkan tiga aturan kebersihan wajib saat mengganti filter solar common-rail.</p>
  <h4>Batas Cakupan</h4><p>Kelas uji hitung partikel laboratorium ISO 4406 tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengantar ke kelompok pengujian, diagnostik, dan keselamatan (Bab 13&ndash;18). Sumber: Bosch Automotive Handbook (2018) Fuel Lines; SAE J30R9; ISO 4406.</p>
  <h4>Kesalahan umum</h4><p>Meniup bagian dalam pipa injeksi dengan udara kompresor kotor tanpa saringan air dan minyak.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Pengujian Injektor, Pompa, dan Uji Tekanan Bahan Bakar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prosedur pengujian laboratorium dan bengkel untuk memvalidasi kesehatan komponen penyalur bahan bakar.</p>
  <details>
  <summary><h3>A. Uji Tekanan Statis, Dinamis, dan Holding Pressure</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kesehatan pompa pengumpan, regulator, dan katup periksa memakai manometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tanda pompa lemah, regulator macet, dan kebocoran katup periksa dari kurva tekanan.</p>
  <h4>Poin bahasan</h4><ul><li>Tekanan statis (<em>key-on engine-off</em>): memeriksa target awal dan kerja pompa.</li><li>Tekanan dinamis (idle vs beban penuh): memeriksa kestabilan debit di bawah permintaan aliran tinggi.</li><li><em>Holding pressure</em> (10&ndash;30 menit pasca-mati): tekanan turun drastis menandakan kebocoran katup periksa, regulator, atau injektor.</li><li>Uji laju balik (<em>dead-head test</em> singkat) hanya sesuai petunjuk pabrik agar tidak merusak pompa.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Static pressure</em>, <em>dynamic pressure</em>, <em>holding pressure</em> (bar/kPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat empat angka dalam satu tabel: tekanan KOEO, idle, akselerasi beban penuh, dan sisa setelah 15 menit mati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin PFI yang menunjukkan 3,2 bar saat kunci ON namun anjlok ke 1,8 bar saat akselerasi cepat mengindikasikan filter tersumbat atau pompa lemah (tidak mampu menjaga debit puncak). Latihan: sebutkan tiga komponen yang dicurigai jika tekanan langsung jatuh ke 0 bar lima detik setelah mesin dimatikan.</p>
  <h4>Batas Cakupan</h4><p>Prosedur ini berlaku untuk sistem bertekanan rendah (PFI/umpan HPFP); sisi tekanan tinggi diuji dengan pemindai RPS.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep regulator Bab 5B. Sumber: Bosch Mobility CRS3; Bosch Automotive Handbook (2018) Diagnostics.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek tekanan bensin pada kondisi idle tanpa menguji di bawah beban aliran tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Uji Aliran dan Pola Semprotan Injektor PFI (Flow Bench)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur keseragaman debit dan pola kabut seluruh injektor di luar mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi keseimbangan aliran antar silinder menggunakan tabung ukur terkalibrasi.</p>
  <h4>Poin bahasan</h4><ul><li>Uji pola semprotan: simetris, sudut seragam, tidak menetes (<em>no dripping</em>) saat tertutup.</li><li>Uji kebocoran statis: injektor diberi tekanan tanpa pulsa selama 60 detik.</li><li>Uji keseimbangan dinamis (<em>flow balance</em>): deviasi debit antar injektor wajib &le; 3&ndash;5%.</li><li>Pembersihan ultrasonik hanya direkomendasikan bila disertai pengujian ulang sebelum dan sesudah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Flow balance</em> (%), <em>leak test</em>, cairan uji kalibrasi (non-mudah terbakar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung deviasi maksimum: %dev = (<em>Q</em><sub>max</sub> &minus; <em>Q</em><sub>min</sub>) / <em>Q</em><sub>avg</sub> &times; 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: empat injektor diukur pada tekanan 3 bar selama 30 detik menghasilkan 120, 118, 121, dan 103 mL. Deviasi silinder 4 jauh melampaui batas (rata-rata 115,5 mL; rentang 15,6%), menandakan sumbatan serius. Latihan: mengapa bensin asli tidak boleh dipakai sebagai cairan uji terbuka di mesin <em>flow bench</em>?</p>
  <h4>Batas Cakupan</h4><p>Pembersihan injektor GDI/common-rail memerlukan perangkat bertekanan khusus.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti kriteria keseragaman Bab 1E. Sumber: Bosch Mobility CRS3; Bosch Automotive Handbook (2018) Diagnostics.</p>
  <h4>Kesalahan umum</h4><p>Memasang kembali injektor setelah dicuci ultrasonik tanpa menguji ulang keseimbangan alirannya.</p>
  </details>
  <details>
  <summary><h3>C. Uji Laju Balik (Back-Leak Test) Injektor Common-Rail</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis keausan internal katup kontrol injektor diesel tanpa membongkar rail.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca perbandingan volume botol ukur jalur balik antar silinder.</p>
  <h4>Poin bahasan</h4><ul><li>Pada injektor sehat, volume bahan bakar kembali lewat pipa <em>leak-off</em> sangat kecil dan merata.</li><li>Katup bola kontrol yang aus membuang solar bertekanan tinggi ke jalur balik secara berlebihan.</li><li>Akibatnya, tekanan rail gagal mencapai ambang penyalaan saat starter atau turun saat beban berat.</li><li>Bandingkan volume seluruh silinder dalam durasi sama (mis. 2&ndash;4 menit idle).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Back-leak test</em>, <em>leak-off volume</em> (mL/min), <em>cranking rail pressure</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengujian dengan botol ukur transparan terpisah pada tiap pipa balik (tutup pipa balik utama agar tidak membanjir).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada uji idle 3 menit, silinder 1, 2, dan 3 mengisi tabung masing-masing 10&ndash;12 mL sedangkan silinder 4 mengisi 48 mL. Silinder 4 dipastikan mengalami kebocoran katup kontrol internal. Latihan: mengapa kebocoran satu injektor saja dapat menghambat penyalaan seluruh mesin common-rail?</p>
  <h4>Batas Cakupan</h4><p>Angka ambang maksimum mL/min wajib merujuk spesifikasi pabrikan injektor terkait.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan konstruksi <em>control chamber</em> Bab 9C. Sumber: Bosch Mobility CRS3; Bosch Automotive Handbook (2018) Diagnostics.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji balik injektor lalu langsung mengganti pompa tekanan tinggi saat tekanan rail kurang saat starter.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Gelombang Arus &amp; Tegangan Injektor dengan Osiloskop</h3></summary>
  <p><strong>Catatan:</strong> Melihat kondisi elektrik dan gerakan mekanis jarum injektor secara waktu nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali lekukan <em>pintle hump</em> dan puncak tegangan balik induktif (<em>flyback</em>).</p>
  <h4>Poin bahasan</h4><ul><li>Sinyal tegangan injektor PFI: tegangan baterai &rarr; jatuh ke 0 V (aktif) &rarr; lonjakan induktif (~40&ndash;80 V) saat mati.</li><li>Gelombang arus solenoid menunjukkan lekukan kecil (<em>pintle hump</em>) saat inti besi benar-benar selesai membuka.</li><li>Ketiadaan lonjakan <em>flyback</em> menandakan kumparan pintas atau driver ECU lemah.</li><li>Pada GDI/CRS piezo, gunakan probe tegangan tinggi dan atenuator terisolasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Pintle hump</em>, <em>inductive spike</em>, durasi <em>PW</em> (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji banding antar silinder: simpan satu pola sehat sebagai referensi lalu bandingkan waktu buka, arus puncak, dan tegangan <em>flyback</em> silinder bermasalah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila kumparan injektor memiliki hubungan singkat antar lilitan, resistansinya turun, arus naik lebih cepat, dan tegangan <em>flyback</em> melemah drastis. Latihan: mengapa tidak semua masalah sumbatan mekanis nosel dapat terdeteksi hanya dari pembacaan hambatan multimeter?</p>
  <h4>Batas Cakupan</h4><p>Pengukuran osiloskop rangkaian piezo 150&ndash;200 V wajib dilakukan oleh teknisi berpengalaman kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan penggerak solenoid Bab 7E. Sumber: Bosch Mobility CRS3; Bosch Automotive Handbook (2018) Diagnostics.</p>
  <h4>Kesalahan umum</h4><p>Menguji kabel injektor GDI/piezo menggunakan <em>test lamp</em> bohlam biasa yang dapat merusak driver ECU.</p>
  </details>
  <details>
  <summary><h3>E. Pemetaan Keseimbangan Silinder Melalui Koreksi Halus (Injector Correction)</h3></summary>
  <p><strong>Catatan:</strong> Membaca data kompensasi perangkat lunak ECU untuk menemukan silinder lemah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan nilai koreksi injeksi (+/&minus; mg/stroke) di pemindai diagnostik.</p>
  <h4>Poin bahasan</h4><ul><li>ECU diesel modern mengukur variasi kecil kecepatan sudut poros engkol tiap langkah daya.</li><li>Bila satu silinder menghasilkan torsi lebih rendah, ECU menambah dosis bahan bakar (+mg/stroke) dan mengurangi di silinder lain.</li><li>Nilai koreksi dekat 0 mg/stroke menunjukkan kondisi sehat; mendekati batas (&plusmn;3&ndash;5 mg/stroke) menandakan anomali.</li><li>Akar masalah bisa berupa injektor aus, kompresi mekanis turun, atau kebocoran katup.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Cylinder balance</em>, <em>smoothness correction</em> (mg/stroke atau mm<sup>3</sup>/stroke).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi silang: jangan langsung mengganti injektor yang menunjukkan angka positif besar sebelum melakukan uji kompresi silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin 4-silinder, angka koreksi +4,2 mg/stroke di silinder 2 dapat terjadi karena injektor 2 mampat (ECU menambah pulsa) atau karena silinder 2 bocor kompresi. Latihan: sebutkan satu uji lanjutan untuk membedakan keduanya.</p>
  <h4>Batas Cakupan</h4><p>Toleransi batas mg/stroke spesifik mengikuti manual diagnostik tiap mesin.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan mengantar ke gangguan umum serta pemecahan masalah (Bab 14). Sumber: Bosch Mobility CRS3; Bosch Automotive Handbook (2018) Diagnostics.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan injektor rusak semata dari angka koreksi tinggi tanpa memeriksa kondisi mekanis silinder.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Diagnostik Gejala dan Pemecahan Masalah Sistem Suplai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pohon keputusan terstruktur untuk melacak masalah start, idle, akselerasi, daya puncak, dan konsumsi boros.</p>
  <details>
  <summary><h3>A. Masalah Sulit Start: Dingin vs Panas</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan penyebab gagal hidup saat pagi hari dari kesulitan start ulang ketika mesin sudah panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan tiga kandidat penyebab utama untuk masing-masing kondisi start.</p>
  <h4>Poin bahasan</h4><ul><li>Sulit start dingin: ECT meleset panas, <em>choke</em> macet terbuka, penguapan alkohol/E85 buruk, atau tekanan rail kurang.</li><li>Sulit start panas: <em>vapor lock</em>, kehilangan <em>holding pressure</em> (katup periksa/injektor bocor), atau banjir (<em>flooding</em>).</li><li>Cek warna dan kebasahan busi pada mesin SI sebagai indikator cepat.</li><li>Cek parameter <em>cranking RPM</em> dan <em>cranking rail pressure</em> pada mesin CRS.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Hard start cold</em>, <em>hard start hot</em>, <em>cranking pressure</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan diagnosis: (1) pastikan aki dan putaran starter kuat; (2) baca ECT dan tekanan rail; (3) uji ada/tidaknya pulsa injektor dan percikan api.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin bensin yang sulit hidup setelah parkir 20 menit di siang terik tetapi mudah hidup pagi hari umumnya mengalami <em>holding pressure</em> turun sehingga bensin di rail mendidih membentuk gelembung uap. Latihan: mengapa injektor yang bocor menetes juga menyebabkan sulit start panas?</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci kegagalan sistem immobilizer elektronik.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 4, 5, 6, dan 10D dalam prosedur lapangan. Sumber: Bosch Automotive Handbook (2018) OBD-II Fuel Trim; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Mengganti aki atau busi berulang kali sebelum memeriksa apakah pompa atau sensor ECT memasok bahan bakar dengan benar.</p>
  </details>
  <details>
  <summary><h3>B. Idle Kasar, Pincang (Misfire), dan Campuran Tidak Stabil</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi gangguan suplai bahan bakar yang hanya muncul atau paling terasa saat katup throttle tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kebocoran vakum, sumbatan <em>pilot jet</em>, dan kegagalan satu injektor.</p>
  <h4>Poin bahasan</h4><ul><li>Pada idle, laju aliran udara sangat kecil sehingga kebocoran kecil pun memberi dampak besar pada AFR.</li><li>Uji <em>fuel trim</em> (STFT/LTFT) pada idle vs putaran 2.500 rpm.</li><li>Injektor kotor atau tidak seragam menimbulkan getaran ritmik pada putaran rendah.</li><li>Katup EVAP <em>purge</em> yang macet terbuka mengganggu campuran idle setelah mengisi tangki penuh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Rough idle</em>, <em>misfire</em> (P0300&ndash;P0304), <em>vacuum leak</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji cepat: semprotkan air/penguji asap aman (<em>smoke test</em>) untuk melacak kebocoran vakum sebelum membongkar injektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin yang pincang pada satu silinder tertentu (kode P0302) dapat dipastikan apakah akibat injektor atau koil dengan menukar posisi koil antar silinder dan memantau perpindahan kode misfire. Latihan: bagaimana cara membedakan misfire akibat terlalu kurus dari misfire akibat busi mati?</p>
  <h4>Batas Cakupan</h4><p>Penyemprotan cairan mudah menyala ke intake panas sangat dilarang demi keselamatan kebakaran.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti diagnostik STFT/LTFT Bab 10C. Sumber: Bosch Automotive Handbook (2018) OBD-II Fuel Trim; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Menutup paksa atau menaikkan baut penghenti throttle untuk menutupi gejala idle kasar.</p>
  </details>
  <details>
  <summary><h3>C. Tersendat saat Akselerasi (Hesitation) dan Kehilangan Daya Puncak</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis kekurangan pasokan bahan bakar pada kondisi aliran transien dan beban tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan gejala tersendat dan <em>lean under load</em> dengan filter, pompa, dan sensor beban.</p>
  <h4>Poin bahasan</h4><ul><li>Tersendat sesaat: respons pompa akselerasi lambat (karburator), model <em>wall wetting</em> meleset, atau pembacaan TPS/MAF lambat.</li><li>Kehilangan daya puncak di rpm tinggi: filter tersumbat, debit pompa tak mencukupi, atau injektor mencapai <em>DC</em> 100%.</li><li>Pada diesel CRS, filter solar tersumbat atau kebocoran balik injektor memicu mode <em>limp home</em> saat menyalip.</li><li>Pantau tekanan rail di bawah beban penuh (uji jalan dengan pemindai data).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Hesitation</em>, <em>lean out under boost/load</em>, <em>limp home mode</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tekanan rail target (<em>desired</em>) terhadap tekanan aktual (<em>actual</em>) selama akselerasi penuh pada data logger.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika <em>desired rail pressure</em> = 1.600 bar namun <em>actual</em> jatuh ke 950 bar saat pedal ditekan penuh, masalah terletak pada hambatan suplai (filter kotor) atau kebocoran pompa/injektor. Latihan: mengapa filter solar yang sedikit tersumbat bisa tampak normal saat idle tetapi gagal saat menanjak?</p>
  <h4>Batas Cakupan</h4><p>Kode gangguan transmisi otomatis atau selip kopling dipisahkan dari pemeriksaan ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perhitungan kapasitas pompa Bab 5A dan <em>duty cycle</em> Bab 7C. Sumber: Bosch Automotive Handbook (2018) OBD-II Fuel Trim; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji mesin dengan menginjak gas tanpa beban di garasi (tidak mampu memicu permintaan aliran puncak sebenarnya).</p>
  </details>
  <details>
  <summary><h3>D. Konsumsi Bahan Bakar Boros dan Asap Hitam</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri akar pemborosan energi akibat campuran terlalu kaya atau kebocoran sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan lima penyebab paling umum dari konsumsi bahan bakar berlebihan berbasis sistem suplai.</p>
  <h4>Poin bahasan</h4><ul><li>Sensor ECT macet dingin, sensor O<sub>2</sub> macet di posisi kurus palsu (memicu ECU memperkaya terus).</li><li>Injektor bocor atau tekanan rail melebihi spesifikasi akibat regulator macet.</li><li>Filter udara sangat kotor (pada sistem karburator, memperbesar vakum Venturi).</li><li>Pada diesel: ujung nosel injektor aus sehingga droplet kasar dan pembakaran tidak sempurna menghasilkan asap hitam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Over-fueling</em>, <em>stuck lean O2</em>, asap hitam jelaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) cek STFT/LTFT; (2) cek pembacaan suhu ECT; (3) periksa kebocoran eksternal saluran; (4) ukur tekanan bahan bakar dan nilai kalibrasi sensor MAF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika kabel sensor oksigen memberikan tegangan rendah palsu (0,1 V terus-menerus), ECU mengira mesin kurus lalu terus menambah bahan bakar hingga LTFT mencapai +25% dan knalpot berbau bensin. Latihan: mengapa tekanan ban rendah dan rem macet tetap harus diperiksa sebelum menyalahkan sistem injeksi?</p>
  <h4>Batas Cakupan</h4><p>Faktor gaya berkendara dan aerodinamika kendaraan di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok pemecahan masalah sistem suplai. Sumber: Bosch Automotive Handbook (2018) OBD-II Fuel Trim; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan mutu bahan bakar tanpa mengaudit data sensor suhu dan koreksi <em>fuel trim</em>.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Pohon Keputusan Diagnostik Cepat</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh gejala di Bab 14 ke dalam alur keputusan terstruktur siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengikuti lima pertanyaan pemilah awal untuk mempersempit sumber gangguan dalam waktu singkat.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah 1: cek riwayat perbaikan terakhir dan kondisi bahan bakar (salah isi BBM/air).</li><li>Langkah 2: baca kode kesalahan (DTC) dan data <em>freeze frame</em>.</li><li>Langkah 3: verifikasi tekanan suplai dan keutuhan sinyal RPM/CKP.</li><li>Langkah 4: audit <em>fuel trim</em> dan keseimbangan silinder.</li><li>Langkah 5: lakukan uji komponen spesifik sebelum mengganti suku cadang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>DTC (<em>Diagnostic Trouble Code</em>), <em>freeze frame</em>, uji isolasi akar masalah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prinsip eliminasi berbasis data ukur: setiap penggantian komponen wajib didukung minimal satu hasil uji yang menyimpang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila mobil tiba-tiba mati setelah mengisi bahan bakar, cek sampel bahan bakar (potensi tercampur air atau salah bensin/solar) terlebih dahulu sebelum mengganti sensor atau injektor. Latihan: susun urutan 4 langkah uji untuk kasus mesin PFI dengan kode P0171 dan P0174 serentak.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan manual bengkel resmi pabrikan kendaraan.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan praktik menuju studi kasus di Bab 17. Sumber: Bosch Automotive Handbook (2018) OBD-II Fuel Trim; Heywood (2018) Ch. 7.</p>
  <h4>Kesalahan umum</h4><p>Mengganti suku cadang secara tebak-tebakan (<em>parts cannon</em>) tanpa menyimpan data pembanding awal.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Retrofit, Peningkatan Performa, dan Konversi Bahan Bakar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas rekayasa modifikasi sistem suplai bahan bakar secara aman untuk kenaikan daya atau perpindahan bahan bakar alternatif.</p>
  <details>
  <summary><h3>A. Menghitung Ulang Ukuran Injektor dan Pompa untuk Kenaikan Daya</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan kapasitas aliran saat mesin mengalami modifikasi turbo atau peningkatan efisiensi volumetrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peningkatan debit pompa dan injektor yang dibutuhkan beserta margin keselamatan.</p>
  <h4>Poin bahasan</h4><ul><li>Kenaikan daya sebesar <em>k</em>% menuntut kenaikan kapasitas bahan bakar minimal <em>k</em>% (lebih tinggi bila rasio BSFC naik).</li><li>Selalu pertahankan margin <em>DC</em> maksimum 80&ndash;85% pada daya target.</li><li>Pastikan pompa bahan bakar juga memiliki cadangan debit minimal 20% di atas total seluruh injektor pada tekanan kerja puncak.</li><li>Periksa kecukupan kabel daya listrik (<em>rewire</em>) pompa bila arus motor naik tajam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Headroom</em> pompa/injektor, <em>boost-referenced pressure</em>, batas <em>DC</em> 80%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung total aliran semua injektor pada 100% beban: <em>Q</em><sub>tot</sub> = <em>n</em><sub>sil</sub> &middot; <em>Q</em><sub>inj</sub> &middot; 60 / 1.000 (L/jam), lalu pastikan kapasitas pompa melampaui angka tersebut pada tekanan tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 4 injektor 440 cm<sup>3</sup>/min mengalirkan maksimum 105,6 L/jam pada tekanan 3 bar; pada mesin turbo <em>boost</em> 1 bar (<em>p</em><sub>rail</sub> = 4 bar), kapasitas pompa wajib diuji pada 4 bar agar tidak jatuh. Latihan: hitung ukuran injektor minimum untuk 4-silinder 200 kW dengan <em>BSFC</em> = 280 g/kWh dan <em>DC</em> = 80%.</p>
  <h4>Batas Cakupan</h4><p>Modifikasi emisi jalan raya wajib mematuhi hukum dan regulasi keselamatan setempat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan ulang rumus <em>sizing</em> Bab 7C pada skenario peningkatan performa. Sumber: Delphi Technologies GDi 350 bar; ESDM (2025) Mandatori B40.</p>
  <h4>Kesalahan umum</h4><p>Memasang injektor sangat besar tanpa memperbarui pompa, kabel daya, dan peta <em>dead time</em> di ECU.</p>
  </details>
  <details>
  <summary><h3>B. Konversi ke Bahan Bakar Etanol Tinggi (E85)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan perubahan perangkat keras dan perangkat lunak yang wajib disiapkan untuk E85.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan empat komponen yang wajib dinaikkan atau diperiksa saat beralih dari bensin ke E85.</p>
  <h4>Poin bahasan</h4><ul><li>Kebutuhan aliran volumetrik naik sekitar 30&ndash;45% dibanding bensin (akibat <em>LHV</em><sub>vol</sub> lebih rendah).</li><li>Peningkatan kapasitas pompa, injektor, dan filter tahan alkohol.</li><li>Penggantian seluruh selang non-FKM/PTFE untuk mencegah pembengkakan dan kebocoran.</li><li>Penyetelan ulang pengayaan start dingin dan peta pengapian ECU.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E85, kompatibilitas alkohol, <em>stoichiometric scaling</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan data sifat bahan bakar dari Buku 14 Bab 17A untuk menghitung faktor skala aliran volumetrik tepat sesuai komposisi aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika mesin bensin 150 kW memakai injektor 300 cm<sup>3</sup>/min (<em>DC</em> = 80%), konversi ke E85 membutuhkan sekitar 300 &times; 1,40 = 420 cm<sup>3</sup>/min agar <em>DC</em> tetap aman. Latihan: mengapa filter bahan bakar sering cepat kotor beberapa minggu pertama setelah konversi mobil lama ke E85?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sertifikasi uji tipe kendaraan <em>flex-fuel</em> pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 14 Bab 17A dengan pelaksanaan rekayasa Buku 15. Sumber: Delphi Technologies GDi 350 bar; ESDM (2025) Mandatori B40.</p>
  <h4>Kesalahan umum</h4><p>Hanya menaikkan tekanan rail secara ekstrem untuk mengejar aliran E85 tanpa mengganti injektor atau pompa yang terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>C. Peralihan ke Biodiesel B35/B40 dan Perlindungan Sistem Diesel</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan filter, selang, dan jadwal pemeliharaan untuk pengoperasian andal dengan mandatori biodiesel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar periksa kesiapan armada diesel sebelum beroperasi penuh pada B40.</p>
  <h4>Poin bahasan</h4><ul><li>Kenaikan viskositas dan sifat higroskopis FAME mempercepat kebutuhan pemeliharaan <em>water separator</em>.</li><li>Penggantian selang karet alam/NBR lawas menjadi FKM/PTFE pada kendaraan generasi lama.</li><li>Stok bahan bakar jangka panjang perlu dikelola rotasinya (<em>FIFO</em>) untuk mencegah oksidasi.</li><li>Pemantauan lebih rapat terhadap pengenceran oli dan endapan filter.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Mandatori B40, manajemen rotasi stok <em>FIFO</em>, pemisahan air.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rencanakan pemendekan interval penggantian filter solar sementara pada masa transisi awal karena sifat pelarut ringan biodiesel meluruhkan kerak lama di dalam tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: armada truk yang beralih dari B0 ke B35/B40 sering mengalami sumbatan filter dini pada 1.000 km pertama bukan karena mutu FAME buruk, melainkan kerak tangki tua yang terangkat. Latihan: sebutkan tiga komponen saluran bahan bakar yang wajib diinspeksi sebelum menggunakan B40 pada genset lama.</p>
  <h4>Batas Cakupan</h4><p>Spesifikasi mutu B35/B40 merujuk pada regulasi resmi ESDM di Buku 14 Bab 5C.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kesiapan sistem suplai dengan transisi energi nasional. Sumber: Delphi Technologies GDi 350 bar; ESDM (2025) Mandatori B40.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembuangan air harian dari <em>water separator</em> pada tangki penyimpanan di iklim tropis lembap.</p>
  </details>
  <details>
  <summary><h3>D. Penerapan ECU Programmable (Standalone) dan Kalibrasi Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip dasar pemetaan tabel <em>Volumetric Efficiency</em> (VE) dan koreksi waktu buka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan urutan aman kalibrasi awal sistem injeksi elektronik yang dapat diprogram.</p>
  <h4>Poin bahasan</h4><ul><li>Validasi mekanis dan sensor sebelum menghidupkan mesin (cek sinyal CKP, CMP, TPS, ECT, tekanan rail).</li><li>Masukkan parameter dasar injektor (debit statis dan tabel <em>dead time</em> terhadap tegangan).</li><li>Setel nilai idle dasar dan aktifkan pengaman (batas RPM, batas suhu, koreksi <em>lean cut</em>).</li><li>Lakukan pemetaan tabel VE dari beban rendah menuju beban tinggi secara bertahap dengan sensor UEGO.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Standalone ECU</em>, peta VE (<em>Volumetric Efficiency</em>), <em>fuel map</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan melakukan penyetelan beban penuh tanpa pemantauan sensor wideband UEGO dan pemantau ketuk (<em>knock monitor</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggunaan peta berbasis VE mempermudah pergantian ukuran injektor tanpa harus menulis ulang seluruh tabel bahan bakar dari nol. Latihan: mengapa pemetaan bahan bakar harus dilakukan dalam mode <em>open-loop</em> terlebih dahulu sebelum mengaktifkan <em>closed-loop</em>?</p>
  <h4>Batas Cakupan</h4><p>Pemetaan sudut pengapian MBT rinci dibahas pada konteks pembakaran Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi sensor (Bab 6), injektor (Bab 7), dan kontrol (Bab 10). Sumber: Delphi Technologies GDi 350 bar; ESDM (2025) Mandatori B40.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalin peta bahan bakar mesin lain tanpa menyesuaikan ukuran injektor, tekanan rail, dan rasio kompresi.</p>
  </details>
  <details>
  <summary><h3>E. Batas Etika, Legalitas Emisi, dan Keselamatan Modifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan tanggung jawab insinyur terhadap keamanan jalan raya dan lingkungan saat memodifikasi sistem suplai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan batasan keselamatan dan kepatuhan regulasi yang tidak boleh dilanggar pada retrofit.</p>
  <h4>Poin bahasan</h4><ul><li>Dilarang melepas atau mematikan fitur keselamatan darurat (<em>inertia switch</em>, katup relief, pelindung panas).</li><li>Dilarang membuang sistem EVAP terbuka ke udara pada kendaraan harian.</li><li>Pastikan setiap modifikasi tekanan tinggi lulus uji kebocoran sebelum jalan.</li><li>Pahami ketentuan uji emisi lokal dan status legalitas kendaraan jalan raya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan emisi, uji kebocoran statis/dinamis, keselamatan publik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prinsip <em>fail-safe</em>: apabila kabel sensor penting terputus saat modifikasi, ECU harus mundur ke mode aman, bukan memperkurus campuran di beban penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memotong pipa balik EVAP dan membiarkannya terbuka di ruang mesin tidak hanya melanggar aturan emisi tetapi juga membawa uap mudah menyala tepat di dekat alternator atau knalpot. Latihan: sebutkan dua pemeriksaan keselamatan wajib setelah selesai memodifikasi sistem bahan bakar.</p>
  <h4>Batas Cakupan</h4><p>Ketentuan hukum lalu lintas dan emisi mengikuti peraturan negara/wilayah masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan mengantar ke studi integrasi Bab 16&ndash;18. Sumber: Delphi Technologies GDi 350 bar; ESDM (2025) Mandatori B40.</p>
  <h4>Kesalahan umum</h4><p>Mengutamakan tenaga puncak semata dengan mengorbankan margin keselamatan selang, tekanan, dan fitur pemutus darurat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Pemeliharaan Preventif dan Umur Pakai Sistem Suplai</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum jadwal pemeriksaan berkala, pencegahan deposit injektor, serta perlindungan sistem dari bahan bakar berkualitas rendah.</p>
  <details>
  <summary><h3>A. Jadwal Perawatan Filter, Pompa, dan Pemisah Air</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan rutinitas inspeksi berbasis waktu dan jarak tempuh untuk mencegah kerusakan berantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun jadwal perawatan preventif dasar untuk sistem bensin (PFI/GDI) dan diesel (CRS).</p>
  <h4>Poin bahasan</h4><ul><li>Penggantian filter udara mencegah kontaminasi sensor MAF dan penurunan aliran udara.</li><li>Penggantian filter bensin/solar sesuai interval pabrikan (lebih cepat di area berisiko BBM kotor).</li><li>Pembuangan air dasar <em>water separator</em> diesel secara rutin (harian/mingguan untuk armada berat).</li><li>Pengecekan visual retak selang, rembesan klem, dan kondisi tutup tangki EVAP.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Preventive maintenance</em>, <em>drain interval</em>, inspeksi visual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat setiap penggantian filter dan tanggal/km dalam buku log armada agar anomali penurunan umur filter cepat terdeteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: biaya satu kali ganti filter solar halus jauh lebih kecil dari 1% biaya penggantian satu set injektor dan pompa common-rail yang rusak akibat kotoran. Latihan: mengapa mengganti tutup tangki bensin yang karetnya sudah retak dapat memicu lampu peringatan mesin (<em>check engine</em>)?</p>
  <h4>Batas Cakupan</h4><p>Interval kilometer spesifik mengikuti rekomendasi resmi pabrikan kendaraan.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan jangka panjang seluruh subsistem Bab 4&ndash;9. Sumber: Bosch Automotive Handbook (2018) Maintenance; Heywood (2018) Ch. 7 &amp; Ch. 10.</p>
  <h4>Kesalahan umum</h4><p>Menunggu sampai filter bahan bakar benar-benar mampat dan mesin mogok baru melakukan penggantian.</p>
  </details>
  <details>
  <summary><h3>B. Pencegahan Deposit Ujung Injektor dan Katup Masuk</h3></summary>
  <p><strong>Catatan:</strong> Mengelola kebersihan sistem suplai pada mesin modern yang bekerja pada suhu dan tekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan metode pencegahan deposit yang efektif untuk PFI versus GDI.</p>
  <h4>Poin bahasan</h4><ul><li>Bensin berkualitas baik beraditif deterjen efektif menjaga kebersihan ujung injektor PFI dan katup masuk.</li><li>Pada GDI, deterjen tangki membantu menjaga lubang nosel dalam silinder tetapi tidak membersihkan bagian belakang katup masuk.</li><li>Metode pembersihan mekanis lembut (mis. <em>walnut blasting</em>) sering dipakai untuk mengatasi IVD tebal pada GDI.</li><li>Pada diesel, aditif deterjen mencegah <em>Internal Diesel Injector Deposits</em> (IDID).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>IDID, IVD, deterjen bahan bakar, <em>walnut blasting</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi gejala dini: perhatikan kenaikan bertahap <em>long-term fuel trim</em> positif atau penurunan kehalusan idle sebagai indikator awal penyumbatan nosel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembersihan deposit katup masuk GDI yang terlalu tebal memulihkan aliran udara masuk dan kestabilan idle pada kendaraan berjarak tempuh tinggi. Latihan: mengapa kualitas oli mesin juga berperan terhadap laju pembentukan deposit katup masuk GDI?</p>
  <h4>Batas Cakupan</h4><p>Tidak mempromosikan merek aditif dagang tertentu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan tantangan GDI Bab 8D. Sumber: Bosch Automotive Handbook (2018) Maintenance; Heywood (2018) Ch. 7 &amp; Ch. 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pelarut keras berlebihan di tangki yang berisiko merusak lapisan pelindung segel pompa atau sensor level.</p>
  </details>
  <details>
  <summary><h3>C. Perlindungan Penyimpanan Jangka Panjang Kendaraan dan Genset</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan bahan bakar diam, pembentukan gum, dan korosi tangki saat mesin jarang beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan prosedur pengawetan sistem bahan bakar untuk penyimpanan di atas 3&ndash;6 bulan.</p>
  <h4>Poin bahasan</h4><ul><li>Bensin teroksidasi membentuk gum yang menyumbat <em>pilot jet</em> karburator atau ujung injektor.</li><li>Penambahan stabilisator bahan bakar atau mengeringkan ruang pelampung karburator sebelum simpan lama.</li><li>Pengisian penuh tangki baja meminimalkan ruang udara lembap yang memicu kondensasi air dan karat.</li><li>Pengoperasian berkala mesin genset di bawah beban menjaga kelenturan segel dan sirkulasi bahan bakar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Fuel stabilizer</em>, oksidasi gum, kondensasi tangki, <em>exercise run</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa simpan: tambahkan stabilisator, jalankan mesin 10&ndash;15 menit agar bahan bakar terawetkan mengisi seluruh rail dan injektor, lalu simpan di ruang teduh berventilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin genset darurat yang memakai B35/B40 dan hanya menyala setahun sekali rentan mengalami pertumbuhan mikroba serta penyumbatan filter tepat saat listrik padam. Latihan: sebutkan perbedaan perawatan simpan lama antara mesin karburator dan mesin injeksi.</p>
  <h4>Batas Cakupan</h4><p>Standar pengawetan armada militer/maritim berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas penyimpanan Buku 14 Bab 4C &amp; 5D ke praktik perawatan. Sumber: Bosch Automotive Handbook (2018) Maintenance; Heywood (2018) Ch. 7 &amp; Ch. 10.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tangki baja setengah kosong berisi bensin lama selama lebih dari satu tahun di lingkungan lembap.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Kesalahan Pengisian Bahan Bakar (Misfueling) dan Prosedur Penanganan</h3></summary>
  <p><strong>Catatan:</strong> Menangani insiden terisinya bensin ke tangki diesel atau sebaliknya sebelum kerusakan meluas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan tindakan darurat yang benar saat terjadi salah isi bahan bakar.</p>
  <h4>Poin bahasan</h4><ul><li>Bensin di mesin diesel (sangat berbahaya): bensin merusak lubrisitas pompa common-rail dan mudah meledak liar.</li><li>Solar di mesin bensin: mengotori busi, menyumbat injektor, dan menimbulkan asap putih tebal.</li><li>Aturan emas: JANGAN nyalakan mesin atau putar kunci ke posisi ON (mengaktifkan pompa elektrik) begitu disadari.</li><li>Penanganan wajib: kuras tangki, bersihkan seluruh saluran, ganti filter, dan bilas sebelum menghidupkan kembali.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Misfueling</em>, kuras tangki (<em>tank drain</em>), bilas saluran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika mesin sudah telanjur menyala saat salah isi bensin ke diesel common-rail, seluruh sistem tekanan tinggi termasuk pompa, rail, dan injektor wajib diperiksa terhadap serpihan logam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hanya dengan memutar kunci kontak ke ON pada mobil modern, pompa dalam tangki sudah mendorong bensin tercampur ke seluruh pipa dan filter dalam hitungan detik. Latihan: mengapa salah isi bensin ke mesin diesel common-rail umumnya jauh lebih merusak daripada solar ke mesin bensin?</p>
  <h4>Batas Cakupan</h4><p>Klaim asuransi/garansi di luar cakupan teknis.</p>
  <h4>Keterkaitan</h4><p>Menegaskan peran lubrisitas solar dari Buku 14 Bab 5A. Sumber: Bosch Automotive Handbook (2018) Maintenance; Heywood (2018) Ch. 7 &amp; Ch. 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghabiskan bensin salah isi dengan mengencerkan solar sedikit demi sedikit pada mesin common-rail modern.</p>
  </details>
  <details>
  <summary><h3>E. Audit Umur Komponen Kritis dan Pengelolaan Suku Cadang</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tanda-tanda keausan alami pada pompa, regulator, sensor oksigen, dan selang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprioritaskan suku cadang berkualitas OEM/setara pada komponen berisiko tinggi.</p>
  <h4>Poin bahasan</h4><ul><li>Sensor oksigen menua (respons switching melambat) setelah pemakaian panjang, menurunkan akurasi <em>closed-loop</em>.</li><li>Sikat dan bantalan pompa bensin dalam tangki aus seiring jam kerja.</li><li>Selang bahan bakar luar yang terkena panas mesin mulai mengeras dan retak halus (<em>dry rot</em>).</li><li>Penggunaan suku cadang tiruan berpresisi rendah pada injektor/sensor tekanan berisiko merusak mesin.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Sluggish O2 sensor</em>, <em>dry rot</em>, suku cadang OEM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi tahunan kondisi fleksibilitas selang dan kecepatan respons grafik tegangan sensor oksigen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor oksigen yang sudah lambat masih belum memicu lampu <em>check engine</em>, tetapi membuat ayunan AFR lebih lebar sehingga konsumsi bahan bakar membengkak 5&ndash;10%. Latihan: sebutkan dua alasan mengapa filter solar common-rail tidak boleh dipilih semata dari harga termurah.</p>
  <h4>Batas Cakupan</h4><p>Manajemen inventori bengkel komersial di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan mengantar ke empat studi kasus desain &amp; diagnostik Bab 17. Sumber: Bosch Automotive Handbook (2018) Maintenance; Heywood (2018) Ch. 7 &amp; Ch. 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan retak rambut di lapisan luar selang bahan bakar hanya karena belum terlihat menetes.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Studi Kasus Terpadu: Perancangan dan Audit Sistem Suplai</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan perhitungan debit, ukuran injektor, tekanan rail, sensor, dan pohon diagnostik pada empat skenario nyata.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Perancangan Ulang Sistem PFI 4-Silinder 120 kW</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitas pompa, diameter pipa, ukuran injektor, dan duty cycle untuk mesin penumpang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan seluruh spesifikasi komponen suplai dari data target daya dan BSFC.</p>
  <h4>Poin bahasan</h4><ul><li>Target: 4-silinder, 4-langkah, 120 kW pada 6.000 rpm, BSFC puncak 260 g/kWh, bensin <em>&rho;</em> = 0,74 kg/L.</li><li>Kebutuhan aliran per silinder: 175,7 cm<sup>3</sup>/min (total 42,2 L/jam).</li><li>Dengan batas <em>DC</em> 80%, ukuran injektor minimum = 219,6 cm<sup>3</sup>/min (pilih rating standar ~240&ndash;250 cm<sup>3</sup>/min pada 3 bar).</li><li>Cek kapasitas pompa (margin &ge; 25%) dan kecepatan pipa 8 mm.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>BSFC</em> = 260 g/kWh, <em>DC</em><sub>max</sub> = 80%, rating 240&ndash;250 cm<sup>3</sup>/min.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ulangi perhitungan bila <em>p</em><sub>rail</sub> dinaikkan dari 3 bar ke 4 bar dengan rumus akar kuadrat Bab 2B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil: dengan injektor 250 cm<sup>3</sup>/min pada 3 bar, waktu siklus 20,0 ms, dan aliran butuh 175,7 cm<sup>3</sup>/min, <em>DC</em> aktual = (175,7/250) = 70,3% (&approx; 14,1 ms efektif, masih sangat aman). Latihan: verifikasi berapa <em>DC</em> bila daya dinaikkan menjadi 145 kW pada injektor 250 cm<sup>3</sup>/min.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan efisiensi distribusi antar silinder seragam dan <em>t</em><sub>dead</sub> terkompensasi.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1, 2, 5, 7, dan 12 dalam satu proyek perancangan. Sumber: Heywood (2018) Ch. 7 &amp; Ch. 10; Bosch Mobility CRS3-25.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi total aliran dengan jumlah silinder saat menentukan ukuran masing-masing injektor.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Komparasi Sistem GDI vs PFI pada Mesin Turbo Kecil</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keuntungan termodinamika, kompleksitas, dan emisi pada arsitektur modern <em>downsizing</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel trade-off antara PFI 3,5 bar dan GDI 350 bar.</p>
  <h4>Poin bahasan</h4><ul><li>PFI: biaya rendah, katup masuk bersih, risiko partikulat rendah, namun rentan ketuk pada rasio kompresi tinggi.</li><li>GDI: pendinginan muatan kuat, rasio kompresi lebih tinggi, torsi rendah kuat, tetapi butuh HPFP, GPF, dan perhatian pada IVD.</li><li>Daya parasitik pompa GDI jauh lebih besar daripada pompa tangki PFI.</li><li>Solusi kompromi: <em>dual-injection</em> (PFI+GDI) pada mesin generasi terbaru.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Downsizing</em>, <em>charge cooling</em>, HPFP 350 bar, GPF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan lima parameter: tekanan kerja, konsumsi daya pompa, deposit katup, emisi PN, dan biaya servis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peralihan ke 350 bar pada GDI membantu menekan jumlah partikulat (PN) melalui atomisasi lebih halus dan waktu penguapan lebih singkat dibanding generasi 200 bar. Latihan: sebutkan kondisi operasi di mana sistem <em>dual-injection</em> mengaktifkan PFI vs GDI.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci simulasi biaya manufaktur lini produksi.</p>
  <h4>Keterkaitan</h4><p>Merangkum perbandingan Bab 7 dan Bab 8. Sumber: Heywood (2018) Ch. 7 &amp; Ch. 10; Bosch Mobility CRS3-25.</p>
  <h4>Kesalahan umum</h4><p>Menilai GDI lebih unggul mutlak tanpa memperhitungkan biaya HPFP, sensor tekanan tinggi, dan filter GPF.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Diagnosis Gagal Start Dingin pada Diesel Common-Rail</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan alur investigasi sistematis dari data pemindai hingga uji balik injektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisolasi penyebab gagal start dingin berdasarkan urutan bukti kuantitatif.</p>
  <h4>Poin bahasan</h4><ul><li>Gejala: mesin memutar normal saat starter pagi hari tetapi tidak mau menyala (tidak ada asap di knalpot).</li><li>Data pemindai: putaran <em>cranking</em> = 240 rpm (sehat), suhu ECT sesuai ruang, tetapi tekanan rail hanya 110 bar (target &ge; 250 bar).</li><li>Pemeriksaan lanjutan: filter solar bersih dan pompa primer bekerja, namun uji <em>back-leak</em> menunjukkan injektor 2 bocor berat.</li><li>Tindakan: ganti injektor 2, masukkan kode IMA/QR baru, lalu verifikasi tekanan start naik ke &gt; 300 bar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Cranking rail pressure</em>, <em>back-leak</em>, kode IMA/QR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa syarat minimum <em>cranking RPM</em> dan pasokan tekanan rendah sebelum mendakwa injektor atau pompa HP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: banyak ECU diesel modern sengaja menahan pulsa injektor sama sekali hingga tekanan rail melampaui ambang ~200&ndash;250 bar sehingga tidak ada asap keluar saat kegagalan tekanan. Latihan: mengapa adanya asap putih tebal saat start gagal menunjukkan pola masalah berbeda dari tidak ada asap?</p>
  <h4>Batas Cakupan</h4><p>Berdasarkan skenario kasus umum; nilai tekanan ambang spesifik mengikuti manual pabrikan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5D, 9C, 9E, 13C, dan 14A. Sumber: Heywood (2018) Ch. 7 &amp; Ch. 10; Bosch Mobility CRS3-25.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti pompa tekanan tinggi sebelum melakukan uji <em>back-leak</em> injektor.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Audit Kode P0171 (System Too Lean) dengan STFT/LTFT</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perubahan nilai trim pada tiga titik operasi untuk membedakan kebocoran udara dari masalah suplai bensin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan akar masalah paling mungkin dari tabel data pemindai OBD-II.</p>
  <h4>Poin bahasan</h4><ul><li>Skenario A: idle LTFT +20% / STFT +3%; pada 2.500 rpm LTFT +2% / STFT +1% &rarr; kebocoran udara di hilir MAF.</li><li>Skenario B: idle LTFT +18% / STFT +2%; pada 2.500 rpm LTFT +19% / STFT +4% &rarr; tekanan bahan bakar rendah, filter mampat, atau MAF terbaca rendah.</li><li>Uji pendukung: bandingkan pembacaan tekanan rail dinamis dan lakukan <em>smoke test</em> intake.</li><li>Verifikasi akhir: setelah perbaikan, reset memori adaptif lalu pastikan total trim kembali ke &plusmn;5%.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P0171, STFT/LTFT, uji beda putaran (<em>idle vs raised RPM</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan trim idle vs beban sebagai pemilah tercepat sebelum melakukan pembongkaran fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Skenario A, saat putaran naik ke 2.500 rpm total aliran udara masuk membesar berlipat ganda, sehingga proporsi kebocoran udara kecil menjadi tidak signifikan dan trim turun mendekati nol. Latihan: interpretasikan jika Skenario B juga terjadi hanya pada satu bank mesin V6 (Bank 1 saja).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup diagnosis kode kesalahan sistem pengapian atau misfire mekanis.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 6A, 10C, 13A, dan 14B. Sumber: Heywood (2018) Ch. 7 &amp; Ch. 10; Bosch Mobility CRS3-25.</p>
  <h4>Kesalahan umum</h4><p>Menghapus kode P0171 dengan pemindai tanpa memperbaiki sumber masalah sehingga kode muncul kembali.</p>
  </details>
  <details>
  <summary><h3>E. Bank Latihan Perhitungan &amp; Diagnostik Berjenjang</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan paket soal latihan mandiri dari tingkat dasar hingga analisis rekayasa terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji penguasaan rumus orifis, sizing injektor, <em>pulse width</em>, dan pembacaan trim.</p>
  <h4>Poin bahasan</h4><ul><li>Dasar: vakum Venturi Bernoulli, konversi debit akar tekanan, dan identifikasi urutan komponen.</li><li>Menengah: perhitungan <em>duty cycle</em>, <em>dead time</em>, kecepatan pipa, dan kode IMA/QR.</li><li>Lanjutan: desain ulang sistem untuk konversi E85, interpretasi data rail CRS, dan audit STFT/LTFT.</li><li>Kewajiban mencantumkan satuan dan memeriksa batas keselamatan fisik di setiap jawaban.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rubrik: ketepatan rumus, satuan konsisten, analisis fisik, dan kesadaran keselamatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan minimal satu kasus dari kelompok karburator, PFI, GDI/CRS, dan gas sebelum menutup studi buku ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh soal terpadu: hitung debit injektor 300 cm<sup>3</sup>/min (pada 3 bar) saat tekanan turun menjadi 2,2 bar akibat filter mampat; diperoleh <em>Q</em><sub>2</sub> = 300&radic;(2,2/3) = 256,9 cm<sup>3</sup>/min (turun 14,4%). Latihan: berapa kenaikan persen STFT yang harus ditambahkan ECU untuk menjaga <em>&lambda;</em> = 1,00 pada kasus tersebut?</p>
  <h4>Batas Cakupan</h4><p>Kunci jawaban penuh disiapkan pada lampiran naskah buku jadi.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok aplikasi teknis sebelum Bab 18 (keselamatan &amp; transisi). Sumber: Heywood (2018) Ch. 7 &amp; Ch. 10; Bosch Mobility CRS3-25.</p>
  <h4>Kesalahan umum</h4><p>Melupakan batas keselamatan <em>DC</em> 80% atau tekanan kerja pipa saat merancang solusi akhir.</p>
  </details>
  <details>
  <summary><h3>F. Tabel Ringkas Parameter Operasi Sistem Suplai Bahan Bakar</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan acuan cepat perbandingan tekanan kerja, mode atomisasi, dan respons kontrol dari karburator hingga common-rail modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan empat generasi sistem suplai bahan bakar secara cepat untuk keperluan pemilihan desain maupun diagnostik awal.</p>
  <h4>Poin bahasan</h4><ul><li>Karburator konvensional: tekanan suplai pompa rendah (~0,2&ndash;0,5 bar), penakaran berbasis depresi Venturi tanpa umpan balik oksigen tertutup.</li><li>Injeksi port bensin (PFI): tekanan rel konstan ~3,0&ndash;4,0 bar (relatif ke manifold), kontrol durasi pulsa elektronik dengan koreksi sensor lambda.</li><li>Injeksi langsung bensin (GDI): tekanan rel tinggi ~200&ndash;350 bar pada generasi mutakhir, memungkinkan injeksi bertahap (<em>split injection</em>).</li><li>Diesel <em>common-rail</em> (CRI/CRS): tekanan rel sangat tinggi ~1.600&ndash;2.500 bar dengan aktuator solenoid atau piezo untuk injeksi pilot, utama, dan pasca.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang tekanan nominal (bar), atomisasi, <em>split injection</em>, kontrol loop tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel ringkas berikut sebagai titik awal pemeriksaan kesesuaian spesifikasi sebelum membaca manual servis pabrikan tertentu. Pastikan selalu membedakan tekanan diferensial (terhadap manifold) dan tekanan absolut/relatif terhadap atmosfer saat mengkalibrasi sensor tekanan bahan bakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pemeriksaan lapangan, pembacaan sensor tekanan rel 3,5 bar pada mesin PFI mengindikasikan kondisi normal, sedangkan nilai 3,5 bar pada rel GDI saat idle menandakan pompa tekanan tinggi gagal bekerja (karena seharusnya sekitar 40&ndash;80 bar saat idle dan hingga 200&ndash;350 bar pada beban tinggi). Latihan: tentukan mode sistem suplai jika buku manual mencantumkan tekanan uji rel 1.800 bar.</p>
  <h4>Batas Cakupan</h4><p>Angka rentang bersifat tipikal lintas pabrikan dan tidak menggantikan spesifikasi tepat kode mesin tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup sintesis perbandingan di Bab 17 sebelum beralih ke peta studi kasus dan tren masa depan di Bab 18. Sumber: Delphi Auto Parts GDi Systems (https://www.delphiautoparts.com/products-technologies/gasoline-fuel-systems/fuel-injection-system/gdi-systems); Bosch Mobility CRI2 (https://www.bosch-mobility.com/en/solutions/injectors/solenoid-valve-injector-cri2/). Sumber: Heywood (2018) Ch. 7 &amp; Ch. 10; Bosch Mobility CRS3-25.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan tekanan suplai pompa angkat tangki (~3&ndash;5 bar) dengan tekanan kerja rel tinggi GDI atau common-rail saat membaca diagram alir diagnostik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Keselamatan Tekanan Tinggi, Kepatuhan, dan Transisi ke Buku 16</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menegaskan protokol keselamatan kerja sistem bertekanan ekstrem dan menyiapkan transisi menuju analisis pembakaran serta knocking.</p>
  <details>
  <summary><h3>A. Protokol Keselamatan Sistem Tekanan Ekstrem (GDI &amp; Common-Rail)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah cedera injeksi tekanan tinggi yang dapat berakibat fatal atau amputasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan empat aturan keselamatan mutlak saat bekerja pada saluran 200&ndash;2.500 bar.</p>
  <h4>Poin bahasan</h4><ul><li>Gunakan selalu kacamata pelindung dan sarung tangan tahan tusukan saat inspeksi.</li><li>Tunggu waktu pelepasan tekanan pasca-matikan mesin dan pantau nilai sensor RPS hingga aman sebelum melepas pipa.</li><li>Jangan pernah mencari kebocoran memakai jari tangan; gunakan selembar karton keras.</li><li>Bila terjadi cedera tembus kulit akibat semprotan bahan bakar tekanan tinggi, segera bawa ke instalasi gawat darurat medis (bukan luka biasa).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>High-pressure injection injury</em>, pelepasan tekanan (<em>depressurization</em>), karton uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa wajib pra-servis: (1) matikan mesin dan lepas kunci; (2) verifikasi pembacaan RPS &approx; 0 bar; (3) bungkus sambungan dengan kain bersih saat mengendurkan mur perlahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jet solar pada 2.000 bar mampu menembus kulit dan sarung tangan kain biasa dalam sekejap meskipun tidak terasa sakit tajam di menit pertama, berisiko menyebabkan nekrosis jaringan berat. Latihan: sebutkan tiga hal yang tidak boleh dilakukan saat memeriksa rembesan pipa common-rail aktif.</p>
  <h4>Batas Cakupan</h4><p>Penanganan medis darurat berada di luar lingkup teknik; segera rujuk tenaga medis profesional.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan bahaya kebakaran dari Buku 14 Bab 18A. Sumber: NFPA 30; Bosch Mobility CRS3 Safety; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Mengendurkan mur pipa common-rail untuk melihat apakah solar menyemprot kuat saat mesin diputar starter.</p>
  </details>
  <details>
  <summary><h3>B. Keselamatan Kelistrikan Tegangan Pulsa Tinggi dan Kebakaran Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Melindungi teknisi dari kejutan pulsa injektor piezo/GDI serta percikan api di sekitar uap bahan bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan prosedur isolasi listrik dan penempatan APAR saat servis saluran bahan bakar.</p>
  <h4>Poin bahasan</h4><ul><li>Lepas terminal negatif aki sebelum membongkar pompa dalam tangki atau konektor injektor GDI/piezo.</li><li>Jangan menyentuh pin injektor piezo bertegangan ~100&ndash;200 V saat mesin hidup.</li><li>Singkirkan lampu kerja pijar panas dan sumber percikan listrik dari area tangki terbuka.</li><li>Sediakan APAR kelas B (CO<sub>2</sub> atau bubuk kimia kering) dalam jangkauan langsung.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Isolasi aki, tegangan piezo (~100&ndash;200 V), APAR kelas B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur standar: selalu lakukan pembumian (<em>bonding</em>) dan siapkan penampung tumpahan saat menurunkan tangki bahan bakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggunakan pompa transfer listrik tidak anti-ledak (<em>non-explosion proof</em>) untuk menguras tangki bensin berisiko memicu ledakan seketika akibat percikan sikat motor. Latihan: sebutkan dua alasan mengapa terminal negatif aki wajib dilepas sebelum mengganti pompa bensin dalam tangki.</p>
  <h4>Batas Cakupan</h4><p>Mengacu pada praktik K3 bengkel otomotif umum; selalu patuhi SOP lokal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keselamatan elektrik Bab 8E dan 9C dengan keselamatan bengkel. Sumber: NFPA 30; Bosch Mobility CRS3 Safety; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menyambung atau melepas soket injektor piezo dalam kondisi mesin hidup.</p>
  </details>
  <details>
  <summary><h3>C. Penanganan Bahan Bakar Gas Bertekanan (LPG/CNG) di Ruang Servis</h3></summary>
  <p><strong>Catatan:</strong> Mencegah akumulasi gas mudah terbakar di lantai bengkel (LPG) atau langit-langit (CNG).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan strategi ventilasi darurat berdasarkan densitas uap LPG versus CNG.</p>
  <h4>Poin bahasan</h4><ul><li>Uap LPG lebih berat dari udara sehingga menumpuk di lantai dan lubang servis (<em>pit</em>).</li><li>Gas CNG (metana) lebih ringan dari udara sehingga naik dan mengumpul di bawah atap tertutup.</li><li>Selalu tutup katup manual tabung sebelum membuka regulator atau filter gas.</li><li>Gunakan detektor gas portabel atau larutan air sabun khusus untuk mencari kebocoran.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Densitas relatif uap, ventilasi bawah (LPG) vs atas (CNG), <em>PRD</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kebocoran pasca-servis wajib dilakukan di seluruh sambungan yang sempat dibuka sebelum kendaraan diserahkan ke pengguna.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang bengkel dengan ventilasi plafon baik tetap berbahaya bagi kebocoran LPG bila memiliki lubang kerja bawah lantai (<em>pit</em>) tanpa kipas pembuang dasar. Latihan: jelaskan perbedaan lokasi pemasangan sensor detektor gas untuk bengkel LPG dan bengkel CNG.</p>
  <h4>Batas Cakupan</h4><p>Persyaratan perizinan fasilitas SPBG dan bengkel konversi mengikuti standar otoritas nasional.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan regulator gas Bab 11. Sumber: NFPA 30; Bosch Mobility CRS3 Safety; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan perilaku sebaran kebocoran CNG dengan LPG di dalam ruangan tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Pengelolaan Limbah Filter, Bahan Bakar Bekas, dan Dokumentasi Servis</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kepatuhan lingkungan bengkel dan keterlacakan riwayat perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelola limbah B3 bahan bakar dan mendokumentasikan parameter kunci pasca-servis.</p>
  <h4>Poin bahasan</h4><ul><li>Filter bensin/solar bekas dan kain terkontaminasi wajib dikumpulkan sebagai limbah B3.</li><li>Dilarang menuang sisa bensin atau solar kurasan ke saluran air tanah.</li><li>Dokumentasi wajib: nomor kode IMA/QR, tekanan rail terukur, nilai STFT/LTFT akhir, dan tanggal ganti filter.</li><li>Keterlacakan data memudahkan diagnosis bila masalah serupa muncul kembali.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Limbah B3, riwayat servis tertelusur, dokumentasi uji pasca-perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lampirkan cetakan/ringkasan pembacaan data langsung terakhir (tekanan rail, trim, dan status bebas DTC) pada setiap laporan penyelesaian servis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencatat nilai <em>back-leak</em> dasar (mis. 8&ndash;10 mL per 3 menit) pada armada baru memberi tolok ukur pembanding yang sangat berguna 100.000 km kemudian. Latihan: daftarkan empat item dokumentasi wajib setelah mengganti injektor common-rail.</p>
  <h4>Batas Cakupan</h4><p>Regulasi pengelolaan limbah B3 mengikuti perundang-undangan lingkungan hidup yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan tata kelola data dengan Buku 14 Bab 18D. Sumber: NFPA 30; Bosch Mobility CRS3 Safety; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan kendaraan pasca-servis tanpa merekam verifikasi tekanan, uji kebocoran, dan nilai <em>fuel trim</em>.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kesiapan Produksi dan Transisi ke Buku 16</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 15 dengan jembatan konseptual menuju dinamika pembakaran dalam silinder, detonasi, dan emisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bagaimana mutu semprotan dan akurasi penakaran Buku 15 memengaruhi pembakaran dan <em>knocking</em> di Buku 16.</p>
  <h4>Poin bahasan</h4><ul><li>Rekapitulasi kompetensi: Venturi, orifis, karburator, pompa, filtrasi, sensor, PFI, GDI, CRS, kontrol ECU, dan LPG/CNG.</li><li>Luaran Buku 15 ke Buku 16: waktu injeksi, distribusi droplet SMD, strategi <em>pilot/split injection</em>, dan akurasi <em>&lambda;</em>.</li><li>Kesalahan suplai (terlalu kurus atau <em>wall impingement</em>) merupakan pemicu langsung fenomena abnormal di Buku 16.</li><li>Peta seri Motor Bakar: Buku 13 (Siklus) &rarr; Buku 14 (Bahan Bakar) &rarr; Buku 15 (Sistem Suplai) &rarr; Buku 16 (Pembakaran &amp; Knocking).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Transisi Buku 15 &rarr; Buku 16, rantai perancangan motor bakar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit akhir kesiapan: pastikan pembaca mampu menghitung debit orifis akar tekanan, memilih ukuran injektor aman (<em>DC</em> &le; 80%), membedakan PFI/GDI/CRS, dan membaca pola STFT/LTFT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh keterkaitan transisi: pada Buku 16, injeksi <em>split</em> GDI 350 bar dari Buku 15 dimanfaatkan untuk menurunkan suhu titik panas ruang bakar dan mengurangi risiko detonasi (<em>knocking</em>) serta pra-penyalaan (LSPI). Latihan: sebutkan dua parameter suplai bahan bakar dari Buku 15 yang secara langsung memengaruhi waktu tunda penyalaan mesin diesel di Buku 16.</p>
  <h4>Batas Cakupan</h4><p>Analisis kinetika pembakaran, gelombang tekanan knocking, dan propagasi api dibahas penuh di Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh 18 bab Buku 15. Sumber: NFPA 30; Bosch Mobility CRS3 Safety; Pulkrabek (2004) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Memulai optimasi waktu pengapian atau diagnosis <em>knocking</em> di Buku 16 tanpa memastikan kestabilan suplai bahan bakar Buku 15 terlebih dahulu.</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Heywood, J. B. (2018). <em>Internal Combustion Engine Fundamentals</em> (2nd ed.). New York: McGraw Hill. ISBN 978-1-260-11610-6. Khususnya Bab 7 (<em>Mixture Preparation in Spark-Ignition Engines</em>) dan Bab 10 (<em>Fuel Injection in Compression-Ignition Engines</em>).</li>
<li>Pulkrabek, W. W. (2004). <em>Engineering Fundamentals of the Internal Combustion Engine</em> (2nd ed.). Upper Saddle River, NJ: Pearson Prentice Hall. ISBN 978-0-13-140570-7. Khususnya Bab 5 (<em>Air and Fuel Induction</em>).</li>
<li>Robert Bosch GmbH. (2018). <em>Bosch Automotive Handbook</em> (10th ed.). Karlsruhe: Wiley/Bosch. Bab sistem suplai bahan bakar, sensor, PFI/GDI, common-rail, EVAP, dan manajemen mesin.</li>
<li>Bosch Mobility. <em>Solenoid valve injector CRI2 for common-rail systems (1,600&ndash;2,500 bar)</em> dan <em>Common Rail Systems CRS3-20/-25</em>. Tersedia di https://www.bosch-mobility.com/en/solutions/injectors/solenoid-valve-injector-cri2/.</li>
<li>Delphi Technologies. <em>Gasoline Direct Injection (GDi) Systems: 350 bar platform</em>. Tersedia di https://www.delphiautoparts.com/products-technologies/gasoline-fuel-systems/fuel-injection-system/gdi-systems.</li>
<li>Kementerian Energi dan Sumber Daya Mineral RI. (2025). <em>Siaran Pers Nomor 001.Pers/04/SJI/2025: Mandatori B40 Berlaku 1 Januari 2025</em>.</li>
</ol>
