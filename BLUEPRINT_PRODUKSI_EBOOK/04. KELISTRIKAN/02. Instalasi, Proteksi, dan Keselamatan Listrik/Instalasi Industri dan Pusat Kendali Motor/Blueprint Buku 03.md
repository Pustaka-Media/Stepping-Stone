<h1>VFD: Variable Frequency Drive untuk Kontrol Motor</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> VFD principle (rectifier-DC link-inverter); V/Hz control; vector control; PID integration; harmonic mitigation; aplikasi pompa dan fan. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>

<p><strong>Sumber Utama:</strong> <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>; <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>; <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>; <a href="https://www.eaton.com/content/dam/eaton/products/backup-power-ups-surge-it-power-distribution/power-conditioners/harmonic-correction-unit/IEEE-std-519-1992-harmonic-limits.pdf">Eaton — Application of IEEE Std 519 Harmonic Limits</a>; <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>; <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>

<details>
<summary><h2>Bab 1: Prinsip Dasar Variable Frequency Drive dan Kecepatan Motor AC</h2></summary>
<p><strong>Catatan:</strong> Hubungan frekuensi listrik, jumlah kutub, slip, dan blok fungsional utama penggerak frekuensi variabel.</p>
  <details>
  <summary><h3>A. Persamaan Kecepatan Sinkron dan Slip pada Motor Induksi</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan frekuensi keluaran inverter dengan putaran poros aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kecepatan sinkron, slip nominal, dan kecepatan poros motor pada frekuensi sembarang.</p>
  <h4>Poin bahasan</h4><p>Motor induksi tiga fasa berputar sedikit lebih lambat daripada medan putar stator karena membutuhkan slip untuk menginduksikan arus rotor. Dengan mengatur frekuensi suplai stator f, kecepatan poros dapat diatur mulus dari mendekati nol hingga melampaui kecepatan nominal. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>n_s: kecepatan sinkron (rpm). n_r: kecepatan rotor (rpm). p: jumlah kutub motor. s: slip fraksional.</p>
  <h4>Rumus &amp; prosedur</h4><p>n_s = (120 x f) / p; n_r = n_s x (1 - s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 4 kutub pada f = 50 Hz memiliki n_s = 120 x 50 / 4 = 1.500 rpm; bila slip nominal s = 0,024 (2,4%), maka n_r = 1.500 x 0,976 = 1.464 rpm. Latihan: hitung n_s dan n_r untuk motor 6 kutub pada f = 38 Hz dengan slip konstan s = 0,03.</p>
  <h4>Batas Cakupan</h4><p>Subbab 1A (Persamaan Kecepatan Sinkron dan Slip pada Motor Induksi): Berfokus pada prinsip dasar VFD dan hubungan frekuensi terhadap kecepatan sinkron motor AC; topologi penyearah dibahas di Bab 2. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pengaturan frekuensi keluaran inverter pada Bab 4 dan pengendalian pompa/kipas Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kecepatan sinkron 1.500 rpm dengan kecepatan poros aktual saat memilih rasio transmisi sabuk atau pompa.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Tiga Tahap VFD: Rectifier, DC Link, dan Inverter</h3></summary>
  <p><strong>Catatan:</strong> Alur konversi daya AC-DC-AC di dalam penggerak modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan fungsi penyearah masukan, bus DC perantara, dan inverter IGBT beserta rugi daya tiap tahap.</p>
  <h4>Poin bahasan</h4><p>VFD tegangan sumber (VSI) terdiri atas tiga bagian utama: penyearah (umumnya jembatan dioda 6 pulsa) yang mengubah AC tetap menjadi DC, DC link (kapasitor elektrolit dan opsional choke) yang meratakan tegangan, serta inverter IGBT yang mensintesis AC bertegangan dan berfrekuensi variabel. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_LL: tegangan saluran AC RMS (V). V_dc: tegangan bus DC rata-rata (V). eta_VFD: efisiensi konversi total VFD.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_dc ≈ 1,35 x V_LL (tanpa beban puncak √2 x V_LL); P_in = P_out / (eta_rec x eta_dc x eta_inv).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: VFD 400 V AC berbeban motor 37 kW memiliki V_dc beban penuh ≈ 1,35 x 400 = 540 V DC (puncak √2 x 400 = 565,7 V DC) dan dengan efisiensi tahap total 0,97 menyerap daya masukan P_in = 37 / 0,97 = 38,14 kW. Latihan: hitung V_dc rata-rata dan puncak serta P_in untuk VFD 480 V AC yang menggerakkan beban 55 kW pada efisiensi 0,965.</p>
  <h4>Batas Cakupan</h4><p>Subbab 1B (Arsitektur Tiga Tahap VFD: Rectifier, DC Link, dan Inverter): Berfokus pada prinsip dasar VFD dan hubungan frekuensi terhadap kecepatan sinkron motor AC; topologi penyearah dibahas di Bab 2. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Rincian komponen tiap tahap diperdalam pada Bab 2 (rectifier), Bab 3 (DC link), dan Bab 4 (inverter PWM).</p>
  <h4>Kesalahan umum</h4><p>Mengukur tegangan bus DC dengan multimeter kategori rendah atau menganggap V_dc selalu sama dengan 400 V AC.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan VFD Tegangan Sumber (VSI) vs Arus Sumber (CSI)</h3></summary>
  <p><strong>Catatan:</strong> Karakteristik teknis VSI tegangan rendah dibanding CSI tegangan menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan dominasi topologi VSI pada industri 230–690 V AC.</p>
  <h4>Poin bahasan</h4><p>Hampir seluruh VFD tegangan rendah modern memakai topologi VSI karena kapasitor bus DC menyimpan energi tegangan, mudah mendukung operasi multi-motor paralel, dan menghasilkan faktor daya pergeseran (DPF) tinggi sekitar 0,96 di semua rentang kecepatan. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>VSI: Voltage Source Inverter. CSI: Current Source Inverter. DPF: Displacement Power Factor.</p>
  <h4>Rumus &amp; prosedur</h4><p>VSI mempertahankan V_dc hampir konstan (≈ 1,35 x V_LL); arus keluaran mengikuti impedansi beban motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sistem pompa 3 x 15 kW paralel yang dicatu satu VFD VSI 45 kW (400 V, cos phi motor 0,84) tetap menampilkan DPF sisi jaringan ≈ 0,96, sehingga daya semu masukan S ≈ 45 / (0,97 x 0,96) = 48,3 kVA dibanding 45 / 0,84 = 53,6 kVA bila tanpa VFD. Latihan: hitung S sisi jaringan untuk beban VFD VSI 75 kW (efisiensi 0,972, DPF 0,97) dibanding daya semu motor DOL pada cos phi 0,85.</p>
  <h4>Batas Cakupan</h4><p>Subbab 1C (Perbandingan VFD Tegangan Sumber (VSI) vs Arus Sumber (CSI)): Berfokus pada prinsip dasar VFD dan hubungan frekuensi terhadap kecepatan sinkron motor AC; topologi penyearah dibahas di Bab 2. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Mempengaruhi pilihan proteksi kapasitor dan filter EMC pada Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan prinsip kontrol CSI pada VFD tegangan rendah atau memasang kapasitor koreksi faktor daya di sisi keluaran inverter.</p>
  </details>
  <details>
  <summary><h3>D. Kurva Torsi-Kecepatan dan Wilayah Fluks Konstan vs Melemahkan Medan</h3></summary>
  <p><strong>Catatan:</strong> Batas tegangan stator ketika frekuensi melewati frekuensi nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan wilayah torsi konstan (di bawah f_n) dan wilayah daya konstan/field weakening (di atas f_n).</p>
  <h4>Poin bahasan</h4><p>Di bawah frekuensi dasar f_n, VFD menaikkan tegangan sebanding frekuensi sehingga fluks celah udara dan torsi maksimum tetap konstan. Di atas f_n, tegangan terminal mentok pada V_LL jaringan sehingga fluks turun (1/f) dan torsi turun berbanding terbalik terhadap kecepatan sementara daya keluaran dijaga konstan. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>f_n: frekuensi nominal motor (Hz). T_n: torsi nominal (N.m). P_n: daya mekanik nominal (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>T = (9.550 x P_kW) / n_rpm; untuk f &gt; f_n: T_maks(f) ≈ T_n x (f_n / f).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 18,5 kW, 1.460 rpm (f_n = 50 Hz) memiliki torsi nominal T_n = 9.550 x 18,5 / 1.460 = 121,0 N.m; bila dipacu hingga 65 Hz (field weakening), torsi tersedia turun menjadi T_maks ≈ 121,0 x (50 / 65) = 93,1 N.m. Latihan: hitung T_n dan torsi tersedia pada 75 Hz untuk motor 30 kW, 1.470 rpm (f_n = 50 Hz).</p>
  <h4>Batas Cakupan</h4><p>Subbab 1D (Kurva Torsi-Kecepatan dan Wilayah Fluks Konstan vs Melemahkan Medan): Berfokus pada prinsip dasar VFD dan hubungan frekuensi terhadap kecepatan sinkron motor AC; topologi penyearah dibahas di Bab 2. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pemilihan kurva V/Hz pada Bab 5 dan aplikasi konveyor/extruder pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan beban torsi konstan berat pada 80 Hz dengan mengharapkan torsi tetap 100% tanpa menaikkan ukuran motor atau gearbox.</p>
  </details>
  <details>
  <summary><h3>E. Klasifikasi Beban VFD: Torsi Variabel, Torsi Konstan, dan Daya Konstan</h3></summary>
  <p><strong>Catatan:</strong> Kategorisasi karakteristik torsi mekanik beban industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengklasifikasikan beban pompa sentrifugal, konveyor, dan winder ke dalam mode rating Normal Duty (ND) atau Heavy Duty (HD).</p>
  <h4>Poin bahasan</h4><p>Beban torsi variabel (pompa/kipas sentrifugal) memiliki kebutuhan torsi sebanding kuadrat kecepatan sehingga hanya membutuhkan overload VFD sekitar 110–120% selama 60 detik (Normal Duty). Beban torsi konstan (konveyor, hoist, crusher) membutuhkan overload hingga 150% selama 60 detik (Heavy Duty). Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>ND: Normal Duty (torsi variabel). HD: Heavy Duty (torsi konstan). T_L: torsi beban (N.m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Torsi variabel: T_L / T_n = (n / n_n)^2; daya variabel: P_L / P_n = (n / n_n)^3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sebuah kipas sentrifugal 45 kW (HD rating VFD = 37 kW, ND rating = 45 kW) saat dijalankan pada 70% kecepatan hanya membutuhkan torsi (0,70)^2 = 49% dan daya (0,70)^3 = 34,3% atau 15,4 kW. Latihan: hitung persentase torsi dan daya poros (kW) pada pompa sentrifugal 22 kW saat kecepatan diturunkan menjadi 62%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 1E (Klasifikasi Beban VFD: Torsi Variabel, Torsi Konstan, dan Daya Konstan): Berfokus pada prinsip dasar VFD dan hubungan frekuensi terhadap kecepatan sinkron motor AC; topologi penyearah dibahas di Bab 2. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Dasar sizing kapasitas arus VFD pada Bab 15 dan analisis hemat energi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membeli VFD berperingkat Normal Duty untuk menggerakkan konveyor berbeban penuh saat start.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Tahap Penyearah (Rectifier) dan Topologi Front-End</h2></summary>
<p><strong>Catatan:</strong> Jembatan dioda 6 pulsa, konfigurasi multipulsa 12/18 pulsa, dan Active Front End (AFE).</p>
  <details>
  <summary><h3>A. Jembatan Dioda 6 Pulsa Tak Terkendali dan Profil Arus Masukan</h3></summary>
  <p><strong>Catatan:</strong> Bentuk gelombang arus 'telinga kelinci' khas rectifier dioda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung arus RMS puncak dan mengidentifikasi orde harmonisa dominan penyearah 6 pulsa.</p>
  <h4>Poin bahasan</h4><p>Penyearah jembatan dioda 6 pulsa hanya menghantar ketika tegangan saluran lebih tinggi daripada tegangan kapasitor DC link, menghasilkan pulsa arus ganda per setengah siklus dengan kandungan harmonisa ke-5, 7, 11, dan 13 yang signifikan. Sumber: <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>p_rec: jumlah pulsa penyearah. h: orde harmonisa karakteristik. k: bilangan bulat positif (1, 2, 3, ...).</p>
  <h4>Rumus &amp; prosedur</h4><p>h = (k x p_rec) ± 1; untuk p_rec = 6 diperoleh h = 5, 7, 11, 13, 17, 19, ...</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada sistem 50 Hz dengan rectifier 6 pulsa, harmonisa orde ke-5 berfrekuensi 5 x 50 = 250 Hz dan orde ke-7 berfrekuensi 7 x 50 = 350 Hz; jika arus fundamental I_1 = 60 A dan I_5 = 24 A, rasio I_5/I_1 = 40%. Latihan: hitung frekuensi harmonisa ke-11 dan ke-13 pada sistem 60 Hz serta persentase I_7/I_1 bila I_1 = 85 A dan I_7 = 18,7 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 2A (Jembatan Dioda 6 Pulsa Tak Terkendali dan Profil Arus Masukan): Berfokus pada tahap penyearah (rectifier) dan topologi front-end; rangkaian DC link dan pengereman dinamis dibahas di Bab 3. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Analisis total distorsi harmonisa dan batas IEEE 519 dilanjutkan pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arus harmonisa ke-5 saat mengukur arus kabel masukan menggunakan tang ampere non-True-RMS.</p>
  </details>
  <details>
  <summary><h3>B. Penyearah 12 Pulsa dengan Transformator Penggeser Fasa</h3></summary>
  <p><strong>Catatan:</strong> Eliminasi harmonisa ke-5 dan ke-7 melalui pergeseran sudut 30 derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung orde harmonisa tersisa dan pembagian daya pada dua jembatan 6 pulsa paralel/seri.</p>
  <h4>Poin bahasan</h4><p>Penyearah 12 pulsa menggunakan transformator tiga belitan (Delta-Wye dan Delta-Delta) yang menghasilkan beda fasa 30 derajat listrik antara dua jembatan dioda, sehingga harmonisa ke-5 dan ke-7 saling meniadakan di sisi primer transformator. Sumber: <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>theta_shift: sudut geser fasa antar belitan sekunder. THDi: Total Harmonic Current Distortion (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>theta_shift = 60° / (p_rec / 6) = 30° untuk 12 pulsa; orde harmonisa tersisa h = 12k ± 1 (11, 13, 23, 25, ...).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sebuah VFD 250 kW memakai rectifier 12 pulsa dengan dua sekunder masing-masing menanggung 125 kW; THDi sisi primer turun dari sekitar 38% (6 pulsa) menjadi sekitar 10,5%, dengan harmonisa dominan pertama muncul pada frekuensi 11 x 50 = 550 Hz. Latihan: hitung beban per belitan sekunder dan dua frekuensi harmonisa dominan pertama (50 Hz) pada sistem VFD 12 pulsa berdaya 315 kW.</p>
  <h4>Batas Cakupan</h4><p>Subbab 2B (Penyearah 12 Pulsa dengan Transformator Penggeser Fasa): Berfokus pada tahap penyearah (rectifier) dan topologi front-end; rangkaian DC link dan pengereman dinamis dibahas di Bab 3. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan solusi filter harmonisa pasif/aktif pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan dua penyearah paralel pada transformator berbelitan fasa identik sehingga harmonisa ke-5 tidak teredam.</p>
  </details>
  <details>
  <summary><h3>C. Penyearah 18 Pulsa dan Efektivitas Pembatalan Harmonisa</h3></summary>
  <p><strong>Catatan:</strong> Konfigurasi pergeseran fasa 20 derajat untuk kepatuhan ketat IEEE 519.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan sudut penggeser fasa 20 derajat dan mengestimasi arus di tiap jembatan sekunder.</p>
  <h4>Poin bahasan</h4><p>Transformator autotransformer atau isolasi 18 pulsa membagi suplai menjadi tiga set tiga fasa dengan beda sudut 20 derajat listrik. Orde harmonisa ke-5, 7, 11, dan 13 teredam sangat kuat sehingga THDi umumnya berada di bawah 5% pada beban penuh. Sumber: <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>p_rec = 18 pulsa. theta_shift = 20° antar set sekunder.</p>
  <h4>Rumus &amp; prosedur</h4><p>h = 18k ± 1 (17, 19, 35, 37, ...); arus tiap jembatan ≈ I_in / 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada beban VFD 18 pulsa 400 V dengan arus total masukan 270 A, setiap jembatan dioda menanggung arus sekitar 270 / 3 = 90 A dan orde harmonisa karakteristik terendah adalah ke-17 (17 x 50 = 850 Hz) serta ke-19 (950 Hz). Latihan: hitung arus nominal tiap jembatan dan frekuensi harmonisa ke-17 dan ke-19 untuk VFD 18 pulsa 60 Hz berarus masukan 360 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 2C (Penyearah 18 Pulsa dan Efektivitas Pembatalan Harmonisa): Berfokus pada tahap penyearah (rectifier) dan topologi front-end; rangkaian DC link dan pengereman dinamis dibahas di Bab 3. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjadi opsi premium untuk instalasi ruang pompa kota/bandara pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketidakseimbangan tegangan jaringan yang menurunkan efektivitas pembatalan harmonisa multipulsa.</p>
  </details>
  <details>
  <summary><h3>D. Active Front End (AFE) dan Kemampuan Regenerasi Empat Kuadran</h3></summary>
  <p><strong>Catatan:</strong> Penggantian jembatan dioda dengan jembatan IGBT terkendali di sisi jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung pengembalian energi regeneratif ke jaringan dan faktor daya sisi suplai.</p>
  <h4>Poin bahasan</h4><p>AFE mengganti dioda penyearah dengan modul IGBT berfilter LCL sehingga arus masukan berbentuk sinusoidal murni (THDi umumnya di bawah 4%), faktor daya dapat disetel tepat 1,00, dan energi pengereman motor dapat dikembalikan langsung ke jaringan AC tanpa resistor rem. Sumber: <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>P_regen: daya regeneratif yang dikembalikan (kW). E_simpan: energi tahunan yang dipulihkan (kWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_grid_kembali = P_poros_rem x eta_motor x eta_inv x eta_AFE; THDi &lt; 5% dengan filter LCL.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: hoist crane 90 kW menurunkan beban dengan daya pengereman poros rata-rata 48 kW selama 1,2 jam/hari (300 hari/tahun). Dengan efisiensi gabungan 0,90 x 0,97 x 0,97 = 0,847, energi regeneratif kembali ke jaringan sebesar 48 x 0,847 x 1,2 x 300 = 14.636 kWh/tahun. Latihan: hitung energi regeneratif tahunan untuk elevator tambang 132 kW dengan daya pengereman 65 kW selama 2 jam/hari (280 hari/tahun) dan efisiensi gabungan 0,86.</p>
  <h4>Batas Cakupan</h4><p>Subbab 2D (Active Front End (AFE) dan Kemampuan Regenerasi Empat Kuadran): Berfokus pada tahap penyearah (rectifier) dan topologi front-end; rangkaian DC link dan pengereman dinamis dibahas di Bab 3. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan pemilihan resistor pengereman dinamis (Bab 3) dan mitigasi harmonisa (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Memasang VFD AFE tanpa filter LCL yang sesuai atau mengabaikan biaya awal dibanding kebutuhan regenerasi aktual.</p>
  </details>
  <details>
  <summary><h3>E. Rangkaian Pre-Charge DC Link dan Pembatasan Arus Inrush Awal</h3></summary>
  <p><strong>Catatan:</strong> Resistor dan kontaktor bypass pencegah lonjakan arus pengisian kapasitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung arus puncak inrush pre-charge dan waktu pengisian bus DC hingga 90% tegangan nominal.</p>
  <h4>Poin bahasan</h4><p>Saat VFD pertama kali diberi tegangan, kapasitor DC link masih kosong sehingga tampak seperti hubung singkat sesaat. Resistor pre-charge membatasi arus pengisian awal, kemudian di-bypass oleh kontaktor atau thyristor begitu tegangan bus DC mencapai ambang aman. Sumber: <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>R_pc: resistansi pre-charge (ohm). C_dc: kapasitansi total DC link (F). tau: konstanta waktu RC (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_pc_puncak = V_dc_puncak / R_pc; tau = R_pc x C_dc; waktu capai 95% ≈ 3 x tau.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: VFD 400 V (V_dc_puncak = 566 V) memiliki C_dc = 4.400 uF dan R_pc = 47 ohm; arus puncak awal I_pc_puncak = 566 / 47 = 12,0 A dan konstanta waktu tau = 47 x 0,0044 = 0,207 s sehingga 95% tegangan tercapai dalam 3 x 0,207 = 0,62 s. Latihan: hitung I_pc_puncak dan waktu pengisian 95% untuk VFD 400 V dengan C_dc = 6.800 uF dan R_pc = 33 ohm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 2E (Rangkaian Pre-Charge DC Link dan Pembatasan Arus Inrush Awal): Berfokus pada tahap penyearah (rectifier) dan topologi front-end; rangkaian DC link dan pengereman dinamis dibahas di Bab 3. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjadi titik diagnostik utama bila terjadi kegagalan start-up atau resistor terbakar pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menghidupkan dan mematikan suplai utama VFD berkali-kali dalam hitungan detik sehingga resistor pre-charge mengalami panas berlebih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: DC Link, Kapasitor Bus, dan Pengereman Dinamis</h2></summary>
<p><strong>Catatan:</strong> Penyimpanan energi tegangan DC, DC choke, pengereman dinamis, dan proteksi overvoltage.</p>
  <details>
  <summary><h3>A. Sizing Kapasitansi DC Link dan Ride-Through Kehilangan Tegangan Sesaat</h3></summary>
  <p><strong>Catatan:</strong> Kemampuan bus DC menopang beban selama dip tegangan jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung waktu ride-through teoritis dari kapasitansi total DC link dan daya beban aktif.</p>
  <h4>Poin bahasan</h4><p>Kapasitor elektrolit pada DC link berfungsi menyaring riak tegangan penyearah sekaligus menyediakan cadangan energi singkat saat terjadi voltage sag (dip) atau kedipan jaringan listrik milidetik. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>C_dc: kapasitansi bus DC (F). V_1: tegangan DC awal (V). V_2: ambang trip undervoltage (V). P_load: daya beban (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_tersedia = 0,5 x C_dc x (V_1^2 - V_2^2); t_ride = E_tersedia / P_load.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: VFD 400 V memiliki C_dc = 3.300 uF, V_1 = 540 V, ambang trip V_2 = 400 V, dan beban 15 kW; energi tersedia E = 0,5 x 0,0033 x (540^2 - 400^2) = 217,1 J sehingga waktu ride-through t_ride = 217,1 / 15.000 = 14,5 ms. Latihan: hitung E_tersedia dan t_ride untuk VFD berbeban 22 kW dengan C_dc = 5.600 uF, V_1 = 560 V, dan V_2 = 410 V.</p>
  <h4>Batas Cakupan</h4><p>Subbab 3A (Sizing Kapasitansi DC Link dan Ride-Through Kehilangan Tegangan Sesaat): Berfokus pada DC link, kapasitor bus, serta resistor pengereman dinamis; tahap inverter IGBT dan PWM dibahas di Bab 4. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pengaturan fitur kinetic buffering/flying start pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan kapasitor internal VFD dapat menopang motor beban penuh selama beberapa detik tanpa UPS atau suplai DC eksternal.</p>
  </details>
  <details>
  <summary><h3>B. Peran DC Link Choke (Reaktor DC) terhadap Riak Arus dan Harmonisa</h3></summary>
  <p><strong>Catatan:</strong> Peredaman puncak arus pulsa penyearah dan perlindungan kapasitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung reaktansi dan perkiraan penurunan tegangan pada DC choke 3–5%.</p>
  <h4>Poin bahasan</h4><p>Penambahan induktor seri (DC choke) di antara penyearah dan kapasitor DC link melebarkan sudut hantar dioda, memperpanjang umur kapasitor elektrolit, serta menekan THDi VFD 6 pulsa dari sekitar 80% menjadi sekitar 35–42%. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>L_dc: induktansi DC choke (mH). Z_base: impedansi dasar sistem (ohm). X_L: reaktansi induktif (ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>L_dc ≈ (p_impedansi x Z_base) / (2 x pi x f) dengan Z_base = V_LL / (√3 x I_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: VFD 400 V, I_n = 75 A (50 Hz) memiliki Z_base = 400 / (1,732 x 75) = 3,08 ohm; untuk target impedansi DC choke 4% (0,04 x 3,08 = 0,123 ohm), induktansi yang dibutuhkan sekitar L_dc = 0,123 / (2 x 3,1416 x 50) = 0,39 mH. Latihan: hitung Z_base dan L_dc untuk VFD 400 V, I_n = 110 A (50 Hz) dengan target impedansi 5%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 3B (Peran DC Link Choke (Reaktor DC) terhadap Riak Arus dan Harmonisa): Berfokus pada DC link, kapasitor bus, serta resistor pengereman dinamis; tahap inverter IGBT dan PWM dibahas di Bab 4. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan AC line reactor dan filter harmonisa pasif pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melepas jumper DC choke bawaan pabrik tanpa memasang induktor eksternal sehingga bus DC tidak terhubung.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Pengereman Dinamis (Dynamic Braking) dan Chopper IGBT</h3></summary>
  <p><strong>Catatan:</strong> Penyaluran energi kinetik beban ke resistor eksternal saat deselerasi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung energi kinetik rotor/beban dan tegangan penyalaan braking chopper.</p>
  <h4>Poin bahasan</h4><p>Ketika motor diperintahkan berhenti lebih cepat dari waktu perlambatan alaminya, motor berubah menjadi generator dan memompa energi balik ke DC link. Tanpa braking chopper dan resistor, tegangan DC link melonjak cepat dan memicu trip overvoltage. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>J_tot: momen inersia total motor dan beban (kg.m^2). omega: kecepatan sudut (rad/s). E_k: energi kinetik (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>omega = (2 x pi x n_rpm) / 60; E_k = 0,5 x J_tot x (omega_1^2 - omega_2^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: rotor kipas industri dengan inersia total J_tot = 18 kg.m^2 berputar pada 1.480 rpm (omega_1 = 155,0 rad/s) direm hingga berhenti (omega_2 = 0); energi kinetik total E_k = 0,5 x 18 x (155,0)^2 = 216,2 kJ. Latihan: hitung energi kinetik yang harus diserap saat konveyor dengan J_tot = 6,5 kg.m^2 diperlambat dari 1.200 rpm ke 300 rpm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 3C (Mekanisme Pengereman Dinamis (Dynamic Braking) dan Chopper IGBT): Berfokus pada DC link, kapasitor bus, serta resistor pengereman dinamis; tahap inverter IGBT dan PWM dibahas di Bab 4. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Sizing daya kontinu dan resistansi resistor rem diuraikan di Subbab 3D.</p>
  <h4>Kesalahan umum</h4><p>Menyetel waktu deselerasi sangat singkat (mis. 1 detik) pada beban berinersia tinggi tanpa memasang unit pengereman.</p>
  </details>
  <details>
  <summary><h3>D. Sizing Resistor Pengereman (Nilai Ohm dan Daya Termal)</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan batas arus maksimum chopper dengan kebutuhan torsi rem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung batas nilai resistansi minimum (ohm) dan daya rata-rata siklus (W) resistor rem.</p>
  <h4>Poin bahasan</h4><p>Nilai resistansi R_br tidak boleh lebih kecil dari batas minimum IGBT braking chopper agar arus tidak merusak transistor, dan tidak boleh terlalu besar agar daya deselerasi mencukupi. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_chop: tegangan kerja chopper (umumnya ~750–780 V DC untuk VFD 400 V). I_chop_max: arus puncak chopper (A). D_cyc: duty cycle pengereman.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_br_min = V_chop / I_chop_max; P_puncak = V_chop^2 / R_br; P_rata = P_puncak x D_cyc.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: VFD 400 V memiliki V_chop = 760 V DC dan I_chop_max = 38 A, sehingga R_br_min = 760 / 38 = 20,0 ohm; bila dipilih resistor 22 ohm dengan duty cycle pengereman D_cyc = 0,10, maka P_puncak = 760^2 / 22 = 26,25 kW dan daya kontinu minimum P_rata = 26,25 x 0,10 = 2,63 kW (pilih 3 kW). Latihan: hitung R_br_min, P_puncak, dan P_rata untuk V_chop = 750 V DC, I_chop_max = 50 A, resistor terpilih 18 ohm, dan D_cyc = 0,15.</p>
  <h4>Batas Cakupan</h4><p>Subbab 3D (Sizing Resistor Pengereman (Nilai Ohm dan Daya Termal)): Berfokus pada DC link, kapasitor bus, serta resistor pengereman dinamis; tahap inverter IGBT dan PWM dibahas di Bab 4. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Pemasangan termostat pengaman (thermal switch) resistor dibahas pada Bab 14 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor rem bertenaga puncak tinggi tanpa pengaman suhu kabel atau di dekat komponen plastik sensitif.</p>
  </details>
  <details>
  <summary><h3>E. DC Bus Sharing untuk Sistem Multi-Drive Berenergi Bersama</h3></summary>
  <p><strong>Catatan:</strong> Interkoneksi bus DC antar VFD dalam satu mesin untuk saling tukar energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung daya bersih suplai AC dari jaringan saat satu motor menyerap daya dan motor lain mengerem.</p>
  <h4>Poin bahasan</h4><p>Pada mesin seperti winder-unwinder atau konveyor kembar, menyatukan bus DC (common DC bus) memungkinkan energi regeneratif dari motor pengereman langsung dipakai oleh motor penggerak lain sehingga menekan kebutuhan resistor rem dan konsumsi energi pabrik. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>P_net: daya bersih yang ditarik dari penyearah utama (kW). P_mot: daya motoring. P_gen: daya generating.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_net = P_mot - (P_gen x eta_inv_gen); bila P_net &lt; 0 maka selisihnya harus diserap resistor atau AFE.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sistem mesin kertas memiliki drive motoring P_mot = 95 kW dan drive unwinder mengerem P_gen = 38 kW (efisiensi inverter 0,97); daya bersih yang ditarik dari jaringan menjadi P_net = 95 - (38 x 0,97) = 58,14 kW, menghemat 36,86 kW dibanding bus terpisah. Latihan: hitung P_net untuk sistem multi-drive dengan dua beban motoring (45 kW dan 32 kW) serta satu beban pengereman 28 kW (efisiensi 0,965).</p>
  <h4>Batas Cakupan</h4><p>Subbab 3E (DC Bus Sharing untuk Sistem Multi-Drive Berenergi Bersama): Berfokus pada DC link, kapasitor bus, serta resistor pengereman dinamis; tahap inverter IGBT dan PWM dibahas di Bab 4. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Konsep sekring DC cepat (high-speed DC fuse) dan proteksi kabinet dilanjutkan pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan DC bus dua VFD bertegangan berbeda atau tanpa sekring semikonduktor cepat di masing-masing cabang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Tahap Inverter IGBT dan Modulasi Lebar Pulsa (PWM)</h2></summary>
<p><strong>Catatan:</strong> Sintesis gelombang sinusoidal arus motor melalui switching IGBT, SPWM, SVM, dan frekuensi pembawa.</p>
  <details>
  <summary><h3>A. Topologi Jembatan H Tiga Fasa Berbasis IGBT</h3></summary>
  <p><strong>Catatan:</strong> Enam sakelar IGBT dengan dioda freewheeling anti-paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan kombinasi pensaklaran enam lengan inverter dan tegangan saluran tiga tingkat.</p>
  <h4>Poin bahasan</h4><p>Inverter VFD menggunakan tiga lengan (U, V, W) masing-masing berisi IGBT atas dan bawah untuk menyambungkan terminal motor ke rel DC+ atau DC-. Dioda anti-paralel menyediakan jalur arus induktif motor saat IGBT mati. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_dead: waktu mati (dead time, us) pencegah shoot-through lengan atas dan bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_ph_puncak ≈ V_dc / 2 (untuk SPWM linier); kompensasi dead time penting pada frekuensi keluaran rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika tegangan bus DC adalah 540 V DC dan indeks modulasi SPWM m_a = 0,92, maka tegangan puncak fasa fundamental adalah V_ph_puncak = 0,92 x (540 / 2) = 248,4 V dan tegangan fasa RMS = 248,4 / √2 = 175,6 V. Latihan: hitung V_ph_puncak dan tegangan saluran RMS untuk V_dc = 560 V DC dengan m_a = 0,88.</p>
  <h4>Batas Cakupan</h4><p>Subbab 4A (Topologi Jembatan H Tiga Fasa Berbasis IGBT): Berfokus pada tahap inverter IGBT dan modulasi lebar pulsa (PWM/SVM); kontrol skalar V/Hz dibahas di Bab 5. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Teknik modulasi SVM untuk memaksimalkan tegangan keluaran dijelaskan di Subbab 4C.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan dead time atau salah mengukur tegangan fasa keluaran PWM dengan multimeter biasa.</p>
  </details>
  <details>
  <summary><h3>B. Sinusoidal PWM (SPWM) dan Indeks Modulasi Amplitudo</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan gelombang referensi sinus dengan pembawa segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung indeks modulasi amplitudo m_a dan rasio frekuensi pembawa m_f.</p>
  <h4>Poin bahasan</h4><p>SPWM membentuk lebar pulsa sebanding dengan amplitudo gelombang sinus referensi. Nilai m_a mengatur tegangan RMS keluaran sedangkan m_f menentukan frekuensi harmonisa switching. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>m_a = V_ref_puncak / V_tri_puncak. m_f = f_carrier / f_out.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_LL_RMS ≈ 0,612 x m_a x V_dc (untuk SPWM daerah linier, 0 ≤ m_a ≤ 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada V_dc = 540 V DC dan m_a = 1,0, tegangan saluran RMS maksimum SPWM linier adalah 0,612 x 1,0 x 540 = 330,5 V AC (belum mencapai 400 V penuh tanpa overmodulasi atau SVM). Latihan: hitung V_LL_RMS SPWM linier untuk V_dc = 650 V DC dan m_a = 0,95.</p>
  <h4>Batas Cakupan</h4><p>Subbab 4B (Sinusoidal PWM (SPWM) dan Indeks Modulasi Amplitudo): Berfokus pada tahap inverter IGBT dan modulasi lebar pulsa (PWM/SVM); kontrol skalar V/Hz dibahas di Bab 5. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan VFD industri modern beralih ke Space Vector Modulation pada Subbab 4C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap SPWM linier mampu memberikan 100% tegangan jaringan tanpa bantuan overmodulasi atau SVM.</p>
  </details>
  <details>
  <summary><h3>C. Space Vector Modulation (SVM) dan Peningkatan Utilisasi Bus DC</h3></summary>
  <p><strong>Catatan:</strong> Sintesis vektor ruang tegangan stator hingga 15,5% lebih tinggi dari SPWM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan tegangan keluaran maksimum SVM dibanding SPWM pada bus DC yang sama.</p>
  <h4>Poin bahasan</h4><p>SVM memperlakukan ketiga fasa secara terpadu sebagai satu vektor tegangan di bidang alfa-beta dengan enam sektor aktif dan dua vektor nol. Hasilnya, utilisasi tegangan bus DC meningkat sekitar 15,47% (faktor 2/√3) dengan riak arus lebih rendah. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_SVM_max: tegangan saluran RMS maksimum SVM linier.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_LL_RMS_SVM ≈ 0,707 x m_svm x V_dc = (1/√2) x V_dc pada m_svm = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada V_dc = 540 V DC, SVM linier menghasilkan tegangan saluran RMS maksimum 0,707 x 540 = 381,8 V AC dibanding SPWM linier 330,5 V AC (+51,3 V atau +15,5%). Latihan: hitung tegangan saluran RMS maksimum SPWM dan SVM untuk VFD bertegangan V_dc = 648 V DC serta selisih voltasinya.</p>
  <h4>Batas Cakupan</h4><p>Subbab 4C (Space Vector Modulation (SVM) dan Peningkatan Utilisasi Bus DC): Berfokus pada tahap inverter IGBT dan modulasi lebar pulsa (PWM/SVM); kontrol skalar V/Hz dibahas di Bab 5. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar algoritma Vector Control / FOC pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan tegangan keluaran maksimum inverter dengan V_dc langsung tanpa memperhitungkan faktor 0,707.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Frekuensi Switching (Carrier Frequency) terhadap Rugi dan Derau</h3></summary>
  <p><strong>Catatan:</strong> Kompromi antara keheningan motor, rugi switching IGBT, dan arus bocor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kenaikan rugi switching dan kebutuhan derating arus ketika frekuensi pembawa dinaikkan.</p>
  <h4>Poin bahasan</h4><p>Menaikkan frekuensi carrier (mis. dari 4 kHz ke 12 kHz) menghilangkan bunyi denging motor yang mengganggu di area rumah sakit/perkantoran, tetapi menaikkan rugi switching IGBT sebanding frekuensi dan memperbesar arus bocor kapasitif kabel. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>f_sw: frekuensi switching/carrier (kHz). P_sw: rugi switching (W). k_der: faktor derating arus.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_sw sebanding linier dengan f_sw; pada umumnya VFD di-derate 10–25% ketika f_sw dinaikkan dari 4 kHz ke 8–12 kHz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: VFD 30 kW (I_n = 59 A pada f_sw = 4 kHz) memiliki rugi switching awal 320 W; bila f_sw dinaikkan ke 8 kHz (2x), rugi switching naik menjadi ≈ 640 W sehingga pabrikan menerapkan derating k_der = 0,85 (arus kontinu maksimum turun menjadi 59 x 0,85 = 50,2 A). Latihan: hitung estimasi rugi switching baru dan arus derating bila f_sw dinaikkan dari 3 kHz ke 9 kHz (P_sw awal 240 W, I_n = 75 A, k_der = 0,78).</p>
  <h4>Batas Cakupan</h4><p>Subbab 4D (Pengaruh Frekuensi Switching (Carrier Frequency) terhadap Rugi dan Derau): Berfokus pada tahap inverter IGBT dan modulasi lebar pulsa (PWM/SVM); kontrol skalar V/Hz dibahas di Bab 5. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan manajemen panas kabinet pada Bab 15 dan filter dV/dt pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan frekuensi carrier ke maksimum (16 kHz) pada panel panas dengan kabel motor panjang 100 m sehingga VFD sering trip overtemperature.</p>
  </details>
  <details>
  <summary><h3>E. Laju Kenaikan Tegangan dV/dt dan Risiko Pantulan Gelombang (Reflected Wave)</h3></summary>
  <p><strong>Catatan:</strong> Lonjakan tegangan di terminal motor akibat panjang kabel dan waktu naik pulsa IGBT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung estimasi panjang kabel kritis dan puncak tegangan pantulan terminal motor.</p>
  <h4>Poin bahasan</h4><p>Pulsa IGBT modern memiliki waktu naik (rise time) sangat singkat (50–200 ns). Pada kabel motor panjang, ketidaksesuaian impedansi gelombang antara kabel dan stator memicu gelombang pantul hingga dua kali tegangan bus DC yang merusak isolasi belitan motor. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_r: rise time pulsa IGBT (ns). v_prop: kecepatan rambat kabel (~150 m/us). L_crit: panjang kabel kritis (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>L_crit ≈ (v_prop x t_r) / 2; V_puncak_maks ≈ 2 x V_dc (bila L_kabel ≥ L_crit).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada kabel dengan v_prop = 150 m/us dan IGBT dengan t_r = 0,15 us (150 ns), panjang kabel kritis adalah L_crit = (150 x 0,15) / 2 = 11,25 m; di atas panjang itu pada V_dc = 540 V DC, puncak pantulan mendekati 2 x 540 = 1.080 V (bahkan dapat melampaui 1.300 V akibat ringing). Latihan: hitung L_crit dan batas teoritis 2 x V_dc untuk kabel v_prop = 160 m/us, t_r = 0,25 us, dan V_dc = 650 V DC.</p>
  <h4>Batas Cakupan</h4><p>Subbab 4E (Laju Kenaikan Tegangan dV/dt dan Risiko Pantulan Gelombang (Reflected Wave)): Berfokus pada tahap inverter IGBT dan modulasi lebar pulsa (PWM/SVM); kontrol skalar V/Hz dibahas di Bab 5. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Solusi output choke, filter dV/dt, dan filter sinus dibahas tuntas pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai motor non-inverter-duty dengan kabel 80 m tanpa output reactor atau filter dV/dt.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kontrol Skalar V/Hz (V/f) untuk Aplikasi Umum</h2></summary>
<p><strong>Catatan:</strong> Prinsip menjaga fluks magnetik konstan, kurva linier/kuadratik, boost tegangan, dan kompensasi slip.</p>
  <details>
  <summary><h3>A. Rasio V/Hz Linier untuk Beban Torsi Konstan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kerapatan fluks celah udara Φ tetap konstan di bawah f_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung tegangan keluaran target V_out pada setiap titik frekuensi di kurva V/Hz linier.</p>
  <h4>Poin bahasan</h4><p>Fluks magnetik motor induksi sebanding dengan rasio V / f. Dengan menaikkan tegangan secara linier dari 0 V (0 Hz) hingga 400 V (50 Hz), torsi tersedia tetap seragam sepanjang rentang kecepatan operasi dasar. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>k_Vf: rasio V/Hz (V/Hz). V_n: tegangan nominal (V). f_n: frekuensi nominal (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>k_Vf = V_n / f_n; V_out(f) = k_Vf x f (untuk f ≤ f_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 400 V / 50 Hz memiliki rasio k_Vf = 400 / 50 = 8,0 V/Hz; pada frekuensi operasi 28 Hz, VFD menyuplai tegangan V_out = 8,0 x 28 = 224 V AC. Latihan: hitung k_Vf dan tegangan keluaran V_out pada 34 Hz untuk motor 460 V / 60 Hz.</p>
  <h4>Batas Cakupan</h4><p>Subbab 5A (Rasio V/Hz Linier untuk Beban Torsi Konstan): Berfokus pada kontrol skalar V/Hz (V/f) untuk beban umum dan torsi kuadratik; kontrol vektor dan DTC dibahas di Bab 6. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan kurva kuadratik untuk beban pompa/kipas pada Subbab 5B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan parameter base frequency 60 Hz pada motor 50 Hz sehingga fluks motor kurang dan arus melonjak.</p>
  </details>
  <details>
  <summary><h3>B. Kurva V/Hz Kuadratik untuk Beban Pompa dan Kipas Sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Penurunan tegangan otomatis pada kecepatan rendah guna memaksimalkan efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung tegangan keluaran dan penurunan rugi inti pada kurva V/Hz kuadratik.</p>
  <h4>Poin bahasan</h4><p>Karena torsi beban sentrifugal turun secara kuadratik terhadap kecepatan, motor tidak memerlukan fluks penuh pada putaran rendah. Kurva V/Hz kuadratik menurunkan tegangan sesuai (f/f_n)^2 sehingga memangkas rugi inti besi dan akustik motor. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_quad(f): tegangan keluaran kurva kuadratik (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_quad(f) = V_n x (f / f_n)^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor pompa 400 V / 50 Hz pada frekuensi 25 Hz (rasio 0,5) menerima tegangan kurva kuadratik 400 x (0,5)^2 = 100 V AC, jauh lebih rendah dibanding 200 V AC pada kurva linier sehingga rugi magnetisasi turun drastis. Latihan: hitung V_quad dan bandingkan dengan V_linier pada frekuensi 30 Hz untuk motor kipas 400 V / 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Subbab 5B (Kurva V/Hz Kuadratik untuk Beban Pompa dan Kipas Sentrifugal): Berfokus pada kontrol skalar V/Hz (V/f) untuk beban umum dan torsi kuadratik; kontrol vektor dan DTC dibahas di Bab 6. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Mengoptimalkan hemat energi sistem fluida yang diperdalam pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kurva V/Hz kuadratik pada konveyor berbeban berat sehingga motor gagal start akibat kekurangan torsi.</p>
  </details>
  <details>
  <summary><h3>C. Boost Tegangan Rendah (IR Compensation / Torque Boost)</h3></summary>
  <p><strong>Catatan:</strong> Mengompensasi jatuh tegangan resistansi stator R_s pada frekuensi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung besar tambahan tegangan boost (V atau %) pada kecepatan sangat rendah.</p>
  <h4>Poin bahasan</h4><p>Pada frekuensi 2–10 Hz, reaktansi induktif stator mengecil sehingga resistansi belitan stator R_s menyerap porsi tegangan yang besar dan melemahkan torsi. Fitur Torque Boost menambahkan tegangan ekstra beberapa persen untuk memulihkan torsi start. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_boost: tambahan tegangan awal (V). R_s: resistansi fasa stator (ohm). I_s: arus stator (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_drop_Rs = I_s x R_s; setelan boost tipikal 2%–6% dari V_n (dijaga jangan sampai inti jenuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 7,5 kW (400 V, I_n = 15 A, R_s = 0,68 ohm/fasa) mengalami jatuh tegangan fasa R_s x I_s = 10,2 V (tegangan saluran ≈ √3 x 10,2 = 17,7 V atau 4,4% dari 400 V), sehingga VFD disetel torque boost 4,5%. Latihan: hitung jatuh tegangan saluran dan persen boost untuk motor 11 kW (400 V, I_n = 21 A, R_s = 0,42 ohm/fasa).</p>
  <h4>Batas Cakupan</h4><p>Subbab 5C (Boost Tegangan Rendah (IR Compensation / Torque Boost)): Berfokus pada kontrol skalar V/Hz (V/f) untuk beban umum dan torsi kuadratik; kontrol vektor dan DTC dibahas di Bab 6. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Mengurangi kebutuhan beralih ke mode Vector Control pada beban start sedang.</p>
  <h4>Kesalahan umum</h4><p>Menyetel manual torque boost hingga 15% yang membuat motor panas berlebih saat diam atau berputar pelan tanpa beban.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi Slip (Slip Compensation) pada Kontrol V/Hz</h3></summary>
  <p><strong>Catatan:</strong> Koreksi frekuensi keluaran otomatis saat beban poros berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung frekuensi keluaran terkoreksi agar kecepatan poros tetap stabil ketika beban meningkat.</p>
  <h4>Poin bahasan</h4><p>Pada kontrol V/Hz murni, peningkatan beban memperbesar slip sehingga kecepatan poros turun. Fitur kompensasi slip memperkirakan arus torsi motor dan secara otomatis menaikkan frekuensi f_out sebesar frekuensi slip. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>f_slip: frekuensi slip nominal (Hz). I_aktif: arus pembentuk torsi aktual (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_slip_n = ((n_s - n_r_n) / n_s) x f_n; f_out = f_ref + f_slip_n x (I_aktif / I_aktif_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 4 kutub 50 Hz (n_s = 1.500 rpm, n_r_n = 1.455 rpm) memiliki f_slip_n = (45/1.500) x 50 = 1,50 Hz; saat motor disetel referensi 40 Hz pada beban penuh (100%), kompensasi slip menaikkan keluaran ke f_out = 40 + 1,50 = 41,50 Hz agar poros tetap di sekitar 1.200 rpm. Latihan: hitung f_slip_n dan f_out pada referensi 35 Hz serta beban 75% untuk motor 4 kutub 50 Hz dengan n_r_n = 1.464 rpm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 5D (Kompensasi Slip (Slip Compensation) pada Kontrol V/Hz): Berfokus pada kontrol skalar V/Hz (V/f) untuk beban umum dan torsi kuadratik; kontrol vektor dan DTC dibahas di Bab 6. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Keterbatasan akurasi kompensasi slip dijembatani oleh Sensorless Vector Control pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyetel kompensasi slip 100% pada dua motor yang digerakkan satu VFD secara paralel sehingga arus terbagi tidak merata.</p>
  </details>
  <details>
  <summary><h3>E. Pengaturan Ramp Akselerasi, Deselerasi, dan Kurva S</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan trip arus lebih saat percepatan dan kejut mekanik konveyor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung torsi akselerasi dari waktu ramp dan momen inersia sistem.</p>
  <h4>Poin bahasan</h4><p>Ramp linier menaikkan frekuensi secara konstan dari 0 ke f_n selama t_acc. Kurva S melunakkan sudut awal dan akhir ramp guna mencegah botol jatuh pada konveyor, hentakan sabuk, atau palu air (water hammer) pada pipa. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_acc: waktu akselerasi (s). T_acc: torsi percepatan tambahan (N.m). J_tot: inersia total (kg.m^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_acc = J_tot x (omega_n / t_acc); T_total = T_beban + T_acc.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sistem dengan J_tot = 4,0 kg.m^2 dipercepat dari 0 ke 1.480 rpm (omega_n = 155,0 rad/s) dalam t_acc = 10 s membutuhkan torsi percepatan T_acc = 4,0 x (155,0 / 10) = 62,0 N.m di atas torsi beban gesek. Latihan: hitung T_acc apabila waktu ramp t_acc dipercepat menjadi 6 s untuk sistem yang sama dengan J_tot = 5,5 kg.m^2 hingga 1.450 rpm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 5E (Pengaturan Ramp Akselerasi, Deselerasi, dan Kurva S): Berfokus pada kontrol skalar V/Hz (V/f) untuk beban umum dan torsi kuadratik; kontrol vektor dan DTC dibahas di Bab 6. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Diintegrasikan dengan fungsi dynamic braking (Bab 3) dan water hammer control (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menyetel ramp akselerasi 2 detik pada blower besar sehingga VFD tertahan di current limit atau trip overcurrent.</p>
  </details>
  <details>
  <summary><h3>F. Frekuensi Loncat (Skip Frequency) untuk Menghindari Resonansi Mekanik</h3></summary>
  <p><strong>Catatan:</strong> Pemblokiran pita frekuensi kritis guna melindungi struktur kipas dan ducting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan batas bawah dan atas pita skip frequency di sekitar titik resonansi terukur.</p>
  <h4>Poin bahasan</h4><p>Pada putaran tertentu, frekuensi getaran poros kipas atau pompa dapat berimpit dengan frekuensi alami rangka baja (resonansi). VFD menyediakan fitur skip frequency yang melompati pita terlarang secara cepat saat ramp. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>f_res: frekuensi resonansi mekanik (Hz). bw_skip: lebar pita larang (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_skip_bawah = f_res - (bw_skip / 2); f_skip_atas = f_res + (bw_skip / 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: getaran struktur ducting terukur memuncak pada 32,0 Hz dengan lebar pita resonansi 3,0 Hz; setelan skip frequency adalah 30,5 Hz hingga 33,5 Hz sehingga motor hanya melintasinya saat akselerasi/deselerasi tanpa pernah menetap. Latihan: hitung batas bawah dan atas pita skip bila resonansi terukur pada 24,5 Hz dengan lebar pita pengaman 4,0 Hz.</p>
  <h4>Batas Cakupan</h4><p>Subbab 5F (Frekuensi Loncat (Skip Frequency) untuk Menghindari Resonansi Mekanik): Berfokus pada kontrol skalar V/Hz (V/f) untuk beban umum dan torsi kuadratik; kontrol vektor dan DTC dibahas di Bab 6. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Diverifikasi saat komisioning uji spektrum kecepatan pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang skip frequency tepat di titik kerja utama proses sehingga PID berosilasi terus-menerus di tepi pita.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Vector Control (Field-Oriented Control) dan Direct Torque Control</h2></summary>
<p><strong>Catatan:</strong> Pemisahan kontrol fluks dan torsi ala motor DC pada motor induksi (sensorless, closed-loop, dan DTC).</p>
  <details>
  <summary><h3>A. Prinsip Dasar Transformasi Clarke-Park (Sumbu d-q)</h3></summary>
  <p><strong>Catatan:</strong> Dekomposisi arus stator tiga fasa menjadi komponen fluks I_d dan torsi I_q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung komponen arus I_d, I_q, dan arus total stator I_s pada motor induksi.</p>
  <h4>Poin bahasan</h4><p>Field-Oriented Control (FOC) memetakan arus tiga fasa (u, v, w) ke kerangka koordinat putar d-q yang mengunci vektor fluks rotor. Dengan demikian, arus pembentuk fluks (I_d) dan arus pembentuk torsi (I_q) dapat diatur secara independen layaknya motor DC terpisah. Sumber: <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_d: arus sumbu langsung / fluks (A). I_q: arus sumbu kuadratur / torsi (A). I_s: arus stator total (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_s = √(I_d^2 + I_q^2); T_e sebanding dengan hasil kali (I_d x I_q).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor beroperasi dengan arus magnetisasi I_d = 12 A dan arus torsi beban I_q = 24 A; arus total stator adalah I_s = √(12^2 + 24^2) = √720 = 26,83 A. Latihan: hitung arus total stator I_s dan rasio I_q/I_d bila I_d = 15 A dan I_q = 36 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 6A (Prinsip Dasar Transformasi Clarke-Park (Sumbu d-q)): Berfokus pada vector control (FOC) dan Direct Torque Control (DTC); integrasi kontrol PID internal dibahas di Bab 7. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis Sensorless Vector Control dan Closed-Loop Vector Control.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh arus pelat nama motor adalah arus torsi tanpa menyisihkan porsi arus magnetisasi I_d.</p>
  </details>
  <details>
  <summary><h3>B. Sensorless Vector Control (Open-Loop Vector)</h3></summary>
  <p><strong>Catatan:</strong> Estimasi fluks dan kecepatan rotor menggunakan model matematis motor tanpa encoder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan batas akurasi kecepatan, rentang pengaturan, dan syarat auto-tuning pada mode sensorless.</p>
  <h4>Poin bahasan</h4><p>Sensorless Vector Control menggunakan parameter stator dan rotor hasil auto-tuning untuk memperkirakan posisi fluks rotor dari tegangan dan arus keluaran VFD. Metode ini umum mencapai regulasi kecepatan ±0,5% dan torsi penuh hingga sekitar 1–2 Hz. Sumber: <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>n_err: simpangan kecepatan maksimum (rpm). R_s, L_s, L_m: parameter model rangkaian ekuivalen motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Toleransi kecepatan ≈ ±0,5% x n_n; rentang torsi tipikal 1:20 hingga 1:50 tanpa encoder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 1.460 rpm yang dijalankan pada mode sensorless (±0,5%) memiliki deviasi kecepatan maksimum sekitar ±0,005 x 1.460 = ±7,3 rpm pada perubahan beban mendadak. Latihan: hitung batas deviasi kecepatan (rpm) pada mode sensorless (±0,4%) dibanding V/Hz (±3%) untuk motor 1.470 rpm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 6B (Sensorless Vector Control (Open-Loop Vector)): Berfokus pada vector control (FOC) dan Direct Torque Control (DTC); integrasi kontrol PID internal dibahas di Bab 7. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan closed-loop vector control (dengan encoder) pada Subbab 6C.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan mode Sensorless Vector untuk dua motor yang terhubung paralel pada satu VFD sehingga model estimasi gagal.</p>
  </details>
  <details>
  <summary><h3>C. Closed-Loop Vector Control dengan Umpan Balik Encoder</h3></summary>
  <p><strong>Catatan:</strong> Kontrol torsi dan kecepatan presisi tinggi hingga 0 rpm (zero-speed full torque).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung resolusi sudut dan frekuensi pulsa keluaran encoder inkremental (HTL/TTL).</p>
  <h4>Poin bahasan</h4><p>Pada aplikasi crane, hoist, dan mesin ekstrusi presisi, pemasangan encoder inkremental pada poros belakang motor memberikan informasi kecepatan dan posisi rotor secara langsung ke VFD sehingga torsi 100% dapat ditahan di kecepatan nol (0 rpm). Sumber: <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>PPR: Pulses Per Revolution (pulsa/putaran). f_enc: frekuensi pulsa encoder (kHz).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_enc = (n_rpm x PPR) / 60; resolusi sudut = 360° / (4 x PPR) pada mode kuadratur x4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: encoder 1.024 PPR pada motor 1.500 rpm menghasilkan frekuensi pulsa f_enc = (1.500 x 1.024) / 60 = 25,6 kHz dan resolusi kuadratur x4 sebesar 360 / 4.096 = 0,088°/hit. Latihan: hitung f_enc (kHz) dan resolusi sudut kuadratur x4 untuk encoder 2.048 PPR pada motor 1.800 rpm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 6C (Closed-Loop Vector Control dengan Umpan Balik Encoder): Berfokus pada vector control (FOC) dan Direct Torque Control (DTC); integrasi kontrol PID internal dibahas di Bab 7. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Pengkabelan sinyal encoder berpelindung (shielded) dibahas pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kabel encoder tak berpelindung bersebelahan dengan kabel daya keluaran VFD sehingga pulsa terganggu derau.</p>
  </details>
  <details>
  <summary><h3>D. Direct Torque Control (DTC) dan Respons Dinamis Ultra-Cepat</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian langsung fluks dan torsi stator tanpa modulator PWM tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan waktu respons torsi DTC terhadap V/Hz dan PWM vector konvensional.</p>
  <h4>Poin bahasan</h4><p>Direct Torque Control menghitung fluks stator dan torsi elektromagnetik setiap sekitar 25 mikrodetik, lalu langsung memilih vektor pensaklaran IGBT optimal melalui tabel logika hysteresis tanpa modulator segitiga terpisah. Sumber: <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_resp: waktu respons torsi langkah (ms). f_loop: frekuensi siklus kendali (kHz).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_loop = 1 / T_siklus; untuk T_siklus = 25 us diperoleh f_loop = 40 kHz dengan respons torsi tipikal 1–5 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: bila sebuah drive DTC membutuhkan waktu respons torsi t_resp = 2,5 ms dibanding drive V/Hz standar 150 ms, respons dinamis DTC lebih cepat sebesar 150 / 2,5 = 60 kali. Latihan: hitung f_loop (kHz) apabila waktu siklus kontrol estimator adalah 40 us dan bandingkan rasio kecepatan terhadap drive berrespons 120 ms (DTC = 4 ms).</p>
  <h4>Batas Cakupan</h4><p>Subbab 6D (Direct Torque Control (DTC) dan Respons Dinamis Ultra-Cepat): Berfokus pada vector control (FOC) dan Direct Torque Control (DTC); integrasi kontrol PID internal dibahas di Bab 7. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Merupakan bagian penting dari arsitektur pengendali modern pada referensi teknis ABB Drives.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan filter sinus besar di keluaran drive DTC tanpa menyesuaikan mode kontrol sehingga estimator fluks terganggu.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Auto-Tuning Motor (Static vs Rotational ID Run)</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi resistansi stator, induktansi bocor, dan arus magnetisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih metode auto-tuning diam (static) atau berputar (rotational) sesuai kondisi kopel mekanik.</p>
  <h4>Poin bahasan</h4><p>Sebelum Vector Control bekerja optimal, VFD harus melakukan uji identifikasi motor (ID Run) untuk mengukur parameter internal belitan. Uji static dapat dilakukan saat beban masih terkopel, sedangkan uji rotational memberikan akurasi terbaik saat poros bebas berputar. Sumber: <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>R_s: resistansi stator (ohm). L_sigma: induktansi bocor total (mH). I_0: arus tanpa beban (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>R_s diukur via injeksi arus DC rendah; I_0 dan L_m diukur pada putaran tanpa beban (rotational ID run).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada motor 15 kW (400 V, 28 A) hasil rotational ID run mencatat arus magnetisasi I_0 = 10,6 A (37,9% dari I_n); dengan demikian arus torsi maksimum tersedia pada I_n adalah I_q = √(28^2 - 10,6^2) = 25,9 A. Latihan: hitung I_q maksimum dan persentase I_0/I_n untuk motor 30 kW (56 A) dengan arus magnetisasi hasil ID run I_0 = 19,5 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 6E (Prosedur Auto-Tuning Motor (Static vs Rotational ID Run)): Berfokus pada vector control (FOC) dan Direct Torque Control (DTC); integrasi kontrol PID internal dibahas di Bab 7. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Termasuk dalam daftar periksa wajib komisioning pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan rotational ID run saat poros motor masih terkunci rem mekanik atau terkopel beban berat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Integrasi Kontrol PID Internal pada VFD</h2></summary>
<p><strong>Catatan:</strong> Pengendalian loop tertutup tekanan pipa, laju aliran, level tangki, atau suhu langsung dari dalam VFD.</p>
  <details>
  <summary><h3>A. Arsitektur Loop Tertutup PID: Setpoint, Feedback, dan Error</h3></summary>
  <p><strong>Catatan:</strong> Menggantikan kontroler PLC terpisah untuk proses satu variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung sinyal galat (error) terukur dan penskalaan transmitter 4–20 mA.</p>
  <h4>Poin bahasan</h4><p>Pengendali PID internal VFD membaca nilai aktual proses (PV) dari sensor 4–20 mA atau 0–10 V, membandingkannya dengan setpoint (SP), lalu mengubah frekuensi keluaran motor agar galat e(t) = SP - PV menuju nol. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>SP: Setpoint. PV: Process Variable. e: galat = SP - PV. I_sig: sinyal arus sensor (mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>PV = PV_min + ((I_sig - 4) / 16) x (PV_max - PV_min).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pemancar tekanan 4–20 mA berskala 0–10 bar mengirimkan arus 13,6 mA ke input analog VFD; tekanan terukur PV = 0 + ((13,6 - 4) / 16) x 10 = 6,0 bar. Bila SP = 6,5 bar, maka error e = +0,5 bar (PID menaikkan frekuensi). Latihan: hitung PV dan error e jika sensor 4–20 mA berskala 0–16 bar membaca 11,2 mA dengan setpoint SP = 8,0 bar.</p>
  <h4>Batas Cakupan</h4><p>Subbab 7A (Arsitektur Loop Tertutup PID: Setpoint, Feedback, dan Error): Berfokus pada penyetelan loop PID internal pada VFD; fungsi aplikasi cerdas pompa/kipas dibahas di Bab 8. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Integrasi logika Sleep/Wake berbasis PID diuraikan pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Salah menyetel arah aksi PID (direct vs reverse) sehingga saat tekanan naik, VFD malah semakin mempercepat pompa.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Aksi Proporsional (P), Integral (I), dan Derivatif (D)</h3></summary>
  <p><strong>Catatan:</strong> Kontribusi masing-masing suku terhadap respons transien dan error tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung keluaran sinyal kontrol PID sesaat dalam persen frekuensi dari nilai gain K_p, T_i, dan T_d.</p>
  <h4>Poin bahasan</h4><p>Suku proporsional (K_p) bereaksi cepat terhadap besar error; suku integral (T_i) menghapus selisih tunak (steady-state offset); suku derivatif (T_d) meredam overshoot namun jarang diaktifkan pada proses berisik seperti aliran air. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>K_p: gain proporsional. T_i: waktu integral (s). T_d: waktu derivatif (s). u(t): keluaran PID (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>u = K_p x [e + (1/T_i) x integral(e dt) + T_d x (de/dt)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada suatu langkah error konstan e = 10% dengan K_p = 1,5 dan T_i = 5 s (T_d = 0), setelah selang waktu 2 s kontribusi proporsional adalah 1,5 x 10% = 15% dan kontribusi integral adalah 1,5 x (10% x 2 / 5) = 6%, sehingga keluaran total u = 21%. Latihan: hitung keluaran total u setelah 3 s untuk error konstan e = 8%, K_p = 2,0, dan T_i = 6 s.</p>
  <h4>Batas Cakupan</h4><p>Subbab 7B (Perhitungan Aksi Proporsional (P), Integral (I), dan Derivatif (D)): Berfokus pada penyetelan loop PID internal pada VFD; fungsi aplikasi cerdas pompa/kipas dibahas di Bab 8. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Teknik tuning praktis Ziegler-Nichols dan penyesuaian lapangan dibahas pada Subbab 7C.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan gain derivatif (D) tinggi pada sistem pompa sehingga VFD berburu naik-turun akibat riak sensor tekanan.</p>
  </details>
  <details>
  <summary><h3>C. Metode Tuning Praktis PID pada Aplikasi Pompa dan Kipas</h3></summary>
  <p><strong>Catatan:</strong> Langkah aman menyetel K_p dan T_i tanpa memicu osilasi tekanan pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan aturan tuning empiris dan mengevaluasi overshoot respons langkah.</p>
  <h4>Poin bahasan</h4><p>Pada sistem pompa/kipas berkonstanta waktu detik hingga puluhan detik, tuning dimulai dengan T_d = 0, K_p kecil (0,5–1,0), dan T_i besar (10–20 s). Setelah sistem stabil, K_p dinaikkan bertahap lalu T_i diturunkan secukupnya agar error cepat hilang. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>K_u: gain kritis osilasi. P_u: periode osilasi kritis (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan PI Ziegler-Nichols konservatif: K_p = 0,45 x K_u; T_i = 0,83 x P_u.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: saat pengujian uji coba pompa, osilasi kontinu mulai muncul pada K_u = 2,4 dengan periode P_u = 12 s; setelan awal PI Ziegler-Nichols menjadi K_p = 0,45 x 2,4 = 1,08 dan T_i = 0,83 x 12 = 9,96 s (dibulatkan 10 s). Latihan: hitung K_p dan T_i PI Ziegler-Nichols jika K_u = 3,2 dan periode osilasi P_u = 8,5 s.</p>
  <h4>Batas Cakupan</h4><p>Subbab 7C (Metode Tuning Praktis PID pada Aplikasi Pompa dan Kipas): Berfokus pada penyetelan loop PID internal pada VFD; fungsi aplikasi cerdas pompa/kipas dibahas di Bab 8. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Diperiksa saat pengujian respons dinamis gangguan beban pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyetel waktu integral T_i terlalu kecil (&lt; 1 s) pada pipa panjang yang menimbulkan gelombang tekanan berosilasi.</p>
  </details>
  <details>
  <summary><h3>D. Batas Frekuensi Minimum/Maksimum dan Anti-Windup Integral</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kejenuhan integrator saat katup tertutup atau permintaan melebihi kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan batas bawah f_min pompa agar tidak mengalami overheating dan membatasi output PID.</p>
  <h4>Poin bahasan</h4><p>Saat pompa tidak mampu mencapai setpoint meski sudah 50 Hz, suku integral terus menumpuk (windup) sehingga butuh waktu lama untuk turun saat permintaan berkurang. Anti-windup menghentikan akumulasi integral saat keluaran menyentuh f_max atau f_min. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>f_min: frekuensi minimum aman (Hz). f_max: frekuensi maksimum (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_min pompa sentrifugal umumnya 20–30 Hz agar head cukup melampaui head statis dan pendinginan motor terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pompa booster memiliki head statis H_stat = 16 m dan head nominal pada 50 Hz sebesar H_nom = 40 m; frekuensi minimum agar air mulai mengalir adalah f_min = 50 x √(16 / 40) = 31,6 Hz (disetel 32 Hz). Latihan: hitung f_min agar pompa berhead nominal 64 m (50 Hz) dapat melampaui head statis 25 m.</p>
  <h4>Batas Cakupan</h4><p>Subbab 7D (Batas Frekuensi Minimum/Maksimum dan Anti-Windup Integral): Berfokus pada penyetelan loop PID internal pada VFD; fungsi aplikasi cerdas pompa/kipas dibahas di Bab 8. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjadi pemicu fungsi Sleep Mode ketika PID terus berada pada f_min pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pompa berputar pada 10 Hz selama berjam-jam dengan katup satu arah tertutup sehingga air di rumah pompa mendidih.</p>
  </details>
  <details>
  <summary><h3>E. Filter Input Analog dan Deteksi Kabel Sensor Putus (4–20 mA Break)</h3></summary>
  <p><strong>Catatan:</strong> Mengamankan sistem PID dari derau sinyal dan kehilangan umpan balik sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung konstanta waktu filter analog RC/digital dan ambang deteksi wire-break.</p>
  <h4>Poin bahasan</h4><p>Keunggulan sinyal 4–20 mA dibanding 0–10 V adalah adanya live zero (4 mA). Bila kabel sensor putus, arus turun ke 0 mA sehingga VFD dapat memicu alarm atau beralih ke mode frekuensi aman (fallback speed) alih-alih memacu pompa ke 50 Hz. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_break: ambang putus kabel (umumnya &lt; 2,0 atau &lt; 3,0 mA). t_filt: konstanta waktu filter digital (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang alarm putus kabel I_sig &lt; 2,5 mA (di bawah batas minimum 4 mA); nilai aman 0–10 V tidak memiliki live zero.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sebuah pemancar tekanan menggunakan resistansi beban input VFD R_in = 250 ohm; pada arus normal 4–20 mA tegangan input berkisar 1,0–5,0 V DC, sedangkan ambang deteksi kabel putus 2,4 mA setara 2,4 mA x 250 ohm = 0,60 V DC. Latihan: hitung tegangan normal minimum, maksimum, dan ambang wire-break (2,2 mA) untuk input analog berimpedansi 500 ohm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 7E (Filter Input Analog dan Deteksi Kabel Sensor Putus (4–20 mA Break)): Berfokus pada penyetelan loop PID internal pada VFD; fungsi aplikasi cerdas pompa/kipas dibahas di Bab 8. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Pengkabelan sinyal analog terpisah dari kabel daya dibahas pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan konfigurasi aksi fallback saat sensor putus sehingga pompa bertekanan penuh hingga merusak pipa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Fungsi Aplikasi Cerdas: Sleep/Wake, Cascade, dan Flying Start</h2></summary>
<p><strong>Catatan:</strong> Otomasi pompa booster multi-unit, deteksi kering, dan penangkapan putaran rotor bebas.</p>
  <details>
  <summary><h3>A. Logika Sleep Mode dan Wake-Up pada Sistem Pompa Booster</h3></summary>
  <p><strong>Catatan:</strong> Mematikan motor saat aliran nol guna menghemat listrik dan mencegah panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan parameter f_sleep, t_sleep, dan tekanan bangun P_wake yang aman tanpa hunting.</p>
  <h4>Poin bahasan</h4><p>Ketika konsumsi air mendekati nol, frekuensi PID turun mencapai ambang f_sleep dan bertahan selama t_sleep sebelum VFD berhenti (sleep). Motor aktif kembali apabila tekanan pipa jatuh di bawah ambang P_wake. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>f_sleep: ambang frekuensi tidur (Hz). t_sleep: tunda tidur (s). P_wake: tekanan pemicu bangun (bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Histeresis bangun: P_wake = SP - delta_P_wake (umumnya 0,3–0,8 bar di bawah SP).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sistem booster bertekanan SP = 5,0 bar disetel f_sleep = 32 Hz, t_sleep = 20 s, dan delta_P_wake = 0,6 bar; maka pompa tidur setelah 20 s pada 32 Hz dan bangun kembali saat tekanan turun ke P_wake = 5,0 - 0,6 = 4,4 bar. Latihan: tentukan P_wake dan f_sleep aman bila SP = 6,2 bar, histeresis 12%, dan batas bawah pompa 30 Hz.</p>
  <h4>Batas Cakupan</h4><p>Subbab 8A (Logika Sleep Mode dan Wake-Up pada Sistem Pompa Booster): Berfokus pada fungsi aplikasi cerdas (sleep/wake, cascade, flying start); antarmuka I/O dan fieldbus dibahas di Bab 9. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Mengurangi konsumsi listrik pada jam beban rendah seperti dibahas pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyetel selisih P_wake terlalu sempit (0,05 bar) sehingga pompa terus hidup-mati setiap beberapa detik (short cycling).</p>
  </details>
  <details>
  <summary><h3>B. Kontrol Kaskade Multi-Pompa (Master-Follower / Lead-Lag)</h3></summary>
  <p><strong>Catatan:</strong> Mengatur 2 hingga 4 pompa dari satu VFD untuk rentang aliran sangat lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kapasitas aliran gabungan dan ambang frekuensi staging/destaging pompa tambahan.</p>
  <h4>Poin bahasan</h4><p>Pada sistem kaskade, VFD mengendalikan pompa utama (lead) sambil menyalakan pompa tambahan (lag) secara DOL atau soft-start ketika kebutuhan mencapai frekuensi maksimum f_stage. Rotasi urutan jam kerja (alternation) menyeimbangkan keausan pompa. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_total: aliran gabungan (m^3/jam). f_stage: ambang menyalakan pompa lag (Hz). f_destage: ambang mematikan (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_total = Q_DOL + (f_VFD / f_n) x Q_VFD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dua pompa identik masing-masing 40 m^3/jam (50 Hz); ketika pompa lag menyala penuh (DOL = 40 m^3/jam) dan pompa lead turun ke 37,5 Hz, total aliran Q_total = 40 + (37,5 / 50) x 40 = 70,0 m^3/jam. Latihan: hitung frekuensi pompa lead yang dibutuhkan pada sistem 3 pompa (masing-masing 50 m^3/jam, 2 lag DOL aktif) untuk mencapai target aliran 132 m^3/jam.</p>
  <h4>Batas Cakupan</h4><p>Subbab 8B (Kontrol Kaskade Multi-Pompa (Master-Follower / Lead-Lag)): Berfokus pada fungsi aplikasi cerdas (sleep/wake, cascade, flying start); antarmuka I/O dan fieldbus dibahas di Bab 9. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Dapat terhubung dengan starter DOL pada Buku 02 untuk pompa lag.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan pompa lag tanpa jeda tunda (staging delay) sehingga tekanan melonjak tajam akibat transien sesaat.</p>
  </details>
  <details>
  <summary><h3>C. Pengisian Pipa Lambat (Pipe Fill Mode) dan Anti Water Hammer</h3></summary>
  <p><strong>Catatan:</strong> Mengeluarkan udara dan mengisi pipa kosong secara bertahap sebelum PID mengambil alih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung laju pengisian volumetrik dan durasi pipe fill yang aman.</p>
  <h4>Poin bahasan</h4><p>Saat sistem dihidupkan dengan pipa kosong, PID cenderung langsung memacu pompa ke 50 Hz dan menimbulkan benturan hidraulik (water hammer). Mode Pipe Fill membatasi frekuensi pada tingkat rendah hingga tekanan mencapai ambang isi. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_pipa: volume pipa kosong (m^3). Q_fill: debit pengisian lambat (m^3/jam). t_fill: waktu isi (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_pipa = (pi / 4) x D^2 x L; t_fill = (V_pipa / Q_fill) x 60.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pipa DN100 (D = 0,10 m) sepanjang L = 200 m memiliki volume V_pipa = 0,7854 x (0,10)^2 x 200 = 1,571 m^3; bila diisi pada debit lambat Q_fill = 15 m^3/jam, durasi pengisian aman t_fill = (1,571 / 15) x 60 = 6,28 menit. Latihan: hitung V_pipa dan t_fill untuk pipa DN150 (D = 0,15 m) sepanjang 180 m dengan debit pengisian 24 m^3/jam.</p>
  <h4>Batas Cakupan</h4><p>Subbab 8C (Pengisian Pipa Lambat (Pipe Fill Mode) dan Anti Water Hammer): Berfokus pada fungsi aplikasi cerdas (sleep/wake, cascade, flying start); antarmuka I/O dan fieldbus dibahas di Bab 9. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Melindungi katup satu arah dan sambungan flange pada aplikasi pompa Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyerahkan kendali ke PID saat pipa masih berisi kantong udara.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Jalan Kering (Dry-Run Protection) Berbasis Kurva Arus/Daya</h3></summary>
  <p><strong>Catatan:</strong> Mematikan pompa secara otomatis ketika cairan di sisi isap habis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan ambang daya/arus minimum dry-run pada fungsi kecepatan operasi.</p>
  <h4>Poin bahasan</h4><p>Saat pompa kehilangan priming (kering), beban mekanik pada impeler anjlok sehingga arus torsi dan daya poros turun jauh di bawah kurva normalnya pada frekuensi yang sama. VFD membaca anomali ini untuk memicu alarm dan menghentikan pompa sebelum mechanical seal rusak. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>P_normal(f): daya poros normal pada frekuensi f. k_dry: ambang deteksi kering (umumnya 0,60–0,75).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_dry_trip = k_dry x P_normal(f) = k_dry x P_n x (f / f_n)^3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pompa 15 kW (50 Hz) berjalan pada 40 Hz sehingga daya normalnya P_normal = 15 x (40/50)^3 = 7,68 kW; dengan faktor k_dry = 0,65, proteksi jalan kering akan trip jika daya turun di bawah 0,65 x 7,68 = 4,99 kW selama waktu tunda. Latihan: hitung P_normal dan ambang P_dry_trip pada 45 Hz untuk pompa 30 kW (50 Hz) dengan k_dry = 0,70.</p>
  <h4>Batas Cakupan</h4><p>Subbab 8D (Deteksi Jalan Kering (Dry-Run Protection) Berbasis Kurva Arus/Daya): Berfokus pada fungsi aplikasi cerdas (sleep/wake, cascade, flying start); antarmuka I/O dan fieldbus dibahas di Bab 9. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Alternatif atau pelengkap sensor level tangki pada rangkaian pengaman Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu angka ambang daya tetap untuk semua frekuensi sehingga memicu trip palsu saat pompa melambat.</p>
  </details>
  <details>
  <summary><h3>E. Flying Start (Catching a Spinning Motor) pada Kipas dan Blower</h3></summary>
  <p><strong>Catatan:</strong> Menangkap kecepatan rotor yang masih berputar akibat angin balik atau trip sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung selisih frekuensi dan risiko lonjakan arus bila motor yang berputar di-start tanpa flying start.</p>
  <h4>Poin bahasan</h4><p>Kipas menara pendingin atau blower besar dapat terus berputar bebas oleh aliran angin alami atau sisa inersia setelah listrik padam singkat. Fitur flying start menyapu frekuensi keluaran untuk menemukan putaran aktual rotor lalu menyinkronkannya secara halus tanpa trip overcurrent. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>f_spin: frekuensi ekuivalen putaran bebas rotor (Hz). t_search: durasi pencarian kecepatan (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_spin = (n_spin x p) / 120; syarat sinkron halus: |f_VFD - f_spin| ≤ f_slip_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kipas 4 kutub masih berputar 960 rpm saat listrik pulih; frekuensi ekuivalennya adalah f_spin = (960 x 4) / 120 = 32,0 Hz. Dengan mengaktifkan flying start, VFD langsung mulai pada sekitar 32 Hz lalu melakukan ramp ke setpoint. Latihan: hitung f_spin untuk blower 6 kutub yang berputar mundur/maju pada 540 rpm sebelum di-start ulang.</p>
  <h4>Batas Cakupan</h4><p>Subbab 8E (Flying Start (Catching a Spinning Motor) pada Kipas dan Blower): Berfokus pada fungsi aplikasi cerdas (sleep/wake, cascade, flying start); antarmuka I/O dan fieldbus dibahas di Bab 9. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Diuji pada simulasi kehilangan daya sesaat (power dip) dalam FAT/SAT Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memaksa start dari 0 Hz pada kipas yang masih berputar cepat sehingga memicu pengereman kejut dan trip overvoltage.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Antarmuka I/O, Fieldbus, dan Integrasi PLC/SCADA</h2></summary>
<p><strong>Catatan:</strong> Pengkabelan terminal kendali digital/analog, Modbus RTU/TCP, PROFINET, dan EtherNet/IP.</p>
  <details>
  <summary><h3>A. Terminal I/O Digital (Sinking/NPN vs Sourcing/PNP) dan Relay Status</h3></summary>
  <p><strong>Catatan:</strong> Pemasangan sinyal Start/Stop, Reverse, Preset Speed, dan sinyal Fault/Run.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang pengkabelan kendali 2-kawat dan 3-kawat yang tahan gangguan serta gagal-aman (fail-safe).</p>
  <h4>Poin bahasan</h4><p>Input digital VFD umumnya mendukung mode PNP (sourcing, +24 V DC aktif) atau NPN (sinking, 0 V aktif). Pemilihan kontak relay Normally Closed (NC) pada sinyal fault dan Emergency Stop menjamin kondisi aman saat kabel putus. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_DI: arus input digital (mA). V_aux: catu daya kontrol internal (+24 V DC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beban catu daya internal total I_total = jumlah(I_DI_aktif) + I_sensor ≤ I_aux_max (umumnya 150–250 mA).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: terminal +24 V DC internal VFD berkapasitas 200 mA menyuplai 6 input digital (masing-masing 8 mA), 1 sensor tekanan 4–20 mA (maks 22 mA), dan 1 lampu indikator LED 35 mA; total arus 6x8 + 22 + 35 = 105 mA (aman, sisa cadangan 95 mA). Latihan: hitung total arus dan margin sisa untuk catu internal 180 mA dengan 5 DI (10 mA), 2 sensor (20 mA masing-masing), dan relay bantu koil 90 mA.</p>
  <h4>Batas Cakupan</h4><p>Subbab 9A (Terminal I/O Digital (Sinking/NPN vs Sourcing/PNP) dan Relay Status): Berfokus pada antarmuka I/O, fieldbus, serta integrasi PLC/SCADA; dampak kualitas daya dan harmonisa dibahas di Bab 10. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Diintegrasikan dengan interlock MCC dari Buku 01 dan keselamatan STO pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membebani terminal +24 V DC internal VFD di atas batas maksimum sehingga catu daya kontrol mati dan VFD reset.</p>
  </details>
  <details>
  <summary><h3>B. Protokol Komunikasi Serial Modbus RTU (RS-485) pada VFD</h3></summary>
  <p><strong>Catatan:</strong> Topologi daisy-chain, pengalamatan node, baud rate, dan resistor terminasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung waktu siklus polling dan kebutuhan resistor terminasi jalur RS-485.</p>
  <h4>Poin bahasan</h4><p>Modbus RTU melalui RS-485 tetap populer karena murah dan tahan lama untuk jaringan pompa/HVAC. Seluruh VFD dihubungkan secara daisy-chain (tanpa cabang bintang panjang) dengan resistor terminasi 120 ohm di kedua ujung fisik jaringan. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_frame: waktu kirim satu frame (ms). N_node: jumlah VFD dalam satu bus (maks 31 tanpa repeater).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_bit = 1 / baud_rate; pada format 11 bit/karakter, t_char = 11 / baud_rate.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada baud rate 9.600 bps (11 bit/karakter), satu frame permintaan + balasan 20 byte memakan waktu 20 x 11 / 9.600 = 22,9 ms; dengan jeda proses 15 ms per VFD, satu siklus polling 10 VFD membutuhkan sekitar 10 x (22,9 + 15) = 379 ms. Latihan: hitung waktu satu siklus polling 12 VFD pada baud rate 19.200 bps (22 byte total/node, jeda 10 ms).</p>
  <h4>Batas Cakupan</h4><p>Subbab 9B (Protokol Komunikasi Serial Modbus RTU (RS-485) pada VFD): Berfokus pada antarmuka I/O, fieldbus, serta integrasi PLC/SCADA; dampak kualitas daya dan harmonisa dibahas di Bab 10. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Pengkabelan berpelindung RS-485 terpisah dari kabel daya dibahas pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang topologi bintang (star) atau lupa mengaktifkan resistor terminasi 120 ohm pada kabel &gt; 100 m.</p>
  </details>
  <details>
  <summary><h3>C. Jaringan Industrial Ethernet: Modbus TCP, EtherNet/IP, dan PROFINET</h3></summary>
  <p><strong>Catatan:</strong> Integrasi real-time berkecepatan tinggi dengan PLC dan SCADA modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kebutuhan bandwidth jaringan dan merancang struktur telegram kontrol-status (Control/Status Word).</p>
  <h4>Poin bahasan</h4><p>Ethernet industri menyediakan pemantauan diagnostik kaya (arus fasa, tegangan DC link, suhu IGBT, energi kWh, dan riwayat trip) sekaligus waktu siklus kendali di bawah 10 ms pada topologi star atau ring (MRP/DLR). Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>BW: kebutuhan bandwidth (kbps). S_pkt: ukuran paket data (byte). f_update: frekuensi pembaruan (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>BW_bps = S_pkt x 8 x f_update x N_drive (ditambah overhead protokol ~20%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jaringan PROFINET mengendalikan 20 VFD dengan ukuran telegram 64 byte per arah (128 byte dua arah) pada pembaruan 100 Hz (10 ms); bandwidth data bersih = 128 x 8 x 100 x 20 = 2.048 kbps (≈ 2,05 Mbps, atau ~2,46 Mbps dengan overhead 20%). Latihan: hitung bandwidth (Mbps) termasuk overhead 25% untuk 32 VFD dengan 80 byte dua arah pada pembaruan 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Subbab 9C (Jaringan Industrial Ethernet: Modbus TCP, EtherNet/IP, dan PROFINET): Berfokus pada antarmuka I/O, fieldbus, serta integrasi PLC/SCADA; dampak kualitas daya dan harmonisa dibahas di Bab 10. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Data kWh dan suhu dikirim ke sistem pemantauan pemeliharaan prediktif pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan VFD dan kamera CCTV kantor pada satu subnet Ethernet datar tanpa VLAN atau switch terkelola.</p>
  </details>
  <details>
  <summary><h3>D. Konfigurasi Failsafe / Watchdog Komunikasi</h3></summary>
  <p><strong>Catatan:</strong> Aksi aman VFD ketika kabel jaringan putus atau PLC mengalami fault.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan timeout watchdog dan memilih respons aman sesuai jenis proses.</p>
  <h4>Poin bahasan</h4><p>Jika PLC berhenti mengirim perintah melalui fieldbus, watchdog komunikasi VFD mendeteksi tidak adanya telegram baru setelah t_wd dan menjalankan aksi terprogram: Coast to Stop, Ramp to Stop, Keep Last Speed, atau pindah ke Fallback Frequency. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_wd: batas waktu watchdog komunikasi (ms). t_cycle: waktu siklus polling PLC (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_wd aman biasanya 3 sampai 5 kali waktu siklus terlama (t_wd = 3–5 x t_cycle).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jaringan Modbus RTU memiliki waktu siklus polling 400 ms; menyetel watchdog t_wd = 5 x 400 ms = 2.000 ms (2,0 s) menghindari trip palsu akibat 1–2 paket hilang sementara tetap menghentikan motor cepat bila kabel putus. Latihan: hitung rentang t_wd aman (3x hingga 5x) untuk jaringan Ethernet dengan waktu siklus 25 ms.</p>
  <h4>Batas Cakupan</h4><p>Subbab 9D (Konfigurasi Failsafe / Watchdog Komunikasi): Berfokus pada antarmuka I/O, fieldbus, serta integrasi PLC/SCADA; dampak kualitas daya dan harmonisa dibahas di Bab 10. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Mencegah kecelakaan operasional pompa/konveyor dalam uji skenario kegagalan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan watchdog komunikasi sehingga motor tetap berputar pada 50 Hz selamanya meski PLC telah padam.</p>
  </details>
  <details>
  <summary><h3>E. Penskalaan Data Parameter (Reference Scaling) dan Pengukuran Energi kWh</h3></summary>
  <p><strong>Catatan:</strong> Mengubah satuan register integer 16-bit menjadi Hz, rpm, atau kW di HMI/SCADA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melakukan konversi nilai register mentah Modbus/PROFINET (0–16.384 atau 0–4.000 hex) ke satuan fisik.</p>
  <h4>Poin bahasan</h4><p>Banyak VFD mengirim perintah frekuensi atau arus dalam format integer berskala tetap (mis. 16.384 = 100% atau 1 unit = 0,01 Hz). Kesalahan penskalaan pada program PLC akan menyebabkan perintah kecepatan salah hingga ratusan persen. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>R_raw: nilai integer register mentah. R_full: nilai skala penuh (mis. 16.384 untuk 4000h). f_ref: frekuensi target (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>R_raw = (f_ref / f_max) x R_full.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: VFD berskala penuh R_full = 16.384 (mewakili f_max = 50 Hz); untuk memerintahkan frekuensi 32,5 Hz, PLC harus menulis R_raw = (32,5 / 50) x 16.384 = 10.650 (dibulatkan). Latihan: hitung nilai register integer R_raw untuk perintah kecepatan 42,0 Hz bila f_max = 60 Hz dan skala penuh R_full = 10.000.</p>
  <h4>Batas Cakupan</h4><p>Subbab 9E (Penskalaan Data Parameter (Reference Scaling) dan Pengukuran Energi kWh): Berfokus pada antarmuka I/O, fieldbus, serta integrasi PLC/SCADA; dampak kualitas daya dan harmonisa dibahas di Bab 10. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Memastikan akurasi pelaporan efisiensi energi pompa/kipas pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengirim angka 50 langsung ke register yang mengharapkan skala 0–16.384 sehingga motor hanya berputar 0,15 Hz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Dampak VFD terhadap Kualitas Daya dan Harmonisa</h2></summary>
<p><strong>Catatan:</strong> Sumber arus non-linier, THDi, TDD, rugi transformator, dan resonansi kapasitor kompensasi.</p>
  <details>
  <summary><h3>A. Perbedaan THDi, THDv, dan TDD (Total Demand Distortion)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa persentase THDi membesar saat beban ringan padahal arus harmonisa turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung THDi dan TDD dari spektrum harmonisa arus terhadap fundamental I_1 dan beban puncak I_L.</p>
  <h4>Poin bahasan</h4><p>THDi membandingkan arus harmonisa dengan arus fundamental sesaat I_1, sehingga saat motor berjalan pelan THDi tampak tinggi. Sebaliknya, IEEE 519 menggunakan TDD yang membandingkan arus harmonisa terhadap arus beban maksimum terpasang I_L. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_h: arus harmonisa orde ke-h (A). I_1: arus fundamental sesaat (A). I_L: arus beban maksimum permintaan (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>THDi = (√(sum I_h^2) / I_1) x 100%; TDD = (√(sum I_h^2) / I_L) x 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada beban parsial dengan I_L = 200 A, arus fundamental I_1 = 80 A, dan jumlah rms harmonisa √(I_5^2 + I_7^2 + ...) = 36 A; maka THDi = (36 / 80) x 100% = 45,0%, sedangkan TDD = (36 / 200) x 100% = 18,0%. Latihan: hitung THDi dan TDD apabila I_L = 150 A, I_1 = 60 A, I_5 = 21 A, I_7 = 12 A, dan I_11 = 6 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 10A (Perbedaan THDi, THDv, dan TDD (Total Demand Distortion)): Berfokus pada pembentukan harmonisa arus dan distorsi tegangan akibat VFD; standar batas IEEE 519 dibahas di Bab 11. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi kepatuhan standar IEEE 519 pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menilai pelanggaran standar IEEE 519 menggunakan nilai THDi beban ringan tanpa mengacu ke I_L (TDD).</p>
  </details>
  <details>
  <summary><h3>B. Faktor Daya Sebenarnya (TPF) vs Faktor Daya Pergeseran (DPF)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa bank kapasitor tidak bisa memperbaiki faktor daya distorsi harmonisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung True Power Factor (TPF) dari DPF dan THDi.</p>
  <h4>Poin bahasan</h4><p>Penyearah VFD membuat gelombang tegangan dan arus tetap hampir sefasa (DPF ≈ 0,96–0,98), namun distorsi gelombang arus menurunkan True Power Factor (TPF). Bank kapasitor koreksi hanya memperbaiki DPF, bukan komponen harmonisa. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>DPF: Displacement Power Factor (cos phi_1). TPF: True Power Factor = P / S.</p>
  <h4>Rumus &amp; prosedur</h4><p>TPF = DPF / √(1 + (THDi/100)^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: VFD 6 pulsa tanpa choke memiliki DPF = 0,97 dan THDi = 80% (0,80); maka faktor daya sebenarnya turun menjadi TPF = 0,97 / √(1 + 0,64) = 0,97 / 1,281 = 0,757. Dengan DC choke (THDi = 38%), TPF naik menjadi 0,97 / √(1 + 0,1444) = 0,907. Latihan: hitung TPF untuk VFD dengan DPF = 0,96 dan THDi = 45%, lalu bandingkan bila THDi ditekan menjadi 8%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 10B (Faktor Daya Sebenarnya (TPF) vs Faktor Daya Pergeseran (DPF)): Berfokus pada pembentukan harmonisa arus dan distorsi tegangan akibat VFD; standar batas IEEE 519 dibahas di Bab 11. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Memandu pemilihan solusi mitigasi harmonisa pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor koreksi faktor daya untuk menaikkan TPF VFD sehingga justru memicu resonansi.</p>
  </details>
  <details>
  <summary><h3>C. Pemanasan Tambahan pada Transformator (Faktor K / K-Factor)</h3></summary>
  <p><strong>Catatan:</strong> Dampak arus harmonisa terhadap rugi arus eddy belitan transformator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung K-Factor dari spektrum harmonisa arus per unit.</p>
  <h4>Poin bahasan</h4><p>Rugi arus eddy (eddy current loss) di dalam belitan transformator meningkat sebanding kuadrat frekuensi (h^2). Transformator standar harus di-derate atau diganti dengan tipe K-rated ketika melayani porsi beban VFD yang besar. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>i_h: rasio arus harmonisa orde ke-h terhadap arus RMS total (I_h / I_rms).</p>
  <h4>Rumus &amp; prosedur</h4><p>K = sum(i_h^2 x h^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: trafo melayani beban dengan arus per unit i_1 = 0,92, i_5 = 0,32, dan i_7 = 0,18 (cek: 0,92^2 + 0,32^2 + 0,18^2 = 0,981); maka K = (0,92^2 x 1) + (0,32^2 x 25) + (0,18^2 x 49) = 0,846 + 2,56 + 1,588 = 4,99 (diperlukan trafo minimal K-9 atau derating). Latihan: hitung K-Factor untuk beban dengan i_1 = 0,95, i_5 = 0,25, i_7 = 0,14, dan i_11 = 0,08.</p>
  <h4>Batas Cakupan</h4><p>Subbab 10C (Pemanasan Tambahan pada Transformator (Faktor K / K-Factor)): Berfokus pada pembentukan harmonisa arus dan distorsi tegangan akibat VFD; standar batas IEEE 519 dibahas di Bab 11. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan derating transformator dan kabel netral pada sistem penuh VFD.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan transformator distribusi beban penuh 100% ketika 80% bebannya berupa VFD 6 pulsa tanpa filter.</p>
  </details>
  <details>
  <summary><h3>D. Resonansi Paralel antara Bank Kapasitor PFC dan Induktansi Sistem</h3></summary>
  <p><strong>Catatan:</strong> Bahaya ledakan kapasitor dan trip sekring akibat frekuensi resonansi jatuh di orde ke-5 atau ke-7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung frekuensi dan orde resonansi paralel dari daya hubung singkat trafo dan kVAR kapasitor.</p>
  <h4>Poin bahasan</h4><p>Bank kapasitor tanpa detuning reactor membentuk rangkaian resonansi paralel dengan induktansi transformator. Bila frekuensi resonansinya berdekatan dengan harmonisa ke-5 (250 Hz) atau ke-7 (350 Hz), arus harmonisa dapat teramplifikasi berkali-kali lipat. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>S_sc: daya hubung singkat di bus (kVA). Q_cap: kapasitas bank kapasitor (kVAR). h_r: orde resonansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>h_r = √(S_sc / Q_cap); f_r = h_r x f_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: panel yang disuplai trafo 1.000 kVA (Z = 5%, S_sc = 20.000 kVA) memiliki bank kapasitor tanpa reaktor sebesar Q_cap = 800 kVAR; orde resonansi h_r = √(20.000 / 800) = √25 = 5,0 (tepat di orde harmonisa ke-5 = 250 Hz, sangat berbahaya!). Latihan: hitung orde resonansi h_r dan frekuensi f_r (50 Hz) jika trafo 1.600 kVA (Z = 6%, S_sc = 26.667 kVA) dipasangi bank kapasitor 550 kVAR.</p>
  <h4>Batas Cakupan</h4><p>Subbab 10D (Resonansi Paralel antara Bank Kapasitor PFC dan Induktansi Sistem): Berfokus pada pembentukan harmonisa arus dan distorsi tegangan akibat VFD; standar batas IEEE 519 dibahas di Bab 11. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Solusi pemasangan detuned reactor (7% / 189 Hz atau 14% / 134 Hz) dijelaskan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan kapasitor kompensasi murni pada pabrik yang baru saja memasang banyak VFD tanpa menghitung h_r.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Harmonisa pada Generator Darurat (Genset)</h3></summary>
  <p><strong>Catatan:</strong> Distorsi tegangan tinggi akibat impedansi subtransien genset yang besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung rasio beban VFD terhadap kapasitas genset serta aturan ukuran minimum genset.</p>
  <h4>Poin bahasan</h4><p>Generator diesel memiliki reaktansi subtransien X''_d 3 sampai 4 kali lebih besar daripada transformator utilitas. Akibatnya, arus harmonisa VFD menyebabkan distorsi tegangan (THDv) jauh lebih parah pada mode genset dan dapat membuat AVR gagal mengatur tegangan. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>X''_d: reaktansi subtransien generator (%). kVA_gen: kapasitas semu generator (kVA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: tanpa mitigasi harmonisa, kVA_gen ≥ 2,0–2,5 x daya total VFD 6 pulsa; dengan AFE/filter THDi &lt; 8%, rasio dapat turun ke ≈ 1,2–1,3 x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: gedung memiliki beban pompa darurat VFD 6 pulsa total 100 kW (≈ 110 kVA); bila tanpa filter harmonisa (rasio 2,2x), genset minimal harus berkapasitas 2,2 x 110 = 242 kVA (pilih 250 kVA atau pasang filter harmonisa agar cukup 160 kVA). Latihan: hitung kapasitas minimum genset untuk beban VFD total 180 kVA apabila digunakan VFD 6 pulsa tanpa filter (faktor 2,3x) dibanding VFD dengan filter harmonisa pasif (faktor 1,3x).</p>
  <h4>Batas Cakupan</h4><p>Subbab 10E (Dampak Harmonisa pada Generator Darurat (Genset)): Berfokus pada pembentukan harmonisa arus dan distorsi tegangan akibat VFD; standar batas IEEE 519 dibahas di Bab 11. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Pertimbangan desain sistem darurat gedung dan instalasi pengolahan air pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang genset berkapasitas hanya 1,1x daya VFD 6 pulsa sehingga AVR terganggu saat uji beban penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Standar Harmonisa IEEE 519 dan Evaluasi PCC</h2></summary>
<p><strong>Catatan:</strong> Titik sambung bersama (PCC), rasio arus hubung singkat I_sc/I_L, dan tabel batas distorsi.</p>
  <details>
  <summary><h3>A. Penentuan Point of Common Coupling (PCC) dan Rasio I_sc / I_L</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik ukur hukum antara utilitas listrik dan instalasi pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung arus hubung singkat simetris I_sc dan rasio I_sc / I_L untuk menentukan baris batas IEEE 519.</p>
  <h4>Poin bahasan</h4><p>Batas harmonisa IEEE 519 berlaku di PCC (umumnya sisi primer transformator pelanggan atau bus bersama antarpelanggan). Semakin kuat jaringan listrik (rasio I_sc/I_L besar), semakin longgar batas persentase TDD yang diizinkan. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/backup-power-ups-surge-it-power-distribution/power-conditioners/harmonic-correction-unit/IEEE-std-519-1992-harmonic-limits.pdf">Eaton — Application of IEEE Std 519 Harmonic Limits</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_sc: arus hubung singkat 3-fasa maksimum di PCC (A). I_L: arus beban rata-rata permintaan puncak 12 bulan (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_sc = (S_trafo / (√3 x V_LL)) / (Z_pu); rasio = I_sc / I_L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: trafo 1.250 kVA, 400 V AC (I_n = 1.804 A) berimpedansi 5% (Z_pu = 0,05) menghasilkan I_sc = 1.804 / 0,05 = 36.080 A; bila beban puncak pabrik I_L = 1.150 A, maka rasio I_sc / I_L = 36.080 / 1.150 = 31,4 (masuk kategori 20–50, batas TDD = 8%). Latihan: hitung I_sc dan rasio I_sc/I_L untuk trafo 1.600 kVA, 400 V (Z = 6%) dengan beban puncak I_L = 1.050 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 11A (Penentuan Point of Common Coupling (PCC) dan Rasio I_sc / I_L): Berfokus pada standar harmonisa IEEE 519 dan evaluasi titik sambung bersama (PCC); teknik mitigasi dibahas di Bab 12. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Evaluasi batas TDD dari rasio ini dilanjutkan pada Subbab 11B.</p>
  <h4>Kesalahan umum</h4><p>Mengukur IEEE 519 langsung di terminal satu VFD individual alih-alih di titik PCC instalasi.</p>
  </details>
  <details>
  <summary><h3>B. Batas Distorsi Arus IEEE 519 (120 V hingga 69 kV)</h3></summary>
  <p><strong>Catatan:</strong> Membaca batas harmonisa orde individual dan TDD sesuai kekuatan jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan batas maksimum harmonisa orde &lt;11, 11–17, dan TDD berdasarkan rasio I_sc/I_L.</p>
  <h4>Poin bahasan</h4><p>Pada sistem distribusi umum ≤ 69 kV, IEEE 519 menetapkan batas TDD bertingkat: 5% (I_sc/I_L kurang dari 20), 8% (20–50), 12% (50–100), 15% (100–1.000), dan 20% (di atas 1.000). Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/backup-power-ups-surge-it-power-distribution/power-conditioners/harmonic-correction-unit/IEEE-std-519-1992-harmonic-limits.pdf">Eaton — Application of IEEE Std 519 Harmonic Limits</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>h &lt; 11: batas arus harmonisa ke-3, 5, 7. TDD: batas Total Demand Distortion (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh baris I_sc/I_L &lt; 20: h &lt; 11 maks 4,0%; 11 ≤ h &lt; 17 maks 2,0%; TDD maks 5,0%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sebuah instalasi memiliki I_sc/I_L = 18 (&lt;20) sehingga batas TDD = 5,0%; bila arus harmonisa gabungan terukur 42 A pada beban puncak I_L = 650 A, maka TDD aktual = (42 / 650) x 100% = 6,46% (melampaui batas 5,0%, wajib mitigasi). Latihan: tentukan batas TDD dan status lulus/gagal bila I_sc/I_L = 42, I_L = 900 A, dan arus harmonisa RMS total 63 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 11B (Batas Distorsi Arus IEEE 519 (120 V hingga 69 kV)): Berfokus pada standar harmonisa IEEE 519 dan evaluasi titik sambung bersama (PCC); teknik mitigasi dibahas di Bab 12. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Pemilihan filter harmonisa untuk memenuhi batas ini dibahas di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas TDD 5% untuk semua lokasi tanpa menghitung rasio I_sc/I_L aktual.</p>
  </details>
  <details>
  <summary><h3>C. Batas Distorsi Tegangan IEEE 519 (THDv) dan Pengaruh Utilitas</h3></summary>
  <p><strong>Catatan:</strong> Membatasi cacat bentuk gelombang tegangan pada bus PCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung estimasi kenaikan THDv akibat arus harmonisa yang mengalir melalui impedansi jaringan.</p>
  <h4>Poin bahasan</h4><p>Pada bus ≤ 1 kV, IEEE 519-2014/2022 membatasi THDv sebesar 8,0% (individual 5,0%) sedangkan versi 1992 membatasi 5,0% (individual 3,0%) untuk sistem ≤ 69 kV. Harmonisa tegangan terbentuk dari perkalian arus harmonisa dan impedansi sumber pada frekuensi tersebut. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/backup-power-ups-surge-it-power-distribution/power-conditioners/harmonic-correction-unit/IEEE-std-519-1992-harmonic-limits.pdf">Eaton — Application of IEEE Std 519 Harmonic Limits</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_h: tegangan harmonisa orde ke-h (V). X_1: reaktansi fundamental sumber (ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_h = I_h x (h x X_1); THDv = (√(sum V_h^2) / V_1_ph) x 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sistem 400 V (V_1_ph = 230,9 V) dengan X_1 = 0,012 ohm mengalirkan I_5 = 90 A dan I_7 = 55 A; diperoleh V_5 = 90 x (5 x 0,012) = 5,4 V dan V_7 = 55 x (7 x 0,012) = 4,62 V, sehingga THDv = √(5,4^2 + 4,62^2) / 230,9 = 3,08% (aman di bawah 5%). Latihan: hitung V_5, V_7, dan THDv untuk V_1_ph = 230,9 V, X_1 = 0,018 ohm, I_5 = 110 A, dan I_7 = 68 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 11C (Batas Distorsi Tegangan IEEE 519 (THDv) dan Pengaruh Utilitas): Berfokus pada standar harmonisa IEEE 519 dan evaluasi titik sambung bersama (PCC); teknik mitigasi dibahas di Bab 12. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Kesesuaian batas THDv diverifikasi menggunakan power quality analyzer pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan VFD baru atas THDv tinggi padahal distorsi latar belakang dari jaringan utilitas sudah mencapai 4%.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Harmonisa Menggunakan Power Quality Analyzer (IEC 61000-4-30)</h3></summary>
  <p><strong>Catatan:</strong> Jendela sampling, kelas alat ukur (Class A vs S), dan durasi pencatatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih interval agregasi data dan menilai kepatuhan persentil ke-95 (P95) serta ke-99 (P99).</p>
  <h4>Poin bahasan</h4><p>Pengukuran audit harmonisa standar dilakukan dengan alat Kelas A selama minimal 7 hari (atau 1 siklus produksi penuh) agar variasi beban puncak dan beban ringan terekam akurat. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/backup-power-ups-surge-it-power-distribution/power-conditioners/harmonic-correction-unit/IEEE-std-519-1992-harmonic-limits.pdf">Eaton — Application of IEEE Std 519 Harmonic Limits</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>P95: nilai persentil ke-95 (95% waktu berada di bawah nilai ini). P99: persentil ke-99.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah sampel 10-menitan dalam 7 hari = 7 x 24 x 6 = 1.008 titik data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: perekaman kualitas daya selama 72 jam dengan interval agregasi 3 menit menghasilkan 72 x 60 / 3 = 1.440 sampel; evaluasi batas IEEE 519 mengecek bahwa tidak lebih dari 5% (72 sampel) yang melampaui ambang mingguan. Latihan: hitung jumlah titik data perekaman selama 7 hari apabila interval log ditetapkan 15 menit serta batas jumlah sampel 5%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 11D (Pengukuran Harmonisa Menggunakan Power Quality Analyzer (IEC 61000-4-30)): Berfokus pada standar harmonisa IEEE 519 dan evaluasi titik sambung bersama (PCC); teknik mitigasi dibahas di Bab 12. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Bagian dari protokol SAT dan audit energi pabrik pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan pembelian filter harmonisa hanya dari satu kali pembacaan sesaat selama 10 detik.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Distorsi Sistem Gabungan (Multi-VFD Diversifikasi)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus harmonisa total ketika beberapa VFD beroperasi bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjumlahkan arus harmonisa secara skalar (konservatif) dan memperkirakan efek cancellation sudut fasa.</p>
  <h4>Poin bahasan</h4><p>Ketika beban campuran terdiri dari VFD, pencatu daya LED, dan beban linier, arus harmonisa sefase saling menjumlah, sementara kombinasi beban 6 pulsa dan 12 pulsa mengalami peredaman sebagian akibat perbedaan sudut fasa. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/backup-power-ups-surge-it-power-distribution/power-conditioners/harmonic-correction-unit/IEEE-std-519-1992-harmonic-limits.pdf">Eaton — Application of IEEE Std 519 Harmonic Limits</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_h_tot: arus harmonisa gabungan (A). k_div: faktor keberagaman sudut fasa (umumnya 0,85–1,0 untuk sesama 6 pulsa).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_h_tot = k_div x sum(I_h_i); bila tanpa analisis sudut gunakan konservatif k_div = 1,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tiga VFD 6 pulsa menyumbang I_5 masing-masing 18 A, 25 A, dan 32 A (total skalar 75 A); dengan faktor diversifikasi k_div = 0,92 akibat variasi impedansi kabel, arus harmonisa ke-5 gabungan menjadi 0,92 x 75 = 69,0 A. Latihan: hitung arus I_7 gabungan untuk empat VFD dengan kontribusi 11 A, 14 A, 16 A, dan 21 A pada k_div = 0,88.</p>
  <h4>Batas Cakupan</h4><p>Subbab 11E (Estimasi Distorsi Sistem Gabungan (Multi-VFD Diversifikasi)): Berfokus pada standar harmonisa IEEE 519 dan evaluasi titik sambung bersama (PCC); teknik mitigasi dibahas di Bab 12. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menentukan apakah mitigasi cukup di tiap VFD atau di bus utama (AHF) pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan daya VFD dan motor DOL begitu saja sebagai 100% beban non-linier.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Teknik Mitigasi Harmonisa: Choke, Filter Pasif, dan Filter Aktif</h2></summary>
<p><strong>Catatan:</strong> Pemilihan AC line reactor, passive harmonic filter (PHF), active harmonic filter (AHF), dan detuned capacitor.</p>
  <details>
  <summary><h3>A. AC Line Reactor (3%–5%) dan Peredaman Lonjakan Jaringan</h3></summary>
  <p><strong>Catatan:</strong> Solusi paling ekonomis untuk meredam THDi dan melindungi dioda rectifier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung induktansi L_line (mH) dan jatuh tegangan persentase pada arus nominal.</p>
  <h4>Poin bahasan</h4><p>Pemasangan AC line reactor 3%–5% di sisi masukan VFD menekan arus harmonisa sekaligus melindungi jembatan dioda terhadap transien tegangan akibat switching kapasitor utilitas. Umumnya THDi turun ke kisaran 32%–45%. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>L_line: induktansi reaktor fasa (mH). dV_drop: jatuh tegangan pada arus nominal (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>L_line = (p_z x V_LL) / (√3 x I_n x 2 x pi x f).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: VFD 400 V, 50 Hz dengan arus nominal 52 A dipasangi AC line reactor 3% (p_z = 0,03); induktansi per fasa L_line = (0,03 x 400) / (1,732 x 52 x 314,16) = 0,424 mH dengan jatuh tegangan saluran ≈ 12 V (3%). Latihan: hitung L_line (mH) dan jatuh tegangan absolut (V) untuk VFD 400 V, 50 Hz, I_n = 95 A dengan reaktor 5%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 12A (AC Line Reactor (3%–5%) dan Peredaman Lonjakan Jaringan): Berfokus pada mitigasi harmonisa (choke, filter pasif, AFE, dan filter aktif); proteksi sisi motor dan EMC dibahas di Bab 13. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Kombinasi dengan filter pasif LCL dijelaskan pada Subbab 12B.</p>
  <h4>Kesalahan umum</h4><p>Memasang reaktor 5% pada suplai jaringan lemah tanpa memeriksa apakah tegangan input VFD turun di bawah toleransi -10%.</p>
  </details>
  <details>
  <summary><h3>B. Passive Harmonic Filter (PHF) Ter-Tuning (THDi &lt; 5% atau 8%)</h3></summary>
  <p><strong>Catatan:</strong> Rangkaian LC tuned seri-paralel di hulu masing-masing VFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung ukuran filter pasif, efisiensi tipikal, dan mengantisipasi daya reaktif kapasitif pada beban ringan.</p>
  <h4>Poin bahasan</h4><p>Filter harmonisa pasif men-tuning cabang induktor-kapasitor sedikit di bawah orde ke-5 (umumnya orde 4,7 / 235 Hz pada 50 Hz) untuk menyaring arus harmonisa hingga THDi turun ke 5%–8% pada beban penuh. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>f_tune: frekuensi tuning filter (Hz). h_tune: orde tuning (umumnya 4,7).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_tune = h_tune x f_1; C_filt = 1 / ((2 x pi x f_tune)^2 x L_filt).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: filter harmonisa pasif sistem 50 Hz di-tuning pada h_tune = 4,7 (f_tune = 235 Hz); bila induktansi cabang shunt L_filt = 1,2 mH, kapasitansi yang dibutuhkan adalah C_filt = 1 / ((2 x 3,1416 x 235)^2 x 0,0012) = 382,2 uF. Latihan: hitung f_tune dan C_filt (uF) untuk sistem 60 Hz dengan h_tune = 4,7 dan L_filt = 0,95 mH.</p>
  <h4>Batas Cakupan</h4><p>Subbab 12B (Passive Harmonic Filter (PHF) Ter-Tuning (THDi &lt; 5% atau 8%)): Berfokus pada mitigasi harmonisa (choke, filter pasif, AFE, dan filter aktif); proteksi sisi motor dan EMC dibahas di Bab 13. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Sering dipasang pada VFD besar (&gt; 45 kW) di ruang pompa pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan filter pasif pada beban sangat rendah (0–10%) di genset karena kapasitor filter dapat memicu tegangan lebih (leading PF).</p>
  </details>
  <details>
  <summary><h3>C. Active Harmonic Filter (AHF) Berbasis IGBT Paralel</h3></summary>
  <p><strong>Catatan:</strong> Injeksi arus kompensasi berlawanan fasa secara waktu nyata di bus utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kapasitas arus kompensasi AHF (A_rms) dari total arus harmonisa yang diukur.</p>
  <h4>Poin bahasan</h4><p>AHF memantau gelombang arus beban menggunakan CT lalu menyuntikkan arus kompensasi berlawanan fasa sehingga arus yang ditarik dari jaringan kembali mendekati sinusoidal murni (THDi ≤ 5%). Satu AHF dapat melindungi puluhan VFD sekaligus. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_AHF: rating arus kompensasi AHF (A_rms). I_h_rms: total arus harmonisa beban terukur (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_AHF ≥ 1,15 x √(I_5^2 + I_7^2 + I_11^2 + I_13^2 + ...) (margin 15% untuk fluktuasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: panel MCC memiliki arus harmonisa terukur I_5 = 68 A, I_7 = 42 A, I_11 = 22 A, dan I_13 = 14 A; total RMS harmonisa = √(68^2 + 42^2 + 22^2 + 14^2) = 84,1 A. Dengan margin 15%, rating minimum AHF = 1,15 x 84,1 = 96,7 A (pilih unit 100 A). Latihan: hitung rating minimum AHF (dengan margin 20%) jika I_5 = 54 A, I_7 = 36 A, I_11 = 18 A, dan I_13 = 12 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 12C (Active Harmonic Filter (AHF) Berbasis IGBT Paralel): Berfokus pada mitigasi harmonisa (choke, filter pasif, AFE, dan filter aktif); proteksi sisi motor dan EMC dibahas di Bab 13. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjadi solusi retrofit terbaik untuk MCC eksisting yang dijelaskan di Buku 01.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan CT pengukuran AHF pada arah terbalik atau tidak mencakup beban VFD sehingga kompensasi gagal.</p>
  </details>
  <details>
  <summary><h3>D. Bank Kapasitor Ter-Detuning (Detuned Reactor 7% / 14%)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah amplifikasi harmonisa saat memperbaiki DPF instalasi campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung frekuensi resonansi seri cabang kapasitor-reaktor (189 Hz atau 134 Hz).</p>
  <h4>Poin bahasan</h4><p>Bila instalasi masih membutuhkan bank kapasitor PFC, setiap langkah kapasitor wajib diseri dengan reaktor detuning 7% (menghindari resonansi orde ke-5) atau 14% (menghindari orde ke-3) agar aman terhadap beban non-linier. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>p_det: persen detuning reaktor (%). f_r_ser: frekuensi resonansi seri (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_r_ser = f_1 / √(p_det / 100).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada sistem 50 Hz dengan reaktor detuning p_det = 7% (0,07), frekuensi resonansi seri adalah f_r_ser = 50 / √0,07 = 189,0 Hz (aman di bawah harmonisa ke-5 = 250 Hz). Latihan: hitung frekuensi resonansi seri f_r_ser untuk sistem 50 Hz dengan reaktor detuning 14% dan untuk sistem 60 Hz dengan reaktor 7%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 12D (Bank Kapasitor Ter-Detuning (Detuned Reactor 7% / 14%)): Berfokus pada mitigasi harmonisa (choke, filter pasif, AFE, dan filter aktif); proteksi sisi motor dan EMC dibahas di Bab 13. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjawab masalah resonansi paralel yang diuraikan pada Subbab 10D.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor berperingkat tegangan 400 V pada panel 400 V dengan reaktor detuning 7% (harus naik ke 440–480 V akibat kenaikan tegangan kapasitor).</p>
  </details>
  <details>
  <summary><h3>E. Analisis Biaya-Manfaat: 6-Pulsa+Choke vs PHF vs AHF vs AFE</h3></summary>
  <p><strong>Catatan:</strong> Pembandingan investasi awal (CAPEX) terhadap kepatuhan IEEE 519 dan rugi energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung estimasi payback period dari penghematan energi regeneratif atau pengurangan rugi harmonisa.</p>
  <h4>Poin bahasan</h4><p>Tidak ada satu solusi harmonisa terbaik untuk semua sistem: 6-pulsa + choke ekonomis untuk VFD kecil, PHF cocok untuk pompa tunggal daya besar, AHF unggul untuk kelompok VFD heterogen, dan AFE ideal bila terdapat energi regenerasi besar. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>CAPEX: biaya investasi peralatan (Rp). Saving_tahunan: penghematan energi/denda per tahun (Rp).</p>
  <h4>Rumus &amp; prosedur</h4><p>Payback (tahun) = Selisih CAPEX / Penghematan tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pilihan AFE berharga Rp 120 juta lebih mahal dibanding 6-pulsa + choke namun menghemat energi regenerasi dan rugi harmonisa sebesar 32.000 kWh/tahun dengan tarif Rp 1.500/kWh (Rp 48 juta/tahun); masa balik modal Payback = 120 / 48 = 2,5 tahun. Latihan: hitung Payback Period bila selisih CAPEX filter pasif Rp 54 juta menghemat denda/rugi daya sebesar Rp 1,8 juta per bulan.</p>
  <h4>Batas Cakupan</h4><p>Subbab 12E (Analisis Biaya-Manfaat: 6-Pulsa+Choke vs PHF vs AHF vs AFE): Berfokus pada mitigasi harmonisa (choke, filter pasif, AFE, dan filter aktif); proteksi sisi motor dan EMC dibahas di Bab 13. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Ringkasan keputusan diterapkan pada studi kasus terpadu Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Membeli VFD AFE mahal untuk pompa air satu arah tanpa kebutuhan regenerasi sama sekali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Proteksi Sisi Motor: Filter Keluaran, EMC, dan Arus Bantalan</h2></summary>
<p><strong>Catatan:</strong> Output choke, dV/dt filter, sine wave filter, kabel berpelindung EMC, dan arus bantalan (bearing current).</p>
  <details>
  <summary><h3>A. Output AC Reactor (Choke Keluaran) untuk Kabel Motor Menengah</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan lonjakan dV/dt dan arus pengisian kapasitif kabel 30–100 m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung jatuh tegangan reaktor keluaran pada frekuensi dasar motor.</p>
  <h4>Poin bahasan</h4><p>Choke keluaran dipasang tepat di terminal U-V-W VFD untuk menghaluskan tepi pulsa IGBT dan menurunkan arus bocor kapasitif saat kabel motor melebihi 30–50 m. Sumber: <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>X_out: reaktansi choke keluaran pada 50 Hz (ohm). I_m: arus nominal motor (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>dV_out = √3 x I_m x X_out; umumnya dijaga ≤ 2%–3% dari V_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 400 V, I_m = 44 A dipasangi output choke L = 0,25 mH (X_out pada 50 Hz = 2 x 3,1416 x 50 x 0,00025 = 0,0785 ohm); jatuh tegangan saluran dV_out = 1,732 x 44 x 0,0785 = 5,98 V (1,5% dari 400 V). Latihan: hitung jatuh tegangan saluran absolut dan persentase untuk motor 400 V, I_m = 72 A dengan output choke 0,30 mH pada 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Subbab 13A (Output AC Reactor (Choke Keluaran) untuk Kabel Motor Menengah): Berfokus pada proteksi sisi motor, filter keluaran dV/dt/sinus, EMC, serta arus bantalan; proteksi listrik dan STO dibahas di Bab 14. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis gelombang pantul pada Subbab 4E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan AC line reactor masukan yang tidak dirancang menahan frekuensi PWM sebagai output choke.</p>
  </details>
  <details>
  <summary><h3>B. Filter dV/dt dan Filter Sinusoidal (Sine-Wave Filter)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi isolasi motor standar/lawas pada panjang kabel &gt; 100 m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan batas dV/dt serta menentukan kapan wajib memakai sine-wave filter.</p>
  <h4>Poin bahasan</h4><p>Filter dV/dt memangkas kemiringan pulsa hingga di bawah 500–800 V/us (aman hingga kabel ~150 m), sedangkan sine-wave filter mengubah pulsa PWM menjadi gelombang sinus murni sehingga motor lawas, pompa submersible, dan kabel ratusan meter bekerja aman seperti pada suplai DOL. Sumber: <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>dV/dt: laju kenaikan tegangan (V/us). f_c: frekuensi potong filter LC (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_c = 1 / (2 x pi x √(L_f x C_f)); pilih f_out_max &lt; f_c &lt; f_sw / 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sebuah sine-wave filter memiliki L_f = 0,8 mH dan C_f = 22 uF per fasa; frekuensi potongnya f_c = 1 / (2 x 3,1416 x √(0,0008 x 0,000022)) = 1.200 Hz (aman di atas f_out 50 Hz dan jauh di bawah f_sw 4 kHz). Latihan: hitung frekuensi potong f_c untuk filter sinus dengan L_f = 0,6 mH dan C_f = 15 uF.</p>
  <h4>Batas Cakupan</h4><p>Subbab 13B (Filter dV/dt dan Filter Sinusoidal (Sine-Wave Filter)): Berfokus pada proteksi sisi motor, filter keluaran dV/dt/sinus, EMC, serta arus bantalan; proteksi listrik dan STO dibahas di Bab 14. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Wajib dipertimbangkan untuk pompa sumur dalam (submersible) pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan sine-wave filter pada frekuensi pembawa f_sw lebih rendah dari batas minimum filter sehingga filter mengalami resonansi panas.</p>
  </details>
  <details>
  <summary><h3>C. Mitigasi EMC dan Kabel Motor Berpelindung (Shielded Cable)</h3></summary>
  <p><strong>Catatan:</strong> Pengikatan shield 360 derajat guna menekan radiasi interferensi elektromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan larangan sambungan kuncir (pigtail) dan pemilihan kategori EMC IEC 61800-3.</p>
  <h4>Poin bahasan</h4><p>Sinyal switching IGBT menimbulkan gangguan frekuensi radio (RFI/EMC) berorde kHz hingga MHz. Kabel motor simetris berpelindung anyaman tembaga yang dijepit 360° pada kedua ujung (pelat EMC panel dan gland motor) menjaga arus bocor kembali ke VFD melalui jalur impedansi terendah. Sumber: <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>L_pigtail: induktansi sambungan kuncir (nH). Z_HF: impedansi pada frekuensi tinggi (ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Induktansi kawat tipis ≈ 1 uH/m; pada f = 10 MHz, pigtail 10 cm (0,1 uH) memiliki impedansi 2 x pi x 10^7 x 10^-7 = 62,8 ohm (gagal mengalirkan derau).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dibandingkan pigtail 10 cm (Z = 62,8 ohm pada 10 MHz), klem shield 360° memiliki induktansi sekitar 1,5 nH sehingga impedansinya hanya 2 x 3,1416 x 10^7 x 1,5x10^-9 = 0,094 ohm (668x lebih efektif!). Latihan: hitung impedansi pigtail sepanjang 15 cm (L ≈ 0,15 uH) pada frekuensi gangguan 5 MHz.</p>
  <h4>Batas Cakupan</h4><p>Subbab 13C (Mitigasi EMC dan Kabel Motor Berpelindung (Shielded Cable)): Berfokus pada proteksi sisi motor, filter keluaran dV/dt/sinus, EMC, serta arus bantalan; proteksi listrik dan STO dibahas di Bab 14. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan tata letak pelat EMC panel pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan kabel daya motor keluaran VFD dengan kabel sinyal analog 4–20 mA di dalam satu conduit baja yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Arus Bantalan (Bearing Current) dan Metode Pencegahannya</h3></summary>
  <p><strong>Catatan:</strong> Erosi electrical discharge machining (EDM) pada bola dan lintasan bearing motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi tiga jenis arus bantalan dan memilih pencegahan (common-mode choke, bantalan keramik, grounding brush).</p>
  <h4>Poin bahasan</h4><p>Tegangan mode bersama (common-mode voltage) PWM menginduksikan tegangan poros motor. Ketika tegangan ini menembus lapisan oli tipis bantalan, terjadi loncatan bunga api mikro (EDM) yang meninggalkan pola alur (fluting) dan merusak bearing dalam hitungan bulan. Sumber: <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_cm: tegangan mode bersama (V). BVR: Bearing Voltage Ratio.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengaman umum pada motor ≥ 75–90 kW: bantalan terisolasi di sisi NDE + sikat pentanahan poros (shaft grounding brush) di sisi DE.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika tegangan mode bersama rata-rata 180 V dan rasio kapasitif BVR motor adalah 0,08, tegangan poros yang terinduksi sebesar V_shaft = 0,08 x 180 = 14,4 V (melampaui batas aman 5–10 V sehingga berisiko EDM). Latihan: hitung V_shaft untuk V_cm = 240 V dan BVR = 0,065 serta tentukan apakah diperlukan mitigasi bantalan.</p>
  <h4>Batas Cakupan</h4><p>Subbab 13D (Arus Bantalan (Bearing Current) dan Metode Pencegahannya): Berfokus pada proteksi sisi motor, filter keluaran dV/dt/sinus, EMC, serta arus bantalan; proteksi listrik dan STO dibahas di Bab 14. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Diperiksa saat audit keandalan dan getaran bearing pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang bantalan terisolasi di kedua ujung motor tanpa sikat pentanahan sehingga arus mencari jalur melalui kopling pompa/gearbox.</p>
  </details>
  <details>
  <summary><h3>E. Derating Arus Kabel akibat Kapasitansi dan Arus Bocor</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh kabel panjang terhadap trip earth fault palsu pada RCD/ELCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung arus bocor kapasitif total dan memilih tipe RCD yang kompatibel (Tipe B).</p>
  <h4>Poin bahasan</h4><p>Setiap meter kabel berpelindung memiliki kapasitansi antara konduktor fasa dan shield. Saat disuplai PWM berfrekuensi tinggi, arus bocor kapasitif mengalir ke tanah dan dapat memicu trip palsu pada RCD biasa 30 mA. Sumber: <a href="https://library.e.abb.com/public/a209d9dc29b24b789e0650b8de9c3f22/TechnicalGuideBook_EN_3AFE64514482_RevI.pdf?x-sign=W0ZwMiBJXlpbK5pdTBHsk8iNh9gEndwkkc4mRJYe1xqrUkhqZf6lBGHSZJXAmLmm">ABB Drives Technical Guide Book (Direct Torque Control, Harmonics &amp; Bearing Currents)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>C_k: kapasitansi per meter (pF/m). I_leak: arus bocor kapasitif estimasi (mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_leak ≈ 2 x pi x f_sw x C_k x L x V_cm (nilai praktis ~ 1–2 mA/m tergantung f_sw dan ukuran kabel).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kabel motor berpelindung sepanjang 80 m memiliki arus bocor praktis rata-rata 1,5 mA/m pada f_sw = 4 kHz, sehingga total arus bocor ke tanah ≈ 80 x 1,5 = 120 mA (pasti membuat RCD 30 mA trip). Latihan: hitung estimasi arus bocor untuk kabel 120 m dengan laju bocor 1,8 mA/m dan tentukan batas ambang RCD Tipe B minimum.</p>
  <h4>Batas Cakupan</h4><p>Subbab 13E (Derating Arus Kabel akibat Kapasitansi dan Arus Bocor): Berfokus pada proteksi sisi motor, filter keluaran dV/dt/sinus, EMC, serta arus bantalan; proteksi listrik dan STO dibahas di Bab 14. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Aturan penggunaan RCD Tipe B untuk proteksi manusia dijelaskan pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang RCD Tipe AC 30 mA di hulu VFD yang memiliki arus bocor DC dan frekuensi tinggi sehingga fungsi proteksi gagal atau trip terus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Proteksi Listrik, Keselamatan Fungsional (STO), dan Bypass</h2></summary>
<p><strong>Catatan:</strong> Pemilihan sekring/MCCB, RCD Tipe B, Safe Torque Off (STO), dan skema kontaktor bypass.</p>
  <details>
  <summary><h3>A. Proteksi Hubung Singkat Hulu VFD (Sekring Cepat aR/gR vs MCCB)</h3></summary>
  <p><strong>Catatan:</strong> Koordinasi proteksi semikonduktor penyearah di dalam VFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan energi leleh I^2t sekring terhadap batas daya tahan jembatan dioda/IGBT.</p>
  <h4>Poin bahasan</h4><p>VFD memiliki komponen semikonduktor yang cepat rusak bila terjadi gangguan internal. Pemasangan sekring semikonduktor kelas aR/gR atau MCCB/MPCB yang direkomendasikan pabrikan membatasi energi gangguan agar kerusakan tidak meluas. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I^2t_fuse: energi leleh total sekring (A^2 s). I^2t_VFD: batas tahan semikonduktor (A^2 s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat proteksi internal: I^2t_fuse ≤ I^2t_VFD pada arus hubung singkat panel I_cc.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: VFD 30 kW (I_in = 56 A) memiliki batas tahan I^2t_VFD = 12.000 A^2 s; sekring semikonduktor 80 A aR mempunyai total clearing I^2t = 6.800 A^2 s (aman di bawah 12.000 A^2 s). Latihan: evaluasi dua kandidat sekring (9.500 A^2 s dan 18.200 A^2 s) untuk VFD dengan batas tahan I^2t_VFD = 14.500 A^2 s.</p>
  <h4>Batas Cakupan</h4><p>Subbab 14A (Proteksi Hubung Singkat Hulu VFD (Sekring Cepat aR/gR vs MCCB)): Berfokus pada proteksi listrik, Safe Torque Off (STO), dan skema bypass; sizing panel dan manajemen panas dibahas di Bab 15. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep koordinasi Tipe 1/Tipe 2 yang telah dipelajari di Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Mengganti sekring cepat aR dengan sekring gG lambat tanpa memverifikasi nilai I^2t sehingga modul daya terbakar.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan RCD Tipe B untuk Arus Gangguan DC Halus</h3></summary>
  <p><strong>Catatan:</strong> Mengapa RCD Tipe AC dan Tipe A bisa mengalami saturasi inti (blindness).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan teknis kewajiban RCD Tipe B pada sirkuit yang mencatu VFD tiga fasa.</p>
  <h4>Poin bahasan</h4><p>Gangguan ke tanah di sisi DC link menghasilkan komponen arus bocor DC halus. Arus DC ini menjenuhkan inti toroidal RCD Tipe AC atau Tipe A sehingga gagal trip meskipun terjadi gangguan AC berbahaya. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_delta_n: sensitivitas arus sisa (mA). Tipe B: peka arus AC, DC berdenyut, DC halus, dan frekuensi tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Standar IEC 61800-5-1: gunakan RCD Tipe B (umumnya 300 mA untuk proteksi kebakaran, atau proteksi alternatif pentanahan PE ganda).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: instalasi VFD 45 kW memiliki arus bocor normal sebesar 165 mA; karena nilai ini melampaui batas aman tak-trip RCD 300 mA (0,5 x 300 = 150 mA, atau rasio 165 / 300 = 55%), sistem berisiko mengalami trip palsu sehingga rating RCD Tipe B wajib dinaikkan ke 500 mA (batas aman tak-trip 0,5 x 500 = 250 mA; rasio 165 / 500 = 33%) atau panjang kabel motor diperpendek. Latihan: periksa kelayakan RCD Tipe B 300 mA untuk arus bocor 110 mA dibanding 190 mA (batas aman kerja ≤ 0,5 x I_delta_n).</p>
  <h4>Batas Cakupan</h4><p>Subbab 14B (Pemilihan RCD Tipe B untuk Arus Gangguan DC Halus): Berfokus pada proteksi listrik, Safe Torque Off (STO), dan skema bypass; sizing panel dan manajemen panas dibahas di Bab 15. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Dihubungkan dengan perhitungan arus bocor kabel panjang pada Subbab 13E.</p>
  <h4>Kesalahan umum</h4><p>Memakai RCD Tipe A 30 mA di hulu panel pompa VFD tiga fasa tanpa memperhitungkan saturasi DC.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Keselamatan Safe Torque Off (STO) IEC 61800-5-2</h3></summary>
  <p><strong>Catatan:</strong> Memutus pulsa gerbang IGBT secara perangkat keras hingga SIL 3 / PL e.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang sirkuit dua kanal STO ke tombol Emergency Stop atau safety relay tanpa kontaktor daya.</p>
  <h4>Poin bahasan</h4><p>Safe Torque Off (STO) memutus catu daya ke sirkuit gate driver IGBT melalui dua kanal independen sehingga motor pasti tidak dapat menghasilkan torsi. Keunggulan utamanya adalah penghematan kontaktor daya di sisi masukan VFD. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>SIL: Safety Integrity Level (1–3). PL: Performance Level (a–e). T_STO: waktu respons pemutusan (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>STO memenuhi stop category 0 (coast to stop) sesuai IEC 60204-1; tidak menggantikan fungsi isolasi mekanik LOTO.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tombol E-Stop dua kanal terhubung ke relay keselamatan (waktu respons 20 ms) lalu masuk ke terminal STO1 dan STO2 VFD (waktu respons 12 ms); total waktu hilangnya torsi motor = 20 + 12 = 32 ms. Latihan: hitung total waktu hilangnya torsi jika light curtain (18 ms), safety PLC (25 ms), dan modul STO (10 ms) dirangkai seri.</p>
  <h4>Batas Cakupan</h4><p>Subbab 14C (Fungsi Keselamatan Safe Torque Off (STO) IEC 61800-5-2): Berfokus pada proteksi listrik, Safe Torque Off (STO), dan skema bypass; sizing panel dan manajemen panas dibahas di Bab 15. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Berbeda dari isolasi listrik untuk pemeliharaan fisik yang dijelaskan pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menekan tombol E-Stop berbasis STO telah memutus tegangan listrik berbahaya di terminal motor untuk kerja perbaikan.</p>
  </details>
  <details>
  <summary><h3>D. Rangkaian Bypass VFD (DOL / Star-Delta) untuk Keandalan Kritis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pompa pemadam, ventilasi terowongan, atau HVAC tetap berjalan saat VFD rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang interlock mekanik dan elektrik mutlak antara kontaktor keluaran VFD dan bypass.</p>
  <h4>Poin bahasan</h4><p>Pada sistem kritis, rangkaian bypass menyediakan jalur langsung dari jaringan ke motor bila VFD mengalami gangguan. Kontaktor bypass dan kontaktor keluaran VFD wajib di-interlock secara mekanik dan elektrik agar tidak pernah menutup bersamaan. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>KM_out: kontaktor keluaran VFD. KM_byp: kontaktor bypass jaringan. TOR_byp: relai beban lebih khusus mode bypass.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat mutlak: t_jeda_transisi ≥ 1–3 detik (menunggu fluks sisa motor padam) dan TOR dipasang di cabang bypass.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor pompa 55 kW (FLC = 102 A) dilengkapi mode bypass DOL; bila kontaktor bypass KM_byp dipasang bersama TOR tersendiri, setelan dial TOR disetel tepat 1,00 x 102 = 102 A (atau 1,05 x = 107 A sesuai faktor layanan) dan dikunci interlock dengan KM_out. Latihan: tentukan rating minimum AC-3 kontaktor KM_byp dan setelan TOR bypass untuk motor 75 kW (FLC = 135 A).</p>
  <h4>Batas Cakupan</h4><p>Subbab 14D (Rangkaian Bypass VFD (DOL / Star-Delta) untuk Keandalan Kritis): Berfokus pada proteksi listrik, Safe Torque Off (STO), dan skema bypass; sizing panel dan manajemen panas dibahas di Bab 15. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung topik starter DOL dari Buku 02 dengan VFD Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan tegangan jaringan langsung ke terminal keluaran U-V-W VFD akibat ketiadaan interlock — pasti meledakkan IGBT!</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Termal Motor (PTC / PT100) pada Operasi Kecepatan Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kebakaran isolasi motor berpendingin kipas sendiri (IC411) pada putaran pelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi batas torsi kontinu motor IC411 vs motor force-cooled (IC416).</p>
  <h4>Poin bahasan</h4><p>Motor standar (IC411) mengandalkan kipas yang menempel di poros belakang. Saat VFD memelankan motor di bawah 25–30 Hz, aliran udara pendingin anjlok sehingga motor dapat panas berlebih meski arus tidak melampaui FLC. Pemasangan sensor PTC/PT100 atau kipas paksa (IC416) mengatasi risiko ini. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>T_der: faktor penurunan torsi kontinu motor IC411 pada kecepatan rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Umumnya pada IC411 di 25 Hz (50% n_n), torsi kontinu diturunkan menjadi sekitar 70–80% T_n; pada 15 Hz turun ke ~50% T_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 15 kW (T_n = 98 N.m, tipe IC411) dioperasikan kontinu pada beban torsi konstan 85 N.m di 20 Hz; karena kapasitas termal IC411 pada 20 Hz turun ke ≈ 65% x 98 = 63,7 N.m, motor akan overheat (perlu kipas IC416 atau upsizing motor). Latihan: hitung torsi kontinu aman motor IC411 22 kW (T_n = 143 N.m) bila dijalankan pada 25 Hz dengan faktor derating termal 0,76.</p>
  <h4>Batas Cakupan</h4><p>Subbab 14E (Proteksi Termal Motor (PTC / PT100) pada Operasi Kecepatan Rendah): Berfokus pada proteksi listrik, Safe Torque Off (STO), dan skema bypass; sizing panel dan manajemen panas dibahas di Bab 15. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Diperhitungkan dalam aplikasi konveyor berat torsi konstan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hanya model termal I^2t internal VFD untuk melindungi motor yang terhalang ventilasinya atau bekerja sangat lambat.</p>
  </details>
  <details>
  <summary><h3>F. Proteksi Lonjakan Tegangan (SPD) di Sisi Masukan VFD</h3></summary>
  <p><strong>Catatan:</strong> Melindungi varistor MOV internal dan penyearah dari petir atau switching jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan tegangan operasi kontinu maksimum (U_c) dan level proteksi tegangan (U_p) SPD.</p>
  <h4>Poin bahasan</h4><p>Surge Protective Device (SPD) Tipe 2 dipasang paralel di hulu VFD untuk mengalihkan energi surja transien ke bumi sebelum mencapai jembatan dioda dan kapasitor bus DC. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>U_c: tegangan kerja kontinu maks SPD (V). U_p: voltage protection level (kV).</p>
  <h4>Rumus &amp; prosedur</h4><p>U_c ≥ 1,10 x V_LL (sistem 400 V TT/TN: umumnya U_c = 440 V atau 320 V fasa-netral).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada panel pompa luar ruang 400 V AC dengan toleransi jaringan +10% (440 V), dipasang SPD Tipe 2 dengan U_c = 480 V AC dan U_p = 1,5 kV (aman di bawah ketahanan impuls kategori II peralatan 2,5 kV). Latihan: periksa kesesuaian SPD U_c = 440 V dan U_p = 2,0 kV pada sistem 400 V +10% yang memiliki batas ketahanan impuls peralatan 2,5 kV.</p>
  <h4>Batas Cakupan</h4><p>Subbab 14F (Proteksi Lonjakan Tegangan (SPD) di Sisi Masukan VFD): Berfokus pada proteksi listrik, Safe Torque Off (STO), dan skema bypass; sizing panel dan manajemen panas dibahas di Bab 15. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Berkoordinasi dengan tata letak grounding panel pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang kabel penghubung SPD ke busbar PE sepanjang lebih dari 0,5 m sehingga jatuh tegangan induktif menghilangkan efektivitas proteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Sizing VFD, Tata Letak Panel, dan Manajemen Panas</h2></summary>
<p><strong>Catatan:</strong> Pemilihan arus VFD, derating suhu/ketinggian, perhitungan panas buang, dan segregasi kabel.</p>
  <details>
  <summary><h3>A. Sizing Arus VFD Berdasarkan Arus Motor (FLC) dan Overload</h3></summary>
  <p><strong>Catatan:</strong> Mengutamakan kecocokan arus nominal ketimbang angka kW katalog semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih rating arus VFD ND/HD dengan mempertimbangkan faktor layanan dan suhu.</p>
  <h4>Poin bahasan</h4><p>Seperti pada kontaktor, pemilihan VFD selalu mengacu pada arus nominal FLC pelat nama motor (plus margin beban), bukan sekadar daya kW karena motor berefisiensi rendah atau berfaktor daya rendah menarik arus lebih besar. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_VFD: rating arus kontinu VFD (A). I_FLC: arus beban penuh motor (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_VFD_perlu ≥ I_FLC / (k_suhu x k_ketinggian x k_fsw).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 30 kW memiliki FLC = 58 A dan akan dipasang pada suhu ruang panel 50 C (k_suhu = 0,88) di ketinggian 1.000 m (k_ketinggian = 1,0) dengan f_sw standar (k_fsw = 1,0); arus rating VFD minimum = 58 / 0,88 = 65,9 A (pilih VFD berarus ≥ 72 A). Latihan: hitung arus VFD minimum untuk motor 45 kW (FLC = 86 A) pada suhu panel 48 C (k_suhu = 0,90) dan ketinggian 1.500 m (k_ketinggian = 0,95).</p>
  <h4>Batas Cakupan</h4><p>Subbab 15A (Sizing Arus VFD Berdasarkan Arus Motor (FLC) dan Overload): Berfokus pada sizing VFD, derating, tata letak panel, dan pendinginan; aplikasi pompa dan kipas dibahas di Bab 16. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan analisis derating termal dan ketinggian di Subbab 15B.</p>
  <h4>Kesalahan umum</h4><p>Memilih VFD 30 kW berdasarkan kolom daya kW padahal arus FLC motor mencapai 64 A akibat beban torsi tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Derating Ketinggian (Altitude) dan Suhu Sekitar Kabinet</h3></summary>
  <p><strong>Catatan:</strong> Penurunan kepadatan udara pendingin dan kekuatan dielektrik di dataran tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung faktor koreksi daya dan arus VFD pada lokasi tambang/pegunungan di atas 1.000 mdpl.</p>
  <h4>Poin bahasan</h4><p>Pada ketinggian di atas 1.000 m di atas permukaan laut, udara lebih tipis sehingga efisiensi pendinginan heatsink menurun sekitar 1% setiap kenaikan 100 m (dan suhu ruang maksimum yang diizinkan ikut turun). Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>H_alt: ketinggian lokasi (mdpl). k_alt: faktor derating ketinggian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 1.000 m &lt; H_alt ≤ 4.000 m: k_alt ≈ 1 - 0,01 x ((H_alt - 1.000) / 100).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: lokasi tambang berada di ketinggian H_alt = 2.400 mdpl; faktor derating ketinggian k_alt = 1 - 0,01 x ((2.400 - 1.000) / 100) = 1 - 0,14 = 0,86 (VFD 100 A hanya boleh dibebani kontinu 86 A). Latihan: hitung k_alt dan arus kontinu aman untuk VFD 150 A yang dipasang di ketinggian 1.850 mdpl.</p>
  <h4>Batas Cakupan</h4><p>Subbab 15B (Derating Ketinggian (Altitude) dan Suhu Sekitar Kabinet): Berfokus pada sizing VFD, derating, tata letak panel, dan pendinginan; aplikasi pompa dan kipas dibahas di Bab 16. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Mempengaruhi pemilihan kipas panel dan ukuran kabinet di Subbab 15C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan derating ketinggian untuk instalasi pompa air minum pegunungan.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Rugi Panas (Disipasi Daya) dan Sizing Kipas/AC Panel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung debit aliran udara pendingin (CFM atau m^3/jam) agar suhu dalam panel terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung total panas buang kabinet (W) dari VFD serta komponen bantu dan ukuran aliran udara pendingin.</p>
  <h4>Poin bahasan</h4><p>Sebagai patokan awal, VFD melepaskan panas sekitar 2,5%–3,5% dari daya keluaran penuh. Seluruh panas dari VFD, choke, dan catu daya harus dibuang keluar agar suhu internal panel tidak melampaui 40–45 C. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>P_loss: total panas dalam panel (W). dT: selisih suhu internal terhadap suhu ruang luar (K). Q_air: debit udara (m^3/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_air ≈ (3,1 x P_loss) / dT (pada permukaan laut, tanpa memperhitungkan panas dinding radiasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: panel memuat satu VFD 37 kW (rugi ≈ 3% = 1.110 W) ditambah choke dan komponen kontrol (240 W), sehingga P_loss = 1.350 W; untuk menjaga dT = 10 K (luar 35 C, dalam maks 45 C), dibutuhkan debit udara Q_air = (3,1 x 1.350) / 10 = 418,5 m^3/jam. Latihan: hitung total P_loss (rugi VFD 3,2% + bantu 300 W) dan Q_air untuk VFD 55 kW dengan batas dT = 8 K.</p>
  <h4>Batas Cakupan</h4><p>Subbab 15C (Perhitungan Rugi Panas (Disipasi Daya) dan Sizing Kipas/AC Panel): Berfokus pada sizing VFD, derating, tata letak panel, dan pendinginan; aplikasi pompa dan kipas dibahas di Bab 16. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Dapat dipasang terpadu dengan ruang MCC yang dibahas pada Buku 01.</p>
  <h4>Kesalahan umum</h4><p>Menaruh kipas buang di bagian bawah panel melawan arah konveksi alami udara panas naik.</p>
  </details>
  <details>
  <summary><h3>D. Jarak Bebas Ventilasi (Clearance) dan Desain Saluran Udara Heatsink</h3></summary>
  <p><strong>Catatan:</strong> Mencegah resirkulasi udara panas antar VFD yang ditumpuk vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang susunan vertikal/horizontal dan deflektor udara untuk panel multi-VFD.</p>
  <h4>Poin bahasan</h4><p>VFD tidak boleh ditumpuk langsung tanpa jarak bebas atas-bawah sesuai buku manual (biasanya 100–200 mm). Penumpukan tanpa deflektor menyebabkan udara panas dari unit bawah masuk langsung ke kipas isap unit atas dan memicu trip overheat. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>d_atas, d_bawah: jarak bebas minimum vertikal (mm). d_samping: jarak bebas samping (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinggi ruang pasang total H_bay = tinggi VFD + d_atas + d_bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: satu VFD frame besar bertinggi 680 mm dengan syarat d_atas = 150 mm dan d_bawah = 150 mm memerlukan tinggi kompartemen minimal H_bay = 680 + 150 + 150 = 980 mm; bila dua unit berjajar tanpa penyekat panas tidak direkomendasikan bertumpuk tanpa ducting. Latihan: hitung tinggi panel minimum untuk satu VFD bertinggi 520 mm dengan syarat clearance atas 120 mm dan bawah 100 mm ditambah busbar 200 mm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 15D (Jarak Bebas Ventilasi (Clearance) dan Desain Saluran Udara Heatsink): Berfokus pada sizing VFD, derating, tata letak panel, dan pendinginan; aplikasi pompa dan kipas dibahas di Bab 16. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Mendukung tata letak kabinet sesuai standar IEC 61439 pada Buku 01.</p>
  <h4>Kesalahan umum</h4><p>Menutup kisi ventilasi heatsink bagian atas dengan baki kabel (cable duct) penuh.</p>
  </details>
  <details>
  <summary><h3>E. Segregasi Pengkabelan Daya, Kontrol, dan Persilangan 90 Derajat</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi kopling kapasitif dan induktif antara kabel PWM dan sinyal analog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan jarak pisah minimum antara kabel daya masukan, kabel motor PWM, dan kabel sinyal.</p>
  <h4>Poin bahasan</h4><p>Kabel motor keluaran VFD membawa pulsa PWM ber-dV/dt tinggi yang memancarkan medan elektromagnetik kuat. Kabel ini harus dipisahkan secara fisik minimal 200–300 mm dari kabel sensor 4–20 mA dan komunikasi data, serta bila wajib bersilangan harus tegak lurus 90°. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>d_sep: jarak pisah paralel minimum (mm). theta_cross: sudut persilangan wajib (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat standar instalasi EMC: d_sep ≥ 200 mm (di atas pelat pembatas baja); theta_cross = 90°.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jalur tray paralel sepanjang 25 m mengalirkan kabel motor VFD di sisi kiri dan kabel Modbus RS-485 di sisi kanan; jika aturan instalasi mensyaratkan jarak pisah 200 mm untuk lari paralel &gt; 10 m (atau 300 mm bila tanpa sekat baja), maka penempatan pada jarak 250 mm dengan pelat pembatas baja terpentanahkan memberi margin +50 mm (25% di atas syarat 200 mm), dan jika harus melintas, persilangan pada sudut 90 derajat sepanjang lebar tray 300 mm mengurangi panjang kopling paralel dari 25.000 mm menjadi 300 mm (rasio 1,2%). Latihan: rancang panjang segmen minimum dan sudut persilangan apabila kabel sinyal analog wajib melintasi jalur daya PWM di ruang kontrol.</p>
  <h4>Batas Cakupan</h4><p>Subbab 15E (Segregasi Pengkabelan Daya, Kontrol, dan Persilangan 90 Derajat): Berfokus pada sizing VFD, derating, tata letak panel, dan pendinginan; aplikasi pompa dan kipas dibahas di Bab 16. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan pembacaan PID (Bab 7) dan komunikasi PLC (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengikat kabel sinyal 4–20 mA menggunakan cable ties menempel langsung di kabel daya motor U-V-W.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi VFD pada Pompa Sentrifugal dan Kipas (Hukum Afinitas)</h2></summary>
<p><strong>Catatan:</strong> Hukum afinitas debit-tekanan-daya, penghematan energi dibanding throttle valve/damper, dan ROI.</p>
  <details>
  <summary><h3>A. Hukum Afinitas Pompa dan Kipas Sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Hubungan linier, kuadratik, dan kubik terhadap perubahan kecepatan poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung debit Q, head/tekanan H, dan daya poros P setelah kecepatan motor diubah.</p>
  <h4>Poin bahasan</h4><p>Untuk beban sentrifugal murni (tanpa head statis dominan), laju aliran berbanding lurus dengan kecepatan, head/tekanan berbanding kuadrat kecepatan, dan daya poros berbanding pangkat tiga (kubik) kecepatan. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Q: laju aliran (m^3/jam). H: head tekan (m atau Pa). P: daya poros (kW). n: putaran (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_2/Q_1 = n_2/n_1; H_2/H_1 = (n_2/n_1)^2; P_2/P_1 = (n_2/n_1)^3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kipas 30 kW (1.480 rpm, 18.000 m^3/jam, 1.200 Pa) diturunkan ke 80% kecepatan (1.184 rpm); diperoleh aliran Q_2 = 14.400 m^3/jam, tekanan H_2 = 1.200 x 0,64 = 768 Pa, dan daya poros P_2 = 30 x (0,80)^3 = 15,36 kW (hemat 48,8%!). Latihan: hitung Q_2, H_2, dan P_2 bila kecepatan kipas tersebut diturunkan menjadi 70%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 16A (Hukum Afinitas Pompa dan Kipas Sentrifugal): Berfokus pada aplikasi VFD pada pompa sentrifugal dan kipas berdasarkan hukum afinitas; beban torsi konstan dibahas di Bab 17. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjadi argumen finansial utama penggunaan VFD dibanding starter DOL (Buku 02).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus kubik hukum afinitas secara membabi buta pada sistem pompa dengan head statis sangat tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Konsumsi Energi: VFD vs Katup Cekik (Throttle Valve)</h3></summary>
  <p><strong>Catatan:</strong> Kerugian energi hidraulik akibat membuang tekanan di katup atau damper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penghematan daya tahunan (kWh dan biaya) saat beralih dari katup cekik ke VFD.</p>
  <h4>Poin bahasan</h4><p>Pada sistem pompa tanpa VFD, aliran diatur dengan menyempitkan katup sehingga pompa tetap memompa melawan tekanan tinggi buatan dan membuang energi sebagai panas/kebisingan. VFD menurunkan tekanan tepat sesuai kebutuhan kurva sistem. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>E_save: penghematan energi tahunan (kWh/tahun). t_op: jam operasi tahunan (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_save = (P_valve - P_VFD) x t_op; Penghematan biaya = E_save x tarif_kWh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pompa air pendingin 45 kW bekerja 6.000 jam/tahun pada aliran 75%. Dengan katup cekik, daya serap masih ≈ 38 kW; dengan VFD (termasuk efisiensi VFD 0,97), daya serap turun ke (45 x 0,75^3) / 0,97 = 19,6 kW. Penghematan = (38 - 19,6) x 6.000 = 110.400 kWh/tahun (≈ Rp 165,6 juta/tahun pada Rp 1.500/kWh). Latihan: hitung E_save dan penghematan biaya tahunan untuk blower 37 kW (5.000 jam/tahun, tarif Rp 1.450/kWh) dengan daya damper 31 kW dibanding daya VFD 15,2 kW.</p>
  <h4>Batas Cakupan</h4><p>Subbab 16B (Perbandingan Konsumsi Energi: VFD vs Katup Cekik (Throttle Valve)): Berfokus pada aplikasi VFD pada pompa sentrifugal dan kipas berdasarkan hukum afinitas; beban torsi konstan dibahas di Bab 17. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Diteruskan pada analisis head statis dan titik kerja kurva sistem Subbab 16C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rugi efisiensi VFD sekitar 2–4% ketika menghitung daya aktual listrik sisi jaringan.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Head Statis terhadap Penghematan Energi Pompa</h3></summary>
  <p><strong>Catatan:</strong> Mengapa pompa transfer bertingkat tidak bisa dihemat sebesar pompa sirkulasi tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung daya poros aktual ketika head sistem terdiri atas komponen statis dan gesek.</p>
  <h4>Poin bahasan</h4><p>Pada pompa sirkulasi tertutup (chiller loop), head statis nol sehingga hukum afinitas murni berlaku. Pada pompa transfer air ke menara tinggi (head statis besar), penghematan energi berkurang karena pompa harus tetap menghasilkan tekanan minimal untuk mengangkat kolom air. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>H_stat: head statis tetap (m). H_fric: head gesek pipa (m). H_tot = H_stat + H_fric.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_min_alir = f_n x √(H_stat / H_n); daya aktual P ≈ (rho x g x Q x H_tot) / (3,6 x 10^6 x eta_p).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pompa transfer memompa air (rho = 1.000 kg/m^3, g = 9,81) dengan H_stat = 25 m dan H_fric nominal = 25 m (H_tot_n = 50 m) pada Q_n = 120 m^3/jam; pada aliran 70% (84 m^3/jam), H_fric turun menjadi 25 x 0,49 = 12,25 m sehingga H_tot = 37,25 m (hanya turun 25,5%, bukan 51%!). Daya hidraulik = (1.000 x 9,81 x 84 x 37,25) / 3.600.000 = 8,53 kW. Latihan: hitung H_tot dan daya hidraulik pada aliran 60% untuk sistem pompa dengan H_stat = 20 m, H_fric_n = 30 m, dan Q_n = 100 m^3/jam.</p>
  <h4>Batas Cakupan</h4><p>Subbab 16C (Pengaruh Head Statis terhadap Penghematan Energi Pompa): Berfokus pada aplikasi VFD pada pompa sentrifugal dan kipas berdasarkan hukum afinitas; beban torsi konstan dibahas di Bab 17. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Mengoreksi estimasi optimis berlebih dalam studi kelayakan energi.</p>
  <h4>Kesalahan umum</h4><p>Menjanjikan penghematan energi 70% pada pompa booster gedung tinggi hanya dengan menghitung (0,65)^3.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi AHU, Cooling Tower Fan, dan Pengaturan Berbasis Suhu/ΔP</h3></summary>
  <p><strong>Catatan:</strong> Kontrol kipas HVAC menggunakan VFD dengan umpan balik suhu atau tekanan statis saluran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung profil konsumsi energi tahunan kipas variabel dengan profil beban bertingkat (bin hours).</p>
  <h4>Poin bahasan</h4><p>Sistem HVAC jarang beroperasi pada beban penuh 100%. Dengan menggunakan metode bin-hours (jam operasi pada beban 100%, 75%, 50%), perhitungan penghematan energi VFD mencerminkan kondisi musiman yang realistis. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_bin: jam operasi pada persentase beban tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_total = sum(P_bin x t_bin).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kipas AHU 22 kW beroperasi 4.000 jam/tahun: 20% waktu (800 jam) di 100% (22 kW), 50% (2.000 jam) di 75% (9,28 kW), dan 30% (1.200 jam) di 50% (2,75 kW). Total energi VFD = 17.600 + 18.560 + 3.300 = 39.460 kWh dibanding 88.000 kWh tanpa VFD (hemat 48.540 kWh atau 55,2%). Latihan: hitung total energi VFD dan persen penghematan untuk kipas 15 kW (4.500 jam/tahun) dengan profil 25% di 100%, 50% di 70%, dan 25% di 55%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 16D (Aplikasi AHU, Cooling Tower Fan, dan Pengaturan Berbasis Suhu/ΔP): Berfokus pada aplikasi VFD pada pompa sentrifugal dan kipas berdasarkan hukum afinitas; beban torsi konstan dibahas di Bab 17. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan konfigurasi PID internal pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kipas menara pendingin berputar 50 Hz pada malam hari yang dingin ketika suhu air sudah tercapai.</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan Sederhana Payback Period dan Lifecycle Cost (LCC)</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi keekonomian penggantian sistem konvensional menjadi sistem VFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung rasio LCC dan periode pengembalian modal (ROI/Payback) secara transparan.</p>
  <h4>Poin bahasan</h4><p>Biaya pembelian motor dan VFD hanya menyumbang sekitar 5%–10% dari total biaya siklus hidup (LCC) sistem pompa/kipas selama 15 tahun; porsi terbesar (85%+) berasal dari biaya energi listrik. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>CAPEX_VFD: biaya pengadaan &amp; instalasi VFD. Saving_yr: penghematan energi bersih per tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Payback = CAPEX_VFD / Saving_yr; ROI (%) = (Saving_yr / CAPEX_VFD) x 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: retrofit VFD 45 kW termasuk panel dan filter menelan biaya CAPEX = Rp 95 juta dan menghasilkan penghematan energi bersih Rp 62 juta/tahun; Payback = 95 / 62 = 1,53 tahun (≈ 18,4 bulan) dengan ROI tahunan 65,3%. Latihan: hitung Payback (tahun) dan ROI (%) jika investasi retrofit kipas 30 kW adalah Rp 72 juta dengan penghematan energi bersih 28.000 kWh/tahun pada tarif Rp 1.500/kWh.</p>
  <h4>Batas Cakupan</h4><p>Subbab 16E (Perhitungan Sederhana Payback Period dan Lifecycle Cost (LCC)): Berfokus pada aplikasi VFD pada pompa sentrifugal dan kipas berdasarkan hukum afinitas; beban torsi konstan dibahas di Bab 17. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan penyusunan proposal teknis di studi kasus Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hanya harga beli starter DOL vs VFD tanpa memperhitungkan biaya listrik 10–15 tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi Beban Torsi Konstan, Konveyor, dan Mesin Berat</h2></summary>
<p><strong>Catatan:</strong> Heavy Duty sizing, konveyor bermuatan penuh, extruder, hoist, dan kontrol keseimbangan beban.</p>
  <details>
  <summary><h3>A. Konveyor Sabuk dan Pengaturan Torsi Start (Heavy Duty 150%)</h3></summary>
  <p><strong>Catatan:</strong> Kebutuhan torsi puncak saat sabuk penuh material mulai bergerak dari diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung arus overload VFD minimum saat start konveyor berat.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari pompa, konveyor sabuk menuntut torsi start 130%–150% dari torsi nominal untuk mengatasi gesekan statis dan inersia material. Oleh karena itu VFD wajib dipilih pada rating Heavy Duty (HD) atau di-oversize satu tingkat. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_HD: rating arus kontinu Heavy Duty VFD (A). k_ov: faktor overload (1,5x untuk 60 s).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_ov_tersedia = k_ov x I_HD ≥ T_start_ratio x I_FLC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: konveyor 22 kW (I_FLC = 43 A) membutuhkan torsi start 145% (arus ≈ 62,4 A); bila dipilih VFD HD 45 A (overload 150% = 67,5 A selama 60 s), syarat terpenuhi dengan margin 5,1 A. Latihan: periksa apakah VFD HD 60 A (overload 150%) cukup untuk konveyor 30 kW (I_FLC = 58 A) dengan kebutuhan torsi start 160%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 17A (Konveyor Sabuk dan Pengaturan Torsi Start (Heavy Duty 150%)): Berfokus pada aplikasi torsi konstan, konveyor, dan mesin berat; keselamatan listrik dan LOTO dibahas di Bab 18. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Berbeda dengan sizing Normal Duty untuk kipas/pompa pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan VFD Normal Duty (overload 110%) untuk konveyor batu bara yang penuh beban.</p>
  </details>
  <details>
  <summary><h3>B. Kompresor Torak, Ekstruder, dan Mesin Mixer</h3></summary>
  <p><strong>Catatan:</strong> Beban berfluktuasi tinggi dan risiko torsi puncak berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan apakah mode Sensorless Vector atau Closed-Loop diperlukan serta batas suhu motor.</p>
  <h4>Poin bahasan</h4><p>Mesin ekstruder dan kompresor perpindahan positif (positive displacement) membutuhkan torsi konstan sepanjang kecepatan bahkan hingga putaran rendah. Mode Vector Control dan pendinginan paksa motor (IC416) memastikan keandalan kerja kontinu. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>T_ripple: fluktuasi torsi siklus (N.m). T_avg: torsi rata-rata (N.m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rating arus VFD dipilih ≥ 1,10 x I_FLC + margin fluktuasi puncak kompresor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kompresor torak 37 kW (I_FLC = 68 A) mengalami lonjakan arus siklik puncak 118% (80,2 A); memilih VFD HD 75 A (1,10 x 68 = 74,8 A, overload 150% = 112,5 A) menjaga sistem bebas trip arus lebih. Latihan: tentukan rating kontinu HD VFD minimum untuk mixer 55 kW (FLC = 100 A) dengan faktor margin 1,15 dan cek arus overload 150%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 17B (Kompresor Torak, Ekstruder, dan Mesin Mixer): Berfokus pada aplikasi torsi konstan, konveyor, dan mesin berat; keselamatan listrik dan LOTO dibahas di Bab 18. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan proteksi termal motor IC416 pada Subbab 14E.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan kecepatan pompa roda gigi/torak sambil mengira daya turun pangkat tiga seperti pompa sentrifugal.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Hoist / Crane dan Sinkronisasi Rem Mekanik</h3></summary>
  <p><strong>Catatan:</strong> Penahanan torsi nol (zero-speed holding) dan urutan pembukaan/penutupan rem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun urutan waktu (timing sequence) pelepasan rem mekanik agar beban tidak melorot.</p>
  <h4>Poin bahasan</h4><p>Pada hoist vertikal, VFD harus membangun fluks dan torsi penuh (≈ 100%–120% T_n) sebelum memberi sinyal buka pada kontaktor rem mekanik. Saat berhenti, rem harus mencengkeram penuh sebelum torsi VFD dimatikan. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_mag: waktu pembangkitan fluks motor (s). t_brake_open: jeda buka rem (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_total_lepas = t_mag + t_brake_open; syarat aman: torsi motor ≥ 1,1 x T_beban saat rem dilepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor hoist 15 kW (T_n = 97 N.m) mengangkat beban setara 82 N.m; VFD disetel pre-torque 100% (97 N.m &gt; 90,2 N.m) dengan waktu magnetisasi t_mag = 0,25 s dan tunda konfirmasi rem terbuka t_brake_open = 0,30 s (total 0,55 s sebelum ramp naik). Latihan: hitung ambang torsi aman (1,1x) dan total waktu lepas untuk hoist berbeban 115 N.m (t_mag = 0,3 s, t_brake_open = 0,25 s).</p>
  <h4>Batas Cakupan</h4><p>Subbab 17C (Aplikasi Hoist / Crane dan Sinkronisasi Rem Mekanik): Berfokus pada aplikasi torsi konstan, konveyor, dan mesin berat; keselamatan listrik dan LOTO dibahas di Bab 18. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Wajib dipadukan dengan braking resistor (Bab 3) atau AFE (Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Melepas rem mekanik secara bersamaan dengan perintah Start saat VFD masih berfluks nol sehingga beban melorot jatuh sesaat.</p>
  </details>
  <details>
  <summary><h3>D. Pembagian Beban (Load Sharing / Droop Control) Dua Motor Terkopel</h3></summary>
  <p><strong>Catatan:</strong> Menghindari perkelahian torsi antara dua VFD yang memutar satu poros/konveyor panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penurunan kecepatan droop (%) untuk menyeimbangkan torsi antara motor Master dan Follower.</p>
  <h4>Poin bahasan</h4><p>Ketika dua motor terhubung mekanik kaku (seperti dua drum konveyor sabuk), selisih kecepatan sekecil 1 rpm dapat membuat satu motor menanggung 150% beban sementara motor lain mengerem. Droop control menurunkan kecepatan sedikit sebanding dengan arus torsi sehingga beban terbagi merata. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>d_droop: persen droop kecepatan pada torsi 100% (umumnya 1%–3%).</p>
  <h4>Rumus &amp; prosedur</h4><p>n_set = n_ref - (d_droop/100) x n_n x (T_aktual / T_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dua motor identik 1.500 rpm disetel d_droop = 2,0% (30 rpm pada torsi 100%); jika referensi n_ref = 1.200 rpm dan motor A terbeban 90% torsi, kecepatan efektif motor A turun sebesar 0,02 x 1.500 x 0,90 = 27 rpm menjadi 1.173 rpm agar motor B mengambil porsi beban lebih besar. Latihan: hitung kecepatan efektif motor dengan droop 2,5% pada n_ref = 1.000 rpm, n_n = 1.470 rpm, dan torsi aktual 80%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 17D (Pembagian Beban (Load Sharing / Droop Control) Dua Motor Terkopel): Berfokus pada aplikasi torsi konstan, konveyor, dan mesin berat; keselamatan listrik dan LOTO dibahas di Bab 18. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Memerlukan konfigurasi Closed-Loop atau Sensorless Vector pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyetel kedua VFD terkopel kaku dalam mode kontrol kecepatan murni tanpa droop atau mode torque follower.</p>
  </details>
  <details>
  <summary><h3>E. Pembalikan Arah Putaran (Reversing) Tanpa Kontaktor Daya</h3></summary>
  <p><strong>Catatan:</strong> Mengubah urutan fasa U-V-W secara elektronik di dalam inverter IGBT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung waktu total siklus balik arah termasuk jeda perlambatan.</p>
  <h4>Poin bahasan</h4><p>VFD membalik arah putaran motor hanya dengan membalik urutan fasa sinyal PWM di perangkat lunak tanpa memerlukan dua kontaktor pembalik fasa mekanik. Waktu henti terkendali (ramp-down lalu ramp-up) menghilangkan kejut mekanik. Sumber: <a href="https://cache.industry.siemens.com/dl/files/185/83180185/att_1023081/v1/SINAMICS_Engineering_manual_V6.6_February_2020_external-e.pdf">Siemens SINAMICS Engineering Manual V6.6 (PWM, SVM, V/f &amp; Field-Oriented Vector Control)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_rev_total: waktu total perubahan arah dari +f ke -f (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_rev_total = t_dec + t_dwell + t_acc.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: meja pengumpan bekerja pada +40 Hz dengan waktu deselerasi t_dec = 4,0 s, jeda nol kecepatan t_dwell = 1,0 s, dan akselerasi arah balik t_acc = 4,0 s (total waktu balik arah t_rev_total = 9,0 s). Latihan: hitung t_rev_total jika motor beroperasi +50 Hz dengan t_dec = 6,5 s, t_dwell = 1,5 s, dan t_acc = 5,5 s.</p>
  <h4>Batas Cakupan</h4><p>Subbab 17E (Pembalikan Arah Putaran (Reversing) Tanpa Kontaktor Daya): Berfokus pada aplikasi torsi konstan, konveyor, dan mesin berat; keselamatan listrik dan LOTO dibahas di Bab 18. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menghemat ruang dan menghilangkan perawatan kontak pada rangkaian reversing DOL di Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Memasang kontaktor pembalik fasa mekanik di sisi keluaran U-V-W VFD yang dioperasikan saat inverter aktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Keselamatan Listrik, LOTO, dan Bahaya Tegangan Sisa DC Link</h2></summary>
<p><strong>Catatan:</strong> Prosedur isolasi energi, waktu tunggu pengosongan kapasitor DC, APD busur api, dan pemeliharaan aman.</p>
  <details>
  <summary><h3>A. Bahaya Tegangan Sisa Kapasitor DC Link dan Waktu Tunggu Pengosongan</h3></summary>
  <p><strong>Catatan:</strong> Protokol menunggu 5–15 menit setelah sumber AC diputus sebelum membuka penutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung waktu peluruhan eksponensial tegangan kapasitor melalui resistor bleeder internal.</p>
  <h4>Poin bahasan</h4><p>Meski sakelar pemutus daya utama sudah dimatikan dan lampu indikator panel padam, kapasitor DC link di dalam VFD masih menyimpan tegangan mematikan (500–800 V DC) selama beberapa menit hingga dikosongkan resistor bleeder. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>R_bleed: resistansi pengosongan (ohm). C_dc: kapasitansi total (F). V_safe: ambang tegangan aman (&lt; 50 V DC).</p>
  <h4>Rumus &amp; prosedur</h4><p>V(t) = V_0 x e^(-t / (R_bleed x C_dc)); t_safe = R_bleed x C_dc x ln(V_0 / V_safe).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: VFD 400 V (V_0 = 566 V DC) memiliki C_dc = 4.700 uF dan R_bleed = 22 kohm (tau = 22.000 x 0,0047 = 103,4 s); waktu peluruhan hingga V_safe = 50 V DC adalah t_safe = 103,4 x ln(566 / 50) = 103,4 x 2,427 = 251 s (4,18 menit; prosedur standar mewajibkan tunggu ≥ 5–10 menit + verifikasi ukur). Latihan: hitung tau dan t_safe hingga 50 V DC untuk V_0 = 650 V DC, C_dc = 6.800 uF, dan R_bleed = 18 kohm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 18A (Bahaya Tegangan Sisa Kapasitor DC Link dan Waktu Tunggu Pengosongan): Berfokus pada prosedur keselamatan listrik, LOTO, dan tegangan sisa DC link; komisioning serta diagnosis gangguan dibahas di Bab 19. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah pertama mutlak sebelum LOTO dan pengujian insulasi pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membuka penutup terminal VFD hanya karena lampu layar keypad sudah mati tanpa mengukur tegangan DC+ ke DC-.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Lockout/Tagout (LOTO) Enam Langkah pada Panel VFD</h3></summary>
  <p><strong>Catatan:</strong> Isolasi mekanik sakelar utama, verifikasi nol energi AC dan DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun daftar periksa verifikasi nol tegangan fasa-fasa, fasa-tanah, dan DC+ ke DC-.</p>
  <h4>Poin bahasan</h4><p>LOTO pada VFD tidak hanya mengunci pemutus daya AC di hulu, tetapi juga mengamankan sumber kontrol eksternal 24 V/230 V, sumber bypass (bila ada), serta melakukan pengukuran Live-Dead-Live menggunakan voltmeter CAT III/IV 1.000 V. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>CAT III/IV: kategori keselamatan alat ukur terhadap transien tegangan panel industri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan uji verifikasi: (1) uji alat pada sumber hidup, (2) ukur L1-L2, L2-L3, L3-L1, L-PE, serta DC+ ke DC- (&lt; 5 V), (3) uji ulang alat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dalam verifikasi panel VFD 400 V dengan 1 rangkaian bypass dan 1 suplai kontrol 230 V, terdapat minimal 3 titik isolasi LOTO yang wajib dipasang gembok pribadi serta 8 titik pengukuran nol tegangan (3 AC hulu, 3 AC keluaran, 2 DC link). Latihan: identifikasi jumlah titik isolasi LOTO dan pengukuran wajib jika satu kabinet memuat dua VFD ber-bypass dengan catu kontrol bersama.</p>
  <h4>Batas Cakupan</h4><p>Subbab 18B (Prosedur Lockout/Tagout (LOTO) Enam Langkah pada Panel VFD): Berfokus pada prosedur keselamatan listrik, LOTO, dan tegangan sisa DC link; komisioning serta diagnosis gangguan dibahas di Bab 19. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prosedur keselamatan panel MCC pada Buku 01 dan starter Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Hanya menekan tombol OFF/STOP atau mengandalkan STO sebagai pengganti gembok LOTO.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan Kerusakan VFD Saat Uji Tahanan Isolasi (Megger)</h3></summary>
  <p><strong>Catatan:</strong> Melepas kabel daya motor dan kontrol sebelum menyuntikkan tegangan 500–1.000 V DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan batas aman tegangan uji megger untuk motor dan prosedur wajib isolasi VFD.</p>
  <h4>Poin bahasan</h4><p>Menyuntikkan tegangan tinggi dari insulation tester (megger) 500 V atau 1.000 V DC langsung ke terminal keluaran U-V-W atau masukan L1-L2-L3 VFD akan menghancurkan komponen semikonduktor IGBT, kapasitor filter EMC, dan MOV internal. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>R_iso: tahanan isolasi belitan motor (Mohm). V_test: tegangan uji DC megger (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat standar IEEE 43 motor 400 V: uji pada 500 V DC (atau 1.000 V DC) dengan tahanan minimum R_iso ≥ 5 Mohm (baru: &gt; 100 Mohm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: saat pengujian tahanan isolasi motor 37 kW (400 V) pada suhu belitan 30 C, terukur R_iso = 85 Mohm (jauh di atas 5 Mohm) setelah seluruh tiga kabel fasa dilepas total dari terminal U-V-W VFD. Latihan: tentukan status kelayakan motor 400 V apabila hasil megger 500 V DC menunjukkan 2,4 Mohm di lingkungan lembap.</p>
  <h4>Batas Cakupan</h4><p>Subbab 18C (Pencegahan Kerusakan VFD Saat Uji Tahanan Isolasi (Megger)): Berfokus pada prosedur keselamatan listrik, LOTO, dan tegangan sisa DC link; komisioning serta diagnosis gangguan dibahas di Bab 19. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Bagian dari protokol pemeliharaan berkala dan diagnosis gangguan tanah Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji megger pada kabel motor sementara ujung lainnya masih terpasang erat di terminal VFD.</p>
  </details>
  <details>
  <summary><h3>D. Pengelolaan Bahaya Busur Api (Arc Flash) di Sekitar Kabinet VFD</h3></summary>
  <p><strong>Catatan:</strong> Estimasi batas aman arc flash dan penggunaan APD berperingkat cal/cm^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengaitkan energi insiden terhitung dengan kategori APD NFPA 70E yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Meskipun VFD tidak memiliki banyak bagian bergerak mekanis, hubung singkat pada busbar masukan atau bus DC berenergi tinggi tetap dapat memicu ledakan busur api. Panel harus tertutup rapat saat pengoperasian normal. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>E_inc: energi insiden arc flash pada jarak kerja (cal/cm^2). AFB: Arc Flash Boundary (cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peringkat APD: CAT 1 (≥ 4 cal/cm^2), CAT 2 (≥ 8 cal/cm^2), CAT 3 (≥ 25 cal/cm^2), CAT 4 (≥ 40 cal/cm^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: hasil studi koordinasi pada panel VFD 400 V menunjukkan energi insiden E_inc = 9,4 cal/cm^2 pada jarak kerja 45 cm; karena nilainya di atas 8 cal/cm^2, teknisi wajib menggunakan APD minimal kategori CAT 3 (atau menurunkan waktu trip SCPD hulu). Latihan: tentukan kategori APD minimum yang wajib dipakai apabila studi arc flash menghasilkan E_inc = 6,2 cal/cm^2.</p>
  <h4>Batas Cakupan</h4><p>Subbab 18D (Pengelolaan Bahaya Busur Api (Arc Flash) di Sekitar Kabinet VFD): Berfokus pada prosedur keselamatan listrik, LOTO, dan tegangan sisa DC link; komisioning serta diagnosis gangguan dibahas di Bab 19. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pengaturan trip magnetik SCPD pada Subbab 14A.</p>
  <h4>Kesalahan umum</h4><p>Membuka pintu kabinet VFD bertegangan tinggi dengan kemeja sintetis biasa tanpa pelindung wajah arc-rated.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Pembongkaran, Penanganan Statis (ESD), dan Reformasi Kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Merawat kapasitor elektrolit VFD yang disimpan lama (&gt; 1–2 tahun) di gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun jadwal tegangan bertahap (reforming) untuk memulihkan lapisan oksida dielektrik kapasitor.</p>
  <h4>Poin bahasan</h4><p>Kapasitor elektrolit aluminium pada VFD cadangan yang tidak diberi tegangan lebih dari 1–2 tahun mengalami degradasi lapisan dielektrik. Memberi tegangan penuh mendadak dapat membuat arus bocor tinggi dan meledakkan kapasitor. Sumber: <a href="https://www.tacocomfort.com/documents/FileLibrary/Facts_worth_knowing_about_frequency_converters.pdf">Danfoss — Facts Worth Knowing about Frequency Converters</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_simpan: lama penyimpanan tanpa energi (bulan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Umumnya setelah &gt; 12–24 bulan penyimpanan: lakukan reforming bertahap (mis. 50% V selama 30 mnt, 75% selama 30 mnt, 100% selama 60 mnt).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: VFD cadangan 400 V telah disimpan di gudang selama 30 bulan; tahapan reforming dengan suplai DC/variac adalah 280 V DC (30 mnt), 420 V DC (30 mnt), lalu 560 V DC (60 mnt) sambil memantau arus bocor turun stabil. Latihan: susun jadwal 3 tahap reforming tegangan dan durasi untuk VFD 480 V (V_dc penuh = 650 V DC) yang disimpan 36 bulan.</p>
  <h4>Batas Cakupan</h4><p>Subbab 18E (Prosedur Pembongkaran, Penanganan Statis (ESD), dan Reformasi Kapasitor): Berfokus pada prosedur keselamatan listrik, LOTO, dan tegangan sisa DC link; komisioning serta diagnosis gangguan dibahas di Bab 19. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Mendukung manajemen suku cadang pabrik pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyambungkan VFD cadangan berumur simpan 4 tahun ke jaringan 400 V tanpa proses reforming.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Komisioning (FAT/SAT), Diagnosis Gangguan, dan Pemeliharaan</h2></summary>
<p><strong>Catatan:</strong> Daftar periksa FAT/SAT, kode fault umum VFD, pembersihan heatsink, dan penggantian kipas/kapasitor.</p>
  <details>
  <summary><h3>A. Daftar Periksa Pengujian Pabrik (FAT) dan Lapangan (SAT)</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi urutan pra-komisioning sebelum menyalakan motor pertama kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengeksekusi pemeriksaan dingin (cold check) dan uji berbeban (hot check) secara berurutan.</p>
  <h4>Poin bahasan</h4><p>Komisioning terstruktur mencegah kegagalan fatal akibat kesalahan pengkabelan. Tahap cold check memverifikasi torsi baut, kontinuitas PE, dan isolasi kabel; hot check memeriksa parameter motor, auto-tuning, arah putaran, dan uji beban penuh. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>FAT: Factory Acceptance Test. SAT: Site Acceptance Test.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan wajib: Cold check -&gt; Power-up tanpa beban -&gt; Input data motor -&gt; ID Run -&gt; Bump test arah -&gt; Ramp test -&gt; Uji beban penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada panel pompa 55 kW dilakukan uji jalan 2 jam pada beban penuh; suhu heatsink stabil di 62 C (batas trip 85 C, margin 23 C) dan selisih arus antar fasa U-V-W maksimum 1,8% (U = 96,2 A, V = 95,4 A, W = 94,5 A; rata-rata 95,4 A). Latihan: hitung persen ketidakseimbangan arus keluaran fasa jika terukur U = 64,0 A, V = 61,5 A, dan W = 60,5 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 19A (Daftar Periksa Pengujian Pabrik (FAT) dan Lapangan (SAT)): Berfokus pada pengujian FAT/SAT, komisioning, troubleshooting, dan pemeliharaan; studi kasus desain terpadu dibahas di Bab 20. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Meliputi pengujian integrasi PID (Bab 7) dan komunikasi PLC (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Langsung menekan tombol Run pada frekuensi 50 Hz tanpa mengecek arah putaran pompa terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis Fault Umum: Overcurrent (OC) dan Short Circuit (SC)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan penyebab internal VFD, kabel motor, dan gangguan mekanik beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun pohon diagnosis terstruktur untuk kode gangguan OC saat akselerasi, stabil, dan deselerasi.</p>
  <h4>Poin bahasan</h4><p>Overcurrent (OC) umumnya dipicu oleh waktu ramp terlalu cepat, torsi beban tersangkut, korsleting isolasi kabel/motor, atau kesalahan parameter pelat nama. Waktu munculnya trip memberikan petunjuk langsung terhadap akar masalah. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>OC-acc: trip saat percepatan. OC-run: trip saat kecepatan konstan. OC-dec: trip saat pengereman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pemisahan cepat: lepas kabel motor dari U-V-W lalu jalankan VFD di frekuensi rendah; jika tetap OC/SC maka modul IGBT rusak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 22 kW (FLC = 42 A) selalu trip OC pada ambang 150% (63 A) setiap kali ramp 3 s dijalankan; setelah diperiksa torsi beban normal dan waktu ramp dinaikkan menjadi 8 s, arus puncak turun menjadi 48 A (114% FLC) dan tidak lagi trip. Latihan: hitung batas arus trip OC (180%) dan margin keamanan untuk VFD berarus 55 A yang saat start menarik 78 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 19B (Diagnosis Fault Umum: Overcurrent (OC) dan Short Circuit (SC)): Berfokus pada pengujian FAT/SAT, komisioning, troubleshooting, dan pemeliharaan; studi kasus desain terpadu dibahas di Bab 20. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan fitur pembacaan log riwayat gangguan dari memori VFD.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan batas arus current limit hingga maksimum tanpa memeriksa apakah motor mengalami macet mekanik.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis Fault Overvoltage (OV), Undervoltage (UV), dan Phase Loss</h3></summary>
  <p><strong>Catatan:</strong> Analisis anomali pada tegangan bus DC dan kualitas suplai jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan trip OV akibat deselerasi beban inersia dibanding lonjakan tegangan jaringan.</p>
  <h4>Poin bahasan</h4><p>Overvoltage (OV) terjadi bila V_dc melampaui ambang ~800–820 V DC (untuk VFD 400 V), paling sering saat deselerasi kipas/pompa terlalu cepat. Undervoltage (UV) terjadi saat tegangan jatuh di bawah ~380–400 V DC akibat dip jaringan atau kehilangan satu fasa. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_OV: ambang trip overvoltage DC (V). V_UV: ambang trip undervoltage DC (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada jaringan 400 V AC: V_dc nominal ≈ 540 V; batas OV tipikal ≈ 800 V DC; batas UV tipikal ≈ 380–410 V DC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sebuah VFD 400 V mengalami lonjakan V_dc dari 540 V menjadi 815 V saat deselerasi 5 s (melampaui batas 800 V sehingga trip OV); memperpanjang waktu deselerasi dari 5 s ke 18 s menurunkan puncak V_dc menjadi 690 V (aman di bawah 800 V). Latihan: hitung selisih persentase kenaikan tegangan DC terhadap nominal 540 V saat mencapai ambang OV 790 V DC dan ambang UV 405 V DC.</p>
  <h4>Batas Cakupan</h4><p>Subbab 19C (Diagnosis Fault Overvoltage (OV), Undervoltage (UV), dan Phase Loss): Berfokus pada pengujian FAT/SAT, komisioning, troubleshooting, dan pemeliharaan; studi kasus desain terpadu dibahas di Bab 20. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Solusi permanen OV beban berat adalah dynamic braking pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan batas waktu tunggu atau menonaktifkan proteksi kehilangan fasa input (input phase loss) sehingga kapasitor bus DC meledak.</p>
  </details>
  <details>
  <summary><h3>D. Diagnosis Overtemperature (OT) dan Pemeliharaan Sistem Pendingin</h3></summary>
  <p><strong>Catatan:</strong> Inspeksi filter debu pintu panel, sirip heatsink, dan umur kipas pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung interval pemeliharaan preventif dan mengestimasi penurunan suhu setelah pembersihan heatsink.</p>
  <h4>Poin bahasan</h4><p>Debu industri berminyak atau serat yang menempel di sirip heatsink menyumbat aliran udara pendingin dan merupakan penyebab utama kegagalan dini komponen daya VFD. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>R_th: resistansi termal heatsink ke udara (K/W).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_hs = T_amb + (P_loss x R_th).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: VFD dengan P_loss = 900 W dan T_amb = 35 C memiliki heatsink bersih R_th = 0,035 K/W sehingga T_hs = 35 + 31,5 = 66,5 C; bila debu menaikkan R_th menjadi 0,060 K/W, suhu melonjak ke 35 + 54 = 89 C (memicu trip OT 85 C). Latihan: hitung T_hs sebelum dan sesudah pembersihan jika P_loss = 1.200 W, T_amb = 38 C, R_th kotor = 0,045 K/W, dan R_th bersih = 0,028 K/W.</p>
  <h4>Batas Cakupan</h4><p>Subbab 19D (Diagnosis Overtemperature (OT) dan Pemeliharaan Sistem Pendingin): Berfokus pada pengujian FAT/SAT, komisioning, troubleshooting, dan pemeliharaan; studi kasus desain terpadu dibahas di Bab 20. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan desain debit aliran udara panel pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan debu di dalam VFD menggunakan udara bertekanan tinggi yang mengandung uap air dan oli.</p>
  </details>
  <details>
  <summary><h3>E. Umur Pakai Komponen Elektrolit (Kapasitor &amp; Kipas) dan Penggantian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung estimasi sisa umur pakai berdasarkan hukum Arrhenius suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung umur pakai kapasitor elektrolit dan kipas pendingin untuk suhu operasi panel aktual.</p>
  <h4>Poin bahasan</h4><p>Kapasitor elektrolit dan kipas pendingin adalah dua komponen VFD berumur terbatas. Berdasarkan hukum Arrhenius, setiap penurunan suhu operasi sebesar 10 C melipatgandakan umur pakai kapasitor elektrolit. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/product-specification-guide-/afd-vfd-general-purpose-powerxl-dg1.pdf">Eaton — PowerXL DG1 Adjustable Frequency Drive Specification Guide</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>L_base: umur dasar kapasitor pada suhu rating T_max (jam). T_op: suhu operasi aktual (C).</p>
  <h4>Rumus &amp; prosedur</h4><p>L_est = L_base x 2^((T_max - T_op) / 10).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kapasitor berperingkat L_base = 5.000 jam pada T_max = 105 C yang beroperasi rata-rata pada suhu internal T_op = 65 C memiliki estimasi umur L_est = 5.000 x 2^((105 - 65) / 10) = 5.000 x 16 = 80.000 jam (≈ 9,1 tahun operasi kontinu). Latihan: hitung estimasi umur kapasitor dalam jam dan tahun operasi (8.760 jam/tahun) jika L_base = 4.000 jam pada 105 C beroperasi di suhu internal 75 C.</p>
  <h4>Batas Cakupan</h4><p>Subbab 19E (Umur Pakai Komponen Elektrolit (Kapasitor &amp; Kipas) dan Penggantian): Berfokus pada pengujian FAT/SAT, komisioning, troubleshooting, dan pemeliharaan; studi kasus desain terpadu dibahas di Bab 20. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar anggaran OPEX pemeliharaan jangka panjang pabrik.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jadwal penggantian kipas pendingin tahun ke-4 hingga ke-5 sehingga VFD rusak akibat panas berlebih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Desain Terpadu: Pompa Chilled Water 55 kW &amp; Blower 30 kW</h2></summary>
<p><strong>Catatan:</strong> Sintesis perhitungan lengkap mulai dari sizing VFD, mitigasi harmonisa, PID, proteksi, hingga evaluasi energi.</p>
  <details>
  <summary><h3>A. Analisis Profil Beban dan Pemilihan Sizing VFD (Pompa 55 kW &amp; Blower 30 kW)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan rating arus Normal Duty dan verifikasi derating suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun tabel sizing terpadu kedua beban beserta margin arus dan efisiensi.</p>
  <h4>Poin bahasan</h4><p>Studi kasus mengintegrasikan satu pompa chilled water sentrifugal 55 kW (400 V, 50 Hz, FLC = 102 A) dan satu blower AHU 30 kW (FLC = 57 A) di ruang mekanik bersuhu 45 C (k_suhu = 0,92). Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_VFD_min: arus rating VFD minimum setelah derating (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_VFD_min = I_FLC / k_suhu (ketinggian &lt; 1.000 m, mode Normal Duty).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pompa 55 kW membutuhkan VFD minimal 102 / 0,92 = 110,9 A (pilih VFD ND 120 A / 55 kW); blower 30 kW membutuhkan minimal 57 / 0,92 = 62,0 A (pilih VFD ND 68 A / 30 kW). Latihan: hitung ulang sizing arus VFD minimum apabila suhu ruang mekanik naik menjadi 50 C dengan faktor derating k_suhu = 0,85.</p>
  <h4>Batas Cakupan</h4><p>Subbab 20A (Analisis Profil Beban dan Pemilihan Sizing VFD (Pompa 55 kW &amp; Blower 30 kW)): Berfokus pada sintesis perhitungan dan BOM studi kasus pompa chilled water 55 kW serta blower 30 kW dari Bab 1–19. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan metode pemilihan dari Bab 1 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor derating suhu ruang pompa yang minim ventilasi.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Harmonisa dan Pemilihan Mitigasi Sistem Gabungan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus harmonisa gabungan dan kepatuhan IEEE 519 di PCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan TDD dengan choke 4% vs filter harmonisa pasif pada trafo 800 kVA.</p>
  <h4>Poin bahasan</h4><p>Kedua VFD beroperasi pada bus bersama bertrafo 800 kVA (Z = 5%, I_sc = 23.094 A, I_L = 550 A, sehingga I_sc/I_L = 42, batas IEEE 519 TDD = 8%). Evaluasi memastikan instalasi tidak melanggar standar utilitas. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_h_total: jumlah rms arus harmonisa gabungan (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>TDD = (I_h_total / I_L) x 100% ≤ 8,0%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dengan DC choke bawaan (THDi ≈ 38%), kedua VFD (total I_1 ≈ 159 A) menyumbang arus harmonisa ≈ 0,38 x 159 = 60,4 A; sehingga TDD di PCC = (60,4 / 550) x 100% = 11,0% (&gt; 8%, perlu mitigasi!). Memasang filter pasif 5% pada pompa 55 kW (I_h ≈ 5,1 A) menyisakan total 5,1 + 21,7 = 26,8 A sehingga TDD turun ke 4,9% (LULUS). Latihan: hitung TDD bila kedua VFD dipasangi filter harmonisa pasif dengan THDi 6,5%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 20B (Evaluasi Harmonisa dan Pemilihan Mitigasi Sistem Gabungan): Berfokus pada sintesis perhitungan dan BOM studi kasus pompa chilled water 55 kW serta blower 30 kW dari Bab 1–19. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menyintesis materi Bab 10, Bab 11, dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengevaluasi satu VFD tanpa menjumlahkan kontribusi beban non-linier lain pada bus yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Perancangan Proteksi Hulu, Filter Keluaran, dan Kabel EMC</h3></summary>
  <p><strong>Catatan:</strong> Koordinasi sekring aR, RCD Tipe B, dan output choke sesuai panjang kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan BOM proteksi daya dan kabel berpelindung untuk jarak motor 65 m dan 25 m.</p>
  <h4>Poin bahasan</h4><p>Pompa 55 kW terhubung kabel berpelindung sepanjang 65 m sehingga memerlukan output choke (dV/dt) guna menekan refleksi gelombang. Blower 30 kW berjarak 25 m sehingga cukup kabel berpelindung EMC tanpa choke eksternal. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>BOM: Bill of Materials komponen listrik utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sekring aR dipilih sesuai rating katalog VFD (mis. 160 A aR untuk pompa 55 kW; 100 A aR untuk blower 30 kW).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: total estimasi arus bocor kapasitif kabel pompa 65 m (1,6 mA/m) adalah 104 mA dan kabel blower 25 m (1,4 mA/m) adalah 35 mA; masing-masing sirkuit dipasang pemutus independen dengan pentanahan PE ganda dan klem shield 360°. Latihan: hitung arus bocor kapasitif baru jika panjang kabel pompa ditambah menjadi 95 m (1,6 mA/m) dan tentukan rekomendasi output filter.</p>
  <h4>Batas Cakupan</h4><p>Subbab 20C (Perancangan Proteksi Hulu, Filter Keluaran, dan Kabel EMC): Berfokus pada sintesis perhitungan dan BOM studi kasus pompa chilled water 55 kW serta blower 30 kW dari Bab 1–19. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menyintesis prinsip Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jarak aktual tray kabel dari panel ke ruang pompa saat memesan panjang kabel berpelindung.</p>
  </details>
  <details>
  <summary><h3>D. Pengaturan PID, Sleep/Wake, dan Integrasi Modbus ke BMS</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan setpoint tekanan ΔP pipa, ambang tidur, dan peta register BMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung parameter operasional PID dan verifikasi alamat register pemantauan energi.</p>
  <h4>Poin bahasan</h4><p>Pompa 55 kW dikendalikan PID tekanan diferensial 0–4 bar (SP = 2,2 bar, f_min = 28 Hz, f_sleep = 30 Hz selama 25 s, P_wake = 1,8 bar). Data arus, daya kW, kWh, dan status fault dikirim via Modbus RTU 19.200 bps ke Building Management System (BMS). Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>dP: tekanan diferensial pipa (bar). BMS: Building Management System.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu polling 2 unit (20 byte/node, 11 bit/char, jeda 10 ms) = 2 x (11,5 + 10) = 43 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sinyal 4–20 mA sensor ΔP (0–4 bar) pada setpoint 2,2 bar setara arus 4 + (2,2 / 4) x 16 = 12,8 mA; tekanan bangun 1,8 bar setara 4 + (1,8 / 4) x 16 = 11,2 mA. Latihan: hitung arus sinyal mA untuk pembacaan sensor ΔP sebesar 1,4 bar dan 3,1 bar pada skala 0–4 bar.</p>
  <h4>Batas Cakupan</h4><p>Subbab 20D (Pengaturan PID, Sleep/Wake, dan Integrasi Modbus ke BMS): Berfokus pada sintesis perhitungan dan BOM studi kasus pompa chilled water 55 kW serta blower 30 kW dari Bab 1–19. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 7, Bab 8, dan Bab 9 ke dalam skenario nyata.</p>
  <h4>Kesalahan umum</h4><p>Memasang alamat slave Modbus yang sama (ID 1) pada kedua VFD sehingga terjadi tabrakan data komunikasi.</p>
  </details>
  <details>
  <summary><h3>E. Rekapitulasi Panas Panel, Penghematan Energi Tahunan, dan Payback</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi ventilasi kabinet gabungan serta ringkasan kelayakan finansial proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung total debit kipas panel dan masa balik modal (payback period) keseluruhan sistem.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi akhir menyatukan kebutuhan pendinginan panel dan proyeksi penghematan energi tahunan selama 6.000 jam operasi sebagai dasar persetujuan anggaran manajemen. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/variable-frequency-drives/vfd-harmonics-solutions-br04007002e.pdf">Eaton — Clean Power VFD Solutions for Harmonic Distortion (BR04007002E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>P_loss_tot: total panas kabinet gabungan (W). Q_panel: debit udara pendingin (m^3/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Payback_gabungan = Total_CAPEX / Total_Saving_tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: rugi daya VFD pompa (1.650 W), VFD blower (900 W), filter pasif &amp; choke (480 W), serta kontrol (150 W) menghasilkan P_loss_tot = 3.180 W; untuk dT = 10 K dibutuhkan debit udara Q_panel = (3,1 x 3.180) / 10 = 985,8 m^3/jam (pasang 2 kipas @ 550 m^3/jam). Dengan CAPEX total Rp 215 juta dan penghematan energi gabungan 128.000 kWh/tahun (Rp 192 juta/tahun pada Rp 1.500/kWh), Payback = 215 / 192 = 1,12 tahun (13,4 bulan). Latihan: hitung ulang Payback (bulan) bila jam operasi turun ke 4.500 jam/tahun (penghematan proporsional 96.000 kWh/tahun).</p>
  <h4>Batas Cakupan</h4><p>Subbab 20E (Rekapitulasi Panas Panel, Penghematan Energi Tahunan, dan Payback): Berfokus pada sintesis perhitungan dan BOM studi kasus pompa chilled water 55 kW serta blower 30 kW dari Bab 1–19. TIDAK membahas motor EV (di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian perancangan dari Bab 1 sampai Bab 19 secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyertakan rugi panas filter harmonisa pasif dan output choke dalam perhitungan ventilasi panel gabungan.</p>
  </details>
</details>
