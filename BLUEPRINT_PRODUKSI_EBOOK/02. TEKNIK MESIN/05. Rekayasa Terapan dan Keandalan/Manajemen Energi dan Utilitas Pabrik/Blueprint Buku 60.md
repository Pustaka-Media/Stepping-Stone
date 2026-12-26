<h1>Panas yang Tidak Boleh Hilang: Heat Recovery dan Kogenerasi</h1>
<ul>
<li><strong>Bidang:</strong> 02. TEKNIK MESIN</li>
<li><strong>Cabang:</strong> 05. Rekayasa Terapan dan Keandalan</li>
<li><strong>Rumpun:</strong> Manajemen Energi dan Utilitas Pabrik</li>
<li><strong>Nomor Buku:</strong> 60</li>
<li><strong>Status Dokumen:</strong> Cetak Biru Produksi Buku (22 Bab, 121 Subbab)</li>
<li><strong>Rujukan Utama:</strong> U.S. DOE Waste Heat Recovery Report (Johnson et al., 2008), U.S. DOE Tip Sheet DOE/GO-102011-3431 (2011), Ian C. Kemp Pinch Analysis and Process Integration (2nd Ed., 2007), serta U.S. EPA Catalog of CHP Technologies (2017/2026).</li>
</ul>
<h2>Daftar Bab Buku 60</h2>
<p><strong>Batas Cakupan:</strong> Buku ini membahas pemulihan panas buang (waste heat recovery), integrasi termal berbasis pengantar Pinch Analysis (kurva komposit, delta T minimum, dan aturan emas perancangan jaringan penukar kalor), teknologi penangkap panas gas buang (economizer, air preheater, regenerator, recuperator, heat pipe, dan run-around loop), pembangkitan daya dari panas buang (Organic Rankine Cycle / ORC), serta pengantar kogenerasi/Combined Heat and Power (CHP) dan trigenerasi (CCHP) pada utilitas pabrik, termasuk evaluasi kelayakan teknis-ekonomi dan batas hal yang boleh dilakukan tanpa perangkat lunak komersial penuh. Buku ini TIDAK membahas perancangan mekanik dan termal detail HRSG/ketel (milik Buku 36, Konversi Energi dan Termofluida), TIDAK membahas pemrograman perangkat lunak simulasi Pinch Analysis multi-site penuh, dan TIDAK membahas desain aerodinamika maupun mekanik turbin gas kogenerasi (milik Buku 26, Konversi Energi dan Termofluida).</p>
<p><strong>Daftar Pustaka Kunci:</strong></p>
<ul>
<li>Johnson, I., Choate, W. T., &amp; Davidson, A. (2008). <em>Waste Heat Recovery: Technology and Opportunities in U.S. Industry</em>. U.S. Department of Energy / BCS, Inc. DOI: https://doi.org/10.2172/1218716. https://www.osti.gov/biblio/1218716</li>
<li>U.S. Department of Energy, Industrial Technologies Program (2011). <em>Install Waste Heat Recovery Systems for Fuel-Fired Furnaces (DOE/GO-102011-3431)</em>. https://docs.nlr.gov/docs/fy12osti/52890.pdf</li>
<li>Kemp, I. C. (2007). <em>Pinch Analysis and Process Integration: A User Guide on Process Integration for the Efficient Use of Energy (2nd Edition)</em>. Butterworth-Heinemann. ISBN 9780750682602. https://shop.elsevier.com/books/pinch-analysis-and-process-integration/kemp/978-0-7506-8260-2</li>
<li>U.S. Environmental Protection Agency, Combined Heat and Power Partnership (2017/2026). <em>Catalog of CHP Technologies</em>. https://www.epa.gov/sites/default/files/2015-07/documents/catalog_of_chp_technologies.pdf dan https://www.epa.gov/chp/chp-technologies</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Panas Buang Industri dan Hierarki Pemulihan Energi</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka menjelaskan mengapa 20% hingga 50% energi industri terbuang sebagai panas (Johnson et al., 2008), memetakan kelas suhu, dan menegaskan batas cakupan terhadap Buku 36, Buku 26, dan Buku 54.</p>

  <details>
  <summary><h3>A. Profil Kehilangan Panas pada Industri Proses dan Manufaktur</h3></summary>

  <p><strong>Catatan:</strong> Mengklasifikasikan jalur utama lepasnya energi termal dari tungku, ketel, kompresor, pengering, dan aliran air panas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu memetakan sumber panas buang utama di fasilitas pabrik berdasarkan wujud fluida, laju alir, dan kontinuitas operasi.</p>

  <h4>Poin bahasan</h4><p>Porsi energi hilang sebesar 20% hingga 50% menurut kajian U.S. DOE; sumber gas buang tungku, knalpot mesin/turbin, udara buang pengering, air pendingin kompresor, uap kilat (flash steam), serta permukaan dinding panas; dampak kehilangan radiasi dan konveksi.</p>

  <h4>Definisi &amp; notasi</h4><p>Panas buang (waste heat) adalah energi termal yang dibuang ke lingkungan setelah proses primer selesai, sebelum potensinya dimanfaatkan secara ekonomis.</p>

  <h4>Rumus &amp; prosedur</h4><p>Susun inventaris panas buang dengan kolom: nama sumber, media (gas/cair/padat), suhu keluar (T_out), debit massa (m_dot), jam operasi tahunan, dan tingkat kebersihan aliran.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik keramik melepaskan gas buang kiln 350 derajat Celsius sebesar 15.000 kg/jam selama 7.500 jam/tahun; sebelum memasang penukar kalor, tim memverifikasi apakah kehilangan isolasi dinding kiln lebih cepat ditutup. Latihan: identifikasi lima sumber panas buang terbesar di satu fasilitas industri lokal.</p>

  <h4>Batas Cakupan</h4><p>Pengurangan kebocoran uap langsung dan audit steam trap dibahas secara khusus pada Buku 54.</p>

  <h4>Keterkaitan</h4><p>Menjadi landasan kuantitatif bagi klasifikasi kualitas termal pada Bab 2 dan ekstraksi aliran Pinch di Bab 3. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery, DOI: https://doi.org/10.2172/1218716.</p>

  <h4>Kesalahan umum</h4><p>Langsung merancang unit pemulihan panas buang yang mahal sebelum meminimalkan pemborosan panas dan isolasi rusak di sumbernya.</p>

  </details>

  <details>
  <summary><h3>B. Hierarki Empat Tingkat: Pencegahan, Pemakaian Ulang, Transformasi, dan Daya</h3></summary>

  <p><strong>Catatan:</strong> Mengurutkan prioritas pemanfaatan panas dari biaya modal terendah dan efisiensi termal tertinggi menuju opsi paling kompleks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat memposisikan peluang pemulihan panas pada urutan kelayakan teknis-ekonomi yang tepat.</p>

  <h4>Poin bahasan</h4><p>Tingkat 1: kurangi pembentukan panas buang (kontrol udara berlebih/excess air, isolasi); Tingkat 2: pakai ulang langsung (pemanasan awal udara bakar, air umpan, atau bahan baku); Tingkat 3: naikkan suhu dengan pompa panas atau serap untuk pendinginan (absorption chiller); Tingkat 4: konversi menjadi listrik (turbin uap/ORC).</p>

  <h4>Definisi &amp; notasi</h4><p>Efisiensi pemulihan panas langsung umumnya mencapai 60%–85%, sedangkan konversi panas suhu rendah menjadi listrik lewat ORC hanya berkisar 8%–18%.</p>

  <h4>Rumus &amp; prosedur</h4><p>Bandingkan setiap proyek kandidat menggunakan indikator biaya modal per kW termal terpulihkan (Rp/kW_th) sebelum mengejar opsi pembangkitan daya.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: memanfaatkan gas buang ketel untuk memanaskan air umpan (economizer) langsung menggantikan bahan bakar berbiaya rendah dengan pengembalian di bawah 2 tahun, jauh lebih unggul dibanding mengonversinya menjadi listrik mikro yang mahal. Latihan: urutkan enam gagasan pemulihan panas pabrik ke dalam empat tingkat hierarki.</p>

  <h4>Batas Cakupan</h4><p>Tidak membahas analisis arus kas NPV/IRR lanjutan (cakupan Buku 59).</p>

  <h4>Keterkaitan</h4><p>Memberikan arah strategis bagi pemilihan teknologi di Bab 7 hingga Bab 16. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery, DOI: https://doi.org/10.2172/1218716.</p>

  <h4>Kesalahan umum</h4><p>Mengejar proyek pembangkit listrik panas buang (WHP/ORC) ketika pabrik masih membuang gas panas tanpa economizer atau pemanas awal produk.</p>

  </details>

  <details>
  <summary><h3>C. Kualitas Panas, Nilai Eksergi, dan Efisiensi Carnot</h3></summary>

  <p><strong>Catatan:</strong> Membedakan kuantitas energi (entalpi kW) dari kualitas energi (suhu dan kemampuan melakukan kerja mekanis).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menilai mengapa 1 MW gas buang 600 derajat Celsius jauh lebih bernilai daripada 1 MW air pendingin 45 derajat Celsius.</p>

  <h4>Poin bahasan</h4><p>Konsep kualitas termal berdasarkan hukum kedua termodinamika; batas teoritis efisiensi kerja maksimum mesin kalor Carnot; tiga pita suhu U.S. DOE: rendah (di bawah 230 derajat Celsius), sedang (230–650 derajat Celsius), dan tinggi (di atas 650 derajat Celsius).</p>

  <h4>Definisi &amp; notasi</h4><p>Efisiensi Carnot eta_C = 1 - (T_L / T_H), dengan T_H suhu sumber panas dan T_L suhu lingkungan dalam satuan Kelvin absolut.</p>

  <h4>Rumus &amp; prosedur</h4><p>Hitung potensi kerja maksimum W_maks = Q_dot x (1 - T_0 / T_sumber) untuk memeringkat aliran panas buang yang cocok bagi pemulihan mekanis/listrik vs pemanasan proses.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu lingkungan 30 derajat Celsius (303 K), aliran 1.000 kW gas buang 500 derajat Celsius (773 K) memiliki eta_C = 60,8% (potensi kerja 608 kW), sedangkan air hangat 60 derajat Celsius (333 K) hanya memiliki eta_C = 9,0% (90 kW). Latihan: hitung ulang eta_C jika suhu lingkungan naik menjadi 38 derajat Celsius saat siang terik.</p>

  <h4>Batas Cakupan</h4><p>Efisiensi termal nyata mesin kalor selalu jauh di bawah nilai Carnot akibat ireversibilitas perpindahan panas dan rugi mekanis.</p>

  <h4>Keterkaitan</h4><p>Menjadi landasan pemilihan teknologi ORC di Bab 13 dan pembangkit kogenerasi Bab 14. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery, DOI: https://doi.org/10.2172/1218716.</p>

  <h4>Kesalahan umum</h4><p>Menjumlahkan potensi MW panas buang suhu 40 derajat Celsius dan 600 derajat Celsius seolah-olah keduanya sama mudah diubah menjadi listrik.</p>

  </details>

  <details>
  <summary><h3>D. Batas Cakupan Lintas Buku pada Rumpun Manajemen Energi</h3></summary>

  <p><strong>Catatan:</strong> Memperjelas batas wewenang Buku 60 terhadap Buku 36, Buku 26, Buku 42, Buku 54, dan Buku 59.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami kapan harus berhenti pada tahap konseptual/kelayakan dan kapan merujuk buku desain peralatan rinci.</p>

  <h4>Poin bahasan</h4><p>Buku 36 (desain mekanik-termal ketel dan HRSG rinci); Buku 26 (desain gas turbin kogenerasi rinci); Buku 42 (perancangan termal penukar kalor rinci); Buku 54 (audit uap/steam trap); Buku 59 (evaluasi investasi dan M&amp;V); Buku 60 berfokus pada integrasi sistem, Pinch pengantar, pemilihan teknologi, dan studi kelayakan.</p>

  <h4>Definisi &amp; notasi</h4><p>Batas cakupan (battery limit) menjaga setiap buku tetap tajam tanpa duplikasi persamaan desain mekanik khusus.</p>

  <h4>Rumus &amp; prosedur</h4><p>Gunakan hasil perhitungan target penghematan MW dan profil suhu dari Buku 60 sebagai masukan (design basis) bagi spesifikasi tender atau desain rinci.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: studi di Buku 60 menyimpulkan gas buang kiln dapat memasok 2,4 MW panas pada 280 derajat Celsius untuk memanaskan minyak termal; perancangan ketebalan sirip dan pelat tabung diserahkan kepada insinyur Buku 42 atau vendor. Latihan: petakan pembagian tugas antara tim audit energi (Buku 53), tim integrasi panas (Buku 60), dan tim keuangan (Buku 59).</p>

  <h4>Batas Cakupan</h4><p>Perangkat lunak Pinch Analysis komersial penuh (seperti Aspen Energy Analyzer) tidak dibahas langkah demi langkah pengoperasiannya.</p>

  <h4>Keterkaitan</h4><p>Menjadi rambu pembatas ruang lingkup pada seluruh bab Buku 60 hingga Bab 22. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery, DOI: https://doi.org/10.2172/1218716.</p>

  <h4>Kesalahan umum</h4><p>Menjadikan studi kelayakan awal tanpa perangkat lunak penuh sebagai gambar konstruksi akhir tanpa verifikasi desain mekanik.</p>

  </details>

  <details>
  <summary><h3>E. Hambatan Teknis dan Operasional Umum Pemulihan Panas</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi risiko korosi titik embun asam, fouling debu, ketidakcocokan jadwal batch, dan keterbatasan lahan retrofit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menyaring sejak awal proyek panas buang yang tampak bagus di atas kertas namun rapuh di lapangan.</p>

  <h4>Poin bahasan</h4><p>Korosi asam sulfat bila gas buang didinginkan di bawah titik embun asam (acid dew point); penempelan debu lengket pada permukaan sirip; jarak terlalu jauh antara sumber dan penerima panas; ketidakserempakan waktu operasi (batch mismatch).</p>

  <h4>Definisi &amp; notasi</h4><p>Titik embun asam (T_adp) adalah suhu ketika uap air dan SO3 dalam gas buang mulai mengembun membentuk asam sulfat korosif (lazim 120–160 derajat Celsius pada bahan bakar ber-sulfur).</p>

  <h4>Rumus &amp; prosedur</h4><p>Buat daftar periksa hambatan lima poin (kimia/korosi, fouling, ruang fisik, profil waktu, dan tekanan balik kipas/mesin) sebelum mengestimasi penghematan termal.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasangan economizer pada gas buang tungku berbahan bakar minyak berat (sulfur tinggi) gagal dalam setahun karena suhu gas keluar dijatuhkan hingga 110 derajat Celsius sehingga dinding baja karbon berlubang korosi. Latihan: sebutkan tiga penyesuaian desain agar aman menghadapi debu abrasif gas buang semen.</p>

  <h4>Batas Cakupan</h4><p>Protokol pembersihan sootblowing mekanis tingkat lanjut dibahas lebih mendalam pada literatur ketel industri (Buku 36).</p>

  <h4>Keterkaitan</h4><p>Dielaborasi secara rinci pada Bab 11 (korosi, fouling, dan batasan material). Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery, DOI: https://doi.org/10.2172/1218716.</p>

  <h4>Kesalahan umum</h4><p>Mengekstrak energi gas buang hingga serendah mungkin tanpa memeriksa batas sulfur bahan bakar dan ketahanan titik embun asam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Karakterisasi Kuantitas dan Kualitas Aliran Panas Buang</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu cara mengukur laju alir massa, suhu, kapasitas panas, dan fluktuasi waktu sumber panas buang agar perhitungan MW/GJ dapat dipertanggungjawabkan.</p>

  <details>
  <summary><h3>A. Pengukuran Suhu, Debit Massa, dan Kecepatan Gas Buang</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan instrumen lapangan praktis seperti termokopel tipe K, tabung Pitot, dan penganalisis gas buang portabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu merencanakan kampanye pengukuran lapangan yang aman dan bebas bias di cerobong maupun saluran gas.</p>

  <h4>Poin bahasan</h4><p>Penentuan posisi lubang ukur (traverse port) pada jarak minimal 8D hilir / 2D hulu dari belokan; koreksi tekanan dan suhu dari aliran volumetrik aktual (Am³/jam) ke normal (Nm³/jam) dan laju massa (kg/jam); kewaspadaan radiasi dinding panas terhadap sensor suhu.</p>

  <h4>Definisi &amp; notasi</h4><p>Laju alir massa gas m_dot = rho_aktual x A_penampang x v_rata-rata, dengan rho_aktual dihitung melalui hukum gas ideal terkoreksi tekanan statis dan suhu absolut.</p>

  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengukuran multipoint traverse sesuai prinsip EPA Method 1/2 guna memperoleh kecepatan rata-rata akurat sebelum menghitung kandungan entalpi gas.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: gas buang cerobong pada 250 derajat Celsius dan 101 kPa memiliki massa jenis sekitar 0,68 kg/m³ (jauh lebih ringan dibanding udara ruang 1,2 kg/m³). Kesalahan memakai densitas ruang akan menggelembungkan estimasi MW panas buang hampir dua kali lipat. Latihan: hitung laju massa aliran 30.000 Am³/jam pada 220 derajat Celsius.</p>

  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi emisi pencemar udara resmi (isokinetik partikulat EPA Method 5).</p>

  <h4>Keterkaitan</h4><p>Menyediakan data aliran primer bagi pemodelan kurva komposit Pinch di Bab 3. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery; DOE/GO-102011-3431 (2011).</p>

  <h4>Kesalahan umum</h4><p>Mengukur kecepatan gas buang hanya di satu titik dekat dinding pipa sehingga mengabaikan profil kecepatan parabolik aliran.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan Kandungan Entalpi Sensibel dan Laten Aliran Buang</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan panas sensibel (perubahan suhu) dari panas laten (kondensasi uap air) pada gas buang pengering dan ketel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat menghitung potensi pemulihan panas total (Q_dot) baik tanpa maupun dengan kondensasi uap air.</p>

  <h4>Poin bahasan</h4><p>Kapasitas panas spesifik c_p gas buang (sekitar 1,04–1,15 kJ/kg·K tergantung kadar CO2 dan H2O); air cair (4,186 kJ/kg·K); potensi besar panas laten uap air pada gas buang pembakaran gas alam atau udara lembap pengering (condensing heat recovery).</p>

  <h4>Definisi &amp; notasi</h4><p>Q_sensibel = m_dot x c_p x (T_masuk - T_keluar); Q_laten = m_dot_uap_mengembun x h_fg.</p>

  <h4>Rumus &amp; prosedur</h4><p>Tetapkan suhu keluar aman (T_keluar) di atas titik embun asam untuk sistem non-kondensasi, atau siapkan material baja tahan karat 316L/polimer tahan korosi bila memang bertujuan menangkap panas laten di bawah titik embun air (sekitar 50–60 derajat Celsius).</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: gas buang bersih ketel gas alam sebesar 2,5 kg/s (c_p = 1,08 kJ/kg·K) didinginkan dari 210 derajat Celsius menjadi 130 derajat Celsius melepaskan Q = 2,5 x 1,08 x 80 = 216 kW sensibel. Bila didinginkan lebih lanjut lewat condensing economizer, tambahan panas laten dapat menaikkan efisiensi ketel 4%–8%. Latihan: hitung energi panas pada aliran air panas buangan 3 m³/jam yang turun dari 80 ke 35 derajat Celsius.</p>

  <h4>Batas Cakupan</h4><p>Untuk perhitungan gas buang pada suhu sangat tinggi di atas 700 derajat Celsius, gunakan korelasi c_p polinomial fungsi suhu atau tabel entalpi.</p>

  <h4>Keterkaitan</h4><p>Menjadi angka kapasitas panas aliran (CP = m_dot x c_p) yang dipakai langsung dalam Tabel Masalah Bab 4. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery; DOE/GO-102011-3431 (2011).</p>

  <h4>Kesalahan umum</h4><p>Menggunakan c_p udara kering untuk menghitung udara buang mesin pengering yang jenuh uap air sehingga melewatkan porsi panas laten terbesar.</p>

  </details>

  <details>
  <summary><h3>C. Klasifikasi Suhu U.S. DOE: Rendah, Sedang, dan Tinggi</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan pita suhu sumber panas buang dengan daftar teknologi penangkap yang paling relevan secara industri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan suhu gas atau cairan buangan langsung ke kategori teknologi pemulihan yang tepat.</p>

  <h4>Poin bahasan</h4><p>Pita tinggi (di atas 650 derajat Celsius: tungku lebur, incinerator — cocok untuk regenerator, recuperator radiasi, HRSG); pita sedang (230–650 derajat Celsius: knalpot turbin/mesin gas, oven, ketel — cocok untuk economizer, WHB, heat pipe); pita rendah (di bawah 230 derajat Celsius: air pendingin, udara pengering — cocok untuk penukar kalor pelat, heat pump, absorption chiller, atau ORC suhu rendah).</p>

  <h4>Definisi &amp; notasi</h4><p>Klasifikasi pita suhu ini mengikuti acuan laporan U.S. DOE Waste Heat Recovery (Johnson et al., 2008) yang berlaku luas di rekayasa industri.</p>

  <h4>Rumus &amp; prosedur</h4><p>Saring kandidat teknologi menggunakan tabel kecocokan suhu sumber terhadap suhu penerima sebelum melakukan pemodelan perpindahan panas detail.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: air jaket mesin gas (jacket water) bersuhu 85–90 derajat Celsius berada di pita rendah; sangat ideal untuk memanaskan air proses pencucian atau menggerakkan absorption chiller satu tahap, namun tidak ekonomis untuk turbin uap konvensional. Latihan: pasangkan empat aliran buangan pabrik (95, 210, 480, dan 850 derajat Celsius) dengan teknologi yang sesuai.</p>

  <h4>Batas Cakupan</h4><p>Kemajuan fluida kerja ORC dan heat pump industri suhu tinggi (di atas 120 derajat Celsius) terus memperluas batas ekonomis pita rendah.</p>

  <h4>Keterkaitan</h4><p>Menghubungkan karakterisasi sumber panas dengan bab teknologi spesifik (Bab 7 hingga Bab 13). Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery; DOE/GO-102011-3431 (2011).</p>

  <h4>Kesalahan umum</h4><p>Mencoba memasang turbin uap biasa pada sumber gas buang 180 derajat Celsius bertekanan atmosfer.</p>

  </details>

  <details>
  <summary><h3>D. Profil Waktu Operasi: Kontinu, Siklik, dan Batch</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi keserempakan jadwal antara ketersediaan panas buang dan kebutuhan panas penerima sepanjang hari dan minggu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menghindari investasi penukar kalor yang menganggur karena sumber dan beban bekerja pada shift berbeda.</p>

  <h4>Poin bahasan</h4><p>Pengukuran profil beban minimal 1–2 minggu menggunakan data logger; perbedaan operasi kontinu (semen, kaca, petrokimia) terhadap batch (pencelupan tekstil, autoklaf, pangan); peran tangki penyimpan termal (thermal energy storage/TES) untuk menjembatani jeda waktu.</p>

  <h4>Definisi &amp; notasi</h4><p>Faktor keserempakan (coincidence factor) adalah persentase jam dalam setahun ketika sumber panas buang dan beban panas penerima beroperasi secara bersamaan.</p>

  <h4>Rumus &amp; prosedur</h4><p>Gunakan jam efektif serempak (bukan total jam operasi pabrik) dalam mengalikan MW terpulihkan menjadi MWh/tahun saat menghitung nilai uang penghematan.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: oven pengering bekerja pukul 08.00–16.00 sedangkan pencucian air hangat berlangsung pukul 16.00–22.00; tanpa tangki penyimpan air panas terisolasi, faktor keserempakannya nyaris nol. Latihan: hitung tambahan volume tangki buffer air panas (delta T 30 K) untuk menyimpan 500 kWh energi termal.</p>

  <h4>Batas Cakupan</h4><p>Penyimpanan termal fasa berubah (PCM) tingkat lanjut hanya disinggung sebagai konsep pendukung.</p>

  <h4>Keterkaitan</h4><p>Mempengaruhi strategi perencanaan integrasi batch pada Bab 6 dan keekonomian proyek Bab 20. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery; DOE/GO-102011-3431 (2011).</p>

  <h4>Kesalahan umum</h4><p>Mengasumsikan beban panas selalu tersedia 8.760 jam/tahun saat menghitung waktu pengembalian modal.</p>

  </details>

  <details>
  <summary><h3>E. Efek Komposisi Kimia, Kelembapan, dan Potensi Pengotoran</h3></summary>

  <p><strong>Catatan:</strong> Menilai kandungan sulfur, klorida, debu abrasif, minyak, dan senyawa mudah mengembun dalam aliran gas buang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat menentukan spesifikasi material logam, jarak sirip (fin spacing), serta kebutuhan prapenyaringan sebelum gas masuk penukar kalor.</p>

  <h4>Poin bahasan</h4><p>Gas bersih (turbin gas alam, udara panas pengering tak langsung) vs gas kotor (tungku batu bara, kayu, peleburan); bahaya penumpukan jelaga/lemak yang cepat membuntu pipa bersirip rapat; risiko ledakan akibat uap pelarut (VOC).</p>

  <h4>Definisi &amp; notasi</h4><p>Batas LEL (Lower Explosive Limit) wajib dipantau bila memulihkan panas dari oven cat atau pengering ber-pelarut kimia mudah terbakar.</p>

  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji laboratorium singkat atas komposisi gas buang (kadar SOx, HCl, debu mg/Nm³) guna menentukan jarak minimum sirip dan kelas material tahan korosi (baja karbon, Corten, SS316L, atau berlapis enamel).</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: penukar kalor bersirip rapat (10 sirip/inci) yang dipasang pada gas buang oven penggorengan pangan langsung tersumbat total oleh minyak lengket dalam dua minggu; solusi benarnya adalah pipa polos (bare tube) atau pemisah kabut minyak di hulu. Latihan: pilih jenis penukar kalor untuk gas buang ber-debu batu bara tinggi.</p>

  <h4>Batas Cakupan</h4><p>Rancangan sistem pengendali polusi udara (baghouse, scrubber, electrostatic precipitator) berada di luar cakupan Buku 60.</p>

  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan mitigasi fouling dan korosi pada Bab 11. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery; DOE/GO-102011-3431 (2011).</p>

  <h4>Kesalahan umum</h4><p>Menyalin spesifikasi finned-tube economizer berbahan bakar gas alam untuk dipakai pada ketel pembakar kayu atau cangkang sawit.</p>

  </details>

  <details>
  <summary><h3>F. Penurunan Tekanan (Pressure Drop) dan Beban Kipas Tambahan</h3></summary>

  <p><strong>Catatan:</strong> Menghitung penalti konsumsi listrik kipas gas buang atau penurunan daya mesin akibat hambatan aliran di penukar kalor baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menyeimbangkan luasan perpindahan panas terhadap rugi tekan sisi gas agar penghematan bahan bakar tidak habis termakan listrik.</p>

  <h4>Poin bahasan</h4><p>Batas back-pressure maksimum mesin gas/diesel dan turbin gas (umumnya hanya beberapa mbar hingga 25 mbar); kenaikan daya listrik kipas induced draft (ID fan) berbanding lurus dengan debit volumetrik dan tambahan delta P.</p>

  <h4>Definisi &amp; notasi</h4><p>Tambahan daya kipas delta_P_listrik (kW) = (Q_aktual x delta_P_Pa) / (1.000 x eta_kipas x eta_motor).</p>

  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kurva kinerja kipas eksisting untuk memastikan masih ada cadangan tekanan statis (static head) sebelum menyisipkan economizer atau regenerator di saluran gas buang.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasangan pemulih panas gas buang menambah delta P sebesar 1.200 Pa pada debit 12 m³/s (eta gabungan 60%) sehingga konsumsi listrik kipas naik sekitar 24 kW terus-menerus—penalti ini wajib dikurangkan dari penghematan bahan bakar tahunan. Latihan: hitung dampak kerugian daya poros turbin gas akibat tambahan back-pressure 15 mbar.</p>

  <h4>Batas Cakupan</h4><p>Perancangan detail aerodinamika impeler kipas dibahas pada rumpun Turbin, Pompa, dan Kompresor.</p>

  <h4>Keterkaitan</h4><p>Melengkapi neraca energi bersih sebelum studi kelayakan ekonomi di Bab 20. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery; DOE/GO-102011-3431 (2011).</p>

  <h4>Kesalahan umum</h4><p>Melaporkan penghematan bahan bakar bruto dari penukar kalor tanpa mengurangi tambahan daya listrik pompa sirkulasi dan kipas ID.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pengantar Pinch Analysis dan Ekstraksi Data Aliran</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan metodologi Ian C. Kemp (2007) untuk menemukan target konsumsi energi minimum teoretis suatu pabrik sebelum menentukan satu pun penukar kalor.</p>

  <details>
  <summary><h3>A. Filosofi Integrasi Proses vs Optimalisasi Alat Tunggal</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa menata ulang hubungan antar-aliran panas dan dingin pabrik sering menghemat lebih banyak daripada mengganti mesin lama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami tujuan utama Pinch Analysis yaitu menetapkan target energi minimum (energy targeting) secara termodinamika.</p>

  <h4>Poin bahasan</h4><p>Pendekatan tradisional (memasang utilitas pemanas/pendingin untuk tiap unit secara terpisah) vs integrasi proses (mengkawinkan aliran panas yang perlu didinginkan dengan aliran dingin yang perlu dipanaskan); nilai tambah terhadap penurunan biaya modal dan energi sekaligus.</p>

  <h4>Definisi &amp; notasi</h4><p>Pinch Analysis adalah metode sistematis berbasis hukum pertama dan kedua termodinamika untuk meminimalkan kebutuhan utilitas panas (Q_Hmin) dan dingin (Q_Cmin).</p>

  <h4>Rumus &amp; prosedur</h4><p>Gunakan diagram blok aliran proses guna memisahkan dengan jelas antara aliran proses inti (yang tetap) dan utilitas eksternal (uap, air pendingin) yang ingin ditekan seminimal mungkin.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah unit proses mendinginkan aliran A dengan air menara pendingin sambil memanaskan aliran B memakai uap ketel padahal suhu A jauh di atas B; Pinch Analysis segera menandai adanya peluang pertukaran panas langsung. Latihan: sebutkan dua keuntungan menetapkan target energi sebelum merancang penukar kalor.</p>

  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pengantar konseptual dan analisis spreadsheet sederhana untuk satu unit atau area pabrik.</p>

  <h4>Keterkaitan</h4><p>Menjadi pondasi utama untuk Bab 4 (Kurva Komposit), Bab 5 (Aturan Emas Jaringan), dan Bab 6 (Supertargeting). Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, ISBN 9780750682602.</p>

  <h4>Kesalahan umum</h4><p>Membeli perangkat lunak integrasi termal mahal padahal data suhu dan entalpi dasar aliran proses masih tidak lengkap atau tidak akurat.</p>

  </details>

  <details>
  <summary><h3>B. Ekstraksi Data Aliran Panas (Hot) dan Aliran Dingin (Cold)</h3></summary>

  <p><strong>Catatan:</strong> Mengajarkan cara mengubah diagram alir proses (PFD) menjadi tabel aliran termal yang bersih dan bebas asumsi keliru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat membedakan aliran panas dari aliran dingin serta menghitung kapasitas panas spesifik aliran (CP) dengan benar.</p>

  <h4>Poin bahasan</h4><p>Hot stream = aliran proses yang harus didinginkan (T_suplai lebih besar dari T_target); Cold stream = aliran proses yang harus dipanaskan (T_suplai lebih kecil dari T_target); aturan memisahkan utilitas eksternal dari tabel aliran proses; aturan saat aliran mengalami perubahan fasa (kondensasi/pendidihan).</p>

  <h4>Definisi &amp; notasi</h4><p>CP (kW/K) = m_dot (kg/s) x c_p (kJ/kg·K); beban entalpi delta_H (kW) = CP x (T_suplai - T_target).</p>

  <h4>Rumus &amp; prosedur</h4><p>Buat tabel standar berisi lima kolom wajib: nama aliran, jenis (Hot/Cold), suhu suplai T_S, suhu target T_T, dan nilai CP (atau beban delta_H).</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: aliran minyak mentah 10 kg/s (c_p = 2,1 kJ/kg·K) yang harus dipanaskan dari 40 derajat Celsius ke 140 derajat Celsius dicatat sebagai Cold Stream dengan CP = 21 kW/K dan delta_H = 2.100 kW. Latihan: susun tabel ekstraksi untuk dua aliran panas dan dua aliran dingin dari PFD sederhana.</p>

  <h4>Batas Cakupan</h4><p>Tidak membahas pemisahan kurva entalpi non-linear kompleks untuk distilasi multikomponen (cakupan rekayasa kimia lanjutan).</p>

  <h4>Keterkaitan</h4><p>Data tabel ini menjadi masukan langsung bagi penyusunan Kurva Komposit pada Bab 4. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, ISBN 9780750682602.</p>

  <h4>Kesalahan umum</h4><p>Memasukkan pemanas uap atau air menara pendingin ke dalam daftar aliran proses sehingga membuat target energi menjadi salah.</p>

  </details>

  <details>
  <summary><h3>C. Aturan Menangani Suhu Tetap, Perubahan Fasa, dan Aliran Tercampur</h3></summary>

  <p><strong>Catatan:</strong> Menghindari kesalahan klasik saat aliran proses mengalami kondensasi/penguapan atau pencampuran dua aliran bersuhu berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami cara merepresentasikan aliran laten menggunakan perubahan suhu kecil buatan (1 derajat Celsius) dan menjaga peluang integrasi.</p>

  <h4>Poin bahasan</h4><p>Hindari pencampuran isothermal terlalu awal (soft constraint) bila dapat mencegah penurunan eksergi; representasi perubahan fasa (misal kondensasi uap pada 120 derajat Celsius dimodelkan 120 ke 119 derajat Celsius dengan CP sangat besar); pemisahan syarat wajib proses (hard constraint) dari kebiasaan lama (soft constraint).</p>

  <h4>Definisi &amp; notasi</h4><p>Soft constraint adalah parameter suhu/pencampuran yang sebenarnya boleh digeser untuk membuka peluang penghematan panas lebih besar.</p>

  <h4>Rumus &amp; prosedur</h4><p>Tinjau ulang setiap suhu target bersama insinyur proses: apakah air pencuci benar-benar harus didinginkan sebelum dicampur dengan air hangat lain?</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: proses kondensasi 500 kW pada 100 derajat Celsius dimodelkan dalam Problem Table spreadsheet sebagai Hot Stream 100 ke 99 derajat Celsius dengan CP = 500 kW/K. Latihan: identifikasi satu contoh soft constraint pada operasi pabrik pangan atau tekstil.</p>

  <h4>Batas Cakupan</h4><p>Hanya menggunakan pendekatan aliran segmen linear sepotong-sepotong untuk kesederhanaan analisis manual.</p>

  <h4>Keterkaitan</h4><p>Memastikan keabsahan data sebelum dimasukkan ke algoritma Problem Table pada Bab 4.B. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, ISBN 9780750682602.</p>

  <h4>Kesalahan umum</h4><p>Menghapus potensi pertukaran panas gratis karena mengasumsikan suhu pencampuran dari kebiasaan operator lama sebagai aturan mati.</p>

  </details>

  <details>
  <summary><h3>D. Konsep Selisih Suhu Minimum Pendekatan (Delta T min)</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan peran delta T min sebagai kompromi termodinamika-ekonomi antara biaya energi dan luas permukaan penukar kalor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai awal delta T min yang masuk akal untuk berbagai jenis fluida industri.</p>

  <h4>Poin bahasan</h4><p>Makin kecil delta T min, makin tinggi panas yang terpulihkan dan makin rendah tagihan energi, tetapi luas penukar kalor (dan biaya investasi CAPEX) melonjak mendekati tak terhingga saat delta T mendekati nol; panduan nilai tipikal: cairan-cairan (10–20 K), gas-cairan (20–30 K), gas-gas (30–50 K).</p>

  <h4>Definisi &amp; notasi</h4><p>Delta T min (K atau derajat Celsius) adalah jarak suhu vertikal terkecil yang diizinkan antara aliran panas dan aliran dingin di mana pun pada penukar kalor.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pilih satu nilai awal delta T min berdasarkan jenis fluida paling lambat memindahkan panas (paling rendah nilai h), lalu uji sensitivitasnya terhadap perubahan energi di Bab 6.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk penukar kalor minyak ke air bersih, memilih delta T min awal 15 K jauh lebih realistis daripada memaksakan 3 K yang akan menuntut area penukar kalor empat kali lebih luas. Latihan: tentukan nilai awal delta T min untuk sistem pemulihan panas gas buang tungku ke udara bakar.</p>

  <h4>Batas Cakupan</h4><p>Optimasi kurva biaya total tahunan (supertargeting) untuk memilih delta T min paling ekonomis dibahas khusus di Bab 6.</p>

  <h4>Keterkaitan</h4><p>Menjadi parameter kunci penggeseran suhu pada Tabel Masalah di Bab 4. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, ISBN 9780750682602.</p>

  <h4>Kesalahan umum</h4><p>Memakai delta T min 5 K untuk penukar kalor gas-gas yang sebenarnya menuntut biaya baja tahan karat raksasa dan penurunan tekanan sangat tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi Neraca Panas Awal dan Batas Analisis Tanpa Software</h3></summary>

  <p><strong>Catatan:</strong> Memastikan seluruh data aliran konsisten secara energi serta menetapkan batas aman pekerjaan menggunakan spreadsheet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mengetahui kapan analisis Pinch manual/spreadsheet sudah memadai dan kapan perlu beralih ke spesialis perangkat lunak.</p>

  <h4>Poin bahasan</h4><p>Cek kewajaran (sanity check) dengan membandingkan total utilitas panas/dingin aktual dari tagihan energi terhadap penjumlahan kebutuhan aliran; kasus hingga 4–10 aliran ideal dikerjakan di spreadsheet; di atas 15–20 aliran atau integrasi lintas pabrik (total site) disarankan memakai perangkat lunak khusus.</p>

  <h4>Definisi &amp; notasi</h4><p>Penutupan neraca energi (energy balance closure) yang baik berada dalam rentang selisih 5%–10% terhadap data tagihan bahan bakar dan listrik aktual.</p>

  <h4>Rumus &amp; prosedur</h4><p>Bandingkan total kebutuhan pemanasan saat ini (dari data ketel/tungku) dengan selisih energi hasil tabel ekstraksi sebelum menggambar Kurva Komposit.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: unit pencelupan tekstil dengan 6 aliran utama (air buang panas, air segar dingin, uap pemanas) sangat cepat dan transparan dianalisis menggunakan lembar Excel Problem Table tanpa biaya lisensi software. Latihan: sebutkan tiga tanda bahwa sebuah proyek integrasi termal terlalu rumit untuk dikerjakan manual.</p>

  <h4>Batas Cakupan</h4><p>Penggunaan perangkat lunak komersial penuh tidak termasuk cakupan Buku 60.</p>

  <h4>Keterkaitan</h4><p>Mengantar pembaca ke langkah konstruksi Kurva Komposit dan Problem Table Algorithm pada Bab 4. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, ISBN 9780750682602.</p>

  <h4>Kesalahan umum</h4><p>Menyusun model Pinch yang menghasilkan target penghematan 10 MW pada pabrik yang total pembelian bahan bakarnya hanya setara 6 MW.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Kurva Komposit, Titik Pinch, dan Algoritma Tabel Masalah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan inti teknis Pinch Analysis menurut Kemp (2007): membaca kurva komposit panas-dingin, menghitung Q_Hmin dan Q_Cmin lewat Problem Table, dan mengenali lokasi titik Pinch.</p>

  <details>
  <summary><h3>A. Konstruksi dan Interpretasi Kurva Komposit Panas dan Dingin</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan seluruh aliran panas ke satu kurva dan seluruh aliran dingin ke satu kurva pada diagram Suhu vs Entalpi (T-H).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu membaca besarnya potensi pemulihan panas maksimum, kebutuhan utilitas panas minimum (Q_Hmin), dan dingin minimum (Q_Cmin).</p>

  <h4>Poin bahasan</h4><p>Penggabungan kapasitas panas (sum CP) di setiap interval suhu; penggeseran horizontal Kurva Komposit Dingin hingga jarak vertikal terdekat tepat sama dengan delta T min; makna daerah tumpang tindih (overlap) sebagai potensi heat recovery.</p>

  <h4>Definisi &amp; notasi</h4><p>Daerah tumpang tindih horizontal = Q_rec_maks; ujung kanan atas tidak tertutupi = Q_Hmin; ujung kiri bawah tidak tertutupi = Q_Cmin.</p>

  <h4>Rumus &amp; prosedur</h4><p>Gunakan spreadsheet sederhana untuk menjumlahkan CP per rentang suhu dan memplot pasangan titik (H, T) agar grafik kurva komposit terlihat jelas tanpa salah skala.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: jika total beban panas proses 1.800 kW dan beban dingin 1.600 kW memiliki tumpang tindih horizontal sebesar 1.100 kW pada delta T min 10 K, maka kebutuhan pemanas minimum adalah 500 kW dan pendingin minimum adalah 700 kW. Latihan: identifikasi arti termodinamika bila kurva digeser ke kiri hingga jarak suhu mengecil menjadi 5 K.</p>

  <h4>Batas Cakupan</h4><p>Untuk lebih dari enam aliran, perhitungan manual grafik rawan kesalahan pembulatan sehingga dianjurkan memakai Problem Table Algorithm (Bab 4.B).</p>

  <h4>Keterkaitan</h4><p>Menggambarkan secara visual hasil perhitungan numerik pada Bab 4.B. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2.</p>

  <h4>Kesalahan umum</h4><p>Menggeser Kurva Komposit secara vertikal (mengubah suhu proses) alih-alih secara horizontal (mengubah beban entalpi) saat mencari titik delta T min.</p>

  </details>

  <details>
  <summary><h3>B. Algoritma Tabel Masalah (Problem Table Algorithm / PTA)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan prosedur numerik sistematis untuk menemukan titik Pinch serta target energi minimum secara eksak tanpa kesalahan gambar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan perhitungan PTA langkah demi langkah untuk kasus 4 aliran menggunakan kalkulator atau spreadsheet.</p>

  <h4>Poin bahasan</h4><p>Langkah 1: geser suhu aliran (Hot dikurangi delta T min/2, Cold ditambah delta T min/2) menjadi suhu tergeser T*; Langkah 2: urutkan semua T* dari tertinggi ke terendah; Langkah 3: hitung delta H tiap interval = (sum CP_C - sum CP_H) x delta T*; Langkah 4: kaskade aliran panas dari atas ke bawah; Langkah 5: tambahkan nilai negatif terbesar agar tidak ada defisit negatif.</p>

  <h4>Definisi &amp; notasi</h4><p>Suhu Pinch tergeser T*_pinch berada tepat pada baris kaskade yang bernilai nol (0 kW); suhu Pinch sebenarnya adalah T_pinch_hot = T*_pinch + delta T min/2 dan T_pinch_cold = T*_pinch - delta T min/2.</p>

  <h4>Rumus &amp; prosedur</h4><p>Verifikasi hasil kaskade akhir: angka paling atas setelah koreksi adalah Q_Hmin, angka paling bawah adalah Q_Cmin, dan selisihnya wajib persis sama dengan total defisit/surplus energi proses.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila kaskade mentah dimulai dari 0 dan mencapai nilai minimum -400 kW pada T* = 135 derajat Celsius (delta T min = 10 K), maka Q_Hmin = 400 kW, titik Pinch panas berada di 140 derajat Celsius, dan titik Pinch dingin berada di 130 derajat Celsius. Latihan: jalankan lima langkah PTA untuk tiga aliran sederhana.</p>

  <h4>Batas Cakupan</h4><p>Versi spreadsheet Excel cukup akurat selama perubahan c_p terhadap suhu tidak terlalu ekstrem.</p>

  <h4>Keterkaitan</h4><p>Menjadi data dasar bagi perancangan jaringan penukar kalor di Bab 5. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2.</p>

  <h4>Kesalahan umum</h4><p>Lupa membalik tanda ketika menghitung surplus vs defisit interval sehingga Q_Hmin dan Q_Cmin tertukar.</p>

  </details>

  <details>
  <summary><h3>C. Makna Fisik Titik Pinch dan Pemisahan Masalah di Atas vs Bawah Pinch</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa titik Pinch berfungsi seperti tembok pemisah termodinamika di antara dua subsistem energi pabrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat membuktikan mengapa setiap aliran panas yang melintasi Pinch menciptakan penalti ganda pada tagihan energi.</p>

  <h4>Poin bahasan</h4><p>Di atas titik Pinch merupakan zona defisit panas (hanya perlu utilitas pemanas eksternal, tidak boleh didinginkan); di bawah titik Pinch merupakan zona surplus panas (hanya perlu utilitas pendingin eksternal, tidak boleh dipanaskan).</p>

  <h4>Definisi &amp; notasi</h4><p>Konsep dekomposisi sistem di sekitar Pinch (above the pinch dan below the pinch) merupakan hukum inti desain efisien menurut Kemp (2007).</p>

  <h4>Rumus &amp; prosedur</h4><p>Periksa setiap proyek pemulihan panas atau penambahan uap baru terhadap garis batas suhu Pinch sebelum disetujui.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: bila uap pemanas bernilai 100 kW disuntikkan ke aliran di bawah titik Pinch, pabrik tidak hanya membayar 100 kW ekstra bahan bakar tetapi juga membuang tambahan 100 kW ke menara pendingin (penalti ganda). Latihan: gambarkan kotak keseimbangan energi dua ruang (atas dan bawah Pinch) untuk menunjukkan efek perpindahan 50 kW melintasi Pinch.</p>

  <h4>Batas Cakupan</h4><p>Pemisahan ketat ini merupakan batas teoretis energi minimum; dalam praktik retrofit terbatas, pelanggaran kecil kadang ditoleransi bila menghemat modal besar.</p>

  <h4>Keterkaitan</h4><p>Secara langsung melahirkan Tiga Aturan Emas Pinch pada Bab 5.A. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2.</p>

  <h4>Kesalahan umum</h4><p>Menambahkan pemanas uap baru ke tangki air pencucian yang suhunya berada di bawah suhu Pinch saat panas buang masih melimpah.</p>

  </details>

  <details>
  <summary><h3>D. Kurva Komposit Agung (Grand Composite Curve / GCC)</h3></summary>

  <p><strong>Catatan:</strong> Mengubah tabel kaskade panas menjadi grafik pemilihan tingkat utilitas (uap tekanan tinggi vs sedang vs rendah).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu membaca GCC untuk memilih tingkat suhu utilitas paling murah dan menemukan kantong pertukaran panas internal.</p>

  <h4>Poin bahasan</h4><p>Plot sumbu vertikal berupa suhu tergeser T* terhadap sumbu horizontal aliran panas bersih kaskade H; identifikasi daerah kantong (pocket) yang dapat dipenuhi pertukaran panas proses-ke-proses; penentuan lokasi optimal integrasi uap HP/MP/LP dan pompa panas.</p>

  <h4>Definisi &amp; notasi</h4><p>Utilitas suhu tinggi (uap HP) hanya dipakai bila beban tidak bisa dipenuhi oleh uap LP yang lebih murah sesuai kontur GCC.</p>

  <h4>Rumus &amp; prosedur</h4><p>Tarik garis horizontal dari tingkat suhu setiap header uap pabrik pada grafik GCC untuk mengetahui seberapa besar beban pemanas dapat dialihkan dari uap mahal ke uap tekanan rendah.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: dari total Q_Hmin 800 kW, grafik GCC menunjukkan 500 kW berada di bawah 130 derajat Celsius (cukup pakai uap LP 3 bar) dan hanya 300 kW sisanya menuntut uap HP 15 bar, sehingga potensi kogenerasi turbin uap meningkat. Latihan: tafsirkan bentuk kantong (pocket) pada contoh GCC sederhana.</p>

  <h4>Batas Cakupan</h4><p>Konstruksi GCC multi-site pabrik terpadu skala kilang memerlukan perangkat lunak profesional.</p>

  <h4>Keterkaitan</h4><p>Dipakai ulang dalam penentuan posisi optimal mesin kogenerasi (CHP) dan heat pump pada Bab 17–18. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2.</p>

  <h4>Kesalahan umum</h4><p>Memakai uap tekanan tinggi untuk seluruh beban Q_Hmin padahal sebagian besar kebutuhan berada di suhu rendah pada GCC.</p>

  </details>

  <details>
  <summary><h3>E. Threshold Problems: Sistem Tanpa Titik Pinch Sejati</h3></summary>

  <p><strong>Catatan:</strong> Mengenali kondisi khusus di mana pabrik hanya membutuhkan satu jenis utilitas saja (pemanas saja atau pendingin saja).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu mengenali mengapa sebagian industri makanan atau pengeringan hanya memiliki nilai Q_Hmin atau Q_Cmin sama dengan nol.</p>

  <h4>Poin bahasan</h4><p>Definisi threshold delta T min; kasus tanpa kebutuhan air pendingin (semua panas buang terserap proses) dan kasus tanpa kebutuhan pemanas eksternal (proses eksotermis besar); penyesuaian strategi desain saat tidak ada pembagi Pinch.</p>

  <h4>Definisi &amp; notasi</h4><p>Nilai threshold adalah nilai delta T min di mana salah satu utilitas (Q_Hmin atau Q_Cmin) tepat menyentuh nol.</p>

  <h4>Rumus &amp; prosedur</h4><p>Periksa pada tabel kaskade apakah titik terendah selalu terjadi di ujung paling atas atau paling bawah tabel; bila ya, sistem berada pada rezim threshold.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik pengeringan susu yang terus memanaskan udara segar dan produk dingin hampir selalu membutuhkan pemanas eksternal saja (Q_Cmin mendekati nol) selama panas buang udara lembapnya dapat dimanfaatkan. Latihan: identifikasi satu contoh proses industri eksotermis yang hanya membutuhkan pendinginan.</p>

  <h4>Batas Cakupan</h4><p>Pendekatan supertargeting ekonomi tetap relevan untuk memilih delta T min pada sistem threshold.</p>

  <h4>Keterkaitan</h4><p>Menjelaskan pengecualian desain jaringan penukar kalor pada Bab 5. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2.</p>

  <h4>Kesalahan umum</h4><p>Memaksa mencari dua titik utilitas ketika hasil Problem Table jelas menunjukkan Q_Cmin bernilai nol.</p>

  </details>

  <details>
  <summary><h3>F. Kesalahan Umum Pembacaan Diagram dan Verifikasi Cepat PTA</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan daftar periksa singkat agar hasil analisis spreadsheet terbebas dari galat tanda dan salah satuan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi tabel hasil Pinch orang lain hanya dalam beberapa menit.</p>

  <h4>Poin bahasan</h4><p>Pemeriksaan satuan konsisten (kW vs MW, kg/s vs kg/jam); pengecekan apakah delta T min telah dibagi dua secara simetris pada suhu tergeser T*; pengecekan apakah aliran panas selalu bernilai negatif dalam perhitungan defisit interval.</p>

  <h4>Definisi &amp; notasi</h4><p>Selisih energi total (sum delta H panas - sum delta H dingin) harus selalu sama dengan (Q_Cmin - Q_Hmin).</p>

  <h4>Rumus &amp; prosedur</h4><p>Jalankan uji saldo energi akhir sebagai kontrol kualitas wajib setiap kali merevisi data tabel ekstraksi aliran.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila seseorang melaporkan Q_Hmin = 300 kW dan Q_Cmin = 500 kW, sementara selisih beban dingin dikurangi beban panas adalah 100 kW (bukan 200 kW), maka dipastikan ada kesalahan hitung pada kaskade PTA. Latihan: temukan satu kesalahan disengaja pada contoh mini Problem Table.</p>

  <h4>Batas Cakupan</h4><p>Pemeriksaan manual ini melengkapi disiplin rekayasa dasar sebelum membuat keputusan modal di Bab 20.</p>

  <h4>Keterkaitan</h4><p>Menjadi gerbang kualitas sebelum masuk ke perancangan jaringan penukar kalor Bab 5. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2.</p>

  <h4>Kesalahan umum</h4><p>Menyajikan angka penghematan kW dari PTA ke manajemen tanpa pernah membandingkan kecocokannya dengan saldo energi keseluruhan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Tiga Aturan Emas dan Perancangan Jaringan Penukar Kalor (HEN)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan prinsip klasik Linnhoff/Kemp untuk merancang jaringan penukar kalor (Heat Exchanger Network) baru maupun retrofit yang memenuhi target energi minimum.</p>

  <details>
  <summary><h3>A. Tiga Aturan Emas (Golden Rules) Perancangan Pinch</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan fisika titik Pinch menjadi tiga larangan tegas yang menjaga energi pabrik tetap pada titik minimum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi setiap usulan pemasangan penukar kalor atau pendingin terhadap kepatuhan tiga aturan emas.</p>

  <h4>Poin bahasan</h4><p>Aturan 1: jangan memindahkan panas melintasi titik Pinch (no heat transfer across the pinch); Aturan 2: jangan menggunakan utilitas pemanas eksternal di bawah titik Pinch (no hot utility below the pinch); Aturan 3: jangan menggunakan utilitas pendingin eksternal di atas titik Pinch (no cold utility above the pinch).</p>

  <h4>Definisi &amp; notasi</h4><p>Melanggar salah satu aturan sebesar Q_x menyebabkan kebutuhan pemanas DAN pendingin sama-sama naik tepat sebesar Q_x (atau pemborosan ganda).</p>

  <h4>Rumus &amp; prosedur</h4><p>Uji setiap usulan penukar kalor dengan melihat suhu masuk dan suhu keluarnya: jika satu sisi berada di atas Pinch sementara sisi lain berada di bawah Pinch, tandai sebagai pelanggaran lintas Pinch.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: mendinginkan aliran reaktor dari 180 ke 150 derajat Celsius memakai menara pendingin padahal Pinch panas berada di 140 derajat Celsius melanggar Aturan 3 sehingga membuang panas berkualitas tinggi yang seharusnya menghemat uap. Latihan: evaluasi tiga sketsa pemasangan utilitas terhadap ketiga aturan emas.</p>

  <h4>Batas Cakupan</h4><p>Aturan ini berlaku ketat untuk target energi minimum; pada retrofit nyata kadang dikompromikan sedikit bila biaya pemipaan lintas gedung sangat tinggi.</p>

  <h4>Keterkaitan</h4><p>Menjadi pedoman wajib saat menyusun pencocokan aliran (stream matching) di Bab 5.B. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2–3.</p>

  <h4>Kesalahan umum</h4><p>Mengabaikan garis Pinch saat merancang jaringan sehingga harus menambah kapasitas ketel dan menara pendingin sekaligus.</p>

  </details>

  <details>
  <summary><h3>B. Aturan Kapasitas Panas (CP Inequality Rules) di Sekitar Pinch</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan syarat pencocokan aliran langsung di titik Pinch agar beda suhu tidak pernah jatuh di bawah delta T min.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat mencocokkan aliran panas dan dingin di sisi atas maupun bawah Pinch secara matematis benar.</p>

  <h4>Poin bahasan</h4><p>Di atas titik Pinch (berjalan menjauh dari Pinch ke suhu lebih tinggi): CP_hot kurang dari atau sama dengan CP_cold; di bawah titik Pinch (berjalan menjauh ke suhu lebih rendah): CP_hot lebih besar atau sama dengan CP_cold; syarat jumlah aliran (N_H lebih kecil atau sama dengan N_C di atas Pinch).</p>

  <h4>Definisi &amp; notasi</h4><p>Ketidaksamaan CP menjamin kurva suhu di dalam penukar kalor melebar (divergen), bukan menyempit hingga melanggar delta T min.</p>

  <h4>Rumus &amp; prosedur</h4><p>Urutkan nilai CP aliran panas dan dingin tepat di titik Pinch, lalu pasangkan setiap aliran panas di atas Pinch dengan aliran dingin yang memiliki CP sama atau lebih besar.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: di atas Pinch terdapat aliran panas dengan CP = 20 kW/K; aliran dingin pasangan wajib memiliki CP minimal 20 kW/K. Jika aliran dingin yang tersedia hanya 12 kW/K, suhu dingin akan naik terlalu cepat dan menabrak suhu panas. Latihan: pasangkan tiga aliran panas dan dingin di atas Pinch dengan benar.</p>

  <h4>Batas Cakupan</h4><p>Jika syarat CP tidak terpenuhi oleh satu aliran tunggal, gunakan pemecahan aliran (stream splitting) pada Bab 5.C.</p>

  <h4>Keterkaitan</h4><p>Langsung digunakan dalam konstruksi diagram grid HEN di Bab 5.C. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2–3.</p>

  <h4>Kesalahan umum</h4><p>Mencocokkan aliran panas ber-CP besar ke aliran dingin ber-CP kecil tepat di titik Pinch sehingga terjadi temperature cross.</p>

  </details>

  <details>
  <summary><h3>C. Diagram Grid HEN dan Teknik Pemecahan Aliran (Stream Splitting)</h3></summary>

  <p><strong>Catatan:</strong> Menggambarkan hubungan antar-aliran dalam format grid horizontal yang mudah dibaca oleh insinyur proses dan perawatan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menggambar diagram grid dasar dan melakukan pemecahan aliran ketika syarat CP atau jumlah aliran tidak mencukupi.</p>

  <h4>Poin bahasan</h4><p>Aliran panas digambar dari kiri ke kanan di bagian atas; aliran dingin dari kanan ke kiri di bagian bawah; penukar kalor digambar sebagai garis vertikal dengan dua lingkaran; metode tick-off (penuhi penuh salah satu aliran) untuk menekan jumlah unit.</p>

  <h4>Definisi &amp; notasi</h4><p>Pemecahan aliran (stream splitting) membagi laju alir massa satu aliran menjadi dua cabang paralel agar nilai CP tiap cabang memenuhi ketidaksamaan Pinch.</p>

  <h4>Rumus &amp; prosedur</h4><p>Mulai rancangan dari titik Pinch terlebih dahulu (daerah paling sempit), pasang pasangan aliran hingga ter-tick-off, lalu lengkapi sisa beban dengan pemanas atau pendingin eksternal.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: satu aliran panas ber-CP 40 kW/K di atas Pinch perlu dipasangkan dengan dua aliran dingin ber-CP 25 kW/K dan 30 kW/K; dengan memecah aliran panas menjadi cabang 20 kW/K dan 20 kW/K, kedua pasangan memenuhi syarat CP. Latihan: gambar diagram grid untuk sistem sederhana 2 aliran panas dan 2 aliran dingin.</p>

  <h4>Batas Cakupan</h4><p>Perancangan tata letak pipa fisik 3D di lapangan harus tetap diverifikasi terhadap jarak gedung dan keamanan.</p>

  <h4>Keterkaitan</h4><p>Menjembatani teori Pinch dengan analisis retrofit pabrik lama di Bab 5.D. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2–3.</p>

  <h4>Kesalahan umum</h4><p>Merancang penukar kalor dari ujung suhu tertinggi terlebih dahulu sehingga menciptakan kebuntuan perpindahan panas saat mendekati titik Pinch.</p>

  </details>

  <details>
  <summary><h3>D. Strategi Retrofit Jaringan Eksisting (Pinch Retrofit)</h3></summary>

  <p><strong>Catatan:</strong> Menangani keterbatasan pabrik lama di mana jaringan pipa dan penukar kalor sudah terpasang dan lahan sangat sempit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi penukar kalor lama yang melintasi Pinch dan merencanakan modifikasi bertahap berbiaya rendah.</p>

  <h4>Poin bahasan</h4><p>Identifikasi cross-pinch heat transfer pada diagram grid eksisting; empat langkah modifikasi: relokasi penukar kalor, pemasangan unit baru di atas/bawah Pinch, penyesuaian ulang urutan pipa (re-piping), atau peningkatan area (debottlenecking).</p>

  <h4>Definisi &amp; notasi</h4><p>Retrofit tidak harus mencapai 100% target teoretis; mengejar 60%–75% potensi penghematan umumnya memberi payback terbaik dengan gangguan shutdown minimal.</p>

  <h4>Rumus &amp; prosedur</h4><p>Urutkan modifikasi dari yang hanya memerlukan re-piping kecil atau penambahan satu penukar kalor pelat sebelum memindahkan bejana besar.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kilang kimia tua, memindahkan satu jalur panas buang 400 kW yang sebelumnya dibuang ke pendingin udara agar memanaskan awal umpan kolom distilasi langsung memangkas beban uap dan listrik fan sekaligus. Latihan: tuliskan dua kendala praktis retrofit yang tidak muncul pada desain pabrik baru (grassroots).</p>

  <h4>Batas Cakupan</h4><p>Perhitungan biaya penghentian produksi (shutdown cost) wajib ditambahkan pada estimasi investasi retrofit.</p>

  <h4>Keterkaitan</h4><p>Terhubung langsung dengan penyusunan studi kelayakan pada Bab 20. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2–3.</p>

  <h4>Kesalahan umum</h4><p>Membongkar seluruh jaringan penukar kalor eksisting hanya untuk mengejar sisa 5% efisiensi tambahan yang tidak pernah kembali modal.</p>

  </details>

  <details>
  <summary><h3>E. Jumlah Minimum Unit (U_min) dan Penghapusan Loop Energi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan rumus Euler untuk meminimalkan jumlah total alat penukar kalor agar biaya modal tetap ramping.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah minimum alat yang dibutuhkan serta memahami cara memecah loop berlebih.</p>

  <h4>Poin bahasan</h4><p>Rumus perkiraan U_min = N - 1 (untuk jaringan keseluruhan) atau U_min_MER = (N_atas - 1) + (N_bawah - 1), dengan N mencakup aliran proses ditambah jumlah jenis utilitas aktif; perdagangan antara menambah alat (ruang/biaya) dan penghematan energi (loop breaking).</p>

  <h4>Definisi &amp; notasi</h4><p>Loop termal adalah jalur tertutup antar-penukar kalor yang memungkinkan energi digeser hingga satu penukar kalor terkecil dapat dihapus.</p>

  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio antara jumlah unit hasil desain aktual terhadap U_min; jika jauh di atas batas, periksa adanya loop yang bisa disederhanakan tanpa menimbulkan pelanggaran delta T min besar.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: desain awal yang memisahkan sisi atas dan bawah Pinch membutuhkan 7 penukar kalor; setelah menghilangkan satu unit kecil berdaya 40 kW melalui pemecahan loop (relaxing delta T min sedikit), jumlah alat turun menjadi 6 dengan biaya modal jauh lebih hemat. Latihan: hitung U_min_MER untuk sistem 4 aliran proses dan 2 utilitas yang terbagi di dua sisi Pinch.</p>

  <h4>Batas Cakupan</h4><p>Pemisahan tegas menjadi dua jaringan di atas dan bawah Pinch biasanya menambah 1–2 unit ekstra dibanding jaringan gabungan.</p>

  <h4>Keterkaitan</h4><p>Melengkapi optimasi biaya total pada Bab 6 (Supertargeting). Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2–3.</p>

  <h4>Kesalahan umum</h4><p>Menghasilkan rancangan jaringan penukar kalor dengan belasan unit kecil-kecil yang sulit dirawat demi penghematan 1% tambahan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Supertargeting: Optimasi Delta T Min dan Integrasi Utilitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara menyeimbangkan biaya investasi luas area penukar kalor (CAPEX) terhadap penghematan tagihan bahan bakar dan pendinginan tahunan (OPEX).</p>

  <details>
  <summary><h3>A. Keseimbangan Biaya Energi vs Biaya Area pada Grafik Supertargeting</h3></summary>

  <p><strong>Catatan:</strong> Memahami kurva U-shape biaya total tahunan (Total Annualized Cost) sebagai fungsi dari nilai delta T min.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menemukan jendela delta T min paling ekonomis bagi suatu fasilitas industri tanpa menebak-nebak.</p>

  <h4>Poin bahasan</h4><p>Kurva biaya energi naik seiring membesarnya delta T min; kurva biaya modal area penukar kalor turun drastis saat delta T min membesar; titik minimum penjumlahan kedua kurva menentukan delta T min optimal.</p>

  <h4>Definisi &amp; notasi</h4><p>Total Annualized Cost TAC = Biaya Energi Tahunan + (Faktor Tahunanisasi CRF x CAPEX Area).</p>

  <h4>Rumus &amp; prosedur</h4><p>Jalankan Problem Table sederhana pada 3–4 nilai delta T min berbeda (misal 10, 15, 20, dan 30 K), hitung estimasi luas area A = Q / (U x LMTD), lalu plot total biaya tahunan.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: saat harga gas alam naik dua kali lipat, kurva biaya energi terangkat curam sehingga titik delta T min optimal bergeser lebih rendah (misal dari 20 K ke 12 K), membuat penukar kalor lebih besar menjadi sangat menguntungkan. Latihan: jelaskan efek kenaikan suku bunga pinjaman terhadap pergeseran delta T min optimal.</p>

  <h4>Batas Cakupan</h4><p>Koefisien perpindahan panas menyeluruh (U) pada tahap targeting masih berupa nilai perkiraan tipikal buku referensi.</p>

  <h4>Keterkaitan</h4><p>Menyempurnakan pemilihan nilai awal delta T min dari Bab 3.D. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2–4.</p>

  <h4>Kesalahan umum</h4><p>Menetapkan nilai delta T min standar baku 10 K untuk semua pabrik tanpa memperhitungkan harga bahan bakar dan biaya material logam lokal.</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh Koefisien Perpindahan Panas (U) dan Estimasi Luas Area</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan mengapa pemilihan fluida (air-air vs gas-cairan vs gas-gas) mengubah tajam kebutuhan luas permukaan penukar kalor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan luas penukar kalor kasar (A_min) dari kurva komposit menggunakan metode interval entalpi (Bath Formula).</p>

  <h4>Poin bahasan</h4><p>Rentang nilai U tipikal: cair-cair (500–1.500 W/m²·K), uap-cair (1.000–3.000 W/m²·K), gas-cair (30–100 W/m²·K), gas-gas (10–50 W/m²·K); dampak fouling factor R_f terhadap penurunan U bersih.</p>

  <h4>Definisi &amp; notasi</h4><p>A = Q / (U x delta_T_LMTD); pada kurva komposit, luas dijumlahkan per interval entalpi vertikal.</p>

  <h4>Rumus &amp; prosedur</h4><p>Gunakan nilai U konservatif yang sudah memasukkan faktor pengotoran (fouling) agar perkiraan biaya investasi di studi kelayakan tidak meleset terlalu murah.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk memindahkan 500 kW pada beda suhu rata-rata 25 K, penukar kalor cair-cair (U = 800 W/m²·K) hanya butuh luas 25 m², sedangkan penukar kalor gas-gas (U = 25 W/m²·K) membutuhkan luas raksasa 800 m². Latihan: hitung rasio luas penukar kalor antara air-air dan gas-air pada beban sama.</p>

  <h4>Batas Cakupan</h4><p>Desain mekanik pelat, baffle, dan getaran tabung penukar kalor dibahas rinci pada Buku 42.</p>

  <h4>Keterkaitan</h4><p>Menentukan alasan teknis mengapa pemulihan panas gas buang sangat mengandalkan desain bersirip (Bab 7 dan 8). Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2–4.</p>

  <h4>Kesalahan umum</h4><p>Memakai harga per m² penukar kalor baja karbon cair-cair untuk mengestimasi harga pemulih panas gas korosif baja tahan karat.</p>

  </details>

  <details>
  <summary><h3>C. Pemanfaatan Multi-Level Utilitas (Uap HP, MP, LP, dan Chiller)</h3></summary>

  <p><strong>Catatan:</strong> Mengoptimalkan pemilihan tingkatan utilitas panas dan dingin menggunakan diagram GCC agar eksergi tidak terbuang sia-sia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menghitung potensi penghematan biaya bahan bakar saat menggeser beban pemanasan ke uap tekanan lebih rendah.</p>

  <h4>Poin bahasan</h4><p>Memaksimalkan penggunaan uap tekanan rendah (LP) daripada tekanan tinggi (HP); penggunaan panas buang bersuhu 100 derajat Celsius daripada uap ketel untuk pemanasan awal; menghindari penggunaan air dingin chiller untuk beban yang sebenarnya cukup memakai menara pendingin.</p>

  <h4>Definisi &amp; notasi</h4><p>Biaya marjinal utilitas selalu meningkat tajam seiring naiknya suhu pemanas atau turunnya suhu pendingin (terutama di bawah suhu bola basah udara).</p>

  <h4>Rumus &amp; prosedur</h4><p>Tandai garis suhu setiap utilitas yang dimiliki pabrik di sepanjang grafik GCC, lalu isi beban proses dari utilitas termurah terlebih dahulu sebelum memakai utilitas termahal.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: memindahkan 1,2 MW beban pemanas dari uap HP 15 bar langsung ke uap LP 3 bar keluaran turbin tekanan balik (back-pressure turbine) memungkinkan pembangkitan listrik tambahan ratusan kilowatt secara hampir gratis. Latihan: identifikasi satu contoh beban di pabrik yang keliru memakai air chiller padahal suhunya di atas 45 derajat Celsius.</p>

  <h4>Batas Cakupan</h4><p>Integrasi jaringan header uap lintas ketel dijelaskan pada Buku 54.</p>

  <h4>Keterkaitan</h4><p>Langsung terkait dengan perancangan posisi sistem kogenerasi CHP di Bab 17 dan 18. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2–4.</p>

  <h4>Kesalahan umum</h4><p>Menggunakan uap bertekanan tinggi lewat katup penurun tekanan (PRV) saat ruang untuk pemanfaatan uap LP lewat turbin tersedia.</p>

  </details>

  <details>
  <summary><h3>D. Penyesuaian Parameter Proses (Process Modifications Plus-Minus Principle)</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan prinsip plus-minus dari Pinch Analysis untuk menggeser suhu atau tekanan proses guna mengurangi beban energi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi kapan perubahan kecil suhu reaktor atau pengeringan justru memotong kebutuhan energi pabrik.</p>

  <h4>Poin bahasan</h4><p>Prinsip Plus-Minus: tingkatkan beban aliran panas atau naikkan suhunya di atas Pinch; kurangi beban aliran dingin di atas Pinch; lakukan sebaliknya di bawah titik Pinch (turunkan beban panas atau tambah beban dingin di bawah Pinch).</p>

  <h4>Definisi &amp; notasi</h4><p>Perubahan parameter proses harus selalu tetap menjaga mutu produk, rendemen reaksi, dan batas keselamatan kerja.</p>

  <h4>Rumus &amp; prosedur</h4><p>Tinjau aliran yang paling dekat dengan titik Pinch bersama tim rekayasa proses: apakah suhu masuk pengering atau kondensor dapat digeser 5–10 derajat Celsius secara aman?</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan tekanan kolom distilasi sedikit menurunkan suhu didih reboiler sehingga suhu kebutuhannya turun di bawah tingkat uap LP yang tersedia melimpah. Latihan: tentukan arah perubahan yang menguntungkan bagi aliran dingin di atas titik Pinch menurut prinsip plus-minus.</p>

  <h4>Batas Cakupan</h4><p>Validasi kinetika reaksi kimia atau spesifikasi pengeringan produk berada di luar cakupan Buku 60.</p>

  <h4>Keterkaitan</h4><p>Melengkapi modifikasi peralatan pada Bab 7 hingga Bab 13. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2–4.</p>

  <h4>Kesalahan umum</h4><p>Menaikkan suhu air pendingin keluar kondensor tanpa mengecek dampaknya terhadap kenaikan beban listrik kompresor chiller.</p>

  </details>

  <details>
  <summary><h3>E. Pengantar Integrasi Proses Batch dan Time-Slice Model</h3></summary>

  <p><strong>Catatan:</strong> Menangani tantangan operasional ketika aliran panas dan dingin pabrik tidak berjalan bersamaan waktunya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami konsep jendela waktu (time intervals) dan peran penyimpanan termal untuk pabrik batch.</p>

  <h4>Poin bahasan</h4><p>Pemisahan siklus 24 jam menjadi beberapa interval waktu konstan (time-slice); perbedaan pemulihan langsung (direct heat exchange) saat aliran serempak terhadap pemulihan tak langsung (indirect) lewat tangki air panas terisolasi.</p>

  <h4>Definisi &amp; notasi</h4><p>Time-Average Model (TAM) meratakan beban energi seluruh siklus sehingga sering melebih-lebihkan potensi; Time-Slice Model (TSM) lebih akurat dan realistis.</p>

  <h4>Rumus &amp; prosedur</h4><p>Hitung potensi pemulihan panas pada masing-masing time-slice terlebih dahulu; sisa energi yang tak terpakai di satu jam dapat disimpan ke tangki TES untuk dipakai pada jam berikutnya.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pada industri pencelupan tekstil, air buangan celup 90 derajat Celsius dilepas saat menit ke-45 sementara pengisian air hangat batch baru terjadi di menit ke-10; tangki buffer air panas 50 m³ berisolasi memungkinkan pemulihan lebih dari 65% energi panas tersebut. Latihan: bagi satu siklus harian 3 shift pabrik pangan menjadi 3 time-slice sederhana.</p>

  <h4>Batas Cakupan</h4><p>Optimasi penjadwalan batch otomatis menggunakan pemrograman bilangan bulat campuran berada di luar cakupan pengantar ini.</p>

  <h4>Keterkaitan</h4><p>Menjawab tantangan profil batch yang dicatat pada Bab 2.D. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2–4.</p>

  <h4>Kesalahan umum</h4><p>Menjumlahkan potensi pemulihan panas seluruh pabrik batch tanpa memeriksa apakah kedua aliran pernah hidup di jam yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Batas Praktis: Kapan Analisis Sederhana Sudah Cukup?</h3></summary>

  <p><strong>Catatan:</strong> Memberikan panduan pragmatis agar insinyur pabrik tidak lumpuh analisis saat menghadapi peluang pemulihan panas yang jelas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat membedakan kasus aliran tunggal yang cukup memakai hitungan cepat dari proyek terintegrasi yang memang menuntut studi Pinch penuh.</p>

  <h4>Poin bahasan</h4><p>Untuk sumber tunggal terisolasi (misal economizer ketel, recuperator tungku, atau heat pump air panas tunggal), hitungan entalpi langsung dan efektivitas penukar kalor sudah memadai; untuk pabrik multi-unit dengan banyak penukar kalor saling terhubung, wajib jalankan Pinch Analysis penuh.</p>

  <h4>Definisi &amp; notasi</h4><p>Efektivitas analisis ditentukan oleh akurasi data lapangan dan kecepatan eksekusi proyek yang nyata.</p>

  <h4>Rumus &amp; prosedur</h4><p>Gunakan rule of thumb: bila hanya ada 1 sumber dan 1 penerima tanpa interaksi jaringan lain, hitung langsung LMTD dan payback; bila ada lebih dari 3 aliran saling silang, susun Problem Table.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasangan economizer tunggal pada gas buang ketel 10 ton/jam tidak memerlukan analisis Pinch seluruh pabrik selama suhu air umpan jelas jauh di bawah titik embun gas buang. Latihan: klasifikasikan empat skenario pabrik apakah cukup dihitung langsung atau butuh Problem Table.</p>

  <h4>Batas Cakupan</h4><p>Keputusan akhir investasi tetap wajib melalui verifikasi keselamatan dan kajian finansial pada Bab 20.</p>

  <h4>Keterkaitan</h4><p>Menutup bagian pengantar Pinch Analysis sebelum masuk ke ragam teknologi penukar kalor pemulih panas (Bab 7–13). Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 2–4.</p>

  <h4>Kesalahan umum</h4><p>Menunda perbaikan kebocoran pipa atau pemasangan economizer sederhana selama berbulan-bulan demi menunggu penyelesaian model Pinch sempurna.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Economizer dan Pemanas Awal Air Umpan (Feedwater Preheating)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah pemanfaatan gas buang bersuhu rendah-sedang (150–350 derajat Celsius) untuk memanaskan air umpan ketel atau air proses guna memangkas bahan bakar langsung.</p>

  <details>
  <summary><h3>A. Prinsip Kerja Economizer Konvensional vs Condensing</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan pemulihan panas sensibel di atas titik embun terhadap penangkapan panas laten uap air pada gas buang bersih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis economizer berdasarkan jenis bahan bakar (gas alam vs batu bara/minyak) dan suhu air masuk.</p>

  <h4>Poin bahasan</h4><p>Aturan praktis penghematan bahan bakar: setiap penurunan suhu gas buang sekitar 20–22 derajat Celsius (40 derajat Fahrenheit) atau kenaikan suhu air umpan sekitar 6 derajat Celsius meningkatkan efisiensi ketel sekitar 1%; perbedaan konstruksi baja karbon (non-condensing) vs baja tahan karat 316L (condensing).</p>

  <h4>Definisi &amp; notasi</h4><p>Economizer non-condensing wajib menjaga suhu permukaan tabung di atas titik embun air (dan titik embun asam jika ada sulfur); tipe condensing sengaja mendinginkan gas di bawah 55 derajat Celsius untuk mengembunkan uap air.</p>

  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio kapasitas panas aliran: bila air umpan sudah sangat panas dari deaerator (misal 105 derajat Celsius), periksa apakah suhu air masih cukup rendah untuk menurunkan suhu gas buang secara bermakna.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: ketel berbahan bakar gas alam dengan gas buang 220 derajat Celsius memasang economizer untuk mendinginkan gas menjadi 140 derajat Celsius (turun 80 derajat Celsius), menghasilkan peningkatan efisiensi termal sekitar 3,6% hingga 4,0%. Latihan: hitung penghematan gas tahunan untuk ketel 20 ton/jam yang beroperasi 7.000 jam/tahun.</p>

  <h4>Batas Cakupan</h4><p>Desain tebal tabung bertekanan dan katup pengaman economizer mengikuti ASME Section I dan dibahas lebih rinci pada Buku 36.</p>

  <h4>Keterkaitan</h4><p>Menjadi aplikasi paling umum dari hierarki Tingkat 2 pada Bab 1.B. Sumber: U.S. DOE (2011), DOE/GO-102011-3431; Johnson et al. (2008).</p>

  <h4>Kesalahan umum</h4><p>Memasang condensing economizer pada ketel berbahan bakar minyak berat tinggi sulfur yang langsung merusak permukaan tabung akibat kondensat asam sulfat pekat.</p>

  </details>

  <details>
  <summary><h3>B. Bahaya Titik Embun Asam dan Pencegahan Korosi Dingin</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji mekanisme kondensasi uap asam sulfat dan strategi mempertahankan suhu logam minimum (minimum tube wall temperature).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat menentukan suhu batas bawah gas buang keluar dan merancang bypass atau resirkulasi air panas saat start-up.</p>

  <h4>Poin bahasan</h4><p>Hubungan kandungan sulfur bahan bakar terhadap titik embun asam (gas alam di bawah 60 derajat Celsius, solar rendah sulfur 90–120 derajat Celsius, minyak bakar berat/batu bara 130–160 derajat Celsius); risiko korosi cepat di ujung masuk air dingin (cold-end corrosion).</p>

  <h4>Definisi &amp; notasi</h4><p>Suhu permukaan dinding logam tabung kira-kira mendekati suhu air di dalamnya (bukan suhu gas di luarnya!) karena koefisien perpindahan panas air jauh lebih tinggi daripada gas.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pasang katup pencampur resirkulasi otomatis (three-way mixing valve) atau pemanas awal air masuk apabila suhu air umpan berpotensi jatuh di bawah batas aman selama kondisi beban rendah.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: ketel batu bara memiliki gas buang 190 derajat Celsius tetapi air umpan masuk hanya 60 derajat Celsius; meskipun suhu gas masih aman, permukaan dinding luar tabung mendingin hingga sekitar 70 derajat Celsius sehingga asam sulfat mengembun hebat di baris pertama tabung. Latihan: tentukan batas suhu air masuk aman bagi economizer berbahan bakar minyak residu.</p>

  <h4>Batas Cakupan</h4><p>Pengukuran titik embun asam eksak di cerobong memakai instrumen portabel khusus.</p>

  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pemilihan material tahan korosi pada Bab 11. Sumber: U.S. DOE (2011), DOE/GO-102011-3431; Johnson et al. (2008).</p>

  <h4>Kesalahan umum</h4><p>Menganggap selama suhu gas buang keluar economizer masih di atas 140 derajat Celsius maka tabung di dalamnya pasti bebas dari korosi asam dingin.</p>

  </details>

  <details>
  <summary><h3>C. Pencegahan Pendidihan di Dalam Economizer (Steaming Economizer)</h3></summary>

  <p><strong>Catatan:</strong> Mengatasi bahaya uap lokal dan pukulan air (water hammer) ketika beban ketel mendadak turun atau gas buang terlalu panas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu mengenali kondisi pemicu steaming dan memasang jalur bypass sisi gas atau sirkulasi proteksi.</p>

  <h4>Poin bahasan</h4><p>Batas aman pendekatan suhu air keluar economizer terhadap suhu jenuh drum ketel (minimal 10–15 derajat Celsius di bawah T_sat); risiko vapor lock dan water hammer merusak sambungan pipa; pemasangan pipa resirkulasi menuju drum saat start-up.</p>

  <h4>Definisi &amp; notasi</h4><p>Margin subcooling = T_sat(P_drum) - T_air_keluar_economizer.</p>

  <h4>Rumus &amp; prosedur</h4><p>Verifikasi pada skenario terburuk (aliran air umpan sesaat berhenti saat pompa dimatikan atau katup umpan tertutup penuh) apakah ada peredam gas buang (gas bypass damper) atau jalur aliran resirkulasi.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ketel 10 barg (suhu jenuh 184 derajat Celsius), suhu air keluar economizer wajib dijaga maksimal sekitar 165–170 derajat Celsius agar saat katup pengatur umpan menutup sementara, air diam di dalam koil tidak langsung berubah menjadi uap. Latihan: hitung margin subcooling untuk ketel 25 barg dengan air keluar economizer 195 derajat Celsius.</p>

  <h4>Batas Cakupan</h4><p>Perancangan detail katup pelepas tekanan termal economizer mengacu pada kode ASME Section I.</p>

  <h4>Keterkaitan</h4><p>Terhubung dengan kontrol keselamatan ketel dan keandalan pipa umpan (Buku 36 dan Buku 54). Sumber: U.S. DOE (2011), DOE/GO-102011-3431; Johnson et al. (2008).</p>

  <h4>Kesalahan umum</h4><p>Mematikan aliran air umpan melewati economizer sementara gas buang panas masih mengalir penuh menembus tabung tanpa damper bypass.</p>

  </details>

  <details>
  <summary><h3>D. Pengelolaan Debu, Jelaga, dan Sootblowing pada Sisi Gas</h3></summary>

  <p><strong>Catatan:</strong> Menjaga koefisien perpindahan panas economizer tetap optimal pada bahan bakar padat dan minyak residu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat memilih konfigurasi sirip (plain vs serrated vs bare tube) dan menjadwalkan pembersihan jelaga.</p>

  <h4>Poin bahasan</h4><p>Kepadatan sirip aman: bahan bakar gas (6–8 sirip/inci), solar/minyak ringan (3–5 sirip/inci), batu bara/biomassa (pipe polos atau 1–2 sirip lebar); pembersihan mekanis (sootblower uap/udara, acoustic horn, atau rapper) untuk mencegah jembatan debu.</p>

  <h4>Definisi &amp; notasi</h4><p>Kenaikan penurunan tekanan sisi gas (delta P_gas) dan naiknya suhu gas keluar merupakan dua indikator utama penumpukan jelaga.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pantau selisih suhu gas masuk-keluar serta delta P sisi gas setiap minggu; jadwalkan siklus sootblowing sebelum efisiensi perpindahan panas jatuh lebih dari 5%.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik kelapa sawit memasang economizer bersirip terlalu rapat pada ketel fiber-shell sehingga abu terbang menyumbat sela sirip dalam tiga minggu; menggantinya dengan susunan pipa polos berjarak lebar (staggered) menghilangkan masalah penyumbatan. Latihan: tentukan jenis permukaan perpindahan panas dan sistem pembersih bagi ketel berbahan bakar biomassa sekam padi.</p>

  <h4>Batas Cakupan</h4><p>Rancangan mekanik lance sootblower uap tekanan tinggi berada di luar cakupan pengantar ini.</p>

  <h4>Keterkaitan</h4><p>Berhubungan erat dengan evaluasi hambatan kipas ID pada Bab 2.F. Sumber: U.S. DOE (2011), DOE/GO-102011-3431; Johnson et al. (2008).</p>

  <h4>Kesalahan umum</h4><p>Mengabaikan pintu inspeksi (access door) yang cukup di sekitar rumah economizer sehingga tim perawatan tidak dapat mencuci timbunan abu saat shutdown.</p>

  </details>

  <details>
  <summary><h3>E. Pemanfaatan Gas Buang untuk Air Panas Proses Non-Ketel</h3></summary>

  <p><strong>Catatan:</strong> Mengalihkan panas gas buang tungku atau oven langsung untuk memanaskan air proses pencucian, tangki bahan kimia, atau air mandi pekerja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu merancang loop pemulihan panas tertutup menggunakan minyak termal atau air bertekanan ketika lokasi beban jauh dari cerobong.</p>

  <h4>Poin bahasan</h4><p>Keunggulan indirect gas-to-water economizer pada pabrik makanan, tekstil, dan logam; penggunaan sirkuit perantara air-glikol bertekanan untuk mencegah pendidihan lokal; integrasi dengan tangki penyimpanan air panas (hot water tank).</p>

  <h4>Definisi &amp; notasi</h4><p>Suhu air keluar maksimum dari penukar kalor non-ketel umumnya dijaga di bawah 85–90 derajat Celsius pada sistem atmosfer agar aman dan bebas kavitasi.</p>

  <h4>Rumus &amp; prosedur</h4><p>Hitung kebutuhan laju alir air proses (Q = m_dot x c_p x delta T) dan periksa keselarasan jadwal operasi antara oven/tungku dengan permintaan air panas proses.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik tekstil menangkap panas gas buang mesin stenter 180 derajat Celsius lewat penukar kalor udara-air untuk memanaskan air segar dari 28 ke 65 derajat Celsius sebelum masuk mesin celup, memangkas konsumsi uap boiler hingga ratusan ton per bulan. Latihan: gambar skema pipa dan katup pengaman untuk loop pemanas air panas tak langsung.</p>

  <h4>Batas Cakupan</h4><p>Pengelolaan kualitas air umpan ketel dan kesadahan air proses dibahas pada Buku 57.</p>

  <h4>Keterkaitan</h4><p>Melengkapi sinergi efisiensi air dan energi pada Bab 19. Sumber: U.S. DOE (2011), DOE/GO-102011-3431; Johnson et al. (2008).</p>

  <h4>Kesalahan umum</h4><p>Menghubungkan air baku berkesadahan tinggi langsung ke penukar kalor gas buang panas tanpa pelunakan sehingga pipa cepat penuh kerak kapur dan retak akibat overheating.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pemanas Awal Udara Bakar: Recuperator dan Regenerator</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknologi pemulihan panas suhu sedang-tinggi (gas buang di atas 538 derajat Celsius menurut DOE/GO-102011-3431) untuk memanaskan udara pembakaran tungku dan kiln.</p>

  <details>
  <summary><h3>A. Penghematan Bahan Bakar dari Pemanasan Awal Udara Bakar</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keuntungan termodinamika mengembalikan panas gas buang kembali ke ruang bakar menggunakan udara pembakaran panas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan persentase penghematan bahan bakar tungku dari suhu gas buang dan suhu udara bakar hasil pemanasan awal.</p>

  <h4>Poin bahasan</h4><p>Pemanasan awal udara bakar mengurangi energi bahan bakar yang dibutuhkan untuk menaikkan suhu udara ke suhu nyala; juga meningkatkan kecepatan pemanasan awal tungku (faster startup); efek samping berupa potensi kenaikan emisi NOx akibat suhu nyala lebih tinggi.</p>

  <h4>Definisi &amp; notasi</h4><p>Fraksi energi udara bakar = (entalpi udara keluar pemanas - entalpi udara ruang) / total panas pembakaran bahan bakar.</p>

  <h4>Rumus &amp; prosedur</h4><p>Gunakan grafik standar U.S. DOE (atau neraca entalpi pembakaran) berdasarkan suhu gas buang dan persentase udara berlebih (excess air) untuk mengestimasi persen penghematan bahan bakar tungku.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: menurut panduan U.S. DOE untuk tungku berbahan bakar gas, memanaskan udara pembakaran hingga 300–400 derajat Celsius memakai gas buang 800 derajat Celsius umumnya mampu memangkas konsumsi bahan bakar tungku sebesar 15% hingga 25%. Latihan: jelaskan mengapa tungku harus dilengkapi burner tahan udara panas saat memasang recuperator.</p>

  <h4>Batas Cakupan</h4><p>Pengendalian pembakaran rendah NOx (low-NOx burner) dan dinamika nyala api dibahas lebih lanjut pada rumpun Motor Bakar dan Pembakaran.</p>

  <h4>Keterkaitan</h4><p>Melengkapi standar evaluasi suhu tinggi U.S. DOE pada Bab 2.C. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery; U.S. DOE (2011).</p>

  <h4>Kesalahan umum</h4><p>Memasang recuperator udara panas pada tungku lama tanpa memeriksa batas suhu maksimum material burner dan pipa udara yang sudah terpasang.</p>

  </details>

  <details>
  <summary><h3>B. Recuperator Logam: Konveksi vs Radiasi</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan recuperator tabung/pelat aliran konveksi terhadap recuperator dinding ganda tipe radiasi untuk gas sangat panas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis recuperator sesuai suhu gas buang (sedang vs sangat tinggi) dan kondisi kebersihan gas.</p>

  <h4>Poin bahasan</h4><p>Recuperator radiasi (two concentric cylinders) cocok untuk gas sangat panas 900–1.400 derajat Celsius dan kotor karena jalur gas lurus minim penyumbatan; recuperator konveksi (tube bundle/plate) cocok untuk suhu 400–900 derajat Celsius dengan efisiensi perpindahan panas lebih tinggi.</p>

  <h4>Definisi &amp; notasi</h4><p>Recuperator adalah penukar kalor pertukaran kontinu di mana panas berpindah melintasi dinding pemisah padat tanpa percampuran gas buang dan udara segar.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pastikan udara pendingin (udara bakar) selalu mengalir saat tungku menyala; jika pasokan udara terhenti mendadak akibat trip blower, siapkan damper pengalih gas buang atau injeksi udara pengencer (dilution air) agar logam tidak meleleh.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: tungku pemanas ulang baja (reheat furnace) dengan gas buang 1.050 derajat Celsius memakai recuperator radiasi berlapis baja tahan panas untuk menaikkan udara bakar ke 450 derajat Celsius tanpa risiko tersumbat percikan kerak besi. Latihan: bandingkan keunggulan efisiensi dan ketahanan fouling antara recuperator radiasi dan konveksi.</p>

  <h4>Batas Cakupan</h4><p>Rancangan tegangan termal sambungan ekspansi recuperator berada pada spesialisasi mekanik suhu tinggi (Buku 42).</p>

  <h4>Keterkaitan</h4><p>Menghubungkan batas temperatur tinggi pada Bab 2.C dengan manajemen material Bab 11. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery; U.S. DOE (2011).</p>

  <h4>Kesalahan umum</h4><p>Mengoperasikan recuperator konveksi tanpa pengaman suhu tinggi sehingga saat excess air turun, lonjakan suhu gas buang merobek sambungan las tabung.</p>

  </details>

  <details>
  <summary><h3>C. Regenerator Statis dan Pembakar Regeneratif Berpasangan</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan konsep baterai panas keramik/batu tahan api yang menyimpan panas gas buang lalu melepaskannya ke udara masuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami prinsip kerja siklus pengisian-pengosongan (charging-discharging) pada sistem pembakaran regeneratif.</p>

  <h4>Poin bahasan</h4><p>Sistem minimal dua ruang regenerator (batu bata tahan api/honeycomb keramik) dan katup pembalik otomatis; saat ruang A dipanaskan gas buang panas (misal 1.200 derajat Celsius), udara pembakaran dingin ditiupkan melewati ruang B yang panas; siklus berbalik tiap 20–60 detik (atau beberapa menit pada tungku kaca).</p>

  <h4>Definisi &amp; notasi</h4><p>Efektivitas regenerator mampu mencapai 75%–90% karena udara pembakaran dapat dipanaskan mendekati suhu gas buang (jauh melampaui recuperator logam).</p>

  <h4>Rumus &amp; prosedur</h4><p>Evaluasi potensi penghematan ekstrem terhadap kerumitan katup pembalik suhu tinggi, biaya pemeliharaan media keramik, serta kebutuhan ruangan ekstra di kedua sisi tungku.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: menurut U.S. DOE, sistem regenerative burner pada tungku peleburan aluminium atau baja mampu memangkas konsumsi bahan bakar hingga 30%–50% dibanding tungku tanpa pemulihan panas. Latihan: gambar siklus sederhana katup pembalik dua tahap pada pembakar regeneratif.</p>

  <h4>Batas Cakupan</h4><p>Rancangan kimiawi bahan tahan api (refractory) dibahas pada cabang Material dan Metalurgi.</p>

  <h4>Keterkaitan</h4><p>Membandingkan performa suhu sangat tinggi dengan teknologi rotary regenerator (Bab 8.D). Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery; U.S. DOE (2011).</p>

  <h4>Kesalahan umum</h4><p>Menggunakan media bola keramik berpori sempit pada tungku ber-emisi debu logam kental yang menyumbat sela aliran hanya dalam hitungan bulan.</p>

  </details>

  <details>
  <summary><h3>D. Pemanas Awal Udara Berputar (Rotary Air Preheater / Ljungström)</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji keunggulan pemulih panas gas-ke-gas berputar pada ketel skala besar dan risiko kebocoran udara silang (air-to-gas leakage).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi trade-off efisiensi sangat tinggi roda termal terhadap perawatan segel geser radial dan aksial.</p>

  <h4>Poin bahasan</h4><p>Matriks lembaran baja bergelombang berputar lambat (1–3 rpm) melewati dua sektor (gas buang panas dan udara segar); ukuran sangat kompak untuk debit gas sangat besar; masalah klasik kebocoran silang 5%–15% akibat celah segel (seal leakage).</p>

  <h4>Definisi &amp; notasi</h4><p>Rasio kebocoran udara ke gas buang diukur dari kenaikan kadar oksigen (O2%) antara sisi masuk dan sisi keluar air preheater.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pantau perbedaan O2 sebelum dan sesudah roda termal secara rutin; bila kebocoran naik di atas batas desain, konsumsi daya kipas FD dan ID melonjak drastis karena memompa udara berputar-putar.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: unit air preheater putar pada ketel daya 50 MW mengalami keausan segel radial sehingga kebocoran udara melonjak ke 18%; perbaikan penyetelan segel saat overhaul menurunkan konsumsi listrik kipas FD dan ID ratusan kilowatt. Latihan: identifikasi penyebab utama naiknya beda tekanan pada roda regenerator.</p>

  <h4>Batas Cakupan</h4><p>Penggunaan rotary enthalpy wheel untuk HVAC gedung suhu rendah dibahas pada Buku 56.</p>

  <h4>Keterkaitan</h4><p>Melengkapi perbandingan opsi pemulih panas gas-ke-gas di Bab 9. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery; U.S. DOE (2011).</p>

  <h4>Kesalahan umum</h4><p>Membiarkan kecepatan putar roda berhenti saat gas buang masih mengalir sehingga setengah roda memuai panas ekstrem dan melengkung macet (rotor seizure).</p>

  </details>

  <details>
  <summary><h3>E. Pemanas Awal Bahan Baku (Load Preheating) Sebelum Ruang Bakar</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa memanaskan umpan padat atau cair langsung dengan gas buang sering mengungguli pemanasan udara bakar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu mengenali peluang pemanasan awal beban (scrap steel, batu kapur, biji sawit, atau air proses) pada industri kontinu.</p>

  <h4>Poin bahasan</h4><p>Contoh unggulan: scrap preheater pada tungku busur listrik (EAF), cyclone preheater bertingkat pada kiln semen, dan pengering awal serbuk batu bara; tantangan modifikasi mekanis konveyor pada tungku eksisting (retrofit).</p>

  <h4>Definisi &amp; notasi</h4><p>Load preheating memanfaatkan langsung kapasitas panas beban dingin untuk menurunkan energi yang harus disuplai burner utama dan sekaligus meningkatkan throughput produksi.</p>

  <h4>Rumus &amp; prosedur</h4><p>Evaluasi potensi suhu maksimum yang boleh diterima beban sebelum masuk tungku agar tidak terjadi oksidasi prematur, pelelehan dini, atau pelepasan uap beracun.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: industri semen modern menggunakan menara suspension preheater 4–5 tingkat sehingga gas buang kiln 1.000 derajat Celsius langsung memanaskan tepung baku dingin hingga sekitar 800 derajat Celsius sebelum masuk kiln putar, memangkas bahan bakar secara revolusioner. Latihan: beri dua alasan mengapa load preheating sulit diterapkan secara retrofit pada tungku batch kecil.</p>

  <h4>Batas Cakupan</h4><p>Desain mekanik menara siklon semen dibahas secara khusus pada studi kasus Buku 61.</p>

  <h4>Keterkaitan</h4><p>Sejalan dengan prinsip Load Preheating dalam panduan U.S. DOE (2011). Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery; U.S. DOE (2011).</p>

  <h4>Kesalahan umum</h4><p>Memanaskan awal potongan logam bekas ber-lapis cat atau oli memakai gas buang panas tanpa pengendali emisi VOC dan asap hitam.</p>

  </details>

  <details>
  <summary><h3>F. Pengendalian Emisi NOx dan Integrasi Kontrol Burner Udara Panas</h3></summary>

  <p><strong>Catatan:</strong> Menangani konsekuensi kenaikan suhu nyala adiabatik saat udara pembakaran sudah panas lebih dari 300 derajat Celsius.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami kebutuhan penyesuaian kontrol rasio udara-bahan bakar (air-to-fuel ratio) dan teknologi burner rendah NOx.</p>

  <h4>Poin bahasan</h4><p>Kenaikan suhu udara bakar menaikkan suhu api sehingga memicu pembentukan thermal NOx; kewajiban kompensasi densitas udara panas pada sensor aliran udara bakar; solusi staged combustion atau flue gas recirculation (FGR).</p>

  <h4>Definisi &amp; notasi</h4><p>Karena massa jenis udara panas turun drastis, pengendali udara-bahan bakar berbasis volume tanpa kompensasi suhu akan menyebabkan kondisi pembakaran kurang udara (fuel-rich) berbahaya.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pasang sensor oksigen (O2 trim) pada saluran gas buang untuk mengoreksi rasio udara-bahan bakar secara otomatis saat suhu udara hasil recuperator berfluktuasi mengikuti beban tungku.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: saat suhu udara pembakaran naik dari 30 derajat Celsius ke 330 derajat Celsius (suhu absolut naik dua kali lipat), volume aktual untuk massa udara yang sama juga membengkak dua kali lipat. Latihan: jelaskan bahaya keselamatan jika burner hanya mengandalkan tekanan udara dingin saat suhu recuperator melonjak.</p>

  <h4>Batas Cakupan</h4><p>Baku mutu emisi gas buang cerobong mengacu pada regulasi kementerian lingkungan hidup terbaru.</p>

  <h4>Keterkaitan</h4><p>Menutup integrasi pemanas awal udara bakar sebelum beralih ke penukar kalor pasif Bab 9. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery; U.S. DOE (2011).</p>

  <h4>Kesalahan umum</h4><p>Menganggap kenaikan efisiensi pembakaran otomatis menurunkan semua jenis emisi udara tanpa memantau kadar NOx.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Heat Pipe, Run-Around Loop, dan Pemulihan Gas-ke-Gas</h2></summary>

