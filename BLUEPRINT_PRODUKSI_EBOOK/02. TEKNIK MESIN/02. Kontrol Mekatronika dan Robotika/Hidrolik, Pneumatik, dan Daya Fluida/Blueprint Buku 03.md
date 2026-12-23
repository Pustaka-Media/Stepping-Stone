<h1>Jantung Sistem Hidrolik: Pompa Gear, Vane, dan Piston</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> Jenis pompa hidrolik perpindahan positif dalam sistem daya fluida: gear (eksternal dan internal tipe bulan sabit/gerotor), vane (tak seimbang dan seimbang), piston aksial (swash plate dan bent axis), serta piston radial; fixed versus variable displacement (kompensator tekanan DR, load-sensing DFR, pembatas daya/torsi, dan pengenalan elektro-hidrolik); prinsip perpindahan fluida positif; karakteristik debit, tekanan kerja, riak aliran (flow ripple), efisiensi volumetrik–mekanik–keseluruhan, dan neraca panas lokal; kebisingan akustik, kavitasi, aerasi, priming, dan instalasi sisi hisap; pengaruh viskositas, temperatur, serta kode kebersihan fluida ISO 4406; pengujian keadaan tunak menurut ISO 4409:2019; pemilihan pompa di dalam keluarga gear, vane, dan piston; serta keselamatan instalasi ISO 4413:2010, komisioning, diagnostik, dan pemeliharaan preventif. Perbandingan lintas teknologi aktuator (motor listrik versus pneumatik versus hidrolik) dibahas pada Buku 47 (Kontrol Mekatronika dan Robotika). TIDAK membahas perhitungan desain internal atau CFD tingkat lanjut, tidak membahas motor hidrolik (cakupan Buku 06 Kontrol Mekatronika dan Robotika), tidak membahas perancangan terperinci reservoir/filter/pendingin/akumulator sebagai subsistem HPU tersendiri (cakupan Buku 04 Kontrol Mekatronika dan Robotika), serta tidak membahas pompa aplikasi daya fluida mobile khusus secara mendalam.</p>

