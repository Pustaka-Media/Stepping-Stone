<h1>Konveyor dan Sistem Transportasi Internal</h1>

<p><strong>Identitas Buku:</strong> Bidang 02 (Teknik Mesin) &middot; Cabang 06 (Teknik Produksi dan Manufaktur) &middot; Rumpun Sistem Produksi dan Penanganan Material &middot; <strong>Blueprint Buku 66</strong> (19 bab / 96 subbab / 672 Brief).</p>

<p><strong>Batas Cakupan:</strong> Sistem transportasi material: <em>conveyor</em> (<em>belt</em>, <em>roller</em>, <em>chain</em>, <em>overhead</em>, <em>screw</em>); prinsip dan aplikasi; kapasitas dan kecepatan; pemilihan per material dan lingkungan (panas, debu, higiene); keselamatan operasi konveyor sekilas (detail K3 &rarr; rumpun K3 dan Ergonomi Industri); pemeliharaan konveyor pengantar; <em>alignment</em> dan <em>balancing</em> presisi untuk peralatan berputar ada di Buku 38 (Teknik Produksi dan Manufaktur) di Rekayasa Terapan dan Keandalan. <strong>TIDAK</strong> membahas desain mekanis konveyor detail (milik rumpun Elemen Mesin di Konstruksi dan Perancangan Mekanikal), tidak membahas <em>forklift</em> dan <em>crane</em> (milik Buku 67), dan tidak membahas AGV serta otomatisasi (milik Buku 68).</p>

<p><strong>Catatan Keamanan &amp; Kepatuhan Bidang Teknik Mesin:</strong> Seluruh prosedur inspeksi, pembersihan, dan perawatan konveyor mewajibkan isolasi energi penuh (LOTO), perlindungan titik jepit (<em>nip point</em>), penandaan tombol henti darurat sesuai ASME B20.1-2024, serta pengendalian bahaya debu dan beban gravitasi tersimpan.</p>

<h2>Daftar Bab Buku 66</h2>

