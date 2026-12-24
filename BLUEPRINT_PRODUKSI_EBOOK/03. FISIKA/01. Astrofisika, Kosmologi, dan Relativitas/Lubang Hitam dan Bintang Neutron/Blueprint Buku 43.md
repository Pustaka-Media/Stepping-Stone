<h1>Blueprint Buku 43 — Pulsar: Mercusuar Kosmik</h1>

<p><strong>Identitas Buku:</strong> Bidang 03 (Fisika) | Cabang: Astrofisika, Kosmologi, dan Relativitas | Rumpun: Lubang Hitam dan Bintang Neutron | Kode Berkas: Blueprint Buku 43.md</p>

<p><strong>Tujuan &amp; Pembaca Sasaran:</strong> Buku ini menyajikan rancangan konseptual dan matematis menyeluruh mengenai pulsar — mulai dari penemuan historis CP 1919 (1967), mekanisme <em>beamed rotation</em> dan fisika magnetosfer, evolusi <em>spin-down</em>, keragaman pulsar radio/sinar-X/sinar gama/milidetik, metrologi <em>pulsar timing</em>, uji relativitas umum medan kuat pada biner kompak, hingga jaringan <em>Pulsar Timing Array</em> (PTA) sebagai pendeteksi gelombang gravitasi nanohertz. Sasaran pembaca adalah mahasiswa fisika/astrofisika tingkat lanjut, peneliti pemula, dan pembaca sains teknis yang menguasai kalkulus, elektromagnetisme dasar, dan mekanika klasik.</p>

<p><strong>Batas Cakupan:</strong> Membahas penemuan pulsar (1967); mekanisme <em>beamed rotation</em>; periode dan <em>spin-down</em>; jenis pulsar (radio, X-ray, sinar gama, <em>millisecond</em>); <em>pulsar timing array</em>; aplikasi deteksi gelombang gravitasi (nanohertz); dan pulsar sebagai jam presisi. <strong>TIDAK</strong> membahas gelombang gravitasi dari merger biner pita audio LIGO/Virgo (milik Buku 46), <strong>TIDAK</strong> membahas fisika inti/QCD kerak–inti bintang neutron secara penuh (milik Buku 42 dan cabang Fisika Nuklir dan Partikel), serta <strong>TIDAK</strong> membahas mekanisme ledakan supernova inti besi (milik Buku 41).</p>

<h2>Daftar Bab Buku 43</h2>

