<h1>Diagnosis Getaran: Unbalance hingga Kelonggaran</h1>

<h2>Daftar Bab Buku 35</h2>

<p><strong>Batas Cakupan:</strong> Studi kasus diagnosis getaran: ketidakseimbangan massa (komponen 1x RPM), misalignment (komponen 2x RPM, terutama aksial), mechanical loosening (harmonik banyak dan noise floor naik), kerusakan bantalan gelinding (BPFO, BPFI, BSF, FTF tingkat pengantar), dan gear mesh fault; membaca pola spektrum dan tren; mekanisme eksitasi unbalance dan kurva resonansi dibahas di Buku 27 (Konstruksi dan Perancangan Mekanikal) ,  di sini polanya dibaca untuk diagnosis; batasan diagnosis getaran di lapangan. TIDAK membahas penyusunan program predictive maintenance (milik rumpun Perawatan Prediktif dan Condition Monitoring), analisis kegagalan dan FMEA (milik rumpun Analisis Kegagalan Mesin dan FMEA), serta desain ulang komponen.</p>

<details>
<summary><h2>Bab 1: Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah pembacaan spektrum ketidakseimbangan massa (unbalance) pada frekuensi fundamental 1x RPM untuk rotor industri. Penekanan diarahkan pada pemisahan komponen 1x radial dari gangguan struktural dan validasi nilai RMS kecepatan getaran terhadap batas operasi ISO 20816-3:2022.</p>
<details>
<summary><h3>A. Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan mode gagal yang harus dicegah untuk diagnosis pola spektrum ketidakseimbangan massa pada komponen satu kali rpm secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama mode gagal yang harus dicegah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f1 = n/60 (Hz) sebagai frekuensi putar 1x RPM; U = m·e (g·mm) menyatakan ketidakseimbangan massa; F_u = m·e·ω² (N) gaya sentrifugal eksitasi; v_rms (mm/s) kecepatan getaran RMS; Δφ (°) selisih fasa antar titik ukur.</p>
<h4>Rumus &amp; prosedur</h4><p>ω = 2π·n/60 (rad/s); F_u = m·e·ω² = (U/1000)·(2π·n/60)²; rasio dominansi R_1x = A_1x / A_total_rms. Untuk v_rms pita 10–1000 Hz, bandingkan terhadap batas zona B/C ISO 20816-3:2022 (mesin kaku Grup 2: 2,8 mm/s dan 4,5 mm/s).</p>
<h4>Contoh &amp; latihan</h4><p>Rotor kipas 1500 RPM (f1 = 25,0 Hz, ω = 157,1 rad/s) dengan massa uji 0,020 kg pada jari-jari 150 mm menghasilkan ketidakseimbangan U = 3000 g·mm dan gaya sentrifugal F_u = 74,0 N. Jika amplitudo 1x radial mencapai 3,8 mm/s RMS dari total 4,2 mm/s RMS, rasio dominansi 1x = 90,5%. Latihan: Hitung f1 dan F_u bila putaran naik menjadi 1800 RPM untuk U = 3000 g·mm (kunci: f1 = 30,0 Hz; F_u = 106,6 N).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis mode gagal yang harus dicegah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>B. Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemilihan komponen dari katalog pabrikan untuk diagnosis pola spektrum ketidakseimbangan massa pada komponen satu kali rpm secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemilihan komponen dari katalog pabrikan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f1 = n/60 (Hz) sebagai frekuensi putar 1x RPM; U = m·e (g·mm) menyatakan ketidakseimbangan massa; F_u = m·e·ω² (N) gaya sentrifugal eksitasi; v_rms (mm/s) kecepatan getaran RMS; Δφ (°) selisih fasa antar titik ukur.</p>
<h4>Rumus &amp; prosedur</h4><p>ω = 2π·n/60 (rad/s); F_u = m·e·ω² = (U/1000)·(2π·n/60)²; rasio dominansi R_1x = A_1x / A_total_rms. Untuk v_rms pita 10–1000 Hz, bandingkan terhadap batas zona B/C ISO 20816-3:2022 (mesin kaku Grup 2: 2,8 mm/s dan 4,5 mm/s).</p>
<h4>Contoh &amp; latihan</h4><p>Rotor kipas 1500 RPM (f1 = 25,0 Hz, ω = 157,1 rad/s) dengan massa uji 0,025 kg pada jari-jari 160 mm menghasilkan ketidakseimbangan U = 4000 g·mm dan gaya sentrifugal F_u = 98,7 N. Jika amplitudo 1x radial mencapai 4,1 mm/s RMS dari total 4,5 mm/s RMS, rasio dominansi 1x = 91,1%. Latihan: Hitung f1 dan F_u bila putaran naik menjadi 1800 RPM untuk U = 3000 g·mm (kunci: f1 = 30,0 Hz; F_u = 106,6 N).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemilihan komponen dari katalog pabrikan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>C. Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemeriksaan silang terhadap hitungan tangan untuk diagnosis pola spektrum ketidakseimbangan massa pada komponen satu kali rpm secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemeriksaan silang terhadap hitungan tangan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f1 = n/60 (Hz) sebagai frekuensi putar 1x RPM; U = m·e (g·mm) menyatakan ketidakseimbangan massa; F_u = m·e·ω² (N) gaya sentrifugal eksitasi; v_rms (mm/s) kecepatan getaran RMS; Δφ (°) selisih fasa antar titik ukur.</p>
<h4>Rumus &amp; prosedur</h4><p>ω = 2π·n/60 (rad/s); F_u = m·e·ω² = (U/1000)·(2π·n/60)²; rasio dominansi R_1x = A_1x / A_total_rms. Untuk v_rms pita 10–1000 Hz, bandingkan terhadap batas zona B/C ISO 20816-3:2022 (mesin kaku Grup 2: 2,8 mm/s dan 4,5 mm/s).</p>
<h4>Contoh &amp; latihan</h4><p>Rotor kipas 1500 RPM (f1 = 25,0 Hz, ω = 157,1 rad/s) dengan massa uji 0,030 kg pada jari-jari 170 mm menghasilkan ketidakseimbangan U = 5100 g·mm dan gaya sentrifugal F_u = 125,8 N. Jika amplitudo 1x radial mencapai 4,4 mm/s RMS dari total 4,8 mm/s RMS, rasio dominansi 1x = 91,7%. Latihan: Hitung f1 dan F_u bila putaran naik menjadi 1800 RPM untuk U = 3000 g·mm (kunci: f1 = 30,0 Hz; F_u = 106,6 N).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemeriksaan silang terhadap hitungan tangan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>D. Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kesalahan penerapan yang lazim terjadi di bengkel untuk diagnosis pola spektrum ketidakseimbangan massa pada komponen satu kali rpm secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kesalahan penerapan yang lazim terjadi di bengkel pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f1 = n/60 (Hz) sebagai frekuensi putar 1x RPM; U = m·e (g·mm) menyatakan ketidakseimbangan massa; F_u = m·e·ω² (N) gaya sentrifugal eksitasi; v_rms (mm/s) kecepatan getaran RMS; Δφ (°) selisih fasa antar titik ukur.</p>
<h4>Rumus &amp; prosedur</h4><p>ω = 2π·n/60 (rad/s); F_u = m·e·ω² = (U/1000)·(2π·n/60)²; rasio dominansi R_1x = A_1x / A_total_rms. Untuk v_rms pita 10–1000 Hz, bandingkan terhadap batas zona B/C ISO 20816-3:2022 (mesin kaku Grup 2: 2,8 mm/s dan 4,5 mm/s).</p>
<h4>Contoh &amp; latihan</h4><p>Rotor kipas 1500 RPM (f1 = 25,0 Hz, ω = 157,1 rad/s) dengan massa uji 0,035 kg pada jari-jari 180 mm menghasilkan ketidakseimbangan U = 6300 g·mm dan gaya sentrifugal F_u = 155,4 N. Jika amplitudo 1x radial mencapai 4,7 mm/s RMS dari total 5,1 mm/s RMS, rasio dominansi 1x = 92,2%. Latihan: Hitung f1 dan F_u bila putaran naik menjadi 1800 RPM untuk U = 3000 g·mm (kunci: f1 = 30,0 Hz; F_u = 106,6 N).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kesalahan penerapan yang lazim terjadi di bengkel; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>E. Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan keputusan desain akhir dan alasan teknisnya untuk diagnosis pola spektrum ketidakseimbangan massa pada komponen satu kali rpm secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama keputusan desain akhir dan alasan teknisnya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f1 = n/60 (Hz) sebagai frekuensi putar 1x RPM; U = m·e (g·mm) menyatakan ketidakseimbangan massa; F_u = m·e·ω² (N) gaya sentrifugal eksitasi; v_rms (mm/s) kecepatan getaran RMS; Δφ (°) selisih fasa antar titik ukur.</p>
<h4>Rumus &amp; prosedur</h4><p>ω = 2π·n/60 (rad/s); F_u = m·e·ω² = (U/1000)·(2π·n/60)²; rasio dominansi R_1x = A_1x / A_total_rms. Untuk v_rms pita 10–1000 Hz, bandingkan terhadap batas zona B/C ISO 20816-3:2022 (mesin kaku Grup 2: 2,8 mm/s dan 4,5 mm/s).</p>
<h4>Contoh &amp; latihan</h4><p>Rotor kipas 1500 RPM (f1 = 25,0 Hz, ω = 157,1 rad/s) dengan massa uji 0,040 kg pada jari-jari 190 mm menghasilkan ketidakseimbangan U = 7600 g·mm dan gaya sentrifugal F_u = 187,5 N. Jika amplitudo 1x radial mencapai 5,0 mm/s RMS dari total 5,4 mm/s RMS, rasio dominansi 1x = 92,6%. Latihan: Hitung f1 dan F_u bila putaran naik menjadi 1800 RPM untuk U = 3000 g·mm (kunci: f1 = 30,0 Hz; F_u = 106,6 N).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis keputusan desain akhir dan alasan teknisnya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>F. Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan notasi, simbol, dan satuannya untuk diagnosis pola spektrum ketidakseimbangan massa pada komponen satu kali rpm secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama notasi, simbol, dan satuannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f1 = n/60 (Hz) sebagai frekuensi putar 1x RPM; U = m·e (g·mm) menyatakan ketidakseimbangan massa; F_u = m·e·ω² (N) gaya sentrifugal eksitasi; v_rms (mm/s) kecepatan getaran RMS; Δφ (°) selisih fasa antar titik ukur.</p>
<h4>Rumus &amp; prosedur</h4><p>ω = 2π·n/60 (rad/s); F_u = m·e·ω² = (U/1000)·(2π·n/60)²; rasio dominansi R_1x = A_1x / A_total_rms. Untuk v_rms pita 10–1000 Hz, bandingkan terhadap batas zona B/C ISO 20816-3:2022 (mesin kaku Grup 2: 2,8 mm/s dan 4,5 mm/s).</p>
<h4>Contoh &amp; latihan</h4><p>Rotor kipas 1500 RPM (f1 = 25,0 Hz, ω = 157,1 rad/s) dengan massa uji 0,045 kg pada jari-jari 200 mm menghasilkan ketidakseimbangan U = 9000 g·mm dan gaya sentrifugal F_u = 222,1 N. Jika amplitudo 1x radial mencapai 5,3 mm/s RMS dari total 5,7 mm/s RMS, rasio dominansi 1x = 93,0%. Latihan: Hitung f1 dan F_u bila putaran naik menjadi 1800 RPM untuk U = 3000 g·mm (kunci: f1 = 30,0 Hz; F_u = 106,6 N).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis notasi, simbol, dan satuannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (F).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>G. Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan kerja dan asumsi pemakaiannya untuk diagnosis pola spektrum ketidakseimbangan massa pada komponen satu kali rpm secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama persamaan kerja dan asumsi pemakaiannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f1 = n/60 (Hz) sebagai frekuensi putar 1x RPM; U = m·e (g·mm) menyatakan ketidakseimbangan massa; F_u = m·e·ω² (N) gaya sentrifugal eksitasi; v_rms (mm/s) kecepatan getaran RMS; Δφ (°) selisih fasa antar titik ukur.</p>
<h4>Rumus &amp; prosedur</h4><p>ω = 2π·n/60 (rad/s); F_u = m·e·ω² = (U/1000)·(2π·n/60)²; rasio dominansi R_1x = A_1x / A_total_rms. Untuk v_rms pita 10–1000 Hz, bandingkan terhadap batas zona B/C ISO 20816-3:2022 (mesin kaku Grup 2: 2,8 mm/s dan 4,5 mm/s).</p>
<h4>Contoh &amp; latihan</h4><p>Rotor kipas 1500 RPM (f1 = 25,0 Hz, ω = 157,1 rad/s) dengan massa uji 0,050 kg pada jari-jari 210 mm menghasilkan ketidakseimbangan U = 10500 g·mm dan gaya sentrifugal F_u = 259,1 N. Jika amplitudo 1x radial mencapai 5,6 mm/s RMS dari total 6,0 mm/s RMS, rasio dominansi 1x = 93,3%. Latihan: Hitung f1 dan F_u bila putaran naik menjadi 1800 RPM untuk U = 3000 g·mm (kunci: f1 = 30,0 Hz; F_u = 106,6 N).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis persamaan kerja dan asumsi pemakaiannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (G).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Fasa dan Arah Ukur Radial untuk Menguatkan Dugaan Ketidakseimbangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan teknik verifikasi fasa dan perbandingan arah ukur horizontal-vertikal untuk membedakan ketidakseimbangan statis, kopel, dan dinamis. Pengukuran fasa dua kanal mencegah keputusan balancing yang salah pada rotor overhung maupun between-bearing.</p>
<details>
<summary><h3>A. Fasa dan Arah Ukur Radial untuk Menguatkan Dugaan Ketidakseimbangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kesalahan penerapan yang lazim terjadi di bengkel untuk diagnosis fasa dan arah ukur radial untuk menguatkan dugaan ketidakseimbangan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kesalahan penerapan yang lazim terjadi di bengkel pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>φ_H, φ_V (°) sudut fasa horizontal dan vertikal terhadap pulsa takometer 1x; Δφ_HV = |φ_H - φ_V|; Δφ_12 selisih fasa antara bantalan sisi penggerak (DE) dan bukan penggerak (NDE).</p>
<h4>Rumus &amp; prosedur</h4><p>Unbalance murni menunjukkan Δφ_HV ≈ 90° (±20°) pada satu bantalan. Unbalance statis ditandai Δφ_12 ≈ 0° (se-fasa), sedangkan unbalance kopel ditandai Δφ_12 ≈ 180° (berlawanan fasa).</p>
<h4>Contoh &amp; latihan</h4><p>Pengukuran dua kanal pada pompa 1480 RPM (f1 = 24,67 Hz) mencatat φ_H = 40° dan φ_V = 132°, sehingga Δφ_HV = 92° (konsisten dengan vektor gaya berputar unbalance). Pada ujung DE dan NDE terbaca φ_DE = 40° serta φ_NDE = 48° (Δφ_12 = 8°), mengindikasikan dominasi unbalance statis. Latihan: Bila Δφ_HV terbaca 175° dan amplitudo horizontal 4 kali vertikal, apakah ini unbalance murni? (kunci: bukan, curigai resonansi horizontal atau kelonggaran arah tumpuan).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kesalahan penerapan yang lazim terjadi di bengkel; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Bently Nevada Rotor Dynamics Fundamentals.</p>
</details>
<details>
<summary><h3>B. Fasa dan Arah Ukur Radial untuk Menguatkan Dugaan Ketidakseimbangan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan keputusan desain akhir dan alasan teknisnya untuk diagnosis fasa dan arah ukur radial untuk menguatkan dugaan ketidakseimbangan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama keputusan desain akhir dan alasan teknisnya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>φ_H, φ_V (°) sudut fasa horizontal dan vertikal terhadap pulsa takometer 1x; Δφ_HV = |φ_H - φ_V|; Δφ_12 selisih fasa antara bantalan sisi penggerak (DE) dan bukan penggerak (NDE).</p>
<h4>Rumus &amp; prosedur</h4><p>Unbalance murni menunjukkan Δφ_HV ≈ 90° (±20°) pada satu bantalan. Unbalance statis ditandai Δφ_12 ≈ 0° (se-fasa), sedangkan unbalance kopel ditandai Δφ_12 ≈ 180° (berlawanan fasa).</p>
<h4>Contoh &amp; latihan</h4><p>Pengukuran dua kanal pada pompa 1480 RPM (f1 = 24,67 Hz) mencatat φ_H = 45° dan φ_V = 137°, sehingga Δφ_HV = 92° (konsisten dengan vektor gaya berputar unbalance). Pada ujung DE dan NDE terbaca φ_DE = 45° serta φ_NDE = 53° (Δφ_12 = 8°), mengindikasikan dominasi unbalance statis. Latihan: Bila Δφ_HV terbaca 175° dan amplitudo horizontal 4 kali vertikal, apakah ini unbalance murni? (kunci: bukan, curigai resonansi horizontal atau kelonggaran arah tumpuan).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis keputusan desain akhir dan alasan teknisnya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Bently Nevada Rotor Dynamics Fundamentals.</p>
</details>
<details>
<summary><h3>C. Fasa dan Arah Ukur Radial untuk Menguatkan Dugaan Ketidakseimbangan: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan notasi, simbol, dan satuannya untuk diagnosis fasa dan arah ukur radial untuk menguatkan dugaan ketidakseimbangan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama notasi, simbol, dan satuannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>φ_H, φ_V (°) sudut fasa horizontal dan vertikal terhadap pulsa takometer 1x; Δφ_HV = |φ_H - φ_V|; Δφ_12 selisih fasa antara bantalan sisi penggerak (DE) dan bukan penggerak (NDE).</p>
<h4>Rumus &amp; prosedur</h4><p>Unbalance murni menunjukkan Δφ_HV ≈ 90° (±20°) pada satu bantalan. Unbalance statis ditandai Δφ_12 ≈ 0° (se-fasa), sedangkan unbalance kopel ditandai Δφ_12 ≈ 180° (berlawanan fasa).</p>
<h4>Contoh &amp; latihan</h4><p>Pengukuran dua kanal pada pompa 1480 RPM (f1 = 24,67 Hz) mencatat φ_H = 50° dan φ_V = 142°, sehingga Δφ_HV = 92° (konsisten dengan vektor gaya berputar unbalance). Pada ujung DE dan NDE terbaca φ_DE = 50° serta φ_NDE = 58° (Δφ_12 = 8°), mengindikasikan dominasi unbalance statis. Latihan: Bila Δφ_HV terbaca 175° dan amplitudo horizontal 4 kali vertikal, apakah ini unbalance murni? (kunci: bukan, curigai resonansi horizontal atau kelonggaran arah tumpuan).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis notasi, simbol, dan satuannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Bently Nevada Rotor Dynamics Fundamentals.</p>
</details>
<details>
<summary><h3>D. Fasa dan Arah Ukur Radial untuk Menguatkan Dugaan Ketidakseimbangan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan kerja dan asumsi pemakaiannya untuk diagnosis fasa dan arah ukur radial untuk menguatkan dugaan ketidakseimbangan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama persamaan kerja dan asumsi pemakaiannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>φ_H, φ_V (°) sudut fasa horizontal dan vertikal terhadap pulsa takometer 1x; Δφ_HV = |φ_H - φ_V|; Δφ_12 selisih fasa antara bantalan sisi penggerak (DE) dan bukan penggerak (NDE).</p>
<h4>Rumus &amp; prosedur</h4><p>Unbalance murni menunjukkan Δφ_HV ≈ 90° (±20°) pada satu bantalan. Unbalance statis ditandai Δφ_12 ≈ 0° (se-fasa), sedangkan unbalance kopel ditandai Δφ_12 ≈ 180° (berlawanan fasa).</p>
<h4>Contoh &amp; latihan</h4><p>Pengukuran dua kanal pada pompa 1480 RPM (f1 = 24,67 Hz) mencatat φ_H = 55° dan φ_V = 147°, sehingga Δφ_HV = 92° (konsisten dengan vektor gaya berputar unbalance). Pada ujung DE dan NDE terbaca φ_DE = 55° serta φ_NDE = 63° (Δφ_12 = 8°), mengindikasikan dominasi unbalance statis. Latihan: Bila Δφ_HV terbaca 175° dan amplitudo horizontal 4 kali vertikal, apakah ini unbalance murni? (kunci: bukan, curigai resonansi horizontal atau kelonggaran arah tumpuan).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis persamaan kerja dan asumsi pemakaiannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Bently Nevada Rotor Dynamics Fundamentals.</p>
</details>
<details>
<summary><h3>E. Fasa dan Arah Ukur Radial untuk Menguatkan Dugaan Ketidakseimbangan: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan prosedur hitung langkah demi langkah untuk diagnosis fasa dan arah ukur radial untuk menguatkan dugaan ketidakseimbangan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama prosedur hitung langkah demi langkah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>φ_H, φ_V (°) sudut fasa horizontal dan vertikal terhadap pulsa takometer 1x; Δφ_HV = |φ_H - φ_V|; Δφ_12 selisih fasa antara bantalan sisi penggerak (DE) dan bukan penggerak (NDE).</p>
<h4>Rumus &amp; prosedur</h4><p>Unbalance murni menunjukkan Δφ_HV ≈ 90° (±20°) pada satu bantalan. Unbalance statis ditandai Δφ_12 ≈ 0° (se-fasa), sedangkan unbalance kopel ditandai Δφ_12 ≈ 180° (berlawanan fasa).</p>
<h4>Contoh &amp; latihan</h4><p>Pengukuran dua kanal pada pompa 1480 RPM (f1 = 24,67 Hz) mencatat φ_H = 60° dan φ_V = 152°, sehingga Δφ_HV = 92° (konsisten dengan vektor gaya berputar unbalance). Pada ujung DE dan NDE terbaca φ_DE = 60° serta φ_NDE = 68° (Δφ_12 = 8°), mengindikasikan dominasi unbalance statis. Latihan: Bila Δφ_HV terbaca 175° dan amplitudo horizontal 4 kali vertikal, apakah ini unbalance murni? (kunci: bukan, curigai resonansi horizontal atau kelonggaran arah tumpuan).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis prosedur hitung langkah demi langkah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Bently Nevada Rotor Dynamics Fundamentals.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Pola Ketidaksejajaran (Misalignment) pada Komponen Dua Kali RPM Aksial</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada identifikasi ketidaksejajaran (misalignment) poros melalui lonjakan komponen 2x RPM dan peningkatan energi arah aksial. Pembahasan memisahkan gejala paralel (offset), sudut (angular), dan kombinasi tanpa melompat ke desain ulang kopling.</p>
<details>
<summary><h3>A. Pola Ketidaksejajaran (Misalignment) pada Komponen Dua Kali RPM Aksial: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan kerja dan asumsi pemakaiannya untuk diagnosis pola ketidaksejajaran (misalignment) pada komponen dua kali rpm aksial secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama persamaan kerja dan asumsi pemakaiannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f2 = 2·f1 (Hz) harmonik kedua kecepatan putar; A_2x/A_1x rasio amplitudo 2x terhadap 1x; Δφ_ax (°) selisih fasa aksial melintasi kopling (motor DE vs pompa DE).</p>
<h4>Rumus &amp; prosedur</h4><p>Angular misalignment memunculkan 1x dan 2x aksial tinggi dengan Δφ_ax ≈ 180° (±30°) melintasi kopling. Parallel misalignment memunculkan 2x radial dominan (sering A_2x > 0,5·A_1x) dengan Δφ_radial melintasi kopling ≈ 180°.</p>
<h4>Contoh &amp; latihan</h4><p>Pasangan motor-kompresor pada 2980 RPM (f1 = 49,67 Hz, f2 = 99,33 Hz) memperlihatkan aksial 1x = 2,6 mm/s, aksial 2x = 3,9 mm/s, serta Δφ_ax = 172°. Rasio A_2x/A_1x aksial = 1,50, melampaui ambang peringatan 0,50 sehingga misalignment sudut-paralel terkonfirmasi kuat. Latihan: Hitung f1 dan f2 untuk motor 4 kutub 1485 RPM (kunci: f1 = 24,75 Hz; f2 = 49,50 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis persamaan kerja dan asumsi pemakaiannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook (3rd ed., CRC Press).</p>
</details>
<details>
<summary><h3>B. Pola Ketidaksejajaran (Misalignment) pada Komponen Dua Kali RPM Aksial: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan prosedur hitung langkah demi langkah untuk diagnosis pola ketidaksejajaran (misalignment) pada komponen dua kali rpm aksial secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama prosedur hitung langkah demi langkah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f2 = 2·f1 (Hz) harmonik kedua kecepatan putar; A_2x/A_1x rasio amplitudo 2x terhadap 1x; Δφ_ax (°) selisih fasa aksial melintasi kopling (motor DE vs pompa DE).</p>
<h4>Rumus &amp; prosedur</h4><p>Angular misalignment memunculkan 1x dan 2x aksial tinggi dengan Δφ_ax ≈ 180° (±30°) melintasi kopling. Parallel misalignment memunculkan 2x radial dominan (sering A_2x > 0,5·A_1x) dengan Δφ_radial melintasi kopling ≈ 180°.</p>
<h4>Contoh &amp; latihan</h4><p>Pasangan motor-kompresor pada 2980 RPM (f1 = 49,67 Hz, f2 = 99,33 Hz) memperlihatkan aksial 1x = 2,8 mm/s, aksial 2x = 4,2 mm/s, serta Δφ_ax = 173°. Rasio A_2x/A_1x aksial = 1,50, melampaui ambang peringatan 0,50 sehingga misalignment sudut-paralel terkonfirmasi kuat. Latihan: Hitung f1 dan f2 untuk motor 4 kutub 1485 RPM (kunci: f1 = 24,75 Hz; f2 = 49,50 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis prosedur hitung langkah demi langkah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook (3rd ed., CRC Press).</p>
</details>
<details>
<summary><h3>C. Pola Ketidaksejajaran (Misalignment) pada Komponen Dua Kali RPM Aksial: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pembacaan tabel dan grafik standar untuk diagnosis pola ketidaksejajaran (misalignment) pada komponen dua kali rpm aksial secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pembacaan tabel dan grafik standar pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f2 = 2·f1 (Hz) harmonik kedua kecepatan putar; A_2x/A_1x rasio amplitudo 2x terhadap 1x; Δφ_ax (°) selisih fasa aksial melintasi kopling (motor DE vs pompa DE).</p>
<h4>Rumus &amp; prosedur</h4><p>Angular misalignment memunculkan 1x dan 2x aksial tinggi dengan Δφ_ax ≈ 180° (±30°) melintasi kopling. Parallel misalignment memunculkan 2x radial dominan (sering A_2x > 0,5·A_1x) dengan Δφ_radial melintasi kopling ≈ 180°.</p>
<h4>Contoh &amp; latihan</h4><p>Pasangan motor-kompresor pada 2980 RPM (f1 = 49,67 Hz, f2 = 99,33 Hz) memperlihatkan aksial 1x = 3,0 mm/s, aksial 2x = 4,5 mm/s, serta Δφ_ax = 174°. Rasio A_2x/A_1x aksial = 1,50, melampaui ambang peringatan 0,50 sehingga misalignment sudut-paralel terkonfirmasi kuat. Latihan: Hitung f1 dan f2 untuk motor 4 kutub 1485 RPM (kunci: f1 = 24,75 Hz; f2 = 49,50 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pembacaan tabel dan grafik standar; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook (3rd ed., CRC Press).</p>
</details>
<details>
<summary><h3>D. Pola Ketidaksejajaran (Misalignment) pada Komponen Dua Kali RPM Aksial: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kriteria batas aman dan faktor keamanannya untuk diagnosis pola ketidaksejajaran (misalignment) pada komponen dua kali rpm aksial secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kriteria batas aman dan faktor keamanannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f2 = 2·f1 (Hz) harmonik kedua kecepatan putar; A_2x/A_1x rasio amplitudo 2x terhadap 1x; Δφ_ax (°) selisih fasa aksial melintasi kopling (motor DE vs pompa DE).</p>
<h4>Rumus &amp; prosedur</h4><p>Angular misalignment memunculkan 1x dan 2x aksial tinggi dengan Δφ_ax ≈ 180° (±30°) melintasi kopling. Parallel misalignment memunculkan 2x radial dominan (sering A_2x > 0,5·A_1x) dengan Δφ_radial melintasi kopling ≈ 180°.</p>
<h4>Contoh &amp; latihan</h4><p>Pasangan motor-kompresor pada 2980 RPM (f1 = 49,67 Hz, f2 = 99,33 Hz) memperlihatkan aksial 1x = 3,2 mm/s, aksial 2x = 4,8 mm/s, serta Δφ_ax = 175°. Rasio A_2x/A_1x aksial = 1,50, melampaui ambang peringatan 0,50 sehingga misalignment sudut-paralel terkonfirmasi kuat. Latihan: Hitung f1 dan f2 untuk motor 4 kutub 1485 RPM (kunci: f1 = 24,75 Hz; f2 = 49,50 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kriteria batas aman dan faktor keamanannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook (3rd ed., CRC Press).</p>
</details>
<details>
<summary><h3>E. Pola Ketidaksejajaran (Misalignment) pada Komponen Dua Kali RPM Aksial: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan mode gagal yang harus dicegah untuk diagnosis pola ketidaksejajaran (misalignment) pada komponen dua kali rpm aksial secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama mode gagal yang harus dicegah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f2 = 2·f1 (Hz) harmonik kedua kecepatan putar; A_2x/A_1x rasio amplitudo 2x terhadap 1x; Δφ_ax (°) selisih fasa aksial melintasi kopling (motor DE vs pompa DE).</p>
<h4>Rumus &amp; prosedur</h4><p>Angular misalignment memunculkan 1x dan 2x aksial tinggi dengan Δφ_ax ≈ 180° (±30°) melintasi kopling. Parallel misalignment memunculkan 2x radial dominan (sering A_2x > 0,5·A_1x) dengan Δφ_radial melintasi kopling ≈ 180°.</p>
<h4>Contoh &amp; latihan</h4><p>Pasangan motor-kompresor pada 2980 RPM (f1 = 49,67 Hz, f2 = 99,33 Hz) memperlihatkan aksial 1x = 3,4 mm/s, aksial 2x = 5,1 mm/s, serta Δφ_ax = 176°. Rasio A_2x/A_1x aksial = 1,50, melampaui ambang peringatan 0,50 sehingga misalignment sudut-paralel terkonfirmasi kuat. Latihan: Hitung f1 dan f2 untuk motor 4 kutub 1485 RPM (kunci: f1 = 24,75 Hz; f2 = 49,50 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis mode gagal yang harus dicegah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook (3rd ed., CRC Press).</p>
</details>
<details>
<summary><h3>F. Pola Ketidaksejajaran (Misalignment) pada Komponen Dua Kali RPM Aksial: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemilihan komponen dari katalog pabrikan untuk diagnosis pola ketidaksejajaran (misalignment) pada komponen dua kali rpm aksial secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemilihan komponen dari katalog pabrikan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f2 = 2·f1 (Hz) harmonik kedua kecepatan putar; A_2x/A_1x rasio amplitudo 2x terhadap 1x; Δφ_ax (°) selisih fasa aksial melintasi kopling (motor DE vs pompa DE).</p>
<h4>Rumus &amp; prosedur</h4><p>Angular misalignment memunculkan 1x dan 2x aksial tinggi dengan Δφ_ax ≈ 180° (±30°) melintasi kopling. Parallel misalignment memunculkan 2x radial dominan (sering A_2x > 0,5·A_1x) dengan Δφ_radial melintasi kopling ≈ 180°.</p>
<h4>Contoh &amp; latihan</h4><p>Pasangan motor-kompresor pada 2980 RPM (f1 = 49,67 Hz, f2 = 99,33 Hz) memperlihatkan aksial 1x = 3,6 mm/s, aksial 2x = 5,4 mm/s, serta Δφ_ax = 177°. Rasio A_2x/A_1x aksial = 1,50, melampaui ambang peringatan 0,50 sehingga misalignment sudut-paralel terkonfirmasi kuat. Latihan: Hitung f1 dan f2 untuk motor 4 kutub 1485 RPM (kunci: f1 = 24,75 Hz; f2 = 49,50 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemilihan komponen dari katalog pabrikan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (F).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook (3rd ed., CRC Press).</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tanda tangan spektrum kelonggaran mekanis (mechanical loosening), meliputi harmonik integer tinggi (1x hingga 10x), kemunculan sub-harmonik 0,5x/1,5x, dan naiknya lantai derau (noise floor). Kontras terhadap unbalance dijaga ketat agar teknisi tidak salah melakukan balancing.</p>
<details>
<summary><h3>A. Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kriteria batas aman dan faktor keamanannya untuk diagnosis kelonggaran mekanis (mechanical loosening) dan harmonik majemuknya secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kriteria batas aman dan faktor keamanannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>H_k = k·f1 (k = 1, 2, ..., 10) deret harmonik integer; f_sub = 0,5·f1 sub-harmonik akibat tumbukan periodik; NF (mm/s) lantai derau spektrum; THD rasio distorsi harmonik total.</p>
<h4>Rumus &amp; prosedur</h4><p>THD_v = sqrt(Σ_{k=2}^{10} A_k²) / A_1. Kelonggaran struktural (tipe A/B) menaikkan 1x–4x terutama vertikal, sedangkan kelonggaran bantalan/rotatif (tipe C) memicu harmonik tinggi sampai 10x, fraksi 0,5x/1,5x, dan fasa tidak stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Fan pondasi baja pada 1200 RPM (f1 = 20,0 Hz) merekam A_1x = 3,0 mm/s, A_2x = 2,1 mm/s, A_3x = 1,8 mm/s, A_4x = 1,4 mm/s, serta 0,5x = 0,9 mm/s. Komponen A_2x–A_4x menghasilkan sqrt(A2²+A3²+A4²) = 3,10 mm/s dan THD = 103,3%. Latihan: Pada putaran 900 RPM, berapa frekuensi sub-harmonik 0,5x dan 1,5x? (kunci: 7,5 Hz dan 22,5 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kriteria batas aman dan faktor keamanannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis (McGraw-Hill).</p>
</details>
<details>
<summary><h3>B. Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan mode gagal yang harus dicegah untuk diagnosis kelonggaran mekanis (mechanical loosening) dan harmonik majemuknya secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama mode gagal yang harus dicegah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>H_k = k·f1 (k = 1, 2, ..., 10) deret harmonik integer; f_sub = 0,5·f1 sub-harmonik akibat tumbukan periodik; NF (mm/s) lantai derau spektrum; THD rasio distorsi harmonik total.</p>
<h4>Rumus &amp; prosedur</h4><p>THD_v = sqrt(Σ_{k=2}^{10} A_k²) / A_1. Kelonggaran struktural (tipe A/B) menaikkan 1x–4x terutama vertikal, sedangkan kelonggaran bantalan/rotatif (tipe C) memicu harmonik tinggi sampai 10x, fraksi 0,5x/1,5x, dan fasa tidak stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Fan pondasi baja pada 1200 RPM (f1 = 20,0 Hz) merekam A_1x = 3,0 mm/s, A_2x = 2,2 mm/s, A_3x = 1,9 mm/s, A_4x = 1,4 mm/s, serta 0,5x = 1,0 mm/s. Komponen A_2x–A_4x menghasilkan sqrt(A2²+A3²+A4²) = 3,23 mm/s dan THD = 107,5%. Latihan: Pada putaran 900 RPM, berapa frekuensi sub-harmonik 0,5x dan 1,5x? (kunci: 7,5 Hz dan 22,5 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis mode gagal yang harus dicegah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis (McGraw-Hill).</p>
</details>
<details>
<summary><h3>C. Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemilihan komponen dari katalog pabrikan untuk diagnosis kelonggaran mekanis (mechanical loosening) dan harmonik majemuknya secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemilihan komponen dari katalog pabrikan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>H_k = k·f1 (k = 1, 2, ..., 10) deret harmonik integer; f_sub = 0,5·f1 sub-harmonik akibat tumbukan periodik; NF (mm/s) lantai derau spektrum; THD rasio distorsi harmonik total.</p>
<h4>Rumus &amp; prosedur</h4><p>THD_v = sqrt(Σ_{k=2}^{10} A_k²) / A_1. Kelonggaran struktural (tipe A/B) menaikkan 1x–4x terutama vertikal, sedangkan kelonggaran bantalan/rotatif (tipe C) memicu harmonik tinggi sampai 10x, fraksi 0,5x/1,5x, dan fasa tidak stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Fan pondasi baja pada 1200 RPM (f1 = 20,0 Hz) merekam A_1x = 3,0 mm/s, A_2x = 2,3 mm/s, A_3x = 2,0 mm/s, A_4x = 1,4 mm/s, serta 0,5x = 1,1 mm/s. Komponen A_2x–A_4x menghasilkan sqrt(A2²+A3²+A4²) = 3,35 mm/s dan THD = 111,8%. Latihan: Pada putaran 900 RPM, berapa frekuensi sub-harmonik 0,5x dan 1,5x? (kunci: 7,5 Hz dan 22,5 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemilihan komponen dari katalog pabrikan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis (McGraw-Hill).</p>
</details>
<details>
<summary><h3>D. Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemeriksaan silang terhadap hitungan tangan untuk diagnosis kelonggaran mekanis (mechanical loosening) dan harmonik majemuknya secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemeriksaan silang terhadap hitungan tangan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>H_k = k·f1 (k = 1, 2, ..., 10) deret harmonik integer; f_sub = 0,5·f1 sub-harmonik akibat tumbukan periodik; NF (mm/s) lantai derau spektrum; THD rasio distorsi harmonik total.</p>
<h4>Rumus &amp; prosedur</h4><p>THD_v = sqrt(Σ_{k=2}^{10} A_k²) / A_1. Kelonggaran struktural (tipe A/B) menaikkan 1x–4x terutama vertikal, sedangkan kelonggaran bantalan/rotatif (tipe C) memicu harmonik tinggi sampai 10x, fraksi 0,5x/1,5x, dan fasa tidak stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Fan pondasi baja pada 1200 RPM (f1 = 20,0 Hz) merekam A_1x = 3,0 mm/s, A_2x = 2,4 mm/s, A_3x = 2,1 mm/s, A_4x = 1,4 mm/s, serta 0,5x = 1,2 mm/s. Komponen A_2x–A_4x menghasilkan sqrt(A2²+A3²+A4²) = 3,48 mm/s dan THD = 116,1%. Latihan: Pada putaran 900 RPM, berapa frekuensi sub-harmonik 0,5x dan 1,5x? (kunci: 7,5 Hz dan 22,5 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemeriksaan silang terhadap hitungan tangan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis (McGraw-Hill).</p>
</details>
<details>
<summary><h3>E. Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kesalahan penerapan yang lazim terjadi di bengkel untuk diagnosis kelonggaran mekanis (mechanical loosening) dan harmonik majemuknya secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kesalahan penerapan yang lazim terjadi di bengkel pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>H_k = k·f1 (k = 1, 2, ..., 10) deret harmonik integer; f_sub = 0,5·f1 sub-harmonik akibat tumbukan periodik; NF (mm/s) lantai derau spektrum; THD rasio distorsi harmonik total.</p>
<h4>Rumus &amp; prosedur</h4><p>THD_v = sqrt(Σ_{k=2}^{10} A_k²) / A_1. Kelonggaran struktural (tipe A/B) menaikkan 1x–4x terutama vertikal, sedangkan kelonggaran bantalan/rotatif (tipe C) memicu harmonik tinggi sampai 10x, fraksi 0,5x/1,5x, dan fasa tidak stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Fan pondasi baja pada 1200 RPM (f1 = 20,0 Hz) merekam A_1x = 3,0 mm/s, A_2x = 2,5 mm/s, A_3x = 2,2 mm/s, A_4x = 1,4 mm/s, serta 0,5x = 1,3 mm/s. Komponen A_2x–A_4x menghasilkan sqrt(A2²+A3²+A4²) = 3,61 mm/s dan THD = 120,4%. Latihan: Pada putaran 900 RPM, berapa frekuensi sub-harmonik 0,5x dan 1,5x? (kunci: 7,5 Hz dan 22,5 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kesalahan penerapan yang lazim terjadi di bengkel; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis (McGraw-Hill).</p>
</details>
<details>
<summary><h3>F. Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan keputusan desain akhir dan alasan teknisnya untuk diagnosis kelonggaran mekanis (mechanical loosening) dan harmonik majemuknya secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama keputusan desain akhir dan alasan teknisnya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>H_k = k·f1 (k = 1, 2, ..., 10) deret harmonik integer; f_sub = 0,5·f1 sub-harmonik akibat tumbukan periodik; NF (mm/s) lantai derau spektrum; THD rasio distorsi harmonik total.</p>
<h4>Rumus &amp; prosedur</h4><p>THD_v = sqrt(Σ_{k=2}^{10} A_k²) / A_1. Kelonggaran struktural (tipe A/B) menaikkan 1x–4x terutama vertikal, sedangkan kelonggaran bantalan/rotatif (tipe C) memicu harmonik tinggi sampai 10x, fraksi 0,5x/1,5x, dan fasa tidak stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Fan pondasi baja pada 1200 RPM (f1 = 20,0 Hz) merekam A_1x = 3,0 mm/s, A_2x = 2,6 mm/s, A_3x = 2,3 mm/s, A_4x = 1,4 mm/s, serta 0,5x = 1,4 mm/s. Komponen A_2x–A_4x menghasilkan sqrt(A2²+A3²+A4²) = 3,74 mm/s dan THD = 124,8%. Latihan: Pada putaran 900 RPM, berapa frekuensi sub-harmonik 0,5x dan 1,5x? (kunci: 7,5 Hz dan 22,5 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis keputusan desain akhir dan alasan teknisnya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (F).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis (McGraw-Hill).</p>
</details>
<details>
<summary><h3>G. Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan notasi, simbol, dan satuannya untuk diagnosis kelonggaran mekanis (mechanical loosening) dan harmonik majemuknya secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama notasi, simbol, dan satuannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>H_k = k·f1 (k = 1, 2, ..., 10) deret harmonik integer; f_sub = 0,5·f1 sub-harmonik akibat tumbukan periodik; NF (mm/s) lantai derau spektrum; THD rasio distorsi harmonik total.</p>
<h4>Rumus &amp; prosedur</h4><p>THD_v = sqrt(Σ_{k=2}^{10} A_k²) / A_1. Kelonggaran struktural (tipe A/B) menaikkan 1x–4x terutama vertikal, sedangkan kelonggaran bantalan/rotatif (tipe C) memicu harmonik tinggi sampai 10x, fraksi 0,5x/1,5x, dan fasa tidak stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Fan pondasi baja pada 1200 RPM (f1 = 20,0 Hz) merekam A_1x = 3,0 mm/s, A_2x = 2,7 mm/s, A_3x = 2,4 mm/s, A_4x = 1,4 mm/s, serta 0,5x = 1,5 mm/s. Komponen A_2x–A_4x menghasilkan sqrt(A2²+A3²+A4²) = 3,87 mm/s dan THD = 129,1%. Latihan: Pada putaran 900 RPM, berapa frekuensi sub-harmonik 0,5x dan 1,5x? (kunci: 7,5 Hz dan 22,5 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis notasi, simbol, dan satuannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (G).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis (McGraw-Hill).</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Kerusakan Bantalan Gelinding: Frekuensi BPFO, BPFI, BSF, dan FTF Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan empat frekuensi cacat karakteristik bantalan gelinding (BPFO, BPFI, BSF, FTF) pada tingkat pengantar untuk diagnosis lapangan. Rumus kinematika eksak disandingkan dengan aturan aproksimasi cepat agar analis dapat memverifikasi spektrum di lapangan.</p>
<details>
<summary><h3>A. Kerusakan Bantalan Gelinding: Frekuensi BPFO, BPFI, BSF, dan FTF Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemeriksaan silang terhadap hitungan tangan untuk diagnosis kerusakan bantalan gelinding: frekuensi bpfo, bpfi, bsf, dan ftf tingkat pengantar secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemeriksaan silang terhadap hitungan tangan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>N jumlah elemen gelinding; B_d (mm) diameter bola/rol; P_d (mm) diameter pitch; β (°) sudut kontak; n_r (Hz) frekuensi putar poros; BPFO cacat lintasan luar; BPFI cacat lintasan dalam; BSF cacat bola/rol; FTF frekuensi sangkar.</p>
<h4>Rumus &amp; prosedur</h4><p>BPFO = (N/2)·n_r·[1 - (B_d/P_d)cos β]; BPFI = (N/2)·n_r·[1 + (B_d/P_d)cos β]; BSF = (P_d/(2B_d))·n_r·[1 - (B_d/P_d)² cos² β]; FTF = (n_r/2)·[1 - (B_d/P_d)cos β]. Cek konsistensi: FTF·N = BPFO dan BPFO + BPFI = N·n_r.</p>
<h4>Contoh &amp; latihan</h4><p>Bantalan SKF 6205 (N = 9, B_d = 7,938 mm, P_d = 38,50 mm, β = 0°) berputar pada 1800 RPM (n_r = 30,0 Hz) menghasilkan BPFO = 107,2 Hz, BPFI = 162,8 Hz, BSF = 69,7 Hz, dan FTF = 11,9 Hz. Pemeriksaan silang: BPFO + BPFI = 270,0 Hz = 9 × 30,0 Hz = 270,0 Hz. Latihan: Hitung aproksimasi cepat BPFO ≈ 0,4·N·n_r untuk SKF 6205 pada 1500 RPM (kunci: 0,4 × 9 × 25 = 90,0 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemeriksaan silang terhadap hitungan tangan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; SKF Bearing Maintenance Handbook.</p>
</details>
<details>
<summary><h3>B. Kerusakan Bantalan Gelinding: Frekuensi BPFO, BPFI, BSF, dan FTF Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kesalahan penerapan yang lazim terjadi di bengkel untuk diagnosis kerusakan bantalan gelinding: frekuensi bpfo, bpfi, bsf, dan ftf tingkat pengantar secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kesalahan penerapan yang lazim terjadi di bengkel pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>N jumlah elemen gelinding; B_d (mm) diameter bola/rol; P_d (mm) diameter pitch; β (°) sudut kontak; n_r (Hz) frekuensi putar poros; BPFO cacat lintasan luar; BPFI cacat lintasan dalam; BSF cacat bola/rol; FTF frekuensi sangkar.</p>
<h4>Rumus &amp; prosedur</h4><p>BPFO = (N/2)·n_r·[1 - (B_d/P_d)cos β]; BPFI = (N/2)·n_r·[1 + (B_d/P_d)cos β]; BSF = (P_d/(2B_d))·n_r·[1 - (B_d/P_d)² cos² β]; FTF = (n_r/2)·[1 - (B_d/P_d)cos β]. Cek konsistensi: FTF·N = BPFO dan BPFO + BPFI = N·n_r.</p>
<h4>Contoh &amp; latihan</h4><p>Bantalan SKF 6205 (N = 9, B_d = 7,938 mm, P_d = 38,50 mm, β = 0°) berputar pada 1800 RPM (n_r = 30,0 Hz) menghasilkan BPFO = 107,2 Hz, BPFI = 162,8 Hz, BSF = 69,7 Hz, dan FTF = 11,9 Hz. Pemeriksaan silang: BPFO + BPFI = 270,0 Hz = 9 × 30,0 Hz = 270,0 Hz. Latihan: Hitung aproksimasi cepat BPFO ≈ 0,4·N·n_r untuk SKF 6205 pada 1500 RPM (kunci: 0,4 × 9 × 25 = 90,0 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kesalahan penerapan yang lazim terjadi di bengkel; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; SKF Bearing Maintenance Handbook.</p>
</details>
<details>
<summary><h3>C. Kerusakan Bantalan Gelinding: Frekuensi BPFO, BPFI, BSF, dan FTF Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan keputusan desain akhir dan alasan teknisnya untuk diagnosis kerusakan bantalan gelinding: frekuensi bpfo, bpfi, bsf, dan ftf tingkat pengantar secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama keputusan desain akhir dan alasan teknisnya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>N jumlah elemen gelinding; B_d (mm) diameter bola/rol; P_d (mm) diameter pitch; β (°) sudut kontak; n_r (Hz) frekuensi putar poros; BPFO cacat lintasan luar; BPFI cacat lintasan dalam; BSF cacat bola/rol; FTF frekuensi sangkar.</p>
<h4>Rumus &amp; prosedur</h4><p>BPFO = (N/2)·n_r·[1 - (B_d/P_d)cos β]; BPFI = (N/2)·n_r·[1 + (B_d/P_d)cos β]; BSF = (P_d/(2B_d))·n_r·[1 - (B_d/P_d)² cos² β]; FTF = (n_r/2)·[1 - (B_d/P_d)cos β]. Cek konsistensi: FTF·N = BPFO dan BPFO + BPFI = N·n_r.</p>
<h4>Contoh &amp; latihan</h4><p>Bantalan SKF 6205 (N = 9, B_d = 7,938 mm, P_d = 38,50 mm, β = 0°) berputar pada 1800 RPM (n_r = 30,0 Hz) menghasilkan BPFO = 107,2 Hz, BPFI = 162,8 Hz, BSF = 69,7 Hz, dan FTF = 11,9 Hz. Pemeriksaan silang: BPFO + BPFI = 270,0 Hz = 9 × 30,0 Hz = 270,0 Hz. Latihan: Hitung aproksimasi cepat BPFO ≈ 0,4·N·n_r untuk SKF 6205 pada 1500 RPM (kunci: 0,4 × 9 × 25 = 90,0 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis keputusan desain akhir dan alasan teknisnya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; SKF Bearing Maintenance Handbook.</p>
</details>
<details>
<summary><h3>D. Kerusakan Bantalan Gelinding: Frekuensi BPFO, BPFI, BSF, dan FTF Tingkat Pengantar: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan notasi, simbol, dan satuannya untuk diagnosis kerusakan bantalan gelinding: frekuensi bpfo, bpfi, bsf, dan ftf tingkat pengantar secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama notasi, simbol, dan satuannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>N jumlah elemen gelinding; B_d (mm) diameter bola/rol; P_d (mm) diameter pitch; β (°) sudut kontak; n_r (Hz) frekuensi putar poros; BPFO cacat lintasan luar; BPFI cacat lintasan dalam; BSF cacat bola/rol; FTF frekuensi sangkar.</p>
<h4>Rumus &amp; prosedur</h4><p>BPFO = (N/2)·n_r·[1 - (B_d/P_d)cos β]; BPFI = (N/2)·n_r·[1 + (B_d/P_d)cos β]; BSF = (P_d/(2B_d))·n_r·[1 - (B_d/P_d)² cos² β]; FTF = (n_r/2)·[1 - (B_d/P_d)cos β]. Cek konsistensi: FTF·N = BPFO dan BPFO + BPFI = N·n_r.</p>
<h4>Contoh &amp; latihan</h4><p>Bantalan SKF 6205 (N = 9, B_d = 7,938 mm, P_d = 38,50 mm, β = 0°) berputar pada 1800 RPM (n_r = 30,0 Hz) menghasilkan BPFO = 107,2 Hz, BPFI = 162,8 Hz, BSF = 69,7 Hz, dan FTF = 11,9 Hz. Pemeriksaan silang: BPFO + BPFI = 270,0 Hz = 9 × 30,0 Hz = 270,0 Hz. Latihan: Hitung aproksimasi cepat BPFO ≈ 0,4·N·n_r untuk SKF 6205 pada 1500 RPM (kunci: 0,4 × 9 × 25 = 90,0 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis notasi, simbol, dan satuannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; SKF Bearing Maintenance Handbook.</p>
</details>
<details>
<summary><h3>E. Kerusakan Bantalan Gelinding: Frekuensi BPFO, BPFI, BSF, dan FTF Tingkat Pengantar: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan kerja dan asumsi pemakaiannya untuk diagnosis kerusakan bantalan gelinding: frekuensi bpfo, bpfi, bsf, dan ftf tingkat pengantar secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama persamaan kerja dan asumsi pemakaiannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>N jumlah elemen gelinding; B_d (mm) diameter bola/rol; P_d (mm) diameter pitch; β (°) sudut kontak; n_r (Hz) frekuensi putar poros; BPFO cacat lintasan luar; BPFI cacat lintasan dalam; BSF cacat bola/rol; FTF frekuensi sangkar.</p>
<h4>Rumus &amp; prosedur</h4><p>BPFO = (N/2)·n_r·[1 - (B_d/P_d)cos β]; BPFI = (N/2)·n_r·[1 + (B_d/P_d)cos β]; BSF = (P_d/(2B_d))·n_r·[1 - (B_d/P_d)² cos² β]; FTF = (n_r/2)·[1 - (B_d/P_d)cos β]. Cek konsistensi: FTF·N = BPFO dan BPFO + BPFI = N·n_r.</p>
<h4>Contoh &amp; latihan</h4><p>Bantalan SKF 6205 (N = 9, B_d = 7,938 mm, P_d = 38,50 mm, β = 0°) berputar pada 1800 RPM (n_r = 30,0 Hz) menghasilkan BPFO = 107,2 Hz, BPFI = 162,8 Hz, BSF = 69,7 Hz, dan FTF = 11,9 Hz. Pemeriksaan silang: BPFO + BPFI = 270,0 Hz = 9 × 30,0 Hz = 270,0 Hz. Latihan: Hitung aproksimasi cepat BPFO ≈ 0,4·N·n_r untuk SKF 6205 pada 1500 RPM (kunci: 0,4 × 9 × 25 = 90,0 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis persamaan kerja dan asumsi pemakaiannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; SKF Bearing Maintenance Handbook.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Cacat Jalinan Roda Gigi (Gear Mesh Fault) dan Pita Sampingnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembacaan frekuensi jalinan roda gigi (Gear Mesh Frequency, GMF) beserta pita samping (sidebands) modulasi putaran poros. Analisis membedakan beban normal terhadap keausan profil gigi, eksentrisitas, dan keretakan gigi tunggal.</p>
<details>
<summary><h3>A. Cacat Jalinan Roda Gigi (Gear Mesh Fault) dan Pita Sampingnya: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan notasi, simbol, dan satuannya untuk diagnosis cacat jalinan roda gigi (gear mesh fault) dan pita sampingnya secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama notasi, simbol, dan satuannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>GMF = Z_p·f_p = Z_g·f_g (Hz) frekuensi jalinan gigi; Z_p, Z_g jumlah gigi pinion dan gear; f_p, f_g (Hz) frekuensi putar masing-masing poros; f_SB = GMF ± k·f_p (atau ± k·f_g) frekuensi pita samping.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio gigi i = Z_g / Z_p = f_p / f_g. Pita samping simetris di sekitar GMF atau 2xGMF mengindikasikan modulasi amplitudo/frekuensi akibat gigi eksentrik atau cacat lokal; frekuensi pemburu gigi (HTF) = GMF / LCM(Z_p, Z_g).</p>
<h4>Contoh &amp; latihan</h4><p>Gearbox satu tingkat memiliki Z_p = 20 gigi pada f_p = 25,0 Hz (1500 RPM) berpasangan dengan Z_g = 60 gigi. Nilai GMF = 500 Hz, kecepatan poros keluaran f_g = 8,33 Hz (500,0 RPM), dan pita samping orde pertama pinion muncul di 475 Hz serta 525 Hz. Latihan: Bila pita samping terpisah 8,33 Hz di kiri-kanan GMF, poros mana yang dicurigai bermasalah? (kunci: poros roda gigi keluaran / gear).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis notasi, simbol, dan satuannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-5:2020.</p>
</details>
<details>
<summary><h3>B. Cacat Jalinan Roda Gigi (Gear Mesh Fault) dan Pita Sampingnya: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan kerja dan asumsi pemakaiannya untuk diagnosis cacat jalinan roda gigi (gear mesh fault) dan pita sampingnya secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama persamaan kerja dan asumsi pemakaiannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>GMF = Z_p·f_p = Z_g·f_g (Hz) frekuensi jalinan gigi; Z_p, Z_g jumlah gigi pinion dan gear; f_p, f_g (Hz) frekuensi putar masing-masing poros; f_SB = GMF ± k·f_p (atau ± k·f_g) frekuensi pita samping.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio gigi i = Z_g / Z_p = f_p / f_g. Pita samping simetris di sekitar GMF atau 2xGMF mengindikasikan modulasi amplitudo/frekuensi akibat gigi eksentrik atau cacat lokal; frekuensi pemburu gigi (HTF) = GMF / LCM(Z_p, Z_g).</p>
<h4>Contoh &amp; latihan</h4><p>Gearbox satu tingkat memiliki Z_p = 21 gigi pada f_p = 25,0 Hz (1500 RPM) berpasangan dengan Z_g = 63 gigi. Nilai GMF = 525 Hz, kecepatan poros keluaran f_g = 8,33 Hz (500,0 RPM), dan pita samping orde pertama pinion muncul di 500 Hz serta 550 Hz. Latihan: Bila pita samping terpisah 8,33 Hz di kiri-kanan GMF, poros mana yang dicurigai bermasalah? (kunci: poros roda gigi keluaran / gear).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis persamaan kerja dan asumsi pemakaiannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-5:2020.</p>
</details>
<details>
<summary><h3>C. Cacat Jalinan Roda Gigi (Gear Mesh Fault) dan Pita Sampingnya: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan prosedur hitung langkah demi langkah untuk diagnosis cacat jalinan roda gigi (gear mesh fault) dan pita sampingnya secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama prosedur hitung langkah demi langkah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>GMF = Z_p·f_p = Z_g·f_g (Hz) frekuensi jalinan gigi; Z_p, Z_g jumlah gigi pinion dan gear; f_p, f_g (Hz) frekuensi putar masing-masing poros; f_SB = GMF ± k·f_p (atau ± k·f_g) frekuensi pita samping.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio gigi i = Z_g / Z_p = f_p / f_g. Pita samping simetris di sekitar GMF atau 2xGMF mengindikasikan modulasi amplitudo/frekuensi akibat gigi eksentrik atau cacat lokal; frekuensi pemburu gigi (HTF) = GMF / LCM(Z_p, Z_g).</p>
<h4>Contoh &amp; latihan</h4><p>Gearbox satu tingkat memiliki Z_p = 22 gigi pada f_p = 25,0 Hz (1500 RPM) berpasangan dengan Z_g = 66 gigi. Nilai GMF = 550 Hz, kecepatan poros keluaran f_g = 8,33 Hz (500,0 RPM), dan pita samping orde pertama pinion muncul di 525 Hz serta 575 Hz. Latihan: Bila pita samping terpisah 8,33 Hz di kiri-kanan GMF, poros mana yang dicurigai bermasalah? (kunci: poros roda gigi keluaran / gear).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis prosedur hitung langkah demi langkah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-5:2020.</p>
</details>
<details>
<summary><h3>D. Cacat Jalinan Roda Gigi (Gear Mesh Fault) dan Pita Sampingnya: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pembacaan tabel dan grafik standar untuk diagnosis cacat jalinan roda gigi (gear mesh fault) dan pita sampingnya secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pembacaan tabel dan grafik standar pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>GMF = Z_p·f_p = Z_g·f_g (Hz) frekuensi jalinan gigi; Z_p, Z_g jumlah gigi pinion dan gear; f_p, f_g (Hz) frekuensi putar masing-masing poros; f_SB = GMF ± k·f_p (atau ± k·f_g) frekuensi pita samping.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio gigi i = Z_g / Z_p = f_p / f_g. Pita samping simetris di sekitar GMF atau 2xGMF mengindikasikan modulasi amplitudo/frekuensi akibat gigi eksentrik atau cacat lokal; frekuensi pemburu gigi (HTF) = GMF / LCM(Z_p, Z_g).</p>
<h4>Contoh &amp; latihan</h4><p>Gearbox satu tingkat memiliki Z_p = 23 gigi pada f_p = 25,0 Hz (1500 RPM) berpasangan dengan Z_g = 69 gigi. Nilai GMF = 575 Hz, kecepatan poros keluaran f_g = 8,33 Hz (500,0 RPM), dan pita samping orde pertama pinion muncul di 550 Hz serta 600 Hz. Latihan: Bila pita samping terpisah 8,33 Hz di kiri-kanan GMF, poros mana yang dicurigai bermasalah? (kunci: poros roda gigi keluaran / gear).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pembacaan tabel dan grafik standar; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-5:2020.</p>
</details>
<details>
<summary><h3>E. Cacat Jalinan Roda Gigi (Gear Mesh Fault) dan Pita Sampingnya: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kriteria batas aman dan faktor keamanannya untuk diagnosis cacat jalinan roda gigi (gear mesh fault) dan pita sampingnya secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kriteria batas aman dan faktor keamanannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>GMF = Z_p·f_p = Z_g·f_g (Hz) frekuensi jalinan gigi; Z_p, Z_g jumlah gigi pinion dan gear; f_p, f_g (Hz) frekuensi putar masing-masing poros; f_SB = GMF ± k·f_p (atau ± k·f_g) frekuensi pita samping.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio gigi i = Z_g / Z_p = f_p / f_g. Pita samping simetris di sekitar GMF atau 2xGMF mengindikasikan modulasi amplitudo/frekuensi akibat gigi eksentrik atau cacat lokal; frekuensi pemburu gigi (HTF) = GMF / LCM(Z_p, Z_g).</p>
<h4>Contoh &amp; latihan</h4><p>Gearbox satu tingkat memiliki Z_p = 24 gigi pada f_p = 25,0 Hz (1500 RPM) berpasangan dengan Z_g = 72 gigi. Nilai GMF = 600 Hz, kecepatan poros keluaran f_g = 8,33 Hz (500,0 RPM), dan pita samping orde pertama pinion muncul di 575 Hz serta 625 Hz. Latihan: Bila pita samping terpisah 8,33 Hz di kiri-kanan GMF, poros mana yang dicurigai bermasalah? (kunci: poros roda gigi keluaran / gear).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kriteria batas aman dan faktor keamanannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-5:2020.</p>
</details>
<details>
<summary><h3>F. Cacat Jalinan Roda Gigi (Gear Mesh Fault) dan Pita Sampingnya: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan mode gagal yang harus dicegah untuk diagnosis cacat jalinan roda gigi (gear mesh fault) dan pita sampingnya secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama mode gagal yang harus dicegah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>GMF = Z_p·f_p = Z_g·f_g (Hz) frekuensi jalinan gigi; Z_p, Z_g jumlah gigi pinion dan gear; f_p, f_g (Hz) frekuensi putar masing-masing poros; f_SB = GMF ± k·f_p (atau ± k·f_g) frekuensi pita samping.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio gigi i = Z_g / Z_p = f_p / f_g. Pita samping simetris di sekitar GMF atau 2xGMF mengindikasikan modulasi amplitudo/frekuensi akibat gigi eksentrik atau cacat lokal; frekuensi pemburu gigi (HTF) = GMF / LCM(Z_p, Z_g).</p>
<h4>Contoh &amp; latihan</h4><p>Gearbox satu tingkat memiliki Z_p = 25 gigi pada f_p = 25,0 Hz (1500 RPM) berpasangan dengan Z_g = 75 gigi. Nilai GMF = 625 Hz, kecepatan poros keluaran f_g = 8,33 Hz (500,0 RPM), dan pita samping orde pertama pinion muncul di 600 Hz serta 650 Hz. Latihan: Bila pita samping terpisah 8,33 Hz di kiri-kanan GMF, poros mana yang dicurigai bermasalah? (kunci: poros roda gigi keluaran / gear).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis mode gagal yang harus dicegah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (F).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-5:2020.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kasus resonansi struktur yang memperbesar satu komponen frekuensi mesin secara ekstrem (hingga 10 kali atau lebih) meskipun gaya eksitasi aslinya kecil. Mekanisme kurva respons resonansi merujuk ke Buku 27; di sini penekanan berada pada identifikasi gejala diagnosis.</p>
<details>
<summary><h3>A. Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pembacaan tabel dan grafik standar untuk diagnosis resonansi struktur yang memperbesar satu komponen frekuensi mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pembacaan tabel dan grafik standar pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_n (Hz) frekuensi pribadi struktur; r = f_exc / f_n rasio frekuensi; ζ rasio redaman; Q = 1/(2ζ) faktor amplifikasi resonansi; Δφ (°) lonjakan fasa 180° saat melintasi f_n.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktor amplifikasi M = 1 / sqrt[(1 - r²)² + (2ζr)²]. Pada resonansi (r = 1), amplitudo melonjak sebesar Q = 1/(2ζ) dan fasa bergeser tepat 90° dibanding kondisi jauh di bawah resonansi.</p>
<h4>Contoh &amp; latihan</h4><p>Struktur dudukan motor memiliki f_n = 29,0 Hz dengan ζ = 0,05 (Q = 10,0). Saat motor bekerja pada 1800 RPM (f_exc = 30,0 Hz), rasio frekuensi r = 1,034. Faktor amplifikasi M = 8,00, menjelaskan mengapa getaran satu arah sangat tinggi tanpa harmonik lain. Latihan: Hitung faktor Q bila redaman struktur naik menjadi ζ = 0,08 (kunci: Q = 6,25).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pembacaan tabel dan grafik standar; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations (6th ed., Pearson); ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>B. Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kriteria batas aman dan faktor keamanannya untuk diagnosis resonansi struktur yang memperbesar satu komponen frekuensi mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kriteria batas aman dan faktor keamanannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_n (Hz) frekuensi pribadi struktur; r = f_exc / f_n rasio frekuensi; ζ rasio redaman; Q = 1/(2ζ) faktor amplifikasi resonansi; Δφ (°) lonjakan fasa 180° saat melintasi f_n.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktor amplifikasi M = 1 / sqrt[(1 - r²)² + (2ζr)²]. Pada resonansi (r = 1), amplitudo melonjak sebesar Q = 1/(2ζ) dan fasa bergeser tepat 90° dibanding kondisi jauh di bawah resonansi.</p>
<h4>Contoh &amp; latihan</h4><p>Struktur dudukan motor memiliki f_n = 29,5 Hz dengan ζ = 0,05 (Q = 10,0). Saat motor bekerja pada 1800 RPM (f_exc = 30,0 Hz), rasio frekuensi r = 1,017. Faktor amplifikasi M = 9,32, menjelaskan mengapa getaran satu arah sangat tinggi tanpa harmonik lain. Latihan: Hitung faktor Q bila redaman struktur naik menjadi ζ = 0,08 (kunci: Q = 6,25).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kriteria batas aman dan faktor keamanannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations (6th ed., Pearson); ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>C. Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan mode gagal yang harus dicegah untuk diagnosis resonansi struktur yang memperbesar satu komponen frekuensi mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama mode gagal yang harus dicegah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_n (Hz) frekuensi pribadi struktur; r = f_exc / f_n rasio frekuensi; ζ rasio redaman; Q = 1/(2ζ) faktor amplifikasi resonansi; Δφ (°) lonjakan fasa 180° saat melintasi f_n.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktor amplifikasi M = 1 / sqrt[(1 - r²)² + (2ζr)²]. Pada resonansi (r = 1), amplitudo melonjak sebesar Q = 1/(2ζ) dan fasa bergeser tepat 90° dibanding kondisi jauh di bawah resonansi.</p>
<h4>Contoh &amp; latihan</h4><p>Struktur dudukan motor memiliki f_n = 30,0 Hz dengan ζ = 0,05 (Q = 10,0). Saat motor bekerja pada 1800 RPM (f_exc = 30,0 Hz), rasio frekuensi r = 1,000. Faktor amplifikasi M = 10,00, menjelaskan mengapa getaran satu arah sangat tinggi tanpa harmonik lain. Latihan: Hitung faktor Q bila redaman struktur naik menjadi ζ = 0,08 (kunci: Q = 6,25).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis mode gagal yang harus dicegah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations (6th ed., Pearson); ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>D. Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemilihan komponen dari katalog pabrikan untuk diagnosis resonansi struktur yang memperbesar satu komponen frekuensi mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemilihan komponen dari katalog pabrikan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_n (Hz) frekuensi pribadi struktur; r = f_exc / f_n rasio frekuensi; ζ rasio redaman; Q = 1/(2ζ) faktor amplifikasi resonansi; Δφ (°) lonjakan fasa 180° saat melintasi f_n.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktor amplifikasi M = 1 / sqrt[(1 - r²)² + (2ζr)²]. Pada resonansi (r = 1), amplitudo melonjak sebesar Q = 1/(2ζ) dan fasa bergeser tepat 90° dibanding kondisi jauh di bawah resonansi.</p>
<h4>Contoh &amp; latihan</h4><p>Struktur dudukan motor memiliki f_n = 30,5 Hz dengan ζ = 0,05 (Q = 10,0). Saat motor bekerja pada 1800 RPM (f_exc = 30,0 Hz), rasio frekuensi r = 0,984. Faktor amplifikasi M = 9,65, menjelaskan mengapa getaran satu arah sangat tinggi tanpa harmonik lain. Latihan: Hitung faktor Q bila redaman struktur naik menjadi ζ = 0,08 (kunci: Q = 6,25).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemilihan komponen dari katalog pabrikan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations (6th ed., Pearson); ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>E. Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemeriksaan silang terhadap hitungan tangan untuk diagnosis resonansi struktur yang memperbesar satu komponen frekuensi mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemeriksaan silang terhadap hitungan tangan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_n (Hz) frekuensi pribadi struktur; r = f_exc / f_n rasio frekuensi; ζ rasio redaman; Q = 1/(2ζ) faktor amplifikasi resonansi; Δφ (°) lonjakan fasa 180° saat melintasi f_n.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktor amplifikasi M = 1 / sqrt[(1 - r²)² + (2ζr)²]. Pada resonansi (r = 1), amplitudo melonjak sebesar Q = 1/(2ζ) dan fasa bergeser tepat 90° dibanding kondisi jauh di bawah resonansi.</p>
<h4>Contoh &amp; latihan</h4><p>Struktur dudukan motor memiliki f_n = 31,0 Hz dengan ζ = 0,05 (Q = 10,0). Saat motor bekerja pada 1800 RPM (f_exc = 30,0 Hz), rasio frekuensi r = 0,968. Faktor amplifikasi M = 8,64, menjelaskan mengapa getaran satu arah sangat tinggi tanpa harmonik lain. Latihan: Hitung faktor Q bila redaman struktur naik menjadi ζ = 0,08 (kunci: Q = 6,25).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemeriksaan silang terhadap hitungan tangan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations (6th ed., Pearson); ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>F. Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kesalahan penerapan yang lazim terjadi di bengkel untuk diagnosis resonansi struktur yang memperbesar satu komponen frekuensi mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kesalahan penerapan yang lazim terjadi di bengkel pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_n (Hz) frekuensi pribadi struktur; r = f_exc / f_n rasio frekuensi; ζ rasio redaman; Q = 1/(2ζ) faktor amplifikasi resonansi; Δφ (°) lonjakan fasa 180° saat melintasi f_n.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktor amplifikasi M = 1 / sqrt[(1 - r²)² + (2ζr)²]. Pada resonansi (r = 1), amplitudo melonjak sebesar Q = 1/(2ζ) dan fasa bergeser tepat 90° dibanding kondisi jauh di bawah resonansi.</p>
<h4>Contoh &amp; latihan</h4><p>Struktur dudukan motor memiliki f_n = 31,5 Hz dengan ζ = 0,05 (Q = 10,0). Saat motor bekerja pada 1800 RPM (f_exc = 30,0 Hz), rasio frekuensi r = 0,952. Faktor amplifikasi M = 7,51, menjelaskan mengapa getaran satu arah sangat tinggi tanpa harmonik lain. Latihan: Hitung faktor Q bila redaman struktur naik menjadi ζ = 0,08 (kunci: Q = 6,25).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kesalahan penerapan yang lazim terjadi di bengkel; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (F).</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations (6th ed., Pearson); ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>G. Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan keputusan desain akhir dan alasan teknisnya untuk diagnosis resonansi struktur yang memperbesar satu komponen frekuensi mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama keputusan desain akhir dan alasan teknisnya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_n (Hz) frekuensi pribadi struktur; r = f_exc / f_n rasio frekuensi; ζ rasio redaman; Q = 1/(2ζ) faktor amplifikasi resonansi; Δφ (°) lonjakan fasa 180° saat melintasi f_n.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktor amplifikasi M = 1 / sqrt[(1 - r²)² + (2ζr)²]. Pada resonansi (r = 1), amplitudo melonjak sebesar Q = 1/(2ζ) dan fasa bergeser tepat 90° dibanding kondisi jauh di bawah resonansi.</p>
<h4>Contoh &amp; latihan</h4><p>Struktur dudukan motor memiliki f_n = 32,0 Hz dengan ζ = 0,05 (Q = 10,0). Saat motor bekerja pada 1800 RPM (f_exc = 30,0 Hz), rasio frekuensi r = 0,938. Faktor amplifikasi M = 6,53, menjelaskan mengapa getaran satu arah sangat tinggi tanpa harmonik lain. Latihan: Hitung faktor Q bila redaman struktur naik menjadi ζ = 0,08 (kunci: Q = 6,25).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis keputusan desain akhir dan alasan teknisnya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (G).</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations (6th ed., Pearson); ISO 13373-3:2015.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Poros Bengkok dan Kopling Terkunci Sekilas dari Pola Fasa Aksial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan poros bengkok (bent shaft) dan kopling terkunci (locked coupling) secara cepat melalui pengukuran fasa aksial melintasi bantalan dan kopling. Pembedaan ini krusial agar tim lapangan tidak membuang waktu melakukan balancing berulang pada poros yang sudah melengkung.</p>
<details>
<summary><h3>A. Poros Bengkok dan Kopling Terkunci Sekilas dari Pola Fasa Aksial: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemilihan komponen dari katalog pabrikan untuk diagnosis poros bengkok dan kopling terkunci sekilas dari pola fasa aksial secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemilihan komponen dari katalog pabrikan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>φ_ax,DE dan φ_ax,NDE sudut fasa aksial pada dua ujung poros mesin yang sama; A_1x,ax dan A_2x,ax amplitudo aksial orde 1 dan orde 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Poros bengkok menimbulkan 1x aksial tinggi (terkadang 2x jika lengkungan di dekat kopling) dengan Δφ_ax antara ujung DE dan NDE mesin yang sama mendekati 180° (berbeda dari unbalance yang umumnya radial).</p>
<h4>Contoh &amp; latihan</h4><p>Blower 1490 RPM (f1 = 24,83 Hz) mencatat A_1x,ax di bantalan DE sebesar 4,1 mm/s (fasa 20°) dan di NDE sebesar 3,8 mm/s (fasa 198°). Selisih fasa aksial DE-NDE = 178° (mendekati 180°) memisahkan poros bengkok dari ketidakseimbangan statis murni. Latihan: Bila Δφ_ax DE-NDE justru 10° tetapi melintasi kopling 178°, masalah apa yang lebih mungkin? (kunci: misalignment sudut pada kopling).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemilihan komponen dari katalog pabrikan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook.</p>
</details>
<details>
<summary><h3>B. Poros Bengkok dan Kopling Terkunci Sekilas dari Pola Fasa Aksial: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemeriksaan silang terhadap hitungan tangan untuk diagnosis poros bengkok dan kopling terkunci sekilas dari pola fasa aksial secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemeriksaan silang terhadap hitungan tangan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>φ_ax,DE dan φ_ax,NDE sudut fasa aksial pada dua ujung poros mesin yang sama; A_1x,ax dan A_2x,ax amplitudo aksial orde 1 dan orde 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Poros bengkok menimbulkan 1x aksial tinggi (terkadang 2x jika lengkungan di dekat kopling) dengan Δφ_ax antara ujung DE dan NDE mesin yang sama mendekati 180° (berbeda dari unbalance yang umumnya radial).</p>
<h4>Contoh &amp; latihan</h4><p>Blower 1490 RPM (f1 = 24,83 Hz) mencatat A_1x,ax di bantalan DE sebesar 4,3 mm/s (fasa 20°) dan di NDE sebesar 4,0 mm/s (fasa 199°). Selisih fasa aksial DE-NDE = 179° (mendekati 180°) memisahkan poros bengkok dari ketidakseimbangan statis murni. Latihan: Bila Δφ_ax DE-NDE justru 10° tetapi melintasi kopling 178°, masalah apa yang lebih mungkin? (kunci: misalignment sudut pada kopling).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemeriksaan silang terhadap hitungan tangan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook.</p>
</details>
<details>
<summary><h3>C. Poros Bengkok dan Kopling Terkunci Sekilas dari Pola Fasa Aksial: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kesalahan penerapan yang lazim terjadi di bengkel untuk diagnosis poros bengkok dan kopling terkunci sekilas dari pola fasa aksial secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kesalahan penerapan yang lazim terjadi di bengkel pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>φ_ax,DE dan φ_ax,NDE sudut fasa aksial pada dua ujung poros mesin yang sama; A_1x,ax dan A_2x,ax amplitudo aksial orde 1 dan orde 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Poros bengkok menimbulkan 1x aksial tinggi (terkadang 2x jika lengkungan di dekat kopling) dengan Δφ_ax antara ujung DE dan NDE mesin yang sama mendekati 180° (berbeda dari unbalance yang umumnya radial).</p>
<h4>Contoh &amp; latihan</h4><p>Blower 1490 RPM (f1 = 24,83 Hz) mencatat A_1x,ax di bantalan DE sebesar 4,5 mm/s (fasa 20°) dan di NDE sebesar 4,2 mm/s (fasa 200°). Selisih fasa aksial DE-NDE = 180° (mendekati 180°) memisahkan poros bengkok dari ketidakseimbangan statis murni. Latihan: Bila Δφ_ax DE-NDE justru 10° tetapi melintasi kopling 178°, masalah apa yang lebih mungkin? (kunci: misalignment sudut pada kopling).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kesalahan penerapan yang lazim terjadi di bengkel; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook.</p>
</details>
<details>
<summary><h3>D. Poros Bengkok dan Kopling Terkunci Sekilas dari Pola Fasa Aksial: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan keputusan desain akhir dan alasan teknisnya untuk diagnosis poros bengkok dan kopling terkunci sekilas dari pola fasa aksial secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama keputusan desain akhir dan alasan teknisnya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>φ_ax,DE dan φ_ax,NDE sudut fasa aksial pada dua ujung poros mesin yang sama; A_1x,ax dan A_2x,ax amplitudo aksial orde 1 dan orde 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Poros bengkok menimbulkan 1x aksial tinggi (terkadang 2x jika lengkungan di dekat kopling) dengan Δφ_ax antara ujung DE dan NDE mesin yang sama mendekati 180° (berbeda dari unbalance yang umumnya radial).</p>
<h4>Contoh &amp; latihan</h4><p>Blower 1490 RPM (f1 = 24,83 Hz) mencatat A_1x,ax di bantalan DE sebesar 4,7 mm/s (fasa 20°) dan di NDE sebesar 4,4 mm/s (fasa 201°). Selisih fasa aksial DE-NDE = 181° (mendekati 180°) memisahkan poros bengkok dari ketidakseimbangan statis murni. Latihan: Bila Δφ_ax DE-NDE justru 10° tetapi melintasi kopling 178°, masalah apa yang lebih mungkin? (kunci: misalignment sudut pada kopling).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis keputusan desain akhir dan alasan teknisnya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook.</p>
</details>
<details>
<summary><h3>E. Poros Bengkok dan Kopling Terkunci Sekilas dari Pola Fasa Aksial: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan notasi, simbol, dan satuannya untuk diagnosis poros bengkok dan kopling terkunci sekilas dari pola fasa aksial secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama notasi, simbol, dan satuannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>φ_ax,DE dan φ_ax,NDE sudut fasa aksial pada dua ujung poros mesin yang sama; A_1x,ax dan A_2x,ax amplitudo aksial orde 1 dan orde 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Poros bengkok menimbulkan 1x aksial tinggi (terkadang 2x jika lengkungan di dekat kopling) dengan Δφ_ax antara ujung DE dan NDE mesin yang sama mendekati 180° (berbeda dari unbalance yang umumnya radial).</p>
<h4>Contoh &amp; latihan</h4><p>Blower 1490 RPM (f1 = 24,83 Hz) mencatat A_1x,ax di bantalan DE sebesar 4,9 mm/s (fasa 20°) dan di NDE sebesar 4,6 mm/s (fasa 202°). Selisih fasa aksial DE-NDE = 182° (mendekati 180°) memisahkan poros bengkok dari ketidakseimbangan statis murni. Latihan: Bila Δφ_ax DE-NDE justru 10° tetapi melintasi kopling 178°, masalah apa yang lebih mungkin? (kunci: misalignment sudut pada kopling).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis notasi, simbol, dan satuannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Membaca Tren Spektrum Berkala terhadap Baseline Mesin yang Sama</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan disiplin pembacaan tren spektrum berkala terhadap baseline mesin identik dalam kondisi beban dan putaran yang stabil. Tanpa baseline dan koreksi kondisi operasi, angka sesaat sering memicu alarm palsu atau melewatkan degradasi awal.</p>
<details>
<summary><h3>A. Membaca Tren Spektrum Berkala terhadap Baseline Mesin yang Sama: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan keputusan desain akhir dan alasan teknisnya untuk diagnosis membaca tren spektrum berkala terhadap baseline mesin yang sama secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama keputusan desain akhir dan alasan teknisnya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_base (mm/s) nilai baseline RMS; v_t (mm/s) pembacaan saat ini; R_dB = 20·log10(v_t / v_base) perubahan level dalam desibel; laju tren Δv/Δt (mm/s per bulan).</p>
<h4>Rumus &amp; prosedur</h4><p>Kenaikan 6 dB setara dengan dua kali lipat amplitudo (v_t/v_base = 2,0); kenaikan 12 dB setara empat kali lipat. Alarm tren tipikal ditetapkan pada kenaikan +6 dB hingga +8 dB di atas baseline stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Pompa sentrifugal memiliki baseline v_base = 1,2 mm/s RMS pada pita 10–1000 Hz. Setelah 4 bulan, nilai terbaca v_t = 2,6 mm/s RMS. Rasio kenaikan = 2,17 kali, setara R_dB = 6,72 dB dengan laju kenaikan 0,35 mm/s per bulan. Latihan: Hitung nilai v_t jika terjadi kenaikan +12 dB dari baseline 1,5 mm/s (kunci: 6,0 mm/s).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis keputusan desain akhir dan alasan teknisnya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-5:2020.</p>
</details>
<details>
<summary><h3>B. Membaca Tren Spektrum Berkala terhadap Baseline Mesin yang Sama: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan notasi, simbol, dan satuannya untuk diagnosis membaca tren spektrum berkala terhadap baseline mesin yang sama secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama notasi, simbol, dan satuannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_base (mm/s) nilai baseline RMS; v_t (mm/s) pembacaan saat ini; R_dB = 20·log10(v_t / v_base) perubahan level dalam desibel; laju tren Δv/Δt (mm/s per bulan).</p>
<h4>Rumus &amp; prosedur</h4><p>Kenaikan 6 dB setara dengan dua kali lipat amplitudo (v_t/v_base = 2,0); kenaikan 12 dB setara empat kali lipat. Alarm tren tipikal ditetapkan pada kenaikan +6 dB hingga +8 dB di atas baseline stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Pompa sentrifugal memiliki baseline v_base = 1,3 mm/s RMS pada pita 10–1000 Hz. Setelah 4 bulan, nilai terbaca v_t = 2,8 mm/s RMS. Rasio kenaikan = 2,15 kali, setara R_dB = 6,66 dB dengan laju kenaikan 0,38 mm/s per bulan. Latihan: Hitung nilai v_t jika terjadi kenaikan +12 dB dari baseline 1,5 mm/s (kunci: 6,0 mm/s).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis notasi, simbol, dan satuannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-5:2020.</p>
</details>
<details>
<summary><h3>C. Membaca Tren Spektrum Berkala terhadap Baseline Mesin yang Sama: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan kerja dan asumsi pemakaiannya untuk diagnosis membaca tren spektrum berkala terhadap baseline mesin yang sama secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama persamaan kerja dan asumsi pemakaiannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_base (mm/s) nilai baseline RMS; v_t (mm/s) pembacaan saat ini; R_dB = 20·log10(v_t / v_base) perubahan level dalam desibel; laju tren Δv/Δt (mm/s per bulan).</p>
<h4>Rumus &amp; prosedur</h4><p>Kenaikan 6 dB setara dengan dua kali lipat amplitudo (v_t/v_base = 2,0); kenaikan 12 dB setara empat kali lipat. Alarm tren tipikal ditetapkan pada kenaikan +6 dB hingga +8 dB di atas baseline stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Pompa sentrifugal memiliki baseline v_base = 1,4 mm/s RMS pada pita 10–1000 Hz. Setelah 4 bulan, nilai terbaca v_t = 3,0 mm/s RMS. Rasio kenaikan = 2,14 kali, setara R_dB = 6,62 dB dengan laju kenaikan 0,40 mm/s per bulan. Latihan: Hitung nilai v_t jika terjadi kenaikan +12 dB dari baseline 1,5 mm/s (kunci: 6,0 mm/s).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis persamaan kerja dan asumsi pemakaiannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-5:2020.</p>
</details>
<details>
<summary><h3>D. Membaca Tren Spektrum Berkala terhadap Baseline Mesin yang Sama: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan prosedur hitung langkah demi langkah untuk diagnosis membaca tren spektrum berkala terhadap baseline mesin yang sama secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama prosedur hitung langkah demi langkah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_base (mm/s) nilai baseline RMS; v_t (mm/s) pembacaan saat ini; R_dB = 20·log10(v_t / v_base) perubahan level dalam desibel; laju tren Δv/Δt (mm/s per bulan).</p>
<h4>Rumus &amp; prosedur</h4><p>Kenaikan 6 dB setara dengan dua kali lipat amplitudo (v_t/v_base = 2,0); kenaikan 12 dB setara empat kali lipat. Alarm tren tipikal ditetapkan pada kenaikan +6 dB hingga +8 dB di atas baseline stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Pompa sentrifugal memiliki baseline v_base = 1,5 mm/s RMS pada pita 10–1000 Hz. Setelah 4 bulan, nilai terbaca v_t = 3,2 mm/s RMS. Rasio kenaikan = 2,13 kali, setara R_dB = 6,58 dB dengan laju kenaikan 0,43 mm/s per bulan. Latihan: Hitung nilai v_t jika terjadi kenaikan +12 dB dari baseline 1,5 mm/s (kunci: 6,0 mm/s).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis prosedur hitung langkah demi langkah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-5:2020.</p>
</details>
<details>
<summary><h3>E. Membaca Tren Spektrum Berkala terhadap Baseline Mesin yang Sama: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pembacaan tabel dan grafik standar untuk diagnosis membaca tren spektrum berkala terhadap baseline mesin yang sama secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pembacaan tabel dan grafik standar pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_base (mm/s) nilai baseline RMS; v_t (mm/s) pembacaan saat ini; R_dB = 20·log10(v_t / v_base) perubahan level dalam desibel; laju tren Δv/Δt (mm/s per bulan).</p>
<h4>Rumus &amp; prosedur</h4><p>Kenaikan 6 dB setara dengan dua kali lipat amplitudo (v_t/v_base = 2,0); kenaikan 12 dB setara empat kali lipat. Alarm tren tipikal ditetapkan pada kenaikan +6 dB hingga +8 dB di atas baseline stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Pompa sentrifugal memiliki baseline v_base = 1,6 mm/s RMS pada pita 10–1000 Hz. Setelah 4 bulan, nilai terbaca v_t = 3,4 mm/s RMS. Rasio kenaikan = 2,12 kali, setara R_dB = 6,55 dB dengan laju kenaikan 0,45 mm/s per bulan. Latihan: Hitung nilai v_t jika terjadi kenaikan +12 dB dari baseline 1,5 mm/s (kunci: 6,0 mm/s).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pembacaan tabel dan grafik standar; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-5:2020.</p>
</details>
<details>
<summary><h3>F. Membaca Tren Spektrum Berkala terhadap Baseline Mesin yang Sama: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kriteria batas aman dan faktor keamanannya untuk diagnosis membaca tren spektrum berkala terhadap baseline mesin yang sama secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kriteria batas aman dan faktor keamanannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_base (mm/s) nilai baseline RMS; v_t (mm/s) pembacaan saat ini; R_dB = 20·log10(v_t / v_base) perubahan level dalam desibel; laju tren Δv/Δt (mm/s per bulan).</p>
<h4>Rumus &amp; prosedur</h4><p>Kenaikan 6 dB setara dengan dua kali lipat amplitudo (v_t/v_base = 2,0); kenaikan 12 dB setara empat kali lipat. Alarm tren tipikal ditetapkan pada kenaikan +6 dB hingga +8 dB di atas baseline stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Pompa sentrifugal memiliki baseline v_base = 1,7 mm/s RMS pada pita 10–1000 Hz. Setelah 4 bulan, nilai terbaca v_t = 3,6 mm/s RMS. Rasio kenaikan = 2,12 kali, setara R_dB = 6,52 dB dengan laju kenaikan 0,48 mm/s per bulan. Latihan: Hitung nilai v_t jika terjadi kenaikan +12 dB dari baseline 1,5 mm/s (kunci: 6,0 mm/s).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kriteria batas aman dan faktor keamanannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (F).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-5:2020.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan batasan nyata diagnosis getaran di lapangan ketika data fasa, sensor aksial, atau riwayat tren mesin belum tersedia. Analis diajak menyampaikan tingkat ketidakpastian secara jujur agar tidak memicu pembongkaran yang prematur.</p>
<details>
<summary><h3>A. Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan prosedur hitung langkah demi langkah untuk diagnosis batasan diagnosis getaran lapangan tanpa data fasa dan riwayat mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama prosedur hitung langkah demi langkah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_max (Hz) batas frekuensi atas spektrum; LOR jumlah garis resolusi; Δf = f_max / LOR resolusi frekuensi; Δφ (°) fasa yang hilang saat memakai sensor kanal tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Resolusi spektrum Δf = f_max / LOR. Untuk memisahkan pita samping frekuensi jala listrik atau slip s = (n_s - n)/n_s, syarat praktis adalah Δf ≤ 0,25·f_slip. Tanpa data fasa, 1x radial tinggi masih ambigu antara unbalance, poros bengkok, atau resonansi.</p>
<h4>Contoh &amp; latihan</h4><p>Pengukuran darurat memakai f_max = 1000 Hz dan LOR = 800 menghasilkan resolusi Δf = 1,250 Hz. Untuk motor 4 kutub 50 Hz (n_s = 1500 RPM) pada 1485 RPM, slip s = 0,01 dan frekuensi slip f_slip = 0,25 Hz, sehingga puncak 2f_L (100 Hz) dan 2x (99,0 Hz) hanya terpisah jelas bila Δf ≤ 0,25 Hz. Latihan: Berapa LOR minimum pada f_max = 500 Hz agar Δf ≤ 0,125 Hz? (kunci: LOR = 4000 garis).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis prosedur hitung langkah demi langkah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 18436-2.</p>
</details>
<details>
<summary><h3>B. Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pembacaan tabel dan grafik standar untuk diagnosis batasan diagnosis getaran lapangan tanpa data fasa dan riwayat mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pembacaan tabel dan grafik standar pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_max (Hz) batas frekuensi atas spektrum; LOR jumlah garis resolusi; Δf = f_max / LOR resolusi frekuensi; Δφ (°) fasa yang hilang saat memakai sensor kanal tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Resolusi spektrum Δf = f_max / LOR. Untuk memisahkan pita samping frekuensi jala listrik atau slip s = (n_s - n)/n_s, syarat praktis adalah Δf ≤ 0,25·f_slip. Tanpa data fasa, 1x radial tinggi masih ambigu antara unbalance, poros bengkok, atau resonansi.</p>
<h4>Contoh &amp; latihan</h4><p>Pengukuran darurat memakai f_max = 1000 Hz dan LOR = 1600 menghasilkan resolusi Δf = 0,625 Hz. Untuk motor 4 kutub 50 Hz (n_s = 1500 RPM) pada 1485 RPM, slip s = 0,01 dan frekuensi slip f_slip = 0,25 Hz, sehingga puncak 2f_L (100 Hz) dan 2x (99,0 Hz) hanya terpisah jelas bila Δf ≤ 0,25 Hz. Latihan: Berapa LOR minimum pada f_max = 500 Hz agar Δf ≤ 0,125 Hz? (kunci: LOR = 4000 garis).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pembacaan tabel dan grafik standar; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 18436-2.</p>
</details>
<details>
<summary><h3>C. Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kriteria batas aman dan faktor keamanannya untuk diagnosis batasan diagnosis getaran lapangan tanpa data fasa dan riwayat mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kriteria batas aman dan faktor keamanannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_max (Hz) batas frekuensi atas spektrum; LOR jumlah garis resolusi; Δf = f_max / LOR resolusi frekuensi; Δφ (°) fasa yang hilang saat memakai sensor kanal tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Resolusi spektrum Δf = f_max / LOR. Untuk memisahkan pita samping frekuensi jala listrik atau slip s = (n_s - n)/n_s, syarat praktis adalah Δf ≤ 0,25·f_slip. Tanpa data fasa, 1x radial tinggi masih ambigu antara unbalance, poros bengkok, atau resonansi.</p>
<h4>Contoh &amp; latihan</h4><p>Pengukuran darurat memakai f_max = 1000 Hz dan LOR = 800 menghasilkan resolusi Δf = 1,250 Hz. Untuk motor 4 kutub 50 Hz (n_s = 1500 RPM) pada 1485 RPM, slip s = 0,01 dan frekuensi slip f_slip = 0,25 Hz, sehingga puncak 2f_L (100 Hz) dan 2x (99,0 Hz) hanya terpisah jelas bila Δf ≤ 0,25 Hz. Latihan: Berapa LOR minimum pada f_max = 500 Hz agar Δf ≤ 0,125 Hz? (kunci: LOR = 4000 garis).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kriteria batas aman dan faktor keamanannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 18436-2.</p>
</details>
<details>
<summary><h3>D. Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan mode gagal yang harus dicegah untuk diagnosis batasan diagnosis getaran lapangan tanpa data fasa dan riwayat mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama mode gagal yang harus dicegah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_max (Hz) batas frekuensi atas spektrum; LOR jumlah garis resolusi; Δf = f_max / LOR resolusi frekuensi; Δφ (°) fasa yang hilang saat memakai sensor kanal tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Resolusi spektrum Δf = f_max / LOR. Untuk memisahkan pita samping frekuensi jala listrik atau slip s = (n_s - n)/n_s, syarat praktis adalah Δf ≤ 0,25·f_slip. Tanpa data fasa, 1x radial tinggi masih ambigu antara unbalance, poros bengkok, atau resonansi.</p>
<h4>Contoh &amp; latihan</h4><p>Pengukuran darurat memakai f_max = 1000 Hz dan LOR = 1600 menghasilkan resolusi Δf = 0,625 Hz. Untuk motor 4 kutub 50 Hz (n_s = 1500 RPM) pada 1485 RPM, slip s = 0,01 dan frekuensi slip f_slip = 0,25 Hz, sehingga puncak 2f_L (100 Hz) dan 2x (99,0 Hz) hanya terpisah jelas bila Δf ≤ 0,25 Hz. Latihan: Berapa LOR minimum pada f_max = 500 Hz agar Δf ≤ 0,125 Hz? (kunci: LOR = 4000 garis).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis mode gagal yang harus dicegah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 18436-2.</p>
</details>
<details>
<summary><h3>E. Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemilihan komponen dari katalog pabrikan untuk diagnosis batasan diagnosis getaran lapangan tanpa data fasa dan riwayat mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemilihan komponen dari katalog pabrikan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_max (Hz) batas frekuensi atas spektrum; LOR jumlah garis resolusi; Δf = f_max / LOR resolusi frekuensi; Δφ (°) fasa yang hilang saat memakai sensor kanal tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Resolusi spektrum Δf = f_max / LOR. Untuk memisahkan pita samping frekuensi jala listrik atau slip s = (n_s - n)/n_s, syarat praktis adalah Δf ≤ 0,25·f_slip. Tanpa data fasa, 1x radial tinggi masih ambigu antara unbalance, poros bengkok, atau resonansi.</p>
<h4>Contoh &amp; latihan</h4><p>Pengukuran darurat memakai f_max = 1000 Hz dan LOR = 800 menghasilkan resolusi Δf = 1,250 Hz. Untuk motor 4 kutub 50 Hz (n_s = 1500 RPM) pada 1485 RPM, slip s = 0,01 dan frekuensi slip f_slip = 0,25 Hz, sehingga puncak 2f_L (100 Hz) dan 2x (99,0 Hz) hanya terpisah jelas bila Δf ≤ 0,25 Hz. Latihan: Berapa LOR minimum pada f_max = 500 Hz agar Δf ≤ 0,125 Hz? (kunci: LOR = 4000 garis).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemilihan komponen dari katalog pabrikan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 18436-2.</p>
</details>
<details>
<summary><h3>F. Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemeriksaan silang terhadap hitungan tangan untuk diagnosis batasan diagnosis getaran lapangan tanpa data fasa dan riwayat mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemeriksaan silang terhadap hitungan tangan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_max (Hz) batas frekuensi atas spektrum; LOR jumlah garis resolusi; Δf = f_max / LOR resolusi frekuensi; Δφ (°) fasa yang hilang saat memakai sensor kanal tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Resolusi spektrum Δf = f_max / LOR. Untuk memisahkan pita samping frekuensi jala listrik atau slip s = (n_s - n)/n_s, syarat praktis adalah Δf ≤ 0,25·f_slip. Tanpa data fasa, 1x radial tinggi masih ambigu antara unbalance, poros bengkok, atau resonansi.</p>
<h4>Contoh &amp; latihan</h4><p>Pengukuran darurat memakai f_max = 1000 Hz dan LOR = 1600 menghasilkan resolusi Δf = 0,625 Hz. Untuk motor 4 kutub 50 Hz (n_s = 1500 RPM) pada 1485 RPM, slip s = 0,01 dan frekuensi slip f_slip = 0,25 Hz, sehingga puncak 2f_L (100 Hz) dan 2x (99,0 Hz) hanya terpisah jelas bila Δf ≤ 0,25 Hz. Latihan: Berapa LOR minimum pada f_max = 500 Hz agar Δf ≤ 0,125 Hz? (kunci: LOR = 4000 garis).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemeriksaan silang terhadap hitungan tangan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (F).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 18436-2.</p>
</details>
<details>
<summary><h3>G. Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kesalahan penerapan yang lazim terjadi di bengkel untuk diagnosis batasan diagnosis getaran lapangan tanpa data fasa dan riwayat mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kesalahan penerapan yang lazim terjadi di bengkel pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_max (Hz) batas frekuensi atas spektrum; LOR jumlah garis resolusi; Δf = f_max / LOR resolusi frekuensi; Δφ (°) fasa yang hilang saat memakai sensor kanal tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Resolusi spektrum Δf = f_max / LOR. Untuk memisahkan pita samping frekuensi jala listrik atau slip s = (n_s - n)/n_s, syarat praktis adalah Δf ≤ 0,25·f_slip. Tanpa data fasa, 1x radial tinggi masih ambigu antara unbalance, poros bengkok, atau resonansi.</p>
<h4>Contoh &amp; latihan</h4><p>Pengukuran darurat memakai f_max = 1000 Hz dan LOR = 800 menghasilkan resolusi Δf = 1,250 Hz. Untuk motor 4 kutub 50 Hz (n_s = 1500 RPM) pada 1485 RPM, slip s = 0,01 dan frekuensi slip f_slip = 0,25 Hz, sehingga puncak 2f_L (100 Hz) dan 2x (99,0 Hz) hanya terpisah jelas bila Δf ≤ 0,25 Hz. Latihan: Berapa LOR minimum pada f_max = 500 Hz agar Δf ≤ 0,125 Hz? (kunci: LOR = 4000 garis).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kesalahan penerapan yang lazim terjadi di bengkel; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (G).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 18436-2.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Kesalahan Menukar Gejala Kelonggaran dengan Ketidakseimbangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kesalahan klasik lapangan ketika gejala kelonggaran mekanis tertukar dengan ketidakseimbangan massa akibat dominasi puncak 1x. Studi kasus menunjukkan bahaya melakukan balancing berulang pada dudukan baut yang longgar.</p>
<details>
<summary><h3>A. Kesalahan Menukar Gejala Kelonggaran dengan Ketidakseimbangan: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan mode gagal yang harus dicegah untuk diagnosis kesalahan menukar gejala kelonggaran dengan ketidakseimbangan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama mode gagal yang harus dicegah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R_V/H = A_V / A_H rasio amplitudo vertikal terhadap horizontal; R_H/1 = (A_2x + A_3x + A_4x) / A_1x indeks harmonik; Δφ_drift (°) fluktuasi sudut fasa antar pembacaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Unbalance sejati memiliki R_H/1 < 0,25, fasa stabil (±5°), dan respons linier terhadap perubahan massa uji. Kelonggaran menaikkan R_H/1 > 0,50, memicu harmonik tinggi/sub-harmonik, serta menyebabkan fasa berubah liar (> ±20°).</p>
<h4>Contoh &amp; latihan</h4><p>Dua kipas 1500 RPM mencatat A_1x = 5,0 mm/s. Kipas A memiliki A_2x+A_3x+A_4x = 0,7 mm/s (R_H/1 = 0,14, fasa stabil ±3°), sedangkan Kipas B memiliki jumlah harmonik 4,2 mm/s (R_H/1 = 0,84, fasa melompat ±35°). Kipas B adalah kelonggaran mekanis sehingga balancing justru memperburuk beban baut fondasi. Latihan: Bila Δφ_drift terbaca ±40° dan muncul 0,5x RPM, tindakan pertama apa yang harus dilakukan? (kunci: periksa torsi baut jangkar dan dudukan bantalan, bukan balancing).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis mode gagal yang harus dicegah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> Wowk, Machinery Vibration (McGraw-Hill); ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>B. Kesalahan Menukar Gejala Kelonggaran dengan Ketidakseimbangan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemilihan komponen dari katalog pabrikan untuk diagnosis kesalahan menukar gejala kelonggaran dengan ketidakseimbangan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemilihan komponen dari katalog pabrikan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R_V/H = A_V / A_H rasio amplitudo vertikal terhadap horizontal; R_H/1 = (A_2x + A_3x + A_4x) / A_1x indeks harmonik; Δφ_drift (°) fluktuasi sudut fasa antar pembacaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Unbalance sejati memiliki R_H/1 < 0,25, fasa stabil (±5°), dan respons linier terhadap perubahan massa uji. Kelonggaran menaikkan R_H/1 > 0,50, memicu harmonik tinggi/sub-harmonik, serta menyebabkan fasa berubah liar (> ±20°).</p>
<h4>Contoh &amp; latihan</h4><p>Dua kipas 1500 RPM mencatat A_1x = 5,2 mm/s. Kipas A memiliki A_2x+A_3x+A_4x = 0,7 mm/s (R_H/1 = 0,13, fasa stabil ±3°), sedangkan Kipas B memiliki jumlah harmonik 4,2 mm/s (R_H/1 = 0,81, fasa melompat ±35°). Kipas B adalah kelonggaran mekanis sehingga balancing justru memperburuk beban baut fondasi. Latihan: Bila Δφ_drift terbaca ±40° dan muncul 0,5x RPM, tindakan pertama apa yang harus dilakukan? (kunci: periksa torsi baut jangkar dan dudukan bantalan, bukan balancing).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemilihan komponen dari katalog pabrikan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> Wowk, Machinery Vibration (McGraw-Hill); ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>C. Kesalahan Menukar Gejala Kelonggaran dengan Ketidakseimbangan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemeriksaan silang terhadap hitungan tangan untuk diagnosis kesalahan menukar gejala kelonggaran dengan ketidakseimbangan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemeriksaan silang terhadap hitungan tangan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R_V/H = A_V / A_H rasio amplitudo vertikal terhadap horizontal; R_H/1 = (A_2x + A_3x + A_4x) / A_1x indeks harmonik; Δφ_drift (°) fluktuasi sudut fasa antar pembacaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Unbalance sejati memiliki R_H/1 < 0,25, fasa stabil (±5°), dan respons linier terhadap perubahan massa uji. Kelonggaran menaikkan R_H/1 > 0,50, memicu harmonik tinggi/sub-harmonik, serta menyebabkan fasa berubah liar (> ±20°).</p>
<h4>Contoh &amp; latihan</h4><p>Dua kipas 1500 RPM mencatat A_1x = 5,4 mm/s. Kipas A memiliki A_2x+A_3x+A_4x = 0,7 mm/s (R_H/1 = 0,13, fasa stabil ±3°), sedangkan Kipas B memiliki jumlah harmonik 4,2 mm/s (R_H/1 = 0,78, fasa melompat ±35°). Kipas B adalah kelonggaran mekanis sehingga balancing justru memperburuk beban baut fondasi. Latihan: Bila Δφ_drift terbaca ±40° dan muncul 0,5x RPM, tindakan pertama apa yang harus dilakukan? (kunci: periksa torsi baut jangkar dan dudukan bantalan, bukan balancing).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemeriksaan silang terhadap hitungan tangan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> Wowk, Machinery Vibration (McGraw-Hill); ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>D. Kesalahan Menukar Gejala Kelonggaran dengan Ketidakseimbangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kesalahan penerapan yang lazim terjadi di bengkel untuk diagnosis kesalahan menukar gejala kelonggaran dengan ketidakseimbangan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kesalahan penerapan yang lazim terjadi di bengkel pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R_V/H = A_V / A_H rasio amplitudo vertikal terhadap horizontal; R_H/1 = (A_2x + A_3x + A_4x) / A_1x indeks harmonik; Δφ_drift (°) fluktuasi sudut fasa antar pembacaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Unbalance sejati memiliki R_H/1 < 0,25, fasa stabil (±5°), dan respons linier terhadap perubahan massa uji. Kelonggaran menaikkan R_H/1 > 0,50, memicu harmonik tinggi/sub-harmonik, serta menyebabkan fasa berubah liar (> ±20°).</p>
<h4>Contoh &amp; latihan</h4><p>Dua kipas 1500 RPM mencatat A_1x = 5,6 mm/s. Kipas A memiliki A_2x+A_3x+A_4x = 0,7 mm/s (R_H/1 = 0,12, fasa stabil ±3°), sedangkan Kipas B memiliki jumlah harmonik 4,2 mm/s (R_H/1 = 0,75, fasa melompat ±35°). Kipas B adalah kelonggaran mekanis sehingga balancing justru memperburuk beban baut fondasi. Latihan: Bila Δφ_drift terbaca ±40° dan muncul 0,5x RPM, tindakan pertama apa yang harus dilakukan? (kunci: periksa torsi baut jangkar dan dudukan bantalan, bukan balancing).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kesalahan penerapan yang lazim terjadi di bengkel; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> Wowk, Machinery Vibration (McGraw-Hill); ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>E. Kesalahan Menukar Gejala Kelonggaran dengan Ketidakseimbangan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan keputusan desain akhir dan alasan teknisnya untuk diagnosis kesalahan menukar gejala kelonggaran dengan ketidakseimbangan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama keputusan desain akhir dan alasan teknisnya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R_V/H = A_V / A_H rasio amplitudo vertikal terhadap horizontal; R_H/1 = (A_2x + A_3x + A_4x) / A_1x indeks harmonik; Δφ_drift (°) fluktuasi sudut fasa antar pembacaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Unbalance sejati memiliki R_H/1 < 0,25, fasa stabil (±5°), dan respons linier terhadap perubahan massa uji. Kelonggaran menaikkan R_H/1 > 0,50, memicu harmonik tinggi/sub-harmonik, serta menyebabkan fasa berubah liar (> ±20°).</p>
<h4>Contoh &amp; latihan</h4><p>Dua kipas 1500 RPM mencatat A_1x = 5,8 mm/s. Kipas A memiliki A_2x+A_3x+A_4x = 0,7 mm/s (R_H/1 = 0,12, fasa stabil ±3°), sedangkan Kipas B memiliki jumlah harmonik 4,2 mm/s (R_H/1 = 0,72, fasa melompat ±35°). Kipas B adalah kelonggaran mekanis sehingga balancing justru memperburuk beban baut fondasi. Latihan: Bila Δφ_drift terbaca ±40° dan muncul 0,5x RPM, tindakan pertama apa yang harus dilakukan? (kunci: periksa torsi baut jangkar dan dudukan bantalan, bukan balancing).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis keputusan desain akhir dan alasan teknisnya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> Wowk, Machinery Vibration (McGraw-Hill); ISO 13373-3:2015.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Hubungan Mekanisme Eksitasi Buku 27 dengan Pola Baca Diagnosis Buku Ini</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani teori mekanisme eksitasi unbalance dan kurva resonansi dari Buku 27 dengan teknik pembacaan diagnosis praktis pada Buku 35. Pembaca melihat bagaimana persamaan gerak 1 DOF berubah menjadi pola spektrum dan fasa di layar analyzer.</p>
<details>
<summary><h3>A. Hubungan Mekanisme Eksitasi Buku 27 dengan Pola Baca Diagnosis Buku Ini: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kesalahan penerapan yang lazim terjadi di bengkel untuk diagnosis hubungan mekanisme eksitasi buku 27 dengan pola baca diagnosis buku ini secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kesalahan penerapan yang lazim terjadi di bengkel pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>m (kg) massa ekuivalen; k (N/m) kekakuan tumpuan; c (N·s/m) koefisien redaman; ω_n = sqrt(k/m) (rad/s) frekuensi alami; r = ω/ω_n rasio frekuensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Amplitudo perpindahan X = (m_u·e·ω²) / sqrt[(k - m·ω²)² + (c·ω)²] dan kecepatan puncak V = ω·X. Untuk r ≪ 1, V sebanding ω³; pada r = 1, V diperbesar faktor Q = 1/(2ζ); untuk r ≫ 1, X mendekati eksentrisitas e.</p>
<h4>Contoh &amp; latihan</h4><p>Model rotor 1 DOF memiliki m = 80 kg dan k = 3200000 N/m, sehingga f_n = (1/2π)√(k/m) = 31,8 Hz. Bila dioperasikan pada 1800 RPM (30,0 Hz), rasio r = 0,94, sehingga mesin berada di bawah resonansi dan aman untuk diagnosis 1x standar. Latihan: Hitung f_n jika massa m = 100 kg dan kekakuan k = 4,0 × 10⁶ N/m (kunci: 31,83 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kesalahan penerapan yang lazim terjadi di bengkel; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations (6th ed., Pearson); Inman, Engineering Vibration (4th ed.).</p>
</details>
<details>
<summary><h3>B. Hubungan Mekanisme Eksitasi Buku 27 dengan Pola Baca Diagnosis Buku Ini: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan keputusan desain akhir dan alasan teknisnya untuk diagnosis hubungan mekanisme eksitasi buku 27 dengan pola baca diagnosis buku ini secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama keputusan desain akhir dan alasan teknisnya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>m (kg) massa ekuivalen; k (N/m) kekakuan tumpuan; c (N·s/m) koefisien redaman; ω_n = sqrt(k/m) (rad/s) frekuensi alami; r = ω/ω_n rasio frekuensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Amplitudo perpindahan X = (m_u·e·ω²) / sqrt[(k - m·ω²)² + (c·ω)²] dan kecepatan puncak V = ω·X. Untuk r ≪ 1, V sebanding ω³; pada r = 1, V diperbesar faktor Q = 1/(2ζ); untuk r ≫ 1, X mendekati eksentrisitas e.</p>
<h4>Contoh &amp; latihan</h4><p>Model rotor 1 DOF memiliki m = 85 kg dan k = 3400000 N/m, sehingga f_n = (1/2π)√(k/m) = 31,8 Hz. Bila dioperasikan pada 1800 RPM (30,0 Hz), rasio r = 0,94, sehingga mesin berada di bawah resonansi dan aman untuk diagnosis 1x standar. Latihan: Hitung f_n jika massa m = 100 kg dan kekakuan k = 4,0 × 10⁶ N/m (kunci: 31,83 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis keputusan desain akhir dan alasan teknisnya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations (6th ed., Pearson); Inman, Engineering Vibration (4th ed.).</p>
</details>
<details>
<summary><h3>C. Hubungan Mekanisme Eksitasi Buku 27 dengan Pola Baca Diagnosis Buku Ini: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan notasi, simbol, dan satuannya untuk diagnosis hubungan mekanisme eksitasi buku 27 dengan pola baca diagnosis buku ini secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama notasi, simbol, dan satuannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>m (kg) massa ekuivalen; k (N/m) kekakuan tumpuan; c (N·s/m) koefisien redaman; ω_n = sqrt(k/m) (rad/s) frekuensi alami; r = ω/ω_n rasio frekuensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Amplitudo perpindahan X = (m_u·e·ω²) / sqrt[(k - m·ω²)² + (c·ω)²] dan kecepatan puncak V = ω·X. Untuk r ≪ 1, V sebanding ω³; pada r = 1, V diperbesar faktor Q = 1/(2ζ); untuk r ≫ 1, X mendekati eksentrisitas e.</p>
<h4>Contoh &amp; latihan</h4><p>Model rotor 1 DOF memiliki m = 90 kg dan k = 3600000 N/m, sehingga f_n = (1/2π)√(k/m) = 31,8 Hz. Bila dioperasikan pada 1800 RPM (30,0 Hz), rasio r = 0,94, sehingga mesin berada di bawah resonansi dan aman untuk diagnosis 1x standar. Latihan: Hitung f_n jika massa m = 100 kg dan kekakuan k = 4,0 × 10⁶ N/m (kunci: 31,83 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis notasi, simbol, dan satuannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations (6th ed., Pearson); Inman, Engineering Vibration (4th ed.).</p>
</details>
<details>
<summary><h3>D. Hubungan Mekanisme Eksitasi Buku 27 dengan Pola Baca Diagnosis Buku Ini: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan kerja dan asumsi pemakaiannya untuk diagnosis hubungan mekanisme eksitasi buku 27 dengan pola baca diagnosis buku ini secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama persamaan kerja dan asumsi pemakaiannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>m (kg) massa ekuivalen; k (N/m) kekakuan tumpuan; c (N·s/m) koefisien redaman; ω_n = sqrt(k/m) (rad/s) frekuensi alami; r = ω/ω_n rasio frekuensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Amplitudo perpindahan X = (m_u·e·ω²) / sqrt[(k - m·ω²)² + (c·ω)²] dan kecepatan puncak V = ω·X. Untuk r ≪ 1, V sebanding ω³; pada r = 1, V diperbesar faktor Q = 1/(2ζ); untuk r ≫ 1, X mendekati eksentrisitas e.</p>
<h4>Contoh &amp; latihan</h4><p>Model rotor 1 DOF memiliki m = 95 kg dan k = 3800000 N/m, sehingga f_n = (1/2π)√(k/m) = 31,8 Hz. Bila dioperasikan pada 1800 RPM (30,0 Hz), rasio r = 0,94, sehingga mesin berada di bawah resonansi dan aman untuk diagnosis 1x standar. Latihan: Hitung f_n jika massa m = 100 kg dan kekakuan k = 4,0 × 10⁶ N/m (kunci: 31,83 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis persamaan kerja dan asumsi pemakaiannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations (6th ed., Pearson); Inman, Engineering Vibration (4th ed.).</p>
</details>
<details>
<summary><h3>E. Hubungan Mekanisme Eksitasi Buku 27 dengan Pola Baca Diagnosis Buku Ini: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan prosedur hitung langkah demi langkah untuk diagnosis hubungan mekanisme eksitasi buku 27 dengan pola baca diagnosis buku ini secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama prosedur hitung langkah demi langkah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>m (kg) massa ekuivalen; k (N/m) kekakuan tumpuan; c (N·s/m) koefisien redaman; ω_n = sqrt(k/m) (rad/s) frekuensi alami; r = ω/ω_n rasio frekuensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Amplitudo perpindahan X = (m_u·e·ω²) / sqrt[(k - m·ω²)² + (c·ω)²] dan kecepatan puncak V = ω·X. Untuk r ≪ 1, V sebanding ω³; pada r = 1, V diperbesar faktor Q = 1/(2ζ); untuk r ≫ 1, X mendekati eksentrisitas e.</p>
<h4>Contoh &amp; latihan</h4><p>Model rotor 1 DOF memiliki m = 100 kg dan k = 4000000 N/m, sehingga f_n = (1/2π)√(k/m) = 31,8 Hz. Bila dioperasikan pada 1800 RPM (30,0 Hz), rasio r = 0,94, sehingga mesin berada di bawah resonansi dan aman untuk diagnosis 1x standar. Latihan: Hitung f_n jika massa m = 100 kg dan kekakuan k = 4,0 × 10⁶ N/m (kunci: 31,83 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis prosedur hitung langkah demi langkah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations (6th ed., Pearson); Inman, Engineering Vibration (4th ed.).</p>
</details>
<details>
<summary><h3>F. Hubungan Mekanisme Eksitasi Buku 27 dengan Pola Baca Diagnosis Buku Ini: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pembacaan tabel dan grafik standar untuk diagnosis hubungan mekanisme eksitasi buku 27 dengan pola baca diagnosis buku ini secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pembacaan tabel dan grafik standar pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>m (kg) massa ekuivalen; k (N/m) kekakuan tumpuan; c (N·s/m) koefisien redaman; ω_n = sqrt(k/m) (rad/s) frekuensi alami; r = ω/ω_n rasio frekuensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Amplitudo perpindahan X = (m_u·e·ω²) / sqrt[(k - m·ω²)² + (c·ω)²] dan kecepatan puncak V = ω·X. Untuk r ≪ 1, V sebanding ω³; pada r = 1, V diperbesar faktor Q = 1/(2ζ); untuk r ≫ 1, X mendekati eksentrisitas e.</p>
<h4>Contoh &amp; latihan</h4><p>Model rotor 1 DOF memiliki m = 105 kg dan k = 4200000 N/m, sehingga f_n = (1/2π)√(k/m) = 31,8 Hz. Bila dioperasikan pada 1800 RPM (30,0 Hz), rasio r = 0,94, sehingga mesin berada di bawah resonansi dan aman untuk diagnosis 1x standar. Latihan: Hitung f_n jika massa m = 100 kg dan kekakuan k = 4,0 × 10⁶ N/m (kunci: 31,83 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pembacaan tabel dan grafik standar; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (F).</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations (6th ed., Pearson); Inman, Engineering Vibration (4th ed.).</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan</h2></summary>
<p><strong>Catatan:</strong> Bab studi penutup ini merangkum tiga kasus mesin nyata dengan pola spektrum berbeda (unbalance, misalignment, dan kelonggaran) hingga ke keputusan perbaikan yang dapat dipertanggungjawabkan. Fokusnya tetap pada diagnosis teknis tanpa menyusun dokumen FMEA.</p>
<details>
<summary><h3>A. Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan kerja dan asumsi pemakaiannya untuk diagnosis studi penutup: tiga mesin, tiga pola spektrum, tiga keputusan perbaikan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama persamaan kerja dan asumsi pemakaiannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_rms (mm/s) kecepatan getaran keseluruhan 10–1000 Hz; zona evaluasi A/B/C/D ISO 20816-3:2022; tingkat keyakinan diagnosis (rendah, sedang, tinggi).</p>
<h4>Rumus &amp; prosedur</h4><p>Grup 2 pondasi kaku (15–300 kW): Zona A/B ≤ 1,4 mm/s; B/C ≤ 2,8 mm/s; C/D ≤ 4,5 mm/s (untuk pondasi fleksibel: 2,3; 4,5; 7,1 mm/s). Keputusan perbaikan mengikuti kombinasi zona keparahan dan pola dominan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus terpadu: Mesin 1 (fan 90 kW kaku) mencatat 1x radial 4,8 mm/s (Zona D, keputusan: balancing lapangan). Mesin 2 (pompa 75 kW) mencatat 2x aksial 3,4 mm/s dengan Δφ_ax = 176° (Zona C, keputusan: laser shaft alignment). Mesin 3 (blower 45 kW) mencatat harmonik 1x–8x total 5,2 mm/s dan 0,5x (Zona D, keputusan: pengencangan baut dan inspeksi dudukan). Latihan: Untuk mesin Grup 2 pondasi kaku, nilai 3,2 mm/s RMS masuk zona apa? (kunci: Zona C, operasi terbatas).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis persamaan kerja dan asumsi pemakaiannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>B. Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan prosedur hitung langkah demi langkah untuk diagnosis studi penutup: tiga mesin, tiga pola spektrum, tiga keputusan perbaikan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama prosedur hitung langkah demi langkah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_rms (mm/s) kecepatan getaran keseluruhan 10–1000 Hz; zona evaluasi A/B/C/D ISO 20816-3:2022; tingkat keyakinan diagnosis (rendah, sedang, tinggi).</p>
<h4>Rumus &amp; prosedur</h4><p>Grup 2 pondasi kaku (15–300 kW): Zona A/B ≤ 1,4 mm/s; B/C ≤ 2,8 mm/s; C/D ≤ 4,5 mm/s (untuk pondasi fleksibel: 2,3; 4,5; 7,1 mm/s). Keputusan perbaikan mengikuti kombinasi zona keparahan dan pola dominan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus terpadu: Mesin 1 (fan 90 kW kaku) mencatat 1x radial 5,0 mm/s (Zona D, keputusan: balancing lapangan). Mesin 2 (pompa 75 kW) mencatat 2x aksial 3,5 mm/s dengan Δφ_ax = 176° (Zona C, keputusan: laser shaft alignment). Mesin 3 (blower 45 kW) mencatat harmonik 1x–8x total 5,4 mm/s dan 0,5x (Zona D, keputusan: pengencangan baut dan inspeksi dudukan). Latihan: Untuk mesin Grup 2 pondasi kaku, nilai 3,2 mm/s RMS masuk zona apa? (kunci: Zona C, operasi terbatas).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis prosedur hitung langkah demi langkah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>C. Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pembacaan tabel dan grafik standar untuk diagnosis studi penutup: tiga mesin, tiga pola spektrum, tiga keputusan perbaikan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pembacaan tabel dan grafik standar pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_rms (mm/s) kecepatan getaran keseluruhan 10–1000 Hz; zona evaluasi A/B/C/D ISO 20816-3:2022; tingkat keyakinan diagnosis (rendah, sedang, tinggi).</p>
<h4>Rumus &amp; prosedur</h4><p>Grup 2 pondasi kaku (15–300 kW): Zona A/B ≤ 1,4 mm/s; B/C ≤ 2,8 mm/s; C/D ≤ 4,5 mm/s (untuk pondasi fleksibel: 2,3; 4,5; 7,1 mm/s). Keputusan perbaikan mengikuti kombinasi zona keparahan dan pola dominan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus terpadu: Mesin 1 (fan 90 kW kaku) mencatat 1x radial 5,2 mm/s (Zona D, keputusan: balancing lapangan). Mesin 2 (pompa 75 kW) mencatat 2x aksial 3,6 mm/s dengan Δφ_ax = 176° (Zona C, keputusan: laser shaft alignment). Mesin 3 (blower 45 kW) mencatat harmonik 1x–8x total 5,6 mm/s dan 0,5x (Zona D, keputusan: pengencangan baut dan inspeksi dudukan). Latihan: Untuk mesin Grup 2 pondasi kaku, nilai 3,2 mm/s RMS masuk zona apa? (kunci: Zona C, operasi terbatas).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pembacaan tabel dan grafik standar; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>D. Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kriteria batas aman dan faktor keamanannya untuk diagnosis studi penutup: tiga mesin, tiga pola spektrum, tiga keputusan perbaikan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kriteria batas aman dan faktor keamanannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_rms (mm/s) kecepatan getaran keseluruhan 10–1000 Hz; zona evaluasi A/B/C/D ISO 20816-3:2022; tingkat keyakinan diagnosis (rendah, sedang, tinggi).</p>
<h4>Rumus &amp; prosedur</h4><p>Grup 2 pondasi kaku (15–300 kW): Zona A/B ≤ 1,4 mm/s; B/C ≤ 2,8 mm/s; C/D ≤ 4,5 mm/s (untuk pondasi fleksibel: 2,3; 4,5; 7,1 mm/s). Keputusan perbaikan mengikuti kombinasi zona keparahan dan pola dominan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus terpadu: Mesin 1 (fan 90 kW kaku) mencatat 1x radial 5,4 mm/s (Zona D, keputusan: balancing lapangan). Mesin 2 (pompa 75 kW) mencatat 2x aksial 3,7 mm/s dengan Δφ_ax = 176° (Zona C, keputusan: laser shaft alignment). Mesin 3 (blower 45 kW) mencatat harmonik 1x–8x total 5,8 mm/s dan 0,5x (Zona D, keputusan: pengencangan baut dan inspeksi dudukan). Latihan: Untuk mesin Grup 2 pondasi kaku, nilai 3,2 mm/s RMS masuk zona apa? (kunci: Zona C, operasi terbatas).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kriteria batas aman dan faktor keamanannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>E. Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan mode gagal yang harus dicegah untuk diagnosis studi penutup: tiga mesin, tiga pola spektrum, tiga keputusan perbaikan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama mode gagal yang harus dicegah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_rms (mm/s) kecepatan getaran keseluruhan 10–1000 Hz; zona evaluasi A/B/C/D ISO 20816-3:2022; tingkat keyakinan diagnosis (rendah, sedang, tinggi).</p>
<h4>Rumus &amp; prosedur</h4><p>Grup 2 pondasi kaku (15–300 kW): Zona A/B ≤ 1,4 mm/s; B/C ≤ 2,8 mm/s; C/D ≤ 4,5 mm/s (untuk pondasi fleksibel: 2,3; 4,5; 7,1 mm/s). Keputusan perbaikan mengikuti kombinasi zona keparahan dan pola dominan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus terpadu: Mesin 1 (fan 90 kW kaku) mencatat 1x radial 5,6 mm/s (Zona D, keputusan: balancing lapangan). Mesin 2 (pompa 75 kW) mencatat 2x aksial 3,8 mm/s dengan Δφ_ax = 176° (Zona C, keputusan: laser shaft alignment). Mesin 3 (blower 45 kW) mencatat harmonik 1x–8x total 6,0 mm/s dan 0,5x (Zona D, keputusan: pengencangan baut dan inspeksi dudukan). Latihan: Untuk mesin Grup 2 pondasi kaku, nilai 3,2 mm/s RMS masuk zona apa? (kunci: Zona C, operasi terbatas).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis mode gagal yang harus dicegah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>F. Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemilihan komponen dari katalog pabrikan untuk diagnosis studi penutup: tiga mesin, tiga pola spektrum, tiga keputusan perbaikan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemilihan komponen dari katalog pabrikan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_rms (mm/s) kecepatan getaran keseluruhan 10–1000 Hz; zona evaluasi A/B/C/D ISO 20816-3:2022; tingkat keyakinan diagnosis (rendah, sedang, tinggi).</p>
<h4>Rumus &amp; prosedur</h4><p>Grup 2 pondasi kaku (15–300 kW): Zona A/B ≤ 1,4 mm/s; B/C ≤ 2,8 mm/s; C/D ≤ 4,5 mm/s (untuk pondasi fleksibel: 2,3; 4,5; 7,1 mm/s). Keputusan perbaikan mengikuti kombinasi zona keparahan dan pola dominan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus terpadu: Mesin 1 (fan 90 kW kaku) mencatat 1x radial 5,8 mm/s (Zona D, keputusan: balancing lapangan). Mesin 2 (pompa 75 kW) mencatat 2x aksial 3,9 mm/s dengan Δφ_ax = 176° (Zona C, keputusan: laser shaft alignment). Mesin 3 (blower 45 kW) mencatat harmonik 1x–8x total 6,2 mm/s dan 0,5x (Zona D, keputusan: pengencangan baut dan inspeksi dudukan). Latihan: Untuk mesin Grup 2 pondasi kaku, nilai 3,2 mm/s RMS masuk zona apa? (kunci: Zona C, operasi terbatas).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemilihan komponen dari katalog pabrikan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (F).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>G. Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemeriksaan silang terhadap hitungan tangan untuk diagnosis studi penutup: tiga mesin, tiga pola spektrum, tiga keputusan perbaikan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemeriksaan silang terhadap hitungan tangan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_rms (mm/s) kecepatan getaran keseluruhan 10–1000 Hz; zona evaluasi A/B/C/D ISO 20816-3:2022; tingkat keyakinan diagnosis (rendah, sedang, tinggi).</p>
<h4>Rumus &amp; prosedur</h4><p>Grup 2 pondasi kaku (15–300 kW): Zona A/B ≤ 1,4 mm/s; B/C ≤ 2,8 mm/s; C/D ≤ 4,5 mm/s (untuk pondasi fleksibel: 2,3; 4,5; 7,1 mm/s). Keputusan perbaikan mengikuti kombinasi zona keparahan dan pola dominan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus terpadu: Mesin 1 (fan 90 kW kaku) mencatat 1x radial 6,0 mm/s (Zona D, keputusan: balancing lapangan). Mesin 2 (pompa 75 kW) mencatat 2x aksial 4,0 mm/s dengan Δφ_ax = 176° (Zona C, keputusan: laser shaft alignment). Mesin 3 (blower 45 kW) mencatat harmonik 1x–8x total 6,4 mm/s dan 0,5x (Zona D, keputusan: pengencangan baut dan inspeksi dudukan). Latihan: Untuk mesin Grup 2 pondasi kaku, nilai 3,2 mm/s RMS masuk zona apa? (kunci: Zona C, operasi terbatas).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemeriksaan silang terhadap hitungan tangan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (G).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Latihan Menghitung Frekuensi Cacat Bantalan dari Data Geometri dan Putaran</h2></summary>
<p><strong>Catatan:</strong> Bab latihan ini mengasah ketelitian perhitungan frekuensi cacat bantalan gelinding (BPFO, BPFI, BSF, FTF) dari data katalog geometri dan putaran poros sebenarnya. Validasi silang dengan identitas BPFO + BPFI = N·n_r mencegah kesalahan input di lapangan.</p>
<details>
<summary><h3>A. Latihan Menghitung Frekuensi Cacat Bantalan dari Data Geometri dan Putaran: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kriteria batas aman dan faktor keamanannya untuk diagnosis latihan menghitung frekuensi cacat bantalan dari data geometri dan putaran secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kriteria batas aman dan faktor keamanannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>N jumlah bola/rol; B_d (mm) diameter elemen; P_d (mm) diameter pitch; β (°) sudut kontak; n_r (Hz) frekuensi putar; rasio γ = (B_d/P_d)·cos β.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan γ = (B_d/P_d)·cos β: BPFO = (N/2)·n_r·(1 - γ); BPFI = (N/2)·n_r·(1 + γ); FTF = (n_r/2)·(1 - γ); BSF = (P_d/(2B_d))·n_r·(1 - γ²). Uji silang wajib: BPFO + BPFI = N·n_r dan BPFO = N·FTF.</p>
<h4>Contoh &amp; latihan</h4><p>Bantalan SKF 6312 (N = 8, B_d = 22,225 mm, P_d = 95,0 mm, β = 0°, γ = 0,2339) pada 1800 RPM (n_r = 30,0 Hz) menghasilkan BPFO = 91,9 Hz, BPFI = 148,1 Hz, BSF = 60,6 Hz, dan FTF = 11,5 Hz. Cek silang: BPFO + BPFI = 240,0 Hz = 8 × 30,0 = 240,0 Hz; N × FTF = 8 × 11,49 = 91,9 Hz. Latihan: Jika putaran SKF 6312 turun menjadi 1200 RPM (20,0 Hz), berapa BPFO dan BPFI? (kunci: 61,3 Hz dan 98,7 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kriteria batas aman dan faktor keamanannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> SKF Bearing Maintenance Handbook; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>B. Latihan Menghitung Frekuensi Cacat Bantalan dari Data Geometri dan Putaran: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan mode gagal yang harus dicegah untuk diagnosis latihan menghitung frekuensi cacat bantalan dari data geometri dan putaran secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama mode gagal yang harus dicegah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>N jumlah bola/rol; B_d (mm) diameter elemen; P_d (mm) diameter pitch; β (°) sudut kontak; n_r (Hz) frekuensi putar; rasio γ = (B_d/P_d)·cos β.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan γ = (B_d/P_d)·cos β: BPFO = (N/2)·n_r·(1 - γ); BPFI = (N/2)·n_r·(1 + γ); FTF = (n_r/2)·(1 - γ); BSF = (P_d/(2B_d))·n_r·(1 - γ²). Uji silang wajib: BPFO + BPFI = N·n_r dan BPFO = N·FTF.</p>
<h4>Contoh &amp; latihan</h4><p>Bantalan SKF 6312 (N = 8, B_d = 22,225 mm, P_d = 95,0 mm, β = 0°, γ = 0,2339) pada 1800 RPM (n_r = 30,0 Hz) menghasilkan BPFO = 91,9 Hz, BPFI = 148,1 Hz, BSF = 60,6 Hz, dan FTF = 11,5 Hz. Cek silang: BPFO + BPFI = 240,0 Hz = 8 × 30,0 = 240,0 Hz; N × FTF = 8 × 11,49 = 91,9 Hz. Latihan: Jika putaran SKF 6312 turun menjadi 1200 RPM (20,0 Hz), berapa BPFO dan BPFI? (kunci: 61,3 Hz dan 98,7 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis mode gagal yang harus dicegah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> SKF Bearing Maintenance Handbook; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>C. Latihan Menghitung Frekuensi Cacat Bantalan dari Data Geometri dan Putaran: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemilihan komponen dari katalog pabrikan untuk diagnosis latihan menghitung frekuensi cacat bantalan dari data geometri dan putaran secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemilihan komponen dari katalog pabrikan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>N jumlah bola/rol; B_d (mm) diameter elemen; P_d (mm) diameter pitch; β (°) sudut kontak; n_r (Hz) frekuensi putar; rasio γ = (B_d/P_d)·cos β.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan γ = (B_d/P_d)·cos β: BPFO = (N/2)·n_r·(1 - γ); BPFI = (N/2)·n_r·(1 + γ); FTF = (n_r/2)·(1 - γ); BSF = (P_d/(2B_d))·n_r·(1 - γ²). Uji silang wajib: BPFO + BPFI = N·n_r dan BPFO = N·FTF.</p>
<h4>Contoh &amp; latihan</h4><p>Bantalan SKF 6312 (N = 8, B_d = 22,225 mm, P_d = 95,0 mm, β = 0°, γ = 0,2339) pada 1800 RPM (n_r = 30,0 Hz) menghasilkan BPFO = 91,9 Hz, BPFI = 148,1 Hz, BSF = 60,6 Hz, dan FTF = 11,5 Hz. Cek silang: BPFO + BPFI = 240,0 Hz = 8 × 30,0 = 240,0 Hz; N × FTF = 8 × 11,49 = 91,9 Hz. Latihan: Jika putaran SKF 6312 turun menjadi 1200 RPM (20,0 Hz), berapa BPFO dan BPFI? (kunci: 61,3 Hz dan 98,7 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemilihan komponen dari katalog pabrikan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> SKF Bearing Maintenance Handbook; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>D. Latihan Menghitung Frekuensi Cacat Bantalan dari Data Geometri dan Putaran: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemeriksaan silang terhadap hitungan tangan untuk diagnosis latihan menghitung frekuensi cacat bantalan dari data geometri dan putaran secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemeriksaan silang terhadap hitungan tangan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>N jumlah bola/rol; B_d (mm) diameter elemen; P_d (mm) diameter pitch; β (°) sudut kontak; n_r (Hz) frekuensi putar; rasio γ = (B_d/P_d)·cos β.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan γ = (B_d/P_d)·cos β: BPFO = (N/2)·n_r·(1 - γ); BPFI = (N/2)·n_r·(1 + γ); FTF = (n_r/2)·(1 - γ); BSF = (P_d/(2B_d))·n_r·(1 - γ²). Uji silang wajib: BPFO + BPFI = N·n_r dan BPFO = N·FTF.</p>
<h4>Contoh &amp; latihan</h4><p>Bantalan SKF 6312 (N = 8, B_d = 22,225 mm, P_d = 95,0 mm, β = 0°, γ = 0,2339) pada 1800 RPM (n_r = 30,0 Hz) menghasilkan BPFO = 91,9 Hz, BPFI = 148,1 Hz, BSF = 60,6 Hz, dan FTF = 11,5 Hz. Cek silang: BPFO + BPFI = 240,0 Hz = 8 × 30,0 = 240,0 Hz; N × FTF = 8 × 11,49 = 91,9 Hz. Latihan: Jika putaran SKF 6312 turun menjadi 1200 RPM (20,0 Hz), berapa BPFO dan BPFI? (kunci: 61,3 Hz dan 98,7 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemeriksaan silang terhadap hitungan tangan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> SKF Bearing Maintenance Handbook; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>E. Latihan Menghitung Frekuensi Cacat Bantalan dari Data Geometri dan Putaran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kesalahan penerapan yang lazim terjadi di bengkel untuk diagnosis latihan menghitung frekuensi cacat bantalan dari data geometri dan putaran secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kesalahan penerapan yang lazim terjadi di bengkel pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>N jumlah bola/rol; B_d (mm) diameter elemen; P_d (mm) diameter pitch; β (°) sudut kontak; n_r (Hz) frekuensi putar; rasio γ = (B_d/P_d)·cos β.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan γ = (B_d/P_d)·cos β: BPFO = (N/2)·n_r·(1 - γ); BPFI = (N/2)·n_r·(1 + γ); FTF = (n_r/2)·(1 - γ); BSF = (P_d/(2B_d))·n_r·(1 - γ²). Uji silang wajib: BPFO + BPFI = N·n_r dan BPFO = N·FTF.</p>
<h4>Contoh &amp; latihan</h4><p>Bantalan SKF 6312 (N = 8, B_d = 22,225 mm, P_d = 95,0 mm, β = 0°, γ = 0,2339) pada 1800 RPM (n_r = 30,0 Hz) menghasilkan BPFO = 91,9 Hz, BPFI = 148,1 Hz, BSF = 60,6 Hz, dan FTF = 11,5 Hz. Cek silang: BPFO + BPFI = 240,0 Hz = 8 × 30,0 = 240,0 Hz; N × FTF = 8 × 11,49 = 91,9 Hz. Latihan: Jika putaran SKF 6312 turun menjadi 1200 RPM (20,0 Hz), berapa BPFO dan BPFI? (kunci: 61,3 Hz dan 98,7 Hz).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kesalahan penerapan yang lazim terjadi di bengkel; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> SKF Bearing Maintenance Handbook; ISO 13373-3:2015.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Getaran Elektrikal Motor dan Cara Membedakannya dengan Getaran Mekanis Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan getaran elektrikal motor induksi (2×f_L = 100 Hz pada sistem 50 Hz, pita samping slip, dan frekuensi lewat batang rotor RBPF) dari getaran mekanis seperti misalignment 2x RPM. Uji potong daya (bump/coast-down) menjadi pembeda cepat di lapangan.</p>
<details>
<summary><h3>A. Getaran Elektrikal Motor dan Cara Membedakannya dengan Getaran Mekanis Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemeriksaan silang terhadap hitungan tangan untuk diagnosis getaran elektrikal motor dan cara membedakannya dengan getaran mekanis sekilas secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemeriksaan silang terhadap hitungan tangan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_L (Hz) frekuensi jala listrik (50 Hz di Indonesia); p jumlah kutub motor; n_s = 120·f_L / p (RPM) putaran sinkron; f_slip = s·f_L·2/p (Hz); RBPF = R·f_1 frekuensi lewat batang rotor.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada motor 4 kutub 50 Hz (n_s = 1500 RPM), putaran aktual n ≈ 1480–1490 RPM sehingga 2x RPM = 49,3–49,7 Hz sementara 2×f_L = 100,0 Hz (sistem 2 kutub: 2x RPM ≈ 99,3 Hz sangat dekat dengan 100 Hz). Ciri khas elektrikal: puncak hilang seketika saat daya diputus.</p>
<h4>Contoh &amp; latihan</h4><p>Motor 2 kutub 50 Hz (n_s = 3000 RPM) bekerja pada 2975 RPM (f_1 = 49,58 Hz, 2x = 99,17 Hz). Selisih terhadap puncak elektrikal 2×f_L = 100,0 Hz hanya 0,83 Hz, dengan frekuensi lewat kutub F_p = s·2·f_L = 0,83 Hz. Latihan: Hitung n_s untuk motor 6 kutub pada sistem 50 Hz (kunci: 1000 RPM).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemeriksaan silang terhadap hitungan tangan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; IEEE Std 112.</p>
</details>
<details>
<summary><h3>B. Getaran Elektrikal Motor dan Cara Membedakannya dengan Getaran Mekanis Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kesalahan penerapan yang lazim terjadi di bengkel untuk diagnosis getaran elektrikal motor dan cara membedakannya dengan getaran mekanis sekilas secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kesalahan penerapan yang lazim terjadi di bengkel pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_L (Hz) frekuensi jala listrik (50 Hz di Indonesia); p jumlah kutub motor; n_s = 120·f_L / p (RPM) putaran sinkron; f_slip = s·f_L·2/p (Hz); RBPF = R·f_1 frekuensi lewat batang rotor.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada motor 4 kutub 50 Hz (n_s = 1500 RPM), putaran aktual n ≈ 1480–1490 RPM sehingga 2x RPM = 49,3–49,7 Hz sementara 2×f_L = 100,0 Hz (sistem 2 kutub: 2x RPM ≈ 99,3 Hz sangat dekat dengan 100 Hz). Ciri khas elektrikal: puncak hilang seketika saat daya diputus.</p>
<h4>Contoh &amp; latihan</h4><p>Motor 2 kutub 50 Hz (n_s = 3000 RPM) bekerja pada 2976 RPM (f_1 = 49,60 Hz, 2x = 99,20 Hz). Selisih terhadap puncak elektrikal 2×f_L = 100,0 Hz hanya 0,80 Hz, dengan frekuensi lewat kutub F_p = s·2·f_L = 0,80 Hz. Latihan: Hitung n_s untuk motor 6 kutub pada sistem 50 Hz (kunci: 1000 RPM).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kesalahan penerapan yang lazim terjadi di bengkel; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; IEEE Std 112.</p>
</details>
<details>
<summary><h3>C. Getaran Elektrikal Motor dan Cara Membedakannya dengan Getaran Mekanis Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan keputusan desain akhir dan alasan teknisnya untuk diagnosis getaran elektrikal motor dan cara membedakannya dengan getaran mekanis sekilas secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama keputusan desain akhir dan alasan teknisnya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_L (Hz) frekuensi jala listrik (50 Hz di Indonesia); p jumlah kutub motor; n_s = 120·f_L / p (RPM) putaran sinkron; f_slip = s·f_L·2/p (Hz); RBPF = R·f_1 frekuensi lewat batang rotor.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada motor 4 kutub 50 Hz (n_s = 1500 RPM), putaran aktual n ≈ 1480–1490 RPM sehingga 2x RPM = 49,3–49,7 Hz sementara 2×f_L = 100,0 Hz (sistem 2 kutub: 2x RPM ≈ 99,3 Hz sangat dekat dengan 100 Hz). Ciri khas elektrikal: puncak hilang seketika saat daya diputus.</p>
<h4>Contoh &amp; latihan</h4><p>Motor 2 kutub 50 Hz (n_s = 3000 RPM) bekerja pada 2977 RPM (f_1 = 49,62 Hz, 2x = 99,23 Hz). Selisih terhadap puncak elektrikal 2×f_L = 100,0 Hz hanya 0,77 Hz, dengan frekuensi lewat kutub F_p = s·2·f_L = 0,77 Hz. Latihan: Hitung n_s untuk motor 6 kutub pada sistem 50 Hz (kunci: 1000 RPM).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis keputusan desain akhir dan alasan teknisnya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; IEEE Std 112.</p>
</details>
<details>
<summary><h3>D. Getaran Elektrikal Motor dan Cara Membedakannya dengan Getaran Mekanis Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan notasi, simbol, dan satuannya untuk diagnosis getaran elektrikal motor dan cara membedakannya dengan getaran mekanis sekilas secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama notasi, simbol, dan satuannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_L (Hz) frekuensi jala listrik (50 Hz di Indonesia); p jumlah kutub motor; n_s = 120·f_L / p (RPM) putaran sinkron; f_slip = s·f_L·2/p (Hz); RBPF = R·f_1 frekuensi lewat batang rotor.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada motor 4 kutub 50 Hz (n_s = 1500 RPM), putaran aktual n ≈ 1480–1490 RPM sehingga 2x RPM = 49,3–49,7 Hz sementara 2×f_L = 100,0 Hz (sistem 2 kutub: 2x RPM ≈ 99,3 Hz sangat dekat dengan 100 Hz). Ciri khas elektrikal: puncak hilang seketika saat daya diputus.</p>
<h4>Contoh &amp; latihan</h4><p>Motor 2 kutub 50 Hz (n_s = 3000 RPM) bekerja pada 2978 RPM (f_1 = 49,63 Hz, 2x = 99,27 Hz). Selisih terhadap puncak elektrikal 2×f_L = 100,0 Hz hanya 0,73 Hz, dengan frekuensi lewat kutub F_p = s·2·f_L = 0,73 Hz. Latihan: Hitung n_s untuk motor 6 kutub pada sistem 50 Hz (kunci: 1000 RPM).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis notasi, simbol, dan satuannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; IEEE Std 112.</p>
</details>
<details>
<summary><h3>E. Getaran Elektrikal Motor dan Cara Membedakannya dengan Getaran Mekanis Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan kerja dan asumsi pemakaiannya untuk diagnosis getaran elektrikal motor dan cara membedakannya dengan getaran mekanis sekilas secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama persamaan kerja dan asumsi pemakaiannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_L (Hz) frekuensi jala listrik (50 Hz di Indonesia); p jumlah kutub motor; n_s = 120·f_L / p (RPM) putaran sinkron; f_slip = s·f_L·2/p (Hz); RBPF = R·f_1 frekuensi lewat batang rotor.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada motor 4 kutub 50 Hz (n_s = 1500 RPM), putaran aktual n ≈ 1480–1490 RPM sehingga 2x RPM = 49,3–49,7 Hz sementara 2×f_L = 100,0 Hz (sistem 2 kutub: 2x RPM ≈ 99,3 Hz sangat dekat dengan 100 Hz). Ciri khas elektrikal: puncak hilang seketika saat daya diputus.</p>
<h4>Contoh &amp; latihan</h4><p>Motor 2 kutub 50 Hz (n_s = 3000 RPM) bekerja pada 2979 RPM (f_1 = 49,65 Hz, 2x = 99,30 Hz). Selisih terhadap puncak elektrikal 2×f_L = 100,0 Hz hanya 0,70 Hz, dengan frekuensi lewat kutub F_p = s·2·f_L = 0,70 Hz. Latihan: Hitung n_s untuk motor 6 kutub pada sistem 50 Hz (kunci: 1000 RPM).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis persamaan kerja dan asumsi pemakaiannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; IEEE Std 112.</p>
</details>
<details>
<summary><h3>F. Getaran Elektrikal Motor dan Cara Membedakannya dengan Getaran Mekanis Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan prosedur hitung langkah demi langkah untuk diagnosis getaran elektrikal motor dan cara membedakannya dengan getaran mekanis sekilas secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama prosedur hitung langkah demi langkah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_L (Hz) frekuensi jala listrik (50 Hz di Indonesia); p jumlah kutub motor; n_s = 120·f_L / p (RPM) putaran sinkron; f_slip = s·f_L·2/p (Hz); RBPF = R·f_1 frekuensi lewat batang rotor.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada motor 4 kutub 50 Hz (n_s = 1500 RPM), putaran aktual n ≈ 1480–1490 RPM sehingga 2x RPM = 49,3–49,7 Hz sementara 2×f_L = 100,0 Hz (sistem 2 kutub: 2x RPM ≈ 99,3 Hz sangat dekat dengan 100 Hz). Ciri khas elektrikal: puncak hilang seketika saat daya diputus.</p>
<h4>Contoh &amp; latihan</h4><p>Motor 2 kutub 50 Hz (n_s = 3000 RPM) bekerja pada 2980 RPM (f_1 = 49,67 Hz, 2x = 99,33 Hz). Selisih terhadap puncak elektrikal 2×f_L = 100,0 Hz hanya 0,67 Hz, dengan frekuensi lewat kutub F_p = s·2·f_L = 0,67 Hz. Latihan: Hitung n_s untuk motor 6 kutub pada sistem 50 Hz (kunci: 1000 RPM).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis prosedur hitung langkah demi langkah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (F).</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; IEEE Std 112.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun standar pelaporan diagnosis getaran yang ringkas, objektif, dan dapat ditindaklanjuti: temuan spektrum, tingkat keyakinan teknis, estimasi risiko jangka pendek, dan rekomendasi pemeriksaan lanjutan.</p>
<details>
<summary><h3>A. Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan notasi, simbol, dan satuannya untuk diagnosis pelaporan diagnosis: temuan, keyakinan, dan rekomendasi pemeriksaan lanjutan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama notasi, simbol, dan satuannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_rms (mm/s) nilai keparahan terukur; Δv (%) persentase perubahan dari baseline; skala keyakinan diagnosis (Tinggi > 80%, Sedang 50–80%, Rendah < 50%).</p>
<h4>Rumus &amp; prosedur</h4><p>Persentase kenaikan tren Δv% = [(v_t - v_base) / v_base] × 100%. Setiap laporan wajib menyertakan tanggal, titik ukur (H/V/A), satuan, putaran aktual (RPM), beban operasi, dan bukti fasa atau spektrum pendukung.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan pompa P-101 mencatat v_base = 1,4 mm/s RMS dan v_t = 3,1 mm/s RMS (kenaikan 121,4%, atau +6,9 dB). Pola dominan 2x aksial dengan Δφ_ax = 175° menghasilkan tingkat keyakinan Tinggi (misalignment sudut) dan rekomendasi pengecekan laser alignment dalam 14 hari. Latihan: Jika v_base = 2,0 mm/s naik menjadi 5,0 mm/s, berapa persen kenaikan dan nilai dB-nya? (kunci: 150,0% atau +7,96 dB).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis notasi, simbol, dan satuannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> ISO 13373-5:2020; ISO 18436-2.</p>
</details>
<details>
<summary><h3>B. Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan kerja dan asumsi pemakaiannya untuk diagnosis pelaporan diagnosis: temuan, keyakinan, dan rekomendasi pemeriksaan lanjutan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama persamaan kerja dan asumsi pemakaiannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_rms (mm/s) nilai keparahan terukur; Δv (%) persentase perubahan dari baseline; skala keyakinan diagnosis (Tinggi > 80%, Sedang 50–80%, Rendah < 50%).</p>
<h4>Rumus &amp; prosedur</h4><p>Persentase kenaikan tren Δv% = [(v_t - v_base) / v_base] × 100%. Setiap laporan wajib menyertakan tanggal, titik ukur (H/V/A), satuan, putaran aktual (RPM), beban operasi, dan bukti fasa atau spektrum pendukung.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan pompa P-101 mencatat v_base = 1,4 mm/s RMS dan v_t = 3,3 mm/s RMS (kenaikan 135,7%, atau +7,4 dB). Pola dominan 2x aksial dengan Δφ_ax = 175° menghasilkan tingkat keyakinan Tinggi (misalignment sudut) dan rekomendasi pengecekan laser alignment dalam 14 hari. Latihan: Jika v_base = 2,0 mm/s naik menjadi 5,0 mm/s, berapa persen kenaikan dan nilai dB-nya? (kunci: 150,0% atau +7,96 dB).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis persamaan kerja dan asumsi pemakaiannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> ISO 13373-5:2020; ISO 18436-2.</p>
</details>
<details>
<summary><h3>C. Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan prosedur hitung langkah demi langkah untuk diagnosis pelaporan diagnosis: temuan, keyakinan, dan rekomendasi pemeriksaan lanjutan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama prosedur hitung langkah demi langkah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_rms (mm/s) nilai keparahan terukur; Δv (%) persentase perubahan dari baseline; skala keyakinan diagnosis (Tinggi > 80%, Sedang 50–80%, Rendah < 50%).</p>
<h4>Rumus &amp; prosedur</h4><p>Persentase kenaikan tren Δv% = [(v_t - v_base) / v_base] × 100%. Setiap laporan wajib menyertakan tanggal, titik ukur (H/V/A), satuan, putaran aktual (RPM), beban operasi, dan bukti fasa atau spektrum pendukung.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan pompa P-101 mencatat v_base = 1,4 mm/s RMS dan v_t = 3,5 mm/s RMS (kenaikan 150,0%, atau +8,0 dB). Pola dominan 2x aksial dengan Δφ_ax = 175° menghasilkan tingkat keyakinan Tinggi (misalignment sudut) dan rekomendasi pengecekan laser alignment dalam 14 hari. Latihan: Jika v_base = 2,0 mm/s naik menjadi 5,0 mm/s, berapa persen kenaikan dan nilai dB-nya? (kunci: 150,0% atau +7,96 dB).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis prosedur hitung langkah demi langkah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> ISO 13373-5:2020; ISO 18436-2.</p>
</details>
<details>
<summary><h3>D. Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pembacaan tabel dan grafik standar untuk diagnosis pelaporan diagnosis: temuan, keyakinan, dan rekomendasi pemeriksaan lanjutan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pembacaan tabel dan grafik standar pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_rms (mm/s) nilai keparahan terukur; Δv (%) persentase perubahan dari baseline; skala keyakinan diagnosis (Tinggi > 80%, Sedang 50–80%, Rendah < 50%).</p>
<h4>Rumus &amp; prosedur</h4><p>Persentase kenaikan tren Δv% = [(v_t - v_base) / v_base] × 100%. Setiap laporan wajib menyertakan tanggal, titik ukur (H/V/A), satuan, putaran aktual (RPM), beban operasi, dan bukti fasa atau spektrum pendukung.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan pompa P-101 mencatat v_base = 1,4 mm/s RMS dan v_t = 3,7 mm/s RMS (kenaikan 164,3%, atau +8,4 dB). Pola dominan 2x aksial dengan Δφ_ax = 175° menghasilkan tingkat keyakinan Tinggi (misalignment sudut) dan rekomendasi pengecekan laser alignment dalam 14 hari. Latihan: Jika v_base = 2,0 mm/s naik menjadi 5,0 mm/s, berapa persen kenaikan dan nilai dB-nya? (kunci: 150,0% atau +7,96 dB).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pembacaan tabel dan grafik standar; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> ISO 13373-5:2020; ISO 18436-2.</p>
</details>
<details>
<summary><h3>E. Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kriteria batas aman dan faktor keamanannya untuk diagnosis pelaporan diagnosis: temuan, keyakinan, dan rekomendasi pemeriksaan lanjutan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kriteria batas aman dan faktor keamanannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_rms (mm/s) nilai keparahan terukur; Δv (%) persentase perubahan dari baseline; skala keyakinan diagnosis (Tinggi > 80%, Sedang 50–80%, Rendah < 50%).</p>
<h4>Rumus &amp; prosedur</h4><p>Persentase kenaikan tren Δv% = [(v_t - v_base) / v_base] × 100%. Setiap laporan wajib menyertakan tanggal, titik ukur (H/V/A), satuan, putaran aktual (RPM), beban operasi, dan bukti fasa atau spektrum pendukung.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan pompa P-101 mencatat v_base = 1,4 mm/s RMS dan v_t = 3,9 mm/s RMS (kenaikan 178,6%, atau +8,9 dB). Pola dominan 2x aksial dengan Δφ_ax = 175° menghasilkan tingkat keyakinan Tinggi (misalignment sudut) dan rekomendasi pengecekan laser alignment dalam 14 hari. Latihan: Jika v_base = 2,0 mm/s naik menjadi 5,0 mm/s, berapa persen kenaikan dan nilai dB-nya? (kunci: 150,0% atau +7,96 dB).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kriteria batas aman dan faktor keamanannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> ISO 13373-5:2020; ISO 18436-2.</p>
</details>
<details>
<summary><h3>F. Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan mode gagal yang harus dicegah untuk diagnosis pelaporan diagnosis: temuan, keyakinan, dan rekomendasi pemeriksaan lanjutan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama mode gagal yang harus dicegah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_rms (mm/s) nilai keparahan terukur; Δv (%) persentase perubahan dari baseline; skala keyakinan diagnosis (Tinggi > 80%, Sedang 50–80%, Rendah < 50%).</p>
<h4>Rumus &amp; prosedur</h4><p>Persentase kenaikan tren Δv% = [(v_t - v_base) / v_base] × 100%. Setiap laporan wajib menyertakan tanggal, titik ukur (H/V/A), satuan, putaran aktual (RPM), beban operasi, dan bukti fasa atau spektrum pendukung.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan pompa P-101 mencatat v_base = 1,4 mm/s RMS dan v_t = 4,1 mm/s RMS (kenaikan 192,9%, atau +9,3 dB). Pola dominan 2x aksial dengan Δφ_ax = 175° menghasilkan tingkat keyakinan Tinggi (misalignment sudut) dan rekomendasi pengecekan laser alignment dalam 14 hari. Latihan: Jika v_base = 2,0 mm/s naik menjadi 5,0 mm/s, berapa persen kenaikan dan nilai dB-nya? (kunci: 150,0% atau +7,96 dB).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis mode gagal yang harus dicegah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (F).</p>
<p><strong>Sumber:</strong> ISO 13373-5:2020; ISO 18436-2.</p>
</details>
<details>
<summary><h3>G. Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemilihan komponen dari katalog pabrikan untuk diagnosis pelaporan diagnosis: temuan, keyakinan, dan rekomendasi pemeriksaan lanjutan secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemilihan komponen dari katalog pabrikan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v_rms (mm/s) nilai keparahan terukur; Δv (%) persentase perubahan dari baseline; skala keyakinan diagnosis (Tinggi > 80%, Sedang 50–80%, Rendah < 50%).</p>
<h4>Rumus &amp; prosedur</h4><p>Persentase kenaikan tren Δv% = [(v_t - v_base) / v_base] × 100%. Setiap laporan wajib menyertakan tanggal, titik ukur (H/V/A), satuan, putaran aktual (RPM), beban operasi, dan bukti fasa atau spektrum pendukung.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan pompa P-101 mencatat v_base = 1,4 mm/s RMS dan v_t = 4,3 mm/s RMS (kenaikan 207,1%, atau +9,7 dB). Pola dominan 2x aksial dengan Δφ_ax = 175° menghasilkan tingkat keyakinan Tinggi (misalignment sudut) dan rekomendasi pengecekan laser alignment dalam 14 hari. Latihan: Jika v_base = 2,0 mm/s naik menjadi 5,0 mm/s, berapa persen kenaikan dan nilai dB-nya? (kunci: 150,0% atau +7,96 dB).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemilihan komponen dari katalog pabrikan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (G).</p>
<p><strong>Sumber:</strong> ISO 13373-5:2020; ISO 18436-2.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Urutan Pemeriksaan dari Sensor sampai Keputusan Bongkar Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengurutkan alur pemeriksaan lapangan dari pemasangan sensor, validasi sinyal mentah, hingga keputusan bongkar mesin. Urutan disiplin ini mencegah artefak pemasangan magnet atau kabel longgar disalahartikan sebagai kerusakan rotor.</p>
<details>
<summary><h3>A. Urutan Pemeriksaan dari Sensor sampai Keputusan Bongkar Mesin: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pembacaan tabel dan grafik standar untuk diagnosis urutan pemeriksaan dari sensor sampai keputusan bongkar mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pembacaan tabel dan grafik standar pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_res,mount (Hz) frekuensi resonansi pemasangan sensor; S (mV/g) sensitivitas akselerometer; ω_min frekuensi bawah respons linear sensor.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan aman rentang ukur: f_max ≤ f_res,mount / 3. Dudukan stud permanen memberi f_res,mount tertinggi (10–30 kHz), magnet dua kutub menengah (1–3 kHz), sedangkan probe genggam hanya cocok untuk < 1 kHz.</p>
<h4>Contoh &amp; latihan</h4><p>Akselerometer IEPE dengan sensitivitas 100 mV/g dipasang memakai magnet standar yang memiliki f_res,mount ≈ 2400 Hz. Rentang frekuensi linear yang direkomendasikan adalah f_max ≤ 800 Hz; jika membutuhkan pemantauan bantalan hingga 5000 Hz, wajib beralih ke dudukan stud permanen. Latihan: Sensor 100 mV/g membaca tegangan puncak 0,45 V; berapa percepatan getaran dalam g? (kunci: 4,5 g).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pembacaan tabel dan grafik standar; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> ISO 13373-1:2002; ISO 13373-2:2016.</p>
</details>
<details>
<summary><h3>B. Urutan Pemeriksaan dari Sensor sampai Keputusan Bongkar Mesin: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kriteria batas aman dan faktor keamanannya untuk diagnosis urutan pemeriksaan dari sensor sampai keputusan bongkar mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kriteria batas aman dan faktor keamanannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_res,mount (Hz) frekuensi resonansi pemasangan sensor; S (mV/g) sensitivitas akselerometer; ω_min frekuensi bawah respons linear sensor.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan aman rentang ukur: f_max ≤ f_res,mount / 3. Dudukan stud permanen memberi f_res,mount tertinggi (10–30 kHz), magnet dua kutub menengah (1–3 kHz), sedangkan probe genggam hanya cocok untuk < 1 kHz.</p>
<h4>Contoh &amp; latihan</h4><p>Akselerometer IEPE dengan sensitivitas 100 mV/g dipasang memakai magnet standar yang memiliki f_res,mount ≈ 2500 Hz. Rentang frekuensi linear yang direkomendasikan adalah f_max ≤ 833 Hz; jika membutuhkan pemantauan bantalan hingga 5000 Hz, wajib beralih ke dudukan stud permanen. Latihan: Sensor 100 mV/g membaca tegangan puncak 0,45 V; berapa percepatan getaran dalam g? (kunci: 4,5 g).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kriteria batas aman dan faktor keamanannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> ISO 13373-1:2002; ISO 13373-2:2016.</p>
</details>
<details>
<summary><h3>C. Urutan Pemeriksaan dari Sensor sampai Keputusan Bongkar Mesin: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan mode gagal yang harus dicegah untuk diagnosis urutan pemeriksaan dari sensor sampai keputusan bongkar mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama mode gagal yang harus dicegah pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_res,mount (Hz) frekuensi resonansi pemasangan sensor; S (mV/g) sensitivitas akselerometer; ω_min frekuensi bawah respons linear sensor.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan aman rentang ukur: f_max ≤ f_res,mount / 3. Dudukan stud permanen memberi f_res,mount tertinggi (10–30 kHz), magnet dua kutub menengah (1–3 kHz), sedangkan probe genggam hanya cocok untuk < 1 kHz.</p>
<h4>Contoh &amp; latihan</h4><p>Akselerometer IEPE dengan sensitivitas 100 mV/g dipasang memakai magnet standar yang memiliki f_res,mount ≈ 2600 Hz. Rentang frekuensi linear yang direkomendasikan adalah f_max ≤ 867 Hz; jika membutuhkan pemantauan bantalan hingga 5000 Hz, wajib beralih ke dudukan stud permanen. Latihan: Sensor 100 mV/g membaca tegangan puncak 0,45 V; berapa percepatan getaran dalam g? (kunci: 4,5 g).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis mode gagal yang harus dicegah; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> ISO 13373-1:2002; ISO 13373-2:2016.</p>
</details>
<details>
<summary><h3>D. Urutan Pemeriksaan dari Sensor sampai Keputusan Bongkar Mesin: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemilihan komponen dari katalog pabrikan untuk diagnosis urutan pemeriksaan dari sensor sampai keputusan bongkar mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemilihan komponen dari katalog pabrikan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_res,mount (Hz) frekuensi resonansi pemasangan sensor; S (mV/g) sensitivitas akselerometer; ω_min frekuensi bawah respons linear sensor.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan aman rentang ukur: f_max ≤ f_res,mount / 3. Dudukan stud permanen memberi f_res,mount tertinggi (10–30 kHz), magnet dua kutub menengah (1–3 kHz), sedangkan probe genggam hanya cocok untuk < 1 kHz.</p>
<h4>Contoh &amp; latihan</h4><p>Akselerometer IEPE dengan sensitivitas 100 mV/g dipasang memakai magnet standar yang memiliki f_res,mount ≈ 2700 Hz. Rentang frekuensi linear yang direkomendasikan adalah f_max ≤ 900 Hz; jika membutuhkan pemantauan bantalan hingga 5000 Hz, wajib beralih ke dudukan stud permanen. Latihan: Sensor 100 mV/g membaca tegangan puncak 0,45 V; berapa percepatan getaran dalam g? (kunci: 4,5 g).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemilihan komponen dari katalog pabrikan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> ISO 13373-1:2002; ISO 13373-2:2016.</p>
</details>
<details>
<summary><h3>E. Urutan Pemeriksaan dari Sensor sampai Keputusan Bongkar Mesin: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemeriksaan silang terhadap hitungan tangan untuk diagnosis urutan pemeriksaan dari sensor sampai keputusan bongkar mesin secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemeriksaan silang terhadap hitungan tangan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_res,mount (Hz) frekuensi resonansi pemasangan sensor; S (mV/g) sensitivitas akselerometer; ω_min frekuensi bawah respons linear sensor.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan aman rentang ukur: f_max ≤ f_res,mount / 3. Dudukan stud permanen memberi f_res,mount tertinggi (10–30 kHz), magnet dua kutub menengah (1–3 kHz), sedangkan probe genggam hanya cocok untuk < 1 kHz.</p>
<h4>Contoh &amp; latihan</h4><p>Akselerometer IEPE dengan sensitivitas 100 mV/g dipasang memakai magnet standar yang memiliki f_res,mount ≈ 2800 Hz. Rentang frekuensi linear yang direkomendasikan adalah f_max ≤ 933 Hz; jika membutuhkan pemantauan bantalan hingga 5000 Hz, wajib beralih ke dudukan stud permanen. Latihan: Sensor 100 mV/g membaca tegangan puncak 0,45 V; berapa percepatan getaran dalam g? (kunci: 4,5 g).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemeriksaan silang terhadap hitungan tangan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> ISO 13373-1:2002; ISO 13373-2:2016.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Etika Diagnosis: Kapan Harus Menghentikan Mesin dan Kapan Cukup Memantau</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menekankan etika profesional seorang analis diagnosis getaran: keberanian merekomendasikan penghentian darurat ketika keselamatan terancam, sekaligus kedisiplinan menahan perintah bongkar yang tidak didukung bukti spektrum.</p>
<details>
<summary><h3>A. Etika Diagnosis: Kapan Harus Menghentikan Mesin dan Kapan Cukup Memantau: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemilihan komponen dari katalog pabrikan untuk diagnosis etika diagnosis: kapan harus menghentikan mesin dan kapan cukup memantau secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemilihan komponen dari katalog pabrikan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas trip/Zona D (mm/s RMS); margin terhadap batas trip M_trip = (v_trip - v_t) / v_trip × 100%; interval pantau ulang Δt_mon (jam/hari).</p>
<h4>Rumus &amp; prosedur</h4><p>Bila v_t ≥ v_trip (mis. > 7,1 mm/s pada fondasi kaku atau > 11,0 mm/s batas bahaya ekstrem) atau laju kenaikan berlipat ganda dalam hitungan hari, rekomendasi penghentian terencana/darurat wajib disampaikan tertulis.</p>
<h4>Contoh &amp; latihan</h4><p>Kompresor kritis dengan batas trip v_trip = 7,1 mm/s RMS mencatat v_t = 5,6 mm/s RMS setelah naik dari 3,8 mm/s dalam 7 hari (laju 0,26 mm/s per hari). Margin tersisa ke v_trip tinggal 21,1% dan proyeksi menembus trip dalam ~5,8 hari. Latihan: Hitung margin ke trip jika v_t = 6,39 mm/s pada batas v_trip = 7,1 mm/s (kunci: 10,0%).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemilihan komponen dari katalog pabrikan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (A).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 18436-2.</p>
</details>
<details>
<summary><h3>B. Etika Diagnosis: Kapan Harus Menghentikan Mesin dan Kapan Cukup Memantau: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemeriksaan silang terhadap hitungan tangan untuk diagnosis etika diagnosis: kapan harus menghentikan mesin dan kapan cukup memantau secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama pemeriksaan silang terhadap hitungan tangan pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas trip/Zona D (mm/s RMS); margin terhadap batas trip M_trip = (v_trip - v_t) / v_trip × 100%; interval pantau ulang Δt_mon (jam/hari).</p>
<h4>Rumus &amp; prosedur</h4><p>Bila v_t ≥ v_trip (mis. > 7,1 mm/s pada fondasi kaku atau > 11,0 mm/s batas bahaya ekstrem) atau laju kenaikan berlipat ganda dalam hitungan hari, rekomendasi penghentian terencana/darurat wajib disampaikan tertulis.</p>
<h4>Contoh &amp; latihan</h4><p>Kompresor kritis dengan batas trip v_trip = 7,1 mm/s RMS mencatat v_t = 5,8 mm/s RMS setelah naik dari 3,8 mm/s dalam 7 hari (laju 0,29 mm/s per hari). Margin tersisa ke v_trip tinggal 18,3% dan proyeksi menembus trip dalam ~4,5 hari. Latihan: Hitung margin ke trip jika v_t = 6,39 mm/s pada batas v_trip = 7,1 mm/s (kunci: 10,0%).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis pemeriksaan silang terhadap hitungan tangan; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (B).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 18436-2.</p>
</details>
<details>
<summary><h3>C. Etika Diagnosis: Kapan Harus Menghentikan Mesin dan Kapan Cukup Memantau: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kesalahan penerapan yang lazim terjadi di bengkel untuk diagnosis etika diagnosis: kapan harus menghentikan mesin dan kapan cukup memantau secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama kesalahan penerapan yang lazim terjadi di bengkel pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas trip/Zona D (mm/s RMS); margin terhadap batas trip M_trip = (v_trip - v_t) / v_trip × 100%; interval pantau ulang Δt_mon (jam/hari).</p>
<h4>Rumus &amp; prosedur</h4><p>Bila v_t ≥ v_trip (mis. > 7,1 mm/s pada fondasi kaku atau > 11,0 mm/s batas bahaya ekstrem) atau laju kenaikan berlipat ganda dalam hitungan hari, rekomendasi penghentian terencana/darurat wajib disampaikan tertulis.</p>
<h4>Contoh &amp; latihan</h4><p>Kompresor kritis dengan batas trip v_trip = 7,1 mm/s RMS mencatat v_t = 6,0 mm/s RMS setelah naik dari 3,8 mm/s dalam 7 hari (laju 0,31 mm/s per hari). Margin tersisa ke v_trip tinggal 15,5% dan proyeksi menembus trip dalam ~3,5 hari. Latihan: Hitung margin ke trip jika v_t = 6,39 mm/s pada batas v_trip = 7,1 mm/s (kunci: 10,0%).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kesalahan penerapan yang lazim terjadi di bengkel; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (C).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 18436-2.</p>
</details>
<details>
<summary><h3>D. Etika Diagnosis: Kapan Harus Menghentikan Mesin dan Kapan Cukup Memantau: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan keputusan desain akhir dan alasan teknisnya untuk diagnosis etika diagnosis: kapan harus menghentikan mesin dan kapan cukup memantau secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama keputusan desain akhir dan alasan teknisnya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas trip/Zona D (mm/s RMS); margin terhadap batas trip M_trip = (v_trip - v_t) / v_trip × 100%; interval pantau ulang Δt_mon (jam/hari).</p>
<h4>Rumus &amp; prosedur</h4><p>Bila v_t ≥ v_trip (mis. > 7,1 mm/s pada fondasi kaku atau > 11,0 mm/s batas bahaya ekstrem) atau laju kenaikan berlipat ganda dalam hitungan hari, rekomendasi penghentian terencana/darurat wajib disampaikan tertulis.</p>
<h4>Contoh &amp; latihan</h4><p>Kompresor kritis dengan batas trip v_trip = 7,1 mm/s RMS mencatat v_t = 6,2 mm/s RMS setelah naik dari 3,8 mm/s dalam 7 hari (laju 0,34 mm/s per hari). Margin tersisa ke v_trip tinggal 12,7% dan proyeksi menembus trip dalam ~2,6 hari. Latihan: Hitung margin ke trip jika v_t = 6,39 mm/s pada batas v_trip = 7,1 mm/s (kunci: 10,0%).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis keputusan desain akhir dan alasan teknisnya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (D).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 18436-2.</p>
</details>
<details>
<summary><h3>E. Etika Diagnosis: Kapan Harus Menghentikan Mesin dan Kapan Cukup Memantau: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan notasi, simbol, dan satuannya untuk diagnosis etika diagnosis: kapan harus menghentikan mesin dan kapan cukup memantau secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama notasi, simbol, dan satuannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas trip/Zona D (mm/s RMS); margin terhadap batas trip M_trip = (v_trip - v_t) / v_trip × 100%; interval pantau ulang Δt_mon (jam/hari).</p>
<h4>Rumus &amp; prosedur</h4><p>Bila v_t ≥ v_trip (mis. > 7,1 mm/s pada fondasi kaku atau > 11,0 mm/s batas bahaya ekstrem) atau laju kenaikan berlipat ganda dalam hitungan hari, rekomendasi penghentian terencana/darurat wajib disampaikan tertulis.</p>
<h4>Contoh &amp; latihan</h4><p>Kompresor kritis dengan batas trip v_trip = 7,1 mm/s RMS mencatat v_t = 6,4 mm/s RMS setelah naik dari 3,8 mm/s dalam 7 hari (laju 0,37 mm/s per hari). Margin tersisa ke v_trip tinggal 9,9% dan proyeksi menembus trip dalam ~1,9 hari. Latihan: Hitung margin ke trip jika v_t = 6,39 mm/s pada batas v_trip = 7,1 mm/s (kunci: 10,0%).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis notasi, simbol, dan satuannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (E).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 18436-2.</p>
</details>
<details>
<summary><h3>F. Etika Diagnosis: Kapan Harus Menghentikan Mesin dan Kapan Cukup Memantau: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan kerja dan asumsi pemakaiannya untuk diagnosis etika diagnosis: kapan harus menghentikan mesin dan kapan cukup memantau secara terukur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri utama persamaan kerja dan asumsi pemakaiannya pada spektrum dan data operasi.</li><li>Parameter kunci, satuan SI, dan validasi pembacaan.</li><li>Verifikasi silang guna mencegah salah diagnosis di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas trip/Zona D (mm/s RMS); margin terhadap batas trip M_trip = (v_trip - v_t) / v_trip × 100%; interval pantau ulang Δt_mon (jam/hari).</p>
<h4>Rumus &amp; prosedur</h4><p>Bila v_t ≥ v_trip (mis. > 7,1 mm/s pada fondasi kaku atau > 11,0 mm/s batas bahaya ekstrem) atau laju kenaikan berlipat ganda dalam hitungan hari, rekomendasi penghentian terencana/darurat wajib disampaikan tertulis.</p>
<h4>Contoh &amp; latihan</h4><p>Kompresor kritis dengan batas trip v_trip = 7,1 mm/s RMS mencatat v_t = 6,6 mm/s RMS setelah naik dari 3,8 mm/s dalam 7 hari (laju 0,40 mm/s per hari). Margin tersisa ke v_trip tinggal 7,0% dan proyeksi menembus trip dalam ~1,2 hari. Latihan: Hitung margin ke trip jika v_t = 6,39 mm/s pada batas v_trip = 7,1 mm/s (kunci: 10,0%).</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis persamaan kerja dan asumsi pemakaiannya; tidak membahas program PdM, FMEA, atau desain ulang.</p>
<h4>Keterkaitan</h4><p>Merujuk dasar Buku 27; menopang Bab 13 dan 16 (F).</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 18436-2.</p>
</details>
</details>