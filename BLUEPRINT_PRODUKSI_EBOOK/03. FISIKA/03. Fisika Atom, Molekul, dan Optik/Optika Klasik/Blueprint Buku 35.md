<h1>Interferensi Cahaya: Young, Michelson, dan Fabry-Perot</h1>

<h2>Daftar Bab Buku 35</h2>

<p><strong>Bidang:</strong> 03. FISIKA<br>
<strong>Cabang:</strong> 03. Fisika Atom, Molekul, dan Optik<br>
<strong>Rumpun:</strong> Optika Klasik<br>
<strong>Identitas Buku:</strong> No. 137 — <em>Blueprint Buku 35.md</em><br>
<strong>Bahasa:</strong> Bahasa Indonesia baku (istilah teknis asli dipertahankan bila diperlukan)</p>

<p><strong>Batas Cakupan:</strong> Superposisi dua gelombang dan konservasi energi; koherensi temporal dan spasial; percobaan celah ganda Young; lapisan tipis dan pergeseran fasa pantulan π; cincin Newton; interferometer Michelson; interferometri multi-berkas dan persamaan Airy; etalon Fabry–Perot, FSR, dan finesse; interferometer Mach–Zehnder dan Sagnac; metrologi optik; diagram fasor; serta FTIR dasar. TIDAK membahas interferensi kuantum (dibahas di cabang <em>Fisika Kuantum</em>), TIDAK membahas difraksi penuh dan resolving power kisi (dibahas di <em>Buku 36</em>), serta TIDAK membahas polarisasi cahaya (dibahas di <em>Buku 37</em>).</p>

<p><strong>Sumber Primer &amp; Otoritatif Utama:</strong> Hecht, E. (2017), <em>Optics</em>, 5th ed. Global Edition, Pearson Education Limited (ISBN 978-1-292-09693-3); Griffiths, D. J. (2017), <em>Introduction to Electrodynamics</em>, 4th ed., Cambridge University Press.</p>

