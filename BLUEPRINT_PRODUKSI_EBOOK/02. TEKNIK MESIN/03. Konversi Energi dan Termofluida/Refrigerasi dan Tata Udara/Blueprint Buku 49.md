<h1>Siklus yang Mendinginkan: Refrigerasi Kompresi Uap</h1>

<h2>Identitas dan Ruang Lingkup Buku 49</h2>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN<br>
<strong>Cabang:</strong> 03. Konversi Energi dan Termofluida<br>
<strong>Rumpun:</strong> Refrigerasi dan Tata Udara<br>
<strong>Level Pembaca:</strong> Mahasiswa teknik mesin, teknisi senior HVAC/R, dan insinyur sistem pendingin.<br>
<strong>Cakupan Utama:</strong> Pemetaan siklus kompresi uap sederhana dan modifikasi (multi-evaporator, intercooling/flash gas removal, kaskade, transkritis CO2, SLHX, economizer, dan liquid overfeed) ke komponen fisik, perpipaan refrigeran, superheat/subcooling, keseimbangan komponen, kontrol kapasitas/defrost, diagnostik gangguan lapangan, keselamatan ruang mesin, serta matriks pemilihan konfigurasi sistem; dilengkapi pengantar singkat siklus gas (Bell-Coleman).</p>

<p><strong>Batas Cakupan:</strong> Buku ini berperan sebagai pemerinci aplikasi yang memetakan siklus ke komponen dan pemilihan sistem di lapangan. Buku ini <strong>tidak</strong> mengulang analisis termodinamika penuh, batas Carnot, entropi, dan eksergi siklus (milik Buku 68, rumpun Termodinamika Teknik), <strong>tidak</strong> membahas kimia/ODP/GWP refrigeran (milik Buku 50), <strong>tidak</strong> membahas perancangan mekanik internal kompresor maupun penukar kalor (milik Buku 51 dan Buku 52), serta <strong>tidak</strong> membahas siklus absorpsi (milik Buku 57).</p>

<h2>Daftar Bab Buku 49</h2>

