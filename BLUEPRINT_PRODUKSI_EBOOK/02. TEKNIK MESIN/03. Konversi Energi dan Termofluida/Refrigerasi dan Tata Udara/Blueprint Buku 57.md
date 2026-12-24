<h1>Tanpa Kompresor: Refrigerasi Absorpsi</h1>

<h2>Daftar Bab Buku 57</h2>

<p><strong>Batas Cakupan:</strong> Siklus absorpsi: prinsip absorbent–refrigerant (air–LiBr untuk AC, amonia–air untuk industri); sistem LiBr (chiller absorpsi) — generator, absorber, kondenser, evaporator; sistem amonia absorpsi (gas refrigerator, solar absorption); energi penggerak — panas buang, uap, surya termal; COP absorpsi versus kompresi uap; kelebihan/kekurangan; aplikasi tri-generation (sebatas sisi pendinginan absorpsi). TIDAK membahas kimia absorpsi mendalam dan kinetika (belum dialokasikan — kandidat buku baru), tidak membahas desain chiller absorpsi detail (belum dialokasikan — kandidat buku baru), dan tidak membahas sistem tenaga trigeneration penuh (milik Buku 60 — Panas yang Tidak Boleh Hilang: Heat Recovery dan Kogenerasi (Rekayasa Terapan dan Keandalan)).</p>