<details>
<summary><h2>Bab 1: Penemuan Pulsar (1967–1968) dan Identifikasi Bintang Neutron Berotasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan tonggak historis dan fisis penemuan sumber pulsa radio periodik CP 1919 hingga konsensus bintang neutron bermagnet yang berotasi cepat.</p>

  <details>
  <summary><h3>A. Sinyal CP 1919 dan Peran Pengamatan Radio 81,5 MHz</h3></summary>
  <p><strong>Catatan:</strong> Rekam jejak penemuan sinyal pulsa pertama oleh Jocelyn Bell Burnell dan Antony Hewish di Cambridge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan parameter observasional sinyal CP 1919 (PSR B1919+21) dan mengapa keteraturan milidetik memicu penyelidikan astrofisika baru.</p>
  <h4>Poin bahasan</h4>
  <p>Teleskop Interplanetary Scintillation Array 81,5 MHz seluas 18.000 m²; identifikasi artefak scruff berulang setiap hari sideris (23 jam 56 menit); pengukuran periode P = 1,337301 s dan lebar pulsa ~16 ms; pengumuman Hewish et al. (1968) serta penamaan LGM-1 sebelum empat pulsar lain ditemukan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P adalah periode pulsa (s); t_sid = 86.164,09 s adalah hari sideris; PSR B1919+21 menyatakan koordinat ekuatorial epoch B1950.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji asal ekstrasurya dengan membandingkan pergeseran waktu kemunculan pulsa terhadap waktu surya (Δt ≈ −3 menit 56 detik per hari) serta menghitung efek paralaks dan Doppler orbit Bumi pada waktu tiba pulsa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengamatan berjarak 30 hari surya menggeser transit bintang/pulsar sejauh 30 × 3,93 menit ≈ 118 menit lebih awal dibanding waktu surya. Untuk periode P = 1,337301 s, dalam 1 hari sideris pulsar memancarkan 86.164,09 / 1,337301 ≈ 64.431 pulsa. Latihan: Jelaskan mengapa interferensi pemancar darat mengikuti waktu surya, bukan waktu sideris.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada metodologi penemuan 1967–1968; rincian dispersi medium antarbintang diuraikan pada Bab 4.B dan teknik modern pencarian pulsar pada Bab 18.A.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi titik masuk historis dan konseptual sebelum model mercusuar pada Bab 2 dan peta buku tetangga (Buku 41 dan 42).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh sinyal periodik radio otomatis berasal dari pulsar tanpa menguji korelasi waktu sideris dan efek dispersi antarbintang.</p>
  <p><strong>Sumber:</strong> Hewish, A., Bell, S. J., Pilkington, J. D. H., Scott, P. F., &amp; Collins, R. A. (1968), Nature 217, 709–713.</p>
  </details>

  <details>
  <summary><h3>B. Eliminasi Hipotesis Katai Putih Berdenyut dan Sistem Biner</h3></summary>
  <p><strong>Catatan:</strong> Analisis mengapa model osilasi atau rotasi katai putih gagal menjelaskan periode sub-detik pulsar Kepiting dan Vela.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara kuantitatif batas minimum periode rotasi dan pulsasi benda kompak berdasarkan kerapatan rata-rata.</p>
  <h4>Poin bahasan</h4>
  <p>Batas kecepatan pecah Keplerian P_min = 2π √(R³ / GM); hubungan periode pulsasi fundamental P_osc ∝ (Gρ)<sup>−1/2</sup>; penemuan PSR B0833−45 (Vela, P = 89 ms) dan PSR B0531+21 (Crab, P = 33 ms) pada 1968 yang menggugurkan hipotesis katai putih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ρ adalah kerapatan massa rata-rata (kg m<sup>−3</sup>); G = 6,6743 × 10<sup>−11</sup> m³ kg<sup>−1</sup> s<sup>−2</sup>; P_K adalah periode rotasi Keplerian minimum (s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung periode rotasi minimum dan skala pulsasi bagi katai putih (M = 1,0 M<sub>☉</sub>, R = 6.000 km) dibandingkan bintang neutron (M = 1,4 M<sub>☉</sub>, R = 10 km), lalu bandingkan terhadap P_Crab = 33 ms.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Katai putih bermassa 1,0 M<sub>☉</sub> dan radius 6 × 10<sup>6</sup> m memiliki P_K = 2π √((6×10<sup>6</sup>)³ / (6,674×10<sup>−11</sup> × 1,988×10<sup>30</sup>)) ≈ 8,0 s — lebih dari 240 kali terlalu lambat untuk Crab (0,0334 s). Sebaliknya bintang neutron (1,4 M<sub>☉</sub>, 10 km) memiliki P_K ≈ 0,461 ms. Latihan: Tentukan kerapatan minimum agar objek dapat berotasi dengan periode 33 ms tanpa terlempar.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis dibatasi pada batas Newtonian kestabilan rotasi; efek deformasi oblat relativistik dan struktur internal EoS bintang neutron dibahas di Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan bukti observasional Bab 1.A menuju gagasan bintang neutron berotasi (Bab 1.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira katai putih masif dapat berotasi hingga 30 kali per detik hanya karena massanya mendekati batas Chandrasekhar.</p>
  <p><strong>Sumber:</strong> Gold, T. (1968), Nature 218, 731–732; Pacini, F. (1967), Nature 216, 567–568.</p>
  </details>

  <details>
  <summary><h3>C. Prediksi Pacini (1967) dan Hipotesis Bintang Neutron Berotasi Gold (1968)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan teori bintang neutron bermagnet sebagai sumber energi nebula supernova dengan pengamatan pulsar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana konservasi fluks magnetik dan momentum sudut menjelaskan medan magnet ~10<sup>12</sup> G serta rotasi cepat pulsar muda.</p>
  <h4>Poin bahasan</h4>
  <p>Model Pacini (1967) tentang dipol magnetik berotasi sebagai mesin Nebula Kepiting; usulan Gold (1968) tentang perlambatan periode (Ṗ &gt; 0) akibat kehilangan energi rotasi; pengamatan Ṗ Crab pada akhir 1968 sebagai konfirmasi langsung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Φ = B R² adalah fluks magnetik; L = I ω adalah momentum sudut rotasi; Ė adalah laju kehilangan energi rotasi (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan konservasi fluks B_NS R_NS² ≈ B_⋆ R_⋆² dan momentum sudut ω_NS R_NS² ≈ ω_⋆ R_⋆² untuk memperkirakan kuat medan dan periode awal bintang neutron dari inti bintang masif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bintang deret utama beradius R_⋆ = 7 × 10<sup>8</sup> m, medan B_⋆ = 100 G, dan periode P_⋆ = 10 hari (8,64 × 10<sup>5</sup> s) jika runtuh ke R_NS = 10<sup>4</sup> m mengalami kompresi faktor (7 × 10<sup>4</sup>)² ≈ 4,9 × 10<sup>9</sup>, menghasilkan B_NS ≈ 4,9 × 10<sup>11</sup> G dan P_NS ≈ 0,18 ms (batas aktual lebih lambat akibat kopling magnetik sebelum runtuhan). Latihan: Mengapa penemuan Ṗ &gt; 0 segera menyingkirkan model getaran murni sebagai jam pulsar utama?</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan konservasi ideal mengabaikan pengurasan momentum sudut angin bintang pra-supernova dan mekanisme dinamo PNS (dibahas pada Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1.B ke analisis energetika Nebula Kepiting (Bab 1.D) dan rumus spin-down lengkap (Bab 5.A).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh medan magnet 10<sup>12</sup> G harus tercipta seketika pasca-supernova tanpa peran konservasi fluks progenitor.</p>
  <p><strong>Sumber:</strong> Pacini, F. (1967), Nature 216, 567–568; Gold, T. (1968), Nature 218, 731–732; Gold, T. (1969), Nature 221, 25–27.</p>
  </details>

  <details>
  <summary><h3>D. Bukti Energetika Nebula Kepiting (PSR B0531+21)</h3></summary>
  <p><strong>Catatan:</strong> Uji kuantitatif bahwa luminositas spin-down pulsar Kepiting sanggup menyuplai radiasi sinkrotron seluruh nebula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung luminositas spin-down Ė pulsar Crab dan membandingkannya dengan total daya radiasi Nebula Kepiting.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter Crab: P = 0,0334 s, Ṗ = 4,21 × 10<sup>−13</sup> s s<sup>−1</sup>, momen inersia I ≈ 10<sup>38</sup> kg m²; luminositas bolometrik Nebula Kepiting ~5 × 10<sup>31</sup> W; konfirmasi kesetaraan orde besaran sebagai bukti kuat model rotasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I adalah momen inersia bintang neutron (~10<sup>38</sup> kg m² atau 10<sup>45</sup> g cm²); Ṗ = dP/dt adalah laju perlambatan periode (tak berdimensi, s s<sup>−1</sup>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Ė = −I ω ω̇ = 4π² I Ṗ / P³ untuk menghitung daya kinetik rotasi yang dilepaskan bintang neutron setiap detik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pulsar Crab (P = 0,0334 s, Ṗ = 4,21 × 10<sup>−13</sup> s s<sup>−1</sup>, I = 1,0 × 10<sup>38</sup> kg m²), Ė = 4π² × 10<sup>38</sup> × 4,21 × 10<sup>−13</sup> / (0,0334)³ ≈ 4,46 × 10<sup>31</sup> W (4,46 × 10<sup>38</sup> erg s<sup>−1</sup>). Angka ini cocok langsung dengan daya radiasi sinkrotron total Nebula Kepiting! Latihan: Jika P melambat menjadi 0,0668 s dengan Ṗ tetap, berapa kali Ė berkurang?</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian fisika plasma nebula angin pulsar (PWN) dan radiasi sinkrotron dibahas lebih dalam pada Bab 10.D.</p>
  <h4>Keterkaitan</h4>
  <p>Mengukuhkan kesimpulan historis Bab 1.C dan menyiapkan landasan kuantitatif bagi Bab 5 (Kinematika Spin-Down).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira cahaya nebula Kepiting hanya berasal dari sisa panas ledakan supernova tahun 1054 tanpa pasokan energi kontinu dari pulsar.</p>
  <p><strong>Sumber:</strong> Comella, J. M., Craft, H. D., Lovelace, R. V. E., Sutton, J. M., &amp; Tyler, G. L. (1969), Nature 221, 453–454; Hester, J. J. (2008), ARA&amp;A 46, 127–155.</p>
  </details>

  <details>
  <summary><h3>E. Peta Rumpun Lubang Hitam–Bintang Neutron dan Batas Buku 43</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas cakupan buku Pulsar terhadap buku tetangga 41, 42, 44, 45, 46, dan 47.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan posisi topik pulsar di dalam rumpun Lubang Hitam dan Bintang Neutron agar tidak terjadi tumpang tindih materi.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan evolusi dari supernova &amp; PNS (Buku 41) → struktur dalam &amp; EoS bintang neutron (Buku 42) → fenomena rotasi, radiasi, &amp; timing pulsar (Buku 43) → lubang hitam &amp; horizon (Buku 44–45) → gelombang gravitasi merger biner LIGO/Virgo (Buku 46).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>GWB nanohertz (10<sup>−9</sup>–10<sup>−7</sup> Hz) adalah domain PTA (Buku 43), berbeda dari pita audio LIGO (10–10³ Hz, Buku 46).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks perbandingan frekuensi gelombang gravitasi, objek sumber, dan instrumen deteksi antara PTA (Buku 43) dan interferometer laser (Buku 46).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Biner lubang hitam supermasif berperiode orbit 1 tahun memancarkan gelombang gravitasi pada frekuensi f_GW = 2 / P_orb ≈ 2 / (3,156 × 10<sup>7</sup> s) ≈ 63,4 nHz (domain PTA Buku 43), sedangkan merger dua bintang neutron sesaat sebelum tumbukan mencapai ~500 Hz — lebih tinggi sekitar 7,9 × 10<sup>9</sup> kali (domain Buku 46). Latihan: Sebutkan dua sifat bintang neutron yang dibahas di Buku 42 dan tidak diturunkan di Buku 43.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas fisika inti/QCD kerak–inti bintang neutron maupun relativitas umum merger biner kompak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan navigasi cakupan untuk seluruh Bab 2–18 dalam buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan gelombang gravitasi nanohertz yang dideteksi PTA dengan sinyal <em>chirp</em> merger lubang hitam bermassa bintang di LIGO.</p>
  <p><strong>Sumber:</strong> Lorimer, D. R., &amp; Kramer, M. (2004), Handbook of Pulsar Astronomy, Cambridge University Press.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Model Mercusuar (Beamed Rotation) dan Geometri Berkas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa sumbu magnetik yang miring terhadap sumbu rotasi menghasilkan denyut periodik serta bagaimana polarisasi radio memetakan geometri berkas.</p>

  <details>
  <summary><h3>A. Sumbu Rotasi, Sumbu Magnetik, dan Konsep Mercusuar Kosmik</h3></summary>
  <p><strong>Catatan:</strong> Geometri tiga dimensi kemiringan dipol magnetik terhadap sumbu putar bintang neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambarkan bagaimana kemiringan sudut α antara sumbu rotasi Ω dan sumbu magnetik m menciptakan sapuan kerucut radiasi di langit.</p>
  <h4>Poin bahasan</h4>
  <p>Sudut kemiringan magnetik α (0°–90°); sudut pandang pengamat ζ terhadap sumbu rotasi; sudut tumbukan garis pandang β = ζ − α; kondisi agar berkas melintasi Bumi (|β| &lt; ρ_beam); kasus rotator sejajar (α ≈ 0°) dan rotator ortogonal (α ≈ 90°).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>α adalah obliquity magnetik; ζ adalah inklinasi garis pandang terhadap Ω; ρ_beam adalah setengah sudut buka kerucut pancaran (rad atau derajat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keterlihatan pulsa menggunakan ketaksamaan |ζ − α| ≤ ρ_beam dan identifikasi apakah sebuah pulsar menghasilkan satu pulsa utama atau juga <em>interpulse</em> (saat kedua kutub magnet melintas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika α = 40°, ρ_beam = 12°, dan ζ = 46°, maka β = 6° (&lt; 12°), sehingga berkas kutub utara menyapu pengamat dan pulsar tampak. Untuk kutub selatan (sudut 180° − α = 140°), |ζ − 140°| = 94° ≫ 12° sehingga tidak ada <em>interpulse</em>. Latihan: Pada nilai α berapa <em>interpulse</em> paling mungkin teramati untuk ρ_beam = 10°?</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan pancaran simetris terhadap sumbu dipol; profil pulsa miring dan <em>patchy beam</em> diulas pada Bab 2.C.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari analisis lebar pulsa (Bab 2.B) dan model vektor putar polarisasi (Bab 2.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pulsar benar-benar berkedip nyala-mati seperti lampu pijar, bukan bersinar kontinu sambil berputar.</p>
  <p><strong>Sumber:</strong> Radhakrishnan, V., &amp; Cooke, D. J. (1969), Astrophys. Lett. 3, 225–229; Lyne, A. G., &amp; Manchester, R. T. (1988), MNRAS 234, 477–508.</p>
  </details>

  <details>
  <summary><h3>B. Lebar Pulsa, Duty Cycle, dan Relasi Trigonometri Bola</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antara lebar sudut pulsa W, sudut kemiringan α, dan sudut buka berkas ρ_beam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung setengah sudut buka kerucut pancaran dari lebar pulsa teramati menggunakan trigonometri bola.</p>
  <h4>Poin bahasan</h4>
  <p>Lebar pulsa 50% (W_50) dan 10% (W_10); <em>duty cycle</em> δ = W / P (umumnya 1–10% untuk pulsar normal, lebih lebar untuk MSP); persamaan Gil–Gronkowski–Rudnicki sin²(ρ_beam/2) = sin(α)sin(ζ)sin²(W/4) + sin²(β/2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>W adalah lebar pulsa dalam derajat bujur rotasi (360° × Δt/P); δ = Δt/P adalah rasio waktu pulsa terhadap periode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi lebar waktu pulsa Δt ke sudut rotasi W = 360° (Δt/P), lalu masukkan ke persamaan trigonometri bola bersama sudut α dan β.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsar berperiode P = 0,50 s dengan lebar pulsa Δt_50 = 15 ms memiliki <em>duty cycle</em> δ = 0,015 / 0,50 = 3,0% dan W_50 = 360° × 0,030 = 10,8°. Bila α = 60° dan β = 4° (ζ = 64°), sin²(ρ/2) = sin(60°)sin(64°)sin²(2,7°) + sin²(2°) ≈ 0,00173 + 0,00122 = 0,00295, menghasilkan ρ ≈ 6,2°. Latihan: Mengapa MSP umumnya memiliki <em>duty cycle</em> lebih besar daripada pulsar normal?</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan berlaku untuk berkas kerucut melingkar; pemuaian berkas pada ketinggian emisi berbeda dibahas pada Bab 3.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan parameter geometri Bab 2.A dan menjadi masukan bagi penaksiran faktor <em>beaming</em> (Bab 2.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan lebar waktu Δt langsung dengan sudut buka kerucut ρ tanpa membagi terhadap periode P dan memperhitungkan faktor sin(α).</p>
  <p><strong>Sumber:</strong> Gil, J. A., Gronkowski, P., &amp; Rudnicki, W. (1984), A&amp;A 132, 312–316.</p>
  </details>

  <details>
  <summary><h3>C. Morfologi Profil Pulsa: Struktur Inti (Core) dan Kerucut (Conal)</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi bentuk profil pulsa rata-rata dan perbedaan pulsa tunggal terhadap profil terintegrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan komponen emisi <em>core</em> dan <em>conal</em> dalam profil pulsa serta menjelaskan peran <em>pulse folding</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan variabilitas pulsa tunggal (<em>subpulses</em>, <em>drifting</em>) terhadap profil rata-rata yang sangat stabil setelah ribuan putaran; klasifikasi Rankin (komponen <em>core</em>, <em>inner cone</em>, <em>outer cone</em>); fenomena <em>radius-to-frequency mapping</em> (RFM) di mana profil melebar pada frekuensi radio lebih rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RFM menyatakan bahwa ketinggian emisi r_em menurun terhadap frekuensi radio ν (r_em ∝ ν<sup>−ξ</sup>, ξ ≈ 0,1–0,3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan lebar pulsa W_10 pada dua frekuensi radio berbeda untuk mengekstrak indeks pemetaan ketinggian-ke-frekuensi ξ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah pulsar memiliki W_10 = 14° pada 400 MHz dan 11,5° pada 1,4 GHz, maka karena ρ ∝ √(r_em/R_LC), rasio ketinggian emisi r(400)/r(1400) ≈ (14/11,5)² ≈ 1,48, yang bersesuaian dengan ξ ≈ ln(1,48)/ln(1400/400) ≈ 0,31. Latihan: Mengapa kestabilan profil rata-rata menjadi syarat mutlak untuk <em>pulsar timing</em> presisi tinggi?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada morfologi profil radio; mekanisme pembangkitan koherensi gelombang dijelaskan pada Bab 4.A.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri Bab 2.B ke kestabilan pencocokan <em>template</em> di Bab 11.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan setiap denyut tunggal pulsar memiliki bentuk yang identik seperti gelombang sinus laboratorium.</p>
  <p><strong>Sumber:</strong> Rankin, J. M. (1983), ApJ 274, 333–358; Mitra, D., &amp; Rankin, J. M. (2002), ApJ 577, 322–336.</p>
  </details>

  <details>
  <summary><h3>D. Polarisasi Radio dan Rotating Vector Model (RVM)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan ayunan sudut posisi polarisasi linear berbentuk huruf-S untuk menentukan sudut α dan β.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan persamaan <em>Rotating Vector Model</em> Radhakrishnan–Cooke untuk mengukur orientasi magnetik pulsar dari data polarisasi.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter Stokes (I, Q, U, V); sudut posisi polarisasi linear ψ = ½ arctan(U/Q); kurva berbentuk S terhadap fase rotasi φ; gradien curam (dψ/dφ)_max = sin(α)/sin(β) tepat di titik infleksi; fenomena <em>orthogonal polarization modes</em> (OPM) yang melompat 90°.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ adalah fase rotasi dari meridian magnetik utama (rad); ψ_0 adalah sudut posisi di φ = 0; (dψ/dφ)_max adalah kemiringan maksimum kurva polarisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur gradien maksimum dψ/dφ di pusat profil terpolarisasi untuk membatasi sudut tumbukan β jika α diketahui atau diperkirakan dari lebar pulsa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengamatan polarisasi menunjukkan gradien infleksi |dψ/dφ|_max = 10 pada pulsar yang diperkirakan memiliki α = 30° (sin α = 0,5). Maka |sin β| = 0,5 / 10 = 0,05, sehingga |β| ≈ 2,9° (garis pandang melintas sangat dekat sumbu kutub). Latihan: Apa dampak lompatan OPM sebesar 90° terhadap pemodelan RVM bila tidak dikoreksi?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan RVM mengasumsikan emisi dari ketinggian tunggal dekat kutub; efek aberasi dan retardasi pada ketinggian besar mengubah posisi infleksi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengukuran geometri Bab 2.B dan menjadi masukan pemetaan magnetosfer Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan sudut posisi polarisasi mentah tanpa mengoreksi rotasi Faraday medium antarbintang (Bab 4.D).</p>
  <p><strong>Sumber:</strong> Radhakrishnan, V., &amp; Cooke, D. J. (1969), Astrophys. Lett. 3, 225–229; Everett, J. E., &amp; Weisberg, J. M. (2001), ApJ 553, 341–357.</p>
  </details>

  <details>
  <summary><h3>E. Faktor Beaming dan Implikasi Populasi Pulsar Teramati</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fraksi bola langit yang disapu berkas pulsar untuk memperkirakan populasi sejati di Galaksi Bima Sakti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan fraksi <em>beaming</em> f_b dari sudut kemiringan α dan sudut buka berkas ρ_beam guna mengoreksi bias observasional.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus geometri fraksi dua kerucut polar pada bola langit: f_b = 2 × [cos(α − ρ) − cos(α + ρ)] / 2 ≈ 2 sin(α) sin(ρ) untuk ρ kecil; nilai tipikal f_b ≈ 0,1–0,2 untuk pulsar radio normal dan ~0,5–0,8 untuk MSP; koreksi laju kelahiran pulsar di Galaksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_b adalah probabilitas garis pandang acak memotong salah satu dari dua berkas kutub pulsar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan jumlah pulsar terdeteksi (setelah koreksi selektivitas jarak/luminositas) dengan 1/f_b untuk mendapatkan estimasi populasi aktif sejati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pulsar normal dengan α = 45° dan ρ = 10° (0,1745 rad), f_b ≈ cos(35°) − cos(55°) ≈ 0,819 − 0,574 = 0,245 (~24,5%). Artinya kira-kira 3 dari 4 pulsar normal sejenis di langit tidak mengarahkan berkasnya ke Bumi. Latihan: Mengapa survei pulsar memiliki probabilitas lebih tinggi mendeteksi MSP dibanding pulsar berperiode panjang?</p>
  <h4>Batas Cakupan</h4>
  <p>Faktor <em>beaming</em> hanya mengoreksi geometri arah pancaran; batas sensitivitas teleskop dan dispersi antarbintang dibahas pada Bab 4 dan Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis geometri Bab 2 sebelum masuk ke fisika plasma magnetosfer Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan jumlah pulsar yang tercatat di katalog radio dengan seluruh populasi bintang neutron aktif di Galaksi.</p>
  <p><strong>Sumber:</strong> Tauris, T. M., &amp; Manchester, R. N. (1998), MNRAS 298, 625–636; Lorimer, D. R. (2008), Living Rev. Relativ. 11, 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Magnetosfer Pulsar, Silinder Cahaya, dan Plasma Goldreich–Julian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan struktur medan magnet berotasi cepat di sekitar bintang neutron, batas silinder cahaya, serta asal-usul plasma pengisi magnetosfer.</p>

  <details>
  <summary><h3>A. Silinder Cahaya (Light Cylinder) dan Garis Medan Terbuka–Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Batas fisis tempat kecepatan rotasi kaku korotasi menyamai kecepatan cahaya di ruang hampa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung radius silinder cahaya R_LC serta membedakan wilayah garis medan magnet tertutup dan terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi R_LC = c / Ω = c P / (2π); pemisahan zona korotasi dalam (r &lt; R_LC) tempat plasma terjebak pada garis medan tertutup, dan garis medan terbuka yang menembus silinder cahaya membentuk angin pulsar; perubahan ekstrem ukuran R_LC antara pulsar normal dan MSP.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ω = 2π/P adalah kecepatan sudut rotasi (rad s<sup>−1</sup>); c = 2,9979 × 10<sup>8</sup> m s<sup>−1</sup>; R_LC adalah radius silinder cahaya (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan periode rotasi P ke R_LC = c P / (2π) lalu bandingkan dengan radius bintang neutron R_NS ≈ 10–12 km.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsar Crab (P = 0,0334 s) memiliki R_LC = 2,998 × 10<sup>8</sup> × 0,0334 / (2π) ≈ 1.594 km (~133 R_NS), sedangkan MSP tercepat PSR J1748−2446ad (P = 1,396 ms) hanya memiliki R_LC ≈ 66,6 km (~5,6 R_NS)! Latihan: Hitung R_LC untuk pulsar normal berperiode P = 1,0 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Model silinder cahaya geometri murni belum memperhitungkan pembengkokan garis medan akibat arus plasma (<em>force-free magnetosphere</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan skala panjang dasar untuk ukuran tutup kutub (Bab 3.B) dan radius emisi sinar gama (Bab 10.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap silinder cahaya adalah permukaan materi padat yang melingkupi bintang neutron.</p>
  <p><strong>Sumber:</strong> Goldreich, P., &amp; Julian, W. H. (1969), ApJ 157, 869–880.</p>
  </details>

  <details>
  <summary><h3>B. Tutup Kutub (Polar Cap) dan Sudut Buka Garis Medan Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Geometri daerah di permukaan bintang neutron tempat garis medan magnet terbuka berakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan radius tutup kutub r_pc dan sudut setengah bukaan berkas dipol pada permukaan bintang.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan garis medan dipol r = R_max sin²θ; garis medan terbuka terakhir bersinggungan dengan silinder cahaya (R_max = R_LC); sudut tutup kutub sin θ_pc = √(R_NS / R_LC); radius tutup kutub r_pc ≈ R_NS √(R_NS / R_LC); skala tegangan akselerasi yang melintasi polar cap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>θ_pc adalah sudut kolatitud kutub magnetik; r_pc adalah radius tutup kutub (m); R_NS ≈ 10<sup>4</sup> m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pendekatan sudut kecil r_pc ≈ R_NS<sup>3/2</sup> (2π / cP)<sup>1/2</sup> untuk menentukan luas area polar cap A_pc = π r_pc².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pulsar berperiode P = 1,0 s (R_LC = 47.713 km) dan R_NS = 10 km, r_pc ≈ 10<sup>4</sup> × √(10 / 47.713) ≈ 145 m (luas hanya ~0,066 km²!). Sebaliknya untuk Crab (P = 0,0334 s, R_LC = 1.594 km), r_pc ≈ 792 m. Latihan: Mengapa ukuran tutup kutub MSP dapat mencapai beberapa kilometer?</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi dipol murni mengabaikan komponen multipol medan magnet permukaan dan lengkungan ruang-waktu relativitas umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan kecilnya <em>duty cycle</em> pulsar normal (Bab 2.B) dan menjadi lokasi akselerasi pasangan (Bab 3.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira radiasi radio pulsar memancar merata dari seluruh permukaan bintang neutron.</p>
  <p><strong>Sumber:</strong> Ruderman, M. A., &amp; Sutherland, P. G. (1975), ApJ 196, 51–72.</p>
  </details>

  <details>
  <summary><h3>C. Kerapatan Muatan Goldreich–Julian dan Pengisian Plasma</h3></summary>
  <p><strong>Catatan:</strong> Mengapa ruang di sekitar bintang neutron bermagnet tidak pernah berupa vakum murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kerapatan muatan ruang kritis Goldreich–Julian n_GJ yang meniadakan medan listrik sejajar garis medan.</p>
  <h4>Poin bahasan</h4>
  <p>Gaya listrik unipolar induksi E = −(Ω × r) × B / c; rasio gaya listrik terhadap gravitasi pada permukaan (~10<sup>12</sup> untuk elektron); pencabutan muatan dari kerak hingga tercapai kondisi <em>force-free</em> E·B = 0; kerapatan muatan ρ_GJ ≈ −(Ω · B) / (2π c) dalam satuan CGS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ρ_GJ adalah kerapatan muatan Goldreich–Julian; n_GJ = |ρ_GJ|/e adalah kerapatan jumlah pembawa muatan (cm<sup>−3</sup>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi n_GJ ≈ 6,9 × 10<sup>−2</sup> (B / G) (P / s)<sup>−1</sup> cm<sup>−3</sup> pada permukaan bintang neutron untuk membandingkan kerapatan plasma magnetosfer pulsar muda vs MSP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di permukaan pulsar Crab (B ≈ 3,8 × 10<sup>12</sup> G, P = 0,0334 s), kerapatan muatan Goldreich–Julian mencapai n_GJ ≈ 6,9 × 10<sup>−2</sup> × 3,8 × 10<sup>12</sup> / 0,0334 ≈ 7,85 × 10<sup>12</sup> cm<sup>−3</sup>. Latihan: Bandingkan gaya elektrostatik yang dirasakan elektron di permukaan terhadap gaya gravitasi bintang neutron.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan di atas merupakan pendekatan non-relativistik; koreksi <em>frame dragging</em> (efek Lense–Thirring) memperkuat medan listrik akselerasi dekat permukaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat batas plasma bagi pembentukan kaskade elektron–positron (Bab 3.D) dan model <em>force-free</em> (Bab 3.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan magnetosfer pulsar sebagai ruang hampa total seperti model dipol vakum klasik.</p>
  <p><strong>Sumber:</strong> Goldreich, P., &amp; Julian, W. H. (1969), ApJ 157, 869–880.</p>
  </details>

  <details>
  <summary><h3>D. Kaskade Pasangan Elektron–Positron dan Wilayah Gap Akselerasi</h3></summary>
  <p><strong>Catatan:</strong> Pembentukan plasma sekunder berkerapatan tinggi di atas tutup kutub maupun dekat silinder cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme produksi pasangan e<sup>−</sup>–e<sup>+</sup> melalui radiasi kelengkungan dan foton sinar gama.</p>
  <h4>Poin bahasan</h4>
  <p>Kegagalan pasokan muatan lokal menciptakan <em>vacuum gap</em> bertegangan tinggi (ΔΦ ~ 10<sup>12</sup>–10<sup>13</sup> V); percepatan elektron primer menghasilkan radiasi kelengkungan (<em>curvature radiation</em>); pemecahan foton gama dalam medan magnet kuat (γ + B → e<sup>+</sup> + e<sup>−</sup>); faktor multiplisitas pasangan κ ~ 10³–10⁵; perbandingan model <em>polar cap gap</em>, <em>slot gap</em>, dan <em>outer gap</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>κ adalah faktor multiplisitas pasangan (n_plasma / n_GJ); ΔΦ adalah beda potensial akselerasi (V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung energi foton kelengkungan puncak E_c = (3/2) ħ c γ³ / ρ_curv dan evaluasi apakah melampaui ambang produksi pasangan satu-foton dalam medan magnet B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elektron berfaktor Lorentz γ = 10<sup>7</sup> bergerak di sepanjang garis medan berjari-jari kelengkungan ρ_curv = 10<sup>5</sup> m memancarkan foton berenergi karakteristik E_c ≈ 1,5 × (1,055×10<sup>−34</sup> × 3×10<sup>8</sup>) × 10<sup>21</sup> / 10<sup>5</sup> ≈ 4,7 × 10<sup>−10</sup> J ≈ 2,9 GeV — jauh melampaui ambang 2m_e c² = 1,022 MeV. Latihan: Mengapa produksi pasangan berhenti ketika medan magnet terlalu lemah (memunculkan <em>death line</em>)?</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian fisika radiasi sinkrotron GeV yang teramati <em>Fermi</em>-LAT dilanjutkan secara khusus pada Bab 10.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kerapatan Goldreich–Julian (Bab 3.C) ke emisi koheren radio (Bab 4.A) dan batas <em>death line</em> (Bab 7.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira radiasi radio pulsar dihasilkan langsung oleh partikel tunggal primer tanpa kaskade pasangan sekunder.</p>
  <p><strong>Sumber:</strong> Sturrock, P. A. (1971), ApJ 164, 529–556; Ruderman, M. A., &amp; Sutherland, P. G. (1975), ApJ 196, 51–72.</p>
  </details>

  <details>
  <summary><h3>E. Simulasi Force-Free dan Current Sheet di Luar Silinder Cahaya</h3></summary>
  <p><strong>Catatan:</strong> Gambaran modern magnetosfer pulsar dari simulasi komputasi 3D <em>particle-in-cell</em> (PIC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan struktur <em>Y-point</em>, <em>current sheet</em>, dan bagaimana magnetosfer <em>force-free</em> memodifikasi laju <em>spin-down</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan <em>force-free electrodynamics</em> (ρ E + J × B = 0); terbentuknya lembar arus (<em>current sheet</em>) di bidang ekuator luar silinder cahaya; rekoneksi magnetik di dekat <em>Y-point</em> sebagai sumber emisi berenergi tinggi; ketergantungan torsi <em>spin-down</em> Spitkovsky (2006): Ė ∝ 1 + sin²α.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Y-point adalah titik pertemuan garis medan tertutup terakhir dan lembar arus terbuka di sekitar R_LC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan daya <em>spin-down</em> rotator sejajar (α = 0°) terhadap rotator ortogonal (α = 90°) menggunakan faktor 1 + sin²α milik Spitkovsky.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menurut formula <em>force-free</em> Spitkovsky (2006), sebuah rotator ortogonal (α = 90°) melepaskan energi rotasi (1 + sin²90°) / (1 + sin²0°) = 2 kali lebih besar dibanding rotator sejajar (α = 0°), berbeda drastis dari dipol vakum yang memprediksi Ė = 0 saat α = 0°. Latihan: Mengapa model <em>force-free</em> wajib menggantikan dipol vakum untuk menjelaskan perlambatan pulsar sejajar?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada fisika global magnetosfer; detail percepatan partikel di dalam nebula angin pulsar dibahas pada Bab 10.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori yang menyempurnakan rumus dipol vakum sederhana pada Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sebuah pulsar dengan sumbu magnetik sejajar sumbu rotasi (α = 0°) tidak akan pernah kehilangan energi rotasi.</p>
  <p><strong>Sumber:</strong> Spitkovsky, A. (2006), ApJL 648, L51–L54; Philippov, A., &amp; Kramer, M. (2022), ARA&amp;A 60, 495–558.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Radiasi Koheren Radio dan Propagasi di Medium Antarbintang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ekstremnya suhu kecerahan radiasi radio pulsar serta seluruh efek propagasi plasma antarbintang (dispersi, sintilasi, Faraday, dan hamburan).</p>

  <details>
  <summary><h3>A. Suhu Kecerahan Ekstrem dan Syarat Emisi Koheren</h3></summary>
  <p><strong>Catatan:</strong> Bukti matematis bahwa emisi radio pulsar tidak mungkin bersifat termal ataupun inkoheren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung suhu kecerahan T_B pulsar radio dan menjelaskan mengapa mekanisme pancaran harus koheren.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi suhu kecerahan Rayleigh–Jeans T_B = (S_ν c²) / (2 k_B ν² Ω_s); taksiran sudut ruang sumber Ω_s ≈ (c Δt / d)²; nilai T_B ~ 10<sup>25</sup>–10<sup>30</sup> K yang jauh melampaui suhu Compton/plasma; kelompok muatan koheren (<em>bunching</em>) dan ketidakstabilan plasma dua-aliran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S_ν adalah kerapatan fluks spektral (W m<sup>−2</sup> Hz<sup>−1</sup>); k_B = 1,3806 × 10<sup>−23</sup> J K<sup>−1</sup>; Δt adalah skala waktu variasi mikrostruktur pulsa (s); d adalah jarak pulsar (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan kerapatan fluks puncak, frekuensi observasi ν, jarak d, dan durasi pulsa Δt ke rumus Rayleigh–Jeans untuk mengestimasi T_B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsar pada jarak d = 1 kpc (3,086 × 10<sup>19</sup> m) dengan S_ν = 1 Jy (10<sup>−26</sup> W m<sup>−2</sup> Hz<sup>−1</sup>) pada ν = 400 MHz dan Δt = 1 ms memiliki ukuran sumber batas atas ~c Δt = 300 km sehingga Ω_s ≈ (3×10<sup>5</sup> / 3,086×10<sup>19</sup>)² ≈ 9,45 × 10<sup>−29</sup> sr. Maka T_B ≈ (10<sup>−26</sup> × 9×10<sup>16</sup>) / (2 × 1,381×10<sup>−23</sup> × 1,6×10<sup>17</sup> × 9,45×10<sup>−29</sup>) ≈ 2,2 × 10<sup>24</sup> K (dan untuk mikrostruktur μs menembus 10<sup>30</sup> K!). Latihan: Mengapa suhu setinggi itu mematahkan seluruh model pancaran benda hitam termal?</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian riset terkini mekanisme emisi koheren (apakah <em>antenna curvature</em>, <em>maser</em>, atau <em>reconnection</em>) masih terbuka dan dirangkum lagi pada Bab 18.C.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan plasma kaskade Bab 3.D sebelum mempelajari perjalanan sinyal menuju Bumi pada Bab 4.B–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan suhu kecerahan 10<sup>28</sup> K sebagai suhu kinetik termal permukaan bintang neutron.</p>
  <p><strong>Sumber:</strong> Melrose, D. B., Rafat, M. Z., &amp; Mastrano, A. (2021), MNRAS 500, 4518–4529.</p>
  </details>

  <details>
  <summary><h3>B. Dispersi Pulsa dan Pengukuran Dispersion Measure (DM)</h3></summary>
  <p><strong>Catatan:</strong> Keterlambatan waktu tiba frekuensi rendah akibat interaksi gelombang radio dengan elektron bebas antarbintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan relasi dispersi plasma dingin dan menghitung jarak kasar pulsar dari nilai DM teramati.</p>
  <h4>Poin bahasan</h4>
  <p>Frekuensi plasma ω_p = √(n_e e² / ε_0 m_e); kecepatan grup v_g = c √(1 − ν_p²/ν²); konstanta dispersi D = e² / (2π m_e c) ≈ 4,148808 × 10<sup>−3</sup> GHz² pc<sup>−1</sup> cm³ s; integrasi DM = ∫ n_e dl; model kerapatan elektron Galaksi NE2001 dan YMW16 untuk taksiran jarak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DM dinyatakan dalam pc cm<sup>−3</sup>; n_e adalah kerapatan elektron bebas (cm<sup>−3</sup>); f_1, f_2 adalah frekuensi radio (GHz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Δt = 4,148808 × 10<sup>−3</sup> × DM × (f_1<sup>−2</sup> − f_2<sup>−2</sup>) detik untuk menghitung selisih keterlambatan pulsa antar-kanal frekuensi dan teknik <em>dedispersion</em> koheren maupun inkoheren.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal pulsar dengan DM = 50 pc cm<sup>−3</sup> diamati pada f_1 = 0,4 GHz dan f_2 = 1,4 GHz mengalami keterlambatan Δt = 4,148808 × 10<sup>−3</sup> × 50 × (0,4<sup>−2</sup> − 1,4<sup>−2</sup>) = 0,20744 × (6,25 − 0,5102) ≈ 1,191 s (1.190,7 ms)! Dengan rata-rata n_e ≈ 0,03 cm<sup>−3</sup>, jarak perkiraannya d ≈ 50 / 0,03 ≈ 1,67 kpc. Latihan: Mengapa pencarian pulsar di frekuensi rendah wajib memakai banyak kanal sempit?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dispersi linear; variasi temporal DM(t) sebagai sumber derau kromatik PTA dianalisis mendalam pada Bab 17.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan metode <em>dedispersion</em> yang wajib dijalankan sebelum <em>folding</em> waktu tiba di Bab 11.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dispersi pulsa hanya terjadi pada pulsar muda atau berasal dari medan gravitasi bintang neutron.</p>
  <p><strong>Sumber:</strong> Cordes, J. M., &amp; Lazio, T. J. W. (2002), arXiv:astro-ph/0207156 (NE2001); Yao, J. M., Manchester, R. N., &amp; Wang, N. (2017), ApJ 835, 29 (YMW16).</p>
  </details>

  <details>
  <summary><h3>C. Hamburan Multi-Lintasan (Scattering) dan Ekor Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Pelebaran asimetris pulsa akibat ketidakhomogenan plasma rapat di sepanjang garis pandang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkirakan skala waktu hamburan τ_s serta memahami dampaknya terhadap deteksi pulsar di pusat Galaksi.</p>
  <h4>Poin bahasan</h4>
  <p>Model <em>thin screen</em> hamburan; pelebaran pulsa berupa konvolusi eksponensial exp(−t/τ_s); ketergantungan kuat terhadap frekuensi τ_s ∝ ν<sup>−4</sup> (hingga ν<sup>−4,4</sup> untuk turbulensi Kolmogorov); hamburan ekstrem ke arah Pusat Galaksi (Sgr A*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>τ_s adalah waktu hamburan khas (<em>scattering timescale</em>, s); Δν_d ≈ (2π τ_s)<sup>−1</sup> adalah lebar pita dekolerasi sintilasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekstrapolasi waktu hamburan dari frekuensi pengamatan referensi ν_0 ke frekuensi target ν dengan hukum τ_s(ν) = τ_s(ν_0) (ν/ν_0)<sup>−4,4</sup>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah pulsar memiliki τ_s = 10 ms pada ν_0 = 1,0 GHz, pada frekuensi 300 MHz (0,3 GHz) waktu hamburannya melonjak menjadi τ_s ≈ 10 ms × (0,3/1,0)<sup>−4,4</sup> ≈ 10 × 200 ≈ 2.000 ms (2 s) — mengaburkan seluruh pulsa bila periodenya &lt; 2 s! Latihan: Mengapa survei pulsar dekat Pusat Galaksi harus menggunakan frekuensi tinggi (≥ 5–10 GHz)?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada fenomenologi hamburan plasma; dinamika awan gas di Pusat Galaksi dibahas di Buku 29 dan Buku 45.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi koreksi propagasi setelah Bab 4.B dan menjadi pembatas kepekaan <em>pulsar timing</em> frekuensi rendah di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pelebaran ekor pulsa asimetris berasal dari mekanisme instrumen atau perubahan kecepatan rotasi bintang.</p>
  <p><strong>Sumber:</strong> Bhat, N. D. R., Cordes, J. M., Camilo, F., Nice, D. J., &amp; Lorimer, D. R. (2004), ApJ 605, 759–783.</p>
  </details>

  <details>
  <summary><h3>D. Rotasi Faraday dan Pengukuran Medan Magnet Galaksi (RM)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan polarisasi linear pulsar sebagai <em>probe</em> unik kekuatan medan magnet sejajar garis pandang di Bima Sakti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung <em>Rotation Measure</em> (RM) serta medan magnet antarbintang rata-rata ⟨B_∥⟩ dari kombinasi RM dan DM.</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran sudut posisi polarisasi Δψ = RM λ²; definisi RM = 0,812 ∫ n_e B_∥ dl (rad m<sup>−2</sup>, n_e dalam cm<sup>−3</sup>, B_∥ dalam μG, dl dalam pc); rumus medan magnet rata-rata tertimbang elektron ⟨B_∥⟩ = 1,232 × (RM / DM) μG; pemetaan medan magnet spiral Galaksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RM adalah <em>Rotation Measure</em> (rad m<sup>−2</sup>); B_∥ adalah komponen medan magnet sejajar garis pandang (μG).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rasio RM/DM dari pengamatan polarisasi multifrekuensi untuk mengekstrak besar dan arah (tanda positif = menuju pengamat) medan magnet Galaksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsar dengan DM = 40 pc cm<sup>−3</sup> dan RM = −65 rad m<sup>−2</sup> menunjukkan medan magnet rata-rata ⟨B_∥⟩ = 1,232 × (−65 / 40) ≈ −2,0 μG (menjauhi Bumi). Latihan: Mengapa dua pulsar dengan arah berlawanan di langit dapat menghasilkan tanda RM berbeda meski DM sama?</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai ⟨B_∥⟩ adalah rata-rata sepanjang lintasan; pembalikan arah medan lokal di antara dua awan gas dapat saling meniadakan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis polarisasi Bab 2.D dengan struktur medium antarbintang di Buku 29.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung RM tanpa memisahkan perubahan sudut instrinsik polarisasi pulsar dari efek Faraday plasma antarbintang.</p>
  <p><strong>Sumber:</strong> Manchester, R. N. (1974), ApJ 188, 637–644; Han, J. L., Manchester, R. N., Lyne, A. G., Qiao, G. J., &amp; van Straten, W. (2006), ApJ 642, 868–881.</p>
  </details>

  <details>
  <summary><h3>E. Sintilasi Difraktif dan Pengukuran Kecepatan Transversal Pulsar</h3></summary>
  <p><strong>Catatan:</strong> Perubahan cepat kecerahan radio pulsar (<em>twinkling</em> radio) untuk mengukur gerak diri dan memahami tendangan supernova.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan asal-usul <em>dynamic spectrum</em> sintilasi dan menggunakannya untuk mengestimasi kecepatan lintang pulsar.</p>
  <h4>Poin bahasan</h4>
  <p>Analog optis kelipan bintang akibat turbulensi atmosfer; pola interferensi difraktif (<em>scintles</em>) pada bidang frekuensi–waktu; skala waktu sintilasi t_d dan lebar pita Δν_d; estimasi kecepatan sintilasi v_ISS ∝ (d Δν_d)<sup>1/2</sup> / (ν t_d); konfirmasi tendangan kelahiran (<em>natal kick</em>) kecepatan tinggi (~400 km s<sup>−1</sup>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Δν_d adalah lebar pita sintilasi (MHz); t_d adalah skala waktu sintilasi (s); v_ISS adalah kecepatan sintilasi (km s<sup>−1</sup>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati pola <em>scintle</em> pada spektrum dinamis untuk memperoleh t_d dan Δν_d, lalu hubungkan dengan jarak d guna menaksir kecepatan transversal v_⊥.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika jarak pulsar diketahui d = 1 kpc dan pengukuran sintilasi menunjukkan peningkatan laju perubahan pola sebesar 2 kali lipat (t_d menjadi setengahnya) sementara Δν_d tetap, maka estimasi kecepatan transversal v_ISS meningkat 2 kali lipat. Latihan: Jelaskan mengapa <em>proper motion</em> pulsar dapat diukur pula melalui <em>pulsar timing</em> (efek Shklovskii) pada Bab 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketepatan v_ISS bergantung pada lokasi layar hamburan di sepanjang garis pandang; interferometri VLBI tetap menjadi standar emas paralaks &amp; gerak diri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian fisika propagasi Bab 4 sebelum masuk ke evolusi rotasi dan diagram P–Ṗ pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka fluktuasi sintilasi menit-ke-jam merupakan ledakan intrinsik dari permukaan bintang neutron.</p>
  <p><strong>Sumber:</strong> Cordes, J. M., &amp; Rickett, B. J. (1998), ApJ 507, 846–860; Hobbs, G., Lorimer, D. R., Lyne, A. G., &amp; Kramer, M. (2005), MNRAS 360, 974–992.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kinematika Rotasi, Periode, dan Hukum Spin-Down Dipol Magnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun perangkat matematis utama astronomi pulsar: penurunan luminositas spin-down, medan magnet dipol karakteristik, usia karakteristik, indeks pengereman, dan diagram P–Ṗ.</p>

  <details>
  <summary><h3>A. Luminositas Spin-Down dan Anggaran Energi Rotasi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan daya kinetik rotasi yang dilepaskan bintang neutron saat melambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi rotasi total E_rot dan laju pelepasan energi Ė dari parameter observasi P dan Ṗ.</p>
  <h4>Poin bahasan</h4>
  <p>Energi rotasi E_rot = ½ I ω² = 2π² I / P²; turunan waktu Ė = −I ω ω̇ = 4π² I Ṗ / P³; asumsi momen inersia kanonik I = 10<sup>38</sup> kg m² (10<sup>45</sup> g cm²); perbandingan ekstrem daya <em>spin-down</em> antara pulsar muda, normal, dan MSP.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_rot dalam joule (J); Ė dalam watt (W); I = 10<sup>38</sup> kg m² adalah nilai standar kanonik (bergantung pada massa dan EoS di Buku 42).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Ė ≈ 3,95 × 10<sup>39</sup> × (Ṗ / s s<sup>−1</sup>) × (P / s)<sup>−3</sup> W untuk konversi cepat dari data katalog.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsar pertama PSR B1919+21 (P = 1,3373 s, Ṗ = 1,348 × 10<sup>−15</sup> s s<sup>−1</sup>) memiliki Ė = 4π² × 10<sup>38</sup> × 1,348 × 10<sup>−15</sup> / (1,3373)³ ≈ 2,23 × 10<sup>24</sup> W. Sebaliknya MSP PSR J0437−4715 (P = 5,757 ms, Ṗ = 5,73 × 10<sup>−20</sup> s s<sup>−1</sup>) memiliki Ė ≈ 1,19 × 10<sup>27</sup> W — 530 kali lebih bertenaga meski Ṗ-nya 23.000 kali lebih kecil! Latihan: Hitung energi rotasi tersimpan E_rot untuk pulsar Crab (P = 0,0334 s).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai Ė hanya menjadi batas atas luminositas radiasi elektromagnetik karena sebagian besar energi mengalir sebagai angin partikel relativistik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi penurunan medan magnet dipol (Bab 5.B) dan analisis efisiensi sinar gama (Bab 10.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai Ṗ yang kecil selalu berarti daya <em>spin-down</em> Ė lebih kecil, padahal ketergantungan P<sup>−3</sup> sangat dominan.</p>
  <p><strong>Sumber:</strong> Lorimer, D. R., &amp; Kramer, M. (2004), Handbook of Pulsar Astronomy, Cambridge University Press.</p>
  </details>

  <details>
  <summary><h3>B. Formula Dipol Magnetik dan Medan Magnet Permukaan Karakteristik (B_s)</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan kehilangan energi rotasi dengan daya radiasi dipol magnetik klasik Larmor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan estimasi medan magnet dipol permukaan B_s dari P dan Ṗ serta mengenali keterbatasan asumsi vakum.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus radiasi dipol magnetik vakum Ė_dip = (2 μ₀ sin²α / 3 c³) (m² ω⁴) dalam SI atau (2 B_s² R⁶ Ω⁴ sin²α) / (3 c³) dalam CGS; penurunan rumus praktis B_s ≈ 3,2 × 10<sup>19</sup> √(P Ṗ) G (untuk R = 10 km, I = 10<sup>45</sup> g cm², sin α = 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_s adalah kuat medan magnet ekuatorial permukaan karakteristik (G); 1 G = 10<sup>−4</sup> T.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung B_s dari akar hasil kali P (s) dan Ṗ (s s<sup>−1</sup>), lalu periksa skala magnetik (MSP ~10<sup>8</sup>–10<sup>9</sup> G, pulsar normal ~10<sup>12</sup> G, magnetar ~10<sup>14</sup>–10<sup>15</sup> G).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk PSR B1919+21 (P = 1,3373 s, Ṗ = 1,348 × 10<sup>−15</sup>), B_s = 3,2 × 10<sup>19</sup> √(1,3373 × 1,348 × 10<sup>−15</sup>) ≈ 1,36 × 10<sup>12</sup> G. Untuk PSR J0437−4715 (P = 0,005757 s, Ṗ = 5,73 × 10<sup>−20</sup>), B_s ≈ 5,81 × 10<sup>8</sup> G (sekitar 2.300 kali lebih lemah). Latihan: Hitung B_s pulsar Crab (P = 0,0334 s, Ṗ = 4,21 × 10<sup>−13</sup>).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan koreksi plasma <em>force-free</em> (Bab 3.E) dan sudut kemiringan α; oleh sebab itu B_s hanya akurat hingga faktor ~2.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan hasil Ė dari Bab 5.A dan mendasari pembacaan garis kontur diagonal pada diagram P–Ṗ (Bab 5.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan B_s = 3,2 × 10<sup>19</sup> √(P Ṗ) sebagai pengukuran spektroskopi langsung kuat medan di kutub magnetik.</p>
  <p><strong>Sumber:</strong> Ostriker, J. P., &amp; Gunn, J. E. (1969), ApJ 157, 1395–1417; Spitkovsky, A. (2006), ApJL 648, L51–L54.</p>
  </details>

  <details>
  <summary><h3>C. Usia Karakteristik (τ_c) dan Asumsi Periode Awal</h3></summary>
  <p><strong>Catatan:</strong> Menaksir usia pulsar dari rasio periode dan laju perlambatannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan usia karakteristik τ_c dan mengidentifikasi kondisi ketika τ_c meleset jauh dari usia sejati.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum pangkat <em>spin-down</em> ω̇ = −K ω<sup>n</sup>; integrasi analitik t = [P / ((n−1) Ṗ)] [1 − (P₀/P)<sup>n−1</sup>]; untuk dipol murni (n = 3) dan P₀ ≪ P diperoleh usia karakteristik τ_c = P / (2 Ṗ); perbandingan τ_c Crab (1.257 tahun) terhadap usia sejarah SN 1054 (~970 tahun).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>τ_c adalah usia karakteristik (tahun atau s); P₀ adalah periode rotasi saat kelahiran bintang neutron.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung τ_c = P / (2 Ṗ) dalam detik lalu bagi 3,1557 × 10<sup>7</sup> s tahun<sup>−1</sup>; bila usia sejati t diketahui, balikkan rumus untuk memperkirakan periode awal P₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsar Crab memiliki P = 0,0334 s dan Ṗ = 4,21 × 10<sup>−13</sup> s s<sup>−1</sup>, sehingga τ_c = 0,0334 / (2 × 4,21 × 10<sup>−13</sup>) = 3,967 × 10<sup>10</sup> s ≈ 1.257 tahun. Karena usia sejati supernova tahun 1054 adalah ~970 tahun (pada 2024), selisihnya menunjukkan P₀ tidak nol (~19 ms). Latihan: Mengapa τ_c MSP bisa mencapai 1–10 miliar tahun?</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi n = 3 konstan dan medan magnet tak berubah tidak berlaku bagi pulsar muda ber-<em>glitch</em> atau MSP yang mengalami koreksi Shklovskii.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5.B ke analisis indeks pengereman n (Bab 5.D) dan evolusi usia nyata (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap τ_c = P/(2Ṗ) adalah umur biologis eksak sebuah pulsar sejak supernova kelahirannya.</p>
  <p><strong>Sumber:</strong> Lyne, A. G., &amp; Graham-Smith, F. (2012), Pulsar Astronomy (4th ed.), Cambridge University Press.</p>
  </details>

  <details>
  <summary><h3>D. Indeks Pengereman (Braking Index, n) dari Turunan Frekuensi Kedua</h3></summary>
  <p><strong>Catatan:</strong> Parameter diagnostik krusial untuk menguji fisika torsi pengereman bintang neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus indeks pengereman n = ν ν̈ / ν̇² dan memaknai arti nilai n &lt; 3.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi dari ω̇ = −K ω<sup>n</sup> sehingga n = ω ω̈ / ω̇² = ν ν̈ / ν̇² = 2 − (P P̈ / Ṗ²); nilai teoretis: n = 3 (dipol magnetik murni), n = 5 (radiasi kuadrupol gelombang gravitasi), n = 1 (angin partikel dominan); pengamatan nyata hampir seluruhnya n &lt; 3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ν = 1/P adalah frekuensi rotasi (Hz); ν̇ (Hz s<sup>−1</sup>) dan ν̈ (Hz s<sup>−2</sup>) adalah turunan pertama dan kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur ν, ν̇, dan ν̈ pada rentang panjang antar-<em>glitch</em>, lalu hitung n = ν ν̈ / ν̇² beserta ketidakpastiannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah pulsar muda memiliki ν = 30 Hz, ν̇ = −3,8 × 10<sup>−10</sup> Hz s<sup>−1</sup>, dan ν̈ = 1,2 × 10<sup>−20</sup> Hz s<sup>−2</sup>, maka n = (30 × 1,2 × 10<sup>−20</sup>) / (−3,8 × 10<sup>−10</sup>)² = 3,6 × 10<sup>−19</sup> / 1,444 × 10<sup>−19</sup> ≈ 2,49 (konsisten dengan Crab n ≈ 2,51). Latihan: Mengapa mengukur n untuk MSP hampir mustahil dilakukan?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada penurunan definisi; observasi empiris 45 tahun Crab dan Vela disajikan secara rinci pada Bab 6.A.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan matematis langsung menuju Bab 6 (Penyimpangan Spin-Down).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai n &lt; 3 membuktikan kesalahan pengukuran instrumen atau gagalnya hukum kekekalan momentum sudut.</p>
  <p><strong>Sumber:</strong> Lyne, A. G., Pritchard, R. S., &amp; Smith, F. G. (1993), MNRAS 265, 1003–1012.</p>
  </details>

  <details>
  <summary><h3>E. Diagram P–Ṗ: Peta Evolusi Populasi Pulsar</h3></summary>
  <p><strong>Catatan:</strong> Diagram Hertzsprung–Russell versi astronomi pulsar untuk memvisualisasikan seluruh keluarga bintang neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca garis kontur B_s, τ_c, dan Ė pada diagram log P vs log Ṗ serta melacak lintasan evolusi pulsar.</p>
  <h4>Poin bahasan</h4>
  <p>Sumbu horizontal log P (1 ms hingga 100 s), sumbu vertikal log Ṗ (10<sup>−22</sup> hingga 10<sup>−10</sup> s s<sup>−1</sup>); gugus utama pulsar normal (P ~ 0,5 s, Ṗ ~ 10<sup>−15</sup>), gugus MSP di pojok kiri bawah (P ~ 3 ms, Ṗ ~ 10<sup>−20</sup>), pulsar muda di kiri atas, dan magnetar di kanan atas; garis <em>death line</em> di kanan bawah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan dipol konstan (B_s tetap) bergerak ke kanan bawah mengikuti kemiringan Ṗ ∝ P<sup>−1</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot koordinat (P, Ṗ) sebuah pulsar pada diagram, lalu tentukan kelas populasinya, estimasi orde B_s, τ_c, dan arah lintasan evolusinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memindahkan pulsar dari P = 0,03 s (Ṗ = 4 × 10<sup>−13</sup>) menuju kanan bawah dengan B_s konstan (P × Ṗ = 1,2 × 10<sup>−14</sup>) berarti saat mencapai P = 0,3 s (10 kali lebih lambat), laju perlambatannya turun 10 kali menjadi Ṗ = 4 × 10<sup>−14</sup> s s<sup>−1</sup>. Latihan: Di kuadran mana pulsar <em>recycled</em> MSP berada, dan mengapa jalurnya tidak berasal dari lintasan langsung pulsar muda?</p>
  <h4>Batas Cakupan</h4>
  <p>Posisi Ṗ pada diagram dapat terkontaminasi oleh efek kinematika Shklovskii dan percepatan Galaksi untuk MSP (dibahas pada Bab 11.C).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 5 dan menjadi peta rujukan taksonomi Bab 7–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan pergerakan pulsar di diagram P–Ṗ hanya sebagai satu garis lurus tunggal dari kiri atas ke kiri bawah.</p>
  <p><strong>Sumber:</strong> Manchester, R. N., Hobbs, G. B., Teoh, A., &amp; Hobbs, M. (2005), AJ 129, 1993–2006 (ATNF Pulsar Catalogue).</p>
  </details>
  <details>
  <summary><h3>F. Usia Karakteristik versus Usia Sejati dan Asosiasi Sisa Supernova</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji keandalan usia karakteristik dipol magnetik terhadap usia sejati pulsar yang diketahui secara independen dari catatan sejarah maupun kinematika sisa supernova.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan hubungan antara usia sejati pulsar, indeks pengereman konstan, dan periode rotasi awal, serta mengevaluasi penyimpangan usia karakteristik pada pulsar muda.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi hukum <em>spin-down</em> daya untuk indeks pengereman konstan <em>n</em> &ne; 1; kondisi asumsi yang melandasi usia karakteristik &tau;<sub>c</sub> = <em>P</em>/(2<em>P&#775;</em>) yaitu <em>n</em> = 3 dan <em>P</em><sub>0</sub> &laquo; <em>P</em>; kasus klasik pulsar Kepiting (PSR B0531+21) dengan ledakan historis 1054 M; serta sumber bias seperti peluruhan medan magnet dan variasi sudut kemiringan &alpha;.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&tau;: usia sejati pulsar (s atau tahun); &tau;<sub>c</sub> = <em>P</em>/(2<em>P&#775;</em>): usia karakteristik dipol (tahun); <em>P</em><sub>0</sub>: periode rotasi awal saat kelahiran pulsar (ms); <em>n</em>: indeks pengereman (<em>braking index</em>); &alpha;: sudut kemiringan antara sumbu rotasi dan sumbu dipol magnetik (rad atau derajat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari &nu;&#775; = &minus;<em>K</em>&nu;<sup><em>n</em></sup> dengan <em>K</em> konstan dan <em>n</em> &ne; 1, integrasi memberikan usia sejati &tau; = [<em>P</em> / ((<em>n</em> &minus; 1)<em>P&#775;</em>)] [1 &minus; (<em>P</em><sub>0</sub>/<em>P</em>)<sup><em>n</em>&minus;1</sup>]. Prosedur evaluasi: (1) hitung &tau;<sub>c</sub> dari data <em>P</em> dan <em>P&#775;</em> terkini; (2) bandingkan dengan usia independen (catatan historis atau ekspansi sisa supernova); (3) gunakan <em>n</em> terukur untuk mengestimasi batas atas <em>P</em><sub>0</sub>; (4) laporkan selisih sebagai indikator keterbatasan model dipol vakum murni.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsar Kepiting (PSR B0531+21) memiliki <em>P</em> &approx; 33,4 ms dan <em>P&#775;</em> &approx; 4,21 &times; 10<sup>&minus;13</sup> s s<sup>&minus;1</sup>, sehingga &tau;<sub>c</sub> &approx; 1.260 tahun—lebih tua daripada usia sejatinya (&approx; 972 tahun pada 2026 sejak supernova 1054 M). Dengan <em>n</em> = 2,51 (Lyne, Pritchard, &amp; Smith 1993), persamaan usia sejati memberikan periode awal <em>P</em><sub>0</sub> &approx; 19 ms. Latihan: Tunjukkan bahwa untuk <em>n</em> = 3 dan <em>P</em><sub>0</sub> = 0,5<em>P</em>, usia karakteristik melebih-lebihkan usia sejati sebesar 33%.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembandingan usia rotasional dan kalibrasi kinematika sisa supernova tanpa membahas fisika ledakan inti besi atau nukleosintesis supernova (cakupan Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan hukum <em>spin-down</em> dari Subbab A–E Bab 5 dan menyiapkan dasar untuk analisis penyimpangan <em>n</em> akibat <em>glitch</em> pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan usia karakteristik &tau;<sub>c</sub> secara langsung dengan usia kronologis pulsar muda tanpa memeriksa kemungkinan bahwa <em>P</em><sub>0</sub> sebanding dengan <em>P</em> saat ini atau <em>n</em> &lt; 3.</p>
  <p><strong>Sumber:</strong> Lyne, A. G., Pritchard, R. S., &amp; Smith, F. G. (1993), <em>MNRAS</em> 265, 1003–1012; Lyne, A. G. &amp; Graham-Smith, F. (2012), <em>Pulsar Astronomy</em> (ed. 4, Cambridge University Press).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Penyimpangan Spin-Down: Glitch, Timing Noise, dan Evolusi Medan Magnet</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyimpangan rotasi pulsar dari model dipol mulus akibat dinamika superfluida interior serta ketidakstabilan magnetosfer.</p>

  <details>
  <summary><h3>A. Pengamatan Indeks Pengereman Crab (2,51) dan Vela (1,4)</h3></summary>
  <p><strong>Catatan:</strong> Temuan observasi puluhan tahun yang membuktikan mekanisme pengereman pulsar tidak sesederhana dipol vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dataset panjang rotasi pulsar muda dan merangkum mekanisme fisis di balik n &lt; 3.</p>
  <h4>Poin bahasan</h4>
  <p>Pemantauan 45 tahun Jodrell Bank (1968–2013) pada Crab PSR B0531+21: n_obs = 2,51(1) antar-<em>glitch</em> dan rata-rata n = 2,342(1) termasuk <em>glitch</em>; Vela PSR B0833−45: n = 1,4 ± 0,2; PSR B1509−58: n = 2,839 ± 0,001; penjelasan teoretis: angin partikel, perubahan sudut α, evolusi momen inersia I(t), atau pertumbuhan medan magnet.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n_obs adalah indeks pengereman terukur antar-<em>glitch</em>; d_o dan f_o menyatakan fraksi kontribusi radiasi dipol vs angin partikel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan n_obs terhadap prediksi n = 3 untuk menaksir porsi non-dipol atau laju evolusi efektif medan magnet Ḃ/B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk indeks pengereman efektif akibat perubahan medan magnet, n = 3 − 4 τ_c (Ḃ/B). Jika pulsar Crab memiliki n = 2,51 dan τ_c = 1.257 tahun, diperlukan pertumbuhan medan magnet semu Ḃ/B = (3 − 2,51)/(4 × 1.257) ≈ 9,7 × 10<sup>−5</sup> tahun<sup>−1</sup> (~0,01% per tahun) bila seluruh deviasi berasal dari evolusi medan. Latihan: Mengapa <em>glitch</em> berulang memperkecil nilai indeks pengereman rata-rata jangka panjang Crab dari 2,51 menjadi 2,342?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada fenomenologi pengereman rotasi; model dinamo interior dibahas pada Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan penurunan formal n pada Bab 5.D dan mengarah ke fenomena <em>glitch</em> (Bab 6.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh penyimpangan n &lt; 3 hanya disebabkan oleh satu mekanisme tunggal di semua pulsar.</p>
  <p><strong>Sumber:</strong> Lyne, A. G., Jordan, C. A., Graham-Smith, F., Espinoza, C. M., Stappers, B. W., &amp; Weltevrede, P. (2015), MNRAS 446, 857–864.</p>
  </details>

  <details>
  <summary><h3>B. Glitch Rotasi: Lompatan Frekuensi Spontan</h3></summary>
  <p><strong>Catatan:</strong> Percepatan putaran bintang neutron secara tiba-tiba yang menyingkap keberadaan superfluida neutron di kerak dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung magnitudo fraksional <em>glitch</em> Δν/ν dan menjelaskan mekanisme <em>vortex unpinning</em> superfluida.</p>
  <h4>Poin bahasan</h4>
  <p>Besaran tipikal Δν/ν ~ 10<sup>−9</sup> hingga 10<sup>−6</sup> (glitch raksasa Vela); model transfer momentum sudut dari <em>quantized vortices</em> superfluida neutron di kerak dalam ke kerak luar padat (Anderson &amp; Itoh 1975); statistik ratusan <em>glitch</em> pada katalog Espinoza et al. (2011); hubungan frekuensi <em>glitch</em> dengan usia pulsar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Δν/ν adalah ukuran fraksional lonjakan frekuensi; Δν̇/ν̇ adalah lonjakan laju perlambatan sesaat pasca-<em>glitch</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur perbedaan frekuensi sebelum dan sesudah lompatan pada deret waktu TOA untuk menentukan Δν/ν dan nilai parameter pemulihan Q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <em>glitch</em> khas Vela (ν ≈ 11,2 Hz) dengan Δν/ν = 2 × 10<sup>−6</sup>, lonjakan frekuensinya adalah Δν = 2,24 × 10<sup>−5</sup> Hz, setara perubahan periode ΔP = −P (Δν/ν) ≈ −0,18 μs yang terjadi dalam hitungan &lt; 40 detik! Latihan: Mengapa <em>glitch</em> hampir tidak pernah teramati pada MSP tua?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada tanda pengamatan <em>timing</em> dan mekanisme fisis makroskopis; fisika kuantum superfluida <sup>1</sup>S<sub>0</sub> dan <sup>3</sup>P<sub>2</sub> dibahas di Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6.A ke relaksasi pasca-<em>glitch</em> (Bab 6.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <em>glitch</em> disebabkan oleh tumbukan asteroid pada setiap pulsar muda seperti Vela.</p>
  <p><strong>Sumber:</strong> Espinoza, C. M., Lyne, A. G., Stappers, B. W., &amp; Kramer, M. (2011), MNRAS 414, 1679–1704; Anderson, P. W., &amp; Itoh, N. (1975), Nature 256, 25–27.</p>
  </details>

  <details>
  <summary><h3>C. Pemulihan Pasca-Glitch dan Model Dua-Komponen</h3></summary>
  <p><strong>Catatan:</strong> Relaksasi eksponensial frekuensi rotasi menuju laju perlambatan baru setelah lompatan <em>glitch</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan model dua-komponen Baym et al. (1969) untuk mengekstrak konstanta waktu pemulihan τ_d dan fraksi momen inersia superfluida.</p>
  <h4>Poin bahasan</h4>
  <p>Model kerak–superfluida terkopel lemah; persamaan Δν(t) = Δν_p + Δν_d exp(−t/τ_d); parameter pemulihan Q = Δν_d / (Δν_p + Δν_d); fraksi momen inersia I_sf / I_total ≈ 1–2% untuk kerak dalam Vela; implikasi terhadap kekakuan EoS bintang neutron.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q adalah fraksi pemulihan <em>glitch</em> (0 ≤ Q ≤ 1); τ_d adalah waktu relaksasi eksponensial (hari hingga ratusan hari).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan data residu frekuensi pasca-<em>glitch</em> menggunakan fungsi eksponensial peluruhan untuk mengekstrak τ_d dan Q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu <em>glitch</em> menghasilkan lonjakan awal total Δν = 1,0 × 10<sup>−5</sup> Hz dan komponen permanen tersisa Δν_p = 8,0 × 10<sup>−6</sup> Hz setelah relaksasi τ_d = 50 hari, maka komponen meluruh Δν_d = 2,0 × 10<sup>−6</sup> Hz dan Q = 2,0 / 10,0 = 0,20 (20% pulih). Latihan: Apa makna fisis bila suatu <em>glitch</em> memiliki Q ≈ 0 (hampir tidak ada pemulihan)?</p>
  <h4>Batas Cakupan</h4>
  <p>Model dua-komponen merupakan penyederhanaan; data modern Vela memerlukan beberapa konstanta waktu τ_d simultan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan <em>glitch</em> Bab 6.B sebelum menganalisis derau kuasi-acak pada Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan frekuensi rotasi pulsar langsung kembali 100% ke lintasan sebelum <em>glitch</em>.</p>
  <p><strong>Sumber:</strong> Baym, G., Pethick, C., Pines, D., &amp; Ruderman, M. (1969), Nature 224, 872–874.</p>
  </details>

  <details>
  <summary><h3>D. Timing Noise, Mode Changing, dan Nulling</h3></summary>
  <p><strong>Catatan:</strong> Fluktuasi putaran lambat kuasi-acak serta peralihan keadaan magnetosfer yang teramati pada skala detik hingga tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan <em>timing noise</em> intrinsik pulsar dari efek propagasi plasma maupun gelombang gravitasi.</p>
  <h4>Poin bahasan</h4>
  <p><em>Timing noise</em> sebagai <em>red noise</em> rotasi beramplitudo lebih besar pada pulsar muda (ν̇ tinggi); temuan Lyne et al. (2010) tentang keterkaitan langsung <em>timing noise</em> dengan perubahan bentuk profil pulsa (perpindahan status magnetosfer); fenomena <em>nulling</em> (hilangnya pulsa sementara selama beberapa hingga ribuan periode).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode changing adalah peralihan mendadak antara dua atau lebih profil pulsa rata-rata stabil; <em>nulling fraction</em> (NF) adalah persentase periode tanpa emisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur korelasi silang antara residu waktu tiba Δt(t) dan lebar pulsa W_50(t) atau nilai Ṗ(t) pada deret waktu multi-tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah pulsar diamati selama 10.000 rotasi dan tidak memancarkan pulsa pada 1.500 rotasi di antaranya, maka <em>nulling fraction</em>-nya adalah NF = 1.500 / 10.000 = 15%. Latihan: Mengapa korelasi antara perubahan Ṗ dan perubahan profil pulsa membuktikan asal magnetosferik bagi <em>timing noise</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada fenomenologi rotasi; pemodelan statistik <em>red noise</em> untuk PTA dibahas secara matematis pada Bab 17.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan dinamika magnetosfer Bab 3 dengan batasan jam presisi di Bab 12 dan PTA di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap pola bergelombang (<em>red noise</em>) dalam residu waktu tiba pulsar adalah sinyal gelombang gravitasi.</p>
  <p><strong>Sumber:</strong> Lyne, A., Hobbs, G., Kramer, M., Stairs, I., &amp; Stappers, B. (2010), Science 329, 408–412.</p>
  </details>

  <details>
  <summary><h3>E. Peluruhan Medan Magnet dan Umur Aktif Pulsar Radio</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme disipasi Ohmik, hanyutan Hall, dan penguburan medan selama jutaan tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa medan magnet pulsar muda (~10<sup>12</sup> G) berbeda jauh dari MSP (~10<sup>8</sup> G).</p>
  <h4>Poin bahasan</h4>
  <p>Difusi Ohmik di kerak luar (skala waktu τ_Ohm ~ 10<sup>6</sup>–10<sup>7</sup> tahun bergantung resistivitas konduktivitas listrik); hanyutan Hall non-linear (τ_Hall); difusi ambipolar di inti; penguburan medan (<em>field burial</em>) akibat akresi materi dalam sistem biner LMXB yang menurunkan medan magnet permukaan efektif menjadi ~10<sup>8</sup> G.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>τ_Ohm = 4π σ_c L² / c² adalah skala waktu peluruhan Ohmik; σ_c adalah konduktivitas listrik kerak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan skala waktu peluruhan Ohmik terhadap umur aktif radio (~10<sup>7</sup>–10<sup>8</sup> tahun) dan bandingkan terhadap kasus akresi biner.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsar terisolasi bermedan 10<sup>12</sup> G mengalami sedikit peluruhan selama 10<sup>7</sup> tahun pertama, tetapi jika bergabung dalam biner LMXB dan menerima akresi ~0,1 M<sub>☉</sub>, medan efektifnya dapat ditekan hingga faktor ~1.000–10.000 menjadi ~10<sup>8</sup>–10<sup>9</sup> G sehingga menjadi MSP. Latihan: Sebutkan perbedaan utama antara peluruhan Ohmik intrinsik dan penguburan medan akibat akresi.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme mikroskopis transportasi muatan dalam kerak padat bintang neutron dibahas pada Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mengantar langsung ke taksonomi populasi pulsar (Bab 7) serta skenario <em>recycling</em> (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua pulsar milidetik terlahir langsung dengan medan 10<sup>8</sup> G dari ledakan supernova.</p>
  <p><strong>Sumber:</strong> Goldreich, P., &amp; Reisenegger, A. (1992), ApJ 395, 250–258; Cumming, A., Zweibel, E., &amp; Bildsten, L. (2001), ApJ 557, 958–966.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Taksonomi Pulsar Radio: Muda, Normal, dan Transien</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengelompokkan keragaman populasi pulsar radio di Bima Sakti berdasarkan posisi di diagram P–Ṗ, asosiasi sisa supernova, dan sifat transiennya.</p>

  <details>
  <summary><h3>A. Pulsar Muda dan Asosiasi Sisa Supernova (SNR)</h3></summary>
  <p><strong>Catatan:</strong> Ciri observasional bintang neutron berusia di bawah 100.000 tahun yang masih berada di dalam cangkang supernova kelahirannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kriteria asosiasi fisis antara pulsar muda dan sisa supernova (SNR) serta mengukur kecepatan lahirnya.</p>
  <h4>Poin bahasan</h4>
  <p>Ciri: P ~ 15–100 ms, Ṗ ~ 10<sup>−14</sup>–10<sup>−12</sup> s s<sup>−1</sup>, τ_c &lt; 10<sup>5</sup> tahun, Ė &gt; 10<sup>28</sup> W; contoh klasik Crab, Vela, dan PSR B1509−58; uji asosiasi posisi, jarak (DM vs serapan H I), dan usia; tendangan kelahiran (<em>natal kick</em>) menyebabkan pulsar muda keluar dari pusat SNR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>v_⊥ = d_off / t_SNR adalah kecepatan transversal relatif terhadap pusat geometris SNR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung offset sudut θ_off pulsar dari pusat SNR, konversi ke jarak fisik d_off = d θ_off, lalu bagi usia SNR t_SNR untuk memperoleh v_⊥.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsar yang bergeser sejauh d_off = 5 pc dari pusat SNR berusia t_SNR = 10.000 tahun (3,156 × 10<sup>11</sup> s) memiliki kecepatan proyeksi v_⊥ = (5 × 3,086 × 10<sup>16</sup> m) / (3,156 × 10<sup>11</sup> s) ≈ 489 km s<sup>−1</sup>. Latihan: Mengapa sangat jarang menemukan pulsar berusia &gt; 10<sup>6</sup> tahun masih berada di dalam SNR?</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian evolusi hidrodinamika cangkang sisa supernova (Sedov–Taylor) dibahas pada Buku 27 dan Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan bukti historis Crab (Bab 1.D) dan mengaitkan diagram P–Ṗ (Bab 5.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan asosiasi pulsar–SNR hanya dari kedekatan proyeksi sudut di langit tanpa memverifikasi jarak dan usia.</p>
  <p><strong>Sumber:</strong> Kaspi, V. M., &amp; Helfand, D. J. (2002), ASP Conf. Ser. 271, 3–22; Faucher-Giguère, C.-A., &amp; Kaspi, V. M. (2006), ApJ 643, 332–355.</p>
  </details>

  <details>
  <summary><h3>B. Pulsar Radio Normal (Terisolasi)</h3></summary>
  <p><strong>Catatan:</strong> Mayoritas penghuni katalog pulsar: bintang neutron berotasi sedang yang terlepas dari sistem biner induknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan distribusi periode, luminositas radio, serta tinggi skala z populasi pulsar normal di piringan Galaksi.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang khas P ~ 0,1–2 s, Ṗ ~ 10<sup>−16</sup>–10<sup>−14</sup> s s<sup>−1</sup>, B_s ~ 10<sup>11</sup>–10<sup>13</sup> G; tinggi skala vertikal z ~ 300–600 pc (lebih tebal daripada bintang masif OB ~50–100 pc akibat tendangan supernova); fungsi luminositas radio L_1400.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>z adalah jarak tegak lurus dari bidang ekuator Galaksi (pc); L_1400 = S_1400 d² adalah pseudo-luminositas radio pada 1.400 MHz (mJy kpc²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pseudo-luminositas radio L_1400 dan waktu migrasi vertikal t_z ≈ |z| / v_z untuk membandingkan terhadap τ_c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsar normal pada jarak d = 2,5 kpc dengan kerapatan fluks rata-rata S_1400 = 1,2 mJy memiliki pseudo-luminositas L_1400 = 1,2 × (2,5)² = 7,5 mJy kpc². Jika berada di ketinggian z = 400 pc dengan kecepatan vertikal v_z = 200 km s<sup>−1</sup> (~205 pc/juta tahun), waktu tempuhnya ~2 juta tahun. Latihan: Mengapa sebagian besar pulsar radio terisolasi tidak memiliki bintang pasangan?</p>
  <h4>Batas Cakupan</h4>
  <p>Distribusi observasional dipengaruhi kuat oleh bias survei (<em>Malmquist bias</em>) dan faktor <em>beaming</em> (Bab 2.E).</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan pembanding bagi kelompok transien (Bab 7.C) dan MSP daur ulang (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pseudo-luminositas L_1400 = S_1400 d² sudah sama dengan luminositas bolometrik sejati tanpa memperhitungkan faktor <em>beaming</em>.</p>
  <p><strong>Sumber:</strong> Faucher-Giguère, C.-A., &amp; Kaspi, V. M. (2006), ApJ 643, 332–355; Lorimer, D. R. et al. (2006), MNRAS 372, 777–800.</p>
  </details>

  <details>
  <summary><h3>C. RRATs dan Pulsar Berperiode Ultra-Panjang</h3></summary>
  <p><strong>Catatan:</strong> Bintang neutron pemancar semburan radio sporadis serta penemuan sumber berperiode puluhan detik hingga menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan <em>Rotating Radio Transients</em> (RRATs) dari <em>Fast Radio Bursts</em> (FRBs) dan menjelaskan keberadaan pulsar berperiode ultra-panjang.</p>
  <h4>Poin bahasan</h4>
  <p>RRATs (McLaughlin et al. 2006): hanya memancarkan satu pulsa tunggal setiap beberapa menit hingga jam namun kelipatan periodenya tetap koheren (P ~ 0,4–7 s); pulsar ultra-panjang seperti PSR J0901−4046 (P = 75,9 s, Caleb et al. 2022) yang menantang garis <em>death line</em> klasik; pencarian pulsa tunggal (<em>single-pulse search</em>) vs FFT.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RRATs adalah kelas pulsar yang dideteksi melalui semburan pulsa tunggal (<em>single pulses</em>) ber-S/N tinggi alih-alih transformasi Fourier (FFT).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan faktor persekutuan terbesar (GCD) dari selisih waktu tiba beberapa semburan berurutan untuk mengekstrak periode rotasi P RRAT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tiga semburan RRAT tercatat pada t = 0 s, 12,6 s, dan 33,6 s, maka selisih waktunya 12,6 s dan 21,0 s. Faktor persekutuan terbesar kedua selisih (menguji pembagi umum) adalah P = 4,2 s (3 dan 5 putaran). Latihan: Mengapa pencarian FFT konvensional sering gagal mendeteksi RRATs?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada bintang neutron Galaktik; fenomena FRB ekstragalaktik tidak dibahas mendalam di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas peta keragaman sebelum menganalisis batas mati pancaran radio pada Bab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan RRATs dengan FRBs hanya karena keduanya ditemukan lewat algoritma pencarian pulsa tunggal.</p>
  <p><strong>Sumber:</strong> McLaughlin, M. A. et al. (2006), Nature 439, 817–820; Caleb, M. et al. (2022), Nature Astronomy 6, 828–836.</p>
  </details>

  <details>
  <summary><h3>D. Death Line dan Penghentian Emisi Radio Koheren</h3></summary>
  <p><strong>Catatan:</strong> Batas bawah di diagram P–Ṗ tempat beda potensial di atas tutup kutub tak lagi sanggup memicu kaskade pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan ketaksamaan <em>death line</em> sederhana dari syarat tegangan akselerasi tutup kutub.</p>
  <h4>Poin bahasan</h4>
  <p>Potensial maksimum polar cap ΔΦ_max ≈ (B_s R_NS³ Ω²) / (2 c²) ≈ 6,6 × 10<sup>12</sup> (B_12 / P²) V; batas minimum produksi pasangan ΔΦ_min ~ 10<sup>12</sup> V; membentuk garis kemiringan di diagram P–Ṗ (B/P² ≈ 0,17 × 10<sup>12</sup> G s<sup>−2</sup>); <em>death valley</em> akibat variasi geometri multipol dan sudut kemiringan α.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_12 = B_s / 10<sup>12</sup> G; <em>death valley</em> adalah zona transisi lebar tempat beberapa pulsar masih bertahan sementara lainnya padam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan B_s dan P ke rasio B_12 / P² untuk menguji apakah sebuah pulsar berada di atas atau di bawah <em>death line</em> klasik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsar normal dengan B_12 = 1,0 dan P = 1,0 s memiliki B_12 / P² = 1,0 (&gt; 0,17, jauh di atas <em>death line</em>). Bila melambat hingga P = 3,0 s dengan B tetap, rasionya turun menjadi 1,0 / 9 = 0,11 (&lt; 0,17, memasuki <em>death valley</em>). Latihan: Mengapa penemuan pulsar seperti PSR J0901−4046 (P = 75,9 s) memaksa revisi model <em>death line</em> dipol murni?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ambang produksi pasangan radio; pendinginan termal bintang neutron pasca-<em>death line</em> dibahas di Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan kaskade pasangan Bab 3.D dengan diagram P–Ṗ Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bintang neutron musnah atau berhenti berputar saat melintasi <em>death line</em>.</p>
  <p><strong>Sumber:</strong> Chen, K., &amp; Ruderman, M. (1993), ApJ 402, 264–270; Zhang, B., Harding, A. K., &amp; Muslimov, A. G. (2000), ApJL 531, L135–L138.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan Populasi Radio, Sinar-X, dan Magnetar</h3></summary>
  <p><strong>Catatan:</strong> Sintesis parameter pembeda utama antara pulsar bertenaga rotasi, bertenaga akresi, dan bertenaga medan magnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sumber energi dominan pada ketiga keluarga bintang neutron aktif melalui perbandingan Ė, L_X, dan B_s.</p>
  <h4>Poin bahasan</h4>
  <p>Pulsar bertenaga rotasi (<em>rotation-powered</em>): L_radio ≪ L_X ≤ Ė; pulsar sinar-X akresi (<em>accretion-powered</em>): L_X = G M Ṁ / R ≫ Ė; magnetar (<em>magnetically powered</em>): B_s ~ 10<sup>14</sup>–10<sup>15</sup> G, L_X &gt; Ė dari peluruhan medan magnet.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L_X adalah luminositas sinar-X (W); Ṁ adalah laju akresi massa (kg s<sup>−1</sup>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan luminositas radiasi teramati L_bol terhadap daya <em>spin-down</em> Ė: jika L_bol &gt; Ė, sumber energi utama bukan rotasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Magnetar klasik dengan P = 8,0 s dan Ṗ = 1,0 × 10<sup>−11</sup> s s<sup>−1</sup> memiliki Ė = 4π² × 10<sup>38</sup> × 10<sup>−11</sup> / 8³ ≈ 7,7 × 10<sup>25</sup> W, namun luminositas sinar-X persistennya bisa mencapai ~10<sup>28</sup> W — lebih dari 100 kali Ė! Ini membuktikan adanya sumber energi magnetik. Latihan: Tentukan rasio L_X/Ė bagi sebuah pulsar Crab muda yang memancarkan L_X ≈ 10<sup>30</sup> W.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian fisika letusan <em>giant flare</em> magnetar di luar cakupan utama buku ini dan dirujuk ke Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta penghubung menuju Bab 8 (MSP), Bab 9 (Pulsar Sinar-X), dan Bab 10 (Pulsar Sinar Gama).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh bintang neutron yang memancarkan pulsa sinar-X pasti digerakkan oleh energi rotasi.</p>
  <p><strong>Sumber:</strong> Kaspi, V. M., &amp; Beloborodov, A. M. (2017), ARA&amp;A 55, 261–301.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pulsar Milidetik (Millisecond Pulsars) dan Skenario Daur Ulang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas populasi pulsar berputar tercepat di alam semesta, mekanisme percepatan ulang (<em>recycling</em>) melalui akresi biner, serta sistem <em>spider pulsars</em>.</p>

  <details>
  <summary><h3>A. Penemuan PSR B1937+21 (1982) dan Rekor PSR J1748−2446ad (716 Hz)</h3></summary>
  <p><strong>Catatan:</strong> Tonggak penemuan kelas pulsar dengan periode rotasi hanya beberapa milidetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kecepatan khatulistiwa dan radius silinder cahaya pulsar milidetik ekstrem.</p>
  <h4>Poin bahasan</h4>
  <p>Penemuan MSP pertama PSR B1937+21 (Backer et al. 1982, P = 1,558 ms, 642 Hz); rekor tercepat terukur saat ini PSR J1748−2446ad di gugus bola Terzan 5 (Hessels et al. 2006, f = 716,35556 Hz, P = 1,39595 ms); runner-up PSR J0952−0607 (707 Hz, Bassa et al. 2017); batas empiris ~716 Hz vs batas Keplerian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>v_eq = 2π R_NS / P adalah kecepatan linear permukaan di khatulistiwa bintang neutron (m s<sup>−1</sup>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung v_eq/c untuk R_NS = 12 km dan bandingkan periode observasi P terhadap batas kestabilan Keplerian P_K (~0,46–0,7 ms tergantung EoS).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada PSR J1748−2446ad (P = 1,39595 ms) dengan asumsi radius R_NS = 12 km, kecepatan ekuatornya v_eq = 2π × 1,2 × 10<sup>4</sup> / 1,39595 × 10<sup>−3</sup> ≈ 54.012 km s<sup>−1</sup> ≈ 0,18 c! Radius silinder cahayanya hanya R_LC ≈ 66,6 km. Latihan: Mengapa tidak ditemukan pulsar radio yang berputar lebih cepat dari ~716 Hz meski batas pecah Keplerian lebih rendah?</p>
  <h4>Batas Cakupan</h4>
  <p>Kendala pengereman gelombang gravitasi (<em>r-modes</em> atau eliptisitas kerak) sebagai batas spin-up dirujuk singkat ke Buku 42 dan 46.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan batas Keplerian Bab 1.B menuju teori akresi daur ulang pada Bab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira MSP adalah pulsar sangat muda yang baru lahir kemarin dari supernova berotasi sangat cepat.</p>
  <p><strong>Sumber:</strong> Backer, D. C., Kulkarni, S. R., Heiles, C., Davis, M. M., &amp; Goss, W. M. (1982), Nature 300, 615–618; Hessels, J. W. T. et al. (2006), Science 311, 1901–1904.</p>
  </details>

  <details>
  <summary><h3>B. Mekanisme Recycling dalam Sistem Biner Sinar-X Bermassa Rendah (LMXB)</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana bintang neutron tua yang sudah mati kembali 'hidup' sebagai pulsar milidetik melalui akresi materi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan transfer momentum sudut pada LMXB serta periode kesetimbangan (<em>equilibrium spin period</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Evolusi pasangan biner: bintang pendamping mengisi <em>Roche lobe</em> dan mengalirkan piringan akresi; percepatan putaran (<em>spin-up</em>) ketika radius magnetosfer r_m ≤ radius korotasi r_co; penurunan medan magnet permukaan dari ~10<sup>12</sup> G ke ~10<sup>8</sup> G; bukti jembatan transisi PSR J1023+0038 (Alpar et al. 1982; Archibald et al. 2009).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_eq ≈ 1,9 (B_9)<sup>6/7</sup> (M/1,4 M<sub>☉</sub>)<sup>−5/7</sup> (Ṁ/Ṁ_Edd)<sup>−3/7</sup> R_6<sup>18/7</sup> ms adalah periode kesetimbangan akresi; B_9 = B / 10<sup>9</sup> G.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah massa minimum ΔM yang harus diakresi dari radius Alfvén untuk memutar bintang neutron hingga mencapai P = 2–3 ms.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memutar bintang neutron (I = 10<sup>38</sup> kg m²) ke periode P = 3 ms (ω = 2.094 rad s<sup>−1</sup>), diperlukan momentum sudut ΔJ = I ω ≈ 2,09 × 10<sup>41</sup> kg m² s<sup>−1</sup>. Jika materi diakresi dari piringan di r_m = 20 km dengan momentum sudut spesifik √(G M r_m) ≈ √(6,674×10<sup>−11</sup> × 2,784×10<sup>30</sup> × 2×10<sup>4</sup>) ≈ 6,10 × 10<sup>12</sup> m² s<sup>−1</sup>, massa yang dibutuhkan hanya ΔM = ΔJ / √(G M r_m) ≈ 3,4 × 10<sup>28</sup> kg ≈ 0,017 M<sub>☉</sub>! Latihan: Mengapa lebih dari 80% MSP berada dalam sistem biner, berbanding terbalik dengan pulsar normal?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada neraca momentum sudut <em>spin-up</em>; detail emisi sinar-X akresi disajikan pada Bab 9.A–C.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan peluruhan/penguburan medan (Bab 6.E) ke kelimpahan MSP di gugus bola (Bab 8.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh bintang neutron harus menelan lebih dari 1 M<sub>☉</sub> untuk bisa mencapai periode beberapa milidetik.</p>
  <p><strong>Sumber:</strong> Alpar, M. A., Cheng, A. F., Ruderman, M. A., &amp; Shaham, J. (1982), Nature 300, 728–730; Archibald, A. M. et al. (2009), Science 324, 1411–1414.</p>
  </details>

  <details>
  <summary><h3>C. MSP di Gugus Bola: Interaksi Dinamis dan Biner Pertukaran</h3></summary>
  <p><strong>Catatan:</strong> Mengapa gugus bola yang hanya berisi &lt;0,1% massa Galaksi menampung ratusan pulsar milidetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung laju tumbukan dinamis di inti gugus bola rapat untuk menjelaskan kelimpahan MSP.</p>
  <h4>Poin bahasan</h4>
  <p>Kerapatan bintang inti gugus bola (10<sup>4</sup>–10<sup>6</sup> bintang pc<sup>−3</sup>); laju interaksi pertukaran (<em>exchange encounter</em>) yang menangkap bintang neutron tua ke dalam biner baru; contoh gugus bola kaya pulsar: Terzan 5 dan 47 Tucanae; kegunaan MSP sebagai penjejak potensial gravitasi gugus bola (percepatan negatif Ṗ teramati!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a_cluster adalah percepatan gravitasi gugus bola sejajar garis pandang; Ṗ_obs/P = Ṗ_int/P + a_cluster/c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi bagaimana percepatan menuju Bumi (a_cluster &lt; 0) dapat membuat nilai Ṗ_obs pulsar di dalam gugus bola tampak negatif!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah MSP dengan Ṗ_int/P = +1 × 10<sup>−17</sup> s<sup>−1</sup> di sisi jauh gugus bola (dipercepat menuju Bumi oleh potensi inti sebesar a_cluster = −1 × 10<sup>−8</sup> m s<sup>−2</sup>) memiliki kontribusi a_cluster/c = −3,3 × 10<sup>−17</sup> s<sup>−1</sup>, sehingga teramati memiliki Ṗ_obs/P ≈ −2,3 × 10<sup>−17</sup> s<sup>−1</sup> (tampak <em>spin-up</em> tanpa akresi!). Latihan: Mengapa gugus bola sangat sedikit menyimpan pulsar muda berperiode &gt; 0,5 s?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada populasi MSP dalam gugus bola; dinamika dua-benda gugus bintang dibahas umum pada Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8.B dan menyiapkan konteks efek kinematika Ṗ untuk Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira nilai Ṗ negatif pada MSP gugus bola melanggar hukum kekekalan energi atau membuktikan pulsar sedang mengakresi gas.</p>
  <p><strong>Sumber:</strong> Ransom, S. M. et al. (2005), Science 307, 892–896; Freire, P. C. C. et al. (2017), MNRAS 471, 857–876.</p>
  </details>

  <details>
  <summary><h3>D. Spider Pulsars: Black Widow dan Redback</h3></summary>
  <p><strong>Catatan:</strong> Sistem biner MSP rapat tempat angin partikel relativistik pulsar mengikis dan menguapkan bintang pendampingnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kelas <em>black widow</em> dan <em>redback</em> berdasarkan massa pendamping dan gejala gerhana radio.</p>
  <h4>Poin bahasan</h4>
  <p>Periode orbit sangat rapat (P_orb ~ 2–24 jam); <em>black widow</em> (massa pendamping M_c &lt; 0,05 M<sub>☉</sub>, contoh PSR B1957+20); <em>redback</em> (M_c ≈ 0,1–0,5 M<sub>☉</sub>, contoh PSR J1748−2446ad); gerhana sinyal radio akibat awan plasma hasil ablasi pendamping; potensi penentuan massa bintang neutron berat (&gt; 2,0 M<sub>☉</sub>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M_c adalah massa bintang pendamping (<em>companion mass</em>, M<sub>☉</sub>); ablasi adalah penguapan atmosfer pendamping oleh radiasi dan angin pulsar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fungsi massa biner f(M_p, M_c, i) = (M_c sin i)³ / (M_p + M_c)² = 4π² x³ / (G P_orb²) untuk membatasi massa minimum pendamping.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengamatan <em>black widow</em> PSR B1957+20 menunjukkan gerhana radio dengan peningkatan DM lokal di tepi gerhana ketika garis pandang memotong ekor plasma pendamping sebelum/sesudah konjungsi superior. Jika P_orb = 9,17 jam dan x = a_p sin i/c = 0,0892 detik cahaya, fungsi massa biner menghasilkan M_c,min ≈ 0,022 M<sub>☉</sub>. Latihan: Mengapa <em>spider pulsars</em> sering kali sulit dijadikan anggota <em>Pulsar Timing Array</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sifat observasional dan evolusi ablasi; pengukuran massa bintang neutron berat melalui kurva cahaya optis dibahas pula di Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8.B ke ketidakstabilan <em>timing</em> pada pemilihan target PTA (Bab 14.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gerhana sinyal radio <em>black widow</em> selalu disebabkan oleh blokade geometris permukaan padat bintang pendamping semata.</p>
  <p><strong>Sumber:</strong> Fruchter, A. S., Stinebring, D. R., &amp; Taylor, J. H. (1988), Nature 333, 237–239; Roberts, M. S. E. (2013), IAU Symp. 291, 127–132.</p>
  </details>

  <details>
  <summary><h3>E. Kestabilan Rotasi MSP dan Alasan Terpilihnya untuk Presisi Waktu</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kombinasi medan magnet lemah dan frekuensi putar tinggi menjadikan MSP kandidat jam kosmik terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kestabilan <em>timing</em> MSP terhadap pulsar muda dan normal secara kuantitatif.</p>
  <h4>Poin bahasan</h4>
  <p>Medan magnet rendah (~10<sup>8</sup> G) menekan <em>timing noise</em> dan torsi fluktuasi magnetosfer beberapa orde besaran; tidak adanya <em>glitch</em> besar (hanya dua <em>glitch</em> mini MSP yang pernah teramati dalam puluhan tahun); profil pulsa sempit dan presisi TOA sub-mikrodetik pada teleskop besar; contoh PSR J0437−4715 dan PSR J1909−3744.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>σ_TOA adalah ketidakpastian waktu tiba pulsa (μs atau ns); Ṗ ≈ 10<sup>−20</sup> s s<sup>−1</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung perubahan periode ΔP = Ṗ Δt selama 10 tahun bagi MSP tipikal vs pulsar muda untuk menunjukkan stabilitas luar biasa MSP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selama Δt = 10 tahun (3,156 × 10<sup>8</sup> s), MSP tipikal (Ṗ = 10<sup>−20</sup>) hanya melambat sebesar ΔP ≈ 3,16 × 10<sup>−12</sup> s (3,2 pikodetik!), sedangkan pulsar muda Crab (Ṗ = 4,21 × 10<sup>−13</sup>) melambat sebesar 133 μs — 42 juta kali lebih cepat! Latihan: Sebutkan dua alasan mengapa pulsar berperiode ~1 s tidak digunakan dalam PTA.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perbandingan kestabilan intrinsik; metrologi formal σ_z dan <em>ensemble time</em> dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan menyiapkan fondasi untuk astronomi <em>timing</em> (Bab 11) dan PTA (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh MSP pasti stabil di level 100 nanodetik tanpa memperhitungkan gangguan <em>red noise</em> maupun awan gas biner.</p>
  <p><strong>Sumber:</strong> Verbiest, J. P. W. et al. (2009), MNRAS 400, 951–968.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pulsar Sinar-X: Biner Akresi dan Emisi Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pulsar yang memancar di pita sinar-X (0,5–100 keV), baik yang digerakkan oleh akresi gas dari bintang pendamping maupun titik panas termal di permukaan bintang neutron.</p>

  <details>
  <summary><h3>A. Radius Alfvén dan Penyaluran Akresi ke Kutub Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Batas keseimbangan tekanan ram gas yang jatuh dengan tekanan medan magnet bintang neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan radius Alfvén r_A dan menjelaskan bagaimana gas akresi diarahkan membentuk kolom akresi di kutub magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Tekanan ram akresi ρ v² dan tekanan magnetik B² / (2μ₀); definisi radius magnetosfer/Alfvén r_A = [μ⁴ / (2 G M Ṁ²)]<sup>1/7</sup> (CGS/SI ekuivalen); pembentukan kolom akresi (<em>accretion column</em>) yang menghantam polar cap; pemanasan kejut hingga suhu k_B T ~ 10–50 keV memancarkan pulsa sinar-X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>μ = B_s R_NS³ adalah momen dipol magnetik; r_A adalah radius Alfvén (m); L_X = G M Ṁ / R_NS adalah luminositas akresi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung radius Alfvén r_A dan bandingkan terhadap radius bintang neutron R_NS serta radius korotasi r_co = (G M P² / 4π²)<sup>1/3</sup>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah sistem biner sinar-X bermassa tinggi (HMXB) memancarkan L_X = 10<sup>30</sup> W (10<sup>37</sup> erg s<sup>−1</sup>), maka laju akresi massanya Ṁ = L_X R_NS / (G M) ≈ (10<sup>30</sup> × 10<sup>4</sup>) / (6,674×10<sup>−11</sup> × 1,4×1,988×10<sup>30</sup>) ≈ 5,4 × 10<sup>13</sup> kg s<sup>−1</sup> (~8,6 × 10<sup>−10</sup> M<sub>☉</sub> tahun<sup>−1</sup>). Latihan: Apa yang terjadi jika r_A &gt; r_co (<em>propeller effect</em>)?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada geometri magnetosfer akresi; hidrodinamika piringan akresi umum dibahas pada Buku 28/45.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan sumber energi akresi yang sebelumnya dibandingkan pada Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gas yang diakresi selalu jatuh seragam ke seluruh permukaan bintang neutron bermedan kuat.</p>
  <p><strong>Sumber:</strong> Ghosh, P., &amp; Lamb, F. K. (1979), ApJ 234, 296–316; Pringle, J. E., &amp; Rees, M. J. (1972), A&amp;A 21, 1–9.</p>
  </details>

  <details>
  <summary><h3>B. Pulsar Sinar-X Biner Bermassa Tinggi (HMXB) vs Rendah (LMXB)</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan arsitektur biner, mode transfer massa, dan skala medan magnet dua keluarga utama X-ray pulsar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan HMXB dan LMXB berdasarkan massa pendamping, mekanisme akresi, dan rentang periode pulsa.</p>
  <h4>Poin bahasan</h4>
  <p>HMXB (contoh Centaurus X-3, Hercules X-1, Vela X-1): pendamping OB masif (&gt;10 M<sub>☉</sub>), akresi angin bintang/Be-disk, B_s ~ 10<sup>12</sup> G, P ~ 1–1.000 s, usia muda; LMXB: pendamping bermassa rendah (&lt;1 M<sub>☉</sub>), pengisian <em>Roche lobe</em>, B_s ~ 10<sup>8</sup>–10<sup>9</sup> G, lokasi kelahiran MSP.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>HMXB adalah <em>High-Mass X-ray Binary</em>; LMXB adalah <em>Low-Mass X-ray Binary</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kriteria diagnostik observasional untuk membedakan HMXB dan LMXB dari spektrum sinar-X, periode orbit, dan identifikasi bintang optis pasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengamatan Centaurus X-3 menunjukkan periode pulsa P = 4,84 s, periode orbit 2,09 hari, dan bintang pasangan tipe O6.5 II bermassa ~20 M<sub>☉</sub> — langsung mengklasifikasikannya sebagai HMXB. Latihan: Mengapa LMXB jauh lebih tua daripada HMXB namun menghasilkan bintang neutron berotasi jauh lebih cepat?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada klasifikasi biner; detail <em>ULX pulsars</em> (super-Eddington) disinggung secara ringkas pada Bab 9.E.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan skenario <em>recycling</em> Bab 8.B dengan evolusi biner masif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua pulsar sinar-X berotasi sangat cepat dalam hitungan milidetik.</p>
  <p><strong>Sumber:</strong> Bildsten, L. et al. (1997), ApJS 113, 367–408; Tauris, T. M., &amp; van den Heuvel, E. P. J. (2006), Compact Stellar X-ray Sources.</p>
  </details>

  <details>
  <summary><h3>C. Accretion-Powered Millisecond X-ray Pulsars (AMXP)</h3></summary>
  <p><strong>Catatan:</strong> Bukti langsung penghubung antara LMXB dan MSP radio: pulsar akresi berperiode milidetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan penemuan SAX J1808.4−3658 dan alasan mengapa sebagian besar LMXB tidak menunjukkan pulsa sinar-X koheren.</p>
  <h4>Poin bahasan</h4>
  <p>Penemuan SAX J1808.4−3658 (Wijnands &amp; van der Klis 1998, f = 401 Hz, P = 2,49 ms, P_orb = 2,01 jam); hanya ~25 AMXP yang terdeteksi dibanding ratusan LMXB; hipotesis penguburan medan magnet, hamburan elektron di korona optis tebal, atau orientasi sumbu magnet sejajar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>AMXP adalah <em>Accretion-Powered Millisecond X-ray Pulsar</em> yang diamati selama ledakan transien (<em>outburst</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pergeseran Doppler frekuensi pulsa sinar-X selama satu orbit untuk mengukur fungsi massa biner dan membatasi massa bintang pasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SAX J1808.4−3658 (ν = 401 Hz), kecepatan orbital proyeksi ~4 km s<sup>−1</sup> menggeser frekuensi sebesar Δν/ν = v/c ≈ 1,33 × 10<sup>−5</sup>, yakni Δν ≈ 5,3 mHz secara sinusoidal setiap 2,01 jam! Latihan: Mengapa AMXP membuktikan hipotesis <em>recycling</em> Alpar et al. (1982)?</p>
  <h4>Batas Cakupan</h4>
  <p>Transisi bolak-balik AMXP–MSP (<em>transitional MSP</em>) dicatat secara konseptual tanpa mengulas model instabilitas piringan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat hubungan evolusi Bab 8.B dan Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka pulsar sinar-X akresi dan pulsar radio milidetik adalah dua jenis objek fisik yang sama sekali terpisah.</p>
  <p><strong>Sumber:</strong> Wijnands, R., &amp; van der Klis, M. (1998), Nature 394, 344–346; Patruno, A., &amp; Watts, A. L. (2021), Astrophys. Space Sci. Libr. 461, 143–208.</p>
  </details>

  <details>
  <summary><h3>D. Emisi Termal Titik Panas (Hot Spot) dan Pengamatan NICER</h3></summary>
  <p><strong>Catatan:</strong> Pulsa sinar-X lunak dari pemanasan tutup kutub MSP oleh aliran balik partikel (<em>return current</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana <em>pulse profile modeling</em> sinar-X termal dari satelit NICER membatasi massa dan radius bintang neutron.</p>
  <h4>Poin bahasan</h4>
  <p>Pemanasan polar cap MSP hingga suhu T ~ 10<sup>6</sup> K (0,1–0,3 keV); pembengkokan cahaya gravitasi relativistik (efek <em>light bending</em>) mencegah titik panas sepenuhnya menghilang saat berputar ke belakang bintang; <em>ray-tracing</em> Kerr/Schwarzschild dan instrumen NICER di ISS; hasil penting PSR J0030+0451 dan PSR J0740+6620.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_g = 2GM/c² adalah radius Schwarzschild; compactness C = GM/(R c²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung derajat pembengkokan cahaya gravitasi untuk melihat bagaimana modulasi pulsa sinar-X lunak bergantung pada rasio M/R bintang neutron.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bintang neutron bermassa 1,4 M<sub>☉</sub> dan radius 12,5 km memiliki kekompakan C = GM/(Rc²) = 0,165. Akibat pembengkokan cahaya, pengamat dapat melihat lebih dari ~130° dari titik balik belakang bintang (jauh melampaui 90° geometri datar). Latihan: Mengapa amplitudo modulasi pulsa termal menurun jika bintang neutron semakin kompak?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip fisis <em>hot spot</em> dan instrumen NICER; inferensi lengkap EoS nuklir disajikan pada Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri kutub magnetik Bab 3.B ke kendala makroskopis bintang neutron (Buku 42).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira profil pulsa sinar-X termal dari bintang neutron berbentuk kotak persegi seperti gerhana benda datar klasik.</p>
  <p><strong>Sumber:</strong> Riley, T. E. et al. (2021), ApJL 918, L27; Miller, M. C. et al. (2021), ApJL 918, L28.</p>
  </details>

  <details>
  <summary><h3>E. Pulsar Sinar-X Ultra-Terang (ULX Pulsars)</h3></summary>
  <p><strong>Catatan:</strong> Penemuan mengejutkan bintang neutron bermagnet yang memancarkan luminositas sinar-X melampaui batas Eddington hingga ratusan kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mengapa luminositas ekstrem tidak otomatis membuktikan adanya lubang hitam bermassa menengah.</p>
  <h4>Poin bahasan</h4>
  <p>Penemuan M82 X-2 (Bachetti et al. 2014, P = 1,37 s, L_X ≈ 1,8 × 10<sup>33</sup> W ≈ 100 L_Edd); perbandingan dengan batas Eddington isotropik L_Edd ≈ 1,76 × 10<sup>31</sup> W untuk 1,4 M<sub>☉</sub>; mekanisme pancaran <em>beaming</em> geometris dan supresi hamburan Thomson oleh medan magnet kuat (~10<sup>13</sup>–10<sup>14</sup> G).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L_Edd = 4π G M m_p c / σ_T adalah batas luminositas Eddington isotropik (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio luminositas teramati terhadap batas Eddington L_X / L_Edd untuk M = 1,4 M<sub>☉</sub> guna menilai seberapa jauh sifat super-Eddingtonnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bintang neutron bermassa 1,4 M<sub>☉</sub> memiliki L_Edd ≈ 1,76 × 10<sup>31</sup> W (1,76 × 10<sup>38</sup> erg s<sup>−1</sup>). Pada M82 X-2 (L_X ≈ 1,8 × 10<sup>33</sup> W), rasionya mencapai ~102 kali batas Eddington isotropik! Latihan: Sebutkan dua cara bintang neutron dapat menembus batas Eddington isotropik tanpa meledak.</p>
  <h4>Batas Cakupan</h4>
  <p>Debat nilai medan magnet sejati ULX pulsar masih terbuka; sistem lubang hitam ULX tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan pulsar sinar-X (Bab 9) sebelum beralih ke pita sinar gama berenergi GeV (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan setiap sumber sinar-X ultra-terang (L_X &gt; 10<sup>32</sup> W) pasti merupakan lubang hitam bermassa menengah.</p>
  <p><strong>Sumber:</strong> Bachetti, M. et al. (2014), Nature 514, 202–204; Kaaret, P., Feng, H., &amp; Roberts, T. P. (2017), ARA&amp;A 55, 303–341.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pulsar Sinar Gama, Angin Pulsar, dan Nebula Angin Pulsar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas emisi energi sangat tinggi (GeV hingga TeV) pulsar yang teramati Fermi-LAT serta penyaluran energi rotasi ke lingkungan melalui nebula angin pulsar.</p>

  <details>
  <summary><h3>A. Populasi Pulsar Sinar Gama Fermi-LAT</h3></summary>
  <p><strong>Catatan:</strong> Lonjakan penemuan pulsar sinar gama dari hanya ~7 objek (CGRO/EGRET) menjadi ratusan sumber sejak peluncuran Fermi-LAT (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan katalog ketiga pulsar sinar gama <em>Fermi</em>-LAT (3PC) dan perbedaan profil pulsa gama terhadap radio.</p>
  <h4>Poin bahasan</h4>
  <p>Cakupan energi <em>Fermi</em>-LAT (100 MeV hingga &gt;300 GeV); lebih dari 290 pulsar sinar gama terkonfirmasi (setengahnya MSP, setengahnya pulsar muda/radio-quiet); profil pulsa gama umumnya dua puncak tajam (<em>double-peaked</em>) yang bergeser fase terhadap pulsa radio; penemuan pulsar <em>radio-quiet</em> melalui <em>blind search</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>3PC adalah <em>Third Fermi-LAT Catalog of Gamma-Ray Pulsars</em> (Smith et al. 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis beda fase Δφ antara puncak radio dan puncak sinar gama untuk membedakan asal lokasi emisi di magnetosfer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah pulsar berperiode P = 100 ms menunjukkan puncak radio di fase φ = 0,0 dan puncak sinar gama pertama di φ = 0,15, maka keterlambatan waktunya adalah Δt = 0,15 × 100 ms = 15 ms — menandakan kedua berkas berasal dari ketinggian atau wilayah magnetosfer yang berbeda! Latihan: Mengapa banyak pulsar sinar gama bersifat <em>radio-quiet</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada observasi GeV <em>Fermi</em>-LAT; teleskop Cherenkov darat TeV dibahas ringkas di Bab 10.E.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri berkas Bab 2 dengan lokasi akselerasi luar silinder cahaya (Bab 3.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketiadaan pulsa radio pada pulsar seperti Geminga berarti ia bukan bintang neutron berotasi.</p>
  <p><strong>Sumber:</strong> Smith, D. A. et al. (2023), ApJ 958, 191 (Fermi-LAT 3PC).</p>
  </details>

  <details>
  <summary><h3>B. Efisiensi Sinar Gama (η_γ) dan Spektrum Cut-Off Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Hubungan kuantitatif antara luminositas sinar gama L_γ dan daya <em>spin-down</em> Ė pulsar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung efisiensi konversi energi rotasi menjadi foton GeV serta mengenali ciri spektral <em>power-law with exponential cutoff</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Luminositas gama L_γ = 4π f_Ω d² G_100; efisiensi η_γ = L_γ / Ė (berkisar ~1% pada pulsar muda ber-Ė tinggi hingga &gt;10–50% pada pulsar lebih tua/MSP); bentuk spektrum dN/dE ∝ E<sup>−Γ</sup> exp(−E/E_cut) dengan E_cut ~ 1–5 GeV yang menyingkirkan model serapan medan magnet kuat <em>polar cap</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G_100 adalah fluks energi &gt;100 MeV (erg cm<sup>−2</sup> s<sup>−1</sup>); f_Ω adalah faktor koreksi <em>beaming</em> (~1 untuk gama).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung η_γ = L_γ / Ė dan periksa tren skala empiris L_γ ∝ √Ė pada energi sedang hingga tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsar muda dengan Ė = 10<sup>30</sup> W, jarak d = 2 kpc (6,17 × 10<sup>19</sup> m), dan G_100 = 10<sup>−13</sup> W m<sup>−2</sup> (f_Ω = 1) memiliki L_γ = 4π (6,17×10<sup>19</sup>)² × 10<sup>−13</sup> ≈ 4,78 × 10<sup>27</sup> W, sehingga efisiensinya η_γ = 4,78 × 10<sup>27</sup> / 10<sup>30</sup> ≈ 0,48%. Latihan: Mengapa deteksi <em>cutoff</em> eksponensial mulus (bukan <em>super-exponential</em>) pada E ~ 3 GeV mendukung lokasi emisi luar (outer gap / current sheet)?</p>
  <h4>Batas Cakupan</h4>
  <p>Faktor f_Ω memiliki ketidakpastian model hingga faktor ~2 sehingga nilai η_γ &gt; 100% yang kadang dilaporkan mencerminkan <em>beaming</em> atau kesalahan jarak.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi neraca energetika Bab 5.A dan fisika gap Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan hasil hitung η_γ &gt; 1 secara harfiah sebagai pelanggaran hukum kekekalan energi.</p>
  <p><strong>Sumber:</strong> Abdo, A. A. et al. (2013), ApJS 208, 17 (Fermi-LAT 2PC).</p>
  </details>

  <details>
  <summary><h3>C. Angin Pulsar Relativistik dan Parameter Magnetisasi (σ)</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana pulsar mentransmisikan energi rotasinya keluar dari silinder cahaya menuju medium sekitarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konversi energi dari dominasi fluks Poynting menuju energi kinetik plasma pada angin pulsar.</p>
  <h4>Poin bahasan</h4>
  <p>Angin elektron–positron relativistik (γ_w ~ 10<sup>4</sup>–10<sup>6</sup>); definisi parameter magnetisasi σ = (energi fluks Poynting) / (energi kinetik partikel); masalah σ (σ ≫ 1 di R_LC vs σ ~ 10<sup>−3</sup>–10<sup>−2</sup> di kejutan terminasi Nebula Kepiting); mekanisme disipasi rekoneksi magnetik <em>striped wind</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>σ = B² / (4π ρ_w γ_w c²) adalah rasio energi magnetik terhadap energi kinetik partikel angin (CGS).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi perubahan parameter σ dari zona dekat silinder cahaya hingga radius kejutan terminasi r_ts.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tepat di dekat silinder cahaya sebuah pulsar σ ≈ 10<sup>4</sup> (99,99% energi tersimpan dalam medan elektromagnetik) dan di kejutan terminasi Nebula Kepiting turun menjadi σ ≈ 0,01 (~99% berubah menjadi energi kinetik partikel), diperlukan mekanisme disipasi yang memindahkan hampir seluruh fluks Poynting ke plasma. Latihan: Apa dampak orientasi kemiringan α pada panjang gelombang <em>striped wind</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada transportasi energi angin; detail simulasi PIC rekoneksi tidak diturunkan secara matematis penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani magnetosfer Bab 3.E ke struktur Nebula Angin Pulsar (Bab 10.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh energi rotasi pulsar meninggalkan bintang dalam bentuk cahaya radio atau gama.</p>
  <p><strong>Sumber:</strong> Coroniti, F. V. (1990), ApJ 349, 538–545; Kirk, J. G., Lyubarsky, Y., &amp; Petri, J. (2009), Astrophys. Space Sci. Libr. 357, 421–450.</p>
  </details>

  <details>
  <summary><h3>D. Nebula Angin Pulsar (PWN) dan Kejutan Terminasi</h3></summary>
  <p><strong>Catatan:</strong> Gelembung partikel relativistik bercahaya sinkrotron dan <em>inverse Compton</em> yang ditiup oleh angin pulsar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan lokasi kejutan terminasi angin pulsar r_ts dari kesetimbangan tekanan ram terhadap tekanan nebula sekitar.</p>
  <h4>Poin bahasan</h4>
  <p>Morfologi <em>torus</em> dan <em>jet</em> ikonik Nebula Kepiting (pengamatan <em>Chandra</em>); keseimbangan tekanan Ė / (4π r_ts² c) = P_PWN; radiasi sinkrotron dari radio hingga sinar-X (elektron berenergi TeV–PeV) dan <em>inverse Compton</em> hingga sinar gama TeV; evolusi PWN di dalam sisa supernova (<em>composite SNR</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>r_ts adalah radius kejutan terminasi (<em>termination shock</em>, m atau pc); P_PWN adalah tekanan total di dalam nebula (Pa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung radius kejutan terminasi r_ts = √[Ė / (4π c P_PWN)] untuk membandingkan skala PWN terhadap citra sinar-X resolusi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pulsar Crab (Ė = 4,5 × 10<sup>31</sup> W) yang tertanam dalam tekanan nebula khas P_PWN ≈ 10<sup>−10</sup> Pa (10<sup>−9</sup> dyn cm<sup>−2</sup>), diperoleh r_ts = √[4,5×10<sup>31</sup> / (4π × 3×10<sup>8</sup> × 10<sup>−10</sup>)] ≈ 3,5 × 10<sup>15</sup> m ≈ 0,11 pc — sangat cocok dengan ukuran cincin dalam Nebula Kepiting di citra <em>Chandra</em>! Latihan: Mengapa ukuran nebula Kepiting dalam sinar-X lebih kecil daripada di gelombang radio?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada fisika interaksi angin pulsar; sisa supernova non-pulsar dibahas pada Buku 27 dan Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup lingkaran energetika Nebula Kepiting yang dibuka pada Bab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap struktur <em>torus</em>–<em>jet</em> Nebula Kepiting berasal dari piringan akresi materi bintang pasangan.</p>
  <p><strong>Sumber:</strong> Gaensler, B. M., &amp; Slane, P. O. (2006), ARA&amp;A 44, 17–47; Weisskopf, M. C. et al. (2000), ApJL 536, L81–L84.</p>
  </details>

  <details>
  <summary><h3>E. Pulsar Halo dan Emisi TeV Ultra-Energi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Jendela observasi baru di atas 100 GeV hingga PeV dari observatorium H.E.S.S., HAWC, dan LHAASO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan penemuan pulsa sinar gama TeV dari pulsar Vela/Crab serta fenomena <em>TeV halo</em> di sekitar pulsar paruh baya.</p>
  <h4>Poin bahasan</h4>
  <p>Deteksi komponen pulsa TeV (mis. Crab hingga &gt;1 TeV, Vela hingga 20 TeV oleh H.E.S.S. 2023) yang menantang model emisi <em>outer gap</em> klasik; penemuan <em>TeV halo</em> di sekitar Geminga dan Monogem oleh HAWC (Abeysekara et al. 2017); implikasi bagi anomali positron sinar kosmik di Tata Surya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TeV halo adalah emisi difus <em>inverse Compton</em> dari pasangan e<sup>±</sup> yang kabur dari PWN dan berdifusi lambat di medium antarbintang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan koefisien difusi D(E) elektron di sekitar pulsar halo terhadap nilai rata-rata difusi Galaksi Bima Sakti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengamatan HAWC menunjukkan koefisien difusi di dalam <em>halo</em> Geminga (radius ~20 pc) ditekan sekitar 100–1.000 kali lebih lambat dibandingkan nilai standar Galaksi (~3 × 10<sup>28</sup> cm² s<sup>−1</sup> pada 10 GeV). Latihan: Mengapa deteksi pulsa 20 TeV pada Vela tidak mungkin berasal dari radiasi kelengkungan tunggal?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi astrofisika pulsar energi tinggi; fisika akselerasi sinar kosmik Galaksi menyeluruh dibahas di cabang lain.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian fisika multi-panjang-gelombang pulsar (Bab 7–10) sebelum masuk ke metodologi <em>pulsar timing</em> (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh radiasi sinar gama dari sekitar pulsar paruh baya terkurung di dalam radius &lt; 1 pc.</p>
  <p><strong>Sumber:</strong> Abeysekara, A. U. et al. (2017), Science 358, 911–914; H.E.S.S. Collaboration (2023), Nature Astronomy 7, 1341–1350.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Astronomi Pulsar Timing: Dari Waktu Tiba (TOA) ke Barisentrum Tata Surya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan jantung teknik presisi pulsar: reduksi sinyal menjadi Waktu Tiba Pulsa (TOA), transformasi ke kerangka inersia barisentrum Tata Surya (SSB), dan pemodelan residu waktu tiba.</p>

  <details>
  <summary><h3>A. Dedispersion, Folding, dan Pencocokan Template (TOA)</h3></summary>
  <p><strong>Catatan:</strong> Langkah pemrosesan sinyal radio mentah menjadi titik data Waktu Tiba Pulsa (TOA) berpresisi sub-mikrodetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan alur reduksi sinyal pulsar dari deret waktu kanal frekuensi hingga diperoleh TOA beserta ketidakpastiannya.</p>
  <h4>Poin bahasan</h4>
  <p>Alur baku: penghapusan RFI → <em>dedispersion</em> koheren/in-koheren → pelipatan periode (<em>epoch folding</em>) ke ribuan <em>phase bin</em> → pencocokan korelasi silang (<em>Fourier phase gradient</em>) terhadap <em>template</em> profil pulsa bebas derau; penandaan stempel waktu menggunakan jam atom hidrogen maser lokal + GPS/UTC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TOA adalah <em>Time of Arrival</em> terukur di observatorium (MJD presisi tinggi); S/N adalah rasio sinyal terhadap derau profil terlipat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasikan batas kesalahan radiometer pada TOA: σ_TOA ≈ W_eff / (S/N), di mana W_eff adalah lebar efektif pulsa (tergantung kecuraman gradien profil).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah MSP memiliki lebar pulsa efektif W_eff = 100 μs dan terdeteksi dengan S/N = 1.000 pada satu sesi pengamatan, maka presisi teoritis TOA-nya mencapai σ_TOA ≈ 100 / 1.000 = 0,10 μs (100 nanodetik)! Latihan: Mengapa <em>coherent dedispersion</em> wajib digunakan untuk mendapatkan presisi 100 ns pada MSP?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada algoritma dasar TOA; kalibrasi polarisasi dan interferensi instrumen tidak diuraikan per merek teleskop.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan <em>dedispersion</em> (Bab 4.B) ke transformasi barisentrum (Bab 11.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penentuan TOA dilakukan dengan sekadar mencari satu <em>bin</em> piksel tertinggi pada profil pulsa yang berderau.</p>
  <p><strong>Sumber:</strong> Taylor, J. H. (1992), Phil. Trans. R. Soc. Lond. A 341, 117–134; van Straten, W. (2006), ApJ 642, 1004–1011.</p>
  </details>

  <details>
  <summary><h3>B. Transformasi ke Barisentrum Tata Surya (SSB): Koreksi Roemer, Shapiro, dan Einstein</h3></summary>
  <p><strong>Catatan:</strong> Mengubah waktu lokal Bumi yang bergerak melingkari Matahari menjadi waktu koordinat kerangka inersia barisentrum Tata Surya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung orde besaran koreksi waktu Roemer, Einstein, dan Shapiro yang wajib diterapkan sebelum pemodelan rotasi.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus transformasi t_SSB = t_topo + Δ_clk + Δ_R,⊙ + Δ_E,⊙ + Δ_S,⊙ − Δ_DM; koreksi Roemer Tata Surya (±499 s akibat orbit Bumi 1 AU); koreksi Einstein (~1,6 ms akibat eksentrisitas orbit Bumi dalam potensial gravitasi Matahari); koreksi Shapiro Matahari (~120 μs saat sinar melintas dekat piringan Matahari); penggunaan <em>ephemeris</em> JPL DE440.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>t_SSB adalah waktu koordinat di <em>Solar System Barycenter</em> (TCB/TDB); r_⊙ adalah vektor posisi observatorium terhadap SSB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung koreksi Roemer maksimum Δ_R,⊙ = (r · n̂) / c untuk sebuah pulsar di bidang ekliptika guna memahami mengapa kesalahan posisi sudut 1 detik busur segera merusak residu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinar pulsar di bidang ekliptika mengalami modulasi Roemer maksimum ±1 AU / c = ±1,496 × 10<sup>11</sup> m / (2,998 × 10<sup>8</sup> m s<sup>−1</sup>) ≈ ±499,0 s! Kesalahan posisi pulsar sebesar δθ = 0,01 detik busur (4,85 × 10<sup>−8</sup> rad) menimbulkan residu sinusoidal sebesar 499 × 4,85 × 10<sup>−8</sup> ≈ 24,2 μs per tahun. Latihan: Mengapa ketidakpastian massa Jupiter dalam <em>ephemeris</em> Tata Surya menjadi penting bagi PTA?</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi orbit internal pulsar biner (Δ_R,b, Δ_S,b, Δ_E,b) diuraikan terpisah pada Bab 13.A.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan TOA lokal dari Bab 11.A dan menjadi landasan pemodelan residu di Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pusat Tata Surya berada tepat di titik tengah Matahari tanpa memperhitungkan pergeseran akibat Jupiter dan Saturnus.</p>
  <p><strong>Sumber:</strong> Edwards, R. T., Hobbs, G. B., &amp; Manchester, R. N. (2006), MNRAS 372, 1549–1574 (TEMPO2); Park, R. S. et al. (2021), AJ 161, 105 (DE440).</p>
  </details>

  <details>
  <summary><h3>C. Efek Kinematika: Efek Shklovskii dan Percepatan Galaksi</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan perlambatan rotasi sejati pulsar dari efek gerak transversal dan percepatan diferensial di dalam Bima Sakti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung bias gerak diri Shklovskii pada nilai Ṗ teramati MSP.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus efek Shklovskii (1970): Ṗ_Shk / P = μ² d / c = v_⊥² / (c d); percepatan diferensial vertikal &amp; radial Galaksi a_Gal/c; nilai Ṗ_obs = Ṗ_int + Ṗ_Shk + Ṗ_Gal; mengapa koreksi ini bisa mencapai 30–90% dari Ṗ teramati pada MSP dekat berkecepatan tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>μ adalah gerak diri sudut (<em>proper motion</em>, rad s<sup>−1</sup> atau mas tahun<sup>−1</sup>); d adalah jarak pulsar (m atau kpc).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi Ṗ_Shk = P μ² d / c untuk mengoreksi estimasi medan magnet B_s, usia karakteristik τ_c, dan daya Ė MSP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MSP berperiode P = 5,0 ms di jarak d = 1,0 kpc (3,086 × 10<sup>19</sup> m) dengan gerak diri μ = 50 mas tahun<sup>−1</sup> (7,68 × 10<sup>−15</sup> rad s<sup>−1</sup>) mengalami Ṗ_Shk = 5×10<sup>−3</sup> × (7,68×10<sup>−15</sup>)² × 3,086×10<sup>19</sup> / (2,998×10<sup>8</sup>) ≈ 3,04 × 10<sup>−20</sup> s s<sup>−1</sup> — seorde penuh dengan Ṗ_obs tipikal MSP! Latihan: Apa tanda kontribusi efek Shklovskii terhadap Ṗ_obs (selalu positif atau bisa negatif)?</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai Ṗ_Shk selalu positif karena jarak radial selalu meningkat secara geometris saat gerak transversal berlangsung.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pembacaan diagram P–Ṗ (Bab 5.E) dan koreksi MSP gugus bola (Bab 8.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan Ṗ mentah dari katalog untuk menghitung Ė dan B_s MSP dekat tanpa memeriksa efek Shklovskii.</p>
  <p><strong>Sumber:</strong> Shklovskii, I. S. (1970), Sov. Astron. 13, 562; Nice, D. J., &amp; Taylor, J. H. (1995), ApJ 441, 429–435.</p>
  </details>

  <details>
  <summary><h3>D. Model Fase Rotasi dan Analisis Residu Waktu Tiba</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan deret waktu TOA terhadap model matematis <em>phase-connected</em> untuk mengekstrak seluruh parameter astrometri dan fisika pulsar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan pola khas residu waktu tiba (<em>timing residuals</em>) saat terjadi kesalahan posisi, gerak diri, periode, atau laju spin-down.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi Taylor fase rotasi φ(t) = φ₀ + ν(t − t₀) + ½ ν̇(t − t₀)² + ⋯; definisi residu r_i = (φ_obs − φ_model) / ν; tanda visual residu: kesalahan ν (garis miring linear), kesalahan ν̇ (parabola), kesalahan posisi α/δ (sinusoida berperiode 1 tahun), kesalahan gerak diri μ (sinusoida beramplitudo tumbuh linear terhadap waktu), kesalahan paralaks π (sinusoida berperiode 0,5 tahun); perangkat lunak TEMPO2 dan PINT.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Residu <em>white</em> berarti model deterministik lengkap; residu berstruktur menandakan efek fisis yang belum dimodelkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi parameter model yang salah hanya dari bentuk kurva residu waktu tiba selama beberapa tahun pengamatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika residu menunjukkan bentuk parabola terbuka ke atas dengan deviasi +100 μs setelah Δt = 2 tahun (6,31 × 10<sup>7</sup> s), maka koreksi laju perlambatan ν̇ berorde |δν̇| ≈ 2 ν Δr / Δt²; untuk MSP ν = 200 Hz, |δν̇| ≈ 2 × 200 × 10<sup>−4</sup> / (6,31×10<sup>7</sup>)² ≈ 1,0 × 10<sup>−17</sup> Hz s<sup>−1</sup>. Latihan: Mengapa paralaks trigonometri muncul sebagai sinyal berperiode 6 bulan alih-alih 1 tahun?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi fisis residu deterministik; pemodelan <em>Gaussian process</em> stokastik dibahas pada Bab 17.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat wajib untuk memahami jam presisi (Bab 12), uji relativitas biner (Bab 13), dan sinyal PTA (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sisa residu kecil berbentuk gelombang sinus berperiode tepat 1 tahun adalah sinyal gelombang gravitasi kosmik.</p>
  <p><strong>Sumber:</strong> Hobbs, G. B., Edwards, R. T., &amp; Manchester, R. N. (2006), MNRAS 369, 655–672; Luo, J. et al. (2021), ApJ 911, 45 (PINT).</p>
  </details>

  <details>
  <summary><h3>E. Ketidakpastian Sistematis Ephemeris dan Skala Waktu Lokal</h3></summary>
  <p><strong>Catatan:</strong> Keterbatasan akurasi orbit planet dan ketelitian jam atom Bumi sebagai batas lantai sistem <em>timing</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa ketidakpastian <em>ephemeris</em> Tata Surya menghasilkan pola korelasi dipol yang dapat menyerupai sinyal PTA.</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran posisi SSB akibat kesalahan massa Saturnus, Uranus, Neptunus, atau sabuk asteroid (~100 m hingga beberapa km); kesalahan skala waktu referensi lokal (TT(BIPM) vs UTC); cara membedakan korelasi monopol (jam atom) dan dipol (ephemeris) dari kuadrupol (gelombang gravitasi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>δr_SSB adalah pergeseran posisi barisentrum Tata Surya terhadap posisi sejatinya (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung besar residu maksimum Δt ≈ δr_SSB / c yang disebabkan oleh kesalahan posisi SSB sebesar 100 m hingga 1 km.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kesalahan penentuan posisi SSB sebesar δr_SSB = 300 m saja sudah memunculkan residu dipolar antar-pulsar hingga Δt = 300 / (2,998 × 10<sup>8</sup>) ≈ 1,0 μs (1.000 ns) — jauh lebih besar dari sinyal gelombang gravitasi nanohertz (~100 ns)! Latihan: Mengapa <em>BayesEphem</em> digunakan dalam analisis PTA modern?</p>
  <h4>Batas Cakupan</h4>
  <p>Detail implementasi korelasi kuadrupol Hellings–Downs dijelaskan pada Bab 15.C dan pemisahan sinyal pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 11.B dengan metrologi jam (Bab 12.B) dan diagnostik PTA (Bab 15.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap <em>ephemeris</em> planet Tata Surya sudah sepenuhnya bebas ketidakpastian untuk kebutuhan <em>timing</em> skala nanodetik.</p>
  <p><strong>Sumber:</strong> Champion, D. J. et al. (2010), ApJL 720, L201–L205; Arzoumanian, Z. et al. (2020), ApJL 905, L34.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pulsar sebagai Jam Presisi dan Metrologi Waktu Kosmik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan gugus pulsar milidetik sebagai standar waktu jangka panjang yang menyaingi jam atom Bumi serta sensitivitasnya terhadap planet ekstrasurya bermassa kecil.</p>

  <details>
  <summary><h3>A. Metrik Kestabilan Jangka Panjang σ_z dan Perbandingan dengan Jam Atom</h3></summary>
  <p><strong>Catatan:</strong> Cara fisikawan mengukur kualitas sebuah jam selama dekade, bukan hanya per detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan statistik kestabilan σ_z(τ) untuk membandingkan stabilitas MSP terhadap jam atom sesium, hidrogen maser, dan jam optis.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dari varians Allan σ_y(τ) yang tidak terdefinisi pada <em>phase-connected</em> MSP dengan <em>fit</em> P dan Ṗ, digunakan statistik kubik σ_z(τ) (Matsakis, Taylor &amp; Eubanks 1997); keunggulan jam atom di skala detik–bulan vs keunggulan MSP (σ_z ~ 10<sup>−15</sup>–10<sup>−16</sup>) pada skala waktu 5–30 tahun tanpa kerusakan fisik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>σ_z(τ) = (τ² / (2 √5)) ⟨c₃²⟩<sup>1/2</sup> adalah indikator kestabilan fraksional dari koefisien polinomial kubik residu selama bentang τ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kurva log σ_z terhadap log τ untuk jam atom standar terhadap MSP paling stabil seperti PSR J0437−4715 dan PSR J1909−3744.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu MSP mencapai stabilitas σ_z = 10<sup>−15</sup> pada rentang waktu τ = 10 tahun (3,156 × 10<sup>8</sup> s), maka ketidakpastian akumulasi waktunya hanyalah sekitar Δt ≈ σ_z τ ≈ 3,16 × 10<sup>−7</sup> s ≈ 316 nanodetik dalam satu dekade! Latihan: Mengapa jam atom optis modern unggul di laboratorium namun pulsar tetap unik sebagai jam referensi kosmik?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip metrologi waktu; rekayasa resonator optis laboratorium dibahas di bidang fisika atom.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kestabilan kualitatif Bab 8.E dan mendasari <em>Ensemble Pulsar Time</em> (Bab 12.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jam atom sesium otomatis lebih stabil daripada pulsar milidetik pada semua skala waktu, termasuk rentang puluhan tahun.</p>
  <p><strong>Sumber:</strong> Matsakis, D. N., Taylor, J. H., &amp; Eubanks, T. M. (1997), A&amp;A 326, 924–928; Hobbs, G. et al. (2012), MNRAS 427, 2780–2787.</p>
  </details>

  <details>
  <summary><h3>B. Ensemble Pulsar Time (EPT) sebagai Standar Waktu Kosmik</h3></summary>
  <p><strong>Catatan:</strong> Membangun skala waktu independen dari gabungan puluhan MSP untuk mengaudit kesalahan jam atom Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip ekstraksi sinyal monopol bersama untuk mengidentifikasi penyimpangan jam atom referensi TT(BIPM).</p>
  <h4>Poin bahasan</h4>
  <p>Peran korelasi monopol (seluruh pulsar di langit serempak maju atau lambat); proyek skala waktu pulsar berbasis data PPTA (Hobbs et al. 2012, 2020); kemampuan mendeteksi kesalahan kronologis jam atom historis hingga orde puluhan nanodetik; sifat jam pulsar yang tidak pernah padam atau perlu kalibrasi ulang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TT(BIPM) adalah <em>Terrestrial Time</em> terakurat hasil evaluasi ulang <em>Bureau International des Poids et Mesures</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan korelasi rata-rata pasangan residu seluruh pulsar pada langit untuk memisahkan penyimpangan jam monopol dari <em>red noise</em> intrinsik pulsar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 20 MSP independen di berbagai penjuru langit seluruhnya menunjukkan pergeseran residu +80 ns yang identik pada tahun yang sama, penyebab yang paling masuk akal secara statistik adalah kesalahan jam referensi Bumi sebesar −80 ns (bukan perubahan putaran serentak 20 bintang neutron berjarak ribuan tahun cahaya). Latihan: Bagaimana cara membedakan sinyal jam monopol dari gelombang gravitasi nanohertz?</p>
  <h4>Batas Cakupan</h4>
  <p>Skala waktu pulsar memerlukan beberapa tahun data kontinu dan tidak dirancang menggantikan GPS/UTC untuk navigasi waktu-nyata harian.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 11.E dan menjadi kontras penting terhadap pola korelasi kuadrupol PTA (Bab 15.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal monopol bersama hanya disebabkan oleh pergerakan rotasi Bumi lokal di teleskop.</p>
  <p><strong>Sumber:</strong> Hobbs, G. et al. (2012), MNRAS 427, 2780–2787; Hobbs, G. et al. (2020), MNRAS 491, 5951–5965.</p>
  </details>

  <details>
  <summary><h3>C. Deteksi Planet Ekstrasurya Pertama di Sekitar Pulsar PSR B1257+12</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana presisi <em>pulsar timing</em> berhasil menemukan planet ekstrasurya pertama kali pada tahun 1992 — bahkan sebelum 51 Pegasi b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung amplitudo goyangan waktu tiba pulsa yang disebabkan oleh planet bermassa Bumi dan bermassa Bulan.</p>
  <h4>Poin bahasan</h4>
  <p>Penemuan Wolszczan &amp; Frail (1992) pada MSP PSR B1257+12 (P = 6,22 ms); sistem tiga planet ber-residu sinusoidal: Draugr (~0,02 M_⊕), Poltergeist (~4,3 M_⊕), dan Phobetor (~3,9 M_⊕); amplitudo modulasi waktu tiba Δt_planet = (m_p sin i / M_NS) (a_p / c); mengapa <em>pulsar timing</em> jauh lebih peka terhadap planet kecil dibandingkan kecepatan radial bintang biasa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M_⊕ = 5,972 × 10<sup>24</sup> kg adalah massa Bumi; 1 AU = 1,496 × 10<sup>11</sup> m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung amplitudo modulasi Roemer Δt_planet yang dihasilkan oleh sebuah planet bermassa m_p yang mengorbit pulsar bermassa 1,4 M<sub>☉</sub> pada jarak semi-major a_p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Planet bermassa 4,0 M_⊕ (2,39 × 10<sup>25</sup> kg) mengorbit pulsar 1,4 M<sub>☉</sub> (2,784 × 10<sup>30</sup> kg) pada a_p = 0,46 AU (6,88 × 10<sup>10</sup> m, sin i = 1) menggeser pulsar sehingga menimbulkan modulasi waktu tiba Δt_p = (2,39×10<sup>25</sup> / 2,784×10<sup>30</sup>) × (6,88×10<sup>10</sup> / 2,998×10<sup>8</sup>) ≈ 1,97 ms — hampir 20.000 kali lebih besar daripada presisi TOA MSP (~0,1 μs)! Latihan: Mengapa planet sangat jarang ditemukan mengorbit pulsar di luar PSR B1257+12?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada metodologi <em>timing</em> planet pulsar; metode transit &amp; kecepatan radial eksoplanet bintang normal dibahas di bidang astronomi bintang/planet.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan sensitivitas ekstrem teknik <em>pulsar timing</em> Bab 11 sebelum beralih ke massa bintang ganda relativistik di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem PSR B1257+12 bertahan hidup sejak lahir sebelum supernova tanpa menjelaskan skenario pembentukan piringan generasi kedua.</p>
  <p><strong>Sumber:</strong> Wolszczan, A., &amp; Frail, D. A. (1992), Nature 355, 145–147; Konacki, M., &amp; Wolszczan, A. (2003), ApJL 591, L147–L150.</p>
  </details>

  <details>
  <summary><h3>D. Navigasi Antariksa Otonom Berbasis Pulsar Sinar-X (XNAV)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan empat pulsar sinar-X stabil sebagai sistem GPS galaktik bagi wahana antariksa jarak jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung akurasi penentuan posisi 3D wahana ruang angkasa dari pengukuran waktu tiba pulsa sinar-X.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep XNAV (<em>X-ray Pulsar-based Navigation</em>); keunggulan detektor sinar-X kompak di luar angkasa dibanding antena radio raksasa; eksperimen demonstrasi NASA SEXTANT di atas instrumen NICER (2017–2018) yang mencapai akurasi posisi &lt;10 km dalam orbit Bumi rendah; prinsip triangulasi waktu tiba dari minimal 3–4 pulsar tak sebidang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Δx = c Δt adalah batas resolusi posisi geometris entlang garis pandang pulsar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi presisi pengukuran TOA wahana Δt menjadi ketidakpastian posisi radial Δx = c Δt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah wahana antariksa mampu mengukur beda waktu tiba pulsa sinar-X dari beberapa MSP (mis. PSR B1937+21, PSR B1821−24) terhadap prediksi model SSB dengan presisi Δt = 20 μs, maka kesalahan posisi radial per sumbu pulsarnya mencapai Δx = 2,998 × 10<sup>8</sup> × 2×10<sup>−5</sup> ≈ 6,0 km. Latihan: Mengapa navigasi radio <em>Deep Space Network</em> menurun ketelitiannya saat jarak wahana mencapai orbit Neptunus, sedangkan XNAV tidak?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip fisis navigasi pulsar; perancangan perangkat keras kolimator sinar-X wahana tidak diuraikan mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan emisi termal sinar-X NICER (Bab 9.D) dengan metrologi waktu (Bab 12.A).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira wahana XNAV membutuhkan piringan antena radio berdiameter 100 meter untuk bisa membaca waktu tiba pulsar.</p>
  <p><strong>Sumber:</strong> Witze, A. (2018), Nature 553, 259–260; Winternitz, L. B. et al. (2017), IEEE Aerospace Conf. (SEXTANT).</p>
  </details>

  <details>
  <summary><h3>E. Pembatasan Massa Planet Tata Surya dan Materi Gelap Lokal</h3></summary>
  <p><strong>Catatan:</strong> Sensitivitas <em>pulsar timing</em> untuk menimbang ulang planet luar Tata Surya serta mendeteksi <em>clump</em> materi gelap ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana data PTA puluhan tahun membatasi keberadaan objek bermassa planet di luar orbit Neptunus.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran ulang massa Jupiter, Saturnus, Uranus, dan Neptunus dari residu PTA (Champion et al. 2010); batasan terhadap potensi <em>Planet Nine</em> dan objek sabuk Kuiper; batas atas terhadap gumpalan materi gelap berinteraksi gravitasi murni maupun efek osilasi skalar <em>fuzzy dark matter</em> (~10<sup>−23</sup>–10<sup>−22</sup> eV).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_DM adalah frekuensi osilasi metrik akibat materi gelap skalar ultra-ringan: f_DM ≈ 2,4 × 10<sup>−8</sup> (m_DM / 10<sup>−22</sup> eV) Hz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan rentang sensitivitas frekuensi PTA (1–100 nHz) terhadap rentang massa partikel <em>fuzzy dark matter</em> yang dapat diuji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Partikel <em>fuzzy dark matter</em> bermassa m_DM = 10<sup>−22</sup> eV menghasilkan osilasi potensial gravitasi murni pada frekuensi 2 × f_DM ≈ 48 nHz — tepat berada di dalam jendela emas kepekaan <em>Pulsar Timing Array</em>! Latihan: Mengapa pengukuran massa Jupiter melalui PTA sepenuhnya independen dari penjejakan wahana <em>Juno</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan model partikel materi gelap secara teoretis menyeluruh diserahkan kepada buku kosmologi (Buku 38).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aplikasi jam presisi Bab 12 sebelum masuk ke uji relativitas umum biner pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pulsar hanya peka terhadap materi yang memancarkan cahaya atau berinteraksi elektromagnetik.</p>
  <p><strong>Sumber:</strong> Champion, D. J. et al. (2010), ApJL 720, L201–L205; Porayko, N. K. et al. (2018), Phys. Rev. D 98, 102002.</p>
  </details>
  <details>
  <summary><h3>F. Statistik Stabilitas &sigma;<sub>z</sub>(&tau;), Jam Atom Terestrial, dan Navigasi Pulsar Sinar-X (XNAV)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan metrik kuantitatif stabilitas waktu pulsar untuk data yang berjeda tidak teratur, membandingkannya dengan jam atom terestrial, serta meninjau konsep navigasi antariksa otonom berbasis pulsar sinar-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan parameter stabilitas &sigma;<sub>z</sub>(&tau;), membandingkan kinerja jangka panjang pulsar milidetik terhadap standar frekuensi atomik, dan menguraikan prinsip dasar navigasi otonom XNAV.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa varians Allan klasik kurang sesuai bagi pengamatan pulsar yang jarang dan mengandung derau <em>spin-down</em> parabolik; konstruksi statistik orde ketiga &sigma;<sub>z</sub>(&tau;) dari koefisien kubik residu <em>timing</em>; perbandingan stabilitas MSP terhadap jam cesium/fountain terestrial dan batas jam atom optik modern; serta arsitektur koreksi delta dan navigasi absolut empat dimensi pada XNAV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&sigma;<sub>z</sub>(&tau;): statistik stabilitas frekuensi fraksional tak berdimensi pada skala waktu perataan &tau;; <em>c</em><sub>3</sub>: koefisien suku kubik (s<sup>&minus;2</sup>) dari pencocokan polinomial orde tiga terhadap residu waktu tiba <em>X</em>(<em>t</em>); &Delta;<em>r</em> = <em>c</em>&Delta;<em>t</em>: koreksi jarak sepanjang garis pandang pada navigasi XNAV (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada segmen data berdurasi &tau;, residu <em>timing</em> dicocokkan dengan <em>X</em>(<em>t</em>) = <em>c</em><sub>0</sub> + <em>c</em><sub>1</sub>(<em>t</em> &minus; <em>t</em><sub>0</sub>) + <em>c</em><sub>2</sub>(<em>t</em> &minus; <em>t</em><sub>0</sub>)<sup>2</sup> + <em>c</em><sub>3</sub>(<em>t</em> &minus; <em>t</em><sub>0</sub>)<sup>3</sup>. Statistik stabilitas didefinisikan sebagai &sigma;<sub>z</sub>(&tau;) = [&tau;<sup>2</sup> / (2&radic;5)] &lang;<em>c</em><sub>3</sub><sup>2</sup>&rang;<sup>1/2</sup> (Matsakis, Taylor, &amp; Eubanks 1997). Pada XNAV koreksi delta, wahana membandingkan TOA terukur terhadap efemeris pulsar di barisentrum tata surya; penyimpangan &Delta;<em>t</em> dari sedikitnya tiga pulsar diselesaikan untuk memperbaiki posisi tiga dimensi dan bias jam wahana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika segmen data <em>timing</em> MSP selama &tau; = 10<sup>8</sup> s (&approx; 3,17 tahun) menghasilkan akar rata-rata kuadrat koefisien kubik &lang;<em>c</em><sub>3</sub><sup>2</sup>&rang;<sup>1/2</sup> = 2,0 &times; 10<sup>&minus;31</sup> s<sup>&minus;2</sup>, maka &sigma;<sub>z</sub>(&tau;) = (10<sup>16</sup> / 4,472) &times; 2,0 &times; 10<sup>&minus;31</sup> &approx; 4,5 &times; 10<sup>&minus;16</sup>. Pada resolusi &Delta;<em>t</em> = 1 &mu;s, kesalahan jarak garis pandang pada XNAV adalah &Delta;<em>r</em> = <em>c</em>&Delta;<em>t</em> &approx; 300 m. Latihan: Jelaskan mengapa suku kubik dipilih alih-alih suku kuadratik untuk mengukur stabilitas intrinsik pulsar.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas metrologi waktu &sigma;<sub>z</sub>(&tau;) dan prinsip fisik navigasi XNAV tanpa membahas detail rekayasa kolimator sinar-X, perancangan orbital wahana, atau algoritma filter Kalman spesifik misi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan skala waktu pulsar berbasis ensambel pada Subbab A–E Bab 12 dan menjadi prasyarat pemahaman korelasi kebisingan jangka panjang pada jaringan PTA (Bab 14–17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan varians Allan standar tanpa menghapus tren parabolik <em>spin-down</em> atau mengasumsikan pulsar tunggal lebih akurat daripada jam atom optik laboratorium pada skala waktu singkat.</p>
  <p><strong>Sumber:</strong> Matsakis, D. N., Taylor, J. H., &amp; Eubanks, T. M. (1997), <em>A&amp;A</em> 326, 924–928; Sheikh, S. I., Pines, D. J., Ray, P. S., Wood, K. S., Lovellette, M. N., &amp; Wolff, M. T. (2006), <em>J. Guid. Control Dyn.</em> 29(1), 49–63.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pulsar Biner dan Uji Relativitas Umum Medan Kuat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas parameter Keplerian dan pasca-Keplerian dalam sistem pulsar biner serta uji presisi tertinggi relativitas umum Einstein pada PSR B1913+16 dan Double Pulsar PSR J0737−3039 A/B.</p>

  <details>
  <summary><h3>A. Lima Parameter Keplerian dan Lima Parameter Pasca-Keplerian (PK)</h3></summary>
  <p><strong>Catatan:</strong> Bahasa parametrik bebas-teori (Damour–Deruelle) untuk menguji gravitasi dari waktu tiba pulsa biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan lima parameter orbit Keplerian klasik dari lima efek relativistik pasca-Keplerian (PK).</p>
  <h4>Poin bahasan</h4>
  <p>Parameter Keplerian: P_b (periode orbit), x = a_p sin i/c (sumbu semi-major proyeksi), e (eksentrisitas), ω (bujur periastron), T₀ (waktu periastron); parameter PK: ω̇ (presesi periastron), γ (dilasi waktu + pergeseran merah gravitasi), r &amp; s (jangkauan dan bentuk <em>Shapiro delay</em>), Ṗ_b (penyusutan orbit akibat pancaran gelombang gravitasi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter PK bergantung pada dua massa bintang (M_p, M_c) sesuai teori gravitasi yang diuji; dua parameter PK cukup menentukan kedua massa, parameter PK ke-3 dan seterusnya menjadi uji konsistensi!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode diagram massa–massa (M_p vs M_c): plot kurva setiap parameter PK dan periksa apakah seluruh kurva berpotongan di satu titik bersama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah pulsar biner memiliki ω̇ = 4,226° tahun<sup>−1</sup> dan γ = 4,29 ms (Hulse–Taylor), dua kurva tersebut berpotongan tepat pada satu pasangan massa (M_p = 1,439 M<sub>☉</sub>, M_c = 1,389 M<sub>☉</sub>). Kemudian prediksi teoritis Ṗ_b = −2,402 × 10<sup>−12</sup> s s<sup>−1</sup> dibandingkan langsung dengan nilai ukur sebagai uji relativitas umum. Latihan: Mengapa tiga parameter PK minimum wajib diukur agar teori gravitasi benar-benar teruji?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kerangka <em>timing</em> biner; rincian metrik gelombang gravitasi merger akhir dibahas di Buku 46.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan fase Bab 11.D ke uji Hulse–Taylor (Bab 13.B) dan <em>Double Pulsar</em> (Bab 13.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira presesi periastron ω̇ di pulsar biner disebabkan oleh gangguan planet ketiga seperti di orbit Merkurius.</p>
  <p><strong>Sumber:</strong> Damour, T., &amp; Deruelle, N. (1986), Ann. Inst. Henri Poincaré 44, 263–292; Stairs, I. H. (2003), Living Rev. Relativ. 6, 5.</p>
  </details>

  <details>
  <summary><h3>B. Pulsar Hulse–Taylor (PSR B1913+16) dan Bukti Tak Langsung Gelombang Gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Tonggak Nobel Fisika 1993: penyusutan orbit bintang neutron ganda tepat sesuai rumus kuadrupol Einstein.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung orde laju penyusutan orbit Ṗ_b PSR B1913+16 dan memaknai koreksi akselerasi Galaksi.</p>
  <h4>Poin bahasan</h4>
  <p>Penemuan PSR B1913+16 (Hulse &amp; Taylor 1975): P = 59 ms, P_b = 7,75 jam, e = 0,617; presesi periastron ω̇ = 4,226° tahun<sup>−1</sup> (~35.000 kali lebih cepat daripada Merkurius!); pengukuran Ṗ_b = −2,423 × 10<sup>−12</sup> s s<sup>−1</sup>; setelah dikoreksi percepatan Galaksi, rasio Ṗ_b,int / Ṗ_b,GR = 0,9983 ± 0,0016 (Weisberg &amp; Huang 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ṗ_b = dP_b/dt adalah laju perubahan periode orbit (tak berdimensi, s s<sup>−1</sup>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan faktor perbesaran eksentrisitas f(e) = (1 + 73/24 e² + 37/96 e⁴) / (1 − e²)<sup>7/2</sup> untuk melihat peran besar e = 0,617 terhadap penyusutan orbit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada eksentrisitas e = 0,617, faktor f(e) = (1 + 1,158 + 0,056) / (0,6193)<sup>3,5</sup> ≈ 2,214 / 0,187 ≈ 11,8! Artinya eksentrisitas tinggi melipatgandakan laju kehilangan energi gelombang gravitasi hingga hampir 12 kali dibandingkan orbit melingkar berperiode sama. Latihan: Mengapa nilai Ṗ_b mentah wajib dikoreksi efek Shklovskii dan percepatan Galaksi sebelum dibandingkan dengan rumus Einstein?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada bukti tak langsung dari waktu tiba biner; deteksi gelombang gravitasi langsung oleh interferometer LIGO/Virgo dibahas pada Buku 46.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka PK Bab 13.A menuju sistem yang lebih ekstrem di Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem Hulse–Taylor mendeteksi gelombang gravitasi secara langsung di teleskop radio seperti halnya LIGO.</p>
  <p><strong>Sumber:</strong> Hulse, R. A., &amp; Taylor, J. H. (1975), ApJL 195, L51–L53; Weisberg, J. M., &amp; Huang, Y. (2016), ApJ 829, 55.</p>
  </details>

  <details>
  <summary><h3>C. Double Pulsar (PSR J0737−3039 A/B): Tujuh Uji Relativitas Umum Simultan</h3></summary>
  <p><strong>Catatan:</strong> Satu-satunya sistem biner di mana kedua bintang neutron teramati sebagai pulsar aktif dengan periode orbit hanya 147 menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan luar biasa <em>Double Pulsar</em> dalam menguji tujuh parameter relativitas umum hingga ketelitian 0,013%.</p>
  <h4>Poin bahasan</h4>
  <p>Penemuan PSR J0737−3039A (22,7 ms) dan B (2,77 s) oleh Burgay et al. (2003) &amp; Lyne et al. (2004); periode orbit P_b = 2,45 jam (147 menit); inklinasi nyaris tepi-on (i ≈ 89,3°!) menghasilkan <em>Shapiro delay</em> sangat tajam; pemantauan 16 tahun Kramer et al. (2021, <em>Phys. Rev. X</em>) yang mengonfirmasi radiasi gelombang gravitasi pada tingkat presisi 0,013%, efek <em>retardation</em> propagasi sinyal, dan presesi spin geodetik Ω_SO.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R = M_A / M_B = x_B / x_A adalah rasio massa murni yang bebas teori gravitasi (karena kedua sumbu orbit terukur!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketelitian prediksi relativitas umum dari perbandingan Ṗ_b terhadap koreksi <em>next-to-leading-order</em> (NLO) dan kontribusi <em>spin-down</em> bintang A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan periode orbit P_b = 147 menit (8.820 s) dan presesi periastron ω̇ ≈ 16,899° tahun<sup>−1</sup>, garis apsis orbit <em>Double Pulsar</em> berputar penuh 360° hanya dalam 360 / 16,899 ≈ 21,3 tahun — dibandingkan 225.000 tahun untuk Merkurius! Latihan: Mengapa pengukuran sumbu semi-major dari <em>kedua</em> pulsar sekaligus menyediakan rasio massa R yang bebas asumsi teori?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada fisika <em>timing</em> biner relativistik; mekanisme gerhana magnetosfer A oleh B disinggung ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak bukti empiris relativitas umum medan kuat di dalam buku ini sebelum membahas PTA nanohertz (Bab 14–17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem <em>Double Pulsar</em> hanya mengulangi uji Hulse–Taylor tanpa memberikan parameter uji baru.</p>
  <p><strong>Sumber:</strong> Burgay, M. et al. (2003), Nature 426, 531–533; Kramer, M. et al. (2021), Phys. Rev. X 11, 041050.</p>
  </details>

  <details>
  <summary><h3>D. Shapiro Delay dan Pengukuran Massa Bintang Neutron Akurat</h3></summary>
  <p><strong>Catatan:</strong> Keterlambatan cahaya radio akibat melintas di dalam sumur potensial gravitasi bintang pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung amplitudo dan ketajaman <em>Shapiro delay</em> untuk mengukur massa bintang neutron bermassa tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus Δ_S = −2 r ln(1 − s sin[φ − ω]) dengan r = G M_c / c³ dan s = sin i; ketajaman puncak di konjungsi superior (i → 90°); aplikasi terkenal pada pengukuran massa ~2 M<sub>☉</sub>: PSR J1614−2230 (Demorest et al. 2010), PSR J0348+0432, dan PSR J0740+6620 (Cromartie et al. 2020; Fonseca et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_☉ = G M_☉ / c³ = 4,92549 μs adalah skala waktu massa Matahari dalam relativitas umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung parameter jangkauan r = (M_c / M<sub>☉</sub>) × 4,92549 μs untuk sebuah pendamping katai putih bermassa 0,25–0,5 M<sub>☉</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bintang pasangan katai putih bermassa M_c = 0,25 M<sub>☉</sub> memiliki parameter jangkauan r = 0,25 × 4,92549 ≈ 1,23 μs. Bila orbit nyaris tepi-on (s = sin i = 0,999), maka tepat di konjungsi superior keterlambatan Shapiro mencapai Δ_S ≈ −2 × 1,23 × ln(0,001) ≈ 17,0 μs — sangat mudah diukur oleh MSP! Latihan: Mengapa <em>Shapiro delay</em> sulit diukur secara akurat bila inklinasi orbit rendah (i &lt; 60°)?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada fisika <em>Shapiro delay</em>; konsekuensi massa 2 M<sub>☉</sub> terhadap EoS nuklir dan batas TOV dibahas mendalam di Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan metode penimbangan massa yang dirujuk pada Bab 9.D (NICER) dan Buku 41–42.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keterlambatan <em>Shapiro delay</em> disebabkan oleh hamburan plasma di sekitar bintang pendamping (karena <em>Shapiro</em> bersifat akromatik / bebas frekuensi).</p>
  <p><strong>Sumber:</strong> Demorest, P. B. et al. (2010), Nature 467, 1081–1083; Cromartie, H. T. et al. (2020), Nature Astronomy 4, 72–76.</p>
  </details>

  <details>
  <summary><h3>E. Uji Prinsip Ekuivalensi Kuat dan Pembatasan Radiasi Dipol Gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah objek berenergi ikat gravitasi ekstrem (bintang neutron) jatuh bebas dengan percepatan identik seperti katai putih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan uji <em>strong equivalence principle</em> (SEP) pada sistem biner pulsar–katai putih dan sistem tiga-benda PSR J0337+1715.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan energi ikat gravitasi fraksional (bintang neutron ~−0,15 vs katai putih ~−10<sup>−4</sup>); teori skalar–tensor memprediksi radiasi dipol gravitasi (Ṗ_b ∝ v³) dan pelanggaran SEP (efek Nordtvedt Δ); pembatasan ketat dari sistem tripel PSR J0337+1715 (Archibald et al. 2018: |Δ| &lt; 2,6 × 10<sup>−6</sup>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Δ adalah parameter Nordtvedt yang mengukur perbedaan rasio massa gravitasi terhadap massa inersia (m_G/m_I − 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi batas atas parameter teori alternatif α_1, α_2, dan Δ berdasarkan tidak ditemukannya polarisasi eksentrisitas orbit atau penyusutan dipol tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sistem tripel PSR J0337+1715 (MSP mengorbit katai putih dalam dan keduanya jatuh bersama ke arah katai putih luar), batasan |Δ| &lt; 2,6 × 10<sup>−6</sup> memastikan bahwa percepatan jatuh bintang neutron dan katai putih sama hingga lebih dari satu bagian dalam 380.000! Latihan: Mengapa sistem pulsar–katai putih lebih peka menguji radiasi dipol gravitasi dibandingkan sistem pulsar–pulsar kembar?</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian penurunan aksi teori Brans–Dicke atau skalar–tensor Damour–Esposito-Farèse dibahas pada cabang Relativitas Umum (Buku 48).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup uji relativitas umum biner (Bab 13) sebelum beralih ke deteksi gelombang gravitasi nanohertz (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketiadaan radiasi dipol pada sistem Hulse–Taylor membuktikan hal yang sama tanpa perlu menguji pasangan bermassa tak simetris.</p>
  <p><strong>Sumber:</strong> Archibald, A. M. et al. (2018), Nature 559, 73–76; Voisin, G. et al. (2020), A&amp;A 638, A24.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Arsitektur Pulsar Timing Array (PTA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana jaringan puluhan pulsar milidetik yang tersebar di seluruh langit diubah menjadi detektor gelombang gravitasi berukuran galaksi pada pita frekuensi nanohertz.</p>

  <details>
  <summary><h3>A. Konsep Detektor Gelombang Gravitasi Berukuran Galaksi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa frekuensi nanohertz (10<sup>−9</sup>–10<sup>−7</sup> Hz) mustahil dideteksi oleh interferometer laser di Bumi atau di Tata Surya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang gelombang GW nanohertz dan menjelaskan mengapa lengan detektor harus berorde kiloparsek.</p>
  <h4>Poin bahasan</h4>
  <p>Relasi λ_GW = c / f_GW; pada f = 10 nHz, panjang gelombangnya λ_GW ≈ 3 × 10<sup>16</sup> m ≈ 0,97 pc (~3,2 tahun cahaya!); perbandingan terhadap lengan LIGO (4 km) dan LISA (2,5 juta km); ide orisinal Sazhin (1978), Detweiler (1979), serta Foster &amp; Backer (1990) memanfaatkan jarak Bumi–pulsar ~1–5 kpc sebagai lengan interferometer alami.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_GW adalah frekuensi gelombang gravitasi (Hz); PTA adalah <em>Pulsar Timing Array</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung panjang gelombang λ_GW dan periode gelombang T_GW = 1/f_GW untuk f_GW = 1 nHz, 10 nHz, dan 100 nHz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang gravitasi berfrekuensi f_GW = 31,7 nHz (periode 1 tahun) memiliki panjang gelombang λ_GW = 2,998 × 10<sup>8</sup> / (3,17 × 10<sup>−8</sup>) ≈ 9,46 × 10<sup>15</sup> m ≈ 1,0 tahun cahaya (~0,31 pc). Karena itu, <em>baseline</em> pengamatan beberapa tahun hingga dekade wajib dimiliki agar satu siklus penuh tertangkap. Latihan: Apa batas frekuensi terendah dan tertinggi yang bisa diamati PTA?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada arsitektur konseptual PTA; perincian respons metrik <em>redshift</em> diuraikan secara matematis di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teknologi <em>timing</em> Bab 11–12 dengan misi deteksi GW nanohertz pada Bab 14–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira PTA mendeteksi gelombang gravitasi dari pergerakan fisik satu teleskop radio terhadap teleskop lain di Bumi.</p>
  <p><strong>Sumber:</strong> Sazhin, M. V. (1978), Sov. Astron. 22, 36; Detweiler, S. (1979), ApJ 234, 1100–1104; Foster, R. S., &amp; Backer, D. C. (1990), ApJ 361, 300–308.</p>
  </details>

  <details>
  <summary><h3>B. Kriteria Pemilihan MSP untuk Jaringan PTA</h3></summary>
  <p><strong>Catatan:</strong> Mengapa hanya sekitar 60–100 MSP terpilih yang dijadikan sensor utama dari ribuan pulsar yang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kriteria seleksi SNR, stabilitas profil, <em>red noise</em>, dan distribusi sudut langit dalam merancang array PTA.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat utama: periode P &lt; 10 ms, profil pulsa sempit dan tajam, fluks radio cukup tinggi, <em>timing noise</em> minimal, bukan <em>spider pulsar</em> bergerhana plasma, variasi DM terkendali; pentingnya sebaran koordinat langit yang merata (mencakup belahan langit utara dan selatan) untuk memulihkan korelasi spasial Hellings–Downs pada semua sudut pisah θ_ab.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>θ_ab adalah sudut pisah angular di bola langit antara pasangan pulsar a dan pulsar b (0°–180°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah pasangan pulsar unik N_pairs = N_p (N_p − 1) / 2 untuk sebuah array berisi N_p pulsar guna melihat lonjakan kekuatan statistik korelasi silang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambah jumlah MSP di dalam PTA dari 20 menjadi 68 pulsar (seperti NANOGrav 15-year) tidak hanya menaikkan jumlah sensor 3,4 kali, melainkan meningkatkan jumlah pasangan korelasi silang dari 20×19/2 = 190 menjadi 68×67/2 = 2.278 pasangan — melonjak 12 kali lipat! Latihan: Mengapa satu pulsar sangat presisi (mis. PSR J1909−3744) tetap tidak cukup untuk mengklaim deteksi gelombang gravitasi sendirian?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip seleksi sensor; katalog lengkap koordinat tiap pulsar NANOGrav/EPTA tidak perlu disalin seluruhnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan stabilitas MSP (Bab 8.E) dan <em>spider pulsars</em> (Bab 8.D) ke sensitivitas jaringan global (Bab 14.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketajaman PTA hanya bergantung pada jumlah pulsar di satu arah pusat Bima Sakti.</p>
  <p><strong>Sumber:</strong> Agazie, G. et al. (2023), ApJL 951, L9 (NANOGrav 15-yr Timing Data Set).</p>
  </details>

  <details>
  <summary><h3>C. Kolaborasi Regional dan Internasional: NANOGrav, EPTA, PPTA, InPTA, CPTA, dan IPTA</h3></summary>
  <p><strong>Catatan:</strong> Peta teleskop radio raksasa di seluruh benua yang bergabung mendengarkan riak ruang-waktu bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan spesifikasi teleskop, cakupan langit, dan rentang data utama keenam konsorsium PTA besar dunia.</p>
  <h4>Poin bahasan</h4>
  <p>NANOGrav (AS/Kanada: Green Bank, VLA, CHIME, historis Arecibo); EPTA (Eropa: Effelsberg, Lovell, Nançay, SRT, Westerbork); PPTA (Australia: Parkes/Murriyang, belahan selatan); InPTA (India: uGMRT frekuensi rendah untuk DM); CPTA (Tiongkok: FAST 500 m); MPTA (Afrika Selatan: MeerKAT); IPTA sebagai payung gabungan dataset global.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IPTA adalah <em>International Pulsar Timing Array</em> yang menyatukan data DR2/DR3 lintas benua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel perbandingan frekuensi pengamatan, teleskop utama, dan jumlah MSP masing-masing konsorsium PTA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penggabungan data InPTA (300–500 MHz, unggul mengukur DM secara presisi karena Δt ∝ f<sup>−2</sup>) dengan NANOGrav/PPTA (1,4 GHz) membantu memisahkan variasi dispersi plasma antarbintang dari sinyal GW yang akromatik. Latihan: Mengapa gabungan PTA belahan utara dan selatan sangat krusial bagi cakupan sudut θ_ab?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada arsitektur ilmiah kolaborasi; struktur administrasi internal organisasi tidak diuraikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan konteks dataset untuk hasil bersama tahun 2023 pada Bab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap NANOGrav adalah satu-satunya PTA di dunia yang merilis bukti latar gelombang gravitasi pada 2023.</p>
  <p><strong>Sumber:</strong> Hobbs, G. et al. (2010), Class. Quantum Grav. 27, 084013; Antoniadis, J. et al. (2022), MNRAS 510, 4873–4887 (IPTA DR2).</p>
  </details>

  <details>
  <summary><h3>D. Cadence, Baseline Pengamatan (T_obs), dan Pita Sensitivitas Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana lama pengamatan T_obs dan jarak antar-sesi Δt menentukan kurva sensitivitas PTA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas frekuensi bawah dan atas PTA dari parameter penjadwalan pengamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Resolusi frekuensi Fourier Δf = 1 / T_obs; batas frekuensi bawah efektif f_min ≈ 1 / T_obs (mis. T_obs = 16,03 tahun → f_min ≈ 2 nHz); frekuensi Nyquist f_max ≈ 1 / (2 Δt_cadence); dampak pemodelan parameter rotasi ν dan ν̇ (menyerap daya pada frekuensi sangat rendah &lt; 1/T_obs).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_obs adalah total bentang waktu dataset (tahun atau s); Δt_cadence adalah selang waktu tipikal antar-sesi pengamatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rentang frekuensi bin Fourier f_k = k / T_obs (k = 1, 2, ..., N) untuk sebuah dataset PTA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dataset NANOGrav 15-year memiliki rentang efektif T_obs = 16,03 tahun (5,059 × 10<sup>8</sup> s), sehingga frekuensi dasar pertamanya adalah f_1 = 1 / T_obs ≈ 1,98 nHz (~2 nHz). Jika 30 bin frekuensi dimodelkan (k = 1..30), pita analisisnya mencakup ~2 nHz hingga ~59,3 nHz! Latihan: Apa yang terjadi terhadap kepekaan PTA pada f &lt; 1 nHz bila T_obs diperpanjang menjadi 30 tahun?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengurangan sinyal oleh <em>fitting</em> parameter ν dan ν̇ serta parameter orbit 1 tahun menurunkan kurva sensitivitas lokal pada f ≈ 1 yr<sup>−1</sup>.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perencanaan pengamatan Bab 14.B ke analisis spektral Fourier Bab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memperbanyak jumlah jam pengamatan dalam satu minggu saja cukup untuk menggantikan bentang waktu pengamatan bertahun-tahun.</p>
  <p><strong>Sumber:</strong> Romano, J. D. et al. (2024), Phys. Rev. D 109, 103012; Moore, C. J., Taylor, S. R., &amp; Gair, J. R. (2015), Class. Quantum Grav. 32, 055004.</p>
  </details>

  <details>
  <summary><h3>E. Kurva Sensitivitas Regangan PTA vs LISA dan LIGO</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan kemampuan deteksi PTA dalam lanskap spektrum gelombang gravitasi alam semesta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan frekuensi kerja, regangan karakteristik h_c, dan sumber astrofisika utama PTA, LISA, dan LIGO/Virgo.</p>
  <h4>Poin bahasan</h4>
  <p>PTA: 1–100 nHz, h_c ~ 10<sup>−15</sup>–10<sup>−14</sup> (SMBHB 10<sup>8</sup>–10<sup>10</sup> M<sub>☉</sub>); LISA: 0,1 mHz–100 mHz, h_c ~ 10<sup>−20</sup>–10<sup>−17</sup> (MBHB 10<sup>5</sup>–10<sup>7</sup> M<sub>☉</sub>, EMRI); LIGO/Virgo/KAGRA: 10–1.000 Hz, h_c ~ 10<sup>−23</sup>–10<sup>−21</sup> (merger BH/NS bermassa bintang).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h_c adalah <em>characteristic strain</em> tak berdimensi yang mengukur perubahan fraksional panjang ruang-waktu ΔL/L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan selisih amplitudo regangan h_c antara PTA (~2,4 × 10<sup>−15</sup>) dan LIGO (~10<sup>−21</sup>) serta hubungannya dengan ukuran massa sumber.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Walau regangan karakteristik latar PTA (~2,4 × 10<sup>−15</sup>) jauh lebih besar (sekitar 10<sup>6</sup> kali) dibandingkan sinyal merger di LIGO (~10<sup>−21</sup>), pergeseran waktu tiba pada satu tahun hanya berorde Δt ≈ h_c / (2π f) ≈ 2,4 × 10<sup>−15</sup> / (2π × 3,17 × 10<sup>−8</sup>) ≈ 12 ns (dan ratusan ns di f ~ 3 nHz)! Latihan: Mengapa sumber bermassa 10<sup>9</sup> M<sub>☉</sub> hanya memancar di pita nanohertz, bukan pita Hz?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada posisi komparatif; pembahasan mendalam deteksi LIGO/Virgo/KAGRA dibahas khusus pada Buku 46.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perancangan arsitektur Bab 14 sebelum menurunkan kurva Hellings–Downs pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal dengan regangan h_c yang lebih besar selalu lebih mudah dideteksi tanpa mempertimbangkan frekuensi dan durasi integrasinya.</p>
  <p><strong>Sumber:</strong> Bailes, M. et al. (2021), Nature Reviews Physics 3, 344–366.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Respons Pulsar terhadap Gelombang Gravitasi Nanohertz dan Kurva Hellings–Downs</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan secara matematis bagaimana gelombang gravitasi mengubah frekuensi dan residu waktu tiba pulsa serta memunculkan tanda tangan korelasi spasial kuadrupol Hellings–Downs.</p>

  <details>
  <summary><h3>A. Pergeseran Redshift Gelombang Gravitasi z(t) pada Sinyal Pulsar</h3></summary>
  <p><strong>Catatan:</strong> Efek metrik ruang-waktu h_ij(t) yang meregangkan dan memampatkan lintasan foton dari pulsar menuju Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan ekspresi <em>redshift</em> fraksional z(t) = Δν/ν akibat gelombang gravitasi datar yang melintasi sistem Bumi–pulsar.</p>
  <h4>Poin bahasan</h4>
  <p>Gelombang gravitasi melintas sepanjang arah Ω̂; tensor polarisasi e_ij<sup>+</sup> dan e_ij<sup>×</sup>; fungsi pola antena F<sup>A</sup>(Ω̂, p̂) = ½ [p_i p_j e_ij<sup>A</sup>] / (1 + Ω̂ · p̂); ekspresi z(t) = Σ_A F<sup>A</sup> [h_A(t_E) − h_A(t_P)]; hubungan langsung dengan residu waktu tiba r(t) = ∫₀<sup>t</sup> z(t') dt'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p̂ adalah vektor satuan menuju pulsar; Ω̂ adalah vektor satuan arah rambat GW; h_A adalah amplitudo polarisasi (+, ×).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integrasikan pergeseran frekuensi z(t) terhadap waktu untuk menghitung amplitudo residu waktu tiba r(t) akibat gelombang monokromatik berfrekuensi f_GW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang gravitasi sinusoidal berfrekuensi f_GW = 10 nHz (ω = 6,28 × 10<sup>−8</sup> rad s<sup>−1</sup>) dan regangan efektif h_0 = 5 × 10<sup>−15</sup> menghasilkan amplitudo residu maksimum r_max ≈ h_0 / ω ≈ 5 × 10<sup>−15</sup> / (6,28 × 10<sup>−8</sup>) ≈ 79,6 ns! Latihan: Mengapa amplitudo residu r(t) bergantung secara terbalik terhadap frekuensi gelombang f_GW?</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan gelombang datar (<em>plane wave</em>) berlaku valid ketika jarak sumber GW ≫ jarak pulsar–Bumi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar matematis untuk pemisahan <em>Earth term</em> dan <em>pulsar term</em> (Bab 15.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gelombang gravitasi secara fisik mengubah kecepatan putar mekanis bintang neutron itu sendiri.</p>
  <p><strong>Sumber:</strong> Estabrook, F. B., &amp; Wahlquist, H. D. (1975), Gen. Relativ. Gravit. 6, 439–447; Detweiler, S. (1979), ApJ 234, 1100–1104.</p>
  </details>

  <details>
  <summary><h3>B. Earth Term dan Pulsar Term pada Waktu Tiba</h3></summary>
  <p><strong>Catatan:</strong> Dua titik ruang-waktu tempat metrik gelombang gravitasi memodulasi berkas cahaya: saat dilepas di pulsar dan saat tiba di Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan peran <em>Earth term</em> yang berkorelasi antar-pulsar dari <em>pulsar term</em> yang tidak berkorelasi pada latar stokastik.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi waktu tertunda t_P = t_E − (L/c)(1 + Ω̂ · p̂); perbedaan ribuan tahun cahaya (L ~ 1–3 kpc) berarti <em>pulsar term</em> mencerminkan keadaan sumber GW ribuan tahun lebih awal dari <em>Earth term</em>; pada latar stokastik (GWB), <em>pulsar term</em> bertindak sebagai derau diri tambahan (<em>self-noise</em>) sehingga menggandakan varians autokorelasi (θ = 0°).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L adalah jarak Bumi–pulsar (m atau kpc); t_E adalah waktu saat foton tiba di Bumi; t_P adalah waktu saat foton meninggalkan pulsar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih waktu t_E − t_P untuk sebuah pulsar berjarak 1 kpc dan sudut arah gelombang 90° terhadap garis pandang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika gelombang gravitasi merambat tegak lurus garis pandang pulsar (Ω̂ · p̂ = 0) dan jarak pulsar L = 1 kpc (3,260 tahun cahaya), maka <em>pulsar term</em> berasal dari keadaan ruang-waktu 3.260 tahun lebih lampau dibandingkan <em>Earth term</em> di Bumi! Latihan: Mengapa <em>Earth term</em> berkorelasi kuat di antara seluruh pulsar sedangkan <em>pulsar term</em> saling acak untuk GWB?</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk sumber tunggal kontinu (<em>continuous wave</em>), <em>pulsar term</em> dapat dimanfaatkan untuk mengukur evolusi frekuensi sumber ribuan tahun sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 15.A ke penurunan fungsi Hellings–Downs (Bab 15.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal GW selalu memodulasi seluruh pulsar di galaksi tepat pada momen <em>waktu kosmik absolut</em> yang sama.</p>
  <p><strong>Sumber:</strong> Jenet, F. A., Lommen, A., Larson, S. L., &amp; Wen, L. (2004), ApJ 606, 799–803.</p>
  </details>

  <details>
  <summary><h3>C. Kurva Korelasi Spasial Hellings–Downs (1983)</h3></summary>
  <p><strong>Catatan:</strong> Tanda tangan kuadrupol unik di langit yang membedakan gelombang gravitasi Einstein dari segala jenis derau lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai fungsi korelasi Hellings–Downs ζ(θ) untuk sembarang sudut pisah pulsar θ_ab dan menafsirkan bentuk kurvanya.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus analitik latar GW isotropik tak terpolarisasi (Hellings &amp; Downs 1983): x = ½(1 − cos θ_ab), Γ_HD(θ) = ½ − x/4 + (3/2) x ln x + ½ δ_ab; nilai khas: mendekati +0,5 pada sudut sangat kecil (θ → 0°), melintasi nol sekitar ~38° dan ~122°, mencapai minimum negatif −0,145 di θ ≈ 90°, lalu naik kembali ke +0,25 di θ = 180° (pasangan antipodal).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>δ_ab adalah delta Kronecker (1 untuk pulsar sama, termasuk <em>pulsar term</em>, sehingga Γ_HD(0) = 1 untuk a = b dan → 0,5 untuk a ≠ b saat θ → 0°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi fungsi x = ½(1 − cos θ) dan Γ_HD(θ) pada sudut 10°, 30°, 60°, 90°, 120°, dan 180° untuk memetakan profil kuadrupolnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sudut pisah θ = 90° (x = 0,5), Γ_HD(90°) = 0,5 − 0,125 + 1,5 × 0,5 × ln(0,5) = 0,375 − 0,5199 = −0,1449 (korelasi negatif!); pada θ = 180° (x = 1, ln 1 = 0), Γ_HD(180°) = 0,5 − 0,25 + 0 = +0,2500; pada θ = 30° (x = 0,0670), Γ_HD(30°) = +0,2116. Latihan: Mengapa dua pulsar yang berjarak sudut ~90° justru menunjukkan korelasi waktu tiba <em>negatif</em> saat dilalui gelombang gravitasi?</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku untuk latar isotropik polarisasi tensor GR standar; mode polarisasi alternatif (skalar/vektor) menghasilkan kurva korelasi berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur absolut pembuktian deteksi pada hasil NANOGrav 15-year (Bab 17.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal latar gelombang gravitasi seharusnya memiliki korelasi positif yang seragam di seluruh sudut langit.</p>
  <p><strong>Sumber:</strong> Hellings, R. W., &amp; Downs, G. S. (1983), ApJL 265, L39–L42.</p>
  </details>

  <details>
  <summary><h3>D. Membedakan Sinyal Kuadrupol (GW) dari Monopol (Jam) dan Dipol (Ephemeris)</h3></summary>
  <p><strong>Catatan:</strong> Tiga bentuk kurva korelasi sudut fundamental sebagai filter diagnostik terhadap sinyal palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan secara kuantitatif fungsi korelasi monopol, dipol, dan kuadrupol dalam analisis PTA.</p>
  <h4>Poin bahasan</h4>
  <p>Monopol (kesalahan jam atom): Γ_mono(θ) = 1 (konstan positif di seluruh sudut); dipol (kesalahan posisi SSB / <em>ephemeris</em>): Γ_dip(θ) = cos θ (+1 di 0°, 0 di 90°, −1 di 180°); kuadrupol (gelombang gravitasi): kurva Hellings–Downs (+0,5 di 0°⁺, −0,145 di 90°, +0,25 di 180°).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CURN adalah <em>Common-Spectrum Uncorrelated Red Noise</em> (sinyal ber-spektrum sama tanpa korelasi spasial, Γ = 0 untuk a ≠ b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji nilai korelasi pasangan pulsar pada sudut θ ≈ 180° (berlawanan langit) untuk segera memisahkan efek <em>ephemeris</em> dari efek gelombang gravitasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sepasang pulsar antipodal (θ = 180°) memperlihatkan korelasi kuat mendekati −1, sinyal tersebut bersifat dipolar (<em>ephemeris</em> Tata Surya); bila mendekati +1, bersifat monopol (jam referensi); bila mendekati +0,25 (dengan minimum negatif di ~90°), itulah tanda tangan kuadrupol gelombang gravitasi! Latihan: Mengapa munculnya CURN saja belum cukup untuk mendeklarasikan penemuan GW?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi fisik kurva; statistik Bayes faktor (BF) pembanding model dijelaskan di Bab 17.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan kesalahan sistematis Bab 11.E dan 12.B dengan metode validasi NANOGrav 2023 (Bab 17.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumumkan deteksi gelombang gravitasi hanya karena seluruh pulsar menunjukkan pola <em>red noise</em> dengan indeks spektral mirip.</p>
  <p><strong>Sumber:</strong> Tinto, M., &amp; Armstrong, J. W. (1999), ApJ 513, 355; Agazie, G. et al. (2023), ApJL 951, L8.</p>
  </details>

  <details>
  <summary><h3>E. Polarisasi Non-GR: Pengujian Mode Skalar dan Vektor</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan jaringan pulsar untuk menguji teori gravitasi alternatif di luar relativitas umum Einstein.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana PTA dapat membatasi hingga enam mode polarisasi gelombang gravitasi metrik umum.</p>
  <h4>Poin bahasan</h4>
  <p>Relativitas umum hanya membolehkan 2 polarisasi tensor (+ dan ×); teori metrik umum membolehkan tambahan polarisasi <em>breathing</em> (skalar melintang), skalar longitudinal, dan 2 mode vektor; bentuk korelasi spasial berbeda yang diturunkan Lee, Jenet &amp; Price (2008).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h_b adalah amplitudo mode skalar <em>breathing</em>; h_l adalah mode skalar longitudinal; h_x, h_y adalah mode vektor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kurva korelasi polarisasi <em>breathing</em> (Γ_b(θ) = ¾ + ¼ cos θ untuk a ≠ b) terhadap Hellings–Downs pada sudut 90° dan 180°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sudut pisah θ = 90°, korelasi mode skalar <em>breathing</em> bernilai Γ_b(90°) = +0,75 (positif besar), kontras tajam terhadap Hellings–Downs GR yang bernilai −0,145 (negatif)! Latihan: Mengapa data PTA saat ini lebih mendukung polarisasi tensor GR dibanding skalar murni?</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas detail terhadap model teori gravitasi spesifik (mis. <em>massive graviton</em>) tidak diturunkan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup teori respons sinyal Bab 15 sebelum membahas sumber astrofisika GWB pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh sinyal gelombang gravitasi secara apriori tidak bisa memiliki mode polarisasi selain + dan ×.</p>
  <p><strong>Sumber:</strong> Lee, K. J., Jenet, F. A., &amp; Price, R. H. (2008), ApJ 685, 1304–1319; Agazie, G. et al. (2024), ApJL 964, L14.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Sumber Gelombang Gravitasi Nanohertz dan Latar Stokastik (GWB)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kandidat sumber utama sinyal gelombang gravitasi nanohertz: populasi biner lubang hitam supermasif (SMBHB) serta skenario kosmologi alam semesta awal.</p>

  <details>
  <summary><h3>A. Populasi Biner Lubang Hitam Supermasif (SMBHB) sebagai Sumber Utama</h3></summary>
  <p><strong>Catatan:</strong> Terbentuknya pasangan lubang hitam bermassa 10<sup>8</sup>–10<sup>10</sup> M<sub>☉</sub> akibat merger galaksi masif sepanjang sejarah kosmos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana superposisi inkoheren jutaan SMBHB yang sedang ber-inspiral membentuk latar stokastik GWB.</p>
  <h4>Poin bahasan</h4>
  <p>Merger galaksi → gesekan dinamis (<em>dynamical friction</em>) → pengerasan biner bintang → <em>final parsec problem</em> → fase pancaran GW nanohertz; frekuensi pancaran f_GW = 2 f_orb; estimasi jumlah sistem SMBHB aktif di pita PTA pada berbagai pergeseran merah z ~ 0–2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M_chirp = (M_1 M_2)<sup>3/5</sup> / (M_1 + M_2)<sup>1/5</sup> adalah massa <em>chirp</em> biner SMBH (M<sub>☉</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung frekuensi gelombang gravitasi f_GW dan skala separasi orbit a untuk biner dua lubang hitam bermassa masing-masing 10<sup>9</sup> M<sub>☉</sub> dengan periode orbit 2 tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Biner SMBH bermassa total M = 2 × 10<sup>9</sup> M<sub>☉</sub> berperiode orbit P_orb = 2 tahun (6,31 × 10<sup>7</sup> s) memancarkan GW pada frekuensi f_GW = 2 / P_orb ≈ 31,7 nHz (1 yr<sup>−1</sup>) dengan separasi orbit Keplerian a = [G M P_orb² / (4π²)]<sup>1/3</sup> ≈ 1,4 × 10<sup>15</sup> m ≈ 0,045 pc (~9.300 AU)! Latihan: Mengapa sumber SMBHB tetap berada di pita frekuensi PTA selama jutaan tahun tanpa cepat mengalami <em>merger</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada fisika sumber gelombang gravitasi; dinamika pembentukan dan evolusi galaksi induk dibahas pada Buku 29–31.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan konteks astrofisika untuk spektrum pangkat <em>strain</em> Bab 16.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal latar GWB nanohertz berasal dari satu pasang lubang hitam tunggal yang meledak seketika.</p>
  <p><strong>Sumber:</strong> Begelman, M. C., Blandford, R. D., &amp; Rees, M. J. (1980), Nature 287, 307–309; Rajagopal, M., &amp; Romani, R. W. (1995), ApJ 446, 543–549.</p>
  </details>

  <details>
  <summary><h3>B. Spektrum Regangan Karakteristik h_c(f) dan Indeks Spektral γ = 13/3</h3></summary>
  <p><strong>Catatan:</strong> Penurunan hukum pangkat universal bagi latar gelombang gravitasi dari biner kuadrupol melingkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan hubungan antara indeks regangan karakterisik α_GW = −2/3 dan indeks kerapatan spektral residu timing γ = 13/3.</p>
  <h4>Poin bahasan</h4>
  <p>Model Phinney (2001): h_c(f) = A_GWB (f / f_yr)<sup>−2/3</sup>; kerapatan spektral daya residu waktu tiba S_r(f) = [h_c(f)²] / (12π² f³) ∝ f<sup>−13/3</sup> (γ = 13/3 ≈ 4,333); alasan mengapa sinyal GWB berupa <em>red noise</em> yang sangat tajam di frekuensi rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_yr = 1 yr<sup>−1</sup> ≈ 31,688 nHz; A_GWB adalah amplitudo regangan pada frekuensi referensi 1 yr<sup>−1</sup>; γ adalah indeks spektral negatif residu waktu tiba.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai h_c(f) pada f = 3,17 nHz, 10 nHz, dan 31,7 nHz untuk amplitudo NANOGrav 15-yr A_GWB = 2,4 × 10<sup>−15</sup>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan A_GWB = 2,4 × 10<sup>−15</sup> pada f_yr = 31,69 nHz, diperoleh: h_c(31,7 nHz) = 2,40 × 10<sup>−15</sup>; h_c(10,0 nHz) = 2,40 × 10<sup>−15</sup> × (10/31,69)<sup>−2/3</sup> ≈ 5,18 × 10<sup>−15</sup>; dan h_c(3,17 nHz) ≈ 1,11 × 10<sup>−14</sup> — lebih dari 4,6 kali lebih besar di frekuensi sepuluh kali lebih rendah! Latihan: Tunjukkan secara aljabar mengapa h_c ∝ f<sup>−2/3</sup> menghasilkan S_r(f) ∝ f<sup>−13/3</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi orbit melingkar murni yang digerakkan GW saja; interaksi lingkungan gas/bintang dan eksentrisitas tinggi melengkungkan spektrum di f &lt; 10 nHz.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi model acuan analisis Bayesian NANOGrav 2023 pada Bab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal latar GWB memiliki spektrum datar (<em>white noise</em>, γ = 0) seperti derau termal instrumen.</p>
  <p><strong>Sumber:</strong> Phinney, E. S. (2001), arXiv:astro-ph/0108028; Agazie, G. et al. (2023), ApJL 951, L8.</p>
  </details>

  <details>
  <summary><h3>C. Masalah Parsek Terakhir (Final Parsec Problem) dan Pelemahan Spektrum</h3></summary>
  <p><strong>Catatan:</strong> Tanda tangan interaksi lingkungan bintang dan piringan gas pada kelengkungan spektrum <em>turnover</em> frekuensi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa penyimpangan indeks spektral terukur (γ ≈ 3,2) dari 13/3 dapat mengungkapkan kopling lingkungan SMBHB.</p>
  <h4>Poin bahasan</h4>
  <p>Pengosongan kerucut kehilangan bintang (<em>loss cone depletion</em>); percepatan inspiral oleh piringan gas sirkumbiner atau eksentrisitas orbit tinggi; pergeseran energi dari pita frekuensi rendah ke tinggi yang menurunkan indeks γ dari 4,33 menjadi ~3,0–3,8 (<em>spectral flattening</em> atau <em>turnover</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Turnover frequency adalah frekuensi tempat mekanisme disipasi lingkungan melampaui efisiensi pancaran GW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai posterior γ terukur terhadap garis fidusial γ = 13/3 untuk menguji apakah data konsisten dengan inspiral GW murni.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengamatan NANOGrav 15-year dalam model hukum pangkat bebas melaporkan γ = 3,2 ± 0,6, sedikit lebih landai daripada prediksi GW murni γ = 13/3 ≈ 4,33 (meskipun nilai 13/3 masih masuk dalam wilayah kredibel ~99%). Latihan: Bagaimana eksentrisitas biner yang tinggi mengubah bentuk spektrum <em>characteristic strain</em> h_c(f)?</p>
  <h4>Batas Cakupan</h4>
  <p>Interpretasi astrofisika penuh membutuhkan presisi statistik yang lebih tinggi dari IPTA DR3.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan Bab 16.B dan menghubungkan ke alternatif kosmologis (Bab 16.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap indeks γ = 3,2 secara otomatis menggugurkan hipotesis biner lubang hitam supermasif.</p>
  <p><strong>Sumber:</strong> Milosavljević, M., &amp; Merritt, D. (2001), ApJ 563, 34–62; Agazie, G. et al. (2023), ApJL 952, L37.</p>
  </details>

  <details>
  <summary><h3>D. Alternatif Kosmologis: Tali Kosmik, Transisi Fase, dan Inflasi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sinyal nanohertz juga menarik perhatian fisikawan partikel dan kosmolog alam semesta awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan bentuk spektrum GWB dari sumber kosmologis terhadap prediksi populasi SMBHB.</p>
  <h4>Poin bahasan</h4>
  <p>Kandidat non-astrofisika: (1) <em>cosmic strings</em> (jaringan cacat topologis simetri pecah awal), (2) transisi fase orde pertama (mis. skala QCD ~100 MeV), (3) <em>scalar-induced gravitational waves</em> (SIGW) dari fluktuasi primordial besar, (4) gelombang gravitasi primordial inflasi; keterkaitan densitas energi Ω_GW(f) = (2π² / 3H₀²) f² h_c(f)².</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ω_GW(f) adalah rapat energi gelombang gravitasi per interval logaritma frekuensi dalam satuan rapat kritis alam semesta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversikan amplitudo regangan h_c = 2,4 × 10<sup>−15</sup> pada f = 31,7 nHz ke nilai Ω_GW(f) menggunakan H₀ ≈ 70 km s<sup>−1</sup> Mpc<sup>−1</sup> (2,27 × 10<sup>−18</sup> s<sup>−1</sup>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada f = 3,17 × 10<sup>−8</sup> Hz dan h_c = 2,4 × 10<sup>−15</sup>, diperoleh Ω_GW ≈ [2π² / (3 × (2,27×10<sup>−18</sup>)²)] × (3,17×10<sup>−8</sup>)² × (2,4×10<sup>−15</sup>)² ≈ 7,4 × 10<sup>−9</sup>! Nilai ini jauh lebih besar daripada prediksi inflasi standar (~10<sup>−16</sup>). Latihan: Mengapa sumber kosmologis belum dapat dikesampingkan hanya dari spektrum 1D?</p>
  <h4>Batas Cakupan</h4>
  <p>Teori kosmologi inflasi dan fisika partikel primordial dibahas mendalam di Buku 36–39.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas cakupan PTA ke rumpun Kosmologi dan Alam Semesta Awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bukti korelasi Hellings–Downs otomatis mengidentifikasi jenis sumber fisiknya (SMBHB vs tali kosmik).</p>
  <p><strong>Sumber:</strong> Afzal, A. et al. (2023), ApJL 951, L11 (NANOGrav 15-yr New Physics).</p>
  </details>

  <details>
  <summary><h3>E. Deteksi Sumber Tunggal Kontinu (CW) dan Burst with Memory</h3></summary>
  <p><strong>Catatan:</strong> Target generasi berikutnya setelah latar stokastik: mengisolasi satu pasang lubang hitam supermasif paling dekat atau paling masif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung regangan karakteristik satu sumber biner kontinu (CW) dan menjelaskan ciri tanda tangannya di langit.</p>
  <h4>Poin bahasan</h4>
  <p>Gelombang gravitasi monokromatik <em>continuous wave</em> (CW) ber-amplitudo h_0 ∝ M_chirp<sup>5/3</sup> f_GW<sup>2/3</sup> / D_L; contoh kandidat dekat seperti biner blazar OJ 287; tanda tangan <em>burst with memory</em> (BWM) berupa lompatan langkah periodik permanen (Δν/ν) serentak di banyak pulsar akibat merger tunggal SMBH.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D_L adalah jarak luminositas menuju sumber SMBHB (Mpc atau Gpc).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung amplitudo h_0 bagi sebuah SMBHB bermassa <em>chirp</em> 10<sup>9</sup> M<sub>☉</sub> pada jarak 100 Mpc dan f_GW = 10 nHz untuk membandingkan terhadap batas atas PTA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Biner SMBH bermassa <em>chirp</em> 10<sup>9</sup> M<sub>☉</sub> pada jarak D_L = 100 Mpc yang berputar di f_GW = 10 nHz menghasilkan regangan puncak seorde ~10<sup>−15</sup>–10<sup>−14</sup> — berada tepat di ambang kepekaan dataset PTA masa kini dan mendatang! Latihan: Apa perbedaan antara <em>glitch</em> satu pulsar dengan sinyal <em>burst with memory</em> (BWM)?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterdeteksian sinyal CW/BWM; teori model akresi spesifik OJ 287 dibahas di Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup inventaris sumber Bab 16 sebelum beralih ke analisis statistik dan hasil kolaborasi 2023 (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketiadaan deteksi sumber tunggal (CW) hingga saat ini membuktikan sinyal GWB 2023 tidak nyata.</p>
  <p><strong>Sumber:</strong> Agazie, G. et al. (2023), ApJL 951, L50 (NANOGrav Individual Binaries); Arzoumanian, Z. et al. (2015), ApJ 810, 150.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Analisis Data PTA, Model Kebisingan, dan Hasil Kolaborasi 2023</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah metode statistik modern di balik klaim bukti gelombang gravitasi nanohertz: pemisahan derau putih, red noise intrinsik, DM kromatik, analisis Bayesian, serta hasil serentak konsorsium global 2023.</p>

  <details>
  <summary><h3>A. Derau Putih (White Noise): EFAC, EQUAD, dan ECORR</h3></summary>
  <p><strong>Catatan:</strong> Karakterisasi kesalahan pengukuran tak berkorelasi antar-sesi sebelum mencari sinyal berjangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran tiga parameter baku kalibrasi derau putih dalam perangkat lunak analisis PTA.</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh kesalahan radiometer σ_TOA; parameter EFAC (faktor skala pengali ketidakpastian); EQUAD (varians kuadratik tambahan akibat <em>jitter</em> pulsa intrinsik); ECORR (korelasi antar-kanal frekuensi dalam satu epoch/sesi pengamatan yang sama); kovarians derau putih N.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>σ_eff² = EFAC² (σ_TOA² + EQUAD²) adalah varian derau putih efektif per titik data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ketidakpastian efektif σ_eff jika σ_TOA = 0,20 μs, EFAC = 1,1, dan EQUAD = 0,15 μs.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Substitusi σ_TOA = 0,20 μs dan EQUAD = 0,15 μs memberi √(0,20² + 0,15²) = 0,25 μs. Dikalikan EFAC = 1,1 menghasilkan σ_eff = 0,275 μs (275 ns). Latihan: Mengapa korelasi <em>pulse jitter</em> antar-sub-band di satu sesi yang sama tidak dapat diperbaiki hanya dengan memperpanjang waktu integrasi per-epoch secara tak terbatas?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada model statistik derau putih; rincian optimasi aljabar matriks <em>Woodbury identity</em> tidak diuraikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan matriks kovarians derau sebelum memasuki <em>red noise</em> dan korelasi spasial (Bab 17.B–C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan <em>pulse jitter</em> dan langsung mempercayai batas kesalahan radiometer mentah untuk pulsar terang di teleskop besar (seperti FAST).</p>
  <p><strong>Sumber:</strong> Arzoumanian, Z. et al. (2015), ApJ 813, 65; Romano, J. D. et al. (2024), Phys. Rev. D 109, 103012.</p>
  </details>

  <details>
  <summary><h3>B. Red Noise Intrinsik dan Variasi DM Kromatik</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan fluktuasi putaran internal pulsar dan plasma antarbintang dari sinyal latar gelombang gravitasi akromatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan basis Fourier dan sifat ketergantungan frekuensi radio ν<sup>−2</sup> untuk memisahkan derau kromatik DM dari sinyal GW.</p>
  <h4>Poin bahasan</h4>
  <p>Model <em>Gaussian Process</em> dengan basis Fourier 30 bin frekuensi (2–60 nHz); derau intrinsik rotasi (<em>spin noise</em>, akromatik tetapi tak berkorelasi antar-pulsar); variasi DM(t) dan hamburan kromatik (bergantung ν<sup>−2</sup> hingga ν<sup>−4</sup>); bahaya kebocoran daya jika pengamatan hanya dilakukan pada satu pita frekuensi sempit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A_a dan γ_a adalah amplitudo dan indeks spektral <em>red noise</em> intrinsik pulsar ke-a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan perubahan amplitudo residu akibat ΔDM pada frekuensi 0,4 GHz vs 1,4 GHz untuk menunjukkan daya pisah multifrekuensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perubahan kecil ΔDM = 10<sup>−4</sup> pc cm<sup>−3</sup> menggeser TOA pada 1,4 GHz hanya sebesar 4,149×10<sup>−3</sup> × 10<sup>−4</sup> / 1,4² ≈ 0,21 μs, namun pada 0,4 GHz menggesernya sebesar 2,59 μs — lebih dari 12 kali lebih besar! Sebaliknya, sinyal GW tetap sama persis (akromatik) di kedua frekuensi. Latihan: Mengapa pengamatan pita lebar (<em>ultra-wideband receiver</em>) sangat membantu akurasi PTA?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip pemodelan; rincian kode Python enterprise atau libstempo tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan efek dispersi Bab 4.B dan <em>timing noise</em> Bab 6.D ke model interferensi GWB (Bab 17.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira variasi DM(t) akibat awan plasma antarbintang bersifat bebas frekuensi seperti gelombang gravitasi.</p>
  <p><strong>Sumber:</strong> Cordes, J. M., &amp; Shannon, R. M. (2010), arXiv:1010.3785; Agazie, G. et al. (2023), ApJL 951, L8.</p>
  </details>

  <details>
  <summary><h3>C. Statistik Deteksi: Bayesian Factor dan Optimal Statistic</h3></summary>
  <p><strong>Catatan:</strong> Dua kerangka matematika komplementer untuk membuktikan keberadaan korelasi Hellings–Downs di atas kebetulan acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan bukti Bayesian (model HD vs CURN) dari <em>frequentist optimal statistic</em> serta uji <em>sky scrambles</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor Bayes BF = P(data | HD) / P(data | CURN); <em>frequentist Optimal Statistic</em> (OS) untuk menaksir amplitudo Â²_GWB dan rasio sinyal-terhadap-derau (S/N) korelasi silang antar-pasangan pulsar; uji permutasi non-parametrik <em>sky scrambles</em> dan <em>phase shifts</em> untuk memperoleh <em>p-value</em> empiris yang bebas asumsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>HD = model dengan korelasi Hellings–Downs; CURN = <em>Common-Spectrum Uncorrelated Red Noise</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi signifikansi statistik <em>p-value</em> ke dalam ukuran deviasi standar σ (mis. p = 10<sup>−3</sup> ≈ 3,1σ; p = 5 × 10<sup>−5</sup> ≈ 3,9σ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika analisis Bayesian menghasilkan p-value ≈ 10<sup>−3</sup> (~3σ) dan <em>optimal statistic</em> menghasilkan p-value ≈ 5 × 10<sup>−5</sup> hingga 1,9 × 10<sup>−4</sup> (~3,5–4σ), ini menunjukkan bukti kuat (<em>evidence</em>) atas keberadaan korelasi Hellings–Downs meski belum mencapai ambang <em>discovery</em> 5σ (p &lt; 5,7 × 10<sup>−7</sup>). Latihan: Mengapa uji <em>sky scrambles</em> penting untuk menghindari bias sistematis dari model <em>ephemeris</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi statistik hasil PTA; tidak menurunkan integral MCMC atau <em>nested sampling</em> secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung untuk membaca angka hasil kolaborasi 2023 pada Bab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan bukti 3–4σ (p ~ 10<sup>−4</sup>) dengan standar penemuan penuh 5σ fisika partikel.</p>
  <p><strong>Sumber:</strong> Chamberlin, S. J. et al. (2015), Phys. Rev. D 91, 044048; Romano, J. D. et al. (2024), Phys. Rev. D 109, 103012.</p>
  </details>

  <details>
  <summary><h3>D. Temuan Bersejarah 2023: NANOGrav 15-Year, EPTA, PPTA, dan CPTA</h3></summary>
  <p><strong>Catatan:</strong> Konsensus global pertama (Juni 2023) mengenai bukti kuat latar gelombang gravitasi nanohertz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan amplitudo regangan, indeks spektral, dan tingkat signifikansi yang dilaporkan keempat kolaborasi besar pada Juni 2023.</p>
  <h4>Poin bahasan</h4>
  <p>NANOGrav 15-year (Agazie et al. 2023, <em>ApJL</em> 951, L8; 68 MSP, 16,03 tahun): A_GWB = 2,4<sup>+0,7</sup><sub>−0,6</sub> × 10<sup>−15</sup> (γ = 13/3), atau A_GWB = 6,4<sup>+4,2</sup><sub>−2,7</sub> × 10<sup>−15</sup> dengan γ = 3,2 ± 0,6, korelasi HD 3–4σ; EPTA DR2new+InPTA (~2–3σ, A ≈ 2,5 × 10<sup>−15</sup>); PPTA DR3 (~2σ, A ≈ 2,0 × 10<sup>−15</sup>); CPTA FAST (4,6σ pada <em>dataset</em> pendek 3,4 tahun).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh amplitudo dilaporkan pada frekuensi referensi standar f_yr = 1 yr<sup>−1</sup> ≈ 31,69 nHz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa konsistensi rentang ketidakpastian 90% kredibel antar-kolaborasi independen pada grafik kontur (A_GWB, γ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rentang median amplitudo NANOGrav (2,4 × 10<sup>−15</sup>), EPTA (~2,5 × 10<sup>−15</sup>), dan PPTA (~2,0 × 10<sup>−15</sup>) seluruhnya saling tumpang tindih secara konsisten di dalam pita kesalahan ~0,6 × 10<sup>−15</sup> — membuktikan sinyal tersebut bukan artefak perangkat keras satu teleskop! Latihan: Mengapa CPTA dapat mencapai signifikansi awal tinggi hanya dalam 3,4 tahun dengan 57 MSP?</p>
  <h4>Batas Cakupan</h4>
  <p>Status pada 2023 adalah bukti kuat (<em>evidence</em>, &lt;5σ); penggabungan dataset global IPTA DR3 ditujukan untuk menembus ambang penemuan 5σ.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh teori PTA Bab 14–16 dengan masa depan observatorium Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim bahwa satu makalah tunggal NANOGrav 2023 sudah melampaui 5σ dan membuktikan identitas sumber SMBHB secara mutlak.</p>
  <p><strong>Sumber:</strong> Agazie, G. et al. (2023), ApJL 951, L8; EPTA &amp; InPTA Collaborations (2023), A&amp;A 678, A50; Reardon, D. J. et al. (2023), ApJL 951, L6; Xu, H. et al. (2023), Res. Astron. Astrophys. 23, 075024.</p>
  </details>

  <details>
  <summary><h3>E. Validasi Silang, Dropout Analysis, dan Uji Sistematis</h3></summary>
  <p><strong>Catatan:</strong> Cara ilmuwan PTA menguji apakah satu pulsar dominan atau artefak jam secara tidak sengaja menciptakan sinyal Hellings–Downs palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prosedur <em>dropout analysis</em>, uji <em>jackknife</em>, dan verifikasi independen lintas perangkat lunak.</p>
  <h4>Poin bahasan</h4>
  <p>Uji <em>dropout</em>: mematikan satu pulsar per satu (mis. PSR J1909−3744) untuk memastikan sinyal tidak disokong satu bintang saja; uji <em>leave-one-out</em> per-teleskop; pengecekan ulang korelasi menggunakan paket perangkat lunak independen (ENTERPRISE, libstempo, PINT, TEMPO2); evaluasi apakah efek monopol/dipol tersisa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dropout factor mengukur kontribusi satu pulsar terhadap bukti sinyal bersama (BF_on / BF_off).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks pemeriksaan kualitas (<em>checklist</em>) validasi sebelum sebuah dataset PTA dipublikasikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada dataset NANOGrav 15-year, apabila sebuah sinyal palsu hanya berasal dari derau <em>red noise</em> berlebih di satu pulsar terang, nilai faktor Bayes akan anjlok drastis ke ~1 saat pulsar tersebut dikeluarkan dalam <em>dropout analysis</em>. Nyatanya sinyal HD tetap kuat tersebar merata di banyak pasangan! Latihan: Mengapa membandingkan hasil menggunakan dua paket pemrosesan independen sangat krusial?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada validasi metodologis; tidak menyalin konfigurasi kode MCMC.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis data PTA (Bab 17) sebelum meninjau masa depan dan pertanyaan terbuka di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil S/N tinggi dari satu <em>pipeline</em> statistik tunggal tanpa melakukan uji <em>dropout</em> dan kontrol sistematis.</p>
  <p><strong>Sumber:</strong> Agazie, G. et al. (2023), ApJL 951, L8; International Pulsar Timing Array (2024), ApJ 966, 105.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Observatorium Masa Depan, Tantangan Terbuka, dan Sintesis</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum lonjakan sensitivitas teleskop generasi mendatang (FAST, MeerKAT, SKA), masalah fisika pulsar yang belum terpecahkan, serta sintesis peran pulsar sebagai mercusuar dan jam presisi kosmos.</p>

  <details>
  <summary><h3>A. Era Teleskop Raksasa: FAST, MeerKAT, CHIME, dan SKA</h3></summary>
  <p><strong>Catatan:</strong> Revolusi sensitivitas pengumpulan sinyal radio yang diproyeksikan melipatgandakan katalog pulsar dari ~3.500 menuju &gt;20.000 objek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kemampuan pengumpulan fluks (<em>gain</em> G) dan strategi survei teleskop modern dalam meningkatkan kepekaan <em>pulsar timing</em>.</p>
  <h4>Poin bahasan</h4>
  <p>FAST (aperture efektif 300 m, <em>gain</em> ~16 K Jy<sup>−1</sup>); MeerKAT (64 piringan 13,5 m di Afrika Selatan, program MeerTime &amp; TRAPUM); CHIME (pemantauan harian <em>high-cadence</em> belahan utara); <em>Square Kilometre Array</em> (SKA-Low &amp; SKA-Mid, target ribuan MSP baru dan presisi TOA puluhan nanodetik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gain G (K Jy<sup>−1</sup>) adalah kepekaan efektif luas penangkap teleskop; S_min ∝ T_sys / (G √(n_p t_int Δν)) adalah persamaan radiometer minimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan waktu integrasi yang dibutuhkan oleh teleskop ber-<em>gain</em> 16 K Jy<sup>−1</sup> (FAST) terhadap teleskop 2 K Jy<sup>−1</sup> (kelas 100 m) untuk mencapai S/N yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena S/N ∝ G √t_int, menaikkan <em>gain</em> 8 kali lipat (dari 2 menjadi 16 K Jy<sup>−1</sup> dengan T_sys setara) memangkas waktu integrasi yang diperlukan sebesar 8² = 64 kali lipat — sesi 1 jam cukup ditempuh dalam ~56 detik! Latihan: Mengapa <em>high-cadence</em> harian CHIME tetap melengkapi <em>gain</em> tinggi FAST bagi PTA?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dampak astrofisika pengamatan; rincian arsitektur teknik sipil dan elektronika korelator tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 14.C menuju proyeksi sensitivitas IPTA DR3 dan era SKA (Bab 18.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah teleskop besar saja langsung memutus batas <em>pulse jitter</em> intrinsik tanpa pengamatan panjang dan banyak pulsar.</p>
  <p><strong>Sumber:</strong> Keane, E. F. et al. (2015), Advancing Astrophysics with the SKA (arXiv:1501.00056); Bailes, M. et al. (2020), PASA 37, e028 (MeerTime).</p>
  </details>

  <details>
  <summary><h3>B. Peta Jalan IPTA DR3, Anisotropi GWB, dan Sumber Tunggal Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Target ilmiah dekade mendatang: mengonfirmasi penemuan 5σ dan memetakan langit gelombang gravitasi nanohertz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana peningkatan jumlah MSP dan durasi waktu memungkinkan pemisahan anisotropi dan penentuan asal sinyal GWB.</p>
  <h4>Poin bahasan</h4>
  <p>Penggabungan data NANOGrav 15-yr + EPTA DR2 + PPTA DR3 + InPTA + MPTA dalam IPTA Data Release 3 (DR3); proyeksi penembusan ambang 5σ; pencarian anisotropi kuadrupol/dipol dalam peta langit GWB (membedakan populasi SMBHB diskret vs latar kosmologis mulus); sinergi multi-messenger optis/sinar-X untuk kandidat SMBHB.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Anisotropi GWB mengukur deviasi rapat daya gelombang gravitasi antar-arah langit menggunakan harmonik bola Y_lm(Ω̂).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkirakan peningkatan S/N GWB seiring waktu pengamatan T_obs pada rezim <em>intermediate/weak signal</em> (S/N ∝ N_p T_obs<sup>13/6</sup> untuk γ = 13/3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu array sudah mencapai S/N = 3,5 dengan T_obs = 15 tahun, dalam rezim <em>weak signal</em> penambahan durasi menjadi 20 tahun saja berpotensi melipatgandakan faktor sensitivitas sebesar (20/15)<sup>13/6</sup> ≈ 1,86 (walau saat memasuki rezim <em>strong signal</em>, laju tumbuh melambat menjadi ∝ √T_obs). Latihan: Bagaimana peta anisotropi GWB membantu membedakan sumber SMBHB dari tali kosmik?</p>
  <h4>Batas Cakupan</h4>
  <p>Proyeksi waktu bergantung pada laju penambahan pulsar stabil baru dan pemodelan derau DM.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan hasil 2023 (Bab 17.D) menuju sintesis penutup (Bab 18.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pertumbuhan S/N latar gelombang gravitasi selalu meningkat tak terbatas mengikuti pangkat T_obs<sup>13/6</sup> selamanya.</p>
  <p><strong>Sumber:</strong> Siemens, X., Ellis, J., Jenet, F., &amp; Romano, J. D. (2013), Class. Quantum Grav. 30, 224015; International Pulsar Timing Array (2024), ApJ 966, 105.</p>
  </details>

  <details>
  <summary><h3>C. Tiga Pertanyaan Terbuka Utama Fisika Pulsar</h3></summary>
  <p><strong>Catatan:</strong> Batas pemahaman manusia masa kini yang masih menjadi agenda riset aktif astrofisika energi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan tiga teka-teki terbesar fisika pulsar beserta observasi penentu untuk menyelesaikannya.</p>
  <h4>Poin bahasan</h4>
  <p>(1) Mekanisme eksak emisi radio koheren (apa pemicu <em>bunching</em> atau <em>maser</em> yang menghasilkan T_B ~ 10<sup>30</sup> K?); (2) Asal-usul batas kecepatan putar empiris ~716 Hz (apakah pengereman gelombang gravitasi <em>r-mode</em> / eliptisitas kerak mengunci spin-up sebelum batas Keplerian?); (3) Eksistensi pulsar berperiode ultra-panjang (seperti PSR J0901−4046, 75,9 s) dan revisi <em>death line</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>r-modes adalah gelombang osilasi Rossby non-aksial di dalam cairan bintang neutron yang berpotensi memancarkan GW kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga masalah terbuka tersebut ke dalam tabel: gejala observasional, hipotesis bersaing, dan instrumen penguji masa depan (SKA, LIGO O5/ET, ngVLA).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika eliptisitas kerak bintang neutron ε ~ 10<sup>−8</sup> mengunci periode rotasi maksimum MSP di ~1,4 ms (716 Hz), gelombang gravitasi kontinu pada frekuensi 2 × 716 = 1.432 Hz dapat dicari oleh detektor interferometri tanah generasi mendatang (Einstein Telescope / Cosmic Explorer). Latihan: Sebutkan satu alasan mengapa pengamatan polarisasi pulsa tunggal beresolusi mikrodetik membantu memecahkan misteri emisi koheren.</p>
  <h4>Batas Cakupan</h4>
  <p>Teka-teki persamaan keadaan nuklir superpadat (EoS) dirujuk kembali ke Buku 42 sebagai pendamping topik ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali celah fisika dari Bab 4.A, Bab 7.D, dan Bab 8.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh fisika dasar emisi radio pulsar sudah tuntas dipecahkan sejak tahun 1970-an.</p>
  <p><strong>Sumber:</strong> Philippov, A., &amp; Kramer, M. (2022), ARA&amp;A 60, 495–558; Caleb, M. et al. (2022), Nature Astronomy 6, 828–836.</p>
  </details>

  <details>
  <summary><h3>D. Sinergi Lintas Buku di Rumpun Lubang Hitam dan Bintang Neutron</h3></summary>
  <p><strong>Catatan:</strong> Integrasi posisi Buku 43 sebagai jembatan antara astrofisika bintang kompak, relativitas umum, dan astronomi multi-messenger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan keterhubungan tematik antara kematian bintang masif, struktur interior, pulsar, dan lubang hitam.</p>
  <h4>Poin bahasan</h4>
  <p>Alur terpadu rumpun: kelahiran PNS &amp; tendangan supernova (Buku 41) → EoS, kerak, &amp; magnetar (Buku 42) → rotasi, mercusuar radio/X/gama, <em>timing</em>, &amp; GW nanohertz (Buku 43) → geometri Schwarzschild/Kerr &amp; horizon (Buku 44–45) → merger biner GW pita audio (Buku 46) → studi kasus observasi lubang hitam (Buku 47).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Multi-messenger memadukan foton elektromagnetik (radio, X, gama), neutrino, dan gelombang gravitasi lintas pita frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat diagram alur konseptual yang memetakan satu parameter fisis kunci yang diwariskan antar-buku (mis. massa &amp; radius → Buku 42; <em>Shapiro delay</em> &amp; NICER → Buku 43; GW merger → Buku 46).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran massa PSR J0740+6620 (~2,08 M<sub>☉</sub>) melalui <em>Shapiro delay</em> (metode Buku 43) menjadi kendala batas bawah paling ketat bagi model EoS materi kuark/hiperon (Buku 42) sekaligus membatasi laju pembentukan lubang hitam bermassa rendah dari supernova (Buku 41). Latihan: Sebutkan pasangan buku yang saling melengkapi dalam pengamatan gelombang gravitasi dari nHz hingga kHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada rangkuman struktural rumpun tanpa mengulang materi teknis buku tetangga.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertegas kembali batas cakupan yang ditetapkan pada Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempelajari pulsar semata sebagai objek terpisah tanpa mengaitkannya dengan fisika supernova, EoS, maupun lubang hitam supermasif.</p>
  <p><strong>Sumber:</strong> Lorimer, D. R., &amp; Kramer, M. (2004), Handbook of Pulsar Astronomy, Cambridge University Press.</p>
  </details>

  <details>
  <summary><h3>E. Sintesis Akhir: Pulsar sebagai Mercusuar, Laboratorium, dan Jam Semesta</h3></summary>
  <p><strong>Catatan:</strong> Penutup menyeluruh yang merangkai perjalanan dari denyut radio 1,337 detik tahun 1967 hingga detektor gelombang gravitasi berskala galaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum empat peran besar pulsar dalam astrofisika modern beserta tonggak angka kuncinya.</p>
  <h4>Poin bahasan</h4>
  <p>Empat pilar warisan pulsar: (1) Mercusuar kosmik untuk memetakan plasma &amp; medan magnet Galaksi (DM, RM, sintilasi); (2) Laboratorium gravitasi ekstrem (Hulse–Taylor, <em>Double Pulsar</em> presisi 0,013%, SEP); (3) Jam presisi terstabil jangka panjang (σ_z ~ 10<sup>−15</sup>, eksoplanet 1992, XNAV); (4) Jaringan PTA pendeteksi gelombang gravitasi nanohertz (korelasi Hellings–Downs 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat pilar saling bertumpu pada satu sifat inti: rotasi bintang neutron bermagnet yang stabil luar biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun ringkasan satu tabel sintesis yang memasangkan tiap pilar dengan instrumen utama, presisi kunci, dan satu rujukan primer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam rentang kurang dari 60 tahun sejak penemuan CP 1919 (1967) dengan resolusi detik di kertas perekam tinta, astronomi pulsar berkembang hingga mencapai presisi TOA ~100 nanodetik — peningkatan ketelitian waktu lebih dari 10 juta kali lipat — yang sanggup menyingkap riak ruang-waktu beramplitudo h_c ≈ 2,4 × 10<sup>−15</sup>! Latihan: Rumuskan dalam satu paragraf bagaimana satu jenis objek kompak mampu menjadi jembatan antara fisika plasma, astrofisika bintang, metrologi waktu, dan kosmologi.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian 18 bab Blueprint Buku 43; naskah buku penuh dan tata letak mengikuti panduan produksi terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi simpulan holistik dari Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mereduksi pulsar sekadar menjadi 'bintang yang berkedip' tanpa mengenali peran metrologi dan relativitas umum presisi tingginya.</p>
  <p><strong>Sumber:</strong> Hewish, A. et al. (1968), Nature 217, 709–713; Kramer, M. et al. (2021), Phys. Rev. X 11, 041050; Agazie, G. et al. (2023), ApJL 951, L8.</p>
  </details>
</details>


<details>
<summary><h2>Daftar Pustaka Pilihan</h2></summary>
<ul>
<li>Abdo, A. A. et al. (2013). The Second Fermi Large Area Telescope Catalog of Gamma-Ray Pulsars. <em>ApJS</em> 208, 17.</li>
<li>Abeysekara, A. U. et al. (2017). Extended gamma-ray sources around pulsars constrain the origin of the positron flux at Earth. <em>Science</em> 358, 911–914.</li>
<li>Agazie, G. et al. (NANOGrav Collaboration, 2023). The NANOGrav 15-year Data Set: Evidence for a Gravitational-Wave Background. <em>ApJL</em> 951, L8. doi:10.3847/2041-8213/acdac6.</li>
<li>Agazie, G. et al. (NANOGrav Collaboration, 2023). The NANOGrav 15-year Data Set: Observations and Timing of 68 Millisecond Pulsars. <em>ApJL</em> 951, L9.</li>
<li>Alpar, M. A., Cheng, A. F., Ruderman, M. A., &amp; Shaham, J. (1982). A new class of radio pulsars. <em>Nature</em> 300, 728–730.</li>
<li>Archibald, A. M. et al. (2009). A Radio Pulsar/X-ray Binary Link. <em>Science</em> 324, 1411–1414.</li>
<li>Archibald, A. M. et al. (2018). Universality of free fall from the orbital motion of a pulsar in a stellar triple system. <em>Nature</em> 559, 73–76.</li>
<li>Bachetti, M. et al. (2014). An ultraluminous X-ray source powered by an accreting neutron star. <em>Nature</em> 514, 202–204.</li>
<li>Backer, D. C., Kulkarni, S. R., Heiles, C., Davis, M. M., &amp; Goss, W. M. (1982). A millisecond pulsar. <em>Nature</em> 300, 615–618.</li>
<li>Baym, G., Pethick, C., Pines, D., &amp; Ruderman, M. (1969). Spin up in neutron stars: The future of the Vela pulsar. <em>Nature</em> 224, 872–874.</li>
<li>Burgay, M. et al. (2003). An increased estimate of the merger rate of double neutron stars from observations of a highly relativistic system. <em>Nature</em> 426, 531–533.</li>
<li>Caleb, M. et al. (2022). Discovery of a radio-emitting neutron star with an ultra-long spin period of 76 s. <em>Nature Astronomy</em> 6, 828–836.</li>
<li>Cordes, J. M., &amp; Lazio, T. J. W. (2002). NE2001. I. A New Model for the Galactic Distribution of Free Electrons and its Fluctuations. arXiv:astro-ph/0207156.</li>
<li>Cromartie, H. T. et al. (2020). Relativistic Shapiro delay measurements of an extremely massive millisecond pulsar. <em>Nature Astronomy</em> 4, 72–76.</li>
<li>Detweiler, S. (1979). Pulsar timing measurements and the search for gravitational waves. <em>ApJ</em> 234, 1100–1104.</li>
<li>Edwards, R. T., Hobbs, G. B., &amp; Manchester, R. N. (2006). TEMPO2, a new pulsar timing package — II. The timing model and precision estimates. <em>MNRAS</em> 372, 1549–1574.</li>
<li>EPTA &amp; InPTA Collaborations (2023). The second data release from the European Pulsar Timing Array III. Search for gravitational wave signals. <em>A&amp;A</em> 678, A50.</li>
<li>Espinoza, C. M., Lyne, A. G., Stappers, B. W., &amp; Kramer, M. (2011). A study of 315 glitches in the rotation of 102 pulsars. <em>MNRAS</em> 414, 1679–1704.</li>
<li>Faucher-Giguère, C.-A., &amp; Kaspi, V. M. (2006). Birth and Evolution of Isolated Radio Pulsars. <em>ApJ</em> 643, 332–355.</li>
<li>Foster, R. S., &amp; Backer, D. C. (1990). Constructing a Pulsar Timing Array. <em>ApJ</em> 361, 300–308.</li>
<li>Gaensler, B. M., &amp; Slane, P. O. (2006). The Evolution and Structure of Pulsar Wind Nebulae. <em>ARA&amp;A</em> 44, 17–47.</li>
<li>Gold, T. (1968). Rotating Neutron Stars as the Origin of the Pulsating Radio Sources. <em>Nature</em> 218, 731–732.</li>
<li>Goldreich, P., &amp; Julian, W. H. (1969). Pulsar Electrodynamics. <em>ApJ</em> 157, 869–880.</li>
<li>Hellings, R. W., &amp; Downs, G. S. (1983). Upper limits on the isotropic gravitational radiation background from pulsar timing analysis. <em>ApJL</em> 265, L39–L42.</li>
<li>Hessels, J. W. T., Ransom, S. M., Stairs, I. H., Freire, P. C. C., Kaspi, V. M., &amp; Camilo, F. (2006). A Radio Pulsar Spinning at 716 Hz. <em>Science</em> 311, 1901–1904. doi:10.1126/science.1123430.</li>
<li>Hewish, A., Bell, S. J., Pilkington, J. D. H., Scott, P. F., &amp; Collins, R. A. (1968). Observation of a Rapidly Pulsating Radio Source. <em>Nature</em> 217, 709–713.</li>
<li>Hobbs, G. et al. (2012). Development of a pulsar-based time-scale. <em>MNRAS</em> 427, 2780–2787.</li>
<li>Hulse, R. A., &amp; Taylor, J. H. (1975). Discovery of a pulsar in a binary system. <em>ApJL</em> 195, L51–L53.</li>
<li>Kaspi, V. M., &amp; Beloborodov, A. M. (2017). Magnetars. <em>ARA&amp;A</em> 55, 261–301.</li>
<li>Kramer, M. et al. (2021). Strong-Field Gravity Tests with the Double Pulsar. <em>Phys. Rev. X</em> 11, 041050. doi:10.1103/PhysRevX.11.041050.</li>
<li>Lorimer, D. R., &amp; Kramer, M. (2004). <em>Handbook of Pulsar Astronomy</em>. Cambridge University Press.</li>
<li>Lyne, A. G., &amp; Graham-Smith, F. (2012). <em>Pulsar Astronomy</em> (4th ed.). Cambridge University Press.</li>
<li>Lyne, A. G., Jordan, C. A., Graham-Smith, F., Espinoza, C. M., Stappers, B. W., &amp; Weltevrede, P. (2015). 45 years of rotation of the Crab pulsar. <em>MNRAS</em> 446, 857–864.</li>
<li>Lyne, A., Hobbs, G., Kramer, M., Stairs, I., &amp; Stappers, B. (2010). Switched Magnetospheric Regulation of Pulsar Spin-Down. <em>Science</em> 329, 408–412.</li>
<li>Manchester, R. N., Hobbs, G. B., Teoh, A., &amp; Hobbs, M. (2005). The Australia Telescope National Facility Pulsar Catalogue. <em>AJ</em> 129, 1993–2006.</li>
<li>McLaughlin, M. A. et al. (2006). Transient radio bursts from rotating neutron stars. <em>Nature</em> 439, 817–820.</li>
<li>Miller, M. C. et al. (2021). The Radius of PSR J0740+6620 from NICER and XMM-Newton Data. <em>ApJL</em> 918, L28.</li>
<li>Ostriker, J. P., &amp; Gunn, J. E. (1969). On the Nature of Pulsars. I. Theory. <em>ApJ</em> 157, 1395–1417.</li>
<li>Pacini, F. (1967). Energy Emission from a Neutron Star. <em>Nature</em> 216, 567–568.</li>
<li>Philippov, A., &amp; Kramer, M. (2022). Pulsar Magnetospheres and Their Radiation. <em>ARA&amp;A</em> 60, 495–558.</li>
<li>Phinney, E. S. (2001). A Practical Theorem on Gravitational Wave Backgrounds. arXiv:astro-ph/0108028.</li>
<li>Radhakrishnan, V., &amp; Cooke, D. J. (1969). Magnetic Poles and the Polarization Structure of Pulsar Radiation. <em>Astrophys. Lett.</em> 3, 225–229.</li>
<li>Reardon, D. J. et al. (2023). Search for an Isotropic Gravitational-wave Background with the Parkes Pulsar Timing Array. <em>ApJL</em> 951, L6.</li>
<li>Riley, T. E. et al. (2021). A NICER View of the Massive Pulsar PSR J0740+6620 Informed by Radio Timing and XMM-Newton Spectroscopy. <em>ApJL</em> 918, L27.</li>
<li>Romano, J. D. et al. (2024). NANOGrav 15-year gravitational-wave background methods. <em>Phys. Rev. D</em> 109, 103012. doi:10.1103/PhysRevD.109.103012.</li>
<li>Ruderman, M. A., &amp; Sutherland, P. G. (1975). Theory of pulsars: polar gaps, sparks, and coherent microwave radiation. <em>ApJ</em> 196, 51–72.</li>
<li>Smith, D. A. et al. (2023). The Third Fermi Large Area Telescope Catalog of Gamma-Ray Pulsars. <em>ApJ</em> 958, 191.</li>
<li>Spitkovsky, A. (2006). Time-dependent Force-free Pulsar Magnetospheres: Axisymmetric and Oblique Rotators. <em>ApJL</em> 648, L51–L54.</li>
<li>Wijnands, R., &amp; van der Klis, M. (1998). A millisecond pulsar in an X-ray binary system. <em>Nature</em> 394, 344–346.</li>
<li>Wolszczan, A., &amp; Frail, D. A. (1992). A planetary system around the millisecond pulsar PSR 1257+12. <em>Nature</em> 355, 145–147.</li>
<li>Xu, H. et al. (2023). Searching for the Nano-Hertz Stochastic Gravitational Wave Background with the Chinese Pulsar Timing Array Data Release I. <em>Res. Astron. Astrophys.</em> 23, 075024.</li>
</ul>
</details>