<ul>
  <li>Bab 1: Peran Pompa dan Prinsip Perpindahan Fluida Positif (5 subbab)</li>
  <li>Bab 2: Parameter Kinerja Dasar: Kapasitas, Debit, Tekanan, dan Torsi (5 subbab)</li>
  <li>Bab 3: Efisiensi Volumetrik, Mekanik–Hidrolik, dan Keseluruhan (5 subbab)</li>
  <li>Bab 4: Pompa Gear Eksternal: Konstruksi, Pemindahan, dan Perangkap Fluida (5 subbab)</li>
  <li>Bab 5: Pompa Gear Internal: Bulan Sabit dan Gerotor (5 subbab)</li>
  <li>Bab 6: Pompa Vane Tak Seimbang dan Mekanisme Eksentrisitas (5 subbab)</li>
  <li>Bab 7: Pompa Vane Seimbang: Cincin Kam Elips dan Keseimbangan Radial (5 subbab)</li>
  <li>Bab 8: Pompa Piston Aksial Swash Plate (6 subbab)</li>
  <li>Bab 9: Pompa Piston Aksial Bent Axis (5 subbab)</li>
  <li>Bab 10: Pompa Piston Radial dan Konfigurasi Tekanan Sangat Tinggi (5 subbab)</li>
  <li>Bab 11: Perbandingan Kapasitas Tetap (Fixed) versus Variabel (Variable Displacement) (5 subbab)</li>
  <li>Bab 12: Kontrol Pompa Variabel: Kompensator Tekanan dan Load-Sensing (5 subbab)</li>
  <li>Bab 13: Pembatas Daya (Torque/Power Limiting) dan Pengaturan Sudut Swash Plate (5 subbab)</li>
  <li>Bab 14: Pulsasi Aliran (Flow Ripple), Gelombang Tekanan, dan Kebisingan Akustik (5 subbab)</li>
  <li>Bab 15: Kavitasi, Aerasi, dan Batas Tekanan Sisi Hisap (5 subbab)</li>
  <li>Bab 16: Priming, Geometri Saluran Hisap, dan Pencegahan Kebocoran Udara (5 subbab)</li>
  <li>Bab 17: Pengaruh Viskositas, Temperatur, dan Kebersihan Fluida terhadap Pompa (5 subbab)</li>
  <li>Bab 18: Pengujian Kinerja Keadaan Tunak Menurut ISO 4409:2019 (5 subbab)</li>
  <li>Bab 19: Metodologi Pemilihan Pompa dalam Keluarga Gear, Vane, dan Piston (6 subbab)</li>
  <li>Bab 20: Keselamatan Instalasi, Diagnostik Gangguan, dan Pemeliharaan Preventif Pompa (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Peran Pompa dan Prinsip Perpindahan Fluida Positif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan posisi pompa hidrolik sebagai konverter daya mekanik putar menjadi energi tekanan dan aliran fluida dalam sistem perpindahan positif, serta membatasi cakupan terhadap pompa non-positif (sentrifugal) dan motor hidrolik.</p>
  <details>
  <summary><h3>A. Pompa sebagai penghasil aliran, bukan tekanan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan kausal antara aliran keluaran pompa dan hambatan beban yang membentuk tekanan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme pembentukan debit dan pembentukan tekanan pada pompa hidrolik perpindahan positif.</p>
  <h4>Poin bahasan</h4><ul><li>Peran pompa memindahkan volume fluida per putaran menuju rangkaian tertutup.</li><li>Hambatan beban, katup pelepas tekanan, dan gesekan pipa sebagai pembangkit tekanan kerja.</li><li>Perbandingan visual pompa berpindah ke tangki bebas versus melawan silinder berbeban.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Debit teoretis Q_t (L/menit atau m³/s), tekanan kerja p (bar atau Pa), beban eksternal F (N), luas penampang aktuator A (m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_t = V_g · n / 1000 (L/menit, V_g dalam cm³/put, n dalam rpm); tekanan kerja timbul dari p = F / A ditambah rugi tekanan Δp.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa 20 cm³/put berputar 1.500 rpm menghasilkan Q_t = 30 L/menit; saat keluaran mengalir bebas ke tangki tekanan hampir 0 bar, saat menahan beban 50 kN pada silinder 50 cm² tekanan naik ke 100 bar. Latihan: hitung tekanan saat beban meningkat 25% dan debit tetap.</p>
  <h4>Batas Cakupan</h4><p>Membahas konsep dasar pembentukan tekanan tanpa membahas konstruksi katup pelepas tekanan atau aktuator silinder secara rinci (Buku 05/07). Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip hukum Pascal dari Buku 01 dan menjadi fondasi seluruh Bab 2 hingga Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pompa 'menciptakan' tekanan sendiri tanpa hambatan hilir, padahal tekanan hanya terbangun ketika aliran tertahan oleh beban atau katup.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip perpindahan fluida positif (positive displacement)</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan mekanisme ruang kerja yang mengembang, memerangkap, dan menyusut untuk memindahkan volume fluida terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga fase siklus perpindahan positif dan peran penyegelan internal.</p>
  <h4>Poin bahasan</h4><ul><li>Pembentukan ruang vakum parsial saat volume ruang hisap membesar.</li><li>Isolasi paket fluida dari sisi hisap menuju sisi tekan melalui celah rapat.</li><li>Kompresi dan pengeluaran fluida akibat penyusutan volume ruang buang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Volume geometrik per putaran V_g (cm³/put), ruang mati (dead volume) V_0, celah penyegelan internal h (µm), perpindahan positif (PD).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga syarat pompa PD: (1) pemisahan ruang hisap dan tekan oleh elemen rapat, (2) perubahan volume siklus positif, (3) aliran hampir proporsional terhadap kecepatan putar n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memetakan siklus satu gigi, satu bilah vane, dan satu langkah piston pada sumbu sudut putar 0°–360°. Latihan: identifikasi bagian penyegel internal pada skema pompa gear eksternal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung aliran bocor Laminer atau elastohidrodinamik pada celah sempit (dirujuk ringkas pada Bab 3). Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi Bab 4–10 yang menguraikan implementasi fisik PD pada gear, vane, dan piston.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan prinsip kerja pompa PD dengan pompa sentrifugal yang mengandalkan percepatan sentrifugal dan gaya kinetik impeler.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan pompa perpindahan positif versus non-positif</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kurva tekanan–aliran (Q–p), kemampuan menahan tekanan tinggi, dan kebutuhan katup pengaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih keluarga prinsip kerja yang sesuai antara pompa PD untuk hidrolik daya dan pompa sentrifugal untuk transfer fluida.</p>
  <h4>Poin bahasan</h4><ul><li>Kemiringan kurva Q–p: hampir vertikal (PD) vs melandai tajam (sentrifugal).</li><li>Respons saat saluran keluaran tertutup penuh (dead-head).</li><li>Pengaruh perubahan viskositas fluida terhadap unjuk kerja kedua tipe.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kurva karakteristik Q–p, tekanan shut-off (sentrifugal), tekanan puncak kontinu (PD), viskositas kinematik ν (cSt atau mm²/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kriteria aplikasi: jika tekanan kerja di atas 10 bar dan kecepatan aktuator harus stabil terhadap variasi beban, pilih pompa PD; pasang katup pelepas tekanan (PRV) wajib sesuai ISO 4413:2010.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa sentrifugal tertutup tetap aman pada batas panas tertentu, sedangkan pompa PD tertutup tanpa PRV akan melonjakkan tekanan hingga merusak selang atau poros. Latihan: klasifikasikan 5 skenario industri ke PD atau sentrifugal.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan pada batas sistem hidrolik industri; tidak merancang impeler sentrifugal atau sudu difuser. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 01 (lingkup daya fluida) dengan standar keselamatan pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kewajiban katup pelepas tekanan saat menguji pompa PD pada bangku uji atau instalasi baru.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi keluarga pompa hidrolik industri</h3></summary>
  <p><strong>Catatan:</strong> Menyusun taksonomi pompa gear, vane, dan piston menurut geometri ruang kerja dan sifat kapasitasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi setiap sub-keluarga pompa pada rentang tekanan dan kapasitas kerja tipikal.</p>
  <h4>Poin bahasan</h4><ul><li>Keluarga gear: eksternal dan internal (bulan sabit, gerotor).</li><li>Keluarga vane: tak seimbang dan seimbang (sepasang lobi elips).</li><li>Keluarga piston: aksial (swash plate, bent axis) dan radial.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang tekanan tipikal: gear (hingga 200–250 bar), vane (hingga 140–210 bar), piston (hingga 350–450+ bar); fixed vs variable displacement.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks taksonomi dua sumbu (tipe elemen pemindah vs kemampuan ubah volume geometrik) sebelum masuk ke pemilihan detail di Bab 19.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemetaan 6 pompa katalog (misal gear 16 cm³/put, vane seimbang 45 cm³/put, piston aksial 71 cm³/put) ke dalam kelas konstruksi dan tekanan kontinu. Latihan: kelompokkan 4 kode simbol ISO 1219 dari Buku 02 ke klasifikasi ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pompa sekrup khusus, peristaltik, atau pompa kriogenik di luar lingkup hidrolik daya standar. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan terstruktur menuju Bab 4 (gear eksternal) hingga Bab 10 (piston radial).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh pompa gear berkapasitas tetap selalu lebih buruk dibanding pompa piston tanpa menimbang biaya dan toleransi kontaminasi.</p>
  </details>
  <details>
  <summary><h3>E. Aliran energi, rugi daya, dan peta batas cakupan buku</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan rantai konversi daya dari penggerak mula (motor listrik/diesel) menuju poros pompa dan fluida bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya masuk poros dan daya hidrolik keluaran serta menegaskan pemisahan bahasan dari buku tetangga.</p>
  <h4>Poin bahasan</h4><ul><li>Rantai daya: motor penggerak → kopling → poros pompa → fluida bertekanan → rangkaian hidrolik.</li><li>Rugi daya menjadi panas dan suara akibat gesekan mekanik dan kebocoran internal.</li><li>Batas cakupan terhadap Buku 04 (HPU), Buku 06 (motor hidrolik), dan Buku 47 (aktuator).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daya mekanik poros P_in = T · ω (W), daya hidrolik keluar P_h = p · Q (W), torsi poros T (N·m), kecepatan sudut ω = 2πn/60 (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi praktis SI/industri: P_h (kW) = p (bar) · Q (L/menit) / 600; P_in (kW) = T (N·m) · n (rpm) / 9.549.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa mengalirkan 40 L/menit pada 150 bar menghasilkan P_h = 10 kW; bila efisiensi keseluruhan 0,80 maka motor penggerak minimal harus memasok 12,5 kW. Latihan: hitung selisih daya 2,5 kW yang berubah menjadi panas ke fluida.</p>
  <h4>Batas Cakupan</h4><p>Rujukan sumber: Esposito (2009), Parr (2011), ISO 4413:2010. Tidak merancang penukar panas atau reservoir (milik Buku 04).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan definisi besaran kerja yang akan diurai kuantitatif pada Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai tekanan puncak sesaat sebagai dasar daya kontinu motor penggerak sehingga menyebabkan pemborosan ukuran motor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Parameter Kinerja Dasar: Kapasitas, Debit, Tekanan, dan Torsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan seluruh besaran dasar katalog pompa hidrolik — kapasitas geometrik, debit aktual, peringkat tekanan, kecepatan putar, dan kebutuhan torsi — sesuai konvensi satuan SI dan standar pengujian ISO 4409:2019.</p>
  <details>
  <summary><h3>A. Kapasitas geometrik (displacement) dan volume per putaran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep volume geometrik teoretis V_g yang dipindahkan poros selama satu putaran penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung volume perpindahan dari spesifikasi katalog dan mengonversi antar-satuan cm³/put, mL/put, dan in³/rev.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan kapasitas geometrik V_g, kapasitas efektif terukur, dan volume ruang mati.</li><li>Faktor konversi 1 in³/rev ≈ 16,387 cm³/put.</li><li>Dampak ukuran V_g terhadap dimensi fisik rumah pompa dan torsi poros.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>V_g (cm³/put atau m³/put), kapasitas per radian D_p = V_g / (2π) (m³/rad), 1 cm³ = 1 mL = 10⁻⁶ m³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi cepat: V_g (m³/rad) = V_g (cm³/put) × 10⁻⁶ / (2π); untuk pompa variabel gunakan V_g,maks dan fraksi sudut langkah α.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa 2,5 in³/rev memiliki V_g = 40,97 cm³/put (≈ 41 cm³/put) atau D_p = 6,52 × 10⁻⁶ m³/rad. Latihan: konversikan kapasitas 28 cm³/put dan 63 cm³/put ke in³/rev dan m³/put.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas parameter katalog dan hubungan makroskopik; penurunan rumus volume geometrik detail per jenis pompa dibahas di Bab 4–10. Sumber acuan: Esposito (2009); ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Menjadi besaran masukan utama bagi perhitungan debit pada subbab 2.B dan torsi pada subbab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan kapasitas per putaran (cm³/put) dengan debit per menit (L/menit) saat membaca label pelat nama pompa.</p>
  </details>
  <details>
  <summary><h3>B. Debit teoretis, debit aktual, dan faktor slip internal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan debit ideal tanpa kebocoran dari debit nyata yang diukur pada port keluar bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung debit aktual Q_a berdasarkan laju kebocoran internal (slip) akibat beda tekanan Δp.</p>
  <h4>Poin bahasan</h4><ul><li>Ketergantungan linear Q_t terhadap kecepatan putar n.</li><li>Munculnya aliran bocor internal Q_s yang meningkat seiring tekanan Δp dan turunnya viskositas.</li><li>Pengaruh rasio kompresi fluida (bulk modulus) pada tekanan tinggi terhadap debit efektif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Debit teoretis Q_t (L/menit), debit aktual Q_a (L/menit), debit kebocoran Q_s (L/menit), beda tekanan Δp = p_out − p_in (bar atau Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_t = V_g · n / 1000; Q_a = Q_t − Q_s; model linear sederhana aliran laminer: Q_s ≈ C_s · Δp / µ (µ viskositas dinamik, C_s koefisien geometri celah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa 32 cm³/put pada 1.500 rpm memberi Q_t = 48 L/menit; bila pada 200 bar terjadi Q_s = 3,6 L/menit maka Q_a = 44,4 L/menit. Latihan: hitung Q_a bila tekanan dinaikkan menjadi 250 bar pada viskositas tetap.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan aliran bocor bersifat laminer isothermal; efek termal celah tingkat lanjut tidak dibahas (di luar cakupan buku ini). Sumber acuan: Esposito (2009); ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 1.A dengan definisi efisiensi volumetrik η_v pada Bab 3.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap debit pompa PD mutlak konstan berapa pun tekanan kerjanya sehingga kecepatan aktuator tampak melambat di luar dugaan.</p>
  </details>
  <details>
  <summary><h3>C. Peringkat tekanan: nominal, kontinu, intermiten, dan puncak</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan klasifikasi batas tekanan operasi pada lembar data pabrikan untuk menjaga umur lelah komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan kurva siklus beban tekanan terhadap batas kontinu, intermiten, dan puncak pompa.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan tekanan kontinu (steady-state), intermiten (durasi terbatas, misal 10% siklus), dan puncak sesaat (surge).</li><li>Dampak over-pressure terhadap kelelahan bantalan, deformasi rumah pompa, dan ekstrusi segel.</li><li>Margin penyetelan katup pelepas tekanan terhadap peringkat pompa.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>p_cont (bar), p_int (bar), p_peak (bar), tekanan port hisap p_in (bar absolut).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tekanan setelan maksimum PRV ≤ p_cont untuk tugas berat terus-menerus, atau ≤ p_int hanya bila siklus tugas terverifikasi di bawah persentase waktu pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa vane katalog mencantumkan p_cont = 160 bar, p_int = 180 bar, p_peak = 210 bar; untuk sistem press yang bekerja 90% waktu pada tekanan tahan, batas setelan PRV tidak boleh melampaui 160 bar. Latihan: periksa kesesuaian 3 pompa terhadap profil tekanan siklik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung umur lelah bantalan L_10 secara detail (ranah konstruksi mekanikal elemen mesin). Sumber acuan: Esposito (2009); ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan kontrol kompensator tekanan pada Bab 12 dan prosedur keselamatan ISO 4413:2010 pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyetel katup pelepas tekanan pada nilai p_peak sehingga pompa mengalami kelelahan prematur dalam hitungan ratus jam.</p>
  </details>
  <details>
  <summary><h3>D. Batas kecepatan putar minimum, nominal, dan maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batasan putaran poros berdasarkan pelumasan hidrodinamik minimum dan risiko kavitasi maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kesesuaian kecepatan motor listrik (4-kutub vs 6-kutub) atau mesin penggerak dengan jendela putaran pompa.</p>
  <h4>Poin bahasan</h4><ul><li>Risiko film pelumas pecah dan kebocoran dominan di bawah n_min.</li><li>Risiko pengisian ruang hisap tidak tuntas, kavitasi, dan gaya sentrifugal berlebih di atas n_max.</li><li>Perbedaan putaran sinkron motor AC 50 Hz (1.450 rpm) dan 60 Hz (1.750 rpm).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>n_min (rpm), n_nom (rpm), n_max (rpm); kecepatan sudut ω = 2πn / 60 (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi n_min ≤ n_operasi ≤ n_max; hitung ulang Q_t apabila pompa yang dirancang untuk 60 Hz (1.750 rpm) dipasang pada jaringan 50 Hz (1.450 rpm, debit turun ≈ 17%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa katalog 1.500 rpm menghasilkan 60 L/menit; bila digerakkan motor 4-kutub 50 Hz pada 1.450 rpm debit teoretis menjadi 58 L/menit. Latihan: tentukan V_g minimum agar debit minimal tetap 60 L/menit pada 1.450 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengendalian kecepatan inverter VFD secara mendalam (ranah kelistrikan dan drive). Sumber acuan: Esposito (2009); ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat operasi penting sebelum menganalisis kavitasi sisi hisap di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan pompa piston aksial di bawah n_min saat kecepatan lambat tanpa memverifikasi pelumasan sepatu piston (slipper).</p>
  </details>
  <details>
  <summary><h3>E. Torsi teoretis, torsi aktual, dan pemilihan penggerak mula</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antara tekanan kerja, kapasitas geometrik, dan beban torsi pada poros penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung torsi aktual dan daya poros yang harus disediakan oleh kopling dan motor penggerak.</p>
  <h4>Poin bahasan</h4><ul><li>Proporsionalitas torsi teoretis terhadap V_g dan beda tekanan Δp.</li><li>Tambahan torsi gesekan mekanik dan hidrodinamik yang tercermin pada η_m.</li><li>Peringkat torsi start-up saat fluida masih dingin dan berviskositas tinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>T_t = V_g · Δp / (2π) (N·m, dengan V_g dalam m³/put dan Δp dalam Pa); atau T_t (N·m) = 0,015915 · V_g (cm³/put) · Δp (bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_a = T_t / η_m; P_in (kW) = T_a (N·m) · n (rpm) / 9.549 = Δp (bar) · Q_a (L/menit) / (600 · η_o).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa 40 cm³/put pada Δp = 200 bar memiliki T_t = 0,015915 × 40 × 200 = 127,3 N·m; bila η_m = 0,90 maka T_a = 141,5 N·m. Latihan: hitung daya motor kW yang diperlukan pada 1.450 rpm.</p>
  <h4>Batas Cakupan</h4><p>Merujuk Esposito (2009) dan ISO 4409:2019; tidak membahas desain pasak poros atau kopling fleksibel secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi parameter dasar sebelum analisis dekomposisi rugi pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai torsi teoretis T_t untuk memilih kopling sehingga kopling tergelincir atau putus pada beban puncak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Efisiensi Volumetrik, Mekanik–Hidrolik, dan Keseluruhan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan dekomposisi rugi energi pompa hidrolik ke dalam efisiensi volumetrik, efisiensi mekanik–hidrolik, dan efisiensi keseluruhan, beserta cara membaca peta kontur iso-efisiensi pada katalog.</p>
  <details>
  <summary><h3>A. Efisiensi volumetrik (η_v) dan kebocoran internal</h3></summary>
  <p><strong>Catatan:</strong> Mendifinisikan rasio debit aktual terhadap debit teoretis serta faktor fisik yang menurunkan η_v.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung η_v dari data uji laju alir dan memprediksi kecenderungannya terhadap tekanan serta viskositas.</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan η_v = Q_a / Q_t = 1 − (Q_s / Q_t).</li><li>Jalur kebocoran internal utama (ujung gigi, pelat samping, sepatu piston, celah radial).</li><li>Efek keausan bertahap yang memperbesar tinggi celah pangkat tiga (h³).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>η_v (tak berdimensi atau %), Q_a, Q_t, Q_s, konstanta bocoran celah Poiseuille ∝ h³ · Δp / µ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur Q_a pada Δp kerja dan viskositas referensi (umumnya ISO VG 46 pada 50 °C); bandingkan dengan Q_t; jika η_v turun di bawah 0,80–0,85 pada pompa industri normal, jadwalkan inspeksi keausan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa dengan Q_t = 50 L/menit menghasilkan Q_a = 46 L/menit pada 180 bar sehingga η_v = 0,92 (92%). Jika celah aus membesar 20%, aliran bocor dapat naik ≈ (1,2)³ = 1,73 kali lipat menjadi 6,9 L/menit (η_v ≈ 0,86). Latihan: hitung kenaikan panas akibat kebocoran tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan Reynolds non-isothermal elastohidrodinamik untuk celah piston–silinder (rujuk Ivantysyn &amp; Ivantysynova, 2001).</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk memahami analisis kebocoran spesifik di Bab 4–10 dan tren temperatur di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pangkat tiga tinggi celah (h³) sehingga meremehkan dampak keausan mikroskopik terhadap jatuhnya debit.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi mekanik–hidrolik (η_m) dan torsi rugi gesekan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan komponen rugi mekanik (gesekan bantalan, segel poros, kontak logam) dan rugi hidrolik (gesekan fluida viskos dan rugi pusaran).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung η_m dari torsi teoretis dan torsi poros terukur serta membedakan rugi kering dari rugi viskos.</p>
  <h4>Poin bahasan</h4><ul><li>Komponen rugi kering (sebanding Δp) vs rugi viskos (sebanding µ · n) vs rugi konstan (bantalan/segel).</li><li>Pengaruh sudut langkah kecil pada pompa variabel terhadap penurunan η_m.</li><li>Peran rasio kompresibilitas fluida dalam rugi torsi tekanan tinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>η_m = T_t / T_a (tak berdimensi atau %), T_f = T_a − T_t (torsi rugi gesekan dalam N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan formula η_m = (V_g · Δp) / (2π · T_a); pada pompa baru dengan fluida sesuai spesifikasi, nilai η_m umumnya berkisar 0,85–0,95 pada titik beban nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila T_t = 127,3 N·m dan torsi terukur pada sensor poros adalah T_a = 143,0 N·m, maka η_m = 0,89 (89%) dan torsi rugi T_f = 15,7 N·m. Latihan: bandingkan daya hilang gesekan pada 1.000 rpm versus 1.800 rpm.</p>
  <h4>Batas Cakupan</h4><p>Model rugi rinci seperti koefisien Wilson atau Schlösser hanya disebut sebagai kerangka perbandingan, bukan derivasi lanjut. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Melengkapi η_v untuk membentuk efisiensi keseluruhan η_o pada subbab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira η_m tetap tinggi ketika pompa variabel beroperasi pada sudut swash plate sangat kecil (debit mendekati nol).</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi keseluruhan (η_o) dan neraca panas lokal pompa</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan η_v dan η_m ke dalam efisiensi konversi daya total η_o serta menghitung laju pembangkitan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan laju daya yang hilang menjadi panas (kW) dan kenaikan temperatur fluida melintasi pompa.</p>
  <h4>Poin bahasan</h4><ul><li>Identitas dasar η_o = P_h / P_in = η_v · η_m.</li><li>Pemisahan panas yang terbawa aliran utama versus aliran buang rumah (case drain).</li><li>Estimasi kenaikan temperatur ΔT pada fluida mineral.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>η_o = η_v · η_m; P_loss = P_in − P_h = P_in (1 − η_o); c_p oli mineral ≈ 1,9–2,0 kJ/(kg·K); ρ ≈ 870 kg/m³.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT (°C) ≈ P_loss (W) / (ρ · Q_a · c_p); aturan praktis cepat untuk oli hidrolik mineral: ΔT (°C) ≈ Δp (bar) · (1/η_o − 1) / 17.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa pada 200 bar dan Q_a = 50 L/menit dengan η_v = 0,92 dan η_m = 0,90 memiliki η_o = 0,828; P_h = 16,67 kW, P_in = 20,13 kW, sehingga P_loss = 3,46 kW dan ΔT aliran ≈ 2,5 °C. Latihan: hitung ulang bila pompa aus menjadi η_v = 0,78.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ukuran penukar panas dan kapasitas tangki diserahkan sepenuhnya ke Buku 04. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Menjadi indikator utama dalam evaluasi energi ketika memilih pompa variabel vs tetap pada Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai η_o = η_v + η_m (penjumlahan) atau mengabaikan suhu case drain yang bisa jauh lebih tinggi dari jalur utama.</p>
  </details>
  <details>
  <summary><h3>D. Membaca peta kontur efisiensi (iso-efficiency map)</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembacaan diagram bukit efisiensi (shell/contour map) pada sumbu tekanan terhadap kecepatan putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan titik operasi terbaik (best efficiency point / BEP) dan menilai area kerja yang boros energi.</p>
  <h4>Poin bahasan</h4><ul><li>Bentuk kurva tertutup kontur η_o, η_v, dan η_m terhadap (n, Δp).</li><li>Zona tekanan rendah tempat rugi gesekan konstan mendominasi.</li><li>Zona tekanan sangat tinggi tempat kebocoran internal mulai menjatuhkan η_v.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sumbu mendatar n (rpm), sumbu tegak Δp (bar), garis kontur η_o (misal 80%, 85%, 90%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot titik operasi aktual (n, Δp) dari profil tugas mesin ke peta katalog; hitung efisiensi rata-rata berbobot waktu jika siklus berubah-ubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa piston aksial mencapai η_o = 90% di sekitar 1.500 rpm dan 180–250 bar, namun turun ke 74% bila dijalankan pada 40 bar. Latihan: tentukan apakah perubahan kecepatan atau ukuran V_g lebih efektif menggeser titik kerja ke zona puncak.</p>
  <h4>Batas Cakupan</h4><p>Peta kontur berbeda antar-pabrikan dan bergantung pada viskositas uji; selalu cek catatan kondisi uji ISO 4409:2019. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat kuantitatif untuk membandingkan keluarga pompa pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menilai sebuah pompa hanya dari satu angka 'efisiensi maksimum 92%' pada brosur tanpa memeriksa efisiensi pada titik operasi nyata.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh bilangan Sommerfeld/parameter tak berdimensi pada efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan hubungan kualitatif antara viskositas, kecepatan, dan tekanan terhadap titik optimal celah pelumasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kurva kompromi antara kebocoran (η_v) dan gesekan viskos (η_m) saat viskositas fluida berubah.</p>
  <h4>Poin bahasan</h4><ul><li>Konsep bilangan operasi λ = µ · n / Δp (atau inversnya).</li><li>Fluida terlalu encer: kebocoran naik tajam (η_v jatuh).</li><li>Fluida terlalu kental: gesekan naik (η_m jatuh) dan risiko kavitasi hisap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Viskositas dinamik µ (Pa·s), kecepatan putar n (put/s), beda tekanan Δp (Pa), parameter pelumasan tak berdimensi µ·n/Δp.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan grafik η_v, η_m, dan η_o terhadap µ·n/Δp untuk menetapkan rentang viskositas kerja optimal pompa (umumnya 16–36 cSt bagi banyak pompa piston).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat temperatur oli naik dari 40 °C (46 cSt) ke 70 °C (16 cSt), η_m meningkat tipis namun η_v pada tekanan 250 bar dapat turun 3–5 poin persen. Latihan: identifikasi kondisi mana yang membuat η_o total mencapai puncak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada tren sistem pompa; bukan analisis tribologi bantalan luncur mendalam. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung untuk Bab 17 tentang pengaruh viskositas dan temperatur fluida.</p>
  <h4>Kesalahan umum</h4><p>Memilih oli hidrolik berviskositas tertinggi yang tersedia dengan asumsi 'lebih kental selalu lebih aman dari kebocoran'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pompa Gear Eksternal: Konstruksi, Pemindahan, dan Perangkap Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas arsitektur mekanik pompa gear eksternal, rumus pendekatan volume geometriknya, fenomena tekanan terperangkap (trapped oil), kompensasi celah aksial, dan keunggulannya untuk aplikasi tekanan menengah.</p>
  <details>
  <summary><h3>A. Konstruksi utama dan jalur aliran pompa gear eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan susunan roda gigi penggerak, roda gigi idler, rumah pompa, pelat samping/bushing, dan port hisap–tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan jalur pemindahan fluida di sepanjang keliling luar gigi dari port masuk menuju port keluar.</p>
  <h4>Poin bahasan</h4><ul><li>Pasangan dua roda gigi lurus (spur) atau miring (helical) yang saling berkait.</li><li>Fluida TIDAK mengalir di antara dua titik singgung gigi tengah, melainkan di kantong antar-gigi sepanjang dinding rumah.</li><li>Arah aliran ditentukan oleh arah putaran poros penggerak.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Diameter luar gigi D_o (mm), diameter dasar D_i (mm), lebar muka gigi L (mm), modul m (mm), jumlah gigi z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri skema potong: ruang masuk membesar saat gigi berpisah (vakum) → fluida terbawa di sekeliling casing luar → gigi kembali bertaut di sisi keluar sehingga fluida terdorong ke port tekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggambarkan alur warna berbeda untuk sisi hisap (biru) dan sisi tekan (merah) pada pompa gear 10 gigi searah jarum jam. Latihan: tentukan posisi port masuk dan keluar bila arah putaran poros dibalik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses manufaktur hobbing roda gigi atau analisis tegangan lentur Lewis pada akar gigi. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Melengkapi taksonomi Bab 1.D dan menjadi pembanding langsung pompa gear internal di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira fluida dipompa melewati celah tengah tempat kedua roda gigi saling bertemu, bukan di sepanjang tepi luar rumah pompa.</p>
  </details>
  <details>
  <summary><h3>B. Perkiraan volume geometrik (V_g) dan faktor pulsasi gigi</h3></summary>
  <p><strong>Catatan:</strong> Memberikan rumus estimasi cepat kapasitas pompa gear eksternal dari dimensi roda gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung V_g dan membandingkan jumlah gigi terhadap kestabilan debit sesaat.</p>
  <h4>Poin bahasan</h4><ul><li>Pendekatan selisih volume silinder luar dan silinder dasar roda gigi.</li><li>Perbandingan profil gigi involut standar versus profil rendah-kebisingan.</li><li>Hubungan jumlah gigi z yang lebih besar terhadap penurunan riak aliran (flow ripple).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>V_g ≈ (π / 4) · (D_o² − D_i²) · L (dalam m³ atau mm³ dikonversi ke cm³).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur D_o, D_i, dan L dalam cm untuk memperoleh V_g langsung dalam cm³/put; periksa kembali faktor koreksi volume profil gigi sekitar 0,90–0,98 terhadap katalog aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa gear eksternal dengan D_o = 5,0 cm, D_i = 3,4 cm, dan L = 2,5 cm memberi estimasi V_g ≈ 0,7854 × (25 − 11,56) × 2,5 = 26,4 cm³/put. Latihan: hitung V_g jika lebar gigi dinaikkan menjadi 3,0 cm (proporsi kapasitas linear).</p>
  <h4>Batas Cakupan</h4><p>Rumus bersifat pendekatan untuk estimasi awal dan identifikasi lapangan; volume eksak pabrikan memperhitungkan kurva involut dan backlash. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menggunakan V_g dari subbab 2.A untuk menghitung debit dan torsi, serta menyiapkan analisis flow ripple di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus luas tanpa mengalikan kedua sisi (sebenarnya kedua roda gigi mengisi rongga setara satu anulus penuh dengan D_o dan D_i).</p>
  </details>
  <details>
  <summary><h3>C. Fenomena fluida terperangkap (trapped oil) dan relief groove</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan tekanan sesaat ketika ruang antara dua gigi tertutup penuh saat transisi tautan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi alur pelepas tekanan (relief groove) pada pelat samping untuk meredam noise dan beban kejut.</p>
  <h4>Poin bahasan</h4><ul><li>Geometri rasio kontak lebih dari 1,0 menciptakan kantong tertutup di zona tautan.</li><li>Kompresi mendadak pada sisi awal dan ekspansi vakum pada sisi akhir tautan.</li><li>Posisi dan ukuran relief groove menuju port tekan dan port hisap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio kontak ε_α &gt; 1,0; modulus bulk fluida β (≈ 1,4–1,8 GPa); lonjakan tekanan Δp_trap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah pelat samping memiliki relief groove simetris (untuk dua arah putar) atau asimetris (khusus satu arah putar); hindari memasang pelat tekanan mundur pada rakitan ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila ruang tertutup menyusut 1% volume fluida tanpa relief groove, tekanan dapat melonjak hingga ≈ 0,01 × 1,5 GPa = 150 bar di atas tekanan kerja. Latihan: jelaskan efek akustik bila alur relief tersumbat serpihan logam.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan aliran transien CFD di dalam alur relief mikrometer. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan analisis kebisingan pada Bab 14.C dan ketahanan bantalan poros.</p>
  <h4>Kesalahan umum</h4><p>Membalik posisi pelat samping (thrust plate) asimetris saat overhaul sehingga merusak alur pelepas dan memecahkan poros.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi celah aksial dan keseimbangan tekanan radial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana bushing/pelat geser bertekanan menjaga kebocoran aksial tetap rendah dan beban radial pada poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan desain gear berpelat tetap versus bertekanan-seimbang (pressure-loaded thrust plates).</p>
  <h4>Poin bahasan</h4><ul><li>Area kompensasi bertekanan di belakang bushing yang mendorong pelat merapat ke muka gigi.</li><li>Asimetri distribusi tekanan keliling yang menghasilkan gaya radial besar ke arah sisi hisap.</li><li>Konsekuensi terhadap ukuran bantalan jurnal/rol dan umur keausan dinding casing.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya radial F_r ≈ K_r · Δp · D_o · L; tekanan kompensasi belakang pelat p_comp; segel angka-8 (figure-8 seal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan gaya radial tipikal pada 200 bar untuk pompa gear eksternal tanpa penyeimbang; perhatikan jalur drain internal untuk memastikan beban aksial tidak berlebihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pompa gear D_o = 50 mm, L = 25 mm, Δp = 200 bar, dengan koefisien gaya radial K_r ≈ 0,8, gaya radial mencapai sekitar 20 kN yang harus dipikul bantalan poros. Latihan: identifikasi tanda keausan 'bulan sabit' (cut-in) di dinding sisi hisap saat inspeksi.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada prinsip fungsional pompa; pemilihan tipe bantalan jurnal atau rol dirujuk ke materi elemen mesin. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menjadi kontras langsung terhadap keseimbangan gaya radial pada pompa vane seimbang di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan orientasi segel angka-8 (figure-8) ketika merakit kembali pompa gear sehingga kompensasi aksial gagal.</p>
  </details>
  <details>
  <summary><h3>E. Karakteristik aplikasi, kelebihan, dan keterbatasan gear eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan profil unjuk kerja pompa gear eksternal dalam spektrum tekanan, kebisingan, biaya, dan ketahanan kontaminasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kapan pompa gear eksternal merupakan pilihan paling ekonomis dan andal.</p>
  <h4>Poin bahasan</h4><ul><li>Keunggulan: konstruksi sederhana, biaya rendah, toleran terhadap kontaminasi sedang, ukuran ringkas.</li><li>Keterbatasan: fixed displacement saja, tingkat kebisingan relatif tinggi, efisiensi turun lebih cepat akibat keausan casing.</li><li>Aplikasi tipikal: sistem pelumasan, sirkulasi pendingin, unit daya industri tekanan rendah–menengah (hingga 200–250 bar).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tingkat kebersihan tipikal ISO 4406: 19/17/14 atau 18/16/13; tekanan kontinu umumnya 100–250 bar tergantung kelas desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan kebutuhan tugas: jika tidak membutuhkan kontrol debit variabel, tekanan ≤ 200 bar, dan ruang biaya terbatas, pertimbangkan gear eksternal terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sirkuit power-pack sederhana untuk dongkrak bengkel dan sirkulasi oli filter (kidney loop) sangat ideal memakai pompa gear eksternal. Latihan: sebutkan 2 alasan mengapa pompa gear eksternal kurang cocok untuk sistem servo presisi tinggi di pabrik.</p>
  <h4>Batas Cakupan</h4><p>Merujuk Parr (2011) dan Esposito (2009); perbandingan final lintas seluruh keluarga pompa dilakukan di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar perbandingan dengan pompa gear internal pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pompa gear eksternal pada tekanan puncak kontinu di atas rating sehingga casing tergerus parah (break-in groove berlebihan).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pompa Gear Internal: Bulan Sabit dan Gerotor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi dan kinerja pompa gear internal (tipe crescent dan gerotor), mekanisme penurunan riak aliran, karakteristik kebisingan rendah, serta batas tekanannya.</p>
  <details>
  <summary><h3>A. Arsitektur pompa gear internal tipe bulan sabit (crescent)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan susunan roda gigi dalam (pinion penggerak) dan roda gigi luar (ring gear) yang dipisahkan penyekat bulan sabit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengikuti aliran fluida sepanjang ruang hisap dan tekan di sekitar sekat crescent.</p>
  <h4>Poin bahasan</h4><ul><li>Roda gigi dalam bersinggungan eksentris dengan roda gigi luar yang memiliki lebih banyak gigi.</li><li>Sekat bulan sabit (crescent) stasioner mengisolasi ujung gigi sisi hisap dari sisi tekan.</li><li>Sudut kontak hisap–tekan yang panjang memungkinkan pengisian fluida lebih tenang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jumlah gigi pinion z_1, jumlah gigi ring z_2 (umumnya z_2 − z_1 ≥ 2 untuk tipe crescent), eksentrisitas e.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi arah putaran, titik pelepasan gigi (sisi hisap membesar), jalur terpisah di sisi luar/dalam crescent, dan titik tautan kembali (sisi tekan menyusut).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memetakan aliran oli viskositas tinggi pada pompa gear internal 12/15 gigi berkecepatan 1.000 rpm. Latihan: jelaskan konsekuensi jika jarak bebas ujung gigi ke dinding crescent terlalu besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pompa gear internal fluida kimia korosif atau umpan aspal suhu ekstrem secara rinci. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pompa gear eksternal pada Bab 4 dengan menyoroti keunggulan hisap dan kebisingan.</p>
  <h4>Kesalahan umum</h4><p>Menyangka roda gigi luar berputar berlawanan arah dengan pinion dalam, padahal keduanya berputar searah.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi pompa gerotor (generated rotor) tanpa bulan sabit</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pasangan rotor dalam (N gigi) dan rotor luar (N+1 gigi) dengan profil trokoida kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara ruang kerja menyegel sendiri tanpa memerlukan komponen crescent terpisah.</p>
  <h4>Poin bahasan</h4><ul><li>Selisih tepat satu gigi (z_2 = z_1 + 1) sehingga setiap puncak rotor dalam selalu menyentuh kurva dalam rotor luar.</li><li>Bentuk kurva trokoida memberikan lebih banyak rongga pembawa per putaran.</li><li>Kompak secara aksial, ideal untuk pompa pelumas terintegrasi dan motor kecepatan lambat (untuk motor dirujuk ke Buku 06).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio gigi z_1 : (z_1 + 1), eksentrisitas e, lebar rotor L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri satu kantong fluida dari minimum (0°) menuju maksimum (180°) lalu kembali minimum (360°); periksa ketiadaan jalur pintas antar-kantong saat setiap puncak menyegel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gerotor 6/7 (rotor dalam 6 lobus, luar 7 rongga) menghasilkan 7 siklus pemompaan per putaran poros luar, atau 6 siklus relatif. Latihan: hitung perbandingan frekuensi pulsasi gerotor 6/7 terhadap gear eksternal 10 gigi pada 1.500 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan parametrik epitrokoida atau hipotrokoida secara kalkulus penuh. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep penyegelan geometris di Bab 1.B dengan karakteristik pulsasi rendah pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gerotor dapat beroperasi pada tekanan 350 bar seperti pompa piston tanpa membatasi deformasi rotor tipis.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik kebisingan rendah dan kemampuan hisap gear internal</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis alasan desain gear internal menghasilkan suara lebih halus dan tahan terhadap viskositas tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keuntungan sudut buka port hisap yang lebar terhadap risiko kavitasi.</p>
  <h4>Poin bahasan</h4><ul><li>Durasi transisi dari ruang hisap ke ruang tekan berlangsung lebih lama (sudut kontak lebar).</li><li>Pulsasi aliran dan tekanan puncak lebih rendah dibandingkan gear eksternal setara.</li><li>Kemampuan menangani oli dingin/kental dan pengoperasian stabil pada putaran rendah maupun tinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tingkat tekanan suara tipikal (dB(A) pada jarak 1 m), penurunan riak aliran (flow ripple %), viskositas kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan spesifikasi tingkat kebisingan katalog pada tekanan dan kecepatan setara (misal 150 bar, 1.500 rpm) antara gear eksternal dan gear internal kompensasi ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin cetak injeksi plastik modern sering memakai pompa gear internal servo-driven karena tingkat suara bisa 10–15 dB(A) lebih rendah dibanding gear eksternal klasik. Latihan: hitung penurunan daya akustik relatif untuk pengurangan 10 dB(A).</p>
  <h4>Batas Cakupan</h4><p>Teori pengukuran tingkat kebisingan ruang anekoik dan standar ISO 4412 hanya disinggung pada Bab 14. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan argumen pemilihan pompa pada lingkungan pabrik dalam ruangan di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua pompa gear internal hanya bertekanan rendah; versi kompensasi radial–aksial modern mampu mencapai 250–300 bar kontinu.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi celah ganda dan peringkat tekanan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknologi segmen pengisi bertekanan (radial dan aksial) pada pompa gear internal industri modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pompa gear internal klasik (tekanan menengah) dari varian kompensasi ganda (tekanan tinggi).</p>
  <h4>Poin bahasan</h4><ul><li>Kombinasi segmen crescent dua-bagian yang terdorong merapat secara radial oleh tekanan keluaran.</li><li>Pelat tekan aksial yang menutup celah samping secara proporsional terhadap tekanan kerja.</li><li>Stabilitas efisiensi volumetrik η_v pada putaran rendah (hingga 300–500 rpm) dalam sistem VFD.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Celah radial terkompensasi, gaya tekan segmen, rentang tekanan kontinu hingga 250–300+ bar pada varian industri tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa lembar data pabrikan untuk memverifikasi apakah pompa memakai desain rigid (clearance tetap) atau kompensasi ganda sebelum dipasang pada sistem servo-hidrolik kecepatan variabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa gear internal kompensasi ganda mampu mempertahankan η_v di atas 90% saat dikendalikan motor servo dari 400 hingga 1.800 rpm. Latihan: bandingkan keunggulan biaya dan keandalan terhadap pompa piston aksial variabel.</p>
  <h4>Batas Cakupan</h4><p>Detail material pelapisan geser segmen dan geometri pegas daun tidak diuraikan dalam buku tingkat pengantar ini. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke analisis efisiensi sistem pompa-kecepatan-variabel pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan persyaratan kebersihan fluida yang lebih ketat (ISO 4406 18/16/13 atau lebih baik) pada pompa gear internal berkompensasi.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan dan batasan operasional gear internal vs eksternal</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kriteria perbandingan langsung di dalam sub-keluarga pompa gear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pilihan antara gear eksternal, crescent klasik, crescent kompensasi tinggi, dan gerotor.</p>
  <h4>Poin bahasan</h4><ul><li>Biaya akuisisi dan ketersediaan suku cadang.</li><li>Toleransi kontaminasi, rentang viskositas, dan level kebisingan.</li><li>Ukuran amplop instalasi serta ketersediaan konfigurasi tandem (multistage).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks keputusan 4 parameter: tekanan kerja, target dB(A), rentang viskositas (cSt), anggaran komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel perbandingan sederhana berbobot untuk proyek aktual; eliminasi varian yang melampaui batas tekanan kontinu atau target dB(A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin perkakas dalam ruang produksi padat yang menuntut ≤ 68 dB(A) pada 180 bar, gear internal mengungguli gear eksternal standar. Latihan: tentukan pilihan pompa untuk unit transfer pelumas kental 320 cSt bertekanan 40 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan dengan pompa vane atau piston secara menyeluruh (disimpan untuk Bab 19). Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menutup keluarga pompa gear (Bab 4–5) sebelum beralih ke keluarga pompa vane di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih gerotor bertekanan rendah untuk sirkuit pres yang membutuhkan penahanan tekanan 200 bar dalam waktu lama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pompa Vane Tak Seimbang dan Mekanisme Eksentrisitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi dasar pompa vane (baling-baling geser) tipe tak seimbang, rumus geometrik eksentrisitas, mekanisme perubahan kapasitas variabel, serta alasan munculnya gaya radial tidak seimbang pada poros.</p>
  <details>
  <summary><h3>A. Konstruksi rotor, slot bilah (vane), dan cincin kam melingkar</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan susunan rotor beralur, bilah geser (vane), dan cincin kam (cam ring) silindris eksentris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme pembentukan ruang kerja sabit dan pemompaan fluida satu kali per putaran.</p>
  <h4>Poin bahasan</h4><ul><li>Cincin kam berbentuk lingkaran yang pusatnya digeser sejauh eksentrisitas e dari sumbu rotor.</li><li>Bilah vane terdorong keluar menyentuh dinding cincin kam oleh gaya sentrifugal dan tekanan bawah-bilah.</li><li>Satu zona hisap (180° pertama) dan satu zona tekan (180° kedua) per putaran poros.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Diameter dalam cincin kam D_c (mm), diameter luar rotor D_r (mm), eksentrisitas e (mm), lebar rotor L (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi arah putaran terhadap posisi eksentrisitas: pada setengah putaran tempat jarak rotor–cincin membesar terjadi hisap; saat jarak menyusut terjadi tekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memetakan posisi 10 bilah vane pada eksentrisitas e = 4 mm dan menghitung celah radial maksimum dan minimum. Latihan: tentukan perubahan posisi zona hisap–tekan apabila pusat cincin kam digeser ke sisi berlawanan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kekerasan baja perkakas atau pelapisan permukaan bilah vane. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar fisik untuk memahami mekanisme kompensator variabel pada subbab 6.D dan pembandingan tipe seimbang di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasang bilah vane terbalik arah (tepi bevel salah orientasi) saat overhaul sehingga mengikis cincin kam dan gagal menyegel.</p>
  </details>
  <details>
  <summary><h3>B. Volume geometrik pompa vane dan peran eksentrisitas (e)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan pendekatan volume perpindahan berdasarkan diameter kam, diameter rotor, dan eksentrisitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas pompa vane serta mendemonstrasikan bagaimana e = 0 menghentikan aliran.</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan linear V_g terhadap eksentrisitas e.</li><li>Kapasitas maksimum saat e mencapai batas kontak e_maks = (D_c − D_r)/2.</li><li>Konsekuensi ketebalan bilah vane terhadap volume efektif bersih.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>V_g ≈ (π / 2) · (D_c + D_r) · e · L (dalam m³ atau mm³; konversi ke cm³/put).</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan D_c, D_r, e, dan L dalam sentimeter untuk mendapatkan estimasi V_g dalam cm³/put; uji nilai batas e = 0 → V_g = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa vane dengan D_c = 8,0 cm, D_r = 6,6 cm, e = 0,4 cm, dan L = 2,5 cm menghasilkan V_g ≈ 1,5708 × 14,6 × 0,4 × 2,5 = 22,9 cm³/put. Latihan: hitung Q_t pada 1.500 rpm ketika eksentrisitas dikurangi menjadi 0,25 cm.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan mengabaikan tebal ujung bilah vane yang mengurangi volume bersih sekitar 3–8% tergantung jumlah dan ketebalan bilah. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumus kapasitas umum di Bab 2.A dengan fitur variable displacement pada subbab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai e melebihi batas (D_c − D_r)/2 dalam perhitungan teoretis yang secara fisik mustahil.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakseimbangan gaya radial pada poros dan bantalan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis distribusi tekanan tidak simetris yang mendorong poros ke arah sisi hisap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi gaya radial dan menjelaskan mengapa pompa vane tak seimbang dibatasi tekanannya.</p>
  <h4>Poin bahasan</h4><ul><li>Sisi tekan (setengah keliling) berada pada tekanan tinggi p sedangkan sisi hisap pada tekanan ≈ 0.</li><li>Resultan gaya radial besar menyebabkan defleksi poros dan beban lelah tinggi pada bantalan.</li><li>Alasan mengapa tipe tak seimbang umumnya beroperasi di kisaran ≤ 100–140 bar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya radial F_r ≈ Δp · D_c · L (proyeksi bidang tekan efektif), batas defleksi poros, umur bantalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung proyeksi gaya F_r dari luas D_c · L dikali tekanan kerja Δp; bandingkan dengan rating beban dinamis bantalan poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa vane tak seimbang D_c = 80 mm, L = 25 mm pada 100 bar mengalami gaya radial sekitar 20 kN pada sisi hisap. Latihan: bandingkan gaya tersebut jika tekanan dipaksakan ke 200 bar (40 kN).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung momen lentur detail poros bertingkat (milik elemen mesin). Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama diciptakannya pompa vane seimbang pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pompa vane tak seimbang untuk aplikasi tekan tinggi terus-menerus sehingga bantalan depan cepat pecah.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme variabel kapasitas dan pegas kompensator tekanan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana cincin kam yang dapat bergeser digerakkan oleh pegas dan tekanan sistem untuk mengatur debit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan kurva Q–p pompa vane kompensasi tekanan (pressure-compensated vane pump).</p>
  <h4>Poin bahasan</h4><ul><li>Posisi penuh (Q_maks) dipertahankan oleh gaya pegas ketika tekanan sistem di bawah nilai setelan cut-in.</li><li>Saat tekanan mendekati batas setelan, gaya hidrolik menggeser cincin kam ke e ≈ 0.</li><li>Pada kondisi dead-head, aliran keluar ≈ 0 dan hanya menyisakan aliran bocor pendinginan internal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tekanan potong (cut-off/dead-head pressure) p_set, kekakuan pegas k (N/mm), eksentrisitas variabel e(p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Trace kurva Q–p: zona datar pada debit penuh (p lebih kecil dari p_set − Δp_margin) → lutut kompensasi → jatuh vertikal ke Q ≈ 0 pada p = p_set.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa vane variabel disetel p_set = 100 bar; saat silinder bergerak cepat melawan beban 40 bar, pompa memberi 30 L/menit penuh; saat silinder membentur ujung langkah, tekanan naik ke 100 bar dan cincin kam menggeser ke e ≈ 0 sehingga konsumsi daya turun drastis. Latihan: gambar kurva daya terhadap tekanan.</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan mekanisme kompensator langsung pegas; kompensator load-sensing dan pembatas torsi piston dibahas di Bab 12–13. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Memperkenalkan konsep variable displacement pertama sebelum perbandingan luas di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyetel baut pengatur tekanan kompensator melampaui tekanan maksimum rumah pompa tanpa memeriksa katup pengaman eksternal.</p>
  </details>
  <details>
  <summary><h3>E. Gaya dorong bilah, kecepatan minimum, dan kehandalan penyegelan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran gaya sentrifugal, pegas bawah-bilah, dan umpan tekanan di belakang vane.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kehilangan kontak ujung vane saat putaran rendah atau saat fluida dingin.</p>
  <h4>Poin bahasan</h4><ul><li>Kecepatan minimum (umumnya ≥ 600 rpm bila tanpa pegas bantu) agar gaya sentrifugal menjaga vane menempel dinding kam.</li><li>Umpan balik tekanan ke alur dasar rotor meningkatkan kekuatan segel proporsional terhadap Δp.</li><li>Risiko keausan akibat tekanan kontak berlebih (intra-vane / double-lip vane design).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya sentrifugal F_c = m_v · ω² · r_c; luas permukaan ujung bilah; batas kecepatan minimum n_min.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa spesifikasi pabrikan untuk kecepatan start-up dingin dan apakah pompa dilengkapi pegas bawah-bilah atau desain intra-vane.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah pompa vane tanpa pegas bawah-bilah dijalankan pada 300 rpm saat pengujian lambat, bilah tidak membuka penuh sehingga pompa gagal melakukan priming. Latihan: jelaskan efek keausan jika tekanan di bawah bilah sama dengan tekanan penuh 100% sepanjang putaran.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus friksi Hertzian pada ujung vane. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek fisik yang juga berlaku pada pompa vane seimbang di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan pompa vane secara bertahap pada putaran ultra-rendah (100–200 rpm) seperti motor torsi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pompa Vane Seimbang: Cincin Kam Elips dan Keseimbangan Radial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan solusi elegan cincin kam elips ganda yang menyeimbangkan beban radial poros, konsep kartrid pengganti cepat (cartridge kit), dan karakteristik stabilitas pompa vane seimbang di industri.</p>
  <details>
  <summary><h3>A. Geometri cincin kam elips dan dua pasang port berlawanan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bentuk lintasan kam dua-lobus yang menciptakan dua zona hisap dan dua zona tekan berhadapan 180°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan pembatalan vektor gaya radial sehingga beban bersih pada poros mendekati nol.</p>
  <h4>Poin bahasan</h4><ul><li>Dua ruang hisap terletak saling berseberangan 180°; dua ruang tekan terletak saling berseberangan 180°.</li><li>Dua siklus pemompaan terjadi pada setiap satu putaran penuh poros.</li><li>Resultan gaya hidrolik radial saling meniadakan (F_r,netto ≈ 0).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sumbu mayor elips D_maj, sumbu minor D_min, lebar rotor L, kapasitas dua siklus per putaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan diagram gaya empat kuadran (0°, 90°, 180°, 270°) untuk membuktikan secara vektor bahwa F_p1 + F_p2 = 0 dan F_s1 + F_s2 = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membandingkan beban bantalan poros antara pompa vane tak seimbang (F_r ≈ 20 kN) dan vane seimbang (F_r ≈ 0) pada tekanan 140 bar. Latihan: identifikasi alasan mengapa kapasitas vane seimbang bernilai fixed displacement.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kurva percepatan jerk kam elips secara parametrik lanjut. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menjawab masalah gaya radial dari Bab 6.C dan menjelaskan perbedaan utama fixed vane seimbang vs variable vane tak seimbang.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan pompa vane seimbang memiliki baut pengatur kapasitas variabel seperti tipe tak seimbang (secara geometri cincin elips tidak bisa digeser).</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi kartrid terpadu (cartridge kit) dan perawatan cepat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan konsep modul kartrid yang membungkus rotor, bilah vane, cincin kam, dan pelat port.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan pemeliharaan in-line tanpa melepas rumah pompa dari dudukan penggerak.</p>
  <h4>Poin bahasan</h4><ul><li>Seluruh elemen aus terkandung dalam satu paket kartrid yang terikat baut tipis.</li><li>Penggantian kapasitas dapat dilakukan dengan menukar ukuran kartrid dalam seri frame rumah yang sama.</li><li>Penghematan waktu henti (downtime) pada pabrik industri.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kode seri kartrid (misal seri 25V/35V atau T6C), orientasi port masuk/keluar, putaran kiri (CCW) vs kanan (CW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penggantian kartrid: (1) pastikan sistem bebas tekanan, (2) tandai orientasi penutup dan rumah, (3) pasang kartrid sesuai arah putar poros, (4) kencangkan baut merata sesuai torsi spesifikasi dan lakukan priming.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah mesin pres karet mengalami penurunan debit akibat keausan cincin kam; teknisi mengganti kartrid dalam waktu di bawah 45 menit tanpa memutus pipa hisap–tekan. Latihan: sebutkan kesalahan orientasi yang terjadi jika kartrid CW dipasang pada motor CCW.</p>
  <h4>Batas Cakupan</h4><p>Panduan torsi baut spesifik harus selalu merujuk buku manual pabrikan yang bersangkutan. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain mekanis Bab 7.A dengan prosedur pemeliharaan praktis di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Membongkar paksa cincin kam tanpa memeriksa pin pengarah (alignment pin) sehingga kartrid patah saat dikencangkan.</p>
  </details>
  <details>
  <summary><h3>C. Desain intra-vane dan keseimbangan gaya ujung bilah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme bilah ganda / sisipan (insert vane) untuk mengendalikan gaya tekan bilah terhadap dinding cincin kam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan bagaimana keausan cincin kam diminimalkan pada tekanan 175–210 bar.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan gaya kontak pada bilah vane tunggal versus bilah intra-vane (ada rongga tekanan terpisah antara bilah dan insert).</li><li>Pengurangan gesekan berlebih di zona hisap tempat tekanan tidak diperlukan.</li><li>Peningkatan efisiensi mekanik η_m dan umur operasi cincin kam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Luas sisi bawah bilah, luas sisipan intra-vane, tekanan kerja kontinu hingga 175–210 bar (tergantung seri).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa jalur umpan tekanan lubang pada rotor: pada zona hisap hanya rongga sisipan yang mendapat tekanan penahan sehingga gesekan ujung bilah turun tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengurangan gaya tekan ujung bilah di zona hisap sebesar 60% menurunkan temperatur lokal permukaan cincin kam secara nyata dan menekan risiko scuffing. Latihan: jelaskan efek bila lubang kecil umpan tekanan pada rotor tersumbat kerak oli.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada konsep fungsional rekayasa; tidak membahas metalurgi pelapisan DLC atau nitriding. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip gaya ujung bilah dari Bab 6.E ke kelas tekanan industri lebih tinggi.</p>
  <h4>Kesalahan umum</h4><p>Mencampur bilah standar dengan rotor bertipe intra-vane ketika merakit ulang dari komponen cadangan berbeda seri.</p>
  </details>
  <details>
  <summary><h3>D. Performa efisiensi, kebisingan rendah, dan stabilitas aliran</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan karakteristik akustik dan riak aliran pompa vane seimbang terhadap gear eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kesesuaian pompa vane seimbang untuk sistem industri dalam ruangan yang menuntut stabilitas debit.</p>
  <h4>Poin bahasan</h4><ul><li>Efisiensi volumetrik stabil karena pelat samping ikut terkompensasi tekanan.</li><li>Riak aliran halus akibat dua siklus simetris per putaran dan banyaknya jumlah bilah (umumnya 10–12 vane).</li><li>Tingkat kebisingan tipikal rendah dan nada suara kurang tajam dibandingkan pompa gear.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi keseluruhan η_o tipikal 0,80–0,88; tingkat suara tipikal 62–72 dB(A) pada kondisi nominal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kurva katalog debit vs tekanan serta tingkat kebisingan dB(A) pada 1.500 rpm (50 Hz) vs 1.800 rpm (60 Hz).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: unit tenaga hidrolik (HPU) untuk mesin bubut CNC dalam ruangan memilih pompa vane seimbang karena getaran kecil dan η_v tetap stabil sepanjang rentang 70–170 bar. Latihan: sebutkan dua keuntungan memadukan dua kartrid menjadi pompa ganda (double pump).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran akustik komparatif dan isolasi getaran dibahas lebih lengkap di Bab 14. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menjadi referensi langsung saat melakukan seleksi silang dengan pompa gear internal dan piston di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap efisiensi vane seimbang tidak sensitif terhadap kebersihan fluida; padahal goresan partikel keras cepat merusak dinding elips.</p>
  </details>
  <details>
  <summary><h3>E. Pompa vane ganda (double/tandem) dan konsep Hi-Lo sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penggabungan dua kartrid vane pada satu poros untuk menghemat ruang dan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun konfigurasi aliran besar bertekanan rendah yang beralih otomatis ke aliran kecil bertekanan tinggi.</p>
  <h4>Poin bahasan</h4><ul><li>Dua kartrid dalam satu rumah dengan satu saluran masuk bersama (common inlet) dan dua port keluar independen.</li><li>Aplikasi dua sirkuit terpisah atau penggabungan aliran saat gerak cepat (approach) dan pelepasan (unloading) saat tekanan tinggi.</li><li>Perhitungan torsi total poros sebagai jumlah torsi kedua seksi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>V_g,total = V_g1 + V_g2; T_total = T_1 + T_2; batas torsi maksimum poros penggerak (drive shaft torque limit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya puncak: pastikan T_1 (pada p_1) + T_2 (pada p_2) tidak melampaui batas torsi izin poros penggerak (atau poros sambung ke seksi belakang).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa ganda menggunakan kartrid depan 40 cm³/put pada 150 bar (95,5 N·m) dan belakang 20 cm³/put pada 100 bar (31,8 N·m); total torsi teoretis 127,3 N·m. Latihan: periksa penghematan daya bila kartrid 40 cm³/put di-unload saat tekanan melebihi 40 bar.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian katup unloading detail menjadi cakupan buku katup dan perancangan sirkuit. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju strategi hemat energi variable displacement pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melebihi batas torsi maksimum sambungan poros (coupling spline) saat kedua kartrid dimuati tekanan puncak secara bersamaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pompa Piston Aksial Swash Plate</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi inti, kinematika langkah, keseimbangan hidrostatik sepatu piston, pelat katup (valve plate), serta jalur buang rumah (case drain) pada pompa piston aksial tipe swash plate.</p>
  <details>
  <summary><h3>A. Konstruksi blok silinder, piston, sepatu (slipper), dan swash plate</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi komponen utama dan aliran tenaga mekanik ke fluida pada pompa piston aksial swash plate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri lintasan satu piston dari titik mati bawah (TMB) hingga titik mati atas (TMA) selama satu putaran poros.</p>
  <h4>Poin bahasan</h4><ul><li>Blok silinder (barrel) berputar seporos dengan poros penggerak.</li><li>Piston sejajar sumbu poros bergerak bolak-balik mengikuti kemiringan pelat miring (swash plate).</li><li>Pelat penahan (retainer plate) menarik piston keluar saat fase hisap (atau dibantu pegas/boost).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut swash plate α (°), diameter piston d_p (mm), diameter lingkaran pitch D_b (mm), jumlah piston z (umumnya ganjil: 7, 9, atau 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan satu putaran blok silinder: pada 0°–180° piston tertarik keluar (ruang membesar, melewati lubang hisap ginjal); pada 180°–360° piston terdorong masuk (ruang menyusut, melewati lubang tekan ginjal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggambarkan diagram potong pompa 9 piston dengan sudut α = 16° dan menandai posisi tekanan tinggi versus rendah. Latihan: jelaskan keuntungan memakai jumlah piston ganjil terhadap riak aliran.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis tegangan lelah blok silinder atau simulasi FEM sepatu piston. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); Manring &amp; Fales (2019).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan taksonomi Bab 1.D dan menjadi pembanding langsung pompa bent axis di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyangka pelat swash ikut berputar bersama poros, padahal swash plate hanya miring tanpa berputar.</p>
  </details>
  <details>
  <summary><h3>B. Kinematika langkah dan volume geometrik V_g terhadap sudut α</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan trigonometrik antara sudut kemiringan swash plate dan kapasitas per putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung langkah piston s, kapasitas geometrik V_g, dan debit teoretis pada berbagai sudut α.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah piston s = D_b · tan(α).</li><li>Ketergantungan langsung V_g pada tan(α) memungkinkan pengaturan kapasitas kontinu hingga nol maupun over-center (aliran balik).</li><li>Pengaruh batas sudut maksimum (umumnya 15°–20°) terhadap efisiensi dan beban lateral piston.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>s = D_b · tan(α); A_p = π · d_p² / 4; V_g = z · A_p · D_b · tan(α) (cm³/put bila dimensi dalam cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung V_g pada sudut penuh α_maks dan rasio kapasitas pada sudut parsial: V_g(α) / V_g(α_maks) = tan(α) / tan(α_maks).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa 9 piston dengan d_p = 1,8 cm (A_p = 2,545 cm²), D_b = 7,5 cm, dan α = 16° (tan 16° ≈ 0,2867) menghasilkan s = 2,15 cm dan V_g = 9 × 2,545 × 2,15 ≈ 49,2 cm³/put. Latihan: hitung debit pada 1.500 rpm ketika sudut diturunkan menjadi 8°.</p>
  <h4>Batas Cakupan</h4><p>Persamaan mengabaikan kompresibilitas oli dan ruang mati (dead volume) di atas piston. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); Manring &amp; Fales (2019).</p>
  <h4>Keterkaitan</h4><p>Merujuk langsung definisi V_g di Bab 2.A dan menjadi landasan kontrol kompensator Bab 12–13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hubungan kapasitas linear sempurna terhadap sudut α; sebenarnya mengikuti fungsi tan(α), meski dekat linear untuk α ≤ 18°.</p>
  </details>
  <details>
  <summary><h3>C. Keseimbangan hidrostatik sepatu piston (slipper) dan gaya lateral</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kantong tekanan pada telapak sepatu piston membentuk film oli penyangga terhadap swash plate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan alasan pompa swash plate sangat sensitif terhadap kontaminasi partikel dan kavitasi.</p>
  <h4>Poin bahasan</h4><ul><li>Lubang kapiler kecil di tengah piston mengalirkan tekanan kerja ke kantong (pocket) sepatu.</li><li>Rasio keseimbangan gaya (balance ratio) umumnya 0,90–0,98 agar sepatu tetap sedikit menekan swash plate tanpa mengikis.</li><li>Munculnya gaya lateral pada dinding silinder akibat komponen reaksi miring swash plate.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya aksial piston F_a = p · A_p; gaya normal swash plate F_n = F_a / cos(α); gaya lateral F_lat = F_a · tan(α).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perbandingan gaya lateral pada α = 15° (tan 15° ≈ 0,268) versus α = 20° (tan 20° ≈ 0,364) untuk menunjukkan batas sudut praktis desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tekanan 350 bar dan A_p = 2,545 cm², gaya aksial satu piston mencapai ≈ 8,91 kN; pada α = 16°, gaya lateral pada dinding bore mencapai ≈ 2,55 kN. Latihan: jelaskan kerusakan yang terjadi bila lubang kapiler piston tersumbat partikel keras.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan Reynolds ketebalan film hidrodinamik mikro (rujuk Ivantysyn &amp; Ivantysynova, 2001).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas sudut desain dengan persyaratan filtrasi ketat pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan pompa tanpa pengisian udara/priming (dry start) sehingga sepatu piston meleleh menempel ke swash plate dalam hitungan detik.</p>
  </details>
  <details>
  <summary><h3>D. Pelat katup (valve plate / port plate) dan timing pra-kompresi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan fungsi pelat port berbentuk ginjal dalam memisahkan zona hisap dan zona tekan serta meredam lonjakan tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi alur pelemahan (silencing groove / relief slot) saat piston berpindah zona.</p>
  <h4>Poin bahasan</h4><ul><li>Dua port berbentuk ginjal (kidney slots) pada sisi stasioner pelat katup.</li><li>Jembatan penyegel (transition land) di sekitar TMB dan TMA.</li><li>Timing pra-kompresi dan dekompresi untuk menyamakan tekanan ruang silinder sebelum port terbuka penuh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lebar land pelat katup, sudut timing pra-kompresi, rasio volume ruang mati terhadap langkah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa arah putaran pada pelat katup: alur peredam (relief notch) berada di sisi masuk zona tekan sehingga pelat katup untuk putaran CW dan CCW tidak boleh tertukar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: piston bertekanan rendah yang tiba-tiba terhubung ke zona 300 bar tanpa alur silencing menghasilkan bunyi ketukan logam tajam dan getaran kuat. Latihan: sebutkan dampak keausan goresan melingkar pada permukaan perunggu pelat katup.</p>
  <h4>Batas Cakupan</h4><p>Analisis dinamika kompresi transien tingkat lanjut tidak dibahas dalam buku ini. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); Manring &amp; Fales (2019).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan pengendalian kebisingan akustik pompa piston pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang pelat katup bekas pompa CCW ke rumah pompa CW tanpa memeriksa lokasi silencing groove.</p>
  </details>
  <details>
  <summary><h3>E. Jalur buang rumah (case drain) dan manajemen tekanan casing</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sumber kebocoran internal yang disengaja menuju ruang rumah pompa untuk pelumasan dan pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang instalasi saluran case drain yang aman agar segel poros (shaft seal) tidak terlempar atau jebol.</p>
  <h4>Poin bahasan</h4><ul><li>Kebocoran terukur dari sepatu piston, celah piston–silinder, dan pelat katup terkumpul di casing.</li><li>Saluran case drain mengalirkan fluida panas ini langsung kembali ke tangki di bawah level oli (atau melalui pendingin bertekanan sangat rendah).</li><li>Batas tekanan casing maksimum (umumnya ≤ 1–2 bar relatif di atas atmosfer pada segel poros standar).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Debit drain Q_drain (umumnya 1–5% dari Q_t saat baru), batas tekanan casing p_case,maks (bar), temperatur T_drain (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan instalasi: (1) gunakan port case drain paling atas agar casing tetap terisi oli, (2) jalankan pipa langsung ke tangki tanpa katup penutup atau filter buntu, (3) pantau Q_drain berkala sebagai indikator keausan internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa 75 L/menit baru memiliki Q_drain ≈ 1,8 L/menit; bila enam bulan kemudian Q_drain melonjak ke 8,5 L/menit pada tekanan dan temperatur yang sama, pompa mengalami keausan serius. Latihan: jelaskan bahaya memasang sambungan 'T' antara case drain dan jalur return utama bertekanan 5 bar.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi tangki dan pendingin drain terperinci menjadi cakupan Buku 04. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); Manring &amp; Fales (2019).</p>
  <h4>Keterkaitan</h4><p>Menjadi indikator pemeliharaan prediktif utama yang diulas ulang di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyumbat port case drain atau menghubungkannya ke jalur balik bertekanan sehingga tekanan casing memecahkan segel poros depan.</p>
  </details>
  <details>
  <summary><h3>F. Kemampuan over-center untuk rangkaian tertutup (hydrostatic drive)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kemampuan swash plate melewati sudut 0° ke arah negatif untuk membalik aliran tanpa katup arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konfigurasi sirkuit terbuka (open-loop) dari sirkuit tertutup (closed-loop) pada pompa swash plate.</p>
  <h4>Poin bahasan</h4><ul><li>Ayunan sudut α dari −α_maks ke 0° hingga +α_maks membalik arah aliran mulus.</li><li>Sirkuit tertutup memerlukan pompa pengisi (charge pump) untuk mengganti kebocoran dan menjaga tekanan hisap.</li><li>Aplikasi tipikal: penggerak hidrostatik excavator, derek, dan kendaraan berat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut ayun bilateral ±α_maks; tekanan pengisian (charge pressure) umumnya 15–30 bar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan pelumasan dan port hisap: pompa open-loop memiliki port hisap besar untuk tekanan rendah, sedangkan closed-loop memiliki dua port simetris bertekanan tinggi serta sirkuit charge.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembalikan arah motor hidrostatik pada drum mixer beton cukup dilakukan dengan menggeser tuas servo swash plate melewati titik netral 0°. Latihan: sebutkan mengapa pompa open-loop tidak boleh dioperasikan secara over-center.</p>
  <h4>Batas Cakupan</h4><p>Detail kendali penggerak kendaraan mobile dan motor hidrostatik diserahkan ke buku lain (Buku 06 dan aplikasi mobile). Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); Manring &amp; Fales (2019).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman fleksibilitas sistem pompa variabel sebelum Bab 11–13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pompa swash plate open-loop dalam sistem closed-loop tanpa pompa charge dan katup flushing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pompa Piston Aksial Bent Axis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas geometri miring poros (bent axis) pada pompa piston aksial, karakteristik gaya lateral rendah, efisiensi awal (starting/high-pressure efficiency), serta perbandingannya terhadap tipe swash plate.</p>
  <details>
  <summary><h3>A. Konstruksi flensa penggerak, batang piston, dan sudut kemiringan blok</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan susunan blok silinder yang dimiringkan terhadap sumbu poros penggerak hingga 25°–40°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan antara flensa penggerak, sambungan bola (ball-joint), dan blok silinder.</p>
  <h4>Poin bahasan</h4><ul><li>Poros penggerak berakhir pada flensa besar; blok silinder membentuk sudut θ terhadap poros.</li><li>Piston dihubungkan ke flensa melalui batang penghubung dengan ujung bola (spherical joint).</li><li>Gaya penggerak ditransmisikan hampir lurus searah sumbu piston.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut kemiringan bent axis θ (umumnya 25° hingga 40°), diameter lingkaran pitch flensa D_f (mm), jumlah piston z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri rotasi blok silinder: perbedaan jarak titik bola pada flensa terhadap bidang blok menghasilkan langkah bolak-balik murni sepanjang silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: skema potong pompa bent axis tetap 25° (misal seri A2FO) dan variabel 40° (seri A7VO) menunjukkan panjang ruang aksial dan sambungan bola. Latihan: sebutkan komponen mana yang menggerakkan rotasi blok silinder pada desain tanpa sambungan kardans.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis tegangan kontak bola–soket tingkat lanjut. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); Esposito (2009).</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan perbandingan langsung pompa swash plate dari Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira sudut kemiringan bent axis dibatasi 18° seperti swash plate; nyatanya bent axis dapat mencapai 40° pada unit variabel tertentu.</p>
  </details>
  <details>
  <summary><h3>B. Kinematika langkah (sin θ) dan kapasitas besar per ukuran rumah</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus langkah piston dan volume geometrik pompa bent axis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rasio kapasitas terhadap volume fisik antara bent axis dan swash plate.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah piston s = D_f · sin(θ).</li><li>Pada θ = 25°–40°, langkah piston jauh lebih panjang dibanding swash plate α = 16°.</li><li>Menghasilkan kerapatan daya (power density) tinggi pada ukuran diameter rumah yang sama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>s = D_f · sin(θ); V_g = z · A_p · D_f · sin(θ) (cm³/put).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai sin(35°) ≈ 0,574 terhadap tan(16°) ≈ 0,287: untuk diameter lingkaran pitch serupa, bent axis memiliki langkah mendekati dua kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa bent axis 7 piston dengan d_p = 1,6 cm (A_p = 2,01 cm²), D_f = 6,5 cm, dan θ = 25° (sin 25° ≈ 0,4226) memberi s = 2,75 cm dan V_g ≈ 38,7 cm³/put. Latihan: hitung ulang kapasitas bila sudut variabel dimiringkan ke 40° (≈ 58,8 cm³/put).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kinematika mengabaikan deviasi angular kecil akibat geometri batang penghubung. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); Esposito (2009).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan rumus dasar Bab 2.A dan memperkaya tabel perbandingan keluarga piston Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fungsi tan(θ) milik swash plate saat menghitung volume geometrik pompa bent axis.</p>
  </details>
  <details>
  <summary><h3>C. Gaya lateral rendah, efisiensi tinggi, dan ketahanan tekanan ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis keunggulan mekanis transmisi gaya aksial yang lebih sejajar pada pompa bent axis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tingginya efisiensi volumetrik–mekanik dan kemampuan self-priming dibanding swash plate.</p>
  <h4>Poin bahasan</h4><ul><li>Tidak ada sepatu piston geser (slipper) bertekanan di atas bidang miring besar.</li><li>Gaya lateral pada dinding silinder sangat kecil sehingga keausan bore minimal.</li><li>Mampu mencapai peringkat tekanan kontinu tinggi (hingga 350–400+ bar) dengan η_o melampaui 90%.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi mekanik tipikal η_m = 0,92–0,96; η_v = 0,93–0,97; tekanan puncak hingga 400–450 bar pada seri tugas berat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva rugi gesekan start-up dan tekanan rendah antara desain bent axis tanpa slipper versus swash plate dengan slipper.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin bor terowongan dan derek pelabuhan, pompa bent axis dipilih karena efisiensinya tetap tinggi sepanjang rentang putaran luas dan torsi awal lebih ringan. Latihan: sebutkan mengapa kemampuan melalui-poros (through-drive) jarang tersedia pada bent axis.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan gesekan bantalan tirus poros penggerak secara detail. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); Esposito (2009).</p>
  <h4>Keterkaitan</h4><p>Menjadi argumen kunci dalam matriks keputusan Bab 19.C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pompa bent axis selalu bisa dipasang tandem through-drive secara lurus seperti pompa swash plate.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan amplop instalasi dan konfigurasi through-drive</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kendala ruang sudut dan kesulitan menggabungkan dua pompa bent axis secara tandem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kapan keterbatasan bentuk rumah membuat swash plate lebih praktis.</p>
  <h4>Poin bahasan</h4><ul><li>Sumbu keluaran miring membutuhkan ruang siku (envelope) yang lebih lebar di dalam rangka mesin.</li><li>Tidak memiliki jalur lurus untuk pemasangan pompa kedua di belakang poros (kecuali gearbox splitter khusus).</li><li>Biaya manufaktur dan perakitan komponen bola umumnya lebih tinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dimensi amplop aksial–radial, sudut pasang θ, konfigurasi mount ISO 3019/SAE.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tata letak ruang mesin (CAD envelope) sebelum memilih bent axis: pastikan pipa hisap tidak menekuk tajam dan tersedia ruang pelepasan unit saat servis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada unit tenaga industri bertingkat yang membutuhkan tiga pompa sejajar dalam satu poros motor listrik, swash plate through-drive menang jauh dalam kepraktisan ruang. Latihan: identifikasi solusi mekanis jika tetap harus menggerakkan dua pompa bent axis dari satu mesin diesel.</p>
  <h4>Batas Cakupan</h4><p>Detail spesifikasi flensa SAE/ISO hanya disinggung pada tingkat prinsip instalasi. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); Esposito (2009).</p>
  <h4>Keterkaitan</h4><p>Melengkapi trade-off geometris sebelum membahas pompa piston radial di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih bent axis tanpa memeriksa sudut lentur minimum selang hisap saat rumah pompa dimiringkan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan langsung swash plate vs bent axis</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbandingan sistematis antara dua arsitektur pompa piston aksial terpenting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tipe piston aksial yang tepat berdasarkan tekanan, efisiensi, kemudahan tandem, dan biaya.</p>
  <h4>Poin bahasan</h4><ul><li>Efisiensi dan torsi start-up: bent axis sedikit unggul.</li><li>Through-drive, kontrol respons cepat, dan kompak lurus: swash plate unggul.</li><li>Rentang aplikasi industri stasioner versus aplikasi tugas ekstrem bertekanan 400 bar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks 6 kriteria: θ/α maksimum, η_o puncak, kemampuan through-drive, respons kontrol variabel, sensitivitas hisap, biaya relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan skor berbobot sederhana berdasarkan prioritas proyek (ruang mesin vs efisiensi kontinu vs kebutuhan multi-pompa).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk HPU pres CNC bertekanan 250 bar yang membutuhkan kompensator load-sensing cepat, swash plate adalah standar industri; untuk winch kelautan 380 bar dengan efisiensi puncak, bent axis lebih disukai. Latihan: evaluasi 2 kasus proyek nyata.</p>
  <h4>Batas Cakupan</h4><p>Merujuk Ivantysyn &amp; Ivantysynova (2001) dan Esposito (2009); perbandingan lengkap terhadap gear dan vane ada di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menutup sub-keluarga piston aksial sebelum masuk ke piston radial di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih pompa piston aksial hanya berdasarkan harga satuan tanpa memperhitungkan biaya ruang rangka atau efisiensi energi tahunan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pompa Piston Radial dan Konfigurasi Tekanan Sangat Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pompa piston radial (tipe blok silinder putar dan tipe eksentrik poros stasioner) yang diandalkan untuk tekanan sangat tinggi (400–700 bar) serta kestabilan pulsa luar biasa.</p>
  <details>
  <summary><h3>A. Konstruksi radial: tipe poros eksentrik vs tipe blok berputar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua arsitektur utama pompa piston radial berdasarkan elemen mana yang berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan jalur hisap dan tekan melalui katup cek (check valve) otomatis atau pintle valve.</p>
  <h4>Poin bahasan</h4><ul><li>Tipe poros eksentrik (stationary cylinder block): poros eksentrik mendorong piston radial keluar–masuk menggunakan katup cek hisap–tekan mandiri.</li><li>Tipe blok silinder berputar (rotating block): piston menekan cincin reaksi stasioner dengan poros distribusi tengah (pintle valve).</li><li>Susunan bintang radial (misal 3, 5, 7, atau 9 piston) memberikan keseimbangan gaya baik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Eksentrisitas poros e (mm), diameter piston d_p (mm), jumlah piston z, peringkat tekanan ultra-tinggi (hingga 500–700 bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah unit menggunakan katup cek pegas per silinder (tipikal untuk tekanan sangat tinggi 700 bar) atau pintle valve tengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memetakan aliran oli pada pompa radial 5-piston eksentrik bertekanan 630 bar untuk unit kunci torsi hidrolik. Latihan: jelaskan keuntungan memakai check valve mandiri dalam mencegah kebocoran balik tekanan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pompa intensifier ultra-tinggi waterjet di atas 2.000 bar. Sumber acuan: Parr (2011); Ivantysyn &amp; Ivantysynova (2001).</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum seluruh keluarga pompa hidrolik dari Bab 4 hingga Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pompa piston radial bertekanan 700 bar dengan pompa radial motor torsi tinggi kecepatan rendah (dibahas di Buku 06).</p>
  </details>
  <details>
  <summary><h3>B. Langkah radial, volume geometrik, dan pulsasi sangat rendah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitas pompa piston radial dari eksentrisitas dan jumlah silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa konstruksi radial memiliki riak tekanan sangat kecil.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah piston radial s = 2 · e.</li><li>Pengaturan fasa sudut 360°/z secara simetris memperhalus tumpang tindih debit.</li><li>Volume ruang mati dapat dibuat sangat kecil sehingga efisiensi volumetrik tetap tinggi pada tekanan 500+ bar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>V_g = z · (π · d_p² / 4) · (2 · e) = (π / 2) · z · d_p² · e.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan dimensi dalam cm untuk menghasilkan cm³/put; cek apakah rasio s/d_p berada dalam batas wajar keausan dan kompresibilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa radial 7 piston dengan d_p = 1,2 cm (A_p = 1,131 cm²) dan e = 0,5 cm (s = 1,0 cm) menghasilkan V_g = 7 × 1,131 × 1,0 = 7,92 cm³/put. Latihan: hitung debit pada 1.450 rpm dan daya hidrolik pada 500 bar (≈ 9,6 kW).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan penurunan volume efektif akibat kompresibilitas oli pada 500–700 bar (bisa mencapai 3–5%). Sumber acuan: Parr (2011); Ivantysyn &amp; Ivantysynova (2001).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data perbandingan riak aliran dengan gear/vane pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor kompresibilitas oli (bulk modulus) ketika memperkirakan debit aktual di tekanan 600 bar ke atas.</p>
  </details>
  <details>
  <summary><h3>C. Ketahanan tekanan ekstrem dan kinerja beban kejut</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan alasan mekanis pompa piston radial mampu bertahan di rentang tekanan 400–700 bar kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi desain dudukan katup, segel keras, dan bantalan utama.</p>
  <h4>Poin bahasan</h4><ul><li>Beban tekanan ditopang secara radial simetris ke dinding rumah tebal tanpa beban aksial besar pada bantalan.</li><li>Katup cek bola/poppet baja keras meminimalkan kebocoran internal bahkan pada viskositas rendah.</li><li>Masa pakai tinggi pada siklus start–stop berbeban berat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tekanan kontinu tipikal 400–700 bar; efisiensi volumetrik η_v ≈ 0,90–0,95 pada tekanan tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi peringkat komponen hilir (selang, fitting, katup) terhadap ISO 4413:2010 apabila pompa radial dipasang pada tekanan di atas 350 bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pres penempaan, pengujian hidrostatik pipa, dan alat penarik baut jembatan memakai pompa piston radial ringkas karena tekanan 600–700 bar memangkas ukuran silinder drastis. Latihan: hitung pengurangan luas silinder bila tekanan kerja dinaikkan dari 200 bar ke 600 bar untuk gaya sama.</p>
  <h4>Batas Cakupan</h4><p>Detail kode bejana tekan atau selang spiral 6-lapis bukan cakupan buku ini. Sumber acuan: Parr (2011); Ivantysyn &amp; Ivantysynova (2001).</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan aspek keselamatan injeksi fluida bertekanan tinggi di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fitting atau selang hidrolik standar 210 bar pada keluaran pompa piston radial 500 bar.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan kebisingan dan umur lelah pada aplikasi stasioner</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis profil akustik pompa piston radial untuk bangku uji dan mesin pres dalam ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai trade-off antara harga awal, ukuran radial yang lebar, dan biaya siklus hidup.</p>
  <h4>Poin bahasan</h4><ul><li>Gaya inersia kecil pada kecepatan nominal (1.000–1.500 rpm).</li><li>Minimnya celah datar lebar membuat keausan lambat dan kebisingan relatif halus.</li><li>Umumnya dipadukan dalam konfigurasi unit kombinasi radial–gear (aliran besar tekanan rendah + aliran kecil tekanan tinggi).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tingkat suara tipikal 60–72 dB(A); ukuran diameter rumah relatif besar untuk kapasitas serupa dibanding piston aksial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kurva biaya siklus hidup (LCC) untuk sistem pres yang berjalan 16 jam/hari pada tekanan 350–500 bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kombinasi pompa gear 30 L/menit + pompa radial 5 L/menit memberikan penutupan cepat cetakan lalu penahanan 500 bar hemat energi dan senyap. Latihan: identifikasi alasan mengapa piston radial jarang dipakai pada kendaraan bergerak berkapasitas &gt; 100 cm³/put.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain akustik ruang peredam (hood/enclosure). Sumber acuan: Parr (2011); Ivantysyn &amp; Ivantysynova (2001).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pertimbangan pemilihan keluarga pompa di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memilih pompa piston radial untuk aliran besar bertekanan rendah (misal 200 L/menit pada 50 bar) yang jauh lebih ekonomis ditangani vane/gear.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan kapasitas, kebutuhan kebersihan, dan perawatan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum batasan desain pompa piston radial dan syarat operasi agar mencapai umur penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jadwal inspeksi dan tingkat filtrasi fluida yang diwajibkan.</p>
  <h4>Poin bahasan</h4><ul><li>Kapasitas per putaran umumnya kecil–menengah dibanding piston aksial besar.</li><li>Sensitivitas tinggi terhadap kontaminasi partikel pada dudukan check valve dan celah piston.</li><li>Pemasangan presisi dan prosedur priming sebelum start-up awal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Target kebersihan ISO 4406 tipikal 17/15/12 atau 16/14/11; batas tekanan hisap minimum sesuai lembar data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lengkapi instalasi dengan filter tekanan/return berkualitas tinggi sesuai rekomendasi pabrikan dan verifikasi tidak ada udara terperangkap pada ruang check valve.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu serpihan gram besi terselip di bawah bola check valve satu silinder akan menjatuhkan debit efektif 20% pada pompa 5-piston dan menimbulkan denyut tak teratur. Latihan: rancang langkah diagnostik untuk mengenali kebocoran satu silinder radial.</p>
  <h4>Batas Cakupan</h4><p>Merujuk Parr (2011) dan Esposito (2009); prosedur diagnostik komprehensif ada di Bab 20.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian konstruksi fisik pompa (Bab 4–10) sebelum beralih ke strategi kendali dan kapasitas variabel di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menunda penggantian filter hingga melewati indikator clogging saat mengoperasikan pompa bertekanan 500 bar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Perbandingan Kapasitas Tetap (Fixed) versus Variabel (Variable Displacement)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara kuantitatif konsumsi daya, pembangkitan panas, kompleksitas kontrol, dan kelayakan ekonomi antara sistem pompa kapasitas tetap (dengan katup pelepas/unloading) dan pompa kapasitas variabel.</p>
  <details>
  <summary><h3>A. Karakteristik kurva Q–p dan daya pada pompa kapasitas tetap</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemborosan energi ketika pompa fixed displacement mengalirkan debit berlebih melalui katup pelepas tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya terbuang menjadi panas pada kondisi menahan beban (holding/dead-head).</p>
  <h4>Poin bahasan</h4><ul><li>Pompa fixed selalu memompa Q_t konstan selama poros berputar.</li><li>Saat aktuator diam atau lambat, kelebihan aliran dibuang ke tangki melintasi relief valve pada tekanan penuh.</li><li>Seluruh energi aliran buangan berubah menjadi panas fluida.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daya hilang relief P_waste (kW) = p_set (bar) · Q_waste (L/menit) / 600.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya aktual motor pada kondisi siklus: kalikan p_set dengan Q penuh (bukan Q beban saja) selama fase holding atau gerak lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem press menggunakan pompa fixed 40 L/menit pada PRV 200 bar; saat menahan beban selama 30 detik (Q_beban = 0), daya terbuang mencapai 200 × 40 / 600 = 13,3 kW murni menjadi panas. Latihan: hitung energi terbuang (kWh) per shift 8 jam jika fase holding menyita 40% waktu siklus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain katup pelepas tekanan berpelat atau pilot secara internal. Sumber acuan: Esposito (2009); Manring &amp; Fales (2019).</p>
  <h4>Keterkaitan</h4><p>Menggunakan formula daya dari Bab 1.E dan 2.E sebagai dasar perbandingan subbab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pompa fixed tidak memakan listrik lagi ketika silinder berhenti di ujung langkah.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik penghematan energi pompa kapasitas variabel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana penyesuaian volume geometrik otomatis memangkas aliran berlebih dan rugi panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan daya standby pompa variabel terhadap daya terbuang pompa fixed.</p>
  <h4>Poin bahasan</h4><ul><li>Saat beban berhenti (Q_kebutuhan = 0), pompa variabel menurunkan sudut langkah mendekati 0°.</li><li>Daya input hanya tersisa untuk mengganti kebocoran internal dan gesekan mekanik (daya standby).</li><li>Penurunan ukuran penukar panas dan kapasitas tangki (dibandingkan sistem fixed serupa).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daya standby P_stdby (kW) = p_set · Q_leak / 600 + P_fric (umumnya 5–15% dari daya puncak sistem).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan profil daya selama satu siklus kerja lengkap (gerak cepat, kerja tekan, holding, gerak balik) antara fixed + PRV vs variable pressure-compensated.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada siklus yang sama dengan subbab 11.A (holding 40% waktu pada 200 bar), pompa variabel menurunkan daya dari 13,3 kW menjadi sekitar 1,8 kW — menghemat ≈ 11,5 kW selama fase tahan. Latihan: estimasi penghematan biaya listrik per tahun untuk 2.000 jam kerja.</p>
  <h4>Batas Cakupan</h4><p>Estimasi penghematan riil wajib memakai data profil beban aktual, bukan asumsi siklus penuh. Sumber acuan: Esposito (2009); Manring &amp; Fales (2019).</p>
  <h4>Keterkaitan</h4><p>Memperkenalkan konsep kompensator yang diurai mendalam pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan daya standby pompa variabel sama dengan 0 kW mutlak tanpa memperhitungkan kebocoran dan gesekan poros.</p>
  </details>
  <details>
  <summary><h3>C. Alternatif penghematan energi: pompa fixed + unloading / VFD</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan strategi modern untuk menekan rugi pompa fixed tanpa harus membeli pompa piston variabel mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan opsi (1) fixed + unloading valve, (2) fixed + motor VFD/servo, dan (3) variable displacement.</p>
  <h4>Poin bahasan</h4><ul><li>Katup unloading atau sirkuit Hi-Lo menurunkan tekanan ke ≈ 5–10 bar saat idle.</li><li>Penggerak motor kecepatan variabel (VFD/servo-pump) mengubah debit lewat putaran n, bukan sudut α.</li><li>Keunggulan biaya dan kesederhanaan pompa gear internal / vane pada aplikasi VFD.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Debit Q(n) = V_g · n / 1000; batas putaran minimum pelumasan n_min; waktu respons akselerasi motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiga kandidat pada profil siklus: bandingkan harga investasi awal, konsumsi listrik tahunan, kebutuhan pendinginan, dan kemudahan perawatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin cetak injeksi plastik modern sering beralih dari pompa piston variabel ke pompa gear internal tetap + motor servo (e-drive) karena penghematan daya standby bahkan lebih baik lagi. Latihan: sebutkan satu kasus di mana pompa piston variabel tetap unggul dibanding VFD.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang parameter kendali inverter VFD/PID secara kelistrikan. Sumber acuan: Esposito (2009); Manring &amp; Fales (2019).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan wawasan Bab 5.D (gear internal kecepatan rendah) dengan keputusan arsitektur di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan VFD pada pompa vane standar tanpa memeriksa batas kecepatan minimum untuk gaya sentrifugal bilah.</p>
  </details>
  <details>
  <summary><h3>D. Analisis biaya siklus hidup (Life Cycle Cost / LCC)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kerangka evaluasi ekonomi menyeluruh antara harga beli awal dan biaya energi/pendinginan jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung periode balik modal (payback period) penggunaan pompa variabel dibanding pompa fixed.</p>
  <h4>Poin bahasan</h4><ul><li>Komponen biaya: harga beli pompa/kontrol, biaya listrik tahunan, biaya pendinginan (air/udara), dan biaya pemeliharaan/filtrasi.</li><li>Semakin tinggi jam operasi dan fraksi waktu idle bertekanan, semakin cepat balik modal pompa variabel.</li><li>Faktor keandalan dan sensitivitas terhadap kontaminasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>LCC = C_invest + C_energi + C_dingin + C_rawat; Payback (tahun) = ΔC_invest / ΔC_operasional_tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel perbandingan 5 tahun untuk kedua opsi menggunakan tarif listrik aktual, jam kerja/tahun, dan efisiensi motor penggerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selisih investasi sistem pompa variabel Rp45 juta menghasilkan penghematan listrik Rp32 juta/tahun (termasuk beban chiller pendingin), sehingga balik modal tercapai dalam ≈ 1,4 tahun. Latihan: hitung ulang payback jika mesin hanya beroperasi 1 jam/hari.</p>
  <h4>Batas Cakupan</h4><p>Nilai rupiah/tarif listrik bersifat ilustratif; gunakan data ekonomi proyek nyata saat melakukan studi kelayakan. Sumber acuan: Esposito (2009); Manring &amp; Fales (2019).</p>
  <h4>Keterkaitan</h4><p>Menjadi perangkat kuantitatif penunjang matriks pemilihan pompa di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memutuskan membeli pompa fixed paling murah untuk lini produksi 24/7 tanpa menghitung tagihan listrik pembuangan panas lewat relief valve.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pemilihan praktis antara fixed dan variable</h3></summary>
  <p><strong>Catatan:</strong> Merangkum aturan praktis (rule of thumb) untuk menentukan kapan fixed atau variable lebih tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari rekayasa berlebihan (over-engineering) sekaligus menghindari pemborosan energi.</p>
  <h4>Poin bahasan</h4><ul><li>Pilih fixed bila: duty cycle pendek/intermiten, debit selalu terpakai penuh, anggaran awal ketat, atau fluida rentan kontaminasi.</li><li>Pilih variable bila: siklus bervariasi lebar, banyak fase tahan tekanan (holding), jam operasi tinggi, atau daya sistem ≥ 10–15 kW.</li><li>Pertimbangan ruang pendingin dan tingkat kebisingan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor pemanfaatan aliran (flow utilization factor), daya terpasang (kW), jam kerja per tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jawab tiga pertanyaan saringan cepat: (1) Apakah ada fase aliran rendah bertekanan tinggi? (2) Apakah sistem bekerja ≥ 4 jam/hari? (3) Apakah filtrasi ketat tersedia?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dongkrak truk atau unit pengangkat musiman cocok dengan fixed; mesin pres industri 3 shift atau excavator wajib memakai variable. Latihan: klasifikasikan 4 mesin industri ke fixed atau variable beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan spesifik antara tipe vane variabel vs piston variabel diuraikan lebih lanjut di Bab 12 dan Bab 19. Sumber acuan: Esposito (2009); Manring &amp; Fales (2019).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan panggung langsung untuk pembahasan kontrol kompensator pompa variabel di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pompa variabel berteknologi rumit untuk sirkuit sederhana yang selalu membutuhkan aliran penuh pada tekanan tetap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kontrol Pompa Variabel: Kompensator Tekanan dan Load-Sensing</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme kontrol internal pompa variabel — khususnya kompensator tekanan (pressure compensator / DR) dan kendali load-sensing (DFR) — beserta perilaku kurva Q–p dan penghematan dayanya.</p>
  <details>
  <summary><h3>A. Prinsip kerja kompensator tekanan (Pressure Compensator / DR)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan loop umpan balik hidromekanik antara tekanan keluaran pompa, spool kompensator, dan silinder pengatur sudut swash plate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengikuti respons pompa ketika beban meningkat melampaui titik setelan tekanan.</p>
  <h4>Poin bahasan</h4><ul><li>Spool kompensator menahan gaya pegas penyetel pada tekanan bawah setelan → silinder kontrol membuang ke tangki → sudut α tetap penuh.</li><li>Saat p ≥ p_set, spool bergeser mengalirkan oli bertekanan ke silinder pengatur (servo piston) untuk mengurangi sudut α.</li><li>Terjadi kesetimbangan aliran keluaran tepat sebesar kebocoran sistem pada p = p_set.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tekanan potong p_set (bar), gradien kompensasi (cut-in to dead-head Δp, umumnya 5–15 bar), waktu respons (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri skema simbol ISO 1219 pompa DR: garis pilot internal dari port keluar → spool kompensator → piston pengatur sudut melawan pegas bias.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pompa disetel 210 bar dan aktuator berhenti di ujung langkah, tekanan naik dari 200 bar (cut-in) ke 210 bar (dead-head) dalam ≈ 60–100 ms sambil menurunkan sudut α dari 16° ke ≈ 1°. Latihan: sebutkan dampak jika baut penyetel kompensator terlepas/terlalu rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan kestabilan pole–zero hidromekanik atau osilasi spool orde tinggi (rujuk Manring &amp; Fales, 2019).</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep pegas langsung pada pompa vane (Bab 6.D) ke sistem pilot-operated pompa piston.</p>
  <h4>Kesalahan umum</h4><p>Mengira kompensator tekanan DR dapat menggantikan katup pelepas tekanan (PRV) sebagai pengaman lonjakan transien cepat (surge).</p>
  </details>
  <details>
  <summary><h3>B. Keterbatasan kompensator DR dan rugi throttling katup kontrol</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa kompensator tekanan konstan tetap membuang energi ketika beban aktual jauh di bawah p_set.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rugi daya selisih tekanan melintasi katup proporsional atau pengatur aliran.</p>
  <h4>Poin bahasan</h4><ul><li>Pada sistem DR, tekanan keluaran tetap tinggi (p_set) meski beban hanya butuh 40 bar.</li><li>Penurunan tekanan Δp = p_set − p_beban terjadi di orifice katup kontrol dan berubah menjadi panas.</li><li>Efisiensi sistem turun tajam saat bekerja pada beban ringan dan aliran sebagian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rugi throttling P_throt (kW) = (p_set − p_beban) · Q_beban / 600.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan daya keluar beban p_beban · Q_beban terhadap daya pompa p_set · Q_beban pada profil beban rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa DR disetel 200 bar; silinder hanya butuh 50 bar pada 30 L/menit. Daya beban = 2,5 kW, daya pompa = 10,0 kW, sehingga 7,5 kW hilang di katup kontrol. Latihan: hitung rasio efisiensi transmisi katup pada kondisi tersebut (25%).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau kehilangan daya pada tingkat sistem pompa–beban tanpa merancang katup aliran. Sumber acuan: Manring &amp; Fales (2019); ISO (2010, ISO 4413:2010).</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama diciptakannya kendali load-sensing (LS) pada subbab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pompa kompensator tekanan (DR) sudah paling hemat energi untuk setiap variasi beban rendah.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip kerja kontrol Load-Sensing (LS / DFR)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana sinyal tekanan beban hilir (LS line) memaksa pompa hanya memproduksi tekanan sedikit di atas kebutuhan tertinggi beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan energi nyata antara kontrol DR dan kontrol LS.</p>
  <h4>Poin bahasan</h4><ul><li>Garis sinyal LS mengambil tekanan aktual dari sisi hilir katup arah/orifice kontrol (sebelum aktuator).</li><li>Spool pengatur aliran mempertahankan beda tekanan tetap Δp_LS = p_pompa − p_LS (umumnya 14–25 bar).</li><li>Debit menyesuaikan bukaan katup kontrol secara otomatis tanpa buangan besar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Margin tekanan stand-by / Δp_LS (bar), tekanan beban p_LS (bar), tekanan pompa p_pompa = p_LS + Δp_LS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat katup kontrol tertutup (p_LS = 0), pompa berada pada posisi standby bertekanan rendah ≈ Δp_LS (misal 18 bar); saat beban 50 bar diminta, pompa naik ke 68 bar saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada skenario subbab 12.B (beban 50 bar, 30 L/menit) dengan Δp_LS = 20 bar, tekanan pompa hanya 70 bar sehingga daya pompa = 3,5 kW (menghemat 6,5 kW dibanding DR 10,0 kW!). Latihan: hitung efisiensi transmisi daya pada kasus baru tersebut (≈ 71%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jaringan shuttle valve kompleks untuk multi-aktuator secara rinci (ranah desain sirkuit). Sumber acuan: Manring &amp; Fales (2019); ISO (2010, ISO 4413:2010).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan subbab 12.B dan menyiapkan kombinasi dengan pembatas daya di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan pompa DFR tanpa menghubungkan garis sinyal LS (atau garis LS terblokir) sehingga pompa terjebak pada tekanan standby rendah.</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan katup pengaman eksternal dan stabilitas transien</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan aturan keselamatan ISO 4413:2010 mengenai pemasangan PRV eksternal bersama pompa berkompensator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah lonjakan tekanan akibat keterlambatan respons mekanik swash plate.</p>
  <h4>Poin bahasan</h4><ul><li>Kompensator membutuhkan waktu puluhan milidetik untuk mengayunkan swash plate ke nol.</li><li>Selama jeda transien saat katup ditutup mendadak, tekanan dapat melampaui p_set secara tajam (pressure spike).</li><li>Katup pelepas tekanan eksternal (disetel 10–15% di atas p_set namun ≤ p_peak pompa) tetap wajib ada.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu respons destroke t_d (ms), waktu stroke t_s (ms), setelan PRV pengaman p_PRV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan p_PRV = p_set + margin (misal +20 hingga +30 bar) sambil memeriksa p_PRV ≤ p_peak pompa dan batas komponen sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa disetel DR = 200 bar; saat katup arah ditutup 20 ms sedangkan pompa butuh 80 ms untuk destroke, lonjakan bisa mencapai 260 bar jika tidak ada PRV disetel di 225–230 bar. Latihan: sebutkan gejala suara bila selisih setelan PRV dan DR terlalu dekat (misal keduanya 200 bar).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan volume akumulator peredam transien dibahas pada Buku 04. Sumber acuan: Manring &amp; Fales (2019); ISO (2010, ISO 4413:2010).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan standar keselamatan kerja ISO 4413:2010 di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menghapus PRV eksternal demi menghemat biaya dengan alasan 'pompa sudah ada kompensator tekanan'.</p>
  </details>
  <details>
  <summary><h3>E. Penyetelan awal dan verifikasi fungsi kontrol di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan prosedur langkah demi langkah untuk menyetel dan memeriksa pompa DR dan DFR saat komisioning.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tekanan standby, Δp_LS, dan tekanan potong bekerja sesuai desain tanpa osilasi.</p>
  <h4>Poin bahasan</h4><ul><li>Pemeriksaan urutan aman: buka penuh penyetel tekanan ke minimum sebelum start pertama.</li><li>Ukur tekanan standby (DFR) saat seluruh katup berada di netral.</li><li>Tahan beban perlahan untuk menyetel tekanan potong DR, lalu periksa kestabilan jarum manometer.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Manometer terkalibrasi (rentang 1,5× p_maks), titik uji (test port) pada keluaran pompa dan saluran LS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 5 langkah: (1) verifikasi case drain dan priming, (2) nyalakan pompa tanpa beban, (3) catat Δp_LS, (4) naikkan setelan DR bertahap hingga p_set, (5) kunci mur pengunci (locknut) dan pasang label setelan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pompa DFR, jika Δp_LS terbaca 35 bar (padahal spesifikasi 20 bar), konsumsi energi standby naik hampir dua kali lipat dan perlu disetel ulang pada spool aliran. Latihan: daftar gejala jika garis bleed orifice pada jalur LS tersumbat.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk unit hidromekanik standar; kontrol elektro-proporsional digital memerlukan manual perangkat lunak pabrikan. Sumber acuan: Manring &amp; Fales (2019); ISO (2010, ISO 4413:2010).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar operasional yang dirujuk kembali pada komisioning di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyetel baut spool aliran (Δp_LS) dan baut spool tekanan (DR) secara tertukar ketika menguji pompa DFR.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pembatas Daya (Torque/Power Limiting) dan Pengaturan Sudut Swash Plate</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kontrol pembatas daya/torsi konstan (hyperbolic power limiter) untuk melindungi motor penggerak mula dari beban lebih (stall), serta pengenalan kontrol perpindahan elektro-hidrolik.</p>
  <details>
  <summary><h3>A. Konsep hiperbola daya konstan pada bidang Q–p</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kurva hiperbola p · Q = konstan yang menjaga torsi poros tidak melampaui kemampuan motor listrik atau mesin diesel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung debit maksimum yang diizinkan pada setiap tingkat tekanan untuk motor penggerak tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Jika pompa mempertahankan Q penuh saat tekanan naik tajam, motor penggerak akan kelebihan torsi dan stall.</li><li>Kurva hiperbola daya konstan menurunkan sudut α secara otomatis saat tekanan melewati titik lutut (corner power).</li><li>Memungkinkan ukuran motor penggerak jauh lebih kecil namun tetap memberi gerak cepat di tekanan rendah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P_maks (kW) = p · Q / (600 · η_o); T_maks (N·m) = 0,015915 · V_g · p / η_m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan Q_maks(p) = 600 · η_o · P_maks / p untuk memplot batas hiperbola pada grafik Q–p pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor 15 kW (η_o = 0,85) mampu menyuplai 63,8 L/menit pada 120 bar, namun saat tekanan naik ke 240 bar debit harus dipangkas otomatis ke 31,9 L/menit agar daya tidak melampaui 15 kW. Latihan: hitung penghematan ukuran motor jika tidak memakai pembatas daya (harus 30 kW).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan dua-pegas linear yang umum dipakai secara mekanis hanya mendekati bentuk hiperbola ideal. Sumber acuan: Manring &amp; Fales (2019); Ivantysyn &amp; Ivantysynova (2001).</p>
  <h4>Keterkaitan</h4><p>Melengkapi kombinasi kontrol kompensator DR dan LS dari Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira pembatas daya dapat menambah energi; alat ini hanya menukar kecepatan dengan gaya pada daya tetap.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme pegas ganda (dual-spring) pembatas torsi mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara konstruksi mekanik tuas/piston dan dua pegas bertingkat mendekati kurva hiperbola p · Q konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami parameter setelan awal pembatas daya (power cut-in pressure).</p>
  <h4>Poin bahasan</h4><ul><li>Pegas pertama mengontrol perubahan kemiringan pada rentang tekanan menengah.</li><li>Pegas kedua aktif pada tekanan tinggi untuk memperhalus kemiringan kurva agar tidak memotong batas daya motor.</li><li>Kaitan fisik dengan sensor sudut swash plate atau rocker arm.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Titik mulai potong daya (begin of regulation) p_1, laju pegas k_1 dan k_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva pendekatan dua garis lurus (piecewise linear) terhadap kurva hiperbola ideal pada rentang 50–300 bar untuk menilai deviasi torsi puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: excavator menggunakan kontrol daya ganda agar mesin diesel beroperasi stabil dekat puncak torsi tanpa mati mendadak saat bucket menghantam batu keras. Latihan: identifikasi akibat jika setelan pegas pembatas daya terlalu tinggi 20% dari rating motor.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan keseimbangan momen tiga dimensi tuas rocker internal. Sumber acuan: Manring &amp; Fales (2019); Ivantysyn &amp; Ivantysynova (2001).</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap kurva kontrol DFR/DFLR (Load-sensing + Pressure + Power limiter).</p>
  <h4>Kesalahan umum</h4><p>Mengubah baut setelan daya di lapangan tanpa mengetahui kurva daya dan torsi bersih motor penggerak mula.</p>
  </details>
  <details>
  <summary><h3>C. Pengaturan sudut elektro-hidrolik (proporsional / servo)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pengendalian sudut swash plate secara elektronik melalui katup proporsional dan sensor posisi sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan fleksibilitas kurva p–Q yang dapat diprogram (e-hydraulic pump).</p>
  <h4>Poin bahasan</h4><ul><li>Penggantian spool pegas mekanis oleh solenoid proporsional dan pengontrol mikro.</li><li>Penggunaan sensor sudut swash plate (LVDT atau efek Hall) dan sensor tekanan digital.</li><li>Kemampuan mengatur profil tekanan, aliran, dan batas daya secara dinamis sesuai tahap proses.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sinyal perintah 0–10 V atau 4–20 mA, umpan balik sudut α (°), waktu tanggap listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan diagram blok loop tertutup: perintah PLC → amplifier proporsional → katup pilot → piston servo → sudut α → sensor umpan balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pres injeksi beralih dari tahap pengisian cepat (debit tinggi, tekanan rendah) ke tahap penahanan (debit kecil, tekanan presisi tinggi) murni melalui perintah PLC ke pompa proporsional. Latihan: sebutkan dua keuntungan diagnosa dibandingkan kontrol hidromekanik murni.</p>
  <h4>Batas Cakupan</h4><p>Desain algoritma PID/controller digital masuk dalam lingkup sistem kontrol dan mekatronika lanjutan. Sumber acuan: Manring &amp; Fales (2019); Ivantysyn &amp; Ivantysynova (2001).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pompa hidrolik dengan topik otomasi PLC pada kelompok buku berikutnya (Buku 13–24).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan persyaratan filtrasi ultra-ketat (umumnya ISO 4406 16/14/11) bagi katup pilot proporsional pompa.</p>
  </details>
  <details>
  <summary><h3>D. Prioritas kontrol bertumpuk: Power Limiting &gt; DR &gt; LS</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hierarki pengambilan keputusan ketika ketiga fungsi kontrol terpasang bersamaan (varian DFLR).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca batas operasi aman pada grafik Q–p komposit.</p>
  <h4>Poin bahasan</h4><ul><li>Pada setiap saat, fungsi kontrol yang meminta sudut swash plate TERKECIL yang akan mengambil alih.</li><li>Daerah aliran penuh dibatasi oleh kapasitas maksimum V_g,maks · n.</li><li>Daerah sudut kanan atas dibatasi kurva hiperbola daya, lalu dipotong garis vertikal DR.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kurva batas gabungan (envelope): garis mendatar (Q_maks), kurva melengkung (P_maks), garis vertikal (p_set).</p>
  <h4>Rumus &amp; prosedur</h4><p>Trace titik operasi pada empat skenario beban: (1) gerak cepat ringan → Q_maks; (2) beban sedang tercekik → LS; (3) beban berat → Power Limiter; (4) stall → DR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah pompa 71 cm³/put pada 1.500 rpm (106 L/menit) dipasangkan motor 22 kW dan disetel DR = 280 bar; tentukan batas aktif dominan pada titik (150 bar, 100 L/menit) — daya yang diminta 29 kW melebihi 22 kW sehingga Power Limiter memangkas sudut.</p>
  <h4>Batas Cakupan</h4><p>Skema hidraulik detail multi-spool di dalam satu blok kontrol merujuk lembar teknis pabrikan. Sumber acuan: Manring &amp; Fales (2019); Ivantysyn &amp; Ivantysynova (2001).</p>
  <h4>Keterkaitan</h4><p>Menyintesiskan seluruh Bahasan Bab 12 dan 13 ke dalam satu diagram envelope operasi.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh kurva kontrol bekerja secara terpisah tanpa memahami prinsip 'seleksi sudut terkecil' (minimum-displacement override).</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi transien dan dinamika respons swash plate</h3></summary>
  <p><strong>Catatan:</strong> Membahas kecepatan reaksi stroke (menaikkan aliran) vs destroke (menurunkan aliran) dan dampaknya pada sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai trade-off antara respons sangat cepat dan risiko lonjakan tekanan atau ketidakstabilan.</p>
  <h4>Poin bahasan</h4><ul><li>Waktu destroke biasanya dibuat lebih cepat dari stroke demi keselamatan tekanan lebih.</li><li>Peran ukuran orifice redaman (damping orifice) pada piston kontrol.</li><li>Keterkaitan antara kekakuan hidrolik pipa dan risiko hunting/osilasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu destroke t_d (ms), waktu stroke t_s (ms), diameter orifice redaman (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji stabilitas sistem saat komisioning dengan melakukan perubahan beban langkah (step load) dan amati apakah jarum manometer atau grafik transduser cepat tenang tanpa osilasi berkepanjangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti orifice redaman dengan ukuran terlalu besar dapat mempercepat respons, tetapi sering memicu bunyi berdengung dan getaran resonansi pada 10–30 Hz. Latihan: sebutkan dampak udara terperangkap pada kestabilan respons swash plate.</p>
  <h4>Batas Cakupan</h4><p>Analisis frekuensi Bode dan akar karakteristik tidak dibahas dalam buku ini (rujuk Manring &amp; Fales, 2019).</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar halus ke topik pulsasi dan gelombang tekanan di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghapus orifice redaman bawaan pabrik dari saluran kontrol saat overhaul dengan anggapan itu hanya hambatan tak perlu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pulsasi Aliran (Flow Ripple), Gelombang Tekanan, dan Kebisingan Akustik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme timbulnya riak aliran kinematik, transformasinya menjadi gelombang tekanan (pressure ripple), resonansi pipa, serta teknik praktis pengendalian kebisingan sistem pompa.</p>
  <details>
  <summary><h3>A. Asal mula pulsasi aliran kinematik dan frekuensi dasar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa keluaran pompa PD tidak benar-benar rata sempurna melainkan berdenyut sesuai jumlah elemen pemindah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi fundamental pulsasi pompa berdasarkan kecepatan putar dan jumlah gigi/bilah/piston.</p>
  <h4>Poin bahasan</h4><ul><li>Perubahan periodik volume ruang yang terhubung ke port keluar menghasilkan flow ripple kinematik.</li><li>Perbedaan bentuk riak aliran antara gear, vane, dan piston (ganjil vs genap).</li><li>Hubungan jumlah elemen ganjil pada piston yang menggandakan frekuensi efektif dan memangkas amplitudo.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi dasar f_p = (n / 60) · z (Hz) untuk gear/piston ganjil; atau 2 · (n / 60) · z untuk piston genap (faktor riak ganda).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung f_p untuk pompa gear 10 gigi pada 1.500 rpm (250 Hz) dan pompa 9 piston pada 1.500 rpm (225 Hz); amati pula harmonik ke-2 dan ke-3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perubahan jumlah piston dari 8 (genap, riak teoretis ≈ 14%) menjadi 9 (ganjil, riak teoretis ≈ 3–4%) memangkas getaran keluar secara drastis. Latihan: hitung frekuensi fundamental pompa vane seimbang 12 bilah pada 1.450 rpm.</p>
  <h4>Batas Cakupan</h4><p>Penurunan deret Fourier debit sesaat per geometri involut tidak diuraikan. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); Manring &amp; Fales (2019).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri elemen pemindah (Bab 4–10) dengan efek akustik dan getaran sistem.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah kecepatan putar selalu aman tanpa menyadari naiknya frekuensi pulsasi dapat menabrak frekuensi pribadi struktur.</p>
  </details>
  <details>
  <summary><h3>B. Transformasi flow ripple menjadi pressure ripple dan impedansi pipa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan interaksi antara riak aliran pompa, kekakuan pipa, dan impedansi hidrolik hilir dalam menciptakan riak tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan mengapa tekanan riak sangat bergantung pada panjang pipa dan jenis fluida.</p>
  <h4>Poin bahasan</h4><ul><li>Pompa menghasilkan sumber riak aliran (flow ripple); beban dan pipa membentuk gelombang tekanan (pressure ripple).</li><li>Modulus bulk fluida dan elastisitas selang fleksibel mempengaruhi cepat rambat suara (c ≈ 1.200–1.400 m/s pada oli mineral bebas udara).</li><li>Fenomena gelombang berdiri (standing wave) pada panjang pipa kelipatan setengah panjang gelombang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Cepat rambat gelombang a = √(β_eff / ρ) (m/s); panjang gelombang λ = a / f (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung λ untuk frekuensi fundamental f_p = 250 Hz dan a = 1.250 m/s → λ = 5,0 m; hindari panjang pipa kaku tanpa peredam mendekati kelipatan λ/2 = 2,5 m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sebuah HPU, mengganti 1 m pipa baja kaku keluaran pompa dengan selang fleksibel menurunkan a_eff lokal dan memotong pressure ripple yang menjalar ke rangka mesin. Latihan: hitung frekuensi resonansi gelombang seperempat untuk pipa 1,5 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan model impedansi akustik matriks transfer empat kutub. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); Manring &amp; Fales (2019).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan teknik peredaman getaran pada subbab 14.D.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan pompa semata akibat riak tekanan tinggi padahal penyebabnya adalah panjang pipa baja yang beresonansi.</p>
  </details>
  <details>
  <summary><h3>C. Tiga jalur transmisi kebisingan: fluida, struktur, dan udara</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kebisingan berbasis fluida (fluid-borne), struktur (structure-borne), dan udara (air-borne).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan teknik mitigasi tepat sasaran sesuai jalur transmisi dominan.</p>
  <h4>Poin bahasan</h4><ul><li>Air-borne noise: radiasi suara langsung dari permukaan rumah pompa dan motor.</li><li>Fluid-borne noise: denyut tekanan yang merambat lewat fluida ke katup, pipa, dan tangki.</li><li>Structure-borne noise: getaran mekanik poros, flensa, dan dudukan yang merambat ke rangka baja lalu bertindak seperti speaker.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tingkat tekanan suara dB(A) pada 1 m; rentang frekuensi kritis telinga manusia (500–4.000 Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit sederhana: (1) dengarkan rumah pompa langsung, (2) sentuh/cek getaran pipa klem, (3) evaluasi panel tangki tipis yang sering memperkuat bunyi dengung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebisingan ruang pabrik turun 8 dB(A) hanya dengan memasang dudukan karet isolator (elastomer mount) di bawah motor–pompa dan klem peredam pada pipa tekan. Latihan: identifikasi jalur dominan ketika dinding tangki ikut bergetar keras.</p>
  <h4>Batas Cakupan</h4><p>Metode uji ruang semi-anekoik menurut ISO 4412 hanya disebut sebagai referensi standar. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); Manring &amp; Fales (2019).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan kebisingan dari Bab 5.C (gear internal) dan Bab 7.D (vane seimbang).</p>
  <h4>Kesalahan umum</h4><p>Membungkus rumah pompa dengan busa akustik sementara pipa baja tetap dibaut kaku ke rangka mesin yang berdering.</p>
  </details>
  <details>
  <summary><h3>D. Teknik praktis meredam kebisingan dan pulsasi pompa</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah desain dan pemasangan untuk menekan tingkat kebisingan sistem hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kombinasi pemilihan pompa, selang peredam, dan isolator mekanik.</p>
  <h4>Poin bahasan</h4><ul><li>Pemilihan keluarga pompa rendah-suara (gear internal, vane seimbang, atau piston dengan relief timing baik).</li><li>Pemasangan akumulator peredam pulsasi (pulsation dampener) atau selang karet fleksibel di keluaran pompa.</li><li>Penggunaan kopling fleksibel, klem pipa berjarak tepat, serta penurunan kecepatan putar (1.000 rpm vs 1.500 rpm dengan V_g lebih besar).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan kecepatan putar sebesar 33% (dari 1.500 ke 1.000 rpm) menurunkan kebisingan secara drastis (tipikal 5–8 dB(A)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun urutan prioritas mitigasi dari sumber ke penerima: (1) eliminasi kavitasi/aerasi, (2) sesuaikan kecepatan dan tipe pompa, (3) isolasi mekanik dan selang, (4) penutup akustik bila masih perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa gear eksternal pada 1.800 rpm menghasilkan 78 dB(A); beralih ke pompa vane seimbang berkapasitas lebih besar pada 1.200 rpm menurunkan kebisingan ke ≈ 64 dB(A). Latihan: hitung kenaikan V_g yang diperlukan agar debit tetap sama saat n turun dari 1.500 ke 1.000 rpm (+50%).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ukuran gas pre-charge akumulator dibahas di Buku 04. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); Manring &amp; Fales (2019).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan prosedur pemecahan masalah suara abnormal di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menambah penutup peredam suara (sound enclosure) tanpa memastikan ventilasi pendinginan motor tetap mencukupi.</p>
  </details>
  <details>
  <summary><h3>E. Membedakan bunyi normal operasi dari bunyi kavitasi dan aerasi</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan ciri akustik khas antara dengungan pulsasi normal, gemeretak kavitasi, dan jeritan aerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pendengaran dan analisis gejala cepat sebagai langkah pertama diagnostik pompa.</p>
  <h4>Poin bahasan</h4><ul><li>Pulsasi normal: nada murni harmonik tetap (200–350 Hz) proporsional terhadap rpm.</li><li>Kavitasi: suara seperti 'kerikil/pasir' di dalam pompa, makin keras saat rpm atau viskositas naik.</li><li>Aerasi: suara 'menderu/merengek' tajam disertai oli berbusa di tangki dan gerakan aktuator tersendat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi pita suara dominan, indikator visual busa tangki, penurunan tekanan vakum hisap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel cek cepat 3 kolom (Bunyi / Kondisi Pemicu / Lokasi Pemeriksaan Awal) sebelum membongkar pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bunyi keras hanya muncul selama 5 menit pertama start-up pagi hari (saat oli 15 °C kental) lalu hilang saat 45 °C — ini indikasi kuat kavitasi dingin akibat viskositas tinggi. Latihan: sebutkan ciri pembeda jika bunyi muncul bahkan ketika tekanan sistem dekat nol.</p>
  <h4>Batas Cakupan</h4><p>Analisis spektrum getaran FFT tingkat lanjut berada di luar ruang lingkup buku pengantar ini. Sumber acuan: Ivantysyn &amp; Ivantysynova (2001); Manring &amp; Fales (2019).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke pembahasan fisika kavitasi dan aerasi pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan pompa pasti rusak secara mekanis dan langsung menggantinya padahal penyebab suara adalah filter hisap tersumbat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kavitasi, Aerasi, dan Batas Tekanan Sisi Hisap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme fisik kavitasi dan aerasi pada sisi masuk pompa hidrolik, perhitungan batas tekanan vakum hisap absolut, serta kerusakan erosi permukaan yang ditimbulkannya.</p>
  <details>
  <summary><h3>A. Mekanisme kavitasi: pembentukan dan keruntuhan gelembung uap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan timbulnya gelembung uap oli atau udara terlarut ketika tekanan lokal sisi hisap turun di bawah ambang kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan siklus pembentukan rongga uap di port masuk dan implosi bertekanan ekstrem di zona tekan.</p>
  <h4>Poin bahasan</h4><ul><li>Oli mineral hidrolik mengandung udara terlarut sekitar 7–10% volume pada tekanan atmosfer (hukum Henry).</li><li>Saat tekanan lokal sisi hisap anjlok, gas terlarut keluar (gaseous cavitation) atau oli menguap (vaporous cavitation).</li><li>Begitu masuk zona tekan tinggi, gelembung runtuh seketika (implosi) memicu mikro-jet logam dan erosi pitting.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tekanan absolut sisi hisap p_in,abs (bar abs), tekanan uap fluida p_v, batas tekanan minimum pabrik p_in,min.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi syarat anti-kavitasi: p_in,abs &gt; p_in,min (untuk pompa piston open-loop umumnya ≥ 0,8 bar abs atau maksimum vakum 0,2 bar; untuk gear/vane umumnya ≥ 0,7–0,8 bar abs).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tekanan atmosfer 1,01 bar abs dikurangi rugi hisap 0,35 bar menyisakan p_in,abs = 0,66 bar abs — kondisi ini pasti memicu kavitasi pada pompa piston aksial standar. Latihan: hitung sisa margin tekanan bila elevasi reservoir 0,5 m berada di atas poros pompa.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan Rayleigh–Plesset dinamika gelembung tunggal. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembedaan gejala bunyi dari Bab 14.E ke dasar termodinamika fluida.</p>
  <h4>Kesalahan umum</h4><p>Menyebut semua gejala suara kasar sebagai 'kavitasi' tanpa membedakannya dari masuknya udara luar (aerasi).</p>
  </details>
  <details>
  <summary><h3>B. Aerasi: sumber masuknya udara bebas dan dampaknya pada pompa</h3></summary>
  <p><strong>Catatan:</strong> Membedakan aerasi dari kavitasi berdasarkan asal gelembung udara (kebocoran eksternal atau pusaran tangki).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi titik-titik rawan masuknya udara pada sisi vakum sistem hidrolik.</p>
  <h4>Poin bahasan</h4><ul><li>Kebocoran halus pada fitting hisap, klem selang kendor, atau segel poros yang aus memungkinkan udara terisap masuk.</li><li>Pusaran (vortex) di tangki bila pipa hisap terlalu dekat permukaan oli atau level tangki terlalu rendah.</li><li>Pipa balik (return line) yang menjatuhkan oli di atas permukaan cairan sehingga membentuk buih.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Fraksi volume udara bebas α_gas (%), penurunan modulus bulk efektif β_eff.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi terarah: (1) periksa level oli dan keberadaan busa di kaca pengintai tangki, (2) semprot tipis oli kental pada sambungan hisap saat pompa berjalan (jika suara berubah/hilang, di situ lokasi bocor udara).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gelembung udara bebas hanya 1% volume dapat memangkas kekakuan hidrolik fluida (bulk modulus efektif) hingga separuhnya, menyebabkan gerakan silinder tersendat-sendat (spongy) dan memicu diesel effect (pembakaran lokal oli). Latihan: sebutkan 2 ciri fisik pada tangki yang membedakan aerasi dari kavitasi.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi baffle dan diffuser tangki secara rinci menjadi cakupan Buku 04. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pencegahan kebocoran udara pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan fitting hisap berlebih hingga merusak ulir tirus NPT atau cincin O-ring sehingga udara justru makin mudah masuk.</p>
  </details>
  <details>
  <summary><h3>C. Dampak erosi pitting, penurunan efisiensi, dan degradasi oli</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan kerusakan jangka pendek dan panjang akibat kavitasi dan aerasi berkelanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali jejak erosi kavitasi pada pelat katup, blok silinder, ujung bilah, dan casing pompa.</p>
  <h4>Poin bahasan</h4><ul><li>Mikro-pitting pada zona transisi port tekan pelat katup (seperti kulit jeruk atau permukaan tergerus pasir).</li><li>Penurunan debit efektif karena sebagian volume ruang terisi gas yang dapat dimampatkan.</li><li>Kenaikan temperatur lokal tajam (diesel effect) yang mengoksidasi oli, menghitamkan fluida, dan membentuk varnish.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kerusakan permukaan logam (erosi pitting), oksidasi termal oli, warna oli menghitam dan berbau gosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kondisi oli dan warna pelat katup saat inspeksi overhaul; jika terdapat pola lubang erosi terkonsentrasi tepat di ujung bukaan tekanan pelat katup, prioritaskan perbaikan saluran hisap sebelum memasang pompa baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa pengganti baru yang dipasang pada saluran hisap berkavitasi kembali hancur dalam waktu kurang dari 200 jam kerja. Latihan: jelaskan mengapa kavitasi dapat merusak segel karet dan menimbulkan bau hangus pada oli.</p>
  <h4>Batas Cakupan</h4><p>Analisis kimia laboratorium oli (TAN, Fourier-transform infrared) berada di luar lingkup buku ini. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan argumen kuat untuk disiplin pemeriksaan saluran hisap pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti unit pompa yang rusak akibat kavitasi tanpa memperbaiki akar penyebab di sisi hisap atau tangki.</p>
  </details>
  <details>
  <summary><h3>D. Batas kecepatan aliran dan rugi tekanan pipa hisap</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan praktis kecepatan fluida pada jalur hisap dan menghitung rugi gesekan pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan diameter dalam pipa hisap minimum agar tekanan masuk pompa tetap aman.</p>
  <h4>Poin bahasan</h4><ul><li>Kecepatan aliran sisi hisap direkomendasikan sangat rendah: umumnya v_s = 0,5–1,2 m/s (maksimal ≈ 1,5 m/s pada kondisi ideal).</li><li>Bandingkan terhadap jalur balik (2–4 m/s) dan jalur tekan (4–6 m/s).</li><li>Pengaruh belokan siku 90°, katup bola penuh, dan saringan hisap (strainer) yang menaikkan rugi tekanan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>v = Q / A; Q dalam m³/s, A = π·d_i²/4; bilangan Reynolds Re = v·d_i / ν; rugi Darcy–Weisbach Δp_f = f·(L/d_i)·(ρv²/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung diameter minimum d_i (m) = √(4·Q / (π·v_maks)); tambahkan margin tinggi saat fluida bekerja pada suhu dingin/viskositas tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa 60 L/menit (0,001 m³/s) dengan target v_s ≤ 1,0 m/s membutuhkan luas penampang A ≥ 0,001 m², sehingga diameter dalam minimal d_i ≥ 35,7 mm (gunakan pipa ID ≥ 38–40 mm). Latihan: hitung ulang kecepatan bila teknisi salah memasang selang ID 25 mm (v = 2,04 m/s — sangat berisiko kavitasi!).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung rugi minor kompleks jaringan pipa bercabang secara perangkat lunak CFD. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran pipa dengan praktik instalasi anti-kavitasi di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diameter pipa hisap yang sama dengan diameter port keluar pompa yang jauh lebih kecil.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh ketinggian (altitude) dan tekanan kepala statis tangki</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengaruh posisi relatif tangki (di atas vs di bawah poros pompa) dan lokasi geografis tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah pompa memerlukan pengisian bertekanan (boost/supercharge) atau tangki di atas (flooded suction).</p>
  <h4>Poin bahasan</h4><ul><li>Tekanan atmosfer turun ≈ 0,1 bar setiap kenaikan elevasi 1.000 m di atas permukaan laut.</li><li>Flooded suction (tangki di atas pompa) memberikan tekanan kepala statis positif ρ·g·h.</li><li>Lift suction (pompa di atas permukaan oli) mengurangi margin tekanan absolut sebesar ρ·g·h.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>p_in,abs = p_atm ± ρ·g·h − Δp_gesekan; ρ oli ≈ 870 kg/m³; g = 9,81 m/s² (1 m tinggi oli ≈ 0,085 bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung p_in,abs untuk kondisi terburuk (elevasi lokasi, level oli tangki minimum, temperatur start dingin); pastikan hasilnya melampaui p_in,min katalog.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di lokasi dataran tinggi 2.000 m (p_atm ≈ 0,80 bar abs), pompa yang dipasang 1,0 m di atas level oli (−0,085 bar) hanya memiliki p_in,abs ≤ 0,715 bar sebelum rugi gesekan pipa — sangat rawan kavitasi. Solusinya: pindahkan tangki ke atas pompa (flooded suction). Latihan: hitung margin tekanan bila tangki berada 0,8 m di atas pompa.</p>
  <h4>Batas Cakupan</h4><p>Perancangan tangki bertekanan (pressurized reservoir) dirujuk ke Buku 04. Sumber acuan: Esposito (2009); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Melengkapi dasar analisis sisi hisap sebelum prosedur priming dan geometri pipa di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Merancang tata letak pompa di atas tangki tanpa memperhitungkan penurunan tekanan atmosfer di daerah pegunungan atau start-up dingin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Priming, Geometri Saluran Hisap, dan Pencegahan Kebocoran Udara</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kaidah instalasi praktis sisi hisap, teknik pengisian awal (priming) agar pompa tidak pernah mengalami dry start, serta pencegahan jebakan kantong udara.</p>
  <details>
  <summary><h3>A. Pengertian priming dan risiko Fatal Dry Start</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa seluruh ruang kerja pompa hidrolik harus terisi fluida sebelum poros pertama kali berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pompa mana yang mampu self-priming terbatas dan mana yang wajib diisi penuh manual.</p>
  <h4>Poin bahasan</h4><ul><li>Film pelumas antara sepatu piston/pelat katup/bilah vane dan casing sangat bergantung pada keberadaan oli sejak putaran pertama.</li><li>Udara di dalam pompa dapat menghambat penciptaan vakum yang cukup untuk menarik oli dari tangki.</li><li>Dry start selama beberapa detik saja dapat menyebabkan scuffing, pengelasan dingin, dan kehancuran pompa.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Volume ruang pompa, port pengisian/bleeding casing, status self-priming.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu isi rumah pompa melalui port case drain paling atas atau port pengisian dengan oli bersih yang telah disaring sebelum memutar motor; kendurkan sementara sambungan keluar atau pasang katup bleed saat start awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa piston aksial baru sering dikirim dalam keadaan kering; memutarnya langsung pada 1.500 rpm tanpa mengisi casing terlebih dahulu merusak sepatu piston perunggu hanya dalam 5–10 detik. Latihan: susun daftar periksa priming 5 langkah sebelum start-up pertama.</p>
  <h4>Batas Cakupan</h4><p>Prosedur pengisian tangki besar terperinci menjadi cakupan Buku 04. Sumber acuan: ISO (2010, ISO 4413:2010); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip pelumasan celah pada Bab 8.C dan mencegah kavitasi awal dari Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengisi pompa menggunakan oli langsung dari drum tanpa melalui filter (oli drum baru sering kali memiliki kode ISO 4406 21/19/16 yang terlalu kotor).</p>
  </details>
  <details>
  <summary><h3>B. Geometri saluran hisap ideal: pendek, lurus, dan tanpa jebakan udara</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan aturan pemasangan pipa dan selang hisap agar aliran lancar dan tidak memerangkap udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kesalahan instalasi klasik seperti loop leher angsa (goose-neck) dan reduksi konsentris.</p>
  <h4>Poin bahasan</h4><ul><li>Pipa hisap harus sependek dan selurus mungkin dengan jumlah belokan minimal (gunakan long-radius bend bila perlu).</li><li>Hindari titik tinggi lokal (inverted U-bend) yang menjadi perangkap kantong udara.</li><li>Gunakan reducer eksentris (eccentric reducer) dengan sisi datar di ATAS pada sambungan pipa datar agar udara tidak terkumpul.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan pipa naik kontinu menuju pompa (≥ 1–2°), rasio radius belokan R/D ≥ 3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa gambar jalur pipa hisap: pastikan tidak ada penurunan lalu kenaikan kembali sebelum masuk ke port hisap, serta gunakan selang hisap berspiral baja tahan vakum (non-collapsing suction hose).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggantian reducer konsentris ke eksentris datar-atas menghentikan masuknya gelembung udara intermiten yang sebelumnya terjadi setiap kali pompa di-restart. Latihan: tandai 3 cacat geometri pada sketsa pipa hisap bengkel yang berliku-liku.</p>
  <h4>Batas Cakupan</h4><p>Detail pengelasan dan pengasaman (pickling) pipa baja tahan karat tidak dibahas di buku ini. Sumber acuan: ISO (2010, ISO 4413:2010); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menerapkan perhitungan diameter pipa dari Bab 15.D ke praktik pemasangan lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan selang elastis biasa tanpa kawat spiral di sisi hisap sehingga selang kempis tersedot vakum dan memutus aliran oli.</p>
  </details>
  <details>
  <summary><h3>C. Pemasangan saringan hisap (suction strainer) dan risikonya</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pro dan kontra pemasangan strainer jaring kasar di dalam tangki terhadap risiko kavitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ukuran mesh yang aman dan prosedur pemantauan kebuntuan.</p>
  <h4>Poin bahasan</h4><ul><li>Strainer terlalu halus atau yang tersumbat menaikkan rugi tekanan hisap secara diam-diam.</li><li>Banyak pabrikan pompa piston modern melarang filter halus pada sisi hisap dan mengandalkan filter tekanan/return.</li><li>Bila strainer dipakai, wajib berukuran mesh kasar (umumnya 100–150 µm) dan dilengkapi bypass atau indikator vakum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ukuran saringan 100–150 µm (≈ 100–140 mesh); batas penurunan tekanan vakum bersih ≤ 0,03–0,05 bar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang vacuum gauge pada jalur hisap tepat di dekat port masuk pompa untuk mendeteksi strainer mulai tersumbat sebelum bunyi kavitasi muncul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: strainer hisap yang tidak pernah dibersihkan selama dua tahun memicu jatuh tekanan 0,4 bar dan menghancurkan dua pompa gear berturut-turut. Latihan: bandingkan keunggulan perlindungan pompa oleh return-line filter 10 µm terhadap suction strainer.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ukuran elemen filter beta ratio (β_x) dibahas dalam topik filtrasi Buku 04. Sumber acuan: ISO (2010, ISO 4413:2010); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan pengendalian kontaminasi pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang filter halus 10 µm di jalur hisap pompa sehingga langsung memicu kavitasi saat oli dingin.</p>
  </details>
  <details>
  <summary><h3>D. Katup isolasi (shut-off valve) dan perlindungan keselamatan start-up</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan aturan pemasangan katup gerbang/bola tipe full-bore di saluran hisap untuk kebutuhan perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan fatal menyalakan pompa dalam keadaan katup hisap masih tertutup.</p>
  <h4>Poin bahasan</h4><ul><li>Gunakan katup bola full-bore (diameter lubang penuh) agar tidak menambah hambatan aliran.</li><li>Pasang limit switch pengunci elektrik (interlock) agar motor listrik tidak bisa distart jika katup hisap belum terbuka penuh.</li><li>Wajib melabeli dan menyegel posisi terbuka sesuai kaidah keselamatan operasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rugi tekanan katup full-bore vs standard-port; status interlock elektrik (NO/NC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penguncian: (1) pastikan katup terbuka penuh (tuas sejajar pipa), (2) verifikasi interlock aktif di panel kontrol, (3) terapkan LOTO bila menutup katup untuk servis pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah pabrik menambahkan limit switch sederhana pada tuas katup hisap tangki overhead sehingga mencegah terulangnya kejadian pompa piston hancur akibat operator lupa membuka katup pasca servis. Latihan: jelaskan mengapa katup globe tidak cocok digunakan sebagai katup isolasi hisap.</p>
  <h4>Batas Cakupan</h4><p>Perancangan panel listrik PLC/interlock rinci berada di kelompok buku otomasi (Buku 13–24). Sumber acuan: ISO (2010, ISO 4413:2010); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan protokol keselamatan ISO 4413:2010 di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup gerbang/bola ukuran lebih kecil dari pipa hisap sehingga menimbulkan hambatan permanen.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur pembuangan udara (bleeding) saat komisioning</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan langkah praktis membuang seluruh kantong udara dari casing pompa dan saluran tekan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi aliran keluar stabil bebas busa sebelum menaikkan tekanan sistem.</p>
  <h4>Poin bahasan</h4><ul><li>Teknik 'bump/jog' motor singkat sambil memantau arah putaran poros (CW vs CCW).</li><li>Membuka katup bleed udara atau melonggarkan fitting tekanan tinggi pada jalur tanpa beban.</li><li>Menjalankan pompa pada tekanan minimal selama beberapa menit untuk membawa sisa gelembung mikro kembali ke tangki.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Arah putaran poros sesuai tanda panah rumah pompa; tekanan bleed mendekati 0–5 bar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan komisioning: (1) cek arah putar motor sesaat (jogging), (2) pastikan port case drain penuh oli, (3) jalankan tanpa beban hingga aliran jernih keluar tanpa letupan udara, (4) baru naikkan tekanan bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesalahan kabel 3-fasa membalik arah putar motor saat komisioning membuat pompa gear searah mencoba menghisap dari port tekan; jogging 0,5 detik menghindari kerusakan. Latihan: sebutkan tindakan aman jika suara desisan udara belum hilang setelah 2 menit berjalan tanpa beban.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan prosedur teknis lapangan dengan checklist komisioning menyeluruh pada Bab 20. Sumber acuan: ISO (2010, ISO 4413:2010); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan fisik instalasi hisap sebelum masuk ke sifat fluida di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Langsung membebani pompa pada tekanan 200 bar segera setelah start-up pertama tanpa proses bleeding udara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengaruh Viskositas, Temperatur, dan Kebersihan Fluida terhadap Pompa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan ketergantungan kinerja dan umur pakai pompa hidrolik terhadap jendela viskositas fluida, kestabilan temperatur operasi, serta tingkat kebersihan partikel menurut kode ISO 4406.</p>
  <details>
  <summary><h3>A. Rentang viskositas kerja: start-up dingin, optimal, dan batas encer</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tiga zona viskositas kunci pada lembar data pabrikan pompa hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kelas viskositas ISO VG (misal VG 32, VG 46, atau VG 68) sesuai suhu ambien dan operasi.</p>
  <h4>Poin bahasan</h4><ul><li>Viskositas start-up maksimum (umumnya ≤ 800–1.000 cSt untuk mencegah kavitasi dan lonjakan torsi).</li><li>Viskositas kerja optimal (umumnya 16–36 cSt bagi pompa piston, hingga 25–100 cSt bagi beberapa gear/vane).</li><li>Viskositas minimum absolut (umumnya ≥ 10–12 cSt agar film pelumas tidak pecah).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Viskositas kinematik ν (cSt atau mm²/s pada 40 °C dan 100 °C), indeks viskositas (VI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot suhu kerja aktual pada grafik viskositas–temperatur ISO VG: pastikan suhu dingin terendah ≤ ν_start,maks dan suhu panas tertinggi ≥ ν_min.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: oli ISO VG 46 (VI ≈ 100) memiliki ν = 46 cSt pada 40 °C, turun ke ≈ 28 cSt pada 52 °C (optimal), dan jatuh ke ≈ 11 cSt pada 80 °C (mendekati batas berbahaya untuk pompa piston). Latihan: tentukan apakah ISO VG 68 lebih tepat untuk iklim tropis dengan suhu oli operasi 65 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup formulasi kimia aditif anti-wear (AW/ZDDP) atau fluida tahan api (HFC/HFD) secara detail. Sumber acuan: ISO (2010, ISO 4413:2010); Esposito (2009).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara operasional konsep bilangan pelumasan µ·n/Δp dari Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Memilih oli semata-mata dari rekomendasi umum 'pakai VG 46 saja' tanpa memeriksa rentang suhu lokal tempat mesin beroperasi.</p>
  </details>
  <details>
  <summary><h3>B. Dampak temperatur berlebih terhadap umur pompa dan elastomer segel</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hubungan antara panas sistem, oksidasi oli, pengerasan segel, dan penurunan efisiensi volumetrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas temperatur kerja aman serta mengidentifikasi tanda-tanda overheating pada pompa.</p>
  <h4>Poin bahasan</h4><ul><li>Suhu kerja ideal banyak sistem hidrolik industri berada di rentang 40–60 °C (umumnya batas atas ≤ 65–70 °C).</li><li>Setiap kenaikan suhu sekitar 10 °C di atas 60 °C dapat mempercepat laju oksidasi oli secara signifikan (aturan praktis Arrhenius).</li><li>Temperatur tinggi mengeraskan segel poros NBR dan menaikkan kebocoran internal akibat penurunan viskositas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Temperatur kerja tangki T_tank (°C), temperatur case drain T_drain (°C), material segel NBR (≤ ~80–100 °C) vs FKM/Viton.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur beda suhu antara port masuk dan port case drain (ΔT_case); bila T_drain melonjak ≥ 10–15 °C di atas T_tank, curigai kebocoran internal berlebih atau kegagalan sirkulasi pendingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa piston beroperasi pada T_tank = 75 °C menghasilkan T_drain = 92 °C; oli cepat teroksidasi membentuk lumpur yang menyumbat spool kompensator. Latihan: sebutkan dua komponen utama yang wajib diperiksa bila temperatur pompa naik mendadak 15 °C dalam satu hari.</p>
  <h4>Batas Cakupan</h4><p>Perancangan kapasitas cooler udara/air diserahkan ke Buku 04. Sumber acuan: ISO (2010, ISO 4413:2010); Esposito (2009).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan neraca panas lokal pompa yang diturunkan pada Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap temperatur fluida baru berbahaya jika sudah mendidih atau mengeluarkan asap, padahal oksidasi cepat dimulai jauh lebih rendah.</p>
  </details>
  <details>
  <summary><h3>C. Kode kebersihan partikel ISO 4406 dan sensitivitas tiap keluarga pompa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membaca tiga angka kode ISO 4406 (jumlah partikel ≥ 4 µm, ≥ 6 µm, ≥ 14 µm per mL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan target kebersihan fluida terhadap jenis pompa yang terpasang.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap kenaikan 1 angka kode ISO berarti jumlah partikel berlipat dua (skala logaritmik basis 2).</li><li>Toleransi kontaminasi berurutan dari paling tahan hingga paling sensitif: gear eksternal → vane → piston aksial/radial → kontrol proporsional/servo.</li><li>Ukuran partikel kritis yang memicu keausan abrasif adalah partikel seukuran tinggi celah kerja (3–15 µm).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kode ISO 4406 (c): contoh 19/17/14 (gear), 18/16/13 (vane), 17/15/12 atau 16/14/11 (piston/kontrol proporsional).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan laporan uji laboratorium partikel (particle count) dengan batas maksimum pabrikan; jika melebihi target lebih dari 1 kelas, jadwalkan penyaringan offline (kidney loop).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah pompa piston yang menuntut 17/15/12 dioperasikan pada fluida berkode 20/18/15 — artinya jumlah partikel per mL sekitar 2³ = 8 kali lebih banyak dari batas aman sehingga umur pompa bisa terpangkas drastis. Latihan: tentukan rasio jumlah partikel antara kode 18/16/13 dan 16/14/11 (4 kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Metode pengambilan sampel botol dan kalibrasi alat hitung partikel optik dirujuk ke standar ISO 4021 / ISO 11500. Sumber acuan: ISO (2010, ISO 4413:2010); Esposito (2009).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung toleransi celah pompa (Bab 3.A, 4–10) dengan kebutuhan filtrasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap oli yang tampak 'jernih di mata' pasti bersih — padahal mata manusia sulit melihat partikel di bawah 40 µm yang justru paling merusak celah 5–10 µm.</p>
  </details>
  <details>
  <summary><h3>D. Kontaminasi air, bahan bakar, dan oksidasi fluida</h3></summary>
  <p><strong>Catatan:</strong> Membahas dampak kontaminasi non-partikel (air bebas/terlarut, emulsifikasi, dan oksidasi) pada komponen pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah korosi, kegagalan film pelumas, dan penyumbatan orifice kontrol.</p>
  <h4>Poin bahasan</h4><ul><li>Air bebas mempercepat korosi bantalan, karat permukaan katup, dan kehilangan kekuatan film oli (keausan abrasif/adhesif).</li><li>Air terlarut berlebih menurunkan stabilitas oksidasi dan memicu kavitasi pada temperatur lebih rendah.</li><li>Batas air umum pada oli mineral hidrolik industri sebaiknya dijaga rendah (umumnya di bawah 200–500 ppm sesuai spesifikasi).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kadar air (ppm), titik embun, keasaman oli (TAN mg KOH/g), keberadaan varnish.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek secara cepat tanda oli keruh/seperti susu (emulsi air) dan lakukan uji laboratorium berkala untuk memantau ppm air serta bilangan asam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebocoran kecil pada penukar panas air–oli memasukkan 0,5% air (5.000 ppm) ke dalam sistem; bantalan rol pompa piston mulai berkarat dan mengalami spalling dalam beberapa minggu. Latihan: jelaskan mengapa filter partikel standar tidak bisa menyaring air terlarut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas unit vacuum dehydration atau coalescer secara mekanis. Sumber acuan: ISO (2010, ISO 4413:2010); Esposito (2009).</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum pemeliharaan fluida pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Hanya berfokus mengganti filter partikel padat dan mengabaikan kebocoran breather tangki yang memasukkan kelembapan udara.</p>
  </details>
  <details>
  <summary><h3>E. Fluida alternatif ramah lingkungan dan penyesuaian rating pompa</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan dampak penggunaan fluida tahan api (water-glycol HFC, ester fosfat HFD, atau bio-ester HEES) terhadap performa pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan batas tekanan, putaran, dan material segel saat berpindah dari oli mineral HLP.</p>
  <h4>Poin bahasan</h4><ul><li>Massa jenis lebih tinggi pada fluida berbasis air meningkatkan risiko kavitasi sisi hisap.</li><li>Kemampuan pelumasan berbeda menuntut derating tekanan maksimum atau kecepatan putar.</li><li>Kompatibilitas kimia elastomer (misal segel FKM diperlukan untuk beberapa ester fosfat).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Massa jenis ρ (kg/m³), faktor derating tekanan/rpm, kompatibilitas segel (NBR vs FKM vs EPDM).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu konsultasikan lembar kompatibilitas fluida resmi pabrikan pompa sebelum mengisi fluida non-mineral ke dalam sistem yang sudah ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat mengganti oli mineral (ρ ≈ 870 kg/m³) ke water-glycol HFC (ρ ≈ 1.050 kg/m³), rugi tekanan sisi hisap naik sekitar 21% dan batas kecepatan pompa sering harus diturunkan 10–20%. Latihan: identifikasi tiga hal yang wajib dicek ulang sebelum konversi fluida.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan sistem tahan ledakan ATEX atau kimia fluida penerbangan (Skydrol). Sumber acuan: ISO (2010, ISO 4413:2010); Esposito (2009).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pertimbangan kompatibilitas fluida dalam proses pemilihan pompa di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengisi ulang fluida sintetis ramah lingkungan atau tahan api ke pompa bersegel NBR standar tanpa memeriksa kompatibilitas kimia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengujian Kinerja Keadaan Tunak Menurut ISO 4409:2019</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan prinsip, tata letak bangku uji, parameter pengukuran, dan cara menyajikan hasil uji efisiensi serta kapasitas pompa perpindahan positif sesuai standar internasional ISO 4409:2019.</p>
  <details>
  <summary><h3>A. Tujuan, ruang lingkup, dan perubahan kunci ISO 4409:2019</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran ISO 4409:2019 sebagai standar pemersatu uji kinerja tunak pompa, motor, dan transmisi integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi pengujian dasar agar data katalog antar-pabrikan dapat dibandingkan secara adil.</p>
  <h4>Poin bahasan</h4><ul><li>Berlaku untuk mesin perpindahan positif berporos putar kontinu dalam kondisi keadaan tunak (steady-state).</li><li>Edisi ketiga (2019) menggantikan ISO 4409:2007 dengan pembaruan referensi simbol, satuan, rekomendasi fluida uji, dan penyajian hasil.</li><li>Memungkinkan perbandingan objektif nilai η_v, η_m, dan η_o lintas merek.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ISO 4409:2019 (ISO/TC 131/SC 8), kondisi tunak (fluktuasi temperatur, tekanan, dan kecepatan di dalam batas toleransi uji).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap laporan uji mencantumkan: nomor standar (ISO 4409:2019), jenis dan viskositas fluida uji, suhu masuk pompa, kelas akurasi instrumen, serta dimensi pipa uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua katalog pompa menampilkan η_v = 94% dan 91%; setelah dicek, katalog pertama diuji pada ISO VG 68 suhu 35 °C (sangat kental) sedangkan katalog kedua sesuai standar suhu 50 °C pada ISO VG 46. Latihan: sebutkan 3 data kondisi uji wajib diperiksa saat membandingkan dua brosur pompa.</p>
  <h4>Batas Cakupan</h4><p>Standar ini mengatur uji keadaan tunak, bukan uji ketahanan umur lelah (endurance) atau uji kebisingan akustik ISO 4412. Sumber acuan: ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Memberikan legitimasi standar bagi seluruh parameter kinerja pada Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka efisiensi dua pompa dari brosur berbeda tanpa menyamakan viskositas, kecepatan putar, dan temperatur uji.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian bangku uji hidrolik dan penempatan instrumen</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan skema dasar bangku uji pompa: motor penggerak, torsi-meter, pompa uji, beban variabel (throttle/PRV), dan flow meter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan posisi sensor tekanan, temperatur, kecepatan, dan debit agar hasil pengukuran akurat.</p>
  <h4>Poin bahasan</h4><ul><li>Sensor tekanan dipasang pada jarak lurus pipa sesuai aturan jarak (diameters upstream/downstream) agar terhindar dari turbulensi.</li><li>Pengukuran torsi dan kecepatan putar dilakukan tepat di poros penggerak menggunakan torque transducer &amp; tachometer.</li><li>Pengukuran debit aktual utama (Q_a) dan debit drain rumah (Q_drain) secara terpisah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Akurasi instrumen sesuai kelas uji ISO 4409 (misal kelas A/B/C), tekanan p_1 (masuk), p_2 (keluar), suhu T_1, torsi T, putaran n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa diagram instalasi: katup beban terletak di hilir sensor tekanan keluar, dan penukar panas dipasang pada jalur balik untuk mengunci temperatur fluida masuk tetap stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang manometer tepat di siku belokan 90° keluaran pompa menghasilkan pembacaan tekanan terdistorsi akibat turbulensi lokal. Latihan: tandai lokasi wajib pemasangan 5 sensor utama pada sketsa bangku uji terbuka.</p>
  <h4>Batas Cakupan</h4><p>Skema instalasi pompa closed-loop dan desain mekanik dynamometer tidak diuraikan penuh. Sumber acuan: ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep simbol rangkaian ISO 1219 (Buku 02) pada aplikasi pengujian nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengukur debit hanya menggunakan kecepatan gerak silinder uji tanpa mengoreksi kebocoran silinder dan variasi beban.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur pengambilan data keadaan tunak dan kestabilan termal</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tahapan pengujian dari pemanasan fluida (warm-up), pengambilan titik beban bertahap, hingga pemeriksaan keterulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan data akibat temperatur belum stabil atau udara tersisa.</p>
  <h4>Poin bahasan</h4><ul><li>Lakukan warm-up hingga viskositas dan suhu fluida masuk stabil di titik target (umumnya 50 °C ± batas toleransi).</li><li>Catat titik uji dari tekanan terendah menuju tertinggi pada kecepatan putar tetap (n = konstan).</li><li>Tunggu kondisi stabil pada setiap titik beban sebelum merekam data rata-rata.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang toleransi stabilitas ISO 4409 terhadap kecepatan, tekanan, dan temperatur selama jendela pencatatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pengujian: (1) pastikan priming dan kebersihan fluida, (2) jalankan warm-up sampai stabil, (3) catat Q_a, Q_drain, T, n, p_1, p_2, T_1 pada titik 10%, 25%, 50%, 75%, 100% p_cont, (4) ulangi satu titik acak sebagai cek keterulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila temperatur oli naik dari 40 °C ke 60 °C di tengah uji, viskositas turun separuhnya sehingga kurva η_v tampak anjlok tidak wajar. Latihan: jelaskan pentingnya mencatat ulang titik tekanan rendah setelah selesai titik tekanan tinggi (cek histeresis).</p>
  <h4>Batas Cakupan</h4><p>Analisis statistik ketidakpastian pengukuran GUM lengkap berada di luar cakupan pengantar ini. Sumber acuan: ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan kontrol temperatur di Bab 17.B.</p>
  <h4>Kesalahan umum</h4><p>Merekam nilai puncak instan jarum manometer atau sensor digital saat tekanan baru saja dinaikkan sebelum sistem mencapai keseimbangan termal.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan kapasitas efektif terukur (derived capacity V_i)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep penentuan kapasitas efektif aktual dari kurva debit terhadap tekanan mendekati Δp = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kapasitas nominal katalog (V_g) dari kapasitas terukur uji (derived displacement).</p>
  <h4>Poin bahasan</h4><ul><li>Metode ekstrapolasi linear debit terhadap beda tekanan (Q_a/n vs Δp) menuju sumbu vertikal Δp = 0.</li><li>Penting untuk mendapatkan angka η_v dan η_m yang konsisten dan tidak bias.</li><li>Mengetahui selisih toleransi manufaktur antar-unit pompa produksi massal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio volume per putaran aktual q_v = Q_a / n (cm³/put); regresi linear pada rentang Δp rendah–menengah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot titik Q_a/n pada sumbu tegak dan Δp pada sumbu datar untuk n tetap; perpotongan garis regresi pada Δp = 0 memberikan pendekatan V_i terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa nominal 40,0 cm³/put diuji pada 1.500 rpm menghasilkan Q_a/n = 39,8 cm³/put pada 20 bar dan 38,2 cm³/put pada 100 bar; ekstrapolasi ke 0 bar menghasilkan V_i = 40,2 cm³/put. Latihan: hitung ulang η_v pada 100 bar memakai V_i = 40,2 dibanding V_g nominal = 40,0.</p>
  <h4>Batas Cakupan</h4><p>Metode Toet dan derivasi kurva multivariat lanjutan hanya disinggung sebagai bacaan lanjutan. Sumber acuan: ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Memperhalus perhitungan efisiensi dasar yang diperkenalkan pada Bab 3.A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai kapasitas bulat katalog (misal 40 cm³/put) saat nilai riil adalah 39,1 cm³/put sehingga efisiensi terhitung meleset &gt; 2%.</p>
  </details>
  <details>
  <summary><h3>E. Penyajian hasil uji: grafik kurva kinerja dan laporan ringkas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan format standar pelaporan hasil uji agar mudah dibaca insinyur desain dan tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kurva Q_a, Q_drain, P_in, η_v, η_m, dan η_o sebagai fungsi Δp atau n.</p>
  <h4>Poin bahasan</h4><ul><li>Grafik kurva kinerja utama (debit, torsi/daya, dan ketiga efisiensi vs tekanan).</li><li>Tabel data mentah terstruktur lengkap dengan satuan SI dan kondisi fluida.</li><li>Catatan deviasi atau gejala abnormal (bunyi kavitasi, getaran, lonjakan suhu case drain).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Format kurva ganda ISO 4409: sumbu X (Δp atau n), sumbu Y (Q, T, P, η).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun lembar laporan uji satu halaman yang memuat: identitas unit/nomor seri, kondisi fluida, tabel data terukur, grafik kinerja, serta status lulus/tidak lulus terhadap batas spesifikasi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan uji penerimaan pompa bekas pasca rekondisi menunjukkan η_v = 89% dan η_m = 91% (η_o = 81%) pada 200 bar — cukup untuk kembali dipasang pada sistem pres sekunder. Latihan: sebutkan batas ambang penolakan masuk akal bagi pompa piston baru pada uji penerimaan.</p>
  <h4>Batas Cakupan</h4><p>Merujuk langsung ISO 4409:2019; tidak mengatur format sertifikasi kalibrasi laboratorium terakreditasi ISO/IEC 17025. Sumber acuan: ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Menjadi perangkat verifikasi kuantitatif untuk prosedur troubleshooting dan uji penerimaan di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan grafik efisiensi tanpa mencantumkan skala sumbu, viskositas uji, maupun nilai tekanan masuk p_1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Metodologi Pemilihan Pompa dalam Keluarga Gear, Vane, dan Piston</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyintesiskan seluruh pengetahuan buku ke dalam kerangka sistematis pemilihan pompa hidrolik — terbatas di dalam keluarga gear, vane, dan piston — menggunakan profil beban, matriks perbandingan, dan studi kasus rekayasa.</p>
  <details>
  <summary><h3>A. Merumuskan kebutuhan sistem dan profil tugas (duty cycle)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar parameter masukan wajib sebelum membuka katalog pompa mana pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kebutuhan gaya–kecepatan aktuator menjadi kurva tuntutan debit dan tekanan terhadap waktu.</p>
  <h4>Poin bahasan</h4><ul><li>Debit puncak Q_maks dan debit rata-rata Q_avg selama siklus.</li><li>Tekanan kontinu p_cont, tekanan intermiten, dan tekanan puncak sesaat.</li><li>Profil waktu holding, target kebisingan dB(A), lingkungan (suhu, debu, ruang dalam/luar), dan anggaran.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Diagram profil beban Q(t) dan p(t), durasi siklus T_cycle (s), jam operasi tahunan (jam/tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya hidrolik sesaat pada tiap fase siklus; tandai apakah terdapat fase aliran kecil bertekanan tinggi atau tuntutan kebisingan rendah dalam ruangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pres kayu membutuhkan penutupan cepat 60 L/menit pada 30 bar (4 detik), tekan lambat 5 L/menit pada 220 bar (12 detik), dan buka cepat 40 L/menit pada 50 bar (4 detik). Latihan: hitung rasio energi terbuang bila memilih pompa fixed 60 L/menit tanpa unloading.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan sistem hidrolik dengan aktuator motor listrik atau pneumatik (milik Buku 47). Sumber acuan: Esposito (2009); Parr (2011); ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Mengumpulkan seluruh parameter dasar Bab 2–3 dan Bab 11 ke dalam tahap awal desain.</p>
  <h4>Kesalahan umum</h4><p>Langsung menentukan tipe pompa ('pakai piston saja biar aman') sebelum memetakan profil siklus beban aktual.</p>
  </details>
  <details>
  <summary><h3>B. Penyaringan awal menurut tekanan, kapasitas, dan jenis kontrol</h3></summary>
  <p><strong>Catatan:</strong> Melakukan eliminasi cepat keluarga pompa yang tidak memenuhi batas teknis keras (hard constraints).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah kebutuhan sistem langsung mengarah ke fixed, variable DR/LS, atau kombinasi ganda.</p>
  <h4>Poin bahasan</h4><ul><li>Batas keras tekanan: ≤ 140 bar (semua tipe memenuhi), 150–210 bar (gear kompensasi/eksternal tinggi, vane seimbang, piston), 250–350+ bar (piston aksial/gear internal kelas tinggi), &gt; 400 bar (piston radial).</li><li>Kebutuhan kontrol variabel: eliminasi gear eksternal dan vane seimbang tunggal.</li><li>Kebutuhan aliran ultra-senyap dalam ruangan: prioritaskan gear internal atau vane seimbang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel saringan lulus/gugur (pass/fail screening matrix) berdasarkan tekanan kontinu, kebutuhan variabel, dan dB(A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Coret setiap sub-keluarga yang melanggar minimal satu batas keras proyek, lalu bawa 2–3 kandidat tersisa ke evaluasi mendalam subbab 19.C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk tekanan kerja kontinu 320 bar dengan kontrol load-sensing, gear eksternal, gear internal, dan vane langsung gugur sehingga kandidat mengerucut pada piston aksial swash plate dan bent axis. Latihan: saring kandidat untuk sistem pelumasan bertekanan 25 bar berbiaya rendah.</p>
  <h4>Batas Cakupan</h4><p>Batas tekanan spesifik dapat bergeser tipis tergantung inovasi pabrikan; selalu konfirmasi lembar data seri terkini. Sumber acuan: Esposito (2009); Parr (2011); ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan seluruh batasan fisik dari Bab 4–13.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan pompa vane tak seimbang ke daftar kandidat sistem kontinu 200 bar karena tidak memeriksa tabel batas keras.</p>
  </details>
  <details>
  <summary><h3>C. Matriks perbandingan menyeluruh: gear vs vane vs piston</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan side-by-side seluruh keluarga pompa pada delapan atribut rekayasa kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi skor berbobot untuk membandingkan kandidat yang lolos saringan awal secara transparan.</p>
  <h4>Poin bahasan</h4><ul><li>Atribut pembanding: tekanan kontinu, efisiensi keseluruhan η_o, kebisingan dB(A), kemampuan variabel, toleransi kontaminasi, rentang viskositas, amplop ruang, dan biaya investasi awal.</li><li>Contoh pembobotan berbeda antara proyek mesin CNC dalam ruangan versus unit alat berat konstruksi.</li><li>Pencatatan alasan di balik setiap skor.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Skor berbobot Total = Σ(w_i · s_i); Σ w_i = 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks 6 kolom (Gear Eksternal, Gear Internal, Vane Tak Seimbang, Vane Seimbang, Piston Aksial, Piston Radial) × 8 kriteria; kalikan skor 1–5 dengan bobot prioritas proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada proyek mesin cetak injeksi hemat energi (bobot tinggi pada kebisingan rendah dan efisiensi variabel), gear internal servo dan piston aksial swash plate bersaing ketat di puncak skor. Latihan: ubah bobot prioritas menjadi biaya terendah dan tahan kotoran lalu amati pemenang baru.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan di dalam keluarga pompa hidrolik sesuai batas cakupan buku ini. Sumber acuan: Esposito (2009); Parr (2011); ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak sintesis Bab 4 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memberi bobot sama pada semua kriteria padahal satu proyek sangat kritis kebisingan dan proyek lain kritis biaya.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi kecocokan penggerak mula, kecepatan, dan pemasangan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa antarmuka mekanik–hidrolik antara motor penggerak, kopling, dudukan flensa, dan orientasi port.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada ketidaksesuaian putaran, torsi start-up, maupun arah putar poros.</p>
  <h4>Poin bahasan</h4><ul><li>Kecocokan putaran motor AC 50 Hz (1.450 rpm) vs 60 Hz (1.750 rpm) atau mesin diesel.</li><li>Verifikasi torsi start-up dan daya puncak (termasuk batas torsi poros through-drive bila pompa ganda).</li><li>Standar flensa dan poros (SAE J744 / ISO 3019-2) serta arah putaran CW atau CCW dilihat dari ujung poros.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kode flensa SAE A/B/C/D atau ISO 4-baut, poros splined vs keyed (pasak), arah putar CW (kanan) / CCW (kiri).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek lima poin antarmuka: (1) arah putar dari sisi poros, (2) tipe kopling dan bellhousing, (3) batas beban radial sabuk/puli (kebanyakan pompa tidak boleh menerima beban radial langsung tanpa bantalan luar!), (4) ukuran port hisap/tekan, (5) posisi port case drain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasangan puli sabuk-V langsung pada poros pompa gear tanpa bearing block tambahan akan merusak segel dan bantalan depan akibat tarikan radial sabuk. Latihan: periksa konvensi penentuan CW/CCW bila motor penggerak dan pompa saling berhadapan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan detail bellhousing atau bantalan luar penahan puli. Sumber acuan: Esposito (2009); Parr (2011); ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek fisik instalasi sebelum pembahasan komisioning di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memesan pompa 'CW' dengan melihat dari sisi belakang (pantat) pompa alih-alih dari ujung poros penggerak (drive shaft end).</p>
  </details>
  <details>
  <summary><h3>E. Studi kasus 1: Unit tenaga industri dalam ruangan (HPU mesin perkakas)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metodologi pemilihan lengkap pada sebuah mesin perkakas CNC dalam ruangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendemonstrasikan perhitungan debit, pemilihan tekanan, evaluasi kebisingan, dan verifikasi daya motor.</p>
  <h4>Poin bahasan</h4><ul><li>Kebutuhan: tekanan kerja kontinu 140 bar, debit variabel 5–45 L/menit, batas suara ≤ 68 dB(A), kerja 2 shift/hari.</li><li>Evaluasi kandidat: gear eksternal (gagal di dB(A) dan daya tahan), vane seimbang + unloading vs piston aksial DR/LS.</li><li>Perhitungan daya motor, estimasi panas, dan target kebersihan ISO 4406.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>n = 1.450 rpm (motor 4-kutub 50 Hz); V_g ≈ 45.000 / 1.450 ≈ 31,0 cm³/put → pilih ukuran standar 32 cm³/put.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti langkah 19.A–19.D: hitung V_g standar terdekat → cek η_v pada 140 bar (misal 0,93 → Q_a = 43,2 L/menit) → hitung daya motor kW (≈ 12,5 kW → pilih motor standar 15 kW) → verifikasi target kebersihan 17/15/12.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil akhir menyarankan pompa piston aksial swash plate 32 cm³/put ber-kompensator tekanan (DR) dengan target ≤ 65 dB(A) atau alternatif gear internal servo-driven. Latihan: hitung ulang V_g bila motor listrik diganti 6-kutub 960 rpm.</p>
  <h4>Batas Cakupan</h4><p>Contoh kasus bersifat didaktis menggunakan ukuran standar katalog umum (28, 32, 40, 45 cm³/put). Sumber acuan: Esposito (2009); Parr (2011); ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan seluruh konsep Bab 2, 3, 8, 11, 12, 14, dan 17 sekaligus.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran motor listrik pas-pasan tepat di angka hitung tanpa menyisakan margin untuk viskositas dingin atau efisiensi motor.</p>
  </details>
  <details>
  <summary><h3>F. Studi kasus 2: Sistem penahan beban tekanan tinggi (mesin pres 350 bar)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metodologi pemilihan pada mesin pres bertekanan tinggi dengan fase holding panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan opsi pompa piston aksial tunggal variabel vs kombinasi gear–radial Hi-Lo.</p>
  <h4>Poin bahasan</h4><ul><li>Kebutuhan: gerak cepat 60 L/menit pada 40 bar, lalu tekan lambat/holding 6 L/menit pada 350 bar selama 45 detik.</li><li>Kandidat A: pompa piston aksial 45 cm³/put variabel ber-power limiter (DFLR).</li><li>Kandidat B: pompa ganda (gear 38 cm³/put + piston radial 4,5 cm³/put) dengan unloading katup Hi-Lo.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P_holding = 350 × 6 / 600 = 3,5 kW (vs 35 kW bila memaksakan pompa fixed 60 L/menit!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan investasi awal, efisiensi holding, ukuran motor listrik, kemudahan servis, dan sensitivitas kontaminasi antara Kandidat A dan Kandidat B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Kandidat A dengan pembatas daya, motor 11 kW sudah mencukupi meski kecepatan turun saat tekanan 350 bar; pada Kandidat B, unloading gear saat 40 bar juga menjaga konsumsi daya motor di bawah 11 kW dengan harga komponen kadang lebih kompetitif. Latihan: pilih opsi terbaik jika ruang rangka sangat sempit dan kebisingan menjadi prioritas utama.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan katup unloading Hi-Lo secara rinci berada di buku desain rangkaian katup. Sumber acuan: Esposito (2009); Parr (2011); ISO (2019, ISO 4409:2019).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan nyata kombinasi Bab 4, 10, 11, dan 13 dalam keputusan rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Menentukan ukuran motor berdasarkan Q_maks × p_maks (60 × 350 / 600 = 35 kW) padahal kedua nilai puncak tidak pernah terjadi bersamaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Keselamatan Instalasi, Diagnostik Gangguan, dan Pemeliharaan Preventif Pompa</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum standar keselamatan kerja hidrolik ISO 4413:2010, protokol komisioning, pohon diagnostik kerusakan pompa berbasis gejala nyata, serta strategi pemeliharaan preventif dan prediktif.</p>
  <details>
  <summary><h3>A. Persyaratan keselamatan instalasi menurut ISO 4413:2010</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan aturan keselamatan kunci dari ISO 4413:2010 untuk mencegah cedera dan kerusakan fatal sistem pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip pelepasan energi tersimpan, pengamanan pelindung poros, dan batas tekanan.</p>
  <h4>Poin bahasan</h4><ul><li>Kewajiban memasang katup pelepas tekanan (PRV) pada setiap sirkuit pompa PD tanpa kecuali.</li><li>Bahaya injeksi fluida bertekanan tinggi menembus kulit (high-pressure fluid injection injury — kondisi darurat medis!).</li><li>Pelindung kopling/poros berputar, pengaman selang pecah (hose burst guard), serta prosedur LOTO dan depressurization.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ISO 4413:2010 (selaras dengan kerangka risiko ISO 12100); aturan wajib: jangan pernah mencari kebocoran pinhole dengan tangan telanjang!</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sepotong karton atau kayu kaku untuk mendeteksi titik semprotan halus dari jarak aman sambil memakai kacamata pelindung; selalu pastikan akumulator dan saluran tekan sudah terbuang tekanannya ke 0 bar sebelum melonggarkan baut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: semprotan oli 150 bar dari lubang jarum tak terlihat dapat menembus kulit dan menyebabkan nekrosis jaringan serius dalam hitungan jam. Latihan: susun checklist keselamatan 5 poin ISO 4413 sebelum membuka rumah pompa untuk inspeksi.</p>
  <h4>Batas Cakupan</h4><p>Merujuk ISO 4413:2010 sebagai standar umum keselamatan sistem dan komponen mesin; aturan sektoral khusus (seperti pertambangan atau penerbangan) mengikuti kode masing-masing. Sumber acuan: ISO (2010, ISO 4413:2010); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali kewajiban pengaman PRV dari Bab 1.C dan 12.D.</p>
  <h4>Kesalahan umum</h4><p>Melonggarkan fitting tekanan tinggi pada saat manometer belum dipastikan 0 bar atau hanya mengandalkan tombol stop motor tanpa membuang tekanan terperangkap.</p>
  </details>
  <details>
  <summary><h3>B. Checklist komisioning awal setelah pemasangan atau overhaul</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan urutan verifikasi terstruktur saat menghidupkan pompa baru atau hasil rekondisi pertama kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada kegagalan instan akibat salah pasang, kering oli, atau salah arah putar.</p>
  <h4>Poin bahasan</h4><ul><li>Tahap pra-start: kebersihan tangki, level oli, jenis oli, arah putar motor, katup hisap terbuka, case drain terhubung dan terisi.</li><li>Tahap start awal: jogging motor singkat, bleeding udara tanpa beban, cek suara dan getaran.</li><li>Tahap pembebanan bertahap: naikkan tekanan 25% → 50% → 75% → 100% sambil pantau temperatur dan kebocoran.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rekaman baseline awal: Q_a, Q_drain, p_in, T_tank, T_drain, getaran, dan tingkat kebisingan dB(A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi lembar data baseline saat komisioning selesai; nilai-nilai ini menjadi tolok ukur pembanding selama bertahun-tahun pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pencatatan Q_drain awal 1,5 L/menit pada 200 bar dan T_tank 45 °C memungkinkan teknisi mendeteksi penurunan kondisi pompa dua tahun kemudian sebelum terjadi kerusakan mendadak. Latihan: sebutkan 3 item pra-start yang bila terlewat dapat menghancurkan pompa dalam di bawah 30 detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur pengujian elektrik isolasi megger motor penggerak. Sumber acuan: ISO (2010, ISO 4413:2010); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menyatukan prosedur priming (Bab 16.A), bleeding (Bab 16.E), dan penyetelan kompensator (Bab 12.E).</p>
  <h4>Kesalahan umum</h4><p>Langsung menyerahkan mesin ke operator produksi setelah motor menyala tanpa mencatat data baseline komisioning.</p>
  </details>
  <details>
  <summary><h3>C. Pohon diagnostik gangguan (troubleshooting matrix)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel pemecahan masalah berbasis gejala operasional yang paling sering ditemui pada pompa hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri akar penyebab secara logis dari luar (fluida/hisap) menuju dalam (keausan mekanis) sebelum membongkar pompa.</p>
  <h4>Poin bahasan</h4><ul><li>Gejala 1: tidak ada aliran / tidak ada tekanan (arah putar salah, poros patah, kopling slip, katup hisap tertutup, tidak ter-priming).</li><li>Gejala 2: tekanan atau kecepatan kurang dari normal (kebocoran internal/aus, kompensator/PRV bocor, viskositas terlalu encer, udara masuk).</li><li>Gejala 3: suara keras/getaran (kavitasi, aerasi, salah lurus kopling, baut longgar).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Urutan isolasi 4 gejala × penyebab paling mungkin × tindakan verifikasi cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip emas troubleshooting: periksa hal termudah dan paling sering terjadi terlebih dahulu (level oli, vacuum gauge hisap, temperatur, arah putar, manometer) sebelum melepas baut casing pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa mengeluarkan bunyi bising disertai tekanan naik-turun liar → periksa level oli dan vacuum gauge (bila vakum tinggi = strainer buntu/kavitasi; bila vakum normal namun oli berbusa = bocor udara/aerasi). Latihan: rancang langkah diagnosa jika pompa baru tidak membangun tekanan sama sekali.</p>
  <h4>Batas Cakupan</h4><p>Fokus diagnostik dibatasi pada subsistem pompa dan sisi hisapnya; kerusakan katup arah/silinder dibahas di buku komponen masing-masing. Sumber acuan: ISO (2010, ISO 4413:2010); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan gejala bunyi (Bab 14.E), kavitasi/aerasi (Bab 15), dan kebocoran (Bab 3.A).</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar pompa di lokasi berdebu setiap kali tekanan turun tanpa menguji terlebih dahulu apakah PRV yang sebenarnya macet terbuka.</p>
  </details>
  <details>
  <summary><h3>D. Indikator pemeliharaan prediktif: case drain, suhu, dan analisis oli</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pemantauan kondisi pompa berbasis data untuk menjadwalkan perbaikan sebelum terjadi kegagalan mendadak (unplanned downtime).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan tren kenaikan Q_drain, kenaikan ΔT, dan kemunculan partikel logam pada uji oli.</p>
  <h4>Poin bahasan</h4><ul><li>Pengukuran berkala debit case drain (khusus pompa piston): kenaikan dua hingga tiga kali lipat dari baseline menandakan keausan internal serius.</li><li>Pemantauan termografi inframerah pada rumah pompa dan saluran drain.</li><li>Analisis oli rutin: kode ISO 4406, kadar air, viskositas, dan elemen logam aus (Fe = baja/poros/casing, Cu/Pb = perunggu pelat katup/bushing/slipper).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ambang peringatan tren: Q_drain &gt; 2× baseline (waspada), &gt; 3× baseline (jadwalkan overhaul/ganti); ΔT_drain naik drastis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat tiga metrik utama setiap bulan pada kondisi beban dan temperatur referensi yang serupa; plot tren sepanjang waktu untuk melihat laju degradasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan uji oli triwulanan mendeteksi lonjakan tembaga (Cu) dari 8 ppm ke 65 ppm diikuti kenaikan Q_drain 2,4× lipat; inspeksi terencana menemukan goresan pada sepatu piston perunggu sehingga pompa diperbaiki sebelum pecahan logam mencemari seluruh rangkaian. Latihan: identifikasi sumber komponen bila kandungan besi (Fe) melonjak tanpa kenaikan Cu.</p>
  <h4>Batas Cakupan</h4><p>Batas ppm spesifik bergantung pada volume tangki, merek oli, dan rekomendasi pabrikan pompa. Sumber acuan: ISO (2010, ISO 4413:2010); Parr (2011).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data efisiensi (Bab 3.C), jalur case drain (Bab 8.E), dan kebersihan fluida (Bab 17.C).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hasil pengukuran Q_drain saat oli masih dingin 30 °C dengan data baseline saat oli panas 55 °C.</p>
  </details>
  <details>
  <summary><h3>E. Strategi pemeliharaan preventif, penggantian komponen, dan pembilasan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan jadwal perawatan berkala serta aturan wajib pembilasan (flushing) sistem pasca kegagalan pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah 'kematian beruntun' pompa baru akibat serpihan logam dari pompa lama yang pecah.</p>
  <h4>Poin bahasan</h4><ul><li>Perawatan berkala: inspeksi visual kebocoran, pengecekan elemen filter/breather, pengecekan torsi baut dan kelurusan kopling (alignment).</li><li>Jika pompa mengalami kegagalan mekanis berat (granulasi/pecah internal), seluruh sistem wajib dikuras dan dibilas tuntas sebelum pompa pengganti dinyalakan.</li><li>Pencatatan riwayat perbaikan dan penggunaan suku cadang sesuai spesifikasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daftar tugas mingguan, bulanan, triwulanan, dan tahunan; protokol flushing pasca kegagalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pasca kegagalan pompa: (1) isolasi dan bongkar pompa rusak, (2) periksa/bersihkan tangki dari endapan logam, (3) bilas pipa tekan dan balik dengan oli pembilas/filter offline, (4) ganti seluruh filter dan perbaiki akar penyebab (misal hisap/kavitasi), (5) baru pasang pompa baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengabaikan pembilasan sistem setelah pompa vane hancur menyebabkan serpihan cincin kam kembali tersedot dan merusak pompa pengganti dalam 4 jam operasi. Latihan: susun jadwal pemeliharaan preventif ringkas untuk satu unit HPU industri yang bekerja 16 jam/hari.</p>
  <h4>Batas Cakupan</h4><p>Merujuk Esposito (2009), Parr (2011), dan ISO 4413:2010. Materi pemeliharaan aktuator dan katup berada di buku terpisah.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan perjalanan Buku 03 dari prinsip dasar hingga keberlanjutan operasional di lapangan.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengganti unit pompa yang pecah tanpa mengganti oli, membersihkan tangki, dan membilas pipa.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Esposito, A. (2009, ©2008). <em>Fluid Power with Applications</em> (7th ed.). Pearson. ISBN 978-0-13-513690-4.</li>
  <li>ISO 4409:2019. <em>Hydraulic fluid power — Positive-displacement pumps, motors and integral transmissions — Methods of testing and presenting basic steady state performance</em>. International Organization for Standardization. (Menggantikan ISO 4409:2007).</li>
  <li>ISO 4413:2010. <em>Hydraulic fluid power — General rules and safety requirements for systems and their components</em>. International Organization for Standardization.</li>
  <li>Ivantysyn, J., &amp; Ivantysynova, M. (2001). <em>Hydrostatic Pumps and Motors: Principles, Design, Performance, Modelling, Analysis, Control and Testing</em>. Academia Books International. ISBN 978-81-85522-16-2. (Edisi Jerman: 1993, Vogel Buchverlag, ISBN 3-8023-0497-7).</li>
  <li>Manring, N. D., &amp; Fales, R. C. (2019). <em>Hydraulic Control Systems</em> (2nd ed.). John Wiley &amp; Sons. ISBN 978-1-119-41647-0 (e-Book 978-1-119-41649-4; O-Book 978-1-119-41852-8).</li>
  <li>Parr, A. (2011). <em>Hydraulics and Pneumatics: A Technician's and Engineer's Guide</em> (3rd ed.). Butterworth-Heinemann / Elsevier. ISBN 978-0-08-096674-8 (eBook 978-0-08-096675-5).</li>
</ul>
