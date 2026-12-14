<h1>Studi Kasus Fotometri: Membaca Kurva Cahaya Gerhana</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> Studi integrasi: akuisisi fotometri bintang gerhana, kalibrasi bad pixel, koreksi atmosfer, fit kurva gerhana; perhitungan kedalaman dan durasi; hubungannya dengan bintang biner (rujuk Buku 07 (Astrofisika, Kosmologi, dan Relativitas)); ringkasan cabang observasional. TIDAK membahas teori biner gerhana (milik Buku 07 (Astrofisika, Kosmologi, dan Relativitas)), tidak membahas detektor dan kalibrasi dasar (milik Buku 11 (Astrofisika, Kosmologi, dan Relativitas))</p>

<details>
<summary><h2>Bab 1: Peta Studi Kasus Integrasi: Dari Akuisisi Bintang Gerhana ke Parameter Kurva Cahaya</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka memetakan arsitektur studi kasus integrasi pada bintang biner gerhana, mulai dari akuisisi citra deret waktu, kalibrasi khusus deret panjang, koreksi atmosfer, hingga pembacaan parameter kurva cahaya serta garis demarkasi terhadap Buku 07 dan Buku 11.</p>

<details>
<summary><h3>A. Anatomi Studi Kasus Bintang Gerhana dalam Alur Observasional</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memetakan alur kerja terpadu dari akuisisi FITS hingga pembacaan parameter kurva cahaya gerhana.</p>
<h4>Poin bahasan</h4><ul><li>Peran bintang gerhana sebagai laboratorium ukur fisis bintang</li><li>Tahapan integrasi: akuisisi, reduksi, koreksi waktu/atmosfer, dan fit kurva</li><li>Keluaran akhir studi kasus: waktu minimum, kedalaman, durasi, dan geometri awal</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kurva cahaya gerhana adalah deret waktu kecerahan relatif F(t) atau &Delta;m(t) sistem biner saat komponen-komponennya saling melintas. Studi kasus ini memadukan seluruh teknik reduksi citra (Buku 15) untuk satu target dinamis.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio fluks ternormalisasi memenuhi F_norm(t) = [F_target(t) / F_ref(t)] / F_0, dengan F_ref(t) &gt; 0 adalah fluks bintang pembanding stabil dan F_0 (&gt; 0) adalah rasio fluks target terhadap pembanding di luar gerhana.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah sesi pengamatan 4 jam merekam 120 bingkai pada sistem gerhana. Di luar gerhana, fluks target 40.000 ADU dan pembanding 80.000 ADU (rasio F_0 = 0,500). Di dasar gerhana primer, fluks target turun menjadi 20.000 ADU sementara pembanding tetap 80.000 ADU, sehingga F_norm = 0,250 / 0,500 = 0,500 (penurunan 50% atau &Delta;m = +0,753 mag).</p><ul><li><strong>Latihan meniru:</strong> Hitung F_norm dan &Delta;m jika fluks target di luar gerhana 30.000 ADU (pembanding 60.000 ADU) lalu di dasar gerhana menjadi 18.000 ADU (pembanding 60.000 ADU).</li><li><strong>Latihan mengubah:</strong> Jelaskan apa yang terjadi jika pada bingkai di dasar gerhana, awan tipis menurunkan fluks kedua bintang sebesar 25% secara bersamaan.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas kerangka kerja studi kasus observasional, bukan penurunan hukum Kepler atau teori evolusi bintang biner (milik Buku 07).</p>
<h4>Keterkaitan</h4><p>Peta alur ini menjadi panduan sebelum mengelompokkan jenis kurva cahaya gerhana secara morfologis pada subbab 1B.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 1 & 7; Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 1.</p>
</details>

<details>
<summary><h3>B. Morfologi Kurva Cahaya Gerhana: Tipe EA (Algol), EB (Beta Lyrae), dan EW (W UMa)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengidentifikasi tipe morfologi kurva cahaya gerhana (EA, EB, EW) langsung dari bentuk garis dasar di luar gerhana dan perbandingan kedalaman minima.</p>
<h4>Poin bahasan</h4><ul><li>Tipe EA (Algol): garis dasar datar, awal dan akhir gerhana jelas</li><li>Tipe EB (Beta Lyrae): variasi kontinu di luar gerhana dan kedalaman primer-sekunder berbeda jauh</li><li>Tipe EW (W UMa): variasi sinusoidal kontinu dengan kedalaman primer-sekunder hampir sama</li></ul>
<h4>Definisi &amp; notasi</h4><p>Klasifikasi fotometrik GCVS membagi bintang gerhana menjadi tiga kelas morfologi berdasarkan bentuk kurva di luar gerhana. Perbedaan ini menentukan strategi pemilihan titik dasar (baseline) saat normalisasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemilihan durasi pantau baseline: untuk tipe EA (P &gt; 1 hari), cukup rekam gerhana +-0,10 fase ditambah 30 menit segmen kuadratur; untuk tipe EB/EW, rencanakan liputan satu siklus orbit penuh agar bentuk sinusoidal dasar terekam utuh.</p>
<h4>Contoh &amp; latihan</h4><p>Target biner tipe EA berperiode P = 2,50 hari dengan lebar gerhana total 0,14 hari cukup dipantau selama 4,5 jam (0,1875 hari, mencakup gerhana plus bahu datar kiri-kanan), sedangkan sistem kontak tipe EW berperiode P = 0,36 hari dipantau penuh 8,6 jam dalam satu malam agar seluruh puncak dan lembah kurva tertutup.</p><ul><li><strong>Latihan meniru:</strong> Tentukan kelas kurva (EA/EB/EW) dan strategi durasi pantau baseline untuk sistem berperiode P = 0,65 hari yang kecerahannya di luar gerhana berubah +0,18 mag secara kontinu, dengan &Delta;m_1 = 0,85 mag dan &Delta;m_2 = 0,25 mag.</li><li><strong>Latihan mengubah:</strong> Jelaskan mengapa metode normalisasi garis dasar memakai median piksel di luar gerhana berhasil untuk tipe EA tetapi gagal pada tipe EW.</li></ul>
<h4>Batas Cakupan</h4><p>Fokus pada pengenalan morfologi kurva untuk strategi pengolahan data fotometri, bukan fisika transfer massa lobus Roche (milik Buku 07).</p>
<h4>Keterkaitan</h4><p>Identifikasi tipe EA/EB/EW di sini menentukan bagaimana jadwal pengamatan dan durasi garis dasar dirancang di Bab 2.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7; Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>C. Komponen Sinyal vs Gangguan dalam Deret Waktu Fotometri</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memisahkan sinyal gerhana intrinsik dari efek atmosfer (ekstingsi, sintilasi), drift instrumen, dan variasi bintang pembanding dalam deret waktu.</p>
<h4>Poin bahasan</h4><ul><li>Sinyal target: gerhana primer, sekunder, efek kedekatan, dan bintik bintang</li><li>Gangguan sistematis: perubahan airmass, gradien langit, dan piksel cacat</li><li>Derau acak: foton Poisson, derau baca, dan sintilasi atmosfer</li></ul>
<h4>Definisi &amp; notasi</h4><p>Data mentah deret waktu mengandung superposisi sinyal astrofisika dan artefak observasi. Tugas studi kasus adalah menyingkirkan komponen non-astrofisika tanpa merusak profil gerhana.</p>
<h4>Rumus &amp; prosedur</h4><p>Magnitudo terukur memenuhi m_obs(t) = m_intrinsik(t) + k' &times; X(t) + &delta;m_inst(t) + &epsilon;(t), dengan X(t) &ge; 1 adalah airmass dan &epsilon;(t) derau acak.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah pengamatan gerhana selama 3 jam mengalami perubahan airmass dari X = 1,10 ke X = 2,10 (&Delta;X = +1,00) dengan koefisien ekstingsi k' = 0,18 mag/airmass. Tanpa koreksi atmosfer, target tampak meredup +0,18 mag secara artifisial di akhir sesi, yang dapat disalahartikan sebagai sayap gerhana lebar.</p><ul><li><strong>Latihan meniru:</strong> Hitung pergeseran magnitudo semu jika airmass turun dari X = 2,20 ke X = 1,20 pada filter B dengan k' = 0,28 mag/airmass.</li><li><strong>Latihan mengubah:</strong> Bedakan dampak kesalahan koreksi airmass (tren lambat) dari dampak piksel panas (lonjakan tajam sesaat) pada kurva cahaya.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas dekomposisi sinyal dalam reduksi data fotometri, tanpa memodelkan spektrum daya derau merah secara statistik murni.</p>
<h4>Keterkaitan</h4><p>Pemahaman komponen gangguan ini mendasari teknik kalibrasi bad pixel (Bab 4) dan detrending atmosfer (Bab 6).</p>
<p><strong>Sumber:</strong> Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5; Romanishin, W. (2006), Intro. Astronomical Photometry Using CCDs, Bab 7.</p>
</details>

<details>
<summary><h3>D. Spesifikasi Kualitas Data Minimal untuk Studi Gerhana Presisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menetapkan syarat batas kualitas fotometri (presisi milimagnitudo, resolusi waktu, dan cakupan fase) sesuai tujuan pengukuran gerhana.</p>
<h4>Poin bahasan</h4><ul><li>Hubungan presisi fotometri per titik (&sigma;_m) dengan kedalaman gerhana &Delta;m</li><li>Resolusi waktu (cadence) minimum untuk menangkap titik kontak t_1..t_4</li><li>Pentingnya segmen garis dasar pra-ingress dan pasca-egress</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gerhana dengan kedalaman &Delta;m = 0,02 mag menuntut derau jauh lebih ketat dibanding gerhana dalam 1,5 mag. Selain itu, waktu paparan yang terlalu lama akan mengaburkan belokan tajam titik kontak.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio Deteksi Kedalaman: SNR_depth = &Delta;m / (&sigma;_m / sqrt(N_in)) &gt; 10 (dengan &sigma;_m &gt; 0, N_in &gt; 0 adalah jumlah titik di dasar gerhana), dan waktu paparan t_exp &lt; &tau; / 5 (&tau; = durasi ingress).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah gerhana memiliki kedalaman &Delta;m = 0,15 mag dan durasi ingress &tau; = 15 menit (900 s). Dengan paparan t_exp = 60 s (15 titik selama ingress) dan N_in = 30 titik di dasar gerhana berderau &sigma;_m = 0,010 mag per titik, maka SNR_depth = 0,15 / (0,010 / sqrt(30)) = 0,15 / 0,00183 = 82,2 (&gt;&gt; 10), dan t_exp = 60 s &lt; 900/5 = 180 s.</p><ul><li><strong>Latihan meniru:</strong> Hitung SNR_depth jika &Delta;m = 0,040 mag, &sigma;_m = 0,008 mag, dan terdapat N_in = 16 titik di dasar gerhana.</li><li><strong>Latihan mengubah:</strong> Jelaskan apa yang terjadi pada bentuk titik kontak t_1 dan t_2 jika paparan disetel ke t_exp = 600 s untuk ingress berdurasi 15 menit.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas kriteria kelayakan data observasi fotometri, bukan perancangan instrumen ruang angkasa.</p>
<h4>Keterkaitan</h4><p>Syarat presisi dan cadence ini langsung diterjemahkan ke perhitungan jadwal akuisisi di Bab 2.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2; Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5.</p>
</details>

<details>
<summary><h3>E. Garis Demarkasi Cakupan: Kaitan dengan Buku 07 dan Buku 11</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan ranah kerja studi kasus integrasi Buku 16 dari fisika detektor (Buku 11) dan teori astrofisika bintang biner (Buku 07).</p>
<h4>Poin bahasan</h4><ul><li>Asupan dari Buku 11: karakteristik sensor, gain, read noise, batas linearitas</li><li>Fokus Buku 16: akuisisi, reduksi, koreksi atmosfer, pengukuran kurva & fit dasar</li><li>Serah terima ke Buku 07: interpretasi evolusi massa, transfer massa, dan struktur interior</li></ul>
<h4>Definisi &amp; notasi</h4><p>Buku 16 berperan sebagai jembatan observasional: menerima perangkat kamera terkarakterisasi (Buku 11), memproses citra mentah menjadi kurva cahaya bersih, mengekstrak parameter geometris-fotometris (T_min, D, d, &Delta;m, r_1+r_2, i), lalu menyerahkan hasilnya ke teori bintang biner (Buku 07).</p>
<h4>Rumus &amp; prosedur</h4><p>Parameter geometris dasar yang diserahkan ke Buku 07 meliputi: periode P (&gt; 0), waktu minimum T_0, rasio jari-jari k = R_2/R_1 (&gt; 0), jumlah jari-jari fraksional (R_1 + R_2)/a, dan inklinasi i (dalam [0, 90] deg).</p>
<h4>Contoh &amp; latihan</h4><p>Dari kurva cahaya bersih, praktisi Buku 16 mengukur T_0 = 2461000,4521 BJD_TDB, P = 2,8673 hari, D = 0,143 hari (rasio fase D/P = 0,143 / 2,8673 = 0,0499), &Delta;m_1 = 1,25 mag, serta hasil fit awal (R_1+R_2)/a = 0,16 dan i = 86,2 deg. Buku 07 kemudian memadukan angka tersebut dengan kurva kecepatan radial untuk menurunkan massa sejati 3,2 M_sun dan 0,8 M_sun.</p><ul><li><strong>Latihan meniru:</strong> Kelompokkan lima besaran berikut ke ranah Buku 11, Buku 16, atau Buku 07: (a) kapasitas sumur penuh CCD, (b) waktu minimum Kwee-van Woerden, (c) laju transfer massa lobus Roche, (d) koreksi ekstingsi orde kedua, (e) titik kontak t_1..t_4.</li><li><strong>Latihan mengubah:</strong> Jelaskan mengapa praktisi Buku 16 tetap perlu memahami definisi inklinasi i dan rasio radius k meskipun penurunan fisika bintang biner ada di Buku 07.</li></ul>
<h4>Batas Cakupan</h4><p>Menetapkan batasan tegas Buku 16 agar seluruh 18 bab tetap fokus pada integrasi akuisisi hingga fit kurva cahaya.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dan memulai praktik langsung dari perencanaan akuisisi observasi gerhana pada Bab 2.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 1 & 7; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 9–10.</p>
</details>

</details>

<details>
<summary><h2>Bab 2: Perencanaan Akuisisi Fotometri Deret Waktu untuk Bintang Gerhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas persiapan praktis sebelum mengarahkan teleskop: menghitung jadwal gerhana dari efemeris, menentukan waktu paparan dan duty cycle optimal, menghindari saturasi, serta memilih filter dan medan bintang pembanding.</p>

<details>
<summary><h3>A. Prediksi Jendela Waktu Gerhana dari Efemeris T_0 dan Periode P</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung waktu prediksi gerhana primer dan sekunder beserta batas kontak t_1 dan t_4 dalam waktu lokal pengamatan.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan persamaan efemeris linier T_pred = T_0 + E &times; P</li><li>Penghitungan bilangan siklus bulat E untuk malam pengamatan tertentu</li><li>Penambahan margin waktu garis dasar pra-ingress dan pasca-egress</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk memotret gerhana secara utuh, pengamat menghitung epok siklus terdekat E dari tanggal pengamatan yang direncanakan. Pengamatan wajib dimulai sebelum kontak pertama (t_1) dan diakhiri sesudah kontak keempat (t_4) agar tingkat dasar di luar gerhana terekam.</p>
<h4>Rumus &amp; prosedur</h4><p>T_pred(E) = T_0 + E &times; P (dengan P &gt; 0 dan E bilangan bulat untuk gerhana primer, atau E + 0,5 untuk gerhana sekunder pada orbit lingkaran). Jendela pengamatan: [T_pred - 0,5 D - &Delta;t_pad, T_pred + 0,5 D + &Delta;t_pad].</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah sistem biner memiliki T_0 = 2460000,2500 JD, P = 1,5000 hari, dan durasi gerhana D = 4,0 jam (0,1667 hari). Untuk malam di sekitar JD = 2461200,5, jumlah siklus E = (2461200,5 - 2460000,25) / 1,5000 = 1200,25 / 1,5 = 800,17, dibulatkan ke E = 800. Maka T_pred = 2460000,2500 + 800 &times; 1,5000 = 2461200,2500 JD. Dengan D/2 = 2,0 jam dan bantalan &Delta;t_pad = 1,0 jam di tiap sisi, jendela pengamatan adalah 6,0 jam penuh.</p><ul><li><strong>Latihan meniru:</strong> Hitung T_pred dan jendela pengamatan (dalam JD) jika T_0 = 2460500,1000 JD, P = 2,4000 hari, D = 0,2000 hari, &Delta;t_pad = 0,0400 hari, untuk malam di sekitar JD = 2461220,0.</li><li><strong>Latihan mengubah:</strong> Tentukan bagaimana penentuan fase gerhana sekunder berubah jika orbit biner memiliki eksentrisitas e = 0,25 (bukan di fase 0,50).</li></ul>
<h4>Batas Cakupan</h4><p>Membahas perhitungan jadwal observasi fotometri gerhana, bukan mekanika benda langit tiga-benda.</p>
<h4>Keterkaitan</h4><p>Setelah jendela waktu diketahui, lama tiap paparan dan cadence ditentukan pada subbab 2B.</p>
<p><strong>Sumber:</strong> Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 3.</p>
</details>

<details>
<summary><h3>B. Penentuan Waktu Paparan, Cadence, dan Duty Cycle Pengamatan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung waktu paparan optimal yang menyeimbangkan SNR per titik, batas resolusi waktu titik kontak, dan efisiensi duty cycle terhadap waktu baca kamera.</p>
<h4>Poin bahasan</h4><ul><li>Rumus cadence = t_exp + t_readout dan duty cycle = t_exp / cadence</li><li>Menghindari efek smearing (pengaburan belokan kurva) pada t_exp panjang</li><li>Penggunaan binning atau ROI (Region of Interest) untuk mempercepat readout</li></ul>
<h4>Definisi &amp; notasi</h4><p>Setiap siklus bingkai memakan waktu paparan t_exp ditambah waktu henti kamera t_dead (readout, pengunduhan, filter). Jika t_exp terlalu singkat, duty cycle anjlok dan derau baca mendominasi; jika terlalu lama, profil gerhana terhaluskan.</p>
<h4>Rumus &amp; prosedur</h4><p>Duty cycle f_duty = t_exp / (t_exp + t_dead) (dengan t_exp &gt; 0, t_dead &ge; 0). Jumlah titik data per jam adalah N_hr = 3600 / (t_exp + t_dead).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah kamera memiliki waktu readout t_dead = 10 s. Jika pengamat memilih t_exp = 50 s, maka cadence = 60 s, f_duty = 50/60 = 83,3%, dan diperoleh N_hr = 60 titik/jam. Jika ia memperpendek t_exp menjadi 10 s tanpa ROI, f_duty merosot ke 10/20 = 50% (setengah malam terbuang untuk membaca sensor).</p><ul><li><strong>Latihan meniru:</strong> Hitung f_duty dan total bingkai dalam sesi 4,5 jam jika t_exp = 45 s dan t_dead = 5 s.</li><li><strong>Latihan mengubah:</strong> Hitung persentase kehilangan foton jika pengguna menyalakan dithering 15 detik di antara setiap 1 bingkai paparan 30 detik pada fotometri gerhana cepat.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas perencanaan cadence pengamatan fotometri, bukan protokol komunikasi USB kamera (milik Buku 11).</p>
<h4>Keterkaitan</h4><p>Waktu paparan juga dibatasi oleh batas saturasi bintang paling terang di medan yang dibahas pada subbab 2C.</p>
<p><strong>Sumber:</strong> Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 4–5; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 4 & 6.</p>
</details>

<details>
<summary><h3>C. Mengelola Rentang Dinamis: Saturasi di Luar Gerhana vs SNR di Dasar Gerhana</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung batas maksimum paparan agar bintang target di luar gerhana maupun bintang pembanding tidak jenuh, sambil memastikan SNR tetap tinggi di dasar gerhana dalam.</p>
<h4>Poin bahasan</h4><ul><li>Menghitung fluks puncak ADU di luar gerhana terhadap batas linearitas detektor</li><li>Dampak penurunan kecerahan 1–2 mag pada SNR di dasar gerhana</li><li>Teknik defocus ringan (controlled defocus) untuk bintang sangat terang</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bintang gerhana dalam bisa turun kecerahannya hingga 2 magnitudo (faktor 6,3 kali lebih redup). Paparan harus disetel berdasarkan kondisi paling terang (di luar gerhana) agar piksel pusat tidak menyentuh batas non-linearitas, lalu dicek kecukupan SNR saat fase terredup.</p>
<h4>Rumus &amp; prosedur</h4><p>Puncak piksel aman: I_peak,out &lt; 0,75 &times; ADU_max (memberi ruang 25% untuk perubahan seeing menajam). Di dasar gerhana berkedalaman &Delta;m, sinyal turun dengan faktor 10^(-0,4 &times; &Delta;m).</p>
<h4>Contoh &amp; latihan</h4><p>Pada paparan t_exp = 30 s, bintang target di luar gerhana mencapai puncak 35.000 ADU (batas linearitas kamera 55.000 ADU, 75%-nya = 41.250 ADU) dengan fluks total 180.000 e-. Di dasar gerhana dalam &Delta;m = 1,50 mag, fluks total turun menjadi 180.000 &times; 10^(-0,6) = 45.214 e-, yang masih memberi SNR = sqrt(45.214) &approx; 212 (&sigma;_m &approx; 0,005 mag). Jika bintang pembanding lebih terang 0,8 mag dari target, puncaknya akan mencapai 35.000 &times; 2,09 = 73.150 ADU (jenuh!), sehingga paparan wajib diturunkan ke 16 s (menghasilkan puncak 73.150 &times; 16/30 = 39.013 ADU &lt; 41.250 ADU).</p><ul><li><strong>Latihan meniru:</strong> Jika puncak bintang target adalah 24.000 ADU pada t_exp = 40 s (batas linearitas 56.000 ADU) dan ada pembanding yang 0,5 mag lebih terang, hitung puncak pembanding dan cek apakah masih di bawah 75% batas linearitas.</li><li><strong>Latihan mengubah:</strong> Jelaskan bagaimana defocus ringan (melebarkan FWHM dari 2 px menjadi 5 px) memungkinkan paparan lebih lama tanpa saturasi dan menurunkan ralat sintilasi.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas manajemen paparan dan rentang dinamis saat akuisisi, bukan karakterisasi fisika sumur potensial sensor (milik Buku 11).</p>
<h4>Keterkaitan</h4><p>Pemilihan bintang pembanding di medan yang sama dan pemilihan filter dibahas rinci pada subbab 2D.</p>
<p><strong>Sumber:</strong> Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 3 & 5; Romanishin, W. (2006), Intro. Astronomical Photometry Using CCDs, Bab 3.</p>
</details>

