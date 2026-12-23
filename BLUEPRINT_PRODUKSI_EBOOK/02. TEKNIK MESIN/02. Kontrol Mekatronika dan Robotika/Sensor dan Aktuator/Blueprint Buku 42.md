<h1>Gaya, Torsi, dan Beban: Load Cell dan Jembatan Wheatstone</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 02. Kontrol Mekatronika dan Robotika | Kelompok Sensor dan Aktuator | Blueprint Buku 42 | Cakupan 18 bab, 92 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Pengukuran gaya dan beban: load cell strain gauge bonded (shear beam, S-beam, compression, single-point); jembatan Wheatstone penuh/setengah/quarter; indikasi dan transmisi; drift suhu dan kompensasi; aplikasi timbangan platform, crane scale, checkweigher, dan force rig; pengukuran torsi (shaft torque meter telemetri/slip-ring dan torsi reaktif); beban dinamis versus statis; overload dan fatigue concern pada elemen sensor. Standar utama: OIML R 60:2021. TIDAK membahas desain struktur mesin timbang (milik rumpun Kekuatan Material dan Teori Kegagalan), tidak membahas kalibrasi metrologi massa tingkat primer, dan tidak membahas jembatan pengukuran detail tingkat komponen elektronik (milik bidang 04 KELISTRIKAN).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>OIML. (2021). <em>International Recommendation R 60: Metrological regulation for load cells</em> (Edition 2021; reconfirmed 2026). Paris: Organisation Internationale de Métrologie Légale.</li>
<li>ISO. (2018). <em>ISO 7500-1:2018 — Metallic materials — Calibration and verification of static uniaxial testing machines — Part 1: Tension/compression testing machines</em>. Geneva: ISO.</li>
<li>ISO. (2015). <em>ISO 9001:2015 — Quality management systems — Requirements</em>. Geneva: ISO.</li>
<li>Fraden, J. (2016). <em>Handbook of Modern Sensors: Physics, Designs, and Applications</em> (Ed. 5). Cham: Springer.</li>
<li>Doebelin, E. O. (2003). <em>Measurement Systems: Application and Design</em> (Ed. 5). New York: McGraw-Hill.</li>
<li>Bentley, J. P. (2005). <em>Principles of Measurement Systems</em> (Ed. 4). Harlow: Pearson Prentice Hall.</li>
<li>Alciatore, D. G., &amp; Histand, M. B. (2018). <em>Introduction to Mechatronics and Measurement Systems</em> (Ed. 5). New York: McGraw-Hill.</li>
</ul>

<h2>Daftar Bab Buku 42</h2>

