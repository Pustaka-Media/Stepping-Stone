<h1>Merayap sampai Putus: Creep dan Patah Tegangan (Stress Rupture)</h1>

<h2>Daftar Bab Buku 45</h2>

<p><strong>Batas Cakupan:</strong> Fenomena creep dan suhu homolog T_H; tiga tahap kurva regangan (primer Andrade, sekunder stasioner, tersier); hukum pangkat Norton dan ketergantungan suhu Arrhenius (beserta penentuan konstanta n, Q, dan B dari data uji ASTM E139/ISO 204); kurva patah tegangan (stress rupture), batas umur 100.000 jam, relasi Monkman-Grant dan MMG; parameter waktu-suhu Larson-Miller (LMP), Orr-Sherby-Dorn, dan Manson-Haferd; batas ekstrapolasi uji pendek; penetapan tegangan izin creep ASME Section II Part D/B31.1 dan faktor reduksi las W (retak Tipe IV); batas deformasi izin dan aturan fraksi umur Robinson (termasuk pengantar API 579 Part 10); relaksasi tegangan baut dan creep gasket flensa suhu tinggi; pengantar interaksi creep-fatigue (ASME NH); pengaruh oksidasi/kerak internal; inspeksi kavitasi Neubauer, creep pips, dan PAUT/TOFD; pembanding polimer/beton/keramik; serta studi kasus pipa uap utama P91 dan bilah turbin gas. TIDAK membahas mekanika patahan lengkap K_Ic/CTOD/C* (milik Buku 46), kelelahan siklus (Buku 42-43), dan patah getas suhu rendah (Buku 44).</p>

<details>
<summary><h2>Bab 1: Fenomena Creep, Suhu Homolog, dan Tiga Tahap Kurva Regangan</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka mengenalkan creep sebagai deformasi plastis lambat yang bergantung waktu pada tegangan konstan di bawah kuat luluh suhu ruang.</p>
  <details>
  <summary><h3>A. Definisi Creep dan Perbedaannya dengan Deformasi Elastis/Plastis Sesaat</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sebuah logam bisa terus memanjang sedikit demi sedikit pada beban tetap di bawah Sy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan creep dari deformasi elastis instan dan kelelahan siklik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Regangan bertambah terhadap waktu walaupun tegangan konstan.</li>
    <li>Terjadi meski tegangan jauh di bawah kuat luluh suhu ruang.</li>
    <li>Konsekuensi perubahan dimensi dan patah tegangan (stress rupture).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>epsilon(t) (- atau %): regangan total terhadap waktu t (jam); epsilon_0: regangan instan saat beban mula-mula dipasang.</p>
  <h4>Rumus &amp; prosedur</h4><p>epsilon_total(t) = epsilon_0 + epsilon_c(t), dengan epsilon_c(t) adalah komponen regangan creep bergantung waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang baja berpanjang awal L_0 = 500 mm diuji pada 550 derajat C mengalami regangan instan epsilon_0 = 0,0008 (0,40 mm). Setelah 10.000 jam, total panjang menjadi 503,4 mm (regangan total 0,0068). Maka regangan creep murni epsilon_c = 0,0068 - 0,0008 = 0,0060 (0,60% atau 3,00 mm). Latihan: hitung pertambahan panjang akibat creep jika epsilon_c = 0,012 pada L_0 = 250 mm (kunci: 3,00 mm).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perilaku mekanikal makro; analisis dislokasi mikroskopik mendalam tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi pembedaan suhu homolog pada Subbab 1B. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 (Bagian Creep), Wiley.</p>
  </details>
  <details>
  <summary><h3>B. Ambang Suhu Homolog T_H sebagai Pemicu Creep Signifikan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan skala Kelvin absolut terhadap titik leleh T_m untuk menilai apakah creep wajib dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung suhu homolog T_H dan menentukan apakah suatu komponen masuk rezim creep.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rumus T_H = T / T_m dalam satuan Kelvin.</li>
    <li>Aturan rekayasa logam: creep mulai signifikan saat T_H >= 0,35 hingga 0,40 (atau 0,3 pada baja karbon tertentu).</li>
    <li>Contoh pembanding: timbal merayap di suhu ruang, baja pada ~400 derajat C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>T (K): suhu operasi absolut = T(derajat C) + 273,15; T_m (K): suhu leleh absolut material.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung T_H = (T_operasi_C + 273,15) / (T_leleh_C + 273,15). Bila T_H >= 0,35, wajib lakukan evaluasi creep.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa baja karbon (T_m ≈ 1.500 derajat C = 1.773 K) beroperasi pada 450 derajat C (723 K) -> T_H = 723 / 1.773 = 0,408 (>= 0,35, creep aktif!). Bandingkan dengan timbal (T_m = 327 derajat C = 600 K) di suhu ruang 27 derajat C (300 K) -> T_H = 0,50 (merayap sangat cepat!). Latihan: hitung T_H aluminium (T_m = 660 derajat C) pada suhu 200 derajat C (kunci: T_H = 0,507, sangat rawan creep).</p>
  <h4>Batas Cakupan</h4><p>Suhu batas eksak untuk tiap grade paduan tetap merujuk ke tabel tegangan izin ASME BPVC Section II Part D.</p>
  <h4>Keterkaitan</h4><p>Menjadi penyaring awal sebelum membaca kurva creep tiga tahap di Subbab 1C. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Tiga Tahap Kurva Creep: Primer, Sekunder, dan Tersier</h3></summary>
  <p><strong>Catatan:</strong> Membaca perubahan kemiringan (laju regangan) sepanjang umur komponen dari start-up hingga patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali ketiga rezim kurva creep dari plot regangan terhadap waktu.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Primer (transient): laju melambat akibat pengerasan regangan.</li>
    <li>Sekunder (steady-state): laju minimum konstan epsilon_dot_min.</li>
    <li>Tersier (accelerating): laju melonjak akibat rongga mikro dan penyusutan luas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>epsilon_dot = d_epsilon / dt (h^-1 atau %/h): laju regangan creep sesaat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kemiringan garis lurus terpanjang di bagian tengah kurva untuk memperoleh epsilon_dot_min = Delta_epsilon / Delta_t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesimen uji pada 550 derajat C menunjukkan regangan 0,0020 pada t = 200 jam dan 0,0070 pada t = 700 jam (rentang linear sekunder). Laju creep minimum = (0,0070 - 0,0020) / (700 - 200) = 0,000010 h^-1 (atau 0,0010 %/jam). Latihan: berapa tambahan regangan selama 5.000 jam bila laju tetap konstan? (kunci: 0,050 atau 5,0%).</p>
  <h4>Batas Cakupan</h4><p>Pada beberapa paduan sangat getas, tahap sekunder bisa sangat pendek dan langsung masuk tersier.</p>
  <h4>Keterkaitan</h4><p>Mengarah langsung ke pendalaman masing-masing tahap di Bab 2. <strong>Sumber:</strong> ASTM E139-24 / ISO 204:2023, Standard Test Methods for Conducting Creep, Creep-Rupture, and Stress-Rupture Tests of Metallic Materials.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Kenaikan Tegangan dan Suhu terhadap Bentuk Kurva</h3></summary>
  <p><strong>Catatan:</strong> Mengapa menaikkan suhu 25 derajat C saja bisa memangkas umur komponen hingga separuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi perubahan tinggi regangan instan, kemiringan sekunder, dan waktu patah saat T atau sigma naik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tegangan naik -> regangan instan lebih besar, laju sekunder lebih curam, t_r lebih pendek.</li>
    <li>Suhu naik -> laju sekunder melonjak eksponensial, t_r anjlok drastis.</li>
    <li>Pada tegangan dan suhu sangat rendah, tahap tersier mungkin tidak tercapai dalam 100.000 jam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_r (jam): waktu patah tegangan (time to rupture).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati bahwa d(log t_r)/dT jauh lebih sensitif pada suhu tinggi dibanding variasi beban ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja 2,25Cr-1Mo diuji pada 100 MPa. Pada 540 derajat C umur patah ~40.000 jam; jika suhu naik menjadi 570 derajat C (+30 derajat C saja), umur patah bisa jatuh di bawah 10.000 jam (turun > 75%!). Latihan: mengapa pengendalian suhu boiler jauh lebih kritis daripada fluktuasi tekanan kecil? (kunci: karena laju creep bergantung secara eksponensial terhadap 1/T).</p>
  <h4>Batas Cakupan</h4><p>Analisis kuantitatif hubungan suhu dan tegangan diuraikan pada Bab 3 dan Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjembatani intuisi grafik ke persamaan Norton-Arrhenius Bab 3. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 (Bagian Creep), Wiley.</p>
  </details>
  <details>
  <summary><h3>E. Konsep Uji Creep vs Uji Stress Rupture (ASTM E139 / ISO 204)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tujuan dua pengujian laboratorium suhu tinggi yang sering tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis data uji yang tepat sesuai target desain (batas regangan vs batas patah).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Uji Creep: tegangan rendah, fokus pada laju epsilon_dot_min dan waktu mencapai regangan 1%.</li>
    <li>Uji Stress Rupture: tegangan lebih tinggi, dijalankan sampai spesimen putus untuk mencatat t_r.</li>
    <li>Toleransi suhu tungku standar +-2 derajat C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Creep test: target data deformasi kecil; Stress-rupture test: target data umur patah t_r dan reduksi luas saat putus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan data Creep untuk komponen ber-celah sempit (bilah turbin), dan data Stress Rupture untuk komponen bertekanan (pipa uap, boiler).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: celah ujung bilah turbin uap ke casing hanya 1,5 mm. Jika bilah memanjang > 1% selama 100.000 jam, bilah akan menggesek casing jauh sebelum putus. Oleh sebab itu, desainer bilah turbin memprioritaskan data Uji Creep! Latihan: komponen mana yang lebih mengutamakan batas waktu patah t_r? (kunci: pipa boiler atau tabung tungku).</p>
  <h4>Batas Cakupan</h4><p>Prosedur kalibrasi ekstensometer dan tungku laboratorium dirujuk langsung ke ASTM E139-24 / ISO 204:2023.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan sumber data bagi seluruh rumus Bab 3 hingga Bab 9. <strong>Sumber:</strong> ASTM E139-24 / ISO 204:2023, Standard Test Methods for Conducting Creep, Creep-Rupture, and Stress-Rupture Tests of Metallic Materials.</p>
  </details>
  <details>
  <summary><h3>F. Perbedaan Batas Desain Creep dengan Batas Desain Suhu Rendah (Buku 44)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak terjadi pencampuran konsep antara patah getas dingin dan merayap panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan Buku 45 secara akurat pada peta desain berdasarkan rentang suhu operasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Suhu dingin (< DBTT): Buku 44 (patah getas cepat, energi Charpy).</li>
    <li>Suhu ruang hingga hangat: Buku 38-43 (luluh statik & kelelahan siklus).</li>
    <li>Suhu tinggi (T_H >= 0,35): Buku 45 (creep dan stress rupture).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Peta rezim suhu desain mekanikal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa T_H pada suhu maksimum (Buku 45) dan suhu minimum/uji hidrostatik (Buku 44) secara terpisah untuk satu peralatan yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa uap superheated beroperasi di 540 derajat C (T_H ≈ 0,46 -> wajib cek creep Buku 45). Namun saat pabrik shutdown musim dingin untuk uji hidrostatik air 10 derajat C, cek keselamatan getas tetap merujuk Buku 44! Latihan: buku mana yang dipakai jika pipa hanya bekerja pada +120 derajat C? (kunci: Buku 38-43, karena T_H baja ≈ 0,22 < 0,35).</p>
  <h4>Batas Cakupan</h4><p>Korosi antarbutir/SCC dirujuk ke Buku Material dan Metalurgi terkait.</p>
  <h4>Keterkaitan</h4><p>Menjaga keterkaitan yang tajam dengan Buku 44 dan seluruh rumpun. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Tahap Primer, Sekunder Stasioner, dan Tersier Menuju Putus</h2></summary>