<details>
<summary><h2>Bab 1: Peran dan Arsitektur Sistem Transportasi Internal</h2></summary>
<p><strong>Catatan:</strong> Memetakan posisi konveyor dalam aliran material pabrik dari penerimaan hingga pengiriman tanpa mengambil alih bahasan forklift, crane, atau AGV.</p>
  <details>
  <summary><h3>A. Taksonomi Aliran Material Diskrit vs Curah</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai taksonomi aliran material diskrit vs curah pada Bab 1 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan karakteristik beban curah (bulk) dan beban satuan (unit load) sebagai dasar pemilihan keluarga konveyor.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi material curah (batubara, biji-bijian, semen) berdasarkan ukuran butir, sudut diam (angle of repose), dan densitas curah dibanding beban satuan (karton, palet, tote); implikasi terhadap profil penampang jalur, kontrol akumulasi, dan kebutuhan penahan samping [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>rho_b = densitas curah (kg/m³); alpha_r = sudut diam (°); U = laju aliran beban satuan (unit/jam) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi jenis beban: (1) ukur massa rata-rata dan dimensi terbesar unit atau distribusi ukuran butir curah, (2) tentukan apakah aliran bersifat kontinu atau intermiten, (3) pilih keluarga konveyor curah [S1] atau unit load [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lini pengemasan mengirim 1.200 karton/jam dengan massa 12 kg/karton sehingga aliran massa efektif m_dot = 1.200 × 12 = 14.400 kg/jam (14,4 t/jam). Latihan: hitung aliran massa jika kapasitas naik 25% menjadi 1.500 karton/jam (kunci: 18,0 t/jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan produksi tingkat pabrik atau desain rak gudang.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan belt, roller, chain, overhead, dan screw conveyor pada Bab 2–6.</p>
  </details>
  <details>
  <summary><h3>B. Indeks Kompleksitas Rute dan Antarmuka Transfer</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai indeks kompleksitas rute dan antarmuka transfer pada Bab 1 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi jumlah titik belok, elevasi, dan titik transfer antar-konveyor terhadap risiko macet dan keausan.</p>
  <h4>Poin bahasan</h4><p>Pemetaan simpul transfer (merge, divert, chute, transfer plate); pengaruh sudut elevasi terhadap risiko gelincir unit atau tumpahan material curah; penentuan titik buffer untuk menyerap variasi waktu siklus antar-mesin [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>N_tr = jumlah titik transfer; theta = sudut kemiringan jalur (°); T_buf = kapasitas waktu penyangga (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu penyangga lokal T_buf = (N_buf × 60) / U dengan N_buf jumlah unit maksimum di zona akumulasi dan U laju keluar (unit/jam); jaga elevasi belt polos umumnya tidak lebih dari 18° agar material curah tidak meluncur balik [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika zona akumulasi menampung N_buf = 24 karton untuk lini U = 720 karton/jam, maka T_buf = (24 × 60) / 720 = 2,0 menit. Latihan: berapa unit penyangga untuk target T_buf = 3,5 menit pada laju 720 karton/jam? (kunci: 42 unit).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang mekanisme sortir otomatis berkecepatan tinggi berbasis visi atau PLC.</p>
  <h4>Keterkaitan</h4><p>Menentukan kebutuhan perhitungan tenaga pada Bab 7 dan mitigasi titik macet Bab 12.</p>
  </details>
  <details>
  <summary><h3>C. Batas Integrasi dengan Forklift, Crane, dan AGV</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai batas integrasi dengan forklift, crane, dan agv pada Bab 1 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan titik serah terima (handoff interface) antara sistem konveyor tetap dan moda transportasi bergerak.</p>
  <h4>Poin bahasan</h4><p>Kriteria pemisahan ekonomi dan tata letak antara jalur tetap konveyor (volume tinggi, rute stabil) dan peralatan fleksibel; desain meja serah terima (P&D station) yang aman bagi operator forklift maupun AGV [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>v_r = laju perpindahan efektif (m/s); d_j = jarak angkut tetap (m); C_util = faktor utilisasi jalur (0–1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi beban jarak harian W_d = Q_h × t_op × d_j (t·m/hari) dengan Q_h kapasitas (t/jam) dan t_op jam operasi/hari; rute dengan beban jarak tinggi dan lintasan permanen memprioritaskan konveyor tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aliran Q_h = 80 t/jam selama t_op = 8 jam/hari pada jarak d_j = 45 m, diperoleh W_d = 80 × 8 × 45 = 28.800 t·m/hari. Latihan: hitung W_d bila d_j dipangkas menjadi 30 m lewat penataan ulang (kunci: 19.200 t·m/hari).</p>
  <h4>Batas Cakupan</h4><p>Operasi dan pemilihan forklift serta crane dibahas di Buku 67; AGV dan otomatisasi di Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan investasi Bab 15 dengan batasan tata letak pabrik.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Dokumentasi Spesifikasi Awal Konveyor</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai struktur dokumentasi spesifikasi awal konveyor pada Bab 1 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun lembar data teknis (data sheet) awal agar vendor dan tim pabrik memakai parameter dasar yang seragam.</p>
  <h4>Poin bahasan</h4><p>Komponen wajib lembar data: profil material (suhu, kadar air, abrasivitas, sifat korosif), kapasitas nominal dan puncak, panjang dan beda tinggi, lebar efektif, jam operasi, kondisi lingkungan, dan standar keselamatan acuan [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_nom = kapasitas nominal (t/jam); Q_max = kapasitas puncak desain (t/jam); f_d = faktor beban puncak (Q_max/Q_nom).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan Q_max = f_d × Q_nom (umumnya f_d = 1,15–1,25 untuk menyerap lonjakan umpan); verifikasi seluruh satuan konsisten dalam SI (m, s, kg, kW) sebelum masuk perhitungan ISO 5048 [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Q_nom = 200 t/jam dan faktor lonjakan f_d = 1,20, maka kapasitas puncak desain Q_max = 200 × 1,20 = 240 t/jam. Latihan: tentukan f_d bila tercatat lonjakan sesaat 276 t/jam pada lini nominal 240 t/jam (kunci: 1,15).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penyusunan dokumen tender hukum atau kontrak pengadaan komersial.</p>
  <h4>Keterkaitan</h4><p>Data sheet ini dipakai langsung saat verifikasi kapasitas pada Bab 7 dan komisioning Bab 16.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Kinerja Utama (KPI) Transportasi Internal</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai kriteria kinerja utama (kpi) transportasi internal pada Bab 1 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan metrik kuantitatif untuk menilai keandalan, throughput, dan efisiensi energi sistem konveyor.</p>
  <h4>Poin bahasan</h4><p>Definisi dan pengukuran KPI inti: availability operasional, rasio daya spesifik (Wh/t·m), tingkat tumpahan/kerusakan unit (%), dan Mean Time Between Failures (MTBF) lintas shift [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>A_op = availability = (T_tot - T_downtime) / T_tot; e_s = konsumsi energi spesifik (Wh/(t·m)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung e_s = (P_avg × 1.000) / (Q_avg × L_eff) dengan P_avg daya rata-rata (kW), Q_avg aliran massa (t/jam), dan L_eff panjang lintasan (m).</p>
  <h4>Contoh &amp; latihan</h4><p>Konveyor berdaya rata-rata P_avg = 12 kW mengangkut Q_avg = 150 t/jam sepanjang L_eff = 100 m menghasilkan e_s = (12 × 1.000) / (150 × 100) = 0,80 Wh/(t·m). Latihan: hitung e_s jika daya turun ke 10,5 kW (kunci: 0,70 Wh/(t·m)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan dasbor BI tingkat korporat atau sistem insentif operator.</p>
  <h4>Keterkaitan</h4><p>KPI diukur rutin dalam program pemeliharaan dasar pada Bab 14 dan audit energi Bab 17.</p>
  </details>
  <details>
  <summary><h3>F. Prinsip Keselamatan Dasar pada Tahap Konseptual</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai prinsip keselamatan dasar pada tahap konseptual pada Bab 1 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi titik bahaya jepit dan geser sejak tahap penentuan rute awal sebelum gambar detail dibuat.</p>
  <h4>Poin bahasan</h4><p>Pengenalan zona bahaya utama (nip point di puli, celah rol penggerak, area transfer chute, jalur silang pejalan kaki), prinsip guarding by location, dan kebutuhan akses isolasi energi (LOTO) sesuai ASME B20.1-2024 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>d_g = jarak aman minimum bukaan pelindung (mm); E_stop = jarak jangkau sakelar darurat/pull-cord (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai seluruh titik jepit pada diagram rute dan pastikan setiap sisi jalur pekerja dilengkapi akses tombol henti darurat yang teridentifikasi jelas per segmen peralatan sesuai klausul 5.11.1(c)(2) ASME B20.1-2024 [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jalur sepanjang 60 m dengan penempatan sakelar darurat atau pull-cord terbagi tiap 15 m memerlukan sedikitnya 4 segmen pemantauan teridentifikasi. Latihan: berapa titik penanda minimum untuk jalur 90 m dengan interval 15 m? (kunci: 6 segmen).</p>
  <h4>Batas Cakupan</h4><p>Analisis K3 mendalam dan perancangan sistem keselamatan fungsional berada di rumpun K3 dan Ergonomi Industri.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada pembahasan pengaman operasi dan bahaya debu di Bab 13.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Konveyor Sabuk (Belt Conveyor): Prinsip dan Aplikasi</h2></summary>
<p><strong>Catatan:</strong> Memahami anatomi kerja belt conveyor untuk material curah maupun kemasan serta parameter seleksi utamanya.</p>
  <details>
  <summary><h3>A. Anatomi Sabuk, Idler, dan Puli Penggerak</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai anatomi sabuk, idler, dan puli penggerak pada Bab 2 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi setiap komponen pembentuk lintasan dan transmisi gaya pada konveyor sabuk.</p>
  <h4>Poin bahasan</h4><p>Susunan lapisan sabuk (cover atas, carcass EP/NN/ST, cover bawah); peran carrying idler berbentuk trough (20°, 35°, 45°), return idler, impact idler di zona muat, serta head/tail/snub/take-up pulley [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>B = lebar sabuk (mm); lambda = sudut trough (°); d_p = diameter puli penggerak (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih sudut trough sesuai sifat aliran material: sudut kecil (20°) untuk material berlumpur atau sensitif, 35° untuk mayoritas material curah industri, dan 45° untuk kapasitas tinggi dengan sabuk fleksibel [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sabuk B = 800 mm dengan rasio lebar efektif penampang sekitar 0,85 × B, lebar zona muat rata-rata mendekati 680 mm. Latihan: hitung lebar zona muat nominal pada B = 1.000 mm dengan rasio 0,85 (kunci: 850 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tebal pelat rangka atau pemilihan baut struktur (rumpun Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung pada perhitungan tahanan gerak ISO 5048 di Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Sudut Kemiringan, Stabilitas Material, dan Skirtboard</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai sudut kemiringan, stabilitas material, dan skirtboard pada Bab 2 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas kemiringan jalur sabuk polos vs sabuk berprofil (cleated/chevron) agar bebas tumpahan.</p>
  <h4>Poin bahasan</h4><p>Hubungan sudut gesek dalam material dengan sudut kemiringan maksimum; fungsi skirtboard dan sealing strip di zona pemuatan untuk meredam energi kinetik jatuhan dan mencegah tumpahan sisi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>beta_max = sudut kemiringan maksimum (°); H = beda tinggi vertikal (m); L_h = panjang proyeksi horizontal (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang miring jalur L = sqrt(L_h² + H²) dan sudut elevasi beta = arctan(H / L_h); jika beta lebih dari 18° pada sabuk polos, evaluasi penggunaan cleat atau penurunan kecepatan sabuk [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Konveyor dengan L_h = 40 m dan H = 10 m memiliki sudut beta = arctan(0,25) = 14,04° dan panjang L = sqrt(1.600 + 100) = 41,23 m. Latihan: hitung sudut elevasi bila H = 15 m dan L_h = 40 m (kunci: 20,56°).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan hopper penampung utama atau pengumpan getar.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan bahaya debu di zona transfer pada Bab 11 dan Bab 13.</p>
  </details>
  <details>
  <summary><h3>C. Sistem Penegang (Take-Up) dan Pengendalian Slip</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai sistem penegang (take-up) dan pengendalian slip pada Bab 2 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja take-up sekrup dan gravitasi dalam menjaga tegangan sabuk di sisi kendur.</p>
  <h4>Poin bahasan</h4><p>Perbandingan take-up sekrup (jalur pendek di bawah 30 m) dengan gravity take-up (jalur menengah–panjang); rumus Euler–Eytelwein untuk rasio tegangan sisi kencang dan kendur serta peran pulley lagging karet [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>T_1 = tegangan sisi kencang (N); T_2 = tegangan sisi kendur (N); mu = koefisien gesek puli; alpha_w = sudut kontak (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio tegangan maksimum tanpa slip: T_1 / T_2 ≤ exp(mu × alpha_w); pastikan tegangan minimum T_2 juga menjaga lendutan sabuk di antara idler tidak lebih dari 2–3% jarak idler [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan mu = 0,35 (lagging karet) dan sudut kontak 180° (alpha_w = 3,1416 rad), exp(0,35 × 3,1416) = 3,00. Bila gaya efektif F_u = T_1 - T_2 = 10 kN, maka T_2 minimum = 10 / (3,00 - 1) = 5,0 kN. Latihan: hitung T_2 min bila mu = 0,40 dan alpha_w = 3,1416 rad (kunci: ≈ 3,98 kN).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang dimensi mekanis poros puli maupun sambungan pasak.</p>
  <h4>Keterkaitan</h4><p>Mengacu pada perhitungan gaya keliling puli di Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Pembersihan Sabuk (Belt Scraper) dan Pelacakan (Tracking)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai pembersihan sabuk (belt scraper) dan pelacakan (tracking) pada Bab 2 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga kebersihan sisi kembali sabuk dari carryback dan mencegah sabuk bergeser ke tepi rangka.</p>
  <h4>Poin bahasan</h4><p>Fungsi primary scraper (polyurethane/carbide) tepat di bawah titik lepas material dan secondary scraper; penyebab umum belt mistracking (muat tidak sentris, idler miring, penumpukan material pada puli) sesuai praktik CEMA 576 [S1][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>c_b = laju carryback (g/m²); P_s = tekanan kontak bilah scraper (kPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur inspeksi tracking: (1) pastikan muatan jatuh tepat di tengah sumbu sabuk, (2) periksa kerataan dan kebersihan seluruh return roller, (3) koreksi posisi idler bertahap sedikit demi sedikit tanpa memaksakan tekanan berlebihan pada tepi sabuk [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sabuk selebar 1,0 m berkecepatan 2,0 m/s membawa carryback 20 g/m² menghasilkan akumulasi 1,0 × 2,0 × 20 = 40 g/s = 144 kg/jam limbah di bawah jalur. Latihan: hitung akumulasi limbah per shift 8 jam (kunci: 1.152 kg).</p>
  <h4>Batas Cakupan</h4><p>Alignment presisi poros motor–gearbox dan balancing rotor dibahas di Buku 38.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan jadwal inspeksi harian pada Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Belt Conveyor untuk Kemasan Datar (Flat Belt)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai aplikasi belt conveyor untuk kemasan datar (flat belt) pada Bab 2 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan desain sabuk datar untuk karton, komponen manufaktur, dan inspeksi visual ringan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan slider bed vs roller bed; pemilihan koefisien gesek sabuk (PVC, PU, karet) untuk tanjakan ringan dan kebutuhan pelepasan samping; pertimbangan higiene permukaan sabuk untuk industri pangan atau farmasi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>mu_b = koefisien gesek unit–sabuk; m_u = massa unit (kg); F_r = gaya dorong beban pada slider bed (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gaya gesek geser sabuk pada slider bed: F_s = mu_s × (m_b + m_l) × g dengan mu_s koefisien gesek sabuk–pelat (umumnya 0,25–0,40 pada pelat baja halus); gunakan roller bed bila daya geser terlalu besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Beban total di atas slider bed sepanjang 12 m adalah 360 kg dengan mu_s = 0,30 sehingga gaya gesek F_s = 0,30 × 360 × 9,81 = 1.059,5 N. Latihan: hitung daya yang hilang karena gesekan slider pada v = 0,5 m/s (kunci: 0,53 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integrasi kamera sortir otomatis (Buku 68).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung bagi konveyor rol pada Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konveyor Rol (Roller Conveyor): Gravitasi, CDLR, dan MDR</h2></summary>
<p><strong>Catatan:</strong> Memilih antara roller gravitasi, chain-driven live roller (CDLR), dan motor-driven roller (MDR) sesuai karakteristik unit.</p>
  <details>
  <summary><h3>A. Konveyor Rol Gravitasi dan Penentuan Pitch Rol</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai konveyor rol gravitasi dan penentuan pitch rol pada Bab 3 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang lintasan rol tanpa penggerak yang aman dengan kemiringan terkontrol dan jarak rol yang stabil.</p>
  <h4>Poin bahasan</h4><p>Aturan minimum tiga rol di bawah beban terpendek agar unit tidak terjungkal atau bergetar; pengaruh diameter rol, jenis bantalan, dan kekakuan dasar karton terhadap sudut kemiringan gravitasi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>p_r = pitch/jarak sumbu antar-rol (mm); L_min = panjang minimum unit (mm); i_g = kemiringan gravitasi (mm/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kriteria p_r ≤ L_min / 3 untuk beban kaku atau L_min / 4 untuk karton lunak; pilih kemiringan gravitasi tipikal 25–45 mm/m untuk karton rata dan verifikasi kecepatan henti agar tidak menabrak terlalu keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Karton berukuran terkecil L_min = 360 mm memerlukan pitch rol p_r ≤ 360 / 3 = 120 mm (pilih standar 100 mm). Latihan: tentukan pitch maksimum untuk palet kaku panjang 1.200 mm (kunci: 400 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain struktur kaki penyangga seismik.</p>
  <h4>Keterkaitan</h4><p>Menjadi opsi berenergi rendah dibanding CDLR dan MDR pada Bab 3.B–C.</p>
  </details>
  <details>
  <summary><h3>B. Chain-Driven Live Roller (CDLR) untuk Beban Berat</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai chain-driven live roller (cdlr) untuk beban berat pada Bab 3 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip penggerak rantai rol-ke-rol untuk memindahkan palet, baja, dan beban berdampak tinggi.</p>
  <h4>Poin bahasan</h4><p>Konstruksi sproket las pada ujung tiap rol yang dihubungkan loop rantai pendek; keunggulan torsi tinggi dan ketahanan terhadap oli, panas, serta benturan palet kayu mengacu ANSI/CEMA 404-2003 (R-2020) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>P_m = daya motor (kW); v = kecepatan angkut (m/s); F_tot = total gaya tarik beban dan rol (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya angkut dasar P = (F_tot × v) / (1.000 × eta_t) dengan eta_t efisiensi transmisi gearbox dan rantai (tipikal 0,75–0,85); gunakan faktor layanan lebih tinggi untuk operasi start–stop berat [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menarik palet total beban 2.500 kg dengan koefisien tahanan efektif 0,06 pada v = 0,25 m/s dan eta_t = 0,80: F = 2.500 × 9,81 × 0,06 = 1.471,5 N dan P = (1.471,5 × 0,25) / (1.000 × 0,80) = 0,46 kW. Latihan: hitung P bila beban naik menjadi 4.000 kg (kunci: 0,74 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis kelelahan gigi sproket atau pemilihan baja poros (Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan konveyor rantai palet pada Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Motor-Driven Live Roller (MDR) 24 V DC dan Zero-Pressure Accumulation</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai motor-driven live roller (mdr) 24 v dc dan zero-pressure accumulation pada Bab 3 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan konsep penggerak zona terdesentralisasi untuk akumulasi karton tanpa tekanan benturan.</p>
  <h4>Poin bahasan</h4><p>Prinsip satu rol bermotor 24 V DC yang menggerakkan beberapa rol slave melalui sabuk O-ring atau Poly-V sesuai ANSI/CEMA 407-2019; pembagian zona fotoelektrik untuk mode singulation dan train release [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>L_z = panjang zona (mm); N_z = jumlah zona; T_z = waktu transit per zona (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kapasitas jalur akumulasi U_z = (3.600 × v) / L_z pada mode pelepasan berurutan; pastikan panjang zona L_z lebih besar dari panjang karton terpanjang ditambah celah sensor 100–150 mm [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kecepatan v = 0,6 m/s dan panjang zona L_z = 0,9 m, waktu transit per zona adalah 1,5 s sehingga laju teoritis U_z = 3.600 / 1,5 = 2.400 unit/jam (sebelum faktor celah). Latihan: hitung laju teoritis untuk L_z = 1,2 m dan v = 0,6 m/s (kunci: 1.800 unit/jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman komunikasi EtherNet/IP atau logika PLC (Buku 68).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan efisiensi energi on-demand yang dievaluasi pada Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Kurva Rol (Roller Curves) dan Perbedaan Kecepatan Tangensial</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai kurva rol (roller curves) dan perbedaan kecepatan tangensial pada Bab 3 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah produk berputar atau keluar jalur saat melewati tikungan konveyor rol.</p>
  <h4>Poin bahasan</h4><p>Perbedaan jarak tempuh sisi dalam dan luar pada tikungan 90°; penggunaan rol tirus (tapered roller) untuk menjaga orientasi produk sejajar sumbu lintasan dibanding rol silinder lurus yang memicu gesekan miring [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>R_in = radius dalam tikungan (mm); R_out = radius luar tikungan (mm); r_v = rasio kecepatan luar/dalam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio kecepatan linier r_v = R_out / R_in; rasio diameter ujung besar terhadap ujung kecil rol tirus idealnya mendekati nilai r_v agar tidak terjadi slip putar.</p>
  <h4>Contoh &amp; latihan</h4><p>Tikungan dengan R_in = 600 mm dan lebar jalur 600 mm (R_out = 1.200 mm) memiliki r_v = 1.200 / 600 = 2,00. Latihan: hitung r_v bila lebar jalur ditambah menjadi 800 mm dengan R_in tetap 600 mm (kunci: 2,33).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan beban sentrifugal kecepatan sangat tinggi pada jalur sortir otomatis.</p>
  <h4>Keterkaitan</h4><p>Menjaga kelancaran aliran menuju titik transfer Bab 12.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Seleksi Material Rol dan Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai kriteria seleksi material rol dan bantalan pada Bab 3 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan lapisan rol dan jenis bantalan dengan beban, kebisingan, kelembapan, dan korosi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan tabung baja karbon galvanis, baja tahan karat AISI 304/316 (zona higienis/washdown), lapisan sleeve PVC/polyurethane (peredam bising dan anti-gores); bantalan presisi berpelumas seumur hidup vs bantalan semi-presisi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>C_r = rating beban statis/dinamis per rol (N); SF_r = faktor keamanan beban kejut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkirakan beban per rol W_r = (m_max × g) / (N_kontak_min) × SF_r dengan N_kontak_min minimal 3 rol yang menumpu penuh; pastikan W_r di bawah rating pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Palet bermassa 900 kg ditumpu penuh oleh 3 rol (SF_r = 1,25) membebani tiap rol sebesar W_r = (900 × 9,81 / 3) × 1,25 = 3.678,8 N. Latihan: hitung beban per rol jika 5 rol aktif menumpu penuh (kunci: 2.207,3 N).</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan pengujian umur L10 bantalan secara detail (Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan pilihan lingkungan lembap/higiene di Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Konveyor Rantai (Chain Conveyor) dan Drag Conveyor</h2></summary>
<p><strong>Catatan:</strong> Mengidentifikasi aplikasi konveyor rantai untuk palet berat, produk bersuhu tinggi, serta material curah dalam selubung tertutup.</p>
  <details>
  <summary><h3>A. Konveyor Rantai Palet Multi-Untai (Multi-Strand)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai konveyor rantai palet multi-untai (multi-strand) pada Bab 4 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur jumlah untai rantai berdasarkan jenis alas palet dan distribusi titik tumpu beban.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi 2-strand untuk palet dengan balok memanjang sejajar gerak dan 3-strand untuk palet berat berbeban tidak merata; peran rel geser UHMW-PE dalam menekan koefisien gesek dan keausan rantai [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>n_s = jumlah untai rantai; T_chain = gaya tarik per untai (N); mu_c = koefisien gesek rantai–rel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gaya tarik total F_c = mu_c × (m_palet + m_rantai) × g; asumsikan distribusi beban tidak merata dengan faktor koreksi 0,6–0,7 untuk memilih rantai per untai yang aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga unit palet masing-masing 1.000 kg melaju di atas jalur 2-strand (mu_c = 0,15) menghasilkan F_c = 0,15 × 3.000 × 9,81 = 4.414,5 N. Dengan faktor pembagian tak merata 0,65, tiap untai menerima sekitar 2.869 N. Latihan: hitung F_c bila mu_c turun ke 0,10 dengan rel UHMW-PE (kunci: 2.943 N).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang pin rantai atau perlakuan panas mata rantai.</p>
  <h4>Keterkaitan</h4><p>Melengkapi transfer palet dari CDLR Bab 3.B.</p>
  </details>
  <details>
  <summary><h3>B. Drag / En-Masse Conveyor untuk Material Curah Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai drag / en-masse conveyor untuk material curah tertutup pada Bab 4 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan rantai berpenggaruk (flight) dalam casing tertutup untuk material berdebu atau berisiko tumpah.</p>
  <h4>Poin bahasan</h4><p>Prinsip gerak en-masse di mana tinggi lapisan material bergerak sebagai blok padat; keunggulan penahanan debu dan emisi dibandingkan belt terbuka, serta risiko abrasi pada dasar casing baja [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>A_m = luas penampang efektif material (m²); v_c = kecepatan rantai (m/s); eta_f = efisiensi isi (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kapasitas volumetrik Q_v = 3.600 × A_m × v_c × eta_f (m³/jam) dan kapasitas massa Q_m = Q_v × rho_b / 1.000 (t/jam); kecepatan rantai umumnya dijaga 0,3–0,7 m/s untuk menekan abrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Palung drag conveyor dengan A_m = 0,08 m², v_c = 0,5 m/s, eta_f = 0,80, dan rho_b = 750 kg/m³ memberikan Q_v = 115,2 m³/jam dan Q_m = 86,4 t/jam. Latihan: hitung Q_m bila rho_b = 1.200 kg/m³ dengan geometri sama (kunci: 138,24 t/jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis ledakan debu kelas ATEX tingkat lanjut (detail K3 di rumpun K3).</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif tertutup saat evaluasi lingkungan berdebu pada Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. Apron dan Slat Conveyor untuk Beban Panas dan Tajam</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai apron dan slat conveyor untuk beban panas dan tajam pada Bab 4 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih pelat baja tumpang tindih (apron/slat) ketika sabuk karet mudah sobek atau meleleh.</p>
  <h4>Poin bahasan</h4><p>Aplikasi pada industri pengecoran, limbah tajam, dan lini perakitan otomotif berat; perbandingan antara apron berbibir samping (leakproof) untuk curah panas vs slat datar untuk unit logam [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>T_mat = suhu kerja material (°C); p_s = pitch rantai slat (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan jarak celah ekspansi termal antar-pelat slat memadai sesuai delta_L = alpha × L_p × delta_T agar pelat tidak macet (jamming) saat terpapar panas berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat slat baja selebar L_p = 1.000 mm (alpha = 11,5 × 10⁻⁶ /°C) yang memanas delta_T = +150 °C memuai sebesar 1,725 mm. Latihan: hitung pemuaian untuk pelat L_p = 1.500 mm pada delta_T = +100 °C (kunci: 1,725 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis metalurgi paduan tahan aus (rumpun Material & Metalurgi).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan pemilihan lingkungan panas pada Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. Pelumasan Rantai, Pemanjangan Pitch, dan Penggantian</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai pelumasan rantai, pemanjangan pitch, dan penggantian pada Bab 4 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau batas keausan sambungan pin–bushing rantai untuk mencegah loncatan gigi sproket.</p>
  <h4>Poin bahasan</h4><p>Mekanisme keausan rantai (perpanjangan akibat aus pin/bushing, bukan mulur elastis); bahaya pelumasan berlebih di lingkungan berdebu abrasif yang membentuk pasta pengikis; batas penggantian tipikal 2–3% perpanjangan pitch [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>delta_p = persentase pemanjangan pitch rantai (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur panjang 10 atau 20 mata rantai dalam kondisi tegang ringan: delta_p = ((L_ukur - L_nom) / L_nom) × 100%; jadwalkan penggantian bila delta_p mendekati 2,0–3,0% sesuai spesifikasi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua puluh mata rantai pitch nominal 50 mm (L_nom = 1.000 mm) terukur 1.024 mm menghasilkan delta_p = 2,4%, sehingga sudah masuk zona wajib penggantian terencana. Latihan: hitung L_ukur yang menandakan batas 3,0% untuk L_nom = 1.000 mm (kunci: 1.030 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknologi pelumas sintetik tingkat laboratorium.</p>
  <h4>Keterkaitan</h4><p>Diintegrasikan ke dalam inspeksi prediktif ringan pada Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Penyetelan Ketegangan dan Perlindungan Lonjakan Torsi</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai penyetelan ketegangan dan perlindungan lonjakan torsi pada Bab 4 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah rantai kendur menabrak casing serta melindungi penggerak saat terjadi benda asing macet.</p>
  <h4>Poin bahasan</h4><p>Fungsi shear pin, torque limiter mekanis, atau pemutus arus motor elektronik untuk melindungi rantai saat terjadi jam; pengaturan lendutan bebas sisi balik rantai [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_trip = torsi pelepasan torque limiter (N·m); SF_t = faktor keamanan terhadap torsi puncak normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel T_trip sekitar 1,25–1,40 kali torsi beban penuh normal namun tetap di bawah kekuatan tarik izin rantai agar rantai tidak putus saat tersangkut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika torsi nominal penggerak adalah 800 N·m, penyetelan T_trip = 1,30 × 800 = 1.040 N·m melindungi sistem tanpa trip palsu saat start. Latihan: hitung T_trip untuk torsi nominal 1.200 N·m pada faktor 1,25 (kunci: 1.500 N·m).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koordinasi proteksi motor listrik detail berada di rumpun Teknik Elektro.</p>
  <h4>Keterkaitan</h4><p>Mendukung pengendalian keselamatan operasi darurat Bab 13.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Konveyor Gantung (Overhead Trolley Chain Conveyor)</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan ruang vertikal pabrik untuk pengecatan, pengeringan oven, dan jalur perakitan kontinu tanpa menghambat lantai kerja.</p>
  <details>
  <summary><h3>A. Konfigurasi Overhead Monorail I-Beam dan Power-and-Free</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai konfigurasi overhead monorail i-beam dan power-and-free pada Bab 5 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jalur rantai kontinu tunggal dengan jalur power-and-free yang memungkinkan akumulasi beban.</p>
  <h4>Poin bahasan</h4><p>Struktur troli beroda pada profil I-beam mengacu CEMA Standard No. 601-2021 [S4]; keuntungan power-and-free untuk berhenti sementara di stasiun cat atau buffer tanpa menghentikan seluruh rantai penggerak.</p>
  <h4>Definisi &amp; notasi</h4><p>W_t = beban per troli (kg); S_t = jarak antar-troli (m); v_o = kecepatan jalur (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung beban total gantung per meter linier w_g = (W_t + W_hanger) / S_t (kg/m) sebagai basis pengecekan kapasitas rel dan daya penggerak [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tiap carrier bermassa total 150 kg (benda + hanger) digantung setiap S_t = 1,5 m, maka beban linier w_g = 150 / 1,5 = 100 kg/m. Latihan: hitung beban linier untuk massa 180 kg dengan jarak 2,0 m (kunci: 90 kg/m).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kapasitas rangka atap bangunan (rumpun Teknik Sipil).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar tata letak vertikal dibanding konveyor lantai Bab 2–4.</p>
  </details>
  <details>
  <summary><h3>B. Radius Tikungan Horizontal dan Kemiringan Vertikal</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai radius tikungan horizontal dan kemiringan vertikal pada Bab 5 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga benda gantung tidak saling bertabrakan saat menanjak, menurun, atau berbelok.</p>
  <h4>Poin bahasan</h4><p>Penentuan jarak aman antar-benda di kurva vertikal naik/turun menggunakan selisih proyeksi horizontal; pemeriksaan sudut maksimum tanjakan agar produk gantung tidak berayun mengenai rangka rel [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>R_v = radius kurva vertikal (m); beta_v = sudut elevasi (°); c_min = celah bersih minimum antar-produk (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi celah bersih di puncak dan lembah jalur dengan memproyeksikan posisi dua carrier berurutan: proyeksi horizontal d_h = S_t × cos(beta_v); pastikan d_h lebih besar dari lebar produk ditambah c_min.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua carrier berjarak S_t = 1,6 m pada tanjakan beta_v = 30° memiliki jarak horizontal d_h = 1,6 × 0,866 = 1,386 m. Untuk lebar produk 1,10 m, celah bersih tersisa 286 mm. Latihan: hitung d_h pada tanjakan 45° (kunci: 1,131 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan simulasi ayunan dinamis multi-derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan pengendalian keselamatan pejalan kaki di bawah jalur pada Bab 13.</p>
  </details>
  <details>
  <summary><h3>C. Ketahanan Jalur di Ruang Oven dan Bilik Pengecatan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai ketahanan jalur di ruang oven dan bilik pengecatan pada Bab 5 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan pemilihan bantalan troli dan pelumas terhadap paparan panas oven pengeringan.</p>
  <h4>Poin bahasan</h4><p>Masalah penguapan pelumas konvensional dan penyumbatan cat kering pada roda troli; pemakaian pelumas suhu tinggi berbasis grafit/sintetik serta penutup debu (shield) pada area semprot [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_oven = suhu ruang oven (°C); t_res = waktu tinggal di oven (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang lintasan efektif di dalam oven L_oven = v_o × 60 × t_res untuk memastikan waktu pengeringan tercapai tanpa menaikkan kecepatan melebihi batas ayunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kecepatan jalur v_o = 0,05 m/s (3,0 m/menit) dan target waktu tinggal t_res = 20 menit, dibutuhkan panjang jalur dalam oven L_oven = 3,0 × 20 = 60 m. Latihan: hitung t_res bila jalur sepanjang 75 m berjalan pada 3,0 m/menit (kunci: 25 menit).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain pembakar oven atau sistem ventilasi VOC.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan Bab 10 tentang adaptasi lingkungan panas.</p>
  </details>
  <details>
  <summary><h3>D. Drive Caterpillar, Take-Up Otomatis, dan Penempatan Penggerak</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai drive caterpillar, take-up otomatis, dan penempatan penggerak pada Bab 5 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih lokasi drive unit agar distribusi tegangan sepanjang lintasan panjang tetap seimbang.</p>
  <h4>Poin bahasan</h4><p>Prinsip caterpillar drive yang mencengkeram rantai melalui anjing penarik; penempatan drive tepat sebelum tanjakan berat atau zona beban puncak; fungsi anti-runaway/backstop pada jalur miring [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>F_pull = gaya tarik rantai di keluaran drive (kN); n_drive = jumlah unit drive.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk jalur yang sangat panjang atau memiliki beberapa tanjakan tinggi, bagi beban tarik dengan memasang multi-drive tersinkronisasi sehingga F_pull per unit tidak melampaui rating rantai [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jalur dengan total gaya tarik 24 kN dan rating kerja aman rantai maksimum 10 kN membutuhkan minimal n_drive = ceil(24 / 10) = 3 unit drive tersebar. Latihan: berapa unit drive bila rating aman rantai 12 kN? (kunci: 2 unit).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang sistem kontrol sinkronisasi kecepatan elektronik antar-drive.</p>
  <h4>Keterkaitan</h4><p>Mengacu pada prinsip distribusi tegangan Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Perlindungan Area Kerja di Bawah Lintasan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai perlindungan area kerja di bawah lintasan pada Bab 5 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah cedera akibat benda jatuh, tetesan pelumas, atau tabrakan muatan rendah.</p>
  <h4>Poin bahasan</h4><p>Pemasangan drip pan untuk menangkap oli/cat dan wire-mesh safety guard di atas koridor pekerja sesuai ketentuan perlindungan konveyor gantung ASME B20.1-2024 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>h_clr = tinggi bebas minimum dari lantai ke titik terendah muatan (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan lintasan di atas jalur jalan kaki selalu diberi tinggi bebas aman dan pelindung bawah berupa jaring baja atau pelat penangkap di seluruh area silang pekerja [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tinggi rangka I-beam 4,2 m, panjang hanger+produk 1,8 m, dan drip pan berjarak 0,2 m di bawah produk, maka tinggi bebas ke lantai tinggal 4,2 - 1,8 - 0,2 = 2,2 m (perlu dicek terhadap lalu lintas forklift). Latihan: hitung tinggi rangka minimum agar h_clr mencapai 2,6 m (kunci: 4,6 m).</p>
  <h4>Batas Cakupan</h4><p>Standar bangunan dan ketinggian jalur forklift detail dibahas di Buku 67.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prinsip keselamatan operasi di Bab 13.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Konveyor Ulir (Screw Conveyor) untuk Material Curah Halus</h2></summary>
<p><strong>Catatan:</strong> Menguasai prinsip perpindahan material curah kering/semi-basah secara tertutup dengan kontrol dosis dan kecepatan.</p>
  <details>
  <summary><h3>A. Geometri Ulir, Pitch, dan Rasio Pengisian (Trough Loading)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai geometri ulir, pitch, dan rasio pengisian (trough loading) pada Bab 6 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas volumetrik konveyor ulir berdasarkan diameter, pitch, putaran, dan faktor pengisian.</p>
  <h4>Poin bahasan</h4><p>Konsep ulir penuh (full pitch), half pitch (untuk dosis atau kemiringan curam), serta ribbon/cut flight (untuk material lengket); klasifikasi tingkat pengisian 15%, 30%, dan 45% berdasarkan sifat abrasivitas material mengacu CEMA 350 [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>D = diameter ulir (m); p = pitch ulir (m); d_s = diameter pipa poros (m); N = putaran (rpm); phi = rasio isi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung luas penampang efektif A_eff = (pi/4) × (D² - d_s²) × phi, lalu kapasitas Q_v = 60 × A_eff × p × N (m³/jam) dengan satuan D, d_s, p dalam meter [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Screw D = 0,30 m, d_s = 0,08 m, p = 0,30 m, phi = 0,30 (30%), dan N = 40 rpm menghasilkan A_eff = 0,7854 × (0,09 - 0,0064) × 0,30 = 0,01970 m² dan Q_v = 60 × 0,01970 × 0,30 × 40 = 14,18 m³/jam. Latihan: hitung Q_v bila N dinaikkan ke 50 rpm (kunci: 17,73 m³/jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tekuk torsi atau defleksi poros panjang detail (Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan sistem penakar tertutup pada Bab 11.</p>
  </details>
  <details>
  <summary><h3>B. Dampak Kemiringan terhadap Penurunan Kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai dampak kemiringan terhadap penurunan kapasitas pada Bab 6 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi estimasi kapasitas saat konveyor ulir dipasang miring atau vertikal.</p>
  <h4>Poin bahasan</h4><p>Fenomena aliran balik material di dalam selubung seiring naiknya sudut elevasi; penggunaan pitch lebih pendek dan kecepatan lebih tinggi untuk menjaga pengangkatan efektif [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>k_inc = faktor koreksi kemiringan (0–1); beta_s = sudut miring screw (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan kapasitas horizontal Q_v dengan k_inc (umumnya turun menjadi sekitar 0,80 pada 10° dan 0,55 pada 20° untuk ulir pitch penuh terbuka); pertimbangkan selubung pipa penuh (tubular screw) bila sudut di atas 20° [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Konveyor ulir berkapasitas horizontal 20 m³/jam dipasang miring 20° (k_inc = 0,55) menghasilkan kapasitas efektif Q_eff = 20 × 0,55 = 11,0 m³/jam. Latihan: hitung kapasitas efektif pada k_inc = 0,80 (kunci: 16,0 m³/jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas screw extruder bertekanan tinggi untuk plastik/pangan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi sudut elevasi Bab 2.B.</p>
  </details>
  <details>
  <summary><h3>C. Hanger Bearing, Seal Poros, dan Pengaruh Abrasivitas</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai hanger bearing, seal poros, dan pengaruh abrasivitas pada Bab 6 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih bantalan gantung dan sistem penyekat poros untuk mencegah kontaminasi dan keausan dini.</p>
  <h4>Poin bahasan</h4><p>Titik kritis macet pada hanger bearing di antara segmen ulir panjang; perbandingan bushing bronze, nylon, dan baja keras untuk material panas atau abrasif; pemilihan gland packing vs mechanical seal untuk debu halus [S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>L_seg = panjang segmen ulir per hanger (m); n_hb = jumlah hanger bearing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Minimalkan jumlah hanger bearing dengan memilih diameter poros cukup kaku sesuai panjang lintasan; periksa torsi geser tambahan pada titik bantalan gantung dalam perhitungan daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jalur ulir sepanjang 12 m yang dibagi dalam segmen standar 3 m memerlukan 4 segmen dan 3 hanger bearing internal. Latihan: berapa hanger bearing untuk panjang 15 m dengan segmen 3 m? (kunci: 4 buah).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan formula grease khusus food-grade tingkat kimia.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan manajemen debu dan higiene Bab 11.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol Dosis (Screw Feeder) dan Penghindaran Rat-Holing</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai kontrol dosis (screw feeder) dan penghindaran rat-holing pada Bab 6 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga aliran umpan yang stabil dari silo atau hopper menuju konveyor penerima.</p>
  <h4>Poin bahasan</h4><p>Penggunaan variable pitch atau tapered screw untuk menarik material secara merata di seluruh panjang mulut hopper sehingga tidak terjadi aliran stagnan (bridging/rat-holing); kombinasi inverter VFD untuk pengaturan laju dosis [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>f_vfd = frekuensi inverter (Hz); Q_dos = laju dosis massa (kg/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan hubungan linier Q_dos proporsional terhadap N (dan f_vfd dalam rentang torsi stabil), hitung frekuensi target f_target = f_ref × (Q_target / Q_ref); hindari operasi sangat rendah di bawah 15–20 Hz tanpa kipas pendingin eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada 40 Hz screw feeder mengeluarkan 600 kg/jam, maka untuk target 450 kg/jam diperlukan f_target = 40 × (450 / 600) = 30 Hz. Latihan: hitung Q_dos pada 50 Hz (kunci: 750 kg/jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang geometri dinding silo atau alat getar pemecah kubah hopper.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai pengumpan terukur bagi belt conveyor Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Tutup Palung dan Pencegahan Akses Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai keselamatan tutup palung dan pencegahan akses tangan pada Bab 6 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan risiko cedera amputasi akibat ulir berputar yang terbuka.</p>
  <h4>Poin bahasan</h4><p>Kewajiban pemasangan tutup berpengunci/berbaut atau grating berpengaman interlock pada titik inspeksi dan corong keluar sesuai ASME B20.1-2024; larangan membersihkan gumpalan saat motor masih aktif [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>s_mesh = bukaan kisi pelindung (mm); d_sumber = jarak kisi dari tepi luar ulir (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan inspeksi LOTO penuh sebelum membuka tutup palung untuk pembersihan atau pengukuran keausan bilah ulir; pastikan sakelar pengaman pintu memutus daya kontaktor penggerak secara langsung [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jalur dengan 3 corong inspeksi dan 2 pintu akses pembersihan memerlukan 5 titik penguncian mekanis/interlock yang terverifikasi pada daftar periksa komisioning. Latihan: hitung total titik pengamanan untuk 4 corong dan 3 pintu (kunci: 7 titik).</p>
  <h4>Batas Cakupan</h4><p>Detail sirkuit safety relay kelas PLd/SIL berada di rumpun K3/Elektro.</p>
  <h4>Keterkaitan</h4><p>Menguatkan kepatuhan keselamatan Bab 13.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kapasitas, Kecepatan, dan Perhitungan Daya (ISO 5048 & CEMA)</h2></summary>
<p><strong>Catatan:</strong> Menghitung kapasitas angkut, gaya keliling efektif, tegangan sabuk, dan daya motor dengan prosedur standar terverifikasi.</p>
  <details>
  <summary><h3>A. Kapasitas Volumetrik dan Massa pada Sabuk Trough</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai kapasitas volumetrik dan massa pada sabuk trough pada Bab 7 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah geometri penampang muatan menjadi kapasitas aliran massa desain yang akurat.</p>
  <h4>Poin bahasan</h4><p>Kaitan luas penampang curah (persegi panjang + segmen lingkaran/trapesium), faktor sudut kemiringan pengisian, sudut surcharge material, dan kecepatan sabuk dalam standar CEMA 7th Edition [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>A_s = luas penampang material (m²); v = kecepatan sabuk (m/s); rho_b = densitas curah (kg/m³).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kapasitas volumetrik Q_v = 3.600 × A_s × v (m³/jam) dan kapasitas massa Q_m = Q_v × rho_b / 1.000 (t/jam); hitung pula beban massa per meter q_G = Q_m / (3,6 × v) (kg/m) [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan A_s = 0,065 m², v = 2,0 m/s, dan rho_b = 1.400 kg/m³ diperoleh Q_v = 468 m³/jam, Q_m = 655,2 t/jam, dan q_G = 655,2 / (3,6 × 2,0) = 91,0 kg/m. Latihan: hitung q_G bila v naik ke 2,5 m/s pada Q_m tetap 655,2 t/jam (kunci: 72,8 kg/m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membuat tabel katalog CEMA lengkap untuk seluruh kombinasi lebar sabuk.</p>
  <h4>Keterkaitan</h4><p>Input q_G dipakai langsung untuk menghitung tahanan utama ISO 5048 pada Bab 7.B.</p>
  </details>
  <details>
  <summary><h3>B. Tahanan Utama (F_H) Menurut ISO 5048:1989</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai tahanan utama (f_h) menurut iso 5048:1989 pada Bab 7 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya gesek utama sepanjang lintasan sabuk akibat beban rol, sabuk, dan material.</p>
  <h4>Poin bahasan</h4><p>Definisi faktor gesek buatan f (tipikal 0,018–0,030 tergantung mutu bantalan dan kondisi lapangan), faktor panjang C, serta massa bagian berputar carrying idler q_RO dan return idler q_RU [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>F_H = tahanan utama (N); L = panjang jalur (m); g = 9,81 m/s²; q_B = massa sabuk per meter (kg/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan ISO 5048: F_H = C × f × L × g × [q_RO + q_RU + (2 × q_B + q_G) × cos(beta)]; untuk kemiringan hingga 18°, cos(beta) sering disederhanakan menjadi 1 [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk C = 1,45, f = 0,022, L = 100 m, q_RO = 14 kg/m, q_RU = 6 kg/m, q_B = 12 kg/m, q_G = 80 kg/m (cos beta ≈ 1): jumlah massa = 14 + 6 + 24 + 80 = 124 kg/m, sehingga F_H = 1,45 × 0,022 × 100 × 9,81 × 124 = 3.881,6 N. Latihan: hitung F_H bila f memburuk ke 0,030 akibat debu (kunci: 5.293,1 N).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis elemen hingga untuk deformasi lokal sabuk.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen terbesar dari gaya keliling F_U pada Bab 7.C.</p>
  </details>
  <details>
  <summary><h3>C. Tahanan Elevasi (F_St), Sekunder (F_N), dan Khusus (F_S)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai tahanan elevasi (f_st), sekunder (f_n), dan khusus (f_s) pada Bab 7 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi neraca gaya keliling dengan komponen angkat gravitasi serta kerugian lokal di chute dan scraper.</p>
  <h4>Poin bahasan</h4><p>Gaya angkat F_St = q_G × H × g (positif saat menanjak, negatif saat menurun/regeneratif); tahanan sekunder F_N dari percepatan material dan gesekan skirtboard; tahanan khusus F_S dari scraper dan pembelok arah [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>F_U = total gaya keliling pada puli penggerak (N); H = beda tinggi vertikal (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan seluruh tahanan: F_U = F_H + F_N + F_S1 + F_S2 + F_St sesuai ISO 5048:1989 [S2]. Pada jalur pendek dengan banyak scraper, pastikan proporsi F_N dan F_S tidak diabaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan contoh Bab 7.B dengan F_H = 3.881,6 N, q_G = 80 kg/m, kenaikan H = 12 m (F_St = 80 × 12 × 9,81 = 9.417,6 N), serta F_N + F_S = 1.200 N, diperoleh F_U = 14.499,2 N (≈ 14,50 kN). Latihan: hitung F_U bila jalur datar H = 0 m (kunci: 5.081,6 N).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model dinamika gelombang tegangan transien saat start/stop panjang.</p>
  <h4>Keterkaitan</h4><p>Menentukan langsung ukuran daya motor pada Bab 7.D.</p>
  </details>
  <details>
  <summary><h3>D. Daya Puli (P_A) dan Pemilihan Daya Motor Penggerak (P_M)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai daya puli (p_a) dan pemilihan daya motor penggerak (p_m) pada Bab 7 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi gaya keliling menjadi kebutuhan daya poros dan daya motor standar IEC/NEMA.</p>
  <h4>Poin bahasan</h4><p>Perbedaan daya pada permukaan puli P_A dengan daya input motor listrik P_M akibat efisiensi gearbox, kopling, dan penggerak; penyediaan margin beban start dingin dan lonjakan kapasitas [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>P_A = daya pada puli penggerak (kW); P_M = daya motor terpasang (kW); eta = efisiensi total transmisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung P_A = (F_U × v) / 1.000 dan P_M = P_A / eta; pilih rating motor standar terdekat di atas P_M (mis. seri 15, 18,5, 22, 30, 37, 45 kW) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan F_U = 14.499,2 N, v = 2,0 m/s, dan eta = 0,88: P_A = 29,00 kW dan P_M = 29,00 / 0,88 = 32,95 kW, sehingga dipilih motor standar 37 kW. Latihan: hitung P_M bila eta naik menjadi 0,92 (kunci: 31,52 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang gulungan motor atau rangkaian soft-starter listrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur audit konsumsi energi pada Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Kecepatan Sabuk terhadap Lebar dan Keausan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai pengaruh kecepatan sabuk terhadap lebar dan keausan pada Bab 7 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan kecepatan sabuk agar kapasitas tercapai tanpa mempercepat keausan chute dan debu.</p>
  <h4>Poin bahasan</h4><p>Trade-off antara sabuk sempit-cepat (biaya investasi rendah, keausan dan debu tinggi) vs sabuk lebar-lambat (investasi tinggi, umur komponen panjang dan tumpahan rendah) untuk material abrasif atau rapuh [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>v_opt = kecepatan operasi optimum (m/s); B = lebar sabuk (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga kecepatan tipikal material berdebu halus atau rapuh pada kisaran 1,0–2,0 m/s; untuk material curah biasa ukuran sedang gunakan 2,0–3,5 m/s dengan penyesuaian lebar sabuk [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk target Q_v = 360 m³/jam, jika v = 2,0 m/s diperlukan luas penampang A_s = 0,050 m². Bila v diturunkan ke 1,5 m/s untuk menekan debu, A_s harus naik ke 0,0667 m². Latihan: hitung A_s yang diperlukan bila v = 2,5 m/s (kunci: 0,040 m²).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis aerodinamika dispersi debu halus CFD.</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan pemilihan lingkungan berdebu di Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pemilihan Sistem Konveyor: Matriks Keputusan Rekayasa</h2></summary>
<p><strong>Catatan:</strong> Mengubah kebutuhan operasi menjadi keputusan seleksi jenis konveyor yang objektif dan dapat dipertanggungjawabkan.</p>
  <details>
  <summary><h3>A. Pembobotan Kriteria Teknis, Ekonomi, dan Risiko</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai pembobotan kriteria teknis, ekonomi, dan risiko pada Bab 8 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks keputusan berbobot (weighted scoring) untuk membandingkan kandidat konveyor.</p>
  <h4>Poin bahasan</h4><p>Penetapan kriteria utama: kesesuaian sifat material, kapasitas dan fleksibilitas rute, efisiensi energi, kemudahan perawatan, keselamatan, serta total biaya kepemilikan (TCO) 10 tahun [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>S_tot = skor total berbobot; w_i = bobot kriteria (jumlah = 100%); s_i = skor kandidat (1–5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung S_tot = sum(w_i × s_i) untuk setiap alternatif; kandidat harus terlebih dahulu lulus kriteria wajib (must-have) seperti batas suhu, ketahanan korosi, atau penahanan debu sebelum dinilai bobotnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kandidat A memperoleh skor 4 (bobot 30%), 5 (25%), 3 (25%), 4 (20%), maka S_tot = 1,20 + 1,25 + 0,75 + 0,80 = 4,00. Latihan: hitung S_tot kandidat B dengan skor 3, 4, 5, 4 pada bobot sama (kunci: 3,95).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis akuntansi pajak atau depresiasi korporat.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh opsi teknis dari Bab 2–6 sebelum masuk studi lingkungan Bab 9–11.</p>
  </details>
  <details>
  <summary><h3>B. Seleksi Berdasarkan Ukuran Bongkahan dan Abrasivitas</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai seleksi berdasarkan ukuran bongkahan dan abrasivitas pada Bab 8 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kerusakan dini sabuk, rol, atau casing akibat ukuran partikel maksimum yang tidak sesuai.</p>
  <h4>Poin bahasan</h4><p>Aturan rasio lebar sabuk minimum terhadap ukuran bongkahan maksimum (terseragam vs tak terseragam); pemilihan antara belt karet tebal, apron baja, atau screw conveyor (dibatasi ukuran butir kecil) [S1][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>d_max = ukuran bongkahan maksimum (mm); B_min = lebar sabuk minimum (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan acuan praktis B_min ≥ 3 × d_max + 200 mm untuk campuran butiran beraneka ukuran atau lebih lebar bila persentase bongkahan besar tinggi; hindari screw untuk bongkahan melebihi 15–20% celah ulir–poros [S1][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Material campuran memiliki d_max = 150 mm sehingga dibutuhkan B_min ≥ 3 × 150 + 200 = 650 mm (pilih standar 800 mm). Latihan: hitung B_min untuk d_max = 200 mm (kunci: 800 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan mesin peremuk (crusher) hulu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan keausan pada Bab 2 dan Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Seleksi untuk Aliran Diskrit vs Akumulasi Padat</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai seleksi untuk aliran diskrit vs akumulasi padat pada Bab 8 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan memilih belt datar, CDLR, MDR, atau overhead berdasarkan kebutuhan buffering.</p>
  <h4>Poin bahasan</h4><p>Dampak kontak gesek selama akumulasi pada sabuk dan CDLR terhadap kerusakan karton atau keausan motor dibanding MDR zero-pressure accumulation dan power-and-free overhead [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_acc = durasi akumulasi maksimum (menit); p_kontak = risiko tekanan balik (rendah/sedang/tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika produk rentan penyok atau harus dipisah otomatis satu per satu menuju mesin pengemas, prioritaskan MDR berbasis zona; bila beban berupa palet baja panas berat, gunakan CDLR atau rantai palet [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Lini 1.000 karton/jam membutuhkan buffer 3 menit (50 karton) dengan panjang zona 0,8 m → diperlukan lintasan akumulasi 50 × 0,8 = 40 m. Latihan: hitung panjang lintasan untuk 40 karton dengan zona 0,75 m (kunci: 30 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma WMS untuk alokasi zona gudang.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan Bab 3 dengan kebutuhan tata letak Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Total Cost of Ownership (TCO) Sistem Konveyor</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai perbandingan total cost of ownership (tco) sistem konveyor pada Bab 8 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai biaya investasi awal bersama biaya energi, suku cadang, dan downtime sepanjang umur pakai.</p>
  <h4>Poin bahasan</h4><p>Komponen CAPEX (peralatan, sipil, instalasi, komisioning) dan OPEX (listrik, sabuk/rantai/bantalan pengganti, tenaga kerja pemeliharaan, biaya henti produksi) [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>TCO = CAPEX + sum(OPEX_t) sepanjang N tahun (tanpa atau dengan faktor diskonto).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai tahunan setara atau TCO sederhana untuk umur layanan 10 tahun guna menghindari pilihan berbiaya awal murah yang justru boros listrik dan sering rusak.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem X (CAPEX 500 jt, OPEX 90 jt/thn) memiliki TCO 10 thn = 1.400 jt; sistem Y (CAPEX 680 jt, OPEX 65 jt/thn) memiliki TCO 10 thn = 1.330 jt — sistem Y lebih hemat 70 jt. Latihan: pada tahun ke berapa TCO keduanya impas? (kunci: tahun ke-7,2).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian kelayakan finansial NPV/IRR korporat.</p>
  <h4>Keterkaitan</h4><p>Menjadi argumen kunci proposal perancangan pada Bab 18.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Seleksi yang Sering Terjadi di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai kesalahan seleksi yang sering terjadi di lapangan pada Bab 8 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali jebakan umum yang memicu kegagalan kapasitas, tumpahan, atau biaya perawatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Studi kasus salah pilih: menggunakan screw conveyor untuk material berserat yang melilit poros, belt polos di atas sudut 22°, MDR untuk palet kayu penuh paku, atau mengabaikan suhu puncak saat lonjakan proses [S1][S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>F_risiko = skor risiko kegagalan seleksi (kemungkinan × dampak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan daftar periksa verifikasi 5 poin sebelum pengadaan: (1) sifat terburuk material, (2) kondisi lingkungan ekstrem, (3) lonjakan beban, (4) ruang akses perawatan, (5) standar keselamatan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 4 kesalahan seleksi yang menelan biaya modifikasi rata-rata 40 jt/kasus, pencegahan lewat daftar periksa menghindari kerugian 160 jt. Latihan: sebutkan satu risiko utama bila memakai belt polos untuk batu basah di kemiringan 20° (kunci: selip/tumpahan balik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sengketa klaim garansi hukum antar-pihak.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi bab khusus lingkungan ekstrem (Bab 9–11).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Lingkungan Berdebu dan Pengendalian Emisi Partikulat</h2></summary>
<p><strong>Catatan:</strong> Merancang dan mengoperasikan sistem konveyor pada material berdebu secara bersih, sehat, dan aman dari risiko ledakan.</p>
  <details>
  <summary><h3>A. Mekanisme Timbulnya Debu di Titik Transfer</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai mekanisme timbulnya debu di titik transfer pada Bab 9 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana udara terinduksi (induced air) membawa partikel halus keluar dari chute.</p>
  <h4>Poin bahasan</h4><p>Pembentukan aliran udara akibat jatuhan bebas material curah; pengaruh tinggi jatuh, perbedaan kecepatan antara material keluar dan sabuk penerima, serta ukuran bukaan skirtboard [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>H_drop = tinggi jatuh bebas (m); v_imp = kecepatan jatuh material (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kecepatan jatuh bebas aproksimasi v_imp = sqrt(2 × g × H_drop); kurangi tinggi jatuh dan pasang deflector/chute lengkung agar komponen kecepatan searah sabuk meningkat dan debu berkurang.</p>
  <h4>Contoh &amp; latihan</h4><p>Penurunan tinggi jatuh dari H_drop = 3,2 m menjadi 0,8 m menurunkan v_imp dari 7,92 m/s menjadi 3,96 m/s (berkurang 50%). Latihan: hitung v_imp untuk H_drop = 1,8 m (kunci: 5,94 m/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan aliran multifasa CFD di dalam transfer chute.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan tata kelola bahaya debu ASME B20.1-2024 pada Bab 13.</p>
  </details>
  <details>
  <summary><h3>B. Penyekatan Skirtboard, Tirai Debu, dan Selubung Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai penyekatan skirtboard, tirai debu, dan selubung tertutup pada Bab 9 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menahan udara bertekanan positif lokal di dalam ruang transfer agar debu tidak keluar ke lantai pabrik.</p>
  <h4>Poin bahasan</h4><p>Penggunaan double-lip rubber sealing di sepanjang skirtboard, ruang pengendapan (settling zone) yang lebih lebar dan tinggi untuk memperlambat udara, serta tirai karet berlapis di ujung keluar [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>v_air = kecepatan udara keluar mulut skirtboard (m/s); A_out = luas bukaan mulut (m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbesar penampang settling zone sehingga kecepatan udara keluar turun di bawah 1,0–1,5 m/s agar partikel kasar mengendap kembali ke atas sabuk sebelum keluar ke lingkungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika laju udara terinduksi 1,2 m³/s dan bukaan keluar diperluas dari 0,4 m² menjadi 1,0 m², kecepatan udara turun dari 3,0 m/s menjadi 1,2 m/s. Latihan: hitung luas bukaan yang dibutuhkan agar v_air = 1,0 m/s (kunci: 1,2 m²).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain detail filter baghouse industri (rumpun K3/Lingkungan).</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan evaluasi dust collector pada Bab 9.C.</p>
  </details>
  <details>
  <summary><h3>C. Antarmuka Konveyor dengan Dust Collector dan Aspirasi</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai antarmuka konveyor dengan dust collector dan aspirasi pada Bab 9 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan titik hisap debu secara tepat tanpa ikut menyedot material produksi.</p>
  <h4>Poin bahasan</h4><p>Prinsip tekanan negatif ringan di dalam penutup transfer; penempatan manifold hisap di belakang tirai pengendapan jauh dari jatuhan langsung; penyesuaian kecepatan aliran dalam ducting [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_asp = laju aliran udara aspirasi (m³/s atau m³/jam); v_duct = kecepatan angkut debu dalam pipa (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung luas penampang ducting A_d = Q_asp / v_duct dengan v_duct umumnya dijaga 18–22 m/s untuk mencegah pengendapan debu di dalam saluran hisap.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk laju aspirasi Q_asp = 1,5 m³/s dan v_duct = 20 m/s diperoleh A_d = 0,075 m² (diameter ekuivalen ≈ 309 mm). Latihan: hitung diameter pipa bulat ekuivalen bila Q_asp = 0,8 m³/s dan v_duct = 20 m/s (kunci: ≈ 226 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kurva tekanan statis blower atau pemilihan media kain filter.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan kebutuhan pemeliharaan segel di Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Perlindungan Komponen Bergerak dari Abrasi Debu</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai perlindungan komponen bergerak dari abrasi debu pada Bab 9 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperpanjang umur bantalan idler, rantai, dan motor di area berdebu tinggi.</p>
  <h4>Poin bahasan</h4><p>Penggunaan labyrinth seal multi-tahap pada roller/idler, pelindung motor IP65/IP66, pemilihan sabuk dengan cover tahan abrasi tinggi, serta penempatan panel listrik bertekanan positif di luar zona debu [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>IP_rating = tingkat proteksi selungkup (debu/air); L_seal = jumlah celah labirin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sedikitnya proteksi IP65 untuk motor dan kotak terminal di area berdebu pekat; inspeksi rutin segel untuk mendeteksi kebocoran debu sebelum merusak gemuk bantalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti motor IP54 yang gagal tiap 14 bulan (biaya 12 jt) menjadi motor IP65 (selisih harga 3 jt) dengan umur 42 bulan menghemat biaya penggantian berulang dalam 3,5 tahun sebesar 33 jt. Latihan: berapa kali IP54 harus diganti dalam 56 bulan? (kunci: 4 kali).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi ledakan ATEX/IECEx Zona 20–22 secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan kepatuhan klausul 5.17 Dust Hazards Bab 13.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Ledakan Debu Organik dan Logam (Ringkasan K3)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai pencegahan ledakan debu organik dan logam (ringkasan k3) pada Bab 9 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui prinsip dasar penghindaran sumber penyalaan dan penumpukan debu mudah terbakar.</p>
  <h4>Poin bahasan</h4><p>Pentingnya grounding dan bonding statis pada sabuk karet anti-statik, pemantauan suhu bantalan untuk mencegah titik panas, serta rumah tangga industri (housekeeping) agar lapisan debu tidak menjadi bahan bakar sekunder sesuai klausul 5.17 ASME B20.1-2024 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>R_ground = resistansi pentanahan maksimum (Ohm); T_alarm = suhu peringatan dini bantalan (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan sabuk konveyor pada debu mudah terbakar memiliki resistansi permukaan rendah dan terhubung ke bumi; terapkan inspeksi termografi periodik pada puli dan gearbox.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan harian penumpukan debu menjaga ketebalan lapisan di bawah 0,8 mm sesuai panduan housekeeping umum agar tidak memicu ledakan sekunder. Latihan: sebutkan 2 sumber penyalaan mekanis tersering pada konveyor sabuk (kunci: gesekan sabuk selip & bantalan macet panas).</p>
  <h4>Batas Cakupan</h4><p>Detail klasifikasi zona berbahaya dan sistem peredaman ledakan berada di rumpun K3.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke Bab 13.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Lingkungan Panas, Korosif, dan Kondisi Luar Ruang</h2></summary>
<p><strong>Catatan:</strong> Menyesuaikan material konstruksi, pelumasan, dan proteksi cuaca untuk operasi konveyor di luar spesifikasi ruangan standar.</p>
  <details>
  <summary><h3>A. Pengaruh Suhu Tinggi terhadap Sabuk, Rantai, dan Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai pengaruh suhu tinggi terhadap sabuk, rantai, dan bantalan pada Bab 10 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pengerasan, retak dini, dan kegagalan gemuk akibat panas radiasi maupun kontak material.</p>
  <h4>Poin bahasan</h4><p>Pemilihan sabuk karet tahan panas (kelas EPDM/EP tahan 120–200 °C) dibanding sabuk SBR standar (maks ~70–80 °C); penggunaan pelat baja apron untuk suhu di atas 200 °C; penyesuaian kelas celah dalam bantalan (C3/C4) terhadap ekspansi termal [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>T_kontak = suhu permukaan material (°C); T_amb = suhu udara ambien (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa batas suhu sabuk menggunakan suhu puncak sesaat (peak surge) bukan hanya rata-rata; sediakan pendinginan udara atau pelindung panas pada kotak motor dan gearbox.</p>
  <h4>Contoh &amp; latihan</h4><p>Material klinker bersuhu rata-rata 110 °C dengan lonjakan sesaat 155 °C tidak aman memakai sabuk standar 120 °C dan memerlukan spesifikasi kelas 180 °C atau apron baja. Latihan: hitung selisih suhu lonjakan terhadap batas sabuk 120 °C (kunci: +35 °C berlebih).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung perpindahan panas transien tiga dimensi di dalam lapisan karet.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan apron/slat conveyor pada Bab 4.C.</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi Termal Jalur Panjang dan Penyesuaian Take-Up</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai ekspansi termal jalur panjang dan penyesuaian take-up pada Bab 10 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penambahan jarak langkah take-up agar rangka dan sabuk tidak menegang berlebih saat siang/malam.</p>
  <h4>Poin bahasan</h4><p>Perbedaan koefisien muai rangka baja dengan sabuk/rantai; desain sambungan ekspansi pada rangka panjang dan kompensasi beban pemberat take-up gravitasi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>delta_L = pertambahan panjang (mm); alpha = koefisien muai (1/°C); L = panjang jalur (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung delta_L = alpha × L × 1.000 × delta_T untuk rangka baja (alpha = 11,5 × 10⁻⁶ /°C); tambahkan cadangan langkah take-up untuk ekspansi termal dan pemuluran awal sabuk baru [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jalur rangka baja L = 120 m dengan variasi suhu delta_T = 40 °C memuai sebesar 11,5 × 10⁻⁶ × 120.000 × 40 = 55,2 mm. Latihan: hitung delta_L untuk jalur 80 m pada delta_T = 30 °C (kunci: 27,6 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis tegangan termal las struktur rangka.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perancangan take-up Bab 2.C.</p>
  </details>
  <details>
  <summary><h3>C. Ketahanan Korosi dan Paparan Bahan Kimia</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai ketahanan korosi dan paparan bahan kimia pada Bab 10 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih lapisan pelindung dan paduan logam untuk lingkungan pesisir, pupuk, atau uap asam.</p>
  <h4>Poin bahasan</h4><p>Perbandingan pengecatan epoksi/poliuretan, galvanis celup panas (hot-dip galvanizing), dan baja tahan karat AISI 304/316; kompatibilitas elastomer sabuk (nitril/PVC/PU) terhadap minyak, pelarut, atau asam lemah [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_coat = ketebalan lapisan cat kering DFT (µm); C_env = kategori korosivitas lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit kontak kimia sebelum memilih sabuk dan baut; pisahkan logam tidak sejenis untuk menghindari korosi galvanik di sambungan lembap.</p>
  <h4>Contoh &amp; latihan</h4><p>Di area bergaram lembap, peningkatan sistem cat dari 120 µm menjadi 240 µm (epoksi + poliuretan) memperpanjang interval pengecatan ulang dari 2 tahun menjadi 5 tahun. Latihan: berapa kali pengecatan ulang dihemat dalam 10 tahun? (kunci: 3 siklus).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia elektrokorosi atau proteksi katodik tanah (Material & Metalurgi).</p>
  <h4>Keterkaitan</h4><p>Mendukung pemilihan material rol tahan korosi di Bab 3.E.</p>
  </details>
  <details>
  <summary><h3>D. Konveyor Luar Ruang: Angin, Hujan, dan Keamanan Penutup</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai konveyor luar ruang: angin, hujan, dan keamanan penutup pada Bab 10 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah sabuk terangkat angin, air masuk ke curahan, dan tergelincirnya sabuk basah.</p>
  <h4>Poin bahasan</h4><p>Penggunaan tudung pelindung hujan (weather cover) berengsel untuk inspeksi cepat; pencegahan akumulasi air pada return side yang memicu selip puli penggerak; pemasangan tali pengikat/penahan angin (wind guard) untuk jalur tinggi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>v_wind = kecepatan angin desain (m/s); f_drain = kemiringan buang air pada penutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi agar penutup cuaca tidak menghalangi akses pelumasan dan pergantian idler; gunakan lagging puli beralur intan (diamond groove) untuk membuang lapisan air pada puli penggerak luar ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan alur pembuang air pada lagging karet menjaga koefisien gesek basah mendekati 0,30 dibanding puli baja polos basah yang dapat turun ke 0,15 (menggandakan batas rasio daya tanpa slip). Latihan: hitung perbandingan exp(0,30×pi) vs exp(0,15×pi) (kunci: 2,57 vs 1,60).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung beban angin struktural sesuai kode sipil.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pencegahan slip Bab 2.C.</p>
  </details>
  <details>
  <summary><h3>E. Operasi Suhu Rendah (Cold Storage) dan Kondensasi</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai operasi suhu rendah (cold storage) dan kondensasi pada Bab 10 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga kelenturan sabuk, kinerja motor, dan pelumasan di ruang beku.</p>
  <h4>Poin bahasan</h4><p>Risiko pengerasan sabuk PVC biasa di bawah 0 °C dan kondensasi air pada transisi suhu (airlock); pemakaian sabuk PU tahan beku, gemuk sintetis titik tuang rendah, serta pemanas anti-kondensasi (space heater) pada motor [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_cs = suhu ruang pendingin (°C); T_dew = titik embun ruang transisi (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari berhenti lama di zona berembun tanpa prosedur pengeringan atau penutup; periksa peningkatan viskositas oli gearbox karena torsi start dingin dapat melonjak 30–50%.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor yang membutuhkan torsi nominal 120 N·m pada suhu normal perlu mampu menangani lonjakan start dingin hingga 1,40 × 120 = 168 N·m di ruang -20 °C. Latihan: hitung torsi start dingin pada lonjakan 1,35 × untuk nominal 200 N·m (kunci: 270 N·m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain isolasi termal panel ruang pendingin.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju standar kebersihan ruang pangan pada Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Lingkungan Higienis: Industri Pangan, Minuman, dan Farmasi</h2></summary>
<p><strong>Catatan:</strong> Menerapkan prinsip desain higienis pada konveyor agar mudah dicuci bersih dan bebas risiko kontaminasi produk.</p>
  <details>
  <summary><h3>A. Prinsip Desain Terbuka dan Eliminasi Zona Mati</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai prinsip desain terbuka dan eliminasi zona mati pada Bab 11 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari celah, sudut tajam, dan kantong tempat sisa pangan dapat membusuk.</p>
  <h4>Poin bahasan</h4><p>Penggunaan rangka terbuka berbentuk tabung bulat/bujur sangkar miring agar air bilasan mengalir turun; las kontinu halus dibanding las titik; penghindaran ulir baut terbuka di zona percikan produk (splash zone) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>R_a = kekasaran permukaan rata-rata (µm); theta_drain = sudut kemiringan pengaliran air (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan permukaan kontak produk baja tahan karat AISI 316L/304 dengan kekasaran umumnya R_a ≤ 0,8 µm serta radius sudut dalam minimal agar sikat atau semprotan air dapat menjangkau seluruh area.</p>
  <h4>Contoh &amp; latihan</h4><p>Pergantian profil U terbuka berlubang menjadi rangka pipa miring mengurangi waktu pencucian akhir shift dari 45 menit menjadi 25 menit (hemat 20 menit/shift). Latihan: berapa jam dihemat per tahun untuk 2 shift × 300 hari? (kunci: 200 jam/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sertifikasi HACCP atau validasi mikrobiologi pabrik pangan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan baja tahan karat pada Bab 3.E.</p>
  </details>
  <details>
  <summary><h3>B. Sabuk Modular Plastik, PU Food-Grade, dan Sambungan Cepat</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai sabuk modular plastik, pu food-grade, dan sambungan cepat pada Bab 11 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sabuk tanpa celah tepi berserat yang mempermudah pembersihan harian.</p>
  <h4>Poin bahasan</h4><p>Keunggulan sabuk poliuretan homogen (positive drive) yang tahan bahan kimia sanitasi dibanding sabuk tekstil berlapis yang dapat menyerap kelembapan; desain release cepat (quick-release belt lifter) untuk mencuci pelat bawah tanpa bongkar alat [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_wash = suhu air cuci (°C); pH_chem = rentang pH larutan sanitasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan sabuk terverifikasi kontak pangan (sertifikasi food-grade pabrikan) dan tahan terhadap agen alkali/klorin pada konsentrasi standar pencucian tanpa retak atau perubahan warna.</p>
  <h4>Contoh &amp; latihan</h4><p>Sabuk berdesain quick-release mengurangi waktu pelepasan pembersihan dari 15 menit menjadi 2 menit per unit; untuk 8 konveyor harian, penghematan mencapai 104 menit/hari. Latihan: hitung penghematan per minggu kerja 6 hari (kunci: 10,4 jam/minggu).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formulasi kimia deterjen atau disinfektan industri.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan prosedur perawatan higienis Bab 14.</p>
  </details>
  <details>
  <summary><h3>C. Ketahanan Washdown Bertekanan Tinggi (IP69K)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai ketahanan washdown bertekanan tinggi (ip69k) pada Bab 11 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi motor, gearbox, dan sensor dari masuknya air panas bertekanan saat sanitasi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan proteksi IP65 vs IP69K (tahan semprotan air panas 80 °C tekanan tinggi); penempatan motor berlapis epoksi atau stainless steel di atas zona percikan langsung serta pemakaian kabel berjaket tahan kimia [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>P_jet = tekanan semprotan cuci (bar); T_jet = suhu air semprot (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan seal bibir ganda dan ventilasi pernapasan tertutup pada gearbox food-grade; hindari mengarahkan nosel semprot langsung ke celah poros atau gland kabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit IP69K mencegah 3 kegagalan motor akibat kemasukan air per tahun yang rata-rata menyebabkan kerugian downtime 4 jam/kejadian (total 12 jam produksi terselamatkan). Latihan: jika biaya downtime 5 jt/jam, berapa nilai kerugian yang dihindari per tahun? (kunci: 60 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang sistem instalasi pipa air panas ruang produksi.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pemilihan proteksi debu/air Bab 9.D.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan Kontaminasi Pelumas (H1 Food-Grade)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai pencegahan kontaminasi pelumas (h1 food-grade) pada Bab 11 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengendalikan risiko kebocoran oli dan gemuk yang dapat mengenai produk pangan.</p>
  <h4>Poin bahasan</h4><p>Penerapan pelumas terdaftar kategori H1 untuk kontak insidental pangan; pemakaian bantalan tertutup bebas pelumasan ulang (lubed-for-life) di area kontak langsung serta pemasangan drip tray terintegrasi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>V_lub = volume pelumas maksimum di gearbox (L); n_seal = jumlah titik rawan bocor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat peta seluruh titik pelumasan konveyor dan pisahkan alat penyimpanan/aplikasi pelumas H1 dari pelumas industri umum untuk mencegah kontaminasi silang.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengidentifikasi 12 titik bantalan di atas jalur terbuka dan menggantinya dengan bantalan polymer food-grade tanpa gemuk menghilangkan 100% risiko tetesan oli di titik tersebut. Latihan: hitung rasio pengurangan titik risiko jika sebelumnya ada 15 titik (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar analisis residu kimia pangan di laboratorium.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan protokol pelumasan Bab 4.D.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Sanitasi dan Inspeksi Visual Pasca-Cuci</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai daftar periksa sanitasi dan inspeksi visual pasca-cuci pada Bab 11 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan konveyor siap produksi tanpa sisa residu produk atau air menggenang.</p>
  <h4>Poin bahasan</h4><p>Langkah verifikasi pasca-sanitasi: uji visual permukaan bebas lemak/remah, pengeringan air sisa di sisi bawah sabuk, verifikasi kembalinya seluruh pelindung mekanis (guard) secara tepat, serta uji jalan kosong singkat [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_dry = waktu pengeringan/tirisan (menit); N_chk = jumlah item inspeksi pra-start.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menyalakan konveyor produksi sebelum seluruh titik inspeksi fisik dan penutup pengaman terverifikasi terkunci penuh oleh pengawas shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftar periksa 16 poin yang diselesaikan dalam 8 menit per lini menjaga konsistensi mutu sekaligus kepatuhan keselamatan sebelum lini dijalankan. Latihan: jika 1 lini butuh 8 menit, berapa total waktu untuk 4 lini secara berurutan? (kunci: 32 menit).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji swab ATP mikrobiologi secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian dari daftar periksa komisioning pada Bab 16.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Titik Transfer, Chute, dan Pencegahan Kemacetan (Bottleneck)</h2></summary>
<p><strong>Catatan:</strong> Mengoptimalkan desain antarmuka antar-konveyor agar aliran material bebas macet, minim kerusakan, dan tenang.</p>
  <details>
  <summary><h3>A. Geometri Chute untuk Material Curah</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai geometri chute untuk material curah pada Bab 12 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan aliran material jatuh mulus di antara dua belt conveyor tanpa menyumbat atau menempel.</p>
  <h4>Poin bahasan</h4><p>Penentuan sudut kemiringan minimum dinding chute di atas sudut gesek material dengan pelapis gesek rendah (UHMW-PE, baja tahan karat poles, atau keramik alumina tahan aus); bentuk corong transisi tanpa penyempitan mendadak [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>theta_ch = sudut dinding chute (°); phi_w = sudut gesek dinding material (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan theta_ch ≥ phi_w + 10° hingga 15° sebagai margin kelancaran aliran saat kadar air material meningkat; hindari perubahan arah tajam tanpa rock-box atau liner tahan benturan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Material basah memiliki sudut gesek dinding phi_w = 42° terhadap baja biasa sehingga sudut chute minimum adalah 52°–57°. Bila dilapisi UHMW-PE (phi_w turun ke 28°), sudut aman turun ke 38°–43°. Latihan: berapa penghematan sudut minimum? (kunci: 14°).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi Discrete Element Method (DEM) partikel.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan pengendalian debu Bab 9.A.</p>
  </details>
  <details>
  <summary><h3>B. Penyelarasan Kecepatan di Titik Transfer</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai penyelarasan kecepatan di titik transfer pada Bab 12 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi selip awal, keausan sabuk penerima, dan kerusakan produk saat berpindah jalur.</p>
  <h4>Poin bahasan</h4><p>Pengaturan rasio kecepatan sabuk/rol penerima terhadap pengumpan agar terjadi penarikan jarak (gapping) untuk karton atau pencocokan momentum searah gerak untuk material curah [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>r_spd = v_penerima / v_pengumpan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk beban satuan diskrit yang menuju titik sortir atau pengemas, atur r_spd = 1,10–1,30 guna membentuk celah konsisten antar-unit dan mencegah tabrakan beruntun.</p>
  <h4>Contoh &amp; latihan</h4><p>Karton panjang 0,5 m keluar dari jalur v_1 = 0,5 m/s tanpa celah dan diterima jalur v_2 = 0,65 m/s (r_spd = 1,30) sehingga terbentuk jarak celah 0,5 × (1,30 - 1) = 0,15 m di antara tiap karton. Latihan: hitung celah jika v_2 = 0,60 m/s (kunci: 0,10 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman kontrol servo sinkronisasi cepat.</p>
  <h4>Keterkaitan</h4><p>Mendukung kelancaran zona akumulasi MDR Bab 3.C.</p>
  </details>
  <details>
  <summary><h3>C. Dead Plate, Nose-Over Bar, dan Pengalihan Sudut 90°</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai dead plate, nose-over bar, dan pengalihan sudut 90° pada Bab 12 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah karton kecil terjungkal di celah antara dua puli ujung.</p>
  <h4>Poin bahasan</h4><p>Penggunaan nose-over roller kecil atau dead plate baja halus untuk menutup celah transfer; mekanisme transfer sudut 90° dengan pop-up roller/chain diverter atau pusher pneumatik lembut [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>g_gap = lebar celah antar-rol/puli (mm); L_min = panjang minimum unit (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga lebar celah bebas tidak lebih dari 1/4 hingga 1/3 panjang unit terpendek atau pasang pelat transfer tipis yang sejajar rata dengan bidang atas sabuk/rol.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk paket kecil L_min = 160 mm, celah transfer maksimum tanpa nose-over bar adalah 160 / 4 = 40 mm. Latihan: hitung celah maksimum untuk dus 240 mm dengan rasio 1/4 (kunci: 60 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang dimensi silinder aktuator pneumatik diverter.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan tata letak tikungan rol Bab 3.D.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Penyumbatan (Chute Plugged Switch) dan Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai deteksi penyumbatan (chute plugged switch) dan proteksi pada Bab 12 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghentikan pengumpan hulu secara otomatis sebelum material meluap merusak sabuk.</p>
  <h4>Poin bahasan</h4><p>Pemasangan sensor tilt switch, kapasitif, atau gelombang mikro di dinding chute untuk mendeteksi naiknya tumpukan; urutan interlock henti berjenjang (hulu berhenti lebih dulu saat hilir trip) [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>t_delay = waktu tunda verifikasi sensor (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan logika cascade shutdown: bila konveyor C berhenti, konveyor B dan A di hulunya wajib berhenti otomatis agar tidak menimbun material di chute B–C.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika konveyor A berkapasitas 200 t/jam (55,6 kg/s) terlambat berhenti 10 detik setelah C macet, terjadi penumpukan 556 kg material berlebih di chute. Latihan: hitung massa tumpahan pada keterlambatan 6 detik (kunci: 333,3 kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram tangga PLC interlock terperinci.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan operasi dan mencegah bahaya pembersihan manual Bab 13.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Bottleneck Lini dengan Teori Antrean Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai analisis bottleneck lini dengan teori antrean sederhana pada Bab 12 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan segmen konveyor atau titik transfer yang membatasi throughput keseluruhan pabrik.</p>
  <h4>Poin bahasan</h4><p>Pengukuran waktu siklus efektif tiap segmen dan pemetaan laju utilisasi; perbedaan antara bottleneck sebenarnya dengan lokasi penumpukan visual semata [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>U_seg = utilisasi segmen = laju kedatangan / kapasitas segmen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi segmen dengan U_seg tertinggi (mendekati 0,90–1,00); fokuskan perbaikan kecepatan, paralelisasi, atau pengurangan celah hanya pada segmen tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga segmen berurutan memiliki kapasitas 900, 720, dan 850 unit/jam untuk permintaan 680 unit/jam. Utilisasi segmen tengah = 680 / 720 = 94,4% (bottleneck utama). Latihan: berapa utilisasi segmen tengah bila kapasitasnya ditingkatkan ke 850 unit/jam? (kunci: 80,0%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menjalankan simulasi kejadian diskrit kompleks multi-cabang.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama optimasi tata letak Bab 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Keselamatan Operasi Konveyor (Ringkasan ASME B20.1-2024)</h2></summary>
<p><strong>Catatan:</strong> Menerapkan lapisan perlindungan dasar bagi pekerja di sekitar konveyor sesuai standar keselamatan internasional terbaru.</p>
  <details>
  <summary><h3>A. Pemetaan Zona Bahaya: Nip Point, Geser, dan Titik Jatuh</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai pemetaan zona bahaya: nip point, geser, dan titik jatuh pada Bab 13 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali area paling berisiko memicu cedera terjepit, terseret, atau tertimpa benda.</p>
  <h4>Poin bahasan</h4><p>Identifikasi nip point di head/tail/snub/take-up pulley, area celah rol CDLR, zona geser antara benda bergerak dan rangka diam, serta tepi bukaan chute [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>N_hz = jumlah titik bahaya terpetakan; R_score = tingkat risiko awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan jalan inspeksi keselamatan (safety walk) sepanjang jalur dengan menandai tiap titik jepit memakai warna kontras dan memasang pelindung fisik tetap sesuai hierarki pengendalian risiko [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Konveyor sabuk standar memiliki sedikitnya 1 head pulley, 1 tail pulley, 1 snub pulley, dan 2 take-up pulley sehingga terdapat minimal 5 zona nip point utama untuk diamankan. Latihan: sebutkan 1 titik jepit tambahan pada roller bed CDLR (kunci: celah antara rantai dan sproket/tepi rangka).</p>
  <h4>Batas Cakupan</h4><p>Detail rekayasa K3 pabrik dan perancangan sistem pelindung kompleks berada di rumpun K3 dan Ergonomi Industri.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti identifikasi bahaya awal Bab 1.F.</p>
  </details>
  <details>
  <summary><h3>B. Pelindung Fisik (Machine Guarding) dan Jarak Aman</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai pelindung fisik (machine guarding) dan jarak aman pada Bab 13 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tangan dan pakaian pekerja tidak dapat mencapai komponen berputar aktif.</p>
  <h4>Poin bahasan</h4><p>Pemasangan pelindung jaring baja atau pelat tetap pada seluruh transmisi rantai, kopling, dan nip point dalam jangkauan 2,5 m dari lantai/platform; pengikatan dengan alat khusus (bukan tangan kosong) sesuai ASME B20.1-2024 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>d_s = jarak aman dari bukaan ke titik bahaya (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan celah antara tepi bawah pelindung dan lantai/rangka cukup sempit untuk mencegah jangkauan jari; jangan membuka pelindung tanpa prosedur LOTO aktif [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan pelindung tertutup rapat pada 100% dari 12 titik rantai/puli teridentifikasi meniadakan eksposur langsung saat operasi normal. Latihan: kapan pelindung boleh dilepas sementara? (kunci: hanya saat mesin dimatikan, diisolasi LOTO, dan oleh personel berwenang).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kekuatan impak pelindung terhadap pecahan komponen berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Terintegrasi dengan verifikasi pra-start Bab 11.E.</p>
  </details>
  <details>
  <summary><h3>C. Emergency Stop, Pull-Cord, dan Identifikasi Peralatan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai emergency stop, pull-cord, dan identifikasi peralatan pada Bab 13 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan sarana penghentian darurat yang cepat dijangkau dan tidak membingungkan operator.</p>
  <h4>Poin bahasan</h4><p>Kewajiban sakelar henti darurat / pull-cord switch di sepanjang jalur konveyor terjangkau pekerja; ketentuan baru klausul 5.11.1(c)(2) ASME B20.1-2024 mengenai identifikasi jelas peralatan yang dikendalikan oleh tombol darurat jarak jauh [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>L_pc = panjang bentang pull-cord per sakelar (m); t_stop = waktu henti maksimum (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri label identifikasi warna kontras dan nomor tag unik pada setiap tombol darurat maupun kotak pull-cord; uji tarik sakelar secara berkala dan pastikan mekanisme reset bersifat manual (tidak otomatis jalan kembali) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika area bongkar sepanjang 48 m dilindungi dua pull-cord sisi kiri dan kanan (maks 24 m per bentang), dibutuhkan 4 sakelar pull-cord terlabel jelas. Latihan: berapa sakelar bila satu jalur 72 m menggunakan bentang maks 24 m di kedua sisi? (kunci: 6 sakelar).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang pengkabelan sirkuit emergency stop dual-channel (Elektro/K3).</p>
  <h4>Keterkaitan</h4><p>Mendukung prosedur tanggap darurat Bab 16.</p>
  </details>
  <details>
  <summary><h3>D. Lockout/Tagout (LOTO) dan Pengendalian Energi Tersimpan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai lockout/tagout (loto) dan pengendalian energi tersimpan pada Bab 13 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi teknisi selama perawatan, pembersihan, atau perbaikan sabuk dan rantai.</p>
  <h4>Poin bahasan</h4><p>Prosedur standar isolasi listrik utama serta pengendalian energi tersimpan (beban gravitasi pemberat take-up, material menanjak yang bisa meluncur balik, atau udara bertekanan di aktuator) merujuk klausul perawatan ASME B20.1-2024 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>N_ep = jumlah sumber energi berbahaya per unit konveyor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan langkah inti LOTO: (1) hentikan dan beri tahu operator, (2) matikan dan kunci sakelar pemutus, (3) lepaskan/ganjal energi tersimpan gravitasi atau pegas, (4) uji start nol (try-out) sebelum menyentuh bagian bergerak [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Konveyor miring dengan gravity take-up dan diverter pneumatik memiliki sedikitnya 3 sumber energi (listrik motor, potensial pemberat/material miring, tekanan angin). Latihan: bagaimana mengamankan energi potensial pemberat take-up? (kunci: pasang pin pengunci/penyangga mekanis tetap).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen izin kerja resmi (Permit to Work) perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak seluruh aktivitas pemeliharaan Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Klausul Baru Bahaya Debu (ASME B20.1-2024 §5.17)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai ringkasan klausul baru bahaya debu (asme b20.1-2024 §5.17) pada Bab 13 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan pengendalian debu konveyor dengan pembaruan standar keselamatan edisi 2024.</p>
  <h4>Poin bahasan</h4><p>Pembaruan definisi personel terkualifikasi (qualified person), klarifikasi perbaikan & pelumasan aman (§5.2–5.3), serta penambahan klausul §5.17 tentang bahaya debu yang menuntut pengendalian emisi, kebersihan, dan mitigasi risiko kebakaran/ledakan debu [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>f_hk = frekuensi pembersihan housekeeping per minggu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jadwal inspeksi visual kebersihan dan verifikasi fungsi penyekat serta sistem aspirasi; libatkan personel terkualifikasi saat menilai potensi paparan atau akumulasi debu mudah terbakar [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan inspeksi housekeeping 1 kali per shift (3 shift/hari) selama 6 hari kerja, terlaksana 18 pengecekan kebersihan mingguan per jalur kritis. Latihan: hitung total inspeksi per bulan (4 minggu) (kunci: 72 kali).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar nilai ambang batas (NAB) paparan debu pernapasan klinis.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan keselamatan sebelum masuk ke pemeliharaan pengantar Bab 14.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pemeliharaan Konveyor Pengantar (Preventive & Inspeksi Dasar)</h2></summary>
<p><strong>Catatan:</strong> Menjaga ketersediaan dan umur layanan komponen konveyor melalui inspeksi rutin dan tindakan pencegahan terencana.</p>
  <details>
  <summary><h3>A. Program Inspeksi Harian Berbasis Indera (Walk-Around)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai program inspeksi harian berbasis indera (walk-around) pada Bab 14 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi gejala awal kerusakan selagi konveyor beroperasi normal tanpa membongkar alat.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan suara abnormal (bantalan aus, gesekan logam), bau karet hangus (sabuk selip atau tersangkut), getaran rangka tidak wajar, kelurusan gerak sabuk, serta kondisi tumpahan di sekitar titik transfer [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_walk = durasi inspeksi jalur (menit); N_anom = jumlah temuan anomali per inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan temuan berdasarkan urgensi: kritis (henti segera untuk keselamatan), tinggi (tindak lanjut akhir shift), dan rendah (jadwal pemeliharaan akhir pekan).</p>
  <h4>Contoh &amp; latihan</h4><p>Inspeksi rutin selama 10 menit per shift yang mendeteksi 1 idler macet lebih awal mencegah sabuk robek senilai 35 jt dan downtime 16 jam. Latihan: berapa total waktu inspeksi harian untuk 3 shift? (kunci: 30 menit).</p>
  <h4>Batas Cakupan</h4><p>Analisis spektrum getaran dan termografi lanjutan berada di rumpun Perawatan Prediktif.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan indikator KPI availability dari Bab 1.E.</p>
  </details>
  <details>
  <summary><h3>B. Manajemen Idler, Rol, dan Bantalan Penggerak</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai manajemen idler, rol, dan bantalan penggerak pada Bab 14 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti rol macet atau berisik secara terjadwal sebelum merusak permukaan sabuk.</p>
  <h4>Poin bahasan</h4><p>Risiko kulit rol tipis yang tajam memotong sabuk jika dibiarkan macet; pengecekan kelonggaran radial bantalan dan kebocoran gemuk di sekitar segel; prinsip pelumasan ulang secukupnya (hindari over-greasing) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>MTTR_r = waktu rata-rata penggantian 1 roller/idler (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan stok suku cadang kritis berdasarkan jumlah rol terpasang (mis. 2–5% cadangan untuk ukuran standar) agar downtime perbaikan tetap singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Konveyor panjang memiliki 180 carrying idler dengan target cadangan minimum 5% sehingga perlu tersedia 9 unit idler di gudang pemeliharaan. Latihan: hitung stok cadangan 3% untuk 200 unit return roller (kunci: 6 unit).</p>
  <h4>Batas Cakupan</h4><p>Teknik alignment presisi dan balancing peralatan berputar berada di Buku 38.</p>
  <h4>Keterkaitan</h4><p>Menjaga tahanan gerak f ISO 5048 Bab 7.B tetap rendah.</p>
  </details>
  <details>
  <summary><h3>C. Pemeliharaan Sambungan Sabuk (Splice) dan Scraper</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai pemeliharaan sambungan sabuk (splice) dan scraper pada Bab 14 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kekuatan sambungan vulkanisasi atau mekanis serta ketajaman bilah pembersih.</p>
  <h4>Poin bahasan</h4><p>Inspeksi tanda keretakan, pengelupasan ujung splice, atau keausan klip baja (mechanical fastener); penyetelan ulang tekanan pegas belt scraper agar membersihkan efektif tanpa mengikis cover sabuk berlebihan [S1][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>L_s = sisa ketebalan cover atas sabuk (mm); t_blade = ketebalan sisa bilah scraper (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan ambang penggantian bilah scraper ketika ketebalan aus mencapai batas garis indikator pabrikan; jadwalkan penyambungan ulang splice saat terlihat delaminasi lebih dari 20% lebar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika bilah polyurethane baru memiliki area pakai setebal 20 mm dan laju aus 2,5 mm/bulan, umur pakai efektifnya adalah 20 / 2,5 = 8 bulan. Latihan: berapa bulan umur pakai bila laju aus naik ke 4 mm/bulan akibat debu abrasif? (kunci: 5 bulan).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan teknik vulkanisasi panas karet lapis demi lapis.</p>
  <h4>Keterkaitan</h4><p>Menurunkan laju carryback seperti dihitung pada Bab 2.D.</p>
  </details>
  <details>
  <summary><h3>D. Pelumasan Gearbox, Rantai, dan Pemeriksaan Kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai pelumasan gearbox, rantai, dan pemeriksaan kebocoran pada Bab 14 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga keandalan sistem penggerak melalui level oli, suhu kerja, dan kebersihan breather.</p>
  <h4>Poin bahasan</h4><p>Pengecekan berkala kaca duga level oli gearbox, kondisi warna/viskositas oli, sumbatan debu pada breather plug (yang memicu kebocoran seal), serta ketepatan pelumasan rantai CDLR/overhead [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_gb = suhu permukaan rumah gearbox (°C); t_oil = interval ganti oli (jam kerja).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti interval penggantian oli berbasis jam operasi dan suhu kerja (suhu tinggi mempercepat oksidasi oli); catat setiap penambahan oli untuk mendeteksi kebocoran tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4><p>Konveyor beroperasi 16 jam/hari selama 300 hari/tahun = 4.800 jam/tahun. Dengan interval ganti oli 4.000 jam, penggantian terjadi sekitar tiap 10 bulan. Latihan: hitung jam kerja tahunan untuk 20 jam/hari × 300 hari (kunci: 6.000 jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis tribologi partikel aus oli di laboratorium.</p>
  <h4>Keterkaitan</h4><p>Mendukung keandalan rantai pada Bab 4.D dan Bab 5.C.</p>
  </details>
  <details>
  <summary><h3>E. Pencatatan Riwayat Kerusakan dan Akar Masalah Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai pencatatan riwayat kerusakan dan akar masalah ringkas pada Bab 14 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah data perbaikan berulang menjadi tindakan peningkatan desain yang permanen.</p>
  <h4>Poin bahasan</h4><p>Penggunaan log kerusakan sederhana (tanggal, lokasi segmen, komponen gagal, durasi henti, penyebab utama) untuk mengidentifikasi 20% komponen penyumbang 80% downtime (diagram Pareto) [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>MTBF = total jam operasi / jumlah kegagalan (jam); MTTR = total waktu perbaikan / jumlah kegagalan (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung availability inheren A_i = MTBF / (MTBF + MTTR); prioritaskan perbaikan pada komponen ber-MTTR panjang atau berfrekuensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam 1.000 jam operasi terjadi 4 gangguan dengan total waktu perbaikan 20 jam sehingga MTBF = 250 jam, MTTR = 5 jam, dan A_i = 250 / 255 = 98,04%. Latihan: hitung A_i bila gangguan turun menjadi 2 kali dengan total perbaikan 10 jam (kunci: 99,01%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan metodologi RCM atau FMEA penuh (Buku Teknik Keandalan).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan perbaikan kontinu menuju Bab 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Tata Letak, Ergonomi Akses, dan Kebutuhan Ruang Pabrik</h2></summary>
<p><strong>Catatan:</strong> Merancang penempatan konveyor yang memaksimalkan aliran kerja sekaligus menyediakan ruang aman bagi operator dan teknisi.</p>
  <details>
  <summary><h3>A. Pola Aliran U, L, dan Lurus dalam Bangunan Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai pola aliran u, l, dan lurus dalam bangunan pabrik pada Bab 15 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih bentuk jalur yang meminimalkan jarak tempuh dan titik silang pejalan kaki.</p>
  <h4>Poin bahasan</h4><p>Evaluasi kelebihan jalur lurus (mudah dirawat, tanpa belokan), bentuk L (adaptasi sudut gedung), dan bentuk U (menggabungkan area muat dan bongkar di sisi dermaga yang sama untuk efisiensi tenaga kerja) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>L_tot = total panjang jalur (m); N_cross = jumlah titik silang dengan rute manusia/forklift.</p>
  <h4>Rumus &amp; prosedur</h4><p>Usahakan menekan N_cross seminimal mungkin; bila tak terhindarkan, rancang jalur layang/jembatan penyeberangan berpagar tetap sesuai aspek keamanan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Memindahkan area keluar ke samping area masuk dengan pola U memangkas jarak jalan kaki pengawas dari 85 m menjadi 20 m (penghematan 65 m per siklus). Latihan: hitung jarak dihemat per shift untuk 20 siklus (kunci: 1.300 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan tata letak keseluruhan pabrik multi-gedung.</p>
  <h4>Keterkaitan</h4><p>Mendukung efisiensi antarmuka forklift/AGV Bab 1.C.</p>
  </details>
  <details>
  <summary><h3>B. Tinggi Kerja Ergonomis dan Ruang Akses Perawatan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai tinggi kerja ergonomis dan ruang akses perawatan pada Bab 15 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan elevasi jalur dengan postur operator dan menyediakan lorong perbaikan yang cukup.</p>
  <h4>Poin bahasan</h4><p>Rekomendasi ketinggian meja konveyor di stasiun kerja manual (sekitar pinggang/siku sesuai jenis beban ringan/berat); ruang bebas minimal di sisi penggerak (drive side) dan sisi non-penggerak untuk mengeluarkan poros atau mengganti motor [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>H_work = tinggi permukaan angkut (mm); W_acc = lebar lorong akses samping (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan lorong perawatan bersih minimal 800–1.000 mm di sisi penggerak agar teknisi dapat menggunakan kunci, dongkrak, atau alat angkat portabel dengan aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang lebar 6,0 m dengan dua konveyor paralel masing-masing selebar 1,2 m, jika disediakan dua lorong tepi 0,9 m maka jarak aman di tengah tersisa 6,0 - 2,4 - 1,8 = 1,8 m. Latihan: berapa ruang tersisa di tengah jika lebar konveyor naik ke 1,5 m? (kunci: 1,2 m).</p>
  <h4>Batas Cakupan</h4><p>Standar antropometri rinci berada di rumpun K3 dan Ergonomi Industri.</p>
  <h4>Keterkaitan</h4><p>Memudahkan pelaksanaan inspeksi harian Bab 14.A.</p>
  </details>
  <details>
  <summary><h3>C. Jembatan Penyeberangan (Crossover) dan Pintu Darurat</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai jembatan penyeberangan (crossover) dan pintu darurat pada Bab 15 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin jalur evakuasi tidak terputus oleh bentangan konveyor panjang.</p>
  <h4>Poin bahasan</h4><p>Penempatan crossover berpagar pegangan tangan dan permukaan anti-selip di sepanjang jalur panjang; kepastian tidak ada sabuk atau rangka yang menghalangi pintu keluar darurat atau hidran kebakaran [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>S_cross = jarak maksimum antar-titik penyeberangan (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tinggi bebas di bawah maupun di atas jalur crossover aman dan tangga memiliki sudut kemiringan ergonomis sesuai aturan keselamatan gedung.</p>
  <h4>Contoh &amp; latihan</h4><p>Jalur pemisah ruangan sepanjang 90 m dengan target jarak antar-penyeberangan tidak lebih dari 30 m memerlukan minimal 2 unit crossover di posisi 30 m dan 60 m. Latihan: berapa crossover bila jarak maksimum 22,5 m? (kunci: 3 unit).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung dimensi balok baja tangga sesuai kode struktural.</p>
  <h4>Keterkaitan</h4><p>Melengkapi persyaratan keselamatan tata letak Bab 13.</p>
  </details>
  <details>
  <summary><h3>D. Modularitas Jalur dan Kesiapan Ekspansi Masa Depan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai modularitas jalur dan kesiapan ekspansi masa depan pada Bab 15 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangka bersegmen agar kapasitas mudah diperpanjang tanpa mengganti seluruh unit.</p>
  <h4>Poin bahasan</h4><p>Pemakaian modul rangka standar (mis. kelipatan panjang 2 m atau 3 m), cadangan daya penggerak atau ruang pemasangan drive tambahan, serta penyediaan ruang buffer masa depan di ujung jalur [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>L_mod = panjang segmen modul (m); n_mod = jumlah modul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang panjang lintasan sebagai kelipatan bulat L_mod agar suku cadang rangka, penutup debu, dan pelindung samping dapat saling dipertukarkan antar-lini.</p>
  <h4>Contoh &amp; latihan</h4><p>Lintasan sepanjang 24 m tersusun atas 8 modul standar 3 m; penambahan kapasitas 6 m di masa depan cukup menyisipkan 2 modul identik. Latihan: berapa modul diperlukan untuk panjang 36 m dengan L_mod = 3 m? (kunci: 12 modul).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proyeksi bisnis ekspansi kapasitas 5 tahunan.</p>
  <h4>Keterkaitan</h4><p>Mempermudah estimasi biaya modifikasi pada Bab 8.D.</p>
  </details>
  <details>
  <summary><h3>E. Penempatan Sensor, Panel Kontrol, dan Visibilitas Operator</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai penempatan sensor, panel kontrol, dan visibilitas operator pada Bab 15 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan lampu penunjuk status dan tombol pengoperasian mudah dilihat dari seluruh sudut.</p>
  <h4>Poin bahasan</h4><p>Penempatan stack light (merah/kuning/hijau) di titik strategis tanpa terhalang pilar; peletakan panel tombol kontrol jauh dari area tumpahan material dan tetap dalam pandangan visual terhadap segmen konveyor yang dijalankan [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>h_light = tinggi pemasangan lampu status dari lantai (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tombol start disertai alarm suara pra-jalan (pre-start warning) singkat ketika sebagian lintasan tidak terlihat langsung dari panel operator [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Alarm pra-start 5 detik pada konveyor berkecepatan 1,5 m/s memberi kesempatan pekerja menjauh dari zona berbahaya sebelum sabuk mulai berputar penuh. Latihan: sebutkan warna standar untuk kondisi gangguan kritis pada stack light (kunci: merah).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang logika HMI atau arsitektur jaringan SCADA.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan lingkungan kerja siap komisioning pada Bab 16.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Instalasi, Komisioning, dan Uji Terima (FAT/SAT)</h2></summary>
<p><strong>Catatan:</strong> Memverifikasi bahwa konveyor terpasang lurus, aman, dan memenuhi kapasitas kontrak sebelum diserahterimakan ke produksi.</p>
  <details>
  <summary><h3>A. Pemeriksaan Pra-Instalasi dan Kerataan Lantai</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai pemeriksaan pra-instalasi dan kerataan lantai pada Bab 16 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari masalah kelurusan sabuk dan beban puntir rangka akibat lantai tidak rata.</p>
  <h4>Poin bahasan</h4><p>Verifikasi dimensi pondasi, baut jangkar, elevasi titik transfer, serta kelurusan sumbu tengah (centerline) menggunakan laser garis atau tali baja sebelum seluruh modul dikencangkan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>t_lvl = toleransi kerataan elevasi antar-kaki penyangga (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan shim baja tipis untuk meratakan kaki penyangga sesuai toleransi pabrikan sebelum mengencangkan baut angkur dan memasang sabuk atau rantai.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika selisih elevasi dua kaki penyangga berjarak 1,5 m mencapai 8 mm, kemiringan melintang sebesar 8 / 1.500 = 0,53% cukup untuk mendorong sabuk selalu bergeser ke satu sisi. Latihan: berapa batas toleransi selisih elevasi jika kemiringan maks 0,2% pada lebar 1,5 m? (kunci: 3 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian mutu beton pondasi.</p>
  <h4>Keterkaitan</h4><p>Mengurangi masalah pelacakan sabuk pada Bab 2.D.</p>
  </details>
  <details>
  <summary><h3>B. Factory Acceptance Test (FAT) vs Site Acceptance Test (SAT)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai factory acceptance test (fat) vs site acceptance test (sat) pada Bab 16 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan verifikasi fungsi dasar di bengkel vendor dari uji beban penuh di lokasi pabrik.</p>
  <h4>Poin bahasan</h4><p>Lingkup FAT (kelengkapan komponen, dimensi kritis, uji putar kosong motor, keselamatan mekanis) dan SAT (aliran material nyata, pengujian titik transfer, laju kapasitas kontinu, suhu gearbox, dan kebisingan) [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_sat = durasi uji beban penuh SAT (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun protokol FAT/SAT yang memuat kriteria lulus/gagal numerik (kapasitas t/jam, arus motor tidak melebihi nominal, suhu stabil) sebelum pengiriman barang disetujui.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji beban kontinu selama 4 jam pada kapasitas nominal 150 t/jam harus menghasilkan aliran total sedikitnya 600 ton tanpa trip atau tumpahan berarti. Latihan: berapa ton total untuk uji 2,5 jam pada 120 t/jam? (kunci: 300 ton).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klausul denda keterlambatan kontrak.</p>
  <h4>Keterkaitan</h4><p>Menguji kembali angka target desain dari Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Uji Jalan Kosong, Penyetelan Tracking, dan Verifikasi Arah</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai uji jalan kosong, penyetelan tracking, dan verifikasi arah pada Bab 16 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin seluruh komponen berputar bebas dan aman sebelum menerima beban pertama.</p>
  <h4>Poin bahasan</h4><p>Urutan uji kering: periksa arah putar motor, pastikan tidak ada bunyi gesekan logam, setel pelacakan sabuk pada kecepatan rendah hingga terpusat stabil di seluruh panjang, lalu verifikasi seluruh pengaman E-stop/pull-cord [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>I_nl = arus motor tanpa beban (A); I_fl = arus nominal motor (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat nilai arus tanpa beban (umumnya berkisar 25–45% dari I_fl tergantung panjang dan jenis konveyor) sebagai nilai dasar (baseline) bagi inspeksi masa depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 37 kW dengan arus nominal 68 A yang mencatat arus tanpa beban 22 A (32,4%) menandakan tahanan mekanis normal. Latihan: apa dugaan awal bila arus tanpa beban melonjak ke 50 A? (kunci: tahanan mekanis abnormal, mis. rem menyeret, belt terlalu kencang, atau banyak rol macet).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengujian tahanan isolasi megger lilitan motor (Elektro).</p>
  <h4>Keterkaitan</h4><p>Baseline arus ini dipakai untuk audit efisiensi energi Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Uji Interlock, Penghentian Darurat, dan Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai uji interlock, penghentian darurat, dan keselamatan pada Bab 16 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh lapisan pengaman berfungsi sesuai skenario gangguan nyata.</p>
  <h4>Poin bahasan</h4><p>Pengujian tarik tiap sakelar pull-cord, tekan tombol E-stop, simulasi penyumbatan sensor chute, verifikasi cascade shutdown (hulu berhenti otomatis), serta pengecekan jarak henti sabuk saat beban penuh [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>t_stop_act = waktu henti terukur (s); d_stop = jarak meluncur hingga berhenti penuh (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur jarak meluncur sabuk setelah tombol darurat ditekan pada beban penuh; pastikan nilainya tidak melampaui batas aman desain tanpa memicu tumpahan balik berlebihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kecepatan v = 2,0 m/s dengan perlambatan konstan hingga berhenti dalam t = 3,0 s, jarak meluncur rata-rata adalah d_stop = 0,5 × 2,0 × 3,0 = 3,0 m. Latihan: hitung jarak meluncur bila v = 1,6 m/s dan t = 2,5 s (kunci: 2,0 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengaudit sertifikasi fungsi safety PLC pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Mengesahkan kepatuhan operasional ASME B20.1-2024 Bab 13.</p>
  </details>
  <details>
  <summary><h3>E. Serah Terima Dokumen (As-Built) dan Pelatihan Operator</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai serah terima dokumen (as-built) dan pelatihan operator pada Bab 16 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup proses proyek dengan kelengkapan informasi perawatan dan kesiapan kru pabrik.</p>
  <h4>Poin bahasan</h4><p>Paket dokumen serah terima: gambar tata letak akhir (as-built), daftar suku cadang (spare parts list), buku manual pengoperasian & keselamatan, catatan hasil uji SAT, serta daftar hadir pelatihan kru operasi dan teknisi [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>N_doc = jumlah dokumen wajib serah terima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menyatakan proyek selesai penuh hingga seluruh temuan kecil (punch list) kategori keselamatan ditutup dan tim pabrik mampu melakukan start, stop darurat, serta inspeksi harian mandiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Menutup seluruh 12 item punch list sebelum serah terima akhir mengurangi gangguan produksi bulan pertama secara signifikan. Latihan: sebutkan 2 dokumen kunci yang dibutuhkan teknisi saat memesan idler pengganti (kunci: gambar as-built & daftar suku cadang/BOM).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen arsip ERP perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup tahap pelaksanaan sebelum masuk ke optimasi energi Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Efisiensi Energi, VFD, dan Optimasi Biaya Operasi</h2></summary>
<p><strong>Catatan:</strong> Mengurangi konsumsi listrik konveyor tanpa mengorbankan throughput melalui teknologi penggerak dan strategi operasi cerdas.</p>
  <details>
  <summary><h3>A. Audit Konsumsi Energi dan Profil Beban Harian</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai audit konsumsi energi dan profil beban harian pada Bab 17 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan berapa persen daya habis untuk beban kosong dibanding kerja produktif mengangkat material.</p>
  <h4>Poin bahasan</h4><p>Pengukuran daya nyata (kW) dan arus selama kondisi tanpa beban, beban parsial, dan beban penuh; pengenalan potensi pemborosan akibat konveyor berjalan kosong terus-menerus di antara batch produksi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>E_day = konsumsi energi harian (kWh); f_empty = fraksi jam jalan kosong (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E_day = (P_load × t_load) + (P_empty × t_empty) guna mengukur seberapa besar peluang penghematan dari mode sleep/auto-stop saat tidak ada umpan.</p>
  <h4>Contoh &amp; latihan</h4><p>Konveyor berdaya beban 24 kW (10 jam) dan daya kosong 9 kW (6 jam) menghabiskan E_day = 240 + 54 = 294 kWh/hari; menghentikan 4 jam jalan kosong menghemat 36 kWh/hari. Latihan: berapa kWh dihemat per tahun (300 hari)? (kunci: 10.800 kWh).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis harmonik jaringan listrik atau koreksi faktor daya.</p>
  <h4>Keterkaitan</h4><p>Menggunakan nilai baseline arus dari Bab 16.C.</p>
  </details>
  <details>
  <summary><h3>B. Penerapan VFD dan Penyesuaian Kecepatan ke Beban Aktual</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai penerapan vfd dan penyesuaian kecepatan ke beban aktual pada Bab 17 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan kecepatan sabuk secara otomatis saat pasokan material berkurang untuk menekan keausan dan energi.</p>
  <h4>Poin bahasan</h4><p>Prinsip variable frequency drive (VFD) yang memungkinkan start lembut (soft start) sekaligus pengaturan kecepatan proporsional terhadap umpan; perbandingan dengan kopling fluida atau motor direct-on-line (DOL) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>k_spd = rasio penurunan kecepatan (v_baru / v_lama).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk konveyor bermuatan tetap, daya gesek berkurang sebanding dengan penurunan kecepatan (karena q_G naik namun gaya total berubah kecil di jalur datar); manfaat terbesar VFD muncul pada pengurangan start kejut, kebisingan, dan abrasi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Menjalankan motor pada kecepatan 80% selama masa beban rendah menurunkan tekanan start dan memperlambat siklus kelelahan sabuk sebesar 20%. Latihan: jika sabuk menempuh 100.000 putaran/bulan pada 100%, berapa putaran pada 80%? (kunci: 80.000 putaran).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang konfigurasi parameter PID internal inverter.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan pengendalian dosis screw feeder Bab 6.D.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Motor Efisiensi Tinggi (IE3/IE4) dan Gearbox Helikal</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai pemilihan motor efisiensi tinggi (ie3/ie4) dan gearbox helikal pada Bab 17 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti sistem penggerak boros (mis. worm gear) dengan transmisi berefisiensi tinggi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan efisiensi worm gearbox (sering hanya 55–75% pada rasio besar) dibanding helical/bevel-helical gearbox (94–97%); penghematan daya berkelanjutan dari motor kelas IE3/IE4 pada jam operasi panjang [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>eta_old = efisiensi sistem lama; eta_new = efisiensi sistem baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya input baru P_new = P_old × (eta_old / eta_new) dan selisih penghematan daya delta_P = P_old - P_new untuk menghitung masa balik modal (payback).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk daya poros 10 kW, penggantian dari worm gear (eta = 0,68, input 14,71 kW) ke helical gear (eta = 0,94, input 10,64 kW) menghemat 4,07 kW kontinu. Pada 5.000 jam/tahun, penghematan mencapai 20.350 kWh/tahun. Latihan: hitung nilai rupiah bila tarif 1.500 Rp/kWh (kunci: Rp 30.525.000/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pengujian efisiensi motor di laboratorium listrik.</p>
  <h4>Keterkaitan</h4><p>Memperbaiki parameter eta pada perhitungan Bab 7.D.</p>
  </details>
  <details>
  <summary><h3>D. Potensi Regenerasi Energi pada Konveyor Menurun</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai potensi regenerasi energi pada konveyor menurun pada Bab 17 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan energi potensial gravitasi dari material curah yang diangkut turun bukit.</p>
  <h4>Poin bahasan</h4><p>Kondisi di mana tahanan elevasi negatif F_St melampaui tahanan gesek positif F_H sehingga motor bertindak sebagai generator; opsi penggunaan regenerative VFD untuk mengembalikan daya ke jaringan internal pabrik [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>P_gen = daya regeneratif bersih (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi P_gen saat beban penuh turun: P_gen = ((|F_St| - F_H - F_N) × v × eta_reg) / 1.000; tetap sediakan rem mekanis fail-safe untuk kondisi darurat tanpa listrik [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Bila |F_St| = 22 kN, total tahanan gesek 10 kN, v = 2,0 m/s, dan efisiensi regenerasi 0,85, maka daya listrik balik P_gen = (12 × 2,0 × 0,85) = 20,4 kW. Latihan: hitung P_gen bila tahanan gesek naik menjadi 12 kN (kunci: 17,0 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang filter aktif atau interkoneksi grid listrik utilitas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rumus F_St bertanda negatif pada Bab 7.C.</p>
  </details>
  <details>
  <summary><h3>E. Idler Tahanan Rendah dan Dampak Pembersihan terhadap Daya</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai idler tahanan rendah dan dampak pembersihan terhadap daya pada Bab 17 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekan faktor gesek f melalui pemeliharaan mutu bantalan dan pengurangan akumulasi tumpahan.</p>
  <h4>Poin bahasan</h4><p>Pengaruh penggantian idler beralas gesek tinggi atau tumpukan material yang menggesek dasar sabuk terhadap kenaikan arus motor; perhitungan penghematan energi hanya dari perbaikan housekeeping rutin [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>delta_f = selisih faktor gesek buatan ISO 5048.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi penghematan langsung: karena F_H sebanding dengan f, penurunan f dari 0,030 akibat gesekan kotoran ke 0,020 memangkas komponen tahanan utama sebesar 33,3% [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada konveyor datar (F_St = 0) dengan daya beban gesek 18 kW di kondisi f = 0,030, perbaikan kondisi idler ke f = 0,020 menurunkan kebutuhan daya menjadi 12 kW (hemat 6 kW). Latihan: hitung penghematan per 4.000 jam kerja (kunci: 24.000 kWh).</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan pengujian laboratorium gesekan karet idler.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perawatan dasar Bab 14 dengan target penghematan energi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Rekayasa Sistem Transportasi Internal</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan seluruh konsep pemilihan, perhitungan kapasitas, daya, lingkungan, dan keselamatan pada skenario pabrik nyata.</p>
  <details>
  <summary><h3>A. Kasus 1: Lini Material Curah Berdebu (Semen/Batu Kapur)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai kasus 1: lini material curah berdebu (semen/batu kapur) pada Bab 18 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan spesifikasi awal, pengamanan debu, dan daya penggerak jalur curah 100 meter.</p>
  <h4>Poin bahasan</h4><p>Skenario transfer batu kapur 250 t/jam, densitas 1.450 kg/m³, beda tinggi +12 m, panjang 100 m; pemilihan sabuk trough 35° tertutup, skirtboard berruang pengendapan, scraper ganda, dan penanda keselamatan pull-cord [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_m = 250 t/jam; v = 2,0 m/s; H = 12 m; L = 100 m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung q_G = 250 / (3,6 × 2,0) = 34,72 kg/m, estimasi tahanan elevasi F_St = q_G × 12 × 9,81, gabungkan dengan F_H dan F_N sesuai ISO 5048 [S2], lalu pilih motor standar.</p>
  <h4>Contoh &amp; latihan</h4><p>F_St = 34,72 × 12 × 9,81 = 4.087 N. Jika F_H + F_N + F_S = 3.200 N, maka F_U = 7.287 N, P_A = 14,57 kW, dan pada eta = 0,88 diperoleh P_M = 16,56 kW → pilih motor standar 18,5 kW. Latihan: hitung daya motor bila H naik ke 18 m dengan F_H tetap (kunci: ≈ 21,2 kW → motor 22 kW).</p>
  <h4>Batas Cakupan</h4><p>Bukan rancangan gambar konstruksi akhir siap fabrikasi.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2, Bab 7, Bab 9, dan Bab 13.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Jalur Palet Berat Area Manufaktur (CDLR & Chain)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai kasus 2: jalur palet berat area manufaktur (cdlr & chain) pada Bab 18 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang lintasan transfer palet logam bermassa 1.200 kg dengan siklus start–stop tinggi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan pemakaian CDLR [S4] vs konveyor rantai 2-strand untuk beban panas dan beroli ringan; perhitungan gaya dorong, jarak rol maksimum, serta pembatas torsi pengaman.</p>
  <h4>Definisi &amp; notasi</h4><p>m_p = 1.200 kg; N_pal = 4 palet aktif bersamaan; v = 0,25 m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung total massa beban aktif = 4 × 1.200 = 4.800 kg, lalu tentukan gaya tarik dan daya dengan koefisien tahanan rol/rantai yang sesuai serta faktor efisiensi gearbox.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan koefisien tahanan CDLR efektif 0,06 dan eta = 0,80: F = 4.800 × 9,81 × 0,06 = 2.825 N dan P = (2.825 × 0,25) / (1.000 × 0,80) = 0,88 kW (pilih motor 1,5 kW untuk cadangan start berat). Latihan: hitung P bila 6 palet berada di jalur bersamaan (kunci: 1,32 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung desain rangka lantai penumpu beton.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip Bab 3.B dan Bab 4.A.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Jalur Distribusi Karton Cepat (MDR Akumulasi)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai kasus 3: jalur distribusi karton cepat (mdr akumulasi) pada Bab 18 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur pembagian zona akumulasi tanpa benturan untuk laju pengemasan tinggi.</p>
  <h4>Poin bahasan</h4><p>Skenario lini pengemasan 1.440 karton/jam, panjang karton 500 mm, kebutuhan buffer 2 menit sebelum mesin palletizer; pemilihan MDR 24 V DC sesuai ANSI/CEMA 407-2019 [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>U = 1.440 karton/jam; L_k = 0,5 m; T_buf = 2,0 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kebutuhan unit buffer N_buf = (1.440 / 60) × 2,0 = 48 karton; tentukan panjang zona L_z = L_k + celah 0,25 m = 0,75 m, sehingga total panjang lintasan buffer = N_buf × L_z.</p>
  <h4>Contoh &amp; latihan</h4><p>Lintasan membutuhkan 48 zona × 0,75 m = 36,0 m panjang akumulasi efektif. Kecepatan pelepasan zona minimum agar tidak menumpuk adalah di atas 0,30 m/s (praktis 0,60 m/s). Latihan: hitung panjang lintasan jika T_buf = 1,5 menit (kunci: 27,0 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang komunikasi antar-PLC lini palletizer (Buku 68).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 3.C dan Bab 12.E.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Jalur Pangan Higienis Ruang Dingin (Washdown)</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai kasus 4: jalur pangan higienis ruang dingin (washdown) pada Bab 18 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan spesifikasi material dan kebersihan untuk jalur karton/produk beku -10 °C hingga cuci panas.</p>
  <h4>Poin bahasan</h4><p>Pemilihan rangka miring baja tahan karat AISI 304, sabuk PU food-grade quick-release, motor IP69K, pelumas H1, dan verifikasi bebas genangan pasca-sanitasi [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_op = -10 °C; T_cuci = +70 °C; delta_T = 80 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pemuaian rangka baja tahan karat (alpha ≈ 16 × 10⁻⁶ /°C) selama perubahan suhu operasi ke sanitasi agar sabuk dan rol tidak terjepit.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka stainless sepanjang 10 m mengalami perubahan suhu 80 °C memuai sebesar 16 × 10⁻⁶ × 10.000 × 80 = 12,8 mm. Latihan: hitung delta_L bila panjang jalur 15 m pada delta_T = 60 °C (kunci: 14,4 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rancangan pendingin udara ruang beku.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 10.E dan Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Pengumpan Screw Tertutup untuk Tepung Mineral</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai kasus 5: pengumpan screw tertutup untuk tepung mineral pada Bab 18 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan diameter, kecepatan putar, dan pengamanan akses untuk dosis akurat.</p>
  <h4>Poin bahasan</h4><p>Skenario penakaran tepung mineral densitas 900 kg/m³, target kapasitas 9 t/jam (10 m³/jam), rasio isi 30% karena sedikit abrasif, dan kebutuhan interlock tutup palung sesuai ASME B20.1-2024 [S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_v = 10 m³/jam; phi = 0,30; D = 0,25 m; d_s = 0,07 m; p = 0,25 m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung A_eff = (pi/4) × (0,25² - 0,07²) × 0,30, lalu selesaikan putaran N = Q_v / (60 × A_eff × p) untuk mengonfirmasi batas kecepatan aman [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>A_eff = 0,7854 × (0,0625 - 0,0049) × 0,30 = 0,01357 m². Maka putaran N = 10 / (60 × 0,01357 × 0,25) = 49,1 rpm (aman untuk material cukup abrasif). Latihan: hitung Q_v jika putaran diturunkan ke 40 rpm (kunci: 8,14 m³/jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain struktur baja silo penyuplai.</p>
  <h4>Keterkaitan</h4><p>Menyintesiskan Bab 6 dan Bab 13.B.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Rekayasa, Daftar Periksa Audit, dan Peta Lanjut</h2></summary>
<p><strong>Catatan:</strong> Menyediakan ringkasan keputusan cepat, daftar periksa pra-implementasi, serta jembatan menuju buku tetangga di rumpun yang sama.</p>
  <details>
  <summary><h3>A. Matriks Ringkas Lima Keluarga Konveyor Utama</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai matriks ringkas lima keluarga konveyor utama pada Bab 19 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memudahkan pembaca memilih keluarga konveyor dalam hitungan menit berdasarkan jenis beban dan lingkungan.</p>
  <h4>Poin bahasan</h4><p>Ringkasan perbandingan belt, roller (gravitasi/CDLR/MDR), chain/drag/apron, overhead trolley, dan screw conveyor menurut jenis material, kapasitas, fleksibilitas sudut, penahanan debu, dan kemudahan pembersihan [S1][S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>5 kategori sistem × 5 atribut keputusan inti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks sebagai penyaring awal (shortlisting) 2 kandidat terbaik sebelum menjalankan matriks pembobotan rinci Bab 8.A dan perhitungan daya Bab 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada skenario material bubuk kering beracun/berdebu jarak 12 m dengan dosis terukur, matriks langsung mengarah ke screw conveyor tertutup [S5] dibanding belt terbuka. Latihan: sebutkan 2 kandidat utama untuk beban palet 1.000 kg dengan akumulasi (kunci: CDLR & chain conveyor).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem konveyor pneumatik atau bucket elevator vertikal murni.</p>
  <h4>Keterkaitan</h4><p>Merangkum inti Bab 2 hingga Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa Audit Desain Konveyor Sebelum Pembelian</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai daftar periksa audit desain konveyor sebelum pembelian pada Bab 19 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin tidak ada parameter kritis yang terlewat sebelum surat pesanan diterbitkan ke pemasok.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa 10 butir utama: data material puncak, kapasitas & faktor lonjakan, batas sudut kemiringan, verifikasi daya ISO 5048/CEMA, kondisi lingkungan khusus, titik transfer/chute, guarding & pull-cord ASME B20.1-2024, LOTO, ruang perawatan, dan rencana uji FAT/SAT [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>N_chk = 10 gerbang verifikasi; target lulus 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap item yang belum berstatus lulus wajib diberi catatan mitigasi dan penanggung jawab sebelum kontrak pengadaan ditandatangani.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan 10 butir wajib, bila 2 butir (mis. jarak aman pull-cord dan data suhu puncak) belum terverifikasi, kesiapan desain baru mencapai 80% dan belum layak rilis tender. Latihan: berapa persentase kesiapan jika 9 dari 10 butir tuntas? (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian HAZOP penuh di pabrik berisiko tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh buku dari Bab 1.D hingga Bab 16.E.</p>
  </details>
  <details>
  <summary><h3>C. Tren Digitalisasi Ringan: Sensor Kesehatan Tanpa Over-Engineering</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai tren digitalisasi ringan: sensor kesehatan tanpa over-engineering pada Bab 19 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan pemantauan suhu, arus, dan getaran sederhana untuk mempercepat tindakan pemeliharaan.</p>
  <h4>Poin bahasan</h4><p>Pemasangan sensor suhu bantalan nirkabel pada puli penggerak, pemantauan arus motor melalui VFD, serta pencatatan jam jalan otomatis untuk menjadwalkan ganti oli/scraper tepat waktu [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>t_warn = ambang suhu peringatan dini (°C); I_warn = ambang arus berlebih (% nominal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan batas alarm bertahap (peringatan pada +15 °C di atas baseline normal dan trip kritis sesuai spesifikasi bantalan) agar tidak memicu alarm palsu berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika baseline suhu rumah bantalan 48 °C, alarm peringatan dapat disetel di 63 °C untuk inspeksi terjadwal sebelum merusak segel atau gemuk. Latihan: berapa ambang peringatan jika baseline operasi siang 52 °C? (kunci: 67 °C).</p>
  <h4>Batas Cakupan</h4><p>Integrasi otomasi penuh dan AGV dibahas di Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 66 dengan strategi perawatan prediktif di Buku 34–38.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Pengelolaan Operasional Jangka Panjang</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai kesalahan pengelolaan operasional jangka panjang pada Bab 19 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah penurunan kinerja konveyor akibat pengabaian bertahap setelah masa garansi berakhir.</p>
  <h4>Poin bahasan</h4><p>Kebiasaan buruk yang perlu dihindari: memintas (bypass) sakelar pull-cord/sensor chute, mengganti suku cadang dengan mutu lebih rendah tanpa evaluasi beban, menaikkan kapasitas umpan di atas rating tanpa hitung ulang daya, dan menunda perbaikan scraper [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>r_creep = rasio kenaikan beban tidak terencana (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap perubahan jenis material, ukuran bongkahan, atau target throughput wajib melewati kajian ulang (management of change) mencakup daya motor, tegangan sabuk, dan keamanan [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan laju umpan dari 180 t/jam menjadi 216 t/jam (+20%) tanpa menghitung ulang motor dapat membuat motor 18,5 kW masuk zona beban lebih panas terus-menerus. Latihan: hitung rasio kenaikan jika laju naik dari 200 ke 230 t/jam (kunci: +15%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata kelola SDM korporat.</p>
  <h4>Keterkaitan</h4><p>Menjaga keberlanjutan KPI yang dirumuskan pada Bab 1.E.</p>
  </details>
  <details>
  <summary><h3>E. Peta Lanjut ke Buku Tetangga Rumpun Teknik Produksi</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan spesifik mengenai peta lanjut ke buku tetangga rumpun teknik produksi pada Bab 19 untuk mendukung rekayasa dan operasi konveyor yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengarahkan pembaca yang membutuhkan pendalaman pada domain bersebelahan tanpa duplikasi materi.</p>
  <h4>Poin bahasan</h4><p>Peta navigasi jelas: desain mekanis detail poros/bantalan/rangka (rumpun Elemen Mesin), pengoperasian dan pemilihan forklift/crane (Buku 67), AGV dan otomatisasi gudang (Buku 68), alignment & balancing peralatan berputar (Buku 38), serta K3 dan ergonomi industri mendalam (rumpun K3).</p>
  <h4>Definisi &amp; notasi</h4><p>4 batas disiplin utama di luar cakupan Buku 66.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan buku ini sebagai pedoman seleksi, perhitungan operasi, dan pengawasan keselamatan awal konveyor; lanjutkan ke referensi spesifik begitu lingkup masuk ke fabrikasi detail atau transportasi bergerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah proyek gudang baru yang menggabungkan 40 m konveyor karton, 3 unit forklift, dan 2 unit AGV membagi referensi teknisnya menjadi 3 buku berbeda sesuai batas cakupan masing-masing. Latihan: di buku mana dibahas balancing poros puli presisi? (kunci: Buku 38).</p>
  <h4>Batas Cakupan</h4><p>Tidak menduplikasi isi buku tetangga yang telah disebutkan.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan arsitektur keilmuan Buku 66 secara utuh.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>[S1]</strong> Conveyor Equipment Manufacturers Association (CEMA). (2020). <em>Belt Conveyors for Bulk Materials</em> (7th ed., Second Printing, 815 hlm.). ISBN: 978-1-891171-44-4. https://cemastore.com/product/cema-belt-conveyors-for-bulk-materials-7th-ed-eng-book-pdf/</li>
<li><strong>[S2]</strong> International Organization for Standardization (ISO). (1989). <em>ISO 5048:1989 — Continuous mechanical handling equipment — Belt conveyors with carrying idlers — Calculation of operating power and tensile forces</em> (2nd ed.). https://www.intertekinform.com/en-au/standards/iso-5048-1989-578568_saig_iso_iso_1324174/</li>
<li><strong>[S3]</strong> American Society of Mechanical Engineers (ASME). (2024). <em>ASME B20.1-2024 — Safety Standard for Conveyors and Related Equipment</em>. https://blog.ansi.org/ansi/asme-b20-1-2024-safety-standard-conveyors/</li>
<li><strong>[S4]</strong> Conveyor Equipment Manufacturers Association (CEMA). (2019–2021). <em>ANSI/CEMA Standard No. 404-2003 (R-2020) Chain Driven Live Roller Conveyors; ANSI/CEMA Standard No. 407-2019 Motor Driven Live Roller (MDR) Conveyors; CEMA Standard No. 601-2021 Overhead Trolley Chain Conveyors</em>. https://cemanet.org/ansi-standards/</li>
<li><strong>[S5]</strong> Conveyor Equipment Manufacturers Association (CEMA). <em>CEMA Standard No. 350 Screw Conveyor Design Standard &amp; CEMA Standard No. 576 Conveyor Belt Cleaning Device</em> (dirujuk melalui portal standar CEMA). https://cemastore.com/product/cema-belt-conveyors-for-bulk-materials-7th-ed-eng-book-pdf/</li>
</ul>