<p><strong>Sumber Primer &amp; Otoritatif:</strong></p>
<ul>
<li>Herold, K. E., Radermacher, R., &amp; Klein, S. A. (2016). <em>Absorption Chillers and Heat Pumps</em> (2nd ed.). Boca Raton, FL: CRC Press, Taylor &amp; Francis Group. ISBN 978-1-4987-1434-1.</li>
<li>Stoecker, W. F., &amp; Jones, J. W. (1982). <em>Refrigeration and Air Conditioning</em> (2nd ed.). New York: McGraw-Hill. ISBN 978-0-07-061619-6.</li>
<li>Stoecker, W. F. (1998). <em>Industrial Refrigeration Handbook</em>. New York: McGraw-Hill. ISBN 978-0-07-061623-3.</li>
<li>ASHRAE. (2021). <em>2021 ASHRAE Handbook — Fundamentals (SI Edition)</em>. Atlanta, GA: ASHRAE. ISBN 978-1-947192-90-4 (catatan: edisi 2025 telah menggantikan edisi 2021).</li>
<li>McQuiston, F. C., Parker, J. D., &amp; Spitler, J. D. (2005). <em>Heating, Ventilating, and Air Conditioning: Analysis and Design</em> (6th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-0-471-47015-1.</li>
</ul>

<details>
<summary><h2>Bab 1: Mengapa Pendinginan Tanpa Kompresor: Posisi Refrigerasi Absorpsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan refrigerasi absorpsi dalam lanskap konversi energi termal dengan membedakan penggerak kalor dari penggerak kerja mekanik kompresi uap.</p>
  <details>
  <summary><h3>A. Perbedaan penggerak kalor dan kerja mekanik pada pendinginan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebutuhan masukan energi primer antara pompa larutan cair dan kompresor uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kuantitatif mengapa kerja pemompaan larutan cair jauh lebih kecil daripada kerja kompresi uap pada beda tekanan yang sama.</p>
  <h4>Poin bahasan</h4><p>Volume spesifik cairan versus uap; perbandingan kerja pompa dan kerja kompresor; peran kalor generator sebagai penggerak utama; konteks industri dan gedung.</p>
  <h4>Definisi &amp; notasi</h4><p>v_l = volume spesifik cairan (m³/kg); v_g = volume spesifik uap (m³/kg); w_p = kerja pompa (kJ/kg); Δp = selisih tekanan (kPa); η_p = efisiensi pompa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung kerja isentropik pompa larutan w_p = v_l·Δp/η_p. Langkah 2: Bandingkan dengan daya kompresor uap W_vc = Q_e/COP_el. Langkah 3: Evaluasi rasio listrik terhadap beban pendinginan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem LiBr dengan m_w = 2,604 kg/s, ρ = 1.600 kg/m³, Δp = 7 kPa, dan η_p = 0,55, daya pompa teoretis hanya 20,7 W dibandingkan kompresor 100,0 kW untuk Q_e = 500 kW. Latihan: Hitung daya pompa NH₃–H₂O untuk m_w = 0,50 kg/s, ρ = 880 kg/m³, Δp = 1.200 kPa, η_p = 0,65.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada perbandingan kerja aliran tunak; tidak membahas desain motor listrik atau pengendali frekuensi pompa. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menjadi pijakan untuk Bab 2 tentang pasangan fluida kerja dan Bab 14 tentang evaluasi COP versus kompresi uap.</p>
  <h4>Kesalahan umum</h4><p>Menganggap daya listrik pompa larutan setara nol mutlak pada chiller absorpsi berkapasitas besar atau sistem NH₃ bertekanan tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Sejarah ringkas dan evolusi teknologi chiller absorpsi komersial</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri tonggak dari sistem NH₃ awal hingga chiller air–LiBr modern berpenggerak panas buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi faktor teknis dan energi yang mendorong pergeseran antara NH₃–H₂O dan H₂O–LiBr dari abad ke-19 hingga era dekarbonisasi.</p>
  <h4>Poin bahasan</h4><p>Paten Carré (NH₃–H₂O); pengembangan komersial air–LiBr pertengahan abad ke-20; kebangkitan saat krisis energi 1970-an; adopsi modern di jaringan pemanas-pendingin distrik.</p>
  <h4>Definisi &amp; notasi</h4><p>H₂O–LiBr = pasangan air (refrigeran) dan litium bromida (absorben); NH₃–H₂O = pasangan amonia dan air; COP_th = koefisien kinerja termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Petakan lini masa teknologi berdasarkan jenis energi penggerak. Langkah 2: Kelompokkan aplikasi berdasarkan suhu evaporator (&lt;0 °C vs &gt;4 °C). Langkah 3: Hubungkan perubahan regulasi refrigeran sintetis dengan minat pada fluida alami.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem NH₃–H₂O dipatenkan untuk produksi es pada suhu di bawah 0 °C, sedangkan air–LiBr mendominasi pendingin udara gedung pada suhu air dingin 6–7 °C karena non-toksik. Latihan: Bandingkan alasan pemilihan fluida kerja pada pabrik es ikan versus rumah sakit.</p>
  <h4>Batas Cakupan</h4><p>Uraian bersifat historis-rekayasa; tidak membahas biografi penemu atau historiografi paten secara mendalam. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks sebelum membandingkan sifat pasangan fluida kerja pada Bab 2 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan teknologi absorpsi adalah penemuan usang, padahal justru tumbuh pada pemanfaatan panas buang dan trigenerasi.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi sistem absorpsi berdasarkan jumlah efek dan tingkat suhu</h3></summary>
  <p><strong>Catatan:</strong> Membedakan siklus setengah efek, efek tunggal, efek ganda, dan efek tripel menurut suhu sumber panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kategori efek siklus absorpsi yang sesuai dengan suhu sumber kalor yang tersedia di lapangan.</p>
  <h4>Poin bahasan</h4><p>Half-effect (sumber 60–75 °C); single-effect (80–110 °C); double-effect (140–180 °C); triple-effect (&gt;200 °C); implikasi pada COP_th.</p>
  <h4>Definisi &amp; notasi</h4><p>T_g = suhu generator (°C); Efek = jumlah pemanfaatan ulang kalor kondensasi uap refrigeran untuk membangkitkan uap tambahan di generator tekanan lebih rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ukur suhu sumber panas T_source dan selisih pendekatan penukar kalor. Langkah 2: Tentukan T_g maksimum yang tersedia. Langkah 3: Cocokkan T_g dengan rentang operasi single-effect atau double-effect.</p>
  <h4>Contoh &amp; latihan</h4><p>Air panas 90 °C dari jaket pendingin mesin gas cocok untuk chiller air–LiBr single-effect (COP_th ≈ 0,72), sedangkan uap 160 °C cocok untuk double-effect (COP_th ≈ 1,25). Latihan: Tentukan kategori efek untuk sumber panas buang gas buang boiler 175 °C.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada klasifikasi operasional; tidak merinci pemodelan perpindahan panas internal siklus tripel. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke Bab 6 (single-effect) dan Bab 8 (double-effect).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan chiller double-effect pada sumber air panas 85 °C sehingga kapasitas dingin jatuh mendekati nol.</p>
  </details>
  <details>
  <summary><h3>D. Peta kebutuhan termal industri, gedung, dan pendinginan terdistribusi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan segmen pengguna utama refrigerasi absorpsi berdasarkan profil beban dingin dan ketersediaan kalor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kecocokan awal sebuah fasilitas industri atau gedung komersial terhadap teknologi absorpsi.</p>
  <h4>Poin bahasan</h4><p>Rumah sakit dan hotel dengan beban air panas domestik; pabrik makanan dan minuman; pusat data dan distrik energi; fasilitas terpencil tanpa listrik stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban termal simultan = kebutuhan listrik, panas, dan dingin yang berlangsung bersamaan; Q_e = beban pendinginan (kW); Q_g = masukan kalor (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Buat profil jam-ke-jam kebutuhan dingin Q_e dan panas buang Q_wh. Langkah 2: Hitung rasio kecocokan waktu antara pasokan panas dan permintaan dingin. Langkah 3: Evaluasi apakah diperlukan tangki penyimpan termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fasilitas pengolahan susu dengan kebutuhan air dingin 2–4 °C dan uap berlebih dari pasteurisasi, sistem NH₃–H₂O menghemat beban listrik puncak. Latihan: Identifikasi tiga fasilitas lokal yang memiliki sumber panas buang konstan di atas 85 °C.</p>
  <h4>Batas Cakupan</h4><p>Hanya penyaringan konseptual awal; analisis finansial kelayakan dibahas pada Bab 18. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 dengan Bab 12 (panas buang) dan Bab 16 (tri-generation).</p>
  <h4>Kesalahan umum</h4><p>Memasang chiller absorpsi di gedung perkantoran tanpa sumber panas buang murah hanya demi meniru proyek distrik energi.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan buku dan hubungan dengan disiplin pendukung</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas antara prinsip siklus absorpsi dalam buku ini dan topik mekanika atau kimia terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pertanyaan rekayasa siklus yang dijawab buku ini dari desain mekanik rinci maupun kinetika kimia.</p>
  <h4>Poin bahasan</h4><p>Keterkaitan dengan termodinamika larutan (Bab 2–3); batas terhadap kinetika absorpsi molekuler; batas terhadap desain bejana tekan chiller; batas terhadap sistem tenaga trigenerasi penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Boundary sistem = batas kontrol analisis massa dan energi; Buku 60 = referensi lintas untuk heat recovery dan kogenerasi penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tetapkan batas kontrol pada empat komponen utama plus SHX. Langkah 2: Periksa apakah analisis cukup memakai neraca massa-energi makroskopik. Langkah 3: Alihkan persoalan desain mekanik pelat atau kinetika difusi gas-cair ke literatur khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis sistem pendingin 500 kW di buku ini menghitung Q_g = 694,4 kW dan Q_rej = 1.196,4 kW, bukan tebal pelat shell generator. Latihan: Klasifikasikan lima studi kasus teknis ke dalam cakupan buku ini atau di luar cakupan.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan batas editorial seluruh buku; tidak menggantikan materi bab teknis. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Merujuk ke Buku 60 untuk sisi pembangkit daya dan pemulihan kalor gas buang menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan panduan fabrikasi bejana vakum atau simulasi CFD aliran film tipis dari cetak biru tingkat sistem ini.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Prinsip Kerja Pasangan Absorben–Refrigeran dan Sifat Larutan Biner</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan termodinamika dasar pasangan fluida kerja biner, tekanan uap parsial, serta mengapa air–LiBr dan amonia–air menjadi standar industri.</p>
  <details>
  <summary><h3>A. Syarat pemilihan pasangan fluida kerja absorben dan refrigeran</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kriteria termodinamika, fisika, dan keselamatan agar pasangan biner efektif pada siklus absorpsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kelayakan pasangan fluida kerja biner berdasarkan kelarutan, perbedaan titik didih, dan toksisitas.</p>
  <h4>Poin bahasan</h4><p>Kelarutan tinggi refrigeran dalam absorben; perbedaan titik didih besar; panas pencampuran rendah-moderat; stabilitas kimia; non-korosif dan ramah lingkungan (ASHRAE 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>P_sat = tekanan jenuh (kPa); ΔT_boil = selisih titik didih komponen murni (°C); X = fraksi massa absorben dalam larutan (kg absorben/kg larutan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Periksa perbedaan titik didih antara refrigeran dan absorben (ideal &gt;150–200 °C). Langkah 2: Uji apakah kedua fluida stabil dan larut pada seluruh rentang suhu operasi. Langkah 3: Periksa tekanan kerja di evaporator agar tidak terlalu vakum atau ekstrem tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada air–LiBr, air mendidih pada 100 °C sementara garam LiBr tidak menguap sama sekali sehingga uap dari generator murni H₂O tanpa kolom rektifikasi. Latihan: Bandingkan risiko kebocoran uap pada pasangan H₂O–LiBr dan NH₃–H₂O.</p>
  <h4>Batas Cakupan</h4><p>Kajian berfokus pada kriteria rekayasa makro; tidak menurunkan potensial kimia atau model aktivitas NRTL/UNIQUAC.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi sifat larutan air–LiBr (Bab 6–7) dan amonia–air (Bab 9–10).</p>
  <h4>Kesalahan umum</h4><p>Menganggap fluida dengan kalor laten tinggi otomatis ideal tanpa memeriksa kelarutan atau kristalisasinya.</p>
  </details>
  <details>
  <summary><h3>B. Diagram tekanan–suhu–konsentrasi (Dühring) larutan air–LiBr</h3></summary>
  <p><strong>Catatan:</strong> Membaca hubungan antara suhu larutan, suhu kondensasi/evaporasi, dan konsentrasi massa LiBr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tekanan sistem, suhu larutan jenuh, dan margin kristalisasi dari grafik Dühring air–LiBr.</p>
  <h4>Poin bahasan</h4><p>Sumbu suhu larutan vs suhu jenuh air murni; garis isoster konsentrasi massa LiBr (50%–70%); batas kelarutan (garis kristalisasi); pengaruh tekanan vakum.</p>
  <h4>Definisi &amp; notasi</h4><p>X_LiBr = fraksi massa LiBr (%); T_sol = suhu larutan (°C); T_dp = suhu jenuh air murni atau dew point (°C); p = tekanan absolut (kPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Plot suhu air jenuh di evaporator (mis. 5 °C, p = 0,87 kPa) pada sumbu vertikal. Langkah 2: Geser mendatar ke garis konsentrasi larutan kuat (mis. 62%). Langkah 3: Baca suhu larutan minimum dan cek jaraknya ke kurva kristalisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tekanan evaporator sekitar 0,87 kPa (5 °C), larutan LiBr 57% berada di kisaran 35–38 °C di absorber, sedangkan di generator 40 °C kondenser (7,38 kPa) larutan 62% membutuhkan T_g sekitar 88–90 °C. Latihan: Perkirakan suhu minimum yang aman sebelum LiBr 62% mengkristal.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan pembacaan grafik standar Herold, Radermacher &amp; Klein (2016); tidak menurunkan korelasi polinomial entalpi.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada Bab 5 (neraca massa) dan Bab 7 (pencegahan kristalisasi).</p>
  <h4>Kesalahan umum</h4><p>Membaca tekanan vakum sebagai tekanan gauge negatif tanpa mengonversi ke tekanan absolut (kPa abs).</p>
  </details>
  <details>
  <summary><h3>C. Entalpi larutan, panas pencampuran, dan panas pengenceran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kontribusi energi kimia-fisika ketika uap refrigeran diserap oleh larutan pekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban kalor absorber tambahan yang timbul akibat panas pencampuran eksotermik.</p>
  <h4>Poin bahasan</h4><p>Panas laten kondensasi vs panas pengenceran (heat of mixing); deviasi dari larutan ideal; peningkatan beban penolakan kalor di absorber; pengaruh pada COP_th.</p>
  <h4>Definisi &amp; notasi</h4><p>h_mix = entalpi pencampuran (kJ/kg); q_a = kalor dilepas absorber per kg refrigeran (kJ/kg); h_v = entalpi uap refrigeran (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tentukan entalpi uap masuk absorber h_v dan larutan masuk h_s. Langkah 2: Tentukan entalpi larutan keluar h_w pada suhu dan tekanan absorber. Langkah 3: Hitung kalor buang absorber Q_a = m_r·h_v + m_s·h_s − m_w·h_w.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem air–LiBr, karena adanya panas pengenceran, kalor yang dibuang di absorber selalu lebih besar daripada panas laten evaporator sekitar 10–25%, sehingga Q_a &gt; Q_e. Latihan: Jelaskan mengapa peningkatan beban Q_a memengaruhi kapasitas menara pendingin.</p>
  <h4>Batas Cakupan</h4><p>Analisis berbasis neraca energi makro; tidak menurunkan energi bebas Gibbs ekses. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Mendasari neraca energi absorber di Bab 4 dan penolakan kalor Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan beban absorber sama persis dengan beban evaporator tanpa memasukkan panas pengenceran dan kalor sensibel larutan.</p>
  </details>
  <details>
  <summary><h3>D. Perilaku keseimbangan uap–cair (VLE) sistem amonia–air</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa uap yang meninggalkan generator NH₃–H₂O selalu membawa fraksi air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perlunya rektifikasi uap dan pergeseran suhu (temperature glide) pada sistem NH₃–H₂O.</p>
  <h4>Poin bahasan</h4><p>Perbedaan titik didih NH₃ (−33,3 °C) dan H₂O (100 °C) pada 101,3 kPa; kurva titik didih dan titik embun; kandungan uap air terbawa ke evaporator; penumpukan air dan naiknya suhu evaporasi.</p>
  <h4>Definisi &amp; notasi</h4><p>x_NH3 = fraksi massa NH₃ di fase cair; y_NH3 = fraksi massa NH₃ di fase uap; T_glide = rentang suhu saat penguapan atau kondensasi campuran (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Baca komposisi fase uap y_NH3 yang seimbang dengan x_NH3 di generator. Langkah 2: Evaluasi fraksi air (1 − y_NH3) yang ikut menguap. Langkah 3: Tentukan kebutuhan kemurnian uap sebelum masuk kondenser.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika uap dari generator NH₃–H₂O hanya memiliki kemurnian 95% massa NH₃, sisa 5% air akan menumpuk di evaporator dan menaikkan suhu evaporasi sehingga target −15 °C gagal tercapai. Latihan: Hitung massa air yang masuk ke evaporator per jam jika laju uap 0,10 kg/s pada kemurnian 99,5%.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi diagram kesetimbangan; desain kolom baki distilasi detail ada di luar cakupan buku. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Diperlukan sebelum Bab 9 (sistem NH₃–H₂O) dan Bab 10 (rektifikasi uap).</p>
  <h4>Kesalahan umum</h4><p>Menganggap uap dari generator NH₃–H₂O bersifat murni 100% seperti uap air pada chiller LiBr.</p>
  </details>
  <details>
  <summary><h3>E. Pasangan fluida alternatif dan riset fluida ionik serta garam baru</h3></summary>
  <p><strong>Catatan:</strong> Meninjau secara ringkas kandidat pasangan selain LiBr dan NH₃ serta alasan dominasi dua pasangan klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai secara kritis keunggulan dan hambatan komersialisasi pasangan fluida kerja alternatif.</p>
  <h4>Poin bahasan</h4><p>Pasangan H₂O–LiCl dan H₂O–CaCl₂; NH₃–NaSCN dan NH₃–LiNO₃; cairan ionik (ionic liquids) sebagai absorben non-kristal; kendala viskositas, biaya, dan data properti.</p>
  <h4>Definisi &amp; notasi</h4><p>Ionic liquid = garam cair bersuhu leleh rendah; μ = viskositas dinamik (mPa·s); GWP = potensi pemanasan global (0 untuk air, &lt;1 untuk NH₃).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Bandingkan viskositas dan kapasitas panas fluida alternatif terhadap LiBr 60%. Langkah 2: Periksa apakah pasangan menghilangkan risiko kristalisasi atau rektifikasi. Langkah 3: Tinjau ketersediaan data standar ASHRAE dan rekam jejak operasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan NH₃–LiNO₃ tidak memerlukan rektifikasi karena absorben tidak menguap, namun viskositas tinggi menurunkan koefisien perpindahan panas di absorber. Latihan: Susun tabel perbandingan singkat antara H₂O–LiBr, NH₃–H₂O, dan NH₃–LiNO₃ berdasarkan empat kriteria teknis.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan ringkas tren teknologi; tidak membahas sintesis kimia cairan ionik. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menutup dasar termodinamika fluida kerja sebelum masuk ke batas Carnot pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan hasil uji laboratorium berskala watt dengan kesiapan industri chiller ratusan kilowatt.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Batas Termodinamika Carnot dan Nilai COP Ideal Siklus Absorpsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan batas atas teoritis efisiensi refrigerasi absorpsi menggunakan model mesin kalor dan mesin pendingin Carnot gabungan.</p>
  <details>
  <summary><h3>A. Model ekuivalen mesin kalor Carnot dan chiller Carnot</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan COP maksimal siklus absorpsi tiga reservoir suhu secara ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas atas termodinamika COP_max siklus absorpsi untuk sembarang suhu generator, lingkungan, dan evaporator.</p>
  <h4>Poin bahasan</h4><p>Kombinasi mesin kalor (T_g ke T_0) yang menggerakkan pompa kalor/chiller terbalik (T_e ke T_0); asumsi reversibilitas internal dan eksternal; satuan wajib Kelvin.</p>
  <h4>Definisi &amp; notasi</h4><p>T_g, T_0, T_e = suhu mutlak generator, penolakan kalor (absorber/kondenser), dan evaporator (K); η_C = efisiensi Carnot; COP_C,r = COP refrigerasi Carnot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Konversi seluruh suhu dari °C ke Kelvin (T + 273,15). Langkah 2: Hitung efisiensi mesin kalor η_C = (T_g − T_0)/T_g dan COP_C,r = T_e/(T_0 − T_e). Langkah 3: Kalikan keduanya untuk memperoleh COP_max = η_C · COP_C,r.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk chiller single-effect dengan T_g = 90 °C (363,15 K), T_0 = 30 °C (303,15 K), dan T_e = 5 °C (278,15 K), η_C = 0,1652, COP_C,r = 11,126, sehingga COP_max = 1,84. Latihan: Hitung COP_max bila T_g turun ke 80 °C dengan T_0 dan T_e tetap (hasil acuan: 1,58).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan seluruh penolakan kalor terjadi pada satu suhu T_0 seragam; tidak menghitung rugi entropi lokal. Rujukan utama: Herold, Radermacher &amp; Klein (2016); Stoecker &amp; Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur efisiensi hukum kedua untuk seluruh siklus pada Bab 6, 8, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu dalam derajat Celsius ke persamaan Carnot sehingga nilai COP_max meleset ekstrem.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan COP_max single-effect, double-effect, dan NH₃–H₂O</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi bagaimana kenaikan suhu generator dan penurunan suhu evaporator menggeser batas Carnot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kuantitatif mengapa double-effect memiliki COP jauh lebih tinggi dan pendinginan suhu minus jauh lebih rendah.</p>
  <h4>Poin bahasan</h4><p>Pengaruh T_g dari 90 °C ke 160 °C; pengaruh T_e dari 5 °C ke −15 °C; rasio kinerja nyata terhadap COP_max (efisiensi eksergi / hukum kedua).</p>
  <h4>Definisi &amp; notasi</h4><p>η_II = COP_aktual / COP_max (efisiensi hukum kedua atau fraksi Carnot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tetapkan pasangan suhu (T_g, T_0, T_e) untuk ketiga skenario. Langkah 2: Hitung COP_max masing-masing. Langkah 3: Bagi COP operasional lazim dengan COP_max untuk menilai margin ireversibilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Single-effect (90/30/5 °C) memberi COP_max = 1,84 (COP nyata 0,72 → η_II = 39%). Double-effect (160/30/5 °C) memberi COP_max = 3,34 (COP nyata 1,25 → η_II = 37%). NH₃–H₂O (120/35/−15 °C) memberi COP_max = 1,12. Latihan: Hitung η_II jika NH₃–H₂O bekerja pada COP nyata 0,52.</p>
  <h4>Batas Cakupan</h4><p>Berdasarkan referensi termodinamika Herold, Radermacher &amp; Klein (2016); mengabaikan variasi suhu internal fluida.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas ideal dengan kinerja chiller nyata pada Bab 6, 8, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai COP_th = 1,25 pada chiller double-effect melanggar hukum pertama termodinamika.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas COP terhadap suhu air pendingin dan menara pendingin</h3></summary>
  <p><strong>Catatan:</strong> Mengukur dampak kenaikan suhu penolakan kalor T_0 pada iklim tropis lembap terhadap kapasitas dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi penurunan batas COP ketika suhu bola basah lingkungan menaikkan suhu air pendingin dari 30 °C ke 35 °C.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan suhu bola basah (wet-bulb); perubahan COP_max per 1 °C kenaikan T_0; kebutuhan menara pendingin lebih besar di daerah lembap seperti Indonesia.</p>
  <h4>Definisi &amp; notasi</h4><p>T_wb = suhu bola basah udara luar (°C); T_cw,in = suhu air pendingin masuk absorber (°C); ΔCOP/ΔT_0 = sensitivitas COP terhadap suhu lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tetapkan kondisi dasar T_g = 90 °C, T_e = 5 °C, T_0 = 30 °C (COP_max = 1,84). Langkah 2: Ulangi perhitungan pada T_0 = 32 °C dan T_0 = 35 °C. Langkah 3: Hitung persentase penurunan COP_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan T_0 hanya dari 30 °C ke 32 °C pada T_g = 100 °C dan T_e = 7 °C menghasilkan COP_max = 2,04; bila T_g tertahan di 90 °C dan T_e = 5 °C, naiknya T_0 ke 35 °C menurunkan COP_max secara tajam. Latihan: Hitung persentase penurunan COP_max jika T_g = 90 °C, T_e = 5 °C, dan T_0 naik dari 30 °C ke 35 °C.</p>
  <h4>Batas Cakupan</h4><p>Model Carnot memperkirakan tren sensitivitas; kurva koreksi kapasitas pabrikan tetap diperlukan untuk perancangan akhir. Rujukan utama: Herold, Radermacher &amp; Klein (2016); Stoecker &amp; Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan Bab 15 tentang beban menara pendingin dan pemilihan pompa air pendingin.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan asumsi kondisi pengujian AHRI subtropis secara langsung di iklim pesisir tropis lembap.</p>
  </details>
  <details>
  <summary><h3>D. Sumber ireversibilitas utama pada siklus absorpsi nyata</h3></summary>
  <p><strong>Catatan:</strong> Memetakan lokasi pembangkitan entropi terbesar yang memangkas COP dari 1,84 menjadi 0,72.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi komponen mana yang paling bertanggung jawab atas kehilangan kinerja termodinamika.</p>
  <h4>Poin bahasan</h4><p>Beda suhu hingga (finite ΔT) pada keempat penukar kalor; pencampuran tak reversibel larutan; ekspansi throttling isentalpik; rugi kalor ke lingkungan; superheat uap di absorber.</p>
  <h4>Definisi &amp; notasi</h4><p>S_gen = laju pembangkitan entropi (kW/K); I = laju destruksi eksergi = T_0·S_gen (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tuliskan neraca entropi untuk generator, absorber, kondenser, evaporator, dan SHX. Langkah 2: Urutkan komponen berdasarkan besar I = T_0·S_gen. Langkah 3: Prioritaskan perbaikan desain (mis. memperbesar efektivitas SHX).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagian besar destruksi eksergi pada chiller LiBr single-effect terjadi di generator dan absorber karena gradien suhu penggerak dan panas pengenceran, bukan di pompa larutan. Latihan: Jelaskan mengapa penukar kalor larutan (SHX) dapat menurunkan destruksi eksergi generator.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan kualitatif-kuantitatif dasar; tidak menghitung simulasi exergoeconomic biaya per komponen. Rujukan utama: Herold, Radermacher &amp; Klein (2016); Stoecker &amp; Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar analisis efektivitas SHX di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira kehilangan efisiensi terbesar berasal dari gesekan pompa larutan.</p>
  </details>
  <details>
  <summary><h3>E. Definisi pompa kalor absorpsi Tipe I dan Tipe II (heat transformer)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tujuan penggunaan siklus absorpsi untuk pendinginan, pemanasan, dan peningkatan suhu panas buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konfigurasi COP pendinginan (Q_e/Q_g), COP pemanasan ((Q_a+Q_c)/Q_g), dan heat transformer.</p>
  <h4>Poin bahasan</h4><p>Absorption chiller (output Q_e pada T_e rendah); absorption heat pump Tipe I (output Q_a+Q_c pada T_0 sedang); heat transformer Tipe II (input panas sedang, output panas tinggi di absorber).</p>
  <h4>Definisi &amp; notasi</h4><p>COP_cool = Q_e / Q_g; COP_heat = (Q_a + Q_c) / Q_g ≈ 1 + COP_cool; COP_HT = Q_a / (Q_g + Q_e).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Identifikasi suhu keluaran yang bernilai ekonomis bagi proses. Langkah 2: Pilih rasio energi keluaran bermanfaat dibagi masukan kalor penggerak. Langkah 3: Pastikan seluruh neraca energi total tetap nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Chiller single-effect ber-COP_cool = 0,72 jika dioperasikan sebagai pompa kalor Tipe I memiliki COP_heat sekitar 1,72 karena kalor generator ikut dimanfaatkan bersama kalor evaporator. Latihan: Hitung keluaran kalor pemanasan jika Q_g = 694,4 kW dan Q_e = 500 kW.</p>
  <h4>Batas Cakupan</h4><p>Uraian singkat pembeda tipe siklus; fokus buku tetap pada mode pendinginan (absorption chiller). Rujukan utama: Herold, Radermacher &amp; Klein (2016); Stoecker &amp; Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi termodinamika sebelum masuk ke anatomi komponen pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka COP pompa kalor Tipe I (1,7) langsung dengan COP chiller (0,72) seolah keduanya beban pendinginan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Arsitektur Empat Komponen Utama: Generator, Absorber, Kondenser, dan Evaporator</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah peran termodinamika, kondisi tekanan, dan aliran fluida pada empat bejana utama siklus absorpsi.</p>
  <details>
  <summary><h3>A. Generator (desorber): pemisahan uap refrigeran dengan kalor eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme pendidihan selektif refrigeran dari larutan lemah menggunakan sumber kalor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun neraca massa dan energi pada generator serta memahami hubungan suhu sumber panas dan tekanan kondenser.</p>
  <h4>Poin bahasan</h4><p>Umpan larutan lemah (weak/dilute solution); suplai kalor (air panas, uap, atau gas buang); keluaran uap refrigeran dan larutan pekat (strong/concentrated solution); pendekatan suhu (approach temperature).</p>
  <h4>Definisi &amp; notasi</h4><p>Q_g = laju kalor generator (kW); m_w = laju massa larutan lemah (kg/s); m_s = laju massa larutan pekat (kg/s); m_r = laju massa uap refrigeran (kg/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tetapkan neraca massa total m_w = m_s + m_r. Langkah 2: Tetapkan neraca massa absorben m_w·X_w = m_s·X_s. Langkah 3: Hitung kebutuhan kalor generator Q_g = m_r·h_v + m_s·h_s − m_w·h_w.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk beban dingin 500 kW dengan COP_th = 0,72, generator memerlukan suplai Q_g = 694,4 kW, setara laju uap jenuh 100 kPa sekitar 0,308 kg/s (h_fg = 2.257 kJ/kg). Latihan: Hitung laju aliran uap jika Q_g turun menjadi 400 kW pada chiller double-effect (h_fg = 2.080 kJ/kg pada ~160 °C).</p>
  <h4>Batas Cakupan</h4><p>Membahas fungsi termal komponen; tidak merancang ketebalan tabung atau baffle internal generator. Rujukan utama: Stoecker &amp; Jones (1982); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan neraca massa di Bab 5 dan sumber kalor di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suhu uap yang keluar generator sama dengan suhu titik embun kondenser tanpa memperhitungkan superheat larutan.</p>
  </details>
  <details>
  <summary><h3>B. Kondenser: pencairan uap refrigeran dan penolakan kalor laten</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan konversi uap refrigeran bertekanan tinggi menjadi cairan jenuh menggunakan air pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban kalor kondenser dan laju alir refrigeran terkondensasi dari kapasitas pendinginan.</p>
  <h4>Poin bahasan</h4><p>Uap superheat masuk dari generator (atau rektifier pada NH₃); pelepasan kalor sensibel dan laten ke air pendingin; cairan jenuh keluar menuju katup ekspansi; tata letak cangkang atas pada chiller LiBr.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_c = beban kalor kondenser (kW); h_v,in = entalpi uap masuk (kJ/kg); h_l,out = entalpi cairan jenuh keluar (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tentukan laju massa refrigeran m_r ≈ Q_e / h_fg,e. Langkah 2: Tentukan beda entalpi kondensasi Δh_c. Langkah 3: Hitung Q_c = m_r · Δh_c dan konfirmasikan aliran air pendingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kapasitas Q_e = 500 kW dengan h_fg air di evaporator 2.489 kJ/kg, laju refrigeran m_r sekitar 0,201 kg/s. Beban kondenser berada di kisaran 500–530 kW tergantung derajat superheat uap. Latihan: Jika air pendingin masuk kondenser 30 °C dan naik 4 °C, hitung laju massa air pendingin kondenser untuk Q_c = 520 kW.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsi siklus; tidak membahas perhitungan fouling faktor korosi pipa secara detail. Rujukan utama: Stoecker &amp; Jones (1982); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Bekerja berpasangan dengan katup ekspansi dan evaporator, serta membebani menara pendingin di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan air dingin gedung ke kondenser atau menukar urutan seri air pendingin tanpa memeriksa suhu pendekatan.</p>
  </details>
  <details>
  <summary><h3>C. Evaporator: penyerapan beban pendinginan gedung atau proses</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penguapan refrigeran bertekanan rendah yang mendinginkan air dingin atau fluida proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas evaporator dan memahami peran pompa resirkulasi semprot refrigeran pada chiller LiBr.</p>
  <h4>Poin bahasan</h4><p>Ekspansi isentalpik ke tekanan rendah; penguapan film tipis di permukaan luar tabung; pompa semprot refrigeran (spray pump) agar tabung terbasahi merata; suhu pendekatan evaporator 1–2 °C.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_e = kapasitas pendinginan (kW); T_chw,in/out = suhu air dingin masuk/keluar (°C); T_e = suhu evaporasi (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung beban Q_e = m_chw · c_p · (T_chw,in − T_chw,out). Langkah 2: Tentukan tekanan jenuh yang sesuai T_e. Langkah 3: Periksa bahwa T_e &gt; 0 °C untuk refrigeran air guna mencegah pembekuan tabung.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghasilkan Q_e = 500 kW dengan ΔT air dingin 5 °C (12 °C ke 7 °C), laju air dingin adalah 500 / (4,186 × 5) = 23,9 kg/s. Latihan: Tentukan risiko operasional bila aliran air dingin turun mendadak sementara pompa semprot tetap berjalan.</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip penguapan film luar tabung; tidak merinci ukuran nosel semprot. Rujukan utama: Stoecker &amp; Jones (1982); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke absorber melalui saluran uap besar bertekanan rendah.</p>
  <h4>Kesalahan umum</h4><p>Menyetel suhu air dingin keluar di bawah 4 °C pada chiller air–LiBr sehingga memicu risiko pembekuan air di evaporator.</p>
  </details>
  <details>
  <summary><h3>D. Absorber: penangkapan uap refrigeran ke dalam larutan pekat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan proses absorpsi eksotermik dan peran air pendingin menjaga tekanan uap larutan tetap rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban kalor absorber dan menjelaskan bagaimana suhu absorber mengendalikan kapasitas chiller secara keseluruhan.</p>
  <h4>Poin bahasan</h4><p>Semprotan larutan pekat (strong solution) dingin; penyerapan uap air dari evaporator; pengenceran kembali menjadi larutan lemah; pelepasan panas pengenceran dan laten ke air pendingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_a = beban kalor absorber (kW); p_a = tekanan absolut absorber (kPa); η_abs = efektivitas pendekatan absorber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan p_a sedikit lebih rendah dari p_e agar uap mengalir alami. Langkah 2: Hitung beban Q_a dari neraca energi absorber. Langkah 3: Evaluasi kenaikan suhu air pendingin melalui absorber dan kondenser.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada chiller 500 kW single-effect (Q_g = 694,4 kW, W_p = 2,0 kW, Q_c ≈ 520 kW), absorber membuang sekitar Q_a = 1.196,4 − 520 = 676,4 kW. Latihan: Mengapa air pendingin dari menara lazim dialirkan ke absorber terlebih dahulu sebelum ke kondenser?</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip perpindahan panas-massa gabungan makro; tidak memodelkan koefisien difusi film jatuh. Rujukan utama: Stoecker &amp; Jones (1982); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan pompa larutan dan risiko kristalisasi pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap uap refrigeran harus didorong kompresor untuk masuk ke absorber, padahal gradien tekanan uap larutan sudah menariknya.</p>
  </details>
  <details>
  <summary><h3>E. Pompa larutan dan katup ekspansi: batas tekanan tinggi dan rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemisahan dua zona tekanan internal serta peran masing-masing alat bantu aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan perubahan tekanan, suhu, dan fase fluida saat melintasi pompa larutan dan perangkat ekspansi.</p>
  <h4>Poin bahasan</h4><p>Batas tekanan tinggi (generator–kondenser) dan tekanan rendah (evaporator–absorber); katup ekspansi atau orifice pada refrigeran; throttle larutan pekat; pencegahan kavitasi pompa larutan.</p>
  <h4>Definisi &amp; notasi</h4><p>NPSH_a = Net Positive Suction Head tersedia (m); Δp_sys = beda tekanan operasi sistem (kPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tentukan selisih tekanan Δp_sys = p_cond − p_evap. Langkah 2: Periksa NPSH pompa larutan yang sangat kritis pada sistem vakum LiBr. Langkah 3: Evaluasi flashing uap pada katup ekspansi refrigeran dan larutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem air–LiBr, Δp_sys hanya sekitar 6–8 kPa (0,87 kPa ke 7,38 kPa), sehingga head pompa larutan rendah tetapi rentan kavitasi karena larutan berada dekat titik didih. Latihan: Bandingkan Δp_sys tersebut dengan sistem NH₃–H₂O yang bekerja antara ~236 kPa dan ~1.350 kPa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan jenis seal mekanis atau pompa canned-motor dari katalog vendor. Rujukan utama: Stoecker &amp; Jones (1982); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar neraca sirkulasi tertutup pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan pompa larutan pada posisi tinggi di atas permukaan cairan absorber sehingga memicu kavitasi instan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Neraca Massa, Rasio Sirkulasi, dan Penukar Kalor Larutan (SHX)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi aliran massa biner tertutup dan peran vital penukar kalor larutan (solution heat exchanger) dalam mendongkrak COP_th.</p>
  <details>
  <summary><h3>A. Konsep rasio sirkulasi larutan (f) dan implikasinya pada efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus rasio sirkulasi larutan dari kekekalan massa total dan kekekalan massa absorben.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio sirkulasi f, laju aliran larutan lemah, dan larutan pekat dari konsentrasi dan laju refrigeran.</p>
  <h4>Poin bahasan</h4><p>Definisi rasio sirkulasi f = m_w / m_r; pengaruh pelebaran selisih konsentrasi (X_s − X_w); tradeoff antara f kecil (efisien) dan risiko kristalisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>f = rasio sirkulasi (tanpa dimensi); X_w = fraksi massa larutan lemah; X_s = fraksi massa larutan pekat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung ΔX = X_s − X_w. Langkah 2: Hitung rasio sirkulasi f = X_s / ΔX. Langkah 3: Hitung m_w = f·m_r dan m_s = (f − 1)·m_r.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan X_w = 0,57, X_s = 0,62, dan m_r = 0,210 kg/s, diperoleh f = 0,62 / (0,62 − 0,57) = 12,40; m_w = 2,604 kg/s; dan m_s = 2,394 kg/s. Latihan: Hitung ulang f bila X_w = 0,56 dan X_s = 0,63, lalu tafsirkan dampaknya pada beban pemanasan larutan.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kondisi tunak tanpa kebocoran massa; tidak membahas dinamika akumulasi transien. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Mendasari perhitungan pompa dan penukar kalor larutan pada subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Membalik pembilang menjadi X_w/(X_s − X_w) sehingga nilai laju larutan lemah dan pekat tertukar.</p>
  </details>
  <details>
  <summary><h3>B. Penukar kalor larutan (SHX): mekanisme pemulihan kalor internal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana larutan pekat panas dari generator memanaskan awal larutan lemah dingin dari absorber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perpindahan kalor internal Q_shx dan suhu keluar kedua aliran menggunakan metode efektivitas.</p>
  <h4>Poin bahasan</h4><p>Pengurangan beban generator Q_g dan beban absorber Q_a secara simultan; penentuan kapasitas panas minimum C_min; risiko kristalisasi di sisi dingin larutan pekat SHX.</p>
  <h4>Definisi &amp; notasi</h4><p>ε_shx = efektivitas SHX; C_w = m_w·c_p,w (kW/K); C_s = m_s·c_p,s (kW/K); C_min = min(C_w, C_s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung C_w dan C_s, lalu pilih C_min. Langkah 2: Hitung Q_shx = ε_shx · C_min · (T_s,in − T_w,in). Langkah 3: Hitung T_w,out = T_w,in + Q_shx/C_w dan T_s,out = T_s,in − Q_shx/C_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m_w = 2,604 kg/s (c_p = 1,92), m_s = 2,394 kg/s (c_p = 1,80), T_w,in = 36 °C, T_s,in = 88 °C, dan ε_shx = 0,75: C_w = 5,000 kW/K, C_s = 4,309 kW/K, sehingga Q_shx = 168,1 kW, T_w,out = 69,6 °C, dan T_s,out = 49,0 °C. Latihan: Evaluasi ulang T_s,out bila ε_shx dinaikkan ke 0,85 dan periksa margin kristalisasi.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan c_p rata-rata konstan dan tanpa rugi kalor ke kulit luar. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 (generator/absorber) dengan pencegahan kristalisasi di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan suhu T_s,out yang terlalu tajam sehingga garam LiBr membeku tepat di dalam pelat SHX.</p>
  </details>
  <details>
  <summary><h3>C. Neraca energi global siklus absorpsi (hukum pertama)</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa konsistensi seluruh aliran energi masuk dan keluar pada batas kontrol chiller absorpsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi angka laporan uji pabrikan dengan menutup neraca energi total kurang dari 2% selisih.</p>
  <h4>Poin bahasan</h4><p>Aliran masuk (Q_e + Q_g + W_p) versus aliran keluar (Q_a + Q_c + Q_loss); pemeriksaan konsistensi COP_th; peran Q_shx yang saling meniadakan pada batas global.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_rej = Q_a + Q_c (kW); ε_bal = |(ΣQ_in − ΣQ_out) / ΣQ_in| × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Jumlahkan seluruh energi masuk Q_in = Q_e + Q_g + W_p. Langkah 2: Jumlahkan seluruh energi keluar Q_out = Q_a + Q_c. Langkah 3: Verifikasi keseimbangan dan identifikasi kehilangan kalor radiasi/konveksi cangkang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk chiller 500 kW single-effect (COP_th = 0,72, W_p = 2,0 kW): Q_g = 694,4 kW, maka Q_rej = 500,0 + 694,4 + 2,0 = 1.196,4 kW (2,39× Q_e). Latihan: Verifikasi total Q_rej untuk chiller double-effect 500 kW (COP_th = 1,25, W_p = 2,5 kW).</p>
  <h4>Batas Cakupan</h4><p>Digunakan sebagai pemeriksaan validasi termal makro, bukan perhitungan perpindahan panas transien. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada Bab 15 untuk penentuan kapasitas menara pendingin.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan Q_shx ke sisi penolakan kalor menara pendingin padahal itu aliran internal tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh presisi sensor dan propagasi ketidakpastian pada neraca</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa besar galat kecil pada pembacaan suhu dan konsentrasi menggeser hasil perhitungan f dan COP_th.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan rentang ketidakpastian COP_th dan rasio sirkulasi akibat akurasi instrumentasi lapangan.</p>
  <h4>Poin bahasan</h4><p>Ketidakpastian sensor RTD ±0,1 °C vs termokopel ±1 °C; sensitivitas ΔX = X_s − X_w yang sempit (hanya ~5%); kesalahan pembacaan flowmeter air panas.</p>
  <h4>Definisi &amp; notasi</h4><p>u_c = ketidakpastian gabungan; ΔX = selisih konsentrasi massa larutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Identifikasi variabel paling sensitif (biasanya ΔT air dingin dan ΔX). Langkah 2: Hitung dampak pergeseran ±0,5% pada X_s terhadap nilai f. Langkah 3: Tentukan batas toleransi neraca energi untuk pengujian komisioning.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ΔX sebenarnya 5% (0,62 − 0,57 → f = 12,4), kesalahan pembacaan 0,5% massa saja mengubah f menjadi 11,3 atau 13,8 (geseran &gt;10%). Latihan: Jelaskan mengapa pengukuran langsung Q_e dan Q_g lebih andal daripada menghitung COP dari f lapangan.</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas praktis tingkat sistem; tidak menurunkan propagasi matriks kovarians penuh. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan pembacaan data operasi pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu titik pengukuran suhu permukaan pipa luar tanpa sumur termometer (thermowell) untuk menghitung COP.</p>
  </details>
  <details>
  <summary><h3>E. Latihan terpadu pemodelan lembar kerja siklus single-effect</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan neraca massa, f, SHX, dan COP_th ke dalam satu alur hitung iteratif berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun urutan perhitungan lengkap siklus single-effect untuk memverifikasi kinerja nominal chiller.</p>
  <h4>Poin bahasan</h4><p>Urutan input (T_e, T_c, T_a, T_g, Q_e, ε_shx); penentuan titik keadaan 1–10; perhitungan iteratif m_r, m_w, m_s, Q_shx, Q_g, Q_a, Q_c, COP_th.</p>
  <h4>Definisi &amp; notasi</h4><p>State points 1–10 = penomoran standar titik fluida pada diagram Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tentukan empat suhu dan dua tekanan operasi. Langkah 2: Baca atau hitung (X, T, p, h) pada seluruh 10 titik. Langkah 3: Tutup neraca energi tiap komponen dan cek COP_th akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan target Q_e = 500 kW, langkah terpadu ini menghubungkan m_r ≈ 0,201–0,210 kg/s, f = 12,40, Q_shx = 168,1 kW, Q_g = 694,4 kW, dan COP_th = 0,72. Latihan: Ubah suhu air pendingin +2 °C pada lembar kerja dan catat pergeseran Q_g serta Q_rej.</p>
  <h4>Batas Cakupan</h4><p>Model terfokus pada kondisi tunak (steady-state); tidak mencakup transien start-up atau shutdown. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari teori dasar menuju pembahasan spesifik chiller air–LiBr (Bab 6) dan efek ganda (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah validasi konvergensi suhu larutan sebelum membaca nilai entalpi akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Teknologi Chiller Absorpsi Air–LiBr Efek Tunggal (Single-Effect)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konstruksi fungsional, kondisi operasi lazim, dan kinerja tipikal chiller air–LiBr single-effect berpenggerak air panas atau uap rendah.</p>
  <details>
  <summary><h3>A. Konfigurasi dua cangkang (two-shell) dan integrasi vakum LiBr</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penataan fisik generator–kondenser di cangkang atas dan evaporator–absorber di cangkang bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar alur uap, larutan, air dingin, dan air pendingin pada chiller LiBr two-shell standar.</p>
  <h4>Poin bahasan</h4><p>Cangkang atas bertekanan ~7–8 kPa abs; cangkang bawah bertekanan ~0,8–1,0 kPa abs; sambungan U-trap/orifice dan penukar kalor pelat SHX di sisi luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Two-shell = konstruksi dua bejana vakum utama; U-trap = segel hidrolik cair pencegah pintasan uap antar zona tekanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Telusuri lintasan uap air murni dari generator ke kondenser, lalu turun sebagai cairan ke evaporator. Langkah 2: Telusuri lintasan uap menuju absorber dan pencampuran kembali ke larutan. Langkah 3: Tandai posisi segel hidrolik antara zona tekanan tinggi dan rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada chiller LiBr 500 kW, selisih tekanan hanya ~6,5 kPa sehingga tinggi kolom cairan air sekitar 0,66 m atau larutan LiBr sekitar 0,41 m sudah cukup menjadi segel tekanan alami. Latihan: Hitung tinggi kolom segel larutan LiBr (ρ = 1.600 kg/m³) untuk menahan Δp = 8 kPa.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tata letak fungsional sistem; tidak membahas gambar las bejana tekan ASME Section VIII. Rujukan utama: ASHRAE (2021); McQuiston, Parker &amp; Spitler (2005).</p>
  <h4>Keterkaitan</h4><p>Memperjelas anatomi praktis sebelum masuk ke Bab 7 mengenai pemeliharaan vakum.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua cangkang tersebut terpisah karena suhu dinding yang ekstrem, padahal keduanya berfungsi memisahkan zona tekanan dan meminimalkan rugi aliran uap.</p>
  </details>
  <details>
  <summary><h3>B. Rentang operasi suhu air panas dan uap tekanan rendah</h3></summary>
  <p><strong>Catatan:</strong> Memetakan jendela suhu sumber panas penggerak agar chiller single-effect menghasilkan kapasitas nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan laju aliran dan suhu pasok air panas masuk/keluar generator dengan beban desain.</p>
  <h4>Poin bahasan</h4><p>Air panas 80–110 °C (lazim 90/80 °C atau 95/85 °C); uap jenuh 0,05–0,15 MPa(g); batas kapasitas bila suhu sumber panas turun di bawah 75 °C.</p>
  <h4>Definisi &amp; notasi</h4><p>T_hw,in/out = suhu air panas masuk/keluar generator (°C); ΔT_hw = rentang penurunan suhu air panas di generator (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung kebutuhan panas Q_g = Q_e / COP_th. Langkah 2: Hitung laju alir air panas m_hw = Q_g / (c_p · ΔT_hw). Langkah 3: Periksa bahwa T_hw,out masih cukup tinggi di atas suhu larutan pekat untuk menjaga pendekatan suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Q_g = 694,4 kW dengan air panas 95 °C masuk dan 85 °C keluar (ΔT = 10 °C), laju air panas yang dibutuhkan adalah 694,4 / (4,186 × 10) = 16,6 kg/s. Latihan: Hitung ulang m_hw jika ΔT diperbesar menjadi 15 °C (95/80 °C) dan jelaskan efeknya terhadap ukuran pipa serta kapasitas generator.</p>
  <h4>Batas Cakupan</h4><p>Rentang mengikuti praktik ASHRAE (2021) dan spesifikasi umum pabrikan single-effect.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama Bab 12 (panas buang) dan Bab 13 (surya termal).</p>
  <h4>Kesalahan umum</h4><p>Memperbesar ΔT air panas secara berlebihan demi mengecilkan pompa hingga suhu keluaran mendekati suhu larutan dan kapasitas generator anjlok.</p>
  </details>
  <details>
  <summary><h3>C. Susunan aliran air pendingin seri versus paralel pada absorber–kondenser</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dampak penataan aliran air pendingin terhadap efisiensi dan margin kristalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih susunan aliran air pendingin seri (absorber→kondenser) yang optimal bagi iklim operasi lokal.</p>
  <h4>Poin bahasan</h4><p>Susunan seri standar (suhu terendah masuk absorber terlebih dahulu); susunan paralel (debit lebih besar, head berbeda); pembagian kenaikan suhu air pendingin ΔT_a dan ΔT_c.</p>
  <h4>Definisi &amp; notasi</h4><p>T_cw,in = suhu air pendingin masuk (°C); T_cw,mid = suhu antara absorber dan kondenser (°C); T_cw,out = suhu keluar menuju menara (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tentukan total beban Q_rej = Q_a + Q_c. Langkah 2: Hitung laju aliran total m_cw = Q_rej / (4,186 · ΔT_cw). Langkah 3: Evaluasi kenaikan suhu di absorber (~55% dari ΔT_cw) dan kondenser (~45%).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Q_rej = 1.196,4 kW dengan ΔT_cw = 5,5 °C, laju air pendingin adalah 52,0 kg/s. Dalam susunan seri, suhu air naik dari 30,0 °C → ~33,1 °C (absorber) → 35,5 °C (kondenser). Latihan: Jelaskan mengapa susunan seri menjaga konsentrasi larutan absorber lebih encer.</p>
  <h4>Batas Cakupan</h4><p>Mencakup susunan hidrolik standar chiller; tidak merinci pemipaan header menara pendingin majemuk. Rujukan utama: ASHRAE (2021); McQuiston, Parker &amp; Spitler (2005).</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke Bab 15 mengenai daya pompa dan menara pendingin.</p>
  <h4>Kesalahan umum</h4><p>Menyuplai kondenser terlebih dahulu pada iklim panas sehingga suhu absorber naik dan efisiensi penyerapan uap turun tajam.</p>
  </details>
  <details>
  <summary><h3>D. Kinerja beban parsial dan respons terhadap suhu air pendingin rendah</h3></summary>
  <p><strong>Catatan:</strong> Mengamati perubahan COP_th saat beban pendinginan turun ke 25%–75% kapasitas nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan keunggulan kurva beban parsial chiller absorpsi sambil mencegah pendinginan berlebih (overcooling) yang memicu kristalisasi.</p>
  <h4>Poin bahasan</h4><p>Kurva COP_th relatif stabil dari 40%–100% beban; batas minimum T_cw,in (biasanya 18–21 °C dengan katup bypass menara); risiko beban sangat rendah (&lt;20%).</p>
  <h4>Definisi &amp; notasi</h4><p>PLR = Part Load Ratio (Q_aktual / Q_nominal); COP_PL = COP pada beban parsial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ukur PLR aktual gedung. Langkah 2: Cek T_cw,in agar tidak jatuh di bawah batas minimum pabrikan. Langkah 3: Atur katup pencampur bypass air pendingin dan modulasi katup energi penggerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika T_cw,in turun dari 30 °C ke 24 °C pada beban 60%, kapasitas generator meningkat sehingga energi penggerak dapat dikurangi, namun tanpa bypass menara larutan pekat dapat mengkristal di SHX. Latihan: Rancang urutan kendali katup bypass saat suhu lingkungan malam hari turun.</p>
  <h4>Batas Cakupan</h4><p>Berdasarkan perilaku operasi umum; kurva eksak wajib merujuk data pabrikan teruji ARI/AHRI 560. Rujukan utama: ASHRAE (2021); McQuiston, Parker &amp; Spitler (2005).</p>
  <h4>Keterkaitan</h4><p>Diuraikan lebih mendalam sebagai strategi kendali operasional pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan suhu air pendingin serendah mungkin saat musim dingin tanpa mengontrol konsentrasi larutan pekat.</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan dan keterbatasan operasional chiller single-effect</h3></summary>
  <p><strong>Catatan:</strong> Merangkum posisi tekno-ekonomi single-effect untuk panduan seleksi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun argumen pro dan kontra berbasis metrik teknik sebelum mengusulkan chiller single-effect kepada pemilik fasilitas.</p>
  <h4>Poin bahasan</h4><p>Keunggulan: suhu sumber panas rendah (80–110 °C), kebisingan dan getaran minim, tanpa refrigeran HFC ber-GWP tinggi; Keterbatasan: COP_th ~0,72, kebutuhan menara pendingin ~2× kompresi uap, ukuran fisik besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Footprint = luas lantai instalasi (m²/MW dingin); GWP = potensi pemanasan global refrigeran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Inventarisasi ketersediaan panas buang gratis/murah. Langkah 2: Periksa ketersediaan ruang lantai, tinggi plafon, dan kapasitas air make-up menara pendingin. Langkah 3: Bandingkan biaya modal dan operasi terhadap kompresor sentrifugal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gedung dengan uap buang gratis 694,4 kW, penghematan listrik kompresor mencapai ~100 kW, tetapi menara pendingin harus menangani 1.196,4 kW dibanding 600,0 kW pada VC listrik. Latihan: Daftar tiga syarat wajib agar chiller single-effect lebih unggul daripada chiller listrik.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan selektif tingkat sistem; tidak menggantikan studi kelayakan finansial rinci di Bab 18. Rujukan utama: ASHRAE (2021); McQuiston, Parker &amp; Spitler (2005).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung bagi double-effect pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyebut chiller absorpsi 'nol biaya energi' tanpa memperhitungkan daya pompa air pendingin, kipas menara, dan biaya pengolahan air.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Risiko Kristalisasi, Pengendalian Vakum, Korosi, dan Aditif Surfaktan pada Air–LiBr</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas empat mekanisme kegagalan kritis yang menentukan keandalan dan umur pakai chiller air–LiBr dalam operasi jangka panjang.</p>
  <details>
  <summary><h3>A. Mekanisme kristalisasi garam LiBr dan zona bahaya operasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana larutan pekat melampaui batas kelarutan dan membentuk endapan padat di saluran sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kondisi operasi yang mendorong larutan melewati kurva kristalisasi sebelum penyumbatan terjadi.</p>
  <h4>Poin bahasan</h4><p>Penyebab utama: suhu air pendingin terlalu rendah, kegagalan pompa larutan, kebocoran udara vakum, dan pemadaman listrik mendadak tanpa siklus pengenceran (dilution cycle).</p>
  <h4>Definisi &amp; notasi</h4><p>Margin kristalisasi = jarak suhu atau konsentrasi dari titik jenuh garam LiBr padat (LiBr·H₂O / LiBr·2H₂O).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Baca T_s,out keluar SHX dan konsentrasi X_s. Langkah 2: Bandingkan dengan kurva batas kelarutan pada diagram Dühring. Langkah 3: Aktifkan alarm atau pengurangan kalor generator bila margin &lt;3–5 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Larutan LiBr 64% dapat mulai mengkristal pada suhu di bawah ~42–45 °C; bila SHX terlalu dingin atau T_cw turun mendadak tanpa bypass, endapan kristal menyumbat sisi pekat SHX dan menghentikan sirkulasi. Latihan: Sebutkan dua prosedur pemulihan aman (decrystallization) tanpa merusak pelat SHX.</p>
  <h4>Batas Cakupan</h4><p>Menguraikan mekanisme operasional makro; tidak membahas kinetika nukleasi kristal mikroskopis. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan efektivitas SHX di Bab 5 dan pengendalian shutdown di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan kembali beban panas penuh saat pipa larutan masih tersumbat kristal tanpa pemanasan bertahap.</p>
  </details>
  <details>
  <summary><h3>B. Pentingnya siklus pengenceran otomatis (dilution cycle) saat shutdown</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan proses menurunkan konsentrasi larutan secara terkendali sebelum chiller berhenti beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan durasi minimum siklus pengenceran agar larutan aman pada suhu ruang saat mesin mati.</p>
  <h4>Poin bahasan</h4><p>Penutupan katup panas/uap sementara pompa larutan dan pompa pendingin tetap berputar; pencampuran cairan refrigeran dari evaporator ke absorber; target konsentrasi aman &lt;52%–55%.</p>
  <h4>Definisi &amp; notasi</h4><p>t_dil = durasi siklus pengenceran (menit, lazim 10–20 menit); X_safe = konsentrasi aman pada suhu ruang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tutup sumber kalor generator sepenuhnya. Langkah 2: Biarkan pompa larutan dan resirkulasi evaporator berjalan selama t_dil agar refrigeran mengencerkan larutan pekat. Langkah 3: Hentikan pompa setelah suhu generator dan absorber merata.</p>
  <h4>Contoh &amp; latihan</h4><p>Memadamkan chiller ketika larutan masih di 63% dan suhu ruang 25 °C menyebabkan kristalisasi total dalam hitungan menit. Dengan pengenceran ke ~54%, larutan tetap cair hingga suhu ruang di bawah 10 °C. Latihan: Rancang skenario proteksi cadangan (UPS/auto-bypass) jika listrik fasilitas padam mendadak.</p>
  <h4>Batas Cakupan</h4><p>Prosedur konseptual; urutan relay kontrol spesifik mengikuti manual pabrikan. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan Bab 17 tentang SOP start-up dan shutdown.</p>
  <h4>Kesalahan umum</h4><p>Mematikan sakelar utama chiller langsung dari beban penuh untuk menghemat daya pompa beberapa menit.</p>
  </details>
  <details>
  <summary><h3>C. Integritas vakum dan dampak kebocoran gas tak terkondensasi (NCG)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa masuknya udara atmosfer sangat merusak perpindahan panas dan mempercepat korosi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis gejala kebocoran vakum berdasarkan kenaikan tekanan absorber dan penurunan kapasitas dingin.</p>
  <h4>Poin bahasan</h4><p>Batas tekanan evaporator ~0,8–1,0 kPa abs; efek isolasi lapisan udara pada tabung absorber; oksidasi dinding baja karbon; fungsi sistem purge otomatis dan uji peluruhan vakum (vacuum decay test).</p>
  <h4>Definisi &amp; notasi</h4><p>NCG = Non-Condensable Gas (udara, N₂, O₂, H₂); L_leak = laju kebocoran vakum (Pa/jam atau Torr/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pantau tekanan cangkang dan suhu air dingin keluar. Langkah 2: Bandingkan suhu jenuh terhitung dari tekanan terhadap suhu permukaan refrigeran. Langkah 3: Jalankan siklus purge dan uji kenaikan tekanan saat chiller terisolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kebocoran sekecil apa pun memungkinkan udara menyelubungi tabung absorber sehingga uap air sulit berdifusi ke larutan, menekan kapasitas chiller hingga 30–50% dan menaikkan kebutuhan suhu generator. Latihan: Bedakan gejala kebocoran udara dengan gejala kotoran (fouling) pada pipa air pendingin.</p>
  <h4>Batas Cakupan</h4><p>Membahas operasional vakum chiller; tidak merinci pengujian kebocoran spektrometer massa helium. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat untuk pemeliharaan sistem purge di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pompa purge bekerja terus-menerus untuk mengatasi kebocoran tanpa mencari dan memperbaiki titik bocornya.</p>
  </details>
  <details>
  <summary><h3>D. Korosi baja karbon–tembaga oleh LiBr dan peran inhibitor kimia</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme korosi elektrokimia larutan garam pekat panas serta fungsi zat penghambat korosi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa pemantauan alkalinitas dan konsentrasi inhibitor mutlak dilakukan tiap tahun.</p>
  <h4>Poin bahasan</h4><p>Korosi baja karbon oleh LiBr dan oksigen terlarut; pembentukan gas hidrogen (H₂) sebagai produk korosi; inhibitor standar (litium kromat atau litium molibdat); kompatibilitas material pipa Cu-Ni atau Ti.</p>
  <h4>Definisi &amp; notasi</h4><p>pH/alkalinitas larutan; inhibitor = senyawa kimia pembentuk lapisan pasivasi logam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ambil sampel larutan berkala dari keran sampling vakum. Langkah 2: Uji konsentrasi LiBr, alkalinitas, kadar inhibitor, dan kekeruhan/besi terlarut. Langkah 3: Lakukan pembersihan/purge H₂ jika tekanan absorber naik meski tanpa kebocoran udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Gas H₂ yang dihasilkan oleh korosi baja karbon bersifat tak terkondensasi dan bertindak sama buruknya seperti kebocoran udara dalam menurunkan kinerja absorber. Latihan: Jelaskan mengapa litium molibdat banyak menggantikan litium kromat pada chiller modern.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kompatibilitas material dan pemeliharaan rekayasa; tidak membahas sintesis kimia inhibitor. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab integritas vakum dan umur pakai chiller.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan air kran biasa atau bahan kimia pembersih pipa tanpa persetujuan pabrikan ke dalam loop larutan LiBr.</p>
  </details>
  <details>
  <summary><h3>E. Peran aditif surfaktan (oktil alkohol / 2-etil-heksanol) pada absorber</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana sejumlah kecil surfaktan memperbaiki perpindahan panas dan massa secara dramatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak berkurangnya kadar surfaktan terhadap kapasitas pendinginan dan tanda perlunya penambahan ulang.</p>
  <h4>Poin bahasan</h4><p>Penurunan tegangan permukaan larutan; efek Marangoni pada film jatuh di absorber; konsentrasi lazim ~100–300 ppm; penguapan bertahap dan penumpukan di evaporator.</p>
  <h4>Definisi &amp; notasi</h4><p>γ = tegangan permukaan (N/m); Efek Marangoni = aliran konveksi mikro akibat gradien tegangan permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Amati suhu pendekatan absorber terhadap air pendingin. Langkah 2: Verifikasi apakah tekanan dan kadar air pendingin normal (tidak ada kebocoran NCG). Langkah 3: Lakukan injeksi surfaktan terukur sesuai rekomendasi pabrikan bila efektivitas turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa surfaktan 2-etil-heksanol, film larutan LiBr jatuh dengan pola laminar tenang sehingga penyerapan uap terhambat dan kapasitas chiller dapat merosot 15–25% menurut literatur Herold, Radermacher &amp; Klein (2016). Latihan: Sebutkan bahaya jika menambahkan surfaktan secara berlebihan melebihi dosis desain.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan fungsi rekayasa aditif; tidak membahas teori kimia koloid mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian kendala operasional air–LiBr sebelum beralih ke siklus efek ganda di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menambah dosis alkohol tanpa memastikan terlebih dahulu bahwa penurunan kapasitas bukan akibat fouling atau NCG.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa diagnostik awal gangguan umum chiller air–LiBr</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan gejala suhu, tekanan, dan daya pompa menjadi matriks penelusuran akar masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur isolasi gangguan ketika chiller tidak mencapai kapasitas nominal 500 kW.</p>
  <h4>Poin bahasan</h4><p>Gejala suhu air dingin tinggi; perbandingan tekanan cangkang atas/bawah; beda suhu air pendingin dan air panas; verifikasi pompa resirkulasi dan aliran air dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Approach temperature = selisih suhu fluida proses terhadap suhu jenuh di dalam bejana (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Cek terlebih dahulu aliran dan suhu eksternal (air dingin, air panas, air pendingin). Langkah 2: Periksa indikasi tekanan vakum dan frekuensi siklus purge. Langkah 3: Periksa arus pompa larutan sebagai indikator dini kristalisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan arus pompa larutan disertai turunnya tekanan hisap menandakan penyumbatan kristal, sedangkan suhu pendekatan absorber tinggi dengan arus normal mengarah pada NCG atau fouling tabung. Latihan: Susun alur pengecekan 5 langkah saat T_chw,out naik dari 7 °C ke 10 °C.</p>
  <h4>Batas Cakupan</h4><p>Hanya panduan diagnostik tingkat sistem; perbaikan bejana tekan harus oleh teknisi tersertifikasi. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Diteruskan pada prosedur pemeliharaan terjadwal di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalahkan mesin utama sebelum memeriksa kebersihan strainer atau katup tiga arah air pendingin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Chiller Absorpsi Air–LiBr Efek Ganda (Double-Effect) dan Konfigurasi Aliran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana pemanfaatan ulang uap bertingkat menaikkan COP_th hingga 1,2–1,4 pada sumber panas bersuhu tinggi.</p>
  <details>
  <summary><h3>A. Prinsip dua tahap pembangkitan uap (high- dan low-temperature generator)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kalor kondensasi dari generator suhu tinggi menjadi penggerak generator suhu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peningkatan COP_th teoretis dari pemanfaatan ulang kalor kondensasi dua tingkat.</p>
  <h4>Poin bahasan</h4><p>High-Temperature Generator (HTG, ~140–180 °C, ~80–110 kPa abs); Low-Temperature Generator (LTG, ~80–95 °C, ~7–8 kPa abs); efek kaskade internal tanpa tambahan panas eksternal di LTG.</p>
  <h4>Definisi &amp; notasi</h4><p>HTG = generator suhu tinggi; LTG = generator suhu rendah; COP_th,DE ≈ 1,20–1,40.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Masukkan panas eksternal hanya ke HTG untuk membangkitkan uap primer. Langkah 2: Kondensasikan uap primer di koil dalam LTG untuk membangkitkan uap sekunder. Langkah 3: Jumlahkan kedua aliran uap menuju kondenser/evaporator untuk mengestimasi Q_e.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk beban dingin 500 kW, double-effect (COP_th = 1,25) hanya memerlukan Q_g = 400,0 kW dibandingkan 694,4 kW pada single-effect, menghemat 42,4% kebutuhan panas penggerak. Latihan: Hitung penghematan laju uap (dalam kg/jam) antara single-effect (0,308 kg/s) dan double-effect (0,192 kg/s).</p>
  <h4>Batas Cakupan</h4><p>Berdasarkan prinsip buku ajar Herold, Radermacher &amp; Klein (2016); tidak membahas efek tripel.</p>
  <h4>Keterkaitan</h4><p>Menjadi perbandingan langsung terhadap single-effect (Bab 6) dan beban menara (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan panas uap rendah 90 °C ke HTG double-effect dan mengharapkan efisiensi 1,25.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi aliran larutan seri, paralel, dan reverse-parallel</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga arsitektur sirkuit pemompaan larutan yang menentukan margin kristalisasi dan efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi aliran larutan yang paling sesuai berdasarkan target COP dan risiko korosi suhu tinggi.</p>
  <h4>Poin bahasan</h4><p>Aliran seri (seluruh larutan lewat HTG dulu lalu LTG); aliran paralel (larutan dibagi dua ke HTG dan LTG); reverse-parallel (lewat LTG dulu baru HTG); dua SHX (HT-SHX dan LT-SHX).</p>
  <h4>Definisi &amp; notasi</h4><p>r_split = fraksi pembagian aliran larutan ke HTG pada konfigurasi paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Petakan konsentrasi tertinggi pada masing-masing konfigurasi. Langkah 2: Bandingkan suhu dinding maksimum di HTG untuk menilai risiko korosi. Langkah 3: Pilih konfigurasi dengan kompromi COP dan keandalan terbaik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran seri, konsentrasi tertinggi terjadi saat larutan keluar HTG pada suhu paling tinggi sehingga lebih rawan korosi; konfigurasi paralel membagi beban sehingga konsentrasi di HTG lebih rendah dan COP umumnya sedikit lebih tinggi. Latihan: Mengapa reverse-parallel sering dipakai pada chiller berbahan bakar gas langsung (direct-fired)?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada topologi aliran sistem; tidak menghitung desain pelat penukar kalor HT-SHX. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Memperkaya pemahaman variasi komersial double-effect dari Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh chiller double-effect hanya memiliki satu penukar kalor larutan seperti single-effect.</p>
  </details>
  <details>
  <summary><h3>C. Chiller double-effect berpenggerak uap tekanan menengah vs pembakaran langsung</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sumber panas penggerak uap ~0,4–0,8 MPa(g) dan pembakar gas/minyak langsung (direct-fired).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan faktor efisiensi bahan bakar dan aspek keselamatan ruang mesin untuk kedua jenis penggerak.</p>
  <h4>Poin bahasan</h4><p>Steam-driven DE (uap 150–180 °C dari boiler/HRSG); direct-fired DE (gas alam atau biogas, dapat sekaligus menghasilkan air panas/pemanas); pemisahan kerugian cerobong asap (flue gas).</p>
  <h4>Definisi &amp; notasi</h4><p>η_b = efisiensi termal boiler/pembakar; COP_fuel = COP_th × η_b (basis nilai kalor bawah/atas bahan bakar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Konversi masukan kalor bahan bakar ke kalor efektif generator Q_g = Q_fuel · η_b. Langkah 2: Hitung pendinginan Q_e = Q_g · COP_th. Langkah 3: Evaluasi total pemanfaatan energi bila disertai mode pemanas ruangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan COP_th internal = 1,35 dan efisiensi pembakar gas η_b = 0,85, COP berbasis energi bahan bakar langsung adalah 1,35 × 0,85 = 1,15. Latihan: Bandingkan kebutuhan bahan bakar per kWh dingin dengan listrik PLN dari pembangkit berefisiensi 38% (COP_el = 5,0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain pembakar low-NOx atau kode cerobong asap secara rinci. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8 dengan evaluasi energi primer pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyebut COP_th = 1,35 tanpa membedakan apakah angka tersebut berbasis uap masuk atau nilai kalor bahan bakar mentah.</p>
  </details>
  <details>
  <summary><h3>D. Reduksi beban menara pendingin pada double-effect dibanding single-effect</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengurangan besarnya panas buang lingkungan berkat turunnya Q_g pada efek ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan penghematan kapasitas menara pendingin, pompa air pendingin, dan air make-up evaporasi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan Q_rej: 902,5 kW (DE) vs 1.196,4 kW (SE) untuk 500 kW dingin; rasio terhadap VC listrik (600,0 kW); penurunan luas tapak menara di atap gedung.</p>
  <h4>Definisi &amp; notasi</h4><p>m_cw = laju alir air pendingin (kg/s); Q_rej/Q_e = rasio penolakan kalor terhadap kapasitas dingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung Q_rej,DE = Q_e + Q_g,DE + W_p,DE. Langkah 2: Hitung laju alir air pendingin untuk ΔT = 5,5 °C. Langkah 3: Bandingkan selisih kapasitas dan debit terhadap single-effect dan VC listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 500 kW dingin, double-effect menolak 902,5 kW (1,80× Q_e, m_cw = 39,2 kg/s), memangkas beban menara sebesar 24,6% dibanding single-effect (1.196,4 kW, 52,0 kg/s) namun tetap 1,50× lebih besar dari VC listrik (600,0 kW). Latihan: Hitung penghematan daya pompa air pendingin bila head sistem 25 m dan η_p = 0,75.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan mengasumsikan ΔT air pendingin sama (5,5 °C) untuk perbandingan adil. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data lengkap untuk analisis menara pendingin Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Merancang menara pendingin chiller double-effect dengan ukuran chiller listrik 500 kW sehingga suhu air pendingin melonjak dan mesin trip.</p>
  </details>
  <details>
  <summary><h3>E. Tantangan material, korosi suhu tinggi, dan pengendalian HTG</h3></summary>
  <p><strong>Catatan:</strong> Mengulas risiko keausan dan proteksi keselamatan tambahan akibat tekanan positif dan suhu hingga 180 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan perbedaan kebutuhan pemeliharaan dan inspeksi keselamatan antara DE dan SE.</p>
  <h4>Poin bahasan</h4><p>Kenaikan laju korosi baja karbon pada T_g &gt; 150 °C; kebutuhan inhibitor lebih ketat; pengaman tekanan lebih (safety relief valve) di HTG; suhu air pendingin dan alarm pembatasan HTG.</p>
  <h4>Definisi &amp; notasi</h4><p>MAWP = Maximum Allowable Working Pressure; PRV = katup pelepas tekanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Periksa suhu logam tabung HTG terhadap batas rekomendasi inhibitor. Langkah 2: Verifikasi fungsi katup pelepas tekanan dan sensor suhu tinggi HTG. Langkah 3: Jadwalkan analisis kimia larutan lebih sering dibanding single-effect.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun sebagian besar chiller DE tetap beroperasi di bawah tekanan atmosfer di LTG/absorber, HTG dapat mendekati atau sedikit melampaui tekanan atmosfer saat beban penuh sehingga memerlukan perhatian keselamatan ekstra. Latihan: Mengapa kebocoran uap kecil di HTG lebih mudah dideteksi daripada kebocoran udara di absorber?</p>
  <h4>Batas Cakupan</h4><p>Menjaga fokus pada aspek sistem dan keandalan; tidak menggantikan standar inspeksi bejana tekan resmi. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menutup kajian air–LiBr sebelum masuk ke sistem amonia–air suhu rendah pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jadwal uji kimia dan prosedur pengamanan HTG dengan chiller air panas 90 °C.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sistem Absorpsi Amonia–Air (NH₃–H₂O) untuk Pendinginan Suhu Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan operasi siklus absorpsi amonia–air yang mampu mencapai suhu evaporator jauh di bawah titik beku air untuk aplikasi industri.</p>
  <details>
  <summary><h3>A. Kemampuan suhu rendah di bawah 0 °C dan tekanan operasi positif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan termodinamika amonia sebagai refrigeran industri untuk ruang beku dan proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tekanan kerja evaporator dan kondenser NH₃–H₂O dari suhu target proses industri.</p>
  <h4>Poin bahasan</h4><p>Titik beku NH₃ −77,7 °C; suhu evaporator lazim −5 °C hingga −30 °C; tekanan sistem seluruhnya di atas atmosfer (tidak perlu pompa purge vakum); kebutuhan daya pompa larutan lebih besar.</p>
  <h4>Definisi &amp; notasi</h4><p>p_evap = tekanan evaporator (~236 kPa abs pada −15 °C); p_cond = tekanan kondenser (~1.350 kPa abs pada 35 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tetapkan suhu evaporator target (mis. −15 °C) dan suhu kondensasi (mis. 35 °C). Langkah 2: Baca tekanan jenuh NH₃ murni di tabel ASHRAE/Stoecker. Langkah 3: Tentukan selisih tekanan pemompaan Δp = p_cond − p_evap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T_g = 120 °C, T_0 = 35 °C, dan T_e = −15 °C, batas Carnot NH₃–H₂O adalah COP_max = 1,12 (jauh lebih kecil dari air–LiBr AC karena rentang angkat suhu 50 K). Latihan: Hitung COP_max bila suhu evaporator diperdalam ke −25 °C dengan T_g dan T_0 tetap.</p>
  <h4>Batas Cakupan</h4><p>Berdasarkan data properti Stoecker (1998) dan ASHRAE (2021); tidak merinci pendinginan kaskade.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi perangkat rektifikasi pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap daya pompa larutan NH₃–H₂O sekecil pompa LiBr padahal beda tekanannya lebih dari 150 kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Sirkuit dasar single-stage NH₃–H₂O dan peran precooler refrigeran</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan aliran fluida dari generator hingga absorber serta fungsi penukar kalor refrigeran (precooler/subcooler).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana precooler refrigeran memperbaiki kinerja evaporator pada suhu di bawah 0 °C.</p>
  <h4>Poin bahasan</h4><p>Penguapan parsial saat ekspansi; pendinginan cairan NH₃ hangat dari kondenser oleh uap dingin dari evaporator; kenaikan efek refrigerasi per kg massa; komposisi larutan pekat/lemah NH₃.</p>
  <h4>Definisi &amp; notasi</h4><p>h_ref = efek refrigerasi netto (kJ/kg); x_strong = fraksi massa NH₃ tinggi (dari absorber); x_weak = fraksi massa NH₃ rendah (dari generator).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Perhatikan terminologi terbalik dari LiBr (di NH₃, larutan kaya = kaya refrigeran NH₃ dari absorber). Langkah 2: Terapkan neraca energi pada precooler antara cairan kondenser dan uap keluar evaporator. Langkah 3: Hitung pengurangan fraksi uap kilat (flash gas).</p>
  <h4>Contoh &amp; latihan</h4><p>Istilah larutan kaya pada NH₃–H₂O mengacu pada kandungan refrigeran NH₃ tinggi (~40–50%), berbeda dengan LiBr di mana larutan pekat mengacu pada kandungan absorben garam tinggi (~62%). Latihan: Telusuri aliran larutan kaya dan miskin pada skema NH₃–H₂O untuk menghindari kekeliruan notasi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsi siklus single-stage; tidak merinci pemodelan persamaan EES. Rujukan utama: Stoecker (1998); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 (VLE amonia–air) dengan detail rektifikasi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Tertukar memaknai istilah strong solution antara sistem air–LiBr dan sistem amonia–air saat membaca manual lintas merek.</p>
  </details>
  <details>
  <summary><h3>C. Kebutuhan suhu generator dan pemanfaatan panas buang suhu menengah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan rentang suhu penggerak 110–160 °C yang diperlukan untuk memisahkan NH₃ pada tekanan kondenser tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kelayakan sumber panas buang pabrik untuk menggerakkan unit pendingin beku NH₃–H₂O.</p>
  <h4>Poin bahasan</h4><p>Hubungan tekanan kondenser dengan suhu didih minimum di generator; kenaikan suhu generator saat suhu evaporator diturunkan; aplikasi pada gas buang turbin atau uap proses 3–6 bar.</p>
  <h4>Definisi &amp; notasi</h4><p>T_g,min = suhu minimum generator agar pemisahan NH₃ mulai berlangsung (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tetapkan p_cond berdasarkan suhu kondensasi lokal. Langkah 2: Tetapkan x_weak target agar rasio sirkulasi tidak melonjak. Langkah 3: Baca suhu kesetimbangan (p_cond, x_weak) sebagai batas bawah T_g.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suhu air pendingin tropis memaksa kondensasi di 40 °C (tekanan lebih tinggi), suhu generator harus ikut naik agar laju pemisahan uap NH₃ tidak anjlok dan COP_th terjaga di kisaran 0,45–0,58. Latihan: Mengapa unit NH₃–H₂O berpendingin udara (air-cooled) menuntut suhu generator lebih tinggi dibanding berpendingin air?</p>
  <h4>Batas Cakupan</h4><p>Rentang suhu mengacu pada praktik industri Stoecker (1998) dan Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke integrasi panas buang industri di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menggerakkan freezer absorpsi NH₃–H₂O bersuhu −20 °C memakai air panas surya pelat datar 75 °C.</p>
  </details>
  <details>
  <summary><h3>D. Pompa larutan bertekanan tinggi dan pengendalian kavitasi NH₃</h3></summary>
  <p><strong>Catatan:</strong> Menilai desain pemompaan fluida mudah menguap pada beda tekanan 10–14 bar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya listrik pompa NH₃–H₂O dan mengidentifikasi langkah pencegahan kavitasi.</p>
  <h4>Poin bahasan</h4><p>Head pemompaan jauh lebih tinggi dibanding LiBr; pemilihan pompa diafragma, piston, atau sentrifugal multistage; subcooling ringan larutan kaya di dasar absorber untuk menjaga NPSH.</p>
  <h4>Definisi &amp; notasi</h4><p>W_p = (m_rich / ρ_rich) · Δp / η_p; NPSH_r = Net Positive Suction Head required (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tentukan laju alir larutan kaya dari rasio sirkulasi NH₃. Langkah 2: Hitung daya poros dengan Δp ≈ 1,1–1,4 MPa. Langkah 3: Verifikasi bahwa pompa memiliki isolasi kedap (hermetic/sealless) guna mencegah kebocoran gas NH₃.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m_rich = 0,50 kg/s, ρ = 880 kg/m³, Δp = 1.200 kPa, dan η_p = 0,65, daya pompa teoretis mencapai 1.049 W (≈1,05 kW) — jauh lebih besar dibanding 20,7 W pada pompa vakum LiBr. Latihan: Hitung konsumsi listrik harian jika pompa tersebut bekerja 20 jam/hari.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada parameter hidrolik dasar; tidak membahas mekanika seal pompa bertekanan tinggi. Rujukan utama: Stoecker (1998); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menjadi input daya parasitik pada perbandingan Bab 14 dan 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan daya pompa larutan saat membandingkan sistem NH₃–H₂O berkapasitas besar terhadap kompresor listrik.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi industri tipikal: cold storage, petrokimia, dan gas alam</h3></summary>
  <p><strong>Catatan:</strong> Memetakan sektor industri yang paling memanfaatkan ketangguhan pendinginan amonia berpenggerak panas buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai alasan teknis pemilihan NH₃–H₂O pada lingkungan berisiko ledakan atau lokasi terpencil.</p>
  <h4>Poin bahasan</h4><p>Gudang pendingin ikan dan produk beku; pendinginan udara masuk turbin gas (GTIAC); kondensasi uap hidrokarbon di kilang; unit pendingin berpendingin udara untuk bangunan komersial kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>GTIAC = Gas Turbine Inlet Air Cooling; Zone/Class = klasifikasi area berbahaya (hazardous area).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Identifikasi kebutuhan suhu proses (&lt;0 °C atau 5 °C). Langkah 2: Pastikan keberadaan sumber panas buang kontinu dan infrastruktur keselamatan amonia. Langkah 3: Bandingkan keandalan komponen bergerak minimal terhadap kompresor sekrup.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fasilitas pengolahan gas jarak jauh yang memiliki pembakaran gas suar (flare) atau gas buang kompresor, chiller NH₃–H₂O memanfaatkan panas tersebut untuk mengkondensasikan fraksi berat tanpa menambah beban generator listrik. Latihan: Evaluasi apakah gudang dingin di tengah pemukiman padat cocok memakai sistem NH₃–H₂O berkapasitas besar.</p>
  <h4>Batas Cakupan</h4><p>Studi aplikasi sistem; tidak merinci regulasi zonasi lokal per kota. Rujukan utama: Stoecker (1998); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan Bab 10 (keselamatan NH₃) dan Bab 12 (panas buang).</p>
  <h4>Kesalahan umum</h4><p>Memasang sistem amonia tanpa prosedur tanggap darurat dan deteksi kebocoran di ruang tertutup berventilasi buruk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Rektifikasi Uap Amonia, Keselamatan Bahan, dan Perbandingan NH₃–H₂O vs Air–LiBr</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemurnian uap amonia, aspek toksisitas dan material, serta matriks keputusan tegas antara kedua pasangan fluida utama.</p>
  <details>
  <summary><h3>A. Kolom analyzer dan rectifier: pemurnian uap amonia dari air terbawa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip perpindahan massa berlawanan arah untuk menaikkan kemurnian uap NH₃ hingga &gt;99,5%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak beban kalor rektifikasi (Q_rect) terhadap penurunan efisiensi siklus NH₃–H₂O.</p>
  <h4>Poin bahasan</h4><p>Analyzer (pertukaran panas/massa antara larutan kaya turun dan uap naik); rectifier/dephlegmator (kondensasi parsial uap air); pengembalian refluks cair ke generator; batas kemurnian 99,5%–99,8%.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_rect = kalor yang dibuang di rectifier (kW); x_v,out = kemurnian uap NH₃ keluar rectifier.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pantau suhu uap keluar rectifier untuk mengestimasi kemurnian NH₃ pada tekanan kondenser. Langkah 2: Kembalikan cairan refluks kaya air menuju puncak analyzer. Langkah 3: Perhitungkan Q_rect sebagai tambahan rugi energi yang menekan COP_th.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suhu kondenser 35 °C dan uap keluar rectifier masih mengandung 2% air, akumulasi air di evaporator menaikkan titik didih dan menurunkan daya dingin. Pendinginan di rectifier memulihkan kemurnian tetapi membuang sebagian panas ke larutan/lingkungan. Latihan: Mengapa panas yang dilepas rectifier sering diserap kembali oleh larutan kaya dingin dari pompa?</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan konsep rekayasa pemurnian; tidak merancang tinggi tray atau packing kolom distilasi. Rujukan utama: Stoecker (1998); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menutup mekanisme unik NH₃–H₂O dari Bab 2 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mematikan atau mengecilkan aliran pendingin rectifier demi menaikkan laju uap tanpa menyadari kontaminasi air di evaporator.</p>
  </details>
  <details>
  <summary><h3>B. Sifat toksisitas, flamabilitas rendah, dan klasifikasi keselamatan NH₃ (B2L)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan risiko paparan amonia serta protokol keselamatan ruang mesin standar ASHRAE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan persyaratan ventilasi, deteksi gas, dan APD dasar untuk pengoperasian unit absorpsi amonia.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi ASHRAE B2L (toksisitas lebih tinggi, mudah terbakar rendah); bau tajam sebagai peringatan dini (&lt;5 ppm); batas paparan kerja (OSHA/NIOSH); sistem scrubber/water spray dan pemisahan ruang mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>B2L = kelas keselamatan refrigeran ASHRAE Standard 34; ASHRAE (2021); ppm = bagian per juta volume udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pasang sensor deteksi NH₃ di titik tinggi ruang mesin (uap NH₃ lebih ringan dari udara). Langkah 2: Siapkan sistem ventilasi darurat otomatis dan pencuci mata/shower darurat. Langkah 3: Tetapkan SOP isolasi katup dan evakuasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Amonia memiliki aroma menyengat jauh di bawah konsentrasi berbahaya sehingga kebocoran kecil cepat terdeteksi manusia; namun ruang mesin tanpa ventilasi mekanik tetap berbahaya saat pecah pipa. Latihan: Mengapa sensor amonia dipasang dekat langit-langit, berlawanan dengan refrigeran sintetis berat?</p>
  <h4>Batas Cakupan</h4><p>Ringkasan keselamatan dasar berbasis standar industri; bukan dokumen prosedur tanggap darurat legal fasilitas.</p>
  <h4>Keterkaitan</h4><p>Membedakan profil risiko NH₃ dari air–LiBr yang non-toksik dan non-flammable.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pipa tembaga atau kuningan untuk amonia lembap sehingga terjadi korosi tegangan dan kebocoran mendadak.</p>
  </details>
  <details>
  <summary><h3>C. Kompatibilitas material: baja karbon wajib dan larangan tembaga pada NH₃</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan reaksi kimia amonia–air terhadap logam berbasis tembaga serta pemilihan material yang aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi daftar material komponen (pipa, katup, gasket, sensor) sebelum pemasangan unit NH₃–H₂O.</p>
  <h4>Poin bahasan</h4><p>Baja karbon dan baja tahan karat sebagai standar; larangan keras tembaga, kuningan, dan perunggu (kecuali bebas air dan spesifik); pemilihan gasket tahan amonia dan las penuh (all-welded).</p>
  <h4>Definisi &amp; notasi</h4><p>Stress corrosion cracking = retak korosi tegangan pada logam akibat serangan amonia lembap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Audit seluruh spesifikasi katup, manometer, dan sambungan instrumen dari pabrik. Langkah 2: Ganti seluruh komponen kuningan/tembaga dengan baja karbon atau SS 304/316. Langkah 3: Hindari sambungan ulir bila pengelasan atau flensa bertongkat memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu buah termometer berbatang kuningan atau katup jarum tembaga yang dipasang keliru pada jalur NH₃–H₂O dapat bocor dalam hitungan bulan. Latihan: Bandingkan material pipa penukar kalor antara chiller air–LiBr (tembaga/Cu-Ni) dan unit NH₃–H₂O (baja karbon/SS).</p>
  <h4>Batas Cakupan</h4><p>Panduan pemilihan material umum; tidak menggantikan kode perpipaan IIAR/ASME B31.5. Rujukan utama: Stoecker (1998); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat teknis untuk pemeliharaan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menukar suku cadang sensor tekanan atau katup dari chiller air/freon biasa ke sistem amonia.</p>
  </details>
  <details>
  <summary><h3>D. Matriks perbandingan kuantitatif dan fungsional: Air–LiBr vs Amonia–Air</h3></summary>
  <p><strong>Catatan:</strong> Menyusun evaluasi berdampingan kedua teknologi absorpsi utama agar tidak salah pilih di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara H₂O–LiBr dan NH₃–H₂O berdasarkan tujuh kriteria rekayasa yang terukur.</p>
  <h4>Poin bahasan</h4><p>Suhu evaporator minimum; tekanan operasi; kebutuhan rektifikasi; risiko kristalisasi; toksisitas/material; daya pompa larutan; COP_th tipikal (SE 0,72, DE 1,25 vs NH₃ 0,50–0,65).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks keputusan multi-kriteria (suhu, tekanan, COP, keselamatan, perawatan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Periksa suhu evaporator target — bila &lt;4 °C langsung eliminasi H₂O–LiBr. Langkah 2: Bila &gt;4 °C periksa ketersediaan ruang, keselamatan toksisitas, dan ketersediaan air pendingin. Langkah 3: Evaluasi jenis sumber panas dan target efisiensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada AC gedung 500 kW (T_e = 5 °C), H₂O–LiBr unggul telak karena COP lebih tinggi (0,72–1,25), bebas toksisitas, dan daya pompa sangat kecil (20,7 W vs &gt;1 kW). Sebaliknya untuk ruang beku ikan −15 °C, hanya NH₃–H₂O yang layak beroperasi. Latihan: Tentukan pasangan yang tepat untuk mendinginkan proses kimia ke suhu 0 °C.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada perbandingan sistem komersial standar. Rujukan utama: Stoecker (1998); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung Bab 18 tentang seleksi teknologi.</p>
  <h4>Kesalahan umum</h4><p>Memilih H₂O–LiBr untuk proses pendinginan −2 °C dengan alasan hanya sedikit di bawah air dingin AC sehingga evaporator membeku.</p>
  </details>
  <details>
  <summary><h3>E. Efek kebocoran air pendingin dan manajemen pengurasan pada NH₃–H₂O</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak tercemarnya larutan NH₃–H₂O oleh kerak atau air tambahan dari luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas kendali konsentrasi dan kualitas air suling saat pengisian ulang (charging).</p>
  <h4>Poin bahasan</h4><p>Kualitas air demineralisasi/suling; prosedur pengisian aman larutan NH₃–H₂O; pengujian kebocoran internal tabung kondenser/absorber menuju loop air pendingin (uji pH air pendingin).</p>
  <h4>Definisi &amp; notasi</h4><p>DI water = deionized water; pH normal air pendingin netral (~7–8) yang melonjak bila terjadi kebocoran NH₃.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pantau kenaikan pH air menara pendingin secara berkala. Langkah 2: Jika pH melonjak tajam, segera isolasi sistem dan periksa kebocoran tabung absorber/kondenser. Langkah 3: Gunakan air murni tanpa mineral saat mengompensasi campuran NH₃–H₂O.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena tekanan sisi NH₃ selalu lebih tinggi daripada loop air pendingin terbuka, kebocoran tabung mendorong amonia masuk ke air pendingin dan dapat terdeteksi cepat lewat bau serta lonjakan pH. Latihan: Bandingkan arah aliran kebocoran tersebut dengan kebocoran tabung pada chiller air–LiBr yang bervakum.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan pencemaran sistem; tidak merinci prosedur pengolahan limbah kimia amonia. Rujukan utama: Stoecker (1998); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas operasi dengan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengisi ulang larutan amonia memakai air keran keras yang meninggalkan kerak kalsium di dinding generator bersuhu tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Siklus Difusi–Absorpsi Tiga Fluida (Gas Refrigerator dan Unit Tanpa Pompa)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara kerja lemari es absorpsi senyap tanpa satu pun bagian bergerak melalui penambahan gas pembantu inert.</p>
  <details>
  <summary><h3>A. Fisika hukum Dalton dan peran gas pembantu inert (hidrogen/helium)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana tekanan total sistem tetap seragam sementara tekanan parsial amonia bervariasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tekanan parsial refrigeran di evaporator berdasarkan komposisi campuran gas inert.</p>
  <h4>Poin bahasan</h4><p>Tiga fluida: amonia (refrigeran), air (absorben), dan hidrogen atau helium (gas inert); tekanan total ~1,8–2,5 MPa seragam; eliminasi pompa mekanik dan katup ekspansi.</p>
  <h4>Definisi &amp; notasi</h4><p>p_tot = p_NH3 + p_H2 (hukum Dalton); x_vap = fraksi mol uap NH₃ di evaporator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tetapkan tekanan total sistem yang sama dengan tekanan jenuh NH₃ di kondenser. Langkah 2: Tambahkan H₂ di sisi evaporator sehingga p_NH3 turun ke tekanan rendah yang sesuai suhu −5 °C s.d. +4 °C. Langkah 3: Periksa difusi uap NH₃ menuju absorber.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan total seragam adalah 15 bar (suhu kondensasi ~39 °C) dan fraksi mol NH₃ di evaporator turun menjadi 20% akibat gas H₂, tekanan parsial NH₃ menjadi 3,0 bar sehingga NH₃ menguap pada sekitar −9 °C. Latihan: Hitung tekanan parsial NH₃ bila fraksi molnya 0,25 pada tekanan total 16 bar.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan gas ideal untuk analisis konsep Dalton; tidak menurunkan persamaan difusi Maxwell-Stefan. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Melengkapi cakupan sistem amonia absorpsi tanpa pompa (gas refrigerator).</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh bejana kulkas absorpsi mini memiliki perbedaan tekanan fisik seperti chiller industri.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip pompa gelembung termal (bubble pump) sebagai pengganti pompa listrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sirkulasi alami larutan melalui efek termosifon uap–cair di pipa pemanas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi pemanasan dan kemiringan instalasi agar bubble pump berfungsi stabil.</p>
  <h4>Poin bahasan</h4><p>Pemanasan gas/listrik di kaki generator; pembentukan gelembung uap NH₃ yang mengangkat slug cairan ke reservoir atas; ketergantungan mutlak pada posisi datar (leveling) kulkas.</p>
  <h4>Definisi &amp; notasi</h4><p>Bubble pump = pompa termosifon dua fase tanpa impeler atau listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Panaskan bagian bawah tabung generator secara terkonsentrasi. Langkah 2: Amati gaya apung gelembung yang mendorong larutan naik melampaui tinggi kepala absorber. Langkah 3: Kembalikan cairan miskin secara gravitasi melalui SHX menuju absorber.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena sirkulasi mengandalkan gravitasi murni dan tinggi kolom beberapa sentimeter saja, kemiringan lemari es lebih dari 2°–3° dapat menghentikan aliran larutan dan merusak perpindahan panas di absorber. Latihan: Mengapa kulkas absorpsi pada kendaraan RV harus diratakan terlebih dahulu sebelum dinyalakan?</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan fenomena dua fase kualitatif; tidak membahas korelasi laju slip drift-flux. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan ketiadaan konsumsi listrik mekanik pada unit tanpa pompa.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan suara gemericik atau hentian pendinginan kulkas RV langsung ke kerusakan kompresor padahal unit tidak punya kompresor.</p>
  </details>
  <details>
  <summary><h3>C. Kinerja termal (COP rendah) dan kelebihan kebisingan nol</h3></summary>
  <p><strong>Catatan:</strong> Menilai kompromi antara efisiensi energi kecil dan keunggulan keandalan senyap tanpa bagian bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan kapan unit difusi–absorpsi lebih rasional dibanding kulkas kompresi kecil.</p>
  <h4>Poin bahasan</h4><p>COP_th lazim 0,15–0,25 (jauh di bawah chiller industri); tidak ada getaran maupun keausan mekanik; fleksibilitas bahan bakar ganda (gas LPG, listrik 12V/230V); aplikasi minibar hotel dan RV.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_DA = Q_e / Q_heater (difusi–absorpsi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Bandingkan konsumsi daya listrik pemanas kontinyu unit DA dengan kompresor DC modern. Langkah 2: Nilai nilai tambah operasi senyap (0 dB mekanik) atau ketiadaan suplai listrik di lokasi terpencil. Langkah 3: Perhitungkan kebutuhan ventilasi belakang kabinet.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah minibar absorpsi berdaya pendingin 20 W dengan COP = 0,20 membutuhkan pemanas 100 W terus-menerus, sedangkan kulkas kompresor sebanding membutuhkan rata-rata ~30–40 W. Latihan: Bandingkan skenario pemakaian kulkas vaksin tenaga gas di pedalaman versus kulkas hotel mewah.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada unit skala kecil (puluhan watt); tidak cocok diperluas ke skala gedung. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Memberikan kontras aplikasi amonia terhadap skala industri Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memilih kulkas difusi–absorpsi bertenaga elemen listrik PLN demi menghemat tagihan listrik rumah tangga.</p>
  </details>
  <details>
  <summary><h3>D. Masalah kristalisasi garam inhibitor (natrium kromat) dan pemulihan terbalik</h3></summary>
  <p><strong>Catatan:</strong> Mengulas kegagalan khas unit difusi–absorpsi tua akibat pengendapan dan penyumbatan saluran gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan risiko keamanan dan batas teknis perawatan unit gas refrigerator yang tersegel permanen.</p>
  <h4>Poin bahasan</h4><p>Penggunaan inhibitor korosi natrium kromat (Na₂CrO₄) dalam sistem baja karbon; risiko endapan jika unit sering tidak rata atau terlalu panas; konsekuensi kebocoran gas H₂/NH₃ pada sistem tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Sealed unit = unit las permanen tanpa port pengisian servis lapangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan suhu belakang dan ventilasi tidak memicu overheating boiler. Langkah 2: Deteksi penyumbatan dari boiler panas tetapi evaporator hangat dan bau amonia tajam (tanda kebocoran). Langkah 3: Hentikan pemakaian segera bila tercium bau amonia atau terlihat bercak kuning kromat.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena tidak adanya katup servis pada sistem bertekanan tinggi berisi hidrogen dan kromat beracun, unit difusi–absorpsi yang bocor tidak ekonomis dan tidak aman untuk dilas ulang di bengkel biasa. Latihan: Sebutkan dua indikasi pasti bahwa unit gas refrigerator sudah tidak layak pakai.</p>
  <h4>Batas Cakupan</h4><p>Mengacu pada prinsip pemeliharaan aman Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan unit difusi–absorpsi.</p>
  <h4>Kesalahan umum</h4><p>Memotong pipa unit difusi–absorpsi berisi gas hidrogen bertekanan tinggi di dekat api las terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan gas refrigerator LPG dan surya mini untuk rantai dingin vaksin</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi penggunaan unit difusi–absorpsi pada wilayah terpencil tanpa jaringan listrik andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kebutuhan pasokan gas harian atau panas surya untuk menjaga suhu vaksin 2–8 °C.</p>
  <h4>Poin bahasan</h4><p>Stabilitas suhu penyimpanan vaksin; konsumsi LPG harian (g/hari); pembakaran bersih dan ventilasi ruangan; perbandingan dengan kulkas surya PV+baterai modern.</p>
  <h4>Definisi &amp; notasi</h4><p>Holdover time = lama suhu kabin tetap aman saat sumber panas terhenti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung beban panas rata-rata kabin terisolasi (mis. 15 W). Langkah 2: Bagi dengan COP = 0,20 → butuh 75 W termal. Langkah 3: Konversi ke massa LPG menggunakan LHV ≈ 46 MJ/kg.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kebutuhan kalor kontinu 75 W selama 24 jam (6,48 MJ/hari) pada efisiensi burner 75%, konsumsi LPG sekitar 0,188 kg/hari (~5,6 kg/bulan). Latihan: Bandingkan kepraktisan pasokan 5,6 kg LPG/bulan dengan perawatan baterai surya PV di daerah terpencil.</p>
  <h4>Batas Cakupan</h4><p>Contoh estimasi energi; sertifikasi WHO PQS tetap wajib untuk penyimpanan vaksin resmi. Rujukan utama: Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi pemanfaatan energi penggerak panas eksternal di Bab 12 dan 13.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kulkas berbahan bakar LPG di dalam ruang klinik tertutup tanpa ventilasi pembuangan gas hasil pembakaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Energi Penggerak Panas Buang Industri dan Uap Tekanan Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menyadap, mengondisikan, dan menyalurkan sumber panas buang pabrik atau uap berlebih sebagai penggerak chiller absorpsi.</p>
  <details>
  <summary><h3>A. Audit kualitas panas buang: suhu, debit, dan kontinuitas pasokan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria teknis untuk membedakan panas buang bernilai tinggi dari panas buang bermutu terlalu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung potensi daya pendinginan maksimum dari sebuah aliran gas buang atau air panas proses.</p>
  <h4>Poin bahasan</h4><p>Suhu minimum sumber (&gt;85 °C untuk SE, &gt;150 °C untuk DE, &gt;120 °C untuk NH₃); variasi beban waktu; risiko korosi titik embun asam pada gas buang boiler/genset.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_wh = m·c_p·(T_in − T_out) (kW); T_acid = suhu titik embun asam gas buang (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ukur laju alir massa, suhu, dan fluktuasi harian sumber panas buang. Langkah 2: Tetapkan suhu keluar aman di atas titik embun asam (~120–150 °C untuk gas buang berbahan bakar sulfur). Langkah 3: Kalikan Q_wh dengan COP_th untuk mendapat potensi dingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika aliran air panas proses 15 kg/s tersedia pada 95 °C dan dapat didinginkan ke 85 °C, Q_wh = 15 × 4,186 × 10 = 627,9 kW; dengan COP_th = 0,72 potensi pendinginan mencapai 452,1 kW. Latihan: Hitung potensi pendinginan bila air proses hanya tersedia 82 °C→77 °C.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada sisi antarmuka energi chiller; tidak merancang jaringan pipa kilang atau boiler HRSG penuh (lihat Buku 60). Rujukan utama: Stoecker (1998); McQuiston, Parker &amp; Spitler (2005).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan Bab 6 (SE), Bab 8 (DE), dan Bab 16 (tri-generation).</p>
  <h4>Kesalahan umum</h4><p>Menghitung potensi pendinginan memakai suhu akhir gas buang 40 °C tanpa menyadari kondensasi asam menghancurkan penukar kalor.</p>
  </details>
  <details>
  <summary><h3>B. Skema pemanfaatan uap buang tekanan rendah dan kondensat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemasangan chiller absorpsi sebagai penerima uap back-pressure atau uap flash.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jalur suplai uap dan pengembalian kondensat bebas water hammer ke boiler.</p>
  <h4>Poin bahasan</h4><p>Uap jenuh 0,05–0,15 MPa(g) untuk SE atau 0,4–0,8 MPa(g) untuk DE; katup reduksi tekanan (PRV) dan desuperheater; steam trap dan tangki kondensat.</p>
  <h4>Definisi &amp; notasi</h4><p>h_fg = entalpi penguapan uap (kJ/kg); PRV = pressure reducing valve.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan kondisi uap masuk generator tidak superheat ekstrem. Langkah 2: Hitung laju uap m_s = Q_g / h_fg. Langkah 3: Pasang separator kelembapan dan steam trap berkapasitas cukup untuk mencegah genangan kondensat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk chiller 500 kW single-effect (Q_g = 694,4 kW), konsumsi uap jenuh 100 kPa (h_fg = 2.257 kJ/kg) adalah 0,308 kg/s (1.109 kg/jam). Pada double-effect (Q_g = 400,0 kW, h_fg = 2.080 kJ/kg) turun menjadi 0,192 kg/s (691 kg/jam). Latihan: Mengapa pengembalian kondensat panas ke boiler meningkatkan efisiensi pabrik?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada antarmuka uap chiller; tidak menggantikan perancangan stasiun boiler industri. Rujukan utama: Stoecker (1998); McQuiston, Parker &amp; Spitler (2005).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan keandalan generator pada Bab 6 dan 8.</p>
  <h4>Kesalahan umum</h4><p>Mengalirkan uap tekanan tinggi langsung ke generator single-effect tanpa PRV sehingga suhu dan tekanan berlebih memicu korosi atau trip.</p>
  </details>
  <details>
  <summary><h3>C. Chiller berpenggerak gas buang langsung (exhaust-fired absorption chiller)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas penggunaan langsung gas buang mesin gas/turbin ke dalam generator chiller tanpa loop air panas perantara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang keuntungan suhu tinggi terhadap risiko fouling jelaga dan tekanan balik (back-pressure) mesin.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan gas buang 300–500 °C untuk menggerakkan DE; batas penurunan tekanan balik maksimum yang diizinkan pabrikan mesin; katup damper bypass untuk pemeliharaan atau saat beban dingin turun.</p>
  <h4>Definisi &amp; notasi</h4><p>Δp_back = rugi tekanan balik gas buang (kPa atau mmH₂O); damper = katup pengarah aliran gas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Periksa batas back-pressure mesin pembangkit utama. Langkah 2: Pasang damper bypass agar pembangkit tetap berjalan meski chiller berhenti. Langkah 3: Sediakan akses pembersihan jelaga pada sisi gas generator.</p>
  <h4>Contoh &amp; latihan</h4><p>Gas buang mesin gas alam relatif bersih sehingga cocok untuk exhaust-fired double-effect (COP_th ≈ 1,2–1,3), sedangkan gas buang diesel ber-jelaga lebih aman menggunakan penukar kalor antara dengan air panas. Latihan: Jelaskan fungsi damper bypass saat beban dingin gedung hanya 20%.</p>
  <h4>Batas Cakupan</h4><p>Mengkaji sisi antarmuka chiller; integrasi pembangkit listrik dan HRSG lengkap berada di Buku 60. Rujukan utama: Stoecker (1998); McQuiston, Parker &amp; Spitler (2005).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman pendinginan sisi CCHP di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas back-pressure mesin pembangkit sehingga efisiensi pembangkitan listrik turun dan suhu silinder melonjak.</p>
  </details>
  <details>
  <summary><h3>D. Loop air panas perantara dan tangki penyimpan termal (buffer tank)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan manfaat memisahkan sumber panas fluktuatif dari chiller memakai loop bertekanan dan tangki penyangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung volume dasar tangki penyangga termal untuk meredam fluktuasi pasokan panas 15–30 menit.</p>
  <h4>Poin bahasan</h4><p>Stabilisasi suhu T_hw,in; perlindungan chiller dari kejut termal; fleksibilitas multi-sumber panas (jaket mesin + boiler bantu); katup pencampur tiga arah.</p>
  <h4>Definisi &amp; notasi</h4><p>V_tank = Q_buf · t_buf / (ρ · c_p · ΔT_tank) (m³).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tentukan durasi peredaman t_buf dan beda suhu kerja tangki ΔT_tank. Langkah 2: Hitung volume air panas tersimpan. Langkah 3: Verifikasi stratifikasi aliran masuk/keluar agar air panas dan dingin tidak bercampur.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk meredam kekurangan kalor 200 kW selama 15 menit (900 s) dengan ΔT_tank = 10 °C, volume tangki air minimum adalah (200 × 900) / (965 × 4,186 × 10) ≈ 4,5 m³. Latihan: Berapa volume tangki bila durasi peredaman ditingkatkan menjadi 1 jam?</p>
  <h4>Batas Cakupan</h4><p>Estimasi volume termal dasar; desain isolasi dan ekspansi bejana mengikuti kode mekanik. Rujukan utama: Stoecker (1998); McQuiston, Parker &amp; Spitler (2005).</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada sistem surya termal di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan air panas fluktuatif langsung tanpa penyangga ke chiller sehingga katup kontrol berosilasi terus-menerus.</p>
  </details>
  <details>
  <summary><h3>E. Penggerak hibrida dan cadangan boiler bantu (backup heat source)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan strategi menjamin kontinuitas dingin ketika panas buang utama berhenti atau terlalu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan opsi boiler cadangan versus chiller listrik paralel untuk keandalan beban kritis.</p>
  <h4>Poin bahasan</h4><p>Mode pemulihan panas buang + boiler bantu; perpindahan otomatis saat pembangkit listrik menjalani pemeliharaan; implikasi ekonomi saat chiller beroperasi memakai gas beli penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>CF_wh = faktor kapasitas ketersediaan panas buang tahunan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Evaluasi jadwal henti pemeliharaan sumber panas buang. Langkah 2: Hitung jam operasi yang memerlukan energi cadangan. Langkah 3: Bandingkan biaya operasional chiller absorpsi mode gas penuh terhadap chiller listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika panas buang tersedia 80% jam kerja setahun, mengandalkan boiler gas berbayar untuk 20% sisanya jauh lebih murah di investasi awal dibanding membangun chiller listrik duplikat penuh — namun tetap perlu dihitung per tarif lokal. Latihan: Hitung biaya energi per kWh dingin pada mode boiler cadangan bila COP_th = 0,72.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi sistem konseptual; tarif gas/listrik berubah sesuai lokasi dan kontrak. Rujukan utama: Stoecker (1998); McQuiston, Parker &amp; Spitler (2005).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis keandalan aplikasi tri-generation pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mendesain sistem tanpa sumber panas cadangan pada fasilitas rumah sakit yang wajib beroperasi 24/7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Refrigerasi Absorpsi Surya Termal: Kolektor, Penyimpanan Panas, dan Luas Bidang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi arsitektur sistem pendinginan surya termal berbasis kolektor panas dan chiller absorpsi.</p>
  <details>
  <summary><h3>A. Pemilihan jenis kolektor surya termal menurut suhu target chiller</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kinerja kolektor pelat datar, tabung vakum, dan konsentrator terhadap kebutuhan T_g.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis kolektor surya yang menjaga efisiensi termal tetap tinggi pada suhu kerja 85–160 °C.</p>
  <h4>Poin bahasan</h4><p>Flat-Plate Collector (FPC, cocok hingga ~80–85 °C); Evacuated-Tube Collector (ETC, unggul di 85–120 °C untuk SE); Parabolic Trough Collector (PTC, 140–200 °C untuk DE/NH₃).</p>
  <h4>Definisi &amp; notasi</h4><p>η_col = efisiensi kolektor surya = η_0 − a_1·(ΔT/I) − a_2·(ΔT²/I); I = iradiasi surya (W/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tetapkan T_g chiller dan selisih pendekatan penukar kalor untuk mendapat T_col rata-rata. Langkah 2: Hitung parameter rugi (T_col − T_amb)/I. Langkah 3: Pilih kolektor dengan η_col tertinggi di titik operasi tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suhu lingkungan 30 °C dan suhu fluida 90 °C (ΔT = 60 °C) dengan iradiasi I = 800 W/m², kolektor tabung vakum (ETC) mampu mempertahankan efisiensi sekitar 50–55%, jauh lebih baik dibanding pelat datar standar yang merosot akibat rugi konveksi. Latihan: Kolektor apa yang diperlukan untuk chiller double-effect T_g = 160 °C?</p>
  <h4>Batas Cakupan</h4><p>Berdasarkan prinsip konversi surya termal umum; data koefisien η_0, a_1, a_2 merujuk uji ISO 9806. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat perhitungan luas kolektor pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Memilih kolektor pelat datar murah untuk menggerakkan chiller 95 °C pada hari berawan.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan luas kolektor surya (A_col) dan efek COP terhadap tapak atap</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan ukuran bidang kolektor dari beban dingin, COP_th, iradiasi, dan efisiensi kolektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung luas bukaan bersih kolektor surya yang diperlukan untuk beban pendinginan tertentu.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan Q_g = Q_e / COP_th; luas A_col = Q_g / (I · η_col); ketergantungan kuat pada fraksi surya (solar fraction) dan jam puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>A_col = luas bukaan kolektor surya (m²); Q_e = beban pendinginan (kW); SF = solar fraction.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung beban termal generator Q_g = Q_e / COP_th. Langkah 2: Tentukan iradiasi desain I dan efisiensi kolektor η_col. Langkah 3: Hitung A_col = (Q_g × 1.000) / (I × η_col) serta tambahkan ruang jalan pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk beban dingin 100 kW dengan chiller single-effect COP_th = 0,70, iradiasi desain I = 800 W/m², dan η_col = 0,55: Q_g = 142,9 kW sehingga A_col = 142.900 / (800 × 0,55) = 324,7 m². Latihan: Hitung pengurangan A_col bila memakai chiller double-effect (COP_th = 1,25) dengan η_col = 0,50 pada iradiasi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ukuran sesaat (instantaneous design point); simulasi tahunan per jam (mis. TRNSYS) tetap diperlukan untuk SF tahunan. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur perbandingan melawan surya PV + kompresi uap pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyusun anggaran atap hanya dari kapasitas pendinginan (100 kW) tanpa membaginya dengan COP_th dan η_col.</p>
  </details>
  <details>
  <summary><h3>C. Penyimpanan termal panas (hot storage) versus penyimpanan dingin (cold storage)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kepadatan energi dan kepraktisan tangki air panas terhadap tangki air dingin atau es.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kombinasi penyimpanan yang meminimalkan rugi kalor ke lingkungan pada malam hari.</p>
  <h4>Poin bahasan</h4><p>Tangki air panas terstratifikasi (80–95 °C, ΔT ~10–15 °C); tangki air dingin (7/12 °C, ΔT ~5 °C); pengurangan volume melalui Phase Change Material (PCM) atau es untuk suhu rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>E_store = m · c_p · ΔT_store (kJ); Q_loss = U · A_tank · (T_tank − T_amb).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Bandingkan ΔT yang tersedia pada sisi panas dan sisi dingin. Langkah 2: Hitung volume tangki yang dibutuhkan untuk durasi simpan 2–4 jam beban puncak. Langkah 3: Evaluasi rugi kalor dan biaya isolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena ΔT air panas (10–15 °C) 2–3 kali lebih lebar dari ΔT air dingin (5 °C), tangki penyimpanan panas menuntut volume lebih kecil untuk kapasitas ekuivalen pendinginan (setelah dikalikan 1/COP_th), namun memiliki rugi panas lebih besar. Latihan: Mengapa tangki panas wajib diletakkan sedekat mungkin dengan generator?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penyimpanan termal air cair atmosfer/bertekanan rendah; tidak membahas desain PCM. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep tangki penyangga dari Bab 12 ke konteks surya yang terputus-putus.</p>
  <h4>Kesalahan umum</h4><p>Memasang tangki penyimpanan dingin raksasa tanpa memperhitungkan apakah chiller sempat mengisinya pada jam terik.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan sistem surya termal + absorpsi versus surya PV + kompresi uap</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan kedua pendekatan pendinginan surya secara objektif menggunakan parameter luas atap dan kompleksitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi konversi matahari-ke-dingin bersih (solar-to-cooling COP) dari kedua jalur.</p>
  <h4>Poin bahasan</h4><p>Surya termal + absorpsi: η_col × COP_th ≈ 0,55 × 0,70 = 0,385. Surya PV + VC listrik: η_pv × COP_el ≈ 0,20 × 4,5 = 0,90; implikasi luas atap, biaya perawatan, dan penyimpanan.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_solar = Q_e / (I · A_col) (efisiensi bersih matahari menjadi pendinginan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Kalikan efisiensi penangkapan surya dengan COP mesin pendingin masing-masing. Langkah 2: Bandingkan luas panel yang dibutuhkan untuk Q_e = 100 kW. Langkah 3: Pertimbangkan faktor lain seperti ketersediaan air panas proses tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghasilkan 100 kW dingin pada I = 800 W/m², surya termal + SE absorpsi (COP_solar = 0,385) butuh 324,7 m², sedangkan PV (η = 0,20) + inverter/VC listrik (COP_el = 4,5 → COP_solar = 0,90) hanya butuh ~139 m² panel tanpa menara pendingin raksasa. Latihan: Sebutkan kondisi khusus di mana surya termal tetap unggul (mis. butuh panas domestik besar di luar jam pendinginan).</p>
  <h4>Batas Cakupan</h4><p>Analisis efisiensi teknis sesaat; biaya modal lokal panel PV vs kolektor ETC terus berubah. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Mengkaitkan evaluasi efisiensi surya langsung dengan perbandingan tekno-energi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kolektor surya termal pasti membutuhkan lahan lebih kecil daripada PV hanya karena efisiensi kolektor (55%) &gt; efisiensi PV (20%).</p>
  </details>
  <details>
  <summary><h3>E. Kendala operasional: stagnasi kolektor, suhu berlebih, dan cuaca tropis berawan</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi risiko teknis saat iradiasi tinggi namun beban pendinginan gedung sedang turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang langkah pengamanan stagnasi fluida dan pengendalian beban pada iklim tropis.</p>
  <h4>Poin bahasan</h4><p>Fenomena stagnasi fluida (pendidihan air/glikol di tabung saat pompa berhenti); pemadaman sirkulasi; fluktuasi awan cepat; proteksi tekanan berlebih dan bejana ekspansi.</p>
  <h4>Definisi &amp; notasi</h4><p>T_stag = suhu stagnasi kolektor (°C, dapat melampaui 180–220 °C pada ETC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Siapkan bejana ekspansi yang cukup menampung uap saat kondisi stagnasi darurat. Langkah 2: Gunakan katup pembuang panas (heat dump) atau tirai penutup jika gedung libur panjang. Langkah 3: Pantau suhu masuk generator agar tetap dalam batas aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada hari cerah tanpa beban gedung (akhir pekan), air di kolektor ETC dapat mendidih dan menimbulkan lonjakan tekanan serta merusak segel karet jika tidak tersedia radiator pembuang kalor atau tangki penyangga memadai. Latihan: Sebutkan dua tindakan pengendalian otomatis saat suhu tangki panas mencapai 98 °C.</p>
  <h4>Batas Cakupan</h4><p>Panduan keamanan sistem surya termal dasar; bukan desain proteksi boiler lengkap. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian teknologi energi penggerak sebelum perbandingan ekonomi-energi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pompa kolektor pada siang terik saat tangki sudah penuh tanpa proteksi stagnasi maupun drainback.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perbandingan Tekno-Energi: COP Absorpsi versus Kompresi Uap Listrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengurai kesalahan umum perbandingan angka COP secara mentah dengan memperkenalkan basis energi primer dan emisi karbon.</p>
  <details>
  <summary><h3>A. Mengapa COP_th absorpsi tidak boleh dibandingkan langsung dengan COP_el listrik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kualitas energi (panas mutu rendah vs listrik bermutu tinggi) pada penyebut persamaan COP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi kedua metrik ke dalam basis energi primer (COP_primary) agar perbandingan adil dan ilmiah.</p>
  <h4>Poin bahasan</h4><p>COP_th (berbasis panas) vs COP_el (berbasis listrik); efisiensi pembangkitan dan transmisi listrik η_grid (~35%–42%); eksergi aliran panas buang versus listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_primary,vc = COP_el × η_grid; η_grid = efisiensi pembangkit listrik termasuk rugi transmisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tentukan asal energi listrik (grid efisiensi η_grid atau PLTS). Langkah 2: Hitung COP_primary,vc = COP_el × η_grid. Langkah 3: Bandingkan dengan COP_primary,abs berdasarkan apakah panas penggerak berupa limbah gratis atau bahan bakar baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Chiller listrik dengan COP_el = 5,0 pada jaringan listrik berefisiensi η_grid = 0,38 sebenarnya memiliki COP berbasis bahan bakar primer sekitar 1,90 — masih melampaui chiller gas langsung double-effect (COP_fuel ≈ 1,15), namun kalah dari chiller yang digerakkan panas buang gratis. Latihan: Hitung nilai η_grid kritis agar COP_primary,vc sama dengan 1,15.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan berbasis faktor energi primer tipikal; angka lokal aktual bergantung pada bauran pembangkit regional. Rujukan utama: McQuiston, Parker &amp; Spitler (2005); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menggunakan hasil efisiensi Bab 6, 8, dan 12 dalam kerangka evaluasi objektif.</p>
  <h4>Kesalahan umum</h4><p>Menyebut chiller listrik 7 kali lebih efisien daripada absorpsi single-effect (5,0 vs 0,72) saat panas penggerak berasal dari uap buang terbuang.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan konsumsi energi dan emisi CO₂ untuk beban 500 kW dingin</h3></summary>
  <p><strong>Catatan:</strong> Menguji tiga skenario penggerak nyata pada kapasitas sama: VC listrik, DE gas, dan SE panas buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konsumsi energi tahunan dan emisi karbon setara untuk mendukung keputusan korporasi.</p>
  <h4>Poin bahasan</h4><p>Skenario A: VC listrik 100,0 kW_el; Skenario B: DE pembakaran gas 400,0 kW_th (η_b = 0,85 → 470,6 kW fuel); Skenario C: SE panas buang 694,4 kW_th gratis + 2,0 kW pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>EF = faktor emisi (kg CO₂/kWh); W_total = listrik kompresor atau pompa parasitik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tetapkan jam operasi penuh ekuivalen (EFLH, mis. 3.000 jam/tahun). Langkah 2: Kalikan daya input masing-masing skenario dengan EFLH dan faktor emisi listrik/gas lokal. Langkah 3: Bandingkan total emisi tahunan CO₂ dan masukkan daya kipas menara (Bab 15).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan asumsi ilustrasi EF listrik = 0,75 kg CO₂/kWh dan EF gas = 0,20 kg CO₂/kWh serta 3.000 jam operasi: VC listrik (100 kW_el) melepas 225 ton CO₂/thn; DE gas langsung (470,6 kW_fuel) melepas 282,4 ton CO₂/thn; SE panas buang gratis (2 kW_el pompa) hanya ~4,5 ton CO₂/thn (sebelum daya kipas menara). Latihan: Hitung emisi tambahan akibat kenaikan daya kipas menara pada SE.</p>
  <h4>Batas Cakupan</h4><p>Angka faktor emisi bersifat ilustratif; audit karbon wajib memakai faktor resmi kementerian/grid lokal terkini. Rujukan utama: McQuiston, Parker &amp; Spitler (2005); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 15 tentang beban parasitik menara pendingin.</p>
  <h4>Kesalahan umum</h4><p>Menilai absorpsi pembakaran gas langsung selalu rendah emisi tanpa menghitung faktor emisi listrik jaringan setempat.</p>
  </details>
  <details>
  <summary><h3>C. Konsep rasio harga energi kritis (spark spread) untuk chiller berbahan bakar</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas harga gas versus listrik agar biaya operasi absorpsi gas lebih murah dari VC listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio biaya listrik per kWh terhadap harga gas per kWh di titik impas operasional.</p>
  <h4>Poin bahasan</h4><p>Biaya listrik VC = (Q_e / COP_el) × Tarif_el; Biaya gas DE = (Q_e / COP_fuel) × Tarif_gas; titik impas = Tarif_el / Tarif_gas &gt; COP_el / COP_fuel.</p>
  <h4>Definisi &amp; notasi</h4><p>Tarif_el = harga listrik per kWh; Tarif_gas = harga energi gas per kWh; Rasio_impas = batas titik impas operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tentukan COP_el bersih (termasuk rugi) dan COP_fuel bersih. Langkah 2: Hitung rasio COP_el / COP_fuel. Langkah 3: Bandingkan terhadap rasio harga energi lokal Tarif_el / Tarif_gas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika VC listrik memiliki COP_el = 5,0 dan chiller DE gas langsung memiliki COP_fuel = 1,15, maka biaya energi absorpsi hanya lebih murah apabila harga listrik per kWh lebih dari 5,0 / 1,15 = 4,35 kali harga energi gas per kWh. Latihan: Tentukan apakah biaya operasi absorpsi gas menguntungkan jika tarif listrik Rp1.500/kWh dan tarif gas setara Rp300/kWh (rasio 5,0).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan biaya pemeliharaan, pengolahan air, dan biaya beban puncak (demand charge) PLN. Rujukan utama: McQuiston, Parker &amp; Spitler (2005); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Diperluas dengan aspek modal (CAPEX) pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor beban puncak listrik (peak shaving) di gedung komersial yang sering sangat memengaruhi kelayakan ekonomi.</p>
  </details>
  <details>
  <summary><h3>D. Peran pemotongan beban puncak listrik (peak shaving) dan skema hibrida</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan strategi mengoperasikan chiller absorpsi gas/panas buang saat jam tarif listrik mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kombinasi chiller listrik (beban dasar) dan absorpsi (beban puncak) untuk menekan tagihan listrik.</p>
  <h4>Poin bahasan</h4><p>Tarif Waktu Beban Puncak (WBP) vs Luar Waktu Beban Puncak (LWBP); penghindaran investasi trafo/genset tambahan; pembagian beban pintar oleh BMS.</p>
  <h4>Definisi &amp; notasi</h4><p>Peak demand = daya listrik maksimum (kVA/kW) yang dicatat meter selama periode tagihan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Identifikasi jam beban puncak pendinginan dan jadwal tarif listrik termahal. Langkah 2: Alokasikan beban puncak ke chiller absorpsi agar daya listrik puncak turun. Langkah 3: Hitung penghematan demand charge dan potensi reduksi ukuran genset darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Di pabrik atau rumah sakit yang tidak memiliki listrik berlebih dari trafo, pemasangan chiller absorpsi 500 kW menghindari biaya tambah daya ~120 kVA (termasuk pompa dan kipas) sekaligus memangkas biaya tagihan WBP. Latihan: Mengapa kombinasi 1 VC listrik + 1 Absorpsi lebih fleksibel daripada dua unit identik?</p>
  <h4>Batas Cakupan</h4><p>Strategi manajemen beban; angka tarif mengikuti struktur penyedia listrik lokal. Rujukan utama: McQuiston, Parker &amp; Spitler (2005); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perbandingan energi dengan keputusan sistem CCHP Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan chiller absorpsi gas sepanjang malam saat tarif listrik murah hanya karena mesin sudah terpasang.</p>
  </details>
  <details>
  <summary><h3>E. Metrik efisiensi total pada sistem kogenerasi dan evaluasi eksergi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana prinsip eksergi membedakan pemborosan panas 90 °C dari penggunaan listrik murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor eksergi Carnot dari panas buang untuk menilai nilai termodinamika sebenarnya.</p>
  <h4>Poin bahasan</h4><p>Faktor Carnot eksergi panas θ = 1 − T_0/T_s; nilai θ kecil untuk panas 90 °C (~0,165) versus θ = 1,0 untuk listrik; efisiensi eksergi sistem absorpsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ex_in = Q_g · (1 − T_0 / T_g) (kW eksergi); η_ex = [Q_e·(T_0/T_e − 1)] / Ex_in.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung aliran eksergi panas buang masuk Ex_in. Langkah 2: Hitung eksergi produk pendinginan Ex_cool = Q_e · (T_0/T_e − 1). Langkah 3: Bagi Ex_cool dengan Ex_in untuk mendapat efisiensi eksergi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T_g = 90 °C (363,15 K), T_0 = 30 °C (303,15 K), dan T_e = 5 °C (278,15 K), panas buang 694,4 kW hanya mengandung 114,7 kW eksergi; dengan 500 kW dingin (44,9 kW eksergi), efisiensi ekserginya adalah 39,1%. Latihan: Bandingkan efisiensi eksergi tersebut dengan VC listrik COP_el = 5,0 (Ex_cool / 100 kW_el = 44,9%).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan eksergi tingkat dasar tanpa pemisahan eksergi kimia larutan. Rujukan utama: McQuiston, Parker &amp; Spitler (2005); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan termodinamika Bab 14 sebelum masuk ke konsekuensi menara pendingin di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai 1 kW panas buang 85 °C dengan 1 kW listrik murni dalam audit energi pabrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Beban Menara Pendingin, Air Make-up, dan Kebutuhan Daya Parasitik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi konsekuensi tersembunyi terbesar dari refrigerasi absorpsi: lonjakan kapasitas penolakan kalor ke atmosfer.</p>
  <details>
  <summary><h3>A. Rasio penolakan kalor (heat rejection factor) absorpsi vs kompresi uap</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa menara pendingin chiller absorpsi jauh lebih besar daripada chiller listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas total menara pendingin (Q_rej) dan rasio perbesarannya untuk setiap jenis chiller.</p>
  <h4>Poin bahasan</h4><p>Q_rej = Q_e + Q_g + W_p; perbandingan rasio Q_rej/Q_e: VC listrik (1,20×), DE absorpsi (1,80×), SE absorpsi (2,39×); implikasi struktur atap dan ruang udara.</p>
  <h4>Definisi &amp; notasi</h4><p>HRF = Heat Rejection Factor = Q_rej / Q_e (tanpa dimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung beban dingin nominal Q_e. Langkah 2: Kalikan dengan HRF masing-masing siklus (1,20 VC; 1,80 DE; 2,39 SE). Langkah 3: Verifikasi ketersediaan ruang tapak, beban struktur atap, dan jarak sirkulasi ulang udara menara.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk beban Q_e = 500 kW, menara pendingin SE absorpsi harus membuang 1.196,4 kW — atau 1,99× lebih besar dari menara VC listrik (600,0 kW). Pada DE absorpsi (902,5 kW) nilainya 1,50× lebih besar dari VC listrik. Latihan: Berapa besar selisih kapasitas menara bila proyek berkapasitas 1.500 kW dingin?</p>
  <h4>Batas Cakupan</h4><p>Asumsi standar COP_th SE = 0,72, DE = 1,25, dan COP_el VC = 5,0. Rujukan utama: ASHRAE (2021); Stoecker &amp; Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menerapkan neraca global Bab 5 ke komponen pendukung luar gedung.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kembali menara pendingin lama eksisting milik chiller listrik untuk menggantinya dengan chiller absorpsi sekapasitas.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan laju aliran air pendingin dan daya pompa sirkulasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lonjakan debit pompa air pendingin akibat beban penolakan kalor hampir dua kali lipat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kapasitas pompa air pendingin dan menghitung daya listrik parasitik yang menggerus efisiensi bersih.</p>
  <h4>Poin bahasan</h4><p>Hubungan m_cw = Q_rej / (c_p · ΔT_cw); daya pompa P_pump = (m_cw · g · H) / (η_p); perbandingan diameter pipa air pendingin.</p>
  <h4>Definisi &amp; notasi</h4><p>H = head total sistem pemipaan &amp; nosel menara (m); ρ = 1.000 kg/m³; c_p = 4,186 kJ/(kg·K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung laju alir m_cw pada ΔT_cw = 5,5 °C. Langkah 2: Tentukan head total pemipaan dan efisiensi pompa (mis. 0,72). Langkah 3: Hitung daya listrik poros pompa dan bandingkan terhadap VC listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Q_e = 500 kW dan ΔT_cw = 5,5 °C, debit air pendingin SE mencapai 52,0 kg/s vs 39,2 kg/s (DE) vs 26,1 kg/s (VC). Bila head total H = 20 m dan η_p = 0,72, daya pompa air pendingin SE ≈ 14,2 kW dibanding VC ≈ 7,1 kW. Latihan: Hitung pengurangan daya pompa bila ΔT_cw diperbesar menjadi 6,5 °C (periksa batas suhu kondenser).</p>
  <h4>Batas Cakupan</h4><p>Estimasi hidrolik makro; tidak menggantikan perhitungan rugi gesek pipa aktual. Rujukan utama: ASHRAE (2021); Stoecker &amp; Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen penting daya parasitik total bersama kipas menara pada subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan daya listrik chiller absorpsi hanya sebesar 2,0 kW pompa larutan tanpa memasukkan 14,2 kW pompa menara pendingin.</p>
  </details>
  <details>
  <summary><h3>C. Konsumsi air make-up akibat penguapan, blowdown, dan drift</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan air bersih harian menara pendingin yang meningkat sebanding dengan Q_rej.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi volume air make-up bulanan untuk perencanaan pasokan air dan biaya pengolahan kimia.</p>
  <h4>Poin bahasan</h4><p>Penguapan evaporatif (m_evap ≈ Q_rej / h_fg_air); pembuangan air pekat mineral (blowdown berdasarkan Cycles of Concentration, CoC); kehilangan percikan (drift ~0,01%–0,05%).</p>
  <h4>Definisi &amp; notasi</h4><p>CoC = Cycles of Concentration (rasio mineral air menara terhadap air baku); m_makeup = m_evap + m_blowdown + m_drift.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung penguapan m_evap ≈ Q_rej / 2.430 (kg/s) × 3.600 untuk satuan L/jam. Langkah 2: Hitung blowdown = m_evap / (CoC − 1). Langkah 3: Jumlahkan untuk menentukan kebutuhan harian tangki air baku.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk beban 500 kW dingin, penguapan air SE mencapai 1.773 L/jam versus VC listrik 889 L/jam. Bila CoC = 4, maka blowdown = m_evap / 3, sehingga total air make-up SE mencapai ~2.364 L/jam. Latihan: Hitung kebutuhan air make-up per bulan jika beroperasi 10 jam/hari selama 25 hari.</p>
  <h4>Batas Cakupan</h4><p>Estimasi neraca air tipikal menara pendingin terbuka; tidak memperhitungkan hujan atau kelembapan lokal ekstrem. Rujukan utama: ASHRAE (2021); Stoecker &amp; Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menjadi faktor kelayakan utama di wilayah kering atau dengan tarif air industri tinggi pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasang chiller absorpsi kapasitas besar di kawasan langka air tanpa menghitung ketersediaan pasokan air make-up.</p>
  </details>
  <details>
  <summary><h3>D. Daya kipas menara pendingin dan pengaruh suhu bola basah tropis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan daya kipas saat menolak panas besar di udara lembap bersuhu bola basah tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total daya listrik parasitik (pompa larutan + pompa CW + kipas menara) chiller absorpsi.</p>
  <h4>Poin bahasan</h4><p>Daya kipas tipikal (~1%–2% dari Q_rej); ketergantungan pada pendekatan suhu (approach = T_cw,in − T_wb); pengendalian kipas VFD untuk mencegah overcooling di malam hari.</p>
  <h4>Definisi &amp; notasi</h4><p>T_wb = suhu bola basah desain (°C); P_parasitic = W_p,sol + P_cw_pump + P_fan (kW_el).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Estimasi daya kipas menara dari data katalog (mis. 0,012 kW_el per kW_rej). Langkah 2: Jumlahkan daya pompa larutan, pompa CW, dan kipas. Langkah 3: Bandingkan total listrik parasitik terhadap VC listrik (100 kW + parasitik VC).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan asumsi kipas 0,012 kW/kW_rej, SE (1.196,4 kW) memerlukan kipas ~14,4 kW; digabung pompa larutan 2,0 kW dan pompa CW 14,2 kW, total listrik parasitik SE = 30,6 kW_el (vs ~114,3 kW_el total pada VC). Latihan: Hitung penghematan listrik bersih per jam antara SE panas buang dan VC listrik.</p>
  <h4>Batas Cakupan</h4><p>Angka rasio kipas bersifat representatif untuk menara induced-draft standar. Rujukan utama: ASHRAE (2021); Stoecker &amp; Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Memperbarui klaim efisiensi listrik Bab 1 dan Bab 14 menjadi angka sistem nyata.</p>
  <h4>Kesalahan umum</h4><p>Memakai aturan praktis chiller absorpsi hanya butuh 2 kW listrik saat mengajukan panel daya ke bagian elektrikal gedung.</p>
  </details>
  <details>
  <summary><h3>E. Opsi penolakan kalor alternatif: dry cooler dan pendingin udara langsung</h3></summary>
  <p><strong>Catatan:</strong> Meninjau kelayakan menghilangkan menara pendingin basah untuk menghemat air dan perawatan Legionella.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai penalti penurunan kapasitas akibat suhu bola kering yang jauh lebih tinggi daripada suhu bola basah.</p>
  <h4>Poin bahasan</h4><p>Perbedaan T_db (33–36 °C) vs T_wb (26–28 °C); penolakan kering (dry cooler) untuk NH₃–H₂O berpendingin udara; risiko kristalisasi pada H₂O–LiBr bila T_cw terlalu tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>T_db = suhu bola kering udara luar (°C); Approach dry cooler lazim 5–8 °C di atas T_db.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tentukan T_db maksimum lokal dan tambahkan approach dry cooler untuk memperoleh T_cw,in. Langkah 2: Periksa apakah chiller masih dapat beroperasi tanpa trip atau kristalisasi pada T_cw,in tersebut. Langkah 3: Evaluasi ukuran fisik penukar kalor bersirip.</p>
  <h4>Contoh &amp; latihan</h4><p>Di iklim tropis dengan T_db = 35 °C dan T_wb = 27 °C, dry cooler menghasilkan air ~41 °C sehingga chiller air–LiBr kehilangan sebagian besar kapasitasnya dan rawan kristalisasi; karena itu dry cooler lebih realistis untuk unit NH₃–H₂O suhu sumber tinggi. Latihan: Mengapa risiko bakteri Legionella tidak ada pada dry cooler tertutup?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan kelayakan fisik sistem; tidak merinci desain sirip radiator. Rujukan utama: ASHRAE (2021); Stoecker &amp; Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menutup kajian antarmuka lingkungan sebelum integrasi CCHP pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menukar menara pendingin basah chiller air–LiBr dengan dry cooler seukuran tanpa memeriksa kenaikan suhu air pendingin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Integrasi Sisi Pendinginan dalam Aplikasi Tri-Generation (CCHP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas peran chiller absorpsi sebagai penyerap panas buang kogenerasi untuk menghasilkan listrik, panas, dan dingin secara terpadu — tanpa membahas desain pembangkit listrik penuh (Buku 60).</p>
  <details>
  <summary><h3>A. Arsitektur dasar CCHP (Combined Cooling, Heating, and Power)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan chiller absorpsi di ujung jalur pemulihan panas gas buang dan jaket pendingin pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar neraca energi makro sebuah sistem trigenerasi 1.000 kW bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Pembangkit utama (mesin gas, turbin gas, atau sel bahan bakar); Heat Recovery Unit (HRU); percabangan panas menuju pemanas proses dan chiller absorpsi; batas cakupan dengan Buku 60.</p>
  <h4>Definisi &amp; notasi</h4><p>CCHP = Combined Cooling, Heating, and Power; η_el = efisiensi listrik; η_th = efisiensi pemulihan termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ambil keluaran listrik W_el dan panas buang pulih Q_th dari pembangkit. Langkah 2: Alirkan Q_th (atau fraksinya) ke generator chiller absorpsi dengan COP_th. Langkah 3: Hitung efisiensi pemanfaatan bahan bakar gabungan η_CCHP = (W_el + Q_cool) / Q_fuel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem 1.000 kW bahan bakar dengan η_el = 0,36 (360 kW listrik) dan η_th = 0,44 (440 kW panas pulih), menggerakkan chiller absorpsi SE (COP_th = 0,70) menghasilkan Q_cool = 308,0 kW dingin, menaikkan efisiensi terpadu menjadi (360 + 308)/1.000 = 66,8%. Latihan: Hitung efisiensi terpadu jika panas tersebut menggerakkan double-effect (COP_th = 1,25) dari sumber uap bertekanan cukup.</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan sisi pendinginan dan neraca tingkat atas; detail pembangkit daya dan HRSG merujuk Buku 60. Rujukan utama: McQuiston, Parker &amp; Spitler (2005); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 12 (panas buang) dan Bab 14 (energi primer).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan langsung listrik + panas buang + dingin tanpa memisahkan fraksi panas yang sudah dikonsumsi chiller (hitung ganda).</p>
  </details>
  <details>
  <summary><h3>B. Penyesuaian suhu panas buang pembangkit terhadap jenis chiller</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan karakteristik panas dari mesin gas, mikroturbin, dan turbin gas besar dengan kebutuhan SE atau DE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih apakah chiller single-effect atau double-effect yang optimal untuk tiap jenis prime mover.</p>
  <h4>Poin bahasan</h4><p>Mesin gas (jaket air 85–95 °C cocok untuk SE; gas buang 400 °C cocok untuk DE); turbin gas (seluruh panas di gas buang &gt;450 °C cocok untuk DE); sel bahan bakar (tergantung tipe PEM/SOFC).</p>
  <h4>Definisi &amp; notasi</h4><p>H/P ratio = Heat-to-Power Ratio (Q_th / W_el) suatu pembangkit listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Petakan suhu dan fraksi energi dari jaket air serta gas buang pembangkit. Langkah 2: Hitung rasio H/P pembangkit dan bandingkan dengan beban dingin fasilitas. Langkah 3: Cocokkan suhu dengan jendela operasi SE (90 °C) atau DE (160 °C).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin gas, sekitar separuh panas buang berada di jaket air (~90 °C) dan separuhnya di gas buang (~400 °C), sehingga konfigurasi hybrid SE atau chiller khusus dua-sumber (jacket+exhaust) sering dipakai. Latihan: Tentukan pasangan chiller yang ideal untuk turbin gas kecil yang menghasilkan panas buang tunggal di suhu 280 °C.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesesuaian suhu antarmuka termal; tidak membahas siklus internal pembangkit. Rujukan utama: McQuiston, Parker &amp; Spitler (2005); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 dan Bab 8 ke keputusan sistem CCHP.</p>
  <h4>Kesalahan umum</h4><p>Mengambil hanya panas jaket air mesin gas lalu mencoba memasukkannya ke chiller double-effect.</p>
  </details>
  <details>
  <summary><h3>C. Keseimbangan rasio beban listrik terhadap beban dingin (electric-to-cooling ratio)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dampak ketidaksesuaian antara produksi listrik dan kebutuhan pendinginan musiman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan mode operasi yang optimal (Electrical Load Following vs Thermal Load Following).</p>
  <h4>Poin bahasan</h4><p>Mode mengikuti beban listrik (ELF) dengan kelebihan/kekurangan panas; mode mengikuti beban termal (TLF) dengan jual/beli listrik; pengaruh profil beban siang vs malam.</p>
  <h4>Definisi &amp; notasi</h4><p>ELF = Electric Load Following; TLF = Thermal Load Following; E/C = rasio daya listrik terhadap kapasitas dingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Plot kurva harian W_el,demand dan Q_cool,demand gedung. Langkah 2: Hitung daya listrik yang dihasilkan bila pembangkit memenuhi 100% panas chiller. Langkah 3: Evaluasi perlunya koneksi paralel ke jaringan PLN dan chiller listrik pendukung.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah rumah sakit membutuhkan 360 kW listrik dan 308 kW dingin secara bersamaan, satu sistem CCHP 1.000 kW bahan bakar cocok tanpa pemborosan. Namun di malam hari saat Q_cool turun separuh, tanpa mode TLF atau tangki termal sebagian panas akan terbuang lewat radiator. Latihan: Jelaskan konsekuensi mengoperasikan CCHP pada gedung yang hanya buka 8 jam/hari.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada profil beban harian; tidak membahas regulasi jual-beli ekspor listrik lokal. Rujukan utama: McQuiston, Parker &amp; Spitler (2005); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dengan tangki penyangga Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mendesain CCHP 100% berdasarkan beban puncak siang tanpa mengecek beban minimum malam hari.</p>
  </details>
  <details>
  <summary><h3>D. Keandalan pasokan dingin, bypass darurat, dan integrasi BMS</h3></summary>
  <p><strong>Catatan:</strong> Menjamin gedung kritis tetap dingin saat pembangkit listrik CCHP atau chiller absorpsi sedang dirawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi skema bypass termal dan interlock kontrol antara BMS, pembangkit, dan chiller.</p>
  <h4>Poin bahasan</h4><p>Radiator darurat (dump radiator) untuk membuang panas jaket mesin saat chiller mati; damper bypass gas buang; pengambilalihan otomatis beban oleh chiller listrik cadangan.</p>
  <h4>Definisi &amp; notasi</h4><p>BMS = Building Management System; Interlock = pengunci keamanan otomatis antar peralatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Rancang jalur pembuangan panas darurat jika pompa chiller berhenti. Langkah 2: Program interlock agar mesin gas tidak overheat saat chiller trip. Langkah 3: Integrasikan titik ukur suhu, tekanan, dan status operasi ke layar BMS.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila chiller absorpsi berhenti mendadak sementara mesin gas tetap menyala, panas jaket 200+ kW harus otomatis dialihkan ke dry cooler darurat agar suhu mesin tidak melampaui batas alarm. Latihan: Susun urutan sinyal interlock jika pompa air dingin gedung gagal beroperasi.</p>
  <h4>Batas Cakupan</h4><p>Membahas koordinasi tingkat sistem; tidak menggantikan detail pemrograman PLC/SCADA. Rujukan utama: McQuiston, Parker &amp; Spitler (2005); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Meneruskan topik otomasi dan keselamatan ke Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang chiller absorpsi sebagai satu-satunya jalur pendinginan jaket mesin pembangkit tanpa radiator cadangan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi batas keuntungan CCHP berbasis absorpsi di iklim tropis</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kondisi operasional ketika CCHP ber-absorpsi paling layak dan kapan sebaiknya dihindari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah fasilitas memiliki jam kerja tinggi (&gt;4.000–6.000 jam/thn) dan profil beban simultan.</p>
  <h4>Poin bahasan</h4><p>Rumah sakit 24/7, hotel besar, bandara, dan pabrik beroperasi 3 shift; minimnya beban pemanasan ruang di iklim tropis sehingga beban pendinginan mendominasi sepanjang tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>EFLH = Equivalent Full Load Hours (jam operasi beban penuh ekuivalen per tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung EFLH tahunan kebutuhan listrik dan pendinginan. Langkah 2: Periksa stabilitas pasokan dan harga gas alam setempat. Langkah 3: Pastikan lahan untuk menara pendingin yang lebih besar tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Di Indonesia yang tidak memiliki musim dingin, sistem CCHP lebih bergantung pada beban pendinginan stabil sepanjang tahun (plus air panas domestik/uap proses) untuk menjaga efisiensi tahunan tetap tinggi. Latihan: Mengapa hotel bintang lima di kota besar lebih cocok untuk CCHP daripada gedung kuliah?</p>
  <h4>Batas Cakupan</h4><p>Penilaian kelayakan makro; desain sistem tenaga menyeluruh berada pada Buku 60. Rujukan utama: McQuiston, Parker &amp; Spitler (2005); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menutup kajian integrasi energi dan mempersiapkan Bab 17 (operasi &amp; pemeliharaan).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan faktor penghematan CCHP negara empat musim secara langsung ke gedung tropis tanpa beban pemanas ruang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Strategi Kontrol Beban Parsial, Pengoperasian, Pemeliharaan, dan Diagnosis Gangguan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan panduan operasional tingkat sistem agar chiller absorpsi mencapai target COP dan umur pakai 20–25 tahun.</p>
  <details>
  <summary><h3>A. Prosedur start-up aman dan pemanasan bertahap (warm-up)</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan penyalaan pompa, air pendingin, dan sumber panas guna menghindari kejut termal dan kristalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa start-up standar sebelum chiller dibuka ke beban penuh gedung.</p>
  <h4>Poin bahasan</h4><p>Verifikasi tekanan vakum (LiBr) atau tekanan statis (NH₃); penyalaan aliran air dingin dan air pendingin terlebih dahulu; penyalaan pompa larutan; pembukaan bertahap katup panas/uap.</p>
  <h4>Definisi &amp; notasi</h4><p>Warm-up ramp = laju kenaikan bukaan katup energi penggerak (% per menit atau °C per menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan aliran air dingin dan air pendingin terverifikasi melalui flow switch. Langkah 2: Jalankan pompa larutan selama beberapa menit agar konsentrasi homogen. Langkah 3: Buka katup panas perlahan menuju setpoint T_chw,out.</p>
  <h4>Contoh &amp; latihan</h4><p>Membuka katup uap 100% secara mendadak saat chiller masih dingin menyebabkan lonjakan suhu generator cepat, flashing keras, dan risiko terbawanya percikan larutan (carryover) ke kondenser sehingga mengotori refrigeran. Latihan: Sebutkan akibat langsung bila flow switch air dingin di-bypass selama start-up.</p>
  <h4>Batas Cakupan</h4><p>SOP umum lintas merek; wajib disesuaikan dengan manual pabrikan terpasang. Rujukan utama: ASHRAE (2021); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Melengkapi siklus shutdown dan pengenceran pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membuka suplai uap/air panas sebelum memastikan sirkulasi air dingin dan air pendingin aktif.</p>
  </details>
  <details>
  <summary><h3>B. Kontrol suhu air dingin keluar dan modulasi sumber panas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan loop kendali PID untuk menjaga stabilitas T_chw,out pada variasi beban gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih strategi pengendalian suhu untuk sumber air panas (katup 3-arah) maupun uap (katup modulasi).</p>
  <h4>Poin bahasan</h4><p>Kontrol kapasitas dengan mengatur aliran/suhu energi penggerak; pembatasan laju penurunan beban minimum; pencegahan hunting katup kontrol saat beban &lt;30%.</p>
  <h4>Definisi &amp; notasi</h4><p>PID = Proportional-Integral-Derivative controller; Deadband = pita mati kontrol suhu (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ukur suhu air dingin keluar T_chw,out terhadap setpoint (mis. 7,0 °C). Langkah 2: Sesuaikan bukaan katup panas/uap secara halus melalui PID. Langkah 3: Terapkan deadband ±0,3–0,5 °C agar katup tidak terus bergerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada chiller berpenggerak air panas, katup kontrol 3-arah sering dipilih dibandingkan 2-arah agar laju aliran balik ke sumber panas buang mesin tetap konstan dan tidak memicu alarm suhu tinggi di pembangkit. Latihan: Mengapa respons kontrol chiller absorpsi umumnya lebih lambat (lag termal beberapa menit) daripada chiller sentrifugal?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip kontrol termal proses; tidak membahas tuning parameter Ziegler-Nichols spesifik. Rujukan utama: ASHRAE (2021); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan kestabilan kurva beban parsial di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengatur nilai gain pengontrol PID terlalu agresif sehingga suhu air dingin dan tekanan generator berosilasi terus-menerus.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian suhu air pendingin untuk mencegah kristalisasi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga T_cw,in pada jendela operasi aman menggunakan bypass menara dan kipas berkecepatan variabel (VFD).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi titik nyala-mati kipas dan katup bypass air pendingin terhadap beban parsial.</p>
  <h4>Poin bahasan</h4><p>Katup pencampur 3-arah di sisi menara pendingin; batas bawah T_cw,in (biasanya 18–21 °C pada LiBr); penyesuaian bertahap kipas VFD.</p>
  <h4>Definisi &amp; notasi</h4><p>Bypass mixing valve = katup pencampur air dingin menara dengan air hangat kembali dari chiller.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pantau suhu air pendingin masuk absorber T_cw,in. Langkah 2: Saat T_cw,in mendekati batas bawah, turunkan kecepatan kipas VFD terlebih dahulu untuk hemat listrik. Langkah 3: Jika masih terlalu dingin, buka katup bypass agar sebagian air hangat bersirkulasi ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika hujan deras malam hari menurunkan suhu bola basah dan T_cw,in jatuh dari 30 °C ke 17 °C, katup bypass menjaga air masuk tetap ≥20 °C sehingga margin kristalisasi aman dan pompa larutan tidak tersumbat. Latihan: Mengapa mematikan kipas menara saja lebih hemat energi daripada langsung membuka penuh katup bypass?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perlindungan chiller LiBr; unit NH₃–H₂O memiliki toleransi T_cw rendah yang berbeda. Rujukan utama: ASHRAE (2021); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menerapkan proteksi fisik yang dijelaskan di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan air pendingin sangat dingin masuk langsung ke absorber dengan alasan ingin mendapat COP setinggi mungkin.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen sistem purge dan log pemeliharaan berkala</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan jadwal inspeksi harian, bulanan, dan tahunan untuk menjaga vakum dan perpindahan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun buku catatan operasi (log sheet) parameter kritis untuk deteksi dini penurunan kinerja.</p>
  <h4>Poin bahasan</h4><p>Catatan harian (suhu masuk/keluar 3 loop, tekanan vakum, arus pompa, frekuensi purge); uji tahunan (analisis kimia larutan, cek inhibitor, pembersihan sikat tabung air pendingin/fouling).</p>
  <h4>Definisi &amp; notasi</h4><p>Fouling factor = tahanan termal kerak kotoran pada tabung penukar kalor (m²·K/W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Catat data pada kondisi beban tunak setiap shift. Langkah 2: Plot tren pendekatan suhu (approach) absorber dan kondenser tiap bulan. Langkah 3: Jadwalkan pembersihan tabung (tube brushing) sebelum pendekatan suhu memburuk melampaui 2–3 °C dari data dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Peningkatan pendekatan suhu kondenser sebesar 2 °C akibat kerak air menara memaksa kenaikan tekanan kondenser dan suhu generator, memangkas efisiensi secara senyap sepanjang tahun. Latihan: Sebutkan tiga parameter log harian yang paling cepat mengungkap kebocoran vakum baru.</p>
  <h4>Batas Cakupan</h4><p>Rekomendasi praktik pemeliharaan umum; interval eksak bergantung kualitas air lokal. Rujukan utama: ASHRAE (2021); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menjaga efektivitas komponen yang dibahas di Bab 4 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Hanya melakukan pemeliharaan setelah chiller trip mendadak (run-to-failure) pada peralatan vakum presisi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian kinerja penerimaan (commissioning) di lokasi</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kapasitas dingin dan COP_th aktual dibandingkan janji lembar data pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan instrumen ukur sementara dan menghitung selisih neraca energi saat serah terima proyek.</p>
  <h4>Poin bahasan</h4><p>Stabilitas beban minimum (biasanya &gt;75% kapasitas untuk akurasi); kalibrasi sensor suhu dan flowmeter ultrasonik; verifikasi keseimbangan panas global &lt;5% selisih.</p>
  <h4>Definisi &amp; notasi</h4><p>AHRI Standard 560 = standar pengujian dan pemeringkatan kinerja chiller absorpsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tunggu kondisi beban dan suhu air pendingin stabil minimal 30–60 menit. Langkah 2: Ukur aliran dan ΔT pada ketiga loop (air dingin, air panas/uap, air pendingin). Langkah 3: Hitung Q_e, Q_g, Q_rej, COP_th, dan persentase kesalahan neraca.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji penerimaan chiller 500 kW, bila hasil ukur menunjukkan Q_e = 485 kW, Q_g = 675 kW, dan Q_rej = 1.150 kW, maka selisih neraca energi adalah hanya ~1% (baik), sedangkan COP_th terukur = 0,719 sesuai desain 0,72. Latihan: Bagaimana bila selisih neraca mencapai 15% saat pengujian?</p>
  <h4>Batas Cakupan</h4><p>Berdasarkan prinsip uji komisioning umum; bukan panduan sertifikasi laboratorium AHRI penuh. Rujukan utama: ASHRAE (2021); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Memvalidasi perhitungan teoretis Bab 5 di lapangan nyata.</p>
  <h4>Kesalahan umum</h4><p>Menerima serah terima proyek chiller hanya karena lampu indikator hijau menyala tanpa mengukur kapasitas termal aktual.</p>
  </details>
  <details>
  <summary><h3>F. Prosedur pemulihan dekristalisasi dan manajemen keselamatan servis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip aman melarutkan kristal LiBr dan bekerja di sekitar sistem vakum atau amonia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas pekerjaan yang dapat dilakukan operator internal versus spesialis tersertifikasi.</p>
  <h4>Poin bahasan</h4><p>Metode pemanasan terkendali eksternal pada zona sumbatan dan sirkulasi cairan pengencer (LiBr); pengamanan ruang dan detektor gas (NH₃); prosedur LOTO listrik dan uap panas.</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO = Lockout-Tagout isolasi energi berbahaya sebelum membuka pipa atau panel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan isolasi sumber energi panas dan tekanan aman sebelum inspeksi. Langkah 2: Untuk kristal LiBr lokal, gunakan pemanasan luar perlahan (selimut pemanas/air hangat terkendali) sambil menjaga pompa tidak overheat. Langkah 3: Jika sumbatan parah atau menyangkut kebocoran internal vakum/NH₃, panggil tim servis resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencoba mencairkan kristal LiBr memakai api las langsung (torch) di pelat SHX dapat merusak solder/las, menimbulkan tekanan uap mendadak berbahaya, dan memperparah korosi lokal. Latihan: Buat urutan LOTO 4 langkah sebelum membuka saringan (strainer) air panas 95 °C.</p>
  <h4>Batas Cakupan</h4><p>Batas keselamatan umum; pekerjaan teknis berisiko tinggi wajib mengikuti standar K3 fasilitas. Rujukan utama: ASHRAE (2021); Herold, Radermacher &amp; Klein (2016).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori kerusakan Bab 7 dengan realitas kerja pemeliharaan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan obor api langsung untuk mencairkan kristal garam atau melepas flensa jalur uap yang belum terdepresurisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemilihan Teknologi, Batas Penerapan, dan Evaluasi Kelayakan Sistem Absorpsi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyintesis seluruh kriteria teknis, operasional, energi, dan lingkungan menjadi kerangka keputusan terstruktur.</p>
  <details>
  <summary><h3>A. Pohon keputusan seleksi awal: absorpsi versus kompresi uap listrik</h3></summary>
  <p><strong>Catatan:</strong> Menyaring apakah sebuah proyek layak meneruskan studi mendalam teknologi absorpsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan uji saring 5 pertanyaan wajib sebelum meminta penawaran teknis dari vendor chiller.</p>
  <h4>Poin bahasan</h4><p>Ketersediaan panas buang murah/kontinyu; suhu evaporator target; ketersediaan air make-up dan ruang menara; faktor beban puncak listrik; kompetensi tim pemeliharaan lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Go/No-Go screening = penyaringan kelayakan awal sebelum studi desain rinci.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Jawab apakah panas buang (&gt;80 °C) tersedia gratis/murah secara stabil sepanjang tahun. Langkah 2: Bila ya, periksa kecukupan ruang menara (1,5–2× lebih besar) dan pasokan air. Langkah 3: Bila tidak, cek apakah tarif gas/listrik dan demand charge mendukung DE gas langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah fasilitas tidak memiliki panas buang, ruang atap sempit, kesulitan air bersih, dan rasio tarif listrik/gas di bawah 4,0, chiller listrik berefisiensi tinggi hampir pasti merupakan keputusan teknik dan finansial yang lebih baik. Latihan: Terapkan pohon keputusan pada kasus pabrik tekstil dengan uap berlebih 4 bar.</p>
  <h4>Batas Cakupan</h4><p>Saringan konseptual awal; analisis ekonomi arus kas terperinci berada di luar cakupan cetak biru teknis ini. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menyintesis seluruh temuan dari Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan teknologi absorpsi secara sepihak sebagai proyek hijau tanpa melewati saringan sumber panas dan ketersediaan air.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi umur pakai, biaya pemeliharaan, dan dukungan purnajual</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keandalan komponen minim gerak terhadap kepekaan kimia/vakum pada siklus hidup 20 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan biaya pemeliharaan kimia tahunan, uji vakum, dan suku cadang spesialis dalam penilaian kelayakan.</p>
  <h4>Poin bahasan</h4><p>Umur pakai desain chiller LiBr (20–25 tahun jika kimia/vakum terjaga); biaya kontrak pemeliharaan tahunan; ketersediaan teknisi resmi di kota lokasi proyek.</p>
  <h4>Definisi &amp; notasi</h4><p>LCC = Life Cycle Cost (investasi awal + energi + air + pemeliharaan sepanjang umur proyek).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Estimasi investasi awal (chiller + menara besar + pemipaan panas). Langkah 2: Jumlahkan biaya operasi tahunan (energi penggerak + listrik parasitik + air make-up + kimia/servis). Langkah 3: Evaluasi waktu pengembalian sederhana (payback) terhadap opsi dasar VC listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin absorpsi memang bebas overhaul kompresor berkecepatan tinggi, namun kelalaian perawatan air dan vacuum purge dapat memperpendek umur tabung dari 25 tahun menjadi di bawah 10 tahun. Latihan: Sebutkan tiga komponen biaya tahunan unik pada absorpsi yang tidak ada pada VC berpendingin udara.</p>
  <h4>Batas Cakupan</h4><p>Kerangka perbandingan kualitatif-kuantitatif; harga perangkat berubah mengikuti pasar dan kurs. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 14 dan 15 dengan sudut pandang biaya siklus hidup.</p>
  <h4>Kesalahan umum</h4><p>Menghitung payback period hanya dari penghematan tagihan listrik kompresor tanpa memasukkan lonjakan biaya air dan pompa menara.</p>
  </details>
  <details>
  <summary><h3>C. Implikasi lingkungan lintas dimensi: refrigeran alami, air, dan karbon</h3></summary>
  <p><strong>Catatan:</strong> Menilai dampak lingkungan refrigerasi absorpsi secara menyeluruh di luar sekadar klaim bebas CFC/HFC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun evaluasi seimbang antara GWP nol, konsumsi air menara, dan emisi tidak langsung.</p>
  <h4>Poin bahasan</h4><p>ODP = 0 dan GWP = 0 (air) atau &lt;1 (NH₃); peningkatan jejak air (water footprint) akibat penguapan menara 2× lipat; netralitas emisi tergantung asal panas penggerak.</p>
  <h4>Definisi &amp; notasi</h4><p>ODP = Ozone Depletion Potential; GWP = Global Warming Potential; Water footprint = volume air dikonsumsi per MWh dingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung emisi karbon tahunan (Bab 14). Langkah 2: Hitung jejak air evaporasi tahunan (Bab 15). Langkah 3: Pertimbangkan kedua metrik tersebut berdasarkan isu lingkungan prioritas di lokasi fasilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pabrik dengan panas buang gratis yang sebelumnya dibuang ke cerobong, absorpsi menurunkan emisi CO₂ secara drastis meski menaikkan konsumsi air menara; sebaliknya pada daerah krisis air, trade-off ini wajib dievaluasi hati-hati. Latihan: Mengapa label zero GWP refrigerant tidak otomatis berarti zero carbon cooling?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan dampak operasional; tidak melakukan Life Cycle Assessment (LCA) manufaktur logam. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menjaga keseimbangan klaim keberlanjutan di seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Mempromosikan chiller absorpsi berbasis bahan bakar gas langsung sebagai energi terbarukan di semua kondisi tanpa audit karbon.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi desain lintas disiplin antara teknik mesin, sipil, dan elektrikal</h3></summary>
  <p><strong>Catatan:</strong> Memetakan koordinasi fisik dan teknis yang wajib selesai sebelum pengadaan unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar serah terima kebutuhan teknis antar-disiplin untuk ruang mesin chiller absorpsi.</p>
  <h4>Poin bahasan</h4><p>Teknik Sipil: beban struktur lantai/atap menara besar, akses keluar-masuk unit besar (rigging path), bak penampung/drainase; Teknik Elektrikal: suplai pompa larutan/CW/kipas, UPS siklus pengenceran, alarm; Teknik Mesin: isolasi termal panas, ventilasi ruang (NH₃).</p>
  <h4>Definisi &amp; notasi</h4><p>Rigging path = jalur pengangkatan dan masuknya unit chiller utuh ke ruang mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Verifikasi dimensi dan berat operasi chiller berisi air penuh (bukan berat kirim kosong). Langkah 2: Konfirmasi beban struktur atap untuk menara pendingin 1,5–2× lebih berat. Langkah 3: Pastikan pasokan UPS cukup untuk menjalankan pompa selama siklus pengenceran 15–20 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Chiller absorpsi single-effect 500 kW memiliki ukuran fisik dan berat operasi jauh lebih besar dibanding chiller sentrifugal listrik sekapasitas, sehingga jalur akses pintu ruang mesin sering kali harus disiapkan lebih awal saat konstruksi. Latihan: Sebutkan dua risiko konstruksi bila berat chiller dihitung memakai berat kosong pabrik.</p>
  <h4>Batas Cakupan</h4><p>Panduan koordinasi antardisiplin tingkat tinggi; bukan gambar pelaksanaan konstruksi. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh teori termodinamika dengan realitas instalasi gedung.</p>
  <h4>Kesalahan umum</h4><p>Melupakan penyediaan UPS kecil untuk siklus pengenceran hingga seluruh muatan garam LiBr mengkristal saat terjadi pemadaman listrik pertama.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman sintesis dan arah perkembangan teknologi absorpsi masa depan</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan merangkum prinsip abadi siklus absorpsi serta arah riset mutakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan tiga tren utama yang akan menentukan peran refrigerasi absorpsi dalam transisi energi mendatang.</p>
  <h4>Poin bahasan</h4><p>Relevansi abadi untuk pemulihan panas buang industri dan jaringan distrik; riset siklus triple-effect bersuhu tinggi; penukar kalor kompak mikrokanal; fluida kerja ionik bebas kristalisasi; hibridisasi dengan pompa kalor industri.</p>
  <h4>Definisi &amp; notasi</h4><p>CCHP generasi mendatang; absorben non-kristal; penukar kalor kompak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tinjau kembali lima parameter penentu keberhasilan siklus absorpsi (T_g, T_0, T_e, COP_th, dan HRF). Langkah 2: Identifikasi potensi inovasi penukar kalor yang memangkas berat dan volume air–LiBr. Langkah 3: Hubungkan transisi ke Buku 60 untuk sistem kogenerasi dan heat recovery menyeluruh.</p>
  <h4>Contoh &amp; latihan</h4><p>Selama proses industri dan pembangkitan listrik masih melepaskan panas buang suhu 80–200 °C sementara kebutuhan pendinginan global terus meningkat akibat pemanasan iklim, refrigerasi absorpsi tetap menjadi instrumen konversi energi yang unik. Latihan: Susun ringkasan satu halaman untuk merekomendasikan atau menolak penerapan refrigerasi absorpsi pada satu kasus industri nyata.</p>
  <h4>Batas Cakupan</h4><p>Sintesis penutup buku; tidak memprediksi jadwal komersialisasi pasti teknologi yang masih berada di tahap riset. Rujukan utama: Herold, Radermacher &amp; Klein (2016); ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 57 dan merujuk ke Buku 60 (Heat Recovery dan Kogenerasi) untuk pendalaman sistem pembangkit daya.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan masa depan pendinginan mutlak dikuasai satu teknologi tunggal tanpa melihat kualitas sumber energi dan lokasi.</p>
  </details>
</details>