<p><strong>Catatan:</strong> Menguraikan ciri fisik dan implikasi rekayasa masing-masing tahap kurva creep serta rumus sederhana regangan primer.</p>
  <details>
  <summary><h3>A. Tahap Primer (Transient Creep) dan Persamaan Andrade</h3></summary>
  <p><strong>Catatan:</strong> Melambatnya laju creep akibat kesetimbangan awal antara pengerasan regangan dan pemulihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan regangan creep tahap awal menggunakan pendekatan hukum pangkat waktu.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kenaikan kerapatan dislokasi menghambat deformasi baru.</li>
    <li>Bentuk klasik Andrade: epsilon_p(t) = beta * t^(1/3).</li>
    <li>Waktu singkat namun menyumbang sebagian regangan awal baut/flensa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>beta (h^-1/3): koefisien material creep primer; t (jam): waktu pembebanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>epsilon(t) = epsilon_0 + beta * t^(1/3) untuk memperkirakan regangan awal sebelum memasuki laju stasioner.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila beta = 0,0004 h^(-1/3) dan epsilon_0 = 0,0006, maka pada t = 1.000 jam regangan primer tambahan adalah 0,0004 * (1000)^(1/3) = 0,0040 (0,40%), sehingga total regangan = 0,0046. Latihan: hitung regangan primer pada t = 8.000 jam (kunci: 0,0080 atau 0,80%).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku setelah tahap tersier dimulai.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemetaan tahap dari Bab 1C. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 13 (Creep and Stress Rupture), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Tahap Sekunder (Steady-State) sebagai Dasar Desain Umur Panjang</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan dinamis antara pengerasan regangan dan pemulihan termal (recovery).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung estimasi linear pertambahan regangan selama puluhan ribu jam operasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Laju konstan epsilon_dot_min sebagai parameter paling penting perancangan.</li>
    <li>Porsi waktu terbesar umur komponen dihabiskan di tahap sekunder.</li>
    <li>Aproksimasi linear konservatif epsilon_c(t) ≈ epsilon_dot_min * t.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>epsilon_dot_min (h^-1): laju creep minimum stasioner; t (jam): lama operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>epsilon_total(t) ≈ epsilon_0 + epsilon_p_max + epsilon_dot_min * t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa memiliki epsilon_dot_min = 1,2e-7 h^-1 (0,000012 %/jam) dan regangan awal+primer 0,0015. Setelah 50.000 jam (~5,7 tahun), regangan sekunder = 1,2e-7 * 50.000 = 0,0060 (0,60%) dan regangan total = 0,0075 (0,75% < 1%). Latihan: berapa lama hingga mencapai regangan total 1,0% (0,010)? (kunci: sekitar 70.833 jam).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi ini hanya valid selama komponen belum memasuki tahap tersier.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan langsung hukum Norton pada Bab 3. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Tahap Tersier dan Akselerasi Menuju Patah Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Munculnya kerusakan internal seperti rongga batas butir dan necking yang memicu lonjakan laju creep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa komponen industri harus dipensiunkan sebelum masuk tahap tersier.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Nukleasi dan penggabungan rongga (cavitation) di batas butir.</li>
    <li>Pengurangan luas penampang efektif menaikkan tegangan sejati.</li>
    <li>Ketidakstabilan cepat menuju patah total.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_t (jam): waktu transisi mulai tahap tersier; omega: parameter kerusakan Kachanov-Rabotnov (pengantar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada perancangan aman, pastikan umur operasi target t_desain < t_t (umumnya t_t berada sekitar 50% hingga 70% dari waktu patah t_r).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila uji stress rupture menunjukkan waktu patah rata-rata t_r = 40.000 jam dan tahap tersier mulai pada 60% dari t_r, maka tanda bahaya deformasi cepat muncul di sekitar 24.000 jam. Latihan: sebutkan dua pemicu fisik akselerasi laju pada tahap tersier (kunci: rongga antarbutir dan penyusutan penampang/necking).</p>
  <h4>Batas Cakupan</h4><p>Model kerusakan kontinum Kachanov penuh tidak diuraikan mendalam di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke inspeksi rongga creep di Bab 19. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 13 (Creep and Stress Rupture), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Daktilitas Patah Creep pada Beban Tinggi vs Beban Rendah</h3></summary>
  <p><strong>Catatan:</strong> Mengapa patah creep umur panjang bisa tampak jauh lebih getas (sedikit memanjang) dibanding uji cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengantisipasi rendahnya elongasi saat komponen gagal setelah 100.000 jam.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Uji cepat suhu tinggi -> elongasi putus bisa > 30% (transgranular).</li>
    <li>Uji lambat umur panjang -> elongasi turun di bawah 5% (kavitasi intergranular).</li>
    <li>Bahaya kegagalan tanpa tanda pembengkakan besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>EL_r (%): persen perpanjangan saat putus pada uji stress rupture.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai EL_r pada rentang waktu 100 jam vs 10.000 jam dari lembar data paduan sebelum menetapkan batas inspeksi pembengkakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: paduan baja tahan panas menunjukkan EL_r = 28% pada uji 50 jam tetapi merosot ke EL_r = 6% pada uji 30.000 jam. Inspektor tidak boleh menunggu pipa menggelembung 15% baru menggantinya! Latihan: mengapa retak intergranular mendominasi pada beban rendah waktu lama? (kunci: difusi atom dan kavitasi batas butir memiliki waktu cukup untuk berkembang).</p>
  <h4>Batas Cakupan</h4><p>Menegaskan pentingnya pemantauan mikrostruktur (replika metalografi) di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman batas deformasi di Bab 12. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 (Bagian Creep), Wiley.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Peta Deformasi Ashby (Dislokasi vs Difusi) secara Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Pandangan tingkat tinggi bahwa mekanisme dominan bergantung pada pasangan tegangan dan suhu homolog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca secara kualitatif wilayah dislocation creep vs diffusion creep.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sumbu horizontal T/T_m dan sumbu vertikal sigma/G (tegangan dinormalisasi).</li>
    <li>Wilayah tegangan tinggi: dislocation glide/climb (power-law creep).</li>
    <li>Wilayah tegangan sangat rendah & suhu sangat tinggi: difusi Nabarro-Herring / Coble.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>G (GPa): modulus geser material; peta Ashby: grafik dua dimensi mekanisme dominan deformasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta Ashby sebagai alat cek kewajaran apakah ekstrapolasi rumus power-law Norton masih berada dalam satu mekanisme yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila uji lab dilakukan pada sigma/G = 1e-3 (dislocation creep) lalu diekstrapolasi jauh ke sigma/G = 1e-5 (diffusion creep), eksponen n bisa berubah drastis dari ~5 menjadi ~1! Latihan: sebutkan batas bahaya mengekstrapolasi lintas mekanisme Ashby (kunci: prediksi umur meleset jauh karena persamaan laju berubah).</p>
  <h4>Batas Cakupan</h4><p>Mikromekanisme atomik rinci tidak dibahas mendalam sesuai batas cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan awal sebelum Bab 10 tentang bahaya ekstrapolasi. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Hukum Pangkat Norton dan Ketergantungan Suhu Arrhenius</h2></summary>
<p><strong>Catatan:</strong> Menyajikan persamaan teknik paling fundamental untuk memodelkan laju creep sekunder terhadap tegangan dan suhu absolut.</p>
  <details>
  <summary><h3>A. Persamaan Norton Isothermal pada Suhu Konstan</h3></summary>
  <p><strong>Catatan:</strong> Hubungan pangkat sederhana antara laju creep minimum dan tegangan tarik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan laju creep saat tegangan berubah pada satu suhu tetap.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bentuk isothermal: epsilon_dot_min = B * sigma^n.</li>
    <li>Rentang tipikal eksponen n logam: 3 hingga 8 (baja feritik-martensitik modern bahkan > 10).</li>
    <li>Pengaruh dramatis kenaikan tegangan kecil pada n besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>B (h^-1 . MPa^-n): konstanta material bergantung suhu; n (-): eksponen tegangan Norton.</p>
  <h4>Rumus &amp; prosedur</h4><p>epsilon_dot_2 / epsilon_dot_1 = (sigma_2 / sigma_1)^n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja pada 550 derajat C memiliki n = 5,0. Pada sigma_1 = 100 MPa, laju creep adalah 2,0e-6 h^-1. Jika tegangan naik 20% menjadi 120 MPa, laju melonjak menjadi 2,0e-6 * (1,20)^5 = 4,98x10^-6 h^-1 (+149%!). Latihan: hitung rasio kenaikan laju bila tegangan naik 20% pada baja dengan n = 8 (kunci: 4,30 kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Valid pada satu suhu tetap dan satu mekanisme creep dominan.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama bagi perhitungan eksponen di Bab 4. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Norton-Arrhenius Gabungan Tegangan dan Suhu</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan faktor aktivasi termal Boltzmann/Arrhenius untuk variasi suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju creep pada suhu baru menggunakan energi aktivasi Q.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bentuk lengkap: epsilon_dot_min = A * sigma^n * exp(-Q / (R*T)).</li>
    <li>Konstanta gas ideal R = 8,314 J/(mol.K).</li>
    <li>Kewajiban mutlak memasukkan suhu T dalam Kelvin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>A: konstanta pra-eksponensial; Q (J/mol atau kJ/mol): energi aktivasi creep; R = 8,314 J/(mol.K); T (K): suhu absolut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tegangan tetap, rasio laju pada dua suhu berbeda: epsilon_dot_2 / epsilon_dot_1 = exp[ (Q/R) * (1/T_1 - 1/T_2) ].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja memiliki Q = 280 kJ/mol (280.000 J/mol). Pada T_1 = 550 C (823,15 K) laju creep = 1,0e-6 h^-1. Jika suhu naik ke T_2 = 575 C (848,15 K), nilai (Q/R)*(1/T_1 - 1/T_2) = 1,206. Laju melonjak menjadi exp(1,206) = 3,34 kali lipat! Latihan: hitung pengali laju jika suhu turun dari 550 C ke 525 C (kunci: sekitar 0,28 kali semula).</p>
  <h4>Batas Cakupan</h4><p>Nilai Q hanya konstan selama mekanisme difusi tidak berganti.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara matematis dasar fisis parameter Larson-Miller Bab 7. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 (Bagian Creep), Wiley.</p>
  </details>
  <details>
  <summary><h3>C. Perubahan Tegangan Relatif Akibat Kenaikan Suhu Tanpa Mengubah Laju</h3></summary>
  <p><strong>Catatan:</strong> Berapa banyak tekanan operasi harus diturunkan bila suhu tiba-tiba naik 20 derajat C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung derating tegangan agar laju creep tetap aman.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Setarakan laju awal dan laju baru pada Q dan n diketahui.</li>
    <li>Keseimbangan B_1*sigma_1^n = B_2*sigma_2^n.</li>
    <li>Aplikasi langsung pada boiler yang mengalami hot-spot lokal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Derating tegangan (%): penurunan tegangan izin untuk mengompensasi overheating lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_2 / sigma_1 = exp[ -(Q / (n*R)) * (1/T_1 - 1/T_2) ].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan Q = 280 kJ/mol, n = 5, T_1 = 823,15 K, T_2 = 848,15 K (+25 C), maka sigma_2/sigma_1 = exp[ -(280000/(5*8,314))*(1/823,15 - 1/848,15) ] = 0,786 (harus menurunkan tegangan sebesar 21,4%!). Latihan: jika n = 8, apakah persentase derating tegangan lebih kecil atau lebih besar? (kunci: lebih kecil, sekitar 14,0%).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kondisi steady-state tanpa memperhitungkan oksidasi dinding.</p>
  <h4>Keterkaitan</h4><p>Mengantar ke contoh desain pipa uap di Bab 11. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Bentuk Tegangan Ekivalen von Mises untuk Creep Multiaksial</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi tegangan silinder bertekanan (hoop dan aksial) ke satu nilai tegangan creep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan ekivalen von Mises pada dinding pipa uap bertekanan dalam.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pipa dinding tipis: sigma_theta = p*r/t, sigma_z = p*r/(2t), sigma_r ≈ 0.</li>
    <li>Nilai sigma_vm = (sqrt(3)/2) * sigma_theta = 0,866 * p*r/t.</li>
    <li>Konversi laju creep multiaksial menurut aturan Prandtl-Reuss.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_theta (MPa): tegangan keliling (hoop); sigma_vm (MPa): tegangan ekivalen von Mises.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan sigma_vm ke hukum Norton untuk menaksir laju creep keliling dominan pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa uap (r = 150 mm, t = 15 mm, p = 12 MPa) memiliki sigma_theta = 12*150/15 = 120 MPa dan sigma_z = 60 MPa. Tegangan ekivalen von Mises sigma_vm = 0,866 * 120 = 103,9 MPa. Latihan: hitung sigma_vm bila tekanan naik ke 15 MPa (kunci: 129,9 MPa).</p>
  <h4>Batas Cakupan</h4><p>Untuk pipa berdinding tebal (t/r > 0,1), gunakan persamaan referensi diameter rata-rata (Mean Diameter Formula ASME) atau Lamé.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tegangan pipa dengan Bab 11 dan Bab 19. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Hukum Norton-Bailey untuk Menyertakan Regangan Primer</h3></summary>
  <p><strong>Catatan:</strong> Perluasan hukum pangkat ketika waktu operasi pendek sehingga creep primer tidak dapat diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali bentuk persamaan Norton-Bailey dengan parameter pangkat waktu m.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bentuk: epsilon_c = K * sigma^n * t^m (dengan 0 < m < 1).</li>
    <li>Saat m = 1, persamaan kembali ke hukum Norton linear terhadap waktu.</li>
    <li>Penggunaan luas dalam perangkat lunak FEA (ANSYS/Abaqus).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>m (-): eksponen pengerasan waktu (umumnya 0,3 hingga 0,7 pada creep primer).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju creep sesaat d_epsilon/dt = m * K * sigma^n * t^(m-1), yang menurun seiring berjalannya waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila m = 0,5, regangan creep pada t = 4.000 jam adalah sqrt(4000/1000) = 2 kali regangan pada 1.000 jam (bukan 4 kali seperti tahap sekunder!). Latihan: nilai m berapa yang menunjukkan laju creep konstan terhadap waktu? (kunci: m = 1,0).</p>
  <h4>Batas Cakupan</h4><p>Input FEA creep memerlukan kurva material terkalibrasi penuh dari uji ASTM E139.</p>
  <h4>Keterkaitan</h4><p>Melengkapi persamaan Andrade dari Bab 2A. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 13 (Creep and Stress Rupture), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>F. Kesalahan Umum: Menggunakan Satuan Celcius dalam Persamaan Arrhenius</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan besarnya galat fatal jika lupa menambahkan 273,15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu selalu melakukan pemeriksaan satuan Kelvin sebelum menekan tombol eksponensial.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rasio 1/T tidak bersifat invarian terhadap pergeseran titik nol.</li>
    <li>Cek dimensi Q/(R*T) harus tak berdimensi.</li>
    <li>Aturan cek cepat: nilai T untuk baja creep selalu di atas ~650 K.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konversi mutlak: T(K) = T(derajat C) + 273,15.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan Q dan R memakai satuan energi yang sepadan (keduanya J/mol atau keduanya kJ/mol).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila Q = 280 kJ/mol tetapi dimasukkan sebagai 280 (bukan 280.000) bersama R = 8,314 J/(mol.K), nilai Q/(R*T) menjadi 0,0409 (seharusnya 40,92!), menghasilkan error prediksi tak masuk akal. Latihan: selalu cek orde nilai Q/(R*T) baja pada suhu creep, biasanya berada di rentang berapa? (kunci: sekitar 35 hingga 45).</p>
  <h4>Batas Cakupan</h4><p>Aturan yang sama berlaku untuk parameter Larson-Miller di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi numerik di seluruh perhitungan buku. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 (Bagian Creep), Wiley.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu dalam derajat Celcius atau lupa mengonversi Q dari kJ/mol menjadi J/mol ke dalam fungsi exp(-Q/RT).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Penentuan Eksponen Tegangan n dan Energi Aktivasi Q dari Data Uji</h2></summary>
<p><strong>Catatan:</strong> Mengubah titik-titik hasil uji laboratorium menjadi konstanta persamaan Norton-Arrhenius secara tepat.</p>
  <details>
  <summary><h3>A. Menghitung Eksponen Tegangan n dari Dua Titik Uji Isothermal</h3></summary>
  <p><strong>Catatan:</strong> Langkah linearisasi log-log pada suhu konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan nilai n langsung dari dua hasil uji ASTM E139.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ambil logaritma natural kedua sisi: ln(epsilon_dot) = ln(B) + n*ln(sigma).</li>
    <li>Kemiringan garis lurus adalah n = ln(rate_2/rate_1) / ln(sigma_2/sigma_1).</li>
    <li>Identifikasi mekanisme dari besaran n.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n = ln(epsilon_dot_2 / epsilon_dot_1) / ln(sigma_2 / sigma_1) (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kedua titik berada pada suhu identik dan sama-sama diambil dari tahap sekunder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja pada 550 derajat C memberi laju 2,0e-6 h^-1 pada 100 MPa dan 1,2e-5 h^-1 pada 150 MPa. Diperoleh n = ln(12/2) / ln(150/100) = ln(6) / ln(1,5) = 4,42 (menunjukkan mekanisme dislocation creep!). Latihan: hitung n jika laju pada 150 MPa adalah 2,0e-5 h^-1 (kunci: n = 5,68).</p>
  <h4>Batas Cakupan</h4><p>Data lapangan dengan lebih dari 3 titik sebaiknya dihitung dengan regresi linear kuadrat terkecil.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung persamaan Bab 3A. <strong>Sumber:</strong> ASTM E139-24 / ISO 204:2023, Standard Test Methods for Conducting Creep, Creep-Rupture, and Stress-Rupture Tests of Metallic Materials.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Energi Aktivasi Q dari Plot Arrhenius (ln rate vs 1/T)</h3></summary>
  <p><strong>Catatan:</strong> Linearisasi data pada tegangan konstan namun suhu uji bervariasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak Q dalam kJ/mol dari dua suhu uji yang berbeda.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ambil logaritma natural: ln(epsilon_dot) = ln(C) - (Q/R)*(1/T).</li>
    <li>Rumus Q = R * ln(rate_2/rate_1) / (1/T_1 - 1/T_2).</li>
    <li>Membandingkan Q terhitung terhadap Q difusi diri atom besi (~250-300 kJ/mol).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Q (J/mol): energi aktivasi tampak (apparent activation energy).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan R = 8,314 J/(mol.K) dan ubah hasil ke kJ/mol dengan membagi 1.000.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tegangan tetap 120 MPa, laju creep pada 550 C (823,15 K) adalah 4,0e-6 h^-1 dan pada 600 C (873,15 K) adalah 3,6e-5 h^-1. Diperoleh Q = 8,314 * ln(9) / (1/823,15 - 1/873,15) = 262,6 kJ/mol (konsisten dengan difusi kisi baja!). Latihan: hitung Q jika laju pada 600 C adalah 2,0e-5 h^-1 (kunci: sekitar 192 kJ/mol).</p>
  <h4>Batas Cakupan</h4><p>Q tampak baja paduan kuat tinggi dapat melampaui 400 kJ/mol akibat interaksi presipitat.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman konstanta C Larson-Miller Bab 7. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>C. Menemukan Nilai B dan A serta Verifikasi Ulang terhadap Data Asli</h3></summary>
  <p><strong>Catatan:</strong> Langkah substitusi balik untuk memastikan persamaan hasil regresi akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung konstanta pra-eksponensial B dan menguji residu prediksi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hitung B = epsilon_dot_1 / sigma_1^n.</li>
    <li>Verifikasi kembali prediksi pada titik 2.</li>
    <li>Pemeriksaan persen galat sebelum persamaan dipakai mendesain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Residu relatif (%): selisih prediksi terhadap data ukur dibagi data ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung galat pada minimal satu titik uji independen di luar titik kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan n = 4,42 dari Subbab 4A, B = 2,0e-6 / 100^4,42 = 2,89x10^-15 h^-1.MPa^(-4,42). Uji balik pada sigma = 150 MPa: B * 150^4,42 = 1,20x10^-5 h^-1 (cocok tepat dengan 1,2e-5!). Latihan: hitung ulang prediksi laju pada 150 MPa bila B dibulatkan menjadi 2,9e-15 dan n = 4,4 (kunci: 1,09e-5 h^-1, meleset 8,8% dari data uji 1,20e-5 h^-1!).</p>
  <h4>Batas Cakupan</h4><p>Jangan membulatkan n menjadi satu desimal bila B sudah dihitung dari n penuh.</p>
  <h4>Keterkaitan</h4><p>Memastikan akurasi numerik persamaan Norton. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Membedakan Kemiringan Ganda (Break in Slope) pada Data Uji Panjang</h3></summary>
  <p><strong>Catatan:</strong> Mengapa satu nilai n atau Q sering gagal jika rentang tegangan terlalu lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala perubahan mekanisme creep pada grafik log-log.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Garis lurus yang patah melandai atau menukik pada tegangan rendah.</li>
    <li>Penyebab: oksidasi, koarsening karbida, atau perubahan mekanisme difusi.</li>
    <li>Peringatan untuk tidak memakai garis tegangan tinggi untuk memprediksi tegangan rendah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Inflection / break in slope: titik patah kemiringan kurva tegangan vs laju creep.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan data menjadi rezim tegangan tinggi dan rezim tegangan rendah bila R^2 regresi tunggal turun di bawah 0,95.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja Cr-Mo menunjukkan n = 7,5 pada 150-220 MPa, namun turun ke n = 4,0 pada 60-120 MPa. Memakai n = 7,5 untuk memprediksi 80 MPa akan meremehkan laju creep secara berbahaya! Latihan: mengapa koarsening karbida membuat creep makin cepat pada uji lama? (kunci: jarak antar partikel melebar sehingga hambatan dislokasi melemah).</p>
  <h4>Batas Cakupan</h4><p>Fenomena yang sama muncul pada kurva stress rupture Bab 5.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kewaspadaan ekstrapolasi pada Bab 10. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 13 (Creep and Stress Rupture), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Praktik Pengolahan Data Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Daftar cek validitas data sebelum diserahkan ke tim perancang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun lembar parameter creep yang rapi dan dapat diaudit.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Cantumkan suhu, tegangan, satuan, jumlah sampel, dan durasi uji terlama.</li>
    <li>Sertakan rentang validitas tegangan (sigma_min hingga sigma_max).</li>
    <li>Hindari ekstrapolasi lebih dari 1 dekade waktu tanpa verifikasi kode.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang validitas parameter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis parameter selalu dalam paket lengkap: (A, n, Q, rentang T, rentang sigma, sumber referensi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: paket valid menulis 'Baja P91: n = 9,2, rentang 550-625 C dan 100-180 MPa, durasi uji hingga 15.000 jam (ASTM E139)'. Latihan: sebutkan satu risiko utama bila rentang validitas tak dicantumkan (kunci: insinyur berikutnya bisa memakai rumus tersebut di luar domain berlakunya).</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok konstanta Norton menuju analisis waktu patah di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar menuju Bab 5. <strong>Sumber:</strong> ASTM E139-24 / ISO 204:2023, Standard Test Methods for Conducting Creep, Creep-Rupture, and Stress-Rupture Tests of Metallic Materials.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kurva Patah Tegangan (Stress Rupture) dan Batas Umur 100.000 Jam</h2></summary>
<p><strong>Catatan:</strong> Membaca grafik log sigma vs log t_r untuk menaksir kekuatan patah jangka panjang komponen pembangkit dan kilang.</p>
  <details>
  <summary><h3>A. Bentuk Kurva Stress Rupture Isothermal dan Sifat Empirisnya</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan mendasar antara kurva S-N kelelahan (tanpa batas waktu) dan kurva stress rupture (waktu patah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kuat patah 1.000, 10.000, dan 100.000 jam dari grafik standar.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tidak ada batas daya tahan mendatar pada suhu creep.</li>
    <li>Baja pada suhu tinggi pada akhirnya pasti putus seiring bertambahnya waktu.</li>
    <li>Definisi SR_100k = kekuatan patah rata-rata pada 100.000 jam (~11,4 tahun).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>SR_100k (MPa): tegangan rata-rata yang menyebabkan patah pada tepat 100.000 jam; t_r (jam): waktu patah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi tahun ke jam: 1 tahun = 8.760 jam (sehingga 100.000 jam ≈ 11,42 tahun; 200.000 jam ≈ 22,83 tahun).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembangkit listrik uap dirancang untuk umur 200.000 jam operasi kontinu. Dalam satuan tahun, 200.000 / 8.760 = 22,8 tahun. Jika ada shutdown pemeliharaan 760 jam/tahun (8.000 jam kerja/tahun), maka umur kalender menjadi 25 tahun! Latihan: berapa jam dalam 30 tahun operasi pada 8.000 jam/tahun? (kunci: 240.000 jam).</p>
  <h4>Batas Cakupan</h4><p>Untuk tegangan rendah yang tak mungkin diuji 11 tahun di lab, gunakan Larson-Miller (Bab 7).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data waktu patah ke aturan desain ASME di Bab 11. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Log-Linear antara Tegangan dan Waktu Patah</h3></summary>
  <p><strong>Catatan:</strong> Aproksimasi pangkat t_r = C_r * sigma^(-k) pada satu suhu tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung prediksi waktu patah pada tegangan berbeda dari dua data rupture.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kemiringan garis log sigma vs log t_r bernilai -1/k.</li>
    <li>Kesamaan orde k dengan eksponen tegangan Norton n.</li>
    <li>Kepekaan ekstrem umur terhadap perubahan beban kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>k (-): eksponen kemiringan kurva stress rupture (t_r sebanding sigma^(-k)).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_r2 / t_r1 = (sigma_1 / sigma_2)^k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja pada 600 derajat C putus dalam 1.000 jam pada 120 MPa dan dalam 10.000 jam pada 85 MPa. Nilai k = ln(10.000/1.000) / ln(120/85) = 6,68. Jika tegangan diturunkan ke 70 MPa, umur prediksi naik menjadi 10.000 * (85/70)^6,68 = 36.562 jam! Latihan: hitung t_r jika tegangan dinaikkan ke 135 MPa (kunci: sekitar 455 jam).</p>
  <h4>Batas Cakupan</h4><p>Hanya valid dalam satu rentang kemiringan kurva tanpa break-in-slope.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar bagi faktor keamanan waktu Bab 11. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Kurva Isokronus dan Kurva Regangan Spesifik (0,1%, 0,5%, 1,0%)</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan kurva target deformasi di sebelah kiri kurva patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca tegangan yang menghasilkan tepat 1% regangan dalam 100.000 jam.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kurva 1% creep strain selalu terletak di bawah kurva rupture.</li>
    <li>Penggunaan kurva 0,1% hingga 0,2% pada rotor dan bilah turbin presisi.</li>
    <li>Batas perbandingan S_1%,100k vs SR_100k.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S_1%,100k (MPa): tegangan yang menyebabkan tepat 1% regangan creep dalam 100.000 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil nilai paling kecil antara batas regangan izin dan batas patah tegangan yang diberi faktor keamanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 550 derajat C, sebuah baja paduan memiliki SR_100k = 135 MPa dan S_1%,100k = 98 MPa. Untuk komponen ber-celah sempit, tegangan desain dibatasi oleh 98 MPa (bukan 135 MPa!). Latihan: mengapa selisih 98 MPa vs 135 MPa kecil pada baja getas? (kunci: karena total regangan sebelum putus memang kecil).</p>
  <h4>Batas Cakupan</h4><p>Kurva isokronus rinci diambil dari buku data material (ASME / ECCC / NIMS).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke batas regangan total Bab 12. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 13 (Creep and Stress Rupture), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Sebaran (Scatter Band) Data Stress Rupture +-20% Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Mengapa standar Eropa dan ASME menetapkan batas bawah (minimum) sebesar ~80% nilai rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan faktor sebaran 0,80 pada data rata-rata saat melakukan estimasi awal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Variasi antar peleburan (heat-to-heat scatter) sangat lebar pada uji panjang.</li>
    <li>Nilai rata-rata berarti probabilitas patah 50%.</li>
    <li>Aturan praktis batas bawah minimum: sigma_min ≈ 0,80 * sigma_rata-rata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Scatter band: pita sebaran data uji rupture sekitar +-20% tegangan di sekitar garis rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk estimasi aman, kalikan kuat patah rata-rata SR_avg dengan 0,80 (atau gunakan data minimum resmi standar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila SR_100k rata-rata suatu pipa baja adalah 110 MPa, maka estimasi batas bawah minimum untuk menghindari kegagalan dini adalah 0,80 * 110 = 88,0 MPa. Dalam kode ASME, nilai tersebut masih dibagi lagi faktor keamanan (Bab 11). Latihan: berapa faktor keamanan waktu setara jika sigma dikalikan 0,80 pada k = 6? (kunci: (1/0,80)^6 = 3,81 kali lebih lama).</p>
  <h4>Batas Cakupan</h4><p>Untuk komponen nuklir atau pesawat terbang, gunakan analisis statistik penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan rasional bagi faktor keamanan di Bab 11. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>E. Arti Fisik Patah Takik (Notch Strengthening vs Notch Weakening)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sebagian baja ulet justru hidup lebih lama ketika bertakik di bawah beban creep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan material peka-takik (notch brittle) vs tahan-takik pada suhu tinggi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Triaksialitas takik menghambat laju creep efektif pada baja ulet (notch strengthening).</li>
    <li>Sebaliknya, baja rendah daktilitas gagal dini pada dasar takik (notch weakening).</li>
    <li>Pentingnya memeriksa data uji batang bertakik untuk baut suhu tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio kekuatan takik = SR_bertakik / SR_mulus (> 1: menguat; < 1: melemah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib periksa rasio kekuatan takik pada spesifikasi baut suhu tinggi (misal ASTM A193 B16).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah paduan superalloy memiliki SR_mulus = 200 MPa namun SR_bertakik = 140 MPa (rasio 0,70 < 1,0), paduan tersebut sangat peka takik dan dilarang dipakai untuk baut ulir tajam pada suhu tersebut! Latihan: kondisi apa yang membuat rasio kekuatan takik > 1,0? (kunci: material cukup ulet untuk merelaksasi konsentrasi tegangan dan triaksialitas menahan creep).</p>
  <h4>Batas Cakupan</h4><p>Analisis konsentrasi tegangan elastis statik Kt tetap merujuk Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan baut suhu tinggi di Bab 14. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 13 (Creep and Stress Rupture), McGraw-Hill.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Relasi Monkman-Grant untuk Menghubungkan Laju Creep dan Waktu Patah</h2></summary>
<p><strong>Catatan:</strong> Menguraikan hubungan empiris sederhana yang memungkinkan taksiran t_r hanya dari data laju creep sekunder.</p>
  <details>
  <summary><h3>A. Persamaan Klasik Monkman-Grant dan Konstanta C_MG</h3></summary>
  <p><strong>Catatan:</strong> Mengapa perkalian laju creep minimum dengan waktu patah cenderung konstan pada satu keluarga logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung prediksi waktu patah t_r dari epsilon_dot_min dan konstanta C_MG.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rumus: epsilon_dot_min^m_MG * t_r = C_MG (sering disederhanakan m_MG ≈ 1).</li>
    <li>Arti fisik C_MG saat m_MG = 1 sebagai regangan daktilitas creep efektif.</li>
    <li>Keunggulan menghemat waktu pengujian lab.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>C_MG (- atau %): konstanta Monkman-Grant; m_MG (-): eksponen (tipikal 0,8 hingga 1,0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila m_MG = 1, maka t_r ≈ C_MG / epsilon_dot_min.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja Cr-Mo memiliki C_MG = 0,04 (4%) dengan m_MG = 1,0. Jika pengukuran laju creep sekunder memberi epsilon_dot_min = 2,0e-6 h^-1, prediksi waktu patah t_r = 0,04 / 2,0e-6 = 20.000 jam (~2,3 tahun). Latihan: berapa t_r bila epsilon_dot_min turun ke 4,0e-7 h^-1? (kunci: 100.000 jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk material yang mengalami penurunan daktilitas ekstrem di akhir umur.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data Norton (Bab 3) ke kurva Stress Rupture (Bab 5). <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Modifikasi Monkman-Grant (MMG) yang Menyertakan Regangan Putus</h3></summary>
  <p><strong>Catatan:</strong> Perbaikan akurasi ketika daktilitas putus berubah jauh antara uji cepat dan uji lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami alasan penambahan variabel regangan gagal epsilon_f.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rumus MMG: epsilon_dot_min^m * t_r / epsilon_f = C_MMG.</li>
    <li>Mengompensasi perubahan daktilitas intergranular.</li>
    <li>Rentang aplikasi pada baja tahan karat austenitik dan superalloy.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>epsilon_f (-): regangan total saat putus pada uji stress rupture.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila epsilon_f turun seiring umur makin panjang, prediksi t_r Monkman-Grant biasa akan terlalu optimis sehingga wajib dikoreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada uji cepat epsilon_f = 0,25 dan t_r/C sesuai prediksi. Bila pada beban rendah epsilon_f jatuh ke 0,05 (seperlima), estimasi umur turun drastis menjadi sebanding seperlima kali semula! Latihan: mengapa MMG lebih akurat daripada MG klasik pada paduan getas? (kunci: memperhitungkan penurunan daktilitas patah).</p>
  <h4>Batas Cakupan</h4><p>Nilai epsilon_f pada umur panjang tetap harus diambil dari literatur material teruji.</p>
  <h4>Keterkaitan</h4><p>Melengkapi catatan daktilitas pada Subbab 2D. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 13 (Creep and Stress Rupture), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>C. Mengestimasi Umur Sisa dari Pengukuran Laju Deformasi Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan hasil ukur diameter pipa dengan prediksi kasar sisa waktu sebelum gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai Monkman-Grant untuk skrining darurat komponen beroperasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mengukur epsilon_dot dari dua inspeksi diameter berjarak beberapa tahun.</li>
    <li>Memasukkan ke t_r = C_MG / epsilon_dot.</li>
    <li>Aturan kehati-hatian bila komponen sudah mulai memasuki tahap tersier.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Laju regangan keliling pipa = (Delta_D / D_0) / Delta_t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung epsilon_dot_lapangan, bandingkan terhadap ambang C_MG / t_desain; jadwalkan penggantian jauh sebelum mencapai t_r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa uap berdiameter D_0 = 300 mm memuai 0,90 mm dalam 10.000 jam. Regangan = 0,90/300 = 0,0030, sehingga laju = 3,0e-7 h^-1. Dengan C_MG konservatif = 0,03 (3%), taksiran total umur t_r = 0,03 / 3,0e-7 = 100.000 jam. Latihan: bila pipa sudah bekerja 60.000 jam, berapa sisa umur teoritis? (kunci: sekitar 40.000 jam, perlu inspeksi replika metalografi!).</p>
  <h4>Batas Cakupan</h4><p>Data lapangan wajib dikalibrasi terhadap suhu operasi sesungguhnya dan bebas pengaruh korosi luar.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung bersama prosedur inspeksi lapangan Bab 19. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan Monkman-Grant untuk Paduan Berpresipitat Tidak Stabil</h3></summary>
  <p><strong>Catatan:</strong> Kapan perubahan mikrostruktur merusak validitas konstanta C_MG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi jenis baja modern yang perlu kehati-hatian ekstra.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pengasaran karbida dan pembentukan fasa Laves/sigma selama puluhan ribu jam.</li>
    <li>Penurunan tiba-tiba daktilitas pada baja 9Cr-1Mo (P91/T91) bila salah perlakuan panas.</li>
    <li>Pentingnya konfirmasi uji jangka panjang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fasa sigma/Laves: endapan intermetalik getas yang dapat tumbuh pada suhu operasi tinggi jangka panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa tidak ada lonjakan tajam dalam kurva laju creep terhadap waktu pada catatan monitoring.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja tahan karat austenitik 316H yang terpapar 650 derajat C selama > 50.000 jam dapat membentuk fasa sigma getas yang memangkas nilai C_MG jauh di bawah nilai uji 1.000 jam. Latihan: sebutkan tindakan verifikasi paling aman bila dugaan fasa getas muncul (kunci: pemeriksaan replika metalografi lapangan).</p>
  <h4>Batas Cakupan</h4><p>Detail transformasi fasa dirujuk ke buku metalurgi superalloy/baja tahan panas.</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan praktis sebelum membahas Larson-Miller di Bab 7. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis: Memilih Pendekatan Norton vs Monkman-Grant vs Larson-Miller</h3></summary>
  <p><strong>Catatan:</strong> Peta kapan menggunakan masing-masing alat analisis creep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan alat tercepat dan paling akurat berdasarkan jenis data yang dimiliki.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Norton-Arrhenius: bila target berupa deformasi/regangan kecil.</li>
    <li>Monkman-Grant: bila hanya punya laju sekunder tapi butuh taksiran t_r.</li>
    <li>Larson-Miller: standar industri utama bila punya data waktu patah pada suhu lebih tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks alat analisis creep industri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih alat sesuai format data uji yang tersedia pada lembar spesifikasi material.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk merancang pipa uap berdasarkan data uji 1.000 jam pada 625 derajat C guna memprediksi umur 100.000 jam pada 560 derajat C, pilihan standar industri nomor satu adalah Parameter Larson-Miller (Bab 7). Latihan: alat mana yang paling tepat untuk menghitung laju pemuaian bilah turbin? (kunci: hukum Norton-Arrhenius).</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok dasar pemodelan laju dan waktu patah.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan langsung ke Parameter Larson-Miller Bab 7. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Parameter Larson-Miller (LMP) dan Konversi Satuan Kelvin/Rankine</h2></summary>
<p><strong>Catatan:</strong> Menguraikan parameter waktu-suhu paling populer di dunia untuk merangkum dan mengekstrapolasi data patah tegangan.</p>
  <details>
  <summary><h3>A. Persamaan Dasar Larson-Miller dan Penurunan Ringkas dari Arrhenius</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana hukum eksponensial suhu dan logaritma waktu disatukan menjadi satu kurva induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan bentuk P = T*(C + log10(t_r)) dari laju creep Arrhenius.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Asumsi waktu patah berbanding terbalik dengan laju creep sekunder.</li>
    <li>Mengubah eksponen ke logaritma basis 10.</li>
    <li>Menyatukan banyak kurva isothermal menjadi satu Master Curve tegangan vs LMP.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>LMP / P (K atau R): parameter Larson-Miller; T (K atau R): suhu absolut; t_r (jam): waktu patah; C (-): konstanta material.</p>
  <h4>Rumus &amp; prosedur</h4><p>P = T * [ C + log10(t_r) ], dengan t_r dalam jam. Inversinya: t_r = 10^( P/T - C ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen dirancang bertahan t_r = 100.000 jam (log10 = 5,0) pada suhu T = 500 derajat C (773,15 K) dengan C = 20. Nilai LMP = 773,15 * (20 + 5) = 19.329 K (sering ditulis 19,33 dalam skala LMP/1000). Latihan: hitung LMP untuk t_r = 10.000 jam pada suhu 550 derajat C (823,15 K) dengan C = 20 (kunci: 19.756 K).</p>
  <h4>Batas Cakupan</h4><p>Satuan waktu wajib dalam jam (h) agar konstanta C ≈ 20 tetap sah.</p>
  <h4>Keterkaitan</h4><p>Mengambil prasyarat Arrhenius dari Subbab 3B. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>B. Nilai Konstanta C Berdasarkan Jenis Material (20 hingga 30)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa baja karbon memakai C ≈ 20 sedangkan baja martensitik 9Cr (P91) sering memakai C ≈ 25 hingga 30.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih konstanta C yang cocok dan menghindari pencampuran nilai C antar kurva.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Baja karbon dan Cr-Mo rendah (misal 2,25Cr-1Mo): C ≈ 20.</li>
    <li>Baja tahan karat austenitik: C ≈ 15 hingga 20.</li>
    <li>Baja martensitik krom tinggi (P91/T91): C ≈ 25 hingga 30 menurut Tamura et al. (2013).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>C (-): konstanta spesifik hasil regresi garis konvergen pada plot log(t_r) vs 1/T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib selalu gunakan nilai C yang persis sama dengan nilai C yang tertera pada grafik LMP sumber!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada P = 19.329 K (T = 773,15 K, t_r = 100.000 jam, C = 20). Jika grafik dibuat dengan C = 25, angka P-nya berubah drastis menjadi 773,15 * (25 + 5) = 23.194 K! Mencampur grafik C = 25 dengan rumus C = 20 akan menghasilkan error waktu 10^5 kali lipat! Latihan: berapa konstanta C standar bila tidak ada regresi khusus pada baja karbon rendah? (kunci: C = 20).</p>
  <h4>Batas Cakupan</h4><p>Konstanta C yang lebih tinggi pada baja 9Cr (T91/P91) dapat melebih-lebihkan umur bila data uji terlalu pendek.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan keselamatan hitung wajib di Bab 8. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  <h4>Kesalahan umum</h4><p>Membaca angka LMP dari sebuah grafik berketerangan C = 25 lalu memasukkannya ke rumus dengan C = 20 sehingga prediksi umur meleset ribuan kali lipat.</p>
  </details>
  <details>
  <summary><h3>C. Konversi Satuan LMP antara Skala Kelvin (SI) dan Rankine (US)</h3></summary>
  <p><strong>Catatan:</strong> Prosedur anti-salah saat membaca grafik dari literatur Amerika Serikat (Rankine & ksi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi nilai LMP dari satuan Rankine ke Kelvin tanpa galat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hubungan T(R) = T(F) + 459,67 = 1,8 * T(K).</li>
    <li>Hubungan LMP(K) = LMP(R) / 1,8.</li>
    <li>Konversi tegangan: 1 ksi = 6,895 MPa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>LMP(R): satuan derajat Rankine (umum di literatur lama GE/API); LMP(K): satuan Kelvin (SI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengubah nilai sumbu LMP(R) ke LMP(K), cukup bagi dengan 1,8. Jangan menambahkan atau mengurangi 273 atau 460 pada nilai LMP!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: grafik Amerika menunjukkan LMP = 36.000 (dalam satuan Rankine, C = 20). Nilai dalam satuan Kelvin adalah 36.000 / 1,8 = 20.000 K. Pada suhu 527 derajat C (800,15 K), waktu patah t_r = 10^(20.000/800,15 - 20) = 98.927 jam! Latihan: konversikan LMP = 41.400 R ke satuan Kelvin (kunci: 23.000 K).</p>
  <h4>Batas Cakupan</h4><p>Periksa apakah sumbu grafik menggunakan skala LMP/1000 (harus dikali 1.000 terlebih dahulu).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan latihan pembacaan grafik di Bab 8. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Desain Uji Dipercepat: Mencari Suhu Uji Setara untuk Umur 100.000 Jam</h3></summary>
  <p><strong>Catatan:</strong> Cara laboratorium memampatkan umur 11 tahun menjadi hanya beberapa ratus jam uji pada suhu lebih tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung suhu uji laboratorium yang ekivalen dengan kondisi operasi nyata.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menetapkan nilai LMP target dari kondisi layanan (T_op, t_op).</li>
    <li>Memilih durasi uji lab praktis (misal t_uji = 100 jam atau 1.000 jam).</li>
    <li>Menghitung T_uji = LMP / (C + log10(t_uji)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>T_uji (K): suhu pengujian dipercepat di laboratorium; t_uji (jam): durasi uji lab.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_uji = T_op * [ (C + log10(t_op)) / (C + log10(t_uji)) ].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen bekerja 100.000 jam pada 500 C (773,15 K, C = 20) sehingga LMP = 19.329 K. Agar dapat diuji putus dalam 100 jam (log10 = 2) pada tegangan sama, suhu uji lab adalah T_uji = 19.329 / (20 + 2) = 878,6 K (605,4 derajat C!). Latihan: hitung suhu uji lab jika durasi diperpanjang menjadi 1.000 jam (kunci: 567,2 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Waspadai bahwa suhu uji yang dinaikkan terlalu tinggi bisa memicu perubahan fasa logam yang tidak terjadi di suhu operasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan kritik batas ekstrapolasi Bab 10. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Sensitivitas Umur LMP terhadap Kenaikan Suhu +20 C</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan efek katastropik dari kenaikan suhu kecil akibat fouling kerak boiler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung berapa kali lebih cepat pipa pecah saat mengalami hot-spot +20 derajat C.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kenaikan suhu kecil menurunkan eksponen LMP/T - C secara tajam.</li>
    <li>Contoh klasik tabung boiler yang terselimuti kerak oksida.</li>
    <li>Urgensi pemantauan suhu dinding dengan termokopel atau pirometer.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio pengurangan umur = t_r,baru / t_r,lama = 10^[ LMP * (1/T_baru - 1/T_lama) ].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan T dalam Kelvin untuk membandingkan waktu patah sebelum dan sesudah kenaikan suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa dirancang LMP = 20.000 K (C = 20) beroperasi pada 527 C (800 K) -> t_r = 10^(25-20) = 100.000 jam. Akibat kerak dalam pipa, suhu logam naik menjadi 557 C (830 K) (+30 C). Umur jatuh ke 10^(20.000/830 - 20) = 12.485 jam (hilang 87,5% umur!). Latihan: hitung sisa umur bila suhu naik hanya +15 C (815 K) (kunci: sekitar 34.664 jam).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini belum memasukkan penipisan dinding akibat oksidasi (dibahas di Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan nilai praktis nyata perhitungan LMP untuk operasi pabrik. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 (Bagian Creep), Wiley.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi Konsistensi LMP terhadap Satuan Waktu Menit atau Detik</h3></summary>
  <p><strong>Catatan:</strong> Mengapa rumus Larson-Miller berubah nilai C jika waktu tidak dalam jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyesuaikan C apabila menemui publikasi yang memakai satuan detik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>log10(t_detik) = log10(t_jam) + log10(3600) ≈ log10(t_jam) + 3,556.</li>
    <li>Sehingga C_detik = C_jam - 3,556 (sekitar 16,44 jika C_jam = 20).</li>
    <li>Aturan aman: selalu ubah waktu ke jam terlebih dahulu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor konversi logaritmik waktu: 1 jam = 3.600 detik; 1 tahun = 8.760 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika data input diberikan dalam detik atau tahun, konversi t ke jam (h) sebelum memakai C = 20.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: waktu patah 10 tahun dikonversi menjadi 10 * 8.760 = 87.600 jam (log10 = 4,943). Pada T = 800 K dan C = 20, nilai LMP = 800 * (20 + 4,943) = 19.954 K. Latihan: ubah 500 menit ke satuan jam (kunci: 8,33 jam).</p>
  <h4>Batas Cakupan</h4><p>Menjaga ketelitian numerik seluruh latihan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menutup teori LMP dan masuk ke latihan terpadu di Bab 8. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Latihan Membaca dan Mengekstrapolasi Waktu Patah dari Kurva Larson-Miller</h2></summary>
<p><strong>Catatan:</strong> Latihan beruntun menyelesaikan empat tipe soal rekayasa paling umum menggunakan kurva induk LMP.</p>
  <details>
  <summary><h3>A. Tipe 1: Menentukan Waktu Patah t_r dari Tegangan dan Suhu Diketahui</h3></summary>
  <p><strong>Catatan:</strong> Langkah baku dari nilai sigma menuju pembacaan grafik LMP lalu kalkulasi t_r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu patah komponen dari tabel LMP baja 2,25Cr-1Mo.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Langkah 1: hitung tegangan ekivalen kerja sigma.</li>
    <li>Langkah 2: baca nilai LMP yang cocok dengan sigma.</li>
    <li>Langkah 3: hitung t_r = 10^(LMP/T - C).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kurva ilustratif baja Cr-Mo (C = 20): pada 100 MPa -> LMP = 19.800 K; pada 80 MPa -> LMP = 20.600 K; pada 60 MPa -> LMP = 21.500 K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan t_r dalam jam dan ubah pula ke tahun (bagi 8.760).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa baja bekerja pada sigma = 100 MPa (LMP = 19.800 K, C = 20) dan suhu 550 C (823,15 K). Diperoleh LMP/T - C = 4,054, sehingga t_r = 10^4,054 = 11.322 jam (~1,29 tahun). Latihan: hitung t_r bila tegangan diturunkan ke 80 MPa (LMP = 20.600 K) (kunci: sekitar 106.100 jam atau 12,1 tahun).</p>
  <h4>Batas Cakupan</h4><p>Angka tabel pada latihan bersifat ilustratif; desain resmi wajib membaca kurva ASTM/ECCC/NIMS.</p>
  <h4>Keterkaitan</h4><p>Langsung melatih penerapan rumus Bab 7A. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Tipe 2: Menentukan Tegangan Maksimum Izin untuk Umur Target 100.000 Jam</h3></summary>
  <p><strong>Catatan:</strong> Arah balik dari target umur menuju penentuan tekanan/ketebalan minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung LMP kebutuhan lalu memilih tegangan desain aman.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hitung LMP_target = T * (C + log10(100.000)).</li>
    <li>Cari sigma yang berkorespondensi pada kurva LMP.</li>
    <li>Terapkan faktor keamanan desain (sebaran & kode).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>LMP_target = T * (C + 5) (K) untuk umur tepat 100.000 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung LMP_target, interpolasi nilai sigma dari grafik, lalu bagi dengan faktor keamanan tegangan kode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target 100.000 jam pada 540 C (813,15 K, C = 20) memberi LMP_target = 813,15 * 25 = 20.329 K. Pada kurva ilustratif Subbab 8A (100 MPa di 19.800 K; 80 MPa di 20.600 K), interpolasi linear memberi sigma_rata ≈ 86,8 MPa. Dengan faktor keamanan sebaran 0,80 -> sekitar 69,4 MPa. Latihan: hitung LMP_target untuk 200.000 jam pada 540 C (kunci: 20.573 K).</p>
  <h4>Batas Cakupan</h4><p>Untuk desain resmi bejana tekan, pakai langsung tabel S izin ASME Section II Part D.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi Bab 11 (Batas Tegangan Desain Creep). <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Tipe 3: Menentukan Suhu Operasi Maksimum yang Diizinkan</h3></summary>
  <p><strong>Catatan:</strong> Menjawab pertanyaan operasional saat pabrik ingin menaikkan suhu demi efisiensi termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas atas suhu T_max untuk umur target tetap.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ukur LMP sesuai tegangan kerja aktual.</li>
    <li>Selesaikan T_max = LMP / (C + log10(t_target)).</li>
    <li>Konversi kembali ke derajat Celcius.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>T_max (derajat C): suhu logam maksimum yang masih memenuhi target umur t_target.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_max(C) = [ LMP / (C + log10(t_target)) ] - 273,15.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen bekerja pada sigma = 80 MPa (LMP = 20.600 K, C = 20) dan wajib bertahan t_target = 100.000 jam (log10 = 5). Maka T_max = 20.600 / 25 = 824,0 K = 550,9 derajat C. Latihan: berapa T_max bila umur target cukup 50.000 jam? (kunci: 560,9 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Periksa batas oksidasi material; peningkatan suhu di atas batas oksidasi tetap dilarang meski LMP cukup.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke risiko oksidasi Bab 18. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>D. Tipe 4: Perbandingan Dua Kandidat Paduan pada Suhu Kerja Identik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun keputusan seleksi material berbasis grafik LMP berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih paduan lebih unggul dari perbandingan LMP pada tegangan dan umur sama.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bandingkan tegangan izin masing-masing paduan pada LMP_target.</li>
    <li>Hitung rasio tebal dinding pipa akibat selisih tegangan izin.</li>
    <li>Pertimbangkan biaya per kg paduan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi ketebalan: t_paduan_B / t_paduan_A ≈ sigma_izin_A / sigma_izin_B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih paduan dengan rasio (biaya per kg / kekuatan izin) paling ekonomis dan memenuhi batas ketahanan oksidasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada LMP = 20.500 K, baja P22 (2,25Cr-1Mo) menahan ~72 MPa sedangkan baja P91 (9Cr-1Mo-V) menahan ~145 MPa (dua kali lebih kuat!). Artinya pipa P91 bisa dibuat setengah ketebalan pipa P22, memangkas berat dan tegangan termal secara drastis! Latihan: mengapa pipa tipis juga menguntungkan untuk siklus start-stop? (kunci: gradien suhu melintasi dinding lebih kecil sehingga tegangan termal turun).</p>
  <h4>Batas Cakupan</h4><p>P91 memiliki persyaratan pengelasan dan PWHT jauh lebih ketat daripada P22.</p>
  <h4>Keterkaitan</h4><p>Menjadi persiapan studi kasus pipa P91 di Bab 21. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Umum: Menginterpolasi Tegangan secara Linear pada Rentang Lebar</h3></summary>
  <p><strong>Catatan:</strong> Kapan interpolasi log-tegangan jauh lebih akurat dibanding interpolasi linear biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari error saat membaca titik tengah kurva LMP yang melengkung.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Plot standar sering memakai sumbu log(sigma) vs LMP.</li>
    <li>Interpolasi linear antar dua titik yang sangat berjauhan memicu error konservatif/optimis.</li>
    <li>Gunakan titik pengapit terdekat atau regresi polinomial resmi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Interpolasi log-sigma: log(sigma) = log(s1) + (LMP - P1)*(log(s2/s1))/(P2 - P1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa apakah sumbu vertikal grafik berskala linear atau logaritmik sebelum menginterpolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada rentang 60 MPa (P = 21.500) hingga 100 MPa (P = 19.800), titik tengah P = 20.650 memberi hasil linear 80,0 MPa tetapi hasil logaritmik = 77,5 MPa (selisih 2,5 MPa!). Latihan: mengapa selisih membesar di rentang tegangan sangat lebar? (kunci: karena kelengkungan kurva eksponensial semakin curam).</p>
  <h4>Batas Cakupan</h4><p>Menutup latihan LMP dan beralih ke parameter alternatif pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan terhadap Orr-Sherby-Dorn dan Manson-Haferd. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Alternatif Parameter Waktu-Suhu: Orr-Sherby-Dorn dan Manson-Haferd</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan dua metode korelasi selain Larson-Miller yang kerap memberikan hasil lebih presisi pada baja modern tertentu.</p>
  <details>
  <summary><h3>A. Parameter Orr-Sherby-Dorn (OSD) Berbasis Energi Aktivasi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk OSD langsung dari garis sejajar plot log(t_r) vs 1/T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan asumsi grafis garis sejajar OSD dari garis konvergen LMP.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bentuk: P_OSD = log10(t_r) - Q / (2,303 * R * T).</li>
    <li>Cocok untuk material dengan energi aktivasi stabil Q konstan.</li>
    <li>Perbedaan bentuk dengan Larson-Miller.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>P_OSD (-): parameter Orr-Sherby-Dorn; 2,303 ≈ ln(10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada suhu dan tegangan baru: log10(t_r) = P_OSD(sigma) + Q / (2,303 * R * T).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja memiliki P_OSD = -12,5 pada sigma = 100 MPa dan Q = 280.000 J/mol. Pada T = 823,15 K (550 C), suku Q/(2,303*8,314*823,15) = 17,77. Maka log10(t_r) = -12,5 + 17,77 = 5,27, memberi t_r ≈ 185.612 jam. Latihan: asumsi geometris apa yang membedakan OSD dari LMP? (kunci: garis isostress di plot log(t_r) vs 1/T sejajar, bukan memotong di sumbu 1/T=0).</p>
  <h4>Batas Cakupan</h4><p>Wajib menggunakan Q yang cocok dengan sumber grafik OSD.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan terhadap Subbab 7A. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 13 (Creep and Stress Rupture), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Parameter Manson-Haferd (MH) untuk Ekstrapolasi Baja 9Cr</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sejumlah standar modern menyukai Manson-Haferd untuk memprediksi umur jangka panjang P91.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung parameter Manson-Haferd dari koordinat titik konvergen (T_a, log t_a).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bentuk: P_MH = (T - T_a) / (log10(t_r) - log10(t_a)).</li>
    <li>Dua konstanta bebas (T_a, log t_a) memberi fleksibilitas lebih tinggi dari satu konstanta C LMP.</li>
    <li>Mengurangi bias optimis pada baja martensitik kuat tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>T_a (K atau C): suhu titik konvergen empiris; log t_a (-): logaritma waktu titik konvergen.</p>
  <h4>Rumus &amp; prosedur</h4><p>log10(t_r) = log10(t_a) + (T - T_a) / P_MH(sigma).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kurva MH memberi T_a = 400 K, log t_a = 15, dan P_MH = -40 K pada sigma = 100 MPa. Pada suhu T = 823,15 K, log10(t_r) = 15 + (823,15 - 400)/(-40) = 4,42, memberi t_r ≈ 26.378 jam. Latihan: berapa banyak konstanta material empiris pada MH dibanding LMP? (kunci: 2 konstanta pada MH vs 1 konstanta pada LMP).</p>
  <h4>Batas Cakupan</h4><p>Memerlukan data uji lebih banyak dan tersebar agar titik konvergen stabil.</p>
  <h4>Keterkaitan</h4><p>Menjawab keterbatasan LMP baja 9Cr dari Subbab 7B. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Ringkas Tiga Parameter (LMP, OSD, MH)</h3></summary>
  <p><strong>Catatan:</strong> Matriks kelebihan, kekurangan, dan kecenderungan konservatisme ketiga model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih parameter paling tepat berdasarkan jumlah data uji yang tersedia.</p>
  <h4>Poin bahasan</h4><ul>
    <li>LMP: paling luas, cukup 1 konstanta C, risiko optimis pada P91 bila uji pendek.</li>
    <li>OSD: fisik jelas berbasis Q, baik untuk baja karbon sederhana.</li>
    <li>MH: paling fleksibel untuk baja paduan kompleks, butuh banyak data.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan jumlah parameter: LMP (1: C), OSD (1: Q), MH (2: T_a, log t_a).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam praktik rekayasa, bila data memungkinkan, jalankan LMP dan MH secara paralel untuk memeriksa sensitivitas ekstrapolasi umur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila LMP memprediksi 120.000 jam tetapi MH memprediksi 75.000 jam pada data pendek, desainer konservatif harus membatasi umur layanan atau menginvestigasi mikrostruktur baja tersebut. Latihan: parameter mana yang paling umum ditemukan pada katalog pabrikan pipa uap? (kunci: Larson-Miller).</p>
  <h4>Batas Cakupan</h4><p>Standar ECCC juga menggunakan model multilinear regresi parametrik modern.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan menuju analisis batas ekstrapolasi Bab 10. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>D. Memahami Peran Regresi ECCC untuk Sertifikasi Material Eropa</h3></summary>
  <p><strong>Catatan:</strong> Sekilas tentang pengumpulan ribuan titik uji jangka panjang lintas negara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghargai mengapa kode resmi tidak mengandalkan satu uji pendek.</p>
  <h4>Poin bahasan</h4><ul>
    <li>European Creep Collaborative Committee (ECCC) mengumpulkan data hingga > 100.000 jam.</li>
    <li>Analisis statistik untuk memastikan batas bawah aman (lower bound).</li>
    <li>Pengurangan risiko kegagalan prematur pada baja baru seperti Grade 91 dan Grade 92.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ECCC: konsorsium riset Eropa yang memvalidasi data kuat creep jangka panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk proyek pembangkit kritis, selalu utamakan nilai tegangan izin dari tabel ASME/EN/ECCC dibanding regresi pribadi dari 3 titik lab.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada awal pengenalan baja P91 tahun 1990-an, prediksi awal berbasis uji pendek terlalu optimis ~20% sehingga standar internasional menurunkan tegangan izinnya setelah data uji 100.000 jam terkumpul! Latihan: pelajaran utama dari revisi tegangan izin P91 tersebut adalah? (kunci: data uji pendek berisiko mengabaikan degradasi fasa jangka panjang).</p>
  <h4>Batas Cakupan</h4><p>Menegaskan pentingnya ketertelusuran data material.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke Bab 10. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Sumber Data Waktu-Suhu untuk Desain</h3></summary>
  <p><strong>Catatan:</strong> Hierarki keandalan sumber data dari paling resmi hingga taksiran kasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rujukan data yang sahih untuk dokumen perhitungan teknis.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tingkat 1: Tabel tegangan izin kode resmi (ASME II-D / EN 13445).</li>
    <li>Tingkat 2: Kurva ECCC / NIMS / datasheet pabrikan bersertifikat.</li>
    <li>Tingkat 3: Korelasi pribadi uji pendek (hanya untuk skrining awal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Hierarki kepercayaan data desain creep.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat selalu sumber tingkat berapa yang dipakai dalam laporan desain beserta margin keamanannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perhitungan tebal pipa uap utama PLTU wajib memakai Tingkat 1 (ASME B31.1 / II-D). Korelasi LMP pribadi hanya boleh dipakai untuk analisis awal atau evaluasi sisa umur komponen yang suhu aktualnya menyimpang. Latihan: mengapa Tingkat 3 tidak boleh dipakai sendirian untuk bejana tekan publik? (kunci: ketidakpastian ekstrapolasi dan tidak ada validasi kode).</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok parameter waktu-suhu.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan ke Bab 10. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Batas Ekstrapolasi Data Uji Pendek ke Umur Puluhan Ribu Jam</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan batas aman aturan ekstrapolasi waktu (rule of 3x to 10x) agar prediksi umur tidak meleset fatal.</p>
  <details>
  <summary><h3>A. Aturan Rasio Waktu Ekstrapolasi Maksimum (Faktor 3x hingga 10x)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa mengekstrapolasi uji 100 jam ke umur 100.000 jam (1.000x!) sangat berbahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai apakah suatu ekstrapolasi waktu patah masih berada dalam batas etika rekayasa.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Standar ISO/ECCC umumnya membatasi ekstrapolasi aman hingga ~3x durasi uji terlama (maks ~10x dengan hati-hati).</li>
    <li>Untuk validasi 100.000 jam, diperlukan data uji minimum 10.000 hingga 30.000 jam.</li>
    <li>Bahaya mengabaikan degradasi termal jangka panjang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor ekstrapolasi E_t = t_target / t_uji_terlama (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E_t = t_target / t_uji_terlama. Beri tanda peringatan tinggi jika E_t > 10.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang insinyur ingin memprediksi umur 100.000 jam hanya dari data uji terlama 200 jam. Faktor ekstrapolasi E_t = 100.000 / 200 = 500 kali lipat (jauh melampaui batas aman 3x-10x!). Latihan: berapa durasi uji minimum yang disarankan jika batas ekstrapolasi ketat 3x dipakai untuk target 90.000 jam? (kunci: 30.000 jam).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada sertifikasi material baru maupun investigasi sisa umur.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali peringatan Peta Ashby Bab 2E. <strong>Sumber:</strong> ASTM E139-24 / ISO 204:2023, Standard Test Methods for Conducting Creep, Creep-Rupture, and Stress-Rupture Tests of Metallic Materials.</p>
  </details>
  <details>
  <summary><h3>B. Fenomena Sigmoidal Drop-Off akibat Ketidakstabilan Mikrostruktur</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana kurva tegangan patah bisa tiba-tiba menukik tajam di atas 30.000 jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa garis lurus LMP dapat meleset ke sisi tidak aman.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Presipitasi fasa rapuh (Laves, Z-phase pada baja 9Cr) setelah waktu panjang.</li>
    <li>Pengasaran karbida mengurangi hambatan gerak dislokasi.</li>
    <li>Oksidasi permukaan mengurangi tebal efektif spesimen kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sigmoidal drop-off: penurunan tiba-tiba kemiringan kurva kuat patah pada waktu sangat panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tambahkan faktor keamanan tegangan (Bab 11) ketika menggunakan data dari baja paduan baru tanpa riwayat 100.000 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kurva uji baja baru menunjukkan penurunan landai hingga 10.000 jam (seolah tahan 120 MPa pada 100.000 jam), namun pada 40.000 jam fasa penguat mulai larut sehingga titik aktual 100.000 jam jatuh menjadi hanya 92 MPa (meleset 23%!). Latihan: mengapa fasa baru ini tak tampak pada uji dipercepat suhu sangat tinggi? (kunci: proses difusi dan nukleasi fasa berbeda di suhu lebih tinggi).</p>
  <h4>Batas Cakupan</h4><p>Penjelasan kimia presipitat rinci merujuk ke buku metalurgi.</p>
  <h4>Keterkaitan</h4><p>Memperkuat temuan ECCC pada Subbab 9D. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Uji Spesimen Tipis Terlalu Sensitif terhadap Oksidasi</h3></summary>
  <p><strong>Catatan:</strong> Bias geometris ketika kerak oksida memakan bagian besar diameter spesimen uji lab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kehilangan kekuatan mekanis sejati dari kehilangan luas akibat oksidasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Spesimen lab berdiameter kecil (6 mm) vs dinding pipa tebal (30 mm).</li>
    <li>Jika kerak oksida memakan 0,15 mm di sekeliling permukaan, luas berkurang drastis pada spesimen kecil.</li>
    <li>Pengaruhnya pada perumusan umur pipa tebal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio kehilangan luas akibat ketebalan oksida Delta_t pada diameter d: 1 - ((d - 2*Delta_t)/d)^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungkan laju oksidasi lingkungan secara terpisah dari sifat creep dasar material.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila oksidasi memakan 0,15 mm dari permukaan, pada spesimen lab d = 6,0 mm luas berkurang menjadi 1 - (5,7/6,0)^2 = 9,7%! Sementara pada pipa tebal t = 30 mm (satu sisi), ketebalan hanya berkurang 0,5%. Latihan: apakah efek oksidasi ini membuat data spesimen tipis cenderung konservatif atau terlalu optimis? (kunci: cenderung konservatif karena lebih cepat putus di lab).</p>
  <h4>Batas Cakupan</h4><p>Pendalaman laju oksidasi gas panas dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri spesimen ASTM E139 ke aplikasi pipa. <strong>Sumber:</strong> ASTM E139-24 / ISO 204:2023, Standard Test Methods for Conducting Creep, Creep-Rupture, and Stress-Rupture Tests of Metallic Materials.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Desain Aman Saat Data Jangka Panjang Belum Tersedia</h3></summary>
  <p><strong>Catatan:</strong> Tiga langkah rekayasa menghadapi ketidakpastian ekstrapolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan lapisan pengaman ketika merancang dengan material baru.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pakai faktor keamanan lebih besar dari standar.</li>
    <li>Rancang suhu operasi lebih rendah 10-20 derajat C sebagai margin.</li>
    <li>Jadwalkan inspeksi berkala (monitoring diameter/replika) pada paruh awal umur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Program manajemen umur creep: integrasi margin desain + inspeksi awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan tegangan desain dengan faktor tambahan 0,80 hingga 0,85 bila E_t > 10 dan wajibkan titik inspeksi pada jam ke-25.000.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen turbin eksperimental memakai paduan baru dengan durasi uji lab baru 3.000 jam untuk target 30.000 jam (E_t = 10). Solusi aman: turunkan tegangan desain 15% dan jadwalkan inspeksi tak merusak pada jam ke-10.000. Latihan: berapa kali lipat umur bertambah jika tegangan turun 15% pada k = 6? (kunci: sekitar 2,65 kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Tetap wajib mengikuti izin regulator keselamatan untuk peralatan bertekanan.</p>
  <h4>Keterkaitan</h4><p>Mengantar ke penetapan tegangan izin kode pada Bab 11. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi Kelaikan Data Creep sebelum Desain</h3></summary>
  <p><strong>Catatan:</strong> Daftar cek empat pertanyaan untuk mengaudit grafik atau rumus creep dari pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menolak ekstrapolasi tidak sah dalam tinjauan dokumen.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Apakah durasi uji terlama dicantumkan?</li>
    <li>Apakah nilai konstanta C (LMP) atau Q (OSD) tertulis jelas?</li>
    <li>Apakah rentang suhu dan mekanisme sesuai kondisi operasi?</li>
    <li>Apakah efek oksidasi dan scatter +-20% sudah diperhitungkan?</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Daftar cek audit data creep.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan keempat pertanyaan ini sebelum mengunci tebal dinding komponen suhu tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lembar brosur pemasok menulis 'umur 100.000 jam pada 600 C' tanpa mencantumkan nilai C, durasi uji terlama, maupun scatter minimum. Dokumen tersebut tidak sah sebagai dasar desain akhir! Latihan: informasi paling penting apa yang hilang jika hanya tertulis nilai LMP tanpa C? (kunci: konstanta C untuk membalikkan LMP menjadi waktu t_r).</p>
  <h4>Batas Cakupan</h4><p>Menutup paruh pertama (teori & pemodelan dasar) dan membuka aplikasi kode desain Bab 11 hingga Bab 21.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang menuju Bab 11. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Batas Tegangan Desain Creep untuk Pipa Uap, Boiler, dan Turbin</h2></summary>
<p><strong>Catatan:</strong> Menguraikan bagaimana kode internasional (ASME BPVC Section II Part D / B31.1) menurunkan tegangan izin S dari data creep.</p>
  <details>
  <summary><h3>A. Tiga Kriteria Creep pada Penetapan Tegangan Izin ASME Section II Part D</h3></summary>
  <p><strong>Catatan:</strong> Aturan baku yang mengambil nilai paling kecil dari tiga uji jangka panjang. Rujukan kode: ASME BPVC Section II Part D (2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan dan menerapkan tiga kriteria penetapan S_allowable ASME.</p>
  <h4>Poin bahasan</h4><ul>
    <li>(1) 100% dari tegangan rata-rata yang memberi laju creep 0,01% per 1.000 jam (1% dalam 100.000 jam).</li>
    <li>(2) 67% dari tegangan rata-rata yang menyebabkan patah dalam 100.000 jam (SR_avg,100k).</li>
    <li>(3) 80% dari tegangan minimum yang menyebabkan patah dalam 100.000 jam (SR_min,100k).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S_allow (MPa): tegangan izin desain ASME; SR_avg,100k dan SR_min,100k (MPa): kuat patah rata-rata dan minimum 100.000 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>S_allow = min( S_0,01%/1000h , 0,67 * SR_avg,100k , 0,80 * SR_min,100k ), dan tidak boleh melebihi batas statik tarik/luluh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja pada 540 derajat C memiliki S_0,01%/1000h = 92 MPa, SR_avg,100k = 130 MPa (0,67x = 87,1 MPa), dan SR_min,100k = 104 MPa (0,80x = 83,2 MPa). Nilai terkecil yang dipilih sebagai S_allow adalah 83,2 MPa! Latihan: kriteria mana yang mengendalikan bila SR_min,100k turun menjadi 95 MPa? (kunci: 0,80*95 = 76,0 MPa).</p>
  <h4>Batas Cakupan</h4><p>Angka resmi untuk kode selalu dibaca langsung dari tabel ASME BPVC Section II Part D edisi terkini.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung konsep Bab 5A, 5C, dan 5D. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Tebal Dinding Minimum Pipa Uap (ASME B31.1)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan tegangan izin creep S_allow ke rumus ketebalan pipa bertekanan tinggi. Rujukan kode: ASME B31.1 (2022) &amp; Section II Part D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tebal minimum t_m pipa uap utama dan membandingkannya dengan kondisi non-creep.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Persamaan B31.1: t_m = P*D_o / [ 2*(S*E*W + P*y) ] + A_corr.</li>
    <li>Faktor pengurangan kekuatan sambungan las W (weld strength reduction factor).</li>
    <li>Tambahan ketebalan korosi dan toleransi pabrik (12,5% pipa seamless).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>P (MPa): tekanan desain; D_o (mm): diameter luar; E: efisiensi las; W: faktor reduksi las suhu tinggi (ASME B31.1); y: koefisien suhu (0,4 s.d. 0,7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan nilai W digunakan pada lasan baja P91/Cr-Mo karena zona HAZ Tipe IV dapat melemah lebih cepat pada suhu creep!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa uap D_o = 323,9 mm, P = 14 MPa, S = 90 MPa, E = 1,0, W = 0,85, y = 0,4, A_corr = 2 mm. Penyebut = 2*(90*1*0,85 + 14*0,4) = 164,2 MPa. Maka t_m = 14*323,9 / 164,2 + 2 = 29,6 mm. Latihan: berapa tebal bila faktor W = 1,0 (diabaikan)? (kunci: 25,7 mm, berbahaya karena kurang 3,9 mm!).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan jadwal pipa (Schedule 160 / XXS) tetap memperhitungkan toleransi tekuk dan korosi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan dampak langsung faktor W pada desain pipa uap P91 (Bab 21). <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Filosofi Desain Boiler (100.000-200.000 jam) vs Mesin Jet (5.000 jam)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa bilah turbin pesawat memakai tegangan jauh lebih tinggi daripada pipa boiler pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan target umur, toleransi regangan, dan pilihan material kedua industri.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Boiler/PLTU: umur 200.000 jam, biaya bahan ditekan, baja Cr-Mo/9Cr.</li>
    <li>Turbin gas/pesawat: umur beberapa ribu jam (panas puncak), wajib superalloy Ni berbiaya tinggi.</li>
    <li>Perbedaan besar nilai tegangan desain terhadap kuat luluh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Design life basis: target jam operasi penuh yang menentukan posisi pada kurva Larson-Miller.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan basis umur komponen terlebih dahulu sebelum menilai apakah sebuah tegangan dianggap 'aman' atau 'berbahaya'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bilah turbin gas berpendingin bisa beroperasi di 950 derajat C pada tegangan 180 MPa selama umur rencana 10.000 jam, sedangkan pipa uap baja P22 pada suhu jauh lebih rendah (560 derajat C) dibatasi sekitar 80 MPa karena dituntut hidup 200.000 jam! Latihan: mengapa superalloy Ni tidak dipakai untuk seluruh pipa boiler PLTU? (kunci: biaya material dan fabrikasi terlampau tinggi).</p>
  <h4>Batas Cakupan</h4><p>Detail metalurgi superalloy nikel dirujuk ke buku Material dan Metalurgi terkait.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan peta suhu-tegangan pada studi kasus penutup Bab 21. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 (Bagian Creep), Wiley.</p>
  </details>
  <details>
  <summary><h3>D. Faktor Reduksi Kekuatan Las (W / WSRF) dan Retak Tipe IV pada Baja 9Cr</h3></summary>
  <p><strong>Catatan:</strong> Alasan krusial mengapa sambungan las pipa suhu tinggi hampir selalu gagal lebih dulu dibanding pelat induk. Rujukan kode: ASME B31.1 / B31.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fenomena keretakan Tipe IV di zona ICHAZ dan cara mengantisipasinya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Retak Tipe IV tumbuh di zona halus/interkritikal (ICHAZ) tepi luar HAZ.</li>
    <li>Penurunan kuat patah las hingga 20% hingga 35% pada umur panjang.</li>
    <li>Penggunaan faktor reduksi W dalam ASME B31.1 / B31.3 dan inspeksi UT/TOFD.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>WSRF (W): Weld Strength Reduction Factor (< 1,0 untuk sambungan las memanjang/melingkar pada rezim creep).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan W < 1,0 sesuai tabel kode pada seluruh sambungan las yang memikul tegangan melingkar atau lentur di rezim creep.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pelat induk baja P91 pada 600 derajat C memiliki SR_100k = 100 MPa tetapi sambungan las hanya mencapai 75 MPa akibat retak Tipe IV, maka W efektif adalah 0,75. Pengelasan penuh memanjang diabaikan sebisa mungkin dengan memakai pipa seamless! Latihan: mengapa pipa uap utama lebih disukai seamless daripada berlas memanjang? (kunci: menghilangkan jalur las longitudinal yang memikul tegangan hoop maksimum).</p>
  <h4>Batas Cakupan</h4><p>Kualifikasi las detail mengikuti ASME Section IX.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman kualitas las suhu tinggi. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>E. Faktor Keamanan Waktu vs Faktor Keamanan Tegangan pada Desain Creep</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa margin 20% tegangan tidak sama dengan margin 20% umur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi faktor keamanan tegangan ke faktor keamanan waktu menggunakan eksponen k.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hubungan F_t = (F_sigma)^k.</li>
    <li>Pada k = 6, faktor keamanan tegangan 1,5 memberi margin waktu 1,5^6 = 11,4 kali lipat!</li>
    <li>Pentingnya konsistensi pelaporan agar tidak salah tafsir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>F_sigma (-): faktor keamanan tegangan; F_t (-): faktor keamanan waktu patah.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_t = (F_sigma)^k. Kebalikannya: F_sigma = F_t^(1/k).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk baja dengan eksponen k = 6, aturan ASME (0,67 * SR_avg -> F_sigma = 1/0,67 = 1,49) sebenarnya menghasilkan faktor keamanan waktu F_t = 1,49^6 = 10,9 kali lipat (jauh lebih dari 1,49x)! Latihan: hitung F_sigma setara jika proyek meminta faktor keamanan waktu F_t = 10 pada k = 5 (kunci: 10^(1/5) = 1,585).</p>
  <h4>Batas Cakupan</h4><p>Sejajar dengan konsep n_N vs n_sigma kelelahan pada Buku 43 Bab 16E.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok penetapan batas tegangan desain. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Batas Deformasi Creep Izin dan Regangan Total selama Umur Rencana</h2></summary>
<p><strong>Catatan:</strong> Menghitung batas regangan desain untuk komponen ber-celah sempit seperti bilah turbin, rotor, dan dudukan bantalan.</p>
  <details>
  <summary><h3>A. Batas Regangan Creep Tipikal Industri (0,1% hingga 2,0%)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa nilai regangan izin sangat bergantung pada toleransi jarak bebas mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan batas regangan izin dengan jenis komponen mesin suhu tinggi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Turbin uap/gas (bilah dan casing): 0,1% hingga 0,2% selama 100.000 jam.</li>
    <li>Pipa uap dan bejana tekan: 1,0% selama 100.000 jam.</li>
    <li>Tabung pemanas tungku (furnace tubes): hingga 2,0% - 5,0% sebelum penggantian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>epsilon_izin (%): batas maksimum regangan creep kumulatif selama umur rencana.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah epsilon_izin ke laju creep maksimum yang diizinkan: epsilon_dot_izin = epsilon_izin / t_umur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bilah turbin sepanjang L = 250 mm memiliki celah ujung ke casing hanya 0,80 mm. Jika disyaratkan maksimum elongasi creep 50% celah (0,40 mm), maka epsilon_izin = 0,40 / 250 = 0,16%. Untuk umur 100.000 jam, laju creep maksimum = 1,60x10^-8 h^-1! Latihan: berapa pertambahan panjang maksimum pipa uap 10 m bila epsilon_izin = 1,0%? (kunci: 100 mm = 0,10 m).</p>
  <h4>Batas Cakupan</h4><p>Tambahkan ekspansi termal elastis alfa*Delta_T*L saat menghitung celah kerja panas!</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data kurva isokronus Bab 5C ke desain dimensi. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Cek Regangan Total Gabungan: Elastis + Termal + Primer + Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perpanjangan total komponen agar tidak terjadi benturan (rubbing) saat start-up.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjumlahkan keempat komponen perpanjangan dengan satuan seragam.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Elastis instan: sigma / E(T) (perhatikan penurunan E pada suhu tinggi!).</li>
    <li>Termal: alfa * (T_op - T_ruang).</li>
    <li>Creep kumulatif: epsilon_p + epsilon_dot_min * t.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>E(T) (GPa): modulus elastisitas pada suhu operasi (menurun ~20% pada baja 550 C dibanding suhu ruang).</p>
  <h4>Rumus &amp; prosedur</h4><p>epsilon_total = sigma/E(T) + alfa*Delta_T + epsilon_p + epsilon_dot_min*t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang baja L = 400 mm bekerja pada 550 C (Delta_T = 530 C, alfa = 13e-6 /C, E(550 C) = 165 GPa) dan sigma = 90 MPa. Regangan elastis = 90/165.000 = 0,00055. Regangan termal = 13e-6*530 = 0,00689. Creep 50.000 jam = 0,0020. Total regangan = 0,0094 (perpanjangan 3,77 mm). Latihan: komponen mana yang terbesar? (kunci: ekspansi termal, 2,76 mm).</p>
  <h4>Batas Cakupan</h4><p>Jangan mencampur pemuaian termal (reversibel) dengan regangan creep (permanen).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis celah turbin di Bab 21. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 & 15, Wiley.</p>
  </details>
  <details>
  <summary><h3>C. Batas Deformasi Keliling pada Tabung Boiler dan Header</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pemuaian diameter luar tabung bertekanan tinggi akibat creep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi kenaikan diameter tabung setelah puluhan ribu jam operasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Regangan keliling epsilon_theta = Delta_D / D_0.</li>
    <li>Hubungan dengan penipisan dinding karena volume plastis konstan (epsilon_theta + epsilon_r + epsilon_z = 0).</li>
    <li>Aturan batas pembengkakan 1% hingga 2% sebagai tanda inspeksi lanjut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>D_0, D_akhir (mm): diameter luar awal dan terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>epsilon_theta = (D_akhir - D_0) / D_0. Jika epsilon_theta mencapai 1% pada baja Cr-Mo, wajib lakukan pemeriksaan replika metalografi!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tabung superheater D_0 = 60,0 mm memuai menjadi D_akhir = 61,2 mm setelah 45.000 jam. Nilai epsilon_theta = 1,2 / 60,0 = 2,0% (peringatan tinggi: melampaui 1%!). Latihan: jika batas 1,5% ditetapkan untuk penggantian, pada diameter berapa tabung wajib diganti? (kunci: 60,9 mm).</p>
  <h4>Batas Cakupan</h4><p>Pastikan pengukuran luar bebas dari ketebalan kerak oksida (Bab 18).</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada inspeksi lapangan Bab 19. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Desain Komponen dengan Batas Laju Creep Menggunakan Hukum Norton</h3></summary>
  <p><strong>Catatan:</strong> Mencari tegangan maksimum yang menjaga regangan tetap di bawah target selama umur penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membalik hukum Norton untuk menentukan luas penampang atau tebal minimum.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hitung epsilon_dot_izin = epsilon_izin / t_umur.</li>
    <li>Selesaikan sigma_izin = (epsilon_dot_izin / B)^(1/n).</li>
    <li>Bandingkan sigma_izin creep dengan S_allowable patah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_izin,regangan (MPa): tegangan maksimum berdasarkan kriteria deformasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_izin = ( (epsilon_izin / t_umur) / B )^(1/n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja pada 550 C memiliki B = 2,0e-16 h^-1.MPa^-5 dan n = 5,0. Untuk membatasi regangan 0,5% (0,005) dalam 50.000 jam, epsilon_dot_izin = 1,0e-7 h^-1. Maka sigma_izin = (1,0e-7 / 2,0e-16)^(1/5) = (5,0e8)^0,2 = 54,9 MPa. Latihan: berapa sigma_izin bila batas regangan diperketat menjadi 0,2%? (kunci: 45,7 MPa).</p>
  <h4>Batas Cakupan</h4><p>Tambahkan faktor keamanan atau cek ulang dengan tabel kode resmi.</p>
  <h4>Keterkaitan</h4><p>Memakai langsung konstanta (B, n) dari Bab 4. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Desain Berbasis Kekuatan vs Berbasis Deformasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kriteria mana yang paling membatasi pada satu kasus nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai desain paling aman dari dua batas berbeda.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Batas kekuatan: S_rup_design = 0,67 * SR_avg.</li>
    <li>Batas deformasi: sigma_izin,regangan.</li>
    <li>Ambil min(S_rup_design, sigma_izin,regangan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S_design,akhir (MPa): tegangan desain pengatur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi keduanya berdampingan dan dokumentasikan kriteria mana yang mengendalikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 550 C, komponen memiliki 0,67*SR_avg = 95 MPa dan sigma_izin,regangan (0,2% dalam 50.000 jam) = 45,7 MPa. Kriteria deformasi jauh lebih ketat dan mengendalikan desain! Latihan: untuk pipa uap terbuka tanpa celah sempit, kriteria mana yang biasanya mengendalikan? (kunci: batas patah/1% regangan).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab deformasi izin sebelum masuk ke operasi beban bertingkat Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar bagi aturan Robinson Bab 13. <strong>Sumber:</strong> Dieter (1986), Mechanical Metallurgy, ed. ke-3, Bab 13 (Creep and Stress Rupture), McGraw-Hill.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aturan Fraksi Umur Robinson untuk Operasi Suhu dan Beban Bertingkat</h2></summary>
<p><strong>Catatan:</strong> Padanan aturan Palmgren-Miner (Buku 43) untuk akumulasi kerusakan creep ketika suhu atau tekanan berubah-ubah.</p>
  <details>
  <summary><h3>A. Persamaan Robinson (Life Fraction Rule) dan Analogi dengan Miner</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan fraksi waktu t_i / t_r,i dari setiap kondisi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung indeks kerusakan creep kumulatif D_c dari beberapa blok suhu-tegangan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rumus: D_c = sum( t_i / t_r,i ) untuk i = 1 sampai k.</li>
    <li>Kegagalan diprediksi saat D_c >= 1,0 (atau nilai kritis desain).</li>
    <li>Hubungan erat dengan aturan Miner kelelahan di Buku 43 Bab 15.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_i (jam): lama operasi pada kondisi (T_i, sigma_i); t_r,i (jam): waktu patah murni pada kondisi (T_i, sigma_i); D_c (-): fraksi umur creep terpakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung t_r,i masing-masing blok lewat Larson-Miller (Bab 7), lalu jumlahkan rasio t_i / t_r,i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa bekerja 30.000 jam pada kondisi normal (t_r,1 = 150.000 jam -> d_1 = 0,20) dan 2.000 jam pada kondisi overheating (t_r,2 = 8.000 jam -> d_2 = 0,25). Total kerusakan D_c = 0,20 + 0,25 = 0,45. Perhatikan bahwa hanya 2.000 jam panas berlebih sudah menghabiskan umur lebih banyak daripada 30.000 jam normal! Latihan: berapa sisa jam pada kondisi normal agar D_c = 1,0? (kunci: 82.500 jam).</p>
  <h4>Batas Cakupan</h4><p>Aturan linear Robinson mengabaikan efek urutan suhu/tegangan dan perubahan fasa akibat overheating.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke Bab 7 (LMP) dan analogi Miner Buku 43 Bab 15. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Sisa Umur Komponen Pasca-Overheating Singkat</h3></summary>
  <p><strong>Catatan:</strong> Studi praktis saat katup pengatur suhu gagal dan membiarkan boiler berjalan +40 derajat C selama beberapa hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah komponen masih layak beroperasi atau wajib diganti.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Langkah 1: hitung D_normal sebelum kejadian.</li>
    <li>Langkah 2: hitung D_kejadian dari t_kejadian / t_r,kejadian (LMP).</li>
    <li>Langkah 3: hitung sisa umur normal t_sisa = (1 - D_total) * t_r,normal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Overheating excursion: kejadian suhu melebihi batas desain dalam durasi singkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila D_kejadian > 0,10, lakukan inspeksi NDT/replika metalografi sebelum melanjutkan operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa (LMP = 20.000 K, C = 20) dirancang pada 527 C (800 K, t_r = 100.000 jam). Setelah 40.000 jam (D_1 = 0,40), terjadi gangguan selama 500 jam pada 587 C (860 K). Pada 860 K, t_r,2 = 10^(20.000/860 - 20) = 1.802 jam! Fraksi kerusakan gangguan D_2 = 500 / 1.802 = 0,277. Total D = 0,677. Sisa umur normal = 32.257 jam! Latihan: hitung D_2 jika gangguan berlangsung 1.000 jam (kunci: sekitar 0,559, komponen hampir habis!).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini sangat berguna untuk investigasi pabrik dan klaim asuransi teknis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Subbab 7E dan 13A secara gabungan. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Fraksi Umur Gabungan untuk Jadwal Tahunan Berulang</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jumlah tahun operasi aman ketika beban pembangkit berfluktuasi antara beban puncak dan malam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah siklus tahunan B = 1 / D_tahunan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rinci jam operasi tahunan per level suhu-tekanan.</li>
    <li>Hitung D_tahunan = sum(t_i / t_r,i).</li>
    <li>Tentukan umur kalender = 1 / D_tahunan (atau 0,80 / D_tahunan untuk batas aman).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>D_tahunan (-): fraksi umur creep yang dihabiskan setiap satu tahun operasi normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Umur prediksi (tahun) = D_crit / D_tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam 1 tahun (8.000 jam): 6.000 jam pada 530 C (t_r = 200.000 jam -> 0,030) dan 2.000 jam pada 560 C (t_r = 50.000 jam -> 0,040). Total D_tahunan = 0,070. Umur total teoritis = 1 / 0,070 = 14,3 tahun. Latihan: berapa umur aman bila memakai ambang konservatif D_crit = 0,80? (kunci: 11,4 tahun).</p>
  <h4>Batas Cakupan</h4><p>Sesuaikan ulang D_tahunan bila profil permintaan listrik pabrik berubah.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan konsep repetisi blok Miner Buku 43 Bab 15C. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan Model Robinson dan Efek Perubahan Urutan</h3></summary>
  <p><strong>Catatan:</strong> Mengapa nilai D_c saat gagal bisa menyimpang antara 0,5 hingga 1,5 pada pengujian aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali batas ketelitian aturan linear Robinson.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Efek urutan suhu tinggi di awal vs di akhir.</li>
    <li>Interaksi dengan oksidasi dan pengasaran presipitat.</li>
    <li>Penggunaan batas D_izin konservatif (misal 0,50 hingga 0,70) pada desain tanpa uji.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang empiris D_c gagal: mirip sebaran aturan Miner (0,5 hingga 1,5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada komponen kritis bertekanan tinggi tanpa inspeksi rutin, gunakan batas aman D_c <= 0,70.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika urutan beban berisiko menurunkan D_c gagal menjadi 0,70, maka pada kasus Subbab 13C (D_tahunan = 0,070) umur layanan yang aman untuk dijadwalkan penggantian adalah 0,70 / 0,070 = 10 tahun (bukan 14,3 tahun!). Latihan: sebutkan satu cara memverifikasi apakah komponen sudah melampaui tahap sekunder saat D_c = 0,7 (kunci: replika metalografi untuk mendeteksi kavitasi batas butir).</p>
  <h4>Batas Cakupan</h4><p>Analisis interaksi lanjut menggunakan metode API 579 Part 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke strategi inspeksi Bab 19. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi Aturan Robinson dalam Konsep Fitness-for-Service (API 579 Part 10)</h3></summary>
  <p><strong>Catatan:</strong> Pengantar singkat bagaimana industri migas mengevaluasi ulang peralatan tua. Rujukan kode: API 579-1 / ASME FFS-1 Part 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami tiga tingkat asesmen (Level 1, 2, 3) pada API 579 Part 10.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Level 1: skrining kurva sederhana konservatif.</li>
    <li>Level 2: aturan fraksi umur Robinson menggunakan riwayat suhu/tekanan aktual.</li>
    <li>Level 3: simulasi FEA creep lanjutan untuk geometri kompleks.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>API 579-1 / ASME FFS-1 Part 10: standar penilaian kelaikan operasi peralatan pada rezim creep.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Level 2 (Robinson) hanya setelah data riwayat suhu logam terkalibrasi tersedia selama seluruh masa operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa reformer yang sudah beroperasi 12 tahun dinilai dengan Level 2 API 579 menggunakan rekaman termokopel per bulan. Bila D_c total < 0,5, pipa boleh diperpanjang operasinya dengan inspeksi berkala. Latihan: kapan analisis Level 3 (FEA) dibutuhkan? (kunci: pada sambungan nosel kompleks atau geometri bertegangan multiaksial lokal).</p>
  <h4>Batas Cakupan</h4><p>Prosedur resmi penuh merujuk langsung ke dokumen API 579-1 / ASME FFS-1.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis beban bertingkat sebelum masuk ke relaksasi tegangan baut Bab 14. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Relaksasi Tegangan pada Baut Sambungan Flensa Suhu Tinggi</h2></summary>
<p><strong>Catatan:</strong> Menguraikan kasus kebalikan creep klasik: regangan konstan sementara tegangan pra-beban baut menurun perlahan terhadap waktu.</p>
  <details>
  <summary><h3>A. Perbedaan Fisik Creep (Tegangan Tetap) vs Stress Relaxation (Regangan Tetap)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa baut flensa yang dikencangkan kencang akhirnya mengendur dan bocor tanpa patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan peluruhan tegangan relaksasi menggunakan hukum Norton.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Regangan total konstan: epsilon_total = epsilon_elastis + epsilon_creep = sigma_0 / E.</li>
    <li>Laju perubahan: (1/E)*d_sigma/dt + B*sigma^n = 0.</li>
    <li>Peluruhan tegangan seiring konversi regangan elastis menjadi plastis permanen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_0 (MPa): tegangan pra-beban awal baut; sigma(t) (MPa): sisa tegangan baut pada waktu t; E (MPa): modulus elastisitas pada suhu operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi analitis untuk hukum Norton isothermal (n > 1): sigma(t) = [ sigma_0^(1-n) + (n - 1)*E*B*t ]^( -1/(n-1) ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baut baja suhu tinggi (E = 170.000 MPa, n = 5, B = 1,0e-19 h^-1.MPa^-5) dikencangkan awal ke sigma_0 = 250 MPa. Setelah t = 10.000 jam: sigma_0^(-4) = 2.560e-10; suku 4*E*B*t = 6.800e-10. Hasil sigma(10.000) = 180,8 MPa. Latihan: hitung tegangan sisa pada t = 30.000 jam (kunci: sekitar 144,5 MPa).</p>
  <h4>Batas Cakupan</h4><p>Model analitis di atas mengasumsikan flensa kaku sempurna (tanpa creep flensa/gasket).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman baut suhu ruang Buku 43 Bab 14A. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Waktu Paruh Relaksasi dan Jadwal Pengencangan Ulang (Re-Torquing)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan baut flensa kehilangan setengah tegangan pra-bebannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu hingga tegangan turun ke ambang kebocoran minimum.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ambang minimum anti-bocor sigma_min berdasarkan tekanan fluida.</li>
    <li>Solusi balik waktu t_relax dari persamaan Bab 14A.</li>
    <li>Mengapa re-torquing baut pada baut yang sudah rusak creep berisiko memutus baut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_relax (jam): waktu yang dibutuhkan agar tegangan pra-beban baut turun dari sigma_0 ke sigma_min.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_relax = [ sigma_min^(1-n) - sigma_0^(1-n) ] / [ (n - 1)*E*B ].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggunakan data Subbab 14A (E = 170.000 MPa, n = 5, B = 1,0e-19 h^-1.MPa^-5, sigma_0 = 250 MPa), jika sambungan mulai bocor pada sigma_min = 160 MPa, maka t_relax = (160^-4 - 250^-4) / (4*170.000*1,0e-19) = 18.675 jam (~2,1 tahun). Latihan: mengapa menaikkan sigma_0 terlalu tinggi tidak selalu memperpanjang t_relax secara drastis? (kunci: karena laju relaksasi awal melaju sangat cepat pangkat n).</p>
  <h4>Batas Cakupan</h4><p>Sebelum melakukan re-torquing berulang, periksa total regangan permanen baut (batas umumnya 1% hingga 2%).</p>
  <h4>Keterkaitan</h4><p>Langsung terkait dengan kebocoran gasket Bab 15. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Grade Baut Suhu Tinggi (ASTM A193 B7, B16, dan B8)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan rentang suhu kerja baut paduan rendah vs baut tahan panas tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih grade baut yang tepat agar tahan relaksasi di suhu tinggi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>ASTM A193 B7 (Cr-Mo): standar hingga sekitar 450 derajat C.</li>
    <li>ASTM A193 B16 (Cr-Mo-V): tahan relaksasi lebih baik hingga ~540 derajat C.</li>
    <li>Paduan nikel/A453 Gr. 660 atau B8M untuk suhu > 540 derajat C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ASTM A193 B16: baut paduan Cr-Mo-V yang vanadiumnya menghambat laju relaksasi creep.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan memakai baut B7 pada flensa uap 520 derajat C; tingkatkan ke B16 atau paduan tahan panas sesuai ASME B16.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu 500 derajat C, baut B7 bisa kehilangan > 50% pra-beban dalam satu siklus pemeliharaan, sedangkan baut B16 jauh lebih stabil mempertahankan tegangan jepit. Latihan: sebutkan unsur paduan kunci pada B16 yang memperbaiki ketahanan creep (kunci: vanadium, V).</p>
  <h4>Batas Cakupan</h4><p>Pastikan pasangan mur (misal A194 Gr. 4 atau Gr. 7) juga cocok untuk suhu layanan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemilihan baut suhu rendah (A320 L7) pada Buku 44 Bab 14D. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 & 15, Wiley.</p>
  </details>
  <details>
  <summary><h3>D. Pemanfaatan Pegas Cakram (Belleville) untuk Menahan Relaksasi</h3></summary>
  <p><strong>Catatan:</strong> Cara mekanikal menambah kelenturan elastis sambungan agar penurunan tegangan lebih lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan rasio kelenturan flensa terhadap kecepatan relaksasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Peningkatan regangan elastis cadangan melalui washer pegas khusus suhu tinggi.</li>
    <li>Pengurangan d_sigma/dt secara proporsional.</li>
    <li>Pemakaian pada baut manhole dan heat exchanger panas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kelenturan efektif C_f: tambahan panjang ulur elastis mencegah hilangnya beban jepit secara mendadak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa material pegas cakram (misal Inconel 718 atau Nimonic) tidak mengalami relaksasi lebih cepat daripada bautnya sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memperpanjang grip length baut sebesar 50% (memakai stud bolt lebih panjang dengan spacer selongsong) menambah regangan elastis tersimpan 50% sehingga laju kehilangan beban jepit berkurang signifikan. Latihan: mengapa baut terlalu pendek cepat kendur pada suhu tinggi? (kunci: regangan elastis awalnya sangat kecil).</p>
  <h4>Batas Cakupan</h4><p>Desain mekanikal pegas cakram rinci merujuk ke katalog pabrikan dan Buku Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan solusi desain praktis terhadap relaksasi. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Risiko Over-Tightening dan Kegagalan Pengencangan pada Suhu Ruang</h3></summary>
  <p><strong>Catatan:</strong> Mengapa mengencangkan baut terlalu kuat saat dingin tidak menjamin keamanan saat panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas tegangan awal aman terhadap luluh suhu operasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kuat luluh baja turun saat dipanaskan dari 20 C ke 500 C.</li>
    <li>Baut yang aman di suhu ruang bisa langsung meluluh saat dipanaskan.</li>
    <li>Cek paralel: sigma_0 <= S_allow(T_ruang) dan <= S_allow(T_op).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S_y(T_op): kuat luluh baut pada suhu operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu verifikasi tegangan pra-beban awal tidak melampaui 80% kuat luluh baut pada suhu kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baut dikencangkan 350 MPa pada suhu ruang (Sy = 650 MPa, aman). Namun saat dipanaskan ke 520 C, Sy turun menjadi 380 MPa sehingga baut hampir meluluh sebelum relaksasi dimulai! Latihan: mengapa torsi pengencangan sering ditulis bertahap? (kunci: meratakan kompresi gasket dan mencegah luluh lokal).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab relaksasi baut menuju creep gasket di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar menuju Bab 15. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengaruh Creep Gasket terhadap Kebocoran Bertahap Sambungan Flensa</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan masalah kebocoran flensa suhu tinggi akibat memipihnya gasket lunak atau grafit seiring waktu.</p>
  <details>
  <summary><h3>A. Mekanisme Creep-Relaxation pada Gasket dan Penurunan Tekanan Duduk</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana pengempisan gasket 0,1 mm saja menghilangkan sebagian besar gaya jepit baut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penurunan gaya jepit baut akibat memipihnya gasket.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kekakuan baut k_b dikalikan perubahan tebal gasket Delta_t_g.</li>
    <li>Gasket elastomer/PTFE merayap sangat cepat di atas 150-200 derajat C.</li>
    <li>Pergantian ke spiral-wound graphite atau metal-jacketed pada suhu > 300 derajat C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Delta_F = k_b * Delta_t_g (N): kehilangan gaya jepit baut akibat pemipihan permanen gasket.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila Delta_t_g mendekati elongasi elastis awal baut Delta_L_0, gaya jepit turun mendekati nol dan flensa langsung bocor!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baut M20 memiliki elongasi elastis awal Delta_L_0 = 0,18 mm. Jika gasket lunak mengalami creep memipih permanen sebesar 0,10 mm, gaya jepit baut hilang sekitar 56% (lebih dari separuh!). Latihan: mengapa gasket logam penuh (RTJ) sangat populer di atas 500 derajat C? (kunci: tidak mengalami creep cepat seperti PTFE atau serat).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi gasket rinci diatur pada ASME PCC-1 dan EN 1591.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis baut Bab 14. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Pilihan Material Gasket berdasarkan Batas Suhu Operasi</h3></summary>
  <p><strong>Catatan:</strong> Peta singkat ketahanan creep gasket industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menolak penggunaan gasket PTFE/NBR pada pipa uap panas.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Elastomer (NBR/EPDM): di bawah ~100-130 C.</li>
    <li>PTFE murni: hingga ~200-260 C (rawan cold flow/creep!).</li>
    <li>Spiral-wound grafit fleksibel & Ring-Type Joint (RTJ): hingga > 450-650 C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Cold flow: creep lambat polimer PTFE yang terjadi bahkan pada suhu ruang di bawah beban jepit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih material gasket berdasarkan kombinasi suhu maksimum, tekanan, dan sifat korosif fluida.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sambungan flensa uap 380 derajat C tidak boleh memakai gasket PTFE melainkan minimal spiral-wound dengan pengisi grafit (atau kammprofile). Latihan: sebutkan satu masalah utama PTFE murni pada baut flensa (kunci: mengalami cold flow sehingga tegangan jepit hilang).</p>
  <h4>Batas Cakupan</h4><p>Pastikan grafit fleksibel tahan terhadap oksidasi bila suhu di atas ~450 C di lingkungan udara.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke creep polimer Bab 20. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 & 15, Wiley.</p>
  </details>
  <details>
  <summary><h3>C. Efek Gradien Termal Start-Up terhadap Kebocoran Flensa</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kebocoran sering terjadi justru sesaat setelah boiler baru dinyalakan atau dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan laju pemanasan flensa dalam vs baut luar.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Flensa memuai lebih cepat daripada baut saat start-up -> baut tertarik lebih kencang lalu relaksasi.</li>
    <li>Saat cooldown, flensa mengerut lebih cepat daripada baut yang sudah memanjang permanen -> celah terbuka!</li>
    <li>Solusi: laju pemanasan terkendali (ramp-up rate).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Delta_T_fb (derajat C): selisih suhu sementara antara badan flensa dan baut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Regangan diferensial termal = alfa * Delta_T_fb; batasi laju pemanasan agar Delta_T_fb tetap kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila flensa 80 C lebih panas daripada baut luarnya (alfa = 12e-6 /C), regangan diferensial tambahan = 12e-6 * 80 = 0,00096 (menambah tegangan baut sementara sebesar 192 MPa!). Latihan: dampak jangka panjang apa yang ditimbulkan lonjakan tegangan ini? (kunci: mempercepat relaksasi baut sehingga bocor saat dingin).</p>
  <h4>Batas Cakupan</h4><p>Analisis transien termal penuh dilakukan dengan FEA.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke interaksi creep-fatigue Bab 17. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Pengencangan Silang dan Pengawasan Emisi Uap</h3></summary>
  <p><strong>Catatan:</strong> Praktik pemasangan untuk mencegah kebocoran dini dan kerusakan erosi (wire drawing). Rujukan kode: ASME PCC-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami urutan torsi bertahap (30%-60%-100%) dan bahaya kebocoran uap kecil.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Urutan silang (star pattern) untuk meratakan kompresi gasket.</li>
    <li>Pemeriksaan kerataan permukaan flensa.</li>
    <li>Deteksi kebocoran awal guna mencegah erosi permukaan dudukan gasket.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Wire drawing: alur erosi tajam akibat semprotan uap berkecepatan tinggi melalui celah bocor kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti pedoman ASME PCC-1 dalam menyusun prosedur perakitan flensa suhu tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebocoran kecil 0,05 mm pada uap 10 MPa sanggup memotong permukaan baja flensa dalam beberapa minggu sehingga tidak lagi bisa diperbaiki hanya dengan mengganti gasket! Latihan: mengapa pola pengencangan melingkar berurutan dilarang? (kunci: menyebabkan distribusi tekanan gasket tidak merata).</p>
  <h4>Batas Cakupan</h4><p>Prosedur keselamatan hot-bolting wajib disetujui tim K3 pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman operasional sambungan flensa. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Desain Sambungan Flensa Suhu Tinggi Bebas Bocor</h3></summary>
  <p><strong>Catatan:</strong> Daftar cek empat langkah sebelum mengoperasikan flensa > 350 derajat C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memadukan pilihan baut, gasket, dan kontrol suhu dalam satu evaluasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pasangan grade baut-mur tahan relaksasi (B16 / setara).</li>
    <li>Gasket logam/grafit sesuai suhu.</li>
    <li>Cek rasio tegangan dan jadwal re-check setelah 1 siklus pemanasan.</li>
    <li>Kendali laju ramp-up/cooldown.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sistem flensa terpadu: baut + flensa + gasket + prosedur operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan keempat elemen selaras agar sambungan tidak bocor sebelum jadwal overhaul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: flensa 450 derajat C dirancang dengan baut A193 B16, mur A194 Gr. 7, gasket spiral-wound grafit, dan pemanasan bertahap 50 C/jam. Latihan: komponen mana yang paling sering memicu bocor pada flensa di bawah 250 C? (kunci: creep/cold-flow gasket lunak).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab sambungan flensa dan beralih ke kesalahan fatal kuat luluh Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan Bab 16. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Memakai Kuat Luluh Suhu Ruang untuk Komponen Suhu Tinggi</h2></summary>
<p><strong>Catatan:</strong> Membuktikan dengan angka mengapa desain yang tampak memiliki faktor keamanan 3x di suhu ruang bisa pecah dalam hitungan minggu di suhu tinggi.</p>
  <details>
  <summary><h3>A. Penurunan Kuat Luluh dan Modulus Elastisitas terhadap Suhu</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kejatuhan tajam kekuatan statik baja karbon saat dipanaskan di atas 300 derajat C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor keamanan keliru jika memakai Sy(20 C) alih-alih S_allow(T_op).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada 500 derajat C, kuat luluh baja karbon bisa tinggal ~50% dari suhu ruang.</li>
    <li>Modulus elastisitas E juga turun sekitar 15% hingga 25%.</li>
    <li>Batas izin bahkan jatuh jauh lebih rendah karena faktor creep.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sy(20 C) vs Sy(T_op) vs S_allow_creep(T_op).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio over-estimasi = Sy(20 C) / S_allow_creep(T_op).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja karbon memiliki Sy(20 C) = 250 MPa. Di 500 derajat C, Sy turun ke ~140 MPa, tetapi batas izin creep 100.000 jam anjlok menjadi ~45 MPa! Jika desainer memakai Sy(20 C) dengan faktor keamanan 2 (tegangan kerja 125 MPa), komponen sebenarnya bekerja pada 2,78 kali batas aman creep! Latihan: apa akibatnya pada pipa boiler tersebut? (kunci: menggelembung dan pecah dini).</p>
  <h4>Batas Cakupan</h4><p>Data S_allowable resmi diambil dari ASME BPVC Section II Part D.</p>
  <h4>Keterkaitan</h4><p>Menegaskan alasan keberadaan seluruh Buku 45. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sifat mekanik baja dari katalog suhu ruang lalu langsung memasukkannya ke rumus tebal pipa uap 450 derajat C ke atas.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Pengujian Hidrostatik Dingin Tidak Menjamin Umur Creep Panas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan verifikasi kekuatan statik sesaat dari verifikasi stabilitas jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa pipa yang lulus uji tekanan dingin 1,5x tetap bisa gagal di tahun ke-3.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Uji hidrostatik berlangsung hanya beberapa jam pada suhu ruang.</li>
    <li>Creep memerlukan kombinasi suhu tinggi dan ribuan jam waktu.</li>
    <li>Fungsi hidrostatik hanya menyaring cacat las besar dan kebocoran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Batas verifikasi uji hidrostatik (ASME UG-99).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu kombinasikan uji hidrostatik (verifikasi integritas awal) dengan kalkulasi creep resmi (verifikasi umur 100.000 jam).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa salah material (baja karbon biasa dipasang menggantikan P22) lulus dengan mulus saat uji hidrostatik 20 MPa pada air 25 C. Namun saat dioperasikan di uap 540 C dan 13 MPa, pipa tersebut gagal stress rupture dalam 6 bulan! Latihan: uji lapangan cepat apa yang bisa mendeteksi salah pasang material sebelum start-up? (kunci: PMI / Positive Material Identification).</p>
  <h4>Batas Cakupan</h4><p>Kewajiban PMI sangat penting pada konstruksi pipa campuran Cr-Mo dan P91.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke jaminan mutu material. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Efek Pengurangan E(T) pada Defleksi dan Risiko Tekuk Suhu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Penurunan kekakuan batang saat suhu naik memicu lendutan dan tekuk kolom lebih dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengoreksi rumus lendutan dan tekuk Euler Buku 41 dengan E(T).</p>
  <h4>Poin bahasan</h4><ul>
    <li>E baja karbon turun dari ~207 GPa (20 C) menjadi ~160 GPa (550 C).</li>
    <li>Beban kritis Euler turun sebanding rasio E(T)/E(20 C).</li>
    <li>Efek tambahan creep buckling bila beban tekan bertahan lama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>E(T) / E(20 C) (-): rasio retensi modulus elastisitas pada suhu tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_cr(T) = P_cr(20 C) * [ E(T) / E(20 C) ].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kolom penyangga dalam tungku (E(20 C) = 207 GPa) dipanaskan ke 550 C (E = 160 GPa). Kekuatan tekuk kritis elastisnya langsung anjlok 22,7% bahkan sebelum creep mulai merayap! Latihan: bagaimana cara mencegah tekuk termal pada pipa uap panjang? (kunci: pasang loop ekspansi dan penyangga pegas yang tepat).</p>
  <h4>Batas Cakupan</h4><p>Analisis creep buckling penuh dilakukan lewat FEA non-linear.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Buku 41 (Tekuk Kolom) ke suhu tinggi Buku 45. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 & 15, Wiley.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Pembanding Transisi Rezim: Statik vs Creep pada Baja Karbon & Paduan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali suhu potong (crossover temperature) tempat kode ASME berpindah dari batas tarik/luluh ke batas creep. Rujukan kode: ASME BPVC Section II Part D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca suhu transisi tiap kelas baja pada standar.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Baja karbon biasa (A516/A106): mulai ~370 - 400 C.</li>
    <li>Baja 2,25Cr-1Mo (P22): mulai ~450 - 480 C.</li>
    <li>Baja 9Cr-1Mo-V (P91): mulai ~510 - 540 C; baja 316H: ~540 C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Crossover temperature: suhu di mana S_allow berbasis creep turun di bawah S_allow berbasis tarik/luluh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan angka crossover sebagai penanda cepat kapan perhitungan creep mulai menjadi wajib.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan suhu boiler dari 460 C ke 520 C memaksa perancang mengganti baja karbon (sudah jatuh dalam rezim creep parah) ke baja Cr-Mo atau P91. Latihan: mengapa baja P91 punya suhu crossover jauh lebih tinggi daripada baja karbon biasa? (kunci: penguatan karbida/nitrida stabil VN dan Cr).</p>
  <h4>Batas Cakupan</h4><p>Nilai crossover eksak mengikuti tabel ASME Section II Part D.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan cepat seleksi material suhu tinggi. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Desain Anti-Kesalahan Suhu Ruang</h3></summary>
  <p><strong>Catatan:</strong> Tiga langkah cepat meninjau laporan kalkulasi pipa/bejana suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan error fatal pemakaian properti suhu ruang dalam beberapa menit.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Cek apakah nilai S_allow diambil pada suhu desain maksimum (bukan 20 C).</li>
    <li>Cek apakah nilai E dan alfa disesuaikan suhu operasi.</li>
    <li>Cek apakah faktor W (las) sudah tercantum bila di atas suhu crossover.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tinjauan cepat berbasis suhu desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tolak setiap perhitungan tekanan tinggi di atas 370 C yang mencantumkan tegangan izin setara suhu ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan pipa uap 500 C mencantumkan S = 138 MPa untuk SA-106 Gr. B (nilai suhu ruang!). Seharusnya pada 500 C nilainya jauh di bawah 50 MPa -> laporan wajib dikembalikan untuk revisi! Latihan: selain S, properti apa lagi yang harus disesuaikan pada suhu 500 C? (kunci: modulus elastisitas E dan koefisien muai termal alfa).</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok kesalahan umum menuju pengantar creep-fatigue Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan Bab 17. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengantar Interaksi Creep-Fatigue pada Siklus Start-Stop Termal</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan kerusakan kelelahan (Buku 43) dengan kerusakan creep (Bab 13) untuk komponen pembangkit modern yang sering hidup-mati.</p>
  <details>
  <summary><h3>A. Mengapa Siklus Hold-Time (Waktu Tahan) Mempercepat Kegagalan Lelah</h3></summary>
  <p><strong>Catatan:</strong> Bentuk siklus trapesium yang terjadi pada turbin dan pipa uap saat operasi beban puncak harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan siklus beban mulus dari siklus ber-hold-time suhu tinggi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Start-up menaikkan tegangan termal -> puncak siklus.</li>
    <li>Hold-time saat operasi penuh memicu relaksasi creep menjadi tegangan sisa tekan/tarik.</li>
    <li>Shutdown membalik tegangan sehingga tercipta kerusakan ganda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Hold-time (t_h): durasi diam komponen pada suhu dan regangan puncak setiap siklus operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin panjang hold-time t_h, semakin besar porsi kerusakan creep per siklus sehingga jumlah siklus gagal N_f anjlok tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja 316 pada 600 C diuji kelelahan kontinu mungkin bertahan 10.000 siklus. Namun ketika ditambahkan hold-time 60 menit di puncak tarik setiap siklus, umur jatuh drastis di bawah 1.500 siklus! Latihan: mengapa pembangkit PLTU modern (beban berfluktuasi mengikuti panel surya) lebih rawan creep-fatigue daripada PLTU kuno beban dasar? (kunci: karena frekuensi start-stop dan siklus termalnya meningkat tajam).</p>
  <h4>Batas Cakupan</h4><p>Detail desain nuklir creep-fatigue mengikuti ASME Section III Subsection NH (Division 5).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 43 (kelelahan) dan Buku 45 (creep). <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Penjumlahan Kerusakan Linear Creep-Fatigue (ASME NH)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan fraksi Miner D_f dengan fraksi Robinson D_c dalam satu diagram amplop. Rujukan kode: ASME BPVC Section III Division 5 (Subsection HB/NH).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pasangan koordinat (D_f, D_c) dan menilai posisinya terhadap batas amplop.</p>
  <h4>Poin bahasan</h4><ul>
    <li>D_f = sum(n_i / N_f,i) dari siklus termal/mekanik.</li>
    <li>D_c = sum(t_j / t_r,j) dari durasi hold-time.</li>
    <li>Batas bilinear konservatif (misal titik sudut (0,3; 0,3) untuk baja Cr-Mo/austenitik di ASME!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Diagram interaksi creep-fatigue: grafik D_c (vertikal) vs D_f (horizontal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kombinasi aman bila titik (D_f, D_c) berada di dalam amplop batas kode (bukan sekadar D_f + D_c <= 1!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil hitung memberi D_f = 0,40 dan D_c = 0,40. Jumlah biasa = 0,80 (< 1,0, tampak aman!). Namun pada batas bilinear ASME dengan titik sudut (0,3; 0,3), garis batas dari (0; 1) ke (0,3; 0,3) pada D_f = 0,40 hanya mengizinkan D_c sekitar 0,26 (< 0,40, GAGAL!). Latihan: mengapa batas kode memakai kurva melengkung ke dalam alih-alih garis lurus 1+1? (kunci: efek sinergi creep mempercepat inisiasi dan perambatan retak lelah).</p>
  <h4>Batas Cakupan</h4><p>Titik sudut amplop bilinear berbeda antar material (misal 304/316 vs P91).</p>
  <h4>Keterkaitan</h4><p>Menyatukan aturan Miner (Buku 43) dan Robinson (Bab 13). <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Tegangan Termal Transien Saat Start-Up Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung orde tegangan termal permukaan pipa akibat perbedaan suhu fluida dan dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus E*alfa*Delta_T/(1-nu) untuk menaksir puncak tegangan termal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Permukaan dalam memanas cepat sementara sisi luar masih dingin.</li>
    <li>Timbulnya tegangan tekan permukaan saat start-up dan tarik saat pendinginan mendadak.</li>
    <li>Tebal dinding pipa besar justru memperparah tegangan termal!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_th (MPa): tegangan termal permukaan akibat kekangan gradien suhu Delta_T.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_th ≈ E * alfa * Delta_T / (1 - nu) (untuk dinding yang terkekang sempurna).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa baja (E = 180 GPa, alfa = 12e-6 /C, nu = 0,3) mengalami selisih suhu transien Delta_T = 100 C antara permukaan dalam dan luar. Nilai sigma_th ≈ 180.000*12e-6*100 / 0,7 = 309 MPa (hampir menyamai kuat luluh!). Latihan: bagaimana cara memangkas sigma_th menjadi separuhnya? (kunci: per lambat laju pemanasan agar Delta_T turun jadi 50 C atau pakai baja kuat tipis seperti P91).</p>
  <h4>Batas Cakupan</h4><p>Ini menjelaskan mengapa P91 (dinding lebih tipis) sangat disukai pada pembangkit fleksibel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Subbab 8D. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Desain Ramah Siklus: Mengurangi Kekangan dan Laju Pemanasan</h3></summary>
  <p><strong>Catatan:</strong> Strategi praktis memperpanjang umur komponen yang mengalami creep-fatigue.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyarankan revisi operasional dan geometri terhadap masalah retak termal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Penambahan loop ekspansi untuk meringankan beban lentur termal.</li>
    <li>Pembulatan jari-jari sudut header/nosel guna menurunkan Kf.</li>
    <li>Pembatasan laju start-up (ramp rate) dalam SOP ruang kontrol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ramp rate (derajat C/jam): laju kenaikan/penurunan suhu operasi boiler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Utamakan menurunkan Delta_T transien sebelum mengganti material ke paduan super mahal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan laju start-up turbin uap dari 10 C/menit menjadi 3 C/menit menurunkan puncak tegangan termal secara drastis sehingga menambah ribuan siklus start-stop selama umur pembangkit. Latihan: sebutkan satu perubahan geometri di sambungan nosel untuk menekan D_f (kunci: memperbesar radius fillet/transisi tebal).</p>
  <h4>Batas Cakupan</h4><p>Koordinasi erat antara tim operasi dan tim desain sangat menentukan umur aktual.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian dari rekomendasi akhir Bab 21. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>E. Batas Pembahasan Creep-Fatigue dengan Mekanika Retakan (Buku 46)</h3></summary>
  <p><strong>Catatan:</strong> Kapan analisis amplop (D_f, D_c) cukup dan kapan perlu analisis perambatan retak C* atau Paris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merujuk pertanyaan pertumbuhan retak suhu tinggi ke buku lanjutan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tanpa retak awal -> evaluasi amplop creep-fatigue (Buku 45).</li>
    <li>Sudah ada retak awal terukur -> parameter C* / laju tumbuh retak da/dt (Buku 46/API 579).</li>
    <li>Pencegahan sejak awal adalah yang paling ekonomis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Parameter C*: padanan suhu tinggi dari J-integral untuk retak yang merambat dalam rezim creep.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi NDT pada komponen ber-D_total tinggi untuk mendeteksi retak sebelum berpindah ke fase perambatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila header boiler mencatat D_f = 0,25 dan D_c = 0,35 (mendekati batas), inspeksi UT/MT dilakukan. Jika ditemukan retak 4 mm, evaluasi segera diteruskan memakai mekanika retakan suhu tinggi (Buku 46). Latihan: sebutkan nama parameter mekanika retak creep lanjutan (kunci: C*).</p>
  <h4>Batas Cakupan</h4><p>Menjaga batas tegas cakupan terhadap Buku 46.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan oksidasi Bab 18. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengaruh Oksidasi dan Pengurangan Tebal Efektif pada Gas Panas</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan sinergi antara penipisan dinding akibat oksidasi/scaling dengan akselerasi laju creep.</p>
  <details>
  <summary><h3>A. Hukum Parabolik Pertumbuhan Kerak Oksida pada Suhu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana ketebalan oksida memakan dinding pipa dan sekaligus bertindak sebagai isolator panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju penebalan oksida parabolik terhadap waktu.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pertumbuhan kerak oksida sering mengikuti x_ox^2 = k_p * t.</li>
    <li>Oksida kromium (Cr2O3) bersifat protektif vs oksida besi (FeO/Fe3O4) mudah terkelupas.</li>
    <li>Mengapa baja karbon terbatas di bawah ~540 C di udara/uap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>x_ox (mm): ketebalan kerak oksida; k_p (mm^2/jam): konstanta laju oksidasi bergantung suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>x_ox = sqrt(k_p * t). Bila oksida mengelupas (spalling), laju korosi kembali cepat secara linear!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tabung baja dengan k_p = 4,0e-6 mm^2/jam setelah 10.000 jam membentuk oksida setebal sqrt(4e-6*10.000) = 0,20 mm. Setelah 40.000 jam (4x waktu), tebalnya menjadi 0,40 mm (hanya 2x tebal!). Latihan: mengapa penambahan kromium (Cr) menekan k_p drastis? (kunci: membentuk lapisan pasif tipis Cr2O3 yang padat).</p>
  <h4>Batas Cakupan</h4><p>Batas suhu oksidasi di udara dan uap air berbeda; periksa datasheet lingkungan aktual.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali efek oksidasi spesimen tipis Bab 10C. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 & 15, Wiley.</p>
  </details>
  <details>
  <summary><h3>B. Efek Isolasi Kerak Oksida Internal yang Menaikkan Suhu Dinding Logam</h3></summary>
  <p><strong>Catatan:</strong> Dampak ganda yang mempercepat creep jauh lebih cepat dari sekadar penipisan tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa kerak dalam 0,5 mm bisa menaikkan suhu logam puluhan derajat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Konduktivitas termal oksida besi jauh lebih rendah daripada baja (k_ox ≈ 1-2 W/m.K vs k_baja ≈ 30 W/m.K).</li>
    <li>Fluks panas boiler tetap harus menembus kerak sehingga Delta_T melonjak.</li>
    <li>Suhu dinding logam naik -> laju creep dan oksidasi sama-sama berakselerasi!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Delta_T_ox = q'' * x_ox / k_ox (derajat C): kenaikan suhu logam akibat kerak internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Delta_T_ox dari fluks panas q'' dan masukkan ke perhitungan umur LMP (Bab 7E).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tabung boiler berfluks panas q'' = 150.000 W/m^2 ditumbuhi kerak dalam setebal x_ox = 0,4 mm (0,0004 m) dengan k_ox = 1,5 W/(m.K). Kenaikan suhu dinding logam = 150.000 * 0,0004 / 1,5 = 40 derajat C! Kenaikan 40 C ini memangkas umur creep > 80%! Latihan: hitung Delta_T_ox jika kerak dibersihkan tinggal 0,1 mm (kunci: 10 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran ketebalan kerak internal dilakukan dengan alat ultrasonik khusus.</p>
  <h4>Keterkaitan</h4><p>Memberi alasan kuat bagi pembersihan kimiawi (acid cleaning) boiler berkala. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Kenaikan Tegangan Aktual akibat Penipisan Dinding (Efek Umpan Balik)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan penipisan tebal ke dalam hukum Norton pangkat n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lonjakan laju creep ketika tebal dinding menyusut 10%.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tegangan hoop berbanding terbalik terhadap tebal t.</li>
    <li>Jika t turun 10%, sigma naik 11,1%.</li>
    <li>Pada n = 6, laju creep naik menjadi (1,111)^6 = 1,88 kali lipat!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_sisa = t_0 - Delta_t_corr (mm): ketebalan logam bersih setelah dikurangi oksidasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio kenaikan laju = (t_0 / t_sisa)^n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa dinding 10 mm mengalami penipisan oksidasi 1,5 mm (t_sisa = 8,5 mm). Untuk baja dengan n = 6, rasio laju creep melonjak menjadi (10/8,5)^6 = 2,65 kali lipat! Latihan: berapa kali lipat lonjakan laju jika penipisan mencapai 2,0 mm (t_sisa = 8,0 mm)? (kunci: 3,81 kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Selalu tambahkan corrosion allowance yang realistis saat mendesain (Bab 11B).</p>
  <h4>Keterkaitan</h4><p>Menyatukan hukum Norton Bab 3A dengan oksidasi. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Batas Suhu Oksidasi Umum untuk Baja Karbon, Cr-Mo, dan Austenitik</h3></summary>
  <p><strong>Catatan:</strong> Angka acuan cepat ketahanan kerak oksida di lingkungan udara/gas buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari pemakaian baja Cr rendah di atas suhu batas keraknya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Baja karbon: ~450 hingga 540 C.</li>
    <li>Baja 2,25Cr-1Mo (P22): ~565 hingga 590 C.</li>
    <li>Baja 9Cr-1Mo (P91): ~620 C; baja austenitik 304H/316H/347H: > 700 C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Scaling temperature limit: batas atas suhu agar laju oksidasi tetap dapat diterima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dua batas sekaligus: (1) batas kekuatan creep (LMP) dan (2) batas ketahanan oksidasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila gas buang memiliki suhu dinding 660 C, baja P91 (batas oksidasi ~620 C) tidak boleh dipakai tanpa pelapisan karena akan cepat terkikis kerak meski beban tekanannya kecil. Solusinya adalah beralih ke baja tahan karat austenitik. Latihan: unsur paduan apa yang membentuk lapisan pasif Cr2O3 sehingga menaikkan batas suhu oksidasi baja? (kunci: kromium, Cr).</p>
  <h4>Batas Cakupan</h4><p>Lingkungan sulfur atau abu vanadium dapat menurunkan batas suhu tersebut secara drastis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas lingkungan ke studi kasus Bab 21. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 & 15, Wiley.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Kerusakan dengan Lapisan Protektif dan Kontrol Kimia Uap</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan langkah operasional untuk menekan laju oksidasi tabung panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rekomendasi perawatan air umpan dan pelapisan suhu tinggi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pengendalian oksigen terlarut dan pH air boiler.</li>
    <li>Lapisan thermal barrier coating (TBC) pada bilah turbin gas.</li>
    <li>Pembersihan kerak berkala sebelum Delta_T_ox membahayakan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>TBC: Thermal Barrier Coating (lapisan keramik penahan panas pada superalloy bilah turbin).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau laju penebalan kerak internal bersama suhu logam untuk menjadwalkan pembersihan tepat waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penambahan TBC tipis 0,3 mm pada bilah turbin gas dapat menurunkan suhu permukaan logam di bawahnya sekitar 100 hingga 150 derajat C, memperpanjang umur creep berkali-kali lipat! Latihan: sebutkan batas cakupan buku terkait korosi kimiawi murni (kunci: SCC dan korosi antarbutir rinci dirujuk ke buku Material dan Metalurgi).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab oksidasi dan beralih ke inspeksi rongga creep Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan Bab 19. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 & 15, Wiley.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Rongga Creep Antarbutir dan Pemantauan Deformasi Diameter Lapangan</h2></summary>
<p><strong>Catatan:</strong> Menguraikan metode inspeksi praktis di lapangan untuk mendeteksi kerusakan creep sebelum komponen pecah.</p>
  <details>
  <summary><h3>A. Klasifikasi Kavitasi Creep Neubauer (Kelas A hingga D)</h3></summary>
  <p><strong>Catatan:</strong> Skala visual standar replika metalografi untuk menilai kondisi batas butir pipa uap. Rujukan standar: Neubauer &amp; Wedel (1983) / pedoman replika metalografi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan tingkat kavitasi mikro ke keputusan lanjut/pantau/ganti.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kelas 1/A: tidak ada rongga (normal).</li>
    <li>Kelas 2/B: rongga terpisah (isolated cavities).</li>
    <li>Kelas 3/C: rongga berbaris membentuk rantai (oriented cavities).</li>
    <li>Kelas 4/D: retak mikro (microcracks) dan makro.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Replika metalografi lapangan: pencetakan struktur mikro permukaan pipa yang dipoles dan dietsa langsung ke film asetat tanpa memotong pipa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekomendasi aksi umum: A = operasi normal; B = inspeksi ulang 3-5 tahun; C = perbaikan/perencanaan ganti; D = ganti/perbaiki segera!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemeriksaan replika di zona HAZ lasan pipa uap utama menemukan rongga yang sudah menyatu membentuk retak mikro sepanjang 3 butir (Kelas D). Putusan tegas: komponen tidak boleh dioperasikan lanjut tanpa perbaikan/penggantian segera! Latihan: pada kelas Neubauer manakah rongga mulai berorientasi sejajar batas butir tegak lurus tegangan? (kunci: Kelas 3/C).</p>
  <h4>Batas Cakupan</h4><p>Teknik etsa dan persiapan replika lapangan wajib dilakukan oleh teknisi bersertifikat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tanda fisik tahap tersier Bab 2C ke inspeksi nyata. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Pemasangan Titik Ukur Tetap (Creep Pips) untuk Monitoring Diameter</h3></summary>
  <p><strong>Catatan:</strong> Cara memperoleh data laju regangan akurat selama puluhan tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang jadwal pengukuran mikrometer pada titik ukur permanen.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pengelasan bintik paduan tahan oksidasi (creep pips) di dua sisi berlawanan pipa.</li>
    <li>Pengukuran dilakukan saat shutdown dingin agar bebas ekspansi termal.</li>
    <li>Pencatatan riwayat kumulatif Delta_D / D_0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Creep pips: penanda ukur permanen untuk memastikan lokasi kaliper/mikrometer selalu identik antar tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung laju regangan antar dua shutdown: epsilon_dot = [(D_2 - D_1)/D_0] / (t_2 - t_1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa D_0 = 273,0 mm tercatat 273,5 mm pada t = 40.000 jam dan 274,1 mm pada t = 60.000 jam. Laju regangan periode tersebut = (0,6/273) / 20.000 = 1,10x10^-7 h^-1. Bila pada pengukuran berikutnya laju melonjak 3x lipat, pipa mulai masuk tahap tersier! Latihan: mengapa pengukuran tidak boleh dilakukan saat pipa sedang panas? (kunci: ekspansi termal mengacaukan pembacaan deformasi creep permanen).</p>
  <h4>Batas Cakupan</h4><p>Pastikan ketebalan oksida luar dibersihkan atau dicatat terpisah.</p>
  <h4>Keterkaitan</h4><p>Langsung menggunakan rumus Monkman-Grant Bab 6C. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan Suhu Permukaan Logam (Termokopel Kulit & Termografi IR)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa 10 derajat C data suhu yang akurat lebih berharga daripada pengukuran diameter rutin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan lokasi paling rawan hot-spot yang wajib dipasang sensor suhu.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pemasangan termokopel las pada tabung superheater dan header terpanas.</li>
    <li>Pengamatan pola hot-spot menggunakan kamera termografi inframerah.</li>
    <li>Integrasi log suhu ke kalkulasi fraksi umur Robinson (Bab 13).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Skin thermocouple: sensor suhu yang menempel langsung pada dinding luar pipa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Validasi apakah suhu aktual operasi konsisten berada di bawah T_desain; setiap deviasi +15 C wajib memicu perhitungan ulang Robinson.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: termokopel menunjukkan satu cabang pipa selalu berjalan di 565 C (padahal desain 545 C). Deteksi dini ini membolehkan tim operasi menyesuaikan pembakaran sebelum pipa pecah dini akibat kenaikan laju creep ~3x lipat! Latihan: mengapa kamera IR biasa perlu kalibrasi emisivitas pada pipa baja mengilap? (kunci: permukaan mengilap memantulkan radiasi sekitar sehingga suhu terbaca meleset).</p>
  <h4>Batas Cakupan</h4><p>Detail instrumentasi dirujuk ke buku instrumentasi/kendali proses.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data sensor ke evaluasi sisa umur Bab 13. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Inspeksi Ultrasonik Lanjutan (TOFD/PAUT) pada Las Tahan Panas P91</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi retak Tipe IV internal yang tak terlihat dari replika permukaan. Rujukan standar: ISO 9712 / ASNT SNT-TC-1A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa replika permukaan saja tidak cukup bagi baja P91.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Retak Tipe IV pada baja 9Cr sering berawal di bagian dalam (sub-surface).</li>
    <li>Penggunaan Phased Array UT (PAUT) dan Time-of-Flight Diffraction (TOFD).</li>
    <li>Prioritas inspeksi pada sambungan las melingkar di dekat siku dan tee.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PAUT/TOFD: metode ultrasonik modern yang mampu memetakan posisi dan kedalaman retak dalam tebal dinding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kombinasikan replika permukaan (mendeteksi kavitasi luar) dengan PAUT/TOFD (mendeteksi retak Tipe IV dalam) pada program inspeksi pipa P91.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: replika metalografi permukaan pipa P91 menunjukkan Kelas A/B (tampak bersih), tetapi pemeriksaan PAUT menemukan retak Tipe IV sedalam 8 mm dari dinding dalam di zona ICHAZ! Latihan: di sub-zona HAZ manakah retak Tipe IV tumbuh? (kunci: Intercritical HAZ / ICHAZ).</p>
  <h4>Batas Cakupan</h4><p>Prosedur kualifikasi teknisi NDT merujuk standar ASNT / ISO 9712.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi dengan Subbab 11D. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi Hasil Inspeksi ke Jadwal Penggantian Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menutup siklus pengawasan dengan pengambilan keputusan perawatan berbasis data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum data suhu, diameter, dan replika menjadi keputusan go/no-go.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kombinasi ketiga indikator: D_c Robinson + epsilon_theta + Kelas Neubauer.</li>
    <li>Pengaturan interval inspeksi makin rapat saat umur mendekati 70%.</li>
    <li>Dokumentasi riwayat untuk audit keselamatan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rencana manajemen aset suhu tinggi (RBI: Risk-Based Inspection).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perpendek interval inspeksi setengahnya setiap kali kelas kerusakan naik satu tingkat atau laju regangan mulai meningkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa uap dengan D_c = 0,65, epsilon_theta = 0,6%, dan Kelas Neubauer B ditetapkan lanjut operasi 3 tahun dengan titik inspeksi ulang dijadwalkan saat overhaul berikutnya. Latihan: kondisi mana dari ketiga indikator yang langsung memaksa penghentian operasi segera? (kunci: Kelas Neubauer D atau retak makro dalam terdeteksi PAUT).</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok inspeksi lapangan.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan ke bab pembanding polimer/beton Bab 20. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Pembanding Di Luar Logam: Creep pada Polimer dan Beton</h2></summary>
<p><strong>Catatan:</strong> Memperlihatkan secara ringkas bahwa fenomena merayap juga terjadi pada suhu ruang bagi plastik dan struktur beton.</p>
  <details>
  <summary><h3>A. Creep Viskoelastik pada Polimer pada Suhu Ruang</h3></summary>
  <p><strong>Catatan:</strong> Mengapa plastik tidak perlu dipanaskan 400 C untuk mengalami creep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan T_H polimer di suhu ruang dengan logam.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rantai molekul polimer hanya terikat gaya sekunder lemah.</li>
    <li>Perilaku viskoelastik: sebagian regangan pulih (recovery) saat beban dilepas.</li>
    <li>Standar pengujian creep plastik: ASTM D2990 / ISO 899.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Modulus creep E_c(t) = sigma_0 / epsilon(t): kekakuan efektif polimer yang menurun terhadap waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mendesain bagian plastik pembawa beban kontinu (rak, klip, pipa PVC), gunakan modulus creep E_c(t_desain), bukan modulus tarik sesaat!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa PVC/HDPE memiliki modulus jangka pendek 1.000 MPa tetapi modulus creep 50 tahunnya bisa turun ke 350 MPa. Jika desainer memakai 1.000 MPa, pipa akan melendut hampir 3x lebih besar dari prediksi! Latihan: mengapa polietilena (PE) merayap di suhu ruang? (kunci: suhu ruang sudah berada jauh di atas suhu transisi gelasnya T_g).</p>
  <h4>Batas Cakupan</h4><p>Fokus hanya sebagai pembanding ringkas; mekanika polimer rinci ada di buku Material.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali cold-flow PTFE Bab 15B. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 & 15, Wiley.</p>
  </details>
  <details>
  <summary><h3>B. Model Pegas-Peredam (Maxwell & Kelvin-Voigt) secara Konseptual</h3></summary>
  <p><strong>Catatan:</strong> Intuisi sederhana bagaimana sifat elastis dan kental digabung dalam satu model mekanik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan respons model Maxwell (relaksasi) dari Kelvin-Voigt (pemulihan).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Model Maxwell (seri): menangkap relaksasi tegangan dan aliran kental kontinu.</li>
    <li>Model Kelvin-Voigt (paralel): menangkap deformasi tertunda dan pemulihan penuh.</li>
    <li>Model Burger (gabungan) untuk respons polimer nyata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Viskoelastisitas linear: sifat gabungan antara pegas Hooke dan peredam fluida Newton.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan model Maxwell untuk intuisi relaksasi baut/seal elastomer, dan Kelvin-Voigt untuk intuisi lendutan tertunda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bantalan karet penyangga mesin yang ditekan beban berat akan perlahan memipih dalam hitungan hari (Kelvin-Voigt) dan perlahan kembali sebagian saat beban diangkat. Latihan: model mana yang menggambarkan peregangan permanen tak terbalikkan? (kunci: model Maxwell karena peredam terpasang seri).</p>
  <h4>Batas Cakupan</h4><p>Persamaan diferensial penuh viskoelastisitas berada di luar cakupan Buku 45.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman visual relaksasi Bab 14. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Creep pada Beton dan Kehilangan Prategang Balok Jembatan</h3></summary>
  <p><strong>Catatan:</strong> Analog langsung relaksasi baut flensa pada bidang teknik sipil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kesamaan prinsip creep beton dengan creep logam.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Lendutan jembatan beton jangka panjang yang bertambah hingga 2-3x lendutan awal.</li>
    <li>Koefisien creep phi beton (regangan creep = phi * regangan elastis).</li>
    <li>Pengaruh terhadap hilangnya gaya prategang kabel baja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>phi (-): koefisien creep beton (umumnya berkisar 1,5 hingga 3,0 tergantung kelembaban dan mutu).</p>
  <h4>Rumus &amp; prosedur</h4><p>epsilon_total,beton = epsilon_el * (1 + phi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: balok beton memiliki lendutan elastis awal 12 mm dan koefisien creep jangka panjang phi = 2,0. Setelah beberapa tahun, total lendutan menjadi 12 * (1 + 2,0) = 36 mm! Latihan: siapa yang membahas perhitungan rinci creep beton dalam seri repositori? (kunci: Bidang 10. Teknik Sipil).</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai pembanding lintas disiplin singkat.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kesatuan prinsip fisika di luar Teknik Mesin. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Keramik Tahan Suhu Ekstrem (> 1.000 C) dan Keterbatasan Getasnya</h3></summary>
  <p><strong>Catatan:</strong> Mengapa keramik silikon karbida (SiC) tahan creep sangat baik tetapi sulit menggantikan bilah turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menimbang trade-off ketahanan creep vs ketangguhan patah.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ikatan kovalen-ionik kuat memberi laju creep sangat rendah pada > 1.200 C.</li>
    <li>Kelemahan fatal: patah getas seketika bila terkena benturan kecil.</li>
    <li>Aplikasi nyata sebagai pelapis TBC dan komposit matriks keramik (CMC).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>CMC: Ceramic Matrix Composite (solusi modern untuk meningkatkan ketangguhan keramik suhu tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan keramik dengan superalloy Ni pada dua sumbu: ketahanan creep dan ketangguhan patah K_Ic.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bilah turbin generasi terbaru mulai memakai CMC di bagian statik (shroud) yang tidak menanggung impak berputar setinggi bilah utama. Latihan: mengapa keramik polos sangat jarang dipakai untuk poros turbin berputar? (kunci: rentan patah getas seketika akibat goresan mikro atau benturan).</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan kembali bahaya material getas Buku 44 Bab 18B.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan lintas kelas material. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 & 15, Wiley.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbedaan Skala Suhu Creep antar Kelas Material</h3></summary>
  <p><strong>Catatan:</strong> Satu tabel mental cepat untuk membandingkan logam, polimer, dan keramik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan keempat kelas material berdasarkan ambang suhu aktif creep.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Polimer: suhu ruang (~20 C ke atas).</li>
    <li>Paduan aluminium: > ~150 C.</li>
    <li>Baja karbon/Cr-Mo: > ~370 - 450 C.</li>
    <li>Superalloy Ni: > ~700 C; Keramik: > ~1.100 C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Skala suhu layanan berbasis ikatan atom dan titik leleh T_m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan urutan ini sebagai penyaring cepat saat berhadapan dengan material baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen pipa bersuhu 250 C masih sangat aman dari creep bila memakai baja karbon, tetapi akan gagal cepat bila memakai plastik teknik standar tanpa penguat. Latihan: pada suhu sekitar berapa paduan aluminium mulai membutuhkan cek creep? (kunci: sekitar 150 C ke atas).</p>
  <h4>Batas Cakupan</h4><p>Seluruh aplikasi akhir Buku 45 kembali difokuskan pada logam rekayasa di Bab 21.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan studi kasus penutup Bab 21. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 & 15, Wiley.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Studi Penutup: Pipa Uap Utama P91 dan Bilah Turbin dalam Satu Peta Desain</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh rumus, standar, dan prosedur Buku 45 dalam satu perbandingan dua komponen industri paling ikonik.</p>
  <details>
  <summary><h3>A. Kasus 1: Pipa Uap Utama Baja P91 pada Pembangkit Superkritikal</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi tebal dinding, tegangan ekivalen, faktor W las, dan target umur 200.000 jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun verifikasi desain awal pipa uap P91 dari tekanan dan suhu operasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kondisi: D_o = 355,6 mm, P = 18 MPa, T = 580 C (853,15 K), target 200.000 jam.</li>
    <li>Tegangan izin P91 ilustratif ~100 MPa dengan W = 0,80 (retak Tipe IV).</li>
    <li>Perhitungan tebal dinding minimum ASME B31.1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pipa P91 (9Cr-1Mo-V-Nb): standar modern pipa uap utama PLTU superkritikal.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_m = P*D_o / [ 2*(S*E*W + P*y) ] + A_corr (gunakan y = 0,4 atau 0,5 sesuai B31.1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan P = 18 MPa, D_o = 355,6 mm, S = 100 MPa, E = 1,0, W = 0,80, y = 0,5, A_corr = 2 mm: penyebut = 2*(80 + 9) = 178 MPa, sehingga t_m = 18*355,6/178 + 2 = 38,0 mm. Latihan: hitung penghematan ketebalan dibandingkan baja P22 yang hanya memiliki S = 45 MPa (W = 0,85, y = 0,5) (kunci: P22 butuh sekitar 70 mm, hampir dua kali lipat tebalnya!).</p>
  <h4>Batas Cakupan</h4><p>Wajib mendampingi desain dengan pengawasan ketat suhu PWHT dan inspeksi PAUT/TOFD.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 3D, 8D, 11B, 11D, dan 19D. <strong>Sumber:</strong> Tamura, Abe, Shiba, Sakasegawa, & Tanigawa (2013), Larson-Miller Constant of Heat-Resistant Steel, Metallurgical and Materials Transactions A, 44, 2645-2661.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Bilah Turbin Gas Berpendingin Superalloy Nikel</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi berbasis batas regangan kecil (0,2%) dan umur pendek (10.000 jam) di suhu ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan tegangan sentrifugal bilah dengan kurva LMP superalloy.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Suhu logam 900 C (1.173,15 K) dengan pendinginan udara internal & TBC.</li>
    <li>Target umur rencana 10.000 jam (log10 = 4,0) sebelum overhaul.</li>
    <li>Tegangan sentrifugal di akar bilah sigma = m_b * omega^2 * r_cg / A_akar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Beban sentrifugal: beban tarik kontinu sepanjang umur putar yang memicu creep aksial bilah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung LMP_target = 1.173,15 * (20 + 4) = 28.156 K, lalu bandingkan sigma_akar terhadap kurva LMP superalloy.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bilah massa 0,25 kg, r_cg = 0,40 m, berputar 6.000 rpm (omega = 628,3 rad/s), luas akar A = 300 mm^2. Gaya sentrifugal F = 0,25*628,3^2*0,40 = 39.476 N. Tegangan akar sigma = F / 300 = 131,6 MPa. Latihan: berapa LMP target pada 950 C (1.223,15 K) untuk 10.000 jam dengan C = 20? (kunci: 29.356 K).</p>
  <h4>Batas Cakupan</h4><p>Detail metalurgi kristal tunggal superalloy Ni berada di luar cakupan Buku 45.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1E, 7A, 11C, dan 12A. <strong>Sumber:</strong> Callister & Rethwisch (2020), Materials Science and Engineering: An Introduction, ed. ke-10, Bab 8 & 15, Wiley.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Berdampingan Dua Peta Suhu-Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan pipa P91 dan bilah turbin dalam satu kerangka analisis parameter waktu-suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan mengapa dua komponen berbeda jauh memakai prinsip fisika identik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pipa P91: T_H ≈ 0,48, umur 200.000 jam, fokus patah & lasan.</li>
    <li>Bilah turbin: T_H ≈ 0,72, umur 10.000 jam, fokus deformasi kecil & oksidasi.</li>
    <li>Kesatuan hukum Norton dan Larson-Miller di kedua ujung spektrum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Peta perbandingan desain suhu tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiga parameter serentak: T_H, t_desain, dan epsilon_izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meski bilah turbin beroperasi pada suhu 320 C lebih panas daripada pipa uap, keduanya sama-sama berada dalam domain dislocation creep dan dievaluasi dengan kurva Larson-Miller! Latihan: komponen mana yang lebih cepat mencapai batas celah sebelum patah? (kunci: bilah turbin).</p>
  <h4>Batas Cakupan</h4><p>Menegaskan fleksibilitas alat desain Buku 45.</p>
  <h4>Keterkaitan</h4><p>Menyambung kembali Bab 11C. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Daftar Periksa Lima Poin Sebelum Menyetujui Desain Suhu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Lima pertanyaan wajib audit desain akhir bagi komponen ber-T_H >= 0,35.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan sign-off desain komponen suhu tinggi secara cepat namun menyeluruh.</p>
  <h4>Poin bahasan</h4><ul>
    <li>(1) Apakah T_H >= 0,35 sudah diperiksa pada suhu desain maksimum + hot-spot?</li>
    <li>(2) Apakah data creep diambil dari sumber kode resmi atau memiliki E_t <= 10?</li>
    <li>(3) Apakah batas patah (0,67 SR) dan batas regangan (epsilon_izin) sama-sama terpenuhi?</li>
    <li>(4) Apakah faktor reduksi las W, oksidasi, dan baut tahan relaksasi sudah dipasang?</li>
    <li>(5) Apakah program monitoring suhu/diameter/NDT sudah dijadwalkan?</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sign-off desain suhu tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tolak desain bila satu saja dari lima gerbang di atas belum memiliki bukti numerik atau standar rujukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit pipa uap utama 580 C: T_H = 0,48 (ya), data ASME II-D (ya), cek W = 0,80 dan A_corr = 2 mm (ya), baut B16 (ya), rencana PAUT & creep pips tiap 4 tahun (ya). Status: SIAP FABRIKASI. Latihan: apa dampak jika poin (4) diabaikan pada sambungan las P91? (kunci: risiko retak Tipe IV prematur).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk seluruh peralatan industri bertekanan dan turbin suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh isi Buku 45. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Penutup dan Transisi Menuju Buku 46 (Mekanika Retakan / Fracture Mechanics)</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 45 dan menempatkannya tepat sebelum buku penutup rumpun tentang mekanika patahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan peralihan dari Buku 45 ke Buku 46 saat retak makro terdeteksi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Buku 42-43: kelelahan siklus (S-N, Goodman, Miner).</li>
    <li>Buku 44: patah getas suhu rendah (DBTT, Charpy).</li>
    <li>Buku 45: merayap suhu tinggi (Norton, Larson-Miller, Robinson).</li>
    <li>Buku 46: mekanika patahan (K_Ic, J-integral, CTOD, Hukum Paris, dan C*).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penutup resmi rumpun Kekuatan Material dan Teori Kegagalan (Buku 38 hingga Buku 46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila komponen suhu tinggi belum memiliki retak makro, pakai Buku 45; bila NDT sudah menemukan retak terukur, lanjutkan evaluasi laju perambatannya memakai Buku 46.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa uap P91 yang memiliki retak Tipe IV sedalam 6 mm harus segera dinilai menggunakan mekanika retakan suhu tinggi (Buku 46) untuk menghitung apakah retak tersebut akan menembus dinding sebelum jadwal overhaul berikutnya. Latihan: buku mana yang menjadi penutup akhir rumpun Kekuatan Material dan Teori Kegagalan? (kunci: Buku 46).</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Blueprint Buku 45.</p>
  <h4>Keterkaitan</h4><p>Menjembatani langsung ke target terakhir rumpun ini: Blueprint Buku 46. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 15 (Creep and Stress Rupture), Pearson.</p>
  </details>
</details>