<details>
<summary><h2>Bab 1: Prinsip Superposisi dan Syarat Interferensi Cahaya</h2></summary>
<p><strong>Catatan:</strong> Membangun fondasi interferensi gelombang elektromagnetik klasik dari penjumlahan amplitudo medan listrik.</p>
  <details>
  <summary><h3>A. Superposisi Linear Dua Gelombang Harmonik</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan dua medan listrik E_1 dan E_2 sefrekuensi di satu titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung intensitas resultan I = I_1 + I_2 + 2·sqrt(I_1·I_2)·cos(delta).</p>
  <h4>Poin bahasan</h4><p>Suku interferensi 2·sqrt(I_1·I_2)·cos(delta); interferensi konstruktif (delta = 2m·pi) dan destruktif (delta = (2m+1)·pi).</p>
  <h4>Definisi &amp; notasi</h4><p>I = 4·I_0·cos^2(delta/2) bila I_1 = I_2 = I_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung beda fasa delta antara kedua gelombang. 2. Substitusikan I_1, I_2, dan cos(delta) ke persamaan intensitas. 3. Periksa kasus khusus delta = 0 dan pi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua berkas sama kuat I_0 berinterferensi konstruktif menghasilkan 4·I_0, bukan 2·I_0. Latihan: berapa intensitas bila delta = pi/2? (Kunci: 2·I_0 karena cos(pi/2) = 0). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan dispersi material tinggi untuk Superposisi Linear Dua Gelombang Harmonik.</p>
  <h4>Keterkaitan</h4><p>Subbab 1.A: Menghubungkan teori dengan uji meja (Superposisi Linear Dua Gelombang Harmonik).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Superposisi Linear Dua Gelombang Harmonik: mencampur polarisasi ortogonal.</p>
  </details>
  <details>
  <summary><h3>B. Konservasi Energi pada Pola Interferensi</h3></summary>
  <p><strong>Catatan:</strong> Menjawab pertanyaan ke mana energi hilang di frinji gelap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan rata-rata ruang intensitas tetap sama dengan I_1 + I_2.</p>
  <h4>Poin bahasan</h4><p>Energi tidak musnah di garis gelap melainkan dialihkan ke garis terang sehingga rata-rata cos(delta) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>⟨I⟩ = I_1 + I_2 = 2·I_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Integralkan 4·I_0·cos^2(delta/2) sepanjang satu periode penuh. 2. Bagi dengan panjang periode untuk mendapat 2·I_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada celah ganda seimbang, puncak terang 4·I_0 dan lembah gelap 0 rata-ratanya tepat 2·I_0. Latihan: mengapa pola interferensi tidak melanggar hukum kekekalan energi? (Kunci: karena energi hanya didistribusikan ulang secara ruang). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian laser pulsa ultrasingkat untuk Konservasi Energi pada Pola Interferensi.</p>
  <h4>Keterkaitan</h4><p>Subbab 1.B: Mengantar transisi ke Buku 36 (Konservasi Energi pada Pola Interferensi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Konservasi Energi pada Pola Interferensi: mengabaikan fasa pantul 180 derajat.</p>
  </details>
  <details>
  <summary><h3>C. Lintasan Optik (OPL) dan Beda Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan indeks bias medium n dengan beda fasa geometris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung delta = (2·pi/lambda_0)·Delta(OPL).</p>
  <h4>Poin bahasan</h4><p>OPL = n·d; perubahan medium memperlambat kecepatan cahaya dan memperpendek panjang gelombang menjadi lambda_0/n.</p>
  <h4>Definisi &amp; notasi</h4><p>delta = k_0 · (OPL_2 - OPL_1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kalikan panjang geometris tiap jalur dengan indeks bias mediumnya. 2. Ambil selisih kedua lintasan optik. 3. Kalikan 2·pi/lambda_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cahaya 600 nm melewati kaca tipis n = 1,50 setebal 2 um menambah OPL sebesar 0,50 × 2 = 1,0 um dibanding udara. Latihan: berapa pergeseran fasa yang ditimbulkan? (Kunci: 1.000/600 = 5/3 gelombang ≈ 3,33·pi rad). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk amplitudo skalar sejajar untuk Lintasan Optik (OPL) dan Beda Fasa.</p>
  <h4>Keterkaitan</h4><p>Subbab 1.C: Dasar bagi kalibrasi interferometer (Lintasan Optik (OPL) dan Beda Fasa).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Lintasan Optik (OPL) dan Beda Fasa: menjumlah intensitas alih-alih amplitudo.</p>
  </details>
  <details>
  <summary><h3>D. Visibilitas (Kontras) Frinji Interferensi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ketajaman perbedaan antara garis terang dan garis gelap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung V = (I_max - I_min) / (I_max + I_min).</p>
  <h4>Poin bahasan</h4><p>Visibilitas bernilai 0 (tak ada frinji) hingga 1 (kontras sempurna saat I_min = 0).</p>
  <h4>Definisi &amp; notasi</h4><p>V = 2·sqrt(I_1·I_2)/(I_1 + I_2) (untuk koherensi penuh).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur intensitas maksimum dan minimum bersebelahan. 2. Substitusikan ke (I_max - I_min)/(I_max + I_min).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila I_1 = 9 dan I_2 = 1, maka I_max = 16, I_min = 4, sehingga V = (16 - 4)/(16 + 4) = 0,60. Latihan: berapa rasio intensitas berkas agar V = 1? (Kunci: I_1 = I_2). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Di luar analisis elemen hingga optik untuk Visibilitas (Kontras) Frinji Interferensi.</p>
  <h4>Keterkaitan</h4><p>Subbab 1.D: Terkait langsung dengan kontras frinji (Visibilitas (Kontras) Frinji Interferensi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Visibilitas (Kontras) Frinji Interferensi: mengira energi lenyap di garis gelap.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Buku 35 terhadap Difraksi, Polarisasi, dan Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas tegas antara interferensi klasik dan topik tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan urutan bacaan seri Optika Klasik.</p>
  <h4>Poin bahasan</h4><p>Buku 35 membahas interferensi klasik; Buku 36 membahas difraksi &amp; kisi; Buku 37 membahas polarisasi; interferensi kuantum berada di cabang Fisika Kuantum.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta: Buku 35 → 36 → 37.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan Buku 35 untuk interferensi dua berkas dan multi-berkas. 2. Rujuk Buku 36 saat lebar celah memodulasi amplop difraksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pola cincin Newton dan etalon Fabry-Perot adalah inti Buku 35, sedangkan daya pisah kisi difraksi dibahas di Buku 36. Latihan: di buku mana hukum Malus dibahas? (Kunci: Buku 37). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada media isotropik linier untuk Batas Cakupan Buku 35 terhadap Difraksi, Polarisasi, dan Kuantum.</p>
  <h4>Keterkaitan</h4><p>Subbab 1.E: Prasyarat pembacaan resolusi spektral (Batas Cakupan Buku 35 terhadap Difraksi, Polarisasi, dan Kuantum).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Batas Cakupan Buku 35 terhadap Difraksi, Polarisasi, dan Kuantum: memakai jarak geometris tanpa indeks bias.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Koherensi Temporal dan Koherensi Spasial</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan syarat praktis mengapa sumber cahaya tertentu membentuk frinji tajam dan yang lain tidak.</p>
  <details>
  <summary><h3>A. Koherensi Temporal dan Panjang Koherensi (L_c)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan lebar spektrum sumber dengan beda lintasan maksimum yang masih menampilkan frinji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung L_c ≈ lambda^2 / Delta lambda dan waktu koherensi tau_c.</p>
  <h4>Poin bahasan</h4><p>Laser pita sempit memiliki L_c meter hingga kilometer; lampu natrium beberapa cm; cahaya putih hanya ~1–2 um.</p>
  <h4>Definisi &amp; notasi</h4><p>L_c = c·tau_c ≈ lambda^2 / Delta lambda.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil lambda pusat dan lebar pita Delta lambda. 2. Hitung lambda^2 / Delta lambda. 3. Pastikan beda lintasan interferometer kurang dari L_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LED merah lambda = 630 nm dengan Delta lambda = 20 nm memiliki L_c ≈ 630^2 / 20 ≈ 20 um. Latihan: mengapa interferensi cahaya putih sulit diamati pada interferometer Michelson berlengan tak sama? (Kunci: karena beda lintasan cepat melampaui panjang koherensi cahaya putih yang hanya ~1–2 um). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Tanpa polarisasi eliptis Buku 37 untuk Koherensi Temporal dan Panjang Koherensi (L_c).</p>
  <h4>Keterkaitan</h4><p>Subbab 2.A: Menutup rangkaian analisis lintasan (Koherensi Temporal dan Panjang Koherensi (L_c)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Koherensi Temporal dan Panjang Koherensi (L_c): lupa faktor dua jalur bolak-balik.</p>
  </details>
  <details>
  <summary><h3>B. Koherensi Spasial dan Ukuran Sumber Cahaya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa celah tunggal sempit wajib diletakkan di depan lampu sebelum celah ganda Young.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar koherensi spasial d_s ≈ lambda·L / w_s.</p>
  <h4>Poin bahasan</h4><p>Sumber diperluas terdiri atas banyak titik pemancar independen yang saling mengaburkan frinji.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat tajam: w_s · d / L ≤ lambda/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur lebar celah sumber awal w_s dan jaraknya L ke bidang celah ganda. 2. Perkecil w_s bila frinji tampak kabur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cahaya matahari memiliki sudut tampak ~0,5° (~0,009 rad) sehingga lebar koherensi spasialnya di Bumi hanya sekitar 60 um. Latihan: apa yang terjadi pada frinji Young jika celah sumber awal diperlebar terus? (Kunci: kontras frinji turun drastis hingga menghilang). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Asumsi cermin bebas serapan penuh untuk Koherensi Spasial dan Ukuran Sumber Cahaya.</p>
  <h4>Keterkaitan</h4><p>Subbab 2.B: Bekal analisis rongga multi-pantul (Koherensi Spasial dan Ukuran Sumber Cahaya).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Koherensi Spasial dan Ukuran Sumber Cahaya: mencampur polarisasi ortogonal.</p>
  </details>
  <details>
  <summary><h3>C. Derajat Koherensi Kompleks |gamma_12|</h3></summary>
  <p><strong>Catatan:</strong> Menggeneralisasi rumus intensitas untuk cahaya koheren sebagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan visibilitas terukur langsung dengan |gamma_12|.</p>
  <h4>Poin bahasan</h4><p>I = I_1 + I_2 + 2·sqrt(I_1·I_2)·|gamma_12|·cos(delta - alpha); |gamma_12| = 1 (koheren penuh), 0 (inkoheren).</p>
  <h4>Definisi &amp; notasi</h4><p>V = |gamma_12| saat I_1 = I_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur visibilitas frinji sebagai fungsi beda lintasan. 2. Plot kurva penurunan V untuk menaksir panjang koherensi sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat beda lintasan mencapai L_c, visibilitas frinji turun mendekati setengah atau sepertiga nilai puncak. Latihan: apa nilai |gamma_12| untuk dua lampu senter berbeda? (Kunci: nol). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemandu gelombang non-linier untuk Derajat Koherensi Kompleks |gamma_12|.</p>
  <h4>Keterkaitan</h4><p>Subbab 2.C: Menghubungkan teori dengan uji meja (Derajat Koherensi Kompleks |gamma_12|).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Derajat Koherensi Kompleks |gamma_12|: mengabaikan fasa pantul 180 derajat.</p>
  </details>
  <details>
  <summary><h3>D. Frinji Cahaya Putih dan Orde Pusat Akromatik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa hanya orde m = 0 berwarna putih bersih di tengah pola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi warna pelangi di sekitar m = ±1 dan ±2.</p>
  <h4>Poin bahasan</h4><p>Di m = 0 beda lintasan nol bagi SEMUA panjang gelombang; di m ≥ 1 posisi maksimum tiap warna terpisah proporsional lambda.</p>
  <h4>Definisi &amp; notasi</h4><p>m = 0: konstruktif semua warna.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sejajarkan dua lengan interferometer dengan teliti. 2. Cari garis putih terang diapit tepi biru-merah sebagai tanda nol absolut beda lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam interferometer Michelson, frinji cahaya putih menjadi penanda absolut bahwa selisih kedua lengan kurang dari 2 um. Latihan: mengapa warna ungu muncul lebih dekat ke pusat dibanding merah pada orde m = 1? (Kunci: karena lambda ungu lebih pendek dari merah). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek kuantum foton tunggal untuk Frinji Cahaya Putih dan Orde Pusat Akromatik.</p>
  <h4>Keterkaitan</h4><p>Subbab 2.D: Mengantar transisi ke Buku 36 (Frinji Cahaya Putih dan Orde Pusat Akromatik).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Frinji Cahaya Putih dan Orde Pusat Akromatik: menjumlah intensitas alih-alih amplitudo.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Praktik Menjaga Koherensi di Meja Optik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa sumber cahaya untuk percobaan interferensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sumber tepat bagi Young, Michelson, dan Fabry-Perot.</p>
  <h4>Poin bahasan</h4><p>Laser He-Ne (632,8 nm) paling ramah untuk eksperimen; lampu natrium untuk cincin Newton; cahaya putih hanya untuk kalibrasi nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Sumber monokromatik → kontras tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa lebar spektrum sumber terhadap beda lintasan maksimum alat. 2. Gunakan lensa kolimator atau pinhole bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laser dioda murah sering memiliki mode hopping yang menggeser posisi frinji saat suhu berubah. Latihan: mengapa polarisasi kedua berkas harus sejajar? (Kunci: dua gelombang terpolarisasi saling tegak lurus tidak saling berinterferensi secara intensitas). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan dispersi material tinggi untuk Ringkasan Praktik Menjaga Koherensi di Meja Optik.</p>
  <h4>Keterkaitan</h4><p>Subbab 2.E: Dasar bagi kalibrasi interferometer (Ringkasan Praktik Menjaga Koherensi di Meja Optik).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Praktik Menjaga Koherensi di Meja Optik: mengira energi lenyap di garis gelap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Percobaan Celah Ganda Young (1801)</h2></summary>
<p><strong>Catatan:</strong> Menganalisis interferensi pembagian muka gelombang (wavefront division) klasik.</p>
  <details>
  <summary><h3>A. Geometri Beda Lintasan d·sin(theta)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat maksimum dan minimum pada layar jauh (L jauh lebih besar dari d).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung posisi sudut dan jarak linier frinji terang/gelap.</p>
  <h4>Poin bahasan</h4><p>Jarak antar-celah d; jarak layar L; aproksimasi sudut kecil y_m ≈ m·lambda·L / d.</p>
  <h4>Definisi &amp; notasi</h4><p>Terang: d·sin(theta) = m·lambda; Gelap: (m+1/2)·lambda.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan L ≥ 100·d. 2. Hitung jarak antar-frinji Delta y = lambda·L / d. 3. Tentukan posisi orde ke-m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: d = 0,25 mm, L = 2,0 m, lambda = 500 nm menghasilkan jarak antar-frinji Delta y = (5×10^-7 × 2)/(2,5×10^-4) = 4,0 mm. Latihan: jika d diperkecil separuhnya, apa yang terjadi pada jarak antar-frinji? (Kunci: melebar dua kali lipat menjadi 8,0 mm). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Di luar analisis elemen hingga optik untuk Geometri Beda Lintasan d·sin(theta).</p>
  <h4>Keterkaitan</h4><p>Subbab 3.A: Mempermudah studi kasus metrologi (Geometri Beda Lintasan d·sin(theta)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Geometri Beda Lintasan d·sin(theta): salah satuan nanometer ke mikrometer.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi Intensitas dan Lebar Frinji</h3></summary>
  <p><strong>Catatan:</strong> Memplot profil cos^2(pi·d·y / (lambda·L)) sepanjang layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jarak antar-puncak dari lebar setengah maksimum (FWHM).</p>
  <h4>Poin bahasan</h4><p>Seluruh frinji ideal berlebar sama (sebelum termodulasi amplop difraksi celah tunggal Buku 36).</p>
  <h4>Definisi &amp; notasi</h4><p>I(y) = 4·I_0·cos^2(pi·d·y/(lambda·L)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung konstanta skala k_y = pi·d/(lambda·L). 2. Plot I(y) terhadap posisi y dalam mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di antara dua puncak terang berturut-turut, intensitas turun mulus ke nol tepat di titik tengahnya. Latihan: pada sudut kecil, apakah jarak frinji makin rapat atau konstan untuk orde m kecil? (Kunci: hampir konstan). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada media isotropik linier untuk Distribusi Intensitas dan Lebar Frinji.</p>
  <h4>Keterkaitan</h4><p>Subbab 3.B: Melengkapi peta pembagian amplitudo (Distribusi Intensitas dan Lebar Frinji).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Distribusi Intensitas dan Lebar Frinji: lupa faktor dua jalur bolak-balik.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran Pola oleh Pelat Tipis Transparan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran seluruh pola frinji ketika satu celah ditutup kaca tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan indeks bias n atau ketebalan t dari jumlah pergeseran frinji.</p>
  <h4>Poin bahasan</h4><p>Beda lintasan tambahan (n - 1)·t menggeser frinji pusat m = 0 menuju sisi celah yang tertutup kaca.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta m = (n - 1)·t / lambda.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah frinji yang bergeser melewati titik acuan. 2. Gunakan t = Delta m·lambda / (n - 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mika n = 1,50 setebal 6 um menutup satu celah pada lambda = 600 nm → menggeser pola sebesar (0,5×6)/0,6 = 5 frinji penuh! Latihan: ke arah celah mana frinji pusat bergeser? (Kunci: menuju sisi celah yang diberi pelat kaca karena lintasannya melambat). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup difraksi Fresnel untuk Pergeseran Pola oleh Pelat Tipis Transparan.</p>
  <h4>Keterkaitan</h4><p>Subbab 3.C: Menutup rangkaian analisis lintasan (Pergeseran Pola oleh Pelat Tipis Transparan).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Pergeseran Pola oleh Pelat Tipis Transparan: mencampur polarisasi ortogonal.</p>
  </details>
  <details>
  <summary><h3>D. Interferensi Dua Celah dalam Medium Cair</h3></summary>
  <p><strong>Catatan:</strong> Mengamati penyempitan jarak frinji ketika seluruh peralatan dicelupkan ke air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang gelombang baru lambda_n = lambda_0 / n.</p>
  <h4>Poin bahasan</h4><p>Frekuensi cahaya tetap; panjang gelombang mengecil dibagi indeks bias medium n.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta y_air = Delta y_udara / n.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagi jarak frinji di udara dengan indeks bias medium cairan. 2. Konfirmasikan bahwa pola menyempit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila di udara Delta y = 4,0 mm, di dalam air (n = 1,33) jaraknya menyempit menjadi 3,0 mm. Latihan: apakah warna cahaya berubah saat merambat masuk ke dalam air? (Kunci: tidak, sebab mata dan detektor merespons frekuensi cahaya yang tetap konstan). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Khusus sumber pita sempit stabil untuk Interferensi Dua Celah dalam Medium Cair.</p>
  <h4>Keterkaitan</h4><p>Subbab 3.D: Bekal analisis rongga multi-pantul (Interferensi Dua Celah dalam Medium Cair).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Interferensi Dua Celah dalam Medium Cair: mengabaikan fasa pantul 180 derajat.</p>
  </details>
  <details>
  <summary><h3>E. Arti Historis dan Cermin Lloyd</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menghasilkan dua sumber koheren memakai satu celah dan satu cermin datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pembalikan posisi terang-gelap pada cermin Lloyd akibat loncatan fasa π.</p>
  <h4>Poin bahasan</h4><p>Pantulan pada cermin kaca mengalami pergeseran fasa π sehingga tepat di bidang sentuh muncul garis gelap, bukan terang!</p>
  <h4>Definisi &amp; notasi</h4><p>Lloyd: terang di (m+1/2)·lambda; gelap di m·lambda.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung bayangan virtual sumber sebagai sumber kedua. 2. Tambahkan pergeseran fasa π pada berkas pantul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada cermin Lloyd, pengamatan frinji gelap tepat di tepi cermin menjadi bukti visual tak terbantahkan adanya loncatan fasa pantulan π. Latihan: mengapa eksperimen Young (1801) mengguncang teori partikel cahaya Newton? (Kunci: karena hanya gelombang yang dapat saling meniadakan membentuk garis gelap). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Tanpa polarisasi eliptis Buku 37 untuk Arti Historis dan Cermin Lloyd.</p>
  <h4>Keterkaitan</h4><p>Subbab 3.E: Menghubungkan teori dengan uji meja (Arti Historis dan Cermin Lloyd).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Arti Historis dan Cermin Lloyd: menjumlah intensitas alih-alih amplitudo.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Interferensi Lapisan Tipis dan Pergeseran Fasa Pantulan</h2></summary>
<p><strong>Catatan:</strong> Menganalisis interferensi pembagian amplitudo pada gelembung sabun, minyak di air, dan lapisan anti-pantul lensa.</p>
  <details>
  <summary><h3>A. Pergeseran Fasa Pantulan π (Hard vs Soft Reflection)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan berkas pantul mengalami pembalikan tanda fasa 180°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan n_1 kurang dari n_2 → geser π; n_1 lebih dari n_2 → tanpa geser.</p>
  <h4>Poin bahasan</h4><p>Pantulan dari medium lebih rapat (udara → kaca) bersifat 'keras' (geser π = setara lambda/2). Pantulan dari medium lebih renggang (kaca → udara) bersifat 'lunak' (geser 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Delta phi_pantul = pi bila n_masuk kurang dari n_pantul.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa urutan indeks bias n_1, n_2, n_3. 2. Tandai tiap permukaan pantul sebagai keras (π) atau lunak (0). 3. Hitung selisih fasa pantulan neto (0 atau π).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: film sabun di udara (1,00 → 1,33 → 1,00) mengalami 1 pantulan keras dan 1 lunak sehingga neto pergeseran pantul = π. Latihan: bagaimana pada lapisan anti-pantul MgF2 (n = 1,38) di atas kaca (n = 1,52)? (Kunci: kedua pantulan keras sehingga saling meniadakan, neto geser pantul = 0). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek kuantum foton tunggal untuk Pergeseran Fasa Pantulan π (Hard vs Soft Reflection).</p>
  <h4>Keterkaitan</h4><p>Subbab 4.A: Menyatukan notasi optik gelombang (Pergeseran Fasa Pantulan π (Hard vs Soft Reflection)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Pergeseran Fasa Pantulan π (Hard vs Soft Reflection): mengukur satu frinji tanpa rata-rata.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Interferensi Film Tipis Sejajar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung syarat konstruktif dan destruktif pada ketebalan d dan sudut bias theta_t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung warna dominan pantulan maupun ketebalan minimum lapisan.</p>
  <h4>Poin bahasan</h4><p>Beda lintasan optik = 2·n_2·d·cos(theta_t); kombinasikan dengan geser pantul neto.</p>
  <h4>Definisi &amp; notasi</h4><p>2·n·d·cos(theta_t) = (m + 1/2)·lambda (neto π terang).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah selisih fasa pantul neto bernilai 0 atau π. 2. Masukkan sudut datang tegak lurus (cos = 1) bila tak disebut miring. 3. Selesaikan untuk tebal minimum d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gelembung sabun sangat tipis (d jauh lebih kecil dari lambda) tampak hitam pada pantulan karena beda lintasan nol sementara selisih pantul tetap π (destruktif!). Latihan: mengapa bintik oli di atas aspal basah memancarkan warna-warni berbeda? (Kunci: karena ketebalan lapisan minyak tidak seragam sehingga panjang gelombang konstruktifnya berbeda di tiap titik). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan dispersi material tinggi untuk Rumus Interferensi Film Tipis Sejajar.</p>
  <h4>Keterkaitan</h4><p>Subbab 4.B: Menyambung materi beda fasa sebelumnya (Rumus Interferensi Film Tipis Sejajar).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Rumus Interferensi Film Tipis Sejajar: salah satuan nanometer ke mikrometer.</p>
  </details>
  <details>
  <summary><h3>C. Lapisan Anti-Pantul (Quarter-Wave Coating)</h3></summary>
  <p><strong>Catatan:</strong> Merancang lapisan lensa kamera agar pantulan turun mendekati nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tebal optimal d = lambda_0 / (4·n_c) dan indeks bias ideal n_c = sqrt(n_1·n_2).</p>
  <h4>Poin bahasan</h4><p>Pada udara (1,0) → MgF2 (1,38) → kaca (1,52), beda jalan bolak-balik d = lambda/(4n) menghasilkan lambda/2 sehingga saling meniadakan.</p>
  <h4>Definisi &amp; notasi</h4><p>d_opt = lambda_0 / (4·n_c); n_c = sqrt(n_udara·n_kaca).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung indeks bias ideal sqrt(1,0 × 1,52) ≈ 1,23 (praktis pakai MgF2 1,38). 2. Pilih lambda desain di tengah tampak (~550 nm). 3. Hitung d = 550 / (4 × 1,38) = 99,6 nm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lapisan MgF2 ~100 nm meminimalkan pantulan hijau-kuning dan membuat permukaan lensa tampak sedikit ungu kemerahan (magenta). Latihan: mengapa lensa kamera berpelapis tampak agak ungu? (Kunci: karena pantulan tengah spektrum hijau diredam sementara ujung biru dan merah sedikit tersisa). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian laser pulsa ultrasingkat untuk Lapisan Anti-Pantul (Quarter-Wave Coating).</p>
  <h4>Keterkaitan</h4><p>Subbab 4.C: Mempermudah studi kasus metrologi (Lapisan Anti-Pantul (Quarter-Wave Coating)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Lapisan Anti-Pantul (Quarter-Wave Coating): lupa faktor dua jalur bolak-balik.</p>
  </details>
  <details>
  <summary><h3>D. Cermin Dielektrik Reflektansi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membalik prinsip anti-pantul dengan menumpuk lapisan seperempat gelombang berselang-seling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja cermin laser bernilai pantulan lebih dari 99,9%.</p>
  <h4>Poin bahasan</h4><p>Susunan bergantian indeks bias tinggi (H) dan rendah (L) tebal lambda/4 membuat seluruh gelombang pantul bertemu sefasa dan menguat konstruktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Tumpukan (HL)^N.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun pasangan lapisan berindeks tinggi-rendah masing-masing setebal lambda/(4n). 2. Tambah jumlah pasangan untuk mendekati pantulan 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cermin rongga laser He-Ne menggunakan tumpukan dielektrik lebih dari 15 lapisan alih-alih aluminium yang menyerap ~10% cahaya. Latihan: berapa ketebalan optik tiap lapisan pada cermin Bragg seperempat gelombang? (Kunci: n·d = lambda/4). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk amplitudo skalar sejajar untuk Cermin Dielektrik Reflektansi Tinggi.</p>
  <h4>Keterkaitan</h4><p>Subbab 4.D: Melengkapi peta pembagian amplitudo (Cermin Dielektrik Reflektansi Tinggi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Cermin Dielektrik Reflektansi Tinggi: mencampur polarisasi ortogonal.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Frinji Sama Tebal (Fizeau) dan Baji Udara</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan interferensi celah miring tipis untuk menguji kerataan permukaan optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut baji alpha dari jarak antar-frinji Delta x.</p>
  <h4>Poin bahasan</h4><p>Jarak antar-garis Delta x = lambda / (2·n·tan alpha); ketidakteraturan garis mengungkap tonjolan/cekungan sekecil lambda/2.</p>
  <h4>Definisi &amp; notasi</h4><p>alpha ≈ lambda / (2·Delta x).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Letakkan kaca optik datar (optical flat) di atas permukaan uji. 2. Ukur jarak antar-garis lurus paralel. 3. Tandai lengkungan garis sebesar 1/2 frinji sebagai cacat permukaan lambda/4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada cahaya 550 nm, jarak frinji 5,5 mm menandakan sudut kemiringan baji hanya 5 × 10^-5 rad (~10 detik busur). Latihan: apa bentuk garis interferensi bila permukaan yang diuji benar-benar datar sempurna? (Kunci: garis-garis lurus sejajar berjarak seragam). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Di luar analisis elemen hingga optik untuk Ringkasan Frinji Sama Tebal (Fizeau) dan Baji Udara.</p>
  <h4>Keterkaitan</h4><p>Subbab 4.E: Menutup rangkaian analisis lintasan (Ringkasan Frinji Sama Tebal (Fizeau) dan Baji Udara).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Frinji Sama Tebal (Fizeau) dan Baji Udara: mengabaikan fasa pantul 180 derajat.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Pantulan vs Transmisi pada Lapisan Tipis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sifat komplemen antara warna yang dipantulkan dan warna yang diteruskan lapisan tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa panjang gelombang maksimum pantulan bertepatan dengan minimum transmisi.</p>
  <h4>Poin bahasan</h4><p>Untuk lapisan tak menyerap, R + T = 100%; penguatan konstruktif di sisi pantul berarti pelemahan destruktif di sisi transmisi.</p>
  <h4>Definisi &amp; notasi</h4><p>I_pantul + I_transmisi = I_datang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung intensitas pantul I_R pada panjang gelombang tertentu. 2. Kurangkan dari intensitas datang I_0 untuk memperoleh intensitas transmisi I_T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kaca berlapis anti-pantul menurunkan pantulan hijau dari 4% ke kurang dari 0,5% sehingga energi transmisi hijau naik dari 96% ke lebih dari 99,5%. Latihan: jika suatu film sabun tampak hijau terang pada pantulan, warna apa yang berkurang pada cahaya transmisinya? (Kunci: warna hijau, sehingga cahaya transmisi tampak kemerahan/magenta). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada media isotropik linier untuk Perbandingan Pantulan vs Transmisi pada Lapisan Tipis.</p>
  <h4>Keterkaitan</h4><p>Subbab 4.F: Bekal analisis rongga multi-pantul (Perbandingan Pantulan vs Transmisi pada Lapisan Tipis).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Perbandingan Pantulan vs Transmisi pada Lapisan Tipis: menjumlah intensitas alih-alih amplitudo.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Cincin Newton dan Pengukuran Kelengkungan Lensa</h2></summary>
<p><strong>Catatan:</strong> Menganalisis pola cincin konsentris pada lapisan udara melengkung di antara lensa cembung dan kaca datar.</p>
  <details>
  <summary><h3>A. Geometri Ketebalan Celah Udara d ≈ r^2 / (2·R)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ketebalan lapisan udara di jarak radial r dari titik kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan aproksimasi sagitta untuk menghubungkan r dengan jari-jari kelengkungan R.</p>
  <h4>Poin bahasan</h4><p>Segitiga siku-siku (R - d)^2 + r^2 = R^2; karena d sangat kecil dibanding R, d^2 diabaikan sehingga d ≈ r^2 / (2·R).</p>
  <h4>Definisi &amp; notasi</h4><p>d(r) ≈ r^2 / (2·R).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan r jauh lebih kecil dari R. 2. Hitung tebal celah udara d = r^2 / (2R).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lensa R = 1,0 m pada jarak radial r = 2 mm memiliki celah udara hanya d = 4×10^-6 / 2 = 2,0 um. Latihan: bila d harus tepat 0,55 um, berapa jarak r pada R = 1,0 m? (Kunci: r = sqrt(1,1×10^-6) = 1,05 mm). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Khusus sumber pita sempit stabil untuk Geometri Ketebalan Celah Udara d ≈ r^2 / (2·R).</p>
  <h4>Keterkaitan</h4><p>Subbab 5.A: Terkait langsung dengan kontras frinji (Geometri Ketebalan Celah Udara d ≈ r^2 / (2·R)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Geometri Ketebalan Celah Udara d ≈ r^2 / (2·R): tertukar orde terang dengan gelap.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Cincin Gelap dan Terang (Pusat Hitam)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan mengapa titik sentuh tengah selalu gelap pada cahaya pantul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jari-jari cincin gelap r_m = sqrt(m·lambda·R) dan terang sqrt((m+1/2)·lambda·R).</p>
  <h4>Poin bahasan</h4><p>Di pusat r = 0, celah udara d = 0 namun pantulan udara → kaca memberi geser π sehingga titik tengah gelap.</p>
  <h4>Definisi &amp; notasi</h4><p>r_m (gelap) = sqrt(m·lambda·R).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi m = 0 di titik tengah gelap. 2. Ukur diameter D_m cincin gelap orde ke-m. 3. Hitung R = D_m^2 / (4·m·lambda).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk R = 1,0 m dan lambda = 589 nm (natrium), cincin gelap pertama (m=1) berjari-jari 0,767 mm dan ke-4 berjari-jari 1,535 mm (tepat 2× lipat!). Latihan: bagaimana tampilan titik tengah cincin Newton bila diamati dari sisi CAHAYA TRANSMISI (di bawah pelat)? (Kunci: terang, karena energi komplemen pantulan). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Tanpa polarisasi eliptis Buku 37 untuk Syarat Cincin Gelap dan Terang (Pusat Hitam).</p>
  <h4>Keterkaitan</h4><p>Subbab 5.B: Prasyarat pembacaan resolusi spektral (Syarat Cincin Gelap dan Terang (Pusat Hitam)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Syarat Cincin Gelap dan Terang (Pusat Hitam): mengukur satu frinji tanpa rata-rata.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Cincin Makin Rapat Saat Menjauh dari Pusat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pola penyempitan radial sqrt(m+1) - sqrt(m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih jari-jari antar dua cincin berurutan.</p>
  <h4>Poin bahasan</h4><p>Selisih r_(m+1) - r_m mengecil saat m membesar karena kelengkungan celah udara makin curam.</p>
  <h4>Definisi &amp; notasi</h4><p>r_m ~ sqrt(m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung r_1, r_2, r_3, dan r_4. 2. Bandingkan selisih r_2 - r_1 (0,414·r_1) terhadap r_4 - r_3 (0,268·r_1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cincin-cincin luar berdesakan rapat seperti garis halus di tepi lensa. Latihan: berapa kali lipat jari-jari cincin gelap ke-9 dibanding ke-1? (Kunci: sqrt(9) = 3 kali). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Asumsi cermin bebas serapan penuh untuk Mengapa Cincin Makin Rapat Saat Menjauh dari Pusat.</p>
  <h4>Keterkaitan</h4><p>Subbab 5.C: Menyatukan notasi optik gelombang (Mengapa Cincin Makin Rapat Saat Menjauh dari Pusat).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengapa Cincin Makin Rapat Saat Menjauh dari Pusat: salah satuan nanometer ke mikrometer.</p>
  </details>
  <details>
  <summary><h3>D. Mengukur Indeks Bias Cairan dengan Cincin Newton</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan celah udara yang diisi air atau minyak untuk menentukan n cairan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung n = (r_udara / r_cairan)^2.</p>
  <h4>Poin bahasan</h4><p>Dengan indeks bias n di celah, jari-jari cincin menyusut sebesar 1/sqrt(n).</p>
  <h4>Definisi &amp; notasi</h4><p>r_m (cairan) = sqrt(m·lambda·R / n).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur diameter cincin ke-m saat celah berisi udara. 2. Teteskan cairan bening dan ukur ulang diameter cincin yang sama. 3. Hitung n = (D_udara / D_cairan)^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika diameter cincin ke-5 menyusut dari 4,00 mm menjadi 3,47 mm saat diisi cairan, maka n = (4,00/3,47)^2 ≈ 1,33 (air). Latihan: bila n cairan tepat sama dengan n kaca lensa (1,50), apa yang terjadi pada cincin Newton? (Kunci: cincin hilang karena tak ada lagi pantulan batas kaca–cairan). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemandu gelombang non-linier untuk Mengukur Indeks Bias Cairan dengan Cincin Newton.</p>
  <h4>Keterkaitan</h4><p>Subbab 5.D: Menyambung materi beda fasa sebelumnya (Mengukur Indeks Bias Cairan dengan Cincin Newton).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengukur Indeks Bias Cairan dengan Cincin Newton: lupa faktor dua jalur bolak-balik.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kesalahan Pengukuran Cincin Newton</h3></summary>
  <p><strong>Catatan:</strong> Menghindari galat titik pusat tak tepat atau debu di antara lensa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan metode regresi D_m^2 vs m agar tidak tergantung satu titik pusat.</p>
  <h4>Poin bahasan</h4><p>Debu setebal 0,5 um menggeser orde m di pusat sehingga metode selisih (D_(m+p)^2 - D_m^2) / (4·p·lambda) jauh lebih tahan galat.</p>
  <h4>Definisi &amp; notasi</h4><p>R = (D_(m+p)^2 - D_m^2) / (4·p·lambda).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur diameter kiri-ke-kanan untuk beberapa cincin. 2. Plot D_m^2 terhadap m dan baca kemiringan garisnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: metode selisih menghilangkan offset akibat sedikit kotoran di titik kontak tengah lensa. Latihan: mengapa kemiringan garis lurus D_m^2 vs m selalu sama dengan 4·lambda·R? (Kunci: karena D_m^2 = 4·r_m^2 = 4·m·lambda·R). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek kuantum foton tunggal untuk Ringkasan Kesalahan Pengukuran Cincin Newton.</p>
  <h4>Keterkaitan</h4><p>Subbab 5.E: Mempermudah studi kasus metrologi (Ringkasan Kesalahan Pengukuran Cincin Newton).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Kesalahan Pengukuran Cincin Newton: mencampur polarisasi ortogonal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Interferometer Michelson (1887)</h2></summary>
<p><strong>Catatan:</strong> Membedah instrumen interferometri dua-lengan paling berpengaruh dalam sejarah fisika modern.</p>
  <details>
  <summary><h3>A. Arsitektur Pembagi Berkas dan Pelat Kompensator</h3></summary>
  <p><strong>Catatan:</strong> Mengenal susunan beam splitter 50:50, dua cermin datar, dan pelat kompensator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi pelat kompensator untuk menyamakan lintasan kaca kedua lengan.</p>
  <h4>Poin bahasan</h4><p>Satu berkas melewati kaca beam splitter 3× dan berkas lainnya hanya 1×; pelat kompensator berbahan dan ketebalan sama menyeimbangkan lintasan optik di kedua lengan.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta OPL = 2·(d_1 - d_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Telusuri berkas pantul dan berkas transmisi sejak meninggalkan sumber. 2. Identifikasi fungsi dua cermin tegak lurus M_1 dan M_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat kompensator wajib agar frinji cahaya putih dapat muncul seimbang bagi seluruh panjang gelombang. Latihan: berapa faktor pengali beda lintasan bila satu cermin digeser maju sejauh Delta d? (Kunci: 2·Delta d karena cahaya menempuh jalan pergi dan pulang). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk amplitudo skalar sejajar untuk Arsitektur Pembagi Berkas dan Pelat Kompensator.</p>
  <h4>Keterkaitan</h4><p>Subbab 6.A: Mengantar transisi ke Buku 36 (Arsitektur Pembagi Berkas dan Pelat Kompensator).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Arsitektur Pembagi Berkas dan Pelat Kompensator: mengabaikan getaran meja laboratorium.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Frinji Melingkar (Haidinger) vs Garis Lurus</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tampilan pola saat cermin tepat tegak lurus vs sedikit miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan hubungan 2·d·cos(theta) = m·lambda pada frinji Haidinger.</p>
  <h4>Poin bahasan</h4><p>Cermin sejajar sempurna → cincin konsentris sepusat; cermin sedikit miring → garis lurus Fizeau.</p>
  <h4>Definisi &amp; notasi</h4><p>2·d·cos(theta) = m·lambda.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Putar sekrup penyetel miring cermin sampai dua bayangan titik sumber bertumpuk tepat. 2. Amati munculnya cincin melingkar di pusat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat selisih jarak d berkurang menuju nol, cincin bergerak menyusut masuk ke pusat satu per satu lalu lenyap. Latihan: mengapa pergeseran satu frinji penuh setara dengan gerak cermin sejauh lambda/2? (Kunci: karena perubahan lintasan bolak-balik adalah 2·(lambda/2) = 1·lambda). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Di luar analisis elemen hingga optik untuk Syarat Frinji Melingkar (Haidinger) vs Garis Lurus.</p>
  <h4>Keterkaitan</h4><p>Subbab 6.B: Dasar bagi kalibrasi interferometer (Syarat Frinji Melingkar (Haidinger) vs Garis Lurus).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Syarat Frinji Melingkar (Haidinger) vs Garis Lurus: tertukar orde terang dengan gelap.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Panjang Gelombang dan Pergeseran Skala Sub-Mikrometer</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lambda dari jumlah frinji N yang lewat saat cermin bergerak Delta d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan lambda = 2·Delta d / N.</p>
  <h4>Poin bahasan</h4><p>Resolusi interferometri mampu mengukur jarak hingga orde nanometer hanya dengan menghitung garis terang-gelap.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta d = N · (lambda / 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Geser cermin terukur memakai mikrometer halus. 2. Hitung N jumlah puncak yang melintasi garis bidik. 3. Hitung lambda = 2·Delta d / N.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laser He-Ne (632,8 nm) menghasilkan tepat 100 frinji bergeser saat cermin bergerak 100 × 316,4 nm = 31,64 um. Latihan: bila pergeseran 15 um menyebabkan 50 frinji melintas, berapa panjang gelombang cahayanya? (Kunci: 2×15.000/50 = 600 nm). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada media isotropik linier untuk Mengukur Panjang Gelombang dan Pergeseran Skala Sub-Mikrometer.</p>
  <h4>Keterkaitan</h4><p>Subbab 6.C: Terkait langsung dengan kontras frinji (Mengukur Panjang Gelombang dan Pergeseran Skala Sub-Mikrometer).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengukur Panjang Gelombang dan Pergeseran Skala Sub-Mikrometer: mengukur satu frinji tanpa rata-rata.</p>
  </details>
  <details>
  <summary><h3>D. Mengukur Indeks Bias Gas dengan Sel Vakum</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perubahan halus n - 1 udara atau gas pada salah satu lengan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan N = 2·L·(n - 1) / lambda.</p>
  <h4>Poin bahasan</h4><p>Sel gas panjang L mula-mula divakum lalu diisi gas perlahan sambil menghitung frinji bergeser.</p>
  <h4>Definisi &amp; notasi</h4><p>n - 1 = N·lambda / (2·L).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung panjang tabung sel gas L. 2. Pompa gas masuk hingga tekanan 1 atm sambil menghitung N. 3. Hitung indeks bias n = 1 + N·lambda/(2L).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sel L = 5,0 cm pada lambda = 500 nm untuk udara (n = 1,000293) menggeser N = 2×0,05×0,000293 / 5×10^-7 ≈ 59 frinji. Latihan: mengapa faktor 2 tetap muncul dalam rumus sel gas? (Kunci: karena cahaya melewati sel gas dua kali, pergi dan pulang). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup difraksi Fresnel untuk Mengukur Indeks Bias Gas dengan Sel Vakum.</p>
  <h4>Keterkaitan</h4><p>Subbab 6.D: Prasyarat pembacaan resolusi spektral (Mengukur Indeks Bias Gas dengan Sel Vakum).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengukur Indeks Bias Gas dengan Sel Vakum: salah satuan nanometer ke mikrometer.</p>
  </details>
  <details>
  <summary><h3>E. Dari Eksperimen Michelson–Morley (1887) hingga LIGO</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan prinsip interferometer klasik dengan relativitas khusus dan gelombang gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana interferometer modern mendeteksi regangan lebih kecil dari ukuran proton.</p>
  <h4>Poin bahasan</h4><p>Michelson–Morley gagal menemukan eter (membuka jalan relativitas Einstein 1905); LIGO memakai lengan 4 km untuk mendeteksi regangan ~10^-21.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta L / L ~ 10^-21 (LIGO).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan sensitivitas alat meja lab (~10 nm) terhadap LIGO (~10^-18 m).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: deteksi gelombang gravitasi pertama GW150914 (2015) berasal dari teknologi dasar interferometer Michelson yang ditambah rongga Fabry-Perot di kedua lengannya. Latihan: perubahan apa yang sebenarnya dideteksi interferometer LIGO saat gelombang gravitasi melintas? (Kunci: selisih panjang relatif sangat kecil antara kedua lengan tegak lurusnya). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Khusus sumber pita sempit stabil untuk Dari Eksperimen Michelson–Morley (1887) hingga LIGO.</p>
  <h4>Keterkaitan</h4><p>Subbab 6.E: Menyatukan notasi optik gelombang (Dari Eksperimen Michelson–Morley (1887) hingga LIGO).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Dari Eksperimen Michelson–Morley (1887) hingga LIGO: lupa faktor dua jalur bolak-balik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Interferometri Multi-Berkas dan Persamaan Airy</h2></summary>
<p><strong>Catatan:</strong> Beralih dari interferensi dua-berkas (cos^2) menuju pantulan berulang tajam di antara dua cermin sejajar.</p>
  <details>
  <summary><h3>A. Penjumlahan Deret Geometri pantulan Tak Hingga</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan amplitudo pantul dan transmisi total dari dua permukaan berkoefisien pantul r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan deret geometri a/(1 - q) untuk mendapat fungsi transmisi Airy.</p>
  <h4>Poin bahasan</h4><p>Reflektansi intensitas R = r^2; transmitansi T = 1 - R (tanpa serapan); beda fasa tiap pulang-pergi delta = (4·pi·n·d·cos theta)/lambda.</p>
  <h4>Definisi &amp; notasi</h4><p>I_T / I_0 = 1 / [1 + F·sin^2(delta/2)].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis suku gelombang transmisi ke-1, ke-2, ke-3 dengan faktor r^2·exp(i·delta). 2. Jumlahkan deret geometri tak hingga. 3. Kuadratkan modulus untuk mendapat rumus Airy.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada R = 0,04 (kaca biasa), kurva Airy hampir mirip cos^2; pada R = 0,95, puncak transmisi berubah menjadi jarum sangat tajam! Latihan: berapa koefisien F jika didefinisikan sebagai 4·R/(1 - R)^2? (Kunci: untuk R = 0,90, F = 3,6 / 0,01 = 360). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemandu gelombang non-linier untuk Penjumlahan Deret Geometri pantulan Tak Hingga.</p>
  <h4>Keterkaitan</h4><p>Subbab 7.A: Bekal analisis rongga multi-pantul (Penjumlahan Deret Geometri pantulan Tak Hingga).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Penjumlahan Deret Geometri pantulan Tak Hingga: memakai sumber lampu pijar tak koheren.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien Finesse (F) vs Finesse (ℱ)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua besaran yang sering tertukar namanya di literatur optika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Finesse ℱ = pi·sqrt(R) / (1 - R) sebagai rasio jarak puncak terhadap lebar puncak.</p>
  <h4>Poin bahasan</h4><p>F = 4R/(1-R)^2 adalah koefisien di dalam rumus Airy; Finesse ℱ = FSR / FWHM adalah ukuran ketajaman garis.</p>
  <h4>Definisi &amp; notasi</h4><p>ℱ ≈ pi·sqrt(R) / (1 - R).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan reflektansi cermin R. 2. Hitung F = 4R/(1-R)^2 dan Finesse ℱ = FSR / FWHM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cermin R = 0,90 memberi Finesse ℱ ≈ 29,8; cermin R = 0,99 memberi Finesse ℱ ≈ 313! Latihan: apa yang terjadi pada lebar puncak transmisi FWHM jika reflektansi R dinaikkan mendekati 1? (Kunci: puncak transmisi menyempit luar biasa tajam). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek kuantum foton tunggal untuk Koefisien Finesse (F) vs Finesse (ℱ).</p>
  <h4>Keterkaitan</h4><p>Subbab 7.B: Menghubungkan teori dengan uji meja (Koefisien Finesse (F) vs Finesse (ℱ)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Koefisien Finesse (F) vs Finesse (ℱ): mengabaikan getaran meja laboratorium.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Transmisi Puncak Tetap 100% pada Rongga Ideal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan paradoks transmisi penuh melewati dua cermin yang masing-masing memantulkan 99% cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa pada resonansi (delta = 2m·pi), pantulan dari depan dan dari rongga saling meniadakan.</p>
  <h4>Poin bahasan</h4><p>Energi menumpuk tinggi di dalam rongga hingga laju kebocoran keluar ke belakang sama persis dengan daya masuk dari depan.</p>
  <h4>Definisi &amp; notasi</h4><p>T_max = 100% (bila rugi serapan A = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan delta = 2m·pi ke rumus Airy sehingga sin(delta/2) = 0. 2. Evaluasi I_T/I_0 = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meski tiap cermin memantulkan 99%, saat jarak d tepat kelipatan lambda/2, hampir seluruh energi laser menembus masuk dan keluar sempurna! Latihan: bagaimana jika cermin memiliki sedikit serapan A = 0,2%? (Kunci: puncak transmisi turun menjadi T^2 / (T + A)^2, sehingga tak lagi 100%). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan dispersi material tinggi untuk Mengapa Transmisi Puncak Tetap 100% pada Rongga Ideal.</p>
  <h4>Keterkaitan</h4><p>Subbab 7.C: Mengantar transisi ke Buku 36 (Mengapa Transmisi Puncak Tetap 100% pada Rongga Ideal).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengapa Transmisi Puncak Tetap 100% pada Rongga Ideal: tertukar orde terang dengan gelap.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Kurva Dua-Berkas vs Multi-Berkas</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan perbedaan ketajaman cos^2 vs fungsi Airy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa Fabry-Perot jauh lebih unggul untuk memisahkan dua warna berdekatan.</p>
  <h4>Poin bahasan</h4><p>Interferometer Michelson punya profil lebar tumpul; Fabry-Perot menghasilkan pita sempit terpisah daerah gelap luas.</p>
  <h4>Definisi &amp; notasi</h4><p>FWHM_FP = FSR / ℱ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan lebar puncak pada delta = 0 untuk dua berkas (FWHM = pi) vs ℱ = 30 (FWHM = 2·pi/30).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan finesse 30, ketajaman garis Fabry-Perot lima belas kali lebih runcing dibanding interferometer dua berkas! Latihan: semakin tinggi nilai R cermin, apakah daerah gelap di antara puncak makin lebar atau makin sempit? (Kunci: makin lebar). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian laser pulsa ultrasingkat untuk Perbandingan Kurva Dua-Berkas vs Multi-Berkas.</p>
  <h4>Keterkaitan</h4><p>Subbab 7.D: Dasar bagi kalibrasi interferometer (Perbandingan Kurva Dua-Berkas vs Multi-Berkas).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Perbandingan Kurva Dua-Berkas vs Multi-Berkas: mengukur satu frinji tanpa rata-rata.</p>
  </details>
  <details>
  <summary><h3>E. Efek Ketidakdataran Cermin terhadap Finesse Nyata</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan batas praktis dari kekasaran atau kelengkungan permukaan cermin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir Finesse efektif dari gabungan reflektansi dan ketidakdataran.</p>
  <h4>Poin bahasan</h4><p>Finesse tidak bisa melebihi batas cacat permukaan ℱ_flat ≈ lambda / (2·delta_d).</p>
  <h4>Definisi &amp; notasi</h4><p>1/ℱ_eff^2 ≈ 1/ℱ_R^2 + 1/ℱ_flat^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung Finesse cermin ideal dari R. 2. Hitung batas kerataan dari spesifikasi lambda/N. 3. Ambil nilai kombinasi efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meski cermin dilapisi R = 99,9% (ℱ_R ≈ 3.140), bila permukaan hanya datar lambda/20 maka ℱ_flat = 10 sehingga ketajaman total jatuh parah! Latihan: komponen mana yang membatasi finesse lebih dulu bila ℱ_R = 1.000 dan ℱ_flat = 50? (Kunci: kerataan permukaan cermin). (Sumber: Hecht, E. (2017), Optics, 5th ed. Global Edition, Pearson Education Limited, ISBN 978-1-292-09693-3).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk amplitudo skalar sejajar untuk Efek Ketidakdataran Cermin terhadap Finesse Nyata.</p>
  <h4>Keterkaitan</h4><p>Subbab 7.E: Terkait langsung dengan kontras frinji (Efek Ketidakdataran Cermin terhadap Finesse Nyata).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Efek Ketidakdataran Cermin terhadap Finesse Nyata: salah satuan nanometer ke mikrometer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Interferometer dan Etalon Fabry–Perot</h2></summary>
<p><strong>Catatan:</strong> Membedah alat spektroskopi resolusi tertinggi di optika klasik.</p>
  <details>
  <summary><h3>A. Free Spectral Range (FSR) dalam Frekuensi dan Panjang Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak antara dua puncak resonansi berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan FSR_nu = c / (2·n·d) dan FSR_lambda = lambda^2 / (2·n·d).</p>
  <h4>Poin bahasan</h4><p>FSR menentukan rentang spektrum maksimum sebelum orde m+1 menumpuk di atas orde m.</p>
  <h4>Definisi &amp; notasi</h4><p>FSR_nu = c / (2·n·d) (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur jarak antar cermin d dan indeks bias celah n. 2. Hitung FSR_nu = c/(2nd).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: etalon udara d = 1,0 cm memiliki FSR_nu = 3×10^8 / 0,02 = 15 GHz (atau ~0,018 nm pada cahaya 600 nm). Latihan: jika jarak cermin diperbesar menjadi 2,0 cm, bagaimana perubahan FSR? (Kunci: menyusut separuhnya menjadi 7,5 GHz). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup difraksi Fresnel untuk Free Spectral Range (FSR) dalam Frekuensi dan Panjang Gelombang.</p>
  <h4>Keterkaitan</h4><p>Subbab 8.A: Melengkapi peta pembagian amplitudo (Free Spectral Range (FSR) dalam Frekuensi dan Panjang Gelombang).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Free Spectral Range (FSR) dalam Frekuensi dan Panjang Gelombang: memakai jarak geometris tanpa indeks bias.</p>
  </details>
  <details>
  <summary><h3>B. Daya Pisah Spektral (Resolving Power)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kemampuan Fabry-Perot memisahkan dua garis atom yang sangat berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan ℛ = m · ℱ.</p>
  <h4>Poin bahasan</h4><p>Dengan orde m = 2nd/lambda yang mencapai puluhan ribu dikali finesse ℱ, daya pisah Fabry-Perot menembus orde 10^6!</p>
  <h4>Definisi &amp; notasi</h4><p>Delta lambda_min = lambda / (m · ℱ).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung orde m = 2nd/lambda. 2. Kalikan dengan finesse ℱ. 3. Bagi lambda dengan m·ℱ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: etalon udara d = 1 cm (m ≈ 33.333 pada 600 nm) dengan finesse 30 mencapai daya pisah ℛ = 1.000.000 — mampu membelah celah 0,0006 nm! Latihan: apakah etalon Fabry-Perot unggul untuk mengukur lebar spektrum luas atau garis ultra-halus? (Kunci: garis ultra-halus karena FSR-nya sangat sempit). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Khusus sumber pita sempit stabil untuk Daya Pisah Spektral (Resolving Power).</p>
  <h4>Keterkaitan</h4><p>Subbab 8.B: Menutup rangkaian analisis lintasan (Daya Pisah Spektral (Resolving Power)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Daya Pisah Spektral (Resolving Power): memakai sumber lampu pijar tak koheren.</p>
  </details>
  <details>
  <summary><h3>C. Etalon (Jarak Tetap) vs Interferometer (Jarak Bisa Digeser)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua varian penggunaan sehari-hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan memilih pelat kaca berlapis padat vs dua cermin terpisah ber-piezo.</p>
  <h4>Poin bahasan</h4><p>Etalon padat kokoh dan stabil terhadap getaran; Fabry-Perot pindai (scanning) memungkinkan sapuan frekuensi otomatis dengan aktuator piezo.</p>
  <h4>Definisi &amp; notasi</h4><p>FSR_etalon padat memakai indeks bias kaca n.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih etalon tetap untuk filter seleksi panjang gelombang tunggal. 2. Pilih FP pindai untuk menganalisis mode longitudinal laser.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penganalisis spektrum laser di laboratorium memakai cermin beraktuator piezo untuk memindai seluruh mode laser secara langsung di layar osiloskop. Latihan: mengapa rongga etalon kaca padat lebih kebal terhadap perubahan angin udara? (Kunci: karena jarak kedua permukaan dikunci oleh kaca padat tanpa celah udara terbuka). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Tanpa polarisasi eliptis Buku 37 untuk Etalon (Jarak Tetap) vs Interferometer (Jarak Bisa Digeser).</p>
  <h4>Keterkaitan</h4><p>Subbab 8.C: Bekal analisis rongga multi-pantul (Etalon (Jarak Tetap) vs Interferometer (Jarak Bisa Digeser)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Etalon (Jarak Tetap) vs Interferometer (Jarak Bisa Digeser): mengabaikan getaran meja laboratorium.</p>
  </details>
  <details>
  <summary><h3>D. Frinji Cincin Fabry–Perot</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan terbentuknya cincin konsentris ultra-tipis bila disinari berkas divergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut cincin resonansi dari 2·n·d·cos(theta_m) = m·lambda.</p>
  <h4>Poin bahasan</h4><p>Masing-masing sudut theta_m meloloskan panjang gelombang spesifik sehingga tampak cincin tajam melingkar.</p>
  <h4>Definisi &amp; notasi</h4><p>cos(theta_m) = m·lambda / (2·n·d).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan lensa kolektor di belakang etalon. 2. Amati cincin tipis di bidang fokus belakang lensa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: struktur hiperhalus garis atom merkuri terlihat jelas sebagai cincin-cincin kembar yang terpisah rapi di tepi luar cincin utama. Latihan: apa yang terjadi pada diameter cincin jika jarak d sedikit diperpanjang? (Kunci: cincin-cincin baru muncul dari tengah dan mengembang ke luar). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Asumsi cermin bebas serapan penuh untuk Frinji Cincin Fabry–Perot.</p>
  <h4>Keterkaitan</h4><p>Subbab 8.D: Menghubungkan teori dengan uji meja (Frinji Cincin Fabry–Perot).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Frinji Cincin Fabry–Perot: tertukar orde terang dengan gelap.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi pada Rongga Laser dan Filter Telekomunikasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan teori Fabry-Perot dengan tulang punggung laser dan serat optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana mode longitudinal laser memenuhi kondisi resonansi rongga.</p>
  <h4>Poin bahasan</h4><p>Rongga laser secara fisik adalah Fabry-Perot sepanjang L dengan jarak frekuensi antar mode delta_nu = c / (2L).</p>
  <h4>Definisi &amp; notasi</h4><p>nu_m = m · c / (2L).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jarak antar mode laser dari panjang tabung L. 2. Bandingkan lebar pita penguatan medium laser untuk menghitung jumlah mode aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laser He-Ne sepanjang 30 cm memiliki jarak mode 500 MHz; lebar Doppler gas ~1,5 GHz sehingga sekitar 3 mode dapat berosilasi serempak. Latihan: filter optik tipis untuk memilih satu saluran di jaringan DWDM bekerja berdasarkan prinsip apa? (Kunci: resonansi etalon Fabry-Perot). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemandu gelombang non-linier untuk Aplikasi pada Rongga Laser dan Filter Telekomunikasi.</p>
  <h4>Keterkaitan</h4><p>Subbab 8.E: Mengantar transisi ke Buku 36 (Aplikasi pada Rongga Laser dan Filter Telekomunikasi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Aplikasi pada Rongga Laser dan Filter Telekomunikasi: mengukur satu frinji tanpa rata-rata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Interferometer Mach–Zehnder dan Sagnac</h2></summary>
<p><strong>Catatan:</strong> Mengenal dua desain interferometer penting lainnya untuk sensor fluida, optika terpadu, dan giroskop laser.</p>
  <details>
  <summary><h3>A. Arsitektur Mach–Zehnder (Dua Pembagi Berkas)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan jalur pergi dan pulang sehingga berkas melewati sampel hanya sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beda lintasan tunggal tanpa faktor 2.</p>
  <h4>Poin bahasan</h4><p>Dua cermin dan dua beam splitter; dua keluaran komplementer saling bertukar terang-gelap.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta OPL = (n_2 - n_1)·L.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Telusuri dua jalur paralel terpisah. 2. Masukkan sampel gas/cairan di satu lengan. 3. Hitung pergeseran frinji tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 9.A — Arsitektur Mach–Zehnder (Dua Pembagi Berkas): gunakan Delta OPL = (n_2 - n_1)·L. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Delta OPL = (n_2 - n_1)·L.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian laser pulsa ultrasingkat untuk Arsitektur Mach–Zehnder (Dua Pembagi Berkas).</p>
  <h4>Keterkaitan</h4><p>Subbab 9.A: Menyambung materi beda fasa sebelumnya (Arsitektur Mach–Zehnder (Dua Pembagi Berkas)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Arsitektur Mach–Zehnder (Dua Pembagi Berkas): mengira energi lenyap di garis gelap.</p>
  </details>
  <details>
  <summary><h3>B. Modulator Elektro-Optik Mach–Zehnder</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan perubahan fasa listrik pada waveguide kristal untuk telekomunikasi serat optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sakelar cahaya GHz berbasis interferensi.</p>
  <h4>Poin bahasan</h4><p>Tegangan listrik menggeser fasa 0 ↔ π sehingga keluaran berubah dari terang penuh ke gelap penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>V_pi = tegangan geser π.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pecah cahaya ke dua lengan pandu gelombang. 2. Beri medan listrik pada satu lengan. 3. Gabungkan kembali untuk memodulasi sinyal digital.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 9.B — Modulator Elektro-Optik Mach–Zehnder: gunakan V_pi = tegangan geser π. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: V_pi = tegangan geser π.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk amplitudo skalar sejajar untuk Modulator Elektro-Optik Mach–Zehnder.</p>
  <h4>Keterkaitan</h4><p>Subbab 9.B: Mempermudah studi kasus metrologi (Modulator Elektro-Optik Mach–Zehnder).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Modulator Elektro-Optik Mach–Zehnder: memakai jarak geometris tanpa indeks bias.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Giroskop Interferometer Sagnac</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana dua berkas berlawanan arah di lintasan tertutup mendeteksi rotasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran fasa Sagnac sebanding kecepatan sudut rotasi Omega.</p>
  <h4>Poin bahasan</h4><p>Berkas searah rotasi menempuh jarak sedikit lebih panjang dibanding berlawanan rotasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta phi = (8·pi·A·Omega) / (lambda·c).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung luas lintasan tertutup A. 2. Kalikan kecepatan sudut rotasi Omega. 3. Tingkatkan sensitivitas dengan menggulung serat optik N lilitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 9.C — Prinsip Giroskop Interferometer Sagnac: gunakan Delta phi = (8·pi·A·Omega) / (lambda·c). pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Delta phi = (8·pi·A·Omega) / (lambda·c).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Di luar analisis elemen hingga optik untuk Prinsip Giroskop Interferometer Sagnac.</p>
  <h4>Keterkaitan</h4><p>Subbab 9.C: Melengkapi peta pembagian amplitudo (Prinsip Giroskop Interferometer Sagnac).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Prinsip Giroskop Interferometer Sagnac: memakai sumber lampu pijar tak koheren.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi Giroskop Serat Optik (FOG) pada Pesawat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan sensor rotasi tanpa bagian berputar mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan FOG terhadap giroskop roda gila klasik.</p>
  <h4>Poin bahasan</h4><p>Bebas keausan bantalan, start cepat, presisi navigasi inersial tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>N lilitan → sensitivitas kali N.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gulung ratusan meter serat optik tunggal. 2. Deteksi selisih fasa untuk membaca putaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 9.D — Aplikasi Giroskop Serat Optik (FOG) pada Pesawat: gunakan N lilitan → sensitivitas kali N. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: N lilitan → sensitivitas kali N.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada media isotropik linier untuk Aplikasi Giroskop Serat Optik (FOG) pada Pesawat.</p>
  <h4>Keterkaitan</h4><p>Subbab 9.D: Menutup rangkaian analisis lintasan (Aplikasi Giroskop Serat Optik (FOG) pada Pesawat).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Aplikasi Giroskop Serat Optik (FOG) pada Pesawat: mengabaikan getaran meja laboratorium.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Michelson vs Mach–Zehnder vs Sagnac</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tabel pemilihan arsitektur interferometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi paling sesuai bagi target ukur.</p>
  <h4>Poin bahasan</h4><p>Michelson (panjang/indeks bolak-balik), Mach–Zehnder (aliran fluida/modulator), Sagnac (rotasi sudut).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga arsitektur utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah objek diukur 1× atau 2× lintasan. 2. Pilih sesuai stabilitas ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 9.E — Perbandingan Michelson vs Mach–Zehnder vs Sagnac: gunakan Tiga arsitektur utama. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Tiga arsitektur utama.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup difraksi Fresnel untuk Perbandingan Michelson vs Mach–Zehnder vs Sagnac.</p>
  <h4>Keterkaitan</h4><p>Subbab 9.E: Bekal analisis rongga multi-pantul (Perbandingan Michelson vs Mach–Zehnder vs Sagnac).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Perbandingan Michelson vs Mach–Zehnder vs Sagnac: tertukar orde terang dengan gelap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengukuran Presisi dan Metrologi Optik</h2></summary>
<p><strong>Catatan:</strong> Menerapkan interferometri untuk kalibrasi standar panjang, pengujian lensa, dan inspeksi permukaan.</p>
  <details>
  <summary><h3>A. Definisi Meter dan Kalibrasi Standar Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran interferometri laser dalam metrologi industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ketelitian sub-mikrometer dari pelacakan frinji.</p>
  <h4>Poin bahasan</h4><p>Sensor industri melacak frinji kuadratur untuk tahu arah gerak maju atau mundur.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi ~ lambda / 8 atau lebih halus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kalibrasi blok ukur (gauge block) terhadap panjang gelombang laser stabil. 2. Koreksi indeks bias udara menurut suhu, tekanan, dan kelembapan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 10.A — Definisi Meter dan Kalibrasi Standar Panjang: gunakan Resolusi ~ lambda / 8 atau lebih halus. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Resolusi ~ lambda / 8 atau lebih halus.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Asumsi cermin bebas serapan penuh untuk Definisi Meter dan Kalibrasi Standar Panjang.</p>
  <h4>Keterkaitan</h4><p>Subbab 10.A: Prasyarat pembacaan resolusi spektral (Definisi Meter dan Kalibrasi Standar Panjang).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Definisi Meter dan Kalibrasi Standar Panjang: menjumlah intensitas alih-alih amplitudo.</p>
  </details>
  <details>
  <summary><h3>B. Interferometer Fizeau untuk Uji Lensa &amp; Cermin</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi bentuk muka gelombang pantul terhadap bidang referensi datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca pola frinji untuk mengenali kelengkungan dan astigmatisme.</p>
  <h4>Poin bahasan</h4><p>Garis lurus → datar; cincin konsentris → cembung/cekung; garis elips/bercabang → cacat permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>1 frinji = lambda / 2 error tinggi permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan interferogram terhadap peta ketinggian lambda/10. 2. Tentukan apakah permukaan layak dipakai untuk teleskop atau laser.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 10.B — Interferometer Fizeau untuk Uji Lensa &amp; Cermin: gunakan 1 frinji = lambda / 2 error tinggi permukaan. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: 1 frinji = lambda / 2 error tinggi permukaan.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemandu gelombang non-linier untuk Interferometer Fizeau untuk Uji Lensa &amp; Cermin.</p>
  <h4>Keterkaitan</h4><p>Subbab 10.B: Menyatukan notasi optik gelombang (Interferometer Fizeau untuk Uji Lensa &amp; Cermin).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Interferometer Fizeau untuk Uji Lensa &amp; Cermin: mengira energi lenyap di garis gelap.</p>
  </details>
  <details>
  <summary><h3>C. Interferometer Twyman–Green</h3></summary>
  <p><strong>Catatan:</strong> Memodifikasi Michelson memakai berkas kolimasi untuk menguji lensa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara menemukan abrasi optik sferis dari pola interferogram.</p>
  <h4>Poin bahasan</h4><p>Menambah cermin sferis referensi agar lensa uji dapat dievaluasi seluruh bukaannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk interferogram langsung memetakan aberasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kolimasikan sinar laser ke beam splitter. 2. Pasang lensa uji di satu lengan. 3. Analisis kelengkungan frinji keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 10.C — Interferometer Twyman–Green: gunakan Bentuk interferogram langsung memetakan aberasi. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Bentuk interferogram langsung memetakan aberasi.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek kuantum foton tunggal untuk Interferometer Twyman–Green.</p>
  <h4>Keterkaitan</h4><p>Subbab 10.C: Menyambung materi beda fasa sebelumnya (Interferometer Twyman–Green).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Interferometer Twyman–Green: memakai jarak geometris tanpa indeks bias.</p>
  </details>
  <details>
  <summary><h3>D. Tomografi Koherensi Optik (OCT) dalam Medis</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan cahaya berkoherensi rendah untuk memindai lapisan retina tanpa sayatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan panjang koherensi pendek dengan resolusi kedalaman gambar.</p>
  <h4>Poin bahasan</h4><p>Frinji hanya muncul saat lengan referensi tepat sama panjang dengan lapisan jaringan pemantul.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi aksial ≈ 0,44 · lambda^2 / Delta lambda.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan sumber cahaya pita lebar (SLD). 2. Pindai panjang lengan referensi untuk memetakan kedalaman jaringan tiap beberapa mikrometer.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 10.D — Tomografi Koherensi Optik (OCT) dalam Medis: gunakan Resolusi aksial ≈ 0,44 · lambda^2 / Delta lambda. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Resolusi aksial ≈ 0,44 · lambda^2 / Delta lambda.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan dispersi material tinggi untuk Tomografi Koherensi Optik (OCT) dalam Medis.</p>
  <h4>Keterkaitan</h4><p>Subbab 10.D: Mempermudah studi kasus metrologi (Tomografi Koherensi Optik (OCT) dalam Medis).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Tomografi Koherensi Optik (OCT) dalam Medis: memakai sumber lampu pijar tak koheren.</p>
  </details>
  <details>
  <summary><h3>E. Sumber Galat Praktis: Getaran, Suhu, dan Aliran Udara</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi gangguan lingkungan utama pada interferometer presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang isolasi getaran meja optik dan pengendalian suhu.</p>
  <h4>Poin bahasan</h4><p>Perubahan suhu 1°C memuaikan baja 10 cm lebih dari 1 um (lebih dari 3 frinji!).</p>
  <h4>Definisi &amp; notasi</h4><p>Delta L = alpha·L·Delta T.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan meja optik berperedam udara. 2. Tutup jalur udara dari angin AC saat mengukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 10.E — Sumber Galat Praktis: Getaran, Suhu, dan Aliran Udara: gunakan Delta L = alpha·L·Delta T. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Delta L = alpha·L·Delta T.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian laser pulsa ultrasingkat untuk Sumber Galat Praktis: Getaran, Suhu, dan Aliran Udara.</p>
  <h4>Keterkaitan</h4><p>Subbab 10.E: Melengkapi peta pembagian amplitudo (Sumber Galat Praktis: Getaran, Suhu, dan Aliran Udara).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Sumber Galat Praktis: Getaran, Suhu, dan Aliran Udara: mengabaikan getaran meja laboratorium.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Diagram Fasor untuk Superposisi Gelombang</h2></summary>
<p><strong>Catatan:</strong> Memakai metode visual vektor berputar untuk mempermudah penjumlahan banyak gelombang.</p>
  <details>
  <summary><h3>A. Mewakili Gelombang Harmonik sebagai Vektor Fasor</h3></summary>
  <p><strong>Catatan:</strong> Mengubah sin/cos menjadi panah berpanjang amplitudo dan bersudut fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjumlahkan dua gelombang secara grafis lewat aturan jajaran genjang.</p>
  <h4>Poin bahasan</h4><p>Panjang resultan adalah amplitudo total E_R; kuadratnya sebanding intensitas I.</p>
  <h4>Definisi &amp; notasi</h4><p>E_R = sqrt(E_1^2 + E_2^2 + 2·E_1·E_2·cos delta).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambarkan fasor E_1 mendatar. 2. Tambah fasor E_2 miring sebesar sudut delta. 3. Ukur panjang resultan dari pangkal ke ujung.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 11.A — Mewakili Gelombang Harmonik sebagai Vektor Fasor: gunakan E_R = sqrt(E_1^2 + E_2^2 + 2·E_1·E_2·cos delta). pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: E_R = sqrt(E_1^2 + E_2^2 + 2·E_1·E_2·cos delta).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada media isotropik linier untuk Mewakili Gelombang Harmonik sebagai Vektor Fasor.</p>
  <h4>Keterkaitan</h4><p>Subbab 11.A: Dasar bagi kalibrasi interferometer (Mewakili Gelombang Harmonik sebagai Vektor Fasor).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mewakili Gelombang Harmonik sebagai Vektor Fasor: mengabaikan fasa pantul 180 derajat.</p>
  </details>
  <details>
  <summary><h3>B. Penjumlahan N Gelombang Sama Amplitudo dan Beda Fasa Tetap</h3></summary>
  <p><strong>Catatan:</strong> Menyusun poligon fasor tertutup untuk memahami interferensi banyak celah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan sudut minimum pertama N·delta = 2·pi.</p>
  <h4>Poin bahasan</h4><p>Saat poligon fasor menutup kembali ke titik asal, intensitas total menjadi nol eksak!</p>
  <h4>Definisi &amp; notasi</h4><p>I = I_0 · [sin(N·delta/2) / sin(delta/2)]^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rangkai N panah berurutan tiap sudut delta. 2. Cari nilai delta saat ujung akhir bertemu pangkal awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 11.B — Penjumlahan N Gelombang Sama Amplitudo dan Beda Fasa Tetap: gunakan I = I_0 · [sin(N·delta/2) / sin(delta/2)]^2. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: I = I_0 · [sin(N·delta/2) / sin(delta/2)]^2.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup difraksi Fresnel untuk Penjumlahan N Gelombang Sama Amplitudo dan Beda Fasa Tetap.</p>
  <h4>Keterkaitan</h4><p>Subbab 11.B: Terkait langsung dengan kontras frinji (Penjumlahan N Gelombang Sama Amplitudo dan Beda Fasa Tetap).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Penjumlahan N Gelombang Sama Amplitudo dan Beda Fasa Tetap: menjumlah intensitas alih-alih amplitudo.</p>
  </details>
  <details>
  <summary><h3>C. Fasor pada Pantulan Multi-Berkas Fabry–Perot</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan mengapa amplitudo mengecil eksponensial dan memutar terus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan resonansi (semua fasor lurus searah) dari luar resonansi.</p>
  <h4>Poin bahasan</h4><p>Saat delta = 2m·pi seluruh panah tersusun lurus menghasilkan jumlah maksimum raksasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi → fasor kolinear.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot panah r^0, r^2, r^4 berderet pada sudut delta. 2. Bandingkan panjang resultan saat delta = 0 vs delta = 30°.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 11.C — Fasor pada Pantulan Multi-Berkas Fabry–Perot: gunakan Resonansi → fasor kolinear. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Resonansi → fasor kolinear.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Khusus sumber pita sempit stabil untuk Fasor pada Pantulan Multi-Berkas Fabry–Perot.</p>
  <h4>Keterkaitan</h4><p>Subbab 11.C: Prasyarat pembacaan resolusi spektral (Fasor pada Pantulan Multi-Berkas Fabry–Perot).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Fasor pada Pantulan Multi-Berkas Fabry–Perot: mengira energi lenyap di garis gelap.</p>
  </details>
  <details>
  <summary><h3>D. Keuntungan Metode Fasor dibanding Trigonometri</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat intuisi posisi gelap/terang tanpa hafalan panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih diagram fasor saat menghadapi 3 atau lebih gelombang.</p>
  <h4>Poin bahasan</h4><p>Aljabar trigonometri cepat menjadi rumit untuk N ≥ 3, sementara geometri fasor tetap sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Geometri vektor 2D.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ubah soal superposisi N gelombang menjadi sketsa poligon. 2. Baca sudut simetri langsung dari gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 11.D — Keuntungan Metode Fasor dibanding Trigonometri: gunakan Geometri vektor 2D. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Geometri vektor 2D.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa polarisasi eliptis Buku 37 untuk Keuntungan Metode Fasor dibanding Trigonometri.</p>
  <h4>Keterkaitan</h4><p>Subbab 11.D: Menyatukan notasi optik gelombang (Keuntungan Metode Fasor dibanding Trigonometri).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Keuntungan Metode Fasor dibanding Trigonometri: memakai jarak geometris tanpa indeks bias.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Jembatan ke Difraksi (Buku 36)</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan transisi kurva getaran fasor untuk analisis celah tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan penjumlahan diskret N celah ke integral kontinu celah tunggal.</p>
  <h4>Poin bahasan</h4><p>Kurva fasor kontinu berbentuk busur lingkaran menghasilkan fungsi sinc!</p>
  <h4>Definisi &amp; notasi</h4><p>Poligon N → busur lingkaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bayangkan N → ∞ sementara panjang total busur tetap. 2. Arahkan ke pembahasan difraksi Fraunhofer pada Buku 36.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 11.E — Ringkasan Jembatan ke Difraksi (Buku 36): gunakan Poligon N → busur lingkaran. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Poligon N → busur lingkaran.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Asumsi cermin bebas serapan penuh untuk Ringkasan Jembatan ke Difraksi (Buku 36).</p>
  <h4>Keterkaitan</h4><p>Subbab 11.E: Menyambung materi beda fasa sebelumnya (Ringkasan Jembatan ke Difraksi (Buku 36)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Jembatan ke Difraksi (Buku 36): memakai sumber lampu pijar tak koheren.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Interferensi pada Gelombang Non-Optik sebagai Analogi</h2></summary>
<p><strong>Catatan:</strong> Memperkuat pemahaman interferensi melalui contoh akustik dan gelombang air.</p>
  <details>
  <summary><h3>A. Pola Interferensi Dua Sumber Gelombang Air (Ripple Tank)</h3></summary>
  <p><strong>Catatan:</strong> Melihat langsung garis simpul (nodal) hiperbolik di permukaan air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan garis nodal air dengan frinji gelap cahaya.</p>
  <h4>Poin bahasan</h4><p>Persamaan hiperbola |r_2 - r_1| = (m+1/2)·lambda sama persis di air dan di optik.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis nodal hiperbolik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati sumber dua titik sefasa di tangki riak. 2. Tandai garis diam tempat puncak dan lembah saling meniadakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 12.A — Pola Interferensi Dua Sumber Gelombang Air (Ripple Tank): gunakan Garis nodal hiperbolik. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Garis nodal hiperbolik.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan dispersi material tinggi untuk Pola Interferensi Dua Sumber Gelombang Air (Ripple Tank).</p>
  <h4>Keterkaitan</h4><p>Subbab 12.A: Menghubungkan teori dengan uji meja (Pola Interferensi Dua Sumber Gelombang Air (Ripple Tank)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Pola Interferensi Dua Sumber Gelombang Air (Ripple Tank): mencampur polarisasi ortogonal.</p>
  </details>
  <details>
  <summary><h3>B. Layangan Bunyi (Beats) dan Interferensi Temporal</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan perbedaan dua frekuensi bunyi dengan perbedaan dua frekuensi cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi layangan f_beat = |f_1 - f_2|.</p>
  <h4>Poin bahasan</h4><p>Dua gelombang sedikit berbeda frekuensi menghasilkan amplitudo berdenyut berkala.</p>
  <h4>Definisi &amp; notasi</h4><p>f_beat = |f_1 - f_2|.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung selisih frekuensi kedua sumber. 2. Analogikan dengan teknik heterodyne optik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 12.B — Layangan Bunyi (Beats) dan Interferensi Temporal: gunakan f_beat = |f_1 - f_2|. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: f_beat = |f_1 - f_2|.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian laser pulsa ultrasingkat untuk Layangan Bunyi (Beats) dan Interferensi Temporal.</p>
  <h4>Keterkaitan</h4><p>Subbab 12.B: Mengantar transisi ke Buku 36 (Layangan Bunyi (Beats) dan Interferensi Temporal).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Layangan Bunyi (Beats) dan Interferensi Temporal: mengabaikan fasa pantul 180 derajat.</p>
  </details>
  <details>
  <summary><h3>C. Pelapisan Anti-Pantul Akustik &amp; Impedansi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesamaan konsep lambda/4 pada pencitraan USG medis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan lapisan gel USG terhadap lapisan MgF2 pada lensa.</p>
  <h4>Poin bahasan</h4><p>Keduanya memadankan impedansi gelombang agar energi menembus maksimal tanpa memantul kembali.</p>
  <h4>Definisi &amp; notasi</h4><p>Tebal ideal = lambda / 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung lambda suara di medium pelapis. 2. Bagi 4 untuk memperoleh tebal pencocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 12.C — Pelapisan Anti-Pantul Akustik &amp; Impedansi: gunakan Tebal ideal = lambda / 4. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Tebal ideal = lambda / 4.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk amplitudo skalar sejajar untuk Pelapisan Anti-Pantul Akustik &amp; Impedansi.</p>
  <h4>Keterkaitan</h4><p>Subbab 12.C: Dasar bagi kalibrasi interferometer (Pelapisan Anti-Pantul Akustik &amp; Impedansi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Pelapisan Anti-Pantul Akustik &amp; Impedansi: menjumlah intensitas alih-alih amplitudo.</p>
  </details>
  <details>
  <summary><h3>D. Interferometri Radio (VLBI) di Astronomi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan celah ganda Young dengan susunan teleskop radio antar-benua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana jarak antar-teleskop d meningkatkan ketajaman sudut.</p>
  <h4>Poin bahasan</h4><p>Resolusi sudut ~ lambda / d; jarak ribuan km memberi ketajaman gambar lubang hitam M87*.</p>
  <h4>Definisi &amp; notasi</h4><p>theta ~ lambda / B.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur jarak baseline B antar dua antena. 2. Bandingkan dengan panjang gelombang radio mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 12.D — Interferometri Radio (VLBI) di Astronomi: gunakan theta ~ lambda / B. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: theta ~ lambda / B.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Di luar analisis elemen hingga optik untuk Interferometri Radio (VLBI) di Astronomi.</p>
  <h4>Keterkaitan</h4><p>Subbab 12.D: Terkait langsung dengan kontras frinji (Interferometri Radio (VLBI) di Astronomi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Interferometri Radio (VLBI) di Astronomi: mengira energi lenyap di garis gelap.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Universalitas Hukum Interferensi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa interferensi berlaku pada seluruh gelombang linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum tiga ciri universal: beda fasa, koherensi, dan redistribusi energi.</p>
  <h4>Poin bahasan</h4><p>Optik, akustik, air, hingga radio berbagi matematika superposisi identik.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu persamaan gelombang universal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji pemahaman dengan membandingkan satu rumus optik ke analogi akustiknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 12.E — Ringkasan Universalitas Hukum Interferensi: gunakan Satu persamaan gelombang universal. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Satu persamaan gelombang universal.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada media isotropik linier untuk Ringkasan Universalitas Hukum Interferensi.</p>
  <h4>Keterkaitan</h4><p>Subbab 12.E: Prasyarat pembacaan resolusi spektral (Ringkasan Universalitas Hukum Interferensi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Universalitas Hukum Interferensi: memakai jarak geometris tanpa indeks bias.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Interferensi Pembagian Amplitudo Lainnya (Haidinger &amp; Jamin)</h2></summary>
<p><strong>Catatan:</strong> Melengkapi katalog klasik interferensi dengan konfigurasi pelat sejajar.</p>
  <details>
  <summary><h3>A. Frinji Sama Kemiringan (Haidinger) pada Pelat Kaca Tebal</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan cincin konsentris tanpa lensa cembung hanya dari pelat datar sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung posisi cincin dari sudut datang theta_t di dalam pelat.</p>
  <h4>Poin bahasan</h4><p>Cahaya datang dari berbagai sudut menghasilkan beda jalan 2·n·d·cos(theta_t).</p>
  <h4>Definisi &amp; notasi</h4><p>Sama kemiringan → frinji terlokalisasi di tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan sumber luas di dekat pelat sejajar. 2. Amati cincin dengan mata terfokus jauh atau lensa.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 13.A — Frinji Sama Kemiringan (Haidinger) pada Pelat Kaca Tebal: gunakan Sama kemiringan → frinji terlokalisasi di tak hingga. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Sama kemiringan → frinji terlokalisasi di tak hingga.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa polarisasi eliptis Buku 37 untuk Frinji Sama Kemiringan (Haidinger) pada Pelat Kaca Tebal.</p>
  <h4>Keterkaitan</h4><p>Subbab 13.A: Menutup rangkaian analisis lintasan (Frinji Sama Kemiringan (Haidinger) pada Pelat Kaca Tebal).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Frinji Sama Kemiringan (Haidinger) pada Pelat Kaca Tebal: lupa faktor dua jalur bolak-balik.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Frinji Fizeau vs Haidinger</h3></summary>
  <p><strong>Catatan:</strong> Membedakan frinji sama tebal (baji) dari frinji sama kemiringan (pelat sejajar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi lokasi fokus pengamatan masing-masing pola.</p>
  <h4>Poin bahasan</h4><p>Fizeau terletak di permukaan lapisan (d berubah); Haidinger terletak di tak hingga (theta berubah).</p>
  <h4>Definisi &amp; notasi</h4><p>Fizeau (d variabel) vs Haidinger (theta variabel).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah ketebalan d atau sudut theta yang bervariasi melintasi gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 13.B — Perbedaan Frinji Fizeau vs Haidinger: gunakan Fizeau (d variabel) vs Haidinger (theta variabel). pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Fizeau (d variabel) vs Haidinger (theta variabel).). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Asumsi cermin bebas serapan penuh untuk Perbedaan Frinji Fizeau vs Haidinger.</p>
  <h4>Keterkaitan</h4><p>Subbab 13.B: Bekal analisis rongga multi-pantul (Perbedaan Frinji Fizeau vs Haidinger).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Perbedaan Frinji Fizeau vs Haidinger: mencampur polarisasi ortogonal.</p>
  </details>
  <details>
  <summary><h3>C. Interferometer Jamin untuk Indeks Bias Gas</h3></summary>
  <p><strong>Catatan:</strong> Mengenal dua blok kaca tebal kembar yang sangat stabil secara mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kesederhanaan penyetelan Jamin vs Michelson.</p>
  <h4>Poin bahasan</h4><p>Dua blok paralel memisahkan dua berkas yang dapat langsung melewati dua tabung gas berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Tahan getaran karena blok kaca tebal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sejajarkan kedua blok kaca identik. 2. Masukkan tabung gas uji di salah satu jalur.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 13.C — Interferometer Jamin untuk Indeks Bias Gas: gunakan Tahan getaran karena blok kaca tebal. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Tahan getaran karena blok kaca tebal.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemandu gelombang non-linier untuk Interferometer Jamin untuk Indeks Bias Gas.</p>
  <h4>Keterkaitan</h4><p>Subbab 13.C: Menghubungkan teori dengan uji meja (Interferometer Jamin untuk Indeks Bias Gas).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Interferometer Jamin untuk Indeks Bias Gas: mengabaikan fasa pantul 180 derajat.</p>
  </details>
  <details>
  <summary><h3>D. Interferometer Fabry–Perot Lapisan Tipis vs Kaca Tebal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peralihan jumlah puncak dari lapisan sub-mikrometer ke pelat milimeter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak antar-puncak FSR pada ketebalan berbeda.</p>
  <h4>Poin bahasan</h4><p>Lapisan tipis (100 nm) → FSR sangat lebar (filter warna); pelat tebal (1 cm) → FSR sempit (spektroskopi).</p>
  <h4>Definisi &amp; notasi</h4><p>FSR ~ 1/d.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi apakah kebutuhan proyek adalah filter lebar atau pemisah garis tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 13.D — Interferometer Fabry–Perot Lapisan Tipis vs Kaca Tebal: gunakan FSR ~ 1/d. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: FSR ~ 1/d.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek kuantum foton tunggal untuk Interferometer Fabry–Perot Lapisan Tipis vs Kaca Tebal.</p>
  <h4>Keterkaitan</h4><p>Subbab 13.D: Mengantar transisi ke Buku 36 (Interferometer Fabry–Perot Lapisan Tipis vs Kaca Tebal).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Interferometer Fabry–Perot Lapisan Tipis vs Kaca Tebal: menjumlah intensitas alih-alih amplitudo.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Lokasi Frinji</h3></summary>
  <p><strong>Catatan:</strong> Menutup perbandingan geometri berbagai interferogram klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tempat meletakkan layar atau kamera agar kontras puncak.</p>
  <h4>Poin bahasan</h4><p>Frinji sumber titik → tak terlokalisasi (bisa ditangkap di mana saja); sumber luas → terlokalisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Lokasi tajam frinji.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sesuaikan posisi fokus lensa kamera dengan jenis frinji.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 13.E — Ringkasan Pemilihan Lokasi Frinji: gunakan Lokasi tajam frinji. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Lokasi tajam frinji.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan dispersi material tinggi untuk Ringkasan Pemilihan Lokasi Frinji.</p>
  <h4>Keterkaitan</h4><p>Subbab 13.E: Dasar bagi kalibrasi interferometer (Ringkasan Pemilihan Lokasi Frinji).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Pemilihan Lokasi Frinji: mengira energi lenyap di garis gelap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Interferensi Cahaya Polikromatik dan Spektroskopi Fourier</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan interferogram intensitas vs posisi cermin dengan spektrum cahaya (FTIR).</p>
  <details>
  <summary><h3>A. Interferogram dari Dua Panjang Gelombang Berdekatan</h3></summary>
  <p><strong>Catatan:</strong> Mengamati munculnya paket denyut (beating) pada keluaran Michelson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak cermin antara dua titik nol kontras untuk doublet natrium.</p>
  <h4>Poin bahasan</h4><p>Natrium D1/D2 (589,0 &amp; 589,6 nm) menghasilkan pola kontras naik-turun berkala.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta d_beat = lambda^2 / (2·Delta lambda).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung selisih Delta lambda doublet. 2. Masukkan ke rumus Delta d_beat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 14.A — Interferogram dari Dua Panjang Gelombang Berdekatan: gunakan Delta d_beat = lambda^2 / (2·Delta lambda). pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Delta d_beat = lambda^2 / (2·Delta lambda).). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Di luar analisis elemen hingga optik untuk Interferogram dari Dua Panjang Gelombang Berdekatan.</p>
  <h4>Keterkaitan</h4><p>Subbab 14.A: Mempermudah studi kasus metrologi (Interferogram dari Dua Panjang Gelombang Berdekatan).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Interferogram dari Dua Panjang Gelombang Berdekatan: salah satuan nanometer ke mikrometer.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Dasar Fourier Transform Infrared Spectroscopy (FTIR)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa seluruh spektrum dapat direkam sekaligus tanpa prisma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan transformasi Fourier interferogram terhadap spektrum I(k).</p>
  <h4>Poin bahasan</h4><p>Menggeser cermin Michelson merekam superposisi seluruh frekuensi serentak; komputer melakukan FFT.</p>
  <h4>Definisi &amp; notasi</h4><p>I(x) ↔ S(k) (pasangan Fourier).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rekam intensitas saat cermin bergerak kontinu. 2. Terapkan algoritma FFT untuk menampilkan puncak serapan molekul.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 14.B — Konsep Dasar Fourier Transform Infrared Spectroscopy (FTIR): gunakan I(x) ↔ S(k) (pasangan Fourier). pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: I(x) ↔ S(k) (pasangan Fourier).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada media isotropik linier untuk Konsep Dasar Fourier Transform Infrared Spectroscopy (FTIR).</p>
  <h4>Keterkaitan</h4><p>Subbab 14.B: Melengkapi peta pembagian amplitudo (Konsep Dasar Fourier Transform Infrared Spectroscopy (FTIR)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Konsep Dasar Fourier Transform Infrared Spectroscopy (FTIR): lupa faktor dua jalur bolak-balik.</p>
  </details>
  <details>
  <summary><h3>C. Keunggulan Throughput (Jacquinot) dan Multiplex (Fellgett)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa FTIR mengalahkan spektrometer celah tradisional di wilayah IR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi pengumpulan cahaya dan kecepatan ukur.</p>
  <h4>Poin bahasan</h4><p>Tidak memakai celah sempit yang membuang cahaya; seluruh panjang gelombang terdeteksi sepanjang waktu ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio sinyal-ke-derau (SNR) jauh lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan kebutuhan waktu ukur spektrum lebar pada FTIR vs kisi mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 14.C — Keunggulan Throughput (Jacquinot) dan Multiplex (Fellgett): gunakan Rasio sinyal-ke-derau (SNR) jauh lebih tinggi. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Rasio sinyal-ke-derau (SNR) jauh lebih tinggi.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup difraksi Fresnel untuk Keunggulan Throughput (Jacquinot) dan Multiplex (Fellgett).</p>
  <h4>Keterkaitan</h4><p>Subbab 14.C: Menutup rangkaian analisis lintasan (Keunggulan Throughput (Jacquinot) dan Multiplex (Fellgett)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Keunggulan Throughput (Jacquinot) dan Multiplex (Fellgett): mencampur polarisasi ortogonal.</p>
  </details>
  <details>
  <summary><h3>D. Resolusi Spektral FTIR dari Jarak Geser Cermin Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas resolusi bilangan gelombang Delta sigma_bar ≈ 1 / (2·d_max).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan panjang gerak cermin yang diperlukan untuk resolusi 1 cm^-1.</p>
  <h4>Poin bahasan</h4><p>Makin jauh cermin bergerak, makin halus puncak spektrum yang dapat dipisahkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta(1/lambda) ≈ 1 / (2·d_max).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan target resolusi dalam cm^-1. 2. Hitung jarak geser minimum d_max = 1 / (2·res).</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 14.D — Resolusi Spektral FTIR dari Jarak Geser Cermin Maksimum: gunakan Delta(1/lambda) ≈ 1 / (2·d_max). pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Delta(1/lambda) ≈ 1 / (2·d_max).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Khusus sumber pita sempit stabil untuk Resolusi Spektral FTIR dari Jarak Geser Cermin Maksimum.</p>
  <h4>Keterkaitan</h4><p>Subbab 14.D: Bekal analisis rongga multi-pantul (Resolusi Spektral FTIR dari Jarak Geser Cermin Maksimum).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Resolusi Spektral FTIR dari Jarak Geser Cermin Maksimum: mengabaikan fasa pantul 180 derajat.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Revolusi Interferometri Modern</h3></summary>
  <p><strong>Catatan:</strong> Menutup bahasan spektrum transformasi Fourier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan ide klasik Michelson dengan instrumen laboratorium kimia modern.</p>
  <h4>Poin bahasan</h4><p>Setiap lab kimia analitik modern kini memakai varian Michelson untuk identifikasi gugus fungsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Michelson → FTIR modern.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hubungkan pola denyut natrium (Subbab A) dengan ide dekomposisi spektrum FFT.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 14.E — Ringkasan Revolusi Interferometri Modern: gunakan Michelson → FTIR modern. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Michelson → FTIR modern.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa polarisasi eliptis Buku 37 untuk Ringkasan Revolusi Interferometri Modern.</p>
  <h4>Keterkaitan</h4><p>Subbab 14.E: Menghubungkan teori dengan uji meja (Ringkasan Revolusi Interferometri Modern).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Revolusi Interferometri Modern: menjumlah intensitas alih-alih amplitudo.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Merancang Praktikum Interferensi Meja Optik</h2></summary>
<p><strong>Catatan:</strong> Menyajikan panduan penyetelan alat yang bebas frustrasi di laboratorium fisika dasar.</p>
  <details>
  <summary><h3>A. Penyetelan Cepat Celah Ganda Young dengan Laser</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pola terang tajam muncul tepat di tengah layar dalam 5 menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan urutan penyelarasan laser → celah → layar tegak lurus.</p>
  <h4>Poin bahasan</h4><p>Jaga sumbu laser mendatar; ukur jarak L dengan pita ukur; pastikan layar tegak lurus berkas.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan sudut memicu frinji miring.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Arahkan laser ke tengah celah ganda. 2. Periksa jarak antar-beberapa frinji (ambil rata-rata 10 frinji untuk menekan galat ukur).</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 15.A — Penyetelan Cepat Celah Ganda Young dengan Laser: gunakan Kesalahan sudut memicu frinji miring. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Kesalahan sudut memicu frinji miring.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek kuantum foton tunggal untuk Penyetelan Cepat Celah Ganda Young dengan Laser.</p>
  <h4>Keterkaitan</h4><p>Subbab 15.A: Menyatukan notasi optik gelombang (Penyetelan Cepat Celah Ganda Young dengan Laser).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Penyetelan Cepat Celah Ganda Young dengan Laser: mengukur satu frinji tanpa rata-rata.</p>
  </details>
  <details>
  <summary><h3>B. Langkah Penyetelan Cermin Michelson dari Nol</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kebingungan saat mencari cincin Haidinger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan metode tumpang-tindih dua titik laser pada layar.</p>
  <h4>Poin bahasan</h4><p>Geser sekrup mikrometer kemiringan cermin hingga kedua titik terang menyatu sempurna, lalu tambah lensa pelebar berkas.</p>
  <h4>Definisi &amp; notasi</h4><p>Lensa divergen memperluas berkas menjadi cincin.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lepas lensa pelebar sementara. 2. Satukan dua titik pantul di layar. 3. Pasang kembali lensa untuk menampilkan cincin konsentris.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 15.B — Langkah Penyetelan Cermin Michelson dari Nol: gunakan Lensa divergen memperluas berkas menjadi cincin. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Lensa divergen memperluas berkas menjadi cincin.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan dispersi material tinggi untuk Langkah Penyetelan Cermin Michelson dari Nol.</p>
  <h4>Keterkaitan</h4><p>Subbab 15.B: Menyambung materi beda fasa sebelumnya (Langkah Penyetelan Cermin Michelson dari Nol).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Langkah Penyetelan Cermin Michelson dari Nol: salah satuan nanometer ke mikrometer.</p>
  </details>
  <details>
  <summary><h3>C. Keselamatan Laser Kelas Rendah di Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan aturan keamanan mata saat bekerja dengan laser He-Ne atau dioda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan daftar periksa proteksi pantulan tak terduga.</p>
  <h4>Poin bahasan</h4><p>Jangan menatap berkas langsung; lepas jam tangan/cincin reflektif; atur ketinggian laser jauh di bawah tinggi mata duduk.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas aman laser edukasi ≤ 1 mW (Kelas 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Letakkan beam block di belakang layar atau ujung lengan terbuka. 2. Jangan mengarahkan berkas ke pintu masuk lab.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 15.C — Keselamatan Laser Kelas Rendah di Laboratorium: gunakan Batas aman laser edukasi ≤ 1 mW (Kelas 2). pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Batas aman laser edukasi ≤ 1 mW (Kelas 2).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian laser pulsa ultrasingkat untuk Keselamatan Laser Kelas Rendah di Laboratorium.</p>
  <h4>Keterkaitan</h4><p>Subbab 15.C: Mempermudah studi kasus metrologi (Keselamatan Laser Kelas Rendah di Laboratorium).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Keselamatan Laser Kelas Rendah di Laboratorium: lupa faktor dua jalur bolak-balik.</p>
  </details>
  <details>
  <summary><h3>D. Mengolah Data Pengukuran Frinji dan Ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai lambda rata-rata beserta ketidakpastian dari regresi linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi galat baca dengan mengukur rentang 10–20 frinji sekaligus.</p>
  <h4>Poin bahasan</h4><p>Grafik y_m vs m memiliki kemiringan lambda·L/d; hitung ketidakpastian gabungan dari delta d dan delta L.</p>
  <h4>Definisi &amp; notasi</h4><p>u(lambda) dari gradien regresi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat posisi minimal 10 orde frinji. 2. Hitung kemiringan garis lurus terbaik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 15.D — Mengolah Data Pengukuran Frinji dan Ketidakpastian: gunakan u(lambda) dari gradien regresi. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: u(lambda) dari gradien regresi.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk amplitudo skalar sejajar untuk Mengolah Data Pengukuran Frinji dan Ketidakpastian.</p>
  <h4>Keterkaitan</h4><p>Subbab 15.D: Melengkapi peta pembagian amplitudo (Mengolah Data Pengukuran Frinji dan Ketidakpastian).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengolah Data Pengukuran Frinji dan Ketidakpastian: mencampur polarisasi ortogonal.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Troubleshooting Pola Kabur</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis tiga penyebab klasik pola interferensi tidak muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa koherensi, getaran, dan keseimbangan intensitas kedua lengan.</p>
  <h4>Poin bahasan</h4><p>Lengan terlalu timpang jaraknya; getaran meja; polarisasi tak sejajar; sumber tak koheren.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek 4 titik kegagalan cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji satu lengan bergantian untuk memastikan berkas sampai ke layar. 2. Samakan jarak kasar kedua lengan dengan penggaris.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 15.E — Ringkasan Troubleshooting Pola Kabur: gunakan Cek 4 titik kegagalan cepat. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Cek 4 titik kegagalan cepat.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Di luar analisis elemen hingga optik untuk Ringkasan Troubleshooting Pola Kabur.</p>
  <h4>Keterkaitan</h4><p>Subbab 15.E: Menutup rangkaian analisis lintasan (Ringkasan Troubleshooting Pola Kabur).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Troubleshooting Pola Kabur: mengabaikan fasa pantul 180 derajat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Perhitungan Terpadu Interferensi</h2></summary>
<p><strong>Catatan:</strong> Menyelesaikan tiga persoalan numerik menyeluruh dari Young, lapisan tipis, hingga Fabry–Perot.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Mengukur Ketebalan Rambut / Mika dengan Young</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pergeseran frinji untuk mengukur objek transparan sangat tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tebal mika dari Delta m = 12 frinji pada lambda = 550 nm dan n = 1,55.</p>
  <h4>Poin bahasan</h4><p>t = 12 × 550 nm / 0,55 = 12.000 nm = 12,0 um.</p>
  <h4>Definisi &amp; notasi</h4><p>t = Delta m·lambda / (n - 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat jumlah frinji bergeser. 2. Bagi dengan (n - 1) lalu kalikan lambda.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 16.A — Studi Kasus 1: Mengukur Ketebalan Rambut / Mika dengan Young: gunakan t = Delta m·lambda / (n - 1). pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: t = Delta m·lambda / (n - 1).). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Khusus sumber pita sempit stabil untuk Studi Kasus 1: Mengukur Ketebalan Rambut / Mika dengan Young.</p>
  <h4>Keterkaitan</h4><p>Subbab 16.A: Terkait langsung dengan kontras frinji (Studi Kasus 1: Mengukur Ketebalan Rambut / Mika dengan Young).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Studi Kasus 1: Mengukur Ketebalan Rambut / Mika dengan Young: tertukar orde terang dengan gelap.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Menentukan Dua Panjang Gelombang dari Cincin Newton</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis lensa R = 1,5 m yang disinari cahaya natrium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jari-jari cincin gelap ke-10 dan ke-20.</p>
  <h4>Poin bahasan</h4><p>r_10 = sqrt(10 × 589×10^-9 × 1,5) = 2,97 mm; r_20 = 4,20 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio r_20 / r_10 = sqrt(2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan m, lambda, dan R. 2. Verifikasi bahwa D_m^2 sebanding lurus dengan m.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 16.B — Studi Kasus 2: Menentukan Dua Panjang Gelombang dari Cincin Newton: gunakan Rasio r_20 / r_10 = sqrt(2). pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Rasio r_20 / r_10 = sqrt(2).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa polarisasi eliptis Buku 37 untuk Studi Kasus 2: Menentukan Dua Panjang Gelombang dari Cincin Newton.</p>
  <h4>Keterkaitan</h4><p>Subbab 16.B: Prasyarat pembacaan resolusi spektral (Studi Kasus 2: Menentukan Dua Panjang Gelombang dari Cincin Newton).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Studi Kasus 2: Menentukan Dua Panjang Gelombang dari Cincin Newton: mengukur satu frinji tanpa rata-rata.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Merancang Etalon Fabry–Perot untuk Pemisah Doublet</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jarak d dan reflektansi R agar doublet natrium (589,0 &amp; 589,6 nm) terpisah bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung FSR lebih dari 0,6 nm dan finesse cukup tinggi.</p>
  <h4>Poin bahasan</h4><p>FSR_lambda = lambda^2/(2d) → d ≤ 0,29 mm untuk menghindari tumpang tindih orde; pilih R = 0,90 (ℱ ≈ 30) memberi FWHM = 0,02 nm.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan jauh melampaui FWHM.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih d sehingga FSR lebih besar dari Delta lambda. 2. Pilih R agar FWHM kurang dari Delta lambda / 5.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 16.C — Studi Kasus 3: Merancang Etalon Fabry–Perot untuk Pemisah Doublet: gunakan Pemisahan jauh melampaui FWHM. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Pemisahan jauh melampaui FWHM.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Asumsi cermin bebas serapan penuh untuk Studi Kasus 3: Merancang Etalon Fabry–Perot untuk Pemisah Doublet.</p>
  <h4>Keterkaitan</h4><p>Subbab 16.C: Menyatukan notasi optik gelombang (Studi Kasus 3: Merancang Etalon Fabry–Perot untuk Pemisah Doublet).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Studi Kasus 3: Merancang Etalon Fabry–Perot untuk Pemisah Doublet: salah satuan nanometer ke mikrometer.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Menentukan Perpindahan Cermin Michelson</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gerak mikroskopis pemuaian batang logam dengan pelacak frinji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi 85 frinji laser 632,8 nm menjadi pemuaian dalam mikrometer.</p>
  <h4>Poin bahasan</h4><p>Delta L = 85 × 316,4 nm = 26,9 um.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta L = N·lambda / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kalikan jumlah frinji dengan setengah panjang gelombang laser. 2. Nyatakan hasil dalam um.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 16.D — Studi Kasus 4: Menentukan Perpindahan Cermin Michelson: gunakan Delta L = N·lambda / 2. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Delta L = N·lambda / 2.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemandu gelombang non-linier untuk Studi Kasus 4: Menentukan Perpindahan Cermin Michelson.</p>
  <h4>Keterkaitan</h4><p>Subbab 16.D: Menyambung materi beda fasa sebelumnya (Studi Kasus 4: Menentukan Perpindahan Cermin Michelson).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Studi Kasus 4: Menentukan Perpindahan Cermin Michelson: lupa faktor dua jalur bolak-balik.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Strategi Cepat Memilih Rumus</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan peta 1 halaman membedakan semua rumus beda lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah tertukar antara d·sin(theta), 2·n·d, dan 2·d·cos(theta).</p>
  <h4>Poin bahasan</h4><p>Young (d·sin theta); Film tipis &amp; FP (2nd cos theta); Michelson (2·Delta d); Newton (r^2/(2R)).</p>
  <h4>Definisi &amp; notasi</h4><p>Empat rumus inti.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi tipe instrumen (pembagian muka gelombang vs amplitudo). 2. Cek pergeseran fasa pantul π.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 16.E — Ringkasan Strategi Cepat Memilih Rumus: gunakan Empat rumus inti. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Empat rumus inti.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek kuantum foton tunggal untuk Ringkasan Strategi Cepat Memilih Rumus.</p>
  <h4>Keterkaitan</h4><p>Subbab 16.E: Mempermudah studi kasus metrologi (Ringkasan Strategi Cepat Memilih Rumus).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Strategi Cepat Memilih Rumus: mencampur polarisasi ortogonal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Batas Model Klasik dan Jembatan ke Interferensi Kuantum</h2></summary>
<p><strong>Catatan:</strong> Menutup cakupan klasik sambil membuka rasa ingin tahu ke fisika kuantum.</p>
  <details>
  <summary><h3>A. Percobaan Celah Ganda dengan Foton Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menyebutkan fakta bahwa pola frinji Young tetap terbentuk bahkan saat satu foton dikirim tiap kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gambaran gelombang klasik dari amplitudo probabilitas kuantum.</p>
  <h4>Poin bahasan</h4><p>Setiap foton mendarat sebagai satu titik diskret, namun ribuan titik membentuk pola interferensi klasik yang persis sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukan cakupan penuh buku ini.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat bahwa matematika penjumlahan amplitudo tetap serupa meski tafsir fisiknya berubah ke probabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 17.A — Percobaan Celah Ganda dengan Foton Tunggal: gunakan Bukan cakupan penuh buku ini. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Bukan cakupan penuh buku ini.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk amplitudo skalar sejajar untuk Percobaan Celah Ganda dengan Foton Tunggal.</p>
  <h4>Keterkaitan</h4><p>Subbab 17.A: Mengantar transisi ke Buku 36 (Percobaan Celah Ganda dengan Foton Tunggal).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Percobaan Celah Ganda dengan Foton Tunggal: mengabaikan getaran meja laboratorium.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Mengetahui Jalur Menghapus Frinji</h3></summary>
  <p><strong>Catatan:</strong> Menyinggung prinsip komplementaritas Bohr tanpa masuk ke formalisme kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa pemasangan detektor jalur di satu celah memutus koherensi pola.</p>
  <h4>Poin bahasan</h4><p>Penjelasan lengkap dibahas pada cabang Fisika Kuantum.</p>
  <h4>Definisi &amp; notasi</h4><p>Interferensi ↔ Informasi jalur.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rujuk cabang Fisika Kuantum untuk studi kuantitatif persamaan gelombang materi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 17.B — Mengapa Mengetahui Jalur Menghapus Frinji: gunakan Interferensi ↔ Informasi jalur. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Interferensi ↔ Informasi jalur.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Di luar analisis elemen hingga optik untuk Mengapa Mengetahui Jalur Menghapus Frinji.</p>
  <h4>Keterkaitan</h4><p>Subbab 17.B: Dasar bagi kalibrasi interferometer (Mengapa Mengetahui Jalur Menghapus Frinji).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengapa Mengetahui Jalur Menghapus Frinji: tertukar orde terang dengan gelap.</p>
  </details>
  <details>
  <summary><h3>C. Interferensi Berkas Elektron dan Neutron</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa eksperimen sejenis celah ganda juga berhasil untuk partikel bermassa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan panjang gelombang de Broglie lambda = h/p dengan jarak frinji.</p>
  <h4>Poin bahasan</h4><p>Bentuk pola identik dengan rumus Young memakai lambda de Broglie.</p>
  <h4>Definisi &amp; notasi</h4><p>Analogi gelombang universal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung lambda elektron bila dipercepat V lalu masukkan ke rumus Delta y = lambda·L/d.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 17.C — Interferensi Berkas Elektron dan Neutron: gunakan Analogi gelombang universal. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Analogi gelombang universal.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada media isotropik linier untuk Interferensi Berkas Elektron dan Neutron.</p>
  <h4>Keterkaitan</h4><p>Subbab 17.C: Terkait langsung dengan kontras frinji (Interferensi Berkas Elektron dan Neutron).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Interferensi Berkas Elektron dan Neutron: mengukur satu frinji tanpa rata-rata.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Interferensi vs Difraksi dalam Praktik</h3></summary>
  <p><strong>Catatan:</strong> Menjernihkan istilah yang sebenarnya merupakan dua wajah superposisi gelombang yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan pembaca langsung masuk ke Buku 36 (Difraksi).</p>
  <h4>Poin bahasan</h4><p>Interferensi lazimnya merujuk pada penjumlahan beberapa sumber diskret; difraksi merujuk pada penjumlahan kontinu di dalam bukaan/celah.</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 35 (diskret) → Buku 36 (kontinu).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati amplop lebar yang memodulasi frinji Young sebagai efek difraksi celah tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 17.D — Perbedaan Interferensi vs Difraksi dalam Praktik: gunakan Buku 35 (diskret) → Buku 36 (kontinu). pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Buku 35 (diskret) → Buku 36 (kontinu).). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup difraksi Fresnel untuk Perbedaan Interferensi vs Difraksi dalam Praktik.</p>
  <h4>Keterkaitan</h4><p>Subbab 17.D: Prasyarat pembacaan resolusi spektral (Perbedaan Interferensi vs Difraksi dalam Praktik).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Perbedaan Interferensi vs Difraksi dalam Praktik: salah satuan nanometer ke mikrometer.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Jembatan Lintas Buku Optika Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan posisi Buku 35 bersama Buku 36 dan Buku 37.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan alur belajar utuh Optika Klasik.</p>
  <h4>Poin bahasan</h4><p>Interferensi (Buku 35) → Difraksi &amp; Kisi (Buku 36) → Polarisasi (Buku 37).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga buku inti gelombang cahaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lanjutkan ke Buku 36 setelah checklist akhir Bab 18 tuntas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 17.E — Ringkasan Jembatan Lintas Buku Optika Klasik: gunakan Tiga buku inti gelombang cahaya. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Tiga buku inti gelombang cahaya.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Khusus sumber pita sempit stabil untuk Ringkasan Jembatan Lintas Buku Optika Klasik.</p>
  <h4>Keterkaitan</h4><p>Subbab 17.E: Menyatukan notasi optik gelombang (Ringkasan Jembatan Lintas Buku Optika Klasik).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Jembatan Lintas Buku Optika Klasik: lupa faktor dua jalur bolak-balik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Daftar Periksa Akhir dan Sintesis Interferensi</h2></summary>
<p><strong>Catatan:</strong> Menutup Blueprint Buku 35 dengan checklist penguasaan menyeluruh.</p>
  <details>
  <summary><h3>A. Daftar Periksa 10 Poin Penguasaan Buku 35</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi kesiapan pembaca pada seluruh topik interferensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kemampuan menghitung dan menafsirkan sepuluh konsep inti.</p>
  <h4>Poin bahasan</h4><p>Sepuluh poin: superposisi &amp; I_max=4I_0; visibilitas; koherensi temporal &amp; spasial; Young; film tipis &amp; fasa π; anti-pantul lambda/4; cincin Newton; Michelson; persamaan Airy &amp; finesse; serta Fabry–Perot FSR.</p>
  <h4>Definisi &amp; notasi</h4><p>Target mandiri: 10/10.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kerjakan satu contoh angka untuk masing-masing poin tanpa catatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 18.A — Daftar Periksa 10 Poin Penguasaan Buku 35: gunakan Target mandiri: 10/10. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Target mandiri: 10/10.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemandu gelombang non-linier untuk Daftar Periksa 10 Poin Penguasaan Buku 35.</p>
  <h4>Keterkaitan</h4><p>Subbab 18.A: Bekal analisis rongga multi-pantul (Daftar Periksa 10 Poin Penguasaan Buku 35).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Daftar Periksa 10 Poin Penguasaan Buku 35: memakai sumber lampu pijar tak koheren.</p>
  </details>
  <details>
  <summary><h3>B. Rangkuman Tabel Rumus Utama Interferensi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh rumus pokok ke satu referensi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin konsistensi simbol dan satuan SI di seluruh buku.</p>
  <h4>Poin bahasan</h4><p>Delta y, L_c, V, d_opt, r_m, FSR, ℱ, dan Resolusi ℛ.</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan utama: Hecht (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa satuan lambda, d, dan L agar seragam dalam meter sebelum menghitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 18.B — Rangkuman Tabel Rumus Utama Interferensi: gunakan Acuan utama: Hecht (2017). pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Acuan utama: Hecht (2017).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek kuantum foton tunggal untuk Rangkuman Tabel Rumus Utama Interferensi.</p>
  <h4>Keterkaitan</h4><p>Subbab 18.B: Menghubungkan teori dengan uji meja (Rangkuman Tabel Rumus Utama Interferensi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Rangkuman Tabel Rumus Utama Interferensi: mengabaikan getaran meja laboratorium.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan ke Teknologi Modern Sehari-hari</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan jejak interferensi di layar ponsel, kacamata, serat optik, dan astronomi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan teori meja belajar dengan industri optoelektronika.</p>
  <h4>Poin bahasan</h4><p>Lapisan anti-pantul kacamata, filter DWDM internet, giroskop pesawat, OCT mata, dan deteksi gelombang gravitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dampak nyata optika klasik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi prinsip interferensi mana yang bekerja pada tiap alat modern.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 18.C — Hubungan ke Teknologi Modern Sehari-hari: gunakan Dampak nyata optika klasik. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Dampak nyata optika klasik.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan dispersi material tinggi untuk Hubungan ke Teknologi Modern Sehari-hari.</p>
  <h4>Keterkaitan</h4><p>Subbab 18.C: Mengantar transisi ke Buku 36 (Hubungan ke Teknologi Modern Sehari-hari).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Hubungan ke Teknologi Modern Sehari-hari: tertukar orde terang dengan gelap.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Transisi ke Buku 36 (Difraksi Fraunhofer)</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca memadukan celah ganda dengan amplop sinc^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan apa saja yang ditambahkan saat lebar celah a tak lagi dapat diabaikan.</p>
  <h4>Poin bahasan</h4><p>Pada Buku 36, intensitas celah ganda menjadi I = 4I_0·cos^2(beta)·(sin alpha / alpha)^2.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi interferensi + difraksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bawa konsep diagram fasor Bab 11 langsung ke pembacaan difraksi celah tunggal Buku 36.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 18.D — Strategi Transisi ke Buku 36 (Difraksi Fraunhofer): gunakan Kombinasi interferensi + difraksi. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Kombinasi interferensi + difraksi.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian laser pulsa ultrasingkat untuk Strategi Transisi ke Buku 36 (Difraksi Fraunhofer).</p>
  <h4>Keterkaitan</h4><p>Subbab 18.D: Dasar bagi kalibrasi interferometer (Strategi Transisi ke Buku 36 (Difraksi Fraunhofer)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Strategi Transisi ke Buku 36 (Difraksi Fraunhofer): mengukur satu frinji tanpa rata-rata.</p>
  </details>
  <details>
  <summary><h3>E. Penutup: Mengukur Alam dengan Cahaya</h3></summary>
  <p><strong>Catatan:</strong> Mengakhiri Buku 35 dengan apresiasi terhadap ketelitian ekstrem panjang gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup rangkaian studi interferensi klasik.</p>
  <h4>Poin bahasan</h4><p>Dengan panjang gelombang cahaya sebagai penggaris mikroskopis, interferometri memberi manusia mata setajam sub-nanometer.</p>
  <h4>Definisi &amp; notasi</h4><p>Cahaya sebagai penggaris paling presisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan prinsip interferensi untuk mengevaluasi setiap alat optik presisi di sekitar Anda.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 18.E — Penutup: Mengukur Alam dengan Cahaya: gunakan Cahaya sebagai penggaris paling presisi. pada simulasi meja optik terkalibrasi. Latihan: sebutkan variabel kontrolnya. (Kunci: Cahaya sebagai penggaris paling presisi.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk amplitudo skalar sejajar untuk Penutup: Mengukur Alam dengan Cahaya.</p>
  <h4>Keterkaitan</h4><p>Subbab 18.E: Terkait langsung dengan kontras frinji (Penutup: Mengukur Alam dengan Cahaya).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Penutup: Mengukur Alam dengan Cahaya: salah satuan nanometer ke mikrometer.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Hecht, E. (2017). <em>Optics</em> (5th ed., Global Edition). Harlow: Pearson Education Limited. ISBN 978-1-292-09693-3. Pratinjau resmi: https://api.pageplace.de/preview/DT0400.9781292096964_A28391092/preview-9781292096964_A28391092.pdf</li>
  <li>Griffiths, D. J. (2017). <em>Introduction to Electrodynamics</em> (4th ed.). Cambridge: Cambridge University Press.</li>
</ul>