<details>
<summary><h2>Bab 1: Dasar Pengukuran Gaya, Massa, dan Torsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan hubungan gaya (N), massa (kg), torsi (N·m), serta metrik metrologi utama load cell industri.</p>
  <details>
  <summary><h3>A. Gaya, Massa, Berat, dan Gravitasi Lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan gaya mekanis yang diukur load cell dengan massa yang ditampilkan indikator timbangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gaya mekanis yang diukur load cell dengan massa yang ditampilkan indikator timbangan.</p>
  <h4>Poin bahasan</h4><p>Load cell secara fisis mengukur <strong>gaya</strong> yang melenturkan badan logam elastisnya. Ketika dipakai menimbang di bawah percepatan gravitasi standar (<code>g = 9,80665 m/s²</code>), gaya berat dikonversi menjadi satuan massa kilogram (kg).</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan gaya berat <code>F = m × g</code>, dengan <code>F</code> gaya (N), <code>m</code> massa (kg), dan <code>g</code> percepatan gravitasi (m/s²) (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan <code>g</code> lokal (contoh 9,78 m/s² di khatulistiwa). 2. Hitung berat untuk <code>m = 100 kg</code>: <code>F = 100 × 9,78 = 978 N</code> (selisih ≈ 0,27% dibanding <code>g = 9,80665 m/s²</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Timbangan presisi kelas tinggi yang dikalibrasi di pabrik Eropa (g ≈ 9,815 m/s²) wajib dikalibrasi ulang di Indonesia (g ≈ 9,78 m/s²) agar tidak meleset ~0,35%. Latihan: hitung selisih gaya 500 kg antara g = 9,78 dan 9,81 m/s².</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar sebelum masuk elemen regangan.</p>
  <h4>Keterkaitan</h4><p>Mendasari perhitungan torsi kalibrasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan gravitasi lokal pada kalibrasi timbangan presisi lintas lintang.</p>
  </details>
  <details>
  <summary><h3>B. Kapasitas Nominal, Sensitivitas (mV/V), dan Dead Load</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membaca tiga angka terpenting di pelat nama load cell untuk memilih penguat dan rentang kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca tiga angka terpenting di pelat nama load cell untuk memilih penguat dan rentang kerja.</p>
  <h4>Poin bahasan</h4><p><strong>E_max</strong> adalah kapasitas maksimum nominal sel (kg atau kN). <strong>Sensitivitas</strong> dinyatakan dalam <code>mV/V</code> (tegangan keluaran penuh per volt eksitasi). <strong>Dead load</strong> adalah berat tetap meja/tangki sebelum isi ditambahkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan keluaran penuh <code>V_fs = S × V_ex</code>, dengan <code>S</code> sensitivitas (mV/V) dan <code>V_ex</code> tegangan eksitasi (V) (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil <code>S = 2,0 mV/V</code> dan <code>V_ex = 10 V</code>. 2. Hitung <code>V_fs = 2,0 × 10 = 20 mV</code>. 3. Pada beban 25% E_max, tegangan = <code>5,0 mV</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel berkapasitas 1.000 kg dengan <code>S = 2 mV/V</code> dan <code>V_ex = 10 V</code> menghasilkan <code>0,02 mV/kg</code> (<code>20 µV/kg</code>). Latihan: hitung keluaran mV sel <code>3,0 mV/V</code> pada beban 400 kg dari E_max 1.000 kg dengan <code>V_ex = 5 V</code>.</p>
  <h4>Batas Cakupan</h4><p>Dasar pemilihan amplifier pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Digunakan terus pada Bab 3 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyambung load cell <code>2 mV/V</code> dan <code>3 mV/V</code> paralel dalam satu junction box tanpa penyesuaian.</p>
  </details>
  <details>
  <summary><h3>C. Non-Linearitas, Histeresis, dan Repeatability</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali tiga indikator akurasi statis terpisah pada lembar data pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tiga indikator akurasi statis terpisah pada lembar data pabrikan.</p>
  <h4>Poin bahasan</h4><p><strong>Non-linearitas</strong> adalah penyimpangan maksimum kurva pembacaan dari garis lurus ideal. <strong>Histeresis</strong> adalah selisih bacaan saat beban naik versus beban turun di titik sama. <strong>Repeatability</strong> mengukur sebaran hasil saat beban identik diulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Error persen skala penuh <code>%FS = (Δy_max / E_max) × 100%</code>, dengan <code>Δy_max</code> selisih pembacaan maksimum (N atau kg) (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat bacaan naik <code>50,02 kg</code> dan turun <code>50,05 kg</code> pada sel 200 kg. 2. Hitung histeresis: <code>(0,03 / 200) × 100% = 0,015% FS</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Load cell kelas industri C3 umumnya memiliki non-linearitas dan histeresis masing-masing di bawah <code>±0,02% FS</code>. Latihan: sebutkan perbedaan praktis antara repeatability buruk dan linearitas buruk saat proses kalibrasi.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi spesifikasi akurasi statis.</p>
  <h4>Keterkaitan</h4><p>Dirangkum dalam standar OIML R 60 pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira kalibrasi dua titik (Zero dan Span) dapat menghilangkan histeresis mekanis.</p>
  </details>
  <details>
  <summary><h3>D. Torsi (N·m) dan Konsep Lengan Momen</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan gaya tangensial pada lengan terukur dengan torsi mekanis poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan gaya tangensial pada lengan terukur dengan torsi mekanis poros.</p>
  <h4>Poin bahasan</h4><p><strong>Torsi</strong> mengukur kecenderungan gaya untuk memutar poros terhadap sumbu putar. Besarnya sebanding dengan gaya tegak lurus <code>F</code> dikalikan jarak tegak lurus <code>r</code> (lengan momen).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan torsi <code>T = F × r</code>, dengan <code>T</code> torsi (N·m), <code>F</code> gaya (N), dan <code>r</code> panjang lengan tegak lurus (m) (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur gaya <code>F = 120 N</code> di ujung lengan <code>r = 0,5 m</code>. 2. Hitung <code>T = 120 × 0,5 = 60 N·m</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan torsi 1 m yang menekan load cell 200 N menghasilkan torsi <code>200 N·m</code>. Latihan: berapa gaya yang dibaca load cell bila lengan diperpendek menjadi <code>0,25 m</code> untuk torsi yang sama?</p>
  <h4>Batas Cakupan</h4><p>Dasar pengukuran torsi reaktif pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada rig uji motor Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan gaya dengan panjang lengan miring tanpa faktor sudut tegak lurus <code>sin θ</code>.</p>
  </details>
  <details>
  <summary><h3>E. Resolusi Tampilan versus Akurasi Sebenarnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari jebakan menampilkan terlalu banyak digit desimal melampaui kemampuan sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari jebakan menampilkan terlalu banyak digit desimal melampaui kemampuan sensor.</p>
  <h4>Poin bahasan</h4><p><strong>Resolusi</strong> adalah kenaikan terkecil yang dapat ditampilkan indikator (misal <code>0,01 kg</code>). <strong>Akurasi</strong> menyatakan seberapa dekat angka tampilan terhadap nilai massa sejati.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah divisi tampilan <code>n = E_max / d</code>, dengan <code>d</code> nilai kenaikan skala tampil (kg); kelas C3 membatasi <code>n ≤ 3.000</code> (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sel 300 kg kelas C3 → batas <code>n = 3.000</code>. 2. Nilai <code>d</code> minimum legal = <code>300 / 3.000 = 0,1 kg</code> (bukan <code>0,01 kg</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Menampilkan <code>0,001 kg</code> pada timbangan 300 kg tidak menambah akurasi sejati, hanya menampilkan derau termal dan getaran lantai. Latihan: hitung interval minimum legal untuk jembatan timbang 60.000 kg kelas C3.</p>
  <h4>Batas Cakupan</h4><p>Menjaga ekspektasi metrologi realistis.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 10 tentang v_min.</p>
  <h4>Kesalahan umum</h4><p>Mengubah setting desimal indikator menjadi 1 gram agar timbangan 500 kg terlihat lebih presisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Prinsip Strain Gauge dan Mekanika Regangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perubahan dimensi mikroskopis logam (mikrostrain) yang diubah menjadi perubahan resistansi listrik pada foil.</p>
  <details>
  <summary><h3>A. Regangan (Strain) dan Hukum Hooke</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung hubungan gaya aksial, tegangan tarik/tekan, dan regangan pada elemen pegas logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan gaya aksial, tegangan tarik/tekan, dan regangan pada elemen pegas logam.</p>
  <h4>Poin bahasan</h4><p>Load cell mengukur deformasi elastis (<strong>regangan</strong>, <code>ε = ΔL / L</code>) pada balok logam (<em>spring element</em>). Karena sangat kecil, nilainya dinyatakan dalam <strong>mikrostrain</strong> (<code>µε = 10⁻⁶ m/m</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum Hooke satu sumbu: <code>σ = F / A</code> dan <code>ε = σ / E</code>, dengan <code>E</code> modulus Young (Pa) dan <code>A</code> luas penampang (m²) (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baja <code>E = 200 GPa</code>, <code>A = 100 mm²</code> (<code>10⁻⁴ m²</code>), gaya <code>F = 20 kN</code>. 2. <code>σ = 200 MPa</code>, sehingga <code>ε = 200×10⁶ / 200×10⁹ = 1.000 µε</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Umumnya elemen pegas load cell dirancang bekerja pada <code>1.000–1.500 µε</code> saat beban penuh agar tetap jauh di bawah batas luluh. Latihan: hitung regangan jika gaya diturunkan menjadi <code>5 kN</code>.</p>
  <h4>Batas Cakupan</h4><p>Dasar desain spring element Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk jembatan Wheatstone Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Merancang balok logam melebihi batas elastis sehingga timbangan tidak kembali ke nol.</p>
  </details>
  <details>
  <summary><h3>B. Gauge Factor (GF) dan Perubahan Resistansi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan seberapa sensitif foil logam mengubah nilai tahanannya terhadap regangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan seberapa sensitif foil logam mengubah nilai tahanannya terhadap regangan.</p>
  <h4>Poin bahasan</h4><p>Ketika foil konduktor diregangkan, panjangnya bertambah dan penampangnya menyempit, sehingga resistansinya naik. Kepekaan ini diringkas oleh <strong>Gauge Factor (GF)</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan dasar: <code>ΔR / R = GF × ε</code>, dengan <code>R</code> resistansi nominal (Ω) dan <code>GF ≈ 2,0</code> untuk foil Constantan (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan <code>R = 350 Ω</code>, <code>GF = 2,0</code>, <code>ε = 1.000 µε</code> (<code>10⁻³</code>). 2. <code>ΔR = 350 × 2,0 × 10⁻³ = 0,70 Ω</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Perubahan resistansi sangat kecil (<code>0,7 Ω</code> dari <code>350 Ω</code>, hanya <code>0,2%</code>), sehingga tidak mungkin diukur akurat oleh ohmmeter biasa. Latihan: hitung <code>ΔR</code> bila <code>R = 1.000 Ω</code> pada <code>ε = 500 µε</code>.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan mengapa rangkaian jembatan wajib dipakai.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira perubahan resistansi strain gauge mencapai puluhan ohm saat diberi beban penuh.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Foil Strain Gauge dan Pemilihan Perekat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali lapisan backing, kisi foil, perekat epoksi, dan pelapis lembap pada strain gauge <em>bonded</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali lapisan backing, kisi foil, perekat epoksi, dan pelapis lembap pada strain gauge <em>bonded</em>.</p>
  <h4>Poin bahasan</h4><p>Strain gauge industri berjenis <strong>bonded metal foil</strong> terbuat dari paduan Constantan atau Karma di atas film polimida tipis, ditempel permanen dengan perekat epoksi yang dikeraskan pada suhu terkontrol.</p>
  <h4>Definisi &amp; notasi</h4><p>Kualitas ikatan perekat menentukan perpindahan regangan tanpa selip (<em>creep</em> rendah) sepanjang umur elemen logam (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amplas dan bersihkan logam. 2. Aplikasikan epoksi tipis merata. 3. Klem dan <em>cure</em> sesuai suhu lembar data. 4. Uji isolasi <code>&gt; 2.000 MΩ</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Perekat umum yang terlalu tebal atau tidak kering sempurna menimbulkan efek <em>creep</em> dan pergeseran nol terus-menerus. Latihan: sebutkan dampak adanya gelembung udara mikro di bawah kisi foil.</p>
  <h4>Batas Cakupan</h4><p>Praktik perakitan elemen sensor.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan kegagalan kelembapan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lem instan cyanoacrylate untuk load cell industri berkelembapan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Rasio Poisson dan Penempatan Gauge Transversal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memanfaatkan sifat pemipihan samping logam saat ditekan untuk menambah sensitivitas jembatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan sifat pemipihan samping logam saat ditekan untuk menambah sensitivitas jembatan.</p>
  <h4>Poin bahasan</h4><p>Saat batang logam ditarik memanjang (<code>+ε</code>), dimensi lebarnya menyusut (<code>−ν × ε</code>). Nilai perbandingan ini adalah <strong>rasio Poisson</strong> (<code>ν</code>), sekitar <code>0,30</code> untuk baja dan <code>0,33</code> untuk aluminium.</p>
  <h4>Definisi &amp; notasi</h4><p>Regangan transversal <code>ε_t = −ν × ε_a</code>, dengan <code>ν</code> rasio Poisson (tanpa satuan) (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tarikan aksial <code>ε_a = +1.000 µε</code> pada baja (<code>ν = 0,30</code>). 2. Regangan transversal <code>ε_t = −300 µε</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada load cell silinder tekan (<em>column</em>), dua gauge dipasang vertikal dan dua horizontal untuk menghasilkan jembatan penuh dengan kompensasi suhu otomatis. Latihan: hitung <code>ε_t</code> pada aluminium saat <code>ε_a = −1.200 µε</code>.</p>
  <h4>Batas Cakupan</h4><p>Mendasari susunan jembatan penuh tekan.</p>
  <h4>Keterkaitan</h4><p>Dilanjutkan ke Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasang keempat gauge searah semua pada sel kompresi sehingga kehilangan saling-hapus drift suhu.</p>
  </details>
  <details>
  <summary><h3>E. Self-Temperature Compensation (STC) pada Foil</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengurangi perubahan resistansi semu akibat pemuaian termal logam tempat gauge menempel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi perubahan resistansi semu akibat pemuaian termal logam tempat gauge menempel.</p>
  <h4>Poin bahasan</h4><p>Perubahan suhu mengubah resistansi foil sekaligus memuaikan bodi logam. Gauge bertanda <strong>STC</strong> disesuaikan koefisien termalnya dengan baja (<code>11 ppm/°C</code>) atau aluminium (<code>23 ppm/°C</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai regangan semu termal dikecilkan dengan mencocokkan kode STC foil terhadap koefisien muai termal <code>α</code> substrat (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek material bodi (baja tahan karat vs aluminium). 2. Pilih kode STC cocok (misal STC 06 untuk baja, STC 13 untuk aluminium). 3. Verifikasi drift nol di ruang uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempelkan gauge berkode aluminium pada bodi baja memicu <em>apparent strain</em> puluhan mikrostrain setiap suhu naik 10 °C. Latihan: mengapa dua gauge serupa pada sisi berlawanan tetap diperlukan meski sudah STC?</p>
  <h4>Batas Cakupan</h4><p>Mitigasi awal efek temperatur.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Bab 6 tentang drift suhu.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kecocokan kode STC saat mengganti atau merakit gauge khusus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Jembatan Wheatstone: Quarter, Half, dan Full Bridge</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas susunan empat resistor jembatan untuk mengubah perubahan resistansi mikro menjadi tegangan diferensial stabil.</p>
  <details>
  <summary><h3>A. Konsep Jembatan Seimbang dan Keluaran Diferensial</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menurunkan tegangan keluar diferensial jembatan Wheatstone ketika satu atau lebih lengan berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan tegangan keluar diferensial jembatan Wheatstone ketika satu atau lebih lengan berubah.</p>
  <h4>Poin bahasan</h4><p>Jembatan Wheatstone memiliki empat lengan resistor (<code>R1–R4</code>) dengan tegangan eksitasi <code>V_ex</code> dan pembacaan tegangan keluar diferensial <code>V_out</code> di simpul tengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada jembatan seimbang (<code>R1=R2=R3=R4</code>), <code>V_out = 0</code>; untuk perubahan kecil <code>ΔR</code>, <code>V_out = V_ex × (ΔR1 − ΔR2 + ΔR3 − ΔR4) / (4R)</code> (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>V_ex = 10 V</code>, <code>R = 350 Ω</code>, satu gauge berubah <code>ΔR1 = +0,70 Ω</code>. 2. <code>V_out = 10 × (0,70 / 1.400) = +5,0 mV</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Keluaran diferensial sangat kecil sehingga menuntut penguat instrumentasi ber-CMRR tinggi untuk menolak derau listrik 50 Hz. Latihan: hitung <code>V_out</code> jika <code>ΔR1 = +0,70 Ω</code> dan <code>ΔR2 = −0,70 Ω</code>.</p>
  <h4>Batas Cakupan</h4><p>Fondasi seluruh rangkaian load cell.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan mV/V pada Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Membaca tegangan jembatan memakai kabel satu kawat ke ground biasa alih-alih input diferensial.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Quarter Bridge dan Half Bridge</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan jumlah gauge aktif, sensitivitas, serta kemampuan menolak drift suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jumlah gauge aktif, sensitivitas, serta kemampuan menolak drift suhu.</p>
  <h4>Poin bahasan</h4><p><strong>Quarter bridge</strong> memakai 1 gauge aktif dan 3 resistor tetap (murah, sensitif suhu/kabel). <strong>Half bridge</strong> memakai 2 gauge aktif berlawanan tanda (tarik/tekan) sehingga sensitivitas 2× dan suhu seragam saling hapus.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio keluaran linear: quarter <code>V_out/V_ex = (GF·ε)/4</code>, half <code>V_out/V_ex = (GF·ε)/2</code> (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>GF = 2,0</code>, <code>ε = 1.000 µε</code>, <code>V_ex = 10 V</code>. 2. Quarter memberi <code>5,0 mV</code>; half memberi <code>10,0 mV</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Half bridge cocok untuk uji lentur balok sederhana di laboratorium di mana satu gauge di atas (tarik) dan satu di bawah (tekan). Latihan: mengapa half bridge dua-gauge mampu meniadakan gaya aksial murni pada balok lentur?</p>
  <h4>Batas Cakupan</h4><p>Pilihan ekonomis untuk rig uji eksperimental.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke full bridge pada subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Menyambung dua gauge dengan tanda regangan sama pada lengan bersebelahan sehingga sinyal saling batal.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Full Bridge pada Load Cell Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa seluruh load cell komersial menggunakan jembatan penuh empat gauge aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa seluruh load cell komersial menggunakan jembatan penuh empat gauge aktif.</p>
  <h4>Poin bahasan</h4><p>Hampir seluruh load cell industri memakai <strong>full-bridge</strong> empat lengan simetris: dua mengalami tarik (<code>+ε</code>) dan dua mengalami tekan (<code>−ε</code>). Sensitivitas naik 4× lipat, drift suhu saling hapus, dan non-linearitas sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran full-bridge ideal: <code>V_out / V_ex = GF × ε</code> (contoh <code>2,0 × 10⁻³ = 2,0 mV/V</code>) (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>GF = 2,0</code>, <code>ε = 1.000 µε</code> → <code>2,0 mV/V</code>. 2. Pada <code>V_ex = 10 V</code> menghasilkan <code>20,0 mV</code> penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Selain penguatan 4×, full-bridge menghilangkan efek resistansi kabel bila dipasang dekat elemen pegas dengan resistor trim internal. Latihan: sebutkan dampak jika satu dari empat gauge di dalam full-bridge putus sirkuit.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur standar load cell komersial.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan jenis sel Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor dummy tetap di dalam bodi sel komersial alih-alih empat gauge aktif.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Pengawatan 4-Kawat versus 6-Kawat (Sense)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghilangkan error turun tegangan pada kabel panjang menuju junction box atau indikator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan error turun tegangan pada kabel panjang menuju junction box atau indikator.</p>
  <h4>Poin bahasan</h4><p>Pada sistem <strong>4-kawat</strong>, arus eksitasi yang mengalir lewat kabel panjang menimbulkan jatuh tegangan sehingga tegangan tiba di jembatan lebih kecil dari <code>V_ex</code>. Sistem <strong>6-kawat</strong> menambah dua kabel <em>Sense</em> berarus nol untuk mengukur tegangan asli tepat di load cell.</p>
  <h4>Definisi &amp; notasi</h4><p>Jatuh tegangan kabel 2 arah <code>ΔV = I_ex × 2 R_kabel</code>, dengan <code>R_kabel = ρL/A</code> (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jembatan 350 Ω pada <code>10 V</code> (<code>I ≈ 28,6 mA</code>), kabel 4-kawat panjang 30 m (<code>2R_k ≈ 1,8 Ω</code>). 2. Drop tegangan <code>≈ 0,05 V</code> (<code>0,5%</code> error span).</p>
  <h4>Contoh &amp; latihan</h4><p>Indikator 6-kawat menaikkan tegangan eksitasi secara otomatis hingga kabel Sense tepat membaca 10,000 V di terminal sel. Latihan: apa akibatnya jika kabel <em>Sense</em> diputus pada indikator 6-kawat tanpa <em>jumper</em>?</p>
  <h4>Batas Cakupan</h4><p>Kunci keakuratan instalasi kabel panjang.</p>
  <h4>Keterkaitan</h4><p>Dilanjutkan ke junction box Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memotong pendek kabel pabrik load cell 4-kawat yang sudah dikalibrasi suhu bersama kabelnya.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Resistansi Jembatan untuk Diagnosis Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan multimeter digital untuk memastikan tidak ada foil putus, hubung singkat, atau sel melengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan multimeter digital untuk memastikan tidak ada foil putus, hubung singkat, atau sel melengkung.</p>
  <h4>Poin bahasan</h4><p>Pengukuran cepat ohmmeter memeriksa <strong>resistansi input</strong> (<code>EXC+</code> ke <code>EXC−</code>, tipikal 350 Ω atau 410 Ω) dan <strong>resistansi output</strong> (<code>SIG+</code> ke <code>SIG−</code>, tipikal 350 Ω). Nilai menyimpang jauh menandakan kerusakan internal.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan normal: <code>R_in</code> (350–450 Ω) ≥ <code>R_out</code> (350 Ω), dengan perbedaan tiap pasangan diagonal jembatan <code>&lt; 1 Ω</code> (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Matikan daya indikator. 2. Ukur <code>EXC+/−</code> → <code>385 Ω</code>. 3. Ukur <code>SIG+/−</code> → <code>350 Ω</code>. 4. Ukur tegangan offset nol saat daya hidup (kurang dari ±1% FS).</p>
  <h4>Contoh &amp; latihan</h4><p>Sel yang tersambar petir atau arus las biasanya menunjukkan <code>R_out</code> terbuka (OL) atau offset nol di atas <code>5 mV/V</code>. Latihan: sebutkan penyebab bila <code>R_in</code> normal tetapi resistansi isolasi ke bodi logam turun ke <code>5 MΩ</code>.</p>
  <h4>Batas Cakupan</h4><p>Alat diagnosis lapangan paling cepat.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada prosedur troubleshooting Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai alat uji isolasi tegangan tinggi (<em>megger</em> 500 V) pada load cell yang merusak foil seketika.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Jenis-Jenis Load Cell: Single-Point, Shear Beam, S-Beam, dan Compression</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan empat bentuk mekanis utama load cell dan kecocokannya terhadap aplikasi timbangan industri.</p>
  <details>
  <summary><h3>A. Single-Point Load Cell untuk Platform Satu Sel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami cara kerja balok paralel yang kebal terhadap beban eksentrik pada meja kecil-menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja balok paralel yang kebal terhadap beban eksentrik pada meja kecil-menengah.</p>
  <h4>Poin bahasan</h4><p><strong>Single-point</strong> menggunakan profil balok lubang ganda (<em>binocular</em>) sehingga regangan terkonsentrasi di leher tipis tanpa peka terhadap momen puntir akibat beban diletakkan di sudut meja.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas ukuran platform maksimum tertera di katalog (contoh 400×400 mm untuk sel 50 kg) (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan ukuran meja maksimum <code>L × W</code>. 2. Pilih kapasitas sel <code>≥ (DL + LL) × 1,25</code>. 3. Uji beban 1/3 E_max di keempat sudut.</p>
  <h4>Contoh &amp; latihan</h4><p>Timbangan meja retail dan checkweigher kecil memakai satu sel single-point agar biaya dan pemasangan jauh lebih ringkas. Latihan: mengapa ukuran meja tidak boleh diperbesar melebihi rekomendasi datasheet?</p>
  <h4>Batas Cakupan</h4><p>Solusi ekonomis platform di bawah 600 kg.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan matriks seleksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang platform baja lebar 1,5×1,5 m di atas satu sel single-point kecil.</p>
  </details>
  <details>
  <summary><h3>B. Shear Beam dan Double-Ended Shear Beam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih sel balok geser untuk platform empat sel dan tangki proses berkapasitas menengah-besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sel balok geser untuk platform empat sel dan tangki proses berkapasitas menengah-besar.</p>
  <h4>Poin bahasan</h4><p><strong>Shear beam</strong> membaca regangan geser pada sudut ±45° di bagian web tipis balok. Desain ini sangat tahan beban samping ringan dan menjadi standar pada platform lantai 4 sel (<code>500 kg</code> hingga <code>5 ton/sel</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya geser vertikal diukur murni di web tengah sehingga tidak sensitif terhadap pergeseran titik tekan beberapa milimeter (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung beban total 4.000 kg dengan 4 sel. 2. Kapasitas per sel = <code>1.500–2.000 kg</code> agar margin aman terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Varian <strong>double-ended shear beam</strong> ditumpu di kedua ujung dan menerima beban di tengah, umum dipakai pada tangki besar dan jembatan timbang. Latihan: sebutkan perbedaan arah pemasangan beban pada single-ended vs double-ended shear beam.</p>
  <h4>Batas Cakupan</h4><p>Tipe paling populer di timbangan lantai pabrik.</p>
  <h4>Keterkaitan</h4><p>Diperkuat oleh mounting assembly Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasang baut kencang kaku di bawah ujung beban tanpa <em>load foot</em> atau sendi bola.</p>
  </details>
  <details>
  <summary><h3>C. S-Beam (S-Type) untuk Beban Tarik dan Hopper Gantung</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan sel berbentuk huruf S untuk mengukur gaya tarik, derek, maupun pengujian material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan sel berbentuk huruf S untuk mengukur gaya tarik, derek, maupun pengujian material.</p>
  <h4>Poin bahasan</h4><p><strong>S-beam</strong> dirancang menerima gaya tarik maupun tekan sepanjang sumbu ulir tengah atas–bawah. Bentuk S yang simetris memungkinkan pemakaian <em>rod end</em> atau <em>shackle</em> agar gaya selalu lurus sejajar sumbu.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan sendi bola (<em>rod end bearing</em>) menghilangkan momen tekuk parasit yang merusak linearitas sel (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang <em>rod end</em> di kedua lubang ulir. 2. Verifikasi sumbu gantung vertikal lurus. 3. Pastikan faktor keamanan tarik <code>≥ 1,5×</code> beban maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Hopper batching tepung yang digantung di tiga sudut memakai tiga S-beam untuk menghindari gangguan kotoran lantai di bawah mesin. Latihan: mengapa S-beam tidak cocok dipasang langsung menahan gaya miring tanpa sendi?</p>
  <h4>Batas Cakupan</h4><p>Pilihan utama untuk pengukuran gaya tarik.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada torsi reaktif Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan rantai atau kawat pengaman kaku sejajar S-beam sehingga menopang sebagian beban.</p>
  </details>
  <details>
  <summary><h3>D. Compression / Column Load Cell untuk Kapasitas Sangat Besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengulas sel silinder kompak berkapasitas puluhan hingga ratusan ton untuk silo dan jembatan timbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas sel silinder kompak berkapasitas puluhan hingga ratusan ton untuk silo dan jembatan timbang.</p>
  <h4>Poin bahasan</h4><p><strong>Compression/column (canister)</strong> memakai tabung atau kolom logam tegak berkapasitas besar (<code>10–500 ton</code>). Bentuk atasnya cembung (<em>rocker pin</em>) agar kembali tegak lurus sendiri saat dek mengalami pemuaian.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran aksial memanfaatkan rasio Poisson pada empat pasang gauge melingkar/tegak untuk akurasi tinggi pada beban berat (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dek jembatan 80 ton memakai 8 sel kolom × 30 ton. 2. Total kapasitas nominal = <code>240 ton</code> untuk menjaga ketahanan beban kejut gandar.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena sangat sensitif terhadap kemiringan, sel kolom wajib memakai <em>mounting kit</em> asli yang membatasi gaya horizontal dengan <em>bumper</em>. Latihan: apa dampak jika permukaan alas baja di bawah sel kolom miring 3°?</p>
  <h4>Batas Cakupan</h4><p>Standar untuk jembatan timbang dan silo berat.</p>
  <h4>Keterkaitan</h4><p>Dilanjutkan pada studi kasus Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai sel kolom polos tanpa pengaman <em>lift-off</em> pada silo luar ruang tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pancake / Low-Profile Load Cell untuk Uji Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal sel pipih berdiameter besar yang sangat kaku dan tahan momen untuk rig uji tekan/tarik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal sel pipih berdiameter besar yang sangat kaku dan tahan momen untuk rig uji tekan/tarik.</p>
  <h4>Poin bahasan</h4><p>Load cell <strong>pancake</strong> berprofil rendah, sangat kaku, dan memiliki cincin diafragma geser melingkar yang tahan beban samping serta kelelahan siklik tinggi. Ideal untuk <em>Universal Testing Machine</em> (UTM) dan press hidrolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan tinggi menekan defleksi penuh hingga di bawah <code>0,1 mm</code>, menjaga frekuensi alami tetap tinggi pada uji dinamis (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih kapasitas pancake 2 arah (tarik/tekan) sesuai gaya uji. 2. Pasang pada permukaan rata tergerinda. 3. Kencangkan seluruh baut flens merata.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin uji kursi atau pegas otomotif memakai pancake <em>fatigue-rated</em> agar tahan jutaan siklus tanpa retak lelah. Latihan: sebutkan alasan memilih pancake dibanding S-beam pada ruang tekan sangat sempit.</p>
  <h4>Batas Cakupan</h4><p>Solusi ruang sempit dan beban dinamis siklik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan fatigue Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang pancake pada permukaan baja kasar tidak rata sehingga menimbulkan tekuk awal saat dibaut.</p>
  </details>
  <details>
  <summary><h3>F. Pengujian Karakteristik Eksentrisitas Sudut Platform</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memverifikasi batas deviasi pembacaan saat beban ditempatkan di keempat sudut platform.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas deviasi pembacaan saat beban ditempatkan di keempat sudut platform.</p>
  <h4>Poin bahasan</h4><p>Uji sudut memastikan beban tidak berubah nilainya ketika berpindah posisi di atas meja. Kesalahan sudut besar menandakan kesalahan ukuran platform, dudukan miring, atau sel tunggal yang melengkung.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar OIML menguji beban <code>1/3 E_max</code> di titik tengah serta empat kuadran sudut dalam pita toleransi MPE (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nolkan timbangan. 2. Taruh beban uji 100 kg di tengah lalu sudut 1–4. 3. Catat selisih maksimum (target ≤ <code>±1 e</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu sudut meleset jauh lebih besar dari tiga sudut lainnya pada platform 4 sel, periksa sel tersebut dari kotoran atau kerusakan kabel. Latihan: mengapa uji sudut selalu dilakukan sebelum penyetelan akhir span?</p>
  <h4>Batas Cakupan</h4><p>Validasi praktis pemasangan platform.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan mekanis jenis sel.</p>
  <h4>Kesalahan umum</h4><p>Langsung melakukan kalibrasi span di tengah meja tanpa menguji keempat sudut terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pengondisi Sinyal, Amplifier, dan Junction Box</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyatuan sinyal multi-sel, penguatan tegangan mV ke 4–20 mA/digital, serta penyaringan derau listrik.</p>
  <details>
  <summary><h3>A. Kotak Penjumlah (Junction Box) dan Penyetelan Sudut Analog</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyatukan 4 hingga 8 load cell paralel sekaligus menyamakan sensitivitas antar sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan 4 hingga 8 load cell paralel sekaligus menyamakan sensitivitas antar sudut.</p>
  <h4>Poin bahasan</h4><p>Karena sensitivitas tiap sel tidak 100% identik (misal <code>2,001</code> vs <code>1,998 mV/V</code>), <strong>junction box</strong> menyediakan potensiometer <em>trimpot</em> di tiap saluran untuk menyeimbangkan keluaran sudut (<em>corner trimming</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk N sel paralel identik, impedansi efektif <code>R_eff = R_sel / N</code> (contoh 4×350 Ω → <code>87,5 Ω</code>) (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Set seluruh trimpot ke posisi tengah. 2. Letakkan beban uji di tiap sudut. 3. Putar trimpot sudut yang menyimpang hingga semua sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Kotak penjumlah luar ruang wajib ber-rating <code>IP65–IP68</code> dengan <em>desiccant</em> agar kelembapan tidak menyebabkan angka melayang hebat. Latihan: mengapa pemakaian 4 sel paralel menaikkan arus keluaran daya eksitasi 4× lipat?</p>
  <h4>Batas Cakupan</h4><p>Komponen kunci timbangan lantai analog.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan versi digital Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memutar trimpot junction box berkali-kali untuk mengompensasi kerikil yang masih mengganjal di bawah meja.</p>
  </details>
  <details>
  <summary><h3>B. Penguat Instrumentasi, CMRR, dan Penguatan Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menguatkan sinyal milivolt lemah menjadi tegangan 0–10 V atau arus 4–20 mA tanpa ikut memperkuat derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguatkan sinyal milivolt lemah menjadi tegangan 0–10 V atau arus 4–20 mA tanpa ikut memperkuat derau.</p>
  <h4>Poin bahasan</h4><p><strong>Instrumentation amplifier</strong> memiliki impedansi masukan sangat tinggi dan kemampuan menolak sinyal gangguan mode bersama (<strong>CMRR</strong>, idealnya <code>≥ 100 dB</code>) dari kabel motor atau lampu di dekatnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor penguatan <code>G = V_amp / V_fs</code>; contoh <code>20 mV → 10 V</code> membutuhkan <code>G = 500×</code> (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>V_fs = 2 mV/V × 10 V = 20 mV</code>. 2. Target <code>10 V</code> → <code>G = 500</code>. 3. Derau mode bersama <code>1 V</code> dengan CMRR <code>100 dB</code> (<code>10⁵</code>) ditekan jadi <code>10 µV</code> ekuivalen di masukan (<code>5 mV</code> di keluaran pada <code>G = 500</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih amplifier industri terisolasi mencegah gangguan ground loop saat disambung ke panel PLC pabrik. Latihan: berapa tegangan derau di sisi keluaran penguat (<code>G = 500</code>) jika CMRR hanya <code>60 dB</code> (<code>10³</code>) untuk derau <code>1 V</code>?</p>
  <h4>Batas Cakupan</h4><p>Inti elektronik pengkondisian sinyal analog.</p>
  <h4>Keterkaitan</h4><p>Menunjang integrasi PLC Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menarik kabel sinyal mV di dalam satu pipa conduit bersama kabel daya motor 3 fasa inverter.</p>
  </details>
  <details>
  <summary><h3>C. Transmisi Arus 4–20 mA versus Tegangan 0–10 V</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih standar transmisi analog yang paling kebal terhadap jatuh tegangan dan derau jarak jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih standar transmisi analog yang paling kebal terhadap jatuh tegangan dan derau jarak jauh.</p>
  <h4>Poin bahasan</h4><p>Sinyal <strong>4–20 mA</strong> mengalir dalam loop arus konstan sehingga kebal terhadap panjang kabel dan jatuh tegangan; selain itu, arus <code>0 mA</code> langsung menandakan kabel putus (<em>live zero</em>). Sinyal <strong>0–10 V</strong> hanya disarankan untuk jarak pendek dalam satu panel.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi loop 4–20 mA: <code>I = 4 + 16 × (W / E_max)</code>, dengan <code>W</code> berat terbaca (kg) (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>E_max = 1.000 kg</code>, berat aktual <code>250 kg</code>. 2. <code>I = 4 + 16 × 0,25 = 8,0 mA</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jarak 80 m dari silo ke ruang kontrol, 4–20 mA menjaga akurasi penuh sementara 0–10 V mudah meleset karena rugi kabel. Latihan: berapa nilai berat jika loop 4–20 mA membaca <code>14,0 mA</code> pada <code>E_max = 2.000 kg</code>?</p>
  <h4>Batas Cakupan</h4><p>Standar komunikasi analog pabrik.</p>
  <h4>Keterkaitan</h4><p>Dilanjutkan ke fieldbus digital Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu sumber daya tanpa isolasi untuk beberapa sinyal 0–10 V sehingga memicu <em>ground loop</em>.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Gross, Tare, Net, dan Auto-Zero Tracking</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan mode tampilan operasional indikator timbangan industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mode tampilan operasional indikator timbangan industri.</p>
  <h4>Poin bahasan</h4><p><strong>Gross</strong> adalah berat total (wadah + isi). <strong>Tare</strong> mengurangkan berat wadah kosong agar tampil berat isi murni (<strong>Net = Gross − Tare</strong>). <strong>Auto-zero tracking</strong> perlahan mengoreksi sisa debu ringan pada meja kosong.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan dasar: <code>W_net = W_gross − W_tare</code> (kg) (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Berat wadah kosong (tare) = <code>2,5 kg</code>. 2. Total isi + wadah (gross) = <code>22,5 kg</code>. 3. Layar menampilkan <code>Net = 20,0 kg</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Auto-zero tracking berbahaya pada pengisian cairan tetes demi tetes karena tetesan awal sangat lambat dapat dianggap <em>drift nol</em> dan dihapus otomatis. Latihan: kapan fitur auto-zero tracking wajib dimatikan?</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi dasar perangkat lunak indikator.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk checkweigher dan batching Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan auto-zero tracking aktif pada sistem penakaran tetes sangat lambat.</p>
  </details>
  <details>
  <summary><h3>E. Perisai Kabel (Shielding) dan Grounding Satu Sisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah arus gangguan tanah masuk ke kabel sinyal mV melalui teknik pembumian tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah arus gangguan tanah masuk ke kabel sinyal mV melalui teknik pembumian tepat.</p>
  <h4>Poin bahasan</h4><p>Gunakan kabel berpilin berpelindung (<strong>twisted shielded pair</strong>) untuk menolak medan magnetik (pilinan) dan medan listrik (pelindung foil/braid). Sambungkan perisai ke ground bersih <strong>hanya di satu sisi</strong> (umumnya panel indikator).</p>
  <h4>Definisi &amp; notasi</h4><p>Pembumian ganda pada dua titik berpotensi beda tegangan memicu arus <em>ground loop</em> <code>I = ΔV / R_shield</code> (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kupas perisai di sisi load cell dan isolasi rapi. 2. Sambung perisai di sisi panel ke terminal <em>earth/shield</em>. 3. Pisahkan jalur kabel minimal 30 cm dari kabel daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyambung perisai di kedua ujung (tangki dan panel) saat mesin las atau inverter bekerja sering menciptakan angka melompat puluhan kilogram. Latihan: sebutkan manfaat memutus jarak jalur kabel sinyal dan kabel motor.</p>
  <h4>Batas Cakupan</h4><p>Praktik instalasi elektrikal bebas derau.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus pengondisian sinyal analog.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan kabel shield sinyal dengan terminal ground daya motor VFD.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Drift Suhu, Pengaruh Lingkungan, dan Kompensasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana perubahan temperatur merusak titik nol dan sensitivitas load cell serta cara kompensasinya.</p>
  <details>
  <summary><h3>A. Temperature Effect on Zero (TC0) dan Span (TCS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung pergeseran pembacaan nol dan penguatan akibat perubahan suhu lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran pembacaan nol dan penguatan akibat perubahan suhu lingkungan.</p>
  <h4>Poin bahasan</h4><p>Temperatur menggeser keluaran tanpa beban (<strong>TC0</strong>, <code>%FS/10 °C</code>) sekaligus mengubah modulus Young logam (<strong>TCS</strong>, <code>%Reading/10 °C</code>). Kedua angka selalu tertera di lembar data.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran nol <code>ΔW_0 = TC0 × (ΔT / 10) × E_max</code>, dengan <code>ΔT</code> perubahan suhu (°C) (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>E_max = 1.000 kg</code>, <code>TC0 = 0,02% FS/10 °C</code>, suhu naik <code>20 °C</code>. 2. <code>ΔW_0 = 0,02% × 2 × 1.000 = 0,4 kg</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jembatan timbang luar ruang yang mengalami perubahan 25 °C antara pagi dan siang, efek TC0 dan TCS harus dikendalikan oleh kompensasi pabrik. Latihan: hitung error span saat membaca <code>500 kg</code> jika <code>TCS = 0,015%/10 °C</code> dan <code>ΔT = 30 °C</code>.</p>
  <h4>Batas Cakupan</h4><p>Dasar anggaran ketidakpastian Bab 15.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metrik akurasi Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Melakukan kalibrasi di pagi dingin lalu menganggap pembacaan pasti identik di siang terik.</p>
  </details>
  <details>
  <summary><h3>B. Resistor Kompensasi Modulus di Dalam Jembatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami peran resistor nikel peka suhu di dalam bodi load cell untuk menstabilkan span.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran resistor nikel peka suhu di dalam bodi load cell untuk menstabilkan span.</p>
  <h4>Poin bahasan</h4><p>Ketika suhu naik, logam pegas menjadi sedikit lebih lunak (modulus Young turun ≈ <code>2–3%</code> per 100 °C). Pabrikan memasang resistor kawat peka suhu seri pada jalur eksitasi agar tegangan efektif jembatan ikut turun mengimbanginya.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistor <code>R_mod</code> (koefisien suhu positif) menurunkan <code>V_bridge</code> tepat sebesar kenaikan sensitivitas logam <code>ΔE/E</code> (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Suhu naik → logam melunak (<code>S</code> naik). 2. <code>R_mod</code> naik → tegangan ke jembatan turun proporsional. 3. Keluaran <code>mV</code> tetap stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena setiap sel dikompensasi satu per satu di ruang oven kalibrasi, jangan pernah membongkar pelapis kedap air untuk mengubah resistor internal. Latihan: mengapa load cell kelas tinggi memiliki rentang suhu kompensasi sempit (misal -10 s.d. +40 °C)?</p>
  <h4>Batas Cakupan</h4><p>Mekanisme koreksi suhu internal pasif.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira rentang suhu operasi (<code>−30 s.d. +70 °C</code>) sama dengan rentang suhu terkompensasi (<code>−10 s.d. +40 °C</code>).</p>
  </details>
  <details>
  <summary><h3>C. Pemuaian Termal Struktur Tangki dan Pipa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan timbulnya beban samping semu akibat perbedaan muai antara rangka panas dan lantai beton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan timbulnya beban samping semu akibat perbedaan muai antara rangka panas dan lantai beton.</p>
  <h4>Poin bahasan</h4><p>Pada tangki cairan panas, rangka baja memuai mendatar beberapa milimeter. Jika kaki load cell diikat kaku tanpa dudukan geser (<em>self-aligning</em>), gaya dorong termal masuk ke bodi sel sebagai error besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi linier <code>ΔL = α × L × ΔT</code>, dengan <code>α_baja ≈ 12×10⁻⁶ /°C</code> (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Diameter tangki <code>L = 3,0 m</code>, suhu naik <code>ΔT = 60 °C</code>. 2. <code>ΔL = 12×10⁻⁶ × 3.000 × 60 = 2,16 mm</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pergeseran 2,16 mm sudah cukup untuk menekuk sel balok geser dan merusak akurasi hingga puluhan kilogram tanpa mounting assembly yang tepat. Latihan: hitung pemuaian pipa baja panjang <code>12 m</code> pada <code>ΔT = 30 °C</code>.</p>
  <h4>Batas Cakupan</h4><p>Jembatan menuju perangkat mounting Bab 13.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada jembatan timbang Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyangga tangki air panas 90 °C langsung menggunakan baut rigid tanpa <em>ball-cup</em> atau <em>rocker pin</em>.</p>
  </details>
  <details>
  <summary><h3>D. Gradien Termal Lokal dan Sumber Panas Asimetris</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menangani kesalahan akibat sinar matahari langsung atau uap boiler yang hanya memanasi satu sisi sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani kesalahan akibat sinar matahari langsung atau uap boiler yang hanya memanasi satu sisi sel.</p>
  <h4>Poin bahasan</h4><p>Kompensasi jembatan Wheatstone bekerja sempurna bila keempat lengan berada pada suhu <strong>seragam</strong>. Jika satu sisi bodi sel tersinari matahari terik atau terhembus udara AC, keseimbangan jembatan pecah sementara.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan suhu lokal <code>ΔT_lokal</code> memicu regangan diferensial langsung tanpa saling hapus di jembatan (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang pelindung panas (<em>sun/heat shield</em>) baja tahan karat. 2. Jaga jarak aman dari pipa uap telanjang. 3. Hindari hembusan kipas langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu sisi timbangan hopper yang terkena hembusan kipas pendingin motor menyebabkan angka bergeser perlahan 2–3 kg setiap kali motor menyala. Latihan: sebutkan dua cara ekonomis melindungi sel luar ruang dari radiasi matahari langsung.</p>
  <h4>Batas Cakupan</h4><p>Praktik pengendalian suhu lokal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aplikasi luar ruang Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan satu sel menghadap sinar matahari sementara tiga sel lainnya teduh di bawah atap.</p>
  </details>
  <details>
  <summary><h3>E. Efek Kelembapan, Kondensasi, dan Kode Uji OIML</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga kestabilan isolasi elektrikal strain gauge di lingkungan lembap dan area cuci bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga kestabilan isolasi elektrikal strain gauge di lingkungan lembap dan area cuci bertekanan.</p>
  <h4>Poin bahasan</h4><p>Masuknya uap air menurunkan resistansi isolasi perekat foil dan memicu <em>drift</em> liar. Standar OIML membedakan kode <strong>NH</strong> (kering), <strong>CH</strong> (<em>cyclic humidity</em> — lembap siklik), dan <strong>SH</strong> (<em>steady humidity</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi isolasi sehat wajib <code>&gt; 2.000 MΩ</code> pada tegangan uji rendah (50 VDC) antara kabel jembatan dan bodi logam (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih kode <code>CH</code> dan rating <code>IP68/IP69K</code> untuk area luar ruang/makanan. 2. Buat <em>drip loop</em> pada kabel sebelum masuk gland. 3. Cek segel tiap 6 bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Air yang merayap melalui ujung kabel terbuka (<em>wicking</em>) tetap bisa merusak sel bersegel las sekalipun jika junction box kemasukan air. Latihan: mengapa lubang <em>drip loop</em> sederhana sangat efektif mencegah air masuk ke kotak penjumlah?</p>
  <h4>Batas Cakupan</h4><p>Perlindungan keandalan jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan Bab 10 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang load cell kode <code>NH</code> di ruang cuci pabrik pengolahan ikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Aplikasi Timbangan: Platform, Crane Scale, dan Checkweigher</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konfigurasi tipikal load cell pada empat aplikasi industri yang paling sering ditemui.</p>
  <details>
  <summary><h3>A. Timbangan Platform Industri (Bench dan Floor Scale)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang penempatan sel, kekakuan rangka, dan proteksi mekanis untuk penimbangan barang sehari-hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penempatan sel, kekakuan rangka, dan proteksi mekanis untuk penimbangan barang sehari-hari.</p>
  <h4>Poin bahasan</h4><p>Timbangan meja (<em>bench</em>) umumnya memakai <strong>1 sel single-point</strong>, sedangkan timbangan lantai (<em>floor</em>) 1×1 m hingga 2×2 m memakai <strong>4 sel shear beam</strong> dengan kaki penyangga rata yang dapat disetel ketinggiannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban tiap sel <code>F_sel = (DL + LL) / 4</code> pada distribusi merata; kapasitas per sel dipilih <code>≥ 1,25 × F_sel_max</code> (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beban maksimum 1.200 kg + rangka 200 kg = 1.400 kg. 2. Per sel rata-rata 350 kg; pilih 4× sel <code>500 kg</code> atau <code>1.000 kg</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Lantai beton tidak rata menyebabkan tiga sel memikul berat sementara satu sel menggantung (<em>soft foot</em>), membuat sudut bacaan kacau. Latihan: mengapa rangka platform wajib kaku agar tidak melendut saat forklift lewat?</p>
  <h4>Batas Cakupan</h4><p>Penerapan dasar Bab 4 dan Bab 5.</p>
  <h4>Keterkaitan</h4><p>Diperluas ke jembatan timbang Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan timbangan lantai di atas lantai miring tanpa menyetel keempat kaki perata (<em>leveling feet</em>).</p>
  </details>
  <details>
  <summary><h3>B. Crane Scale dan Timbangan Gantung</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur beban di kait derek dengan mempertimbangkan keamanan tarik dan goyangan dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur beban di kait derek dengan mempertimbangkan keamanan tarik dan goyangan dinamis.</p>
  <h4>Poin bahasan</h4><p><strong>Crane scale</strong> menggantungkan beban pada satu <strong>S-beam</strong> atau sel tarik khusus berpelindung baja. Karena beban bisa terayun atau menyentak saat derek mengangkat, faktor keamanan mekanis dibuat tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan struktural minimum kait dan pin gantung umumnya <code>4×–5×</code> beban kerja aman (<em>Safe Working Load</em>) (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beban angkat maksimum <code>2.000 kg</code>. 2. Pilih sel dan belenggu (<em>shackle</em>) dengan rating SWL ≥ 2.000 kg dan ultimate load ≥ 10 ton.</p>
  <h4>Contoh &amp; latihan</h4><p>Ayunan beban saat derek berhenti menghasilkan puncak gaya ekstra; indikator crane scale memakai filter <em>peak/hold</em> atau peredam digital. Latihan: sebutkan alasan crane scale wajib dilengkapi pengunci kait (<em>safety latch</em>).</p>
  <h4>Batas Cakupan</h4><p>Keselamatan pengangkatan industri berat.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan overload Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai load cell timbangan biasa tanpa rating beban tarik pengangkatan pada kait derek.</p>
  </details>
  <details>
  <summary><h3>C. Checkweigher Otomatis pada Jalur Konveyor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menilai berat ratusan kemasan per menit sambil memisahkan produk kurang atau lebih timbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai berat ratusan kemasan per menit sambil memisahkan produk kurang atau lebih timbang.</p>
  <h4>Poin bahasan</h4><p><strong>Checkweigher</strong> menyambungkan konveyor timbang ringan di atas load cell cepat (atau <em>EMFR</em>) dengan sensor fotolistrik pemicu dan lengan penolak (<em>rejector</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan kapasitas sel checkweigher memperhatikan berat mati konveyor ringan ditambah berat paket maksimum dan faktor kejut (<code>1,5×–2,0×</code>) (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rangka sabuk timbang <code>1,8 kg</code> + paket <code>0,5 kg</code> = <code>2,3 kg</code>. 2. Pilih sel presisi cepat <code>5 kg</code> (atau <em>EMFR</em>) untuk margin aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengganti kemasan ke kotak lebih panjang, kecepatan sabuk harus dikurangi agar paket sempat terukur penuh sebelum meninggalkan meja. Latihan: mengapa rangka konveyor timbang checkweigher selalu dirancang berbahan aluminium ringan nan kaku?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan sistem penimbangan dinamis.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Bab 11 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan kipas angin ruang produksi mengarah langsung ke meja checkweigher berketelitian gram.</p>
  </details>
  <details>
  <summary><h3>D. Timbangan Hopper dan Batching Silo</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengontrol penakaran resep bahan baku cair maupun bubuk secara otomatis dari sinyal berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengontrol penakaran resep bahan baku cair maupun bubuk secara otomatis dari sinyal berat.</p>
  <h4>Poin bahasan</h4><p>Tangki timbang atau <em>hopper</em> menopang seluruh beban isi di atas 3 atau 4 load cell. Karena tangki berbentuk silinder, penggunaan <strong>3 sel simetris 120°</strong> menjamin ketiga titik selalu menapak bidang rata tanpa <em>soft foot</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan gaya 3 titik selalu statis tertentu (<em>statically determinate</em>) sehingga bebas risiko satu kaki menggantung (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tiga kaki simetris pada tangki 3.000 kg (kosong 600 kg). 2. Beban per sel = <code>1.200 kg</code>; pilih 3× sel <code>2.000 kg</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan pipa fleksibel (<em>bellows</em>) pada saluran masuk/keluar tangki wajib agar berat isi tidak tertahan oleh kekakuan pipa baja. Latihan: kapan sistem 4 sel lebih dipilih dibanding 3 sel pada tangki besar?</p>
  <h4>Batas Cakupan</h4><p>Aplikasi otomasi proses industri.</p>
  <h4>Keterkaitan</h4><p>Dilanjutkan ke sambungan pipa fleksibel Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyambung pipa baja vertikal kaku tepat di leher tangki penimbang.</p>
  </details>
  <details>
  <summary><h3>E. Force Measurement Rig untuk Uji Kualitas Produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur gaya tekan tombol, tarikan kabel, atau kuat cabut konektor secara berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur gaya tekan tombol, tarikan kabel, atau kuat cabut konektor secara berulang.</p>
  <h4>Poin bahasan</h4><p><strong>Force rig</strong> menggunakan load cell dua arah (S-beam atau pancake) di atas meja uji berpenggerak sekrup bola atau pneumatik untuk merekam gaya puncak (<em>peak force</em>) saat produk diuji.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pencuplikan ADC harus cukup tinggi (<code>≥ 500–1.000 SPS</code>) agar puncak gaya sesaat saat sampel patah tidak terlewat (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji cabut terminal kabel dengan target gaya <code>50 N</code>. 2. Pilih sel <code>100 N</code> dengan sampling <code>1.000 Hz</code> dan mode <em>Peak Hold</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Memakai indikator timbangan lambat (<code>10 Hz</code>) pada uji patah getas sering mencatat nilai puncak 20–30% lebih rendah dari sebenarnya. Latihan: sebutkan manfaat menggabungkan kurva gaya dan sensor perpindahan pada rig uji pegas.</p>
  <h4>Batas Cakupan</h4><p>Jembatan menuju rig UTM Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menunjang evaluasi fatigue Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menguji gaya cabut kecil <code>5 N</code> memakai load cell kapasitas <code>500 N</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengukuran Torsi: Shaft Torque Meter dan Torsi Reaktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengukuran momen puntir baik pada poros berputar maupun stator diam.</p>
  <details>
  <summary><h3>A. Penempatan Strain Gauge 45° pada Poros Puntir</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memaksimalkan sensitivitas geser puntir murni sambil menolak gangguan lentur dan tarikan aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memaksimalkan sensitivitas geser puntir murni sambil menolak gangguan lentur dan tarikan aksial.</p>
  <h4>Poin bahasan</h4><p>Puntiran murni menciptakan tegangan tarik dan tekan utama pada sudut <strong>±45°</strong> terhadap sumbu poros. Memasang empat gauge pada sudut ±45° membentuk jembatan penuh berkepekaan 4× lipat.</p>
  <h4>Definisi &amp; notasi</h4><p>Regangan normal utama pada sudut ±45° di permukaan poros pejal diameter <code>d</code>: <code>ε_45 = γ / 2 = (8 × T) / (π × d³ × G)</code>, dengan <code>γ</code> regangan geser (rad) dan <code>G</code> modulus geser (Pa) (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Poros baja <code>G = 80 GPa</code>, <code>d = 0,04 m</code>, <code>T = 200 N·m</code>. 2. Hitung <code>ε_45 = (8 × 200) / (π × 6,4×10⁻⁵ × 80×10⁹) ≈ 99,5 µε</code> per gauge.</p>
  <h4>Contoh &amp; latihan</h4><p>Semakin besar diameter poros untuk torsi yang sama, semakin kecil regangan yang timbul (sebanding <code>1/d³</code>), sehingga sensor torsi presisi sering memiliki bagian tengah yang diperkecil. Latihan: apa akibatnya jika satu gauge melenceng dari sudut 45°?</p>
  <h4>Batas Cakupan</h4><p>Fisika dasar transduser torsi poros.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan gauge sejajar sumbu poros (0°) untuk mengukur torsi murni.</p>
  </details>
  <details>
  <summary><h3>B. Slip-Ring versus Telemetri Nirkabel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih teknik penyaluran eksitasi dan sinyal jembatan dari poros berputar ke instrumen diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknik penyaluran eksitasi dan sinyal jembatan dari poros berputar ke instrumen diam.</p>
  <h4>Poin bahasan</h4><p><strong>Slip-ring</strong> memakai cincin logam dan sikat geser (ekonomis, kecepatan sedang, perlu perawatan sikat). <strong>Telemetri nirkabel/induktif</strong> menyalurkan daya tanpa kontak dan mengirim data digital (tahan RPM tinggi dan bebas aus).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas praktis slip-ring konvensional sekitar <code>3.000–5.000 RPM</code> sebelum derau gesekan dan panas sikat naik drastis (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji gearbox <code>1.000 RPM</code> → slip-ring masih ekonomis. 2. Uji turbo/spindle <code>15.000 RPM</code> → wajib telemetri nirkabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Telemetri digital juga kebal terhadap percikan oli di ruang uji mesin otomotif. Latihan: sebutkan dua keuntungan perawatan sistem telemetri dibanding slip-ring.</p>
  <h4>Batas Cakupan</h4><p>Pilihan teknologi transmisi putar.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada dinamometer Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai slip-ring kecepatan rendah pada poros motor listrik 12.000 RPM.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Torsi Reaktif dengan Cradle Dynamometer</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur torsi motor tanpa sensor berputar dengan menimbang gaya pada lengan rangka stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur torsi motor tanpa sensor berputar dengan menimbang gaya pada lengan rangka stator.</p>
  <h4>Poin bahasan</h4><p>Torsi reaksi pada rangka stator motor yang ditumpu bantalan ayun sama besar dan berlawanan arah dengan torsi poros. Sebuah lengan sepanjang <code>r</code> yang menekan load cell S-beam statis langsung membaca torsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi reaktif <code>T = F × r</code> (N·m); contoh <code>r = 0,5 m</code> dan <code>F = 100 N</code> menghasilkan <code>T = 50 N·m</code> (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur panjang efektif lengan <code>r = 0,4 m</code>. 2. Nolkan beban awal berat lengan (<em>tare</em>). 3. Baca <code>F = 75 N</code> → <code>T = 30 N·m</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem torsi reaktif menghilangkan kebutuhan kopling presisi ganda dan perawatan sikat putar pada uji motor industri kecil-menengah. Latihan: mengapa load cell pada lengan reaktif harus dipasang memakai sendi tarik tegak lurus?</p>
  <h4>Batas Cakupan</h4><p>Alternatif ekonomis pengukuran torsi.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan Bab 1 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa melakukan <em>tare</em> terhadap berat lengan baja sebelum mencatat torsi skala kecil.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Daya Mekanis Poros dari Torsi dan RPM</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengubah bacaan torsi dan kecepatan putar menjadi daya mekanis aktual dalam watt atau kilowatt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah bacaan torsi dan kecepatan putar menjadi daya mekanis aktual dalam watt atau kilowatt.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan torsi <code>T</code> dari torque meter dengan kecepatan putar <code>N</code> (RPM) dari tachometer atau encoder langsung memberi daya mekanis poros untuk menghitung efisiensi motor dan gearbox.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya poros <code>P = T × ω = (2π × N × T) / 60</code>, dengan <code>P</code> (W), <code>T</code> (N·m), dan <code>N</code> (RPM) (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>T = 19,1 N·m</code>, <code>N = 1.500 RPM</code>. 2. <code>P = (2π × 1.500 × 19,1) / 60 ≈ 3.000 W</code> (<code>3,0 kW</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Membandingkan daya mekanis keluaran (<code>3,0 kW</code>) terhadap daya listrik masukan (<code>3,5 kW</code>) langsung memberi efisiensi motor <code>85,7%</code>. Latihan: hitung daya poros jika <code>T = 40 N·m</code> pada <code>3.000 RPM</code>.</p>
  <h4>Batas Cakupan</h4><p>Output utama pengujian dinamometer.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada studi kasus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai <code>N</code> dalam RPM langsung ke rumus <code>P = T × N</code> tanpa dibagi konstanta <code>60/2π</code>.</p>
  </details>
  <details>
  <summary><h3>E. Kopling Fleksibel Ganda dan Penyelarasan Poros</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah gaya lentur atau geser poros mengotori hasil pembacaan sensor torsi <em>in-line</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah gaya lentur atau geser poros mengotori hasil pembacaan sensor torsi <em>in-line</em>.</p>
  <h4>Poin bahasan</h4><p>Sensor torsi <em>in-line</em> berputar harus diapit dua kopling fleksibel bebas kelonggaran (<em>zero-backlash disc/bellows coupling</em>) agar sedikit ketidaksejajaran sudut dan paralel tidak berubah menjadi beban parasit.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyelarasan awal (<em>alignment</em>) umumnya dibatasi <code>&lt; 0,05 mm</code> paralel dan <code>&lt; 0,1°</code> sudut sebelum uji beban (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang dial indicator pada poros. 2. Setel <em>shim</em> kaki motor hingga simpangan di bawah batas. 3. Kencangkan baut kopling sesuai torsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kopling karet biasa yang memiliki kelonggaran (<em>backlash</em>) mengaburkan bacaan torsi bolak-balik dan mempercepat getaran resonansi. Latihan: sebutkan mengapa <em>double-flex coupling</em> lebih baik daripada <em>single-flex</em> pada torque meter?</p>
  <h4>Batas Cakupan</h4><p>Kunci keakuratan instalasi poros.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13 tentang beban samping.</p>
  <h4>Kesalahan umum</h4><p>Membaut sensor torsi putar secara kaku langsung di antara dua poros tanpa kopling fleksibel.</p>
  </details>
  <details>
  <summary><h3>F. Kompensasi Beban Aksial dan Bending pada Sensor Torsi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan bagaimana jembatan 45° menolak regangan bukan puntir pada poros industri nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana jembatan 45° menolak regangan bukan puntir pada poros industri nyata.</p>
  <h4>Poin bahasan</h4><p>Bila poros mendapat tarikan lurus (aksial), keempat gauge sudut 45° memanjang identik sehingga rasio jembatan tidak berubah. Bila poros melengkung, pasangan sisi atas dan bawah saling meniadakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Penolakan beban parasit (<em>crosstalk</em>) sensor torsi berkualitas umumnya ditekan hingga <code>&lt; 0,1%–0,2% FS</code> (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri gaya aksial murni tanpa puntiran. 2. Pastikan pergeseran bacaan torsi di bawah <code>0,2% FS</code>. 3. Catat bila melampaui batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kualitas pemasangan dan presisi sudut foil saat pabrikasi menentukan seberapa baik penolakan crosstalk tercapai. Latihan: mengapa beban aksial murni bisa terbaca sebagai torsi bila sudut gauge melenceng?</p>
  <h4>Batas Cakupan</h4><p>Verifikasi kualitas sensor multiaxial.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan teori torsi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas beban aksial maksimum sensor torsi saat menguji pompa sentrifugal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kalibrasi Lapangan, Verifikasi, dan Penanganan Error</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun langkah kalibrasi praktis menggunakan anak timbang standar serta pelacakan gejala gangguan lapangan.</p>
  <details>
  <summary><h3>A. Prosedur Kalibrasi Zero, Span, dan Linearitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melakukan penyesuaian titik nol dan faktor penguatan secara tertelusur memakai anak timbang standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan penyesuaian titik nol dan faktor penguatan secara tertelusur memakai anak timbang standar.</p>
  <h4>Poin bahasan</h4><p>Kalibrasi dasar menetapkan dua titik acuan: <strong>Zero</strong> (platform kosong) dan <strong>Span</strong> (beban uji standar, idealnya <code>50%–100% E_max</code>), dilanjutkan verifikasi titik tengah untuk memeriksa linearitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio koreksi span: <code>k_span = W_standar / W_terbaca</code>, dengan selisih sisa ditargetkan <code>≤ MPE</code> sistem (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bersihkan platform dan jalankan <em>Zero</em>. 2. Naikkan anak timbang 500 kg. 3. Jalankan <em>Span</em>. 4. Cek kembali titik 0 kg, 250 kg, dan 500 kg.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi hanya memakai satu beban kecil 10 kg untuk timbangan 1.000 kg berisiko memperbesar error puluhan kali lipat di ujung skala penuh. Latihan: mengapa beban uji dianjurkan di atas 50% E_max?</p>
  <h4>Batas Cakupan</h4><p>Prosedur baku komisioning awal.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan audit berkala Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyetel <em>Span</em> menggunakan karung bahan baku yang beratnya hanya diperkirakan saja.</p>
  </details>
  <details>
  <summary><h3>B. Metode Kalibrasi Substitusi untuk Kapasitas Sangat Besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengkalibrasi silo atau jembatan timbang 60 ton ketika anak timbang standar terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkalibrasi silo atau jembatan timbang 60 ton ketika anak timbang standar terbatas.</p>
  <h4>Poin bahasan</h4><p>Saat anak timbang tersertifikasi hanya tersedia 10 ton untuk jembatan 60 ton, digunakan <strong>metode substitusi</strong>: ukur 10 ton anak timbang, turunkan lalu ganti dengan material/truk sampai terbaca sama, kemudian naikkan kembali 10 ton di atasnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah ini membangun rentang uji bertahap hingga mendekati kapasitas penuh dengan mencatat ketidakpastian kumulatif (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Naikkan 10 t standar → catat. 2. Turunkan, ganti dengan beban truk <code>10 t</code> persis. 3. Tambah 10 t standar → uji <code>20 t</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan substitusi menghemat biaya sewa ratusan ton anak timbang tanpa mengorbankan verifikasi di titik beban atas. Latihan: sebutkan syarat utama beban substitusi (seperti truk berisi pasir) selama pengujian.</p>
  <h4>Batas Cakupan</h4><p>Teknik praktis kalibrasi kapasitas besar.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada jembatan timbang Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai cairan mudah menguap atau pasir basah tanpa memastikan berat beban substitusi tetap stabil.</p>
  </details>
  <details>
  <summary><h3>C. Shunt Calibration (Kalibrasi Elektrikal Cepat)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memverifikasi penguatan amplifier dan jalur kabel menggunakan resistor paralel terukur tanpa beban fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi penguatan amplifier dan jalur kabel menggunakan resistor paralel terukur tanpa beban fisik.</p>
  <h4>Poin bahasan</h4><p><strong>Shunt calibration</strong> menghubungkan resistor presisi besar (misal <code>100 kΩ</code>) paralel ke salah satu lengan jembatan untuk mensimulasikan perubahan resistansi <code>ΔR</code> dan keluaran mV yang diketahui pasti.</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan resistansi efektif <code>ΔR / R = −R / (R + R_shunt)</code> (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jembatan <code>R = 350 Ω</code>, <code>R_shunt = 100 kΩ</code> → <code>ΔR/R ≈ −0,3488%</code>. 2. Keluaran 1 lengan shunt: <code>V_out/V_ex = (1/4)|ΔR/R| = 0,872 mV/V</code>. 3. Untuk sel <code>2,0 mV/V</code> setara <strong><code>43,6%</code></strong> E_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Metode ini cepat memvalidasi amplifier dan kabel sebelum proses uji laboratorium, tetapi <strong>tidak</strong> menggantikan kalibrasi fisik anak timbang untuk mengecek kerusakan mekanis sel. Latihan: apa yang tidak dapat dideteksi oleh shunt calibration?</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan cepat kesehatan jalur elektronik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan shunt calibration sebagai pengganti sah sertifikat kalibrasi anak timbang resmi.</p>
  </details>
  <details>
  <summary><h3>D. Diagnosis Gejala Umum: Drift, Sudut Beda, dan Stuck</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan gejala lapangan ke akar penyebab mekanis, kelembapan, atau pengawatan kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan gejala lapangan ke akar penyebab mekanis, kelembapan, atau pengawatan kabel.</p>
  <h4>Poin bahasan</h4><p>Angka <strong>mengambang/drifting</strong> sering dipicu kelembapan di junction box/sel atau angin/panas lokal. <strong>Sudut berbeda</strong> menandakan kaki goyang (<em>soft foot</em>), kotoran terjepit, atau sel bengkok. <strong>Stuck</strong> menandakan kabel putus.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan pelacakan selalu dimulai dari pemeriksaan visual mekanis → cek listrik jembatan → cek indikator (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sorot celah bawah meja dengan senter. 2. Pastikan nol benda tersangkut. 3. Lepas kabel satu per satu dan ukur <code>R_in/R_out</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Timbangan lantai 1 ton yang meleset −120 kg hanya di sudut kanan ternyata disebabkan balok kayu tipis terselip di bawah plat sudut tersebut. Latihan: sebutkan kemungkinan penyebab angka melonjak liar hanya saat pengaduk dekat dinyalakan.</p>
  <h4>Batas Cakupan</h4><p>Alur pemecahan masalah sistematis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti indikator mahal sebelum memeriksa celah bawah platform dan kondisi kabel.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Kerusakan Akibat Pengelasan, Petir, dan Air</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melindungi jembatan Wheatstone dari lonjakan arus ratusan ampere saat perbaikan struktur logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi jembatan Wheatstone dari lonjakan arus ratusan ampere saat perbaikan struktur logam.</p>
  <h4>Poin bahasan</h4><p>Arus las listrik yang melintas di dalam bodi load cell langsung melelehkan jalur foil dalam sepersekian detik. Wajib pasang klem ground las tepat di sisi benda yang dilas atau lepas sel / pasang <em>dummy block</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Proteksi surja (<em>surge arrestor</em>) di junction box dan grounding terpusat melindungi jembatan luar ruang dari induksi petir (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lepas konektor sel sebelum las. 2. Pasang jumper tembaga besar memintas bodi sel. 3. Jepit klem ground sedekat mungkin dengan titik las.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proyek silo baru, seluruh sel asli baru dipasang setelah seluruh pekerjaan pengelasan struktur tuntas 100%. Latihan: mengapa menjepit klem massa las jauh di lantai berbahaya bagi keempat load cell?</p>
  <h4>Batas Cakupan</h4><p>Perlindungan keandalan jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Diperkuat oleh K3 Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengelas kaki rangka tangki saat load cell masih terpasang dan kabel masih terhubung ke indikator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Standar OIML R 60:2021 dan Klasifikasi Metrologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan klasifikasi akurasi, batasan error gabungan, dan penandaan resmi load cell berdasarkan OIML R 60:2021.</p>
  <details>
  <summary><h3>A. Kelas Akurasi A, B, C, dan D dalam OIML R 60:2021</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengelompokkan kelas akurasi load cell berdasarkan jumlah interval verifikasi maksimum (<code>n_LC</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan kelas akurasi load cell berdasarkan jumlah interval verifikasi maksimum (<code>n_LC</code>).</p>
  <h4>Poin bahasan</h4><p>OIML R 60:2021 membagi kelas akurasi <strong>A, B, C, dan D</strong>. Kelas <strong>C</strong> (umumnya C3 = 3.000 interval hingga C6 = 6.000 interval) menjadi standar industri dan perdagangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin tinggi <code>n_LC</code>, semakin sempit amplop kesalahan maksimum yang diizinkan (<em>Maximum Permissible Error</em>, MPE) (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sel kelas C3 berkapasitas <code>3.000 kg</code>. 2. Interval verifikasi <code>e = 3.000 / 3.000 = 1,0 kg</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jembatan timbang komersial memakai sertifikat OIML C3 atau C4 agar lolos tera ulang metrologi. Latihan: sebutkan perbedaan aplikasi antara kelas C3 dan D1.</p>
  <h4>Batas Cakupan</h4><p>Rujukan normatif spesifikasi pengadaan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1 tentang resolusi tampilan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kelas C3 berarti akurasi absolut ±3% dari kapasitas maksimum.</p>
  </details>
  <details>
  <summary><h3>B. Error Gabungan (Combined Error) dan Faktor Fraksi p_LC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menilai gabungan non-linearitas, histeresis, dan efek suhu terhadap amplop toleransi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai gabungan non-linearitas, histeresis, dan efek suhu terhadap amplop toleransi.</p>
  <h4>Poin bahasan</h4><p>Amplop toleransi OIML mengalikan MPE sistem dengan faktor pecahan <strong>p_LC</strong> (tipikal <code>0,7</code> untuk load cell agar tersisa margin bagi indikator dan mekanika).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas error gabungan sel dinyatakan sebagai <code>p_LC × MPE</code>; pada kelas C3 tipikal di dalam <code>±0,02%–0,03% FS</code> (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan kelas C3 dan <code>p_LC = 0,7</code>. 2. Ukur error naik-turun di −10 °C, +20 °C, +40 °C. 3. Pastikan semua titik tetap dalam amplop.</p>
  <h4>Contoh &amp; latihan</h4><p>Kurva <em>combined error</em> yang berada jauh di dalam amplop MPE menjamin margin keamanan produksi massal. Latihan: mengapa <code>p_LC</code> tidak ditetapkan <code>1,0</code> pada timbangan lengkap?</p>
  <h4>Batas Cakupan</h4><p>Evaluasi batas akurasi terpadu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metrik Bab 1 ke uji sertifikasi.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan langsung linearitas, histeresis, dan creep tanpa metode statistik RSS.</p>
  </details>
  <details>
  <summary><h3>C. Creep dan Minimum Dead Load Output Return (MDLOR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan pergeseran sinyal saat beban diam lama dengan kemampuan kembali ke nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pergeseran sinyal saat beban diam lama dengan kemampuan kembali ke nol.</p>
  <h4>Poin bahasan</h4><p><strong>Creep</strong> adalah perubahan keluaran sepanjang waktu ketika beban konstan dipertahankan (uji 30 menit). <strong>MDLOR</strong> mengukur selisih bacaan nol sebelum dan tepat setelah beban maksimum diangkat.</p>
  <h4>Definisi &amp; notasi</h4><p>OIML R 60:2021 membatasi perubahan creep 30 menit dan rentang 20–30 menit agar tidak melampaui fraksi ketat <code>e</code> (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri beban penuh selama 30 menit. 2. Catat deviasi tiap 5 menit. 3. Angkat beban dan catat selisih nol (<em>MDLOR</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Silo pengisian lambat sangat sensitif terhadap creep karena beban diam berjam-jam. Latihan: mengapa pembacaan nol MDLOR harus dicatat dalam waktu singkat usai beban dilepas?</p>
  <h4>Batas Cakupan</h4><p>Penilaian kestabilan jangka pendek beban statis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan suhu Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira perubahan angka silo setelah 4 jam penuh pasti akibat kebocoran katup.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitas Minimum E_min, v_min, dan Rasio Y</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan resolusi internal sel mencukupi pembagian skala indikator yang diinginkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan resolusi internal sel mencukupi pembagian skala indikator yang diinginkan.</p>
  <h4>Poin bahasan</h4><p><strong>v_min</strong> adalah interval verifikasi minimum yang mampu diukur akurat. <strong>Rasio Y</strong> (<code>= E_max / v_min</code>) memudahkan perbandingan cepat resolusi internal antar model sel.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kecocokan multi-sel: <code>v_min ≤ e × √N</code>, dengan <code>N</code> jumlah sel paralel (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Platform 4 sel (<code>N = 4</code>), interval diinginkan <code>e = 0,5 kg</code>. 2. Batas <code>v_min ≤ 0,5 × 2 = 1,0 kg</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih sel kapasitas terlalu besar menghasilkan <code>v_min</code> lebih besar dari batas <code>e</code> sehingga gagal verifikasi metrologi. Latihan: hitung <code>v_min</code> maksimum untuk 4 sel dengan <code>e = 0,2 kg</code>.</p>
  <h4>Batas Cakupan</h4><p>Pencocokan kapasitas sel dengan indikator.</p>
  <h4>Keterkaitan</h4><p>Menunjang matriks seleksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih sel 5× lebih besar dari kebutuhan tanpa mengecek batas <code>v_min</code>.</p>
  </details>
  <details>
  <summary><h3>E. Penandaan Fisik, Kode Kelembapan (NH/CH/SH), dan Sertifikat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memverifikasi kecocokan kode lingkungan dan nomor seri saat menerima kiriman unit baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kecocokan kode lingkungan dan nomor seri saat menerima kiriman unit baru.</p>
  <h4>Poin bahasan</h4><p>Label OIML memuat kelas, kapasitas, <code>v_min</code>, rasio <code>Y</code>, kode kelembapan (<strong>NH</strong> kering, <strong>CH</strong> lembap siklik, <strong>SH</strong> lembap stabil), serta rentang suhu terkompensasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemakaian sel kode <code>NH</code> di ruang cuci bertekanan melanggar batas sertifikat lingkungan metrologi (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baca label: <code>C3 | Emax 500 kg | Y=10000 | CH | IP68</code>. 2. Cocokkan nomor seri dengan lembar uji pabrik (<em>test certificate</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Pengecekan kode <code>CH</code> saat penerimaan barang mencegah kegagalan isolasi pada pabrik makanan basah. Latihan: apa makna nilai <code>Y = 10.000</code> pada label?</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan pengadaan instrumen resmi.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan perlindungan IP Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang sel kode <code>NH</code> di luar ruang tanpa atap pelindung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Respons Dinamis, Redaman, dan Peredaman Getaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perilaku load cell saat menerima beban cepat, konveyor berjalan, dan getaran lantai.</p>
  <details>
  <summary><h3>A. Model Massa–Pegas dan Frekuensi Alami Sistem Timbang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung frekuensi alami mekanis yang membatasi kecepatan penimbangan dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi alami mekanis yang membatasi kecepatan penimbangan dinamis.</p>
  <h4>Poin bahasan</h4><p>Elemen pegas load cell memiliki kekakuan tinggi <code>k</code> (defleksi penuh hanya <code>0,1–0,5 mm</code>). Bersama massa meja dan beban (<code>m</code>), terbentuk frekuensi alami <code>f_n</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan: <code>f_n = (1 / 2π) × √(k / m)</code>, sehingga beban makin berat selalu menurunkan <code>f_n</code> (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>k = 4,9×10⁶ N/m</code>, massa total <code>m = 20 kg</code>. 2. <code>f_n = (1 / 6,283) × √(245.000) ≈ 78,8 Hz</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Checkweigher cepat butuh <code>f_n</code> tinggi agar osilasi berhenti dalam hitungan milidetik. Latihan: apa dampak menebalkan pelat meja baja berlebihan terhadap <code>f_n</code>?</p>
  <h4>Batas Cakupan</h4><p>Analisis kecepatan respons mekanis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan checkweigher Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menambah beban mati meja baja berat tanpa menghitung penurunan frekuensi alami.</p>
  </details>
  <details>
  <summary><h3>B. Waktu Stabilisasi (Settling Time) dan Redaman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menilai lama waktu osilasi pasca-benturan benda sebelum angka masuk pita stabil ±2%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai lama waktu osilasi pasca-benturan benda sebelum angka masuk pita stabil ±2%.</p>
  <h4>Poin bahasan</h4><p>Logam pegas polos beredaman kecil (<code>ζ ≈ 0,01–0,05</code>), sehingga getaran benturan membutuhkan waktu lama untuk mereda tanpa peredam luar atau filter digital.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu settling orde dua <code>t_s ≈ 4 / (ζ × ω_n)</code> untuk pita toleransi 2% (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>ω_n = 2π × 50 = 314 rad/s</code>, <code>ζ = 0,05</code>. 2. <code>t_s ≈ 4 / (15,7) ≈ 0,255 s</code> (<code>255 ms</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin timbang farmasi sering menambah peredam fluida tipis atau elastomer terkendali agar settling lebih singkat. Latihan: mengapa redaman berlebihan (<code>ζ lebih dari 1</code>) justru memperlambat pembacaan?</p>
  <h4>Batas Cakupan</h4><p>Optimalisasi kecepatan siklus produksi.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke filter digital berikut.</p>
  <h4>Kesalahan umum</h4><p>Memasang bantalan karet lunak tebal di bawah meja checkweigher hingga mengayun lambat.</p>
  </details>
  <details>
  <summary><h3>C. Filter Digital: Low-Pass, Moving Average, dan Notch</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih algoritma penyaring sinyal yang menekan getaran mesin tanpa memperlambat siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih algoritma penyaring sinyal yang menekan getaran mesin tanpa memperlambat siklus.</p>
  <h4>Poin bahasan</h4><p><strong>Low-pass</strong> memangkas frekuensi di atas titik potong <code>f_c</code>. <strong>Moving average</strong> merata-ratakan <code>N</code> sampel terakhir. <strong>Notch</strong> memotong satu frekuensi sempit spesifik (misal dengungan 50 Hz atau motor 25 Hz).</p>
  <h4>Definisi &amp; notasi</h4><p>Filter anti-aliasing analog wajib dipasang sebelum ADC dengan titik potong di bawah <code>f_s / 2</code> (Nyquist) (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Laju sampling <code>400 Hz</code>, getaran motor <code>1.500 RPM</code> (<code>25 Hz</code>). 2. Pasang <em>notch filter</em> di <code>25 Hz</code> agar respons tetap gesit.</p>
  <h4>Contoh &amp; latihan</h4><p>Kombinasi notch 25 Hz + low-pass ringan memangkas jeda tampilan jauh lebih baik dibanding moving average panjang. Latihan: sebutkan dampak negatif moving average 100 titik pada pengisian otomatis.</p>
  <h4>Batas Cakupan</h4><p>Pemrosesan sinyal sistem timbang dinamis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengondisi sinyal Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang filter perangkat lunak ekstrem untuk menutupi baut meja yang longgar.</p>
  </details>
  <details>
  <summary><h3>D. Isolasi Getaran Lantai dan Rasio Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memutus jalur rambatan getaran dari kompresor, mesin pres, atau lalu lintas forklift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutus jalur rambatan getaran dari kompresor, mesin pres, atau lalu lintas forklift.</p>
  <h4>Poin bahasan</h4><p>Isolator getar baru efektif meredam gangguan ketika rasio frekuensi gangguan terhadap frekuensi alami dudukan melampaui <code>√2</code> (<code>≈ 1,41</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Transmisibilitas getaran turun di bawah 1 jika <code>f_gangguan / f_n lebih dari √2</code> (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gangguan lantai <code>20 Hz</code>. 2. Pilih dudukan isolator ber-<code>f_n ≈ 5 Hz</code> → rasio <code>4:1</code> (isolasi sangat efektif).</p>
  <h4>Contoh &amp; latihan</h4><p>Timbangan laboratorium diletakkan di atas blok granit berat dengan kaki elastomer terpisah dari rangka meja kerja. Latihan: mengapa menempelkan timbangan kecil langsung ke rangka konveyor besar memicu error?</p>
  <h4>Batas Cakupan</h4><p>Desain isolasi mekanis area kerja.</p>
  <h4>Keterkaitan</h4><p>Dilanjutkan ke mounting Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai karet tipis keras sebagai satu-satunya peredam untuk getaran rendah 10 Hz.</p>
  </details>
  <details>
  <summary><h3>E. Sinkronisasi Jendela Ukur pada Checkweigher</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengatur waktu mulai dan akhir pencuplikan saat paket sepenuhnya bebas sentuhan luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur waktu mulai dan akhir pencuplikan saat paket sepenuhnya bebas sentuhan luar.</p>
  <h4>Poin bahasan</h4><p>Sensor fotolistrik memicu timer tunda hingga paket lepas penuh dari sabuk pengumpan. Nilai berat dirata-ratakan hanya di dalam jendela bebas sentuhan tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang jendela bruto <code>t_ukur = (L_meja − L_paket) / v_sabuk</code> (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>L_meja = 0,5 m</code>, <code>L_paket = 0,2 m</code>, <code>v_sabuk = 1,0 m/s</code>. 2. Ruang bebas <code>0,3 m</code> → waktu <code>300 ms</code> sebelum dikurangi settling.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengganti kemasan lebih panjang, turunkan kecepatan sabuk agar jendela ukur bersih tidak habis oleh osilasi awal. Latihan: hitung waktu bruto bila <code>L_meja = 0,6 m</code>, <code>L_paket = 0,3 m</code>, <code>v_sabuk = 1,5 m/s</code>.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan timing akuisisi konveyor.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada studi kasus Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Merekam sampel berat sejak ujung depan kotak baru menyentuh tepi meja timbang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Arsitektur Load Cell Digital dan Integrasi PLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas transisi dari sinyal analog mV/V menuju load cell digital berprosesor internal dan komunikasi fieldbus.</p>
  <details>
  <summary><h3>A. Konversi ADC 24-Bit di Dalam Bodi Load Cell</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami keunggulan digitalisasi langsung di dalam sel bersegel las terhadap derau kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keunggulan digitalisasi langsung di dalam sel bersegel las terhadap derau kabel.</p>
  <h4>Poin bahasan</h4><p>Pada <strong>load cell digital</strong>, penguat, ADC 24-bit Sigma-Delta, dan sensor suhu tertanam di dalam bodi kedap air. Kabel panjang hanya membawa paket data digital tahan gangguan.</p>
  <h4>Definisi &amp; notasi</h4><p>ADC Sigma-Delta 24-bit menyediakan <code>2²⁴ ≈ 16,7 juta</code> cacahan internal dengan penolakan derau 50/60 Hz bawaan (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tarik kabel 100 m dari jembatan ke pos jaga. 2. Bandingkan analog mV (drop tegangan + derau) vs digital (data bit utuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Selain berat, sel digital melaporkan suhu lokal, tegangan jembatan, dan histori overload tiap unit. Latihan: sebutkan dua keuntungan perawatan sel digital pada jembatan luar ruang.</p>
  <h4>Batas Cakupan</h4><p>Evolusi arsitektur transmisi sinyal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengondisi sinyal Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyambung keluaran data sel digital langsung ke input analog 4–20 mA pada PLC.</p>
  </details>
  <details>
  <summary><h3>B. Kalibrasi Sudut Digital Tanpa Trimpot</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyelaraskan sensitivitas multi-sel lewat perangkat lunak dengan alamat unik tiap unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan sensitivitas multi-sel lewat perangkat lunak dengan alamat unik tiap unit.</p>
  <h4>Poin bahasan</h4><p>Sistem digital menggantikan potensiometer trimpot fisik dengan koefisien penguatan (<em>gain factor</em>) yang tersimpan di memori non-volatil masing-masing alamat sel.</p>
  <h4>Definisi &amp; notasi</h4><p>Berat total dihitung sebagai jumlah terbobot <code>W_total = Σ (k_i × D_i)</code> (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek alamat sel #1–#8. 2. Letakkan beban uji di tiap sudut. 3. Jalankan <em>auto corner trim</em> di layar indikator.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggantian satu sel rusak pada jembatan 8 sel tidak lagi membutuhkan penyetelan ulang seluruh trimpot manual. Latihan: mengapa gangguan putus kabel satu sel langsung terlihat jelas pada sistem digital?</p>
  <h4>Batas Cakupan</h4><p>Efisiensi perawatan jembatan multi-sel.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan Bab 5 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengganti satu sel digital rusak tanpa menetapkan ulang alamat node dan kalibrasinya.</p>
  </details>
  <details>
  <summary><h3>C. Protokol Modbus RTU, CANopen, dan EtherNet/IP</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih antarmuka komunikasi untuk menyambung transmiter berat ke PLC atau SCADA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antarmuka komunikasi untuk menyambung transmiter berat ke PLC atau SCADA.</p>
  <h4>Poin bahasan</h4><p><strong>RS-485/Modbus RTU</strong> hemat kabel untuk jarak jauh serial. <strong>CANopen</strong> populer di mesin modular. <strong>EtherNet/IP</strong> dan <strong>PROFINET</strong> mendukung pertukaran cepat bersama jaringan utama PLC.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengaturan wajib meliputi laju baud, alamat node/IP, format register (INT32 vs IEEE 754), dan resistor terminator <code>120 Ω</code> (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Set alamat slave Modbus = <code>5</code>, <code>19.200 bps</code>. 2. Baca register <code>40001–40002</code> (INT32). 3. Bagi <code>100</code> untuk skala <code>0,01 kg</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Integrasi PROFINET menyatukan data berat, status stabil, dan perintah <em>Zero/Tare</em> lewat satu kabel Ethernet industri. Latihan: apa gejala bila urutan byte (<em>endianness</em>) register terbaca terbalik di PLC?</p>
  <h4>Batas Cakupan</h4><p>Integrasi jaringan otomasi pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi antarmuka sinyal Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasang resistor terminator <code>120 Ω</code> di ujung jalur RS-485 panjang.</p>
  </details>
  <details>
  <summary><h3>D. Resolusi Efektif (ENOB) versus Bit Nominal ADC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan jumlah bit brosur dengan bit bersih bebas derau pada laju sampling berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jumlah bit brosur dengan bit bersih bebas derau pada laju sampling berbeda.</p>
  <h4>Poin bahasan</h4><p><strong>Noise-free resolution</strong> selalu lebih kecil dari bit nominal akibat derau termal penguat dan lebar pita sampling. Menaikkan laju update menambah derau secara akar lebar pita.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan derau dan bandwidth mengikuti <code>V_noise ∝ √BW</code> (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. ADC 24-bit pada <code>10 SPS</code> memberi ~<code>19 bit</code> bebas derau (<code>~500.000</code> divisi). 2. Pada <code>1.000 SPS</code>, bit bebas derau turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin pengisi bubuk cepat memakai 200 SPS untuk menutup katup tepat waktu meski digit terakhir bergetar sebelum dirata-rata. Latihan: mengapa brosur ADC 24-bit tidak otomatis menghasilkan timbangan 16 juta divisi?</p>
  <h4>Batas Cakupan</h4><p>Pemahaman batas realistis akuisisi digital.</p>
  <h4>Keterkaitan</h4><p>Menunjang spesifikasi tender Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengatur tampilan layar melampaui resolusi bebas derau sehingga digit akhir terus berkedip acak.</p>
  </details>
  <details>
  <summary><h3>E. Diagnostik Mandiri dan Pemantauan Prediktif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memanfaatkan log internal transmiter untuk menjadwalkan perawatan sebelum terjadi downtime.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan log internal transmiter untuk menjadwalkan perawatan sebelum terjadi downtime.</p>
  <h4>Poin bahasan</h4><p>Transmiter modern merekam tren drift nol, ketidakseimbangan beban tiap sel, suhu puncak, dan jumlah kejadian overload sebagai indikator kesehatan prediktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Alarm aktif bila kontribusi beban mati satu sel menyimpang di luar pita historis (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pantau rasio sel #1–#4 kosong tiap minggu. 2. Sel #3 turun 15 kg → jadwalkan inspeksi baut dan kerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemantauan ini memangkas kejadian penghentian jalur mendadak akibat kabel terkelupas atau sel miring. Latihan: sebutkan manfaat mencatat jumlah overload pada mesin uji laboratorium.</p>
  <h4>Batas Cakupan</h4><p>Pemeliharaan berbasis kondisi digital.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan audit berkala Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mematikan semua alarm diagnostik internal karena dianggap mengganggu operator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Beban Samping, Torsi Liar, dan Mounting Assembly</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perangkat keras mekanis yang menjaga resultan gaya selalu lurus di sumbu ukur load cell.</p>
  <details>
  <summary><h3>A. Pengaruh Beban Samping dan Eksentrisitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung komponen gaya lateral parasit akibat kemiringan struktur atau pemuaian pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung komponen gaya lateral parasit akibat kemiringan struktur atau pemuaian pipa.</p>
  <h4>Poin bahasan</h4><p><strong>Beban samping</strong> memicu regangan luar sumbu yang merusak akurasi dan menggeser titik nol. Semakin besar sudut miring <code>θ</code>, semakin besar fraksi gaya horizontal yang masuk ke leher sel.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya samping <code>F_s = F × sin θ</code>; pada <code>θ = 3°</code>, <code>F_s ≈ 0,052 × F</code> (<code>5,2%</code>) (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beban vertikal tangki <code>F = 100 kN</code>, kemiringan <code>θ = 2°</code>. 2. Hitung <code>F_s = 100 × sin 2° ≈ 3,49 kN</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang sel kompresi polos tanpa sendi penyeimbang membuat gaya lateral 3,5 kN merusak linearitas pembacaan. Latihan: hitung <code>F_s</code> jika tangki <code>50 kN</code> miring <code>3°</code>.</p>
  <h4>Batas Cakupan</h4><p>Identifikasi sumber gaya parasit.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membaut mati kaki tangki panas langsung ke permukaan bodi load cell.</p>
  </details>
  <details>
  <summary><h3>B. Rocker Pin, Ball-Cup, dan Dudukan Self-Aligning</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih sendi penyeimbang gravitasi agar rangka dapat memuai mendatar tanpa mengunci sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sendi penyeimbang gravitasi agar rangka dapat memuai mendatar tanpa mengunci sel.</p>
  <h4>Poin bahasan</h4><p><strong>Rocker pin</strong> pada sel kolom dan <strong>ball-cup</strong> pada sel kompresi membiarkan pelat atas bergeser beberapa milimeter lalu kembali ke posisi tengah oleh gravitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Mekanisme restorasi gravitasi menjaga resultan gaya tetap melewati sumbu tengah sel saat pemuaian termal terjadi (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang bola baja keras (<em>hardened ball</em>) berlumur tipis. 2. Pastikan pelat atas-bawah sejajar datar. 3. Uji gerak bebas kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki baja panas yang memuai +3 mm tetap terbaca akurat tanpa gaya tekuk pada keempat sel. Latihan: mengapa permukaan bola-mangkuk pada mounting assembly tidak boleh dibiarkan berkarat?</p>
  <h4>Batas Cakupan</h4><p>Pelepasan tegangan termal otomatis.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada jembatan timbang Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengelas piringan atas <em>ball-cup</em> agar rangka tidak goyang saat pemasangan.</p>
  </details>
  <details>
  <summary><h3>C. Check Rod (Tie Rod) dan Bumper Penahan Lateral</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menahan gaya angin, pengaduk, atau pengereman truk tanpa menyerap beban vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menahan gaya angin, pengaduk, atau pengereman truk tanpa menyerap beban vertikal.</p>
  <h4>Poin bahasan</h4><p><strong>Check rod</strong> adalah batang horizontal berujung sendi bola yang membatasi gerak mendatar struktur tetapi bebas berputar sedikit naik-turun sehingga tidak memikul berat isi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan <code>α</code> pada check rod membocorkan gaya vertikal sebesar <code>F_v = F_h × sin α</code>; targetkan <code>α ≈ 0°</code> (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang batang tepat sejajar waterpass. 2. Gunakan <em>rod end</em> bebas seret. 3. Uji nol sesudah mengencangkan baut pengunci.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki luar ruang berisiko angin kencang memakai 3–4 check rod tangensial di sekeliling penyangga. Latihan: jelaskan perbedaan fungsi antara <em>check rod</em> dan <em>bumper gap</em>.</p>
  <h4>Batas Cakupan</h4><p>Penahan gaya horizontal bebas error.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aplikasi tangki Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan check rod dalam posisi miring 5° sehingga menyerap sebagian berat tangki.</p>
  </details>
  <details>
  <summary><h3>D. Lift-Off Protection (Anti-Tipping) untuk Angin dan Gempa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah tangki tinggi terguling saat kosong terkena hembusan angin kuat atau gempa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah tangki tinggi terguling saat kosong terkena hembusan angin kuat atau gempa.</p>
  <h4>Poin bahasan</h4><p>Baut penahan <strong>lift-off</strong> dipasang dengan celah bebas (misal 2–3 mm) di lubang mounting kit. Saat beban normal bekerja, baut tidak menyentuh; saat gaya angkat terjadi, kepala baut langsung menahan rangka.</p>
  <h4>Definisi &amp; notasi</h4><p>Celah bebas harus melebihi defleksi penuh sel ditambah pemuaian termal agar tidak memicu <em>load shunting</em> (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek rasio tinggi/diameter silo. 2. Setel celah baut lift-off <code>2–3 mm</code>. 3. Pastikan mur terkunci <em>locknut</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengaman guling menjaga keselamatan pekerja sekaligus melindungi sel dari patah tarik saat badai. Latihan: apa akibatnya bila baut lift-off dikencangkan tanpa celah bebas?</p>
  <h4>Batas Cakupan</h4><p>Aspek keselamatan struktur tangki.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke overload Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fitur anti-tipping pada silo ramping luar ruang setinggi 12 meter.</p>
  </details>
  <details>
  <summary><h3>E. Sambungan Pipa Fleksibel (Bellows) pada Tangki Timbang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghilangkan gaya tarik pipa baja kaku yang membocorkan pembacaan berat tangki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan gaya tarik pipa baja kaku yang membocorkan pembacaan berat tangki.</p>
  <h4>Poin bahasan</h4><p>Pipa baja kaku berfungsi seperti pegas paralel yang menahan sebagian berat isi tangki. Sambungan lunak (<strong>bellows elastomer</strong>, selang braided) memutus rambatan gaya tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak bentang pipa horizontal bebas minimal dianjurkan <code>10–15 ×</code> diameter pipa sebelum klem terdekat (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ganti flens baja kaku dengan bellows EPDM tahan kimia. 2. Beri penyangga pipa di sisi luar bellows. 3. Verifikasi uji linearitas isi.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggantian satu pipa kaku DN50 dengan sambungan fleksibel menghilangkan error 8 kg pada tangki 500 kg. Latihan: mengapa selang fleksibel yang melengkung tajam tetap bisa memicu error?</p>
  <h4>Batas Cakupan</h4><p>Isolasi mekanis jaringan perpipaan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi audit instalasi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasang klem pipa baja kaku hanya 15 cm dari leher tangki penimbang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perlindungan Overload, Fatigue, dan Siklus Hidup</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas batas keamanan beban kejut sesaat serta kelelahan material pada pembebanan berulang.</p>
  <details>
  <summary><h3>A. Safe Overload versus Ultimate Overload</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan ambang aman kalibrasi dengan titik patah struktur logam load cell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ambang aman kalibrasi dengan titik patah struktur logam load cell.</p>
  <h4>Poin bahasan</h4><p><strong>Safe Overload</strong> tipikal berada pada <code>120%–150% E_max</code> (tidak merusak kalibrasi). <strong>Ultimate Overload</strong> berada pada <code>200%–300% E_max</code> (tidak patah, namun sel melengkung permanen).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas nominal dipilih memenuhi <code>E_max ≥ (DL + LL × f_d) / N</code>, dengan <code>f_d</code> faktor kejut dinamis (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>DL = 100 kg</code>, <code>LL = 400 kg</code>, faktor kejut <code>f_d = 1,5</code>, <code>N = 1</code>. 2. Pilih <code>E_max ≥ 700 kg</code> (misal <code>750 kg</code> atau <code>1.000 kg</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Menjatuhkan karung 50 kg dari ketinggian 30 cm menimbulkan tumbukan sesaat jauh di atas 50 kg. Latihan: mengapa beban di antara Safe dan Ultimate Overload tetap membuat sel harus diganti?</p>
  <h4>Batas Cakupan</h4><p>Penentuan margin aman kapasitas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan angka Ultimate Overload sebagai batas kerja harian normal.</p>
  </details>
  <details>
  <summary><h3>B. Mechanical Overload Stopper dan Pengaturan Celah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyetel baut pengaman fisik tepat di atas defleksi beban penuh load cell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetel baut pengaman fisik tepat di atas defleksi beban penuh load cell.</p>
  <h4>Poin bahasan</h4><p>Karena defleksi penuh load cell sangat kecil (<code>0,15–0,4 mm</code>), <strong>overload stopper</strong> baja keras disetel menggunakan <em>feeler gauge</em> sedikit di atas defleksi nominal.</p>
  <h4>Definisi &amp; notasi</h4><p>Celah aman <code>δ_stop ≈ 1,1–1,2 × δ_nom</code> agar stopper aktif sebelum tegangan luluh tercapai (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur/baca <code>δ_nom = 0,25 mm</code>. 2. Setel celah baut stopper ke <code>0,30 mm</code> di bawah pelat meja. 3. Uji beban 100% memastikan belum menyentuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat baut stopper di sudut meja timbangan melindungi sel single-point dari benturan kotak berat. Latihan: apa yang terjadi jika celah stopper disetel terlalu sempit (<code>0,15 mm</code>)?</p>
  <h4>Batas Cakupan</h4><p>Proteksi fisik lokal platform.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk timbangan bench Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai stopper karet lunak alih-alih baut baja keras pada defleksi 0,3 mm.</p>
  </details>
  <details>
  <summary><h3>C. Kelelahan Material (Fatigue) pada Beban Siklik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan faktor <em>derating</em> untuk mesin uji, checkweigher, dan axle weigher berjuta siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan faktor <em>derating</em> untuk mesin uji, checkweigher, dan axle weigher berjuta siklus.</p>
  <h4>Poin bahasan</h4><p>Pembebanan berulang memicu retak mikro (<em>fatigue crack</em>). Baja paduan/tahan karat memiliki batas ketahanan lelah (<em>endurance limit</em>) yang lebih tegas dibanding aluminium.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk umur panjang (lebih dari <code>10⁷</code> siklus), tegangan kerja siklik dijaga di bawah <em>endurance limit</em> lewat <em>derating</em> kapasitas (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Target <code>10⁷</code> siklus uji bolak-balik <code>±5 kN</code>. 2. Pilih sel <em>fatigue-rated</em> kapasitas <code>10 kN</code> (derating 50%).</p>
  <h4>Contoh &amp; latihan</h4><p>Rig uji kursi otomotif jutaan siklus wajib memakai sel <em>fatigue-rated</em> berfillet halus. Latihan: mengapa sel aluminium lebih rentan patah lelah dibanding baja paduan pada siklus sangat tinggi?</p>
  <h4>Batas Cakupan</h4><p>Desain keandalan beban berulang.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada rig UTM Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai load cell timbangan statis biasa pada mesin uji tekan 5 juta siklus penuh.</p>
  </details>
  <details>
  <summary><h3>D. Rating IP68/IP69K dan Segel Las Laser (Hermetic Seal)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melindungi elemen foil terhadap uap air panas, bahan kimia korosif, dan pencucian bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi elemen foil terhadap uap air panas, bahan kimia korosif, dan pencucian bertekanan.</p>
  <h4>Poin bahasan</h4><p>Area basah (<em>washdown</em>) mewajibkan bodi baja tahan karat 316L bersegel <strong>las laser (hermetic)</strong> dengan rating <strong>IP68/IP69K</strong> agar uap tidak meresap masuk ke perekat foil.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi isolasi sehat wajib melampaui <code>2.000–5.000 MΩ</code> pada uji tegangan rendah (50 VDC) (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lingkungan cuci air panas 80 °C → pilih baja tahan karat <em>hermetic seal</em> IP69K. 2. Gunakan konektor bersegel atau junction box IP68.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel berlapis karet silikon (<em>potted</em>) cepat retak saat terkena siklus uap panas berulang. Latihan: mengapa megger 500–1.000 V dilarang dipakai menguji isolasi load cell?</p>
  <h4>Batas Cakupan</h4><p>Perlindungan kimia dan kelembapan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kode <code>CH</code> Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyemprot langsung kabel gland sel IP65 memakai water jet bertekanan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Pensiun dan Penggantian Berbasis Kondisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan ambang batas teknis untuk mengganti load cell sebelum akurasi gagal total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ambang batas teknis untuk mengganti load cell sebelum akurasi gagal total.</p>
  <h4>Poin bahasan</h4><p>Tanda penuaan kritis meliputi pergeseran titik nol permanen di atas <code>2%–5%</code> kapasitas, ketidakseimbangan resistansi jembatan, serta lonjakan histeresis pasca-kalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas offset nol normal pabrikan umumnya <code>≤ ±1%</code> hingga <code>±2% mV/V</code> tanpa beban (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan offset nol tahun ini vs tahun lalu. 2. Offset melonjak <code>+0,35 mV/V</code> (<code>17,5%</code> dari <code>2 mV/V</code>) → indikasi melengkung, ganti unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pencatatan <em>zero balance</em> tahunan menangkap sel yang mulai rusak lebih dini sebelum audit mutu gagal. Latihan: apa makna jika resistansi kaki jembatan berubah 10 Ω dari datasheet?</p>
  <h4>Batas Cakupan</h4><p>Manajemen siklus hidup sensor.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jadwal audit Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Terus melakukan <em>re-zero</em> perangkat lunak pada sel yang sudah mengalami deformasi plastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Matriks Seleksi Load Cell dan Anggaran Ketidakpastian</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum panduan memilih tipe load cell sekaligus menyusun <em>uncertainty budget</em> praktis.</p>
  <details>
  <summary><h3>A. Matriks Seleksi Berdasarkan Bentuk dan Arah Gaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih tipe sel paling cocok untuk platform, tangki, derek, jembatan, dan rig uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tipe sel paling cocok untuk platform, tangki, derek, jembatan, dan rig uji.</p>
  <h4>Poin bahasan</h4><p>Tentukan arah gaya (tarik/tekan), jumlah titik tumpu, ruang fisik, dan kebutuhan sertifikasi. <strong>Single-point</strong> untuk meja kecil 1 sel, <strong>shear beam</strong> untuk lantai 4 sel, <strong>S-beam</strong> untuk tarik, <strong>column</strong> untuk jembatan truk.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan seimbang mencakup <code>E_max</code>, faktor kejut, eksentrisitas, dan rating lingkungan IP/material (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Silo 20 t luar ruang → 4× compression SS IP68 + anti-lift. 2. Uji tarik kabel → 1× S-beam presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu sel single-point jauh lebih ringkas dan akurat untuk meja 40×40 cm dibanding merakit empat sel kecil. Latihan: tipe sel mana yang paling sesuai untuk crane scale 5 ton?</p>
  <h4>Batas Cakupan</h4><p>Panduan pengambilan keputusan desain.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 4, Bab 7, dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih single-point untuk platform lantai berukuran 2×2 meter.</p>
  </details>
  <details>
  <summary><h3>B. Optimasi Rentang Kapasitas (Hindari Over-Sizing)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga rasio sinyal terhadap derau (SNR) tinggi tanpa mengorbankan batas overload.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga rasio sinyal terhadap derau (SNR) tinggi tanpa mengorbankan batas overload.</p>
  <h4>Poin bahasan</h4><p>Kapasitas terlalu kecil rawan patah kejut; kapasitas terlalu besar (<em>over-sizing</em> 10×) membuat tegangan sinyal aktual tenggelam oleh derau dan drift suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang beban kerja ideal berada di <code>30%–80%</code> dari kapasitas total gabungan seluruh sel (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Meja <code>100 kg</code> + beban kerja <code>600 kg</code> = <code>700 kg</code>. 2. Pilih kapasitas total <code>1.000–1.500 kg</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Menimbang aditif 5 kg di atas sel 500 kg membuat resolusi efektif anjlok dan angin ruangan langsung mengganggu angka. Latihan: tentukan kapasitas ideal per sel jika 4 sel menopang DL 200 kg + LL 1.800 kg dengan faktor kejut 1,2.</p>
  <h4>Batas Cakupan</h4><p>Keseimbangan keamanan dan resolusi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10 tentang <code>v_min</code>.</p>
  <h4>Kesalahan umum</h4><p>Membeli sel 5 ton hanya agar &#x27;awet selamanya&#x27; untuk menimbang barang rutin 50 kg.</p>
  </details>
  <details>
  <summary><h3>C. Anggaran Ketidakpastian (Uncertainty Budget) RSS</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggabungkan seluruh komponen ketidakpastian gaya menjadi satu nilai diperluas <code>U</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan seluruh komponen ketidakpastian gaya menjadi satu nilai diperluas <code>U</code>.</p>
  <h4>Poin bahasan</h4><p>Sumber meliputi error gabungan sel, drift suhu, anak timbang standar, resolusi indikator, serta eksentrisitas. Komponen independen dijumlahkan memakai akar jumlah kuadrat (<strong>RSS</strong>).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan: <code>u_c = √(u₁² + u₂² + ... + u_k²)</code> dan <code>U = k × u_c</code> (<code>k = 2</code> untuk kepercayaan ~95%) (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>u_sel = 0,02%</code>, <code>u_suhu = 0,015%</code>, <code>u_ind = 0,005%</code>, <code>u_kal = 0,01%</code>. 2. <code>u_c = √(0,00075) ≈ 0,027%</code>. 3. <code>U = 2 × 0,027% ≈ 0,055%</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Melihat penyumbang kuadrat terbesar langsung menunjukkan prioritas perbaikan paling hemat biaya. Latihan: mengapa komponen kecil <code>0,005%</code> hampir tidak mengubah total <code>u_c</code>?</p>
  <h4>Batas Cakupan</h4><p>Kuantifikasi mutu pengukuran berbasis risiko.</p>
  <h4>Keterkaitan</h4><p>Menunjang kepatuhan ISO 9001 Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengutip nilai non-linearitas brosur sebagai &#x27;akurasi terpasang seluruh sistem timbang&#x27;.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Total Cost of Ownership (TCO)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan biaya beli awal terhadap rugi <em>overfill</em>, perawatan, dan downtime.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya beli awal terhadap rugi <em>overfill</em>, perawatan, dan downtime.</p>
  <h4>Poin bahasan</h4><p>Sel murah tanpa kompensasi suhu baik atau rating IP memadai sering menimbulkan kehilangan bahan baku berlebih (<em>giveaway</em>) serta biaya penggantian berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis TCO menggabungkan harga beli, mounting assembly, kabel, biaya kalibrasi, serta nilai ekonomi error timbang (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalur kopi <code>10.000 kg/hari</code>, error overfill <code>0,5%</code>. 2. Kerugian = <code>50 kg/hari</code> — jauh melampaui selisih harga sel presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel baja tahan karat bersegel las di pabrik ikan bertahan 5 tahun dibanding sel berlapis yang mati setiap 8 bulan. Latihan: sebutkan dua biaya tersembunyi akibat tanpa mounting kit tepat.</p>
  <h4>Batas Cakupan</h4><p>Dasar bisnis pengadaan instrumen.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknik ke manajemen proyek.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan harga satuan terendah sebagai satu-satunya kriteria tender.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Spesifikasi Tender dan Penerimaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan seluruh parameter teknis tertulis jelas sebelum pemesanan unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh parameter teknis tertulis jelas sebelum pemesanan unit.</p>
  <h4>Poin bahasan</h4><p>Cantumkan <code>E_max</code>, kelas OIML, sensitivitas <code>mV/V</code>, material &amp; rating IP, kode kelembapan <code>CH/NH</code>, panjang kabel, rentang suhu kompensasi, serta sertifikat uji pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi fisik penerimaan mencakup nomor seri, keutuhan segel kabel, dan kecocokan tabel sertifikat (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kesamaan <code>mV/V</code> antar sel pengganti. 2. Pastikan kode <code>CH</code> untuk ruang basah. 3. Arsipkan sertifikat uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu verifikasi sertifikat 2 menit mencegah pencampuran sel <code>3,0 mV/V</code> dengan sel lama <code>2,0 mV/V</code>. Latihan: mengapa mencantumkan kode kelembapan wajib dalam tender silo luar ruang?</p>
  <h4>Batas Cakupan</h4><p>Standarisasi pengadaan instrumen.</p>
  <h4>Keterkaitan</h4><p>Menutup perancangan sebelum studi kasus Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Memesan sel pengganti hanya berdasarkan foto fisik dan angka kilogram saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus 1: Jembatan Timbang Truk dan Checkweigher</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dua aplikasi skala besar dan berkecepatan tinggi dengan tantangan lapangan berbeda.</p>
  <details>
  <summary><h3>A. Struktur Multi-Sel dan Pondasi Jembatan Timbang Truk</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis distribusi beban gandar pada dek baja/beton dengan 6 hingga 10 sel kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis distribusi beban gandar pada dek baja/beton dengan 6 hingga 10 sel kolom.</p>
  <h4>Poin bahasan</h4><p>Jembatan timbang (<em>weighbridge</em>) 60–80 ton menuntut pondasi beton rata dan drainase baik agar tiap sel menopang beban mati seimbang. Umumnya memakai <strong>sel kolom digital IP68/IP69K</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas total sel dibuat jauh di atas beban truk maksimum untuk menampung beban gandar terkonsentrasi (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dek 18 m memakai 8 sel digital × 30 ton. 2. Kapasitas gabungan = <code>240 ton</code> untuk melayani truk penuh 60–80 ton.</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran kabel berpelindung pipa baja mencegah kerusakan gigitan tikus yang sering mengganggu jembatan luar ruang. Latihan: mengapa celah ujung jembatan harus selalu bebas dari kerikil?</p>
  <h4>Batas Cakupan</h4><p>Desain infrastruktur timbang berat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan genangan air dan lumpur merendam sel kolom di dasar lubang pondasi (<em>pit</em>).</p>
  </details>
  <details>
  <summary><h3>B. Pemuaian Termal Dek Baja dan Uji Beban Truk</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengelola pemuaian siang hari pada dek panjang serta prosedur verifikasi kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola pemuaian siang hari pada dek panjang serta prosedur verifikasi kalibrasi.</p>
  <h4>Poin bahasan</h4><p>Dek baja 18 m yang memanas <code>25 °C</code> dari pagi ke siang memuai beberapa milimeter. Dudukan <em>rocker pin</em> wajib bebas menyerap pemuaian agar tidak muncul gaya dorong termal.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi linier dek <code>ΔL = α × L × ΔT</code>, dengan <code>α_baja = 12×10⁻⁶ /°C</code> (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>L = 18 m</code>, <code>ΔT = 25 °C</code>. 2. <code>ΔL = 12×10⁻⁶ × 18.000 × 25 = 5,4 mm</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi menggunakan anak timbang 20 ton ditambah metode substitusi terkendali hingga beban atas, termasuk uji sudut tiap pasangan sel. Latihan: sebutkan dampak bila bumper samping menjepit pemuaian 5,4 mm tersebut.</p>
  <h4>Batas Cakupan</h4><p>Kompensasi gangguan luar ruang skala besar.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan Bab 6 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pengesahan jembatan 80 ton hanya memakai satu mobil pikap 1 ton.</p>
  </details>
  <details>
  <summary><h3>C. Desain Checkweigher Kecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun konveyor penimbang cepat untuk ratusan kemasan per menit dengan akurasi gram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun konveyor penimbang cepat untuk ratusan kemasan per menit dengan akurasi gram.</p>
  <h4>Poin bahasan</h4><p>Checkweigher menggabungkan sabuk pengumpan (<em>infeed</em>), sabuk timbang ringan di atas sel cepat, sensor fotolistrik pemicu, dan unit penolak (<em>rejector</em>) otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Kinerja dievaluasi dari throughput (paket/menit), batas akurasi <code>±3σ</code>, dan konsistensi jarak antar paket (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Target <code>200 paket/menit</code> → siklus <code>300 ms/paket</code>. 2. Jaga sabuk rata dan rol bebas lengket untuk menekan getaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan tudung akrilik (<em>draft shield</em>) melindungi meja timbang dari tiupan AC ruang produksi. Latihan: mengapa jarak antar paket (<em>pitch</em>) harus lebih besar daripada panjang meja timbang?</p>
  <h4>Batas Cakupan</h4><p>Integrasi sensor cepat dan aktuator pemilah.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 11 tentang settling time.</p>
  <h4>Kesalahan umum</h4><p>Menggantung motor penggerak konveyor berat langsung pada rangka meja timbang.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol Statistik Net Weight dan Umpan Balik Pengisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memakai aliran data berat untuk menjaga kepatuhan kemasan sekaligus menekan <em>giveaway</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai aliran data berat untuk menjaga kepatuhan kemasan sekaligus menekan <em>giveaway</em>.</p>
  <h4>Poin bahasan</h4><p>Perangkat lunak menghitung rata-rata (<code>μ</code>) dan simpangan baku (<code>σ</code>) untuk mengirim umpan balik otomatis ke mesin pengisi serta menyimpan log paket yang ditolak.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan <code>σ</code> memungkinkan target isi nominal mendekati batas legal dengan risiko gagal minimal (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perbaiki filter &amp; ketegangan sabuk → <code>σ</code> turun dari <code>1,2 g</code> ke <code>0,5 g</code>. 2. Hemat produk per kemasan tanpa melanggar batas legal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor konfirmasi di keranjang <em>reject</em> menjamin produk kurang timbang benar-benar keluar jalur. Latihan: sebutkan risiko jika sensor fotolistrik pemicu kotor tertutup tepung.</p>
  <h4>Batas Cakupan</h4><p>Pengendalian proses statistik otomatis.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke audit Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ambang batas tolak terlalu sempit di bawah <code>3σ</code> alami mesin pengisi.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Titik Cek Jembatan versus Checkweigher</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merangkum daftar inspeksi cepat berbeda sesuai karakter fisik kedua sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum daftar inspeksi cepat berbeda sesuai karakter fisik kedua sistem.</p>
  <h4>Poin bahasan</h4><p>Pada <strong>jembatan timbang</strong>: cek genangan air, kotoran celah dek/bumper, dan kabel sel digital. Pada <strong>checkweigher</strong>: cek ketegangan sabuk, sambungan roller, celah paket, dan hembusan angin.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan inspeksi selalu mendahulukan verifikasi mekanis bersih sebelum melakukan ulang kalibrasi (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bersihkan celah mekanis. 2. Pastikan tidak ada gaya luar (angin/air/gesekan). 3. Uji beban standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Langkah ini mempercepat waktu pemulihan produksi dibanding berulang kali memutar setting perangkat lunak. Latihan: sebutkan perbedaan gangguan utama kedua sistem.</p>
  <h4>Batas Cakupan</h4><p>Sintesis praktik pemecahan masalah.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus pertama.</p>
  <h4>Kesalahan umum</h4><p>Mengulang kalibrasi checkweigher terus-menerus ketika bantalan roller sabuk sudah aus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus 2: Torsi Poros Motor dan Rig Uji Gaya Material</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aplikasi jembatan Wheatstone untuk dinamometer motor dan mesin uji tarik/tekan material.</p>
  <details>
  <summary><h3>A. Dinamometer Motor dengan Torque Meter In-Line</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur daya mekanis motor listrik secara akurat lewat bacaan torsi dan RPM serempak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur daya mekanis motor listrik secara akurat lewat bacaan torsi dan RPM serempak.</p>
  <h4>Poin bahasan</h4><p>Sensor torsi <em>in-line</em> dipasang di antara motor uji dan rem beban dengan <strong>kopling fleksibel ganda</strong> agar hanya momen puntir murni yang masuk ke elemen regangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya poros <code>P = (2π × N × T) / 60</code> (W), efisiensi <code>η = P_mekanis / P_listrik</code> (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>T = 25 N·m</code>, <code>N = 1.500 RPM</code> → <code>P_mek ≈ 3.927 W</code>. 2. <code>P_listrik = 4.600 W</code> → <code>η ≈ 85,4%</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Kopling cakram atau bellows tanpa <em>backlash</em> menjaga akurasi torsi di bawah 0,2%. Latihan: hitung efisiensi motor jika <code>P_listrik = 5.000 W</code> dan <code>T = 28 N·m</code> pada <code>1.500 RPM</code>.</p>
  <h4>Batas Cakupan</h4><p>Penerapan pengukuran torsi putar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8 secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Memasang torque meter tanpa kopling fleksibel sehingga beban lentur mengacaukan hasil.</p>
  </details>
  <details>
  <summary><h3>B. Komisioning Telemetri Nirkabel pada Rig Kecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan teknologi transmisi sinyal putar sesuai RPM dan kebersihan lingkungan uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan teknologi transmisi sinyal putar sesuai RPM dan kebersihan lingkungan uji.</p>
  <h4>Poin bahasan</h4><p>Pemasangan telemetri induktif pada poros uji cepat menuntut celah udara (<em>air gap</em>) antena rotor–stator stabil (<code>2–5 mm</code>), penyeimbangan massa kerah rotor (<em>dynamic balancing</em>), serta penyelarasan latensi data torsi terhadap pulsa encoder.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakseimbangan massa kecil <code>m × e</code> pada RPM tinggi menimbulkan gaya sentrifugal <code>F_c = m × e × ω²</code> yang memicu getaran kritis (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Massa tak seimbang <code>2 g</code> pada <code>e = 0,03 m</code>, <code>N = 20.000 RPM</code> (<code>ω ≈ 2.094 rad/s</code>). 2. <code>F_c ≈ 0,002 × 0,03 × 2.094² ≈ 263 N</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Telemetri modern juga dapat mengirim data torsi langsung ke CAN bus rig pengujian. Latihan: mengapa antena stator telemetri harus dipisahkan dari kabel daya inverter VFD?</p>
  <h4>Batas Cakupan</h4><p>Pilihan teknologi transmisi putar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan slip-ring standar untuk pengujian spindle berkecepatan 15.000 RPM.</p>
  </details>
  <details>
  <summary><h3>C. Anggaran Kesalahan Mekanis pada Cradle Dynamometer</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur torsi motor secara ekonomis memakai lengan momen dan load cell S-beam statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur torsi motor secara ekonomis memakai lengan momen dan load cell S-beam statis.</p>
  <h4>Poin bahasan</h4><p>Akurasi <em>cradle dynamometer</em> dibatasi oleh dua sumber error mekanis utama: torsi gesek bantalan ayun (<em>trunnion bearing friction</em>) serta kemiringan sudut lengan momen <code>θ</code> terhadap bidang horizontal.</p>
  <h4>Definisi &amp; notasi</h4><p>Error proyeksi sudut lengan sebesar <code>cos θ</code>: pada sudut <code>θ</code>, bacaan efektif menjadi <code>T_baca = T_asli × cos θ</code> (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lengan miring <code>θ = 5°</code> → <code>cos 5° ≈ 0,9962</code> (error <code>−0,38%</code>). 2. Jika torsi gesek trunnion <code>0,2 N·m</code> pada beban <code>40 N·m</code>, error tambahan <code>0,5%</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Metode ini menghindari biaya kopling ganda mahal namun menuntut perawatan bantalan ayun rendah gesekan. Latihan: bagaimana cara mengukur besar gesekan bantalan trunnion saat motor belum berputar?</p>
  <h4>Batas Cakupan</h4><p>Alternatif ekonomis rig uji motor.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan Bab 1 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perawatan pelumasan bantalan ayun sehingga gesekan statis mengaburkan torsi beban ringan.</p>
  </details>
  <details>
  <summary><h3>D. Universal Testing Machine (UTM) Sesuai ISO 7500-1</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merekam kurva gaya–perpindahan sampel uji tarik dan tekan hingga titik patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merekam kurva gaya–perpindahan sampel uji tarik dan tekan hingga titik patah.</p>
  <h4>Poin bahasan</h4><p>UTM memakai load cell <em>pancake</em> atau S-beam dua arah berakurasi tinggi yang diklasifikasikan berdasarkan <strong>ISO 7500-1:2018</strong> (kelas 0,5 atau kelas 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan teknik <code>σ = F / A₀</code> (Pa), dengan <code>F</code> gaya load cell (N) dan <code>A₀</code> luas penampang awal (m²) (ISO, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sampel baja <code>A₀ = 100 mm²</code> (<code>10⁻⁴ m²</code>), patah pada <code>F = 45 kN</code>. 2. Kuat tarik <code>σ_u = 450 MPa</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Aktifkan batas pengaman perangkat lunak agar benturan balik (<em>recoil</em>) saat spesimen getas patah tidak merusak sel. Latihan: hitung kuat tarik jika <code>A₀ = 50 mm²</code> dan <code>F = 20 kN</code>.</p>
  <h4>Batas Cakupan</h4><p>Metrologi gaya pengujian material.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 14 tentang overload.</p>
  <h4>Kesalahan umum</h4><p>Mengganti <em>grip</em> penjepit sampel berat tanpa melakukan <em>zero</em> ulang sebelum uji tarik.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi Torsi dengan Lengan Momen dan Gravitasi Lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memverifikasi keakuratan sensor torsi statis memakai anak timbang tertelusur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keakuratan sensor torsi statis memakai anak timbang tertelusur.</p>
  <h4>Poin bahasan</h4><p>Lengan kalibrasi presisi berwaterpass diberi anak timbang standar pada kedua arah putar (CW dan CCW) untuk memverifikasi linearitas dan histeresis torsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi acuan <code>T_ref = m × g × L_lengan</code>, memakai nilai percepatan gravitasi lokal <code>g</code> (OIML, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>m = 10 kg</code>, <code>g = 9,78 m/s²</code>, <code>L = 1,0 m</code>. 2. <code>T_ref = 97,8 N·m</code> (bukan <code>100 N·m</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Memakai nilai bulat <code>g = 10 m/s²</code> menimbulkan error sistematis <code>~2,2%</code>, jauh melampaui toleransi sensor kelas <code>0,1%</code>. Latihan: mengapa lengan kalibrasi harus benar-benar horizontal?</p>
  <h4>Batas Cakupan</h4><p>Ketelusuran kalibrasi rig laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>g = 10 m/s²</code> saat menghitung torsi referensi sertifikat kalibrasi presisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemeliharaan Preventif, Audit Berkala, dan Peta Pengembangan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum jadwal pemeliharaan, audit mutu berkala, keselamatan kerja, serta arah belajar lanjut.</p>
  <details>
  <summary><h3>A. Jadwal Inspeksi Harian, Bulanan, dan Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun kalender perawatan preventif terstruktur guna mencegah kegagalan mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kalender perawatan preventif terstruktur guna mencegah kegagalan mendadak.</p>
  <h4>Poin bahasan</h4><p><strong>Harian:</strong> cek nol kosong dan celah meja. <strong>Bulanan:</strong> cek baut mounting, bellows pipa, dan segel junction box. <strong>Tahunan:</strong> kalibrasi menyeluruh serta uji sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan hasil berkala terhadap batas toleransi untuk mendeteksi tren drift lebih awal (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pagi hari: taruh <em>check weight</em> 20 kg. 2. Catat deviasi pada log shift. 3. Eskalasi bila melampaui batas peringatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Inspeksi 1 menit tiap shift menangkap serpihan yang mengganjal bawah platform sebelum produksi salah takar. Latihan: sebutkan tiga poin inspeksi bulanan junction box luar ruang.</p>
  <h4>Batas Cakupan</h4><p>Operasional keandalan harian.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9 tentang diagnosis error.</p>
  <h4>Kesalahan umum</h4><p>Menunggu komplain pelanggan atau sel mati baru memeriksa kondisi fisik timbangan.</p>
  </details>
  <details>
  <summary><h3>B. Penggunaan Check Weight dan Bagan Kendali</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memantau stabilitas timbangan antar jadwal kalibrasi tahunan dengan kendali statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau stabilitas timbangan antar jadwal kalibrasi tahunan dengan kendali statistik.</p>
  <h4>Poin bahasan</h4><p>Hasil uji <em>check weight</em> harian diplot pada grafik dengan batas peringatan (<code>±2σ</code>) dan batas tindakan (<code>±3σ</code>) untuk membedakan variasi acak dari pergeseran sistematis.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua atau tiga titik berurutan melewati <code>±2σ</code> menjadi sinyal investigasi mekanis sebelum <em>re-span</em> (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Check weight <code>50 kg</code> terbaca <code>+0,05 → +0,18 → +0,35 kg</code> dalam 3 minggu. 2. Cek kerak mengeras di bawah meja.</p>
  <h4>Contoh &amp; latihan</h4><p>Bagan kendali menjadi bukti kuat kepatuhan sistem mutu <strong>ISO 9001:2015</strong> saat audit pelanggan. Latihan: apa tindakan tepat bila pembacaan hanya melompat satu kali saat pagi sangat dingin?</p>
  <h4>Batas Cakupan</h4><p>Jaminan mutu statistik harian.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 15 ke operasi pabrik.</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi ulang <em>span</em> setiap hari mengikuti fluktuasi acak kecil dari check weight.</p>
  </details>
  <details>
  <summary><h3>C. Dokumentasi Riwayat, Label Status, dan ISO 9001:2015</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengelola berkas kalibrasi, histori penggantian sel, serta stiker layak pakai tiap aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola berkas kalibrasi, histori penggantian sel, serta stiker layak pakai tiap aset.</p>
  <h4>Poin bahasan</h4><p>Setiap aset timbangan harus terhubung ke riwayat nomor seri sel, sertifikat kalibrasi, ketidakpastian, dan tanggal jatuh tempo berikutnya sesuai klausul pemantauan alat ukur <strong>ISO 9001:2015</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketelusuran menuntut rantai sertifikat tak terputus dari lantai pabrik ke standar nasional/internasional (ISO, 2015).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang stiker hijau (Layak), kuning (Peringatan), atau merah (Dilarang Pakai). 2. Arsipkan digital terpusat.</p>
  <h4>Contoh &amp; latihan</h4><p>Akses cepat arsip digital memangkas waktu persiapan audit mutu pelanggan farmasi menjadi hitungan menit. Latihan: mengapa histori nomor seri sel lama tetap wajib disimpan?</p>
  <h4>Batas Cakupan</h4><p>Tata kelola kepatuhan mutu resmi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10 tentang OIML.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai timbangan tanpa stiker masa berlaku kalibrasi di jalur pengemasan.</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan Kerja (K3) dan LOTO Saat Servis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan prosedur aman saat bekerja di bawah silo berat, jembatan timbang, dan area las.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur aman saat bekerja di bawah silo berat, jembatan timbang, dan area las.</p>
  <h4>Poin bahasan</h4><p>Penggantian sel tangki besar wajib memakai <strong>dummy block baja</strong> bersertifikat atau dongkrak terkunci, serta <strong>LOTO</strong> (<em>Lockout/Tagout</em>) pada motor pengaduk, konveyor, dan katup pengisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Isolasi energi mekanis, listrik, dan fluida mencegah cedera himpit serta kerusakan foil oleh arus las (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan LOTO pada panel. 2. Topang dek memakai balok baja bersertifikat. 3. Lepas kabel sel sebelum perbaikan rangka.</p>
  <h4>Contoh &amp; latihan</h4><p>Kepatuhan prosedur K3 melindungi keselamatan teknisi sekaligus menghemat biaya kerusakan indikator akibat lonjakan las. Latihan: mengapa mengganti sel di bawah tangki berisi cairan tanpa penopang pengunci berbahaya?</p>
  <h4>Batas Cakupan</h4><p>Keselamatan kerja lapangan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 9 tentang las.</p>
  <h4>Kesalahan umum</h4><p>Mendongkrak jembatan timbang truk tanpa balok penahan mekanis pengunci.</p>
  </details>
  <details>
  <summary><h3>E. Peta Pengembangan: IIoT, Force-Feedback, dan Lintas Bidang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan fondasi load cell dan torsi ke otomasi modern serta buku lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan fondasi load cell dan torsi ke otomasi modern serta buku lanjutan.</p>
  <h4>Poin bahasan</h4><p>Penguasaan strain gauge, jembatan Wheatstone, standar OIML R 60:2021, dan isolasi mekanis menjadi landasan menuju <strong>IIoT</strong>, analitik prediktif, dan kendali robotik berbasis umpan balik gaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi data register transmiter ke gerbang edge memungkinkan deteksi anomali getaran dan drift secara otomatis (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hubungkan transmiter berat ke Modbus/EtherNet-IP. 2. Kirim tren <em>zero drift</em> ke dasbor edge. 3. Lanjutkan ke sistem kontrol robotik.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah menuntaskan seluruh 18 bab ini, pembaca siap merancang, mengintegrasikan, dan mengaudit sistem pengukuran gaya maupun timbangan industri. Latihan: tentukan satu parameter prediktif yang layak dipantau pada silo pabrik Anda.</p>
  <h4>Batas Cakupan</h4><p>Penutup sintesis seri Buku 42.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian 18 bab secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan analitik AI cloud tanpa memastikan dasar mekanis dan kalibrasi lapangan sudah benar.</p>
  </details>
</details>