<p><strong>Catatan:</strong> Bab ini fokus pada teknologi pasif dan tak langsung yang sangat andal untuk memindahkan panas antar-saluran gas yang berjauhan atau rentan kebocoran silang.</p>

  <details>
  <summary><h3>A. Prinsip Kerja Heat Pipe dan Thermosyphon Gas-ke-Gas</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan pipa tertutup vakum berisi fluida kerja dua fasa yang memindahkan panas sangat cepat hampir tanpa beda suhu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami mengapa heat pipe tahan kebocoran silang dan sangat cocok bagi gas buang ber-debu atau ber-suhu sedang.</p>

  <h4>Poin bahasan</h4><p>Zona evaporator (bawah, terkena gas panas), zona adiabatik (dinding pemisah kedap), dan zona kondensor (atas, memanaskan udara segar); ketiadaan bagian bergerak (pasif total); isolasi fisik mutlak antara saluran kotor dan saluran bersih; pilihan fluida kerja (air, etanol, toluena, atau logam cair untuk suhu tinggi).</p>

  <h4>Definisi &amp; notasi</h4><p>Konduktivitas termal efektif heat pipe bisa ratusan hingga ribuan kali lebih tinggi dari batang tembaga padat karena mengandalkan panas laten penguapan-kondensasi.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pastikan posisi pemasangan vertikal atau miring minimal 5–10 derajat untuk thermosyphon gravitasi (evaporator wajib selalu lebih rendah dari kondensor agar kondensat turun kembali).</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem pengering teh dan rempah menggunakan heat pipe udara-ke-udara untuk menangkap panas udara lembap buangan 90 derajat Celsius guna memanaskan awal udara segar 28 derajat Celsius tanpa mencampurkan uap lembap kembali ke ruang pengering. Latihan: tentukan tiga keunggulan heat pipe dibanding rotary wheel pada pabrik farmasi steril.</p>

  <h4>Batas Cakupan</h4><p>Perancangan struktur sumbu kapiler (wick) dan batas kering (dry-out limit) dibahas dalam buku perpindahan panas khusus.</p>

  <h4>Keterkaitan</h4><p>Menawarkan alternatif bebas kebocoran silang terhadap rotary air preheater di Bab 8.D. Sumber: U.S. DOE (2011), DOE/GO-102011-3431.</p>

  <h4>Kesalahan umum</h4><p>Memasang heat pipe tipe thermosyphon dalam posisi terbalik (kondensor di bawah) atau datar sempurna sehingga perpindahan panas berhenti total.</p>

  </details>

  <details>
  <summary><h3>B. Run-Around Coil Loop untuk Sumber dan Beban Berjauhan</h3></summary>

  <p><strong>Catatan:</strong> Mengatasi kendala jarak gedung menggunakan dua penukar kalor gas-cair yang dihubungkan pipa cairan perantara berpompa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat merancang konsep sirkuit loop tertutup ketika saluran gas buang tidak mungkin didekatkan ke saluran udara masuk.</p>

  <h4>Poin bahasan</h4><p>Struktur dasar: koil penangkap panas di cerobong, pompa sirkulasi kecil, tangki ekspansi, dan koil pelepas panas di AHU atau pengering gedung seberang; pemakaian campuran air-glikol atau minyak termal; efisiensi termal tipikal 40%–55%.</p>

  <h4>Definisi &amp; notasi</h4><p>Karena ada dua kali perpindahan panas (gas-cair dan cair-gas), efektivitas total run-around loop selalu lebih rendah dari penukar kalor gas-gas langsung.</p>

  <h4>Rumus &amp; prosedur</h4><p>Bandingkan penghematan energi bersih terhadap biaya listrik pompa sirkulasi dan kerugian panas sepanjang pipa penghubung (wajib diisolasi baik).</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: cerobong oven pengering terletak di atap barat sementara ruang masuk udara segar berada 45 meter di sisi timur; run-around loop memakai pipa berisolasi DN50 memindahkan 180 kW panas dengan modal jauh lebih rendah daripada membangun ducting udara raksasa berdiameter 1 meter. Latihan: sebutkan komponen pengaman ekspansi termal wajib pada sirkuit tertutup minyak termal.</p>

  <h4>Batas Cakupan</h4><p>Analisis penurunan tekanan jaringan pipa perantara mengacu pada prinsip dasar mekanika fluida.</p>

  <h4>Keterkaitan</h4><p>Solusi praktis bagi hambatan tata letak retrofit yang diidentifikasi pada Bab 1.E. Sumber: U.S. DOE (2011), DOE/GO-102011-3431.</p>

  <h4>Kesalahan umum</h4><p>Mengabaikan tangki ekspansi dan katup pelepas tekanan pada run-around loop tertutup sehingga pemuaian cairan saat panas memecahkan koil.</p>

  </details>

  <details>
  <summary><h3>C. Plate-Fin dan Shell-and-Tube untuk Gas Buang Bersih</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kepadatan luas perpindahan panas (compactness) penukar kalor pelat tipis terhadap tabung kokoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu memilih konstruksi kompak yang mudah dibongkar-bersihkan sesuai tingkat tekanan dan potensi fouling gas.</p>

  <h4>Poin bahasan</h4><p>Plate heat exchanger las (welded plate) sangat kompak dan tahan suhu hingga beberapa ratus derajat; shell-and-tube mudah dibersihkan secara mekanis namun lebih berat dan mahal; batas tekanan operasi masing-masing tipe.</p>

  <h4>Definisi &amp; notasi</h4><p>Kepadatan luas area (m²/m³) pada plate heat exchanger mencapai 3–5 kali lebih besar dibanding shell-and-tube konvensional.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pastikan sistem pelat yang digunakan untuk gas buang bersuhu tinggi memakai tipe las penuh (fully welded) karena gasket elastomer standar rusak cepat di atas 160–180 derajat Celsius.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik makanan mengganti penukar kalor tubular raksasa dengan unit pelat las kompak untuk menangkap panas dari knalpot generator gas bersih, memangkas bobot rangka penyangga atap lebih dari separuh. Latihan: bandingkan kemudahan pembersihan jelaga antara pelat las sempit dan tabung lurus.</p>

  <h4>Batas Cakupan</h4><p>Metode desain perpindahan panas rinci NTU dan faktor koreksi F LMTD dibahas pada Buku 42.</p>

  <h4>Keterkaitan</h4><p>Menjadi pelengkap alternatif terhadap heat pipe pada Bab 9.A. Sumber: U.S. DOE (2011), DOE/GO-102011-3431.</p>

  <h4>Kesalahan umum</h4><p>Memasang penukar kalor pelat bergasket karet EPDM pada saluran gas buang bersuhu 250 derajat Celsius sehingga gasket langsung meleleh bocor.</p>

  </details>

  <details>
  <summary><h3>D. Pemulihan Panas dari Sistem Ventilasi dan Pengering Industri</h3></summary>

  <p><strong>Catatan:</strong> Menangkap kembali energi udara lembap hangat dari pengering kayu, kertas, tekstil, atau ruang proses berventilasi besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat mengkuantifikasi penghematan energi besar dari menurunkan beban pemanasan udara luar (make-up air) pada mesin pengering.</p>

  <h4>Poin bahasan</h4><p>Penggunaan koil udara-ke-udara untuk memanaskan awal udara segar kering menggunakan udara buang lembap; penangkapan panas laten kondensasi bila udara lembap didinginkan di bawah titik embunnya; kewajiban pemisah serat/lint filter di hulu.</p>

  <h4>Definisi &amp; notasi</h4><p>Laju pemulihan panas udara Q = m_dot_udara x (h_buang_masuk - h_buang_keluar) dengan mempertimbangkan kandungan uap air pada bagan psikrometrik.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pasang saringan serabut kasar yang mudah ditarik bersih setiap shift di depan saluran masuk penukar kalor pengering agar serat kain atau debu kayu tidak menyumbat ruang sempit antar-pelat.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pengering tekstil membuang udara panas 110 derajat Celsius lembap sebesar 4 kg/s; pemulihan panas ke udara masuk 30 derajat Celsius memotong kebutuhan uap koil pemanas sekitar 25%–30% dengan pengembalian modal di bawah 18 bulan. Latihan: hitung pengurangan beban uap harian bila suhu udara masuk naik dari 30 ke 65 derajat Celsius.</p>

  <h4>Batas Cakupan</h4><p>Pengaturan kelembapan ruang ber-AC kantor/gedung komersial dibahas dalam Buku 56.</p>

  <h4>Keterkaitan</h4><p>Menghubungkan pemulihan gas bersih pada industri padat energi di Buku 61. Sumber: U.S. DOE (2011), DOE/GO-102011-3431.</p>

  <h4>Kesalahan umum</h4><p>Mengembalikan udara buang lembap langsung secara resirkulasi berlebih ke ruang pengering tanpa penukar kalor sehingga produk gagal kering akibat udara jenuh air.</p>

  </details>

  <details>
  <summary><h3>E. Pemulihan Panas Cair-ke-Cair: Air Limbah Hangat dan Proses</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan peluang berdaya guna tinggi pada air cucian panas, air celup tekstil, kondensat buangan, dan susu/sirup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat merancang sistem pemulihan energi cair-cair yang tahan terhadap serat, lemak, atau korosi kimia.</p>

  <h4>Poin bahasan</h4><p>Karena koefisien perpindahan panas air sangat tinggi (U mencapai 1.000–2.500 W/m²·K), ukuran alat jauh lebih mungil dan murah dibanding penukar gas-gas; kewajiban screen filter atau rotary brush untuk air limbah berserat; penggunaan penukar kalor spiral atau pelat wide-gap.</p>

  <h4>Definisi &amp; notasi</h4><p>Efektivitas penukar kalor counterflow pelat cair-cair mudah mencapai 75%–85% dengan pendekatan suhu 3–6 derajat Celsius.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pastikan ada katup bypass pembersihan otomatis (back-flush) agar penurunan kinerja akibat penempelan lendir biologis atau serat dapat dikembalikan tanpa membongkar alat.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik pencucian tekstil mengalirkan 15 m³/jam air limbah celup 75 derajat Celsius melewati penukar kalor pelat celah lebar (wide-gap) untuk memanaskan air bersih 28 derajat Celsius menjadi 62 derajat Celsius, menyelamatkan hampir 590 kW panas bersih. Latihan: hitung penghematan gas boiler per hari jika operasi berlangsung 16 jam.</p>

  <h4>Batas Cakupan</h4><p>Aspek pengolahan kimia air limbah setelah didinginkan dibahas dalam Buku 57 dan Bidang 09.</p>

  <h4>Keterkaitan</h4><p>Sinergi langsung dengan pendinginan efluen termal pada Buku 57 (Bab 16.E). Sumber: U.S. DOE (2011), DOE/GO-102011-3431.</p>

  <h4>Kesalahan umum</h4><p>Memasang penukar kalor pelat ber-celah sempit standar pada air limbah ber-serat tanpa saringan awal sehingga tersumbat permanen dalam satu hari.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Heat Recovery Steam Generator (HRSG) dan Waste Heat Boiler — Pengantar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan prinsip integrasi Waste Heat Boiler (WHB) dan HRSG untuk mengubah gas buang bersuhu sedang-tinggi menjadi uap proses tanpa membakar bahan bakar tambahan.</p>

  <details>
  <summary><h3>A. Peran Waste Heat Boiler (WHB) vs Ketel Konvensional</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan dinamika operasi ketel yang bergantung penuh pada panas buang proses terhadap ketel berbahan bakar langsung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan memproduksi uap dari panas buang lebih menguntungkan dibanding memakainya untuk pemanasan awal udara.</p>

  <h4>Poin bahasan</h4><p>WHB menangkap gas buang dari tungku, kiln semen, turbin gas, atau knalpot mesin diesel (suhu ideal di atas 300–400 derajat Celsius); keunggulan fleksibilitas uap yang dapat disalurkan jauh ke seluruh pabrik; kelemahan ketergantungan mutlak pada jadwal operasi mesin hulu.</p>

  <h4>Definisi &amp; notasi</h4><p>Kapasitas uap WHB m_uap = [m_gas x c_p_gas x (T_gas_in - T_gas_out)] / (h_uap - h_feedwater).</p>

  <h4>Rumus &amp; prosedur</h4><p>Pastikan pabrik tetap memiliki kapasitas ketel konvensional cadangan atau sistem pembakaran tambahan (duct burner) apabila uap proses mutlak tidak boleh terhenti saat tungku utama mati.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: knalpot mesin gas 2 MW melepaskan gas buang 420 derajat Celsius sebesar 3,2 kg/s; mendinginkannya hingga 170 derajat Celsius di WHB menghasilkan sekitar 860 kW panas atau sekitar 1,2 ton/jam uap jenuh 8 barg secara gratis. Latihan: hitung kapasitas uap WHB bila suhu gas masuk naik menjadi 480 derajat Celsius.</p>

  <h4>Batas Cakupan</h4><p>Perancangan detail sirkulasi tabung air, drum, dan struktur internal HRSG dibahas secara khusus pada Buku 36.</p>

  <h4>Keterkaitan</h4><p>Menjembatani sumber panas suhu sedang-tinggi (Bab 2.C) dengan integrasi header uap pabrik (Buku 54). Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery, DOI: https://doi.org/10.2172/1218716.</p>

  <h4>Kesalahan umum</h4><p>Memensiunkan seluruh ketel berbahan bakar lama setelah memasang WHB tanpa menyadari mesin utama harus berhenti pemeliharaan rutin tiap bulan.</p>

  </details>

  <details>
  <summary><h3>B. Profil Suhu Pinch Point dan Approach Point pada HRSG</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan konsep perbedaan suhu kritis di dalam HRSG yang membatasi laju produksi uap dari aliran gas buang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu membaca diagram T-Q sederhana HRSG dan membedakan pinch point dari approach point.</p>

  <h4>Poin bahasan</h4><p>Pinch point = selisih suhu gas buang keluar evaporator terhadap suhu jenuh uap drum (lazim 8–15 K); approach point = selisih suhu jenuh uap drum terhadap suhu air keluar ekonomizer (lazim 5–12 K); memperkecil pinch point menaikkan produksi uap tetapi melonjakkan biaya luas tabung.</p>

  <h4>Definisi &amp; notasi</h4><p>Diagram T-Q memplot suhu gas buang menurun dari kiri ke kanan di atas kurva air-uap yang naik (ekonomizer → evaporator datar → superheater).</p>

  <h4>Rumus &amp; prosedur</h4><p>Cek kesesuaian target tekanan uap: semakin tinggi tekanan uap yang diminta, semakin tinggi suhu jenuh drum sehingga semakin sedikit panas gas buang yang bisa diserap sebelum terhalang titik pinch.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: gas buang turbin gas 500 derajat Celsius memasok HRSG tekanan 10 bar (T_sat 184 derajat Celsius) menghasilkan uap jauh lebih banyak dan suhu cerobong lebih dingin dibanding bila dipaksa memproduksi uap 40 bar (T_sat 252 derajat Celsius). Latihan: gambarkan sketsa kurva T-Q satu tingkat tekanan untuk HRSG sederhana.</p>

  <h4>Batas Cakupan</h4><p>Desain HRSG dua dan tiga tingkat tekanan (dual/triple pressure) dibahas rinci pada Buku 36.</p>

  <h4>Keterkaitan</h4><p>Mengaplikasikan kembali konsep Pinch Analysis dari Bab 4 ke dalam peralatan pembangkit uap. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery, DOI: https://doi.org/10.2172/1218716.</p>

  <h4>Kesalahan umum</h4><p>Menetapkan tekanan uap WHB setinggi mungkin tanpa menyadari suhu gas buang yang keluar cerobong tetap terlalu panas dan terbuang percuma.</p>

  </details>

  <details>
  <summary><h3>C. Tipe Pipa Api (Firetube) vs Pipa Air (Watertube) untuk WHB</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kecocokan mekanis WHB pipa api dan pipa air berdasarkan tekanan uap, kotoran gas, dan kemudahan perawatan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat memilih konfigurasi WHB yang tepat pada tahap spesifikasi awal.</p>

  <h4>Poin bahasan</h4><p>Firetube WHB (gas panas mengalir dalam tabung, air di luar): ekonomis, kompak, cocok untuk tekanan rendah-sedang (di bawah 15–20 bar) dan gas bersih; Watertube WHB (air dalam tabung, gas di luar): wajib untuk tekanan tinggi, laju alir gas sangat besar, atau bila gas memerlukan ruang pembersih sootblower.</p>

  <h4>Definisi &amp; notasi</h4><p>Pemasangan WHB gas kotor menuntut akses pembersihan mudah dan tabung berjarak lebar guna mencegah erosi abu serta jembatan kerak.</p>

  <h4>Rumus &amp; prosedur</h4><p>Periksa pula kebutuhan kualitas air umpan: sesuai standar ASME CRTD-34 (Buku 57), WHB dan HRSG sangat rentan deposit lokal sehingga sering menuntut air umpan demineralisasi ber-kualitas tinggi.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik kimia memanfaatkan gas buang reaktor bersih 450 derajat Celsius untuk memproduksi uap jenuh 10 bar sehingga memilih Firetube WHB berbiaya modal lebih hemat. Sebaliknya, pabrik semen memilih Watertube WHB karena debit gas kiln sangat masif dan berdebu abrasif. Latihan: susun tabel perbandingan 4 kriteria antara WHB firetube dan watertube.</p>

  <h4>Batas Cakupan</h4><p>Aturan ketebalan dinding logam bertekanan mengikuti ASME Section I.</p>

  <h4>Keterkaitan</h4><p>Menghubungkan syarat kualitas air umpan Buku 57 (Bab 6.F) dengan operasi aman HRSG. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery, DOI: https://doi.org/10.2172/1218716.</p>

  <h4>Kesalahan umum</h4><p>Memasang WHB kualitas air rendah tanpa pemantauan oksigen dan pH ketat sehingga pipa ekonomizer rusak cepat akibat FAC (Flow Accelerated Corrosion).</p>

  </details>

  <details>
  <summary><h3>D. Opsi Pembakaran Tambahan (Supplementary Firing / Duct Burner)</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan fleksibilitas menambah bahan bakar di saluran gas buang turbin gas untuk mengejar beban puncak uap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami mengapa duct burner pada gas buang turbin sangat efisien (efisiensi marjinal di atas 85%–90%).</p>

  <h4>Poin bahasan</h4><p>Gas buang turbin gas masih mengandung kadar oksigen tinggi (13%–15% O2) sehingga mampu langsung mendukung pembakaran gas alam tambahan tanpa kipas udara bakar baru; kemampuan merespons lonjakan permintaan uap pabrik dengan cepat.</p>

  <h4>Definisi &amp; notasi</h4><p>Efisiensi marjinal pembakaran tambahan = tambahan energi uap / tambahan energi bahan bakar duct burner.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pastikan suhu gas masuk baris tabung pertama setelah duct burner tidak melampaui batas ketahanan panas material baja maupun lapisan isolasi dinding saluran.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik kertas mengoperasikan turbin gas CHP dengan uap dasar 18 ton/jam dari panas buang; saat mesin pengering ekstra aktif menuntut 25 ton/jam, duct burner menyala memasok 7 ton/jam tambahan tanpa menyalakan ketel cadangan terpisah. Latihan: sebutkan satu kerugian efisiensi jika duct burner dinyalakan terus-menerus pada beban tinggi.</p>

  <h4>Batas Cakupan</h4><p>Desain stabilitas nyala duct burner di dalam aliran gas cepat berada di luar cakupan pengantar ini.</p>

  <h4>Keterkaitan</h4><p>Menjadi fitur pelengkap penting pada sistem kogenerasi turbin gas di Bab 15. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery, DOI: https://doi.org/10.2172/1218716.</p>

  <h4>Kesalahan umum</h4><p>Menghidupkan duct burner terus-menerus tanpa meninjau biaya tarif gas terhadap efisiensi ketel bantu.</p>

  </details>

  <details>
  <summary><h3>E. Pengendalian Kapasitas, Damper Bypass, dan Keselamatan WHB</h3></summary>

  <p><strong>Catatan:</strong> Menyusun mekanisme pengamanan ketika terjadi gangguan air umpan atau trip beban uap sementara sumber gas buang masih panas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu memetakan kebutuhan diverter damper dan interlock keselamatan dasar bagi instalasi WHB.</p>

  <h4>Poin bahasan</h4><p>Diverter damper tiga arah (mengarahkan gas buang langsung ke cerobong bypass saat WHB dirawat atau trip level rendah); bahaya kebocoran damper yang tetap mengalirkan panas ke WHB kering; pentingnya interlock katup uap dan pompa umpan.</p>

  <h4>Definisi &amp; notasi</h4><p>Kondisi kering (dry running) adalah mengalirnya gas panas melewati tabung WHB saat tidak ada air di dalamnya yang dapat melunakkan dan melengkungkan pipa.</p>

  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa sistem seal air damper bypass bekerja optimal agar teknisi yang masuk ke dalam rumah WHB saat pemeliharaan aman dari suhu dan gas beracun.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: kilang kecil memasang diverter damper dengan kipas udara perapat (seal air fan) sehingga meskipun turbin gas beroperasi penuh, tim pemeliharaan dapat menginspeksi dan membersihkan WHB dengan aman. Latihan: identifikasi tiga kondisi interlock otomatis yang wajib menutup aliran gas ke WHB.</p>

  <h4>Batas Cakupan</h4><p>Sistem keselamatan tekanan berlebih katup pengaman (PSV) merujuk pada kode ASME dan regulasi K3 lokal.</p>

  <h4>Keterkaitan</h4><p>Melengkapi aspek operasional aman sebelum masuk ke tantangan korosi dan fouling Bab 11. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery, DOI: https://doi.org/10.2172/1218716.</p>

  <h4>Kesalahan umum</h4><p>Menghemat biaya modal dengan menghapus cerobong bypass dan damper sehingga setiap kerusakan kecil di WHB memaksa penghentian total produksi tungku atau turbin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kendala Lapangan: Korosi, Fouling, dan Batas Material</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara realistis empat penyebab utama kegagalan dini proyek pemulihan panas di lapangan agar umur investasi benar-benar tercapai sesuai studi kelayakan.</p>

  <details>
  <summary><h3>A. Korosi Suhu Rendah (Asam) vs Korosi Suhu Tinggi (Oksidasi)</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan mekanisme kerusakan dinding logam di ujung dingin (acid dew point) dari kerusakan panas ekstrem di ujung masuk gas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis baja karbon, baja tahan karat, atau paduan kromium-nikel sesuai peta suhu lokal.</p>

  <h4>Poin bahasan</h4><p>Korosi suhu rendah akibat H2SO4, HCl, atau HNO3 yang mengembun; korosi suhu tinggi akibat oksidasi, karburisasi, dan serangan vanadyl/natrium sulfat pada minyak bakar berat; ambang batas suhu aman baja karbon polos (lazim maksimal 400–450 derajat Celsius di udara/gas).</p>

  <h4>Definisi &amp; notasi</h4><p>Baja tahan panas (seperti SS310 atau paduan Inconel) diperlukan pada gas buang di atas 750–850 derajat Celsius.</p>

  <h4>Rumus &amp; prosedur</h4><p>Petakan profil suhu dinding tabung terpanas dan terdingin pada setiap zona penukar kalor; jangan hanya melihat suhu rata-rata gas di tengah saluran.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: recuperator baja karbon polos di pabrik kaca cepat teroksidasi keropos dalam 10 bulan akibat gas buang 950 derajat Celsius; penggantian zona masuk ke paduan tahan panas memperbaiki umur pakai melampaui 5 tahun. Latihan: sebutkan dua bahan baku industri yang menghasilkan gas buang ber-klorida tinggi korosif.</p>

  <h4>Batas Cakupan</h4><p>Uji metalografi mikrostruktur kegagalan logam merujuk pada cabang Material dan Metalurgi.</p>

  <h4>Keterkaitan</h4><p>Menjadi kunci keberhasilan desain economizer Bab 7 dan recuperator Bab 8. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery.</p>

  <h4>Kesalahan umum</h4><p>Menggunakan baja tahan karat seri 304 untuk aliran kondensat asam tinggi klorida yang sangat rentan terhadap retak korosi tegangan (stress corrosion cracking).</p>

  </details>

  <details>
  <summary><h3>B. Erosi Partikulat Abrasif dan Fouling Debu Berat</h3></summary>

  <p><strong>Catatan:</strong> Menangani dampak kecepatan gas tinggi yang membawa abu terbang, pasir silika, atau serbuk semen menabrak dinding tabung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menetapkan batas kecepatan gas maksimum dan fitur pelindung fisik (baffle, sacrificial shield) di zona rawan.</p>

  <h4>Poin bahasan</h4><p>Laju erosi logam berbanding lurus kira-kira dengan pangkat 2,5 hingga 3 dari kecepatan gas (v³); efek penyempitan jalur akibat penumpukan debu yang mempercepat erosi lokal di celah tersisa; penggunaan perisai korbankan (wear shield) di baris tabung pertama.</p>

  <h4>Definisi &amp; notasi</h4><p>Kecepatan gas maksimum pada aliran ber-debu berat lazim dibatasi di kisaran 8–12 m/s (jauh lebih lambat dibanding gas bersih yang bisa 20–25 m/s).</p>

  <h4>Rumus &amp; prosedur</h4><p>Cek keseragaman aliran gas masuk (pemasangan turning vane) karena pusaran kecepatan tinggi di sudut belokan selalu menyebabkan kebocoran erosi terlokalisasi.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pada WHB biomassa, satu baris tabung terdepan bocor tererosi hanya dalam 8 bulan akibat belokan tajam ducting; pemasangan deflector vane dan pelindung setengah pipa stainless steel memperpanjang usia tabung lebih dari 4 kali lipat. Latihan: hitung dampak kenaikan laju erosi jika kecepatan gas naik 30%.</p>

  <h4>Batas Cakupan</h4><p>Analisis CFD lintasan partikel abrasif berada di luar cakupan pengantar ini.</p>

  <h4>Keterkaitan</h4><p>Mempengaruhi pemilihan jarak tabung dan pembersih pada Bab 7.D. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery.</p>

  <h4>Kesalahan umum</h4><p>Memperkecil ukuran penampang ducting demi menghemat harga pelat baja yang memicu kecepatan gas melonjak ke zona erosi cepat.</p>

  </details>

  <details>
  <summary><h3>C. Fouling Organik, Jelaga, dan Pengurangan Kinerja Termal</h3></summary>

  <p><strong>Catatan:</strong> Mengkuantifikasi penurunan penghematan energi akibat lapisan kotoran isolatif serta menyusun jadwal pembersihan preventif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat memantau faktor pengotoran (fouling trend) untuk menentukan waktu pembersihan ekonomis.</p>

  <h4>Poin bahasan</h4><p>Kondensasi minyak, tar, dan lemak dari oven pengering atau knalpot mesin; sifat lengket yang menangkap debu membentuk kerak tebal; pelacakan penurunan efektivitas penukar kalor secara berkala dari perbandingan delta T aktual terhadap kondisi bersih awal.</p>

  <h4>Definisi &amp; notasi</h4><p>Efektivitas aktual epsilon = (T_gas_in - T_gas_out) / (T_gas_in - T_air_in) dipakai sebagai indeks cepat kebersihan alat.</p>

  <h4>Rumus &amp; prosedur</h4><p>Siapkan sistem pencucian dengan akses buka cepat (removable drawer) atau nozzle pencuci air/uap terpasang permanen pada unit yang beroperasi dengan gas ber-minyak.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: efektivitas penukar kalor udara-ke-udara turun dari 65% menjadi 38% setelah 4 bulan operasi akibat uap minyak lengket; menerapkan jadwal pencucian deterjen basa setiap 6 minggu memulihkan efisiensi ke 63% secara stabil. Latihan: buat log tren bulanan efektivitas untuk satu unit pemulih panas gas buang.</p>

  <h4>Batas Cakupan</h4><p>Pembuangan air bekas pencucian jelaga ber-minyak wajib mengikuti prosedur pengelolaan limbah di Buku 57.</p>

  <h4>Keterkaitan</h4><p>Menjaga angka penghematan aktual agar tetap mendekati target studi kelayakan Bab 20. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery.</p>

  <h4>Kesalahan umum</h4><p>Membiarkan fouling menumpuk setahun penuh hingga kipas ID kehabisan tekanan dan produksi tungku utama terhambat.</p>

  </details>

  <details>
  <summary><h3>D. Ekspansi Termal, Tegangan Pipa, dan Pengelasan Sambungan</h3></summary>

  <p><strong>Catatan:</strong> Mencegah retak lelah termal (thermal fatigue) akibat siklus hidup-mati (start-stop) tungku atau turbin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami kebutuhan expansion joint, dudukan geser (sliding support), dan pemanasan bertahap saat start-up.</p>

  <h4>Poin bahasan</h4><p>Perbedaan pemuaian logam antara sisi gas panas dan kerangka luar dingin; bahaya mengunci mati kedua ujung tabung/saluran tanpa ruang muai; siklus kejut termal (thermal shock) akibat aliran air dingin masuk mendadak ke tabung panas.</p>

  <h4>Definisi &amp; notasi</h4><p>Pertambahan panjang delta_L = alpha x L x delta_T, dengan alpha koefisien muai termal baja (sekitar 12 x 10⁻⁶ /K untuk baja karbon).</p>

  <h4>Rumus &amp; prosedur</h4><p>Periksa ruang bebas gerak ekspansi pada setiap penopang saluran dan pastikan ramp-rate pemanasan awal mengikuti batas maksimum pabrikan.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: saluran gas buang baja sepanjang 12 meter yang mengalami perubahan suhu 400 derajat Celsius akan memanjang hampir 58 mm (hampir 6 cm); tanpa expansion joint, gaya tekan pemuaian merobek sambungan flens dan rumah kipas. Latihan: hitung pemuaian saluran baja tahan karat 304 (alpha = 17 x 10⁻⁶ /K) sepanjang 10 meter untuk delta T 350 K.</p>

  <h4>Batas Cakupan</h4><p>Analisis elemen hingga (FEA) tegangan termal dilakukan oleh insinyur desain mekanik khusus.</p>

  <h4>Keterkaitan</h4><p>Melindungi keandalan jangka panjang instalasi recuperator dan WHB (Bab 8 dan 10). Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery.</p>

  <h4>Kesalahan umum</h4><p>Mengelas mati penyangga saluran gas panas ke kolom baja gedung sehingga pemuaian merusak beton atau membengkokkan struktur atap.</p>

  </details>

  <details>
  <summary><h3>E. Integritas Isolasi Termal dan Pencegahan Kehilangan Panas Sekunder</h3></summary>

  <p><strong>Catatan:</strong> Memastikan panas yang berhasil ditangkap tidak terlepas kembali ke udara ruang sepanjang pipa penghubung dan selubung alat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menentukan ketebalan isolasi minimum dan memeriksa titik jembatan termal (thermal bridge).</p>

  <h4>Poin bahasan</h4><p>Pemilihan isolasi rockwool/ceramic fiber tahan suhu tinggi dengan pelapis aluminium/galvanis kedap air; perlindungan permukaan panas di bawah 55–60 derajat Celsius untuk keselamatan sentuh operator; perbaikan isolasi basah atau rusak pasca-servis.</p>

  <h4>Definisi &amp; notasi</h4><p>Isolasi yang terendam air hujan kehilangan hingga lebih dari 80% kemampuan penahan panasnya.</p>

  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemindaian kamera termografi inframerah setahun sekali pada selubung penukar kalor, flens, dan pipa penghubung untuk menemukan area panas terkelupas.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa air panas 85 derajat Celsius hasil pemulihan sepanjang 50 meter yang dibiarkan telanjang tanpa isolasi kehilangan puluhan kW panas ke udara ruang sebelum tiba di tangki proses. Latihan: hitung perkiraan kehilangan panas permukaan bila isolasi pada selubung WHB terlepas seluas 2 m².</p>

  <h4>Batas Cakupan</h4><p>Tata cara isolasi jalur distribusi uap utama dibahas rinci pada Buku 54.</p>

  <h4>Keterkaitan</h4><p>Menutup kembali hierarki pencegahan rugi termal dari Bab 1.B. Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery.</p>

  <h4>Kesalahan umum</h4><p>Mengisolasi badan penukar kalor tetapi membiarkan katup, flens, dan bodi pompa minyak termal terbuka telanjang.</p>

  </details>

  <details>
  <summary><h3>F. Keselamatan Tekanan, Gas Beracun, dan Akses Pemeliharaan</h3></summary>

  <p><strong>Catatan:</strong> Memastikan retrofit pemulih panas tidak menciptakan risiko ledakan gas, keracunan CO, atau bahaya luka bakar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat menyusun daftar periksa K3 dasar sebelum commissioning unit pemulih panas baru.</p>

  <h4>Poin bahasan</h4><p>Kebocoran gas buang mengandung CO/SO2 ke ruang kerja; risiko ledakan akibat akumulasi gas tak terbakar di kantong mati (dead pocket) WHB/recuperator; kewajiban prosedur purging sebelum penyalaan dan jalur tangga servis aman.</p>

  <h4>Definisi &amp; notasi</h4><p>Purging adalah pembilasan udara segar bervolume minimal 4–5 kali volume ruang bakar dan saluran gas sebelum percikan api penyalaan diaktifkan.</p>

  <h4>Rumus &amp; prosedur</h4><p>Lakukan tinjauan keselamatan singkat (HAZOP ringkas) terhadap kondisi abnormal: listrik mati mendadak, pompa air macet, katup bypass terjepit, dan kebocoran pipa di dalam ducting.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasangan unit economizer menambah volume rongga gas buang di belakang ketel sehingga durasi purging pra-nyala otomatis harus diperpanjang di sistem pengendali burner. Latihan: identifikasi tiga bahaya K3 utama saat teknisi membersihkan bagian dalam ruang gas buang WHB.</p>

  <h4>Batas Cakupan</h4><p>Sertifikasi laik operasi peralatan bertekanan wajib mengacu pada regulasi keselamatan kerja nasional.</p>

  <h4>Keterkaitan</h4><p>Menjamin transisi mulus menuju bab konversi daya (Bab 13) dan kogenerasi (Bab 14–16). Sumber: Johnson et al. (2008), U.S. DOE Waste Heat Recovery.</p>

  <h4>Kesalahan umum</h4><p>Memasang unit pemulih panas besar di langit-langit pabrik tanpa menyediakan platform servis, pencahayaan, dan jalur evakuasi darurat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pompa Panas Industri dan Absorption Chiller dari Panas Buang</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknologi tingkat tiga hierarki pemulihan panas: mengangkat suhu panas buang rendah agar kembali berguna bagi proses atau mengubah panas buang menjadi air dingin (chilled water).</p>

  <details>
  <summary><h3>A. Prinsip Kerja Pompa Panas Industri (Industrial Heat Pump)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan siklus kompresi uap untuk memompa panas buang 30–60 derajat Celsius naik menjadi air/uap proses 80–140 derajat Celsius.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menghitung Coefficient of Performance (COP) pompa panas dan menilai kapan lebih hemat daripada ketel uap.</p>

  <h4>Poin bahasan</h4><p>Pemanfaatan panas buang air pendingin chiller, kompresor, atau udara lembap pengering; rasio energi listrik kompresor terhadap output panas berguna; batasan kenaikan suhu (temperature lift = T_keluar - T_sumber) agar COP tetap menarik (COP di atas 3,0–4,0).</p>

  <h4>Definisi &amp; notasi</h4><p>COP_pemanasan = Q_keluar / W_listrik; secara ideal dibatasi oleh COP_Carnot = T_cond / (T_cond - T_evap) dalam Kelvin.</p>

  <h4>Rumus &amp; prosedur</h4><p>Hitung titik impas ekonomi: pompa panas lebih murah daripada ketel gas apabila rasio (tarif listrik / tarif gas) kurang dari COP aktual pompa panas dibagi efisiensi ketel.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik pangan memiliki air pendingin 45 derajat Celsius dan butuh air panas sanitasi 80 derajat Celsius (lift 35 K); pompa panas dengan COP 3,8 menghasilkan 3,8 kWh panas hanya dari 1 kWh listrik ditambah 2,8 kWh panas buang gratis. Latihan: hitung rasio harga listrik-ke-gas maksimum agar pompa panas COP 3,5 lebih hemat dari ketel efisiensi 82%.</p>

  <h4>Batas Cakupan</h4><p>Perancangan detail refrigeran ramah lingkungan (rendah GWP) dan kompresor dibahas pada rumpun Refrigerasi dan Tata Udara.</p>

  <h4>Keterkaitan</h4><p>Mengisi kesenjangan integrasi panas suhu rendah pada Bab 18 (Grand Composite Curve). Sumber: U.S. DOE (2011), DOE/GO-102011-3431; Johnson et al. (2008).</p>

  <h4>Kesalahan umum</h4><p>Memasang pompa panas untuk melompati kenaikan suhu terlalu lebar (misal dari 20 ke 110 derajat Celsius) sehingga COP jatuh mendekati 2,0 dan biaya listrik membengkak.</p>

  </details>

  <details>
  <summary><h3>B. Rekompresi Uap Mekanis dan Termal (MVR dan TVR)</h3></summary>

  <p><strong>Catatan:</strong> Menaikkan kembali tekanan uap bekas suhu rendah dari evaporator atau flash tank agar dapat dipakai ulang sebagai pemanas proses.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami perbedaan konsumsi energi kompresor listrik MVR terhadap injektor uap bertekanan tinggi TVR.</p>

  <h4>Poin bahasan</h4><p>MVR (Mechanical Vapor Recompression) memakai blower/kompresor uap untuk menaikkan sedikit tekanan uap (misal 1 bar ke 1,6 bar) dengan COP sangat tinggi (10–20!); TVR (Thermal Vapor Recompression) memakai jet ejector uap HP tanpa bagian bergerak namun membutuhkan pasokan uap penggerak besar.</p>

  <h4>Definisi &amp; notasi</h4><p>Uap hasil re-kompresi langsung mengembalikan panas laten penguapan besar dengan masukan energi kerja yang kecil.</p>

  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kecocokan MVR pada industri evaporasi kontinu (susu, gula, pati, garam, atau pengolahan air limbah ZLD) yang memiliki selisih suhu didih kecil (boiling point elevation rendah).</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik pengental susu mengganti evaporator efek ganda dengan MVR sehingga kebutuhan uap ketel turun hingga di atas 75% dan digantikan konsumsi listrik kompresor yang jauh lebih rendah secara total biaya. Latihan: bandingkan keunggulan keandalan tanpa bagian bergerak pada TVR vs efisiensi energi tinggi pada MVR.</p>

  <h4>Batas Cakupan</h4><p>Penggunaan MVR untuk kristalisasi air limbah berat disinggung batasnya dalam Buku 57 (Bab 15.E).</p>

  <h4>Keterkaitan</h4><p>Menjadi solusi unggulan untuk memanfaatkan kembali uap kilat tekanan rendah pada pabrik proses. Sumber: U.S. DOE (2011), DOE/GO-102011-3431; Johnson et al. (2008).</p>

  <h4>Kesalahan umum</h4><p>Memakai MVR pada aliran uap yang mengandung asam korosif atau tetesan cairan kental tanpa pemisah kabut (demister) yang merusak impeler kompresor cepat.</p>

  </details>

  <details>
  <summary><h3>C. Absorption Chiller Efek Tunggal (Single-Effect) Berbasis Panas Buang</h3></summary>

  <p><strong>Catatan:</strong> Mengubah air panas 80–95 derajat Celsius atau uap tekanan rendah menjadi air dingin chilled water 6–12 derajat Celsius.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat menghitung COP termal absorption chiller serta beban ekstra penolakan panas pada menara pendingin.</p>

  <h4>Poin bahasan</h4><p>Pasangan fluida kerja Lithium Bromide (LiBr)-Air untuk pendinginan di atas 4 derajat Celsius (HVAC/proses); siklus evaporator, absorber, generator, dan kondensor; COP termal tipikal single-effect hanya sekitar 0,65–0,75 sehingga butuh menara pendingin lebih besar.</p>

  <h4>Definisi &amp; notasi</h4><p>Beban menara pendingin Q_CT = Q_dingin + Q_panas_penggerak = Q_dingin x (1 + 1/COP_th).</p>

  <h4>Rumus &amp; prosedur</h4><p>Pastikan sumber panas penggerak (air jaket mesin gas, kondensat buangan, atau uap LP) benar-benar panas buang gratis; bila harus membakar gas baru hanya untuk menggerakkan single-effect chiller, umumnya chiller listrik modern jauh lebih hemat.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem absorption chiller 350 kW dingin (100 RT) dengan COP_th 0,7 membutuhkan sekitar 500 kW panas buang 90 derajat Celsius dan menolak total 850 kW panas ke menara pendingin—jauh lebih besar dari chiller kompresi listrik 100 RT. Latihan: hitung tambahan beban air evaporasi menara pendingin akibat COP rendah tersebut.</p>

  <h4>Batas Cakupan</h4><p>Rancangan termodinamika larutan LiBr dan pompa vakum internal dibahas pada Buku 56 / rumpun Refrigerasi.</p>

  <h4>Keterkaitan</h4><p>Menjadi komponen inti sistem trigenerasi (CCHP) yang diulas pada Bab 17. Sumber: U.S. DOE (2011), DOE/GO-102011-3431; Johnson et al. (2008).</p>

  <h4>Kesalahan umum</h4><p>Lupa memperbesar ukuran menara pendingin dan pipa air kondensor saat mengganti chiller listrik dengan absorption chiller.</p>

  </details>

  <details>
  <summary><h3>D. Absorption Chiller Efek Ganda (Double-Effect) untuk Gas Buang Panas</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan uap tekanan sedang (6–8 bar) atau gas buang bersuhu tinggi (di atas 250–350 derajat Celsius) untuk efisiensi pendinginan lebih baik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami lonjakan COP termal double-effect dibanding single-effect serta syarat suhu sumber panasnya.</p>

  <h4>Poin bahasan</h4><p>Dua tahap generator untuk mendaur ulang panas internal; COP termal naik mencapai 1,1–1,4; direct-fired gas vs exhaust-fired double-effect chiller; kebutuhan beban menara pendingin lebih kecil per RT dibanding tipe single-effect.</p>

  <h4>Definisi &amp; notasi</h4><p>Suhu minimal penggerak uap untuk tipe double-effect lazim berada di kisaran 150–175 derajat Celsius (tekanan 6–8 barg).</p>

  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai ekonomi pemanfaatan gas buang panas untuk double-effect chiller (dingin) terhadap WHB (uap proses) sesuai kebutuhan musiman pabrik.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: fasilitas rumah sakit atau gedung industri tropis dengan turbin gas 1 MW memanfaatkan gas buang 480 derajat Celsius pada direct-exhaust double-effect absorption chiller guna menutup beban AC sentral sepanjang tahun. Latihan: hitung kebutuhan panas penggerak untuk kapasitas 200 RT (703 kW) pada COP_th 1,25.</p>

  <h4>Batas Cakupan</h4><p>Penggunaan absorption chiller amonia-air untuk suhu pembekuan di bawah nol derajat Celsius merupakan topik khusus terpisah.</p>

  <h4>Keterkaitan</h4><p>Melengkapi arsitektur CCHP pada Bab 17. Sumber: U.S. DOE (2011), DOE/GO-102011-3431; Johnson et al. (2008).</p>

  <h4>Kesalahan umum</h4><p>Menganggap absorption chiller bebas biaya perawatan padahal pompa larutan dan keutuhan vakum (risiko kristalisasi LiBr) menuntut pemeliharaan spesialis ketat.</p>

  </details>

  <details>
  <summary><h3>E. Penilaian Dampak Menara Pendingin dan Air pada Konversi Panas-ke-Dingin</h3></summary>

  <p><strong>Catatan:</strong> Mengintegrasikan neraca air utilitas (Buku 57) ke dalam kelayakan pemasangan unit pendingin berbasis panas buang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu memperhitungkan tambahan biaya air makeup, bahan kimia, dan listrik pompa kondensor pada proyek absorption chiller.</p>

  <h4>Poin bahasan</h4><p>Karena COP termal di bawah 1,4, setiap ton refrigerasi absorption membuang jauh lebih banyak panas ke udara lewat evaporasi menara pendingin dibanding chiller listrik ber-COP 5,0–6,0; dampak pada ketersediaan air lokal di musim kemarau.</p>

  <h4>Definisi &amp; notasi</h4><p>Rasio penolakan panas HRR = (Q_dingin + Q_penggerak) / Q_dingin; untuk chiller listrik COP 5 bernilai 1,2, sedangkan single-effect absorption COP 0,7 bernilai 2,43 (dua kali lipat!).</p>

  <h4>Rumus &amp; prosedur</h4><p>Masukkan tambahan biaya air makeup menara pendingin dan listrik pompa/fan ekstra sebagai pengurang OPEX penghematan tahunan proyek.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: di kawasan industri bertarif air mahal dan terbatas, konversi 500 RT ke single-effect absorption chiller menggandakan kebutuhan air evaporasi pendingin sehingga proyek gagal melampaui ROI target. Latihan: bandingkan laju evaporasi per jam antara chiller listrik COP 5,5 dan single-effect absorption COP 0,7.</p>

  <h4>Batas Cakupan</h4><p>Strategi optimasi COC menara pendingin dibahas penuh pada Buku 57.</p>

  <h4>Keterkaitan</h4><p>Menghubungkan secara nyata manajemen panas Buku 60 dengan manajemen air Buku 57. Sumber: U.S. DOE (2011), DOE/GO-102011-3431; Johnson et al. (2008).</p>

  <h4>Kesalahan umum</h4><p>Menghitung kelayakan trigenerasi (CCHP) hanya dari tarif listrik yang dihemat sambil melupakan kenaikan tagihan air pendingin dan listrik pompa menara.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pembangkitan Daya dari Panas Buang: Organic Rankine Cycle (ORC)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas tingkat keempat hierarki pemulihan panas: mengubah panas buang suhu rendah-sedang menjadi listrik saat tidak ada lagi kebutuhan pemanasan proses di pabrik.</p>

  <details>
  <summary><h3>A. Prinsip Siklus Rankine Organik (ORC) dan Pemilihan Fluida Kerja</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa fluida organik bertitik didih rendah menggantikan air ketika suhu sumber panas berada di bawah 250–300 derajat Celsius.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu membedakan karakteristik fluida kering (dry), isentropik, dan basah pada ekspander ORC.</p>

  <h4>Poin bahasan</h4><p>Keunggulan fluida organik (pentana, heksana, R245fa, atau fluida HFO modern): tekanan kerja moderat pada suhu rendah, tidak merusak sudu turbin oleh tetesan air (dry expansion), dan efisiensi siklus lebih tinggi di suhu sedang-rendah; perhatian terhadap aspek GWP, toksisitas, dan sifat mudah terbakar (flammability).</p>

  <h4>Definisi &amp; notasi</h4><p>ORC bekerja mengikuti empat tahap Rankine (pompa fluida, evaporator/preheater, turbin/ekspander, kondensor) menggunakan loop tertutup rapat.</p>

  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kriteria utama pemilihan fluida kerja bersama vendor: kecocokan suhu kritis terhadap sumber panas, stabilitas termal di bawah batas dekomposisi, serta status keamanan NFPA/ASHRAE.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: gas buang tungku 240 derajat Celsius terlalu dingin untuk menghasilkan uap tekanan tinggi ekonomis bagi turbin uap, namun sangat ideal menggerakkan unit ORC modular 250 kWe dengan loop minyak termal perantara. Latihan: jelaskan mengapa fluida basah seperti air berisiko mengikis sudu turbin pada tekanan ekspansi rendah.</p>

  <h4>Batas Cakupan</h4><p>Perancangan detail termodinamika fluida refrigeran dan desain sudu ekspander dibahas pada rumpun Konversi Energi.</p>

  <h4>Keterkaitan</h4><p>Menerapkan batas efisiensi Carnot yang diperkenalkan pada Bab 1.C. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies — Waste Heat to Power / ORC.</p>

  <h4>Kesalahan umum</h4><p>Memasang ORC menggunakan fluida hidrokarbon mudah terbakar (misal n-pentana) tanpa sistem ventilasi, detektor gas, dan klasifikasi area berbahaya (Ex-proof) yang sah.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan Suhu Sumber, Suhu Kondensasi, dan Efisiensi Neto ORC</h3></summary>

  <p><strong>Catatan:</strong> Mengkuantifikasi realisme angka efisiensi listrik bersih (net electrical efficiency) unit ORC di iklim tropis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan output listrik realistis unit ORC tanpa terjebak angka efisiensi bruto katalog vendor.</p>

  <h4>Poin bahasan</h4><p>Efisiensi bruto vs efisiensi neto (setelah dikurangi daya pompa fluida kerja, pompa minyak termal, kipas kondensor udara/menara pendingin); sensitivitas besar terhadap suhu udara ambien atau air pendingin di iklim tropis Indonesia (28–35 derajat Celsius).</p>

  <h4>Definisi &amp; notasi</h4><p>Efisiensi neto ORC lazim berkisar 8%–12% pada sumber 100–150 derajat Celsius dan 14%–20% pada sumber 200–300 derajat Celsius.</p>

  <h4>Rumus &amp; prosedur</h4><p>Gunakan suhu kondensasi tropis nyata (bukan kondisi musim dingin Eropa 15 derajat Celsius!) saat meminta simulasi jaminan kinerja daya neto dari pemasok ORC.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: unit ORC 500 kWe yang dijanjikan menghasilkan efisiensi 16% pada air pendingin 20 derajat Celsius bisa turun daya netonya menjadi sekitar 420–440 kWe saat beroperasi pada air menara pendingin 32 derajat Celsius di siang hari tropis. Latihan: hitung perkiraan output listrik bersih dari 2 MW panas buang 180 derajat Celsius dengan efisiensi neto konservatif 11%.</p>

  <h4>Batas Cakupan</h4><p>Estimasi beban listrik parasitik pendingin udara (air-cooled condenser) cenderung lebih tinggi dibanding water-cooled condenser.</p>

  <h4>Keterkaitan</h4><p>Menentukan keakuratan proyeksi pendapatan listrik pada studi kelayakan Bab 20. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies — Waste Heat to Power / ORC.</p>

  <h4>Kesalahan umum</h4><p>Menghitung payback ORC memakai output daya bruto generator tanpa mengurangi listrik kipas kondensor dan pompa sirkulasi fluida termal.</p>

  </details>

  <details>
  <summary><h3>C. Konfigurasi Langsung vs Loop Minyak Termal Perantara</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan keamanan dan kestabilan operasi evaporator ORC yang dipanaskan langsung gas buang terhadap sistem perantara.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami alasan industri umumnya memilih loop minyak termal (thermal oil loop) untuk melindungi fluida kerja organik.</p>

  <h4>Poin bahasan</h4><p>Direct evaporator (efisiensi sedikit lebih tinggi tetapi berisiko hot-spot dekomposisi fluida organik dan bahaya kebakaran bila bocor ke gas panas); indirect thermal oil loop (aman dari lonjakan suhu, mudah diisolasi dan dikontrol dengan tangki ekspansi).</p>

  <h4>Definisi &amp; notasi</h4><p>Loop perantara menambah rugi suhu sekitar 10–20 derajat Celsius tetapi meningkatkan keselamatan kerja dan keandalan drastis.</p>

  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kestabilan fluks suhu sumber panas: bila berasal dari tungku batch yang berfluktuasi tajam, wajib gunakan loop minyak termal perantara lengkap dengan tangki penyangga.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik semen memasang penukar kalor gas buang-ke-minyak termal di cerobong cooler klinker lalu memompakan minyak 260 derajat Celsius menuju unit ORC modular yang ditempatkan aman di ruang turbin bawah. Latihan: sebutkan dua kerugian termal dan dua keunggulan keselamatan loop minyak perantara.</p>

  <h4>Batas Cakupan</h4><p>Sifat kimiawi dan batas suhu film minyak termal mengacu pada lembar data teknis pabrikan fluida.</p>

  <h4>Keterkaitan</h4><p>Menjaga aspek keselamatan yang ditekankan pada Bab 11.F. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies — Waste Heat to Power / ORC.</p>

  <h4>Kesalahan umum</h4><p>Menghubungkan gas buang kiln 600 derajat Celsius langsung ke tabung evaporator fluida organik yang terurai terbakar pada 320 derajat Celsius.</p>

  </details>

  <details>
  <summary><h3>D. Kapan ORC Layak vs Pemanfaatan Panas Langsung</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan aturan keputusan cepat apakah panas buang pabrik sebaiknya dijual sebagai panas proses atau dikonversi ke listrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat membandingkan nilai rupiah per kWh listrik hasil ORC terhadap nilai penghematan bahan bakar jika panas dipakai langsung.</p>

  <h4>Poin bahasan</h4><p>Biasanya 1 MW panas buang yang dipakai langsung menghemat sekitar 1,15–1,25 MW bahan bakar (misal efisiensi ketel 80%–85%), sementara diubah ke ORC hanya menghasilkan sekitar 0,12–0,18 MW listrik; perbandingan rasio harga listrik vs gas menentukan titik balik.</p>

  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: bila pabrik masih membeli bahan bakar untuk memanaskan air, pengering, atau ketel di rentang suhu sepadan, pemakaian panas langsung hampir selalu menang telak dibanding ORC.</p>

  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai tahunan per 1 MW panas buang pada dua skenario: (1) pemakaian panas langsung menggantikan gas alam, dan (2) konversi listrik ORC 14% menggantikan tarif listrik PLN.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan harga gas setara Rp700/kWh_th dan listrik Rp1.400/kWh_e, 1 MW panas buang langsung bernilai sekitar Rp850.000/jam (mengganti bahan bakar ketel), sedangkan jika dikonversi ke listrik ORC 14% (140 kW) hanya bernilai Rp196.000/jam—belum termasuk biaya modal ORC yang jauh lebih mahal. Latihan: tentukan kondisi industri di mana ORC benar-benar unggul.</p>

  <h4>Batas Cakupan</h4><p>Pada industri yang memiliki kelebihan panas buang tanpa beban pemanas sama sekali (misal panas bumi, semen kering, flare gas), ORC tetap menjadi pilihan utama.</p>

  <h4>Keterkaitan</h4><p>Menegaskan kembali hierarki pemulihan panas pada Bab 1.B. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies — Waste Heat to Power / ORC.</p>

  <h4>Kesalahan umum</h4><p>Memasang ORC di pabrik yang sebenarnya masih menyalakan ketel gas untuk memanaskan air proses bersuhu 90 derajat Celsius.</p>

  </details>

  <details>
  <summary><h3>E. Alternatif Termoelektrik (TEG) dan Batas Komersialnya</h3></summary>

  <p><strong>Catatan:</strong> Meninjau secara objektif teknologi konversi langsung panas-ke-listrik padat (Thermoelectric Generator) berdasarkan kajian U.S. DOE.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami alasan mengapa TEG belum ekonomis untuk pemulihan panas industri skala besar saat ini.</p>

  <h4>Poin bahasan</h4><p>Efek Seebeck tanpa bagian bergerak; figure of merit ZT material saat ini masih sekitar 1 sehingga efisiensi perangkat jarang melampaui 5% (U.S. DOE Technology Assessment); biaya dolar per watt terpasang masih jauh di atas ORC maupun turbin uap.</p>

  <h4>Definisi &amp; notasi</h4><p>TEG cocok untuk aplikasi khusus berdaya sangat kecil (watt hingga ratusan watt) seperti sensor nirkabel terpencil atau instrumen di lokasi tanpa jaringan listrik.</p>

  <h4>Rumus &amp; prosedur</h4><p>Hindari merencanakan proyek pemulihan panas skala pabrik ratusan kW menggunakan TEG sebelum ada terobosan material ZT tinggi dengan harga massal yang terbukti di pasar.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang panel TEG untuk memanen panas radiasi dinding kiln hanya menghasilkan sedikit daya dengan biaya modal per kWe berkali-kali lipat dibanding memperbaiki isolasi dinding kiln tersebut. Latihan: identifikasi satu aplikasi ceruk di mana ketiadaan bagian bergerak TEG menjadi keunggulan mutlak.</p>

  <h4>Batas Cakupan</h4><p>Perkembangan riset laboratorium material termoelektrik baru tidak mengubah kesimpulan keekonomian komersial saat ini.</p>

  <h4>Keterkaitan</h4><p>Melengkapi peta opsi Waste Heat to Power sesuai katalog U.S. EPA dan laporan U.S. DOE. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies — Waste Heat to Power / ORC.</p>

  <h4>Kesalahan umum</h4><p>Mempercayai klaim efisiensi tinggi TEG berdasarkan perbedaan suhu ekstrem tanpa memeriksa ketersediaan pendingin sisi dingin di lapangan.</p>

  </details>

  <details>
  <summary><h3>F. Interkoneksi Listrik, Proteksi, dan Perizinan Pembangkit ORC</h3></summary>

  <p><strong>Catatan:</strong> Memetakan antarmuka mekanis-listrik antara generator ORC, papan distribusi pabrik, dan aturan paralel dengan jaringan PLN.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami persyaratan sinkronisasi, faktor daya, serta batas teknis saat mengintegrasikan pembangkit panas buang ke listrik pabrik.</p>

  <h4>Poin bahasan</h4><p>Opsi generator sinkron vs asinkron/inverter; proteksi anti-islanding apabila listrik jaringan utama padam; batasan daya ekspor (captive power internal); integrasi harmonik bila memakai VFD/inverter.</p>

  <h4>Definisi &amp; notasi</h4><p>Mode captive paralel berarti pembangkit ORC bekerja mengurangi tarikan kW dari PLN tanpa mengekspor daya balik ke jaringan publik.</p>

  <h4>Rumus &amp; prosedur</h4><p>Libatkan tim kelistrikan (Buku 58 / Bidang 04) sejak tahap studi kelayakan awal untuk mengecek kapasitas rel hubung (busbar), proteksi arus hubung singkat, dan syarat perizinan paralel utilitas.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem ORC 300 kWe pada pabrik yang memiliki beban dasar minimum 1.500 kW dapat langsung terhubung di panel LVMDP sisi pabrik dengan proteksi reverse-power relay agar tidak melanggar kontrak ekspor ke PLN. Latihan: sebutkan tiga dokumen proteksi kelistrikan yang wajib disiapkan sebelum commissioning.</p>

  <h4>Batas Cakupan</h4><p>Perancangan rinci sistem proteksi tenaga listrik dan elektronika daya merupakan cakupan Bidang 04 Kelistrikan.</p>

  <h4>Keterkaitan</h4><p>Menjadi jembatan transisi menuju bab kogenerasi/CHP terpadu (Bab 14–16). Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies — Waste Heat to Power / ORC.</p>

  <h4>Kesalahan umum</h4><p>Mengabaikan persyaratan sinkronisasi dan proteksi anti-islanding hingga proyek terhenti saat tahap persetujuan koneksi listrik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pengantar Kogenerasi (Combined Heat and Power / CHP)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas konsep dasar kogenerasi menurut U.S. EPA Catalog of CHP Technologies: membangkitkan listrik dan panas berguna secara simultan dari satu sumber bahan bakar.</p>

  <details>
  <summary><h3>A. Keunggulan Efisiensi Energi Total CHP vs Pembangkitan Terpisah</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan rugi termal besar pada pembangkit listrik terpusat plus ketel terpisah terhadap efisiensi gabungan CHP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu membuktikan penghematan bahan bakar primer dan penurunan emisi karbon dari sistem CHP menggunakan neraca energi.</p>

  <h4>Poin bahasan</h4><p>Pembangkit listrik termal konvensional membuang 50%–65% energi sebagai panas kondensor; jika ditambah ketel pabrik efisiensi 80%–85%, efisiensi gabungan sistem terpisah (SHP) lazim hanya 45%–52%; sistem CHP mencapai efisiensi total 65%–85% karena panas buang dimanfaatkan langsung.</p>

  <h4>Definisi &amp; notasi</h4><p>Efisiensi CHP total eta_total = (W_listrik + Q_panas_berguna) / Q_bahan_bakar_masuk (berbasis HHV atau LHV secara konsisten!).</p>

  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio penghematan energi primer (PES = 1 - [1 / (W/eta_e_ref + Q/eta_h_ref)]) guna menilai apakah proyek CHP benar-benar lebih efisien secara termodinamika dibanding sistem terpisah.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik membutuhkan 1.000 kW listrik dan 1.500 kW panas. Pada SHP (eta_e 35%, eta_h 82%), bahan bakar total = 2.857 + 1.829 = 4.686 kW. Pada CHP (W = 1.000 kW, Q = 1.500 kW, eta_total 75%), bahan bakar total hanya 3.333 kW—menghemat hampir 29% bahan bakar primer. Latihan: hitung ulang PES bila pembangkit listrik jaringan memiliki efisiensi 45%.</p>

  <h4>Batas Cakupan</h4><p>Selalu sebutkan basis nilai kalor bahan bakar (HHV vs LHV) karena angka efisiensi LHV selalu sekitar 10% lebih tinggi pada gas alam dibanding HHV.</p>

  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual pemilihan penggerak utama (prime mover) pada Bab 15 dan 16. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 1 &amp; Appendix A.</p>

  <h4>Kesalahan umum</h4><p>Membandingkan efisiensi listrik katalog turbin gas berbasis LHV langsung dengan efisiensi ketel berbasis HHV.</p>

  </details>

  <details>
  <summary><h3>B. Metrik Kinerja CHP: Power-to-Heat Ratio dan Effective Electrical Efficiency</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan indikator standar U.S. EPA untuk mencocokkan karakteristik mesin CHP dengan profil beban pabrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio daya-ke-panas (P/H ratio) dan efisiensi listrik efektif (EEE) suatu sistem kogenerasi.</p>

  <h4>Poin bahasan</h4><p>Power-to-Heat Ratio (P/H) pabrik vs P/H mesin CHP (turbin uap tekanan balik rendah 0,1–0,3; turbin gas 0,5–0,8; mesin gas torak 0,8–1,2); Effective Electrical Efficiency (EEE) sebagai ukuran sejati bahan bakar ekstra yang dibakar khusus untuk membuat listrik.</p>

  <h4>Definisi &amp; notasi</h4><p>EEE = W_listrik / [Q_bahan_bakar - (Q_panas_berguna / eta_ketel_ref)]; lazim mencapai 60%–75% pada CHP yang cocok.</p>

  <h4>Rumus &amp; prosedur</h4><p>Hitung profil P/H pabrik setiap bulan selama setahun; pilih teknologi prime mover yang rasio P/H-nya paling dekat dengan kebutuhan beban dasar kontinu fasilitas.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin CHP membakar 2.500 kW gas alam untuk menghasilkan 1.000 kW listrik dan 1.100 kW panas berguna (ketel acuan eta 82%). Maka nilai EEE = 1.000 / [2.500 - (1.100/0,82)] = 86,3%—jauh di atas pembangkit jaringan terbaik. Latihan: tentukan nilai P/H pabrik yang membutuhkan 3 MW listrik dan 6 MW panas uap.</p>

  <h4>Batas Cakupan</h4><p>Definisi resmi mengikuti Lampiran A (Expressing CHP Efficiency) U.S. EPA Catalog of CHP Technologies.</p>

  <h4>Keterkaitan</h4><p>Dipakai langsung dalam perbandingan teknologi prime mover pada Bab 15 dan 16. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 1 &amp; Appendix A.</p>

  <h4>Kesalahan umum</h4><p>Membeli mesin gas ber-rasio P/H tinggi saat pabrik memiliki beban panas uap raksasa dan kebutuhan listrik kecil (atau sebaliknya).</p>

  </details>

  <details>
  <summary><h3>C. Tiga Strategi Operasi: Thermal-Following, Electric-Following, dan Baseload</h3></summary>

  <p><strong>Catatan:</strong> Menentukan aturan kendali utama agar pembangkit CHP tidak membuang panas atau mengekspor listrik rugi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu memilih mode operasi yang paling menguntungkan secara finansial dan termodinamika.</p>

  <h4>Poin bahasan</h4><p>Thermal-following (output mesin mengikuti permintaan panas proses sehingga tidak ada panas terbuang, kekurangan/kelebihan listrik ditangani PLN); Electric-following (mengikuti beban listrik pabrik, sering memaksa pembuangan panas lewat radiator/dump condenser); Baseload (jalan rata 90%–100% kapasitas beban penuh).</p>

  <h4>Definisi &amp; notasi</h4><p>Mode thermal-following secara umum memaksimalkan efisiensi bahan bakar total (eta_total) dan menekan emisi karbon.</p>

  <h4>Rumus &amp; prosedur</h4><p>Susun kurva durasi beban (load duration curve) panas dan listrik pabrik selama 8.760 jam untuk menentukan ukuran kapasitas optimal unit CHP agar beroperasi di zona efisiensi terbaik minimal 6.500–7.500 jam/tahun.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik makanan merancang CHP untuk hanya memenuhi 70% beban dasar uapnya (thermal-following), sementara fluktuasi puncak tetap dilayani ketel lama; hasilnya pemanfaatan panas buang nyaris 100% sepanjang tahun. Latihan: jelaskan risiko turunnya ROI apabila mesin CHP sering dipaksa berjalan pada beban parsial di bawah 50%.</p>

  <h4>Batas Cakupan</h4><p>Aturan izin ekspor daya ke jaringan utilitas lokal harus diverifikasi sebelum merencanakan mode operasi berlebih listrik.</p>

  <h4>Keterkaitan</h4><p>Menghubungkan profil waktu operasi (Bab 2.D) dengan integrasi utilitas Bab 18. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 1 &amp; Appendix A.</p>

  <h4>Kesalahan umum</h4><p>Menentukan ukuran CHP sebesar beban puncak sesaat pabrik sehingga mesin berjalan di beban rendah dengan efisiensi buruk selama sebagian besar tahun.</p>

  </details>

  <details>
  <summary><h3>D. Pemanfaatan Bahan Bakar Alternatif: Biogas, Biomassa, dan Gas Alam</h3></summary>

  <p><strong>Catatan:</strong> Menelaah kesesuaian kogenerasi terhadap ketersediaan bahan bakar fosil bersih maupun limbah organik pabrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami kebutuhan pengolahan awal bahan bakar (gas cleaning) sebelum memasuki turbin atau mesin gas CHP.</p>

  <h4>Poin bahasan</h4><p>Gas alam (paling bersih, perawatan minimal); biogas dari pengolahan air limbah POME/IPAL anaerobik (perlu penghilangan H2S, uap air, dan siloksan agar mesin tidak korosi/berkerak); biomassa padat (cangkang sawit, kayu, bagas tebu — cocok untuk ketel dan turbin uap).</p>

  <h4>Definisi &amp; notasi</h4><p>Kandungan H2S pada biogas mentah lazim wajib diturunkan di bawah 100–200 ppm sebelum masuk mesin gas torak agar mencegah korosi asam dan kerusakan oli pelumas.</p>

  <h4>Rumus &amp; prosedur</h4><p>Periksa stabilitas pasokan bahan bakar selama minimal 10–15 tahun umur proyek; siapkan opsi dual-fuel jika pasokan limbah biomassa bersifat musiman.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik pengolahan kelapa sawit memanfaatkan biogas reaktor IPAL untuk menggerakkan mesin gas CHP yang memasok listrik pengolahan sekaligus air panas boiler, mengubah beban pencemaran menjadi pendapatan energi. Latihan: sebutkan dua kontaminan utama pada gas landfill atau biogas IPAL yang merusak ruang bakar.</p>

  <h4>Batas Cakupan</h4><p>Rancangan reaktor biodigester anaerobik berada di luar cakupan (milik Bidang 09 Ilmu Lingkungan).</p>

  <h4>Keterkaitan</h4><p>Mengaitkan pengolahan air limbah (Buku 57) dengan pasokan energi kogenerasi di Buku 60. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 1 &amp; Appendix A.</p>

  <h4>Kesalahan umum</h4><p>Mengalirkan biogas basah langsung ke mesin gas CHP tanpa dehumidifier dan scrubber H2S hingga kepala silinder rusak berat.</p>

  </details>

  <details>
  <summary><h3>E. Spark Spread dan Faktor Penentu Kelayakan Ekonomi CHP</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan indikator kunci selisih harga listrik terhadap harga gas yang menggerakkan profitabilitas proyek kogenerasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat menghitung spark spread sederhana untuk menilai cepat apakah lokasi pabrik menarik bagi CHP.</p>

  <h4>Poin bahasan</h4><p>Definisi spark spread = harga listrik yang digantikan (Rp/kWh_e) dikurangi biaya bahan bakar pembangkitan per kWh listrik (Rp/kWh_gas / eta_e); dampak biaya perawatan mesin (Rp/kWh), biaya siaga jaringan (standby charge), dan tarif waktu beban puncak.</p>

  <h4>Definisi &amp; notasi</h4><p>Semakin lebar spark spread (listrik mahal, gas murah), semakin pendek waktu pengembalian modal proyek CHP.</p>

  <h4>Rumus &amp; prosedur</h4><p>Lakukan analisis sensitivitas spark spread terhadap kenaikan harga gas ±20% dan penurunan jam operasi pabrik guna memastikan ketahanan finansial proyek.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: jika tarif listrik Rp1.400/kWh dan biaya gas alam setara Rp600/kWh_th dengan efisiensi listrik mesin 40%, biaya bahan bakar listrik murni adalah Rp1.500/kWh—artinya tanpa nilai kredit panas buang yang tinggi, CHP tidak menguntungkan. Dengan kredit panas buang bernilai Rp650/kWh_e, selisih bersih berubah positif tajam. Latihan: hitung ulang kelayakan bila tarif listrik industri naik menjadi Rp1.800/kWh.</p>

  <h4>Batas Cakupan</h4><p>Perhitungan NPV, IRR, dan model pembiayaan ESCO dibahas tuntas pada Buku 59.</p>

  <h4>Keterkaitan</h4><p>Menyiapkan parameter finansial untuk evaluasi terpadu Bab 20. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 1 &amp; Appendix A.</p>

  <h4>Kesalahan umum</h4><p>Melupakan biaya standby charge atau biaya perawatan overhaul besar setiap 30.000–60.000 jam saat menghitung keuntungan tahunan CHP.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Teknologi Penggerak Utama CHP I: Mesin Gas Torak dan Turbin Gas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dua penggerak utama (prime mover) paling populer untuk industri manufaktur skala menengah hingga besar berdasarkan katalog U.S. EPA.</p>

  <details>
  <summary><h3>A. Mesin Gas Torak (Reciprocating Engine CHP): Skala dan Profil Panas</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan kelebihan efisiensi listrik tinggi dan respons beban cepat pada mesin pembakaran dalam berbahan bakar gas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu mengenali dua aliran panas buang terpisah mesin gas (jaket air suhu rendah vs knalpot suhu tinggi) dan cara memanfaatkannya.</p>

  <h4>Poin bahasan</h4><p>Rentang kapasitas umum dari puluhan kW hingga 10+ MW per unit; efisiensi listrik tinggi (35%–45% LHV); kemampuan start-stop cepat; distribusi panas buang terbagi sekitar 50% pada air jaket/oli (85–95 derajat Celsius) dan 50% pada gas buang knalpot (400–500 derajat Celsius).</p>

  <h4>Definisi &amp; notasi</h4><p>Mesin gas torak memiliki rasio Power-to-Heat relatif tinggi (0,8–1,2) dan efisiensi beban parsial yang tetap baik.</p>

  <h4>Rumus &amp; prosedur</h4><p>Cocokkan kedua aliran panas: gunakan air jaket untuk memanaskan air proses hangat/absorption chiller, dan gunakan gas buang knalpot untuk menghasilkan uap jenuh 6–10 barg melalui WHB.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik makanan berbeban 1,5 MW listrik dan kebutuhan besar air hangat 85 derajat Celsius sangat cocok memakai mesin gas CHP dibanding turbin gas karena suhu air jaket tepat cocok untuk sanitasi dan pencucian. Latihan: hitung total panas berguna dari mesin 1 MW bila 400 kW diambil dari knalpot dan 450 kW dari air jaket.</p>

  <h4>Batas Cakupan</h4><p>Rancangan mekanis blok silinder, piston, dan sistem pengapian dibahas pada rumpun Motor Bakar dan Pembakaran.</p>

  <h4>Keterkaitan</h4><p>Beriringan dengan pemanfaatan air jaket pada absorption chiller Bab 12.C. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 2–3.</p>

  <h4>Kesalahan umum</h4><p>Merancang mesin gas CHP hanya menghitung panas uap dari knalpot sambil membuang panas air jaket ke radiator kering (dump radiator) sepanjang tahun.</p>

  </details>

  <details>
  <summary><h3>B. Turbin Gas (Combustion Turbine CHP): Uap Berkualitas Tinggi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa turbin gas menjadi pilihan utama pabrik berskala besar dengan kebutuhan uap proses tinggi dan kontinu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi karakteristik turbin gas (panas terkonsentrasi di knalpot bersih 480–560 derajat Celsius) terhadap profil pabrik.</p>

  <h4>Poin bahasan</h4><p>Rentang skala lazim 1 MW hingga ratusan MW; efisiensi listrik sederhana (simple cycle) 25%–38%; hampir seluruh panas buang berada dalam satu aliran gas knalpot bersih bersuhu tinggi dengan kadar oksigen 13%–15% (sangat cocok untuk HRSG dan duct burner); perawatan mekanis lebih sedikit daripada mesin torak namun sensitif suhu udara luar.</p>

  <h4>Definisi &amp; notasi</h4><p>Rasio Power-to-Heat turbin gas berada di kisaran 0,5–0,8; daya listrik dan efisiensi turun saat suhu udara ambien tropis naik.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pastikan tekanan pasokan gas alam mencukupi (sering menuntut kompresor gas booster bertekanan 15–30 bar) dan masukkan daya listrik kompresor gas ke dalam kalkulasi efisiensi neto.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik kertas dengan kebutuhan listrik 10 MW dan uap kontinu 25 ton/jam memilih turbin gas CHP 10 MW plus HRSG ber-duct burner karena seluruh panas tersedia dalam satu aliran bersih suhu tinggi untuk menghasilkan uap kering 15 bar. Latihan: bandingkan jumlah aliran panas buang yang harus ditangani antara turbin gas dan mesin gas.</p>

  <h4>Batas Cakupan</h4><p>Desain aerodinamika kompresor aksial dan ruang bakar turbin gas dibahas khusus pada Buku 26.</p>

  <h4>Keterkaitan</h4><p>Terhubung langsung dengan konsep HRSG dan duct burner pada Bab 10. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 2–3.</p>

  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan daya turbin gas (derating sekitar 0,5%–0,8% per kenaikan 1 derajat Celsius suhu udara) saat merencanakan kapasitas di daerah pantai tropis.</p>

  </details>

  <details>
  <summary><h3>C. Dampak Suhu Ambien dan Beban Parsial pada Mesin vs Turbin Gas</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kurva penurunan kinerja kedua penggerak utama saat pabrik tidak bekerja pada 100% kapasitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat memilih konfigurasi beberapa mesin kecil paralel dibanding satu unit turbin besar untuk pabrik berbeban fluktuatif.</p>

  <h4>Poin bahasan</h4><p>Mesin gas mempertahankan efisiensi listrik tinggi hingga beban 50%–60% dan cukup stabil terhadap kenaikan suhu udara; turbin gas kehilangan efisiensi tajam di bawah beban 75% dan mengalami derating daya nyata pada siang hari panas (35 derajat Celsius).</p>

  <h4>Definisi &amp; notasi</h4><p>Turndown capability adalah kemampuan mesin menurunkan daya sambil tetap menjaga efisiensi dan kepatuhan emisi.</p>

  <h4>Rumus &amp; prosedur</h4><p>Bandingkan konfigurasi 3 × 2 MW mesin gas (dapat mematikan satu unit saat akhir pekan agar dua lainnya tetap jalan di 90% beban) melawan 1 × 6 MW turbin gas tunggal.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik tekstil dengan beban listrik 2,5 MW di akhir pekan dan 5,5 MW di hari kerja lebih stabil memakai dua unit mesin gas 2,8 MW dibanding satu turbin gas 5,5 MW yang efisiensinya anjlok setiap Sabtu-Minggu. Latihan: gambarkan perbandingan kurva efisiensi parsial antara mesin gas dan turbin gas.</p>

  <h4>Batas Cakupan</h4><p>Dampak ketinggian lokasi (altitude derating) juga perlu diperhitungkan pada pabrik dataran tinggi.</p>

  <h4>Keterkaitan</h4><p>Menunjang keputusan mode operasi pada Bab 14.C. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 2–3.</p>

  <h4>Kesalahan umum</h4><p>Menggunakan angka efisiensi beban penuh (100% ISO 15 derajat Celsius) untuk memodelkan konsumsi gas sepanjang tahun di pabrik tropis berbeban naik-turun.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh Kualitas Tekanan Gas, Kebisingan, dan Getaran</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan kebutuhan infrastruktur pendukung fisik yang kerap dilupakan pada estimasi biaya modal CHP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar item Balance of Plant (BOP) wajib untuk instalasi mesin atau turbin gas.</p>

  <h4>Poin bahasan</h4><p>Kebutuhan gas booster compressor pada turbin gas (menambah 3%–5% daya parasitik) vs tekanan gas rendah pada mesin torak; isolasi suara enclosure akustik (di bawah 75–85 dBA pada 1 meter) dan peredam getaran pegas (spring isolator) pada mesin gas; ventilasi ruang mesin.</p>

  <h4>Definisi &amp; notasi</h4><p>Balance of Plant (BOP) mencakup seluruh fasilitas pendukung di luar paket mesin utama: perpipaan, ducting, penyaring udara masuk, peredam bising, dan sistem kontrol.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pastikan anggaran CAPEX memasukkan biaya BOP (lazim 30%–50% tambahan di atas harga mesin kosong) agar tidak terjadi pembengkakan anggaran mendadak.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah proyek turbin gas mini gagal menepati anggaran karena tidak memasukkan biaya kompresor gas tekanan tinggi dan peredam akustik ruang mesin dekat pemukiman warga. Latihan: identifikasi empat komponen BOP kritis yang wajib masuk dalam dokumen tender CHP.</p>

  <h4>Batas Cakupan</h4><p>Pengukuran baku mutu kebisingan lingkungan kerja merujuk pada rumpun K3 dan Ergonomi Industri.</p>

  <h4>Keterkaitan</h4><p>Melengkapi akurasi kalkulasi CAPEX pada Bab 20. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 2–3.</p>

  <h4>Kesalahan umum</h4><p>Menempatkan mesin gas torak tanpa fondasi inersia terpisah tepat di samping instrumen laboratorium sensitif getaran.</p>

  </details>

  <details>
  <summary><h3>E. Perawatan Berkala, Overhaul, dan Ketersediaan (Availability)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan jadwal pemeliharaan rutin, penggantian suku cadang besar, dan durasi shutdown mesin vs turbin gas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat memasukkan biaya kontrak layanan jangka panjang (LTSA) dan faktor ketersediaan aktual ke dalam analisis proyek.</p>

  <h4>Poin bahasan</h4><p>Mesin gas membutuhkan ganti oli, busi, dan pemeriksaan katup rutin setiap 2.000–4.000 jam dengan overhaul mayor di 40.000–60.000 jam; turbin gas berjalan panjang dengan inspeksi boroskop tahunan dan overhaul mayor lebih jarang namun biaya sekali overhaul lebih tinggi; target ketersediaan 92%–97%.</p>

  <h4>Definisi &amp; notasi</h4><p>Availability (%) = [Jam siap operasi / Total jam setahun] x 100%, harus diperhitungkan bersama kebutuhan unit cadangan.</p>

  <h4>Rumus &amp; prosedur</h4><p>Gunakan angka 7.500–8.000 jam operasi per tahun (bukan 8.760 jam penuh) dalam memproyeksikan penghematan listrik dan panas guna menyisakan margin perawatan terjadwal.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: kontrak LTSA memberi kepastian biaya perawatan tetap per kWh (misal Rp180–Rp280/kWh) sehingga risiko keuangan pemilik pabrik akibat kegagalan komponen mahal dapat ditekan. Latihan: bandingkan dampak finansial dari 1 minggu shutdown tak terencana pada mesin tunggal vs dua mesin paralel.</p>

  <h4>Batas Cakupan</h4><p>Strategi perawatan prediktif (analisis oli dan getaran) dibahas lebih dalam pada rumpun Manajemen Perawatan dan RCM.</p>

  <h4>Keterkaitan</h4><p>Menghubungkan keandalan mekanis dengan evaluasi kelayakan Bab 20. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 2–3.</p>

  <h4>Kesalahan umum</h4><p>Menghitung payback sistem CHP dengan asumsi nol hari henti pemeliharaan selama 15 tahun berturut-turut.</p>

  </details>

  <details>
  <summary><h3>F. Kontrol Emisi Gas Buang: Lean-Burn, Katalis SCR, dan CO</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kepatuhan emisi udara (NOx, CO, dan formaldehid) pada pembangkit kogenerasi pabrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami opsi pengendalian emisi internal ruang bakar maupun pengolahan hilir (after-treatment).</p>

  <h4>Poin bahasan</h4><p>Teknologi pembakaran kurus (lean-burn) pada mesin gas dan Dry Low NOx (DLN) pada turbin gas untuk menekan NOx di sumber; penggunaan katalis oksidasi (untuk CO/VOC) dan Selective Catalytic Reduction (SCR berbahan urea/amonia) di saluran gas buang bila batas emisi daerah sangat ketat.</p>

  <h4>Definisi &amp; notasi</h4><p>Pengukuran emisi gas buang cerobong wajib dikoreksi terhadap kadar oksigen referensi standar (lazim 5% O2 untuk mesin dan 15% O2 untuk turbin).</p>

  <h4>Rumus &amp; prosedur</h4><p>Verifikasi sejak awal batas emisi setempat agar biaya tambahan unit SCR dan reagen urea tidak mengejutkan di akhir perancangan.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: jika batas emisi kawasan industri menuntut NOx di bawah 250 mg/Nm³ pada 5% O2, mesin gas lean-burn modern umumnya langsung lolos tanpa unit SCR mahal. Latihan: sebutkan mengapa biaya ruang SCR harus dipertimbangkan saat merancang tinggi cerobong dan WHB.</p>

  <h4>Batas Cakupan</h4><p>Baku mutu emisi nasional terkini wajib diverifikasi pada peraturan kementerian lingkungan hidup yang berlaku.</p>

  <h4>Keterkaitan</h4><p>Menjamin kelancaran perizinan lingkungan pada tahap studi kelayakan Bab 20. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 2–3.</p>

  <h4>Kesalahan umum</h4><p>Membandingkan angka konsentrasi NOx mentah di layar analyzer tanpa mengoreksinya ke nilai oksigen referensi yang ditetapkan regulasi.</p>

  </details>

  <details>
  <summary><h3>G. Ringkasan Matriks Seleksi: Mesin Gas vs Turbin Gas</h3></summary>

  <p><strong>Catatan:</strong> Merangkum kriteria penentu cepat antara memilih reciprocating engine dan combustion turbine untuk industri Indonesia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu memilih satu kandidat prime mover utama dari data awal kapasitas daya, tekanan uap, dan profil beban.</p>

  <h4>Poin bahasan</h4><p>Faktor penentu utama: ukuran listrik (di bawah 5 MW cenderung mesin gas; di atas 5–10 MW sangat kuat turbin gas), rasio P/H (tinggi → mesin; sedang → turbin), suhu panas yang diminta (air hangat/LP steam → mesin; MP/HP steam &amp; drying → turbin), serta profil variasi beban.</p>

  <h4>Definisi &amp; notasi</h4><p>Matriks seleksi cepat meminimalkan waktu studi pra-kelayakan sebelum masuk ke penawaran vendor.</p>

  <h4>Rumus &amp; prosedur</h4><p>Beri skor bobot untuk lima kriteria kunci fasilitas Anda (daya listrik, kebutuhan uap HP, fluktuasi beban, tekanan gas lokal, dan ruang perawatan).</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik susu berbeban listrik 2 MW dengan permintaan uap 8 bar dan air panas 85 derajat Celsius cenderung memilih mesin gas torak, sedangkan pabrik pulp dan kertas 25 MW dengan kebutuhan uap kering masif condong ke turbin gas atau turbin uap biomassa. Latihan: gunakan matriks untuk memilih prime mover bagi pabrik kimia skala 8 MW.</p>

  <h4>Batas Cakupan</h4><p>Pada sebagian fasilitas khusus, sistem gabungan (combined cycle) atau turbin uap tekanan balik (Bab 16) tetap lebih unggul.</p>

  <h4>Keterkaitan</h4><p>Mengantar perbandingan menuju penggerak utama lain (turbin uap, mikroturbin, fuel cell) pada Bab 16. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 2–3.</p>

  <h4>Kesalahan umum</h4><p>Memilih teknologi CHP hanya berdasarkan kesukaan merek pemasok tanpa memeriksa rasio P/H dan profil beban aktual.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Teknologi Penggerak Utama CHP II: Turbin Uap, Mikroturbin, dan Fuel Cell</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi katalog U.S. EPA dengan meninjau turbin uap tekanan balik/ekstraksi, mikroturbin modular, sel bahan bakar, serta paket CHP skala kecil.</p>

  <details>
  <summary><h3>A. Turbin Uap Tekanan Balik (Back-Pressure Steam Turbine)</h3></summary>

  <p><strong>Catatan:</strong> Mengubah pemborosan ekspansi katup penurun tekanan (PRV) menjadi listrik gratis pada pabrik yang sudah memiliki ketel bertekanan lebih tinggi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat menghitung potensi daya listrik yang terbuang saat uap melewati PRV dan menilai kelayakan turbin tekanan balik.</p>

  <h4>Poin bahasan</h4><p>Turbin uap tekanan balik tidak membutuhkan kondensor vakum sehingga hampir 100% panas sisa uap dikirim utuh ke proses (efisiensi total sangat tinggi); sangat cocok menggantikan atau berjalan paralel dengan PRV di pabrik gula, sawit, kertas, dan kimia; rasio P/H rendah (0,1–0,3).</p>

  <h4>Definisi &amp; notasi</h4><p>Daya listrik potensial W_turbin = m_uap x (h_in - h_out_s) x eta_isentropik x eta_mekanis_generator.</p>

  <h4>Rumus &amp; prosedur</h4><p>Cari setiap PRV besar yang menurunkan tekanan uap di atas 5 bar secara terus-menerus (misal dari ketel 25 bar ke header proses 4 bar); evaluasi potensi pemasangan turbin uap mini sebagai pengganti paralel.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik kimia menurunkan uap 15 ton/jam (4,17 kg/s) dari 20 bar jenuh ke 4 bar jenuh melalui PRV; dengan turbin uap tekanan balik (eta isentropik 65% dan eta generator 95%), dengan penurunan entalpi isentropik sekitar 265–290 kJ/kg (nilai tengah 275 kJ/kg), dapat dibangkitkan sekitar 680–740 kW listrik (titik tengah sekitar 708 kW) secara terus-menerus hampir tanpa tambahan bahan bakar. Latihan: identifikasi apakah PRV tetap harus dipasang sebagai jalur bypass otomatis.</p>

  <h4>Batas Cakupan</h4><p>Desain sudu turbin dan sistem gubernur hidrolik rinci dibahas pada rumpun Turbin, Pompa, dan Kompresor.</p>

  <h4>Keterkaitan</h4><p>Berhubungan erat dengan keseimbangan header uap bertingkat HP/MP/LP pada Buku 54. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 4.</p>

  <h4>Kesalahan umum</h4><p>Melepas PRV eksisting seluruhnya setelah memasang turbin uap sehingga saat turbin dirawat aliran uap proses pabrik terputus total.</p>

  </details>

  <details>
  <summary><h3>B. Turbin Uap Ekstraksi-Kondensasi untuk Fleksibilitas Beban</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keuntungan menggabungkan pembangkitan listrik independen dengan pengambilan uap proses di tengah tahap ekspansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami trade-off fleksibilitas tinggi terhadap kehilangan panas di kondensor vakum pada mode ekstraksi-kondensasi.</p>

  <h4>Poin bahasan</h4><p>Uap sebagian diekstraksi pada tekanan proses (MP/LP), sisanya terus berekspansi ke kondensor vakum untuk memaksimalkan listrik; sangat lazim pada pabrik gula, kelapa sawit, dan kertas berskala besar berbahan bakar biomassa.</p>

  <h4>Definisi &amp; notasi</h4><p>Mode ekstraksi memadukan keunggulan thermal-following dan kemampuan menjaga pasokan listrik saat beban uap proses turun.</p>

  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kapasitas kondensor dan menara pendingin tambahan karena panas yang lolos ke kondensor terbuang seluruhnya ke atmosfer.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik kelapa sawit membakar fiber dan cangkang pada ketel 45 bar lalu memutar turbin ekstraksi-kondensasi 10 MW; saat pabrik sedang tidak mengolah buah penuh, uap dialihkan ke sisi kondensasi agar pasokan listrik tetap stabil. Latihan: bandingkan efisiensi total CHP antara turbin back-pressure dan turbin condensing.</p>

  <h4>Batas Cakupan</h4><p>Kontrol kimia air kondensor dan vakum ejektor dibahas dalam literatur pembangkit daya dan Buku 57.</p>

  <h4>Keterkaitan</h4><p>Menutup perbandingan opsi turbin uap industri dalam kerangka CHP. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 4.</p>

  <h4>Kesalahan umum</h4><p>Menyalahkan rendahnya efisiensi total sistem saat mode kondensasi aktif penuh karena lupa bahwa kondensor memang membuang panas laten ke menara pendingin.</p>

  </details>

  <details>
  <summary><h3>C. Mikroturbin Gas untuk Beban Kecil dan Biogas Berskala Terbatas</h3></summary>

  <p><strong>Catatan:</strong> Meninjau unit modular 30–300 kW dengan bantalan udara (air bearings) bebas oli pelumas dan emisi sangat rendah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat menilai kecocokan mikroturbin untuk fasilitas komersial, rumah sakit, hotel, atau IPAL biogas skala kecil.</p>

  <h4>Poin bahasan</h4><p>Tanpa oli pelumas dan air pendingin jaket (air-cooled); desain sangat kompak dan getaran minim; efisiensi listrik moderat (26%–33% LHV) dengan recuperator internal; kemudahan digabung secara modular (misal 4 × 65 kW) untuk redundansi tinggi.</p>

  <h4>Definisi &amp; notasi</h4><p>Karena tidak memerlukan air pendingin mesin, seluruh panas buang berada dalam satu aliran gas bersih bersuhu sekitar 250–300 derajat Celsius.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pertimbangkan biaya investasi per kW yang relatif tinggi dibanding mesin gas kecil; mikroturbin paling menarik di area dengan standar kebisingan dan emisi sangat ketat atau sumber biogas terisolasi.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: fasilitas pengolahan air limbah kota skala menengah memanfaatkan tiga mikroturbin 65 kW berbahan bakar biogas untuk menghidupkan blower aerasi dan memanaskan tangki digester dengan biaya perawatan sangat ringan. Latihan: sebutkan dua keuntungan bantalan udara (air bearing) pada mikroturbin.</p>

  <h4>Batas Cakupan</h4><p>Kepekaan debu halus pada penyaring udara masuk dan tekanan kompresor gas tetap wajib diperhatikan.</p>

  <h4>Keterkaitan</h4><p>Melengkapi pilihan skala mikro di katalog U.S. EPA. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 5.</p>

  <h4>Kesalahan umum</h4><p>Memasang mikroturbin di lingkungan pabrik berat berdebu tebal tanpa filtrasi udara masuk ekstra yang menyumbat recuperator internalnya.</p>

  </details>

  <details>
  <summary><h3>D. Sel Bahan Bakar (Fuel Cell CHP) Tanpa Pembakaran</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan pembangkit elektrokimia efisiensi listrik tinggi (40%–60%) dan emisi NOx/SOx nyaris nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami status komersial, keunggulan lingkungan, dan kendala biaya modal tinggi pada teknologi fuel cell industri.</p>

  <h4>Poin bahasan</h4><p>Jenis umum stasioner: PAFC (asam fosfat, suhu 180–200 derajat Celsius), MCFC (karbonat cair, 650 derajat Celsius), dan SOFC (oksida padat, 700–1.000 derajat Celsius); menghasilkan listrik DC yang diubah ke AC lewat inverter; sensitivitas ekstrem terhadap pengotor sulfur dan klorida.</p>

  <h4>Definisi &amp; notasi</h4><p>Fuel cell mengonversi energi kimia hidrogen/gas alam ter-reforming langsung menjadi listrik tanpa batas siklus Carnot mesin kalor.</p>

  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya investasi dan umur pakai stack (biasanya butuh penggantian stack tiap 5–10 tahun) terhadap nilai insentif karbon atau keandalan daya kritis (seperti data center).</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pusat data atau rumah sakit besar di negara berinsentif energi bersih memilih fuel cell SOFC karena mampu berjalan kontinu sangat tenang dengan emisi lokal hampir nol. Latihan: jelaskan mengapa sulfur pada gas alam wajib dibersihkan hingga tingkat ppb sebelum masuk fuel cell.</p>

  <h4>Batas Cakupan</h4><p>Teknologi elektrolisis produksi hidrogen hijau dan kimia elektrokimia berada di luar cakupan pengantar Buku 60.</p>

  <h4>Keterkaitan</h4><p>Menutup daftar lima prime mover utama dalam U.S. EPA Catalog of CHP Technologies. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 6.</p>

  <h4>Kesalahan umum</h4><p>Mengabaikan biaya penggantian tumpukan sel (stack replacement cost) dalam proyeksi OPEX 15 tahun.</p>

  </details>

  <details>
  <summary><h3>E. Paket CHP Terintegrasi (Packaged CHP Systems)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keuntungan pembelian sistem pra-rekayasa (skid-mounted) yang sudah dirakit dan diuji di pabrik pemasok.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami penghematan waktu rekayasa, risiko pemasangan, dan kepastian garansi kinerja dari unit paket modular.</p>

  <h4>Poin bahasan</h4><p>Menurut Section 7 U.S. EPA Catalog of CHP Technologies, unit paket menyatukan mesin/turbin, generator, penukar kalor, peredam suara, pompa sirkulasi, dan panel kontrol dalam satu kontainer akustik siap sambung (plug-and-play); cocok untuk kapasitas 50 kW hingga 2 MW.</p>

  <h4>Definisi &amp; notasi</h4><p>Sistem paket memangkas waktu konstruksi dan risiko ketidaksesuaian antar-komponen di lapangan.</p>

  <h4>Rumus &amp; prosedur</h4><p>Tetap verifikasi sambungan batas paket (battery limit): saluran gas masuk, pipa air panas keluar, pembuangan knalpot, ventilasi udara ruang, dan koneksi kabel listrik ke panel LVMDP pabrik.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: hotel dan rumah sakit besar memilih paket CHP kontainer 400 kWe yang hanya memerlukan waktu pemasangan di lokasi kurang dari 3 minggu dibanding merakit komponen terpisah selama berbulan-bulan. Latihan: sebutkan dua keuntungan dan satu keterbatasan ruang dari paket CHP dalam kontainer.</p>

  <h4>Batas Cakupan</h4><p>Pastikan ketersediaan teknisi lokal dan suku cadang resmi di Indonesia sebelum memilih merek paket impor.</p>

  <h4>Keterkaitan</h4><p>Mempersiapkan pertimbangan praktis menuju integrasi trigenerasi (Bab 17). Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies, Section 7.</p>

  <h4>Kesalahan umum</h4><p>Mengasumsikan harga paket kontainer sudah mencakup fondasi beton, crane angkat berat, pipa penghubung ke ketel, dan biaya uji laik operasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Trigenerasi (CCHP): Listrik, Panas, dan Dingin Terpadu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penggabungan pembangkit listrik CHP dengan absorption chiller untuk menghasilkan pendinginan proses atau tata udara (CCHP) yang sangat relevan di iklim tropis Indonesia.</p>

  <details>
  <summary><h3>A. Arsitektur Dasar Trigenerasi (Combined Cooling, Heat, and Power)</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan prime mover CHP, pemulih panas (WHB/heat exchanger), dan absorption chiller dalam satu sistem fleksibel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menggambar diagram blok aliran energi CCHP dan menjelaskan peran katup pengalih panas.</p>

  <h4>Poin bahasan</h4><p>Aliran energi listrik menuju beban pabrik; panas buang saat jam produksi dialihkan ke pemanas proses atau pencucian; kelebihan panas saat permintaan panas turun dialihkan ke absorption chiller untuk memenuhi beban AC gedung atau pendinginan awal proses (pre-chilling).</p>

  <h4>Definisi &amp; notasi</h4><p>Efisiensi total trigenerasi dapat tetap tinggi di atas 70%–80% sepanjang tahun meskipun kebutuhan pemanas ruangan nol di negara tropis.</p>

  <h4>Rumus &amp; prosedur</h4><p>Lakukan neraca tiga beban simultan (listrik, panas, dingin) per jam selama seminggu khas guna melihat seberapa besar kapasitas absorption chiller dapat menyerap panas sisa CHP.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: fasilitas farmasi dan makanan di kawasan tropis menggunakan CCHP berbasis mesin gas 1 MW: listrik untuk ruang produksi, panas air jaket untuk sterilisasi dan absorption chiller AC kantor, serta gas buang untuk uap proses. Latihan: sebutkan satu keunggulan utama CCHP dibanding CHP murni di wilayah khatulistiwa.</p>

  <h4>Batas Cakupan</h4><p>Perancangan detail instalasi pipa air dingin (chilled water loop) dibahas pada Buku 56.</p>

  <h4>Keterkaitan</h4><p>Mengintegrasikan langsung konsep CHP (Bab 14–16) dengan absorption chiller (Bab 12). Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies; Kemp (2007) Bab 5.</p>

  <h4>Kesalahan umum</h4><p>Memasang sistem CCHP di pabrik yang tidak memiliki beban pendinginan gedung maupun proses yang cukup stabil sepanjang hari.</p>

  </details>

  <details>
  <summary><h3>B. Pemanfaatan CCHP untuk Pendinginan Udara Masuk Turbin (TIAC)</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan sebagian kecil energi dingin CCHP untuk mendinginkan udara masuk turbin gas saat siang hari panas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami bagaimana Inlet Air Cooling memulihkan daya listrik turbin gas yang hilang akibat cuaca tropis.</p>

  <h4>Poin bahasan</h4><p>Turbine Inlet Air Cooling (TIAC) menurunkan suhu udara masuk dari 34 derajat Celsius ke 10–15 derajat Celsius; meningkatkan kerapatan massa udara sehingga laju alir massa kompresor naik dan daya listrik turbin bertambah 10%–20% tepat saat beban puncak siang hari.</p>

  <h4>Definisi &amp; notasi</h4><p>TIAC dengan absorption chiller memanfaatkan panas buang turbin sendiri untuk menjaga kapasitas turbin tidak anjlok di tengah terik siang.</p>

  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio daya tambahan listrik turbin terhadap tambahan biaya modal koil pendingin udara masuk, filter embun, dan beban menara pendingin ekstra.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin gas CHP 10 MW di kawasan pesisir yang turun dayanya ke 8,8 MW saat suhu siang 35 derajat Celsius dapat dipulihkan kembali melampaui 10 MW menggunakan TIAC berbasis absorption chiller. Latihan: sebutkan dua keuntungan dan satu risiko embun beku/korosi bilah kompresor pada sistem TIAC.</p>

  <h4>Batas Cakupan</h4><p>Alternatif evaporative fogging lebih murah modal namun menuntut air demineralisasi sangat murni (Buku 57) dan terbatas di udara tropis yang sudah sangat lembap.</p>

  <h4>Keterkaitan</h4><p>Mengatasi kelemahan derating tropis turbin gas pada Bab 15.C. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies; Kemp (2007) Bab 5.</p>

  <h4>Kesalahan umum</h4><p>Memasang sistem pendingin udara masuk evaporatif biasa di kota pesisir berkelembapan 85% di mana ruang penurunan suhu bola basah sangat sempit.</p>

  </details>

  <details>
  <summary><h3>C. Distribusi Beban Hibrida: Absorption Chiller + Electric Chiller</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan strategi menggabungkan chiller serap berbasis panas buang sebagai beban dasar dengan chiller listrik sebagai beban puncak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu merancang rasio kapasitas hibrida agar kedua jenis chiller bekerja pada efisiensi tertinggi tanpa pemborosan air pendingin.</p>

  <h4>Poin bahasan</h4><p>Absorption chiller mengambil beban dasar stabil dari panas buang gratis CHP; electric chiller ber-VFD efisiensi tinggi (COP 5–6) menangani puncak beban siang hari dan menjaga keandalan saat CHP berhenti perawatan; penurunan risiko ketergantungan tunggal.</p>

  <h4>Definisi &amp; notasi</h4><p>Konfigurasi hibrida menghindari pembelian absorption chiller terlalu besar yang hanya menganggur atau memaksa pembakaran gas ekstra.</p>

  <h4>Rumus &amp; prosedur</h4><p>Gunakan kurva durasi beban pendinginan (cooling load duration curve) untuk membagi porsi beban dasar (absorption) dan puncak (electric).</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: gedung pabrik membutuhkan puncak 600 RT namun beban malam stabil 200 RT; pemasangan 200 RT absorption chiller (digerakkan panas buang CHP) ditambah 450 RT electric chiller memberi efisiensi total dan fleksibilitas cadangan paling ekonomis. Latihan: hitung manfaat cadangan (redundancy) bila salah satu sumber energi terganggu.</p>

  <h4>Batas Cakupan</h4><p>Optimasi kontrol staging chiller otomatis dibahas dalam Buku 56.</p>

  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan biaya menara pendingin hibrida pada Bab 12.E. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies; Kemp (2007) Bab 5.</p>

  <h4>Kesalahan umum</h4><p>Memaksa absorption chiller menanggung 100% beban puncak sehingga saat CHP berhenti overhaul seluruh ruang produksi kehilangan pendinginan.</p>

  </details>

  <details>
  <summary><h3>D. Penggunaan Penyimpanan Energi Termal (TES) Dingin dan Panas</h3></summary>

  <p><strong>Catatan:</strong> Menyelaraskan perbedaan waktu puncak beban listrik dan puncak kebutuhan air dingin atau air panas menggunakan tangki penyimpan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami bagaimana tangki air dingin/panas terstratifikasi memperhalus operasi CHP dan menghindari pemborosan start-stop.</p>

  <h4>Poin bahasan</h4><p>Tangki air dingin terstratifikasi (chilled water TES) menyimpan dingin pada malam hari untuk dipakai saat siang; tangki air panas (hot water TES) menyimpan panas buang mesin gas untuk lonjakan pencucian pagi; pemisahan termoklin vertikal mencegah pencampuran suhu.</p>

  <h4>Definisi &amp; notasi</h4><p>Volume tangki TES V = Q_simpan / (rho x c_p x delta_T), dengan delta T lazim 6–10 K untuk chilled water dan 25–40 K untuk hot water.</p>

  <h4>Rumus &amp; prosedur</h4><p>Hitung kebutuhan ruang lahan dan ketebalan isolasi tangki sebelum memutuskan investasi TES pada pabrik lahan sempit.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik susu membutuhkan air dingin besar untuk pendinginan pasca-pasteurisasi hanya 3 jam tiap pagi; tangki TES air dingin memungkinkan chiller kecil dan CHP berjalan rata 12 jam sebelumnya dengan efisiensi penuh. Latihan: hitung volume tangki chilled water (delta T 8 K) untuk menyimpan energi dingin sebesar 1.000 kWh_th.</p>

  <h4>Batas Cakupan</h4><p>Tidak membahas sistem penyimpan es (ice thermal storage) bersuhu di bawah nol derajat Celsius.</p>

  <h4>Keterkaitan</h4><p>Menyelesaikan kendala ketidakserempakan waktu yang diperkenalkan pada Bab 2.D dan Bab 6.E. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies; Kemp (2007) Bab 5.</p>

  <h4>Kesalahan umum</h4><p>Mengabaikan rancangan diffuser aliran masuk lambat pada tangki TES sehingga terjadi pencampuran turbulen yang merusak lapisan stratifikasi suhu.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Jejak Karbon dan Penghematan Biaya Total CCHP</h3></summary>

  <p><strong>Catatan:</strong> Menghitung pengurangan emisi gas rumah kaca (kg CO2e) dari sistem trigenerasi dibandingkan listrik jaringan dan chiller listrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel perbandingan energi, emisi, dan biaya tahunan antara sistem konvensional vs CCHP.</p>

  <h4>Poin bahasan</h4><p>Gunakan faktor emisi grid listrik lokal terbaru (misal kg CO2/kWh PLN regional) terhadap faktor emisi gas alam (sekitar 0,20 kg CO2/kWh_th); cek apakah rasio emisi jaringan benar-benar cukup tinggi agar CHP berbasis gas menurunkan jejak karbon.</p>

  <h4>Definisi &amp; notasi</h4><p>Penghematan emisi karbon bersih = Emisi sistem terpisah (listrik + gas ketel) - Emisi bahan bakar total CCHP.</p>

  <h4>Rumus &amp; prosedur</h4><p>Lakukan perhitungan pada skenario beban tahunan realistis (termasuk rugi beban parsial dan tambahan daya pompa/menara pendingin) untuk mendapatkan angka kredibel.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: bila grid listrik lokal didominasi batu bara (emisi tinggi ~0,8 kg CO2/kWh), CCHP berbahan bakar gas alam memangkas emisi karbon secara dramatis; sebaliknya bila grid didominasi hidro/panas bumi sangat rendah karbon, keunggulan emisi CCHP menurun tajam. Latihan: hitung perubahan emisi karbon bersih saat mengganti listrik 1 MW (0,8 kg CO2/kWh) dengan CCHP yang mengonsumsi 2,5 MW gas alam (0,2 kg CO2/kWh) sambil menggantikan ketel 1,2 MW gas.</p>

  <h4>Batas Cakupan</h4><p>Aturan pelaporan inventarisasi emisi Scope 1 dan Scope 2 mengacu pada GHG Protocol terbaru.</p>

  <h4>Keterkaitan</h4><p>Menghubungkan sistem trigenerasi dengan evaluasi strategis pabrik rendah emisi (Buku 52/61). Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies; Kemp (2007) Bab 5.</p>

  <h4>Kesalahan umum</h4><p>Mengklaim sistem CCHP otomatis nol karbon atau selalu lebih hijau tanpa memeriksa faktor emisi grid listrik lokal yang digantikan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Integrasi CHP dan Utilitas Pabrik Menggunakan Pinch Analysis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan teori Bab 5 Ian C. Kemp (2007) untuk menempatkan sistem kogenerasi dan pompa panas secara tepat di sepanjang Grand Composite Curve (GCC) pabrik.</p>

  <details>
  <summary><h3>A. Prinsip Penempatan Benar (Appropriate Placement) CHP di Atas Pinch</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan hukum emas termodinamika mengapa kogenerasi hanya memberikan efisiensi marjinal penuh ketika panas buangnya masuk di atas titik Pinch.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan secara visual pada grafik GCC apakah mesin CHP ditempatkan dengan benar atau salah.</p>

  <h4>Poin bahasan</h4><p>CHP tepat sasaran = menyuplai panas buang ke area defisit panas (di atas Pinch), menghasilkan penghematan bahan bakar marjinal mendekati 100%; CHP salah tempat = menyuplai panas di bawah Pinch, hanya menumpuk panas buang ekstra yang akhirnya dibuang ke menara pendingin.</p>

  <h4>Definisi &amp; notasi</h4><p>Appropriate placement menurut Kemp (2007) menuntut agar sistem kogenerasi menggeser beban utilitas pemanas Q_Hmin secara langsung.</p>

  <h4>Rumus &amp; prosedur</h4><p>Gambarkan profil suhu keluar panas buang CHP (misal gas buang turbin atau uap LP) sebagai kotak persegi panjang terhadap grafik GCC pabrik.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: jika Pinch dingin pabrik berada di 120 derajat Celsius, uap keluaran turbin 140 derajat Celsius berada tepat di atas Pinch sehingga 100% panasnya terpakai berguna; jika diletakkan pada suhu 90 derajat Celsius di bawah Pinch, seluruh panas CHP terbuang percuma. Latihan: tunjukkan efek penempatan salah terhadap kebutuhan pendingin Q_Cmin.</p>

  <h4>Batas Cakupan</h4><p>Jika panas buang mesin gas terbagi pada dua tingkat suhu (90 dan 400 derajat Celsius), masing-masing wajib diuji terpisah terhadap titik Pinch.</p>

  <h4>Keterkaitan</h4><p>Mengintegrasikan langsung teori GCC Bab 4.D dengan teknologi CHP Bab 14–16. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 5.</p>

  <h4>Kesalahan umum</h4><p>Memasang kogenerasi tanpa melihat kurva kebutuhan panas di atas titik Pinch sehingga panas buangnya bertabrakan dengan panas buang proses yang sudah ada.</p>

  </details>

  <details>
  <summary><h3>B. Penempatan Benar Pompa Panas Melintasi Titik Pinch</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa pompa panas hanya hemat secara termodinamika bila menyerap panas di bawah Pinch dan melepasnya di atas Pinch.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu membedakan tiga skenario penempatan pompa panas pada GCC dan membuktikan mana yang efektif.</p>

  <h4>Poin bahasan</h4><p>Skenario benar (across the pinch): mengambil panas surplus di bawah Pinch dan mengangkatnya ke zona defisit di atas Pinch (mengurangi Q_Cmin dan Q_Hmin sekaligus); Skenario salah 1 (keduanya di atas Pinch): hanya mengganti panas bahan bakar dengan listrik mahal; Skenario salah 2 (keduanya di bawah Pinch): hanya menambah beban menara pendingin.</p>

  <h4>Definisi &amp; notasi</h4><p>Hanya penempatan melintasi Pinch yang memberikan manfaat ganda pemotongan beban pemanas sekaligus beban pendingin.</p>

  <h4>Rumus &amp; prosedur</h4><p>Periksa selisih suhu antara sumber di bawah Pinch dan penerima di atas Pinch pada GCC; pastikan temperature lift cukup kecil sehingga COP pompa panas tetap menguntungkan.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: mengambil 300 kW panas buang dari air limbah 40 derajat Celsius (bawah Pinch) lalu menaikkannya menjadi air panas 75 derajat Celsius (atas Pinch) memotong kebutuhan uap ketel sekaligus beban pendingin limbah secara bersamaan. Latihan: gambarkan posisi tiga panah pompa panas (benar vs salah) pada diagram GCC sederhana.</p>

  <h4>Batas Cakupan</h4><p>Biaya listrik tinggi terhadap gas tetap dapat mengalahkan manfaat termodinamika bila lift suhu terlalu besar.</p>

  <h4>Keterkaitan</h4><p>Menyempurnakan analisis pompa panas industri pada Bab 12.A. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 5.</p>

  <h4>Kesalahan umum</h4><p>Memasang pompa panas yang mengambil panas dari aliran atas Pinch sehingga secara tidak langsung hanya menggandakan tagihan listrik pabrik.</p>

  </details>

  <details>
  <summary><h3>C. Pengantar Total Site Analysis untuk Pabrik Multi-Unit</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan konsep menghubungkan beberapa unit pabrik berbeda melalui sistem header uap bersama (HP, MP, LP).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami bagaimana panas buang unit A yang tidak terpakai di dalam unit A dapat dikirim ke unit B melalui jaringan uap pabrik.</p>

  <h4>Poin bahasan</h4><p>Perbedaan integrasi internal satu proses terhadap integrasi total site lewat utilitas terpusat; penggabungan profil sumber (excess heat) dan profil penerima (heat sink) lintas gedung; optimalisasi tekanan header uap guna membuka potensi turbin uap tambahan.</p>

  <h4>Definisi &amp; notasi</h4><p>Total Site Profile (TSP) memisahkan peluang integrasi langsung dalam satu unit dari integrasi tak langsung lewat media uap pabrik.</p>

  <h4>Rumus &amp; prosedur</h4><p>Susun daftar setiap unit pabrik yang menghasilkan uap atau panas berlebih dan setiap unit yang membutuhkan uap; evaluasi apakah jaringan header uap eksisting dapat menampung perpindahan panas tersebut.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: kilang minyak atau kawasan industri terpadu memanfaatkan panas berlebih unit reaktor eksotermis di Gedung A untuk membangkitkan uap MP yang dikirim ke menara distilasi di Gedung B. Latihan: sebutkan satu tantangan fisik saat menggabungkan dua unit pabrik terpisah sejauh 300 meter.</p>

  <h4>Batas Cakupan</h4><p>Pemodelan Total Site Profiles penuh pada kawasan multi-pabrik menuntut perangkat lunak khusus dan kajian lintas perusahaan.</p>

  <h4>Keterkaitan</h4><p>Menghubungkan sistem header uap pabrik pada Buku 54 dengan konsep Pinch Bab 4. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 5.</p>

  <h4>Kesalahan umum</h4><p>Menganggap setiap unit proses harus seimbang panasnya secara mandiri tanpa memanfaatkan jaringan header uap terpusat pabrik.</p>

  </details>

  <details>
  <summary><h3>D. Penggabungan CHP dengan Heat Recovery Proses (Jangan Bersaing!)</h3></summary>

  <p><strong>Catatan:</strong> Mencegah konflik klasik di mana proyek heat recovery dan proyek CHP saling memakan penghematan satu sama lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan analisis yang benar: efisiensi proses dan heat recovery terlebih dahulu, baru penetapan ukuran CHP.</p>

  <h4>Poin bahasan</h4><p>Jika pabrik memasang CHP terlalu besar sebelum menjalankan penghematan uap dan heat recovery (Buku 54 &amp; Bab 7–9), nantinya saat proyek efisiensi dijalankan, CHP menjadi kebesaran dan terpaksa membuang panas; lakukan pengurangan permintaan (demand reduction) dulu sebelum memasang pembangkit baru.</p>

  <h4>Definisi &amp; notasi</h4><p>Prinsip baku manajemen energi: 'reduce demand first, optimize recovery second, supply efficiently (CHP) third'.</p>

  <h4>Rumus &amp; prosedur</h4><p>Revisi kurva kebutuhan uap dan listrik pabrik setelah dikurangi estimasi proyek penghematan pasti (kebocoran uap, economizer, isolasi) sebelum mengunci spesifikasi ukuran MW mesin CHP.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik awalnya berencana membeli turbin gas CHP 8 MW untuk kebutuhan uap 20 ton/jam; setelah audit steam trap (Buku 54) dan pemulihan panas air cucian menurunkan kebutuhan uap menjadi 14 ton/jam, ukuran CHP yang optimal turun ke 5 MW sehingga menghemat puluhan miliar rupiah biaya modal awal. Latihan: jelaskan risiko finansial jika urutan ini dibalik.</p>

  <h4>Batas Cakupan</h4><p>Pada pabrik yang sedang berkembang pesat, cadangan pertumbuhan beban 10%–20% boleh dipertimbangkan secara terukur.</p>

  <h4>Keterkaitan</h4><p>Menjaga konsistensi integrasi dengan proyek audit energi Buku 53. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 5.</p>

  <h4>Kesalahan umum</h4><p>Menghitung kelayakan CHP menggunakan beban uap boros sebelum audit uap dan isolasi selesai dikerjakan.</p>

  </details>

  <details>
  <summary><h3>E. Integrasi Pemulihan Panas dengan Energi Terbarukan Pabrik</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji sinergi sistem CHP dan heat recovery dengan panel surya atap (PLTS), pemanas air surya, dan biomassa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami cara menyeimbangkan sumber energi terbarukan yang fluktuatif (intermiten) dengan beban panas stabil pabrik.</p>

  <h4>Poin bahasan</h4><p>PLTS atap memotong beban listrik siang hari (mempengaruhi spark spread dan mode thermal-following CHP); pemanas air surya thermal untuk pemanasan awal suhu rendah (40–70 derajat Celsius); peran penyimpanan termal (TES) dalam menyerap kelebihan produksi energi siang hari.</p>

  <h4>Definisi &amp; notasi</h4><p>Kombinasi CHP gas + PLTS atap membutuhkan aturan pengendalian otomatis agar tidak terjadi kelebihan listrik balik ke jaringan saat beban siang rendah.</p>

  <h4>Rumus &amp; prosedur</h4><p>Susun neraca beban jam-per-jam pada hari cerah terik (PLTS maksimum) dan malam hari (PLTS nol) untuk menguji kestabilan operasi pembangkit CHP.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik makanan memasang PLTS atap 1 MWp untuk siang hari ditambah mesin gas CHP 1,5 MW yang diatur mengikuti beban uap; saat PLTS memuncak tengah hari, tarikan listrik PLN turun mendekati nol tanpa mengganggu produksi uap. Latihan: sebutkan satu interaksi positif antara pemanas surya termal dan economizer ketel.</p>

  <h4>Batas Cakupan</h4><p>Perancangan detail instalasi listrik PLTS atap dibahas pada Bidang 04 Kelistrikan.</p>

  <h4>Keterkaitan</h4><p>Mempersiapkan wawasan transisi energi pabrik pada peta jalan Bab 22. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 5.</p>

  <h4>Kesalahan umum</h4><p>Menjumlahkan penghematan PLTS atap dan CHP secara terpisah seolah-olah keduanya tidak pernah beroperasi memperebutkan beban listrik yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Batas Analisis Tanpa Perangkat Lunak Komersial Penuh</h3></summary>

  <p><strong>Catatan:</strong> Merangkum dengan jujur apa yang dapat diselesaikan tuntas memakai spreadsheet dan kapan wajib melibatkan konsultan simulasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu mengelola ekspektasi manajemen terhadap akurasi studi pra-kelayakan in-house.</p>

  <h4>Poin bahasan</h4><p>Bisa dikerjakan akurat di spreadsheet: neraca entalpi satu sumber, economizer/recuperator tunggal, sizing WHB sederhana, Problem Table 4–10 aliran, serta skrining kelayakan CHP/CCHP; butuh software khusus: jaringan 20+ aliran multi-utilitas, optimasi Total Site, simulasi transien dinamis jam-per-jam setahun penuh, dan desain rinci penukar kalor mekanis (HTRI/Aspen).</p>

  <h4>Definisi &amp; notasi</h4><p>Mengetahui batas alat kerja sendiri adalah ciri profesionalisme rekayasa yang bertanggung jawab.</p>

  <h4>Rumus &amp; prosedur</h4><p>Gunakan studi spreadsheet untuk menyaring 10 ide menjadi 2–3 proyek unggulan yang bernilai tinggi sebelum mengeluarkan anggaran untuk simulasi rinci oleh konsultan atau vendor.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: tim insinyur internal merampungkan perhitungan awal Problem Table 6 aliran dan kalkulasi penghematan WHB 1,2 MW menggunakan Excel selama tiga hari, lalu mengirim spesifikasi basis desain yang tajam itu ke tiga vendor untuk penawaran rinci. Latihan: sebutkan dua risiko bila hasil spreadsheet awal langsung dijadikan kontrak lump-sum tanpa verifikasi desain rinci.</p>

  <h4>Batas Cakupan</h4><p>Aturan ini secara khusus menjawab batasan cakupan Buku 60.</p>

  <h4>Keterkaitan</h4><p>Menutup kerangka metodologi integrasi sebelum masuk ke bab tinjauan sektor industri (Bab 19) dan studi kelayakan (Bab 20). Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration, Bab 5.</p>

  <h4>Kesalahan umum</h4><p>Menghentikan perbaikan nyata di lapangan karena tim merasa tidak mampu bergerak tanpa lisensi perangkat lunak simulasi mahal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Peluang Pemulihan Panas per Sektor Industri Utama</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan titik-titik panas buang paling khas di lima sektor industri besar sebagai referensi awal cepat sebelum masuk ke studi kasus mendalam Buku 61.</p>

  <details>
  <summary><h3>A. Industri Makanan, Minuman, dan Pengolahan Kelapa Sawit</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi aliran panas buang suhu rendah-sedang yang sangat melimpah untuk pencucian, pasteurisasi, dan pengeringan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menunjuk 3–4 sumber panas buang prioritas di pabrik pangan dan agroindustri.</p>

  <h4>Poin bahasan</h4><p>Air panas buangan pasteurisasi dan sterilisasi; uap bekas evaporator dan vakum; panas kondensor mesin pendingin (desuperheater untuk air hangat 60 derajat Celsius); gas buang ketel biomassa cangkang/fiber serta biogas POME untuk CHP.</p>

  <h4>Definisi &amp; notasi</h4><p>Karena standar higiene pangan melarang kontak silang langsung, penukar kalor pelat sanitasi stainless steel 316L dan sistem loop terpisah menjadi standar wajib.</p>

  <h4>Rumus &amp; prosedur</h4><p>Prioritaskan pemulihan panas air hangat pencucian karena jam operasinya tinggi dan suhu sasarannya dekat dengan sumber.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: memanfaatkan panas buang desuperheater sistem refrigerasi amonia besar untuk memanaskan awal air umpan pembersihan CIP memangkas konsumsi uap boiler secara konsisten sepanjang tahun. Latihan: identifikasi dua tantangan fouling spesifik pada panas buang industri minyak nabati.</p>

  <h4>Batas Cakupan</h4><p>Kepatuhan keamanan pangan HACCP/GMP wajib disetujui tim jaminan mutu.</p>

  <h4>Keterkaitan</h4><p>Menghubungkan pengelolaan utilitas air pangan Buku 57 dengan pemulihan panas Buku 60. Sumber: Johnson et al. (2008); U.S. EPA (2017/2026) Catalog of CHP Technologies.</p>

  <h4>Kesalahan umum</h4><p>Memakai penukar kalor pelat baja karbon biasa untuk air bilasan pangan atau lupa menyediakan prosedur pencucian CIP rutin.</p>

  </details>

  <details>
  <summary><h3>B. Industri Tekstil, Pewarnaan, dan Garmen</h3></summary>

  <p><strong>Catatan:</strong> Menangani dua sumber panas buang raksasa pabrik tekstil: air limbah pencelupan panas dan udara buang mesin stenter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan potensi penghematan besar dari pemulihan cair-cair dan gas-gas di pabrik tekstil.</p>

  <h4>Poin bahasan</h4><p>Air limbah mesin celup (70–95 derajat Celsius) dipakai memanaskan awal air segar masuk lewat heat exchanger pelat wide-gap; udara panas mesin pengering stenter (150–200 derajat Celsius) untuk memanaskan udara masuk atau air panas melalui economizer udara-air; mitigasi fouling serat kain dan uap minyak silikon.</p>

  <h4>Definisi &amp; notasi</h4><p>Suhu tinggi yang dilepas ke IPAL juga mengganggu bakteri pengolahan biologis sehingga pemulihan panas sekaligus memperbaiki kepatuhan lingkungan.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pasang saringan lint otomatis (automatic lint screen) tepat di hulu penukar kalor air limbah agar serat kain tidak menyumbat saluran pelat.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik pencelupan memulihkan panas dari 30 m³/jam air buangan 80 derajat Celsius guna menaikkan air bersih 28 ke 58 derajat Celsius, menghemat energi lebih dari 1 MW termal sekaligus mendinginkan efluen ke batas aman IPAL. Latihan: hitung pengurangan beban termal harian untuk operasi 20 jam/hari.</p>

  <h4>Batas Cakupan</h4><p>Kualitas baku mutu efluen tekstil rinci merujuk pada regulasi sektor tekstil terkini (Buku 57).</p>

  <h4>Keterkaitan</h4><p>Aplikasi langsung teknologi gas-gas dan cair-cair pada Bab 9.D dan 9.E. Sumber: Johnson et al. (2008); U.S. EPA (2017/2026) Catalog of CHP Technologies.</p>

  <h4>Kesalahan umum</h4><p>Mengabaikan kondensasi minyak silikon pada cerobong stenter yang lengket dan mudah memicu kebakaran di dalam penukar kalor.</p>

  </details>

  <details>
  <summary><h3>C. Industri Semen, Keramik, dan Kaca (Suhu Tinggi)</h3></summary>

  <p><strong>Catatan:</strong> Meninjau peluang WHR skala megawatt dari gas buang kiln, grate cooler klinker, dan tungku lebur kaca.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami dominasi teknologi suspension preheater, regenerative burner, serta pembangkit daya WHR/ORC di industri mineral.</p>

  <h4>Poin bahasan</h4><p>Gas buang preheater semen (300–350 derajat Celsius) dan udara buang clinker cooler (250–350 derajat Celsius) untuk pembangkit listrik WHR (turbin uap atau ORC); udara buang pembakaran tungku kaca sangat panas (1.200+ derajat Celsius) melalui regenerator batu tahan api; tantangan ekstrem debu abrasif.</p>

  <h4>Definisi &amp; notasi</h4><p>Pembangkit daya pemulihan panas buang (WHRPP) pada pabrik semen modern lazim mampu memenuhi 20%–30% kebutuhan listrik seluruh pabrik.</p>

  <h4>Rumus &amp; prosedur</h4><p>Periksa kandungan debu (mg/Nm³) dan kebutuhan udara pengering batu bara/raw mill sebelum menyalurkan sisa gas panas ke unit WHR boiler.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: kiln semen kapasitas 4.000 ton klinker/hari dilengkapi WHR boiler di kedua saluran (preheater dan cooler) menghasilkan 5–7 MW listrik bersih tanpa tambahan batu bara sedikit pun. Latihan: sebutkan dua risiko keausan utama pada tabung WHB di pabrik semen.</p>

  <h4>Batas Cakupan</h4><p>Studi kasus kuantitatif terintegrasi pabrik semen dibahas lengkap pada Buku 61.</p>

  <h4>Keterkaitan</h4><p>Menghubungkan teknologi suhu tinggi Bab 8 dan WHB Bab 10. Sumber: Johnson et al. (2008); U.S. EPA (2017/2026) Catalog of CHP Technologies.</p>

  <h4>Kesalahan umum</h4><p>Mengambil terlalu banyak panas dari gas preheater sehingga raw mill tidak lagi memiliki cukup panas untuk mengeringkan bahan baku batu kapur basah.</p>

  </details>

  <details>
  <summary><h3>D. Industri Baja, Peleburan Logam, dan Pengecoran</h3></summary>

  <p><strong>Catatan:</strong> Memetakan pemulihan energi dari tungku pemanas ulang (reheat furnace), tungku lebur EAF, dan pemanasan awal scrap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi pilihan recuperator radiasi, regenerative burner, dan pemanasan awal material pada industri logam.</p>

  <h4>Poin bahasan</h4><p>Gas buang sangat panas (800–1.300 derajat Celsius) berisiko korosi kerak logam dan oksidasi; sistem regenerative burner untuk menurunkan bahan bakar 30%–50%; pemanasan awal udara bakar dan beban scrap; pengelolaan lonjakan suhu siklik batch pada tungku lebur.</p>

  <h4>Definisi &amp; notasi</h4><p>Fluktuasi ekstrem suhu dan debit gas pada proses batch menuntut peredam lonjakan (thermal ballast/accumulator) atau bypass pengaman otomatis.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pastikan semua sambungan ekspansi dan pipa udara panas diuji ketahanan suhu maksimum saat tungku berada pada puncak pembakaran.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: penggantian recuperator tua dengan regenerative burner pada reheat furnace pabrik baja menurunkan konsumsi gas alam sekaligus mempercepat waktu pencapaian suhu gulung billet. Latihan: identifikasi alasan mengapa recuperator radiasi sering lebih awet daripada konveksi di tungku lebur.</p>

  <h4>Batas Cakupan</h4><p>Desain metalurgi tungku dan reheat furnace berada di luar cakupan (lihat Buku 61 untuk kasus energi baja).</p>

  <h4>Keterkaitan</h4><p>Aplikasi langsung teknologi pemanas awal udara bakar pada Bab 8. Sumber: Johnson et al. (2008); U.S. EPA (2017/2026) Catalog of CHP Technologies.</p>

  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan suhu puncak gas buang saat pergantian pintu tungku sehingga merusak sensor dan damper logam.</p>

  </details>

  <details>
  <summary><h3>E. Industri Pulp, Kertas, dan Kimia Proses</h3></summary>

  <p><strong>Catatan:</strong> Menelaah peluang penghematan uap raksasa pada pengeringan silinder kertas, black liquor recovery boiler, dan kolom distilasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami bagaimana sistem kogenerasi turbin uap ekstraksi dan Pinch Analysis bekerja terpadu di pabrik kertas dan kimia.</p>

  <h4>Poin bahasan</h4><p>Recuperation panas dari hood pengering mesin kertas (udara lembap hangat); penggunaan economizer dan penukar kalor proses-ke-proses di kolom distilasi kimia; dominasi sistem CHP skala besar untuk keseimbangan uap dan listrik tinggi sepanjang 8.000+ jam/tahun.</p>

  <h4>Definisi &amp; notasi</h4><p>Pabrik kertas dan petrokimia merupakan pengguna alami integrasi Total Site (Bab 18.C) dan kogenerasi turbin uap/gas.</p>

  <h4>Rumus &amp; prosedur</h4><p>Mulai evaluasi dari keseimbangan header uap (HP/MP/LP) dan pemulihan kondensat (Buku 54) sebelum mengkaji ulang modifikasi penukar kalor distilasi.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: penutupan tudung mesin kertas (closed hood) dipadukan dengan heat recovery udara-ke-udara untuk memanaskan udara masuk mengurangi konsumsi uap pengeringan kertas secara masif. Latihan: sebutkan satu alasan mengapa pabrik kimia kontinu umumnya memiliki waktu pengembalian modal CHP yang sangat cepat.</p>

  <h4>Batas Cakupan</h4><p>Kasus efisiensi energi kertas terperinci diulas pada Buku 61.</p>

  <h4>Keterkaitan</h4><p>Menghubungkan integrasi Total Site Bab 18.C dengan kesiapan studi kelayakan Bab 20. Sumber: Johnson et al. (2008); U.S. EPA (2017/2026) Catalog of CHP Technologies.</p>

  <h4>Kesalahan umum</h4><p>Menghitung potensi penghematan udara buang pengering kertas tanpa memasukkan dampak penumpukan debu serat dan uap lengket.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kelayakan Teknis-Ekonomi Proyek Heat Recovery dan CHP</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu penyusunan dokumen studi kelayakan (feasibility study) yang kredibel, jujur, dan siap diajukan ke dewan direksi atau lembaga pembiayaan.</p>

  <details>
  <summary><h3>A. Struktur Standar Studi Kelayakan (Teknis, Operasional, Finansial, Risiko)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan kerangka lengkap agar proposal tidak hanya menampilkan angka penghematan ideal namun menyertakan analisis risiko nyata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu merakit dokumen kelayakan satu proyek pemulihan panas atau CHP yang terukur dan dapat diaudit.</p>

  <h4>Poin bahasan</h4><p>Bagian 1: Basis data dan pengukuran lapangan (Bab 2); Bagian 2: Pilihan teknologi dan alternatif pembanding (business as usual); Bagian 3: Rencana integrasi fisik dan batas cakupan; Bagian 4: Estimasi CAPEX/OPEX lengkap; Bagian 5: Analisis sensitivitas dan risiko; Bagian 6: Jadwal eksekusi dan Rencana M&amp;V.</p>

  <h4>Definisi &amp; notasi</h4><p>Studi pra-kelayakan (pre-feasibility) berakurasi ±30%; studi kelayakan siap investasi (bankable/investment-grade) berakurasi ±10%–15%.</p>

  <h4>Rumus &amp; prosedur</h4><p>Selalu sertakan minimal satu opsi pembanding yang lebih sederhana dan berbiaya lebih rendah (misal economizer vs ORC) agar direksi melihat objektifitas keputusan.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: proposal yang menyajikan skenario optimis, skenario dasar (base case), dan skenario pesimis jauh lebih cepat disetujui komite investasi daripada laporan satu angka tunggal tanpa asumsi tertulis. Latihan: susun daftar isi ringkas dua halaman untuk proposal WHB pabrik.</p>

  <h4>Batas Cakupan</h4><p>Rincian rumus diskonto NPV, IRR, dan pemodelan pajak investasi dibahas mendalam pada Buku 59.</p>

  <h4>Keterkaitan</h4><p>Menghubungkan seluruh hasil perhitungan teknis Bab 2–19 ke dalam pengambilan keputusan manajemen. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies; DOE/GO-102011-3431.</p>

  <h4>Kesalahan umum</h4><p>Mengajukan proposal modal miliaran rupiah hanya bermodalkan brosur klaim penghematan dari satu pemasok tunggal.</p>

  </details>

  <details>
  <summary><h3>B. Penyusunan Estimasi CAPEX Lengkap (Termasuk BOP dan Kontingensi)</h3></summary>

  <p><strong>Catatan:</strong> Mencegah jebakan pembengkakan biaya proyek akibat melupakan biaya instalasi, sipil, perpipaan, kelistrikan, dan commissioning.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar pos biaya modal menyeluruh sehingga tidak ada pos tersembunyi.</p>

  <h4>Poin bahasan</h4><p>Peralatan utama (economizer/WHB/CHP package); Balance of Plant (ducting, peredam suara, kompresor gas, pompa, isolasi, kabel dan panel LVMDP); biaya sipil dan pondasi; jasa desain, crane berat, perizinan, dan commissioning; kontingensi teknis 10%–20%.</p>

  <h4>Definisi &amp; notasi</h4><p>Biaya terpasang total (installed cost) umumnya berkisar 1,5 hingga 2,2 kali harga peralatan utama di pelabuhan (FOB/ex-works).</p>

  <h4>Rumus &amp; prosedur</h4><p>Gunakan minimal dua penawaran vendor sebanding dan pisahkan komponen impor (berisiko kurs mata uang) dari komponen pekerjaan lokal.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: paket economizer berharga Rp600 juta di pabrik pemasok dapat membengkak menjadi Rp1,1 miliar terpasang setelah ditambah modifikasi cerobong baja tahan karat, katup bypass, pompa resirkulasi, instrumen kontrol, dan pekerjaan shutdown akhir pekan. Latihan: identifikasi tiga pos biaya instalasi yang paling sering terlewat pada retrofit CHP.</p>

  <h4>Batas Cakupan</h4><p>Tarif bea masuk impor mesin dan insentif pajak energi hijau berubah sesuai kebijakan fiskal pemerintah terbaru.</p>

  <h4>Keterkaitan</h4><p>Melengkapi bahasan BOP pada Bab 15.D. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies; DOE/GO-102011-3431.</p>

  <h4>Kesalahan umum</h4><p>Menghitung payback period hanya memakai harga beli penukar kalor kosong tanpa biaya pemasangan pipa dan isolasi.</p>

  </details>

  <details>
  <summary><h3>C. Kalkulasi OPEX Tahunan: Perawatan, Parasit, Air, dan Bahan Kimia</h3></summary>

  <p><strong>Catatan:</strong> Menghitung seluruh biaya operasional tambahan yang secara langsung memotong penghematan kotor tahunan proyek.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat menghitung penghematan bersih tahunan (net annual savings) yang realistis dan tahan uji audit.</p>

  <h4>Poin bahasan</h4><p>Listrik parasitik tambahan (kipas ID karena delta P, pompa sirkulasi, kompresor gas booster, kipas kondensor ORC); biaya air makeup dan bahan kimia tambahan (terutama WHB dan absorption chiller); biaya kontrak perawatan LTSA, suku cadang, dan pembersihan fouling rutin; biaya asuransi mesin.</p>

  <h4>Definisi &amp; notasi</h4><p>Penghematan bersih tahunan = Penghematan bahan bakar/listrik kotor - Total OPEX tambahan proyek.</p>

  <h4>Rumus &amp; prosedur</h4><p>Uji kewajaran rasio OPEX tahunan pemeliharaan terhadap CAPEX (lazim 2%–5% per tahun untuk penukar kalor statis; lebih tinggi untuk mesin putar CHP).</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: proyek pemulih panas gas buang menghasilkan penghematan gas Rp800 juta/tahun, tetapi menambah listrik kipas Rp110 juta/tahun dan biaya pembersihan jelaga Rp40 juta/tahun sehingga penghematan bersihnya adalah Rp650 juta/tahun. Latihan: hitung dampak terhadap payback bila listrik kipas parasitik tidak diperhitungkan.</p>

  <h4>Batas Cakupan</h4><p>Depresiasi akuntansi dan pajak penghasilan badan ditangani oleh departemen keuangan perusahaan dan Buku 59.</p>

  <h4>Keterkaitan</h4><p>Menjaga kejujuran neraca energi-air dari Bab 2.F dan Bab 12.E. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies; DOE/GO-102011-3431.</p>

  <h4>Kesalahan umum</h4><p>Mengabaikan biaya bahan kimia pengolahan air ekstra dan energi pemompaan saat memasang HRSG atau absorption chiller.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Sensitivitas terhadap Harga Energi, Jam Operasi, dan Kurs</h3></summary>

  <p><strong>Catatan:</strong> Menguji ketahanan finansial proyek terhadap ketidakpastian ekonomi selama umur layanan 10–20 tahun.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat membuat diagram tornado sederhana untuk mengetahui variabel mana yang paling menentukan untung-rugi proyek.</p>

  <h4>Poin bahasan</h4><p>Variabel sensitivitas paling kritis: harga bahan bakar gas/batu bara (±20%), tarif listrik PLN (±15%), jam operasi aktual tahunan (6.000 vs 8.000 jam), nilai tukar valuta asing untuk suku cadang impor, serta biaya modal (bunga).</p>

  <h4>Definisi &amp; notasi</h4><p>Analisis titik impas (break-even analysis) menunjukkan batas penurunan jam operasi atau kenaikan harga gas di mana proyek tidak lagi menguntungkan.</p>

  <h4>Rumus &amp; prosedur</h4><p>Ubah satu variabel pada satu waktu sebesar ±20% dan catat perubahan payback period atau NPV; laporkan dua variabel paling sensitif kepada pengambil keputusan.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah proyek CHP sangat sensitif terhadap selisih harga listrik-gas (spark spread): bila harga gas naik 25% sementara tarif listrik tetap, payback melompat dari 3,2 tahun menjadi 5,8 tahun. Latihan: buat tabel sensitivitas 3×3 antara jam operasi (5.500, 7.000, 8.000 jam) dan harga gas untuk proyek economizer.</p>

  <h4>Batas Cakupan</h4><p>Simulasi Monte Carlo probabilistik tingkat lanjut berada di luar cakupan Buku 60.</p>

  <h4>Keterkaitan</h4><p>Mempersiapkan dokumentasi risiko untuk komite investasi (Buku 59). Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies; DOE/GO-102011-3431.</p>

  <h4>Kesalahan umum</h4><p>Mendasarkan seluruh kelayakan 15 tahun pada asumsi bahwa harga gas alam akan selalu turun atau tidak pernah berubah.</p>

  </details>

  <details>
  <summary><h3>E. Pertimbangan Pembiayaan Hijau dan Skema Kontrak Energi (ESCO)</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan alternatif pembiayaan di luar anggaran belanja modal internal pabrik untuk proyek heat recovery dan CHP besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami perbedaan dasar antara kepemilikan sendiri (self-financed) terhadap kontrak kinerja energi (EPC/ESCO).</p>

  <h4>Poin bahasan</h4><p>Skema EPC mandiri (risiko kinerja di pemilik, keuntungan 100% di pemilik); skema ESCO / Shared Savings atau BOOT (Build-Own-Operate-Transfer) di mana pihak ketiga membiayai dan mengoperasikan pembangkit CHP lalu menjual uap/listrik dengan diskon terhadap tarif PLN; manfaat jaminan ketersediaan dan risiko perawatan berpindah ke operator spesialis.</p>

  <h4>Definisi &amp; notasi</h4><p>Skema pembiayaan pihak ketiga sering cocok bagi pabrik yang ingin memfokuskan modal inti pada ekspansi mesin produksi utama.</p>

  <h4>Rumus &amp; prosedur</h4><p>Bandingkan total pembayaran energi jangka panjang dan klausul take-or-pay (komitmen pembelian minimum) sebelum menandatangani kontrak ESCO.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik makanan enggan mengeluarkan CAPEX besar untuk CHP 2 MW sehingga menggandeng perusahaan energi pihak ketiga yang membangun, merawat, dan menjual listrik serta air panas dengan harga 10% lebih murah dari tarif sebelumnya selama 10 tahun. Latihan: sebutkan satu keuntungan dan satu risiko klausul minimum take-or-pay pada kontrak energi.</p>

  <h4>Batas Cakupan</h4><p>Aspek hukum penyusunan kontrak ESCO dan pembiayaan bank dibahas mendalam oleh tim legal dan Buku 59.</p>

  <h4>Keterkaitan</h4><p>Menjadi opsi solusi bagi proyek besar bernilai tinggi pada Bab 22. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies; DOE/GO-102011-3431.</p>

  <h4>Kesalahan umum</h4><p>Menandatangani kontrak penjualan energi jangka panjang dengan klausul take-or-pay melebihi beban dasar minimum pabrik saat resesi.</p>

  </details>

  <details>
  <summary><h3>F. Kriteria Pengambilan Keputusan Akhir (Go / No-Go Gate)</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan syarat gerbang wajib yang harus terpenuhi sebelum proyek diizinkan masuk ke tahap rekayasa rinci dan pengadaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menerapkan daftar periksa verifikasi 8 poin sebelum menyetujui pencairan modal proyek.</p>

  <h4>Poin bahasan</h4><p>Delapan gerbang wajib: (1) pemborosan dasar sudah dikurangi dulu; (2) pengukuran lapangan minimal 1–2 minggu sudah tervalidasi; (3) batas korosi/fouling/titik embun aman; (4) integrasi fisik tidak menghambat produksi dan K3; (5) keserempakan jadwal beban terbukti; (6) izin paralel listrik dan emisi lingkungan siap; (7) payback/IRR masuk ambang batas perusahaan; (8) rencana M&amp;V disepakati.</p>

  <h4>Definisi &amp; notasi</h4><p>Gerbang keputusan mencegah terlanjur berinvestasi pada proyek cacat konsep sejak awal.</p>

  <h4>Rumus &amp; prosedur</h4><p>Jika salah satu poin keselamatan, korosi, atau data aliran masih belum jelas (tanda tanya merah), tunda keputusan investasi hingga uji lapangan pelengkap tuntas.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: satu usulan ORC sempat ditolak pada gerbang Go/No-Go karena pengukuran lapangan menunjukkan aliran gas buang hanya aktif 3.200 jam/tahun (bukan 7.500 jam yang diperkirakan awal) sehingga proyek dialihkan menjadi pemanas air proses murah. Latihan: nilai kelayakan satu ide proyek pabrik menggunakan 8 gerbang di atas.</p>

  <h4>Batas Cakupan</h4><p>Prosedur persetujuan otorisasi anggaran internal (AFE) mengikuti kebijakan tata kelola masing-masing perusahaan.</p>

  <h4>Keterkaitan</h4><p>Menjadi jembatan penutup sebelum masuk ke implementasi lapangan dan commissioning Bab 21. Sumber: U.S. EPA (2017/2026), Catalog of CHP Technologies; DOE/GO-102011-3431.</p>

  <h4>Kesalahan umum</h4><p>Meloloskan proyek berstatus tergesa-gesa demi menghabiskan sisa anggaran akhir tahun tanpa verifikasi data lapangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Instrumentasi, Commissioning, dan Pengukuran Kinerja (M&amp;V)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengawal tahap kritis setelah peralatan dibeli: memastikan pemasangan fisik benar, uji terima (commissioning) ketat, serta verifikasi penghematan nyata jangka panjang.</p>

  <details>
  <summary><h3>A. Instrumentasi Wajib untuk Pemantauan Kinerja Harian</h3></summary>

  <p><strong>Catatan:</strong> Menentukan sensor minimum yang harus terpasang agar degradasi efisiensi atau fouling langsung terdeteksi operator.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat membuat daftar instrumen dasar untuk unit penukar kalor pemulih panas maupun pembangkit CHP.</p>

  <h4>Poin bahasan</h4><p>Sensor suhu masuk dan keluar di kedua sisi fluida (gas &amp; air/minyak); sensor tekanan diferensial (delta P) sisi gas untuk deteksi fouling/jelaga; meteran aliran bahan bakar, uap, dan air umpan; kilowatt-hour (kWh) meter terpisah untuk output listrik bruto, beban parasitik, dan listrik bersih CHP/ORC.</p>

  <h4>Definisi &amp; notasi</h4><p>Tanpa pengukuran kedua sisi (sumber dan penerima), operator tidak dapat membedakan apakah penurunan performa berasal dari alat yang kotor atau dari beban tungku yang berubah.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pastikan semua thermowell dan titik sadap tekanan diletakkan di area mudah dijangkau untuk kalibrasi tahunan serta jauh dari pusaran belokan tajam.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasangan satu kWh meter khusus untuk mencatat listrik kipas ID dan pompa sirkulasi pada unit WHB memungkinkan tim manajemen mengetahui angka penghematan neto sebenarnya setiap bulan. Latihan: susun daftar minimal 6 instrumen ukur wajib untuk unit economizer ketel.</p>

  <h4>Batas Cakupan</h4><p>Arsitektur protokol komunikasi Modbus/OPC ke SCADA pabrik berada di luar cakupan Buku 60.</p>

  <h4>Keterkaitan</h4><p>Menghubungkan sistem pemantauan daring di Buku 57 dan audit energi Buku 53. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration.</p>

  <h4>Kesalahan umum</h4><p>Menghemat biaya konstruksi dengan menghilangkan thermowell dan flow meter sehingga proyek buta total setelah terpasang.</p>

  </details>

  <details>
  <summary><h3>B. Tahapan Commissioning dan Uji Terima Kinerja (Performance Test)</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan langkah sistematis dari inspeksi statis, uji bocor, purging, hingga uji beban penuh 72 jam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu mengawal penerimaan proyek dari kontraktor EPC menggunakan kriteria lulus terukur sesuai kontrak.</p>

  <h4>Poin bahasan</h4><p>Langkah 1: inspeksi mekanis dan keselamatan (isolasi, dukungan muai, damper bypass, valve interlock); Langkah 2: uji tekanan hidrostatis dan kebocoran gas; Langkah 3: uji fungsi kontrol dan trip darurat; Langkah 4: uji kinerja berkelanjutan (reliability run 24–72 jam) pada beban desain untuk membuktikan angka efisiensi, suhu keluar, back-pressure, dan daya listrik neto.</p>

  <h4>Definisi &amp; notasi</h4><p>Berita acara serah terima (Final Acceptance) tidak boleh ditandatangani sebelum seluruh jaminan kinerja dan daftar punch-list keselamatan tuntas.</p>

  <h4>Rumus &amp; prosedur</h4><p>Rekam data saat kondisi stabil (steady state) pada interval 15 menit selama uji terima, dan koreksi nilai terukur terhadap kondisi suhu lingkungan acuan kontrak.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: saat uji terima paket CHP 1 MW, daya listrik neto terukur hanya 920 kW akibat suhu ambien tinggi dan hambatan saluran knalpot berlebih; koreksi kontrak memaksa kontraktor menyetel ulang saluran sebelum pembayaran retensi dilepas. Latihan: buat daftar 5 uji trip keselamatan wajib sebelum menyalakan WHB pertama kali.</p>

  <h4>Batas Cakupan</h4><p>Sertifikasi resmi kelayakan operasi ketel/bejana tekan dan instalasi listrik (SLO) mengikuti regulasi pemerintah yang berlaku.</p>

  <h4>Keterkaitan</h4><p>Menutup fase konstruksi menuju operasi harian stabil Bab 22. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration.</p>

  <h4>Kesalahan umum</h4><p>Langsung menyalakan sistem pemulih panas pada beban penuh tanpa memeriksa arah putaran kipas, kalibrasi sensor suhu, dan fungsi katup bypass darurat.</p>

  </details>

  <details>
  <summary><h3>C. Pemantauan Efektivitas Termal dan Deteksi Dini Fouling</h3></summary>

  <p><strong>Catatan:</strong> Mengubah data operasi harian menjadi jadwal perawatan berbasis kondisi agar efisiensi tetap tinggi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menghitung tren koefisien perpindahan panas bersih atau efektivitas termal sebagai alarm pembersihan.</p>

  <h4>Poin bahasan</h4><p>Pelacakan efektivitas epsilon = Q_aktual / Q_maks_teoretis; pelacakan rasio penurunan tekanan delta P terhadap aliran kuadrat; grafik perbandingan minggu ke minggu untuk memicu jadwal pembersihan (sootblowing/washing) sebelum kerugian bahan bakar membesar.</p>

  <h4>Definisi &amp; notasi</h4><p>Indeks Kinerja Fouling menormalisasi perubahan beban aliran agar kotoran sejati mudah terdeteksi.</p>

  <h4>Rumus &amp; prosedur</h4><p>Buat aturan sederhana: jika efektivitas turun 10% dari nilai commissioning bersih (atau delta P naik 30% pada aliran sama), keluarkan perintah kerja pembersihan terjadwal.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: grafik tren menunjukkan efektivitas recuperator turun stabil setiap 3 bulan; memajukan pembersihan dari jadwal tahunan menjadi per kuartal memulihkan penghematan gas senilai ratusan juta rupiah setahun. Latihan: hitung ulang efektivitas unit heat recovery jika T_gas_in = 220, T_gas_out = 150, dan T_air_in = 30 derajat Celsius.</p>

  <h4>Batas Cakupan</h4><p>Teknik pencucian kimia khusus untuk deposit silikat keras dilakukan oleh kontraktor berizin.</p>

  <h4>Keterkaitan</h4><p>Memastikan keberlanjutan penghematan sebagaimana dimandatkan pada Bab 11.C. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration.</p>

  <h4>Kesalahan umum</h4><p>Hanya memantau suhu gas buang keluar tanpa membandingkannya terhadap perubahan suhu masuk dan aliran beban produksi.</p>

  </details>

  <details>
  <summary><h3>D. Prinsip Dasar Pengukuran dan Verifikasi (M&amp;V) Penghematan</h3></summary>

  <p><strong>Catatan:</strong> Memastikan klaim penghematan bahan bakar dan listrik setelah proyek berjalan diakui sah oleh tim keuangan pabrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami konsep baseline terkoreksi cuaca/produksi untuk membandingkan kinerja sebelum dan sesudah proyek.</p>

  <h4>Poin bahasan</h4><p>Adaptasi konsep dasar IPMVP: isolasi batas pengukuran (Opsi A/B untuk alat tunggal seperti economizer, Opsi C untuk seluruh pabrik seperti proyek CHP/integrasi besar); penyesuaian baseline bila volume produksi atau jam kerja bergeser drastis.</p>

  <h4>Definisi &amp; notasi</h4><p>Penghematan = Energi Baseline Tergesuaikan - Energi Aktual Pasca-Proyek (± penyesuaian non-rutin).</p>

  <h4>Rumus &amp; prosedur</h4><p>Simpan catatan data baseline minimal 6–12 bulan sebelum alat baru dihidupkan sebagai bukti tak terbantahkan saat rapat audit keuangan tahunan.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah memasang economizer ketel, pabrik menaikkan produksi 20% sehingga tagihan gas total tetap naik; lewat M&amp;V berbasis rasio energi spesifik (Nm³ gas per ton uap), terbukti efisiensi ketel membaik 3,8% dan penghematan bersih sesuai target kelayakan. Latihan: sebutkan dua penyesuaian non-rutin yang wajib dicatat selama periode M&amp;V.</p>

  <h4>Batas Cakupan</h4><p>Perhitungan ketidakpastian statistik M&amp;V proyek skala besar dibahas rinci pada Buku 59.</p>

  <h4>Keterkaitan</h4><p>Menjamin kredibilitas hasil proyek bagi komite investasi Buku 59. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration.</p>

  <h4>Kesalahan umum</h4><p>Membandingkan langsung tagihan listrik bulan ini terhadap bulan yang sama tahun lalu tanpa memperhitungkan kenaikan jam produksi dan hari kerja.</p>

  </details>

  <details>
  <summary><h3>E. Pencatatan Pelajaran (Lessons Learned) dan Pelatihan Operator</h3></summary>

  <p><strong>Catatan:</strong> Memastikan pengetahuan teknis tidak hilang saat pergantian shift atau mutasi staf rekayasa pabrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu menyusun SOP satu halaman yang ringkas bagi operator untuk menjaga performa alat pemulihan panas dan CHP.</p>

  <h4>Poin bahasan</h4><p>SOP start-up/shutdown bertahap untuk mencegah kejut termal; batas alarm suhu titik embun asam dan tekanan balik; buku panduan pemecahan masalah cepat (troubleshooting guide); sesi pelatihan langsung di lapangan sebelum kontraktor meninggalkan lokasi.</p>

  <h4>Definisi &amp; notasi</h4><p>Penyebab paling sering merosotnya penghematan energi pada tahun kedua adalah pengoperasian manual (bypass dibiarkan terbuka) oleh operator baru yang kurang terlatih.</p>

  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemeriksaan tahunan status katup bypass dan panel kontrol guna memastikan seluruh fitur otomatis pemulihan panas tetap bekerja dalam mode auto.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: audit energi rutin menemukan damper bypass economizer dibiarkan terbuka 40% selama enam bulan setelah perawatan pompa karena operator lupa mengembalikannya ke posisi auto; satu lembar daftar periksa shift harian mencegah kejadian serupa. Latihan: tulis tiga poin instruksi kunci start-up aman untuk operator CHP baru.</p>

  <h4>Batas Cakupan</h4><p>Aspek sistem manajemen kompetensi formal dibahas pada Buku 52 (ISO 50001).</p>

  <h4>Keterkaitan</h4><p>Menghubungkan keberhasilan teknis proyek dengan ketahanan operasional jangka panjang. Sumber: Kemp, I. C. (2007), Pinch Analysis and Process Integration.</p>

  <h4>Kesalahan umum</h4><p>Meninggalkan manual teknis tebal berbahasa asing di lemari kantor tanpa menerjemahkan ringkasan SOP kritis ke ruang kendali operator.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Peta Jalan Strategis Menuju Dekarbonisasi dan Pabrik Terintegrasi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup merangkum urutan eksekusi 3 tahun pemulihan panas dan kogenerasi sekaligus menautkan Buku 60 dengan studi kasus industri berat pada Buku 61.</p>

  <details>
  <summary><h3>A. Urutan Eksekusi Bertahap 12–36 Bulan</h3></summary>

  <p><strong>Catatan:</strong> Menyusun peta jalan realistis agar pabrik memanen penghematan cepat terlebih dahulu untuk mendanai proyek integrasi besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat merancang jadwal tiga fase implementasi panas buang yang selaras dengan anggaran tahunan dan jadwal shutdown pabrik.</p>

  <h4>Poin bahasan</h4><p>Fase 1 (Bulan 1–6: Tutup kehilangan radiasi/isolasi, kurangi excess air, audit kebocoran uap Buku 54, petakan inventaris panas buang); Fase 2 (Bulan 7–18: Pemulihan panas sederhana — economizer, penukar kalor cair-cair, heat pipe, dan PRV ke turbin mini); Fase 3 (Bulan 19–36: Pinch retrofit lintas unit, WHB/ORC, serta CHP/CCHP terpadu).</p>

  <h4>Definisi &amp; notasi</h4><p>Pendekatan bertahap menurunkan risiko salah ukuran kapasitas pembangkit baru akibat penurunan beban setelah efisiensi dasar tercapai.</p>

  <h4>Rumus &amp; prosedur</h4><p>Tentukan satu penanggung jawab teknis, target tanggal shutdown pemasangan, dan estimasi arus kas penghematan pada setiap fase.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik kimia mendanai 40% kebutuhan modal proyek WHB Fase 3 menggunakan penghematan gas nyata yang sudah dipetik dari perbaikan isolasi dan pemasangan economizer Fase 1–2. Latihan: isi tabel jadwal kuartalan untuk empat proyek prioritas pemulihan panas di fasilitas Anda.</p>

  <h4>Batas Cakupan</h4><p>Kecepatan pelaksanaan sangat bergantung pada jendela waktu pemeliharaan tahunan pabrik (turnaround schedule).</p>

  <h4>Keterkaitan</h4><p>Menyatukan kembali hierarki empat tingkat pada Bab 1.B menjadi rencana aksi nyata. Sumber: Johnson et al. (2008); Kemp (2007); U.S. EPA (2017/2026).</p>

  <h4>Kesalahan umum</h4><p>Langsung membangun pembangkit CHP besar pada tahun pertama sebelum menutup kebocoran uap dan memperbaiki isolasi pipa.</p>

  </details>

  <details>
  <summary><h3>B. Sinergi Pemulihan Panas dengan Elektrifikasi dan Pompa Panas</h3></summary>

  <p><strong>Catatan:</strong> Meninjau peran panas buang dalam transisi menuju pabrik rendah emisi di masa depan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi keseimbangan antara bertahan pada gas alam efisiensi tinggi (CHP) vs beralih bertahap ke listrik bersih + pompa panas.</p>

  <h4>Poin bahasan</h4><p>Peran elektrifikasi suhu rendah (di bawah 120–150 derajat Celsius) menggunakan pompa panas industri berdaya listrik terbarukan; keunggulan mempertahankan gas/biogas untuk proses suhu sangat tinggi (tungku lebur/kiln) dengan regenerative burner; strategi kesiapan hidrogen (hydrogen-ready burners) secara realistis.</p>

  <h4>Definisi &amp; notasi</h4><p>Pendekatan ganda memadukan efisiensi panas maksimum saat ini dengan fleksibilitas energi rendah karbon di dekade mendatang.</p>

  <h4>Rumus &amp; prosedur</h4><p>Pantau rasio harga listrik terhadap bahan bakar dan intensitas karbon jaringan listrik setempat setiap dua tahun guna menyesuaikan arah peta jalan investasi pabrik.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik pangan memanfaatkan pompa panas bertenaga listrik terbarukan untuk menggantikan uap pemanas air pencucian 80 derajat Celsius sambil tetap memakai recuperator untuk oven pemanggang suhu tinggi. Latihan: petakan dua proses suhu rendah pabrik yang paling siap dielektrifikasi dalam 5 tahun.</p>

  <h4>Batas Cakupan</h4><p>Analisis kebijakan energi nasional dan subsidi energi terbarukan dibahas terpisah pada Buku 35.</p>

  <h4>Keterkaitan</h4><p>Menghubungkan integrasi energi terbarukan Bab 18.E dengan strategi jangka panjang. Sumber: Johnson et al. (2008); Kemp (2007); U.S. EPA (2017/2026).</p>

  <h4>Kesalahan umum</h4><p>Menganggap elektrifikasi penuh selalu lebih murah dan lebih hijau tanpa memeriksa suhu proses dan sumber pembangkit listrik jaringan.</p>

  </details>

  <details>
  <summary><h3>C. Pemantauan Portofolio Kinerja Energi Lintas Utilitas</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan KPI pemulihan panas dan CHP dengan indikator uap (Buku 54), udara tekan (Buku 55), air (Buku 57), dan listrik (Buku 58).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca mampu merancang satu halaman dasbor eksekutif utilitas terpadu bagi rapat manajemen puncak.</p>

  <h4>Poin bahasan</h4><p>Lima KPI utama terpadu: intensitas energi spesifik (GJ atau kWh/ton produk), rasio panas buang terpulihkan (% dari potensi terukur), efisiensi total CHP (%), faktor pemanfaatan panas buang (%), dan emisi karbon spesifik (kg CO2e/ton produk).</p>

  <h4>Definisi &amp; notasi</h4><p>Dasbor lintas utilitas mencegah penghematan di satu area justru menciptakan pemborosan diam-diam di area lain (sub-optimasi lokal).</p>

  <h4>Rumus &amp; prosedur</h4><p>Tinjau tren lima KPI setiap triwulan dan hubungkan dengan target sistem manajemen energi ISO 50001 (Buku 52).</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: dasbor terpadu langsung menangkap fakta bahwa kenaikan kapasitas absorption chiller memangkas biaya listrik PLN namun menaikkan konsumsi air menara pendingin 12% sehingga tim dapat menyeimbangkan strategi operasinya. Latihan: pilih empat KPI inti untuk dipajang di ruang kendali utilitas pabrik.</p>

  <h4>Batas Cakupan</h4><p>Pengelolaan sistem informasi manajemen energi (EnMS) lengkap dibahas pada Buku 52.</p>

  <h4>Keterkaitan</h4><p>Menutup siklus evaluasi kinerja seluruh rumpun Manajemen Energi dan Utilitas Pabrik. Sumber: Johnson et al. (2008); Kemp (2007); U.S. EPA (2017/2026).</p>

  <h4>Kesalahan umum</h4><p>Mengukur keberhasilan hanya dari jumlah proyek yang selesai dipasang tanpa memantau dampaknya terhadap intensitas energi akhir per ton produk.</p>

  </details>

  <details>
  <summary><h3>D. Manajemen Risiko Keusangan dan Fleksibilitas Ekspansi Pabrik</h3></summary>

  <p><strong>Catatan:</strong> Merancang sistem pemulihan panas modular agar tetap mudah diperluas atau disesuaikan saat lini produksi berubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami manfaat menyediakan ruang pipa (tie-in points) dan desain modular sejak tahap konstruksi awal.</p>

  <h4>Poin bahasan</h4><p>Pemasangan flens cabang tertutup (blinded flange) pada header uap/minyak termal untuk ekspansi masa depan; penggunaan unit modular (skid CHP, bank heat pipe, atau modul ORC paralel) yang mudah dipindahkan atau ditambah kapasitasnya.</p>

  <h4>Definisi &amp; notasi</h4><p>Fleksibilitas desain menjaga nilai aset modal ketika jenis produk pabrik bergeser selama masa pakai 15–20 tahun.</p>

  <h4>Rumus &amp; prosedur</h4><p>Tinjau rencana ekspansi bisnis 5 tahun manajemen sebelum mengunci ukuran permanen cerobong, ruang mesin, dan daya trafo penghubung CHP.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik kimia menyisakan ruang seluas 6 × 8 meter dan flens cabang berisolasi di dekat cerobong ketel saat ekspansi pabrik sehingga pemasangan economizer dan pemanas air proses dua tahun kemudian berlangsung cepat tanpa memotong pipa utama. Latihan: identifikasi dua titik tie-in berbiaya murah pada gambar P&amp;ID proyek baru.</p>

  <h4>Batas Cakupan</h4><p>Keputusan akuisisi lahan industri jangka panjang berada di luar cakupan teknis buku ini.</p>

  <h4>Keterkaitan</h4><p>Melengkapi perencanaan modal jangka panjang Bab 20. Sumber: Johnson et al. (2008); Kemp (2007); U.S. EPA (2017/2026).</p>

  <h4>Kesalahan umum</h4><p>Mendesain tata letak ruang utilitas terlalu sempit sehingga tidak ada akses alat angkat atau ruang pemeliharaan untuk mengganti tabung penukar kalor.</p>

  </details>

  <details>
  <summary><h3>E. Checklist Kematangan Rekayasa Panas Buang Pabrik (10 Poin)</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan alat asesmen mandiri cepat untuk memetakan posisi pabrik dari tahap reaktif menuju integrasi kelas dunia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca dapat menilai skor kesiapan fasilitas sendiri dalam waktu kurang dari satu jam.</p>

  <h4>Poin bahasan</h4><p>Skala 1–5 untuk 10 aspek: (1) isolasi &amp; kontrol excess air; (2) inventaris suhu-aliran panas buang; (3) profil waktu operasi &amp; faktor keserempakan; (4) penggunaan economizer/recuperator dasar; (5) proteksi titik embun &amp; fouling; (6) skrining Pinch Analysis; (7) evaluasi kelayakan CHP/CCHP; (8) pemisahan biaya air &amp; energi parasitik; (9) instrumentasi &amp; M&amp;V; (10) kompetensi operator &amp; SOP.</p>

  <h4>Definisi &amp; notasi</h4><p>Skor total di bawah 25 menandakan prioritas ada pada perbaikan dasar Fase 1; skor di atas 40 menunjukkan kesiapan optimasi Total Site dan kogenerasi lanjutan.</p>

  <h4>Rumus &amp; prosedur</h4><p>Lakukan penilaian mandiri bersama tim utilitas dan produksi setiap akhir tahun guna menyusun anggaran perbaikan tahun berikutnya.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah pabrik manufaktur mencatat skor awal 18 karena belum memiliki inventaris panas buang dan belum memantau suhu cerobong; dua tahun kemudian pasca-implementasi economizer dan M&amp;V, skor naik ke 36. Latihan: beri skor jujur bagi fasilitas industri yang paling Anda kenal.</p>

  <h4>Batas Cakupan</h4><p>Asesmen mandiri ini bersifat diagnostik internal, bukan audit sertifikasi resmi.</p>

  <h4>Keterkaitan</h4><p>Mengantar pembaca menuju penerapan studi kasus terpadu lintas sektor pada Buku 61. Sumber: Johnson et al. (2008); Kemp (2007); U.S. EPA (2017/2026).</p>

  <h4>Kesalahan umum</h4><p>Menilai pabrik berada di tahap maju hanya karena memiliki satu unit kogenerasi besar sementara pengoperasian hariannya penuh kebocoran panas.</p>

  </details>

  <details>
  <summary><h3>F. Transisi ke Buku 61: Studi Kasus Energi Semen, Kertas, dan Baja</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan seluruh metode, persamaan, dan standar Buku 60 dengan angka nyata sebelum–sesudah pada tiga industri terberat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4><p>Pembaca memahami bagaimana kerangka audit → integrasi panas → verifikasi yang dipelajari diterapkan secara nyata di skala pabrik penuh.</p>

  <h4>Poin bahasan</h4><p>Ringkasan benang merah Buku 60 (dari pengukuran aliran dan Pinch Analysis Kemp hingga teknologi U.S. DOE dan CHP U.S. EPA); pratinjau penerapan nyata pada kiln/ID fan semen, steam/drying kertas, dan reheat furnace baja pada Buku 61.</p>

  <h4>Definisi &amp; notasi</h4><p>Kekuatan buku rekayasa praktis terletak pada kemampuannya menerjemahkan persamaan termodinamika menjadi penghematan megawatt dan rupiah yang terverifikasi.</p>

  <h4>Rumus &amp; prosedur</h4><p>Gunakan seluruh daftar periksa dan templat perhitungan Buku 60 sebagai panduan kerja langsung saat membedah studi kasus Buku 61.</p>

  <h4>Contoh &amp; latihan</h4><p>Contoh: penggabungan pemulihan panas gas buang kiln, optimasi fan IDF, dan perbaikan isolasi pada industri semen (Buku 61) membuktikan bagaimana kolaborasi lintas buku (Buku 52–60) menghasilkan penurunan intensitas energi secara menyeluruh. Latihan: rangkum tiga pelajaran terpenting Buku 60 yang paling segera bisa diterapkan di tempat kerja Anda.</p>

  <h4>Batas Cakupan</h4><p>Detail angka kasus sebelum–sesudah untuk semen, kertas, dan baja disajikan secara utuh pada Buku 61.</p>

  <h4>Keterkaitan</h4><p>Penutup resmi Buku 60 dan penghubung langsung ke Buku 61 (Studi Kasus Energi: Semen, Kertas, dan Baja). Sumber: Johnson et al. (2008); Kemp (2007); U.S. EPA (2017/2026).</p>

  <h4>Kesalahan umum</h4><p>Menutup buku hanya dengan teori konseptual tanpa menerjemahkannya ke dalam rencana aksi pengukuran lapangan minggu pertama.</p>

  </details>

</details>