<details>
<summary><h2>Bab 1: Peta Arsitektur Sistem Refrigerasi Kompresi Uap</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan kedudukan buku di dalam rumpun Refrigerasi dan Tata Udara serta memetakan empat proses inti, klasifikasi kapasitas, satuan pendinginan, dan batas operasi dasar siklus kompresi uap.</p>

  <details>
  <summary><h3>A. Kedudukan buku dan pemetaan batas terhadap rumpun termodinamika</h3></summary>

  <p><strong>Catatan:</strong> Membedakan fokus praktis buku ini sebagai pemetaan siklus ke komponen dan pemilihan sistem terhadap analisis termodinamika penuh di Buku 68.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan topik mana yang menjadi cakupan Buku 49 versus Buku 68 (termodinamika/eksergi), Buku 50 (refrigeran), Buku 51–52 (komponen fisik detail), dan Buku 57 (absorpsi).</p>
  <h4>Poin bahasan</h4><p>Peran Buku 49 sebagai pemerinci aplikasi lapangan; prasyarat Hukum I dan II Termodinamika serta tabel sifat zat murni (Buku 61–64); pembagian ruang lingkup agar tidak terjadi tumpang tindih desain.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_e = kapasitas pendinginan evaporator (kW atau TR); W_comp = daya poros/listrik kompresor (kW); COP = Q_e / W_comp (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi dulu apakah persoalan meminta analisis entropi/eksergi murni (rujuk Buku 68) atau pemetaan komponen, konfigurasi pipa, dan pemilihan sistem nyata (gunakan buku ini).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perhitungan generasi entropi dan efisiensi eksergi siklus R-134a ideal berada di Buku 68, sedangkan penentuan apakah gudang dingin dua suhu memerlukan rak paralel dengan katup EPR dan pemisah flash gas berada di Buku 49. Latihan: Kelompokkan topik berikut ke Buku 49, 50, 51, atau 68: (a) indeks GWP refrigeran, (b) pemilihan antara DX dan liquid overfeed, (c) profil lobe rotor kompresor screw, (d) analisis Carnot ideal.</p>
  <h4>Batas Cakupan</h4><p>Peta cakupan seri; tidak mengulang penurunan teoritis Hukum II atau desain mekanik internal kompresor.</p>
  <h4>Keterkaitan</h4><p>Menjadi kompas pembacaan seluruh Bab 2 hingga Bab 18. Rujukan: Stoecker & Jones (1983), Bab 10; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap buku ini mengulang perhitungan teoritis R-134a ideal atau menurunkan rumus entropi siklus Carnot dari awal.</p>
  </details>

  <details>
  <summary><h3>B. Empat komponen inti dan arah aliran fluida kerja</h3></summary>

  <p><strong>Catatan:</strong> Memetakan perjalanan refrigeran dalam loop tertutup melalui evaporator, kompresor, kondensor, dan perangkat ekspansi beserta fasa zat di tiap sambungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri perubahan fasa, tekanan, dan suhu refrigeran pada keempat sambungan utama (suction, discharge, liquid, expansion).</p>
  <h4>Poin bahasan</h4><p>Empat jalur pipa utama: garis hisap (uap tekanan rendah), garis tekan (uap panas lanjut tekanan tinggi), garis cair (cairan jenuh/subcooled tekanan tinggi), dan saluran dua-fasa (campuran cair-uap tekanan rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>p_cond = tekanan kondensasi (kPa atau bar abs); p_evap = tekanan evaporasi (kPa atau bar abs); r_p = p_cond / p_evap (rasio tekanan kompresi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar blok empat komponen secara searah jarum jam dan beri label wujud zat (cair, dua-fasa, uap) serta tingkat tekanan (tinggi/rendah) di setiap pipa penghubung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sistem pendingin air (chiller) R-134a dengan T_evap = 2 °C (p_evap ≈ 315 kPa abs) dan T_cond = 42 °C (p_cond ≈ 1.072 kPa abs), rasio tekanan operasi adalah r_p = 1.072 / 315 = 3,40. Kompresor dan katup ekspansi memisahkan sisi tekanan tinggi dan rendah. Latihan: Hitung r_p jika suhu kondensasi naik ke 50 °C (p_cond ≈ 1.318 kPa abs) akibat kondensor kotor.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan fungsional loop tertutup; tidak membahas geometri katup kompresor (Buku 51) atau desain sirip koil (Buku 52).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembacaan peta diagram p-h pada Bab 2. Rujukan: Dossat (1991), Bab 6; Whitman dkk. (2016), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira refrigeran keluar evaporator dalam kondisi cairan murni atau masuk katup ekspansi dalam kondisi uap penuh.</p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi rentang suhu evaporasi dan aplikasi utama</h3></summary>

  <p><strong>Catatan:</strong> Mengelompokkan sistem kompresi uap ke dalam kelas suhu tinggi (AC), suhu sedang (chilled storage), dan suhu rendah (freezer) berdasarkan parameter operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan target suhu ruang terhadap rentang suhu evaporasi desain dan tingkat kompleksitas siklus yang dibutuhkan.</p>
  <h4>Poin bahasan</h4><p>High temperature / comfort cooling (T_evap +2 °C hingga +10 °C); Medium temperature / chilling (T_evap -10 °C hingga 0 °C); Low temperature / freezing (T_evap -35 °C hingga -15 °C).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_coil = T_space - T_evap (K), umumnya 6 K hingga 10 K untuk aplikasi tata udara dan 4 K hingga 8 K untuk ruang dingin bersirkulasi paksa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan T_evap dari suhu ruang sasaran dikurangi selisih suhu koil (ΔT_coil), lalu periksa apakah rasio tekanan satu tingkat masih efisien (< 8 hingga 10).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ruang simpan daging beku bersuhu T_space = -20 °C dengan desain ΔT_coil = 7 K memerlukan suhu evaporasi T_evap = -27 °C. Pada suhu kondensasi tropis 45 °C, selisih suhu total (temperature lift) mencapai 72 K sehingga sistem dua tingkat patut dievaluasi. Latihan: Tentukan T_evap untuk cold room sayuran bersuhu +4 °C dengan ΔT_coil = 6 K.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi suhu praktis sistem kompresi uap; aplikasi kriogenik di bawah -100 °C berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 9 (multi-tekanan) dan Bab 15 (pemetaan aplikasi). Rujukan: ASHRAE (2022), Bab 1 & 19; Dossat (1991), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memilih kompresor suhu tinggi (high-back-pressure) untuk aplikasi freezer -25 °C sehingga motor kelebihan beban saat suhu ruang masih hangat.</p>
  </details>

  <details>
  <summary><h3>D. Satuan kapasitas pendinginan: kW, TR, dan BTU/h</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan konversi satuan kapasitas pendinginan dan efisiensi sistem yang umum ditemui di katalog manufaktur AC maupun refrigerasi industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi kapasitas pendinginan antar kW, Ton of Refrigeration (TR), dan BTU/h serta membandingkan COP terhadap EER dan kW/TR.</p>
  <h4>Poin bahasan</h4><p>1 TR = 3,517 kW = 12.000 BTU/h; COP = Q_e (kW) / W_in (kW); EER (BTU/(h·W)) = 3,412 × COP; kW/TR = 3,517 / COP.</p>
  <h4>Definisi &amp; notasi</h4><p>kW/TR = 3,517 / COP; EER = 3,412 × COP; Q_e(TR) = Q_e(kW) / 3,517.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu ubah seluruh spesifikasi penawaran vendor ke satuan yang seragam (kW dan COP atau kW/TR) sebelum melakukan perbandingan efisiensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Chiller berkapasitas 150 TR setara dengan Q_e = 150 × 3,517 = 527,55 kW (≈ 1,80 juta BTU/h). Jika konsumsi daya listrik totalnya 105 kW, maka COP = 527,55 / 105 = 5,02, EER = 3,412 × 5,02 = 17,13 BTU/(h·W), dan rasio kW/TR = 105 / 150 = 0,70 kW/TR. Latihan: Konversikan chiller berkapasitas 350 kW dengan COP = 4,6 menjadi satuan TR dan kW/TR.</p>
  <h4>Batas Cakupan</h4><p>Konversi satuan praktis; pengujian sertifikasi standar AHRI 550/590 dirujuk pada Bab 16D.</p>
  <h4>Keterkaitan</h4><p>Dipakai secara konsisten di seluruh perhitungan Bab 2 sampai Bab 18. Rujukan: Whitman dkk. (2016), Bab 1; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan daya listrik input kompresor (kW_e) dengan kapasitas pendinginan evaporator (kW_th/kW_r) pada lembar spesifikasi katalog.</p>
  </details>

  <details>
  <summary><h3>E. Kondisi operasi nominal dan batas keselamatan awal</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan pengaruh suhu ambien tropis Indonesia terhadap tekanan kondensasi dan batasan kerja motor serta oli pelumas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi dampak kenaikan suhu lingkungan luar ruangan terhadap margin tekanan kondensasi dan daya listrik puncak.</p>
  <h4>Poin bahasan</h4><p>Suhu bola kering ambien tropis (32 °C hingga 38 °C); selisih suhu pendekatan kondensor berpendingin udara (10 K hingga 15 K); suhu tekan kompresor (discharge temperature) maksimum (< 115 °C hingga 125 °C).</p>
  <h4>Definisi &amp; notasi</h4><p>T_cond ≈ T_amb + ΔT_cond; margin suhu tekan aman agar oli tidak terkarbonisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan data suhu desain puncak setempat (bukan suhu rata-rata harian) saat memilih kondensor dan kapasitas kompresor di wilayah tropis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Unit kondensor berpendingin udara dengan ΔT_cond = 12 K di kota bersuhu puncak T_amb = 35 °C akan bekerja pada T_cond = 47 °C. Jika katalog vendor mencantumkan kapasitas pada kondisi T_cond = 35 °C (iklim sedang), kapasitas aktual turun dan daya kompresor meningkat nyata. Latihan: Estimasi T_cond aktual jika T_amb = 36 °C dan ΔT_cond = 14 K akibat sirip kondensor agak kotor.</p>
  <h4>Batas Cakupan</h4><p>Batas kondisi lingkungan umum; proteksi tekanan lebih (HPS/LPS) dan kode keselamatan penuh dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Mendasari analisis keseimbangan komponen di Bab 8. Rujukan: Stoecker & Jones (1983), Bab 10; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Membeli unit refrigerasi berdasarkan rating nominal iklim subtropis tanpa faktor koreksi suhu ambien puncak tropis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Diagram p-h dan T-s sebagai Peta Operasi Komponen</h2></summary>

<p><strong>Catatan:</strong> Bab ini memanfaatkan diagram tekanan-entalpi (p-h) dan suhu-entropi (T-s) sebagai alat bantu visual untuk memetakan kondisi operasi komponen di lapangan.</p>

  <details>
  <summary><h3>A. Anatomi kubah jenuh pada diagram tekanan-entalpi (p-h)</h3></summary>

  <p><strong>Catatan:</strong> Mengenali sumbu logaritmik tekanan absolut, sumbu entalpi spesifik, garis cair jenuh, garis uap jenuh, serta zona subcooled, dua-fasa, dan superheated.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan wujud zat dan kualitas uap (x) suatu titik operasi refrigeran pada diagram p-h.</p>
  <h4>Poin bahasan</h4><p>Sumbu vertikal p (kPa atau bar abs skala logaritmik); sumbu horizontal h (kJ/kg); titik kritis; garis kualitas uap konstan x = 0 sampai x = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>h = h_f + x × (h_g - h_f); kualitas uap x = (h - h_f) / (h_g - h_f) [0 ≤ x ≤ 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca nilai tekanan absolut (tekanan ukur ditambah ~101,3 kPa) terlebih dahulu sebelum memplot titik suhu pada sumbu mendatar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tekanan evaporasi konstan, entalpi cair jenuh h_f = 200 kJ/kg dan uap jenuh h_g = 398 kJ/kg. Jika fluida keluar katup ekspansi masuk evaporator dengan h_4 = 259,4 kJ/kg, fraksi flash gas (kualitas uap x) adalah x = (259,4 - 200) / (398 - 200) = 0,30 (30% massa sudah berupa uap saat masuk evaporator). Latihan: Hitung x jika h_4 = 275,2 kJ/kg pada kondisi tekanan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan praktis diagram p-h sebagai peta sistem; penurunan tabel sifat zat murni ada di Buku 61–64.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemetaan empat komponen di Subbab 2B. Rujukan: Dossat (1991), Bab 7; Stoecker & Jones (1983), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai tekanan terukur pada manifold gauge (psig/bar g) langsung ke sumbu tekanan absolut diagram p-h tanpa menambahkan tekanan atmosfer.</p>
  </details>

  <details>
  <summary><h3>B. Memetakan empat komponen utama pada kurva p-h</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan setiap segmen garis siklus (1-2 kompresi, 2-3 kondensasi, 3-4 ekspansi, 4-1 evaporasi) ke fungsi fisik komponen dan besaran kalor/kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca langsung efek refrigerasi, kerja kompresi spesifik, dan beban penolakan panas kondensor sebagai selisih panjang segmen horizontal.</p>
  <h4>Poin bahasan</h4><p>Efek refrigerasi q_e = h_1 - h_4; kerja kompresor spesifik w_c = h_2 - h_1; kalor buangan kondensor q_c = h_2 - h_3; proses isentalpik h_3 = h_4.</p>
  <h4>Definisi &amp; notasi</h4><p>m_dot = Q_e / (h_1 - h_4) [kg/s]; W_c = m_dot × (h_2 - h_1) [kW]; Q_c = Q_e + W_c [kW].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tiga selisih entalpi horizontal (q_e, w_c, q_c) lalu periksa hukum kekekalan energi: q_c harus sama dengan q_e + w_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada satu siklus refrigerasi, h_1 = 400 kJ/kg, h_2 = 438 kJ/kg, dan h_3 = h_4 = 258 kJ/kg. Maka q_e = 142 kJ/kg, w_c = 38 kJ/kg, dan q_c = 180 kJ/kg. Untuk kapasitas Q_e = 71 kW, laju alir refrigeran m_dot = 71 / 142 = 0,50 kg/s, daya kompresor W_c = 19,0 kW, dan COP = 142 / 38 = 3,74. Latihan: Hitung m_dot dan Q_c jika kapasitas evaporator 142 kW.</p>
  <h4>Batas Cakupan</h4><p>Peta perhitungan tingkat sistem untuk seleksi komponen; contoh lengkap R-134a dan eksergi ada di Buku 68.</p>
  <h4>Keterkaitan</h4><p>Digunakan ulang saat membaca superheat/subcooling (Bab 3) dan siklus bertingkat (Bab 9). Rujukan: Dossat (1991), Bab 7; Whitman dkk. (2016), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung beban kondensor Q_c sama besar dengan kapasitas evaporator Q_e tanpa menambahkan kerja kompresor W_c.</p>
  </details>

  <details>
  <summary><h3>C. Garis isotermal, isentropik, dan isentalpik pada p-h</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bentuk garis bantu pada zona uap panas lanjut dan zona dua-fasa agar pembaca tidak salah menafsirkan suhu dan rugi kompresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan garis suhu konstan (vertikal di cair, horizontal di dua-fasa, melengkung curam di uap) dan garis entropi konstan saat mengevaluasi kompresi.</p>
  <h4>Poin bahasan</h4><p>Proses isentropik ideal (s_2s = s_1); proses ekspansi isentalpik (h_4 = h_3); garis volume spesifik v_1 yang menentukan ukuran kompresor.</p>
  <h4>Definisi &amp; notasi</h4><p>COP = q_e / w_c; perbandingan perpindahan panas kondensor dan desuperheating.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat membaca suhu tekan aktual (T_2) di lapangan, plot tekanan p_2 dan suhu T_2 pada zona uap untuk memeriksa seberapa jauh titik aktual menyimpang ke kanan dari garis isentropik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kompresi ideal menghasilkan h_2s = 432 kJ/kg sementara pengukuran suhu/tekanan pipa tekan menunjukkan h_2a = 444 kJ/kg (dari h_1 = 400 kJ/kg), maka efisiensi isentropik kompresor adalah η_s = (432 - 400) / (444 - 400) = 32 / 44 = 0,727 (72,7%). Latihan: Tentukan η_s bila h_2a naik menjadi 448 kJ/kg akibat katup kompresor bocor.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan praktis untuk evaluasi komponen; derivasi analitik sifat gas nyata berada di Buku 62.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke Subbab 5B (efisiensi isentropik kompresor). Rujukan: Stoecker & Jones (1983), Bab 10; Dossat (1991), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap garis suhu konstan pada zona uap panas lanjut tetap mendatar seperti di dalam kubah dua-fasa.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan visual siklus ideal vs aktual pada diagram p-h</h3></summary>

  <p><strong>Catatan:</strong> Memvisualisasikan empat penyimpangan nyata: rugi tekanan evaporator/kondensor, superheat garis hisap, subcooling garis cair, dan kompresi tak isentropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perubahan bentuk segmen p-h dari persegi panjang ideal menjadi poligon miring aktual.</p>
  <h4>Poin bahasan</h4><p>Kemiringan garis 4-1 dan 2-3 ke bawah akibat rugi gesekan pipa; pergeseran titik 1 ke kanan (superheat) dan titik 3 ke kiri (subcooling).</p>
  <h4>Definisi &amp; notasi</h4><p>Δp_evap = p_4 - p_1; Δp_cond = p_2 - p_3; rasio tekanan aktual r_p,act > r_p,ideal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai setiap tambahan rugi tekanan pada loop aktual karena ia langsung mempertinggi jarak vertikal kompresi (kerja kompresor naik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika rugi tekanan suction line sebesar 20 kPa menurunkan tekanan masuk kompresor dari 315 kPa ke 295 kPa, dan rugi tekanan discharge line 35 kPa menaikkan tekanan keluar dari 1.072 kPa ke 1.107 kPa, rasio tekanan naik dari 3,40 menjadi 1.107 / 295 = 3,75 (+10,3%). Latihan: Jelaskan mengapa garis ekspansi 3-4 tetap digambar vertikal lurus (isentalpik) pada pendekatan rekayasa.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi visual; angka perhitungan rugi gesekan pipa Darcy-Weisbach disajikan di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjembatani peta ideal menuju Bab 4 (perpipaan) dan Bab 5 (siklus nyata). Rujukan: Dossat (1991), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggambar siklus aktual tetap lurus mendatar pada garis evaporasi dan kondensasi saat mendiagnosis pipa yang terlalu kecil.</p>
  </details>

  <details>
  <summary><h3>E. Membaca pengaruh subcooling dan superheat pada diagram T-s</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan diagram suhu-entropi (T-s) untuk melihat secara intuitif mengapa selisih suhu kecil antara evaporasi dan kondensasi meningkatkan COP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan luas area di bawah kurva proses pada diagram T-s dengan besarnya kapasitas pendinginan dan kerja kompresi.</p>
  <h4>Poin bahasan</h4><p>Sumbu vertikal T (K); sumbu horizontal s (kJ/(kg·K)); luas di bawah garis 4-1 mewakili kalor evaporasi q_e; luas tertutup siklus mewakili kerja bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan batas atas konseptual (bukan perhitungan ulang penuh): COP meningkat saat T_evap naik atau T_cond turun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan diagram p-h untuk pembacaan cepat entalpi komponen dan diagram T-s untuk menjelaskan efisiensi suhu serta desuperheating.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menaikkan suhu evaporasi sebesar 3 K sambil menjaga T_cond tetap akan memperkecil tinggi vertikal kompresi pada diagram T-s dan memperkecil volume spesifik hisap, sehingga kapasitas kompresor meningkat sementara daya per TR menurun. Latihan: Mengapa panas buangan desuperheating pada puncak kurva T-s bersuhu jauh lebih tinggi dari suhu kondensasi jenuh?</p>
  <h4>Batas Cakupan</h4><p>Alat bantu visual komplementer; analisis ireversibilitas/eksergi mendalam berada di Buku 68.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri bab diagram dan membuka Bab 3 (superheat & subcooling operasional). Rujukan: Stoecker & Jones (1983), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membaca nilai entalpi langsung dari sumbu horizontal diagram T-s.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Superheat, Subcooling, dan Pengaruhnya pada Sistem Nyata</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan pengukuran, pengaturan, dan dampak operasional superheat serta subcooling sebagai dua parameter diagnostik terpenting pada sistem kompresi uap.</p>

  <details>
  <summary><h3>A. Useful superheat evaporator vs non-useful superheat garis hisap</h3></summary>

  <p><strong>Catatan:</strong> Membedakan pemanasan lanjut yang menghasilkan pendinginan ruang (di dalam evaporator) dari pemanasan lanjut parasitik di pipa hisap luar ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai mengapa isolasi pipa hisap yang buruk menurunkan kapasitas efektif dan menaikkan suhu tekan kompresor.</p>
  <h4>Poin bahasan</h4><p>Useful superheat ΔT_sh,evap (terjadi di ujung koil evaporator, menjaga tidak ada liquid slugging); non-useful superheat ΔT_sh,line (terjadi di jalur pipa hisap di ruang hangat).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_sh,tot = T_suction - T_sat(p_suction) = ΔT_sh,evap + ΔT_sh,line.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur suhu dan tekanan baik di keluaran evaporator maupun di port hisap kompresor; jaga isolasi pipa hisap utuh untuk menekan ΔT_sh,line (< 2 hingga 3 K).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tekanan hisap konstan dengan T_sat = -5 °C, suhu keluar evaporator terbaca 0 °C (useful superheat = 5 K), sedangkan suhu masuk kompresor terbaca +11 °C akibat isolasi sobek (non-useful superheat = 11 K). Total superheat di kompresor mencapai 16 K sehingga volume spesifik gas naik dan suhu tekan melonjak. Latihan: Hitung ΔT_sh,tot jika T_sat = 2 °C dan T_suction = 10 °C.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi parameter lapangan; spesifikasi ketebalan isolasi busa elastomer dirujuk ke katalog ASHRAE.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke setelan katup TXV pada Bab 7A. Rujukan: Whitman dkk. (2016), Bab 3; Dossat (1991), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyetel katup ekspansi untuk mengejar superheat total 15 K di kompresor alih-alih 5 hingga 7 K di keluaran evaporator.</p>
  </details>

  <details>
  <summary><h3>B. Subcooling kondensor dan pencegahan flash gas</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keuntungan penurunan suhu cairan di bawah titik jenuh kondensasi sebelum mencapai perangkat ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peningkatan kapasitas pendinginan spesifik akibat penambahan derajat subcooling.</p>
  <h4>Poin bahasan</h4><p>Subcooling ΔT_sc = T_sat(p_cond) - T_liquid; pencegahan penguapan dini (flash gas) di pipa cair akibat penurunan tekanan vertikal atau panas sekitar.</p>
  <h4>Definisi &amp; notasi</h4><p>Δq_e ≈ c_p,liq × ΔT_sc [kJ/kg]; persentase kenaikan kapasitas ≈ (Δq_e / q_e,0) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertahankan subcooling tipikal 4 K hingga 8 K pada sistem komersial berpipa cair sedang untuk memastikan cairan penuh memasuki katup ekspansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cairan refrigeran memiliki c_p,liq = 1,42 kJ/(kg·K) dan efek refrigerasi dasar q_e,0 = 142 kJ/kg. Penambahan subcooling ΔT_sc = 6 K meningkatkan kapasitas spesifik sebesar Δq_e = 1,42 × 6 = 8,52 kJ/kg atau naik 6,0% tanpa menambah laju alir massa kompresor. Latihan: Hitung kenaikan persentase q_e bila subcooling dinaikkan dari 2 K menjadi 8 K pada q_e,0 = 150 kJ/kg dan c_p,liq = 1,35 kJ/(kg·K).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk cairan tunggal di bawah suhu kritis; sistem transkritis CO2 dibahas di Bab 11C.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pencegahan flash gas pipa cair di Bab 4C. Rujukan: Whitman dkk. (2016), Bab 3; Dossat (1991), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengisi refrigeran berlebihan (overcharge) semata-mata untuk menaikkan subcooling hingga membanjiri permukaan kondensor dan memicu tekanan tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Menentukan margin superheat aman 4 K hingga 8 K</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi kompromi antara perlindungan kompresor terhadap liquid floodback dengan pemanfaatan penuh luas perpindahan panas evaporator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan akibat operasional jika superheat disetel terlalu rendah (< 2 K) ataupun terlalu tinggi (> 12 K).</p>
  <h4>Poin bahasan</h4><p>Superheat terlalu rendah: risiko liquid slugging, pencucian oli di bantalan, dan patah katup kompresor; superheat terlalu tinggi: koil evaporator kelaparan (starved), kapasitas turun, suhu tekan naik.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang kerja standar TXV/EXV: 4 K hingga 7 K (untuk kompresor modern berpendingin gas hisap, batas minimum pabrikan wajib diikuti).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuaikan superheat saat beban penuh stabil dan verifikasi tidak ada fluktuasi ekstrem (hunting) ketika beban turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Evaporator ruang dingin memiliki 20% panjang pipa akhir yang digunakan untuk memanaskan lanjut uap pada setelan superheat 12 K. Dengan menyetel ulang TXV ke 5 K, area basah efektif untuk penguapan meningkat sehingga suhu ruang tercapai lebih cepat dan suhu tekan kompresor turun sekitar 8 K. Latihan: Sebutkan dua risiko mekanis jika kompresor beroperasi terus-menerus pada superheat 0 K.</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengaturan operasi sistem; mekanisme pegas internal TXV dibahas ringkas di Bab 7A.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada diagnostik lapangan di Bab 17A. Rujukan: Whitman dkk. (2016), Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan superheat minimum aman kompresor hermetik (berpendingin gas) dengan kompresor terbuka (open-drive).</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan praktis pengaruh superheat pada suhu tekan kompresor</h3></summary>

  <p><strong>Catatan:</strong> Mengestimasi kenaikan suhu uap di sisi keluar kompresor ketika suhu masuk gas hisap meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi risiko panas berlebih (overheating) pada sisi tekan kompresor akibat superheat berlebih.</p>
  <h4>Poin bahasan</h4><p>Hubungan politropik pendekatan: T_2 / T_1 ≈ (p_2 / p_1)^((n-1)/n), dengan suhu wajib dalam Kelvin (K).</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan 1 K pada T_1 menghasilkan kenaikan T_2 lebih besar dari 1 K sebesar faktor (p_2/p_1)^((n-1)/n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan T_1 dan T_2 dihitung dalam Kelvin sebelum mengevaluasi rasio suhu, lalu konversikan kembali ke °C untuk dibandingkan terhadap batas oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rasio tekanan r_p = 5,0 dengan indeks politropik n = 1,18, faktor pengali suhu adalah 5,0^(0,18/1,18) = 1,278. Kenaikan suhu hisap ΔT_1 = 10 K akibat pipa hisap tidak terisolasi akan menaikkan suhu tekan sebesar ΔT_2 ≈ 12,8 K. Pada suhu batas oli 120 °C, selisih ini dapat memicu pemutusan proteksi HPS/suhu. Latihan: Hitung faktor pengali bila r_p = 7,0 dengan n = 1,18.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi politropik gas ideal untuk tren operasional; data eksak suhu tekan diambil dari software katalog kompresor.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pembatasan rasio tekanan satu tingkat di Bab 5D. Rujukan: Stoecker & Jones (1983), Bab 10; Dossat (1991), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rasio suhu menggunakan °C langsung alih-alih Kelvin sehingga hasilnya menyimpang drastis.</p>
  </details>

  <details>
  <summary><h3>E. Prosedur pengukuran superheat dan subcooling di lapangan</h3></summary>

  <p><strong>Catatan:</strong> Menyusun urutan standar pembacaan pressure gauge dan termometer kontak untuk mendapatkan nilai ΔT_sh dan ΔT_sc yang dapat dipercaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melaksanakan protokol pengukuran suhu-tekanan dan mendeteksi galat pembacaan sensor.</p>
  <h4>Poin bahasan</h4><p>Konversi tekanan ukur (gauge) ke tekanan absolut dan suhu jenuh memakai tabel P-T refrigeran; pemasangan probe termometer menempel rapat dengan pasta termal dan isolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_sh = T_pipe,suction - T_sat(p_suction); ΔT_sc = T_sat(p_liquid) - T_pipe,liquid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunggu sistem berjalan tunak minimal 15 hingga 20 menit setelah perubahan beban sebelum mencatat pembacaan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada unit R-134a, tekanan hisap terukur 215 kPa(g) (316 kPa abs, T_sat = 2,1 °C) dan suhu pipa keluar evaporator 7,6 °C sehingga ΔT_sh = 5,5 K. Tekanan cair terukur 1.010 kPa(g) (1.111 kPa abs, T_sat = 43,3 °C) dan suhu pipa cair 38,0 °C sehingga ΔT_sc = 5,3 K (keduanya normal). Latihan: Tentukan kondisi sistem bila ΔT_sh = 16 K dan ΔT_sc = 0,5 K.</p>
  <h4>Batas Cakupan</h4><p>Protokol pengukuran lapangan; tidak membahas kalibrasi elektronik manifold digital.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat diagnostik utama pada Bab 17A dan 17B. Rujukan: Whitman dkk. (2016), Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Mengukur suhu pipa dengan termometer inframerah ke permukaan tembaga mengilap sehingga pembacaan meleset hingga 10 K akibat emisivitas rendah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Kerugian Tekanan dan Pindah Panas pada Perpipaan Refrigeran</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan dampak ukuran pipa, gesekan, perbedaan elevasi, dan sirkulasi oli pelumas terhadap efisiensi dan keandalan siklus kompresi uap.</p>

  <details>
  <summary><h3>A. Rugi tekanan pipa hisap (suction line) dan dampaknya</h3></summary>

  <p><strong>Catatan:</strong> Mengkuantifikasi penalti kapasitas dan daya kompresor akibat kehilangan tekanan di sepanjang pipa hisap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan batas rugi tekanan pipa hisap menjadi penurunan suhu jenuh ekivalen (biasanya dibatasi 1 K).</p>
  <h4>Poin bahasan</h4><p>Aturan desain praktis ASHRAE: rugi tekanan pipa hisap setara ΔT_sat ≤ 1 K (lebih ketat dibanding pipa tekan dan cair) karena kerapatan uap sangat sensitif terhadap penurunan tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Δp_f = f × (L_eq / D) × (ρ × v² / 2) [Pa]; L_eq = L_straight + Σ L_fittings.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel kapasitas pipa berdasarkan satuan penurunan suhu jenuh ekivalen (ΔT_sat = 1 K untuk suction line) dan perhitungkan semua elbow/katup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pipa hisap sepanjang L_eq = 24 m mengalirkan uap R-134a (ρ = 15,2 kg/m³, v = 8,0 m/s, f = 0,020, D = 0,035 m). Rugi gesekannya Δp_f = 0,020 × (24/0,035) × (15,2 × 64 / 2) = 6.670 Pa (6,7 kPa), setara penurunan suhu jenuh sekitar 0,6 K sehingga masih di bawah batas aman 1 K. Latihan: Hitung Δp_f bila diameter pipa diperkecil menjadi D = 0,028 m (v naik menjadi 12,5 m/s).</p>
  <h4>Batas Cakupan</h4><p>Prinsip ukuran pipa refrigeran; detail penyolderan brazing pipa tembaga berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman penyimpangan p-h di Bab 2D. Rujukan: ASHRAE (2022), Bab 1; Dossat (1991), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memperkecil diameter pipa hisap hanya untuk menghemat biaya tembaga sehingga rugi tekanan melampaui 3 K dan menurunkan kapasitas kompresor.</p>
  </details>

  <details>
  <summary><h3>B. Rugi tekanan pipa tekan (discharge line)</h3></summary>

  <p><strong>Catatan:</strong> Membahas perancangan pipa panas dari kompresor menuju kondensor termasuk dampak rugi tekan terhadap daya dan kebisingan pulsasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan rentang kecepatan uap dan batas ΔT_sat pada pipa tekan (umumnya ≤ 1 K hingga 2 K).</p>
  <h4>Poin bahasan</h4><p>Kecepatan uap pipa tekan lebih tinggi dibanding suction line (umumnya 10 hingga 18 m/s) untuk memastikan oli terbawa ke oil separator atau kondensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Kehilangan tekanan tinggi menaikkan beban tekan kompresor tanpa menaikkan kapasitas evaporator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan muffler atau loop getaran (vibration eliminator) bila jarak pendek dari kompresor menimbulkan getaran mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pipa tekan mengalami Δp = 45 kPa pada T_cond = 42 °C sehingga tekanan keluar kompresor naik setara +1,5 K suhu kondensasi. Akibatnya daya listrik kompresor naik sekitar 2% hingga 3% sepanjang jam operasi. Latihan: Mengapa isolasi akustik dan penyangga anti-getar penting dipasang pada pipa tekan panjang?</p>
  <h4>Batas Cakupan</h4><p>Aspek termofluida pipa tekan; perhitungan stres termal ekspansi pipa industri dibahas pada rumpun Konstruksi.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pipa cair di Subbab 4C. Rujukan: ASHRAE (2022), Bab 1; Stoecker & Jones (1983), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Merancang pipa tekan terlalu besar pada beban parsial sehingga kecepatan turun dan oli tertahan tidak sampai ke oil separator.</p>
  </details>

  <details>
  <summary><h3>C. Rugi tekanan pipa cair (liquid line) dan risiko flash gas</h3></summary>

  <p><strong>Catatan:</strong> Menghitung kehilangan tekanan statis akibat elevasi vertikal (riser) ditambah gesekan pipa terhadap margin subcooling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa apakah kenaikan vertikal pipa cair akan memicu pembentukan flash gas sebelum masuk katup ekspansi.</p>
  <h4>Poin bahasan</h4><p>Tekanan hidrostatis vertikal Δp_stat = ρ_liq × g × H; batas total penurunan tekanan Δp_tot = Δp_stat + Δp_f < Δp_subcool.</p>
  <h4>Definisi &amp; notasi</h4><p>Δp_stat = ρ_liq × 9,81 × H [Pa]; sisa margin subcooling ΔT_margin = ΔT_sc - ΔT_loss.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika riser vertikal sangat tinggi (> 10 hingga 15 m), tingkatkan subcooling melalui subcooler mekanis atau SLHX (Bab 12).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cairan R-134a (ρ_liq = 1.138 kg/m³ pada 42 °C) dipompa naik setinggi H = 12 m ke unit evaporator di atap. Penurunan tekanan hidrostatisnya Δp_stat = 1.138 × 9,81 × 12 = 133.965 Pa (134 kPa). Ditambah gesekan 20 kPa (total 154 kPa), suhu jenuh turun sekitar 5,4 K. Jika subcooling kondensor hanya 3 K, cairan akan mendidih menjadi flash gas di depan katup! Latihan: Tentukan subcooling minimum aman agar margin tersisa minimal 2 K.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan flash gas pipa cair; pemilihan pompa cair refrigeran industri dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3B (subcooling) dengan Bab 12 (SLHX/subcooler). Rujukan: ASHRAE (2022), Bab 1; Dossat (1991), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung gesekan pipa horizontal dan melupakan tekanan hidrostatis ketika kondensor berada di lantai dasar sementara evaporator di atap.</p>
  </details>

  <details>
  <summary><h3>D. Kecepatan aliran minimum untuk kembalinya oli pelumas</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana oli pelumas terbawa bersama aliran gas refrigeran dan risiko akumulasi oli di evaporator saat beban parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kecepatan minimum pipa vertikal naik (riser) pada kondisi beban minimum sistem.</p>
  <h4>Poin bahasan</h4><p>Kecepatan minimum tipikal: pipa horizontal (2,5 hingga 4 m/s), pipa vertikal naik (5 hingga 8 m/s tergantung jenis refrigeran dan tekanan).</p>
  <h4>Definisi &amp; notasi</h4><p>v = (4 × m_dot) / (π × D² × ρ_g) [m/s]; verifikasi v pada kondisi beban terendah (turndown), bukan hanya beban 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sistem beban sangat fluktuatif, gunakan konfigurasi double suction riser agar pada beban rendah gas tetap mengalir cepat di pipa kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada beban 100%, pipa vertikal D = 0,041 m (A = 1,32×10⁻³ m²) mengalirkan uap m_dot = 0,18 kg/s (ρ_g = 15 kg/m³) dengan kecepatan v = 0,18 / (1,32e-3 × 15) = 9,09 m/s. Saat beban turun ke 35%, kecepatan jatuh menjadi 3,18 m/s (terlalu lambat untuk mengangkat oli vertikal). Double suction riser wajib dipakai. Latihan: Hitung kecepatan pada beban 50% untuk pipa yang sama.</p>
  <h4>Batas Cakupan</h4><p>Prinsip aliran dua-fasa praktis untuk pengembalian oli; kimia viskositas oli POE/AB dirujuk ke ASHRAE bab pelumasan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perancangan perpipaan di Subbab 4E. Rujukan: ASHRAE (2022), Bab 1 & 7; Dossat (1991), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran pipa berdasarkan beban puncak saja tanpa mengecek kecepatan angkat oli pada beban minimum 25% hingga 40%.</p>
  </details>

  <details>
  <summary><h3>E. Jebakan oli (oil trap) dan kemiringan pipa horizontal</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan aturan praktis tata letak pipa miring searah aliran, P-trap di kaki riser, dan inverted trap pada koneksi evaporator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kesalahan tata letak perpipaan yang menyebabkan kegagalan pelumasan kompresor.</p>
  <h4>Poin bahasan</h4><p>Kemiringan pipa horizontal (minimal 1:200 atau ~0,5% searah aliran gas menuju kompresor/separator); P-trap di dasar setiap riser vertikal dan interval per 6 hingga 9 m tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Inverted trap di atas keluaran evaporator untuk mencegah refrigeran cair mengalir gravitasi ke kompresor saat mati (off-cycle migration).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi gambar isometrik pipa sebelum instalasi: pastikan tidak ada kantong pipa bawah yang tidak memiliki saluran keluar oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah cold storage dengan evaporator di lantai 1 dan kondensing unit di lantai 2 (riser hisap 8 m) dilengkapi satu P-trap di kaki riser dan satu inverted trap di bagian atas sebelum masuk ke header horizontal kompresor. Konfigurasi ini memastikan oli tidak kembali membanjiri evaporator saat unit berhenti. Latihan: Sebutkan akibat jangka panjang bagi kompresor jika P-trap dipasang terlalu besar atau tanpa riser yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Pedoman instalasi perpipaan lapangan; sistem oil separator coalescing industri dijelaskan ringkas pada Bab 15E.</p>
  <h4>Keterkaitan</h4><p>Menutup bab perpipaan dan membuka Bab 5 (siklus nyata vs ideal). Rujukan: Dossat (1991), Bab 14; Whitman dkk. (2016), Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memiringkan pipa hisap berlawanan arah aliran gas sehingga oli menggenang di bagian terendah koil evaporator.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Siklus Kompresi Uap Nyata vs Ideal: Penyimpangan Operasional</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkuantifikasi kehilangan kinerja di dalam kompresor nyata meliputi efisiensi volumetrik, efisiensi isentropik, rasio tekanan batas, dan panas motor.</p>

  <details>
  <summary><h3>A. Rugi tekanan katup hisap dan katup tekan kompresor</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan selisih antara tekanan yang terbaca di port servis luar terhadap tekanan aktual di dalam ruang silinder kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan mengapa penurunan tekanan internal di katup menaikkan rasio tekanan kerja efektif.</p>
  <h4>Poin bahasan</h4><p>Wire drawing (penyempitan aliran melewati pelat katup hisap/tekan); rasio tekanan internal > rasio tekanan eksternal terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>r_p,int = (p_cond + Δp_dv) / (p_evap - Δp_sv) > p_cond / p_evap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungkan selisih ini saat mendiagnosis katup kompresor aus atau terkerak karbon (suhu tekan naik tidak wajar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tekanan eksternal terbaca p_evap = 300 kPa dan p_cond = 1.200 kPa (r_p,ext = 4,00). Jika rugi katup hisap Δp_sv = 25 kPa dan katup tekan Δp_dv = 40 kPa, rasio tekanan internal menjadi r_p,int = 1.240 / 275 = 4,51 (+12,7%). Latihan: Hitung r_p,int bila pelat katup tekan sebagian tersumbat sehingga Δp_dv naik menjadi 80 kPa.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan dampak sistem; metalurgi pelat katup dan pegas kompresor dibahas pada Buku 51.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke efisiensi volumetrik di Subbab 5B. Rujukan: Stoecker & Jones (1983), Bab 11; Dossat (1991), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menilai kondisi internal kompresor semata-mata dari pembacaan manifold gauge luar tanpa memeriksa suhu tekan dan arus motor.</p>
  </details>

  <details>
  <summary><h3>B. Efisiensi volumetrik dan efisiensi isentropik kompresor</h3></summary>

  <p><strong>Catatan:</strong> Membedakan dua ukuran efisiensi utama kompresor: efisiensi volumetrik (kapasitas aliran massa) dan efisiensi isentropik (kebutuhan daya).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju alir massa aktual dari volume langkah kompresor (displacement) dan efisiensi volumetrik.</p>
  <h4>Poin bahasan</h4><p>Efisiensi volumetrik η_v = V_dot,act / V_dot,disp (dipengaruhi volume ruang sisa/clearance c dan rasio tekanan); efisiensi isentropik η_s = (h_2s - h_1) / (h_2a - h_1).</p>
  <h4>Definisi &amp; notasi</h4><p>η_v,c = 1 + c - c × (p_2/p_1)^(1/k); m_dot = (η_v × V_dot,disp) / v_1 [kg/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kedua nilai efisiensi ini dari kurva pabrikan ketika memvalidasi apakah kompresor memenuhi kapasitas desain pada rasio tekanan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kompresor torak memiliki V_dot,disp = 0,020 m³/s, ruang sisa c = 0,04, dan bekerja pada r_p = 5,0 dengan k = 1,18. Efisiensi volumetrik clearance η_v,c = 1 + 0,04 - 0,04 × 5,0^(1/1,18) = 1,04 - 0,156 = 0,884 (88,4%). Jika v_1 = 0,065 m³/kg, maka m_dot = (0,884 × 0,020) / 0,065 = 0,272 kg/s. Latihan: Hitung η_v,c saat r_p meningkat ke 8,0.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi performa tingkat sistem; perancangan mekanik ruang sisa silinder ada di Buku 51.</p>
  <h4>Keterkaitan</h4><p>Mendasari pemilihan batas satu tingkat di Subbab 5D. Rujukan: Stoecker & Jones (1983), Bab 11; Dossat (1991), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap efisiensi volumetrik kompresor bernilai konstan 90% di semua suhu evaporasi dan kondensasi.</p>
  </details>

  <details>
  <summary><h3>C. Dampak panas motor dan rugi non-adiabatik</h3></summary>

  <p><strong>Catatan:</strong> Membedakan jalur panas motor pada kompresor hermetik/semi-hermetik (masuk ke refrigeran) dibanding kompresor terbuka (lepas ke udara ruang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perbedaan beban kondensor antara kompresor hermetik dan kompresor open-drive pada kapasitas pendinginan yang sama.</p>
  <h4>Poin bahasan</h4><p>Pada kompresor hermetik, rugi listrik motor (1 - η_motor) ikut diserap gas hisap sehingga menaikkan suhu masuk kompresi dan beban kondensor.</p>
  <h4>Definisi &amp; notasi</h4><p>W_elec = W_shaft / η_motor; untuk hermetik: Q_cond = Q_evap + W_elec; untuk open-drive: Q_cond ≈ Q_evap + W_shaft.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daya listrik total (W_elec) sebagai beban tambahan kondensor saat memilih ukuran kondensor unit hermetik/semi-hermetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem 100 kW pendinginan menggunakan kompresor hermetik dengan W_shaft = 22 kW dan η_motor = 0,88 sehingga W_elec = 25,0 kW. Beban kondensor yang harus dibuang adalah Q_cond = 100 + 25,0 = 125,0 kW. Pada tipe open-drive, beban kondensor mendekati 122,0 kW (sisa 3 kW memanaskan ruang mesin). Latihan: Hitung beban ventilasi ruang mesin tambahan jika dipakai open-drive 122 kW.</p>
  <h4>Batas Cakupan</h4><p>Neraca energi sistem; desain lilitan motor listrik ada di cabang Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan ventilasi ruang mesin pada Bab 18A. Rujukan: Dossat (1991), Bab 10; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan daya poros katalog alih-alih daya listrik masuk saat menghitung panas buangan kondensor unit hermetik.</p>
  </details>

  <details>
  <summary><h3>D. Batas rasio tekanan kompresi satu tingkat</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan ambang batas rasio tekanan (r_p ≈ 7 hingga 10) di mana efisiensi volumetrik jatuh dan suhu tekan melampaui batas aman oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan kapan sistem satu tingkat harus diganti menjadi sistem dua tingkat (two-stage) atau kaskade.</p>
  <h4>Poin bahasan</h4><p>Batas rasio tekanan tipikal: kompresor torak 1 tingkat ≤ 8 hingga 10; kompresor amonia R-717 lebih ketat karena suhu tekan tinggi (> 130 °C).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika r_p = p_cond / p_evap > 8 (atau ΔT_lift > 60 K), evaluasi konfigurasi dua tingkat dengan r_p,stage ≈ √r_p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa data suhu tekan katalog kompresor untuk refrigeran yang dipilih (khususnya R-717 dan R-32 yang bersuhu tekan tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Freezer R-404A/alternatif bekerja pada T_evap = -35 °C (p = 166 kPa) dan T_cond = 45 °C (p = 2.049 kPa), sehingga r_p = 2.049 / 166 = 12,34 (jauh di atas 8). Bila dibagi dua tingkat pada tekanan antara optimal p_i = √(166 × 2.049) = 583 kPa, rasio tekanan tiap tingkat turun menjadi hanya 3,51. Latihan: Tentukan rasio tekanan per tingkat untuk r_p total = 16,0.</p>
  <h4>Batas Cakupan</h4><p>Kriteria seleksi arsitektur siklus; perhitungan rinci flash tank ada di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung menuju Bab 9 (siklus multi-tekanan). Rujukan: Stoecker & Jones (1983), Bab 10 & 14.</p>
  <h4>Kesalahan umum</h4><p>Memaksa satu kompresor satu tingkat bekerja terus-menerus pada rasio tekanan > 12 hingga oli terbakar dan pelat katup patah.</p>
  </details>

  <details>
  <summary><h3>E. Neraca energi keseluruhan dan COP sistem total</h3></summary>

  <p><strong>Catatan:</strong> Membedakan COP kompresor murni terhadap COP sistem total (system COP) yang mencakup kipas evaporator, kipas kondensor, dan pompa air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung COP sistem total dan mengidentifikasi porsi daya bantu (parasitic load) yang signifikan.</p>
  <h4>Poin bahasan</h4><p>COP_comp = Q_e / W_comp; COP_sys = Q_e / (W_comp + W_fan,evap + W_fan,cond + W_pump).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya total P_tot = W_comp + Σ W_aux; efisiensi nyata gedung harus dinilai dengan COP_sys.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan kedua metrik (COP_comp dan COP_sys) dalam audit energi agar tidak terjadi perbandingan yang menyesatkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Chiller water-cooled berkapasitas 350 kW memakai kompresor 68 kW (COP_comp = 5,15), ditambah pompa air dingin 9 kW, pompa kondensor 8 kW, dan kipas menara pendingin 5 kW (total daya bantu 22 kW). Maka COP_sys = 350 / (68 + 22) = 3,89 (turun 24,5% dari COP kompresor). Latihan: Hitung persentase kenaikan daya bantu jika pompa kondensor naik dari 8 kW ke 14 kW.</p>
  <h4>Batas Cakupan</h4><p>Audit daya tingkat sistem; perhitungan hidrolik pompa dibahas pada cabang Mekanika Fluida.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok dasar siklus dan membuka Bab 6 (penukar kalor sebagai bagian siklus). Rujukan: ASHRAE (2022), Bab 1; Whitman dkk. (2016), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menilai efisiensi pabrik pendingin hanya dari katalog kompresor tanpa menambahkan daya kipas dan pompa sirkulasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Penukar Kalor Sisi Rendah dan Tinggi sebagai Bagian Siklus</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan pemilihan jenis evaporator dan kondensor serta pengaruh selisih suhu pendekatan dan pengotoran terhadap tekanan operasi siklus.</p>

  <details>
  <summary><h3>A. Evaporator ekspansi langsung (DX) vs banjir (flooded)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan arsitektur aliran refrigeran di dalam pipa (DX) versus di luar pipa dalam bejana shell (flooded) pada sistem skala menengah-besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara evaporator DX dan flooded berdasarkan kapasitas, volume muatan refrigeran, dan kebutuhan pemisahan oli.</p>
  <h4>Poin bahasan</h4><p>DX evaporator (aliran dalam pipa, muatan refrigeran kecil, pengembalian oli mudah, butuh superheat 4 hingga 7 K); flooded evaporator (rendam penuh, koefisien panas tinggi, ΔT lebih kecil, muatan refrigeran besar).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan dasar perpindahan panas Q = U × A × LMTD [W].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih DX untuk chiller kecil-menengah (< 300 TR) dan sistem split/komersial; pilih flooded untuk chiller sentrifugal besar dan industri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Chiller sentrifugal 500 TR memakai flooded evaporator dengan pendekatan suhu 1,5 K sehingga T_evap dapat dioperasikan 2 K hingga 3 K lebih tinggi dibanding DX (menghemat daya kompresor sekitar 5% hingga 8%), namun membutuhkan sistem oil skimmer khusus. Latihan: Sebutkan dua keunggulan praktis evaporator DX pada unit toko ritel.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan siklus dan pemilihan sistem; desain mekanis baffle shell-and-tube berada di Buku 52.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke float valve pada Bab 7D dan liquid overfeed pada Bab 13. Rujukan: Stoecker & Jones (1983), Bab 12; Dossat (1991), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih flooded evaporator tanpa mempertimbangkan biaya tambahan volume muatan refrigeran dan risiko pembekuan tabung air.</p>
  </details>

  <details>
  <summary><h3>B. Kondensor berpendingin udara, air, dan evaporatif</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan suhu kondensasi operasional, kebutuhan air, dan konsumsi daya kipas/pompa dari ketiga tipe kondensor utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis kondensor yang sesuai dengan ketersediaan air, iklim lembap tropis, dan kapasitas pendinginan.</p>
  <h4>Poin bahasan</h4><p>Air-cooled (mengacu ke suhu bola kering T_db, T_cond tertinggi); water-cooled + cooling tower (mengacu ke suhu bola basah T_wb, T_cond menengah-rendah); evaporative (gabungan langsung, efisien untuk amonia industri).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan praktis: air-cooled T_cond ≈ T_db + 12 K; water-cooled T_cond ≈ T_wb + 9 K hingga 12 K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada iklim tropis lembap (T_db = 34 °C, T_wb = 27 °C), evaluasi ketersediaan air bersih dan perawatan kerak sebelum memilih water-cooled.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di lokasi bersuhu T_db = 34 °C dan T_wb = 27 °C, kondensor berpendingin udara bekerja sekitar T_cond = 46 °C, sedangkan water-cooled dengan cooling tower bekerja sekitar T_cond = 38 °C (8 K lebih rendah). Selisih 8 K ini menghemat daya kompresor sekitar 18% hingga 22% pada kapasitas besar. Latihan: Mengapa air-cooled tetap dominan untuk AC rumah dan toko kecil di bawah 50 TR?</p>
  <h4>Batas Cakupan</h4><p>Seleksi jenis kondensor pada siklus; desain kimia pengolahan air cooling tower berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke suhu pendekatan di Subbab 6C. Rujukan: Stoecker & Jones (1983), Bab 13; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memilih water-cooled condenser tanpa menganggarkan perawatan water treatment untuk mencegah lumut dan kerak kalsium karbonat.</p>
  </details>

  <details>
  <summary><h3>C. Suhu pendekatan (approach temperature) dan TD</h3></summary>

  <p><strong>Catatan:</strong> Mengkuantifikasi hubungan antara luas permukaan penukar kalor, selisih suhu fluida, dan efisiensi energi siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan approach temperature untuk menilai kinerja awal evaporator maupun kondensor chiller.</p>
  <h4>Poin bahasan</h4><p>Approach temperature kondensor = T_cond - T_water,out (khas 1,5 K hingga 3,5 K pada shell-and-tube bersih); approach evaporator = T_water,out - T_evap (khas 1,5 K hingga 3,0 K).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_app,cond = T_cond - T_cw,out; nilai yang membesar > 5 K merupakan sinyal kuat terjadinya fouling atau gas non-kondensabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat approach temperature saat komisioning sebagai patokan (baseline) pemantauan perawatan sepanjang umur pembangkit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Chiller water-cooled menghasilkan air kondensor keluar T_cw,out = 35,0 °C dengan suhu jenuh kondensasi T_cond = 37,5 °C (approach = 2,5 K, bersih). Setelah satu tahun tanpa pencucian tabung, T_cond naik ke 41,2 °C pada T_cw,out yang sama (approach = 6,2 K), menandakan kerak berat. Latihan: Tentukan apakah evaporator bermasalah jika T_chw,out = 7,0 °C dan T_evap = 1,2 °C (baseline 2,0 K).</p>
  <h4>Batas Cakupan</h4><p>Indikator kinerja operasional; perhitungan LMTD koreksi aliran silang dibahas pada rumpun Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam diagnostik fouling pada Bab 17B. Rujukan: Whitman dkk. (2016), Bab 22; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Hanya memantau suhu air keluar kondensor tanpa membandingkannya dengan suhu jenuh tekanan kondensasi.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh fouling permukaan pipa terhadap tekanan kondensasi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan dampak penurunan koefisien perpindahan panas U akibat debu sirip (udara) atau kerak air terhadap daya listrik kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peningkatan kebutuhan luas atau suhu kondensasi akibat nilai tahanan fouling tertentu.</p>
  <h4>Poin bahasan</h4><p>1/U_dirty = 1/U_clean + R_f [m²·K/W]; kenaikan T_cond ≈ (ΔU / U) × ΔT_m.</p>
  <h4>Definisi &amp; notasi</h4><p>Penalti daya listrik kasar: setiap kenaikan T_cond sebesar 1 K menaikkan daya kompresor sekitar 2% hingga 3%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwalkan pencucian sirip kondensor (coil cleaning) dan tube brushing sebelum puncak musim panas agar approach tetap rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kondensor chiller 150 TR mengalami kenaikan T_cond sebesar 4 K akibat kerak lumpur. Dengan penalti daya 2,5% per K, daya kompresor melonjak sekitar 10%. Jika daya awal 100 kW selama 4.000 jam/tahun, pemborosan energi mencapai 40.000 kWh/tahun. Latihan: Hitung pemborosan kWh/tahun bila T_cond naik 3 K pada kompresor 80 kW yang beroperasi 3.500 jam/tahun.</p>
  <h4>Batas Cakupan</h4><p>Dampak pengotoran pada operasi siklus; kimia bahan pembersih kerak tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan strategi efisiensi di Bab 16E. Rujukan: Stoecker & Jones (1983), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menunggu sampai alarm High Pressure Cutout (HPS) berbunyi baru membersihkan sirip kondensor yang sudah tersumbat.</p>
  </details>

  <details>
  <summary><h3>E. Pengendalian tekanan kepala (head pressure control)</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan mengapa tekanan kondensasi tidak boleh jatuh terlalu rendah (saat malam dingin atau hujan deras) agar katup ekspansi tetap bekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode pengendalian kecepatan kipas kondensor (fan cycling/VSD) atau flooding valve.</p>
  <h4>Poin bahasan</h4><p>Katup ekspansi membutuhkan perbedaan tekanan minimum (Δp = p_cond - p_evap) agar laju alir refrigeran tetap terpenuhi saat kapasitas evaporator penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas minimum Δp katup ekspansi umumnya menjaga T_cond ≥ 25 °C hingga 30 °C pada sistem lama (lebih rendah jika memakai EXV modern).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan VSD pada kipas kondensor untuk menurunkan tekanan secara lembut tanpa fluktuasi tajam dibanding sistem on-off bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Unit kondensor atap beroperasi pada malam hari bersuhu 18 °C sehingga T_cond jatuh ke 22 °C. Perbedaan tekanan melewati TXV berkurang drastis sehingga aliran refrigeran ke evaporator tercekik dan suhu superheat melonjak. Dengan mengatur VSD kipas agar menjaga T_cond minimum 30 °C, tekanan kerja tetap stabil. Latihan: Mengapa EXV elektronik memungkinkan T_cond turun lebih rendah dibanding TXV mekanis?</p>
  <h4>Batas Cakupan</h4><p>Kontrol tekanan kondensasi sistem; skema pengkabelan VSD berada di cabang Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menutup bab penukar kalor dan membuka Bab 7 (perangkat ekspansi). Rujukan: Dossat (1991), Bab 13; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan seluruh kipas kondensor tetap berputar penuh 100% pada kondisi malam dingin hingga katup ekspansi kehilangan gaya dorong.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Perangkat Ekspansi dan Keseimbangan Laju Aliran</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan empat perangkat ekspansi utama sebagai pengatur aliran massa refrigeran sekaligus pemisah tekanan tinggi-rendah di dalam siklus.</p>

  <details>
  <summary><h3>A. Katup ekspansi termostatik (TXV) dan sensing bulb</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keseimbangan tiga gaya pada diafragma TXV (tekanan bulb, tekanan evaporator/equalizer, dan gaya pegas superheat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan harus menggunakan TXV internal equalizer versus external equalizer.</p>
  <h4>Poin bahasan</h4><p>P_bulb = P_evap + P_spring; jika rugi tekanan evaporator Δp_evap > 20 kPa (≈ 1 K hingga 2 K), wajib memakai external equalizer agar tidak tercekik.</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi posisi sensing bulb: jam 4 atau jam 8 pada pipa hisap horizontal bersih, terisolasi rapat dari udara luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio beban saat memilih kapasitas TXV; katup yang terlalu besar (oversized) akan memicu osilasi buka-tutup (hunting).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Evaporator memiliki rugi tekanan internal 45 kPa. Bila dipakai TXV internal equalizer, tekanan di bawah diafragma terbaca 45 kPa lebih tinggi dari keluaran evaporator sehingga katup menutup terlalu rapat dan superheat membengkak hingga 12 K. Dengan external equalizer, tekanan diambil tepat di keluaran evaporator sehingga superheat stabil di 5 K. Latihan: Di mana titik pemasangan pipa external equalizer relatif terhadap sensing bulb?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi dan pemilihan TXV; pembuatan pegas/diafragma internal berada di Buku 52.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan kontrol superheat Bab 3C. Rujukan: Dossat (1991), Bab 11; Whitman dkk. (2016), Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensing bulb pada bagian bawah (jam 6) pipa hisap sehingga bacaan terganggu oleh genangan oli dingin.</p>
  </details>

  <details>
  <summary><h3>B. Katup ekspansi elektronik (EXV) dan kendali superheat dinamis</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan respons motor stepper/PWM EXV yang dikontrol mikrokontroler terhadap keterbatasan mekanis TXV pada beban bervariasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan EXV dalam operasi floating head pressure dan penyesuaian cepat beban parsial.</p>
  <h4>Poin bahasan</h4><p>Sensor tekanan dan sensor suhu elektronik di keluaran evaporator; algoritma PID untuk mengatur bukaan orifice EXV secara kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>EXV mampu mempertahankan kestabilan aliran bahkan pada Δp rendah (T_cond turun hingga 20 °C saat malam hari).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih EXV pada sistem chiller berkecepatan variabel (inverter/VSD) dan supermarket modern guna menghemat energi sepanjang tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada chiller VSD yang bebannya turun dari 100% ke 30% dengan penurunan tekanan kondensor, TXV mekanis kehilangan kestabilan dan berosilasi. EXV membaca sinyal superheat digital secara langsung dan menutup bukaan orifice proporsional sehingga superheat tetap 4 K dengan COP optimal. Latihan: Sebutkan satu risiko gangguan listrik pada EXV dibanding TXV yang bekerja mekanis mandiri.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan fungsi EXV pada siklus; pemrograman mikrokontroler PID ada di cabang Kendali.</p>
  <h4>Keterkaitan</h4><p>Mendukung efisiensi musiman di Bab 16D. Rujukan: Whitman dkk. (2016), Bab 21; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengganti TXV dengan EXV tanpa mengatur waktu tunda penutupan (pump-down) saat listrik padam mendadak.</p>
  </details>

  <details>
  <summary><h3>C. Pipa kapiler dan batas keseimbangan beban tetap</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan prinsip hambatan gesekan tetap pada pipa kapiler berdiameter 0,6 hingga 2,5 mm untuk unit domestik kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa pipa kapiler sangat sensitif terhadap perubahan suhu lingkungan dan jumlah muatan refrigeran.</p>
  <h4>Poin bahasan</h4><p>Pipa kapiler tidak memiliki bagian bergerak; menyeimbangkan tekanan otomatis saat kompresor mati (equalizing pressure) sehingga kompresor hanya butuh torsi awal rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas aliran bergantung pada diameter dalam d, panjang L, dan derajat subcooling masuk (Δp tetap menghasilkan aliran tetap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pipa kapiler hanya untuk sistem bermuatan pabrik tetap (sealed unit < 5 kW hingga 10 kW) seperti kulkas dan AC window/split kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kulkas rumah tangga menggunakan pipa kapiler sepanjang 2,5 m yang disolder menempel ke pipa hisap (berfungsi sebagai mini-SLHX). Jika teknisi mengisi refrigeran berlebih atau suhu dapur melonjak drastis, aliran tidak dapat menyesuaikan diri secara aktif sehingga risiko liquid floodback meningkat. Latihan: Sebutkan dua keunggulan pipa kapiler dibanding TXV untuk produksi massal lemari es.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi pipa kapiler pada siklus; grafik penentuan panjang kapiler ASHRAE dibahas sebagai referensi.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke aplikasi domestik Bab 15A. Rujukan: Stoecker & Jones (1983), Bab 14; Dossat (1991), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memotong atau memperpendek pipa kapiler unit kulkas sembarangan sehingga tekanan evaporasi naik dan suhu ruang beku tidak pernah tercapai.</p>
  </details>

  <details>
  <summary><h3>D. Float valve untuk evaporator banjir (flooded)</h3></summary>

  <p><strong>Catatan:</strong> Membedakan mekanisme kendali level cairan (low-side float dan high-side float) dibanding kendali superheat pada TXV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis float valve yang sesuai dengan konfigurasi akumulator atau bejana penerima cairan.</p>
  <h4>Poin bahasan</h4><p>Low-side float (menjaga tinggi permukaan cairan konstan di dalam flooded evaporator/surge drum); high-side float (mengalirkan seluruh cairan dari kondensor ke evaporator begitu terbentuk).</p>
  <h4>Definisi &amp; notasi</h4><p>Kestabilan level cairan memastikan seluruh berkas pipa terendam tanpa membawa tetesan cairan masuk ke garis hisap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan low-side float pada sistem multi-evaporator banjir atau liquid overfeed industri dengan tangki surge drum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada chiller sentrifugal berkapasitas 600 TR dengan flooded evaporator, bola pelampung level mengatur pembukaan katup pengumpan cairan agar tinggi cairan selalu menutup 100% tabung air dingin sambil menjaga ruang pemisah uap di bagian atas bejana. Latihan: Mengapa sistem high-side float mewajibkan jumlah muatan refrigeran yang sangat tepat (critical charge)?</p>
  <h4>Batas Cakupan</h4><p>Pemetaan kontrol level siklus; spesifikasi aktuator level magnetik industri dibahas sekilas.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar sistem liquid overfeed Bab 13. Rujukan: Dossat (1991), Bab 11; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memakai TXV pengukur superheat untuk mengendalikan evaporator banjir yang sebenarnya keluar dalam kondisi uap jenuh (superheat 0 K).</p>
  </details>

  <details>
  <summary><h3>E. Fenomena hunting dan dampak pemilihan ukuran katup</h3></summary>

  <p><strong>Catatan:</strong> Mendiagnosis osilasi siklik aliran refrigeran akibat katup ekspansi terlalu besar (oversized) atau keterlambatan termal sensing bulb.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi penyebab hunting dari grafik tekanan hisap dan suhu superheat serta langkah perbaikannya.</p>
  <h4>Poin bahasan</h4><p>Hunting: bukaan katup berayun terus-menerus antara terlalu lebar (liquid slugging) dan terlalu sempit (starved coil).</p>
  <h4>Definisi &amp; notasi</h4><p>Periode osilasi tipikal beberapa detik hingga 2 menit; dapat diamati melalui fluktuasi jarum gauge hisap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih katup ekspansi pada kisaran 75% hingga 90% kapasitas beban puncak desain agar tidak jauh kebesaran saat beban turun ke 50%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah ruang pendingin 10 kW dipasangi TXV berkapasitas 20 kW dengan alasan agar lebih awet. Akibatnya pada beban normal, katup terus membuka-menutup ekstrem setiap 30 detik (superheat berayun dari 1 K ke 14 K). Mengganti orifice TXV ke ukuran nominal 10 kW menghilangkan osilasi seketika. Latihan: Mengapa isolasi sensing bulb yang terlepas dapat memperburuk hunting?</p>
  <h4>Batas Cakupan</h4><p>Diagnostik operasional perangkat ekspansi; analisis kestabilan Laplace kendali berada di cabang Kendali.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke Bab 17C (diagnostik katup ekspansi). Rujukan: Dossat (1991), Bab 11; Whitman dkk. (2016), Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Sengaja memilih kapasitas katup ekspansi dua kali lipat dari beban evaporator dengan asumsi akan mempermudah pendinginan cepat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Keseimbangan Sistem (Component Balancing) dan Titik Operasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan interaksi dinamis antara kompresor, kondensor, dan evaporator dalam menentukan satu titik kesetimbangan kapasitas dan suhu operasi sistem.</p>

  <details>
  <summary><h3>A. Kurva kapasitas kompresor terhadap T_evap dan T_cond</h3></summary>

  <p><strong>Catatan:</strong> Membaca pola karakteristik kompresor: kapasitas naik tajam bila T_evap naik atau T_cond turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kapasitas pendinginan dan daya poros kompresor sebagai fungsi suhu jenuh.</p>
  <h4>Poin bahasan</h4><p>Kompresor bersifat volumetric machine: penurunan densitas uap pada T_evap rendah memangkas laju alir massa dan kapasitas pendinginan.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_comp = f(T_evap, T_cond); kemiringan kurva Q_comp positif terhadap T_evap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan minimal tiga titik T_cond (misal 35 °C, 45 °C, 50 °C) saat memplot grafik keseimbangan sistem untuk memperhitungkan cuaca ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kompresor tertentu pada T_cond = 40 °C menghasilkan kapasitas 22 kW pada T_evap = -5 °C, namun meningkat menjadi 31 kW pada T_evap = +5 °C (+41%). Sebaliknya, bila T_cond naik ke 50 °C pada T_evap = -5 °C, kapasitas turun menjadi 18 kW. Latihan: Jelaskan secara fisik mengapa daya kompresor justru dapat naik sesaat saat suhu evaporasi naik dari -25 °C ke -10 °C (pull-down load).</p>
  <h4>Batas Cakupan</h4><p>Analisis pemetaan kurva; tidak mencakup pemodelan numerik internal silinder.</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk titik potong grafis di Subbab 8C. Rujukan: Stoecker & Jones (1983), Bab 14; ASHRAE (2022), Bab 43.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitas pendinginan kompresor adalah angka tetap yang tidak berubah ketika suhu ruang dingin berubah.</p>
  </details>

  <details>
  <summary><h3>B. Kurva beban evaporator dan kondensor</h3></summary>

  <p><strong>Catatan:</strong> Memplot hubungan kapasitas perpindahan panas koil terhadap selisih suhu udara/air dengan suhu jenuh refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun kurva lurus pendekatan kapasitas evaporator Q_evap = UA_e × (T_air - T_evap) dan kurva penolakan panas kondensor.</p>
  <h4>Poin bahasan</h4><p>Kapasitas kondensor Q_cond = UA_c × (T_cond - T_amb); semakin jauh T_evap dari suhu ruang, semakin besar kapasitas evaporator.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_evap memiliki kemiringan negatif terhadap T_evap, berlawanan dengan kurva kompresor yang positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kurva gabungan kompresor-kondensor terlebih dahulu sebelum memotongkannya dengan kurva evaporator untuk memperoleh titik operasi sistem lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Koil evaporator dengan konduktansi efektif UA_e = 2,5 kW/K bekerja pada ruang bersuhu T_air = 2 °C. Pada T_evap = -6 °C, kapasitasnya 2,5 × 8 = 20,0 kW; pada T_evap = -10 °C, kapasitasnya naik menjadi 2,5 × 12 = 30,0 kW. Latihan: Hitung kapasitas koil kondensor bila UA_c = 4,0 kW/K, T_amb = 35 °C, dan T_cond = 45 °C.</p>
  <h4>Batas Cakupan</h4><p>Model linier untuk analisis keseimbangan konseptual; perancangan geometri sirip koil berada di Buku 52.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung dalam Subbab 8C. Rujukan: Stoecker & Jones (1983), Bab 14; Dossat (1991), Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan konduktansi UA koil ketika uap air mulai membeku menjadi bunga es tebal di permukaan sirip.</p>
  </details>

  <details>
  <summary><h3>C. Penentuan titik kesetimbangan grafis kapasitas sistem</h3></summary>

  <p><strong>Catatan:</strong> Menentukan suhu evaporasi aktual, kapasitas pendinginan stabil, dan daya kompresor dari perpotongan kurva komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan perpotongan dua kurva komponen secara grafis maupun aljabar sederhana.</p>
  <h4>Poin bahasan</h4><p>Titik keseimbangan memenuhi Q_comp(T_evap, T_cond) = Q_evap(T_evap) dan Q_cond(T_cond) = Q_comp + W_comp.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi aljabar linier: a_1 + b_1·T_evap = UA_e·(T_air - T_evap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kesesuaian titik potong dengan kelembapan relatif ruang (RH): ΔT koil terlalu besar membuat produk segar kehilangan berat karena dehidrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kurva kompresor pada T_cond = 45 °C didekati oleh Q_comp = 28 + 1,0·T_evap (kW, T_evap dalam °C) dan kurva evaporator Q_evap = 2,0·(4 - T_evap) = 8 - 2,0·T_evap. Titik potong terjadi saat 28 + T_evap = 8 - 2·T_evap → 3·T_evap = -20 → T_evap = -6,67 °C dengan kapasitas seimbang Q = 21,33 kW. Latihan: Hitung titik potong baru jika T_air turun dari 4 °C ke 0 °C.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan linier untuk pemahaman balancing; proyek besar memakai software simulasi vendor.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis pergeseran cuaca di Subbab 8D. Rujukan: Stoecker & Jones (1983), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kompresor 30 kW dengan evaporator 15 kW dan mengharapkan sistem menghasilkan pendinginan 30 kW.</p>
  </details>

  <details>
  <summary><h3>D. Pergeseran titik operasi akibat kenaikan suhu udara luar</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis efek berantai ketika suhu ambien luar naik: T_cond naik, kapasitas kompresor turun, T_evap naik tipis, dan daya listrik melonjak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi perubahan suhu ruang dingin saat gelombang panas siang hari melampaui suhu desain.</p>
  <h4>Poin bahasan</h4><p>Penurunan kapasitas kompresor pada T_cond tinggi memaksa sistem beroperasi lebih lama (runtime meningkat hingga 100%) atau suhu ruang mulai merangkak naik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran garis Q_comp ke bawah akibat kenaikan T_cond menghasilkan titik potong baru dengan Q lebih kecil dan T_evap sedikit lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan margin desain kondensor memadai untuk menahan kenaikan suhu ambien puncak tanpa memutus operasi melalui alarm HPS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sistem keseimbangan 8C (Q = 21,3 kW pada T_amb = 35 °C), kenaikan suhu luar ke 42 °C menurunkan kapasitas kompresor menjadi sekitar 17,5 kW. Bila beban ruang tetap 19 kW, suhu ruang dingin perlahan naik sampai beban atau suhu malam kembali turun. Latihan: Mengapa memperbesar ukuran kondensor dapat menstabilkan daya kompresor saat cuaca panas?</p>
  <h4>Batas Cakupan</h4><p>Analisis respons tunak pergeseran ambien; dinamika transien pull-down tidak dimodelkan.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke efisiensi musiman di Bab 16D. Rujukan: Stoecker & Jones (1983), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan kebocoran refrigeran saat suhu ruang naik di siang hari terik padahal kondensor kekurangan kapasitas.</p>
  </details>

  <details>
  <summary><h3>E. Dampak ketidakseimbangan komponen (oversizing vs undersizing)</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi akibat teknis pemasangan kompresor terlalu besar (short cycling) atau kondensor terlalu kecil (high head pressure).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar konsekuensi mekanis dan konsumsi energi dari masing-masing ketidakseimbangan komponen.</p>
  <h4>Poin bahasan</h4><p>Oversized compressor: siklus hidup-mati terlalu sering (short cycling), merusak kontaktor/motor, kelembapan ruang tinggi; undersized condenser: tekanan tinggi kronis, usia oli pendek.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas aman start kompresor hermetik menengah biasanya maksimal 4 hingga 6 kali start per jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan kapasitas evaporator sedikit di atas kapasitas kompresor pada kondisi desain agar ΔT koil kecil dan kelembapan ruang tetap terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ruang pendingin buah berkapasitas beban 10 kW yang dipasangi kompresor 20 kW tanpa VSD akan mendinginkan terlalu cepat pada T_evap sangat rendah (membuat buah kering) lalu mati dan menyala 10 kali per jam. Penambahan unloader atau pemilihan kompresor tepat ukuran 11 kW menyelesaikan kedua masalah tersebut. Latihan: Sebutkan dampak teknis jika evaporator terlalu kecil dibanding kompresor.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi dampak pemilihan ukuran; strategi modulasi beban dibahas di Bab 16A–B.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok dasar siklus tunggal dan membuka Bab 9 (siklus multi-tekanan). Rujukan: Dossat (1991), Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan faktor keamanan berlebih (+50% sampai +100%) pada ukuran kompresor tanpa memperhitungkan konsekuensi short cycling.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Siklus Multi-Tekanan dengan Flash Gas Removal (Intercooling)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas konfigurasi siklus dua tingkat (two-stage) untuk aplikasi suhu rendah guna menekan rasio tekanan, suhu tekan, dan kerja kompresi total.</p>

  <details>
  <summary><h3>A. Alasan teknis penggunaan kompresi dua tingkat</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keuntungan pembagian satu loncatan rasio tekanan besar menjadi dua loncatan kecil melalui tahap rendah (LP) dan tinggi (HP).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan rasio tekanan, efisiensi volumetrik, dan suhu tekan antara sistem satu tingkat dan dua tingkat.</p>
  <h4>Poin bahasan</h4><p>Kompresor tingkat rendah (booster/LP) menaikkan p_evap ke tekanan antara p_i; kompresor tingkat tinggi (HP) menaikkan p_i ke p_cond.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tekanan tiap tingkat optimal ≈ √(p_cond / p_evap); menghemat kerja listrik dan menjaga suhu tekan tetap rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertimbangkan arsitektur dua tingkat ketika T_evap < -25 °C pada suhu kondensasi tropis > 40 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Freezer -35 °C (p_evap = 166 kPa) pada T_cond = 45 °C (p_cond = 2.049 kPa) memiliki r_p = 12,34. Memakai satu tingkat menghasilkan efisiensi volumetrik rendah dan suhu tekan tinggi. Dengan dua tingkat pada p_i = 583 kPa, masing-masing tingkat hanya menghadapi r_p = 3,51 sehingga efisiensi sistem meningkat signifikan. Latihan: Sebutkan dua jenis refrigeran yang paling diuntungkan oleh pendinginan antara (intercooling).</p>
  <h4>Batas Cakupan</h4><p>Konsep pemetaan komponen dua tingkat; analisis entropi/eksergi siklus dua tingkat lengkap dirujuk ke Buku 68.</p>
  <h4>Keterkaitan</h4><p>Meneruskan batas rasio tekanan dari Bab 5D. Rujukan: Stoecker & Jones (1983), Bab 14; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kompresor HP dan LP yang sama persis ukuran langkahnya (displacement) padahal volume spesifik gas LP jauh lebih besar.</p>
  </details>

  <details>
  <summary><h3>B. Pemisahan flash gas menggunakan flash tank tertutup</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan fungsi flash tank dalam membuang uap hasil ekspansi tahap pertama agar tidak membebani evaporator dan kompresor tingkat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi uap flash gas dan pengurangan laju alir massa di kompresor tingkat rendah.</p>
  <h4>Poin bahasan</h4><p>Ekspansi tahap 1 dari p_cond ke p_i menghasilkan campuran cair-uap; uap (flash gas) langsung disedot kompresor HP, sedangkan cairan jenuh dialirkan lewat ekspansi tahap 2 ke evaporator.</p>
  <h4>Definisi &amp; notasi</h4><p>m_LP = (1 - x_i) × m_HP; x_i = (h_3 - h_f,i) / (h_g,i - h_f,i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pengurangan daya akibat penghindaran kompresi uap flash gas dari tekanan evaporasi terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cairan refrigeran keluar kondensor memiliki h_3 = 265 kJ/kg. Pada tekanan antara p_i, diketahui h_f,i = 205 kJ/kg dan h_g,i = 405 kJ/kg. Fraksi flash gas x_i = (265 - 205) / (405 - 205) = 0,30 (30%). Artinya hanya 70% massa yang masuk evaporator dan kompresor LP, memangkas beban kompresor LP secara langsung. Latihan: Hitung m_LP jika laju alir kompresor HP adalah m_HP = 1,20 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Neraca massa praktis flash tank; kontrol level float valve merujuk ke Bab 7D.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pendinginan uap antara di Subbab 9C. Rujukan: Stoecker & Jones (1983), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira flash gas yang dibuang dari flash tank adalah refrigeran yang terbuang ke udara luar, padahal tetap disirkulasikan lewat kompresor HP.</p>
  </details>

  <details>
  <summary><h3>C. Open intercooler versus closed intercooler (subcooler)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan pendinginan langsung uap tekan LP melalui gelembung cairan jenuh (open) versus koil terendam (closed).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis intercooler sesuai jenis refrigeran (misal open untuk amonia R-717, closed untuk halokarbon guna menjaga tekanan cairan).</p>
  <h4>Poin bahasan</h4><p>Open flash intercooler: cairan menuju evaporator berada pada tekanan p_i (risiko tekanan kurang untuk tinggi vertikal); closed intercooler: cairan menuju evaporator tetap bertekanan p_cond sambil didinginkan mendekati T_i.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada closed intercooler, suhu cairan keluar biasanya T_liq,out ≈ T_sat(p_i) + 5 K hingga 8 K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan closed shell-and-coil intercooler bila evaporator berada jauh atau di lantai lebih tinggi dari ruang mesin sehingga butuh dorongan tekanan penuh p_cond.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada gudang dingin amonia bertingkat dengan tinggi pipa 12 m, open intercooler pada tekanan antara rendah membuat cairan kesulitan mengatasi tekanan hidrostatis menuju TXV. Closed intercooler mempertahankan tekanan cairan p_cond penuh sekaligus mendinginkannya hingga mendekati suhu intercooler. Latihan: Sebutkan satu keuntungan perpindahan panas dari open flash intercooler dibanding closed intercooler.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan konfigurasi tangki intercooler; detail pengelasan bejana tekan ASME berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman subcooling di Bab 3B dan pipa cair Bab 4C. Rujukan: Stoecker & Jones (1983), Bab 14; ASHRAE (2022), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai open intercooler tanpa memeriksa apakah sisa tekanan (p_i - p_evap) cukup untuk mendorong cairan melewati TXV ke evaporator.</p>
  </details>

  <details>
  <summary><h3>D. Penentuan tekanan antara (intermediate pressure) optimal</h3></summary>

  <p><strong>Catatan:</strong> Menentukan tekanan p_i yang meminimalkan total kerja kompresi menggunakan kaidah rata-rata geometrik dan faktor koreksi praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai p_i optimal awal dan memeriksa apakah rasio tekanan kedua tingkat seimbang.</p>
  <h4>Poin bahasan</h4><p>Rumus rata-rata geometrik: p_i = √(p_evap × p_cond); koreksi suhu mutlak bila terdapat intercooling dan pemisahan flash gas.</p>
  <h4>Definisi &amp; notasi</h4><p>p_i,opt ≈ √(p_evap × p_cond) [satuan tekanan absolut sama: kPa atau bar abs].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih kompresor LP dan HP standar katalog yang paling mendekati titik p_i optimal; deviasi ±10% biasanya hanya memengaruhi COP kurang dari 1%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sistem dengan p_evap = 120 kPa abs dan p_cond = 1.440 kPa abs, tekanan antara geometriknya p_i = √(120 × 1.440) = √172.800 = 415,7 kPa abs. Rasio tekanan tingkat LP = 415,7/120 = 3,46 dan tingkat HP = 1.440/415,7 = 3,46 (seimbang sempurna). Latihan: Hitung p_i dan rasio tekanan tiap tingkat jika p_evap = 100 kPa dan p_cond = 1.600 kPa abs.</p>
  <h4>Batas Cakupan</h4><p>Estimasi tekanan antara untuk perancangan sistem; optimasi numerik eksak memakai simulasi siklus.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perbandingan ukuran kompresor di Subbab 9E. Rujukan: Stoecker & Jones (1983), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetik (p_evap + p_cond)/2 sebagai tekanan antara sehingga kerja tingkat HP jauh terlalu kecil dan LP terbebani berat.</p>
  </details>

  <details>
  <summary><h3>E. Penurunan suhu tekan dan pemilihan rasio kompresor LP/HP</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan peran desuperheating antara terhadap penurunan suhu tekan akhir dan keawetan katup serta oli pelumas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan perbandingan laju alir volume (displacement) antara kompresor tingkat rendah dan tingkat tinggi.</p>
  <h4>Poin bahasan</h4><p>Pendinginan gas keluar LP sebelum masuk HP menurunkan suhu tekan tingkat HP secara drastis dan memperkecil volume spesifik hisap HP.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio volume langkah (V_dot,LP / V_dot,HP) biasanya berkisar 2,5:1 hingga 4,0:1 tergantung suhu evaporasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan proteksi oli antar tingkat (oil equalizer atau separator per tingkat) terpasang agar oli tidak menumpuk di salah satu sisi kompresor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam sistem dua tingkat dengan p_evap = 166 kPa (v_1 = 0,120 m³/kg, m_LP = 0,35 kg/s) dan p_i = 583 kPa (v_i = 0,036 m³/kg, m_HP = 0,50 kg/s), aliran volume LP adalah 0,042 m³/s sedangkan HP hanya 0,018 m³/s. Rasio volume kompresor LP:HP adalah 2,33:1. Latihan: Mengapa kompresor booster LP sering dipasangi pemanas karter (crankcase heater) saat siaga?</p>
  <h4>Batas Cakupan</h4><p>Konsep pemetaan kapasitas kompresor dua tingkat; tidak membahas pelumasan internal screw.</p>
  <h4>Keterkaitan</h4><p>Menutup bab dua tingkat dan membuka Bab 10 (siklus multi-evaporator). Rujukan: Stoecker & Jones (1983), Bab 14; Dossat (1991), Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melupakan perbedaan besar volume spesifik antara gas hisap LP dan HP saat memesan pasangan kompresor dua tingkat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Siklus Multi-Evaporator untuk Kebutuhan Suhu Beragam</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas konfigurasi beberapa evaporator yang bekerja pada suhu berbeda dengan satu mesin atau rak kompresor bersama.</p>

  <details>
  <summary><h3>A. Aplikasi toko ritel dan gudang dingin multi-zona</h3></summary>

  <p><strong>Catatan:</strong> Memetakan skema praktis melayani ruang chiller (+2 °C), ruang sayur (+8 °C), dan ruang beku (-20 °C) secara terpusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara sistem unit independen (self-contained) versus sistem terpusat multi-evaporator.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan beban suhu sejenis ke dalam satu header hisap (suction group); keunggulan perawatan terpusat dan diversitas beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas total rak kompresor Q_tot = f_div × Σ Q_evap,i, dengan f_div faktor diversitas (0,85 hingga 1,0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari menggabungkan beban bersuhu sangat rendah (-25 °C) dan tinggi (+10 °C) pada satu kompresor tunggal tanpa pemisah tekanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Supermarket kecil memiliki 3 kabinet minuman (+4 °C, masing-masing 4 kW) dan 1 ruang daging (+1 °C, 8 kW). Total beban 20 kW digabung ke satu rak kompresor medium-temperature dengan faktor diversitas 0,90 sehingga kapasitas kompresor terpilih 18 kW. Latihan: Sebutkan satu kelemahan operasional jika semua kabinet bergantung pada satu kompresor tunggal tanpa cadangan.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan aplikasi multi-zona; arsitektur rak paralel lengkap dibahas pada Bab 15E.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke penggunaan katup EPR di Subbab 10B. Rujukan: Stoecker & Jones (1983), Bab 14; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memasang satu kompresor terpusat tanpa katup pengatur tekanan sehingga ruang sayur (+8 °C) ikut membeku menjadi 0 °C.</p>
  </details>

  <details>
  <summary><h3>B. Satu kompresor multi-evaporator dengan katup EPR</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan prinsip kerja Evaporator Pressure Regulator (EPR) yang menjaga tekanan tetap lebih tinggi pada koil suhu sedang saat terhubung ke header rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek penurunan tekanan akibat throttling EPR dan konsekuensinya terhadap COP sistem.</p>
  <h4>Poin bahasan</h4><p>Katup EPR dipasang di garis hisap keluar evaporator bersuhu lebih tinggi; kompresor harus berjalan pada tekanan evaporator terendah (p_low).</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi efisiensi throttling EPR: seluruh massa dari evaporator tinggi ikut dikompresi dari tekanan rendah p_low.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan EPR hanya ketika porsi beban bersuhu tinggi relatif kecil atau selisih suhu antar zona tidak terlalu besar (< 10 K hingga 12 K).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah ruang buah (+8 °C, T_evap = +2 °C, p = 315 kPa) digabung dengan ruang daging (0 °C, T_evap = -6 °C, p = 234 kPa) pada satu kompresor. Katup EPR mencekik tekanan uap ruang buah dari 315 kPa turun ke 234 kPa. Kerugian energi timbul karena uap ruang buah harus dikompresi ulang dari 234 kPa. Latihan: Mengapa evaporator bersuhu lebih tinggi tidak memerlukan EPR?</p>
  <h4>Batas Cakupan</h4><p>Pemetaan fungsi EPR pada siklus; kalibrasi pegas internal katup dibahas di manual pabrikan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke alternatif lebih efisien yaitu booster dua tingkat di Subbab 10C. Rujukan: Dossat (1991), Bab 13 & 17; Stoecker & Jones (1983), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup EPR di pipa keluar evaporator bersuhu paling rendah sehingga justru menghambat pendinginan zona kritis tersebut.</p>
  </details>

  <details>
  <summary><h3>C. Konfigurasi booster dua tingkat dengan beban suhu sedang dan rendah</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan integrasi evaporator suhu sedang langsung pada jalur tekanan antara (p_i) tanpa throttling EPR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju alir massa kompresor HP yang harus menampung uap LP, flash gas, dan uap evaporator suhu sedang.</p>
  <h4>Poin bahasan</h4><p>Kompresor booster (LP) melayani beban suhu rendah (LT); kompresor tingkat tinggi (HP) menyedot gas keluar LP ditambah uap beban suhu sedang (MT).</p>
  <h4>Definisi &amp; notasi</h4><p>m_HP = m_LP + m_MT + m_flash; tidak ada rugi throttling EPR pada beban suhu sedang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan skema ini pada cold storage besar atau pabrik makanan beku yang memiliki beban chiller dan freezer sama-sama besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik pengolahan ikan memiliki beban freezer 0,40 kg/s pada tahap LP, beban chiller 0,55 kg/s pada tekanan antara p_i, dan flash gas 0,25 kg/s. Kompresor tingkat tinggi HP wajib dipilih untuk melayani total laju alir massa m_HP = 0,40 + 0,55 + 0,25 = 1,20 kg/s. Latihan: Berapa penghematan relatif dibanding memaksa beban chiller 0,55 kg/s masuk dari tahap LP?</p>
  <h4>Batas Cakupan</h4><p>Neraca massa siklus booster; analisis eksergi rinci dirujuk ke Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9 (dua tingkat) dengan multi-zona Bab 10. Rujukan: Stoecker & Jones (1983), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan kontribusi uap evaporator suhu sedang (m_MT) saat menentukan ukuran kompresor HP.</p>
  </details>

  <details>
  <summary><h3>D. Pencegahan aliran balik refrigeran menggunakan check valve</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan risiko migrasi dan kondensasi balik uap hangat menuju evaporator dingin saat kompresor berhenti atau defrost.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan check valve di garis hisap evaporator suhu terendah untuk mencegah tekanan tinggi merusak operasi.</p>
  <h4>Poin bahasan</h4><p>Ketika dua evaporator berbagi header hisap, refrigeran cair dapat berpindah ke koil paling dingin karena tekanan uap jenuhnya paling rendah (migrasi off-cycle).</p>
  <h4>Definisi &amp; notasi</h4><p>Check valve wajib dipasang setelah evaporator suhu rendah (atau bersama solenoid liquid line dalam sistem pump-down).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kebocoran dudukan check valve secara berkala agar cairan tidak merembes perlahan saat sistem mati malam hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rak dua evaporator (chiller 0 °C dan freezer -20 °C), jika solenoid cairan mati tetapi tidak ada check valve pada jalur hisap freezer, uap hangat dari chiller dapat mengalir masuk ke evaporator freezer dan mengembun menjadi cairan penuh yang menyebabkan liquid slugging saat start-up pagi. Latihan: Mengapa sistem otomatis pump-down membantu mencegah masalah ini?</p>
  <h4>Batas Cakupan</h4><p>Tata letak katup pengaman aliran pada sistem multi-evaporator.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke keselamatan start-up di Bab 17D. Rujukan: Dossat (1991), Bab 17; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tekanan di kedua evaporator otomatis sama saat unit mati tanpa adanya katup penutup.</p>
  </details>

  <details>
  <summary><h3>E. Pembagian kapasitas dan kestabilan pengembalian oli</h3></summary>

  <p><strong>Catatan:</strong> Membahas strategi kontrol pengembalian oli pada rak kompresor multi-evaporator dengan cabang pipa panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi oil separator, oil reservoir, dan oil level regulator pada sistem paralel multi-evaporator.</p>
  <h4>Poin bahasan</h4><p>Distribusi oli tidak merata jika satu kompresor menyedot lebih banyak oli dari header; sistem aktif (oil separator + float regulator) menjaga level oli tiap kompresor.</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan laju pengembalian oli ≥ laju carryover oli (umumnya < 0,5% hingga 1% massa refrigeran).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari pemipaan paralel tanpa header penyama tekanan (equalizer line) jika memakai kompresor ganda ukuran sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rak tiga kompresor paralel dengan beban siang-malam yang sangat berubah, oli cenderung berkumpul di kompresor yang paling jarang menyala atau yang letaknya di ujung header. Pemasangan oil separator sentral dengan reservoir dan regulator oli mekanis di masing-masing crankcase memastikan ketiganya aman. Latihan: Sebutkan risiko yang terjadi jika satu dari tiga kompresor kekurangan oli lebih dari 15 menit.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan oli sistem multi-evaporator; kimia oli POE dibahas pada Buku 50.</p>
  <h4>Keterkaitan</h4><p>Menutup bab multi-evaporator dan membuka Bab 11 (kaskade & transkritis). Rujukan: ASHRAE (2022), Bab 1 & 7.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan tiga kompresor berbeda ukuran secara paralel hanya dengan pipa penyama karter tanpa sistem manajemen oli aktif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Sistem Kaskade dan Pengenalan Siklus Transkritis</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan arsitektur dua siklus independen pada suhu sangat rendah (kaskade) serta mengenalkan siklus CO2 transkritis di iklim tropis.</p>

  <details>
  <summary><h3>A. Pemetaan dua siklus terpisah melalui cascade heat exchanger</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan penggabungan siklus suhu tinggi (HT) dan suhu rendah (LT) dengan dua refrigeran berbeda melalui satu penukar kalor bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung hubungan beban antara evaporator HT dan kondensor LT pada sistem kaskade.</p>
  <h4>Poin bahasan</h4><p>Cascade heat exchanger berfungsi ganda: sebagai kondensor bagi siklus LT sekaligus evaporator bagi siklus HT; kedua fluida tidak pernah bercampur.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_evap,HT = Q_cond,LT = Q_evap,LT + W_comp,LT; m_HT / m_LT = (q_c,LT) / (q_e,HT).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan refrigeran bertekanan rendah/sedang pada siklus HT (misal R-717/R-134a) dan refrigeran bertekanan tinggi/titik didih rendah pada siklus LT (misal R-744/CO2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Freezer blast suhu -45 °C memakai sistem kaskade CO2 (LT) dan R-134a (HT). Beban evaporator LT adalah Q_e,LT = 100 kW dengan kerja kompresor LT sebesar W_LT = 35 kW. Maka beban panas yang wajib diserap oleh evaporator siklus HT adalah Q_e,HT = 100 + 35 = 135 kW. Latihan: Hitung laju alir massa refrigeran HT jika efek refrigerasi siklus HT adalah 150 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan energi dan komponen sistem kaskade; analisis entropi dan eksergi kaskade suhu rendah mendalam ada di Buku 68.</p>
  <h4>Keterkaitan</h4><p>Melengkapi alternatif suhu rendah terhadap Bab 9. Rujukan: Stoecker & Jones (1983), Bab 14; ASHRAE (2022), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira kedua refrigeran dalam sistem kaskade dicampur bersama di dalam satu bejana ekspansi.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan suhu pendekatan (overlap) pada penukar kaskade</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis pengaruh selisih suhu antara T_cond,LT dan T_evap,HT terhadap COP keseluruhan sistem kaskade.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan nilai overlap yang optimal secara teknis-ekonomis (biasanya 3 K hingga 5 K).</p>
  <h4>Poin bahasan</h4><p>Temperature overlap ΔT_ov = T_cond,LT - T_evap,HT; semakin kecil ΔT_ov, semakin tinggi COP tetapi semakin besar dan mahal luas penukar kaskade.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_casc = U × A_casc × ΔT_ov [kW].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan penukar kalor pelat (brazed plate heat exchanger) untuk memperkecil ΔT_ov tanpa memperbesar volume fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila T_evap,HT = -10 °C dan T_cond,LT = -6 °C, nilai overlap-nya adalah ΔT_ov = 4 K. Untuk beban Q_casc = 135 kW dengan koefisien U = 2,5 kW/(m²·K), luas penukar kalor yang dibutuhkan A_casc = 135 / (2,5 × 4) = 13,5 m². Jika ΔT_ov ditekan menjadi 2 K, luas melonjak dua kali lipat menjadi 27,0 m². Latihan: Hitung COP penalti kasar jika ΔT_ov membesar dari 4 K ke 8 K akibat fouling oli.</p>
  <h4>Batas Cakupan</h4><p>Trade-off termal penukar kaskade; spesifikasi mekanik ketebalan pelat berada di Buku 52.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pengenalan CO2 transkritis di Subbab 11C. Rujukan: Stoecker & Jones (1983), Bab 14; ASHRAE (2022), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih suhu overlap 15 K pada penukar kaskade yang memusnahkan seluruh keunggulan efisiensi sistem dua siklus.</p>
  </details>

  <details>
  <summary><h3>C. Pengenalan siklus CO2 (R-744) transkritis dan gas cooler</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa refrigeran CO2 bekerja di atas titik kritisnya (31,0 °C; 73,8 bar) pada iklim hangat sehingga kondensor digantikan gas cooler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan proses kondensasi isotermal di bawah titik kritis dengan pendinginan gas sensibel isobarik pada gas cooler.</p>
  <h4>Poin bahasan</h4><p>Titik kritis CO2: T_crit = 31,0 °C, p_crit = 73,8 bar abs; pada suhu ambien > 25 °C tidak ada perubahan fasa cair di sisi tekanan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>COP transkritis sangat peka terhadap pasangan tekanan gas cooler (p_gc) dan suhu keluar gas cooler (T_gc,out); terdapat tekanan p_gc optimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pipa dan bejana sisi tekan tinggi CO2 dirancang untuk tekanan kerja 90 hingga 120 bar (baja tahan karat atau tembaga berdinding tebal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada supermarket yang menggunakan CO2 transkritis di suhu luar 34 °C, uap bertekanan tinggi 90 bar didinginkan dari 100 °C ke 36 °C di dalam gas cooler tanpa mengembun menjadi cair, lalu diekspansi melewati katup pengatur tekanan tinggi (HPV) ke flash tank pada sekitar 36 bar. Latihan: Sebutkan dua keunggulan keamanan CO2 dibanding refrigeran amonia di ruang publik.</p>
  <h4>Batas Cakupan</h4><p>Pengantar tingkat konsep; sifat lingkungan ODP/GWP CO2 dibahas lengkap pada Buku 50.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan evaluasi iklim tropis pada Subbab 11D. Rujukan: ASHRAE (2022), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasang manifold gauge dan pipa tembaga lunak AC biasa pada sistem CO2 transkritis bertekanan 90 bar.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh suhu ambien tropis pada kinerja transkritis</h3></summary>

  <p><strong>Catatan:</strong> Membahas penurunan efisiensi siklus CO2 transkritis pada suhu ambien > 32 °C serta solusi mitigasi (subcooling mekanis, ejektor, parallel compression).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa sistem transkritis murni membutuhkan tambahan pendinginan di daerah tropis seperti Indonesia.</p>
  <h4>Poin bahasan</h4><p>Parallel compression (menarik flash gas langsung dari flash tank), mechanical subcooling (siklus kecil di hilir gas cooler), dan adiabatic gas cooler (semprot air).</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu keluar gas cooler yang turun 2 K hingga 4 K dapat mendongkrak COP transkritis secara signifikan di iklim panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kinerja musiman tahunan (bukan hanya COP puncak siang) saat menilai sistem CO2 booster di wilayah tropis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di kota tropis bersuhu siang 35 °C, sistem CO2 transkritis standar mengalami peningkatan fraksi flash gas yang besar sehingga daya kompresor melonjak. Penambahan unit parallel compression atau subcooler mekanis menurunkan suhu masuk katup ekspansi ke ~26 °C sehingga COP mendekati sistem HFC konvensional. Latihan: Mengapa CO2 tetap sangat efisien bila digunakan pada mode subkritis di sisi LT sistem kaskade?</p>
  <h4>Batas Cakupan</h4><p>Konsep adaptasi iklim tropis; desain hidrodinamika nosel ejektor berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke batas pemilihan di Subbab 11E. Rujukan: ASHRAE (2022), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengadopsi mentah-mentah desain CO2 transkritis negara Eropa utara untuk wilayah pantai tropis bersuhu 36 °C tanpa mekanisme subcooling.</p>
  </details>

  <details>
  <summary><h3>E. Batas pemilihan: dua tingkat satu refrigeran vs kaskade</h3></summary>

  <p><strong>Catatan:</strong> Menyusun kriteria objektif kapan harus memilih dua tingkat (Bab 9) dibanding kaskade dua refrigeran (Bab 11).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan konfigurasi terbaik untuk proyek pendinginan suhu -30 °C, -45 °C, dan -60 °C.</p>
  <h4>Poin bahasan</h4><p>Dua tingkat satu refrigeran cocok untuk -25 °C hingga -40 °C; kaskade unggul di bawah -40 °C hingga -70 °C karena tekanan hisap LT tetap positif (> 1 atm).</p>
  <h4>Definisi &amp; notasi</h4><p>Hindari tekanan vakum (< 101 kPa abs) di sisi hisap untuk mencegah kebocoran udara dan uap air masuk ke dalam sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketersediaan suku cadang dan kesiapan teknisi lokal sebelum memutuskan sistem kaskade bertekanan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk cold storage beku -25 °C di Indonesia, dua tingkat amonia atau alternatif rendah-GWP jauh lebih sederhana dan hemat biaya. Namun untuk blast freezer tuna suhu -60 °C, sistem kaskade mutlak diperlukan agar sisi hisap LT tidak berada pada vakum dalam. Latihan: Pilih arsitektur paling tepat untuk ruang simpan es krim (-22 °C) versus ruang simpan vaksin ultra-rendah (-70 °C).</p>
  <h4>Batas Cakupan</h4><p>Matriks keputusan suhu rendah; tidak mencakup siklus kriogenik gas helium/nitrogen di bawah -100 °C.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok suhu rendah dan membuka Bab 12 (SLHX & economizer). Rujukan: Stoecker & Jones (1983), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memaksa sistem dua tingkat refrigeran tunggal bekerja hingga -65 °C di mana volume spesifik uap menjadi terlalu raksasa dan tekanan hisap vakum.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Liquid-Suction Heat Exchanger (SLHX) dan Economizer</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas modifikasi internal siklus satu tingkat untuk meningkatkan subcooling dan menekan kerugian flash gas melalui pertukaran panas internal.</p>

  <details>
  <summary><h3>A. Prinsip kerja Liquid-Suction Heat Exchanger (SLHX)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan transfer panas dari cairan hangat keluar kondensor menuju uap dingin keluar evaporator di dalam satu unit penukar kalor internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis neraca energi SLHX dan menghitung kenaikan suhu uap hisap akibat penurunan suhu cairan.</p>
  <h4>Poin bahasan</h4><p>Subcooling cairan menambah efek refrigerasi q_e sekaligus menghilangkan flash gas; di sisi lain, pemanasan uap hisap menaikkan suhu masuk kompresor (v_1 naik).</p>
  <h4>Definisi &amp; notasi</h4><p>m_dot × c_p,liq × (T_3 - T_3') = m_dot × c_p,vap × (T_1' - T_1) [kW].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan SLHX ketika rasio c_p,liq / c_p,vap dan sifat refrigeran menghasilkan kenaikan COP positif bersih (misal beberapa HFC/HFO tertentu).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada SLHX, cairan (c_p,liq = 1,40 kJ/(kg·K)) didinginkan sebesar 8 K sehingga melepas panas 11,2 kJ/kg. Bila uap hisap memiliki c_p,vap = 0,90 kJ/(kg·K), suhu uap hisap akan naik sebesar ΔT_1 = 11,2 / 0,90 = 12,4 K. Latihan: Hitung kenaikan kapasitas pendinginan spesifik q_e akibat subcooling tambahan 8 K tersebut.</p>
  <h4>Batas Cakupan</h4><p>Analisis pemetaan SLHX pada siklus; desain fisik tube-in-tube ada di Buku 52.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke trade-off suhu tekan pada Subbab 12B. Rujukan: Dossat (1991), Bab 7; Stoecker & Jones (1983), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang SLHX pada sistem amonia (R-717) sehingga suhu tekan kompresor melonjak terlalu tinggi melampaui batas oli.</p>
  </details>

  <details>
  <summary><h3>B. Trade-off kenaikan subcooling vs kenaikan suhu tekan kompresor</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi dua efek berlawanan SLHX: manfaat q_e lebih besar versus penalti kerja kompresi akibat volume spesifik gas lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan apakah SLHX menaikkan COP atau justru hanya berfungsi mencegah flash gas dan liquid floodback.</p>
  <h4>Poin bahasan</h4><p>Pada sebagian refrigeran, kenaikan q_e sedikit lebih besar dari kenaikan w_c (COP naik 1% hingga 3%); pada refrigeran lain (seperti R-717), suhu tekan yang meroket membuat SLHX merugikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi perubahan COP: ΔCOP = COP_SLHX - COP_std.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa batas maksimum suhu tekan kompresor (discharge temperature) sebelum menyetujui pemasangan SLHX di iklim tropis panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem R-134a tanpa SLHX bekerja dengan q_e = 142 kJ/kg dan w_c = 38 kJ/kg (COP = 3,74). Dengan SLHX ringan (ΔT_sc = 6 K), q_e naik menjadi 150,5 kJ/kg (+6,0%) sementara w_c naik menjadi 39,8 kJ/kg (+4,7%), menghasilkan COP = 3,78 (+1,1%). Latihan: Mengapa manfaat utama SLHX pada pipa kapiler kulkas sering kali bukan hanya COP melainkan perlindungan liquid floodback?</p>
  <h4>Batas Cakupan</h4><p>Evaluasi termodinamika praktis modifikasi siklus.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke Subbab 12E (kriteria seleksi berdasarkan refrigeran). Rujukan: Dossat (1991), Bab 7; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim SLHX selalu meningkatkan COP pada setiap jenis refrigeran tanpa menghitung penalti kenaikan suhu tekan.</p>
  </details>

  <details>
  <summary><h3>C. Economizer injection pada kompresor screw dan scroll</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan prinsip penyuntikan uap tekanan menengah dari flash tank/subcooler langsung ke port tengah (economizer port) kompresor screw atau scroll.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan keuntungan kapasitas pendinginan sistem economizer terhadap siklus satu tingkat biasa.</p>
  <h4>Poin bahasan</h4><p>Kompresor screw/scroll dengan port economizer dapat menerima uap flash gas di tengah proses kompresi sehingga meniru manfaat siklus dua tingkat dalam satu casing.</p>
  <h4>Definisi &amp; notasi</h4><p>Meningkatkan kapasitas pendinginan evaporator hingga 15% hingga 25% pada aplikasi suhu rendah dengan kenaikan daya lebih kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan economizer tipe pelat (brazed plate subcooler) bila menginginkan sistem kompak dan mempertahankan tekanan penuh cairan ke TXV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Chiller/freezer screw -25 °C dilengkapi economizer port. Cairan utama didinginkan dari 42 °C ke 10 °C dengan menguapkan sebagian kecil refrigeran ke port economizer. Efek refrigerasi evaporator melonjak sekitar 22%, menghasilkan COP naik sekitar 8% hingga 12% dibanding tanpa economizer. Latihan: Sebutkan satu keuntungan economizer port dibanding memasang dua kompresor terpisah.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan sistem economizer; konstruksi alur rotor screw dibahas di Buku 51.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9 (flash gas) dengan kompresor tunggal modern. Rujukan: ASHRAE (2022), Bab 1; Stoecker & Jones (1983), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan port economizer tanpa katup solenoid penutup saat beban turun ekstrem sehingga menurunkan kestabilan tekanan tengah.</p>
  </details>

  <details>
  <summary><h3>D. Pencegahan flash gas pada instalasi gedung bertingkat</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan SLHX atau dedicated subcooler di ruang mesin lantai bawah untuk memberi margin subcooling ekstra pada riser vertikal tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penurunan suhu cairan yang diperlukan agar riser pipa cair 30 m tetap bebas gelembung uap.</p>
  <h4>Poin bahasan</h4><p>Kerugian hidrostatis Δp_stat = ρ_liq × g × H pada gedung tinggi dapat menghabiskan seluruh subcooling alami kondensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Target ΔT_sc,exit ≥ ΔT_loss,riser + margin aman 3 K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertimbangkan penempatan kondensor di atap atau pemasangan pompa/subcooler bila tinggi riser melebihi 25 m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Riser pipa cair vertikal 25 m dengan refrigeran ρ_liq = 1.140 kg/m³ menimbulkan kehilangan tekanan statis 279,6 kPa (setara penurunan suhu jenuh sekitar 8,5 K). Dengan memasang subcooler 10 K di ruang mesin bawah, cairan tiba di atap masih memiliki subcooling bersih sekitar 1,5 K hingga 2 K. Latihan: Apa dampak visual pada sight glass jika subcooler mati?</p>
  <h4>Batas Cakupan</h4><p>Solusi perpipaan gedung tinggi; aspek struktur beban atap dibahas di cabang Sipil.</p>
  <h4>Keterkaitan</h4><p>Mengatasi masalah riser dari Bab 4C. Rujukan: ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perhitungan tekanan hidrostatis pipa cair saat merancang sistem VRF atau split untuk gedung bertingkat tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi kelayakan SLHX berdasarkan jenis refrigeran</h3></summary>

  <p><strong>Catatan:</strong> Menyusun panduan praktis refrigeran mana yang cocok atau tidak cocok menggunakan SLHX berdasarkan indeks politropik dan suhu tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan penggunaan SLHX dengan melihat sifat panas jenis uap dan batas suhu tekan pabrikan.</p>
  <h4>Poin bahasan</h4><p>Refrigeran tinggi c_p,vap (beberapa HFC/HFO): umumnya menguntungkan; refrigeran rendah c_p,vap dan tinggi γ (amonia R-717): umumnya dihindari untuk mencegah overheat tekan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria praktis: lakukan cek software seleksi kompresor untuk memastikan T_discharge < 115 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu verifikasi klaim kenaikan efisiensi SLHX pada kondisi beban penuh musim panas, bukan hanya kondisi uji standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada instalasi pendingin toko daging memakai R-134a, SLHX membantu menjaga superheat aman dan menaikkan COP sekitar 1% hingga 2%. Sebaliknya, pada gudang dingin amonia R-717 bersuhu kondensasi 40 °C, suhu tekan sudah cukup tinggi (~110 °C) sehingga SLHX tidak dipasang. Latihan: Sebutkan dua parameter uji lapangan yang membuktikan SLHX sedang bekerja efektif.</p>
  <h4>Batas Cakupan</h4><p>Panduan aplikasi praktis; tabel properti lengkap refrigeran ada di Buku 50.</p>
  <h4>Keterkaitan</h4><p>Menutup bab SLHX dan membuka Bab 13 (liquid overfeed industri). Rujukan: Dossat (1991), Bab 7; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyalin desain SLHX dari sistem R-134a langsung ke sistem amonia tanpa mengecek lonjakan suhu tekan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Sistem Liquid Overfeed (Pompa Refrigeran) Industri</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas arsitektur sirkulasi paksa refrigeran cair berlebih menggunakan pompa menuju banyak evaporator industri berskala besar.</p>

  <details>
  <summary><h3>A. Perbedaan sirkulasi paksa pompa vs ekspansi langsung DX</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan cara penyuplaian cairan ke evaporator pada sistem DX (superheat > 0) terhadap sistem liquid overfeed (seluruh pipa basah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa sistem liquid overfeed menghilangkan kebutuhan superheat di tiap evaporator dan menaikkan perpindahan panas.</p>
  <h4>Poin bahasan</h4><p>Pada sistem DX, refrigeran menguap tuntas (x = 1) di ujung koil; pada overfeed, cairan dipompa berlebih sehingga keluar evaporator sebagai campuran basah (x ≈ 0,25 hingga 0,50).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio sirkulasi n = m_dot,pump / m_dot,evap (biasanya 2 hingga 5); tidak ada risiko starved coil di cabang terjauh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih overfeed untuk cold storage besar, pabrik es, dan pemrosesan makanan dengan banyak evaporator amonia atau CO2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah cold storage berkapasitas 500 kW dengan 12 unit evaporator akan membutuhkan perawatan TXV rumit jika memakai DX. Dengan sistem pompa overfeed rasio n = 4, seluruh 12 koil terbasahi sempurna sehingga kapasitas per luas pipa meningkat 15% hingga 25% dan pencairan bunga es lebih mudah. Latihan: Di mana letak pemisahan cairan dari uap sebelum kembali ke kompresor pada sistem overfeed?</p>
  <h4>Batas Cakupan</h4><p>Pemetaan siklus industri; desain pompa hermetik refrigeran berada di rumpun Pompa dan Turbin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan terhadap evaporator DX di Bab 6A. Rujukan: ASHRAE (2022), Bab 1; Stoecker & Jones (1983), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap refrigeran basah keluar evaporator overfeed langsung disedot kompresor tanpa melalui bejana pemisah (low-pressure receiver).</p>
  </details>

  <details>
  <summary><h3>B. Rasio sirkulasi (recirculation ratio n = 2 hingga 5)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung laju alir pompa refrigeran berdasarkan beban pendinginan total dan rasio sirkulasi yang dipilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapasitas debit volumetrik pompa (L/menit atau m³/s) dan mencegah rasio terlalu besar yang memboroskan daya pompa.</p>
  <h4>Poin bahasan</h4><p>Rasio sirkulasi n = massa cairan dipompa / massa cairan menguap; nilai khas: 3 hingga 4 untuk amonia top-feed/bottom-feed, 2 hingga 3 untuk CO2.</p>
  <h4>Definisi &amp; notasi</h4><p>m_pump = n × Q_e / (h_g - h_f); V_dot,pump = m_pump / ρ_liq [m³/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih rasio n moderat: di atas 5 daya pompa dan rugi tekanan pipa balik dua-fasa naik pesat tanpa peningkatan panas yang berarti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem overfeed amonia (h_fg = 1.350 kJ/kg, ρ_liq = 670 kg/m³ pada -25 °C) berkapasitas Q_e = 675 kW memakai rasio sirkulasi n = 4. Laju uap m_evap = 675 / 1.350 = 0,50 kg/s sehingga laju pompa m_pump = 4 × 0,50 = 2,00 kg/s. Debit volumetrik pompa V_dot = 2,00 / 670 = 0,00299 m³/s (179 L/menit). Latihan: Hitung debit pompa bila rasio n diturunkan menjadi 3.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan debit sirkulasi pompa; pemilihan kurva head-NPSH detail mengikuti katalog pompa.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke ukuran surge drum pada Subbab 13C. Rujukan: ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan laju alir penguapan m_evap (n = 1) untuk memesan pompa refrigeran sehingga 75% koil kekurangan cairan.</p>
  </details>

  <details>
  <summary><h3>C. Pemisahan cairan-uap pada surge drum (low-pressure receiver)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan fungsi utama bejana vertikal/horizontal surge drum sebagai penampung cairan, penyedia NPSH pompa, dan pemisah tetesan cairan sebelum kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan kriteria kecepatan uap pemisah (vapor velocity) dan volume cadangan cairan di dalam bejana.</p>
  <h4>Poin bahasan</h4><p>Kecepatan uap naik di dalam bejana harus dijaga cukup rendah agar tetesan cairan jatuh kembali ke bawah akibat gravitasi dan tidak terbawa ke kompresor.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi ruang uap pemisah minimal 0,5 hingga 1,0 m di atas permukaan cairan maksimum; volume cairan mencakup cadangan drain saat defrost.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pipa isap pompa memiliki kepala cairan statis (submergence head) minimal 1,2 hingga 1,5 m guna mencegah kavitasi pompa refrigeran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada low-pressure receiver berkapasitas 500 kW dengan laju uap kembali 0,37 kg/s (ρ_g = 1,2 kg/m³, V_dot = 0,31 m³/s), batas kecepatan uap vertikal 0,6 m/s membutuhkan luas penampang uap minimal A = 0,31 / 0,6 = 0,52 m² (diameter sekitar 0,82 m). Latihan: Apa akibat berbahaya bagi pompa refrigeran jika level cairan di dalam surge drum jatuh terlalu rendah?</p>
  <h4>Batas Cakupan</h4><p>Konsep pemetaan bejana pemisah; perhitungan ketebalan pelat baja bejana tekan ASME berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi float valve di Bab 7D. Rujukan: ASHRAE (2022), Bab 1 & 3.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan pompa refrigeran sejajar atau lebih tinggi dari level cairan minimum di receiver sehingga pompa cepat kavitasi dan rusak.</p>
  </details>

  <details>
  <summary><h3>D. Peningkatan perpindahan panas dan distribusi cabang</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keuntungan laju aliran dua-fasa seragam pada pipa balik dan penggunaan orifice pembagi di setiap evaporator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan top-feed (cairan masuk atas) versus bottom-feed (cairan masuk bawah) pada koil evaporator.</p>
  <h4>Poin bahasan</h4><p>Top-feed: muatan refrigeran lebih kecil dan pengembalian oli lebih mudah; bottom-feed: perpindahan panas sangat baik dan tidak mudah kering.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan katup balancing/orifice tetap di tiap cabang agar evaporator terdekat tidak mencuri aliran dari evaporator terjauh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungkan ukuran pipa balik basah (wet return line) lebih besar dari pipa hisap kering karena membawa campuran cairan-uap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di sebuah pabrik makanan beku, 6 evaporator identik dipasang paralel dengan sistem overfeed. Tanpa balancing orifice di saluran masuk masing-masing koil, koil pertama yang berjarak 5 m dari pompa menerima rasio n = 7 sedangkan koil terakhir (40 m) hanya menerima n = 1,5. Latihan: Sebutkan dua keuntungan praktis top-feed untuk aplikasi evaporasi suhu rendah.</p>
  <h4>Batas Cakupan</h4><p>Prinsip pembagian aliran; perhitungan rugi gesekan dua-fasa Lockhart-Martinelli berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke efisiensi defrost Bab 16C. Rujukan: ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memasang ukuran pipa balik basah sama kecil dengan pipa hisap kering DX sehingga rugi tekan naik drastis.</p>
  </details>

  <details>
  <summary><h3>E. Batas aplikasi dan pengembalian oli pada sistem overfeed</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi mengapa sistem overfeed hanya ekonomis pada kapasitas besar serta cara mengekstrak oli dari dasar bejana rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas skala proyek (umumnya > 150 hingga 300 kW) ketika liquid overfeed layak dibanding DX.</p>
  <h4>Poin bahasan</h4><p>Muatan refrigeran besar meningkatkan biaya awal dan persyaratan keselamatan (terutama amonia R-717); pada amonia, oli tidak bercampur dan mengendap di dasar receiver (oil pot).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurasan oli (oil draining) berkala dari titik terendah oil pot sebelum oli menyelimuti pipa dan menurunkan U.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan prosedur K3 pengurasan oli amonia memakai katup pegas penutup otomatis (dead-man valve) untuk mencegah kebocoran gas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gudang dingin 15 kW di supermarket kecil tidak cocok memakai overfeed karena biaya pompa, receiver, dan muatan refrigeran terlalu mahal dibanding satu DX EXV sederhana. Sebaliknya, cold storage logistik 1,2 MW sangat diuntungkan oleh kesederhanaan kontrol overfeed. Latihan: Mengapa akumulasi oli di evaporator amonia sangat menurunkan efisiensi perpindahan panas?</p>
  <h4>Batas Cakupan</h4><p>Seleksi skala aplikasi; prosedur izin keselamatan bahan berbahaya dirujuk ke regulasi setempat.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok sistem industri sebelum masuk ke pengantar siklus gas Bab 14. Rujukan: ASHRAE (2022), Bab 1 & 3.</p>
  <h4>Kesalahan umum</h4><p>Mengusulkan sistem pompa overfeed amonia untuk toko ritel kecil berkapasitas di bawah 30 kW.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Pengantar Siklus Gas (Bell-Coleman / Reversed Brayton)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan pengantar ringkas siklus refrigerasi gas tanpa perubahan fasa sebagai pembanding terhadap siklus kompresi uap utama.</p>

  <details>
  <summary><h3>A. Prinsip dasar empat proses siklus kompresi gas</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan urutan kompresi gas, pendinginan isobarik, ekspansi menghasilkan kerja pada turbin, dan penyerapan panas sensibel ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penyerapan panas sensibel (perubahan suhu gas) pada siklus Bell-Coleman dibanding panas laten pada kompresi uap.</p>
  <h4>Poin bahasan</h4><p>Siklus reversed Brayton memakai udara atau gas kering; tidak ada kondensasi maupun penguapan di dalam loop.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_ideal = 1 / [(p_2/p_1)^((k-1)/k) - 1] untuk udara (k = 1,4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rumus COP tersebut terhadap siklus kompresi uap untuk melihat mengapa COP siklus gas turun cepat saat rasio tekanan naik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Siklus Bell-Coleman ideal bekerja dengan udara (k = 1,4) pada rasio tekanan r_p = 4,0. Nilai COP teoritis maksimumnya hanya COP_ideal = 1 / [4,0^(0,4/1,4) - 1] = 1 / [1,486 - 1] = 2,06. Pada siklus nyata dengan rugi kompresor dan turbin, COP turun di bawah 1,0. Latihan: Hitung COP_ideal bila r_p dinaikkan menjadi 5,0.</p>
  <h4>Batas Cakupan</h4><p>Pengantar sekilas sesuai Batas Cakupan Buku 49; penurunan termodinamika siklus gas penuh berada di cabang Termodinamika Teknik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan komponen di Subbab 14B. Rujukan: Stoecker & Jones (1983), Bab 10; Dossat (1991), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira katup ekspansi throttling dapat menggantikan turbin ekspander pada siklus gas udara ideal (gas ideal tidak mengalami pendinginan signifikan saat throttling).</p>
  </details>

  <details>
  <summary><h3>B. Komponen utama: kompresor, penukar kalor, dan ekspander</h3></summary>

  <p><strong>Catatan:</strong> Memetakan perbedaan perangkat ekspansi: turbin ekspander berputar (mengekstrak kerja) pada siklus gas vs katup pasif pada kompresi uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi pemulihan kerja poros turbin ekspander untuk membantu memutar kompresor udara.</p>
  <h4>Poin bahasan</h4><p>Kompresor sentrifugal udara, intercooler/penukar panas udara-udara, dan turbin ekspander yang terpasang satu poros.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerja bersih siklus w_net = w_comp - w_turb; kehilangan efisiensi di turbin langsung memangkas suhu keluar dingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pengering udara atau pemisah air (water separator) di hulu turbin agar kelembapan udara tidak membeku menjadi es di sudu turbin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Udara kabin bertekanan 4 bar abs didinginkan di penukar kalor luar hingga 50 °C (323 K), lalu berekspansi lewat turbin (η_t = 0,80) ke 1 bar abs sehingga suhunya jatuh di bawah 0 °C untuk mendinginkan kabin pesawat. Latihan: Sebutkan dua alasan mengapa penukar kalor siklus gas berukuran jauh lebih besar dibanding kondensor refrigeran.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan blok fungsi; desain aerodinamika sudu turbin dibahas di rumpun Turbin dan Kompresor.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perbandingan COP di Subbab 14C. Rujukan: Stoecker & Jones (1983), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembekuan uap air (frosting) di saluran keluar turbin ekspander udara lembap.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan COP siklus gas vs kompresi uap</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara fisik mengapa perubahan fasa laten menghasilkan kerapatan energi jauh lebih besar daripada panas sensibel udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan laju alir massa udara versus refrigeran cair untuk kapasitas pendinginan 10 kW yang sama.</p>
  <h4>Poin bahasan</h4><p>Kalor laten penguapan R-134a sekitar 150 kJ/kg (Δq_e), sedangkan panas sensibel udara (c_p = 1,005 kJ/(kg·K)) untuk ΔT = 20 K hanya 20,1 kJ/kg.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio massa m_air / m_R134a ≈ 150 / 20,1 ≈ 7,5 kali lipat (dan rasio volume jauh lebih raksasa lagi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan ini sebagai dasar argumentasi pemilihan siklus kompresi uap untuk hampir seluruh aplikasi pendinginan gedung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menghasilkan kapasitas pendinginan Q_e = 10 kW, sistem kompresi uap hanya memerlukan aliran massa ~0,067 kg/s R-134a. Siklus udara dengan kenaikan suhu ΔT = 20 K membutuhkan aliran massa udara 10 / 20,1 = 0,498 kg/s (7,46 kali lipat massa) dengan ukuran pipa yang sangat besar. Latihan: Hitung massa udara per detik bila ΔT diperkecil menjadi 10 K.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan konseptual kapasitas dan efisiensi; tidak mencakup analisis eksergi rinci.</p>
  <h4>Keterkaitan</h4><p>Mendasari aplikasi khusus di Subbab 14D. Rujukan: Stoecker & Jones (1983), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim pendingin berbasis udara siklus Bell-Coleman lebih hemat listrik dibanding chiller kompresi uap.</p>
  </details>

  <details>
  <summary><h3>D. Aplikasi khusus: Air Cycle Machine (ACM) pada pesawat</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa pesawat terbang tetap memilih siklus udara (ACM) meski COP-nya lebih rendah: bobot ringan, udara bertekanan sudah tersedia dari bleed air, dan bebas kebocoran refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan konteks rekayasa yang membenarkan penggunaan siklus gas di dunia nyata.</p>
  <h4>Poin bahasan</h4><p>Bleed air dari kompresor mesin jet, heat exchanger memakai udara luar yang sangat dingin di ketinggian jelajah (-50 °C), dan bootstrap ACM.</p>
  <h4>Definisi &amp; notasi</h4><p>Keunggulan utama: tidak membutuhkan zat refrigeran bertekanan, bobot sistem minimal, sekaligus memasok udara segar bertekanan ke kabin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan studi ACM hanya untuk menunjukkan pengecualian khusus dari dominasi kompresi uap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pesawat penumpang komersial memiliki sumber udara bertekanan siap pakai dari tahap kompresor mesin serta udara luar sangat dingin di ketinggian 10 km, sehingga sistem ACM bootstrap menjadi sangat ringkas dan andal dibanding membawa unit chiller HFC berat. Latihan: Mengapa ACM di pesawat memerlukan unit pemisah air bertekanan tinggi?</p>
  <h4>Batas Cakupan</h4><p>Studi kasus pengantar; perancangan sistem pengendalian lingkungan pesawat (ECS) berada di luar cakupan teknik mesin umum.</p>
  <h4>Keterkaitan</h4><p>Menutup diskusi singkat siklus gas di Subbab 14E. Rujukan: Stoecker & Jones (1983), Bab 10; ASHRAE (2022), Bab 32.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin pendingin pesawat menggunakan kompresor hermetik dan kondensor tembaga persis seperti AC split gedung.</p>
  </details>

  <details>
  <summary><h3>E. Mengapa siklus gas tidak dipakai untuk HVAC gedung biasa</h3></summary>

  <p><strong>Catatan:</strong> Merangkum batasan ekonomi, ukuran peralatan, kebisingan turbin berkecepatan tinggi, dan konsumsi daya listrik siklus gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyimpulkan syarat kapan siklus kompresi uap tidak tergantikan oleh siklus gas.</p>
  <h4>Poin bahasan</h4><p>Perbandingan empat kriteria: COP (uap 3 hingga 6 vs gas < 1), kebisingan, ukuran saluran, dan biaya investasi awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan daya kompresi uap dibanding gas mencapai > 70% untuk beban AC gedung yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokuskan sisa buku (Bab 15 hingga 18) pada pemetaan, optimasi, dan diagnostik siklus kompresi uap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah gedung perkantoran berbeban 100 TR (352 kW) membutuhkan daya listrik sekitar 65 hingga 75 kW jika memakai chiller kompresi uap. Jika memakai siklus udara dengan COP ≈ 0,8, daya listriknya melonjak menjadi ~440 kW (lebih dari enam kali lipat). Latihan: Sebutkan satu aplikasi non-pesawat di mana siklus gas tetap dipertimbangkan (misal pembekuan ultra-cepat suhu < -80 °C).</p>
  <h4>Batas Cakupan</h4><p>Menutup pembahasan pengantar siklus gas sesuai batas cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Membuka Bab 15 (pemetaan aplikasi lengkap kompresi uap). Rujukan: Stoecker & Jones (1983), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu merancang siklus udara untuk gudang dingin komersial +2 °C di iklim tropis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Pemetaan Aplikasi: Domestik, Komersial, HVAC, dan Cold Storage</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan seluruh variasi arsitektur kompresi uap yang telah dipelajari ke enam sektor aplikasi nyata di Indonesia.</p>

  <details>
  <summary><h3>A. Lemari es dan freezer rumah tangga berpipa kapiler</h3></summary>

  <p><strong>Catatan:</strong> Memetakan konfigurasi kompak satu kompresor hermetik, kondensor kawat/kulit (skin condenser), pipa kapiler, dan evaporator roll-bond.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan urutan perpindahan panas dan sistem pencairan bunga es otomatis (no-frost) pada kulkas rumah tangga.</p>
  <h4>Poin bahasan</h4><p>Single-evaporator dengan damper udara (freezer ke chiller); pemanas defrost elektrik dikendalikan timer/sensor; kapasitas 80 W hingga 250 W.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio energi tahunan dan ketergantungan kuat pada kerapatan gasket pintu serta sirkulasi udara belakang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan jarak ventilasi kondensor ke dinding dapur memadai agar suhu kondensasi tidak melonjak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lemari es rumah tangga 2 pintu berkapasitas pendinginan 180 W beroperasi dengan muatan tetap sangat kecil dan pipa kapiler menempel pada pipa hisap. Bila karet pintu robek, kelembapan masuk terus-menerus sehingga bunga es menyumbat saluran udara evaporator dalam beberapa hari. Latihan: Mengapa kulkas modern sering memakai skin condenser tersembunyi di dinding samping luar?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemetaan komponen siklus; sistem kelistrikan relay PTC dijelaskan ringkas.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan pipa kapiler dari Bab 7C. Rujukan: ASHRAE (2022), Bab 18; Whitman dkk. (2016), Bab 46.</p>
  <h4>Kesalahan umum</h4><p>Mendorong lemari es rapat ke dinding belakang sehingga panas kondensor terperangkap dan kompresor bekerja terus-menerus.</p>
  </details>

  <details>
  <summary><h3>B. AC split, VRF, dan pompa kalor reversibel (katup 4 arah)</h3></summary>

  <p><strong>Catatan:</strong> Memetakan fungsi katup pembalik arah (4-way reversing valve) serta keunggulan inverter multi-unit pada sistem VRF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri arah aliran refrigeran saat unit berpindah dari mode pendinginan ke mode pemanasan atau defrost.</p>
  <h4>Poin bahasan</h4><p>Katup 4 arah menukar peran koil dalam dan koil luar; VRF (Variable Refrigerant Flow) memakai EXV di tiap unit indoor dan kompresor inverter.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode pemanasan pompa kalor: COP_heat = Q_cond / W_comp = COP_cool + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan batas panjang pipa total dan beda tinggi indoor-outdoor pada panduan VRF guna mencegah kekurangan oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pompa kalor beroperasi dengan kapasitas evaporasi luar 12 kW dan daya kompresor 3,5 kW. Panas yang dilepas ke dalam ruangan saat mode pemanasan adalah 15,5 kW (COP_heat = 15,5 / 3,5 = 4,43, dibanding COP_cool = 3,43). Latihan: Sebutkan satu keuntungan utama VRF dibanding banyak AC split terpisah untuk gedung kantor 5 lantai.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan sistem HVAC ekspansi langsung; beban pendinginan ruangan (cooling load) dibahas di rumpun Tata Udara.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan EXV (Bab 7B) dan kontrol kapasitas (Bab 16A). Rujukan: Whitman dkk. (2016), Bab 29 & 32.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perhitungan rasio koreksi kapasitas VRF saat panjang pipa tembaga melampaui 50 m.</p>
  </details>

  <details>
  <summary><h3>C. Chiller sentrifugal/screw dan sistem air dingin (chilled water)</h3></summary>

  <p><strong>Catatan:</strong> Memetakan perpindahan panas tidak langsung melalui media air dingin (7 °C/12 °C) menuju Air Handling Unit (AHU) di gedung bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju alir air dingin (L/s atau m³/jam) dari kapasitas chiller dan selisih suhu ΔT air.</p>
  <h4>Poin bahasan</h4><p>ΔT standar air dingin 5 K (keluar 7 °C, kembali 12 °C); screw chiller (50 hingga 500 TR); centrifugal chiller (250 hingga > 2.000 TR).</p>
  <h4>Definisi &amp; notasi</h4><p>Q_e = m_dot,w × c_p,w × ΔT_w [kW], dengan c_p,w = 4,186 kJ/(kg·K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga laju alir minimum evaporator agar tidak terjadi pembekuan tabung dan turbulensi memadai untuk perpindahan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Chiller 300 TR (1.055 kW) beroperasi dengan ΔT_w = 5,0 K (7 °C/12 °C). Laju alir massa air dinginnya m_dot,w = 1.055 / (4,186 × 5,0) = 50,4 kg/s (≈ 181,5 m³/jam). Bila ΔT_w turun menjadi 3,0 K (gejala low-delta-T syndrome), aliran pompa harus membengkak besar. Latihan: Hitung laju alir air dingin (L/s) untuk chiller 150 TR pada ΔT_w = 5,5 K.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan blok chiller sentral; perancangan jaringan ducting udara gedung berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan evaporator flooded (Bab 6A) dan kW/TR (Bab 1D). Rujukan: Stoecker & Jones (1983), Bab 12; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan sistem chilled water dengan selisih suhu ΔT hanya 2 K sehingga pompa berdaya besar memboroskan listrik.</p>
  </details>

  <details>
  <summary><h3>D. Ruang pendingin (cold room) dan blast freezer</h3></summary>

  <p><strong>Catatan:</strong> Membedakan laju pembekuan cepat berkecepatan udara tinggi (blast freezer) terhadap penyimpanan suhu stabil (cold storage).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kebutuhan suhu evaporasi, jarak sirip (fin spacing), dan siklus defrost untuk kedua jenis ruang tersebut.</p>
  <h4>Poin bahasan</h4><p>Cold room penyimpanan (kecepatan udara rendah 0,5 hingga 1,5 m/s, fin spacing 6 hingga 8 mm); blast freezer (udara 3 hingga 6 m/s, T_evap -35 °C hingga -45 °C, fin spacing lebar 8 hingga 12 mm).</p>
  <h4>Definisi &amp; notasi</h4><p>Fin spacing lebih lebar mencegah bunga es cepat menyumbat saluran udara pada operasi suhu rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang tirai udara (air curtain) atau anteroom bersuhu sedang pada pintu cold room guna menekan masuknya udara lembap tropis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cold storage ikan beku -22 °C dengan kapasitas 500 ton dilengkapi evaporator sirip lebar 8 mm, sistem hot gas defrost tiap 8 jam, dan anteroom +5 °C di depan pintu bongkar muat. Tanpa anteroom, uap air tropis langsung membeku membentuk lapisan es tebal di langit-langit dan koil. Latihan: Mengapa evaporator AC (fin spacing 1,5 mm) tidak boleh dipasang di ruang dingin 0 °C?</p>
  <h4>Batas Cakupan</h4><p>Pemetaan sistem cold storage; perhitungan beban transmisi panel PU berada di rumpun Beban Pendinginan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem dua tingkat (Bab 9) dan liquid overfeed (Bab 13). Rujukan: ASHRAE (2022), Bab 19 & 22.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan produk hangat dalam jumlah besar ke dalam holding cold room sehingga suhu ruang melonjak merusak produk lama.</p>
  </details>

  <details>
  <summary><h3>E. Rak kompresor paralel supermarket (parallel rack)</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan susunan 3 hingga 6 kompresor paralel pada satu header hisap dan tekan dengan manajemen oli terpusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan redundansi, fleksibilitas modulasi bertingkat, dan efisiensi kondensor bersama pada rak paralel.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi rak terpisah untuk grup MT (0 °C hingga +4 °C) dan LT (-20 °C hingga -25 °C), dilengkapi receiver besar dan oil separator sentral.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila 1 dari 4 kompresor rusak, 75% kapasitas tetap berjalan sambil menunggu perbaikan tanpa mematikan seluruh display makanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Padukan kompresor lead (dengan VSD) bersama kompresor lag (kecepatan tetap) agar tekanan hisap selalu rata tanpa fluktuasi tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rak MT supermarket terdiri dari 4 kompresor @ 25 kW (total 100 kW). Saat malam hari toko tutup (beban 28 kW), hanya kompresor lead VSD dan satu unit pendukung kecil yang beroperasi pada efisiensi puncak. Latihan: Sebutkan dua alasan mengapa rak paralel tetap memerlukan oil separator sentral berefisiensi tinggi.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan konfigurasi ritel; kontrol PLC rak vendor dibahas sekilas.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan multi-evaporator Bab 10. Rujukan: ASHRAE (2022), Bab 1 & 46.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pengaturan cut-in/cut-out tekanan seluruh kompresor rak sehingga semuanya menyala serentak memicu lonjakan arus listrik.</p>
  </details>

  <details>
  <summary><h3>F. Pendinginan proses industri dan transportasi berpendingin</h3></summary>

  <p><strong>Catatan:</strong> Memetakan aplikasi khusus seperti pabrik es balok/flake, pendinginan susu/minuman, dan kontainer reefer berinsulasi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kendala getaran jalan, fluktuasi listrik, dan kebutuhan kontrol ketat suhu pada transportasi berpendingin.</p>
  <h4>Poin bahasan</h4><p>Reefer container (tahan getaran, proteksi korosi garam laut, suplai daya genset/kapal); pabrik es (menggunakan brine tank atau drum evaporator amonia/CO2).</p>
  <h4>Definisi &amp; notasi</h4><p>Prioritas keandalan operasi kontinu 24/7 dan toleransi terhadap suhu lingkungan ekstrem saat parkir di dermaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pengikat pipa anti-getar dan sambungan fleksibel di seluruh lintasan mekanis pada kendaraan berpendingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kontainer reefer 40 kaki yang mengangkut buah ekspor menjaga suhu ruang stabil +13 °C ± 0,5 °C dengan modulasi kapasitas katup suction/hot gas bypass dan ventilasi udara segar terukur agar kadar CO2 pernapasan buah tidak merusak mutu. Latihan: Sebutkan satu tantangan utama pada kompresor truk berpendingin yang digerakkan langsung oleh mesin diesel truk.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan ringkas aplikasi khusus; desain struktur bodi truk dan penggerak listrik maritim berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup pemetaan aplikasi sebelum masuk ke Bab 16 (modulasi & efisiensi). Rujukan: ASHRAE (2022), Bab 31.</p>
  <h4>Kesalahan umum</h4><p>Memakai unit AC komersial gedung untuk dipasang pada box truk berpendingin tanpa memperhitungkan getaran jalan dan perlindungan korosi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Modulasi Kapasitas, Defrost, dan Strategi Efisiensi Energi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik penyesuaian kapasitas saat beban parsial, pencairan bunga es hemat energi, indikator efisiensi musiman, dan optimasi suhu kerja.</p>

  <details>
  <summary><h3>A. Kontrol on-off vs Variable Speed Drive (VSD/inverter)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kerugian siklus start-stop kompresor kecepatan tetap terhadap penyesuaian frekuensi putaran kontinu VSD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa pengurangan putaran motor kompresor meningkatkan efisiensi beban parsial dan menjaga kestabilan suhu.</p>
  <h4>Poin bahasan</h4><p>On-off: arus start tinggi dan fluktuasi suhu; VSD: mengubah frekuensi listrik (misal 25 Hz hingga 75 Hz) untuk menyesuaikan kapasitas secara proporsional.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum kedekatan pendekatan untuk kompresor sentrifugal/beban parsial: efisiensi meningkat karena luas penukar kalor relatif membesar dibanding beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi frekuensi minimum kompresor sesuai rekomendasi pabrikan (umumnya ≥ 25 hingga 30 Hz) agar pelumasan bantalan tetap memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Chiller beban kantor sebagian besar waktu (lebih dari 60% jam tahunan) beroperasi pada beban 40% hingga 70%. Kompresor VSD mampu menurunkan kecepatan sehingga suhu kondensasi ikut turun dan memangkas konsumsi listrik tahunan hingga 20% hingga 35% dibanding unit kecepatan tetap. Latihan: Sebutkan satu kerugian kecil VSD pada beban penuh 100% akibat rugi panas elektronik.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan efek modulasi pada siklus; elektronika daya inverter PWM dibahas di cabang Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke metode mekanis di Subbab 16B. Rujukan: Whitman dkk. (2016), Bab 21; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira VSD menghemat listrik ketika sistem berjalan penuh 100% sepanjang hari.</p>
  </details>

  <details>
  <summary><h3>B. Unloader silinder, slide valve, dan hot gas bypass</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan metode penurunan kapasitas mekanis pada kompresor torak/screw serta membatasi pemakaian hot gas bypass yang boros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan metode modulasi dari yang paling hemat energi hingga yang paling tidak efisien.</p>
  <h4>Poin bahasan</h4><p>Cylinder unloader (menahan katup hisap terbuka agar tidak memompa); slide valve (menggeser titik awal kompresi screw); hot gas bypass (membocorkan gas panas ke sisi hisap, daya tetap penuh).</p>
  <h4>Definisi &amp; notasi</h4><p>Peringkat efisiensi beban parsial: VSD > cylinder unloader / digital scroll > slide valve > hot gas bypass.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hot gas bypass hanya sebagai pengaman anti-pembekuan terakhir pada beban sangat rendah (< 20%), bukan sebagai kontrol kapasitas utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kompresor torak 4 silinder dengan 2 tahap unloader mampu bekerja di kapasitas 100%, 75%, dan 50%. Sebaliknya, jika penurunan beban 50% dilakukan memakai hot gas bypass, daya listrik kompresor tetap mendekati 95% hingga 100% beban penuh (COP jatuh separuh). Latihan: Mengapa slide valve pada kompresor screw mulai kehilangan efisiensi tajam saat dibuka di bawah 40% beban?</p>
  <h4>Batas Cakupan</h4><p>Perbandingan efisiensi modulasi mekanis; detail solenoid unloader ada di Buku 51.</p>
  <h4>Keterkaitan</h4><p>Mendukung perhitungan IPLV pada Subbab 16D. Rujukan: Stoecker & Jones (1983), Bab 11; Dossat (1991), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hot gas bypass secara terus-menerus pada sistem 50% beban untuk menghindari short cycling tanpa memperbaiki ukuran kompresor.</p>
  </details>

  <details>
  <summary><h3>C. Pencairan bunga es: hot gas defrost vs electric defrost</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kecepatan, konsumsi energi, dan panas sisa ruang antara pencairan listrik dan gas panas dari sisi tekan kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode defrost paling efisien sesuai skala kapasitas ruang dingin.</p>
  <h4>Poin bahasan</h4><p>Electric defrost (elemen pemanas di koil, instalasi murah namun menaikkan beban panas ruang); hot gas defrost (memakai gas tekan panas dari dalam pipa, mencair dari dalam keluar lebih cepat).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi defrost dioptimalkan menggunakan sensor perbedaan tekanan udara/suhu sirip (demand defrost), bukan sekadar timer tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada electric defrost, selalu aktifkan waktu tunda tetesan (drip time 3 hingga 5 menit) sebelum kipas evaporator kembali menyala agar air tidak membeku ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ruang beku -20 °C berkapasitas 30 kW menggunakan pemanas defrost elektrik 8 kW selama 30 menit tiap 6 jam (16 kWh/hari + tambahan beban panas ruang). Dengan beralih ke hot gas defrost, proses selesai dalam 12 menit dengan konsumsi energi bersih jauh lebih rendah dan suhu ruang tidak naik drastis. Latihan: Mengapa air kondensat hasil defrost harus dialirkan melalui pipa pembuangan berpemanas (drain line heater)?</p>
  <h4>Batas Cakupan</h4><p>Manajemen defrost pada siklus refrigerasi; diagram pengkabelan timer tidak disajikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan operasi cold room di Bab 15D. Rujukan: ASHRAE (2022), Bab 1 & 22.</p>
  <h4>Kesalahan umum</h4><p>Menyetel jadwal defrost tetap tiap 4 jam saat musim kering padahal sirip koil masih bersih sehingga memboroskan listrik dan menghangatkan produk.</p>
  </details>

  <details>
  <summary><h3>D. Indikator efisiensi musiman: SEER dan IPLV</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa efisiensi beban penuh tunggal (COP/EER) tidak cukup mencerminkan konsumsi listrik tahunan di iklim nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai Integrated Part Load Value (IPLV) dari data efisiensi empat titik beban standar.</p>
  <h4>Poin bahasan</h4><p>IPLV (AHRI 550/590) memberi bobot terbesar pada beban parsial: 1% beban 100%, 42% beban 75%, 45% beban 50%, dan 12% beban 25%.</p>
  <h4>Definisi &amp; notasi</h4><p>IPLV = 0,01·COP_100 + 0,42·COP_75 + 0,45·COP_50 + 0,12·COP_25 (atau memakai satuan kW/TR harmonik terbalik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan IPLV untuk membandingkan chiller gedung yang mengalami variasi beban tinggi sepanjang tahun, sementara tetap memeriksa COP_100 untuk puncak daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Chiller inverter memiliki efisiensi pada 100%/75%/50%/25% beban berturut-turut COP = 5,0 / 6,2 / 7,1 / 6,5. Nilai IPLV-nya = 0,01(5,0) + 0,42(6,2) + 0,45(7,1) + 0,12(6,5) = 0,050 + 2,604 + 3,195 + 0,780 = 6,63. Angka ini jauh lebih realistis menggambarkan penghematan tahunan dibanding COP_100 saja. Latihan: Hitung IPLV jika COP di 75%/50%/25% turun menjadi 5,4 / 5,2 / 4,0 (tipe fixed speed).</p>
  <h4>Batas Cakupan</h4><p>Metrik perbandingan efisiensi standar; metode pengujian laboratorium AHRI tidak dibahas detail.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan modulasi VSD di Subbab 16A. Rujukan: ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memilih chiller semata-mata berdasarkan COP beban penuh 100% padahal 87% jam operasi tahunan berada di rentang 50% hingga 75% beban.</p>
  </details>

  <details>
  <summary><h3>E. Aturan optimasi suhu: menurunkan T_cond dan menaikkan T_evap</h3></summary>

  <p><strong>Catatan:</strong> Mengkuantifikasi dampak penghematan energi harian dari strategi menggeser kedua titik jenuh lebih dekat satu sama lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi potensi penghematan kWh tahunan dari peningkatan suhu air dingin atau penurunan suhu kondensor.</p>
  <h4>Poin bahasan</h4><p>Aturan rekayasa praktis: setiap kenaikan T_evap 1 K atau penurunan T_cond 1 K menurunkan kebutuhan daya kompresor sekitar 2% hingga 3%.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔP ≈ P_base × (0,025 × ΔT_total) [estimasi cepat audit energi].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kenyamanan atau batas suhu produk terlebih dahulu sebelum menaikkan setpoint T_evap (misal air chiller dari 6 °C ke 7,5 °C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem chiller dengan konsumsi listrik kompresor rata-rata 120 kW (4.000 jam/tahun, 480.000 kWh/tahun) dinaikkan suhu air dinginnya 1,5 K dan kondensornya dijaga 1,5 K lebih dingin (total perbaikan 3 K). Estimasi penghematan daya ≈ 3 × 2,5% = 7,5%, atau sekitar 36.000 kWh/tahun. Latihan: Hitung penghematan kWh/tahun jika suhu kondensasi cold room 60 kW (5.000 jam/tahun) diturunkan 2 K.</p>
  <h4>Batas Cakupan</h4><p>Aturan praktis audit awal; penghematan eksak diverifikasi lewat kurva pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menutup bab optimasi efisiensi dan membuka Bab 17 (diagnostik gangguan). Rujukan: Whitman dkk. (2016), Bab 21; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan setpoint suhu air dingin chiller ke 5 °C padahal beban gedung dapat dipenuhi pada 7,5 °C.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Diagnostik Gangguan Siklus dan Pemeliharaan Preventif</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan penyimpangan bacaan tekanan, superheat, subcooling, dan arus motor menjadi prosedur identifikasi akar masalah di lapangan.</p>

  <details>
  <summary><h3>A. Gejala kekurangan refrigeran (undercharge) vs kelebihan (overcharge)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun pola pembeda jelas antara sistem kurang muatan versus berlebih muatan berdasarkan empat parameter kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan undercharge dari overcharge hanya dari kombinasi p_evap, p_cond, superheat, dan subcooling.</p>
  <h4>Poin bahasan</h4><p>Undercharge: p_evap rendah, p_cond rendah, ΔT_sh tinggi (> 10 K), ΔT_sc rendah/0 K (sight glass bergelembung). Overcharge: p_cond tinggi, ΔT_sc tinggi (> 10 K), ΔT_sh rendah, arus listrik naik.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek selalu sight glass hanya setelah suhu sistem stabil; gelembung sementara saat start-up adalah normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari dan perbaiki titik kebocoran terlebih dahulu (uji sabun/detektor elektronik) sebelum menambahkan refrigeran pada sistem undercharge.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Unit AC komersial menunjukkan p_evap turun 20% dari normal, ΔT_sh = 17 K, ΔT_sc = 0,8 K, dan sight glass penuh gelembung. Pola ini menunjuk kuat pada undercharge akibat kebocoran. Sebaliknya, jika ΔT_sc = 14 K dan p_cond tinggi dengan arus penuh, sistem mengalami overcharge. Latihan: Mengapa menambahkan refrigeran berulang kali tanpa memperbaiki kebocoran melanggar praktik teknis dan lingkungan?</p>
  <h4>Batas Cakupan</h4><p>Pola diagnostik lapangan; metode pengisian timbangan digital dibahas di Subbab 17E.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan pengukuran Bab 3E. Rujukan: Whitman dkk. (2016), Bab 21 & 22.</p>
  <h4>Kesalahan umum</h4><p>Langsung menambah refrigeran saat melihat p_evap rendah padahal penyebab sebenarnya adalah filter udara evaporator kotor.</p>
  </details>

  <details>
  <summary><h3>B. Identifikasi udara dan gas non-kondensabel di kondensor</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan dampak fatal terjebaknya udara atau nitrogen di bagian atas kondensor terhadap tekanan tinggi dan suhu tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji keberadaan gas non-kondensabel menggunakan perbandingan suhu keluar cairan terhadap suhu jenuh tekanan.</p>
  <h4>Poin bahasan</h4><p>Gas non-kondensabel (NCG) menempati ruang kondensor sehingga p_tot = p_ref + p_NCG (tekanan kondensor jauh lebih tinggi dari tabel P-T suhu cairan).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji diam (off-cycle test): saat sistem mati dingin stabil beberapa jam, bila p_cond > p_sat(T_ambient) + 30 kPa, maka terdapat NCG.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pembuangan NCG melalui purging unit khusus di titik tertinggi kondensor (terutama pada amonia/chiller besar), bukan membuang refrigeran sembarangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah perbaikan selesai, sistem dibiarkan mati selama 6 jam hingga suhu ruang mesin seragam 30 °C. Tekanan jenuh refrigeran seharusnya 770 kPa abs, namun gauge menunjukkan 910 kPa abs (selisih +140 kPa). Hal ini membuktikan udara tertinggal akibat proses vakum yang tidak tuntas. Latihan: Sebutkan dua bahaya jika oksigen dan uap air dibiarkan beredar bersama oli pelumas.</p>
  <h4>Batas Cakupan</h4><p>Diagnostik gas tak terkondensasi; penanganan daur ulang refrigeran berada di Bab 18C.</p>
  <h4>Keterkaitan</h4><p>Menekankan pentingnya vakum mendalam di Subbab 17E. Rujukan: Dossat (1991), Bab 18; ASHRAE (2022), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira tekanan kondensor tinggi akibat NCG dapat diatasi dengan terus membersihkan sirip kondensor.</p>
  </details>

  <details>
  <summary><h3>C. Penyumbatan filter-drier dan pembekuan katup ekspansi</h3></summary>

  <p><strong>Catatan:</strong> Mendiagnosis hambatan aliran di pipa cair akibat sumbatan kotoran padat, lumpur asam, atau kristal es uap air di orifice TXV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sumbatan fisik (filter-drier) dari pembekuan air (moisture freeze-up) berdasarkan selisih suhu ΔT pipa.</p>
  <h4>Poin bahasan</h4><p>Filter-drier tersumbat: penurunan tekanan terukur Δp_fd > 15 kPa atau ΔT_fd > 1,5 K hingga 2 K (sisi keluar terasa jauh lebih dingin atau berembun).</p>
  <h4>Definisi &amp; notasi</h4><p>Uap air berlebih membeku tepat di orifice katup ekspansi sehingga aliran berhenti mendadak (p_evap jatuh ke vakum), lalu mengalir lagi saat katup menghangat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu ganti filter-drier setiap kali sistem dibuka untuk perbaikan kompresor dan pastikan kapasitas pengeringannya sesuai volume refrigeran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Teknisi merasakan suhu pipa masuk filter-drier 39 °C, namun pipa keluar terasa dingin 34 °C (ΔT = 5 K, muncul kondensasi di bodi drier). Penggantian filter-drier segera memulihkan tekanan evaporasi dan kapasitas sistem. Latihan: Apa petunjuk indikator warna hijau vs kuning pada sight glass kelembapan?</p>
  <h4>Batas Cakupan</h4><p>Diagnostik hambatan cairan; kimia adsorpsi molecular sieve dibahas sekilas.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke kualitas vakum Bab 17E. Rujukan: Whitman dkk. (2016), Bab 21; ASHRAE (2022), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan filter-drier lama yang sudah tersumbat tetap terpasang setelah penggantian kompresor terbakar.</p>
  </details>

  <details>
  <summary><h3>D. Pembacaan sight glass dan uji keasaman oli pelumas</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan pemantauan visual aliran cairan, indikator kelembapan, serta uji asam (acid test kit) setelah gangguan panas berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan oli sehat dari oli terdegradasi akibat kelembapan atau burnout lilitan motor kompresor.</p>
  <h4>Poin bahasan</h4><p>Sight glass jernih berarti cairan penuh (bukan otomatis jumlah muatan pas); uji Total Acid Number (TAN) mendeteksi pembentukan asam HCl/HF pada oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika oli terbukti asam, wajib dilakukan pembilasan (flushing) dan pemasangan suction-line burnout filter-drier.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji keasaman oli tahunan pada chiller dan rak kompresor besar untuk mendeteksi degradasi sebelum terjadi burnout motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kompresor hermetik yang mengalami panas tekan tinggi berkepanjangan (> 130 °C), sampel oli menunjukkan warna gelap kecokelatan dan hasil acid test positif. Mengganti kompresor baru tanpa membersihkan sisa asam akan menyebabkan motor baru ikut terbakar dalam hitungan minggu. Latihan: Sebutkan dua fungsi sight glass di jalur cairan sebelum TXV.</p>
  <h4>Batas Cakupan</h4><p>Pemeliharaan preventif pelumas; formulasi aditif kimia oli ada di Buku 50.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan start-up di Bab 18B. Rujukan: ASHRAE (2022), Bab 6 & 7; Whitman dkk. (2016), Bab 22.</p>
  <h4>Kesalahan umum</h4><p>Mengisi refrigeran terus sampai sight glass benar-benar hilang gelembungnya meskipun ΔT_sc sudah melebihi 12 K.</p>
  </details>

  <details>
  <summary><h3>E. Prosedur vakum mendalam, uji kebocoran, dan pengisian akurat</h3></summary>

  <p><strong>Catatan:</strong> Menyusun urutan standar pemeliharaan perbaikan sistem tertutup menggunakan micron gauge dan timbangan elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kriteria lulus uji vakum mendalam (< 500 mikron) dan membedakan kebocoran nyata dari sisa kelembapan.</p>
  <h4>Poin bahasan</h4><p>Uji tekan nitrogen kering (OFN) sebelum vakum; vakum mendalam hingga ≤ 500 mikron Hg (66,7 Pa) dengan holding test (kenaikan tekanan setelah pompa ditutup).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengisian refrigeran cair (untuk campuran zeotropik seperti R-407C/R-404A/R-410A) wajib memakai timbangan elektronik sesuai pelat nama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pompa vakum dua tingkat dan selang berdiameter besar tanpa inti katup Schrader agar waktu pemvakuman efisien.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah pompa vakum ditutup pada 350 mikron dan dibiarkan selama 30 menit, bila pembacaan micron gauge naik lambat lalu berhenti di 750 mikron, masih ada sisa uap air yang menguap. Namun bila naik terus menuju tekanan atmosfer, berarti masih ada kebocoran fisik yang harus dicari ulang. Latihan: Mengapa refrigeran campuran zeotropik tidak boleh diisi dalam fasa uap?</p>
  <h4>Batas Cakupan</h4><p>SOP dasar pemeliharaan sistem tertutup; rincian perangkat daur ulang ada di Bab 18C.</p>
  <h4>Keterkaitan</h4><p>Menutup bab diagnostik dan membuka Bab 18 (keselamatan & matriks keputusan). Rujukan: Whitman dkk. (2016), Bab 21; ASHRAE (2022), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan jarum -30 inHg pada manifold gauge biasa alih-alih micron gauge untuk memastikan sistem bebas kelembapan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Keselamatan Sistem, Pemulihan Refrigeran, dan Seleksi Sistem</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum keselamatan ruang mesin, proteksi tekanan, pemulihan refrigeran ramah lingkungan, kepatuhan standar, dan matriks pemilihan siklus kompresi uap.</p>

  <details>
  <summary><h3>A. Klasifikasi keselamatan ruang mesin dan ventilasi darurat</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan konsep risiko toksisitas dan mudah terbakar refrigeran pada ruang tertutup serta kebutuhan detektor gas dan ventilasi buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi elemen keselamatan minimum ruang mesin chiller atau gudang dingin berkapasitas besar.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi dasar ASHRAE 34 (A1 tak toksik tak mudah terbakar, A2L mudah terbakar ringan, B2L toksik seperti amonia R-717); tata ruang berventilasi paksa.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang alarm detektor kebocoran dan suplai udara darurat sesuai massa muatan maksimum di satu ruang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan ruang mesin dari jalur evakuasi umum dan pasang tombol emergency stop di luar pintu akses utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ruang mesin amonia (R-717) dilengkapi detektor gas ganda (level peringatan 25 ppm, level bahaya/exhaust aktif 150 ppm), pancuran keselamatan (eyewash/shower), dan sakelar pemutus daya utama tahan percikan di luar pintu. Latihan: Mengapa refrigeran R-134a atau CO2 yang tidak beracun tetap berisiko fatal jika bocor besar di ruang bawah tanah tanpa ventilasi?</p>
  <h4>Batas Cakupan</h4><p>Prinsip keselamatan instalasi; klasifikasi kimia lengkap refrigeran dibahas di Buku 50.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke proteksi mekanik di Subbab 18B. Rujukan: ASHRAE (2022), Bab 1 & 51.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan ruang mesin refrigerasi bertekanan di basement tertutup tanpa sensor kebocoran oksigen/gas dan exhaust fan.</p>
  </details>

  <details>
  <summary><h3>B. Proteksi tekanan lebih (HPS/LPS/relief valve) dan oli</h3></summary>

  <p><strong>Catatan:</strong> Memetakan fungsi pengaman mekanis dan elektrik yang melindungi kompresor dan bejana tekan dari kegagalan katastropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan setelan batas HPS (manual reset), LPS (auto/manual), relief valve, dan oil pressure safety switch.</p>
  <h4>Poin bahasan</h4><p>High Pressure Switch (HPS, mencegah pecah akibat kondensor mati/NCG); Low Pressure Switch (LPS, mencegah vakum/beku); Pressure Relief Valve (PRV, membuang tekanan darurat fisik).</p>
  <h4>Definisi &amp; notasi</h4><p>Setelan PRV selalu berada di bawah tekanan uji bejana dan di atas setelan HPS (HPS harus trip sebelum PRV terbuka).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengujian fungsi (trip test) HPS dan oil safety switch minimal setahun sekali selama perawatan tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Chiller R-134a memiliki tekanan kerja normal 1.100 kPa, setelan HPS manual reset di 1.600 kPa, dan PRV di 1.900 kPa. Saat pompa air kondensor mati mendadak, HPS memutus kompresor di 1.600 kPa sebelum PRV perlu terbuka sehingga tidak ada refrigeran yang terbuang. Latihan: Mengapa HPS diwajibkan memakai manual reset sementara LPS boleh auto reset pada beberapa sistem?</p>
  <h4>Batas Cakupan</h4><p>Pengaman sistem standar; perhitungan kapasitas aliran buang PRV mengacu ke standar ASHRAE 15.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan start-up di Bab 17. Rujukan: Dossat (1991), Bab 13; ASHRAE (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Melakukan bypass (jumper) pada sakelar HPS yang sering trip agar mesin tetap menyala alih-alih mencari penyebab tekanan tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Prosedur pemulihan (recovery) dan pencegahan emisi refrigeran</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan kewajiban penangkapan kembali refrigeran ke tabung khusus (recovery cylinder) selama servis atau pembongkaran unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas isi maksimum aman tabung recovery (80% volume cair) untuk mencegah pecah akibat pemuaian termal.</p>
  <h4>Poin bahasan</h4><p>Recovery (penarikan ke tabung tanpa pemurnian), recycling (penyaringan dasar di lokasi), reclamation (pemurnian standar pabrik).</p>
  <h4>Definisi &amp; notasi</h4><p>m_max = 0,80 × V_cyl × ρ_liq(T_ref) [kg]; tidak boleh mengisi tabung recovery sampai 100% penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tabung recovery memiliki tanggal uji hidrostatik berlaku dan gunakan recovery machine bebas percikan untuk refrigeran A2L/A3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tabung recovery bervolume internal V_cyl = 12,5 L (0,0125 m³) dipakai menampung R-134a (ρ_liq = 1.187 kg/m³ pada 30 °C). Batas isi cairan maksimum amannya adalah m_max = 0,80 × 0,0125 × 1.187 = 11,87 kg. Sisa ruang uap 20% memberi ruang muai jika tabung terjemur panas. Latihan: Hitung m_max untuk tabung 20 L bila diisi refrigeran ρ_liq = 1.050 kg/m³.</p>
  <h4>Batas Cakupan</h4><p>Praktik penanganan lingkungan; perjanjian F-Gas dan Kigali dibahas pada Buku 50.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan servis ramah lingkungan Bab 17E. Rujukan: ASHRAE (2022), Bab 8; Whitman dkk. (2016), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan refrigeran langsung ke udara terbuka (venting) untuk mempercepat waktu perbaikan.</p>
  </details>

  <details>
  <summary><h3>D. Kepatuhan instalasi terhadap prinsip ASHRAE 15 dan dokumentasi</h3></summary>

  <p><strong>Catatan:</strong> Menyusun daftar periksa verifikasi serah terima instalasi (as-built drawing, P&ID, uji tekan, nameplate, dan log operasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyiapkan berkas inspeksi keselamatan dan kinerja dasar sebelum unit refrigerasi beroperasi penuh.</p>
  <h4>Poin bahasan</h4><p>Rujukan standar keselamatan sistem refrigerasi ASHRAE 15 / EN 378; penandaan warna pipa dan arah aliran yang jelas; catatan baseline komisioning.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan baseline: T_evap, T_cond, ΔT_sh, ΔT_sc, approach HX, arus (A), tegangan (V), dan suhu ambien.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan log harian di ruang mesin (manual atau SCADA) agar tren penurunan kinerja terdeteksi jauh sebelum terjadi kerusakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inspeksi komisioning unit cold storage 200 kW memeriksa sertifikat uji tekan pipa (1,1 hingga 1,5 kali tekanan desain), label arah aliran pipa hisap/cair, pembacaan interlock exhaust fan, dan tabel baseline efisiensi yang ditandatangani kedua pihak. Latihan: Sebutkan tiga dokumen utama yang wajib tersedia di dalam ruang mesin chiller.</p>
  <h4>Batas Cakupan</h4><p>Kerangka kepatuhan teknis umum; persyaratan hukum spesifik mengikuti regulasi K3 nasional.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh verifikasi operasional Bab 3 sampai 17. Rujukan: ASHRAE (2022), Bab 51.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan instalasi baru tanpa mencantumkan baseline superheat, subcooling, dan approach temperature saat kondisi bersih.</p>
  </details>

  <details>
  <summary><h3>E. Matriks keputusan pemilihan konfigurasi siklus kompresi uap</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan seluruh isi buku ke dalam satu panduan seleksi arsitektur siklus dari kebutuhan suhu, kapasitas, hingga batas efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih konfigurasi kompresi uap paling sesuai (tunggal kapiler, DX TXV/EXV, rak paralel, dua tingkat, kaskade, atau overfeed) untuk proyek baru.</p>
  <h4>Poin bahasan</h4><p>Kriteria seleksi utama: suhu evaporasi sasaran, kapasitas pendinginan (kW/TR), keragaman zona suhu, ketersediaan air, dan kompleksitas pemeliharaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan ringkas: < 5 kW muatan tetap → kapiler; 5–300 kW AC/chiller → DX/VRF atau flooded chiller; r_p > 8 (-25 hingga -40 °C) → dua tingkat; < -40 °C → kaskade; > 300 kW banyak koil industri → overfeed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Validasi pilihan arsitektur dengan memeriksa ketersediaan suku cadang, biaya listrik lokal, dan kesiapan teknisi di lokasi proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pusat logistik pangan memerlukan 1 ruang beku -25 °C (400 kW) dan 1 ruang chiller +2 °C (350 kW) dengan 14 unit evaporator. Solusi optimalnya adalah sistem dua tingkat booster (LP melayani freezer, HP melayani chiller + LP + flash gas) dengan sirkulasi liquid overfeed untuk kestabilan koil. Latihan: Pilih arsitektur terbaik untuk (a) kulkas rumah tangga 150 W, (b) kantor 200 TR dengan beban bervariasi, (c) freezer tuna -60 °C.</p>
  <h4>Batas Cakupan</h4><p>Sintesis penutup Buku 49; perancangan detail komponen mengacu ke Buku 50–52.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Blueprint Buku 49. Rujukan: Stoecker & Jones (1983), Bab 10–14; Dossat (1991), Bab 6–18; ASHRAE (2022), Bab 1 & 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih konfigurasi kaskade yang mahal dan rumit hanya karena terlihat canggih untuk aplikasi ruang pendingin sayur +4 °C.</p>
  </details>

</details>

<h2>Daftar Pustaka Terverifikasi</h2>

<ol>
<li><strong>Stoecker, W. F., &amp; Jones, J. W. (1983).</strong> <em>Refrigeration and Air Conditioning</em> (ed. ke-2). McGraw-Hill. ISBN 978-0-07-061619-6.</li>
<li><strong>Dossat, R. J. (1991).</strong> <em>Principles of Refrigeration</em> (ed. ke-3). Prentice Hall. ISBN 978-0-13-717687-8.</li>
<li><strong>Whitman, B., Johnson, B., Tomczyk, J., &amp; Silberstein, E. (2016).</strong> <em>Refrigeration and Air Conditioning Technology</em> (ed. ke-8). Cengage Learning. ISBN 978-1-305-57829-6.</li>
<li><strong>ASHRAE. (2022).</strong> <em>2022 ASHRAE Handbook: Refrigeration (SI Edition)</em>. American Society of Heating, Refrigerating and Air-Conditioning Engineers. ISBN 978-1-939200-97-6.</li>
</ol>