<details>
<summary><h3>D. Pemilihan Filter Fotometri dan Pemetaan Medan Bintang Pembanding</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih filter standar (V, R, atau g', r') untuk meminimalkan derau langit/ekstingsi serta memverifikasi ketersediaan minimal tiga bintang pembanding stabil di dalam FOV.</p>
<h4>Poin bahasan</h4><ul><li>Perbandingan filter B, V, R, I terhadap ekstingsi atmosfer dan cahaya Bulan</li><li>Keselarasan indeks warna (B-V) antara target dan pembanding</li><li>Pemeriksaan katalog VSX/Gaia agar pembanding bukan bintang variabel</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk studi kurva cahaya tunggal berpresisi tinggi, filter V atau R (atau Sloan r') lebih disukai daripada B atau U karena ekstingsi atmosfer lebih rendah dan latar Bulan purnama lebih gelap. Sebelum malam pengamatan, medan pandang (FOV) dipetakan lewat peta langit untuk memastikan minimal 3 bintang pembanding berjarak aman dan non-variabel.</p>
<h4>Rumus &amp; prosedur</h4><p>Selisih warna ideal antara target dan pembanding memenuhi |&Delta;(B - V)| &lt; 0,4 mag agar efek ekstingsi orde kedua minimal. Jarak pembanding dari tepi bingkai &gt; margin drift maksimum.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah target gerhana bertipe spektrum A0 (B-V = 0,00) berposisi di dekat tepi medan 20&times;20 arcmin. Pada peta Gaia/APASS ditemukan 4 calon pembanding: C1 (B-V = +0,15, non-variabel), C2 (B-V = +1,45, sangat merah), C3 (B-V = +0,20, tercatat variabel SX Phe di VSX), dan C4 (B-V = +0,10, non-variabel). Hanya C1 dan C4 yang layak menjadi pembanding utama, sementara C2 berisiko menimbulkan tren warna dan C3 wajib dibuang.</p><ul><li><strong>Latihan meniru:</strong> Pilih kandidat pembanding terbaik untuk target ber-V = 11,5 mag, (B-V) = +0,60 dari daftar: A (V=11,2, B-V=+0,55, stabil), B (V=11,4, B-V=+1,65, stabil), C (V=11,6, B-V=+0,62, dekat bintang ganda 3 arcsec).</li><li><strong>Latihan mengubah:</strong> Jelaskan alasan memilih filter R dibanding filter B saat melakukan pengamatan gerhana ketika Bulan berumur 11 hari.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas persiapan pemilihan filter dan pembanding sebelum akuisisi, bukan kalibrasi transformasi warna penuh (Bab 15).</p>
<h4>Keterkaitan</h4><p>Daftar target dan jadwal akuisisi ini dilengkapi dengan pengambilan bingkai kalibrasi yang tepat pada subbab 2E.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 4 & 6; Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>E. Protokol Kalibrasi Lapangan dan Manajemen Pelacakan (Guiding) Selama Sesi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun daftar periksa akuisisi lapangan (bias, dark, flat di filter yang sama, serta penguncian autoguiding) agar bintang tetap pada piksel yang hampir sama sepanjang malam.</p>
<h4>Poin bahasan</h4><ul><li>Pentingnya autoguiding untuk menjaga bintang jauh dari bad pixel dan mengurangi galat flat</li><li>Pengambilan bingkai flat tepat sebelum atau sesudah sesi pada posisi filter terkunci</li><li>Pencatatan log cuaca, awan tipis, dan waktu jeda di catatan observasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada deret waktu berdurasi 4–8 jam, pergeseran posisi bintang (drift) akibat kesalahan pelacakan memindahkan profil bintang melintasi variasi sensitivitas piksel dan piksel cacat, memicu gelombang palsu pada kurva cahaya. Autoguiding menjaga drift di bawah 1–2 piksel sepanjang sesi.</p>
<h4>Rumus &amp; prosedur</h4><p>Batas drift aman untuk fotometri presisi adalah &Delta;r_drift &lt; 0,5 &times; FWHM per sesi (misal &lt; 1,5 piksel pada FWHM = 3 px) jika sisa galat flat-field mencapai 0,5%.</p>
<h4>Contoh &amp; latihan</h4><p>Pada teleskop tanpa autoguiding, target bergeser 35 piksel selama 3 jam dan sempat melintasi dua piksel mati di kolom 512, menghasilkan cekungan palsu sedalam 0,03 mag tepat di bahu egress. Dengan autoguiding aktif yang menahan drift RMS pada 0,4 piksel (di bawah batas 1,5 piksel), galat sisa flat-field 0,5% antar-piksel hanya memicu simpangan ~0,0005 mag sehingga fluks di luar gerhana stabil dengan sebaran 0,004 mag.</p><ul><li><strong>Latihan meniru:</strong> Jika sisa galat flat-field antar-piksel adalah 0,8%, perkirakan sebaran fotometri tambahan jika bintang bergeser melintasi 20 piksel acak dibanding terkunci dalam 0,5 piksel.</li><li><strong>Latihan mengubah:</strong> Susun urutan protokol kalibrasi lengkap untuk sesi malam 5 jam memakai 1 filter (V) dari senja hingga fajar.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas prosedur akuisisi operasional deret waktu, bukan prinsip optik autoguider.</p>
<h4>Keterkaitan</h4><p>Data citra yang terekam dari sesi ini harus diselaraskan waktu pengamatannya ke standar barisentris pada Bab 3.</p>
<p><strong>Sumber:</strong> Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 4–5; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 9.</p>
</details>

</details>

<details>
<summary><h2>Bab 3: Koreksi Waktu Presisi: Dari UTC Header ke BJD_TDB dan Fase Orbital</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas transformasi stempel waktu dari jam sistem UTC pada header FITS ke standar waktu barisentris dinamik BJD_TDB, koreksi waktu tempuh cahaya akibat orbit Bumi, serta perhitungan fase orbital yang akurat untuk melacak gerhana.</p>

<details>
<summary><h3>A. Titik Tengah Paparan UTC dan Konversi ke Julian Date (JD)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengekstrak DATE-OBS dan EXPTIME dari header FITS, menghitung titik tengah paparan, dan mengonversinya ke Julian Date (JD_UTC).</p>
<h4>Poin bahasan</h4><ul><li>Konvensi DATE-OBS (awal paparan vs tengah paparan) pada berbagai perangkat lunak kamera</li><li>Rumus penambahan setengah durasi paparan ke JD awal</li><li>Pengecekan sinkronisasi jam komputer (NTP) sebelum sesi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Stempel waktu pada header FITS umumnya mencatat awal pembukaan rana (DATE-OBS). Untuk pengukuran kurva cahaya, momen pengamatan diwakili oleh titik tengah paparan. Jika jam komputer meleset 15 detik tanpa sinkronisasi NTP, seluruh kurva bergeser 15 detik di diagram O-C.</p>
<h4>Rumus &amp; prosedur</h4><p>JD_mid = JD_start + (EXPTIME / 86400) / 2, dengan EXPTIME &gt; 0 dalam detik dan 1 hari = 86.400 detik.</p>
<h4>Contoh &amp; latihan</h4><p>Header FITS mencatat DATE-OBS = '2026-09-10T18:00:00.000' (yang setara JD_start = 2461294,250000) dengan EXPTIME = 120 s. Titik tengah paparan adalah JD_mid = 2461294,250000 + (120 / 86400) / 2 = 2461294,250000 + 0,000694 = 2461294,250694.</p><ul><li><strong>Latihan meniru:</strong> Hitung JD_mid jika JD_start = 2461310,400000 dan EXPTIME = 90 s.</li><li><strong>Latihan mengubah:</strong> Jelaskan kesalahan yang terjadi pada penentuan waktu minimum jika pengamat menggunakan waktu selesai paparan, bukan titik tengah paparan, pada eksposur 180 s.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas konversi stempel waktu header FITS dalam reduksi fotometri, bukan definisi astronomi kalender.</p>
<h4>Keterkaitan</h4><p>JD_UTC masih bergantung pada rotasi Bumi dan belum memperhitungkan posisi Bumi di orbit; koreksi ke BJD_TDB dibahas pada subbab 3B–C.</p>
<p><strong>Sumber:</strong> Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 3; Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 2.</p>
</details>

<details>
<summary><h3>B. Perbedaan HJD_UTC, BJD_UTC, dan BJD_TDB (Detik Kabisat dan Pergerakan Matahari)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan alasan standar modern mewajibkan BJD_TDB dibanding HJD_UTC, terutama terkait detik kabisat (leap seconds) dan selisih pusat Matahari terhadap barisentrum Tata Surya.</p>
<h4>Poin bahasan</h4><ul><li>Kekurangan UTC akibat penambahan detik kabisat (leap seconds) tak teratur</li><li>Selisih skala waktu TDB = UTC + &Delta;AT + 32,184 s + suku relativistik (~69 s saat ini)</li><li>Mengapa barisentrum Tata Surya (BJD) lebih stabil hingga milidetik dibanding heliosentrum (HJD)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waktu UTC memiliki lompatan detik kabisat sehingga interval antar-tahun tidak seragam. Skala waktu dinamik barisentris (TDB) mengalir seragam. Selain itu, Matahari mengorbit barisentrum Tata Surya akibat tarikan Jupiter dan Saturnus, menggeser HJD hingga ~4 detik dibanding BJD.</p>
<h4>Rumus &amp; prosedur</h4><p>Selisih konversi skala waktu modern: TDB &approx; UTC + (TAI - UTC) + 32,184 s + &Delta;_rel (dengan TAI - UTC = 37 s sejak 2017, total selisih ~69,184 s = 0,000801 hari).</p>
<h4>Contoh &amp; latihan</h4><p>Pada tahun 2026, seorang pengamat mencampur arsip lama dalam HJD_UTC dan data baru dalam BJD_TDB tanpa konversi skala waktu. Perbedaan antara UTC dan TDB sebesar 69,184 s (0,000801 hari) ditambah selisih heliosentris-barisentris ~3 s menciptakan lompatan palsu ~72 detik (0,00083 hari) di diagram O-C, seolah-olah periode bintang berubah tiba-tiba.</p><ul><li><strong>Latihan meniru:</strong> Konversikan waktu BJD_UTC = 2461294,500000 ke perkiraan BJD_TDB (abaikan suku relativistik ~1,6 ms) menggunakan offset 69,184 s.</li><li><strong>Latihan mengubah:</strong> Jelaskan mengapa untuk sistem biner berperiode 0,25 hari, selisih 72 detik antara UTC dan TDB setara dengan pergeseran fase 0,33% yang tidak dapat diabaikan.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas pemilihan standar waktu pengamatan untuk kurva cahaya dan O-C, bukan penurunan teori relativitas umum (Buku Relativitas).</p>
<h4>Keterkaitan</h4><p>Setelah skala waktu TDB dipahami, koreksi geometris waktu tempuh cahaya Bumi dihitung pada subbab 3C.</p>
<p><strong>Sumber:</strong> Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 3; Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2.</p>
</details>

<details>
<summary><h3>C. Koreksi Waktu Tempuh Cahaya (Roemer Delay) ke Barisentrum Tata Surya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung koreksi waktu tempuh cahaya Roemer (&Delta;t_Roemer) dari koordinat langit target (RA, Dec) dan posisi Bumi relatif terhadap barisentrum Tata Surya.</p>
<h4>Poin bahasan</h4><ul><li>Amplitudo maksimal koreksi Roemer sebesar &plusmn;499 detik (~8,3 menit) di ekliptika</li><li>Ketergantungan koreksi pada lintang ekliptika &beta; dan bujur Matahari &lambda;_sun</li><li>Penerapan fungsi astropy.time.Time.light_travel_time()</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cahaya dari bintang tiba di Bumi hingga 8,3 menit lebih cepat saat Bumi berada di sisi orbit yang menghadap bintang (oposisi/konjungsi tergantung geometri) dibanding 6 bulan kemudian. Koreksi Roemer memindahkan waktu pengamatan ke titik tetap di barisentrum Tata Surya.</p>
<h4>Rumus &amp; prosedur</h4><p>Hampiran orde pertama (orbit lingkaran): &Delta;t_Roemer &approx; -(a_AU / c) &times; cos(&beta;) &times; cos(&lambda;_sun - &lambda;_star), dengan a_AU / c = 499,005 s dan &beta; adalah lintang ekliptika bintang.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah bintang gerhana terletak tepat di bidang ekliptika (&beta; = 0 deg, cos &beta; = 1,0) pada bujur &lambda;_star = 90 deg. Ketika diamati saat Matahari berada di &lambda;_sun = 90 deg (bintang berkonjungsi di balik Matahari, Bumi di sisi terjauh), &Delta;t_Roemer = -499,0 s. Enam bulan kemudian saat Bumi di sisi terdekat (&lambda;_sun = 270 deg), &Delta;t_Roemer = +499,0 s. Selisih puncak-ke-lembah mencapai 998 detik (16,6 menit!).</p><ul><li><strong>Latihan meniru:</strong> Hitung &Delta;t_Roemer (dalam detik dan hari) untuk bintang pada lintang ekliptika &beta; = 60 deg (cos 60 = 0,5) saat cos(&lambda;_sun - &lambda;_star) = +0,80.</li><li><strong>Latihan mengubah:</strong> Tentukan lintang ekliptika &beta; tempat koreksi Roemer selalu bernilai nol sepanjang tahun, dan jelaskan mengapa bintang di kutub ekliptika tetap perlu konversi UTC ke TDB.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas perhitungan koreksi waktu tempuh cahaya untuk mereduksi kurva cahaya, bukan penurunan efemeris planet JPL.</p>
<h4>Keterkaitan</h4><p>Waktu BJD_TDB yang telah dikoreksi Roemer siap diubah menjadi fase orbital pada subbab 3D.</p>
<p><strong>Sumber:</strong> Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 2–3; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 6.</p>
</details>

<details>
<summary><h3>D. Reduksi Waktu Pasca-Pengamatan: Penentuan Siklus E dan Waktu Relatif Lokal (t_rel)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menetapkan indeks siklus E pada deret waktu BJD_TDB hasil observasi tunggal dan mengonversinya menjadi waktu relatif lokal t_rel (jam atau hari) untuk inspeksi simetri gerhana.</p>
<h4>Poin bahasan</h4><ul><li>Penetapan indeks siklus E terdekat untuk setiap sesi pengamatan yang sudah direkam</li><li>Konversi BJD_TDB ke waktu relatif t_rel = t - T_mid agar regresi polinomial stabil secara numerik</li><li>Pencegahan kehilangan presisi floating-point pada sumbu waktu 2,46 juta hari</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nilai BJD_TDB bernilai besar (~2.461.000 hari), yang dapat memicu galat pembulatan numerik saat pencocokan polinomial atau perhitungan waktu minimum. Oleh karena itu, sumbu waktu digeser ke waktu relatif lokal t_rel di sekitar titik tengah sesi T_mid.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan T_mid = median(t_BJD) dan indeks siklus E = round((T_mid - T_0) / P) dengan P &gt; 0. Konversi sumbu waktu: t_rel = t_BJD - T_mid (dalam hari) atau t_jam = 24 &times; (t_BJD - T_mid).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah sesi pengamatan merekam 120 bingkai pada BJD_TDB 2461294,2560..2461294,4435 dengan T_mid = 2461294,3500. Terhadap T_0 = 2460000,1000 dan P = 2,00000 hari, sesi ini memiliki (2461294,3500 - 2460000,1000) / 2,00000 = 647,125 sehingga E = 647. Titik pertama pada t = 2461294,2560 diubah menjadi t_rel = -0,0940 hari (-2,256 jam), menghilangkan 7 digit depan agar matriks regresi terhindar dari singularitas.</p><ul><li><strong>Latihan meniru:</strong> Hitung indeks siklus E dan t_rel (dalam jam) untuk titik t = 2461350,4100 jika T_mid = 2461350,3500, T_0 = 2460000,3500, dan P = 1,50000 hari.</li><li><strong>Latihan mengubah:</strong> Mengapa pencocokan kuadratik m(t) = a &times; t^2 + b &times; t + c langsung pada angka BJD ~ 2,46e6 sering gagal atau memberi galat pembulatan dibanding memakai t_rel = t - T_mid?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas penggeseran sumbu waktu lokal dan penomoran siklus pada sesi tunggal pasca-observasi; pelipatan fase lintas banyak malam dibahas di Bab 7C.</p>
<h4>Keterkaitan</h4><p>Kestabilan fase pengamatan berlanjut ke pembersihan artefak piksel pada deret citra panjang di Bab 4.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 6–7; Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2.</p>
</details>

<details>
<summary><h3>E. Validasi Stempel Waktu Silang dan Penanganan Efek Laju Paparan Panjang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengaudit konsistensi stempel waktu antar-sesi menggunakan uji kejatuhan gerhana serta mengoreksi perataan profil akibat waktu paparan panjang (finite integration time).</p>
<h4>Poin bahasan</h4><ul><li>Deteksi kesalahan zona waktu (Lokal vs UTC) sebesar kelipatan jam bulat</li><li>Perbandingan profil model mulus terhadap rata-rata integrasi selama t_exp</li><li>Syarat integrasi super-sampling saat memodelkan gerhana tajam</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan umum di observatorium adalah jam FITS terekam dalam waktu lokal (misal WIB = UTC+7) tetapi dilabeli UTC, menggeser gerhana 7 jam! Selain itu, ketika t_exp sebanding dengan durasi ingress &tau;, nilai terukur adalah rata-rata integral fluks selama paparan sehingga titik kontak tampak lebih tumpul.</p>
<h4>Rumus &amp; prosedur</h4><p>Pergeseran waktu akibat salah zona waktu menggeser fase sebesar &Delta;&phi; = &Delta;t_zone / P (P &gt; 0). Pada fit kurva dengan t_exp signifikan, model dievaluasi lewat rata-rata N_sub titik (misal N_sub = 5 atau 7) di dalam [t - t_exp/2, t + t_exp/2].</p>
<h4>Contoh &amp; latihan</h4><p>Pada bintang biner berperiode P = 1,40 hari (33,6 jam), gerhana primer tiba 7,0 jam lebih awal dari prediksi efemeris (&Delta;&phi; = -7,0 / 33,6 = -0,208). Setelah memeriksa waktu terbit/terbenam di header dan log pengamatan lokal WIB (UTC+7), ditemukan perangkat lunak kamera menulis waktu lokal tanpa konversi UTC. Setelah dikurangi 7 jam, gerhana tepat jatuh di fase 0,000.</p><ul><li><strong>Latihan meniru:</strong> Hitung pergeseran fase &Delta;&phi; jika pengamat di zona waktu UTC+8 lupa mengonversi header ke UTC pada sistem berperiode P = 32,0 jam.</li><li><strong>Latihan mengubah:</strong> Jelaskan mengapa evaluasi model kurva cahaya dengan 5 sub-sampel waktu per titik data mencegah bias sistematis penaksiran inklinasi i pada data TESS 30-menit.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas validasi waktu observasi dan koreksi integrasi waktu paparan pada fit kurva, bukan fisika bintang.</p>
<h4>Keterkaitan</h4><p>Dengan waktu BJD_TDB yang tervalidasi, tahap berikutnya mengamankan integritas piksel citra deret waktu di Bab 4.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 3.</p>
</details>

</details>

<details>
<summary><h2>Bab 4: Penanganan Bad Pixel, Kosmik, dan Artefak pada Deret Waktu Panjang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas strategi kalibrasi cacat piksel khusus pada deret waktu fotometri panjang (ratusan bingkai): mendeteksi piksel cacat yang melintasi bintang target akibat drift, menerapkan interpolasi aman vs masking berbobot, serta menyaring bingkai yang rusak oleh awan atau pelacakan gagal.</p>

<details>
<summary><h3>A. Dampak Bad Pixel dan Piksel Panas yang Melintasi Apertur Target</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung besar galat fotometri yang ditimbulkan oleh satu piksel panas atau mati di dalam apertur bintang serta membedakannya dari variasi gerhana sejati.</p>
<h4>Poin bahasan</h4><ul><li>Efek piksel panas di dalam apertur pada kurva cahaya (lonjakan sesaat atau bergeser)</li><li>Perbedaan dampak piksel mati pada pusat bintang vs tepi sayap PSF</li><li>Mengapa kosmetik global tanpa flag dapat menyembunyikan bias fotometri</li></ul>
<h4>Definisi &amp; notasi</h4><p>Berbeda dengan citra tumpukan tunggal (stacking) yang dapat menolak pencilan antar-bingkai, fotometri deret waktu mengukur setiap bingkai secara terpisah. Jika satu piksel panas bernilai +2.000 ADU masuk ke apertur saat teleskop mengalami drift kecil, bintang akan tampak mengalami suar (flare) palsu.</p>
<h4>Rumus &amp; prosedur</h4><p>Galat magnitudo akibat piksel cacat berkelebihan fluks &Delta;F_bad (&ne; 0) pada bintang berfluks F_* (&gt; 0) adalah &Delta;m_bad = -2,5 &times; log10(1 + &Delta;F_bad / F_*).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah bintang di dasar gerhana memiliki fluks bersih F_* = 20.000 ADU. Ketika drift menggeser bintang 2 piksel, satu piksel panas yang gagal dikalibrasi menyumbang &Delta;F_bad = +1.200 ADU ke dalam apertur. Maka kecerahan terukur melonjak sebesar &Delta;m_bad = -2,5 &times; log10(1 + 1200/20000) = -2,5 &times; log10(1,060) = -0,063 mag. Lonjakan 63 milimagnitudo ini dapat menipu pengamat seolah-olah terdapat tonjolan bintik bintang di dasar gerhana.</p><ul><li><strong>Latihan meniru:</strong> Hitung &Delta;m_bad jika bintang berfluks F_* = 15.000 ADU dan satu piksel mati di dalam apertur menghilangkan fluks sebesar &Delta;F_bad = -900 ADU.</li><li><strong>Latihan mengubah:</strong> Jelaskan mengapa dampak &Delta;F_bad yang sama terasa jauh lebih parah di dasar gerhana dalam dibanding di luar gerhana.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas dampak bad pixel pada kurva cahaya deret waktu, bukan karakterisasi cacat silikon di laboratorium (milik Buku 11).</p>
<h4>Keterkaitan</h4><p>Deteksi dan penambalan piksel cacat secara selektif untuk menjaga fluks fotometri dibahas di subbab 4B.</p>
<p><strong>Sumber:</strong> Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 4–5; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 9.</p>
</details>

<details>
<summary><h3>B. Interpolasi Piksel Cacat vs Masking Berbobot pada Inti Bintang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membandingkan risiko interpolasi linear/median pada piksel cacat di inti bintang terhadap teknik penambalan berbasis profil PSF atau pengabaian piksel.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa interpolasi median 8-tetangga memotong puncak bintang tajam</li><li>Teknik perbaikan berbasis PSF (PSF-scaled replacement) untuk piksel inti</li><li>Syarat pemberian flag kualitas bila cacat jatuh di dalam radius 1 &times; FWHM</li></ul>
<h4>Definisi &amp; notasi</h4><p>Menambal piksel mati di latar kosong dengan median 8-tetangga bekerja sempurna. Namun, jika piksel mati tepat jatuh di puncak bintang (x₀, y₀), rata-rata tetangganya selalu lebih rendah daripada puncak sejati sehingga fluks bintang berkurang sistematis. Solusi lebih akurat adalah menaksir nilai piksel dari model PSF bintang lain atau menandai bingkai tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada puncak Gaussian dengan &sigma; (&gt; 0), nilai tetangga berjarak 1 px adalah I(0) &times; exp(-1 / (2&sigma;^2)). Galat penggantian rerata 4-tetangga adalah &Delta;I / I(0) = exp(-1/(2&sigma;^2)) - 1.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bintang dengan FWHM = 2,35 px (&sigma; = 1,00 px) dan puncak I(0) = 10.000 ADU, keempat tetangga utamanya bernilai 10.000 &times; exp(-0,5) = 6.065 ADU. Jika piksel pusat mati lalu ditambal dengan rata-rata 4-tetangga (6.065 ADU), kita kehilangan 3.935 ADU pada piksel tunggal tersebut (~6,3% dari fluks total Gaussian 2D F_total = 2 &times; &pi; &times; &sigma;^2 &times; I(0) &approx; 62.832 ADU!). Dengan mencocokkan model PSF hanya pada piksel valid di sekitar pusat, fluks total tetap pulih dalam batas 1%.</p><ul><li><strong>Latihan meniru:</strong> Hitung persentase kehilangan puncak jika piksel pusat bintang bernilai I(0) = 20.000 ADU ditambal memakai rata-rata 4-tetangga pada bintang berlebar &sigma; = 1,50 px.</li><li><strong>Latihan mengubah:</strong> Jelaskan kapan lebih baik membuang bingkai yang piksel pusat targetnya rusak daripada mencoba menambalnya pada deret waktu berisi 300 bingkai.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas strategi penanganan piksel cacat pada target fotometri deret waktu, bukan algoritma umum kosmetik citra (Bab 4 Buku 15).</p>
<h4>Keterkaitan</h4><p>Selain piksel mati statis, lonjakan sinar kosmik yang muncul acak di tengah sesi ditangani pada subbab 4C.</p>
<p><strong>Sumber:</strong> Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 4–5; Berry, R. & Burnell, J. (2005), Handbook of Astronomical Image Processing, ed. 2, Willmann-Bell, Bab 4.</p>
</details>

<details>
<summary><h3>C. Penolakan Sinar Kosmik Berbasis Deret Waktu (Temporal Outlier Rejection)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendeteksi sinar kosmik yang jatuh di dalam apertur atau anulus langit dengan membandingkan bingkai berurutan tanpa merusak puncak bintang tajam.</p>
<h4>Poin bahasan</h4><ul><li>Keunggulan deteksi temporal pada deret waktu dibanding L.A.Cosmic bingkai tunggal</li><li>Perbandingan rasio fluks piksel terhadap bingkai tetangga (t-1, t+1)</li><li>Pencegahan penolakan keliru saat gerhana berlangsung cepat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada deret waktu stasioner (autoguider aktif), nilai piksel di posisi yang sama hanya berubah perlahan mengikuti seeing dan kurva gerhana. Sinar kosmik hanya muncul pada 1 bingkai tunggal sehingga langsung terdeteksi sebagai lonjakan terisolasi saat dibandingkan dengan bingkai sebelum (t-1) dan sesudah (t+1).</p>
<h4>Rumus &amp; prosedur</h4><p>Piksel (x,y) pada bingkai t ditandai sinar kosmik jika [I_t(x,y) - median(I_{t-2}, I_{t-1}, I_t, I_{t+1}, I_{t+2})] &gt; k &times; &sigma;_local (dengan k = 5 dan &sigma;_local &gt; 0), setelah memperhitungkan normalisasi transparansi.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah bintang dengan FWHM = 2,0 px diamati tiap 30 detik. Pada bingkai ke-45, nilai piksel (100, 200) di tepi apertur melonjak menjadi [120, 125, 1.850, 118, 122] ADU pada bingkai 43..47, sementara fluks pembanding konstan. Median lokal temporal = 122 ADU dengan &sigma;_local = 12 ADU. Selisih 1.850 - 122 = 1.728 ADU (&gt; 5 &times; 12 = 60 ADU), memastikan itu sinar kosmik dan bukan flare bintang (yang harus muncul di beberapa bingkai dan memengaruhi banyak piksel sesuai PSF).</p><ul><li><strong>Latihan meniru:</strong> Uji apakah lonjakan nilai [400, 410, 680, 405, 412] ADU pada satu piksel tunggal dengan &sigma;_local = 20 ADU lolos kriteria sinar kosmik k = 5.</li><li><strong>Latihan mengubah:</strong> Jelaskan mengapa metode deteksi temporal murni ini tidak boleh dipakai jika teleskop mengalami pergeseran posisi (drift) sebesar 3 piksel antar-bingkai.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas deteksi kosmik berbasis deret waktu fotometri, bukan fisika radiasi kosmik.</p>
<h4>Keterkaitan</h4><p>Setelah gangguan piksel tunggal tersaring, gangguan skala bingkai penuh seperti awan dan defokus disaring pada subbab 4D.</p>
<p><strong>Sumber:</strong> Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 9; Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 4.</p>
</details>

<details>
<summary><h3>D. Penyaringan Bingkai Rusak: Awan Tebal, Seeing Ekstrem, dan Kegagalan Guiding</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menetapkan kriteria kuantitatif berbasis FWHM, eliptisitas, dan fluks bintang pembanding untuk membuang bingkai berkualitas buruk sebelum kurva cahaya dianalisis.</p>
<h4>Poin bahasan</h4><ul><li>Pemantauan kurva fluks bintang pembanding sebagai detektor awan otomatis</li><li>Batas penolakan FWHM &gt; 2 &times; median(FWHM) dan eliptisitas e &gt; 0,35</li><li>Pencegahan bias pemilihan jika penolakan bingkai terlalu agresif</li></ul>
<h4>Definisi &amp; notasi</h4><p>Awan tebal, angin kencang yang mengguncang teleskop, atau hilangnya bintang pemandu merusak satu bingkai utuh. Bingkai rusak menghasilkan pencilan besar di kurva cahaya dan harus ditandai melalui metrik objektif dari bintang pembanding.</p>
<h4>Rumus &amp; prosedur</h4><p>Bingkai ke-i ditolak jika F_comp,i &lt; f_cloud &times; median(F_comp) (misal f_cloud = 0,40), atau FWHM_i &gt; 2,0 &times; median(FWHM), atau eliptisitas e_i &gt; 0,35 (dengan median(F_comp) &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Dari 150 bingkai sesi malam, median fluks pembanding adalah 80.000 ADU dan median FWHM = 2,6 px. Pada bingkai 88–91, awan tebal lewat sehingga fluks pembanding anjlok ke 18.000 ADU (rasio 0,225 &lt; 0,40) dan ralat fotometri naik 4 kali lipat. Pada bingkai 112, hembusan angin membuat bintang lonjong dengan FWHM = 5,8 px (&gt; 5,2 px) dan e = 0,52. Kelima bingkai tersebut ditandai FLAG = 1 dan dikeluarkan.</p><ul><li><strong>Latihan meniru:</strong> Tentukan apakah bingkai dengan F_comp = 45.000 ADU (median = 90.000 ADU), FWHM = 3,8 px (median = 2,2 px), dan e = 0,22 harus ditolak menurut aturan di atas.</li><li><strong>Latihan mengubah:</strong> Jelaskan mengapa tidak boleh membuang bingkai hanya karena titik target terlihat melenceng di kurva cahaya tanpa mengecek apakah pembanding, FWHM, atau eliptisitas juga bermasalah.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas penyaringan mutu bingkai deret waktu dalam studi kasus fotometri.</p>
<h4>Keterkaitan</h4><p>Bingkai yang lolos kontrol mutu kini siap diekstrak fluks diferensialnya pada Bab 5.</p>
<p><strong>Sumber:</strong> Romanishin, W. (2006), Intro. Astronomical Photometry Using CCDs, Bab 3 & 7; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 6.</p>
</details>

<details>
<summary><h3>E. Penanganan Jalur Satelit dan Gradien Cahaya Bulan pada Deret Waktu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyelamatkan bingkai yang anulus langitnya terpotong jalur satelit atau gradien cahaya Bulan melalui pemilihan estimator latar lokal yang kebal.</p>
<h4>Poin bahasan</h4><ul><li>Dampak jalur satelit yang melintasi anulus langit tapi tidak mengenai apertur</li><li>Pemakaian median vs sigma-clipped mean di anulus langit untuk menolak satelit</li><li>Kapan bingkai yang terkena satelit tepat di inti target wajib dibuang</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada deret waktu ratusan bingkai, sangat umum satu bingkai dilalui satelit. Jika satelit hanya melintasi anulus langit, estimator median atau sigma-clipping di anulus otomatis menolaknya. Namun jika satelit melintasi tepat di dalam lingkaran apertur target, seluruh fluks bertambah dan bingkai itu harus dibuang.</p>
<h4>Rumus &amp; prosedur</h4><p>Fraksi piksel anulus tercemar satelit umumnya &lt; 10% dari n_B, sehingga median anulus tetap stabil; syarat aman tidak ada kontaminasi apertur adalah F_sky,anulus - F_sky,tetangga &lt; 3 &times; &sigma;_sky.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bingkai ke-74, satelit melintas 12 piksel dari pusat bintang target (tepat di dalam anulus r_in = 10, r_out = 18 px, n_B = 704 px). Sebanyak 45 piksel anulus melonjak menjadi +1.500 ADU di atas latar 200 ADU. Rerata biasa anulus terangkat menjadi 296 ADU (membuat target tampak lebih redup -0,08 mag!), tetapi median sigma-clipped anulus tetap 200,2 ADU sehingga bingkai terselamatkan.</p><ul><li><strong>Latihan meniru:</strong> Hitung pergeseran latar B_sky pada rerata biasa vs median jika 20 dari 200 piksel anulus bernilai 1.200 ADU dan 180 piksel lainnya bernilai rata-rata 200 ADU.</li><li><strong>Latihan mengubah:</strong> Jelaskan cara cepat mendeteksi secara otomatis apakah jalur satelit mengenai apertur target atau hanya anulus langitnya.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas penanganan artefak sesaat pada deret waktu fotometri, bukan pelacakan orbit satelit.</p>
<h4>Keterkaitan</h4><p>Menutup pembersihan artefak citra deret waktu (Bab 4) dan masuk ke ekstraksi fotometri diferensial pada Bab 5.</p>
<p><strong>Sumber:</strong> Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 9; Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5.</p>
</details>

</details>

<details>
<summary><h2>Bab 5: Ekstraksi Fluks Diferensial dan Penolakan Tren Instrumen</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas implementasi ekstraksi fotometri diferensial di seluruh bingkai deret waktu: penyetelan apertur adaptif terhadap seeing, penyusunan ensemble pembanding yang bebas bintang variabel lewat bintang cek, dan penghapusan tren instrumen.</p>

<details>
<summary><h3>A. Optimasi Radius Apertur Deret Waktu (Tetap vs Proporsional FWHM)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih rasio radius apertur tetap atau adaptif (k &times; FWHM) yang meminimalkan sebaran (RMS) titik di luar gerhana pada bintang cek.</p>
<h4>Poin bahasan</h4><ul><li>Uji sapuan radius (aperture sweep) untuk meminimalkan RMS di luar gerhana</li><li>Keunggulan apertur adaptif k &times; FWHM(t) saat seeing berubah drastis</li><li>Batas aman ukuran apertur bila ada bintang pendamping dekat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk memaksimalkan presisi kurva cahaya, pengamat menguji beberapa ukuran apertur pada data di luar gerhana dan memilih jari-jari yang menghasilkan simpangan baku terkecil pada kurva bintang cek. Jika FWHM berfluktuasi &gt; 25% sepanjang malam, apertur adaptif menjaga fraksi fluks konstan.</p>
<h4>Rumus &amp; prosedur</h4><p>Radius optimal empiris r_opt = argmin_r [RMS(&Delta;m_check(t; r))], dengan r &gt; 0 (umumnya di rentang 1,0 hingga 1,8 &times; FWHM untuk target terang-menengah).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah uji sapuan radius pada bintang cek menghasilkan RMS luar-gerhana sebesar 0,012 mag pada r = 2 px (terlalu sensitif terhadap kesalahan centroid), 0,0045 mag pada r = 4 px (1,4 &times; FWHM), dan 0,0078 mag pada r = 8 px (terlalu banyak derau latar). Radius r = 4 px langsung dipilih sebagai setelan optimal sesi tersebut.</p><ul><li><strong>Latihan meniru:</strong> Dari uji sapuan radius r = [2, 3, 4, 5, 6] px yang menghasilkan RMS = [0,015; 0,0062; 0,0048; 0,0055; 0,0081] mag, pilih radius optimal dan hitung persentase perbaikan presisi dari r = 2 px ke radius terbaik.</li><li><strong>Latihan mengubah:</strong> Jelaskan mengapa untuk bintang gerhana yang memiliki pendamping optik berjarak 5 piksel, apertur besar r = 6 px menghasilkan kedalaman gerhana tampak lebih dangkal daripada sebenarnya.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas penyetelan parameter apertur pada deret waktu gerhana, bukan fotometri PSF gugus padat (Bab 13 Buku 15).</p>
<h4>Keterkaitan</h4><p>Setelah apertur dioptimalkan, kualitas bintang pembanding diuji melalui bintang cek pada subbab 5B.</p>
<p><strong>Sumber:</strong> Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5; Romanishin, W. (2006), Intro. Astronomical Photometry Using CCDs, Bab 3.</p>
</details>

<details>
<summary><h3>B. Verifikasi Kestabilan Pembanding dengan Bintang Cek (Check Star) dan Ensemble</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengidentifikasi bintang pembanding yang ternyata variabel atau tercemar melalui kurva selisih antar-pembanding sebelum membentuk referensi ensemble akhir.</p>
<h4>Poin bahasan</h4><ul><li>Konsep pembanding utama (C) vs bintang cek (K)</li><li>Inspeksi berpasangan (C_i - C_j) untuk mengisolasi satu pembanding yang berubah</li><li>Penggabungan fluks ensemble untuk menekan derau foton referensi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika hanya memakai satu pembanding dan pembanding itu ternyata bintang variabel beramplitudo kecil, seluruh variasi palsu akan tercetak terbalik ke kurva target. Dengan memantau minimal 3 bintang referensi dan mengecek kurva (C_i - C_j), bintang yang tidak stabil langsung ketahuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Fluks ensemble tergabung F_ens(t) = sum_{j=1}^M F_Cj(t), dengan syarat setiap anggota C_j memiliki sebaran selisih terhadap ensemble sisa &sigma;(C_j - ens) &lt; 2 &times; &sigma;_foton,j.</p>
<h4>Contoh &amp; latihan</h4><p>Dari empat kandidat pembanding C2, C3, C4, C5, kurva (C2 - C4) dan (C2 - C5) datar dengan RMS 0,004 mag, sedangkan kurva (C3 - C2) menunjukkan penurunan halus 0,040 mag selama 3 jam. Artinya C3 adalah bintang variabel (atau memiliki warna sangat merah saat airmass naik). C3 dikeluarkan, dan ensemble dibentuk dari C2 + C4 + C5 dengan ralat referensi turun menjadi 0,0025 mag.</p><ul><li><strong>Latihan meniru:</strong> Jika kurva (C1 - C2) berubah +0,03 mag, (C1 - C3) konstan di 0,000 &plusmn; 0,003 mag, dan (C2 - C3) berubah -0,03 mag, tentukan bintang mana yang bermasalah.</li><li><strong>Latihan mengubah:</strong> Hitung penurunan derau acak referensi jika 4 pembanding identik berderau masing-masing 0,008 mag digabung menjadi ensemble berbobot seragam.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas validasi internal pembanding pada deret waktu fotometri, bukan klasifikasi bintang variabel.</p>
<h4>Keterkaitan</h4><p>Setelah ensemble bersih terbentuk, potensi bias pengenceran cahaya dari bintang tetangga dievaluasi di subbab 5C.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 6; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>C. Koreksi Pengenceran Fluks (Dilution) Akibat Bintang Tetangga dalam Apertur</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung faktor pengenceran fluks ketiga L_3 apabila terdapat bintang latar tak terpisahkan di dalam apertur target dan mengoreksi kedalaman gerhana tampak.</p>
<h4>Poin bahasan</h4><ul><li>Asal cahaya ketiga (third light): bintang ganda visual atau latar sejajar</li><li>Rumus pengurangan kedalaman gerhana akibat fluks konstan F_3</li><li>Koreksi fluks bersih target sebelum membaca kedalaman sejati</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika sebuah bintang latar konstan berfluks F_3 ikut masuk ke dalam apertur target, fluks total terukur adalah F_tot(t) = F_bin(t) + F_3. Kehadiran F_3 menaikkan garis dasar sehingga kedalaman gerhana tampak lebih dangkal daripada kedalaman sejati sistem biner.</p>
<h4>Rumus &amp; prosedur</h4><p>Fraksi cahaya ketiga l_3 = F_3 / (F_bin,out + F_3) (dengan 0 &le; l_3 &lt; 1). Kedalaman fraksional sejati memenuhi &Delta;F_true = &Delta;F_obs / (1 - l_3).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah sistem biner memiliki fluks luar-gerhana sejati F_bin,out = 80.000 ADU, namun di dalam apertur r = 5 px ikut masuk bintang latar dekat berfluks F_3 = 20.000 ADU (l_3 = 20.000 / 100.000 = 0,20). Jika gerhana sejati meredupkan biner sebesar 50% (&Delta;F_true = 0,50, fluks biner turun ke 40.000 ADU), total terukur menjadi 40.000 + 20.000 = 60.000 ADU, sehingga kedalaman teramati hanya &Delta;F_obs = 0,40 (0,55 mag, bukan 0,75 mag!). Dengan membagi 0,40 / (1 - 0,20) = 0,50, kedalaman sejati pulih.</p><ul><li><strong>Latihan meniru:</strong> Hitung kedalaman fraksional sejati &Delta;F_true dan dalam magnitudo jika &Delta;F_obs = 0,30 dan fraksi cahaya ketiga dari survei resolusi tinggi diketahui l_3 = 0,25.</li><li><strong>Latihan mengubah:</strong> Jelaskan apa yang terjadi pada kedalaman gerhana terukur jika melihat perubahan seeing membesar sehingga lebih banyak fluks bintang tetangga masuk ke apertur hanya saat seeing buruk.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas koreksi pengenceran fluks pada data apertur fotometri, bukan pemodelan bintang tripel fisis (Buku 07).</p>
<h4>Keterkaitan</h4><p>Selain cahaya ketiga, sisa galat meridian flip dan pergeseran piksel perlu dikoreksi pada subbab 5D.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 3; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

<details>
<summary><h3>D. Penanganan Lompatan Meridian Flip dan Tren Posisi (X-Y Centroid Detrending)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendeteksi dan mengoreksi lompatan titik nol (zero-point jump) akibat meridian flip dudukan teleskop yang memindahkan bintang ke sisi lain peta flat-field.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa meridian flip dapat menggeser magnitudo diferensial sebesar 0,005–0,02 mag</li><li>Penyertaan variabel indikator (step function) pada data pra-flip vs pasca-flip</li><li>Pemeriksaan korelasi fluks terhadap posisi piksel (x_c, y_c) dan FWHM</li></ul>
<h4>Definisi &amp; notasi</h4><p>Saat dudukan ekuatorial melakukan meridian flip di tengah malam pengamatan, posisi target dan pembanding berpindah kuadran di detektor. Sisa galat flat-field atau perubahan orientasi koma PSF menciptakan lompatan tingkat kecerahan sesaat pada kurva cahaya.</p>
<h4>Rumus &amp; prosedur</h4><p>Koreksi lompatan langkah: m_corr(t) = m_obs(t) - &Delta;m_flip &times; H(t - t_flip), dengan &Delta;m_flip = median(m_post) - median(m_pre) diukur pada segmen luar gerhana atau tren lokal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada t_flip = 0,42 dalam fase di luar gerhana tipe EA, kurva sebelum flip memiliki rata-rata &Delta;m = 0,120 &plusmn; 0,002 mag, namun tepat setelah flip melompat ke &Delta;m = 0,134 &plusmn; 0,002 mag (&Delta;m_flip = +0,014 mag). Mengurangkan +0,014 mag dari seluruh titik pasca-flip menyambungkan kurva kembali mulus tanpa memengaruhi profil gerhana.</p><ul><li><strong>Latihan meniru:</strong> Hitung nilai &Delta;m_flip dan koreksikan titik pasca-flip bernilai 0,245 mag jika 10 titik pra-flip di luar gerhana memiliki median 0,105 mag dan 10 titik pasca-flip memiliki median 0,093 mag.</li><li><strong>Latihan mengubah:</strong> Jelaskan mengapa kita tidak boleh menghitung &Delta;m_flip secara naif bila meridian flip terjadi tepat di tengah lereng ingress gerhana.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas koreksi tren instrumental pada kurva cahaya deret waktu.</p>
<h4>Keterkaitan</h4><p>Dengan tren instrumen tersingkirkan, tahap krusial berikutnya adalah koreksi atmosfer dan airmass pada Bab 6.</p>
<p><strong>Sumber:</strong> Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>E. Evaluasi Anggaran Derau Total pada Kurva Cahaya Hasil Ekstraksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membandingkan sebaran empiris kurva cahaya di luar gerhana terhadap prediksi derau foton-latar-sintilasi guna memvalidasi kebersihan proses ekstraksi.</p>
<h4>Poin bahasan</h4><ul><li>Rumus perkiraan derau sintilasi atmosfer Young untuk teleskop berdiameter D_tel</li><li>Komparasi &sigma;_empiris terhadap sqrt(&sigma;_foton^2 + &sigma;_sintilasi^2)</li><li>Identifikasi sumber derau tersembunyi bila &sigma;_empiris &gt; 2 &times; &sigma;_prediksi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk bintang terang pada paparan pendek, batas presisi tidak lagi ditentukan oleh derau foton, melainkan oleh sintilasi atmosfer (kerlipan udara). Membandingkan sebaran aktual luar-gerhana terhadap anggaran teoretis memastikan tidak ada sisa kesalahan reduksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hampiran derau sintilasi (Young): &sigma;_scint &approx; 0,09 &times; D_cm^(-2/3) &times; X^(1,75) &times; exp(-h / 8000) / sqrt(2 &times; t_exp) (dalam mag, dengan D_cm &gt; 0 diameter teleskop dalam cm, h ketinggian dalam m, t_exp &gt; 0 dalam detik).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah teleskop D_cm = 30 cm pada ketinggian h = 500 m mengamati pada X = 1,2 dan t_exp = 30 s. Suku D_cm^(-2/3) = 0,1036, X^1,75 = 1,376, exp(-500/8000) = 0,939, dan sqrt(60) = 7,746. Maka &sigma;_scint &approx; 0,09 &times; 0,1036 &times; 1,376 &times; 0,939 / 7,746 = 0,00155 mag. Jika derau foton 0,0020 mag, prediksi total = sqrt(0,0020^2 + 0,00155^2) = 0,0025 mag.</p><ul><li><strong>Latihan meniru:</strong> Hitung kembali &sigma;_scint pada kasus di atas jika pengamat berpindah ke ketinggian airmass X = 2,2 (2,2^1,75 = 3,972) dengan t_exp tetap 30 s.</li><li><strong>Latihan mengubah:</strong> Jika sebaran aktual di luar gerhana terukur 0,0090 mag padahal prediksi total hanya 0,0025 mag, sebutkan tiga kemungkinan penyebab dari Bab 4 dan Bab 5.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas validasi kualitas derau fotometri deret waktu, bukan fisika turbulensi atmosfer Kolmogorov.</p>
<h4>Keterkaitan</h4><p>Menutup ekstraksi fluks diferensial (Bab 5) dan mengantar ke koreksi atmosfer serta airmass pada Bab 6.</p>
<p><strong>Sumber:</strong> Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 7; Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5.</p>
</details>

</details>

<details>
<summary><h2>Bab 6: Koreksi Atmosfer pada Kurva Cahaya: Ekstingsi Orde 1–2 dan Detrending Airmass</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penghilangan sisa efek atmosfer pada fotometri diferensial gerhana: perhitungan airmass kontinu per bingkai, koreksi ekstingsi diferensial orde kedua ketika warna target dan pembanding berbeda, serta pemisahan tren airmass dari variasi intrinsik.</p>

<details>
<summary><h3>A. Evolusi Airmass X(t) Sepanjang Sesi Pengamatan Gerhana</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung jarak zenit z dan airmass X(t) untuk setiap bingkai deret waktu dari koordinat target (RA, Dec), lintang observatorium &phi;_obs, dan Waktu Sideris Lokal (LST).</p>
<h4>Poin bahasan</h4><ul><li>Hubungan sudut jam H = LST - RA dan cos(z)</li><li>Perubahan laju dX/dt saat target terbit atau terbenam di ufuk rendah</li><li>Pemetaan X(t) terhadap fase gerhana untuk mendeteksi korelasi palsu</li></ul>
<h4>Definisi &amp; notasi</h4><p>Selama pengamatan 4–8 jam, bintang bergerak melintasi langit sehingga airmass X(t) berubah berbentuk U (minimum di transit meridian). Jika gerhana terjadi saat target sedang turun cepat menuju ufuk, efek atmosfer bisa memiringkan simetri kurva gerhana.</p>
<h4>Rumus &amp; prosedur</h4><p>cos(z) = sin(&phi;_obs) sin(&delta;) + cos(&phi;_obs) cos(&delta;) cos(H), dan X &approx; sec(z) = 1 / cos(z) (untuk cos(z) &gt; 0,10 atau z &lt; 84 deg; gunakan hampiran Hardie untuk koreksi presisi).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah observatorium pada lintang &phi;_obs = -6,8 deg (Bandung/Lembang, sin = -0,1184, cos = 0,9930) mengamati bintang gerhana di &delta; = -20,0 deg (sin = -0,3420, cos = 0,9397). Pada transit meridian (H = 0, cos H = 1), cos(z) = (-0,1184)(-0,3420) + (0,9930)(0,9397) = 0,0405 + 0,9331 = 0,9736, sehingga X_min = 1 / 0,9736 = 1,027. Tiga jam kemudian (H = 45 deg, cos H = 0,7071), cos(z) = 0,0405 + 0,9331(0,7071) = 0,7003, sehingga X = 1,428.</p><ul><li><strong>Latihan meniru:</strong> Hitung cos(z) dan airmass X pada H = 60 deg (cos 60 = 0,50) untuk target dan observatorium di atas.</li><li><strong>Latihan mengubah:</strong> Jelaskan mengapa asimetri lereng ingress vs egress dapat muncul jika airmass berubah dari 1,1 menjadi 2,3 selama gerhana tanpa koreksi warna.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas perhitungan airmass per bingkai untuk koreksi kurva cahaya, bukan astronomi bola umum.</p>
<h4>Keterkaitan</h4><p>Nilai X(t) ini dipakai langsung untuk menghitung suku ekstingsi diferensial orde pertama dan kedua pada subbab 6B.</p>
<p><strong>Sumber:</strong> Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 1 & 7; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 3.</p>
</details>

<details>
<summary><h3>B. Koreksi Ekstingsi Diferensial Orde Pertama dan Kedua pada Warna Berbeda</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung dan mengoreksi kemiringan garis dasar kurva cahaya akibat perbedaan warna (B-V) antara bintang target dan bintang pembanding melalui koefisien ekstingsi orde kedua k''.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa ekstingsi orde pertama k' hampir habis saling meniadakan dalam fotometri diferensial</li><li>Sisa tren linier terhadap airmass sebesar k'' &times; &Delta;(B-V) &times; X(t)</li><li>Batas airmass maksimum agar ralat ekstingsi diferensial di bawah 0,002 mag</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fotometri diferensial meniadakan serapan abu-abu k' &times; X, tetapi tidak meniadakan selisih serapan akibat perbedaan warna (filter B/V). Bintang yang lebih biru dilemahkan lebih kuat pada airmass tinggi, menciptakan kemiringan sistematis proporsional terhadap X(t) &times; &Delta;(B-V).</p>
<h4>Rumus &amp; prosedur</h4><p>&Delta;m_diff,corr(t) = &Delta;m_obs(t) - k'' &times; [(B-V)_target - (B-V)_comp] &times; X(t) - k' &times; &Delta;X_target-comp, dengan nilai khas k''_V &approx; 0,00 hingga -0,02 dan k''_B &approx; -0,03 mag/airmass/mag.</p>
<h4>Contoh &amp; latihan</h4><p>Pada filter B (k''_B = -0,030), target biru (B-V = 0,00) dibandingkan terhadap pembanding merah (B-V = +1,20), sehingga &Delta;(B-V) = -1,20. Saat pengamatan bergerak dari X = 1,05 ke X = 2,25 (&Delta;X = +1,20), suku diferensial orde kedua berubah sebesar (-0,030) &times; (-1,20) &times; 1,20 = +0,043 mag! Tanpa koreksi ini, ujung akhir malam meleset 43 milimagnitudo dan menggeser waktu minimum semu gerhana.</p><ul><li><strong>Latihan meniru:</strong> Hitung perubahan magnitudo diferensial akibat k''_B = -0,035 jika &Delta;(B-V) = +0,80 dan airmass turun dari X = 2,40 ke X = 1,10.</li><li><strong>Latihan mengubah:</strong> Jelaskan mengapa efek ekstingsi orde kedua jauh lebih kecil pada filter R atau I dibanding filter B.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas koreksi ekstingsi diferensial pada deret waktu gerhana, bukan penentuan koefisien ekstingsi standar Landolt (Bab 12 Buku 15).</p>
<h4>Keterkaitan</h4><p>Jika nilai k'' tidak diukur terpisah di malam tersebut, metode detrending empiris di luar gerhana dibahas pada subbab 6C.</p>
<p><strong>Sumber:</strong> Romanishin, W. (2006), Intro. Astronomical Photometry Using CCDs, Bab 7; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 4 & 6.</p>
</details>

<details>
<summary><h3>C. Detrending Airmass Empiris di Luar Gerhana dan Risiko Overfitting</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melakukan regresi linier atau eksponensial terhadap airmass hanya pada segmen di luar gerhana (out-of-eclipse) sambil menghindari overfitting pada sistem EB/EW.</p>
<h4>Poin bahasan</h4><ul><li>Pemilihan masker fase hanya di luar batas t_1 dan t_4 (out-of-eclipse)</li><li>Regresi linier &Delta;m vs X untuk mengestimasi kemiringan empiris c_airmass</li><li>Larangan detrending polinomial orde tinggi pada sistem kontak (EW/EB)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika koefisien k'' tidak diketahui pasti, kemiringan akibat beda warna maupun uap air atmosfer dapat dihilangkan secara empiris dengan mencocokkan garis lurus terhadap airmass hanya pada data di luar gerhana, lalu mengurangkannya ke seluruh kurva.</p>
<h4>Rumus &amp; prosedur</h4><p>Model tren airmass: &Delta;m_trend(t) = a_0 + c_1 &times; (X(t) - X_mean) pada himpunan t di luar [t_1, t_4]. Syarat aman: cakupan data sebelum t_1 dan sesudah t_4 cukup seimbang agar c_1 tidak menyerap variasi bintang.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah kurva tipe EA memiliki kontak t_1 di fase -0,06 dan t_4 di +0,06. Data di luar [-0,06, +0,06] dicocokkan terhadap X(t) menghasilkan kemiringan c_1 = +0,025 mag/airmass dengan ralat &plusmn;0,002. Pengurangan 0,025 &times; (X - 1,0) menurunkan RMS di luar gerhana dari 0,011 mag menjadi 0,004 mag dan memulihkan kesimetrian lereng ingress dan egress.</p><ul><li><strong>Latihan meniru:</strong> Jika data sebelum t_1 pada X = 1,2 memiliki rata-rata &Delta;m = 0,200 dan data sesudah t_4 pada X = 2,0 memiliki rata-rata &Delta;m = 0,224, hitung koefisien kemiringan empiris c_1.</li><li><strong>Latihan mengubah:</strong> Jelaskan mengapa menerapkan detrending polinomial kuadratik terhadap waktu pada kurva tipe EW (W UMa) sangat berbahaya dan dapat mengubah kedalaman gerhana.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas detrending empiris pada kurva cahaya gerhana, bukan pemodelan proses Gaussian lanjutan (Bidang 01).</p>
<h4>Keterkaitan</h4><p>Pada kondisi berawan atau kelembapan berubah cepat, pengamat juga memantau variasi uap air dan transparansi pada subbab 6D.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2; Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5.</p>
</details>

<details>
<summary><h3>D. Deteksi Sisa Kelembapan (Cirrus Tipis) dan Efek Kecerahan Langit</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan efek awan cirrus tipis yang bersifat netral-warna dari perubahan ekstingsi Rayleigh/aerosol serta memverifikasi kebersihan pengurangan latar saat fajar/senja.</p>
<h4>Poin bahasan</h4><ul><li>Uji korelasi antara residu kurva dan nilai latar langit B_sky(t)</li><li>Mengapa awan tipis tidak memengaruhi kurva diferensial kecuali SNR anjlok</li><li>Batas aman penghentian pengamatan saat senja astronomis (twilight)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Saat pengamatan berlanjut hingga menjelang fajar, latar langit melonjak cepat. Jika pengurangan anulus langit di Bab 5 memiliki bias kecil, lonjakan B_sky(t) akan menyuntikkan kelengkungan palsu di ekor kurva cahaya.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji korelasi latar: hitung koefisien korelasi r antara residu luar-gerhana dan B_sky(t); jika |r| &gt; 0,5 dan SNR turun di bawah batas, titik data di zona senja tersebut harus dipangkas.</p>
<h4>Contoh &amp; latihan</h4><p>Menjelang fajar, B_sky naik dari 150 ADU/px menjadi 3.500 ADU/px. Pada bintang target redup (F_* = 8.000 ADU), derau latar per piksel naik dari 12 ADU menjadi 59 ADU, membuat ralat fotometri membengkak dari 0,015 mag ke 0,065 mag dan residu berkorelasi r = +0,68 dengan B_sky. Titik data setelah batas B_sky &gt; 1.500 ADU dipotong dari analisis waktu minimum.</p><ul><li><strong>Latihan meniru:</strong> Hitung kenaikan derau latar dalam apertur n_pix = 28 px jika B_sky melonjak dari 200 ADU/px menjadi 1.800 ADU/px (gain = 1,0 e-/ADU).</li><li><strong>Latihan mengubah:</strong> Jelaskan mengapa awan cirrus tipis (abu-abu) jauh lebih aman bagi fotometri diferensial dibanding perubahan mendadak uap air di filter inframerah-dekat.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas kontrol mutu atmosfer pada segmen awal/akhir sesi pengamatan gerhana.</p>
<h4>Keterkaitan</h4><p>Kurva cahaya yang telah bersih dari artefak piksel, tren instrumen, dan efek atmosfer siap dinormalisasi pada Bab 7.</p>
<p><strong>Sumber:</strong> Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 7; Romanishin, W. (2006), Intro. Astronomical Photometry Using CCDs, Bab 7.</p>
</details>

<details>
<summary><h3>E. Ringkasan Audit Pra-Analisis: Checklist Kurva Cahaya Bersih</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjalankan daftar periksa mutu akhir pada deret waktu fotometri sebelum memasuki tahap normalisasi, perhitungan waktu minimum, dan pencocokan model.</p>
<h4>Poin bahasan</h4><ul><li>Verifikasi kolom wajib: BJD_TDB, &Delta;m_corr, &sigma;_m, X(t), FWHM(t), FLAG</li><li>Pengecekan tren luar-gerhana: kemiringan sisa &lt; 0,001 mag/jam</li><li>Penyimpanan versi bersih sebelum pelipatan fase</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sebelum mengukur kedalaman atau mencocokkan model fisis, berkas tabel deret waktu harus lulus pemeriksaan konsistensi: waktu terurut monoton dalam BJD_TDB, tidak ada NaN pada titik ber-FLAG = 0, dan residu bintang cek datar.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat lulus pra-analisis: |slope(out-of-eclipse)| &lt; 0,001 mag/jam, RMS_check &approx; &sigma;_prediksi, dan jumlah titik valid di gerhana N_ecl &ge; 15.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah tabel deret waktu berisi 142 baris diperiksa: waktu BJD_TDB terurut naik dari 2461294,2507 hingga 2461294,4580; 4 baris berawan telah diberi FLAG = 1; kemiringan luar-gerhana pada 60 titik adalah +0,0004 mag/jam (&lt; 0,001); RMS bintang cek = 0,0042 mag. Data dinyatakan siap untuk normalisasi di Bab 7.</p><ul><li><strong>Latihan meniru:</strong> Periksa apakah data dengan 50 titik luar-gerhana yang memiliki selisih rata-rata +0,012 mag selama 3 jam (+0,004 mag/jam) sudah layak lanjut ke Bab 7 atau perlu kembali ke subbab 6C.</li><li><strong>Latihan mengubah:</strong> Tuliskan 5 kolom minimal yang wajib ada pada berkas CSV kurva cahaya bersih sebelum dibagikan ke peneliti lain.</li></ul>
<h4>Batas Cakupan</h4><p>Menutup tahap reduksi dan koreksi atmosfer deret waktu (Bab 2–6).</p>
<h4>Keterkaitan</h4><p>Data bersih ini langsung masuk ke tahap normalisasi fluks relatif dan pelipatan fase pada Bab 7.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 6; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 10.</p>
</details>

</details>

<details>
<summary><h2>Bab 7: Normalisasi Kurva Cahaya ke Fluks Relatif dan Magnitudo Diferensial</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah magnitudo diferensial terkalibrasi menjadi fluks relatif ternormalisasi dan kurva terlipat fase untuk pengukuran geometri gerhana.</p>

<details>
<summary><h3>A. Penentuan Baseline Luar-Gerhana (Out-of-Eclipse Level)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan nilai referensi magnitudo atau fluks di luar gerhana secara objektif tanpa bias dari sayap gerhana maupun titik pencilan.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi rentang fase datar di luar gerhana primer dan sekunder</li><li>Pemilihan estimator kuat (median atau rata-rata terpotong sigma)</li><li>Propagasi ralat baseline ke kurva ternormalisasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>m_0 adalah magnitudo baseline luar-gerhana (mag), MAD_median adalah Median Absolute Deviation terhadap median, dan &Delta;m_norm = &Delta;m_corr - m_0 adalah magnitudo relatif terhadap tingkat terang maksimum sistem biner.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung m_0 = median(&Delta;m_corr pada fase kuadratur 0,20..0,30 dan 0,70..0,80). Ralat baku baseline median &sigma;_0 = 1,858 &times; MAD_median / sqrt(N_base) (dari &sigma; &approx; 1,4826 &times; MAD_median dan faktor efisiensi median 1,253) dengan N_base &gt; 0 dan sigma-clipping 3&sigma;.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 40 titik kuadratur diperoleh nilai tengah &Delta;m_corr = -0,4215 mag dan MAD_median = 0,0032 mag. Ralat baku baseline &sigma;_0 = 1,858 &times; 0,0032 / sqrt(40) = 0,00094 mag. Seluruh kurva digeser dengan mengurangi -0,4215 mag sehingga tingkat dasar tepat 0,0000 mag.</p><ul><li><strong>Latihan meniru:</strong> Hitung &sigma;_0 untuk 36 titik kuadratur dengan MAD_median = 0,0040 mag.</li><li><strong>Latihan mengubah:</strong> Jelaskan risiko memakai nilai minimum lokal &Delta;m_corr di luar gerhana sebagai m_0 pada sistem biner dengan efek elipsoidal kuat.</li></ul>
<h4>Batas Cakupan</h4><p>Fokus pada penentuan baseline empiris; pemodelan elipsoidal dibahas pada Bab 11.</p>
<h4>Keterkaitan</h4><p>Nilai m_0 menjadi nol acuan bagi konversi fluks relatif di Subbab 7B.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 6 & 7; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>B. Konversi Magnitudo Diferensial ke Fluks Relatif Ternormalisasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengonversi selisih magnitudo &Delta;m_norm menjadi fluks relatif F_rel beserta perambatan ralatnya untuk analisis kedalaman dan pencocokan model.</p>
<h4>Poin bahasan</h4><ul><li>Hubungan logaritmik magnitudo dan rasio fluks</li><li>Perambatan ketidakpastian linier untuk ralat kecil</li><li>Verifikasi konservasi skala saat fluks &lt; 1</li></ul>
<h4>Definisi &amp; notasi</h4><p>F_rel = F / F_0 adalah rasio fluks tak berdimensi terhadap fluks baseline F_0 (&gt; 0); saat di luar gerhana F_rel &approx; 1,000 dan saat gerhana 0 &lt; F_rel &lt; 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi: F_rel = 10^(-0,4 &times; &Delta;m_norm). Ralat fluks: &sigma;_F = (ln(10) / 2,5) &times; F_rel &times; &sigma;_m &approx; 0,9210 &times; F_rel &times; &sigma;_m, berlaku untuk &sigma;_m &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada dasar gerhana primer, &Delta;m_norm = +0,7520 mag dengan &sigma;_m = 0,0050 mag. Maka F_rel = 10^(-0,4 &times; 0,7520) = 0,5003. Ralat fluksnya &sigma;_F = 0,9210 &times; 0,5003 &times; 0,0050 = 0,0023.</p><ul><li><strong>Latihan meniru:</strong> Hitung F_rel dan &sigma;_F jika &Delta;m_norm = +0,4000 mag dan &sigma;_m = 0,0080 mag.</li><li><strong>Latihan mengubah:</strong> Buktikan bahwa perubahan magnitudo +0,7526 mag bersesuaian dengan penurunan fluks tepat separuh (F_rel = 0,5000).</li></ul>
<h4>Batas Cakupan</h4><p>Membahas konversi aljabar fluks relatif; kalibrasi fluks mutlak dalam erg/s/cm^2 di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Fluks relatif F_rel digunakan langsung dalam penaksiran rasio radius di Bab 12.</p>
<p><strong>Sumber:</strong> Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 10; Romanishin, W. (2006), Intro. Astronomical Photometry Using CCDs, Bab 7.</p>
</details>

<details>
<summary><h3>C. Pelipatan Fase Orbital (Phase Folding) dari Efemeris Awal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melipat data deret waktu dari beberapa malam pengamatan ke dalam satu siklus fase orbital [0, 1) atau [-0,5, 0,5).</p>
<h4>Poin bahasan</h4><ul><li>Definisi fase orbital &phi; dari epoch T_0 dan periode P</li><li>Konvensi rentang [-0,5, 0,5) agar gerhana primer terpusat di 0</li><li>Penanganan data lintas banyak siklus (epoch E)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fase &phi; adalah pecahan siklus orbital tak berdimensi; T_0 adalah waktu minimum primer acuan (BJD_TDB) dan P adalah periode orbital (hari, P &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung fase mentah u = (T - T_0) / P untuk P &gt; 0, lalu &phi; = u - floor(u). Untuk memusatkan gerhana primer di nol, jika &phi; &ge; 0,5 maka geser menjadi &phi; - 1 sehingga -0,5 &le; &phi; &lt; 0,5.</p>
<h4>Contoh &amp; latihan</h4><p>Diketahui T_0 = 2461000,2000 BJD_TDB dan P = 2,86731 hari. Sebuah titik pada T = 2461294,1000 memiliki u = 293,9000 / 2,86731 = 102,4999. Pecahannya &phi; = 0,4999 (tepat mendekati gerhana sekunder di fase 0,5).</p><ul><li><strong>Latihan meniru:</strong> Hitung fase &phi; dalam rentang [-0,5, 0,5) untuk T = 2461295,5337 jika T_0 = 2461000,2000 dan P = 2,86731 hari.</li><li><strong>Latihan mengubah:</strong> Mengapa pelipatan fase dengan periode P yang meleset 0,001 hari pada rentang 100 siklus menghasilkan gerhana yang melebar dan kabur?</li></ul>
<h4>Batas Cakupan</h4><p>Hanya membahas pelipatan fase dengan efemeris konstan; revisi periode ada di Bab 9.</p>
<h4>Keterkaitan</h4><p>Kurva terlipat fase ini menjadi masukan untuk evaluasi asimetri dan penyelarasan banyak malam.</p>
<p><strong>Sumber:</strong> Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10; Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5.</p>
</details>

<details>
<summary><h3>D. Penanganan Offset Antar-Malam dan Penyelarasan Multi-Sesi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyelaraskan kurva cahaya dari malam atau instrumen berbeda dengan mengoreksi pergeseran nol-titik magnitudo.</p>
<h4>Poin bahasan</h4><ul><li>Penyebab offset antar-malam (pergantian bintang pembanding atau perubahan posisi CCD)</li><li>Metode penyelarasan berdasarkan overlap fase luar-gerhana</li><li>Larangan mengubah skala amplitudo pada filter yang sama</li></ul>
<h4>Definisi &amp; notasi</h4><p>&delta;m_sesi adalah pergeseran konstan (mag) yang ditambahkan pada seluruh data sesi ke-k agar baseline kuadraturnya berimpit dengan sesi referensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk sesi k dengan N_k titik kuadratur (&gt; 0), hitung &delta;m_k = median(&Delta;m_ref) - median(&Delta;m_k,kuadratur). Terapkan &Delta;m_sesi,k = &Delta;m_k + &delta;m_k dengan ralat gabungan &sigma;_gab = sqrt(&sigma;_k^2 + &sigma;_offset^2).</p>
<h4>Contoh &amp; latihan</h4><p>Malam 1 (referensi) memiliki baseline -0,4215 mag, sedangkan Malam 2 memakai bintang pembanding berbeda sehingga baseline-nya +0,1185 mag. Nilai &delta;m_2 = -0,4215 - 0,1185 = -0,5400 mag ditambahkan ke seluruh Malam 2.</p><ul><li><strong>Latihan meniru:</strong> Hitung &delta;m_3 jika baseline referensi 0,0000 mag dan median kuadratur Malam 3 adalah +0,0240 mag.</li><li><strong>Latihan mengubah:</strong> Kapan dua sesi dari filter berbeda (misalnya V dan R) dilarang digabung ke dalam satu kurva normalisasi?</li></ul>
<h4>Batas Cakupan</h4><p>Berlaku untuk penggabungan sesi pada filter pita lebar yang identik.</p>
<h4>Keterkaitan</h4><p>Hasil penyelarasan antar-malam menjaga keutuhan kurva saat di-binning di Subbab 7E.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 1 & 2; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

<details>
<summary><h3>E. Binning Fase dan Estimasi Kurva Rata-Rata Tanpa Merusak Dasar Gerhana</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melakukan binning fase secara aman untuk visualisasi dan inisiasi model tanpa mendistorsi kemiringan ingress/egress.</p>
<h4>Poin bahasan</h4><ul><li>Pemilihan lebar bin &Delta;&phi; terhadap laju perubahan fluks</li><li>Bobot invers varians (1 / &sigma;_i^2) dalam satu bin</li><li>Peringatan terhadap binning saat pengukuran T_min</li></ul>
<h4>Definisi &amp; notasi</h4><p>&Delta;&phi; adalah lebar bin fase; w_i = 1 / &sigma;_i^2 (&sigma;_i &gt; 0) adalah bobot statistik tiap titik pengamatan ke-i di dalam bin.</p>
<h4>Rumus &amp; prosedur</h4><p>Rata-rata berbobot bin: F_bin = sum(w_i &times; F_i) / sum(w_i) dengan sum(w_i) &gt; 0, dan ralat bin &sigma;_bin = 1 / sqrt(sum(w_i)). Syarat aman: &Delta;&phi; &lt; 0,1 &times; &tau;/P agar lereng ingress tidak melandai.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah bin fase lebar &Delta;&phi; = 0,002 berisi 4 titik dengan F_rel = (0,801; 0,798; 0,804; 0,797) dan &sigma;_i seragam 0,004. Rata-ratanya F_bin = 0,8000 dengan &sigma;_bin = 0,004 / sqrt(4) = 0,0020.</p><ul><li><strong>Latihan meniru:</strong> Hitung F_bin dan &sigma;_bin jika satu bin berisi 9 titik ber-ralat seragam &sigma;_i = 0,006 dengan rata-rata fluks 0,650.</li><li><strong>Latihan mengubah:</strong> Jelaskan mengapa penentuan waktu minimum (Bab 8) harus memakai data mentah tak-terbinning, bukan kurva hasil binning.</li></ul>
<h4>Batas Cakupan</h4><p>Membahas binning fase untuk kurva terlipat, bukan perataan deret waktu mentah.</p>
<h4>Keterkaitan</h4><p>Kurva ternormalisasi siap diukur waktu minimumnya pada Bab 8.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 6 & 7; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 10.</p>
</details>

</details>

<details>
<summary><h2>Bab 8: Penentuan Waktu Minimum Gerhana: Metode Kwee-van Woerden dan Pencocokan Polinomial</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu penentuan waktu minimum gerhana T_min beserta ketidakpastiannya secara objektif menggunakan metode Kwee-van Woerden dan pencocokan fungsi.</p>

<details>
<summary><h3>A. Prinsip Simetri Lipatan dan Metode Kwee-van Woerden (KvW)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan metode Kwee-van Woerden untuk menentukan T_min pada kurva gerhana yang simetris.</p>
<h4>Poin bahasan</h4><ul><li>Asumsi simetri cabang turun (ingress) dan naik (egress)</li><li>Interpolasi nilai pada kisi waktu seragam</li><li>Minimasi jumlah kuadrat selisih S(T) terhadap sumbu lipat T</li></ul>
<h4>Definisi &amp; notasi</h4><p>T_min adalah momen tengah gerhana (BJD_TDB); S(T) = sum((m_k - m'_k)^2) adalah jumlah kuadrat selisih magnitudo antara titik berjarak sama di kiri dan kanan sumbu T.</p>
<h4>Rumus &amp; prosedur</h4><p>Dekati S(T) di sekitar tebakan awal dengan parabola S(T) = a &times; T^2 + b &times; T + c (a &gt; 0). Minimum eksak dicapai pada T_min = -b / (2 &times; a) untuk a &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada uji 3 sumbu lipat di sekitar t_0 = 2461294,3500, diperoleh S(t_0) = a(t-t_0)^2 + b(t-t_0) + c dengan a = 18500 hari^-2 dan b = -14,8 hari^-1. Pergeseran (t - t_0) = -(-14,8)/(2 &times; 18500) = +0,00040 hari, sehingga T_min = 2461294,35040 BJD_TDB.</p><ul><li><strong>Latihan meniru:</strong> Hitung T_min jika t_0 = 2461300,4000, a = 12000 hari^-2, dan b = +9,6 hari^-1.</li><li><strong>Latihan mengubah:</strong> Apa yang terjadi pada kurva S(T) apabila pengamatan hanya mencakup cabang turun (ingress) tanpa cabang naik (egress)?</li></ul>
<h4>Batas Cakupan</h4><p>Berlaku untuk kurva gerhana simetris dengan liputan kedua cabang ingress dan egress.</p>
<h4>Keterkaitan</h4><p>Nilai T_min memerlukan estimasi ralat statistik yang dihitung di Subbab 8B.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 1 & 2; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

<details>
<summary><h3>B. Perhitungan Ralat Waktu Minimum KvW dan Batas Keandalannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung ralat T_min dari kelengkungan kurva S(T) serta memverifikasi keandalannya terhadap derau fotometri.</p>
<h4>Poin bahasan</h4><ul><li>Rumus klasik ralat KvW dari kelengkungan parabola S(T)</li><li>Rumus ekspektasi ralat dari kedalaman, durasi, dan derau</li><li>Keterbatasan ralat KvW pada data berderau merah</li></ul>
<h4>Definisi &amp; notasi</h4><p>&sigma;_T adalah ketidakpastian waktu minimum (hari); Z adalah jumlah pasangan titik independen pada sisi gerhana (Z &gt; 1); &mu; adalah derau fotometri rata-rata (mag atau fluks).</p>
<h4>Rumus &amp; prosedur</h4><p>Ralat KvW klasik: &sigma;_T = sqrt((4 &times; a &times; c - b^2) / (4 &times; a^2 &times; (Z - 1))) dengan a &gt; 0 dan Z &gt; 1. Estimasi teoretis: &sigma;_T,teori = &mu; &times; &tau; / (2 &times; &Delta;F &times; sqrt(n)) dengan &Delta;F &gt; 0 dan n &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk gerhana dengan &Delta;F = 0,40, durasi lereng &tau; = 0,080 hari, derau &mu; = 0,0040, dan n = 36 titik di lereng, diperoleh &sigma;_T,teori = 0,0040 &times; 0,080 / (2 &times; 0,40 &times; 6) = 0,000067 hari (sekitar 5,8 detik).</p><ul><li><strong>Latihan meniru:</strong> Hitung &sigma;_T,teori jika &mu; = 0,0080, &tau; = 0,060 hari, &Delta;F = 0,30, dan n = 25.</li><li><strong>Latihan mengubah:</strong> Mengapa ralat KvW klasik sering dinilai terlalu optimis (terlalu kecil) bila titik-titik asli diinterpolasi terlalu rapat?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas ralat statistik internal; ralat sistematis akibat asimetri dibahas di Subbab 8E.</p>
<h4>Keterkaitan</h4><p>Ralat &sigma;_T digunakan sebagai bobot dalam analisis diagram O-C di Bab 9.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3; Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>C. Pencocokan Polinomial Berbobot di Sekitar Dasar Gerhana</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan T_min dengan mencocokkan polinomial derajat 2 atau 4 pada inti gerhana beserta matriks kovariansnya.</p>
<h4>Poin bahasan</h4><ul><li>Pemilihan rentang waktu di sekitar dasar gerhana (parabola untuk ujung V, derajat 4 untuk dasar datar)</li><li>Regresi kuadrat terkecil berbobot w_i = 1 / &sigma;_i^2</li><li>Penentuan titik ekstrem dan ralat dari turunan pertama</li></ul>
<h4>Definisi &amp; notasi</h4><p>Polinomial kuadratik m(t) = p_0 + p_1 &times; (t - t_0) + p_2 &times; (t - t_0)^2 (p_2 &lt; 0 dalam magnitudo agar cekung ke bawah) memiliki puncak magnitudo pada t_min = t_0 - p_1 / (2 &times; p_2).</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat perlu minimum fluks (puncak magnitudo): dm/dt = p_1 + 2 &times; p_2 &times; (t - t_0) = 0 dengan p_2 &ne; 0. Ralat: &sigma;_t = sqrt((&sigma;_p1 / (2 &times; p_2))^2 + (p_1 &times; &sigma;_p2 / (2 &times; p_2^2))^2) saat kovarians diabaikan.</p>
<h4>Contoh &amp; latihan</h4><p>Sebanyak 25 titik di sekitar dasar gerhana dicocokkan dengan t_0 = 2461294,3500 menghasilkan p_1 = +0,080 mag/hari (&sigma;_p1 = 0,008) dan p_2 = -200 mag/hari^2 (&sigma;_p2 = 5). Maka t_min = 2461294,3500 - 0,080 / (-400) = 2461294,35020 dengan &sigma;_t &approx; 0,00002 hari.</p><ul><li><strong>Latihan meniru:</strong> Tentukan t_min jika t_0 = 2461310,2000, p_1 = -0,060 mag/hari, dan p_2 = -150 mag/hari^2.</li><li><strong>Latihan mengubah:</strong> Mengapa polinomial kuadratik gagal memodelkan dasar gerhana total yang datar lebar, dan bagaimana mengatasinya?</li></ul>
<h4>Batas Cakupan</h4><p>Fokus pada polinomial lokal; pemodelan fisis penuh dibahas di Bab 13.</p>
<h4>Keterkaitan</h4><p>Metode polinomial menjadi pembanding langsung bagi metode bisector di Subbab 8D.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 6 & 7; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>D. Metode Bisector dan Pencocokan Gaussian/Voigt untuk Gerhana Parsial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggunakan metode garis tengah (bisector) dan fungsi analitik simetris pada kurva gerhana berbentuk V atau lonceng.</p>
<h4>Poin bahasan</h4><ul><li>Konstruksi garis mendatar pada beberapa tingkat fluks F_j</li><li>Penghitungan titik tengah t_mid(F_j) = (t_in(F_j) + t_eg(F_j)) / 2</li><li>Pencocokan profil Gaussian terbalik pada fluks relatif</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bisector adalah lokus titik tengah waktu antara cabang ingress dan egress pada tingkat fluks yang sama; untuk kurva simetris sempurna, bisector berupa garis vertikal t_mid(F) = T_min.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk k tingkat fluks (k &ge; 5) di rentang 20%..80% kedalaman, hitung T_min = rata-rata(t_mid,j) dan simpangan baku &sigma;_T = std(t_mid,j) / sqrt(k) dengan k &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kedalaman 30%, 50%, dan 70%, titik tengah pasangan ingress-egress terukur di 2461294,3510; 2461294,3512; dan 2461294,3508. Nilai T_min = 2461294,3510 dengan &sigma;_T = 0,0002 / sqrt(3) = 0,00012 hari.</p><ul><li><strong>Latihan meniru:</strong> Hitung T_min dan &sigma;_T dari empat tingkat bisector: 0,4102; 0,4106; 0,4104; dan 0,4108 (di atas BJD 2461300).</li><li><strong>Latihan mengubah:</strong> Bagaimana bentuk kurva bisector jika cabang egress mengalami peredupan tambahan akibat bintik bintang dingin?</li></ul>
<h4>Batas Cakupan</h4><p>Hanya membahas estimasi T_min secara geometris dari bisector.</p>
<h4>Keterkaitan</h4><p>Kasus asimetri yang terdeteksi oleh kemiringan bisector ditangani khusus di Subbab 8E.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3; Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>E. Penanganan Gerhana Asimetris dan Pelaporan Standar Waktu Minimum</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali bias waktu minimum akibat asimetri kurva (efek O'Connell atau bintik) serta menyusun format laporan standar.</p>
<h4>Poin bahasan</h4><ul><li>Deteksi kemiringan bisector atau perbedaan kemiringan ingress vs egress</li><li>Pembandingan T_min antara KvW, polinomial, dan model penuh</li><li>Format pelaporan BJD_TDB beserta tipe gerhana (I/II) dan filter</li></ul>
<h4>Definisi &amp; notasi</h4><p>&Delta;t_asim = t_mid(atas) - t_mid(bawah) mengukur pergeseran bisector akibat asimetri; tipe I menandakan gerhana primer dan tipe II menandakan gerhana sekunder.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika |&Delta;t_asim| &gt; 3 &times; &sigma;_T, laporkan ralat sistematis gabungan &sigma;_tot = sqrt(&sigma;_stat^2 + (&Delta;t_asim / 2)^2) dan catat tipe gerhana serta pita filter.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah gerhana memiliki &sigma;_stat = 0,00010 hari, tetapi bisector bergeser &Delta;t_asim = 0,00080 hari akibat bintik bintang. Ralat gabungan menjadi &sigma;_tot = sqrt(0,00010^2 + 0,00040^2) = 0,00041 hari.</p><ul><li><strong>Latihan meniru:</strong> Hitung &sigma;_tot jika &sigma;_stat = 0,00015 hari dan pergeseran bisector &Delta;t_asim = 0,00060 hari.</li><li><strong>Latihan mengubah:</strong> Mengapa pelaporan waktu minimum wajib mencantumkan tipe (primer I atau sekunder II) saat menganalisis bintang biner eksentrik?</li></ul>
<h4>Batas Cakupan</h4><p>Menutup prosedur pengukuran T_min tunggal sebelum analisis deret banyak epoch.</p>
<h4>Keterkaitan</h4><p>Kumpulan nilai T_min beserta &sigma;_tot menjadi input utama diagram O-C pada Bab 9.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7 & 9; Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2.</p>
</details>

</details>

<details>
<summary><h2>Bab 9: Diagram O-C (Observed minus Calculated), Revisi Efemeris, dan Perubahan Periode</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penggunaan kumpulan T_min untuk membangun diagram O-C, merevisi efemeris linier, dan mendeteksi perubahan periode orbital.</p>

<details>
<summary><h3>A. Perhitungan Siklus E dan Nilai O - C dari Efemeris Referensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung nomor siklus E dan selisih waktu (O - C) secara akurat untuk setiap waktu minimum pengamatan.</p>
<h4>Poin bahasan</h4><ul><li>Penentuan bilangan bulat siklus E terdekat</li><li>Penghitungan T_calc = T_0 + E &times; P_0</li><li>Interpretasi tanda positif dan negatif pada O - C</li></ul>
<h4>Definisi &amp; notasi</h4><p>E adalah bilangan bulat siklus orbital sejak epoch T_0 (E = 0 untuk gerhana primer, E = setengah bulat n + 0,5 hanya bila sekunder diuji pada orbit lingkaran); O - C = T_obs - T_calc (hari atau menit).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung E = round((T_obs - T_0) / P_0) untuk P_0 &gt; 0, lalu T_calc = T_0 + E &times; P_0 dan (O - C) = T_obs - T_calc. Syarat sah: |O - C| &lt; 0,25 &times; P_0 agar tidak salah hitung siklus.</p>
<h4>Contoh &amp; latihan</h4><p>Diketahui T_0 = 2460000,1000 BJD_TDB dan P_0 = 1,50000 hari. Pengamatan pada T_obs = 2461200,1150 memberi (T_obs - T_0) / P_0 = 800,010, sehingga E = 800. Nilai T_calc = 2461200,1000 dan O - C = +0,0150 hari (+21,6 menit).</p><ul><li><strong>Latihan meniru:</strong> Hitung E dan O - C dalam menit untuk T_obs = 2461500,0920 jika T_0 = 2460000,1000 dan P_0 = 1,50000 hari.</li><li><strong>Latihan mengubah:</strong> Bagaimana akibatnya terhadap diagram O-C jika nilai E meleset 1 siklus pada sekumpulan data berjarak 5 tahun?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas konstruksi dasar O - C; analisis dinamis lanjut dibahas pada subbab berikutnya.</p>
<h4>Keterkaitan</h4><p>Kumpulan pasangan (E, O - C) dianalisis tren liniernya di Subbab 9B.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 1 & 2; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

<details>
<summary><h3>B. Revisi Efemeris Linier Menggunakan Regresi Kuadrat Terkecil Berbobot</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memperbarui nilai T_0 dan periode P beserta ketidakpastiannya dari tren garis lurus pada diagram O-C.</p>
<h4>Poin bahasan</h4><ul><li>Makna fisik kemiringan dan titik potong garis O - C</li><li>Regresi linier berbobot w_i = 1 / &sigma;_i^2</li><li>Pembaruan parameter efemeris baru T_0,baru dan P_baru</li></ul>
<h4>Definisi &amp; notasi</h4><p>Model O - C linier: (O - C)_i = &Delta;T_0 + &Delta;P &times; E_i, dengan &Delta;T_0 sebagai koreksi epoch awal dan &Delta;P sebagai koreksi periode orbital.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan regresi berbobot w_i = 1 / &sigma;_i^2 (&sigma;_i &gt; 0), diperoleh &Delta;T_0 dan &Delta;P. Efemeris baru: T_0,baru = T_0 + &Delta;T_0 dan P_baru = P_0 + &Delta;P.</p>
<h4>Contoh &amp; latihan</h4><p>Diagram O-C pada rentang E = 0..1000 menunjukkan tren lurus dengan titik potong &Delta;T_0 = +0,0020 hari (&sigma; = 0,0003) dan kemiringan &Delta;P = +0,000015 hari/siklus (&sigma; = 0,000001). Maka P_baru = P_0 + 0,000015 hari.</p><ul><li><strong>Latihan meniru:</strong> Hitung T_0,baru dan P_baru jika T_0 = 2460000,1000, P_0 = 1,500000, &Delta;T_0 = -0,0012 hari, dan &Delta;P = +0,000008 hari/siklus.</li><li><strong>Latihan mengubah:</strong> Mengapa titik pengamatan CCD modern ber-ralat 0,0001 hari diberi bobot jauh lebih besar daripada data visual ber-ralat 0,01 hari?</li></ul>
<h4>Batas Cakupan</h4><p>Hanya membahas perbaikan efemeris linier; bentuk parabola ditangani di Subbab 9C.</p>
<h4>Keterkaitan</h4><p>Efemeris yang telah direvisi memastikan kelengkungan O-C yang tersisa adalah efek fisik.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7 & 9; Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2.</p>
</details>

<details>
<summary><h3>C. Tren Kuadratik O-C dan Perhitungan Laju Perubahan Periode (dP/dt)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan diagram O-C berbentuk parabola untuk mengukur laju pertambahan atau penyusutan periode orbital dP/dt.</p>
<h4>Poin bahasan</h4><ul><li>Bentuk parabola O - C = &Delta;T_0 + &Delta;P &times; E + Q &times; E^2</li><li>Hubungan koefisien kuadratik Q dengan dP/dt</li><li>Uji statistik signifikansi kelengkungan (F-test / BIC)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Q adalah koefisien kuadratik (hari/siklus^2); Q &gt; 0 menandakan periode bertambah seiring waktu, sedangkan Q &lt; 0 menandakan periode menyusut.</p>
<h4>Rumus &amp; prosedur</h4><p>Model kuadratik: O - C = &Delta;T_0 + &Delta;P &times; E + Q &times; E^2. Laju perubahan periode: dP/dt = (2 &times; Q) / P (dalam hari/hari), atau per tahun: (dP/dt)_thn = (2 &times; Q / P) &times; 365,25 untuk P &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pencocokan kuadratik pada sistem biner dengan P = 2,0 hari menghasilkan Q = +2,5e-9 hari/siklus^2. Maka dP/dt = (2 &times; 2,5e-9) / 2,0 = +2,5e-9 hari/hari, atau +9,13e-7 hari/tahun (sekitar +0,079 detik/tahun).</p><ul><li><strong>Latihan meniru:</strong> Hitung laju perubahan periode dalam detik/tahun jika P = 1,5 hari dan Q = -1,8e-9 hari/siklus^2.</li><li><strong>Latihan mengubah:</strong> Apa implikasi fisis dari tren O-C kuadratik positif vs negatif pada sistem biner yang mengalami transfer massa (rujuk Buku 07)?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas pengukuran empiris dP/dt dari kurva cahaya; teori transfer massa ada di Buku 07.</p>
<h4>Keterkaitan</h4><p>Laju dP/dt terukur menjadi pembanding bagi efek periodik pada Subbab 9D.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 1 & 2; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

<details>
<summary><h3>D. Variasi Periodik pada O-C: Efek Waktu-Cahaya (LTTE) dan Presesi Apsidal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali pola sinusoidal pada diagram O-C dan membedakan secara observasional antara benda ketiga dan gerak apsidal.</p>
<h4>Poin bahasan</h4><ul><li>Pola sinusoidal identik pada gerhana primer dan sekunder (efek benda ketiga / LTTE)</li><li>Pola sinusoidal berlawanan fase antara primer dan sekunder (gerak apsidal)</li><li>Amplitudo waktu-cahaya A_LTTE = a_12 &times; sin(i_3) / c</li></ul>
<h4>Definisi &amp; notasi</h4><p>LTTE (Light-Travel Time Effect) adalah pergeseran waktu kedatangan cahaya karena bintang biner mengorbit pusat massa bersama benda ketiga; gerak apsidal adalah rotasi sumbu orbit elips.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada LTTE, (O - C)_I dan (O - C)_II berosilasi sefase. Pada presesi apsidal (e &gt; 0), (O - C)_I dan (O - C)_II berosilasi berlawanan fase sebesar 180 derajat.</p>
<h4>Contoh &amp; latihan</h4><p>Pengamatan 15 tahun menunjukkan O-C gerhana primer dan sekunder sama-sama membentuk gelombang sinus beramplitudo 0,012 hari dan periode 8,5 tahun. Karena keduanya sefase, penyebabnya konsisten dengan LTTE benda ketiga.</p><ul><li><strong>Latihan meniru:</strong> Jika gerhana primer terlambat +0,020 hari sementara gerhana sekunder maju -0,020 hari pada epoch yang sama, mekanisme mana yang bekerja?</li><li><strong>Latihan mengubah:</strong> Mengapa gerhana sekunder pada sistem biner eksentrik tidak berada tepat di fase 0,500?</li></ul>
<h4>Batas Cakupan</h4><p>Hanya membahas identifikasi pola O-C secara observasional; dinamika orbit tiga benda di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Pemahaman posisi fase gerhana sekunder mengantar pada pengukuran geometri di Bab 10.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3; Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>E. Evaluasi Kualitas Data Historis dan Kesalahan Umum Analisis O-C</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyaring data literatur pada diagram O-C agar kesimpulan perubahan periode tidak dipicu oleh bias waktu lama.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan akurasi data visual, fotografis, fotoelektrik, dan CCD</li><li>Kesalahan konversi JD_UTC vs HJD vs BJD_TDB pada arsip lama</li><li>Pencegahan overfitting parabola pada rentang E yang terlalu pendek</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bias sistematis arsip adalah selisih skala waktu (misalnya selisih TT - UTC yang berubah tiap dekade) yang dapat meniru kelengkungan kecil O-C.</p>
<h4>Rumus &amp; prosedur</h4><p>Kriteria kelayakan kurva O-C kuadratik: rentang waktu total T_span &gt; 10 tahun dan pengurangan chi^2 tereduksi signifikan dengan |Q| &gt; 3 &times; &sigma;_Q.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah fit kuadratik pada data 2 tahun menghasilkan Q = (4,2 +/- 3,8)e-9. Karena |Q| / &sigma;_Q = 1,1 (&lt; 3) dan T_span &lt; 10 tahun, klaim perubahan periode ditolak dan efemeris linier dipertahankan.</p><ul><li><strong>Latihan meniru:</strong> Sebuah data baru menghasilkan Q = (-6,0 +/- 1,2)e-9 dalam rentang 18 tahun. Apakah perubahan periode signifikan secara 3-sigma?</li><li><strong>Latihan mengubah:</strong> Mengapa penggabungan data lama dalam HJD dan data baru dalam BJD_TDB tanpa konversi bisa menggeser O-C hingga puluhan detik?</li></ul>
<h4>Batas Cakupan</h4><p>Menutup analisis deret waktu jangka panjang sebelum masuk ke pengukuran bentuk satu siklus.</p>
<h4>Keterkaitan</h4><p>Efemeris presisi ini dipakai untuk memetakan waktu kontak gerhana di Bab 10.</p>
<p><strong>Sumber:</strong> Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10; Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5.</p>
</details>

</details>

<details>
<summary><h2>Bab 10: Pengukuran Geometri Dasar dari Kurva: Waktu Kontak, Durasi, dan Kedalaman Gerhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini merupakan inti pembacaan kurva gerhana: menentukan empat waktu kontak, menghitung durasi total serta durasi totalitas, dan mengukur kedalaman primer serta sekunder.</p>

<details>
<summary><h3>A. Identifikasi Empat Waktu Kontak (t_1, t_2, t_3, t_4) pada Kurva Gerhana</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengidentifikasi keempat waktu kontak geometri gerhana secara akurat pada kurva fluks relatif.</p>
<h4>Poin bahasan</h4><ul><li>Definisi t_1 (awal ingress) dan t_2 (awal totalitas/annular)</li><li>Definisi t_3 (akhir totalitas/annular) dan t_4 (akhir egress)</li><li>Ketiadaan t_2 dan t_3 yang terpisah pada gerhana parsial</li></ul>
<h4>Definisi &amp; notasi</h4><p>t_1 dan t_4 adalah kontak luar (awal dan akhir gerhana); t_2 dan t_3 adalah kontak dalam (awal dan akhir fase dasar datar pada gerhana total atau annular).</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan perpotongan garis ekstensi lereng ingress dengan garis baseline F_rel = 1 untuk menaksir t_1, dan dengan garis dasar datar F_min untuk t_2; lakukan hal serupa untuk t_3 dan t_4 pada egress.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kurva Algol berdasar datar, garis lereng ingress memotong F_rel = 1,000 pada fase -0,062 (t_1) dan memotong dasar F_min = 0,480 pada fase -0,012 (t_2). Sisi egress memotong pada +0,012 (t_3) dan +0,062 (t_4).</p><ul><li><strong>Latihan meniru:</strong> Jika t_1 = 2461294,2500 dan t_4 = 2461294,4500 pada gerhana parsial, mengapa kontak t_2 dan t_3 tidak dapat diukur secara terpisah?</li><li><strong>Latihan mengubah:</strong> Bagaimana efek limb darkening membulatkan sudut tajam pada t_1..t_4 sehingga garis lurus hanya memberi aproksimasi?</li></ul>
<h4>Batas Cakupan</h4><p>Fokus pada pengukuran waktu kontak empiris dari kurva cahaya.</p>
<h4>Keterkaitan</h4><p>Keempat waktu kontak ini dipakai langsung menghitung durasi gerhana di Subbab 10B.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 6 & 7; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>B. Perhitungan Durasi Total (D) dan Durasi Totalitas (d) beserta Ralatnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung durasi total D, durasi dasar datar d, serta mengubahnya ke satuan waktu dan satuan fase orbital.</p>
<h4>Poin bahasan</h4><ul><li>Rumus durasi total D = t_4 - t_1</li><li>Rumus durasi totalitas d = t_3 - t_2</li><li>Konversi fase ke jam/hari dan perambatan ralat</li></ul>
<h4>Definisi &amp; notasi</h4><p>D adalah durasi penuh gerhana dari kontak pertama hingga keempat (hari atau fase); d adalah durasi fase konstan (totalitas/annular) di dasar gerhana (0 &le; d &lt; D).</p>
<h4>Rumus &amp; prosedur</h4><p>D = t_4 - t_1 dan d = t_3 - t_2, dengan ralat &sigma;_D = sqrt(&sigma;_t1^2 + &sigma;_t4^2). Dalam fase: &Delta;&phi;_D = D / P dan &Delta;&phi;_d = d / P (P &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Diketahui t_1 = 2461294,2500, t_2 = 2461294,3200, t_3 = 2461294,3800, t_4 = 2461294,4500 (ralat tiap kontak 0,0015 hari). Maka D = 0,2000 hari (4,80 jam) dengan &sigma;_D = 0,0021 hari, dan d = 0,0600 hari (1,44 jam).</p><ul><li><strong>Latihan meniru:</strong> Hitung D, d, dan &Delta;&phi;_D jika P = 2,50 hari, t_1 = 0,100 hari, t_2 = 0,140 hari, t_3 = 0,160 hari, dan t_4 = 0,200 hari.</li><li><strong>Latihan mengubah:</strong> Apa arti fisis rasio d / D yang mendekati 1 dibanding d / D = 0?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas definisi dan perhitungan aljabar durasi D dan d.</p>
<h4>Keterkaitan</h4><p>Selisih D - d mendefinisikan durasi ingress dan egress di Subbab 10C.</p>
<p><strong>Sumber:</strong> Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10; Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5.</p>
</details>

<details>
<summary><h3>C. Durasi Ingress dan Egress (&tau;) serta Uji Simetri Durasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengukur durasi cabang turun (&tau;_in) dan cabang naik (&tau;_eg) serta menguji apakah orbit bersifat eksentrik atau terganggu.</p>
<h4>Poin bahasan</h4><ul><li>Perhitungan &tau;_in = t_2 - t_1 dan &tau;_eg = t_4 - t_3</li><li>Durasi lereng rata-rata &tau; = (D - d) / 2</li><li>Uji perbedaan durasi gerhana primer vs sekunder</li></ul>
<h4>Definisi &amp; notasi</h4><p>&tau;_in adalah waktu transisi masuk gerhana, &tau;_eg adalah waktu keluar gerhana; pada orbit lingkaran tanpa asimetri berlaku &tau;_in = &tau;_eg = (D - d) / 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung &tau;_in = t_2 - t_1 dan &tau;_eg = t_4 - t_3. Uji eksentrisitas dari rasio durasi primer D_1 vs sekunder D_2: jika |D_2 - D_1| &gt; 3 &times; sqrt(&sigma;_D1^2 + &sigma;_D2^2), maka e &times; sin(&omega;) &ne; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Dari contoh Subbab 10B, &tau;_in = 2461294,3200 - 2461294,2500 = 0,0700 hari dan &tau;_eg = 2461294,4500 - 2461294,3800 = 0,0700 hari. Karena &tau;_in = &tau;_eg, gerhana terkonfirmasi simetris secara durasi.</p><ul><li><strong>Latihan meniru:</strong> Hitung &tau;_in dan &tau;_eg jika t_1 = 10,120, t_2 = 10,165, t_3 = 10,205, dan t_4 = 10,255 hari.</li><li><strong>Latihan mengubah:</strong> Mengapa gerhana sekunder bisa berdurasi lebih lama daripada gerhana primer pada orbit elips (e &gt; 0)?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas pengukuran &tau; dari kurva cahaya; penurunan relasi Kepler ada di Buku 07.</p>
<h4>Keterkaitan</h4><p>Nilai &tau; langsung masuk ke rumus estimasi ralat KvW dan pemodelan trapesium.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 1 & 2; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

<details>
<summary><h3>D. Pengukuran Kedalaman Gerhana Primer (&Delta;m_1, &Delta;F_1)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengukur kedalaman gerhana primer secara akurat baik dalam magnitudo maupun fraksi kehilangan fluks beserta ralatnya.</p>
<h4>Poin bahasan</h4><ul><li>Pengukuran F_min,1 pada dasar gerhana primer</li><li>Konversi kedalaman fluks &Delta;F_1 = 1 - F_min,1 dan magnitudo &Delta;m_1</li><li>Penggunaan rata-rata datar vs minimum fungsi fit</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kedalaman primer adalah penurunan kecerlangan terbesar saat bintang bersuhu permukaan lebih tinggi (atau lebih terang) tertutup oleh pasangannya.</p>
<h4>Rumus &amp; prosedur</h4><p>&Delta;F_1 = 1 - F_min,1 dengan ralat &sigma;_&Delta;F1 = sqrt(&sigma;_base^2 + &sigma;_min1^2). Dalam magnitudo: &Delta;m_1 = -2,5 &times; log10(F_min,1) untuk F_min,1 &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada dasar datar gerhana primer, 18 titik menghasilkan rata-rata F_min,1 = 0,4800 dengan ralat baku 0,0015 dan ralat baseline 0,0006. Maka &Delta;F_1 = 0,5200 +/- 0,0016, atau &Delta;m_1 = -2,5 &times; log10(0,4800) = +0,797 mag.</p><ul><li><strong>Latihan meniru:</strong> Hitung &Delta;F_1 dan &Delta;m_1 jika F_min,1 = 0,6400 dengan ralat 0,0020 dan ralat baseline 0,0010.</li><li><strong>Latihan mengubah:</strong> Mengapa pengambilan satu titik paling rendah saja sebagai F_min,1 menghasilkan bias kedalaman yang lebih dalam dari aslinya?</li></ul>
<h4>Batas Cakupan</h4><p>Hanya membahas kedalaman primer teramati; koreksi kontaminasi cahaya bintang ketiga dibahas di Bab 13.</p>
<h4>Keterkaitan</h4><p>Kedalaman primer dibandingkan dengan kedalaman sekunder pada Subbab 10E.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 6 & 7; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>E. Pengukuran Kedalaman Gerhana Sekunder (&Delta;m_2, &Delta;F_2) dan Rasio Kedalaman</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengukur kedalaman gerhana sekunder (termasuk yang dangkal) dan menghitung rasio kedalaman primer terhadap sekunder.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi gerhana sekunder di sekitar fase 0,5 (atau tergeser jika e &gt; 0)</li><li>Perhitungan &Delta;F_2 = 1 - F_min,2 dan &Delta;m_2</li><li>Rasio kedalaman &Delta;F_1 / &Delta;F_2 sebagai indikator rasio suhu</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gerhana sekunder terjadi saat bintang yang lebih dingin tertutup oleh bintang yang lebih panas; pada biner dengan komponen berbeda suhu tajam, &Delta;F_2 jauh lebih kecil daripada &Delta;F_1.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung &Delta;F_2 = 1 - F_min,2 dan rasio R_depth = &Delta;F_1 / &Delta;F_2 dengan &Delta;F_2 &gt; 0. Ralat rasio: &sigma;_R = R_depth &times; sqrt((&sigma;_1 / &Delta;F_1)^2 + (&sigma;_2 / &Delta;F_2)^2).</p>
<h4>Contoh &amp; latihan</h4><p>Jika kedalaman primer &Delta;F_1 = 0,5200 (+/- 0,0016) dan gerhana sekunder di fase 0,500 memiliki F_min,2 = 0,9400 (+/- 0,0015), maka &Delta;F_2 = 0,0600 (+/- 0,0016) dan R_depth = 0,5200 / 0,0600 = 8,67 (+/- 0,23).</p><ul><li><strong>Latihan meniru:</strong> Hitung &Delta;F_2 dan R_depth jika &Delta;F_1 = 0,400 dan F_min,2 = 0,900.</li><li><strong>Latihan mengubah:</strong> Apa arti fisis apabila &Delta;F_1 dan &Delta;F_2 bernilai hampir sama (R_depth &approx; 1)?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas pengukuran empiris kedalaman sekunder.</p>
<h4>Keterkaitan</h4><p>Rasio kedalaman dipakai langsung untuk menaksir rasio suhu efektif di Bab 12.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3; Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>F. Batas Deteksi Gerhana Dangkal (SNR Gerhana) dan Evaluasi Ketidakpastian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengevaluasi apakah gerhana sekunder yang sangat dangkal benar-benar terdeteksi secara statistik atau sekadar derau.</p>
<h4>Poin bahasan</h4><ul><li>Definisi Signal-to-Noise Ratio (SNR) gerhana terintegrasi</li><li>Pengaruh jumlah titik N_in di dasar gerhana terhadap batas deteksi</li><li>Kriteria ambang deteksi 3-sigma dan 5-sigma</li></ul>
<h4>Definisi &amp; notasi</h4><p>SNR_ecl adalah rasio signifikansi statistik kedalaman gerhana terhadap ralat rata-rata titik di dalam gerhana.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk N_ecl titik di dalam gerhana (&gt; 0) dengan sebaran titik tunggal &sigma;_pt (&gt; 0), SNR_ecl = (&Delta;F / &sigma;_pt) &times; sqrt(N_ecl). Deteksi dianggap sah secara minimal jika SNR_ecl &ge; 5.</p>
<h4>Contoh &amp; latihan</h4><p>Gerhana sekunder dangkal hanya sedalam &Delta;F_2 = 0,0080 pada data dengan derau per titik &sigma;_pt = 0,0050. Dengan N_ecl = 25 titik di gerhana, SNR_ecl = (0,0080 / 0,0050) &times; 5 = 8,0 (&ge; 5), sehingga terdeteksi meyakinkan.</p><ul><li><strong>Latihan meniru:</strong> Hitung SNR_ecl untuk kedalaman &Delta;F_2 = 0,0060, &sigma;_pt = 0,0045, dan N_ecl = 9 titik. Apakah lolos kriteria 5-sigma?</li><li><strong>Latihan mengubah:</strong> Sebutkan dua strategi pengamatan atau pengolahan data untuk mendongkrak SNR_ecl gerhana sekunder yang terlalu lemah.</li></ul>
<h4>Batas Cakupan</h4><p>Menutup Bab 10 mengenai pengukuran kuantitatif dasar kurva gerhana.</p>
<h4>Keterkaitan</h4><p>Hasil pengukuran kontak, durasi, dan kedalaman menjadi dasar klasifikasi bentuk kurva di Bab 11.</p>
<p><strong>Sumber:</strong> Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 10; Romanishin, W. (2006), Intro. Astronomical Photometry Using CCDs, Bab 7.</p>
</details>

</details>

<details>
<summary><h2>Bab 11: Klasifikasi Bentuk Kurva: Gerhana Total vs Parsial, Datar vs Berbentuk-V, dan Efek Kedekatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara membaca morfologi kurva gerhana untuk membedakan jenis gerhana serta mengenali distorsi akibat kedekatan fisik kedua bintang.</p>

<details>
<summary><h3>A. Membedakan Gerhana Total/Annular (Dasar Datar) vs Gerhana Parsial (Berbentuk-V)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan gerhana berdasar datar dengan gerhana berbentuk V secara kuantitatif dari turunan kurva dan rasio d/D.</p>
<h4>Poin bahasan</h4><ul><li>Karakteristik dasar datar (flat-bottomed) pada gerhana total atau annular</li><li>Karakteristik puncak tajam/lengkung sempit (V-shaped) pada gerhana parsial</li><li>Ambang rasio d / D dan uji kemiringan di sekitar T_min</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gerhana total terjadi saat bintang kecil masuk seluruhnya ke belakang bintang besar; annular terjadi saat bintang kecil melintas penuh di depan piringan bintang besar; parsial hanya menutup sebagian.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji dasar datar: pilih rentang +-0,05 &times; D di sekitar T_min. Jika uji kemiringan konsisten nol dan d / D &gt; 0,05 dengan |&Delta;F_pinggir - &Delta;F_tengah| &lt; 2 &times; &sigma;_F, kurva tergolong berdasar datar.</p>
<h4>Contoh &amp; latihan</h4><p>Kurva gerhana memiliki D = 0,200 hari. Pada rentang +-0,010 hari di sekitar T_min, fluks bertahan konstan di 0,480 +/- 0,002 dengan kemiringan +0,01 hari^-1 (tak signifikan), dan d / D = 0,30. Kurva diklasifikasikan berdasar datar.</p><ul><li><strong>Latihan meniru:</strong> Jika gerhana memiliki d = 0 dan fluks terus turun hingga tepat di T_min lalu langsung naik, klasifikasi apa yang berlaku?</li><li><strong>Latihan mengubah:</strong> Bagaimana membedakan antara gerhana total dan gerhana annular hanya dari bentuk dasar gerhana (petunjuk: peran limb darkening di Subbab 11B)?</li></ul>
<h4>Batas Cakupan</h4><p>Fokus pada klasifikasi morfologi dari kurva teramati.</p>
<h4>Keterkaitan</h4><p>Bentuk dasar datar dipengaruhi oleh penggelapan tepi (limb darkening) yang dibahas pada Subbab 11B.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 1 & 2; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

<details>
<summary><h3>B. Jejak Limb Darkening pada Kurva Gerhana Total dan Annular</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali efek limb darkening pada kelengkungan dasar gerhana annular dan membedakannya dari gerhana total.</p>
<h4>Poin bahasan</h4><ul><li>Dasar benar-benar datar pada gerhana total (bintang kecil tersembunyi penuh)</li><li>Dasar melengkung cembung ke bawah pada gerhana annular (bintang kecil melewati pusat piringan lebih terang)</li><li>Pelunakan sudut di t_1..t_4</li></ul>
<h4>Definisi &amp; notasi</h4><p>Limb darkening adalah penurunan kecerahan permukaan bintang dari pusat piringan ke tepi (mu = cos(&theta;)). Hukum linier: I(&mu;) = I_0 &times; (1 - u &times; (1 - &mu;)) dengan 0 &le; u &le; 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada gerhana total, F_min hanya berasal dari bintang depan yang tidak tertutup, sehingga tetap datar sempurna. Pada gerhana annular, di tengah gerhana (&mu; = 1) bagian paling terang bintang belakang tertutup, sehingga F(t) melengkung turun ke T_min.</p>
<h4>Contoh &amp; latihan</h4><p>Dua gerhana berdurasi panjang menunjukkan perbedaan di dasar: gerhana A datar rata (variasi &lt; 0,001 mag selama 1,2 jam), sedangkan gerhana B melengkung turun tambahan 0,035 mag tepat di T_min. Gerhana A adalah total, sedangkan B adalah annular.</p><ul><li><strong>Latihan meniru:</strong> Hitung rasio intensitas tepi (&mu; = 0) terhadap pusat (&mu; = 1) pada bintang dengan koefisien limb darkening u = 0,60.</li><li><strong>Latihan mengubah:</strong> Mengapa efek limb darkening paling jelas terlihat pada filter biru (B) dibanding filter inframerah dekat (I)?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas tanda observasional limb darkening; penurunan fisika atmosfer bintang di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Bentuk luar-gerhana juga dapat terdistorsi oleh efek kedekatan bintang pada Subbab 11C.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7 & 9; Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2.</p>
</details>

<details>
<summary><h3>C. Klasifikasi Tradisional (Algol EA, Beta Lyrae EB, W UMa EW) Secara Morfologis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengklasifikasikan kurva cahaya biner gerhana ke dalam kelas EA, EB, atau EW berdasarkan bentuk di luar gerhana.</p>
<h4>Poin bahasan</h4><ul><li>Kelas EA (Algol): tingkat kecerahan luar-gerhana datar dan gerhana terpisah tajam</li><li>Kelas EB (Beta Lyrae): variasi kontinu di luar gerhana dengan perbedaan kedalaman tajam</li><li>Kelas EW (W UMa): variasi kontinu hampir sinusoidal dengan dua kedalaman hampir sama</li></ul>
<h4>Definisi &amp; notasi</h4><p>EA, EB, dan EW adalah klasifikasi morfologi fenomena kurva cahaya GCVS (General Catalogue of Variable Stars) yang mencerminkan tingkat kedekatan dan distorsi pasang surut bintang.</p>
<h4>Rumus &amp; prosedur</h4><p>Ukur kemiringan/kelengkungan di kuadratur (fase 0,15..0,35): jika amplitudo variasi luar-gerhana &Delta;F_out &lt; 0,02 maka EA; jika &Delta;F_out &ge; 0,02 dengan &Delta;F_1 / &Delta;F_2 &gt; 1,5 maka EB; jika &Delta;F_1 &approx; &Delta;F_2 maka EW.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah sistem biner berperiode 0,38 hari menunjukkan kurva naik-turun mulus tanpa batas kontak t_1..t_4 yang tajam, variasi luar-gerhana 0,15 mag, serta kedalaman primer 0,48 mag dan sekunder 0,45 mag. Sistem ini masuk kelas morfologi EW.</p><ul><li><strong>Latihan meniru:</strong> Klasifikasikan kurva dengan variasi luar-gerhana datar (&lt; 0,005 mag), kedalaman primer 1,10 mag, dan kedalaman sekunder 0,08 mag.</li><li><strong>Latihan mengubah:</strong> Jelaskan mengapa metode garis singgung t_1..t_4 dari Bab 10 sulit diterapkan secara langsung pada kurva kelas EW.</li></ul>
<h4>Batas Cakupan</h4><p>Menggunakan klasifikasi fenomenologis EA/EB/EW; klasifikasi evolusi terpisah/kontak dibahas di Buku 07.</p>
<h4>Keterkaitan</h4><p>Variasi kontinu di luar gerhana disebabkan oleh efek elipsoidal dan refleksi pada Subbab 11D.</p>
<p><strong>Sumber:</strong> Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10; Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5.</p>
</details>

<details>
<summary><h3>D. Efek Kedekatan di Luar Gerhana: Variasi Elipsoidal dan Efek Refleksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengidentifikasi dan memodelkan secara empiris komponen harmonik cos(2&theta;) dan cos(&theta;) di luar gerhana.</p>
<h4>Poin bahasan</h4><ul><li>Efek elipsoidal: distorsi pasang surut menghasilkan puncak ganda di fase 0,25 dan 0,75 (suku cos(2&phi;))</li><li>Efek refleksi/iradiasi: pemanasan sisi hadap menghasilkan puncak di fase 0,5 (suku cos(&phi;))</li><li>Pemodelan deret Fourier terpotong pada data luar-gerhana</li></ul>
<h4>Definisi &amp; notasi</h4><p>&theta; = 2 &times; &pi; &times; &phi; adalah sudut fase orbital (radian); model luar-gerhana empiris: F_out(&theta;) = A_0 + A_1 &times; cos(&theta;) + A_2 &times; cos(2&theta;) + B_1 &times; sin(&theta;).</p>
<h4>Rumus &amp; prosedur</h4><p>Tanda fisis: efek elipsoidal membuat sistem paling terang saat tampak dari samping (fase 0,25 & 0,75), sehingga A_2 &lt; 0. Efek refleksi membuat sisi panas terlihat di sekitar gerhana sekunder (fase 0,5), sehingga A_1 &lt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pencocokan Fourier pada data luar-gerhana sistem EB menghasilkan A_0 = 0,980, A_1 = -0,012, dan A_2 = -0,045. Nilai A_2 = -0,045 menunjukkan variasi elipsoidal puncak-ke-lembah sebesar 2 &times; 0,045 = 0,090 (9% fluks).</p><ul><li><strong>Latihan meniru:</strong> Hitung fluks F_out pada fase 0,25 (&theta; = &pi;/2) dan fase 0,50 (&theta; = &pi;) jika A_0 = 1,000, A_1 = -0,010, A_2 = -0,030, dan B_1 = 0.</li><li><strong>Latihan mengubah:</strong> Mengapa kurva kelas EA memiliki koefisien |A_2| yang sangat kecil (&lt; 0,005)?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas dekomposisi Fourier empiris di luar gerhana.</p>
<h4>Keterkaitan</h4><p>Suku sin(&theta;) (koefisien B_1) mengukur asimetri antar-kuadratur yang dikenal sebagai efek O'Connell di Subbab 11E.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7 & 9; Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2.</p>
</details>

<details>
<summary><h3>E. Asimetri Kurva Cahaya: Efek O'Connell dan Gangguan Bintik Bintang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengukur efek O'Connell sebagai selisih ketinggian dua maksimum kuadratur serta membedakannya dari artefak kalibrasi.</p>
<h4>Poin bahasan</h4><ul><li>Definisi efek O'Connell: &Delta;m_OC = m(fase 0,75) - m(fase 0,25)</li><li>Penyebab fisis: bintik bintang dingin, aliran gas panas, atau selubung asimetris</li><li>Verifikasi bahwa asimetri bukan berasal dari sisa ekstingsi atmosfer</li></ul>
<h4>Definisi &amp; notasi</h4><p>&Delta;F_OC = F(0,25) - F(0,75) (atau dalam magnitudo &Delta;m_OC = m(0,75) - m(0,25)) adalah indeks efek O'Connell; nilai non-nol signifikan menandakan ketidaksamaan dua belahan orbital.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung &Delta;F_OC = median(F pada fase 0,22..0,28) - median(F pada fase 0,72..0,78) dengan ralat gabungan &sigma;_OC = sqrt(&sigma;_0,25^2 + &sigma;_0,75^2). Efek nyata jika |&Delta;F_OC| &gt; 3 &times; &sigma;_OC.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sebuah sistem EW, fluks di fase 0,25 adalah 1,018 (+/- 0,002) sedangkan di fase 0,75 hanya 0,986 (+/- 0,002). Selisih &Delta;F_OC = +0,032 (+/- 0,0028) atau 11,4 sigma, menandakan efek O'Connell kuat akibat bintik bintang besar.</p><ul><li><strong>Latihan meniru:</strong> Hitung &Delta;F_OC dan signifikansinya dalam satuan sigma jika F(0,25) = 0,994 (+/- 0,003) dan F(0,75) = 1,006 (+/- 0,003).</li><li><strong>Latihan mengubah:</strong> Bagaimana cara memastikan selisih fluks antara fase 0,25 dan 0,75 bukan disebabkan oleh perubahan airmass selama pengamatan satu malam?</li></ul>
<h4>Batas Cakupan</h4><p>Menutup klasifikasi morfologi kurva cahaya sebelum estimasi parameter fisis.</p>
<h4>Keterkaitan</h4><p>Morfologi yang terklasifikasi mengarahkan pemilihan rumus estimasi parameter awal pada Bab 12.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3; Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10.</p>
</details>

</details>

<details>
<summary><h2>Bab 12: Penaksiran Parameter Fisis Awal dari Kurva Cahaya (Rujuk Buku 07 untuk Teori)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah besaran geometris terukur (D, d, &Delta;F_1, &Delta;F_2) menjadi taksiran awal parameter fisis biner (rasio radius, inklinasi, dan rasio suhu) sebelum optimasi numerik.</p>

<details>
<summary><h3>A. Penaksiran Jumlah Radius Relatif (r_1 + r_2) dari Rasio Durasi D / P</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menaksir jumlah radius relatif terhadap setengah sumbu mayor orbit (r_1 + r_2) dari durasi gerhana total D.</p>
<h4>Poin bahasan</h4><ul><li>Definisi radius relatif r_1 = R_1 / a dan r_2 = R_2 / a</li><li>Aproksimasi orbit lingkaran pada inklinasi mendekati 90 derajat</li><li>Pengaruh inklinasi i &lt; 90 derajat sebagai batas bawah</li></ul>
<h4>Definisi &amp; notasi</h4><p>r_1 = R_1 / a dan r_2 = R_2 / a adalah radius bintang primer dan sekunder dalam satuan jarak pisah a (&gt; 0); &Delta;&phi;_D = D / P adalah fraksi fase durasi total.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk orbit lingkaran (e = 0) pada gerhana sentral (i = 90 derajat): r_1 + r_2 &approx; sin(&pi; &times; D / P) &approx; &pi; &times; D / P (saat D / P &lt;&lt; 1, P &gt; 0). Jika i &lt; 90 derajat, nilai &pi; &times; D / P merupakan batas bawah bagi (r_1 + r_2).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah sistem biner berperiode P = 2,500 hari memiliki durasi gerhana D = 0,200 hari. Maka &Delta;&phi;_D = 0,080 dan taksiran awal r_1 + r_2 &approx; sin(&pi; &times; 0,080) = sin(0,2513 rad) = 0,2487 (sekitar 25% jarak pisah a).</p><ul><li><strong>Latihan meniru:</strong> Hitung taksiran (r_1 + r_2) untuk sistem berperiode P = 4,00 hari dengan durasi D = 0,25 hari.</li><li><strong>Latihan mengubah:</strong> Mengapa pada inklinasi i = 82 derajat (bukan 90 derajat), persamaan sin(&pi; &times; D / P) menaksir terlalu kecil nilai sejati (r_1 + r_2)?</li></ul>
<h4>Batas Cakupan</h4><p>Hanya membahas taksiran analitik awal dari kurva; penurunan geometri elips 3D ada di Buku 07.</p>
<h4>Keterkaitan</h4><p>Setelah jumlah radius (r_1 + r_2) diketahui, rasio radius k = r_2 / r_1 ditaksir di Subbab 12B.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7 & 9; Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2.</p>
</details>

<details>
<summary><h3>B. Penaksiran Rasio Radius k = R_2 / R_1 dari Kedalaman Totalitas dan Durasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menaksir rasio radius k dari kedalaman gerhana total atau rasio durasi totalitas terhadap durasi total.</p>
<h4>Poin bahasan</h4><ul><li>Kasus gerhana total: hubungan kedalaman dan fraksi luminans L_1, L_2</li><li>Aproksimasi geometris k dari (D - d) / (D + d) pada i = 90 derajat</li><li>Ketidakpastian k saat gerhana hanya bersifat parsial</li></ul>
<h4>Definisi &amp; notasi</h4><p>k = R_s / R_b (0 &lt; k &le; 1) adalah rasio radius bintang lebih kecil terhadap bintang lebih besar; L_1 dan L_2 adalah fraksi luminositas relatif (L_1 + L_2 = 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk gerhana sentral (i = 90 derajat) dengan durasi totalitas d &gt; 0: taksiran batas atas k &approx; (D - d) / (D + d) dengan D + d &gt; 0. Jika bintang kecil tertutup total (okultasi), fluks dasar sama dengan luminositas bintang besar: F_min,okult = L_b.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah gerhana total mempunyai D = 0,200 hari dan d = 0,060 hari. Taksiran awal rasio radius adalah k &approx; (0,200 - 0,060) / (0,200 + 0,060) = 0,140 / 0,260 = 0,538. Jika F_min,okult = 0,85, maka bintang besar menyumbang 85% cahaya sistem.</p><ul><li><strong>Latihan meniru:</strong> Hitung taksiran awal k jika D = 0,180 hari dan d = 0,040 hari.</li><li><strong>Latihan mengubah:</strong> Mengapa rasio k sangat sulit ditentukan secara unik dari satu kurva cahaya saja bila kedua gerhana bersifat parsial (d = 0)?</li></ul>
<h4>Batas Cakupan</h4><p>Fokus pada taksiran awal dari satu kurva; pemecahan degenerasi dibahas di Bab 13 dan 15.</p>
<h4>Keterkaitan</h4><p>Dari (r_1 + r_2) dan k, masing-masing r_1 dan r_2 dapat dipisahkan bersama inklinasi i di Subbab 12C.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 1 & 2; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

<details>
<summary><h3>C. Hubungan Inklinasi Orbit i dan Parameter Dampak b dengan Bentuk Kurva</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menaksir rentang inklinasi orbital i dari syarat terjadinya gerhana dan durasi ingress-egress.</p>
<h4>Poin bahasan</h4><ul><li>Syarat minimal terjadinya gerhana: cos(i) &lt; r_1 + r_2</li><li>Hubungan cos(i) terhadap (r_1 + r_2) dan (r_1 - r_2) pada gerhana total vs parsial</li><li>Estimasi awal cos(i) dari D dan d</li></ul>
<h4>Definisi &amp; notasi</h4><p>i adalah inklinasi bidang orbit terhadap bidang langit (derajat; i = 90 derajat berarti tepat sejajar garis pandang); parameter dampak b = a &times; cos(i) / R_1.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat terjadi gerhana: cos(i) &lt; r_1 + r_2. Syarat terjadi gerhana total/annular: cos(i) &le; |r_1 - r_2|. Aproksimasi kurva: cos^2(i) = (r_1 + r_2)^2 - sin^2(&pi; &times; D / P) untuk argumen akar &ge; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Diketahui r_1 = 0,18 dan r_2 = 0,10, sehingga r_1 + r_2 = 0,28 dan |r_1 - r_2| = 0,08. Agar terjadi gerhana parsial, cos(i) harus kurang dari 0,28 (i &gt; 73,7 derajat); agar menjadi gerhana total, cos(i) &le; 0,08 (i &ge; 85,4 derajat).</p><ul><li><strong>Latihan meniru:</strong> Jika r_1 = 0,20 dan r_2 = 0,12, hitung sudut inklinasi minimal agar sistem mengalami gerhana dan inklinasi minimal agar terjadi totalitas.</li><li><strong>Latihan mengubah:</strong> Mengapa perubahan inklinasi sebesar 1 derajat di sekitar i = 88 derajat sedikit mengubah durasi D, tetapi sangat mengubah kedalaman gerhana parsial?</li></ul>
<h4>Batas Cakupan</h4><p>Hanya membahas geometri proyeksi lingkaran; rujuk Buku 07 untuk sistem Roche.</p>
<h4>Keterkaitan</h4><p>Kombinasi kedalaman primer dan sekunder selanjutnya dipakai menaksir rasio suhu efektif di Subbab 12D.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3; Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>D. Penaksiran Rasio Fluks Permukaan J_2 / J_1 dan Rasio Suhu Efektif T_2 / T_1</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menaksir rasio suhu efektif kedua bintang dari perbandingan kedalaman gerhana primer dan sekunder.</p>
<h4>Poin bahasan</h4><ul><li>Asumsi benda hitam / fluks bolometrik per satuan luas J ~ T_eff^4</li><li>Kesetaraan luas proyeksi yang tertutup di primer dan sekunder (orbit e = 0)</li><li>Konversi rasio kedalaman &Delta;F_1 / &Delta;F_2 menjadi rasio suhu</li></ul>
<h4>Definisi &amp; notasi</h4><p>J_1 dan J_2 adalah kecerahan permukaan rata-rata bintang primer dan sekunder pada pita filter pengamatan; T_1 dan T_2 adalah suhu efektif (Kelvin, &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk orbit lingkaran tanpa limb darkening dan refleksi: &Delta;F_1 / &Delta;F_2 &approx; J_1 / J_2. Dengan pendekatan Stefan-Boltzmann (luas tertutup sama): T_2 / T_1 &approx; (&Delta;F_2 / &Delta;F_1)^(1/4) untuk &Delta;F_1 &gt; 0 dan &Delta;F_2 &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Diketahui &Delta;F_1 = 0,520 dan &Delta;F_2 = 0,060. Maka J_2 / J_1 &approx; 0,060 / 0,520 = 0,1154. Taksiran awal rasio suhu T_2 / T_1 &approx; (0,1154)^(0,25) = 0,583. Jika T_1 = 10.000 K (bintang A0), maka T_2 &approx; 5.830 K.</p><ul><li><strong>Latihan meniru:</strong> Hitung taksiran T_2 jika T_1 = 7.500 K, &Delta;F_1 = 0,400, dan &Delta;F_2 = 0,100.</li><li><strong>Latihan mengubah:</strong> Mengapa pendekatan pangkat 1/4 hanya akurat sebagai tebakan awal jika pengamatan memakai satu filter optik (misalnya filter V) alih-alih fluks bolometrik?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas penaksiran suhu awal dari kurva cahaya; penentuan kelas spektrum absolut ada di buku spektroskopi.</p>
<h4>Keterkaitan</h4><p>Parameter tebakan awal ini diuji konsistensinya dengan model trapesium pada Subbab 12E dan Bab 13.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7 & 9; Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2.</p>
</details>

<details>
<summary><h3>E. Ringkasan Tebakan Awal Parameter Fisis sebagai Masukan Optimasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merangkum seluruh taksiran analitik awal (e cos &omega;, r_1+r_2, k, i, T_2/T_1) dalam satu tabel vektor parameter awal.</p>
<h4>Poin bahasan</h4><ul><li>Estimasi e cos &omega; dari posisi fase gerhana sekunder &phi;_II</li><li>Pemeriksaan batas fisik wajib (0 &lt; r_1, r_2 &lt; 0,75; 0 &lt; i &le; 90)</li><li>Persiapan vektor tebakan awal untuk fit kurva penuh</li></ul>
<h4>Definisi &amp; notasi</h4><p>Vektor parameter awal adalah himpunan nilai tebakan yang diletakkan di dekat minimum global fungsi objektif agar algoritma optimasi tidak terjebak di minimum lokal.</p>
<h4>Rumus &amp; prosedur</h4><p>Taksiran eksentrisitas tangensial: e &times; cos(&omega;) &approx; (&pi; / 2) &times; (&phi;_II - 0,5). Verifikasi syarat tak bersentuhan: r_1 + r_2 &lt; 1 dan cos(i) &lt; r_1 + r_2.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk sistem uji: &phi;_II = 0,500 memberi e cos &omega; = 0; D/P = 0,080 dan d/P = 0,024 memberi r_1+r_2 &approx; 0,249, k &approx; 0,538 (r_1 &approx; 0,162, r_2 &approx; 0,087), i &approx; 87 derajat, dan T_2/T_1 &approx; 0,583.</p><ul><li><strong>Latihan meniru:</strong> Hitung taksiran e &times; cos(&omega;) jika gerhana sekunder ditemukan terjadi pada fase &phi;_II = 0,532.</li><li><strong>Latihan mengubah:</strong> Apa yang terjadi jika seorang analis memasukkan tebakan awal i = 60 derajat padahal r_1 + r_2 = 0,25 sebelum menjalankan optimasi kuadrat terkecil?</li></ul>
<h4>Batas Cakupan</h4><p>Menutup tahap estimasi analitik awal sebelum masuk ke optimasi model numerik.</p>
<h4>Keterkaitan</h4><p>Vektor tebakan awal ini langsung dipakai dalam fit kurva gerhana pada Bab 13.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3; Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10.</p>
</details>

</details>

<details>
<summary><h2>Bab 13: Pengantar Fit Kurva Gerhana: Metode Grafik hingga Optimasi Numerik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjembatani tebakan parameter awal menuju pencocokan kurva gerhana penuh menggunakan fungsi objektif chi-kuadrat dan perangkat lunak pemodelan standar.</p>

<details>
<summary><h3>A. Model Trapesium Empat Parameter sebagai Jembatan Awal Fit</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun model trapesium sepotong-sepotong untuk mengukur empat parameter geometri secara otomatis sebelum pemodelan fisis.</p>
<h4>Poin bahasan</h4><ul><li>Empat parameter trapesium: T_0, kedalaman &Delta;F, durasi total D, dan durasi dasar datar d</li><li>Keunggulan trapesium dibanding parabola pada gerhana berdasar datar</li><li>Penggunaan hasil trapesium sebagai tebakan awal</li></ul>
<h4>Definisi &amp; notasi</h4><p>Model trapesium memodelkan kurva gerhana dengan baseline F = 1 di luar gerhana, garis miring linier pada ingress/egress, dan garis datar F = 1 - &Delta;F selama durasi d.</p>
<h4>Rumus &amp; prosedur</h4><p>Definisikan t_1 = T_0 - D/2, t_2 = T_0 - d/2, t_3 = T_0 + d/2, t_4 = T_0 + D/2 (0 &le; d &lt; D). Pada ingress (t_1 &le; t &lt; t_2): F(t) = 1 - &Delta;F &times; (t - t_1) / ((D - d) / 2).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk T_0 = 0,000, D = 0,200 hari, d = 0,060 hari, dan &Delta;F = 0,520, lereng ingress berdurasi (0,200 - 0,060)/2 = 0,070 hari. Pada t = -0,065 hari (0,035 hari setelah t_1 = -0,100), fluks modelnya F = 1 - 0,520 &times; (0,035 / 0,070) = 0,740.</p><ul><li><strong>Latihan meniru:</strong> Hitung fluks model trapesium pada t = +0,065 hari jika T_0 = 0, D = 0,200 hari, d = 0,040 hari, dan &Delta;F = 0,400.</li><li><strong>Latihan mengubah:</strong> Mengapa model trapesium tetap berguna sebagai tebakan awal walaupun ia mengabaikan efek limb darkening?</li></ul>
<h4>Batas Cakupan</h4><p>Hanya membahas model fenomenologis trapesium.</p>
<h4>Keterkaitan</h4><p>Parameter trapesium dievaluasi kecocokannya dengan fungsi objektif pada Subbab 13B.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

<details>
<summary><h3>B. Fungsi Objektif Chi-Kuadrat (&chi;^2) dan Chi-Kuadrat Tereduksi (&chi;^2_red)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merumuskan fungsi objektif berbobot ralat pengamatan untuk menilai kualitas pencocokan model kurva cahaya.</p>
<h4>Poin bahasan</h4><ul><li>Definisi &chi;^2 berbobot invers varians</li><li>Derajat kebebasan &nu; = N - M</li><li>Interpretasi nilai &chi;^2_red &approx; 1, &gt;&gt; 1, dan &lt;&lt; 1</li></ul>
<h4>Definisi &amp; notasi</h4><p>&chi;^2 adalah jumlah kuadrat selisih terstandar antara data F_obs,i dan model F_mod,i; N adalah jumlah titik data dan M adalah jumlah parameter bebas model (N &gt; M).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung &chi;^2 = sum(((F_obs,i - F_mod,i) / &sigma;_i)^2) dengan &sigma;_i &gt; 0. Nilai tereduksi: &chi;^2_red = &chi;^2 / (N - M) untuk N - M &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Sebanyak N = 120 titik dicocokkan dengan model M = 5 parameter (&nu; = 115) menghasilkan &chi;^2 = 126,5. Maka &chi;^2_red = 126,5 / 115 = 1,10, yang menunjukkan kecocokan sangat baik dan ralat pengamatan realistis.</p><ul><li><strong>Latihan meniru:</strong> Hitung &chi;^2_red jika N = 85 titik, M = 5 parameter, dan total &chi;^2 = 160,0.</li><li><strong>Latihan mengubah:</strong> Jika diperoleh &chi;^2_red = 0,25 pada data berjumlah 200 titik, apakah modelnya terlalu bagus atau ralat &sigma;_i ditaksir terlalu besar?</li></ul>
<h4>Batas Cakupan</h4><p>Fokus pada perumusan fungsi objektif kuadrat terkecil.</p>
<h4>Keterkaitan</h4><p>Minimasi fungsi &chi;^2 dijalankan secara iteratif dalam alur operasional model fisis di Subbab 13C.</p>
<p><strong>Sumber:</strong> Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 3 & 10; Romanishin, W. (2006), Intro. Astronomical Photometry Using CCDs, Bab 3 & 7.</p>
</details>

<details>
<summary><h3>C. Alur Operasional Pemodelan Fisis (Wilson-Devinney / PHOEBE)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun langkah operasional menjalankan pemodelan kurva cahaya di perangkat lunak standar tanpa melanggar asumsi fisis.</p>
<h4>Poin bahasan</h4><ul><li>Penetapan parameter tetap (T_1 dari spektrum/warna, P, dan koefisien limb darkening)</li><li>Penentuan parameter bebas (i, q, potensial permukaan / radius relatif, T_2)</li><li>Iterasi Levenberg-Marquardt atau Differential Corrections hingga konvergen</li></ul>
<h4>Definisi &amp; notasi</h4><p>Model Wilson-Devinney (WD) dan PHOEBE memodelkan permukaan bintang sebagai bidang ekwipotensial Roche yang terdistorsi gravitasi dan rotasi, lalu mengintegrasikan fluks terproyeksi pada tiap fase.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah standar: (1) kunci P, T_1, dan rasio massa q (bila ada kurva kecepatan radial); (2) jalankan fit untuk i, T_2, r_1, r_2, dan faktor skala L_1; (3) periksa penurunan &chi;^2_red sampai perubahan relatif &Delta;&chi;^2 / &chi;^2 &lt; 10^-4.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sistem Algol berperiode P = 2,867 hari, suhu primer dikunci T_1 = 12.500 K dan q = 0,22. Setelah 6 iterasi Differential Corrections, &chi;^2_red turun dari 18,4 menjadi 1,08 dengan i = 82,3 derajat dan T_2 = 4.920 K.</p><ul><li><strong>Latihan meniru:</strong> Mengapa koefisien limb darkening (u) umumnya diambil dari tabel atmosfer (misalnya Claret) dan dikunci pada tahap fit awal?</li><li><strong>Latihan mengubah:</strong> Apa risiko membebaskan seluruh 12 parameter model secara bersamaan pada satu kurva cahaya satu filter berderau 0,01 mag?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas alur operasional pemodelan kurva cahaya; teori potensial Roche ada di Buku 07.</p>
<h4>Keterkaitan</h4><p>Selama iterasi optimasi, analis wajib mewaspadai degenerasi parameter pada Subbab 13D.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

<details>
<summary><h3>D. Mengenali Degenerasi Parameter: Inklinasi vs Rasio Radius dan Third Light (l_3)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengidentifikasi korelasi kuat antarparameter (degenerasi) yang membuat lebih dari satu kombinasi menghasilkan kurva hampir identik.</p>
<h4>Poin bahasan</h4><ul><li>Degenerasi klasik pada gerhana parsial: (i, k) dan (r_1, r_2)</li><li>Pengaruh cahaya latar ketiga (l_3) yang mendangkalkan gerhana</li><li>Strategi pemecahan degenerasi dengan data tambahan</li></ul>
<h4>Definisi &amp; notasi</h4><p>l_3 adalah fraksi cahaya ketiga (third light) dari bintang latar atau komponen ketiga tak terpisahkan (0 &le; l_3 &lt; 1) sehingga fluks total menjadi F_tot = (1 - l_3) &times; F_biner + l_3.</p>
<h4>Rumus &amp; prosedur</h4><p>Kedalaman tampak saat ada third light: &Delta;F_tampak = (1 - l_3) &times; &Delta;F_sejati. Jika l_3 &gt; 0 diabaikan, algoritma fit akan menurunkan inklinasi i secara palsu agar gerhana tampak lebih dangkal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sebuah gerhana parsial dengan l_3 = 0,15 dari bintang tetangga tak terpisah, kedalaman tampak tertekan menjadi 0,85 &times; &Delta;F_sejati (misalnya dari 0,300 menjadi 0,255). Jika l_3 diabaikan saat optimasi, solver mengompensasi kedalaman yang mendangkal itu dengan menggeser inklinasi dari i = 87,0 derajat menjadi i = 81,2 derajat secara keliru.</p><ul><li><strong>Latihan meniru:</strong> Hitung &Delta;F_sejati jika kedalaman tampak adalah 0,360 dan pencitraan resolusi tinggi mengungkap l_3 = 0,10.</li><li><strong>Latihan mengubah:</strong> Mengapa pengamatan gerhana total (ada bagian datar d &gt; 0) jauh lebih kebal terhadap degenerasi (i, k) dibanding gerhana parsial?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas identifikasi degenerasi dari kurva cahaya.</p>
<h4>Keterkaitan</h4><p>Konvergensi yang stabil dan bebas degenerasi diuji ulang lewat konvergensi global pada Subbab 13E.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7 & 9; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>E. Pemeriksaan Konvergensi Global dan Pencegahan Minimum Lokal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memverifikasi bahwa solusi akhir model merupakan minimum global fungsi objektif, bukan minimum lokal akibat tebakan awal.</p>
<h4>Poin bahasan</h4><ul><li>Uji multi-start dari beberapa titik tebakan awal berbeda</li><li>Pemeriksaan batas fisik parameter hasil (tidak menabrak batas Roche)</li><li>Pembandingan solusi dengan dan tanpa l_3 atau bintik bintang</li></ul>
<h4>Definisi &amp; notasi</h4><p>Minimum lokal adalah solusi semu tempat gradien &chi;^2 bernilai nol namun &chi;^2-nya masih lebih tinggi daripada konfigurasi fisis sebenarnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji multi-start: jalankan optimasi dari minimal 3 vektor awal berbeda (misalnya i_awal = 78, 84, 89 derajat). Solusi dianggap konvergen global jika seluruh jalur berakhir pada parameter yang selisihnya &lt; 1 &times; &sigma;_param.</p>
<h4>Contoh &amp; latihan</h4><p>Tiga run optimasi dari tebakan i = 78, 84, dan 89 derajat semuanya berakhir di i = 86,2 +/- 0,2 derajat dengan &chi;^2_red = 1,05. Sebaliknya, run keempat dari k = 1,2 terjebak di &chi;^2_red = 3,40 dan ditolak.</p><ul><li><strong>Latihan meniru:</strong> Jika dua solusi berbeda memberi &chi;^2_red = 1,06 (6 parameter) dan &chi;^2_red = 1,05 (9 parameter dengan 1 bintik), mana yang lebih layak dipilih?</li><li><strong>Latihan mengubah:</strong> Mengapa menukar peran bintang primer dan sekunder (q menjadi 1/q) sering menghasilkan kurva cahaya yang mirip pada sistem EW?</li></ul>
<h4>Batas Cakupan</h4><p>Menutup prosedur pencocokan model numerik.</p>
<h4>Keterkaitan</h4><p>Solusi konvergen wajib diaudit melalui analisis residu dan ralat parameter pada Bab 14.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

</details>

<details>
<summary><h2>Bab 14: Analisis Residu Fit Kurva Cahaya dan Penaksiran Ketidakpastian Parameter</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas audit residu pasca-fit untuk mendeteksi sinyal fisis atau kesalahan sistematis yang tertinggal serta cara melaporkan ketidakpastian parameter yang jujur.</p>

<details>
<summary><h3>A. Pola Sistematis pada Residu Fit (O - C_model) di Sekitar Fase Kritis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membaca pola residu O - C_model terhadap fase orbital untuk mendiagnosis kekurangan model.</p>
<h4>Poin bahasan</h4><ul><li>Residu berbentuk huruf W atau M di sekitar fase gerhana (kesalahan durasi/limb darkening)</li><li>Residu sinus di luar gerhana (efek elipsoidal atau bintik belum dimodelkan)</li><li>Residu nol acak terdistribusi normal sebagai kondisi ideal</li></ul>
<h4>Definisi &amp; notasi</h4><p>Residu fit r_i = F_obs,i - F_mod,i adalah selisih antara fluks pengamatan dan kurva model terbaik pada fase ke-i.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa rata-rata berjalan residu pada jendela fase 0,02: jika |mean(r_jendela)| &gt; 3 &times; (&sigma;_pt / sqrt(N_jendela)) untuk N_jendela &gt; 0, maka model masih gagal menjelaskan struktur kurva pada fase tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Di sekitar fase -0,05..+0,05, residu menunjukkan pola simetris positif di tengah (+0,012) dan negatif di sayap (-0,010) sementara &sigma;_pt = 0,004 (N = 16 per jendela). Pola ini menandakan koefisien limb darkening atau rasio radius k perlu disesuaikan.</p><ul><li><strong>Latihan meniru:</strong> Jika residu rata-rata di fase kuadratur 0,25 bernilai +0,015 dan di fase 0,75 bernilai -0,015, efek apa yang belum dimasukkan ke dalam model?</li><li><strong>Latihan mengubah:</strong> Mengapa plot residu wajib diperiksa terhadap fase orbital maupun terhadap waktu pengamatan (BJD)?</li></ul>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis visual dan statistik residu pasca-fit.</p>
<h4>Keterkaitan</h4><p>Residu yang tampak acak tetap harus diuji korelasi waktunya pada Subbab 14B.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7 & 9; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>B. Uji Autokorelasi Derau Merah (Red Noise) pada Residu Deret Waktu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendeteksi korelasi berurutan (derau merah) antar-titik residu akibat awan tipis, pergeseran bintang, atau tren instrumen tersisa.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan derau putih (tak berkorelasi) vs derau merah (berkorelasi waktu)</li><li>Uji statistik Durbin-Watson atau kurva RMS vs ukuran bin N</li><li>Faktor pengali ketidakpastian &beta; akibat derau merah</li></ul>
<h4>Definisi &amp; notasi</h4><p>Derau putih meluruh sebanding dengan 1 / sqrt(N) saat titik dirata-ratakan dalam bin N titik; derau merah meluruh lebih lambat karena titik berdekatan saling berkorelasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung RMS residu untuk ukuran bin N = 1, 4, 9, 16 titik. Faktor derau merah &beta; = (RMS_N / (RMS_1 / sqrt(N))) untuk RMS_1 &gt; 0 dan N &gt; 1. Nilai &beta; &gt; 1,2 menandakan korelasi waktu signifikan.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah deret residu mempunyai RMS_1 = 0,0040 mag. Saat di-bin tiap N = 9 titik, derau putih semestinya turun ke 0,0040 / 3 = 0,00133 mag, namun terukur RMS_9 = 0,00240 mag. Maka &beta; = 0,00240 / 0,00133 = 1,80.</p><ul><li><strong>Latihan meniru:</strong> Hitung faktor &beta; jika RMS_1 = 0,0060 mag dan hasil binning N = 16 titik menghasilkan RMS_16 = 0,00225 mag.</li><li><strong>Latihan mengubah:</strong> Mengapa korelasi antar-titik yang diabaikan menyebabkan ralat parameter hasil fit menjadi terlalu kecil (overconfident)?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas diagnosis derau berkorelasi pada residu.</p>
<h4>Keterkaitan</h4><p>Faktor &beta; dipakai untuk menskalakan ulang ralat parameter pada Subbab 14C.</p>
<p><strong>Sumber:</strong> Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 3 & 10; Romanishin, W. (2006), Intro. Astronomical Photometry Using CCDs, Bab 3 & 7.</p>
</details>

<details>
<summary><h3>C. Penaksiran Ralat Parameter: Matriks Kovarians vs Bootstrap / MCMC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih dan menafsirkan metode estimasi ketidakpastian parameter (matriks kovarians formal vs resampling bootstrap).</p>
<h4>Poin bahasan</h4><ul><li>Ralat formal dari matriks kovarians kuadrat terkecil (asumsi linier & Gaussian)</li><li>Metode residual bootstrap atau prayer-bead untuk menjaga korelasi derau</li><li>Pengambilan persentil ke-16 dan ke-84 dari distribusi posterior</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ralat formal kuadrat terkecil adalah akar elemen diagonal matriks kovarians C = (&chi;^2_red) &times; (J^T W J)^-1; metode bootstrap mengulang fit ratusan kali pada data sintetik hasil pengacakan residu.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk parameter dengan distribusi asimetris dari N_boot realisasi, laporkan median dan batas ralat [persentil 16, persentil 84]. Bila memakai ralat formal dengan derau merah &beta; &gt; 1, kalikan ralat formal dengan &beta;.</p>
<h4>Contoh &amp; latihan</h4><p>Fit kuadrat terkecil memberi inklinasi i = 86,20 +/- 0,08 derajat (ralat formal). Uji prayer-bead bootstrap 500 kali menghasilkan distribusi persentil 16..84 sebesar 86,02..86,38 derajat, atau i = 86,20 +/- 0,18 derajat yang jauh lebih realistis.</p><ul><li><strong>Latihan meniru:</strong> Jika ralat formal sebuah parameter adalah +/- 0,005 dan faktor derau merah &beta; = 1,6, berapakah taksiran ralat realistisnya?</li><li><strong>Latihan mengubah:</strong> Kapan ralat formal matriks kovarians aman digunakan dan kapan ia gagal total?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas penaksiran ketidakpastian tanpa membahas detail pemrograman MCMC.</p>
<h4>Keterkaitan</h4><p>Sebelum menghitung bootstrap, titik pencilan murni wajib disaring sesuai Subbab 14D.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

<details>
<summary><h3>D. Penanganan Titik Pencilan (Outliers) Pasca-Fit Secara Objektif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyaring titik pengamatan ekstrem yang merusak fit tanpa membuang fitur fisis sejati seperti suar (flare) atau awal kontak.</p>
<h4>Poin bahasan</h4><ul><li>Kriteria penolakan berbasis 4-sigma pada residu terstandar</li><li>Pemeriksaan citra mentah untuk membedakan sinar kosmik vs fenomena astrofisika</li><li>Pendokumentasian jumlah dan alasan titik yang ditolak</li></ul>
<h4>Definisi &amp; notasi</h4><p>Titik pencilan pasca-fit adalah titik tunggal yang memiliki |r_i| / &sigma;_i &gt; 4 tanpa ada pola konsisten pada titik-titik tetangganya.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai titik kandidat jika |F_obs,i - F_mod,i| &gt; 4 &times; MAD_residu. Periksa flag kualitas dan citra FITS aslinya; jika terkonfirmasi artefak, beri FLAG = 2 dan jalankan ulang fit satu kali saja.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 180 titik data, satu titik pada fase 0,12 menyimpang -0,065 mag sementara MAD_residu adalah 0,004 mag (simpangan 16,2 sigma). Pemeriksaan citra menunjukkan garis satelit melintas tepat di apertur; titik dibuang dan &chi;^2_red turun dari 2,45 ke 1,04.</p><ul><li><strong>Latihan meniru:</strong> Jika 5 titik berurutan di dasar gerhana menyimpang +0,030 mag dari model sementara MAD_residu = 0,004 mag, bolehkah kelimanya langsung dihapus sebagai outlier?</li><li><strong>Latihan mengubah:</strong> Mengapa siklus buang-outlier lalu fit-ulang tidak boleh diulang terus-menerus hingga kurva terlihat mulus?</li></ul>
<h4>Batas Cakupan</h4><p>Menjaga integritas statistik data pengamatan.</p>
<h4>Keterkaitan</h4><p>Daftar parameter final beserta ralatnya dirangkum dalam format standar pada Subbab 14E.</p>
<p><strong>Sumber:</strong> Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10; Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5.</p>
</details>

<details>
<summary><h3>E. Ringkasan Audit Residu dan Format Pelaporan Parameter Akhir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun tabel hasil parameter akhir beserta indikator mutu fit dan batasan model yang dipakai.</p>
<h4>Poin bahasan</h4><ul><li>Daftar wajib: nilai parameter, ralat +/- 1 sigma, parameter tetap, dan &chi;^2_red</li><li>Pencatatan asumsi model (filter, hukum limb darkening, nilai l_3)</li><li>Verifikasi konsistensi fisis sebelum publikasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Laporan solusi kurva cahaya lengkap mencakup tabel parameter bebas, daftar parameter terkunci, jumlah titik N, RMS residu, dan &chi;^2_red.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat lulus audit solusi: &chi;^2_red antara 0,7 dan 1,5, faktor derau merah &beta; &lt; 1,5, tidak ada residu sistematis &gt; 3&sigma; di dalam gerhana, serta ralat dilaporkan konsisten dengan angka bermakna.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel solusi melaporkan: T_0 = 2461294,3504 +/- 0,0002 BJD_TDB, i = 86,2 +/- 0,2 derajat, r_1 = 0,164 +/- 0,003, r_2 = 0,089 +/- 0,002, T_2/T_1 = 0,585 +/- 0,008 (T_1 = 10.000 K tetap), N = 142, RMS = 0,0041 mag, &chi;^2_red = 1,08.</p><ul><li><strong>Latihan meniru:</strong> Perbaiki penulisan angka bermakna berikut: i = 86,23481 +/- 0,24 derajat dan r_1 = 0,16412 +/- 0,0031.</li><li><strong>Latihan mengubah:</strong> Mengapa nilai parameter tetap (seperti T_1 dan koefisien limb darkening) wajib dicantumkan di samping tabel hasil?</li></ul>
<h4>Batas Cakupan</h4><p>Menutup analisis kurva cahaya satu pita filter.</p>
<h4>Keterkaitan</h4><p>Untuk memverifikasi suhu dan memecah degenerasi lebih jauh, analisis diperluas ke multi-filter pada Bab 15.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7 & 9; Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3.</p>
</details>

</details>

<details>
<summary><h2>Bab 15: Fotometri Multi-Filter (BVR / griz) pada Bintang Gerhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan nilai tambah pengamatan dalam dua atau lebih filter untuk memverifikasi rasio suhu, memetakan kurva indeks warna, dan mendeteksi third light.</p>

<details>
<summary><h3>A. Perbedaan Kedalaman Gerhana Antar-Filter sebagai Pengukur Suhu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan dan menghitung mengapa kedalaman gerhana primer dan sekunder berubah terhadap panjang gelombang filter (misalnya B, V, R).</p>
<h4>Poin bahasan</h4><ul><li>Ketergantungan rasio fluks benda hitam B_&lambda;(T_1) / B_&lambda;(T_2) terhadap &lambda;</li><li>Gerhana primer lebih dalam di filter biru (B) saat bintang panas tertutup</li><li>Gerhana sekunder lebih dalam di filter merah/inframerah (R/I)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada sistem dengan T_1 &gt; T_2, kontras kecerahan permukaan bintang panas terhadap bintang dingin paling tinggi di panjang gelombang pendek (filter B) dan mengecil di panjang gelombang panjang (filter R/I).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk panjang gelombang efektif &lambda; (&gt; 0) dan konstanta Planck kedua c_2 = 14388 mikrometer.K, pendekatan Wien memberi rasio kecerahan permukaan J_1(&lambda;) / J_2(&lambda;) &approx; exp((c_2 / &lambda;) &times; (1 / T_2 - 1 / T_1)) untuk T_1, T_2 &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah biner memiliki T_1 = 10.000 K dan T_2 = 5.000 K. Pada filter B (&lambda; = 0,44 mikrometer), eksponennya (14388/0,44) &times; (0,0002 - 0,0001) = 3,27 sehingga J_1/J_2 &approx; 26,3. Pada filter R (&lambda; = 0,65 mikrometer), eksponennya 2,21 sehingga J_1/J_2 &approx; 9,1; gerhana sekunder jauh lebih jelas di filter R.</p><ul><li><strong>Latihan meniru:</strong> Hitung rasio pendekatan Wien J_1 / J_2 pada filter V (&lambda; = 0,55 mikrometer) untuk T_1 = 10.000 K dan T_2 = 5.000 K.</li><li><strong>Latihan mengubah:</strong> Mengapa pengamatan gerhana sekunder bintang biner kontras suhu tinggi jauh lebih mudah dilakukan dengan filter R atau I daripada filter B?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas efek warna pada kedalaman gerhana; kalibrasi transformasi standar ada di Buku 15.</p>
<h4>Keterkaitan</h4><p>Perubahan kedalaman antar-filter teramati langsung pada kurva indeks warna di Subbab 15B.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 3 & 6; Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>B. Konstruksi Kurva Indeks Warna (B - V atau g - r) Sepanjang Fase Orbital</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun kurva selisih warna &Delta;(B - V) sepanjang fase orbital dan membaca arah pergeseran warnanya saat gerhana.</p>
<h4>Poin bahasan</h4><ul><li>Pengurangan magnitudo dua filter pada fase yang berpadanan</li><li>Peningkatan nilai (B - V) (memerah) saat bintang panas tertutup pada gerhana primer</li><li>Penurunan nilai (B - V) (membiru) saat bintang dingin tertutup pada gerhana sekunder</li></ul>
<h4>Definisi &amp; notasi</h4><p>&Delta;(B - V)(&phi;) = &Delta;m_B(&phi;) - &Delta;m_V(&phi;) adalah perubahan indeks warna relatif terhadap baseline luar-gerhana; nilai positif berarti cahaya total sistem memerah.</p>
<h4>Rumus &amp; prosedur</h4><p>Interpolasikan atau pasangkan pengamatan kuasi-simultan B dan V (selisih waktu &Delta;t &lt; 0,005 &times; P), lalu hitung &Delta;(B - V) = &Delta;m_B - &Delta;m_V dengan ralat &sigma;_BV = sqrt(&sigma;_B^2 + &sigma;_V^2).</p>
<h4>Contoh &amp; latihan</h4><p>Di luar gerhana, &Delta;(B - V) = 0,000. Saat dasar gerhana primer, sistem meredup +0,92 mag di filter B dan +0,75 mag di filter V. Maka &Delta;(B - V) = +0,92 - 0,75 = +0,17 mag (memerah karena cahaya didominasi bintang sekunder lebih dingin).</p><ul><li><strong>Latihan meniru:</strong> Jika saat gerhana sekunder sistem meredup +0,04 mag di B dan +0,09 mag di V, hitung &Delta;(B - V) dan jelaskan arah perubahan warnanya.</li><li><strong>Latihan mengubah:</strong> Apa penyebab kesalahan palsu pada kurva &Delta;(B - V) jika filter B dan V diambil bergantian tiap 20 menit saat gerhana berlangsung cepat?</li></ul>
<h4>Batas Cakupan</h4><p>Fokus pada konstruksi indeks warna relatif terhadap fase.</p>
<h4>Keterkaitan</h4><p>Jika gerhana primer bersifat total, indeks warna pada fase datar langsung mengungkap suhu bintang pendamping di Subbab 15C.</p>
<p><strong>Sumber:</strong> Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10; Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5.</p>
</details>

<details>
<summary><h3>C. Penentuan Suhu Komponen Sekunder dari Indeks Warna Saat Totalitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengisolasi warna sejati bintang depan saat gerhana total untuk menguji konsistensi rasio suhu T_2 / T_1.</p>
<h4>Poin bahasan</h4><ul><li>Isolasi cahaya murni bintang depan pada dasar datar totalitas</li><li>Koreksi pemerahan antarbintang E(B - V) sebelum konversi suhu</li><li>Pemeriksaan silang dengan rasio T_2 / T_1 hasil fit kurva cahaya</li></ul>
<h4>Definisi &amp; notasi</h4><p>Saat gerhana primer total (okultasi penuh bintang panas), seluruh fluks terukur berasal hanya dari bintang dingin di depan sehingga (B - V)_totalitas = (B - V)_2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung warna intrinsik: (B - V)_0,2 = (B - V)_totalitas - E(B - V), lalu konversikan ke T_2 memakai relasi warna-suhu standar (misalnya tabel Mamajek/Flower) dengan batas ketidakpastian &sigma;_T.</p>
<h4>Contoh &amp; latihan</h4><p>Saat totalitas gerhana primer, terukur (B - V)_totalitas = +0,72 mag dengan pemerahan E(B - V) = 0,08 mag. Warna intrinsik (B - V)_0,2 = +0,64 mag bersesuaian dengan bintang tipe G2V bersuhu T_2 &approx; 5.770 K, mengonfirmasi hasil fit 5.830 K.</p><ul><li><strong>Latihan meniru:</strong> Jika (B - V)_totalitas = +0,50 mag dan E(B - V) = 0,12 mag, berapakah warna intrinsik (B - V)_0,2?</li><li><strong>Latihan mengubah:</strong> Mengapa teknik isolasi suhu ini tidak berlaku apabila gerhana primer bersifat annular atau parsial?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas ekstraksi warna saat totalitas.</p>
<h4>Keterkaitan</h4><p>Pengamatan multi-filter juga dapat digabungkan sekaligus dalam satu proses fit simultan pada Subbab 15D.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 3 & 6; Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>D. Fit Simultan Multi-Filter untuk Mengunci Parameter Geometri Tunggal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjalankan pemodelan simultan pada dua atau tiga kurva filter (misalnya B, V, R) agar parameter geometri bersama lebih presisi.</p>
<h4>Poin bahasan</h4><ul><li>Pemisahan parameter bersama bebas-filter (i, r_1, r_2, e, T_0, P) dan parameter bergantung-filter (L_1/L_2, u, l_3)</li><li>Pembobotan berimbang antar-filter agar satu filter tidak mendominasi &chi;^2</li><li>Pengurangan ralat parameter geometri hingga 30-50%</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fit simultan meminimalkan &chi;^2_total = sum_f (&chi;^2_f / w_f) untuk semua filter f, memaksa i, r_1, dan r_2 bernilai tunggal yang konsisten di semua panjang gelombang.</p>
<h4>Rumus &amp; prosedur</h4><p>Normalisasikan bobot tiap filter f dengan rata-rata ralatnya sehingga kontribusi per titik sebanding. Parameter limb darkening u_f dan luminositas L_f diatur spesifik per filter f.</p>
<h4>Contoh &amp; latihan</h4><p>Fit terpisah filter V memberi r_1 = 0,164 +/- 0,004 dan filter R memberi r_1 = 0,161 +/- 0,004. Fit simultan BVR mengunci satu geometri tunggal dengan r_1 = 0,1625 +/- 0,0022 dan mempersempit ralat inklinasi dari +/- 0,25 menjadi +/- 0,12 derajat.</p><ul><li><strong>Latihan meniru:</strong> Manakah di antara parameter berikut yang harus dibuat sama untuk semua filter dalam fit simultan: inklinasi i, koefisien limb darkening u, fraksi luminositas L_1, dan radius relatif r_2?</li><li><strong>Latihan mengubah:</strong> Bagaimana ketergantungan third light l_3 terhadap filter jika bintang latar yang mengontaminasi bertipe M merah dingin?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas strategi fit simultan multi-pita.</p>
<h4>Keterkaitan</h4><p>Hasil fit multi-filter dirangkum dan dipersiapkan untuk alur perangkat lunak dan ekspor pada Bab 16.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

<details>
<summary><h3>E. Evaluasi Konsistensi Multi-Filter dan Koreksi Ekstingsi Warna Terakhir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memeriksa apakah residu di satu filter masih menyimpan sisa efek ekstingsi orde kedua yang mengganggu warna.</p>
<h4>Poin bahasan</h4><ul><li>Pembandingan kemiringan residu luar-gerhana antara filter B dan filter R</li><li>Verifikasi bahwa puncak efek refleksi dan kedalaman konsisten antar-filter</li><li>Keputusan apakah perlu transformasi ke sistem standar Johnson/Sloan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Transformasi standar mengonversi magnitudo instrumental diferensial ke sistem fotometri standar (misalnya V_std, B_std) memakai koefisien warna T_bv dari bintang standar.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk kajian morfologi dan kedalaman diferensial dalam satu instrumen, &Delta;m_instr sudah memadai bila |T_bv &times; &Delta;(B - V)| &lt; 0,005 mag; jika lebih besar, terapkan koreksi transformasi warna.</p>
<h4>Contoh &amp; latihan</h4><p>Pada biner dengan perubahan warna saat gerhana &Delta;(B - V) = +0,30 mag dan koefisien transformasi filter V kamera sebesar T_v = +0,04, selisih skala antara magnitudo instrumental dan V standar mencapai 0,04 &times; 0,30 = 0,012 mag, sehingga transformasi warna wajib diterapkan.</p><ul><li><strong>Latihan meniru:</strong> Hitung besar efek transformasi warna di filter B jika T_b = -0,05 dan perubahan warna gerhana &Delta;(B - V) = +0,20 mag.</li><li><strong>Latihan mengubah:</strong> Kapan fotometri tanpa filter (clear/CV) dapat diterima untuk penentuan T_min, tetapi tidak disarankan untuk pemodelan rasio suhu fisis?</li></ul>
<h4>Batas Cakupan</h4><p>Menutup pembahasan fotometri multi-filter.</p>
<h4>Keterkaitan</h4><p>Alur analisis multi-filter ini dieksekusi menggunakan perangkat lunak khusus pada Bab 16.</p>
<p><strong>Sumber:</strong> Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 3 & 10; Romanishin, W. (2006), Intro. Astronomical Photometry Using CCDs, Bab 3 & 7.</p>
</details>

</details>

<details>
<summary><h2>Bab 16: Perangkat Lunak Analisis Kurva Gerhana dan Standar Ekspor AAVSO/VSX</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan alur kerja praktis perangkat lunak standar (AstroImageJ, Peranso, VStar, PHOEBE) serta format pelaporan resmi ke basis data pengamat bintang variabel.</p>

<details>
<summary><h3>A. Alur Kerja Fotometri Diferensial Berbasis AstroImageJ (AIJ)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengoperasikan modul Multi-Aperture dan Multi-Plot di AstroImageJ untuk menghasilkan tabel deret waktu bersih serta detrending awal.</p>
<h4>Poin bahasan</h4><ul><li>Pengaturan apertur target, pembanding (C1..Ck), dan bintang cek</li><li>Konversi otomatis kolom BJD_TDB pada tabel pengukuran AIJ</li><li>Ekspor berkas tabel pengukuran (.tbl / .csv) untuk analisis lanjut</li></ul>
<h4>Definisi &amp; notasi</h4><p>AstroImageJ (AIJ) adalah perangkat lunak sumber terbuka berbasis ImageJ yang dirancang khusus untuk fotometri diferensial deret waktu presisi tinggi dan pemodelan transit/gerhana.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur AIJ: (1) buka tumpukan FITS terkalibrasi (atau jalankan Data Processor); (2) jalankan Multi-Aperture dengan mode radius variabel (1,5 &times; FWHM); (3) pilih ansambel pembanding ber-RMS terendah di Multi-Plot dan ekspor rel_flux_T1 serta BJD_TDB.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 120 citra Algol dengan rata-rata FWHM = 3,20 px di AIJ, mode apertur variabel 1,5 &times; FWHM menetapkan radius apertur r_ap = 1,5 &times; 3,20 = 4,80 px (anulus langit 8,0..12,0 px). Bersama 3 bintang pembanding, AIJ menghasilkan RMS bintang cek 0,0042 mag dan kolom BJD_TDB otomatis.</p><ul><li><strong>Latihan meniru:</strong> Mengapa saat mengaktifkan konversi BJD_TDB di AIJ, koordinat J2000 target dan koordinat geografis observatorium wajib diisi dengan benar?</li><li><strong>Latihan mengubah:</strong> Apa keuntungan memakai fitur detrending airmass bawaan di Multi-Plot AIJ dibanding mengoreksinya secara manual di luar?</li></ul>
<h4>Batas Cakupan</h4><p>Fokus pada alur penggunaan AstroImageJ untuk ekstraksi kurva cahaya.</p>
<h4>Keterkaitan</h4><p>Berkas CSV keluaran AIJ dapat langsung diimpor ke Peranso atau VStar pada Subbab 16B dan 16C.</p>
<p><strong>Sumber:</strong> Collins, K. A., Kielkopf, J. F., Stassun, K. G. & Hessman, F. V. (2017), AstroImageJ: Image Processing and Photometric Extraction for Ultra-Precise Astronomical Light Curves, AJ 153, 77; Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5.</p>
</details>

<details>
<summary><h3>B. Penentuan Waktu Minimum dan Analisis Periode dengan Peranso / VStar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggunakan Peranso atau VStar untuk menghitung T_min via Kwee-van Woerden serta menyusun kurva terlipat fase.</p>
<h4>Poin bahasan</h4><ul><li>Impor berkas teks/CSV kolom (JD/BJD, Mag, Err) ke Peranso/VStar</li><li>Eksekusi algoritma Kwee-van Woerden dan polinomial untuk T_min</li><li>Pencarian periode dengan PDM (Phase Dispersion Minimization) atau Lomb-Scargle</li></ul>
<h4>Definisi &amp; notasi</h4><p>Peranso adalah perangkat lunak analisis deret waktu bintang variabel populer untuk penentuan T_min dan periode; VStar adalah aplikasi lintas-platform gratis milik AAVSO dengan dukungan langsung basis data AID.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur T_min di Peranso: muat segmen gerhana tunggal, pilih menu 'Determine Minima -> Kwee-van Woerden', tandai batas simetris ingress-egress, lalu catat nilai T_min beserta ralat dan jenis metode.</p>
<h4>Contoh &amp; latihan</h4><p>Segmen data berdurasi 0,22 hari di sekitar gerhana primer dimuat ke modul minima Peranso. Pemilihan rentang simetris 62 titik (+/- 0,085 hari) menghasilkan T_min,KvW = 2461294,35042 +/- 0,00009 BJD_TDB, sedangkan fit polinomial derajat 4 memberi 2461294,35037 (selisih |&Delta;T| = 0,00005 hari atau 4,3 detik, konsisten dalam 1 sigma).</p><ul><li><strong>Latihan meniru:</strong> Mengapa dalam mencari periode bintang biner gerhana di VStar, metode PDM atau AoV sering lebih unggul daripada periodogram Lomb-Scargle standar?</li><li><strong>Latihan mengubah:</strong> Sebutkan kesalahan umum saat memberi batas kiri dan kanan pada modul Kwee-van Woerden di Peranso jika gerhana hanya terekam separuh.</li></ul>
<h4>Batas Cakupan</h4><p>Hanya membahas alur kerja fungsional Peranso dan VStar.</p>
<h4>Keterkaitan</h4><p>Selain T_min, kurva cahaya lengkap dapat dimodelkan secara fisis dengan PHOEBE di Subbab 16C.</p>
<p><strong>Sumber:</strong> Paunzen, E. & Vanmunster, T. (2016), Peranso - Light Curve and Period Analysis Software, AN 337, 239; AAVSO (2024), VStar User Manual & Variable Star Analysis Guide.</p>
</details>

<details>
<summary><h3>C. Alur Kerja Pemodelan Fisis dengan PHOEBE / Python</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyiapkan skrip Python PHOEBE dasar untuk memuat data kurva cahaya, mengatur parameter biner, dan menjalankan solver optimasi.</p>
<h4>Poin bahasan</h4><ul><li>Inisialisasi bundel biner baku (phoebe.default_binary)</li><li>Penambahan dataset kurva cahaya (add_dataset 'lc') dan passband</li><li>Penjalanan compute model dan solver optimasi (Nelder-Mead / Levenberg-Marquardt)</li></ul>
<h4>Definisi &amp; notasi</h4><p>PHOEBE (Physics Of Eclipsing Binaries) versi 2.x adalah pustaka Python standar riset modern untuk mensintesis dan mencocokkan kurva cahaya serta kecepatan radial bintang biner secara fisis.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur skrip PHOEBE: (1) b = phoebe.default_binary(); (2) b.add_dataset('lc', times=t, fluxes=f, sigmas=err, passband='Johnson:V'); (3) atur period, t0_supconj, incl, teff, requiv; (4) b.run_compute() dan jalankan solver.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan memasukkan vektor awal dari Bab 12 (P = 2,86731 hari, incl = 86,2 derajat, teff@primary = 10000 K, teff@secondary = 5830 K, rasio T_2/T_1 = 0,583) dan t0_supconj = 2461294,3504 ke bundel PHOEBE, run_compute menghasilkan &chi;^2_red awal 3,20, lalu solver Nelder-Mead menurunkannya menjadi 1,06 dengan T_2 akhir = 5810 K (perubahan 0,34%).</p><ul><li><strong>Latihan meniru:</strong> Mengapa pada PHOEBE waktu konjungsi superior (t0_supconj) dibedakan dari waktu periastron (t0_perpass) pada orbit eksentrik?</li><li><strong>Latihan mengubah:</strong> Bagaimana cara mengaktifkan parameter third light (l3) di dataset kurva cahaya PHOEBE saat melakukan pemodelan?</li></ul>
<h4>Batas Cakupan</h4><p>Membahas alur konseptual skrip PHOEBE/Python tanpa instalasi sistem.</p>
<h4>Keterkaitan</h4><p>Data mentah maupun hasil waktu minimum selanjutnya dilaporkan ke repositori komunitas sesuai Subbab 16D.</p>
<p><strong>Sumber:</strong> Prsa, A. et al. (2016), Physics Of Eclipsing Binaries. II. Toward the Increased Model Fidelity, ApJS 227, 29; Conroy, K. E. et al. (2020), Physics of Eclipsing Binaries. V. General Framework for Solving the Inverse Problem (PHOEBE 2.3), ApJS 250, 34.</p>
</details>

<details>
<summary><h3>D. Format Laporan Kurva Cahaya Standar AAVSO WebObs dan VSX</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun berkas teks Extended Format AAVSO yang valid untuk pengarsipan pengamatan deret waktu dan pelaporan T_min.</p>
<h4>Poin bahasan</h4><ul><li>Header wajib AAVSO Extended Format (#TYPE=EXTENDED, #OBSCODE, #SOFTWARE, #DELIM, #DATE=BJD)</li><li>Kolom data baku (NAME, DATE, MAG, MERR, FILT, TRANS, MTYPE, CNAME, CMAG, KNAME, KMAG, AMASS, GROUP, CHART, NOTES)</li><li>Pelaporan waktu minimum ke buletin IBVS / BAV / AAVSO</li></ul>
<h4>Definisi &amp; notasi</h4><p>AAVSO Extended Format adalah standar pertukaran data fotometri deret waktu internasional yang mensyaratkan metadata kalibrasi, bintang pembanding (CNAME), dan bintang cek (KNAME) dalam satu berkas ASCII.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan validasi AAVSO: #DATE=BJD (atau JD), MTYPE=STD atau DIF, nilai tak tersedia diisi 'na', serta setiap baris memiliki jumlah kolom tepat sama dengan header.</p>
<h4>Contoh &amp; latihan</h4><p>Header berkas: #TYPE=EXTENDED / #OBSCODE=XYZ / #SOFTWARE=AstroImageJ 5.3 / #DELIM=, / #DATE=BJD / #NAME,DATE,MAG,MERR,FILT,TRANS,MTYPE,CNAME,CMAG,KNAME,KMAG,AMASS,GROUP,CHART,NOTES. Jika CMAG = 3,120 dan selisih instrumental &Delta;m = -0,225 mag, maka baris data mencatat MAG = 3,120 + (-0,225) = 2,895 dengan MERR = 0,004 (total 15 kolom): ALGOL,2461294.3504,2.895,0.004,V,NO,STD,000-BBF-123,3.120,000-BBF-124,4.050,1.24,na,X12345,na.</p><ul><li><strong>Latihan meniru:</strong> Jika pengamat melaporkan magnitudo diferensial (Target - Pembanding) alih-alih magnitudo standar, nilai apa yang harus ditulis pada kolom MTYPE dan CMAG?</li><li><strong>Latihan mengubah:</strong> Mengapa kolom KNAME dan KMAG (bintang cek) sangat penting disertakan dalam pengajuan data AAVSO untuk riset biner gerhana?</li></ul>
<h4>Batas Cakupan</h4><p>Fokus pada standar format ekspor data.</p>
<h4>Keterkaitan</h4><p>Prosedur pengarsipan dan pengecekan katalog VSX melengkapi alur pada Subbab 16E.</p>
<p><strong>Sumber:</strong> AAVSO (2024), AAVSO Extended File Format Specification & WebObs Data Submission Guide; Watson, C. L., Henden, A. A. & Price, A. (2024), The International Variable Star Index (VSX) Manual, AAVSO.</p>
</details>

<details>
<summary><h3>E. Pengecekan Silang Katalog VSX / GCVS dan Etika Reproduksibilitas Data</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memeriksa efemeris referensi di VSX serta mendokumentasikan skrip dan log reduksi agar analisis dapat direproduksi pihak lain.</p>
<h4>Poin bahasan</h4><ul><li>Verifikasi ID bintang, koordinat J2000, tipe variabilitas, dan efemeris mutakhir di AAVSO VSX</li><li>Penyimpanan master calibration frame, log daftar bintang pembanding, dan skrip analisis</li><li>Pengarsipan versi bersih tabel CSV bersama README metadata</li></ul>
<h4>Definisi &amp; notasi</h4><p>VSX (Variable Star Index) adalah katalog aktif AAVSO yang menghimpun efemeris, periode, dan tipe terbaru bagi ratusan ribu bintang variabel termasuk bintang biner gerhana.</p>
<h4>Rumus &amp; prosedur</h4><p>Paket arsip reproduksibel minimal memuat 4 berkas: (1) tabel CSV deret waktu bersih; (2) catatan koordinat bintang target, C1..Ck, dan K; (3) berkas konfigurasi/skrip fit; (4) laporan ringkas T_min dan &chi;^2_red.</p>
<h4>Contoh &amp; latihan</h4><p>Sebelum mengirim waktu minimum baru T_obs = 2461294,35040 BJD_TDB untuk beta Per (Algol), analis memeriksa VSX dan menemukan efemeris terbaru T_0 = 2459800,46831 dan P = 2,867328 hari. Dari (2461294,35040 - 2459800,46831) / 2,867328 = 521,00146 diperoleh siklus E = 521 dan T_calc = 2459800,46831 + 521 &times; 2,867328 = 2461294,34620, sehingga O - C = 2461294,35040 - 2461294,34620 = +0,00420 hari.</p><ul><li><strong>Latihan meniru:</strong> Sebutkan 3 item informasi minimal yang wajib ditulis di dalam berkas README arsip studi kasus fotometri.</li><li><strong>Latihan mengubah:</strong> Mengapa kita perlu memverifikasi apakah bintang target di VSX merupakan anggota sistem ganda visual sebelum menentukan ukuran apertur fotometri?</li></ul>
<h4>Batas Cakupan</h4><p>Menutup Bab 16 mengenai perangkat lunak dan standar ekspor.</p>
<h4>Keterkaitan</h4><p>Seluruh alur dari Bab 2 hingga Bab 16 kini dirangkai menjadi satu studi kasus numerik utuh di Bab 17.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7 & 9; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 10.</p>
</details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Integrasi Lengkap: Dari 120 Bingkai FITS ke Solusi Kurva Gerhana Algol</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan rekapitulasi numerik ujung-ke-ujung pada satu set data simulasi realistis 120 bingkai FITS gerhana total agar seluruh rumus dari Bab 2–16 teruji konsisten.</p>

<details>
<summary><h3>A. Tahap 1: Audit Data Mentah, Kalibrasi Bad Pixel, dan Ekstraksi Fluks 120 Bingkai</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengikuti jejak numerik dari 120 bingkai FITS mentah hingga menghasilkan tabel fluks diferensial ber-flag bersih.</p>
<h4>Poin bahasan</h4><ul><li>Spesifikasi target uji: sistem biner gerhana total tipe EA, P = 2,86731 hari, filter V</li><li>Rekap kalibrasi bias/dark/flat dan interpolasi 2 piksel panas di dalam apertur</li><li>Penolakan 3 bingkai berawan dan konversi waktu ke BJD_TDB</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dataset uji terdiri atas 120 eksposur 120 detik dengan jeda baca 15 detik (cadence 135 detik, total 120 &times; 135 s = 16.200 s = 4,5 jam = 0,1875 hari) melintasi seluruh gerhana primer, dengan apertur beradius 5,0 piksel (n_pix = 78,5 px).</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan master dark dan master flat (Buku 11), tutup 2 bad pixel dengan median tetangga, lalu hitung rasio fluks diferensial terhadap ansambel 3 bintang pembanding. Buang bingkai dengan FWHM &gt; 3 &times; median atau awan tebal.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 120 bingkai awal, 3 bingkai pada menit ke-140 ditolak karena awan menurunkan fluks pembanding sebesar 45%, menyisakan 117 titik valid. Bintang cek menunjukkan RMS konstan 0,0041 mag dan konversi waktu menghasilkan rentang BJD_TDB 2461294,2560..2461294,4435.</p><ul><li><strong>Latihan meniru:</strong> Jika 120 bingkai diambil dengan eksposur 90 detik dan jeda baca CCD 15 detik, berapakah total waktu pengamatan dari awal hingga akhir (jam)?</li><li><strong>Latihan mengubah:</strong> Bagaimana cara memverifikasi secara cepat bahwa koreksi 2 bad pixel di tepi apertur tidak menggeser magnitudo bintang target lebih dari 0,002 mag?</li></ul>
<h4>Batas Cakupan</h4><p>Merekam jejak langkah akuisisi dan reduksi awal studi kasus.</p>
<h4>Keterkaitan</h4><p>Data 117 titik ber-BJD_TDB masuk ke Tahap 2 koreksi atmosfer dan normalisasi di Subbab 17B.</p>
<p><strong>Sumber:</strong> Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10; Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5.</p>
</details>

<details>
<summary><h3>B. Tahap 2: Koreksi Atmosfer, Normalisasi Baseline, dan Uji Bintang Cek</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan koreksi ekstingsi diferensial, menormalisasi baseline luar-gerhana, dan memverifikasi kestabilan bintang cek.</p>
<h4>Poin bahasan</h4><ul><li>Regresi airmass pada 42 titik luar-gerhana (k'_v = 0,18, k''_v &times; &Delta;(B-V) = -0,009 mag/airmass)</li><li>Penentuan baseline m_0 dan konversi ke fluks relatif F_rel</li><li>Verifikasi kemiringan sisa &lt; 0,001 mag/jam</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada studi kasus ini, bintang target memiliki indeks warna berbeda +0,30 mag terhadap ansambel pembanding, sementara airmass bergerak dari X = 1,10 (t_awal) hingga X = 1,85 (t_akhir).</p>
<h4>Rumus &amp; prosedur</h4><p>Koreksi warna-airmass: &Delta;m_corr = &Delta;m_raw - (-0,009) &times; X. Selanjutnya geser baseline luar-gerhana ke 0,0000 mag dan konversikan ke F_rel = 10^(-0,4 &times; &Delta;m_norm).</p>
<h4>Contoh &amp; latihan</h4><p>Selisih airmass &Delta;X = 0,75 menyebabkan kemiringan palsu -0,0068 mag pada data mentah. Setelah koreksi k''_v, kemiringan luar-gerhana turun menjadi +0,0003 mag/jam (&lt; 0,001). Baseline 42 titik luar-gerhana memberi F_rel = 1,0000 +/- 0,0006 dan RMS bintang cek = 0,0040 mag.</p><ul><li><strong>Latihan meniru:</strong> Hitung koreksi magnitudo di X = 1,85 jika koefisien warna-airmass adalah -0,012 mag/airmass.</li><li><strong>Latihan mengubah:</strong> Mengapa 42 titik luar-gerhana wajib dibagi di sisi sebelum ingress dan sesudah egress, bukan hanya di satu sisi saja?</li></ul>
<h4>Batas Cakupan</h4><p>Merekam langkah koreksi atmosfer dan normalisasi studi kasus.</p>
<h4>Keterkaitan</h4><p>Kurva F_rel bersih 117 titik siap diukur waktu minimum dan geometrinya di Subbab 17C.</p>
<p><strong>Sumber:</strong> Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 3 & 10; Romanishin, W. (2006), Intro. Astronomical Photometry Using CCDs, Bab 3 & 7.</p>
</details>

<details>
<summary><h3>C. Tahap 3: Pengukuran T_min KvW, Diagram O-C, Empat Kontak, Durasi, dan Kedalaman</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengekstrak seluruh besaran geometris utama dari kurva cahaya gerhana primer studi kasus.</p>
<h4>Poin bahasan</h4><ul><li>Penentuan T_min dengan metode Kwee-van Woerden</li><li>Pembaruan posisi O - C terhadap efemeris katalog</li><li>Pengukuran t_1..t_4, D, d, &tau;, dan &Delta;F_1</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sebanyak 75 titik di dalam gerhana digunakan untuk menghitung T_min via Kwee-van Woerden serta menentukan keempat waktu kontak dan kedalaman gerhana primer.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung T_min = -b/(2a), O - C = T_min - (T_0 + E &times; P), D = t_4 - t_1, d = t_3 - t_2, dan &Delta;F_1 = 1 - F_min,1.</p>
<h4>Contoh &amp; latihan</h4><p>Metode KvW menghasilkan T_min = 2461294,35040 +/- 0,00008 BJD_TDB, memberikan O - C = +0,0031 hari terhadap efemeris katalog. Pengukuran kontak memberi D = 0,1520 hari (3,65 jam), d = 0,0340 hari (0,82 jam), &tau; = 0,0590 hari, dan dasar datar F_min,1 = 0,4800 +/- 0,0012 (&Delta;F_1 = 0,5200).</p><ul><li><strong>Latihan meniru:</strong> Dari D = 0,1520 hari dan d = 0,0340 hari dengan P = 2,86731 hari, hitung rasio d / D dan durasi fase total &Delta;&phi;_D.</li><li><strong>Latihan mengubah:</strong> Mengapa kurva dasar datar selama 0,82 jam pada studi kasus ini langsung membuktikan bahwa gerhana bersifat total atau annular (bukan parsial)?</li></ul>
<h4>Batas Cakupan</h4><p>Merekam ekstraksi geometri dari kurva studi kasus.</p>
<h4>Keterkaitan</h4><p>Besaran D, d, dan &Delta;F_1 diterjemahkan menjadi tebakan parameter fisis di Subbab 17D.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

<details>
<summary><h3>D. Tahap 4: Penaksiran Parameter Awal dan Pencocokan Model PHOEBE</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengubah besaran geometri studi kasus menjadi tebakan awal (r_1+r_2, k, i, T_2/T_1) dan memverifikasi konvergensi fit numerik.</p>
<h4>Poin bahasan</h4><ul><li>Taksiran analitik: r_1 + r_2, k, i, dan rasio suhu (dengan data sekunder arsip &Delta;F_2 = 0,062)</li><li>Eksekusi fit numerik dengan T_1 = 10.000 K terkunci</li><li>Perbandingan parameter awal vs hasil fit konvergen</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dengan menambahkan kurva gerhana sekunder arsip filter V (&Delta;F_2 = 0,0620) pada fase 0,500, seluruh vektor awal fisis dapat dihitung lengkap sebelum optimasi.</p>
<h4>Rumus &amp; prosedur</h4><p>r_1 + r_2 &approx; sin(&pi; &times; D / P); k &approx; (D - d) / (D + d); T_2 / T_1 &approx; (&Delta;F_2 / &Delta;F_1)^(1/4).</p>
<h4>Contoh &amp; latihan</h4><p>Taksiran awal: D/P = 0,0530 memberi r_1 + r_2 &approx; 0,1658; k &approx; (0,152 - 0,034)/(0,152 + 0,034) = 0,634 (r_1 &approx; 0,101, r_2 &approx; 0,064); T_2/T_1 &approx; (0,062/0,520)^0,25 = 0,588 (T_2 &approx; 5.880 K). Fit PHOEBE konvergen pada i = 88,4 +/- 0,2 derajat, r_1 = 0,103 +/- 0,002, r_2 = 0,066 +/- 0,001, T_2 = 5.810 +/- 90 K.</p><ul><li><strong>Latihan meniru:</strong> Hitung persentase selisih antara taksiran awal k = 0,634 dan hasil fit konvergen r_2 / r_1 = 0,066 / 0,103 = 0,641.</li><li><strong>Latihan mengubah:</strong> Mengapa hasil fit r_1 dan r_2 sedikit lebih besar daripada taksiran analitik awal pada inklinasi 88,4 derajat?</li></ul>
<h4>Batas Cakupan</h4><p>Merekam tahap penaksiran awal hingga optimasi studi kasus.</p>
<h4>Keterkaitan</h4><p>Kualitas solusi akhir studi kasus diverifikasi lewat audit residu pada Subbab 17E.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7 & 9; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 10.</p>
</details>

<details>
<summary><h3>E. Tahap 5: Audit Residu Akhir, Ralat Bootstrap, dan Ekspor Laporan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menuntaskan audit residu studi kasus dan memverifikasi kelayakan publikasi ke basis data internasional.</p>
<h4>Poin bahasan</h4><ul><li>Evaluasi &chi;^2_red = 1,07 dan uji derau merah (&beta; = 1,12)</li><li>Validasi ralat parameter lewat 500 kali residual bootstrap</li><li>Pengemasan laporan AAVSO/VSX dan ringkasan temuan fisis</li></ul>
<h4>Definisi &amp; notasi</h4><p>Solusi studi kasus dinyatakan tuntas apabila memenuhi seluruh ambang mutu statistik pada Bab 14 dan siap diarsipkan sesuai standar Bab 16.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat tuntas: &chi;^2_red di [0,7, 1,5], &beta; &lt; 1,5, tanpa residu sistematis &gt; 3&sigma;.</p>
<h4>Contoh &amp; latihan</h4><p>Audit residu 117 titik memberi RMS = 0,0041 mag, &chi;^2_red = 1,07 (N = 117, M = 5), dan faktor derau merah &beta; = 1,12 (&lt; 1,5). Tidak ada titik pencilan tersisa. Berkas AAVSO Extended Format dan laporan T_min = 2461294,35040 +/- 0,00008 BJD_TDB siap dikirim ke VSX/AAVSO.</p><ul><li><strong>Latihan meniru:</strong> Jika pada studi kasus lain diperoleh &chi;^2_red = 1,07 tetapi &beta; = 1,85, langkah apa yang harus dilakukan sebelum melaporkan ralat parameter?</li><li><strong>Latihan mengubah:</strong> Susun satu paragraf ringkas merangkum karakteristik sistem biner hasil studi kasus ini untuk pembaca awam astronomi.</li></ul>
<h4>Batas Cakupan</h4><p>Menutup studi kasus integrasi lengkap fotometri gerhana.</p>
<h4>Keterkaitan</h4><p>Pengalaman dari studi kasus ini dirangkum bersama seluruh seri Buku 09–16 pada Bab 18.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

</details>

<details>
<summary><h2>Bab 18: Ringkasan Cabang Astronomi Observasional dan Astrofotografi (Buku 09–16) serta Peta Keterhubungan Lintas Buku</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh rantai instrumen dan analisis data pada rumpun Astronomi Observasional dan Astrofotografi (Buku 09–16), sekaligus memetakan serah terima teori ke Buku 07 dan transisi ke rumpun berikutnya.</p>

<details>
<summary><h3>A. Sintesis Rantai Instrumen dan Akuisisi (Buku 09–12)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melihat keterkaitan utuh antara optik teleskop, sistem pemandu (guiding), sensor CCD/CMOS, dan teknik astrofotografi.</p>
<h4>Poin bahasan</h4><ul><li>Optik & resolusi teleskop (Buku 09) sebagai pembatas kualitas PSF</li><li>Dudukan ekuatorial & autoguiding (Buku 10) menjaga bintang tetap di dalam apertur</li><li>Karakteristik sensor CCD/CMOS & kalibrasi dasar (Buku 11) serta seni citra (Buku 12)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rantai akuisisi observasional mengubah foton bintang menjadi bilangan ADU terkalibrasi dengan menjaga rasio sinyal-terhadap-derau (SNR) dan kesetiaan waktu.</p>
<h4>Rumus &amp; prosedur</h4><p>Kualitas fotometri akhir dibatasi oleh mata rantai terlemah: melihat (seeing/optik) menentukan lebar PSF, pelacakan menentukan pergeseran piksel, dan linearitas/kalibrasi sensor menentukan lantai derau.</p>
<h4>Contoh &amp; latihan</h4><p>Pada studi kasus Bab 17, kesalahan pelacakan dudukan sebesar 8 piksel (Buku 10) atau kegagalan master flat (Buku 11) akan langsung merusak kestabilan bintang cek di atas batas 0,005 mag.</p><ul><li><strong>Latihan meniru:</strong> Sebutkan satu dampak langsung keakuratan fotometri kurva cahaya jika kalibrasi flat-field (Buku 11) dilewati saat terjadi pergeseran posisi bintang sebesar 15 piksel.</li><li><strong>Latihan mengubah:</strong> Mengapa kamera CMOS modern berderau baca rendah tetap memerlukan koreksi non-linearitas atau batas saturasi ketat dalam fotometri gerhana?</li></ul>
<h4>Batas Cakupan</h4><p>Merangkum aspek perangkat keras dan akuisisi pada Buku 09–12.</p>
<h4>Keterkaitan</h4><p>Foton yang terekam pada citra FITS selanjutnya diolah oleh alur astrometri, spektroskopi, reduksi, dan fotometri di Subbab 18B.</p>
<p><strong>Sumber:</strong> Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 3 & 10; Romanishin, W. (2006), Intro. Astronomical Photometry Using CCDs, Bab 3 & 7.</p>
</details>

<details>
<summary><h3>B. Sintesis Pengolahan Data dan Analisis Ilmiah (Buku 13–16)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyatukan peran astrometri, spektroskopi, alur reduksi RAW-ke-katalog, dan studi kasus fotometri deret waktu.</p>
<h4>Poin bahasan</h4><ul><li>Astrometri & WCS (Buku 13) untuk identifikasi otomatis target, C1..Ck, dan konversi BJD_TDB</li><li>Spektroskopi observasional (Buku 14) sebagai pemasok T_1 dan rasio massa q</li><li>Pipeline RAW-ke-katalog (Buku 15) dan pembacaan kurva gerhana (Buku 16)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Alur pengolahan data menjembatani citra FITS mentah menjadi katalog magnitudo presisi dan parameter fisis biner gerhana.</p>
<h4>Rumus &amp; prosedur</h4><p>Integrasi lintas-buku: WCS (Buku 13) + kalibrasi berantai (Buku 15) menghasilkan tabel bersih; T_1 dari spektrum (Buku 14) mengunci skala suhu dalam fit kurva cahaya (Buku 16).</p>
<h4>Contoh &amp; latihan</h4><p>Dalam studi kasus Bab 17, tanpa nilai T_1 = 10.000 K dari pengamatan spektroskopi (Buku 14), fit kurva cahaya satu filter V hanya mampu menentukan rasio T_2/T_1 = 0,581 dan tidak dapat mengunci suhu absolut komponen sekunder.</p><ul><li><strong>Latihan meniru:</strong> Mengapa akurasi koordinat WCS dari Buku 13 penting ketika menjalankan fotometri apertur otomatis pada ratusan bingkai FITS?</li><li><strong>Latihan mengubah:</strong> Jelaskan bagaimana alur reduksi massal di Buku 15 berbeda fokusnya dari analisis deret waktu satu target di Buku 16.</li></ul>
<h4>Batas Cakupan</h4><p>Merangkum aspek pengolahan data pada Buku 13–16.</p>
<h4>Keterkaitan</h4><p>Keluaran fisis Buku 16 menyerahkan data empiris kembali ke teori evolusi dan struktur biner pada Subbab 18C.</p>
<p><strong>Sumber:</strong> Birney, D. S., Gonzalez, G. & Oesper, D. (2006), Observational Astronomy, ed. 2, Cambridge UP, Bab 10; Howell, S. B. (2006), Handbook of CCD Astronomy, ed. 2, Cambridge UP, Bab 5.</p>
</details>

<details>
<summary><h3>C. Peta Serah Terima ke Teori Biner Gerhana (Buku 07) dan Fisika Bintang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memetakan batasan tegas antara pengukuran observasional di Buku 16 dan pemodelan teoretis bintang biner di Buku 07.</p>
<h4>Poin bahasan</h4><ul><li>Apa yang dihasilkan Buku 16: T_min, O-C, D, d, &Delta;F, r_1, r_2, i, T_2/T_1</li><li>Apa yang dibahas di Buku 07: hukum Kepler biner, kurva kecepatan radial, potensial Roche, dan evolusi transfer massa</li><li>Sinergi fotometri + spektroskopi untuk massa dan radius absolut (M_1, M_2, R_1, R_2)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kurva cahaya fotometri saja hanya memberi radius relatif (R/a) dan inklinasi i; kombinasi dengan kurva kecepatan radial (Buku 07 & 14) memecah skala jarak pisah a sehingga massa dan radius absolut terhitung.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat penentuan massa absolut bintang biner: f(M) dari spektroskopi digabung dengan inklinasi i hasil fit kurva cahaya (Buku 16) untuk memperoleh M_1, M_2 dalam satuan massa Matahari.</p>
<h4>Contoh &amp; latihan</h4><p>Buku 16 menghasilkan inklinasi i = 88,4 derajat dan r_1 = 0,103. Saat digabungkan dengan semiamplitudo kecepatan radial K_1 dan K_2 di Buku 07, jarak pisah a dapat dihitung dalam kilometer sehingga radius bintang R_1 = r_1 &times; a diketahui secara mutlak.</p><ul><li><strong>Latihan meniru:</strong> Besaran manakah yang DAPAT diperoleh dari kurva cahaya fotometri saja (Buku 16), dan besaran manakah yang WAJIB menunggu data kecepatan radial (Buku 07): inklinasi i, radius relatif r_1, massa total M_1+M_2, atau rasio suhu T_2/T_1?</li><li><strong>Latihan mengubah:</strong> Mengapa diagram O-C kuadratik dari Buku 16 menjadi bukti empiris utama bagi teori transfer massa konservatif di Buku 07?</li></ul>
<h4>Batas Cakupan</h4><p>Mempertegas batas cakupan antara observasi (Buku 16) dan teori biner (Buku 07).</p>
<h4>Keterkaitan</h4><p>Metodologi fotometri deret waktu presisi tinggi ini juga menjadi fondasi langsung bagi rumpun Eksoplanet di Subbab 18D.</p>
<p><strong>Sumber:</strong> Kallrath, J. & Milone, E. F. (2009), Eclipsing Binary Stars: Modeling and Analysis, ed. 2, Springer, Bab 2 & 3; Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7.</p>
</details>

<details>
<summary><h3>D. Jembatan Transisi Menuju Rumpun Eksoplanet dan Sistem Planet (Buku 17)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan bagaimana seluruh keterampilan membaca kurva cahaya gerhana berlanjut langsung ke deteksi transit eksoplanet pada Buku 17.</p>
<h4>Poin bahasan</h4><ul><li>Kesamaan matematis: transit eksoplanet adalah kasus khusus gerhana annular dengan rasio k = R_p / R_* &lt;&lt; 1</li><li>Perbedaan skala presisi: kedalaman biner 10-50% vs kedalaman transit planet 0,01-1%</li><li>Kebutuhan kontrol derau merah dan detrending ekstrem pada fotometri eksoplanet</li></ul>
<h4>Definisi &amp; notasi</h4><p>Transit eksoplanet mengikuti geometri waktu kontak t_1..t_4 dan durasi D, d yang identik dengan gerhana annular pada Buku 16, namun dengan kedalaman &Delta;F = (R_p / R_*)^2 yang jauh lebih dangkal.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk planet kecil (k = R_p / R_* &lt;&lt; 1) tanpa emisi termal signifikan di optik: &Delta;F &approx; (R_p / R_*)^2. Bumi melintasi Matahari hanya memberi kedalaman (1 / 109)^2 &approx; 0,000084 (84 ppm).</p>
<h4>Contoh &amp; latihan</h4><p>Jika Jupiter (R_p / R_* &approx; 0,10) melintas di depan bintang mirip Matahari, kedalaman transitnya &Delta;F &approx; (0,10)^2 = 0,010 (1% atau 0,011 mag). Untuk mendeteksi sinyal 1% ini dengan SNR_ecl &ge; 10 dalam 36 titik, derau per titik harus ditekan di bawah 0,006 mag.</p><ul><li><strong>Latihan meniru:</strong> Hitung kedalaman transit &Delta;F dalam persen dan ppm untuk eksoplanet beradius 2 kali Bumi (R_p / R_* = 0,0183) yang melintas di depan bintang mirip Matahari.</li><li><strong>Latihan mengubah:</strong> Mengapa pengalaman menangani derau merah (&beta;), koreksi airmass orde dua, dan limb darkening dari Buku 16 menjadi syarat mutlak sebelum meneliti transit eksoplanet di Buku 17?</li></ul>
<h4>Batas Cakupan</h4><p>Menutup keterkaitan ke rumpun Eksoplanet dan Sistem Planet.</p>
<h4>Keterkaitan</h4><p>Buku 17 (rumpun Eksoplanet dan Sistem Planet) akan melanjutkan langsung konsep kurva cahaya ini ke metode deteksi dan karakterisasi planet luar tata surya.</p>
<p><strong>Sumber:</strong> Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 3 & 10; Romanishin, W. (2006), Intro. Astronomical Photometry Using CCDs, Bab 3 & 7.</p>
</details>

<details>
<summary><h3>E. Daftar Periksa Kompetensi Akhir Rumpun Astronomi Observasional dan Astrofotografi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melakukan evaluasi mandiri atas penguasaan seluruh alur observasi fotometri dari langit malam hingga solusi kurva gerhana siap publikasi.</p>
<h4>Poin bahasan</h4><ul><li>Penguasaan perencanaan sesi, kalibrasi FITS, dan ekstraksi diferensial</li><li>Kemampuan menentukan T_min presisi, diagram O-C, D, d, dan kedalaman</li><li>Kesiapan menafsirkan solusi fit kurva cahaya beserta audit residunya secara kritis</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kompetensi tuntas rumpun observasional ditandai oleh kemampuan menjalankan siklus penuh pengamatan hingga pelaporan data terverifikasi secara mandiri dan reproduksibel.</p>
<h4>Rumus &amp; prosedur</h4><p>Checklist kelulusan mandiri: (1) kalibrasi & BJD_TDB terverifikasi; (2) ekstingsi & baseline bersih (kemiringan &lt; 0,001 mag/jam); (3) T_min dengan ralat realistis; (4) fit &chi;^2_red ~ 1 dengan audit derau merah; (5) paket ekspor standar AAVSO/VSX.</p>
<h4>Contoh &amp; latihan</h4><p>Seorang pembaca yang menuntaskan Buku 09–16 kini mampu mengambil 120 citra FITS mentah bintang gerhana, mereduksinya di AstroImageJ, mengukur T_min di Peranso, mencocokkan model awal di PHOEBE, dan menerbitkan pengamatan ke VSX dengan dokumentasi lengkap.</p><ul><li><strong>Latihan meniru:</strong> Susun daftar 5 langkah berurutan dari persiapan sebelum pengamatan hingga pengiriman laporan akhir untuk proyek fotometri gerhana pertamamu.</li><li><strong>Latihan mengubah:</strong> Identifikasi satu mata rantai dalam alur Buku 09–16 yang paling berisiko menimbulkan galat sistematis terbesar pada waktu minimum T_min dan jelaskan cara mencegahnya.</li></ul>
<h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian Blueprint Buku 16 dan rumpun Astronomi Observasional dan Astrofotografi.</p>
<h4>Keterkaitan</h4><p>Estafet penulisan blueprint berlanjut ke Rumpun Eksoplanet dan Sistem Planet pada Blueprint Buku 17.</p>
<p><strong>Sumber:</strong> Budding, E. & Demircan, O. (2007), Introduction to Astronomical Photometry, ed. 2, Cambridge UP, Bab 7 & 9; Chromey, F. R. (2016), To Measure the Sky, ed. 2, Cambridge UP, Bab 10.</p>
</details>

</details>

