<h1>Teleskop: Dari Binokuler ke Observatorium</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> Tipe teleskop: refraktor, reflektor (Newton, Cassegrain), katadioptrik (Schmidt-Cassegrain, Maksutov-Cassegrain); bukaan (<em>aperture</em>) dan daya pisah (<em>resolving power</em>); rasio fokus (<em>f-ratio</em>) dan medan pandang (<em>field of view</em>); dudukan (<em>mount</em>) alt-azimut dan khatulistiwa; panjang fokus dan lensa okuler (<em>eyepiece</em>); perbandingan binokuler versus teleskop; serta batasan atmosfer (<em>seeing</em>), optika adaptif, dan observatorium ruang angkasa. <strong>TIDAK</strong> membahas fisika sensor dan kamera digital (milik Buku 11) dan <strong>TIDAK</strong> membahas kalibrasi maupun pemrosesan data citra (milik Buku 15).</p>

<details>
<summary><h2>Bab 1: Optika Geometris &amp; Pengumpulan Cahaya</h2></summary>
<p><strong>Catatan:</strong> Hukum optika sinar, pengumpulan cahaya, panjang fokus, skala pelat, rasio fokus, dan pupil mata.</p>
<details>
<summary><h3>A. Pemantulan, Pembiasan, dan Prinsip Fermat pada Sistem Teleskop</h3></summary>
<p><strong>Catatan:</strong> Sinar paraksial pada cermin dan lensa mengikuti hukum Snellius dan prinsip Fermat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan sudut pantul, bias, dan lintasan optik pada cermin lengkung serta antarmuka kaca.</p>
<h4>Poin bahasan</h4><p>Hukum pemantulan: cermin datar dan paraboloid simetris; Hukum Snellius: sudut bias dan indeks kaca n(λ); Prinsip Fermat: lintasan ke fokus bersifat ekstrem; Aproksimasi paraksial sin θ ≈ θ mendasari persamaan lensa tipis.</p>
<h4>Definisi &amp; notasi</h4><p>Indeks bias n = c/v; sudut datang i dan bias r diukur dari normal; OPL = Σ n<sub>k</sub>·d<sub>k</sub> (mm atau m).</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan bias dan fokus paraksial:</p>
<ul>
<li>Identifikasi n<sub>1</sub>, n<sub>2</sub> pada λ serta sudut i terhadap normal.</li>
<li>Hitung r: sin r = (n<sub>1</sub>/n<sub>2</sub>)·sin i.</li>
<li>Lensa tipis: 1/f = (n − 1)·(1/R<sub>1</sub> − 1/R<sub>2</sub>), dengan tanda Cartesian.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Sinar hijau (λ = 587,6 nm) dari udara (n<sub>1</sub> = 1,000) mengenai BK7 (n<sub>2</sub> = 1,5168) pada i = 15,0°. sin r = (1,000 / 1,5168) × sin 15,0° = 0,65928 × 0,25882 = 0,17064; r = arcsin(0,17064) = 9,82°. Deviasi δ = i − r = 5,18°.</p>
<ul>
<li>Latihan meniru: Hitung sudut bias dan deviasi pada kaca flinta F2 (n = 1,6200), jika i = 15,0°.</li>
<li>Latihan mengubah: Lensa BK7 bikonveks simetris, R<sub>1</sub> = +500 mm dan R<sub>2</sub> = −500 mm; hitung f.</li>
</ul>
<h4>Batas Cakupan</h4><p>Optika geometris orde pertama dan sinar paraksial; difraksi gelombang serta aberasi orde ketiga dibahas pada Bab 2 dan 3.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Buku 9 Bab 18; dasar perhitungan bukaan teleskop pada Subbab 1.B.</p>
<h4>Kesalahan umum</h4><p>Ukur sudut dari normal, bukan bidang kaca; pertahankan tanda negatif R<sub>2</sub> pada lensa bikonveks.</p>
<p><strong>Sumber:</strong> 1) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 2–3 (§2.1–3.2). 2) Eugene Hecht (2017), <em>Optics</em>, Ed. 5, Bab 5 (§5.1–5.2).</p>
</details>
<details><summary><h3>B. Bukaan (Aperture), Luas Pengumpul, dan Perolehan Magnitudo Batas</h3></summary>
<p><strong>Catatan:</strong> Cahaya terkumpul ∝ diameter²; bukaan memperdalam batas magnitudo.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bandingkan daya kumpul dua bukaan dan estimasi bintang teredup yang terlihat.</p>
<h4>Poin bahasan</h4><p>Luas efektif A = π·(D/2)², dikurangi obstruksi sentral; Pembanding: pupil gelap d<sub>mata</sub> = 7 mm; Pogson: Δm = 5·log<sub>10</sub>(D/d<sub>mata</sub>); batas empiris langit gelap: m<sub>lim</sub> ≈ 2,0 + 5·log<sub>10</sub> D<sub>mm</sub>.</p>
<h4>Definisi &amp; notasi</h4><p>D (mm); pupil gelap d<sub>mata</sub> ≈ 7 mm (5–6 mm pada usia lanjut); batas mata m<sub>0</sub> ≈ 6,0 mag.</p>
<h4>Rumus &amp; prosedur</h4><ul>
<li>Hitung G = (D / d<sub>mata</sub>)²; sekunder d<sub>sek</sub>: koreksi luas × (1 − (d<sub>sek</sub>/D)²).</li>
<li>Δm = 2,5·log<sub>10</sub>(G) = 5·log<sub>10</sub>(D / d<sub>mata</sub>).</li>
<li>Tambahkan Δm ke m<sub>0</sub> setempat, atau gunakan m<sub>lim</sub> = 2,0 + 5·log<sub>10</sub>(D<sub>mm</sub>) pada kondisi optimal.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Newton D = 200 mm, tanpa obstruksi: G = (200 / 7)² = 28,571² = 816,3× terhadap pupil 7 mm. Sekunder 50 mm (25% diameter): luas efektif = 816,3 × (1 − 0,25²) = 816,3 × 0,9375 = 765,3×. Δm = 2,5 × log<sub>10</sub>(765,3) = 2,5 × 2,8838 = +7,21 mag; dari m<sub>0</sub> = 6,0 mag, batas ≈ 13,21 mag.</p>
<ul>
<li>Latihan meniru: Hitung daya kumpul efektif dan Δm refraktor D = 102 mm tanpa obstruksi, dibanding pupil 7 mm.</li>
<li>Latihan mengubah: Tentukan diameter bukaan minimum tanpa obstruksi untuk memperoleh +8,0 mag dibanding mata berpupil 6,5 mm.</li>
</ul>
<h4>Batas Cakupan</h4><p>Berlaku untuk bintang titik; objek diperluas mengikuti aturan pupil keluar Subbab 1.E.</p>
<h4>Keterkaitan</h4><p>Menerapkan optika Subbab 1.A; pengantar panjang fokus dan skala pelat Subbab 1.C.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 2 (§2.3). 2) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.19).</p>
</details>
<details>
<summary><h3>C. Panjang Fokus (Focal Length), Bidang Fokus, dan Skala Pelat (Plate Scale)</h3></summary>
<p><strong>Catatan:</strong> Panjang fokus menghubungkan ukuran sudut objek langit dan ukuran citranya pada bidang fokus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung skala pelat dan ukuran linier citra pada bidang fokus.</p>
<h4>Poin bahasan</h4><p>Bidang fokus primer menerima citra; f<sub>eff</sub> adalah panjang fokus efektif sistem; Skala pelat s = 206.265 / f<sub>mm</sub> dalam detik busur/mm; Ukuran sudut θ menentukan diameter linier citra pada bidang fokus; Fokus pendek memberi medan lebar; fokus panjang menghasilkan skala pelat lebih kecil.</p>
<h4>Definisi &amp; notasi</h4><p>Panjang fokus f dalam mm; skala pelat s dalam ″/mm atau ′/mm; 1 rad = 206.265″.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ukuran citra linier pada bidang fokus:</p>
<ul>
<li>Hitung s = 206.265 / f<sub>mm</sub> dalam ″/mm.</li>
<li>Ubah θ menjadi detik busur: 1′ = 60″ dan 1° = 3.600″.</li>
<li>Hitung y = θ<sub>detik busur</sub> / s = f<sub>mm</sub> × θ<sub>rad</sub> dalam mm.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Refraktor dengan f = 1.000 mm memiliki s = 206.265 / 1.000 = 206,27″/mm (atau 3,438′/mm). Bulan purnama berdiameter θ = 31′ = 1.860″ menghasilkan citra y = 1.860 / 206,265 = 9,02 mm. Jupiter berdiameter 45″ menghasilkan citra 45 / 206,265 = 0,218 mm.</p>
<ul>
<li>Latihan meniru: Hitung skala pelat dan citra Bulan (31′) pada SCT dengan f = 2.032 mm.</li>
<li>Latihan mengubah: Tentukan panjang fokus agar citra Bulan (31′) berukuran tepat 18,0 mm.</li>
</ul>
<h4>Batas Cakupan</h4><p>Ukuran citra bidang fokus, bukan sensor digital atau ukuran piksel yang diulas pada Buku 11.</p>
<h4>Keterkaitan</h4><p>Menggunakan optika paraksial Subbab 1.A dan mendasari rasio fokus pada Subbab 1.D.</p>
<p><strong>Sumber:</strong> 1) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 2 (§2.2). 2) Pierre Léna dkk. (2012), <em>Observational Astrophysics</em>, Ed. 3, Bab 5 (§5.1).</p>
</details>
<details>
<summary><h3>D. Rasio Fokus (f-ratio), Kerucut Cahaya, dan Kecepatan Optik</h3></summary>
<p><strong>Catatan:</strong> Rasio fokus mengatur iluminasi bidang fokus, bukan kecerahan visual pada pembesaran sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rasio fokus, sudut kerucut cahaya, dan perbandingan iluminasi.</p>
<h4>Poin bahasan</h4><p>Rasio fokus N = f / D; cepat f/4–f/5, sedang f/6–f/8, lambat f/10–f/15; Sudut penuh kerucut cahaya di fokus: θ<sub>konus</sub> = 2·arctan(1/(2N)); Iluminasi objek diperluas pada bidang fokus sebanding dengan 1/N²; Pada pembesaran sama, f-ratio tidak mengubah kecerahan visual objek diperluas.</p>
<h4>Definisi &amp; notasi</h4><p>Rasio fokus N = f/D, ditulis f/N; sudut kerucut dalam derajat; iluminasi E ∝ (D/f)² = 1/N².</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan sistem optik berdasarkan rasio fokus:</p>
<ul>
<li>Hitung N = f / D tiap teleskop dengan satuan panjang sama.</li>
<li>Untuk objek diperluas, hitung rasio waktu paparan t<sub>2</sub> / t<sub>1</sub> = (N<sub>2</sub> / N<sub>1</sub>)².</li>
<li>Untuk pengamatan visual, periksa apakah okuler menghasilkan pupil keluar sama.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Teleskop A (D = 150 mm, f = 750 mm) memiliki N<sub>A</sub> = 750 / 150 = 5 (f/5). Teleskop B (D = 150 mm, f = 1.500 mm) memiliki N<sub>B</sub> = 1.500 / 150 = 10 (f/10). Pada bidang fokus, Nebula Orion di A lebih terang (10 / 5)² = 4,0× daripada di B. Sudut kerucut A = 2·arctan(1/10) = 11,42°; B = 5,72°.</p>
<ul>
<li>Latihan meniru: Bandingkan iluminasi bidang fokus teleskop f/4 dan f/6,3 dengan bukaan sama.</li>
<li>Latihan mengubah: Reflektor D = 254 mm dan f = 1.200 mm; tentukan N serta kecepatannya dibanding f/10.</li>
</ul>
<h4>Batas Cakupan</h4><p>Tidak membahas waktu eksposur kamera digital atau derau baca sensor, yang diulas pada Buku 11.</p>
<h4>Keterkaitan</h4><p>Menerapkan panjang fokus Subbab 1.C dan mengantar pupil keluar pada Subbab 1.E.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 2 (§2.3) &amp; Bab 17 (§17.3). 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 5.</p>
</details>
<details>
<summary><h3>E. Stop Bukaan, Pupil Masuk, Pupil Keluar (Exit Pupil), dan Batas Mata</h3></summary>
<p><strong>Catatan:</strong> Pupil keluar menentukan kecerahan visual dan pembesaran minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung pupil keluar dan cahaya terbuang saat pupil melebihi pupil mata.</p>
<h4>Poin bahasan</h4><p>Stop bukaan membatasi berkas; pupil masuk/keluar ialah citra stop oleh optik; Pupil keluar: p = D / M atau p = f<sub>okuler</sub> / N; Jika p &gt; d<sub>mata</sub>, iris memotong berkas dan mengurangi cahaya; Kecerahan permukaan maksimum saat p = d<sub>mata</sub>; tak melampaui penglihatan tanpa alat.</p>
<h4>Definisi &amp; notasi</h4><p>p: pupil keluar (mm); M = f<sub>obj</sub> / f<sub>okuler</sub>; pupil mata gelap d<sub>mata</sub> ≈ 7 mm (sekitar 5 mm pada usia &gt; 50 tahun).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung pupil keluar dan efisiensi transmisi:</p>
<ul>
<li>M = f<sub>objektif</sub> / f<sub>okuler</sub>.</li>
<li>p = D / M atau p = f<sub>okuler</sub> / N.</li>
<li>Jika p &gt; d<sub>mata</sub>: D<sub>eff</sub> = d<sub>mata</sub> × M; cahaya hilang = 1 − (d<sub>mata</sub> / p)².</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Reflektor D = 200 mm, f = 1.200 mm (f/6), okuler f<sub>e</sub> = 24 mm: M = 1.200 / 24 = 50×, p = 24 / 6 = 4,0 mm; berkas masuk seluruhnya ke pupil 7 mm. Dengan f<sub>e</sub> = 50 mm: M = 24×, p = 50 / 6 = 8,33 mm. Untuk mata 7 mm: D<sub>eff</sub> = 7 × 24 = 168 mm; cahaya terbuang = 1 − (7 / 8,333)² = 1 − 0,7056 = 29,4%.</p>
<ul>
<li>Latihan meniru: Hitung pupil keluar dan cahaya terbuang pada SCT f/10 (D = 203 mm), okuler 55 mm, pupil mata 5 mm.</li>
<li>Latihan mengubah: Tentukan okuler terpanjang yang memanfaatkan seluruh bukaan teleskop f/4,5 untuk pupil mata 6,5 mm.</li>
</ul>
<h4>Batas Cakupan</h4><p>Eye relief dan medan semu (AFOV) dibahas pada Bab 9.</p>
<h4>Keterkaitan</h4><p>Mengaitkan rasio fokus Subbab 1.D dengan batas difraksi gelombang Bab 2.</p>
<p><strong>Sumber:</strong> 1) Warren J. Smith (2008), <em>Modern Optical Engineering</em>, Ed. 4, Bab 9 (§9.1–9.3). 2) Paul R. Yoder Jr. &amp; Daniel Vukobratovich (2011), <em>Field Guide to Binoculars and Scopes</em>, hlm. 3–10.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Difraksi, Daya Pisah, dan Kontras Optik</h2></summary>
<p><strong>Catatan:</strong> Bukaan teleskop membatasi ketajaman melalui difraksi. Bab ini membahas pola Airy, daya pisah, obstruksi, MTF, dan kualitas optik.</p>
<details>
<summary><h3>A. Difraksi Fraunhofer pada Bukaan Lingkaran dan Cakram Airy</h3></summary>
<p><strong>Catatan:</strong> Ukuran cakram Airy dari citra titik pada sistem bebas aberasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung jari-jari cakram Airy dan distribusi energi cincin difraksi.</p>
<h4>Poin bahasan</h4><p>Difraksi Fraunhofer terjadi saat cahaya melewati bukaan melingkar berdiameter D; Gelap pertama fungsi Bessel J<sub>1</sub>(x) berada pada θ<sub>Airy</sub> = 1,22·λ / D rad; Jari-jari linier bidang fokus: ρ = 1,22·λ·N; Cakram pusat memuat 83,8% energi; cincin terang pertama 7,2%.</p>
<h4>Definisi &amp; notasi</h4><p>λ: panjang gelombang; D: diameter bukaan; θ<sub>Airy</sub>: jari-jari sudut; ρ: jari-jari linier. Standar visual λ = 550 nm = 0,55 μm.</p>
<h4>Rumus &amp; prosedur</h4><ul>
<li>Samakan satuan λ dan D dalam meter, lalu hitung θ<sub>Airy</sub> = 1,22·(λ / D) × 206.265 detik busur.</li>
<li>Jari-jari bidang fokus: ρ = 1,22 × λ<sub>μm</sub> × N mikrometer.</li>
<li>Kalikan jari-jari dengan dua untuk diameter cakram terang pusat.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Refraktor D = 100 mm (0,10 m), f/10 (f = 1.000 mm), λ = 550 nm (5,5×10<sup>−7</sup> m): θ<sub>Airy</sub> = 1,22 × (5,5×10<sup>−7</sup> / 0,10) × 206.265 = 6,71×10<sup>−6</sup> × 206.265 = 1,384″ (diameter 2,77″). Jari-jari linier ρ = 1,22 × 0,55 × 10 = 6,71 μm (diameter 13,42 μm).</p>
<ul>
<li>Latihan meniru: Hitung jari-jari sudut dan linier cakram Airy teleskop D = 250 mm f/5 pada λ = 550 nm.</li>
<li>Latihan mengubah: Bandingkan jari-jari sudut cakram Airy teleskop D = 150 mm pada cahaya biru (450 nm) dan merah (650 nm).</li>
</ul>
<h4>Batas Cakupan</h4><p>Bukaan lingkaran penuh saja; penghalangan sekunder dibahas pada Subbab 2.C.</p>
<h4>Keterkaitan</h4><p>Menghubungkan optika geometris Bab 1 dengan daya pisah bintang ganda pada Subbab 2.B.</p>
<p><strong>Sumber:</strong> 1) Eugene Hecht (2017), <em>Optics</em>, Ed. 5, Bab 10 (§10.2.5). 2) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 10 (§10.1–10.2).</p>
</details>
<details>
<summary><h3>B. Kriteria Rayleigh, Batas Dawes, dan Batas Sparrow untuk Bintang Ganda</h3></summary>
<p><strong>Catatan:</strong> Tiga kriteria pemisahan sumber titik berdekatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung batas Rayleigh, Dawes, dan Sparrow bagi bintang ganda.</p>
<h4>Poin bahasan</h4><p>Rayleigh: θ<sub>R</sub> = 1,22·λ/D ≈ 138/D<sub>mm</sub> detik busur pada 550 nm; pusat Airy satu bintang berimpit dengan gelap pertama pasangannya; Dawes empiris: θ<sub>D</sub> = 116/D<sub>mm</sub> detik busur; celah redup 5% untuk bintang setara; Sparrow teoretis: θ<sub>S</sub> = 0,95·λ/D ≈ 107/D<sub>mm</sub>; batas hilangnya cekungan intensitas; Jika Δm besar, bintang redup dapat tenggelam dalam cincin difraksi bintang terang.</p>
<h4>Definisi &amp; notasi</h4><p>θ<sub>R</sub>, θ<sub>D</sub>, θ<sub>S</sub>: batas Rayleigh, Dawes, Sparrow (detik busur); D<sub>mm</sub>: diameter bukaan (mm).</p>
<h4>Rumus &amp; prosedur</h4><ul>
<li>Pada 550 nm, hitung θ<sub>R</sub> = 138 / D<sub>mm</sub> dan θ<sub>D</sub> = 116 / D<sub>mm</sub>.</li>
<li>Bandingkan separasi pasangan dengan θ<sub>D</sub> dan θ<sub>R</sub>.</li>
<li>Untuk Δm &gt; 2 mag, pemisahan praktis memerlukan bukaan lebih besar daripada prediksi Dawes.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Teleskop D = 150 mm: θ<sub>R</sub> = 138 / 150 = 0,92″ dan θ<sub>D</sub> = 116 / 150 = 0,77″. Epsilon Bootis (Izar), separasi 2,8″ (Δm ≈ 2,4 mag), mudah dipisahkan. Pasangan setara dengan separasi 0,80″ tampak memanjang (<em>notched</em>) dekat batas Dawes.</p>
<ul>
<li>Latihan meniru: Hitung θ<sub>R</sub>, θ<sub>D</sub>, dan θ<sub>S</sub> untuk refraktor D = 80 mm.</li>
<li>Latihan mengubah: Tentukan diameter bukaan minimum menurut Rayleigh untuk separasi bintang ganda 0,55″.</li>
</ul>
<h4>Batas Cakupan</h4><p>Asumsi atmosfer sempurna tanpa seeing; turbulensi atmosfer dibahas di Bab 14.</p>
<h4>Keterkaitan</h4><p>Berangkat dari cakram Airy Subbab 2.A; berlanjut ke obstruksi sentral Subbab 2.C.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 17 (§17.2). 2) Jean Texereau (1984), <em>How to Make a Telescope</em>, Ed. 2, Bab I (§I-4).</p>
</details>
<details>
<summary><h3>C. Efek Obstruksi Sentral pada Distribusi Energi dan Kontras</h3></summary>
<p><strong>Catatan:</strong> Cermin sekunder menggeser energi dari cakram pusat ke cincin difraksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung obstruksi dan diameter pengumpul efektif, serta menilai dampaknya pada kontras planet.</p>
<h4>Poin bahasan</h4><p>Rasio obstruksi linier ε = d<sub>sek</sub> / D; fraksi luas terhalang ε²; Obstruksi menyempitkan cakram Airy dan menguatkan cincin terang pertama; Untuk detail berkontras rendah, diameter kontras efektif diperkirakan D<sub>kontras</sub> ≈ D − d<sub>sek</sub>; Dampak obstruksi 20% pada Newton planet berbeda dari 35% pada SCT.</p>
<h4>Definisi &amp; notasi</h4><p>D dan d<sub>sek</sub>: diameter bukaan dan penghalang sentral; ε = d<sub>sek</sub>/D; E<sub>0</sub>: fraksi energi cakram pusat.</p>
<h4>Rumus &amp; prosedur</h4><ul>
<li>Hitung ε = d<sub>sek</sub> / D dan luas terhalang 100·ε² persen.</li>
<li>Diameter pengumpul setara: D<sub>eff</sub> = D·√(1 − ε²).</li>
<li>Perkirakan kontras detail planet halus: D<sub>kontras</sub> ≈ D − d<sub>sek</sub>.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Schmidt-Cassegrain D = 200 mm, d<sub>sek</sub> = 66 mm: ε = 66 / 200 = 0,33 (33%), luas terhalang 0,33² = 10,89%. D<sub>eff</sub> = 200 × √(1 − 0,1089) = 188,8 mm. Energi cakram pusat turun dari 83,8% menjadi sekitar 66%; cincin pertama naik dari 7,2% menjadi sekitar 15%. Untuk kontras rendah, setara refraktor tanpa obstruksi sekitar 200 − 66 = 134 mm.</p>
<ul>
<li>Latihan meniru: Hitung ε, luas terhalang, dan D<sub>eff</sub> untuk Newton D = 250 mm dengan sekunder 50 mm.</li>
<li>Latihan mengubah: Berapa diameter maksimum sekunder teleskop D = 300 mm agar obstruksi linier tetap ≤ 20%?</li>
</ul>
<h4>Batas Cakupan</h4><p>Difraksi penyangga cermin sekunder (<em>spider vanes</em>) tidak dibahas terpisah.</p>
<h4>Keterkaitan</h4><p>Melanjutkan distribusi energi Airy Subbab 2.A dan mendasari kurva MTF Subbab 2.D.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 17 (§17.3–17.4). 2) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 10 (§10.3).</p>
</details>
<details>
<summary><h3>D. Fungsi Transfer Modulasi (MTF) dan Fungsi Transfer Optik (OTF)</h3></summary>
<p><strong>Catatan:</strong> Kemampuan teleskop mempertahankan kontras pada berbagai frekuensi spasial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung frekuensi potong dan membandingkan transfer kontras sistem terobstruksi dan tanpa obstruksi.</p>
<h4>Poin bahasan</h4><p>Modulasi kontras M = (I<sub>max</sub> − I<sub>min</sub>) / (I<sub>max</sub> + I<sub>min</sub>); MTF adalah rasio kontras citra terhadap objek pada frekuensi spasial tertentu; Frekuensi potong fokus ν<sub>c</sub> = 1 / (λ·N) siklus/mm; frekuensi sudut ν<sub>ang</sub> = D / λ siklus/rad; Obstruksi sentral atau aberasi sferis menurunkan MTF frekuensi menengah.</p>
<h4>Definisi &amp; notasi</h4><p>M: modulasi 0–1; ν: frekuensi spasial dalam siklus/mm atau siklus/detik busur; ν<sub>c</sub> = 1 / (λ·N).</p>
<h4>Rumus &amp; prosedur</h4><ul>
<li>Frekuensi potong bidang fokus: ν<sub>c</sub> = 1 / (λ<sub>mm</sub> × N).</li>
<li>Normalisasikan frekuensi target: s<sub>norm</sub> = ν / ν<sub>c</sub> (0 hingga 1).</li>
<li>Bandingkan MTF bukaan ideal pada ε = 0 dan ε &gt; 0 di sekitar s<sub>norm</sub> = 0,2–0,4.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Teleskop f/8 (N = 8) pada λ = 550 nm (0,00055 mm): ν<sub>c</sub> = 1 / (0,00055 × 8) = 227,3 siklus/mm. Garis sabuk Jupiter berjarak 0,011 mm: ν = 1 / 0,011 = 90,9 siklus/mm; s<sub>norm</sub> = 90,9 / 227,3 = 0,40. Pada nilai itu, MTF tanpa obstruksi sekitar 0,50; obstruksi 33% menurunkannya menjadi sekitar 0,34.</p>
<ul>
<li>Latihan meniru: Hitung frekuensi potong ν<sub>c</sub> teleskop f/5 dan f/12 pada λ = 550 nm.</li>
<li>Latihan mengubah: Hitung frekuensi potong sudut dalam siklus/detik busur untuk D = 200 mm pada λ = 550 nm.</li>
</ul>
<h4>Batas Cakupan</h4><p>MTF sensor digital dan efek pikselisasi dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Memformalkan efek kontras Subbab 2.C dan terkait dengan kriteria Strehl Subbab 2.E.</p>
<p><strong>Sumber:</strong> 1) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 11 (§11.1–11.2). 2) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 17 (§17.4).</p>
</details>
<details>
<summary><h3>E. Kriteria Strehl, Batas Difraksi Seperempat Gelombang (λ/4), dan Nilai RMS</h3></summary>
<p><strong>Catatan:</strong> Mutu muka gelombang dinilai lewat rasio Strehl dan simpangan RMS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonversi kesalahan muka gelombang RMS menjadi Strehl dan membedakan spesifikasi P-V dan RMS.</p>
<h4>Poin bahasan</h4><p>P-V (<em>Peak-to-Valley</em>) mengukur rentang ekstrem; RMS adalah akar kuadrat rata-rata σ<sub>rms</sub>; Kriteria Rayleigh λ/4 P-V bersesuaian dengan sekitar λ/14 RMS untuk aberasi sferis orde rendah; Rasio Strehl: S = I<sub>puncak,nyata</sub> / I<sub>puncak,ideal</sub>; Aproksimasi Maréchal: S ≈ exp[−(2π·σ<sub>rms</sub> / λ)²] untuk σ<sub>rms</sub> &lt; λ/6.</p>
<h4>Definisi &amp; notasi</h4><p>σ<sub>rms</sub>: kesalahan muka gelombang dalam fraksi λ; S berkisar 0–1. Batas difraksi umumnya S ≥ 0,80.</p>
<h4>Rumus &amp; prosedur</h4><ul>
<li>Pastikan σ<sub>rms</sub> mengukur muka gelombang; deviasi permukaan cermin menghasilkan setengah deviasi lintasan pantul.</li>
<li>Varians fase: σ<sub>φ</sub>² = (2π · σ<sub>rms</sub> / λ)².</li>
<li>Rasio Strehl: S ≈ exp(−σ<sub>φ</sub>²).</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Cermin primer memiliki deviasi permukaan RMS λ/28 pada λ = 550 nm. Pemantulan menggandakan kesalahan lintasan, sehingga σ<sub>rms</sub> = 2 × (λ/28) = λ/14 = 0,07143λ. Maka σ<sub>φ</sub>² = (2π × 0,07143)² = (0,4488)² = 0,2014 rad² dan S ≈ exp(−0,2014) = 0,818 (81,8%), memenuhi batas difraksi S ≥ 0,80.</p>
<ul>
<li>Latihan meniru: Hitung rasio Strehl refraktor dengan kesalahan muka gelombang σ<sub>rms</sub> = λ/20.</li>
<li>Latihan mengubah: Tentukan kesalahan muka gelombang RMS maksimum dalam fraksi λ untuk mencapai Strehl S = 0,90.</li>
</ul>
<h4>Batas Cakupan</h4><p>Interferometri laboratorium tidak dirinci; uji Foucault dan bintang dibahas pada Bab 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 sebelum aberasi geometris pada Bab 3.</p>
<p><strong>Sumber:</strong> 1) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 10 (§10.4). 2) Warren J. Smith (2008), <em>Modern Optical Engineering</em>, Ed. 4, Bab 11 (§11.4).</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Teori Aberasi pada Instrumen Astronomi</h2></summary>
<p><strong>Catatan:</strong> Lima aberasi monokromatik Seidel dan aberasi kromatik pada lensa nyata.</p>
<details>
<summary><h3>A. Aberasi Sferis Longitudinal dan Transversal pada Cermin dan Lensa</h3></summary>
<p><strong>Catatan:</strong> Sinar tepi dan paraksial pada cermin sferis atau lensa tunggal berfokus berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung OPD cermin sferis terhadap paraboloid serta batas f-ratio aman.</p>
<h4>Poin bahasan</h4><p>LSA: pergeseran fokus aksial; TSA: penyimpangan sinar di bidang citra; Lingkaran kebingungan terkecil menyeimbangkan fokus tepi dan paraksial; Kesalahan muka gelombang P-V cermin sferis terhadap paraboloid di fokus terbaik: W<sub>PV</sub> = D / (2048·N³); Cermin sferis kecil f/8–f/10 dapat memenuhi λ/4.</p>
<h4>Definisi &amp; notasi</h4><p>D = diameter bukaan (mm), N = f/D, W<sub>PV</sub> = kesalahan muka gelombang; λ/4 pada 550 nm = 137,5 nm.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji cermin sferis tanpa parabolisasi:</p>
<ul>
<li>Hitung fokus terbaik: W<sub>PV</sub> = D<sub>mm</sub> / (2048 × N³).</li>
<li>Kalikan W<sub>PV</sub> dengan 10<sup>6</sup> untuk nm; bagi 550 nm untuk fraksi panjang gelombang.</li>
<li>Bandingkan dengan ambang difraksi 0,25λ atau λ/4.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Cermin sferis D = 114 mm, f = 900 mm: N = 900 / 114 = 7,895. Fokus terbaik: W<sub>PV</sub> = 114 / (2048 × 7,895³) = 114 / (2048 × 492,1) = 114 / 1.007.821 = 0,0001131 mm = 113,1 nm. Pada λ = 550 nm, W<sub>PV</sub> = 113,1 / 550 = 0,206λ ≈ λ/4,9; memenuhi λ/4. Jika f = 450 mm (N = 3,95), kesalahan naik 8× menjadi 1,64λ.</p>
<ul>
<li>Latihan meniru: Uji cermin sferis D = 150 mm, f = 1.200 mm (f/8) terhadap λ/4 pada 550 nm.</li>
<li>Latihan mengubah: Tentukan N minimum agar cermin D = 200 mm memenuhi W<sub>PV</sub> ≤ 137,5 nm.</li>
</ul>
<h4>Batas Cakupan</h4><p>Aberasi sferis aksial; parabolisasi dan pelat Schmidt di Bab 6 dan 8.</p>
<h4>Keterkaitan</h4><p>Menerapkan kriteria λ/4 dari Subbab 2.E; pengantar koma di Subbab 3.B.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 3 (§3.2) &amp; Bab 4 (§4.2). 2) Warren J. Smith (2008), <em>Modern Optical Engineering</em>, Ed. 4, Bab 5 (§5.2).</p>
</details>
<details>
<summary><h3>B. Koma (Coma) di Luar Sumbu dan Lebar Bidang Bebas Koma</h3></summary>
<p><strong>Catatan:</strong> Koma membentuk bintang seperti komet di tepi medan paraboloid akibat perbedaan pembesaran zona bukaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung bercak koma dan diameter bidang bebas koma pada paraboloid.</p>
<h4>Poin bahasan</h4><p>Zona luar cermin memfokuskan sinar miring lebih jauh dari sumbu daripada zona pusat; Panjang sudut ekor koma tangensial paraboloid: θ<sub>koma</sub> = 3·θ<sub>medan</sub> / (16·N²); Diameter bidang bebas koma diffraction-limited (W ≤ λ/4): d<sub>DL</sub> ≈ 0,022·N³ mm; Bidang bebas koma bergantung pada pangkat tiga rasio fokus.</p>
<h4>Definisi &amp; notasi</h4><p>θ<sub>medan</sub> ialah sudut dari sumbu, N = f/D, dan d<sub>DL</sub> diameter bidang bebas koma (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ukuran koma dan bidang bebas koma:</p>
<ul>
<li>Diameter bidang fokus: d<sub>DL</sub> = 0,022 × N³ mm.</li>
<li>Konversi ke sudut langit dengan skala pelat s = 206.265 / f<sub>mm</sub>.</li>
<li>Untuk θ<sub>medan</sub> tertentu, ekor koma tangensial: θ<sub>koma</sub> = 3·θ<sub>medan</sub> / (16·N²).</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Newton f/4 dengan D = 250 mm (f = 1.000 mm) memiliki bidang bebas koma d<sub>DL</sub> = 0,022 × 4³ = 1,41 mm (sudut 1,41 × 206,27″ = 290″ atau 4,8′). Pada θ<sub>medan</sub> = 0,5° (1.800″), ekor koma ialah θ<sub>koma</sub> = 3 × 1.800″ / (16 × 16) = 5.400″ / 256 = 21,1″—sekitar 38 kali diameter cakram Airy.</p>
<ul>
<li>Latihan meniru: Hitung d<sub>DL</sub> dan koma pada θ<sub>medan</sub> = 0,5° untuk Newton D = 200 mm f/6 (f = 1.200 mm).</li>
<li>Latihan mengubah: Tentukan rasio fokus paraboloid dengan bidang bebas koma 11,2 mm.</li>
</ul>
<h4>Batas Cakupan</h4><p>Koma Cassegrain dan korektor koma khusus dibahas di Bab 6 dan 7.</p>
<h4>Keterkaitan</h4><p>Melanjutkan aberasi sumbu ke koma, astigmatisme, dan kelengkungan medan di Subbab 3.C.</p>
<p><strong>Sumber:</strong> 1) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 5 (§5.2) &amp; Bab 6 (§6.2). 2) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 4 (§4.3).</p>
</details>
<details>
<summary><h3>C. Astigmatisme dan Kelengkungan Medan (Field Curvature / Kurva Petzval)</h3></summary>
<p><strong>Catatan:</strong> Astigmatisme memisahkan fokus tangensial-sagital; kelengkungan medan membentuk permukaan fokus Petzval.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan fokus tangensial dan sagital serta menghitung kelengkungan Petzval.</p>
<h4>Poin bahasan</h4><p>Sinar miring membentuk fokus tangensial (meridional) dan sagital; Pemfokusan mengubah bintang dari garis vertikal menjadi lingkaran, lalu garis horizontal; Permukaan Petzval ditentukan R<sub>P</sub> dan pergeseran fokus sagital Δz; Mata muda mengakomodasi kelengkungan ringan; pelat lebar memerlukan fokus datar.</p>
<h4>Definisi &amp; notasi</h4><p>R<sub>P</sub>: jari-jari Petzval; h: tinggi citra; Δz = h² / (2·R<sub>P</sub>): pergeseran fokus aksial.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kelengkungan medan di tepi bidang pandang:</p>
<ul>
<li>Jari-jari: cermin paraboloid tunggal R<sub>P</sub> = −f; SCT tipikal R<sub>P</sub> ≈ −f/3 hingga −f/4.</li>
<li>Tentukan tinggi citra h di tepi pemberhentian medan (mm).</li>
<li>Pergeseran fokus aksial: Δz = h² / (2·|R<sub>P</sub>|).</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Schmidt-Cassegrain 200 mm f/10 (f = 2.000 mm), |R<sub>P</sub>| ≈ 550 mm. Dengan jari-jari pemberhentian medan h = 14 mm (diameter field stop 28 mm), pergeseran fokus pusat-tepi: Δz = 14² / (2 × 550) = 196 / 1.100 = 0,178 mm. Pada f/10, lingkaran kebingungan akibat defokus Δz / N = 0,178 / 10 = 17,8 μm, melebihi diameter Airy 13,4 μm.</p>
<ul>
<li>Latihan meniru: Hitung Δz di tepi h = 14 mm untuk refraktor f = 800 mm, |R<sub>P</sub>| = 800 mm.</li>
<li>Latihan mengubah: Tentukan blur defokus Δz/N untuk sistem f/5, |R<sub>P</sub>| = 450 mm, h = 12 mm.</li>
</ul>
<h4>Batas Cakupan</h4><p>Perata medan refraktor dan katadioptrik: Bab 5 dan 8.</p>
<h4>Keterkaitan</h4><p>Melanjutkan aberasi luar sumbu setelah koma, sebelum distorsi pada Subbab 3.D.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 3 (§3.2) &amp; Bab 13 (§13.2). 2) Warren J. Smith (2008), <em>Modern Optical Engineering</em>, Ed. 4, Bab 5 (§5.4–5.5).</p>
</details>
<details>
<summary><h3>D. Distorsi Bantal (Pincushion) dan Tong (Barrel) pada Okuler dan Lensa</h3></summary>
<p><strong>Catatan:</strong> Distorsi rektilinier melengkungkan garis; distorsi sudut dapat dikompromikan demi bidang lebar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung distorsi dan memahami kompromi rektilinier–pembesaran sudut pada okuler.</p>
<h4>Poin bahasan</h4><p>Distorsi mengubah pembesaran terhadap jarak sumbu tanpa mengaburkan titik bintang; Bantal pincushion positif; tong barrel negatif; %D = 100 × (y<sub>nyata</sub> − y<sub>paraksial</sub>) / y<sub>paraksial</sub>; Okuler astronomi menyeimbangkan pembesaran sudut untuk mengurangi rolling ball dan menjaga garis lurus.</p>
<h4>Definisi &amp; notasi</h4><p>y<sub>p</sub>: tinggi citra ideal; y<sub>r</sub>: tinggi citra nyata; %D: persentase distorsi.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi distorsi sistem optik:</p>
<ul>
<li>Tinggi paraksial ideal: y<sub>p</sub> = f·tan θ (rektilinier) atau f·θ (proyeksi sudut).</li>
<li>Bandingkan dengan y<sub>r</sub> di tepi pemberhentian medan.</li>
<li>Hitung %D = 100 × (y<sub>r</sub> − y<sub>p</sub>) / y<sub>p</sub>; positif: bantal, negatif: tong.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Okuler bidang lebar fokus 10 mm, setengah sudut semu ideal θ = 34° (AFOV 68°): radius field stop rektilinier y<sub>p</sub> = 10 × tan(34°) = 6,745 mm. Diameter field stop 11,9 mm memberi radius y<sub>r</sub> = 5,95 mm. Distorsi tong terhadap acuan rektilinier: %D = 100 × (5,95 − 6,745) / 6,745 = −11,8%; terhadap proyeksi sudut f·θ = 10 × 0,5934 rad = 5,934 mm, hasilnya +0,27%.</p>
<ul>
<li>Latihan meniru: Hitung %D rektilinier untuk okuler 20 mm, AFOV 50° (θ = 25°), radius field stop 8,7 mm.</li>
<li>Latihan mengubah: Mengapa distorsi bantal +8% terasa alami saat teleskop digeser di langit?</li>
</ul>
<h4>Batas Cakupan</h4><p>Distorsi geometris perangkat lunak pada citra digital tidak dibahas; topik ini termasuk Buku 15.</p>
<h4>Keterkaitan</h4><p>Menutup aberasi monokromatik Seidel sebelum aberasi polikromatik di Subbab 3.E.</p>
<p><strong>Sumber:</strong> 1) Warren J. Smith (2008), <em>Modern Optical Engineering</em>, Ed. 4, Bab 5 (§5.6). 2) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 15 (§15.3).</p>
</details>
<details>
<summary><h3>E. Aberasi Kromatik Aksial, Lateral, dan Sferokromatisme pada Kaca Optik</h3></summary>
<p><strong>Catatan:</strong> Dispersi memisahkan fokus warna; diukur dengan bilangan Abbe.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung dispersi relatif, pergeseran fokus, dan beda ukuran cakram biru-merah.</p>
<h4>Poin bahasan</h4><p>Indeks bias n(λ) berbeda pada garis Fraunhofer F (486,1 nm), d (587,6 nm), C (656,3 nm); Bilangan Abbe V<sub>d</sub> = (n<sub>d</sub> − 1) / (n<sub>F</sub> − n<sub>C</sub>) membedakan kaca crown dan flint; Aberasi kromatik aksial lensa tunggal: Δf<sub>FC</sub> = f<sub>d</sub> / V<sub>d</sub>; Kromatik lateral mengubah pembesaran warna; sferokromatisme muncul pada sistem cepat.</p>
<h4>Definisi &amp; notasi</h4><p>n<sub>F</sub>, n<sub>d</sub>, n<sub>C</sub>: indeks bias Fraunhofer; V<sub>d</sub>: bilangan Abbe; Δf<sub>FC</sub>: pergeseran fokus (mm); B = D / (2·V<sub>d</sub>): diameter cakram warna.</p>
<h4>Rumus &amp; prosedur</h4><p>Aberasi kromatik lensa tunggal:</p>
<ul>
<li>Abbe katalog: V<sub>d</sub> = (n<sub>d</sub> − 1) / (n<sub>F</sub> − n<sub>C</sub>).</li>
<li>Defokus aksial biru F terhadap merah C: Δf<sub>FC</sub> = f<sub>d</sub> / V<sub>d</sub>.</li>
<li>Diameter lingkaran kromatik di fokus kuning d: B<sub>krom</sub> = D / (2·V<sub>d</sub>).</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>BK7: n<sub>d</sub> = 1,51680, n<sub>F</sub> = 1,52238, n<sub>C</sub> = 1,51432. V<sub>d</sub> = (1,51680 − 1) / (1,52238 − 1,51432) = 0,51680 / 0,00806 = 64,12. Untuk D = 80 mm dan f<sub>d</sub> = 800 mm, Δf<sub>FC</sub> = 800 / 64,12 = 12,48 mm; B<sub>krom</sub> = 80 / (2 × 64,12) = 0,624 mm (hampir 50 kali cakram Airy).</p>
<ul>
<li>Latihan meniru: Hitung V<sub>d</sub>, Δf<sub>FC</sub>, B<sub>krom</sub> untuk F2 (n<sub>d</sub> = 1,6200, n<sub>F</sub> = 1,6321, n<sub>C</sub> = 1,6150), D = 80 mm, f = 800 mm.</li>
<li>Latihan mengubah: Bandingkan lingkaran kromatik BK7 (D = 50 mm, f = 500 mm) dengan diameter Airy 13,4 μm.</li>
</ul>
<h4>Batas Cakupan</h4><p>Doublet akromat dan triplet apokromat: Bab 5.</p>
<h4>Keterkaitan</h4><p>Menutup teori aberasi; mendasari evaluasi optika binokuler Bab 4 dan refraktor Bab 5.</p>
<p><strong>Sumber:</strong> 1) Eugene Hecht (2017), <em>Optics</em>, Ed. 5, Bab 6 (§6.3.2). 2) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 5 (§5.2.1).</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Binokuler Astronomi: Optika Dua Mata</h2></summary>
<p><strong>Catatan:</strong> Spesifikasi, prisma, kaca, ergonomika, dan peran binokuler sebelum teleskop.</p>
<details>
<summary><h3>A. Kode Spesifikasi (7×50, 10×50, 15×70), Pupil Keluar, dan Faktor Senja</h3></summary>
<p><strong>Catatan:</strong> Spesifikasi merangkum pengumpulan cahaya, pupil keluar, dan jangkauan objek redup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung pupil keluar, kecerahan relatif, dan faktor senja untuk memilih binokuler sesuai mata dan langit.</p>
<h4>Poin bahasan</h4><p>Kode M×D: pembesaran M × diameter objektif D (mm); Pupil keluar p = D / M; kecerahan relatif p²; Faktor senja T = √(M × D): resolusi objek redup berkontras rendah; 7×50 memberi pupil 7,1 mm untuk langit gelap; 10×50 memberi 5,0 mm untuk langit sub-urban.</p>
<h4>Definisi &amp; notasi</h4><p>M = pembesaran; D = diameter objektif (mm); p = D/M (mm); B<sub>rel</sub> = p² (kecerahan relatif); T = √(M·D) (faktor senja).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung untuk membandingkan spesifikasi:</p>
<ul>
<li>p = D / M; bandingkan dengan pupil gelap pengamat, umumnya 5–7 mm.</li>
<li>Kecerahan relatif: B<sub>rel</sub> = p².</li>
<li>Faktor senja: T = √(M × D); rasio perolehan magnitudo efektif.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>7×50: p = 50 / 7 = 7,14 mm; B<sub>rel</sub> = 7,14² = 51,0; T = √(7 × 50) = √350 = 18,71. 10×50: p = 50 / 10 = 5,00 mm; B<sub>rel</sub> = 25,0; T = √(10 × 50) = √500 = 22,36. Meski latar 7×50 lebih terang, pengamat usia 45 tahun berpupil maksimal 5,5 mm kehilangan 1 − (5,5/7,14)² = 40,7% cahaya. 10×50 memakai seluruh bukaan dan lebih meredupkan polusi cahaya.</p>
<ul>
<li>Latihan meniru: Hitung p, B<sub>rel</sub>, dan T untuk binokuler raksasa 15×70 dan 20×80.</li>
<li>Latihan mengubah: Mengapa 8×42 lebih unggul dalam kecerahan relatif daripada 10×42, tetapi kalah dalam faktor senja?</li>
</ul>
<h4>Batas Cakupan</h4><p>Desain prisma dan jenis kaca: Subbab 4.B dan 4.C.</p>
<h4>Keterkaitan</h4><p>Menerapkan bukaan dan pupil keluar Bab 1 pada binokuler; lanjut ke prisma di Subbab 4.B.</p>
<p><strong>Sumber:</strong> 1) Paul R. Yoder Jr. &amp; Daniel Vukobratovich (2011), <em>Field Guide to Binoculars and Scopes</em>, hlm. 3–14. 2) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 4.</p>
</details>
<details>
<summary><h3>B. Sistem Prisma Porro versus Prisma Atap (Roof Prism)</h3></summary>
<p><strong>Catatan:</strong> Transmisi, difraksi garis atap, dan ergonomi prisma pembalik citra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan jalur sinar dan karakteristik prisma Porro, Schmidt-Pechan, serta Abbe-Koenig.</p>
<h4>Poin bahasan</h4><p>Sistem Keplerian memerlukan pembalikan citra 180° vertikal dan horizontal; Porro ganda: empat pantulan total internal tanpa garis atap atau lapisan perak; Schmidt-Pechan ringkas, tetapi perlu pelapis cermin dan koreksi fase; Abbe-Koenig lebih panjang, tanpa cermin perak; Garis atap dapat mendifraksikan cahaya bintang terang.</p>
<h4>Definisi &amp; notasi</h4><p>Refleksi Internal Total (TIR): sudut datang melebihi sudut kritis θ<sub>c</sub> = arcsin(1/n); Δφ = beda fase prisma atap.</p>
<h4>Rumus &amp; prosedur</h4><p>Nilai arsitektur prisma binokuler dengan cara:</p>
<ul>
<li>Tabung berundak (<em>offset</em>) menandakan Porro; tabung lurus menandakan prisma atap (<em>roof</em>).</li>
<li>Periksa koreksi fase dan lapisan dielektrik; tanpa koreksi, ketajaman turun drastis.</li>
<li>Nilai dampak pemisahan objektif pada persepsi kedalaman dan kestabilan pegangan.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Pada BaK-4 (n = 1,569), sudut kritis TIR terhadap udara θ<sub>c</sub> = arcsin(1 / 1,569) = 39,59°. Empat pantulan Porro pada 45° (&gt; 39,59°) memberi efisiensi mendekati 100% per pantulan tanpa lapisan logam; kehilangan hanya terjadi pada dua permukaan masuk-keluar. Sebaliknya, permukaan Schmidt-Pechan di bawah sudut kritis memerlukan lapisan perak/dielektrik yang menyerap 3–8% cahaya serta pelapis fase.</p>
<ul>
<li>Latihan meniru: Hitung sudut kritis TIR BK-7 (n = 1,517), lalu bandingkan dengan sudut pantul 45°.</li>
<li>Latihan mengubah: Mengapa binokuler prisma atap 50 mm tanpa pelapis fase menghasilkan dua paku cahaya melintang pada bintang terang?</li>
</ul>
<h4>Batas Cakupan</h4><p>Mutu kaca prisma dan vinyet pupil keluar dibahas di Subbab 4.C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan pembahasan pembalikan citra Keplerian dari spesifikasi dasar Subbab 4.A.</p>
<p><strong>Sumber:</strong> 1) Paul R. Yoder Jr. &amp; Daniel Vukobratovich (2011), <em>Field Guide to Binoculars and Scopes</em>, hlm. 22–38. 2) Warren J. Smith (2008), <em>Modern Optical Engineering</em>, Ed. 4, Bab 7 (§7.2–7.4).</p>
</details>
<details>
<summary><h3>C. Kaca Prisma BK-7 versus BaK-4 dan Pengujian Pupil Keluar</h3></summary>
<p><strong>Catatan:</strong> Indeks bias menentukan vinyet pupil keluar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung batas TIR BK-7/BaK-4 dan mengenali pupil terpotong.</p>
<h4>Poin bahasan</h4><p>BK-7 (borosilikat): n = 1,517; BaK-4 (barium crown): n = 1,569; Pada binokuler cepat f/3,5–f/4, BK-7 dapat memotong kerucut sinar; Pupil BK-7 dapat persegi/berlian abu-abu; BaK-4 umumnya bundar; FMC (<em>Fully Multi-Coated</em>) mengurangi pantulan udara-kaca.</p>
<h4>Definisi &amp; notasi</h4><p>n = indeks bias; θ<sub>c</sub> = arcsin(1/n), sudut kritis; N<sub>bin</sub> = rasio fokus, umumnya f/3,5–f/4,5.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji kecukupan indeks bias binokuler cepat:</p>
<ul>
<li>Setengah sudut kerucut sinar tepi di udara: α<sub>udara</sub> = arctan(1 / (2·N<sub>bin</sub>)).</li>
<li>Sudut bias kaca: sin α<sub>kaca</sub> = sin α<sub>udara</sub> / n.</li>
<li>Sudut datang bidang 45°: i<sub>prisma</sub> = 45° − α<sub>kaca</sub>; syarat i<sub>prisma</sub> &gt; θ<sub>c</sub>.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Binokuler 10×50, objektif f/3,5: α<sub>udara</sub> = arctan(1/7) = 8,13°. BK-7 (n = 1,517, θ<sub>c</sub> = 41,25°): α<sub>kaca</sub> = arcsin(sin 8,13° / 1,517) = 5,35°; sudut datang terendah = 45° − 5,35° = 39,65° (&lt; 41,25°). TIR tepi gagal; tampak sisi gelap berlian. BaK-4 (n = 1,569, θ<sub>c</sub> = 39,59°): α<sub>kaca</sub> = 5,17°, sudut datang 39,83° (&gt; 39,59°); pupil bundar penuh.</p>
<ul>
<li>Latihan meniru: Uji TIR penuh prisma BK-7 pada binokuler f/5,0 (α<sub>udara</sub> = 5,71°).</li>
<li>Latihan mengubah: Hitung kehilangan pantulan total pada 8 antarmuka udara-kaca: lapisan tunggal (1,5% per bidang) versus FMC (0,3% per bidang).</li>
</ul>
<h4>Batas Cakupan</h4><p>Kaca ED pada objektif binokuler mahal tidak dibahas; prinsip ED ada di Bab 5.</p>
<h4>Keterkaitan</h4><p>Melanjutkan struktur prisma Subbab 4.B, sebelum ergonomika mata Subbab 4.D.</p>
<p><strong>Sumber:</strong> 1) Paul R. Yoder Jr. &amp; Daniel Vukobratovich (2011), <em>Field Guide to Binoculars and Scopes</em>, hlm. 28–35. 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 4.</p>
</details>
<details>
<summary><h3>D. Jarak Antar-Pupil, Penyetelan Diopter, dan Keunggulan Penglihatan Dua Mata</h3></summary>
<p><strong>Catatan:</strong> Penyetelan optik dan penglihatan binokuler meningkatkan kenyamanan serta sensitivitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyetel IPD dan diopter, serta mengukur sensitivitas binokuler.</p>
<h4>Poin bahasan</h4><p>IPD dewasa 54–74 mm; penyetelan menyelaraskan sumbu kolimasi; Diopter kanan mengoreksi perbedaan minus/plus antarmata; Penjumlahan binokuler menaikkan sensitivitas/kontras sekitar √2 (≈ 1,4× atau +0,35 mag); Pembesaran ≥ 12× umumnya perlu tripod atau penyangga paralelogram untuk meredam getaran tangan.</p>
<h4>Definisi &amp; notasi</h4><p>IPD: jarak antar-pupil (mm); D<sub>opt</sub>: koreksi diopter (m<sup>−1</sup>); faktor penjumlahan binokuler: sekitar 1,4×.</p>
<h4>Rumus &amp; prosedur</h4><p>Penyetelan binokuler:</p>
<ul>
<li>Atur engsel tengah hingga bidang pandang menyatu menjadi satu lingkaran sesuai IPD.</li>
<li>Tutup mata kanan; fokuskan bintang dengan mata kiri memakai roda tengah.</li>
<li>Tutup mata kiri; atur cincin diopter kanan hingga bintang tajam.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Uji psikofisika: pengamatan dua mata meningkatkan rasio sinyal-terhadap-derau ambang visual sebesar √2 ≈ 1,414× dibanding satu mata dengan bukaan sama. Dalam magnitudo, Δm = 2,5 × log<sub>10</sub>(1,414) = +0,38 mag. Binokuler 10×50 menjangkau bintang redup setara teleskop bermata tunggal berdiameter 50 × 1,19 = 59,5 mm pada 10×.</p>
<ul>
<li>Latihan meniru: Hitung perkiraan bukaan teleskop bermata tunggal setara sensitivitas binokuler raksasa 20×80.</li>
<li>Latihan mengubah: Mengapa getaran tangan pada 15×70 lebih mengganggu daripada pada 7×50 dengan posisi pegangan sama?</li>
</ul>
<h4>Batas Cakupan</h4><p>Tripod dan dudukan paralelogram: Bab 11.</p>
<h4>Keterkaitan</h4><p>Melengkapi optika binokuler Subbab 4.A–4.C sebelum perbandingan teleskop pada Subbab 4.E.</p>
<p><strong>Sumber:</strong> 1) Paul R. Yoder Jr. &amp; Daniel Vukobratovich (2011), <em>Field Guide to Binoculars and Scopes</em>, hlm. 6–12. 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 4.</p>
</details>
<details>
<summary><h3>E. Perbandingan Binokuler versus Teleskop Pemula</h3></summary>
<p><strong>Catatan:</strong> Medan pandang, pembesaran, orientasi, dan batas magnitudo menentukan pilihan instrumen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kecukupan binokuler atau kebutuhan teleskop berbukaan lebih besar.</p>
<h4>Poin bahasan</h4><p>Medan pandang nyata: binokuler 5°–7°; teleskop 0,5°–2°; Binokuler menghasilkan citra tegak-lurus; Newton dan refraktor tanpa prisma Amici menghasilkan citra terbalik; Detail cincin Saturnus atau pita Jupiter umumnya perlu pembesaran minimal 40×–60×; Temukan target dengan binokuler melalui <em>star-hopping</em>, lalu amati dengan teleskop.</p>
<h4>Definisi &amp; notasi</h4><p>TFOV: medan pandang nyata (derajat); M: pembesaran; m<sub>lim</sub>: batas magnitudo.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih instrumen sesuai ukuran sudut dan resolusi target:</p>
<ul>
<li>Target &gt; 1,5° (Pleiades, Hyades, Bima Sakti): prioritaskan binokuler medan lebar.</li>
<li>Detail &lt; 20″ (cincin Saturnus, bintang ganda rapat): pilih teleskop.</li>
<li>Bandingkan batas magnitudo dengan 5·log<sub>10</sub>(D<sub>teleskop</sub> / D<sub>binokuler</sub>).</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Binokuler 10×50, medan 6,5°: π × (3,25)² = 33,2 derajat persegi, cukup untuk Hyades. Refraktor 80 mm f/5 pada 40× (TFOV 1,25°): π × (0,625)² = 1,23 derajat persegi, 27 kali lebih sempit. Daya pisah 116 / 80 = 1,45″; pembesaran ini cukup menampilkan cincin Saturnus dan pita utama Jupiter, tak terlihat di 10×50.</p>
<ul>
<li>Latihan meniru: Bandingkan luas cakupan langit (derajat persegi) dan batas magnitudo binokuler 15×70 (TFOV 4,4°) dengan reflektor 130 mm (TFOV 1,5°).</li>
<li>Latihan mengubah: M31 (Galaksi Andromeda) membentang 3,0° × 1,0°; jelaskan instrumen yang menampilkan struktur luarnya lebih utuh.</li>
</ul>
<h4>Batas Cakupan</h4><p>Binoviewer (pembagi berkas dua mata untuk teleskop) tidak dibahas mendetail.</p>
<h4>Keterkaitan</h4><p>Penutup Bab 4, pengantar desain teleskop refraktor pada Bab 5.</p>
<p><strong>Sumber:</strong> 1) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 3–4. 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 4–5.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Teleskop Refraktor Akromatik dan Apokromatik</h2></summary>
<p><strong>Catatan:</strong> Desain Keplerian/Galilean, koreksi warna refraktor, baffling, dan konsekuensi mekanis tabung panjang.</p>
<details>
<summary><h3>A. Desain Keplerian vs Galilean dan Hubungan Fokus Objektif-Okuler</h3></summary>
<p><strong>Catatan:</strong> Panjang tabung, medan pandang, dan field stop Galilean/Keplerian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung panjang tabung dan medan Galilean serta keunggulan Keplerian pada teleskop modern.</p>
<h4>Poin bahasan</h4><p>Galilean: objektif konvergen (+f<sub>o</sub>), okuler divergen (−f<sub>e</sub>), L = f<sub>o</sub> − |f<sub>e</sub>|; citra tegak; Tanpa bidang fokus nyata untuk field stop, medan Galilean sempit; Keplerian: objektif (+f<sub>o</sub>), okuler (+f<sub>e</sub>), L = f<sub>o</sub> + f<sub>e</sub>; citra terbalik; Bidang fokus nyata Keplerian mendukung retikel, filter, dan kamera.</p>
<h4>Definisi &amp; notasi</h4><p>f<sub>o</sub> dan f<sub>e</sub>: fokus objektif dan okuler (mm); L: jarak optik; M = −f<sub>o</sub>/f<sub>e</sub>: pembesaran sudut.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan panjang tabung dan batas medan:</p>
<ul>
<li>Galilean: L = f<sub>o</sub> − |f<sub>e</sub>| untuk f<sub>e</sub> &lt; 0; M = +f<sub>o</sub>/|f<sub>e</sub>|.</li>
<li>Keplerian: L = f<sub>o</sub> + f<sub>e</sub> untuk f<sub>e</sub> &gt; 0; M = −f<sub>o</sub>/f<sub>e</sub>.</li>
<li>Perkiraan medan Galilean: θ<sub>max</sub> ≈ D<sub>obj</sub>/(2·f<sub>o</sub>·(M − 1)); medan dibatasi pupil mata.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Untuk f<sub>o</sub> = 600 mm dan pembesaran 20× (|f<sub>e</sub>| = 30 mm), Galilean: L = 600 − 30 = 570 mm, citra tegak. Pupil keluar di dalam tabung membatasi medan sekitar 0,6° untuk pupil mata 5 mm, berjarak 15 mm di belakang okuler. Keplerian: L = 600 + 30 = 630 mm; pupil keluar di luar okuler. Field stop 27 mm menghasilkan TFOV = 2,58°, lebih dari empat kali lebih lebar.</p>
<ul>
<li>Latihan meniru: Hitung L dan M Galilean serta Keplerian untuk f<sub>o</sub> = 800 mm dan |f<sub>e</sub>| = 40 mm.</li>
<li>Latihan mengubah: Mengapa kacamata opera modern memakai Galilean 3×, sedangkan pencari bintang (<em>finderscope</em>) 8×50 memakai Keplerian?</li>
</ul>
<h4>Batas Cakupan</h4><p>Lensa objektif ganda pengoreksi warna: Subbab 5.B dan 5.C.</p>
<h4>Keterkaitan</h4><p>Dari perbandingan binokuler-teleskop Bab 4 menuju akromat doublet Subbab 5.B.</p>
<p><strong>Sumber:</strong> 1) Eugene Hecht (2017), <em>Optics</em>, Ed. 5, Bab 6 (§6.3.3). 2) Paul R. Yoder Jr. &amp; Daniel Vukobratovich (2011), <em>Field Guide to Binoculars and Scopes</em>, hlm. 15–21.</p>
</details>
<details>
<summary><h3>B. Lensa Akromat Ganda (Doublet) dan Spektrum Sekunder</h3></summary>
<p><strong>Catatan:</strong> Doublet crown-flint menyatukan dua panjang gelombang utama, tetapi menyisakan spektrum sekunder.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung daya bias doublet akromat dan spektrum sekundernya.</p>
<h4>Poin bahasan</h4><p>Syarat akromatisasi: φ<sub>1</sub>/V<sub>1</sub> + φ<sub>2</sub>/V<sub>2</sub> = 0; φ<sub>1</sub> + φ<sub>2</sub> = φ = 1/f; Fraunhofer: crown positif di depan, celah udara tipis; Steinheil: flint positif di depan; Fokus hijau 555 nm lebih pendek daripada fokus bersama biru-merah F–C: Δf<sub>sec</sub> ≈ f/2.000; Conrady: N ≥ 1,2 × D<sub>inci</sub> membatasi halo ungu akromat.</p>
<h4>Definisi &amp; notasi</h4><p>φ = 1/f: daya bias total; V<sub>1</sub>, V<sub>2</sub>: bilangan Abbe; Δf<sub>sec</sub>: pergeseran fokus; N<sub>min</sub>: f-ratio minimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung daya bias elemen doublet:</p>
<ul>
<li>Tentukan f total, lalu φ = 1/f.</li>
<li>Hitung φ<sub>1</sub> = φ·V<sub>1</sub>/(V<sub>1</sub> − V<sub>2</sub>) dan φ<sub>2</sub> = −φ·V<sub>2</sub>/(V<sub>1</sub> − V<sub>2</sub>).</li>
<li>Perkirakan Δf<sub>sec</sub> ≈ f/2.000; bandingkan dengan kedalaman fokus difraksi Δf<sub>DF</sub> = ±2·λ·N².</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Untuk D = 100 mm, f = 1.000 mm (φ = 0,001 mm<sup>−1</sup>), BK7 (V<sub>1</sub> = 64,17) dan F2 (V<sub>2</sub> = 36,37): φ<sub>1</sub> = 0,001 × 64,17/(64,17 − 36,37) = +0,002308 mm<sup>−1</sup> (f<sub>1</sub> = +433,2 mm); φ<sub>2</sub> = −0,001 × 36,37/27,80 = −0,001308 mm<sup>−1</sup> (f<sub>2</sub> = −764,4 mm). Δf<sub>sec</sub> ≈ 1.000/2.000 = 0,50 mm; pada f/10, kedalaman fokus difraksi 2 × 0,00055 × 10² = 0,11 mm. Spektrum sekunder 4,5× lebih besar, sehingga halo ungu dapat mengelilingi bintang terang.</p>
<ul>
<li>Latihan meniru: Hitung f<sub>1</sub> dan f<sub>2</sub> untuk f = 800 mm, K5 (V<sub>1</sub> = 59,48) dan SF2 (V<sub>2</sub> = 33,85).</li>
<li>Latihan mengubah: Untuk D = 100 mm (≈ 3,94 inci), tentukan f-ratio minimum menurut Conrady (N ≥ 1,2·D<sub>inci</sub>) atau standar ketat 3·D<sub>inci</sub>.</li>
</ul>
<h4>Batas Cakupan</h4><p>Koreksi kaca dispersi parsial anomali ED atau fluorit dibahas di 5.C.</p>
<h4>Keterkaitan</h4><p>Menerapkan bilangan Abbe 3.E dan membandingkan dengan apokromat 5.C.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 5 (§5.1–5.2) &amp; Bab 20 (§20.13). 2) Warren J. Smith (2008), <em>Modern Optical Engineering</em>, Ed. 4, Bab 14.</p>
</details>
<details>
<summary><h3>C. Kaca Dispersi Ekstra-Rendah (ED), Fluorit, dan Triplet Apokromatik</h3></summary>
<p><strong>Catatan:</strong> Pencocokan dispersi parsial ED dan triplet APO menekan spektrum sekunder.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan pencocokan dispersi ED/fluorit dan keunggulan triplet APO pada fokus cepat.</p>
<h4>Poin bahasan</h4><p>Dispersi parsial relatif P<sub>g,F</sub> = (n<sub>g</sub> − n<sub>F</sub>)/(n<sub>F</sub> − n<sub>C</sub>) menunjukkan posisi kaca terhadap garis normal; Fluorit CaF<sub>2</sub> (V<sub>d</sub> = 95,2) dan ED FPL-53 (V<sub>d</sub> = 94,9) memiliki ΔP yang cocok dengan kaca khusus pasangannya; Doublet ED mengoreksi dua warna dan mendekatkan warna ketiga; triplet APO menyatukan garis F, e, C; Sferokromatisme membatasi doublet f/5; triplet berjarak udara atau berpelumas minyak mengoreksinya lebih baik.</p>
<h4>Definisi &amp; notasi</h4><p>P<sub>g,F</sub>: dispersi relatif garis g = 435,8 nm dan F = 486,1 nm; APO memfokuskan tiga warna bersama.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi fokus, sferokromatisme, dan spektrum refraktor ED/APO:</p>
<ul>
<li>Beda fokus garis merah C, hijau e, biru F/g: maksimum ±2·λ·N².</li>
<li>Bandingkan kurva sferokromatisme merah dan ungu pada zona 0,7 bukaan.</li>
<li>Nilai Poly-Strehl, rata-rata berbobot spektrum visual; sasaran di atas 0,90.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Triplet FPL-53 pada APO 100 mm f/6 (f = 600 mm) menekan beda fokus C (656 nm), e (546 nm), g (436 nm) hingga Δf<sub>APO</sub> ≈ 0,04 mm. Kedalaman fokus difraksi f/6: ±2·λ·N² = 2 × 0,00055 × 36 = 0,0396 mm; spektrum visual dalam batas difraksi. Akromat f/6 seukuran memiliki Δf<sub>sec</sub> ≈ 0,30 mm (7,5× lebih buruk).</p>
<ul>
<li>Latihan meniru: Hitung kedalaman fokus difraksi ±2·λ·N² untuk APO f/7,5 dengan λ = 550 nm.</li>
<li>Latihan mengubah: Mengapa triplet berpelumas minyak (<em>oil-spaced</em>) lebih cepat setimbang termal daripada triplet berjarak udara (<em>air-spaced</em>), tetapi lebih sensitif terhadap suhu ekstrem?</li>
</ul>
<h4>Batas Cakupan</h4><p>Astrograph Petzval empat elemen untuk sensor full-frame dibahas di bagian kamera Buku 11.</p>
<h4>Keterkaitan</h4><p>Mengatasi spektrum sekunder 5.B sebelum membahas cahaya hambur tabung pada 5.D.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 5 (§5.2–5.3) &amp; Bab 20 (§20.16). 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 5.</p>
</details>
<details>
<summary><h3>D. Penyekat Internal (Baffling), Vinyet, dan Pengendalian Cahaya Hambur</h3></summary>
<p><strong>Catatan:</strong> Cincin penyekat menghentikan pantulan dinding tabung tanpa memotong berkas utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan posisi dan diameter lubang baffling serta memeriksa vinyet bidang fokus.</p>
<h4>Poin bahasan</h4><p>Cahaya Bulan atau lampu jalan dapat memantul dari dinding tabung ke fokus; Knife-edge baffle memutus garis pandang dinding ke fokus tanpa memotong kerucut sinar objek; Diameter lubang bergantung pada jarak z dari objektif dan bidang terang penuh d<sub>0</sub>; Cat ultra-matte dan ulir penghenti cahaya mengurangi pantulan di tabung dan drawtube focuser.</p>
<h4>Definisi &amp; notasi</h4><p>D = diameter objektif, f = panjang fokus, d<sub>0</sub> = bidang terang penuh, L<sub>b</sub> = f − z = jarak penyekat dari fokus.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung lubang bebas vinyet:</p>
<ul>
<li>Tentukan d<sub>0</sub> di fokus, misalnya 28 mm untuk okuler 1,25 inci.</li>
<li>Pada jarak L<sub>b</sub> dari fokus, diameter minimum D<sub>b</sub> = d<sub>0</sub> + (D − d<sub>0</sub>)·(L<sub>b</sub>/f).</li>
<li>Rapatkan tepi luar penyekat pada tabung agar sinar miring terhenti di tepi tajam.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Untuk D = 100 mm, f = 900 mm, d<sub>0</sub> = 28 mm, dan z = 300 mm dari objektif, L<sub>b</sub> = 900 − 300 = 600 mm. Lubang minimum D<sub>b</sub> = 28 + (100 − 28) × (600/900) = 28 + 72 × 0,6667 = 76,0 mm. Pada L<sub>b</sub> = 300 mm, penyekat kedua membutuhkan 28 + 72 × (300/900) = 52,0 mm.</p>
<ul>
<li>Latihan meniru: Hitung diameter lubang pada L<sub>b</sub> = 450 mm dan 200 mm untuk D = 120 mm, f = 1.000 mm, d<sub>0</sub> = 40 mm.</li>
<li>Latihan mengubah: Apa akibat lubang penyekat 45 mm pada L<sub>b</sub> = 300 mm dalam contoh?</li>
</ul>
<h4>Batas Cakupan</h4><p>Baffling tabung Cassegrain, termasuk tabung pusat di depan cermin primer, dibahas di Subbab 7.D.</p>
<h4>Keterkaitan</h4><p>Melengkapi desain optik 5.A–5.C sebelum evaluasi mekanis tabung di 5.E.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 18 (§18.1–18.2). 2) Warren J. Smith (2008), <em>Modern Optical Engineering</em>, Ed. 4, Bab 9 (§9.4).</p>
</details>
<details>
<summary><h3>E. Evaluasi Mekanis Refraktor: Berat Tabung, Lengan Momen, dan Implikasi Dudukan</h3></summary>
<p><strong>Catatan:</strong> Torsi dan inersia tabung panjang menentukan kapasitas dudukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung inersia dan lengan momen refraktor 150 mm f/8 dan SCT 200 mm.</p>
<h4>Poin bahasan</h4><p>Sel triplet 150 mm lebih berat daripada doublet 100 mm akibat skala kubik kaca; Lengan panjang L ≈ f meningkatkan momen inersia I ≈ Σ m<sub>k</sub>·r<sub>k</sub>²; Angin dan sentuhan pemfokus memengaruhi waktu redam getaran (<em>settling time</em>); Tinggi okuler belakang berubah saat teleskop bergerak dari horizon ke zenit.</p>
<h4>Definisi &amp; notasi</h4><p>m<sub>k</sub> = massa komponen (kg); r<sub>k</sub> = jarak dari sumbu keseimbangan (m); I = Σ m<sub>k</sub>·r<sub>k</sub>² (kg·m²).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan massa dan jarak komponen:</p>
<ul>
<li>Tentukan massa dan jarak sel lensa depan serta focuser/diagonal belakang dari titik tumpu.</li>
<li>Hitung I = m<sub>tabung</sub>·L²/12 + m<sub>depan</sub>·r<sub>depan</sub>² + m<sub>belakang</sub>·r<sub>belakang</sub>².</li>
<li>Bandingkan I untuk memperkirakan kapasitas dudukan dan waktu redam getaran.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Refraktor akromat 150 mm f/8 (L = 1,20 m, tabung 6 kg, sel depan 3,0 kg pada r<sub>1</sub> = 0,55 m, focuser+okuler 1,5 kg pada r<sub>2</sub> = 0,65 m) dibanding SCT 200 mm (panjang 0,43 m, massa 5,7 kg terkonsentrasi dalam radius ±0,20 m). Refraktor: I ≈ 6×1,2²/12 + 3,0×0,55² + 1,5×0,65² = 0,72 + 0,91 + 0,63 = 2,26 kg·m²; SCT: I ≈ 5,7×0,43²/12 ≈ 0,09 kg·m² (+ komponen ujung ≈ 0,15 kg·m²). Refraktor perlu dudukan sekitar 15 kali lebih kokoh terhadap torsi getaran.</p>
<ul>
<li>Latihan meniru: Hitung inersia refraktor 100 mm f/9 (L = 0,90 m, tabung 3,2 kg, depan 1,2 kg pada 0,40 m, belakang 0,8 kg pada 0,50 m).</li>
<li>Latihan mengubah: Mengapa refraktor panjang sering memerlukan pilar ekstensi (<em>pier extension</em>) pada dudukan ekuatorial?</li>
</ul>
<h4>Batas Cakupan</h4><p>Detail dudukan alt-azimut dan ekuatorial: Bab 11 dan 12.</p>
<h4>Keterkaitan</h4><p>Menutup bahasan refraktor sebelum reflektor Newton (Bab 6).</p>
<p><strong>Sumber:</strong> 1) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 3 &amp; Bab 7. 2) Jean Texereau (1984), <em>How to Make a Telescope</em>, Ed. 2, Bab I (§I-5).</p>
</details>
<details>
<summary><h3>F. Aksesori Optik Refraktor: Diagonal Bintang, Flattener, dan Dew Shield</h3></summary>
<p><strong>Catatan:</strong> Aksesori optik dan termal mengoptimalkan fokus, kerataan medan, dan perlindungan embun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung kebutuhan jalur optik belakang; pilih flattener menurut panjang fokus dan tentukan panjang dew shield.</p>
<h4>Poin bahasan</h4><p>Diagonal cermin dielektrik (99% reflektivitas) vs. prisma Amici/zenit dan dampaknya pada <em>backfocus</em>; <em>Field flattener</em> mengoreksi kelengkungan medan Petzval refraktor dublet/triplet; <em>Dew shield</em> mencegah embun dan meredam cahaya nyasar pada objektif.</p>
<h4>Definisi &amp; notasi</h4><p><em>Optical path length</em> (OPL): jarak optik setara udara yang ditempuh berkas; <em>backfocus</em>: jarak dudukan fokus ke bidang fokus.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi kecocokan aksesori refraktor:</p>
<ul>
<li>OPL prisma = d<sub>kaca</sub> / n. BK7, n ≈ 1,52; lintasan 100 mm setara ~66 mm di udara.</li>
<li>Sisa <em>backfocus</em> fokusator harus melebihi OPL diagonal ditambah jarak fokus okuler atau flattener.</li>
<li>Panjang <em>dew shield</em> minimal L<sub>dew</sub> ≥ 1,5·D hingga 2·D di depan sel objektif.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Refraktor D = 100 mm f/7 (f = 700 mm), sisa jarak fokus 140 mm, memakai diagonal cermin 2 inci (OPL = 105 mm); sisa gerak fokusator 35 mm. Panjang <em>dew shield</em> optimal 150–200 mm.</p>
<ul>
<li>Latihan meniru: Hitung sisa <em>backfocus</em> jika diagonal cermin diganti prisma 2 inci, lintasan kaca 110 mm (n = 1,52).</li>
<li>Latihan mengubah: Mengapa refraktor f/5 lebih membutuhkan <em>field flattener</em> daripada refraktor f/11?</li>
</ul>
<h4>Batas Cakupan</h4><p>Adapter kamera dan roda filter tidak dibahas (Buku 11).</p>
<h4>Keterkaitan</h4><p>Melengkapi sistem refraktor Bab 5 sebelum sistem reflektor Newton Bab 6.</p>
<p><strong>Sumber:</strong> 1) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 3 &amp; 7. 2) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 5 &amp; 13.</p>
</details>

</details>

<details>
<summary><h2>Bab 6: Teleskop Reflektor Newton dan Dobsonian</h2></summary>
<p><strong>Catatan:</strong> Reflektor Newton memakai satu cermin cekung, bebas aberasi kromatik, dan menawarkan bukaan besar per rupiah. Bab ini membahas paraboloid, sekunder dan offset, baffling, dudukan Dobsonian, serta koma.</p>
<details>
<summary><h3>A. Cermin Primer Sferis vs Paraboloid: Koreksi Aberasi Sferis</h3></summary>
<p><strong>Catatan:</strong> Hitung selisih sagita sferis-paraboloid untuk menghilangkan aberasi sferis pada sumbu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung sagita dan kedalaman parabolisasi dari diameter serta f-ratio.</p>
<h4>Poin bahasan</h4><p>Profil parabola z<sub>p</sub> = y² / (4f), lingkaran z<sub>s</sub> = R − √(R² − y²), dan R = 2f; Selisih kedalaman maksimum di tepi atau zona tengah: Δz ≈ y⁴ / (8·R³), saat fokus paraksial disamakan; Cermin f/4 menuntut figur permukaan lebih teliti daripada cermin f/8; Pantulan tidak bergantung pada indeks bias λ, sehingga bebas aberasi kromatik 100%.</p>
<h4>Definisi &amp; notasi</h4><p>Jari-jari kelengkungan pusat R = 2f (mm); koordinat radial y (maksimum D/2); sagita pusat s = D² / (16f) (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung sagita serta kedalaman parabolisasi cermin Newton:</p>
<ul>
<li>Hitung sagita pusat dengan pendekatan parabola: s = D² / (16·f).</li>
<li>Samakan profil di tepi y = D/2, dengan R = 2f: Δz = D⁴ / (128·R³) = D / (1.024·N³).</li>
<li>Konversikan Δz menjadi nanometer atau fraksi panjang gelombang λ = 550 nm.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Pada Newton D = 200 mm, f = 1.000 mm (N = 5, R = 2.000 mm), sagita pusat s = 200² / (16 × 1.000) = 40.000 / 16.000 = 2,50 mm. Pengikisan tepi Δz = 200 / (1.024 × 5³) = 200 / 128.000 = 0,00156 mm = 1.563 nm, sekitar 2,84 kali panjang gelombang 550 nm atau 5,68λ pada muka gelombang pantul.</p>
<ul>
<li>Latihan meniru: Hitung sagita s dan selisih Δz untuk cermin D = 250 mm f/4 (f = 1.000 mm).</li>
<li>Latihan mengubah: Bandingkan Δz pada cermin 200 mm f/5 dan 200 mm f/8.</li>
</ul>
<h4>Batas Cakupan</h4><p>Uji Foucault dan Ronchi selama pemolesan dibahas pada Bab 13.</p>
<h4>Keterkaitan</h4><p>Menghubungkan aberasi sferis Bab 3.A dengan cermin primer Newton sebelum Subbab 6.B.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 4 (§4.1–4.3). 2) Jean Texereau (1984), <em>How to Make a Telescope</em>, Ed. 2, Bab II (§II-1).</p>
</details>
<details>
<summary><h3>B. Geometri Cermin Sekunder Datar Elips dan Perhitungan Offset Sekunder</h3></summary>
<p><strong>Catatan:</strong> Ukur sumbu minor sekunder 45° dan offset agar kerucut cahaya terpusat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung sumbu minor untuk bidang terang penuh dan offset menjauhi focuser menuju primer.</p>
<h4>Poin bahasan</h4><p>Cermin datar 45° berbentuk elips; rasio sumbu mayor : minor = √2 : 1; Sumbu minor minimum: m = d<sub>0</sub> + (D − d<sub>0</sub>)·(l / f), dengan l = jarak sekunder ke bidang fokus; Sinar tepi dekat focuser memotong cermin lebih sempit daripada sisi jauh; Offset fisik: Δ<sub>offset</sub> = (D − d<sub>0</sub>)·l / (4·f·N) ≈ m / (4·N).</p>
<h4>Definisi &amp; notasi</h4><p>m: sumbu minor sekunder (mm); l = R<sub>tabung</sub> + h<sub>focuser</sub>: jarak sumbu optik ke bidang fokus (mm); d<sub>0</sub>: diameter bidang terang penuh (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Ukuran dan offset sekunder Newton:</p>
<ul>
<li>Tentukan l dari sumbu tabung ke bidang fokus, termasuk setengah diameter luar tabung, tinggi focuser, dan perjalanan keluar.</li>
<li>Hitung m = d<sub>0</sub> + (D − d<sub>0</sub>)·(l / f); pilih ukuran standar lebih besar terdekat.</li>
<li>Hitung offset menjauhi focuser menuju primer: Δ = m / (4·N) (pendekatan standar).</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Newton D = 200 mm, f = 1.000 mm (f/5), l = 210 mm, d<sub>0</sub> = 12 mm (visual 1,25 inci): m = 12 + (200 − 12) × (210 / 1.000) = 12 + 188 × 0,21 = 51,48 mm. Pilih sekunder standar 50–54 mm (rasio obstruksi 25–27%). Offset Δ = 51,5 / (4 × 5) = 2,58 mm, menjauhi focuser menuju cermin primer.</p>
<ul>
<li>Latihan meniru: Hitung m dan Δ untuk Newton D = 250 mm f/4 (f = 1.000 mm), l = 230 mm, d<sub>0</sub> = 15 mm.</li>
<li>Latihan mengubah: Apa dampak sekunder tanpa offset terhadap iluminasi tepi medan pada sistem f/4?</li>
</ul>
<h4>Batas Cakupan</h4><p>Kolimasi sekunder dan primer dibahas pada Subbab 13.B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan desain primer 6.A menuju desain tabung Newton pada Subbab 6.C.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 4 (§4.4) &amp; Bab 18 (§18.2). 2) Jean Texereau (1984), <em>How to Make a Telescope</em>, Ed. 2, Bab IV.</p>
</details>
<details>
<summary><h3>C. Baffling Tabung Terbuka, Bidang Terang Penuh, dan Focuser</h3></summary>
<p><strong>Catatan:</strong> Cegah cahaya samping pada Newton terbuka; tentukan diameter tabung dan focuser.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung diameter tabung bebas vinyet dan rancang penyekat seberang focuser.</p>
<h4>Poin bahasan</h4><p>D<sub>tabung</sub> ≥ D + 2·l<sub>mulut</sub>·tan(θ<sub>max</sub>) mencegah pemotongan sinar di mulut tabung; Cegah cahaya bocor dari dinding seberang focuser dan belakang cermin primer; Gunakan shroud pada truss-tube dan flocking beludru hitam seberang focuser; Pilih Rack-and-Pinion atau Crayford 1,25 inci atau 2 inci; periksa in-travel.</p>
<h4>Definisi &amp; notasi</h4><p>D: diameter primer (mm); L<sub>mulut</sub>: jarak mulut tabung dari primer (mm); θ<sub>max</sub>: setengah medan maksimum (rad).</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan tabung Newton dan focuser bebas vinyet:</p>
<ul>
<li>Tentukan θ<sub>max</sub> = (d<sub>field_stop_max</sub> / 2) / f<sub>mm</sub>.</li>
<li>Hitung D<sub>tabung_min</sub> = D + 2·(f − l)·tan(θ<sub>max</sub>) + kelonggaran aliran udara 20–30 mm.</li>
<li>Pasang penyekat atau flocking hitam seberang focuser agar mata tak melihat dinding mengilap.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Newton D = 200 mm, f = 1.000 mm, okuler 2 inci ber-field-stop 42 mm: θ<sub>max</sub> = 21 / 1.000 = 0,021 rad (1,20°). Jika mulut tabung 950 mm di depan primer, lebar berkas tepi = 200 + 2 × 950 × 0,021 = 200 + 39,9 = 239,9 mm. Tambahkan kelonggaran termal 20 mm; diameter dalam ideal 260 mm (radius 130 mm).</p>
<ul>
<li>Latihan meniru: Hitung diameter minimum termasuk kelonggaran 20 mm untuk Newton D = 300 mm, f = 1.500 mm, jarak mulut 1.350 mm, dan field stop 46 mm.</li>
<li>Latihan mengubah: Mengapa truss-tube perlu light shroud saat mengamati dekat lampu jalan?</li>
</ul>
<h4>Batas Cakupan</h4><p>Arus konveksi termal dibahas di Subbab 14.E.</p>
<h4>Keterkaitan</h4><p>Melengkapi tabung Newton setelah geometri sekunder 6.B dan sebelum dudukan Dobsonian 6.D.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 18 (§18.2). 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 5.</p>
</details>
<details>
<summary><h3>D. Desain Dobsonian: Bantalan Teflon-Ebony Star dan Efisiensi Bukaan</h3></summary>
<p><strong>Catatan:</strong> Dudukan alt-azimut Dobson berpusat gravitasi rendah; gesekan statis dan kinetis hampir setara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung torsi kotak ayun dan memahami bantalan alt-azimut bebas stiction.</p>
<h4>Poin bahasan</h4><p>John Dobson mengganti dudukan ekuatorial berat dengan kotak kayu alt-azimut dan bantalan altitude besar; Teflon (PTFE) dan laminat bertekstur (Ebony Star / FRP) memberi μ<sub>statis</sub> ≈ μ<sub>kinetis</sub> ≈ 0,05–0,08, mengurangi hentakan awal; Tempatkan pusat gravitasi tabung; seimbangkan pergantian okuler 2 inci (1 kg) ke okuler ringan; Dobsonian 200–300 mm populer untuk deep-sky visual: murah dan portabel.</p>
<h4>Definisi &amp; notasi</h4><p>μ<sub>s</sub> dan μ<sub>k</sub>: koefisien gesek statis dan kinetis; R<sub>alt</sub> (mm): jari-jari bantalan altitude; τ<sub>gesek</sub> = μ·W·R<sub>alt</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>Kesetimbangan dan rancangan torsi bantalan:</p>
<ul>
<li>Tentukan pusat massa OTA dengan okuler rata-rata dan finderscope; pasang bantalan ketinggian di titik itu.</li>
<li>Pilih R<sub>alt</sub> ≥ 0,6·D untuk menahan perubahan berat okuler.</li>
<li>Hitung τ<sub>tahan</sub> = μ<sub>s</sub>·W<sub>OTA</sub>·R<sub>alt</sub> / cos(45°); pastikan melebihi Δm<sub>okuler</sub>·g·l<sub>focuser</sub>.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Dobsonian 250 mm f/5, W<sub>OTA</sub> = 15 kg (147,15 N), bertumpu pada dua bantalan Teflon bersudut 45° dari vertikal. Gaya normal total N = 147,15 / cos 45° = 208,1 N. Untuk R<sub>alt</sub> = 150 mm (0,15 m) dan μ<sub>s</sub> = 0,07, τ<sub>tahan</sub> = 0,07 × 208,1 × 0,15 = 2,185 N·m. Pada jarak focuser 0,60 m, perubahan berat okuler maksimum Δm = 2,185 / (9,81 × 0,60) = 0,37 kg sebelum tabung menukik.</p>
<ul>
<li>Latihan meniru: Hitung selisih berat okuler yang tertahan pada jarak 0,60 m jika R<sub>alt</sub> = 220 mm.</li>
<li>Latihan mengubah: Mengapa roller bearing tanpa peredam gesek kurang nyaman untuk gerakan tangan pada azimut Dobsonian?</li>
</ul>
<h4>Batas Cakupan</h4><p>Pelacakan dan rotasi medan alt-azimut terkomputerisasi dibahas di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menghubungkan desain tabung Newton 6.C dan mekanika Dobsonian dengan batas koma pada Subbab 6.E.</p>
<p><strong>Sumber:</strong> 1) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 5 &amp; Bab 7. 2) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 3.</p>
</details>
<details>
<summary><h3>E. Kompromi Optik Newton: Koma pada f/4–f/5 dan Kebutuhan Korektor Koma</h3></summary>
<p><strong>Catatan:</strong> Medan tajam Newton cepat dan perluasan bidang oleh korektor koma.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai batas pembesaran dan medan saat koma tampak serta fungsi korektor dua/empat elemen, misalnya Paracorr.</p>
<h4>Poin bahasan</h4><p>f/4: tabung pendek, medan lebar, tetapi bidang bebas koma hanya 1,4 mm; Korektor Ross/Paracorr menambahkan koma berlawanan, minim perubahan fokus; faktor Paracorr 1,15×; Perhitungkan backfocus dan sensitivitas kolimasi pada f/4; f/4 umumnya perlu korektor; f/6–f/8 nyaman untuk visual tanpanya.</p>
<h4>Definisi &amp; notasi</h4><p>Faktor korektor k<sub>koma</sub> (misal 1,0× atau 1,15×); fokus efektif f<sub>eff</sub> = k<sub>koma</sub>·f; ukuran bidang bebas koma terkoreksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Menilai kebutuhan korektor koma Newton:</p>
<ul>
<li>Hitung diameter bidang bebas koma bawaan: d<sub>DL</sub> = 0,022·N³ mm.</li>
<li>Bandingkan d<sub>DL</sub> dengan field stop okuler terlebar.</li>
<li>Jika d<sub>field_stop</sub> &gt; 3·d<sub>DL</sub> dan AFOV lebar (≥ 68°), pertimbangkan korektor; hitung f<sub>eff</sub> = k<sub>koma</sub>·f.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Newton 300 mm f/4 (f = 1.200 mm): d<sub>DL</sub> = 0,022 × 64 = 1,41 mm. Okuler 21 mm 100° memiliki field stop 36,2 mm (25× lebih lebar). Korektor k = 1,15× menghasilkan f<sub>eff</sub> = 1,15 × 1.200 = 1.380 mm (f/4,6) dan memperluas bidang bebas koma melebihi 30 mm, sehingga bintang tepi kembali bulat.</p>
<ul>
<li>Latihan meniru: Hitung f<sub>eff</sub> dan rasio fokus Newton 200 mm f/4 (f = 800 mm) dengan korektor koma 1,15×.</li>
<li>Latihan mengubah: Mengapa Newton 200 mm f/6 dengan Plössl 32 mm (AFOV 50°, field stop 27 mm) umumnya tidak mendesak memerlukan korektor koma?</li>
</ul>
<h4>Batas Cakupan</h4><p>Adaptasi jarak sensor kamera pada korektor koma tidak dibahas; lihat Buku 11.</p>
<h4>Keterkaitan</h4><p>Penutup: pengantar sistem cermin dua-lengkung Cassegrain pada Bab 7.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 4 (§4.3) &amp; Bab 13 (§13.4). 2) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 9 (§9.2).</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Teleskop Reflektor Cassegrain dan Variannya</h2></summary>
<p><strong>Catatan:</strong> Cassegrain melipat jalur optik dengan sekunder cembung, menghasilkan fokus panjang dalam tabung ringkas. Bab ini membahas varian, baffle, Nasmyth, dan Coudé.</p>
<details>
<summary><h3>A. Cassegrain Klasik: Primer Paraboloid, Sekunder Hiperboloid, dan Amplifikasi</h3></summary>
<p><strong>Catatan:</strong> Jarak cermin, fokus belakang, amplifikasi sekunder.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan fokus efektif, jari-jari sekunder, dan konstanta konik.</p>
<h4>Poin bahasan</h4><p>Primer paraboloid (κ<sub>1</sub> = −1); sekunder hiperboloid cembung (κ<sub>2</sub> &lt; −1); Amplifikasi m = f<sub>eff</sub> / f<sub>1</sub> = s<sub>2</sub> / s<sub>1</sub>, umumnya 3×–5×; Tabung ringkas memberi fokus panjang, biasanya f/10–f/16; Koma luar sumbu setara paraboloid berfokus f<sub>eff</sub>; kelengkungan medan lebih kuat.</p>
<h4>Definisi &amp; notasi</h4><p>f<sub>1</sub>: fokus primer; s<sub>1</sub>: sekunder–fokus primer; s<sub>2</sub>: sekunder–fokus sistem; d = f<sub>1</sub> − s<sub>1</sub>; m = s<sub>2</sub>/s<sub>1</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul>
<li>Fokus efektif: f<sub>eff</sub> = m × f<sub>1</sub>.</li>
<li>Jari-jari sekunder: R<sub>2</sub> = 2·s<sub>1</sub>·s<sub>2</sub> / (s<sub>2</sub> − s<sub>1</sub>).</li>
<li>Konstanta konik: κ<sub>2</sub> = −[(m + 1) / (m − 1)]².</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Cassegrain D = 250 mm, primer f<sub>1</sub> = 750 mm (f/3), sekunder s<sub>1</sub> = 200 mm di depan fokus primer (d = 550 mm), fokus sistem b = 150 mm di belakang primer (s<sub>2</sub> = 550 + 150 = 700 mm). Maka m = 700 / 200 = 3,5×; f<sub>eff</sub> = 3,5 × 750 = 2.625 mm (f/10,5). R<sub>2</sub> = (2 × 200 × 700) / (700 − 200) = 280.000 / 500 = 560 mm; κ<sub>2</sub> = −[(3,5 + 1) / (3,5 − 1)]² = −(4,5 / 2,5)² = −3,24.</p>
<ul>
<li>Latihan meniru: Hitung f<sub>eff</sub>, R<sub>2</sub>, κ<sub>2</sub> untuk f<sub>1</sub> = 1.000 mm, s<sub>1</sub> = 250 mm, s<sub>2</sub> = 1.000 mm.</li>
<li>Latihan mengubah: Mengapa primer Cassegrain klasik dapat diuji sebagai Newton, tetapi sekundernya sulit diuji mandiri?</li>
</ul>
<h4>Batas Cakupan</h4><p>Varian aplanatik dua-hiperboloid: Subbab 7.B.</p>
<h4>Keterkaitan</h4><p>Dari Bab 6 ke Cassegrain bebas koma (Subbab 7.B).</p>
<p><strong>Sumber:</strong> 1) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 6 (§6.1–6.2). 2) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 6 (§6.1–6.2).</p>
</details>
<details>
<summary><h3>B. Ritchey-Chrétien (RC): Eliminasi Koma dengan Dua Hiperboloid</h3></summary>
<p><strong>Catatan:</strong> Dua hiperboloid RC menghilangkan aberasi sferis dan koma.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung konstanta konik RC; jelaskan astigmatisme dan kelengkungan medan.</p>
<h4>Poin bahasan</h4><p>Syarat aplanatik: aberasi sferis dan koma orde ketiga nol; Kedua cermin hiperboloid; κ<sub>1</sub> &lt; −1, κ<sub>2</sub> lebih negatif daripada Cassegrain klasik; Astigmatisme luar sumbu dan kelengkungan medan tersisa; medan lebar perlu <em>field flattener</em>; Digunakan di observatorium modern: Keck, VLT, HST.</p>
<h4>Definisi &amp; notasi</h4><p>κ<sub>1</sub>, κ<sub>2</sub>: konstanta konik primer, sekunder; rasio obstruksi: sekunder dan baffle; β = b / f<sub>1</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul>
<li>Tentukan m = f<sub>eff</sub> / f<sub>1</sub> dan β = b / f<sub>1</sub>.</li>
<li>Primer (Schroeder §6.3): κ<sub>1</sub> = −1 − 2·(1 + β) / [m²·(m − β)].</li>
<li>Sekunder: κ<sub>2</sub> = −[(m + 1)/(m − 1)]² − 2·m·(m + 1) / [(m − β)·(m − 1)³].</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>RC D = 200 mm f/8 (f<sub>eff</sub> = 1.600 mm), f<sub>1</sub> = 600 mm (f/3), b = 180 mm (β = 0,30), m = 2,667: κ<sub>1</sub> = −1 − 2·(1,30)/[2,667²·(2,667 − 0,30)] = −1,154; κ<sub>2</sub> = −(3,667/1,667)² − 2·(2,667)·(3,667)/[2,367·1,667³] = −6,623. Koma nol di seluruh medan; astigmatisme ~1,8″ pada sudut medan 0,25°.</p>
<ul>
<li>Latihan meniru: Bandingkan κ<sub>1</sub> Cassegrain klasik (−1,000) dan RC (−1,154); jelaskan dampak primer RC saja sebagai Newton.</li>
<li>Latihan mengubah: Mengapa RC tanpa perata medan menghasilkan bintang sedikit lonjong di tepi medan lebar?</li>
</ul>
<h4>Batas Cakupan</h4><p>Uji dan penyelarasan cermin hiperboloid: Subbab 13.C.</p>
<h4>Keterkaitan</h4><p>RC mengatasi koma Cassegrain klasik (7.A); bandingkan dengan Dall-Kirkham (7.C).</p>
<p><strong>Sumber:</strong> 1) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 6 (§6.3). 2) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 6 (§6.3).</p>
</details>
<details>
<summary><h3>C. Dall-Kirkham (DK): Primer Elipsoid dan Sekunder Sferis</h3></summary>
<p><strong>Catatan:</strong> Sekunder sferis menekan biaya fabrikasi dan toleran desenter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung κ primer DK dan nilai koma terhadap medan tajam.</p>
<h4>Poin bahasan</h4><p>Primer elipsoid prolata (−1 &lt; κ<sub>1</sub> &lt; 0); sekunder sferis (κ<sub>2</sub> = 0); Sekunder mudah dibuat, toleran pergeseran lateral; tanpa sumbu optik unik; Koma luar sumbu sekitar 3×–5× Cassegrain klasik pada f-ratio sama; Untuk planet, Bulan, dan bintang ganda di pusat medan sempit.</p>
<h4>Definisi &amp; notasi</h4><p>κ<sub>1</sub> elipsoid biasanya −0,5 hingga −0,8; κ<sub>2</sub> = 0; f<sub>eff</sub> = m·f<sub>1</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul>
<li>Pilih amplifikasi m = s<sub>2</sub> / s<sub>1</sub> dan rasio k = s<sub>1</sub> / f<sub>1</sub>.</li>
<li>Konstanta primer elipsoid (Schroeder §6.4, κ<sub>2</sub> = 0): κ<sub>1</sub> = −1 + k·(m + 1)²·(m − 1) / m³.</li>
<li>Evaluasi lebar bidang bebas koma; jauh lebih sempit daripada Cassegrain klasik.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>DK D = 250 mm f/15 (f<sub>eff</sub> = 3.750 mm), primer f/4 (f<sub>1</sub> = 1.000 mm, s<sub>1</sub> = 250 mm, k = 0,25, m = 3,75), sekunder sferis (κ<sub>2</sub> = 0, R<sub>2</sub> = 681,8 mm), primer elipsoid κ<sub>1</sub> = −1 + 0,25·(4,75²·2,75)/3,75³ = −0,706. Strehl sumbu &gt; 0,98; pada 6′ dari pusat, koma melampaui 2″, tetapi memadai untuk Jupiter (45″ = 0,75′).</p>
<ul>
<li>Latihan meniru: Hitung ukuran linier citra Jupiter (45″) pada bidang fokus DK f = 3.750 mm; bandingkan dengan zona tajam pusat.</li>
<li>Latihan mengubah: Mengapa <em>Corrected Dall-Kirkham</em> (CDK) menambahkan kelompok lensa korektor di baffle belakang?</li>
</ul>
<h4>Batas Cakupan</h4><p>Desain CDK multi-lensa tidak dirinci; prinsip korektor medan di Bab 8.D.</p>
<h4>Keterkaitan</h4><p>Melengkapi keluarga Cassegrain (7.A–7.B), sebelum baffle pada Subbab 7.D.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 6 (§6.4). 2) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 6 (§6.4).</p>
</details>
<details>
<summary><h3>D. Penyekat Sekunder dan Tabung Pusat (Baffle Tube) pada Cassegrain</h3></summary>
<p><strong>Catatan:</strong> Baffle mencegah cahaya langit masuk langsung melalui lubang primer ke okuler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan geometri baffle untuk memblokir cahaya nyasar langsung.</p>
<h4>Poin bahasan</h4><p>Lubang primer dapat memperlihatkan langit sekitar sekunder dari okuler; Baffle mencakup corong sekunder dan <em>primary baffle tube</em> di lubang primer; Nol kebocoran: garis tepi corong–tabung pusat jatuh di luar bidang terang penuh; Dimensi baffle menyeimbangkan blokir cahaya nyasar dan obstruksi sentral.</p>
<h4>Definisi &amp; notasi</h4><p>d<sub>0</sub>: diameter bidang terang penuh; L<sub>p</sub>: panjang tabung pusat; D<sub>p</sub>: diameter depan; D<sub>s</sub>: diameter corong sekunder (mm).</p>
<h4>Rumus &amp; prosedur</h4><ul>
<li>Tentukan d<sub>0</sub> dan diameter minimum tabung pusat tanpa vinyet berkas sekunder.</li>
<li>Tarik batas cahaya nyasar dari tepi bidang terang melalui bibir tabung pusat.</li>
<li>Pastikan garis mengenai sisi dalam corong (D<sub>s</sub>), bukan langit terbuka.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Cassegrain D = 250 mm f/12 (f<sub>eff</sub> = 3.000 mm), fokus belakang 200 mm di belakang primer, bidang terang penuh d<sub>0</sub> = 30 mm, dan tabung pusat L<sub>p</sub> = 280 mm di depan primer (jarak total dari fokus = 480 mm). Berkas di mulut tabung: 30 + (250? bukan: berkas konvergen f/12 pada jarak 480 mm berdiameter 480/12 = 40 mm, ditambah proyeksi tepi medan ≈ 25 mm → D<sub>p</sub> = 65 mm). Corong sekunder D<sub>s</sub> = 82 mm memblokir cahaya langit langsung di bibir tabung.</p>
<ul>
<li>Latihan meniru: Hitung lebar berkas aksial f/10 pada jarak 400 mm di depan fokus untuk memperkirakan diameter minimum baffle pusat.</li>
<li>Latihan mengubah: Mengapa corong sekunder lebih lebar meningkatkan obstruksi sentral dan menurunkan kontras MTF?</li>
</ul>
<h4>Batas Cakupan</h4><p>Baffle refraktor dan Newton dibahas di Subbab 5.D dan 6.C.</p>
<h4>Keterkaitan</h4><p>Terkait geometri Cassegrain (7.A–7.C), kontras visual, dan fokus Nasmyth serta Coudé (7.E).</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 18 (§18.3). 2) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 6 (§6.1).</p>
</details>
<details>
<summary><h3>E. Fokus Nasmyth dan Fokus Coudé pada Reflektor Observatorium Besar</h3></summary>
<p><strong>Catatan:</strong> Berkas teleskop 2–10 meter diarahkan ke instrumen stasioner di sisi dudukan atau ruang bawah tanah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan lintasan Nasmyth dan Coudé serta menghitung kehilangan reflektivitas total.</p>
<h4>Poin bahasan</h4><p>Nasmyth memakai cermin datar ketiga pada 45° untuk mengarahkan berkas melalui sumbu elevasi alt-azimut; Instrumen berat tetap horizontal di <em>Nasmyth platform</em> dan hanya mengalami rotasi bidang; Coudé menyalurkan cahaya dengan cermin datar ke ruang laboratorium terisolasi secara termal dan mekanis; Efisiensi k pantulan: R<sub>tot</sub> = R<sup>k</sup>; R adalah reflektivitas tiap permukaan.</p>
<h4>Definisi &amp; notasi</h4><p>R: reflektivitas permukaan (misalnya 0,88 untuk aluminium baru pada 550 nm); k: jumlah pantulan; T = R<sup>k</sup>.</p>
<h4>Rumus &amp; prosedur</h4><ul>
<li>Tentukan pantulan hingga fokus: Cassegrain k = 2, Nasmyth k = 3, Coudé k = 5–7.</li>
<li>Pilih reflektivitas R pada panjang gelombang target, lalu hitung fraksi foton yang lolos: T = R<sup>k</sup>.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Aluminium standar memiliki R = 0,88 (88%) pada panjang gelombang hijau. Cassegrain (k = 2): 0,88² = 0,774 (77,4%); Nasmyth (k = 3): 0,88³ = 0,681 (68,1%); Coudé (k = 6): 0,88<sup>6</sup> = 0,464 (46,4%). Coudé modern dengan perak terlindungi (R = 0,97) menghasilkan 0,97<sup>6</sup> = 83,3%.</p>
<ul>
<li>Latihan meniru: Hitung transmisi Nasmyth (k = 3) dan Coudé (k = 5) dengan perak dielektrik ber-R = 0,96.</li>
<li>Latihan mengubah: Mengapa teleskop alt-azimut modern berbukaan 8–10 meter lebih memilih Nasmyth daripada Coudé konvensional?</li>
</ul>
<h4>Batas Cakupan</h4><p>Instrumen spektrograf echelle di anjungan Nasmyth atau ruang Coudé tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dan mengantar teleskop katadioptrik pada Bab 8.</p>
<p><strong>Sumber:</strong> 1) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.19.2). 2) Pierre Léna dkk. (2012), <em>Observational Astrophysics</em>, Ed. 3, Bab 5 (§5.2).</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Teleskop Katadioptrik: Schmidt, Maksutov, dan Hibrida</h2></summary>
<p><strong>Catatan:</strong> Teleskop katadioptrik memadukan korektor depan dan cermin belakang dalam tabung pendek. Bab ini membahas Schmidt, SCT, Maksutov, koreksi medan, dan manajemen termal.</p>
<details>
<summary><h3>A. Pelat Korektor Schmidt dan Kamera Schmidt Klasik</h3></summary>
<p><strong>Catatan:</strong> Prinsip Bernhard Schmidt (1930): pelat asferis tipis di pusat kelengkungan cermin sferis mengoreksi aberasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan stop bukaan di pusat kelengkungan 2f dan profil korektor Schmidt.</p>
<h4>Poin bahasan</h4><p>Cermin sferis simetris, tanpa sumbu optik tunggal, dengan stop di pusat kelengkungan R = 2f; Pelat Schmidt berprofil gelombang kuartik (<em>fourth-order aspheric</em>) pada z = 2f mengoreksi aberasi sferis primer; Zona netral pada radius ≈ 0,707·R<sub>pelat</sub> (atau 0,866·R<sub>pelat</sub>) meminimalkan sferokromatisme; Bidang fokus melengkung, R<sub>P</sub> = f, di tengah tabung.</p>
<h4>Definisi &amp; notasi</h4><p>Jari-jari cermin R = 2f; panjang tabung ≈ 2f; profil pelat Δt(r) ∝ (r⁴ − k·r²·R<sub>pelat</sub>²).</p>
<h4>Rumus &amp; prosedur</h4><p>Dimensi kamera Schmidt klasik:</p>
<ul>
<li>Tetapkan diameter pelat korektor D<sub>pelat</sub> dan panjang fokus f.</li>
<li>Gunakan cermin primer sferis berjari-jari R = 2f; tempatkan korektor 2f di depannya.</li>
<li>Hindari vinyet pada θ<sub>max</sub> dengan D<sub>primer</sub> = D<sub>pelat</sub> + 4·f·tan(θ<sub>max</sub>).</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Kamera Schmidt: D<sub>pelat</sub> = 300 mm, f = 750 mm (f/2,5), medan penuh 2·θ<sub>max</sub> = 6° (θ<sub>max</sub> = 3°). Jarak pelat–primer R = 2f = 1.500 mm. Agar berkas tepi medan 3° terpantul penuh, D<sub>primer</sub> = 300 + 4 × 750 × tan(3°) = 300 + 3.000 × 0,05241 = 457,2 mm.</p>
<ul>
<li>Latihan meniru: Hitung diameter primer jika D<sub>pelat</sub> = 200 mm, f = 500 mm, dan θ<sub>max</sub> = 2,5°.</li>
<li>Latihan mengubah: Mengapa kamera Schmidt murni tidak praktis untuk pengamatan visual langsung?</li>
</ul>
<h4>Batas Cakupan</h4><p>Modifikasi Cassegrain dengan fokus di belakang primer dibahas pada Subbab 8.B.</p>
<h4>Keterkaitan</h4><p>Prinsip katadioptrik ini mendasari pembahasan SCT komersial pada Subbab 8.B.</p>
<p><strong>Sumber:</strong> 1) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 7 (§7.1–7.3). 2) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 7 (§7.1–7.3).</p>
</details>
<details>
<summary><h3>B. Schmidt-Cassegrain (SCT): Pelat Asferis, Fokus Bergerak, dan Kompromi</h3></summary>
<p><strong>Catatan:</strong> SCT memendekkan tabung dengan pelat Schmidt dekat primer; fokus diatur dengan menggeser primer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung pengaruh pergeseran primer pada panjang fokus efektif; jelaskan koma sisa dan kelengkungan medan.</p>
<h4>Poin bahasan</h4><p>SCT, berbeda dari kamera Schmidt, memakai primer sferis f/2 dan sekunder cembung sferis/asferis dengan amplifikasi 5×; Fokus internal menggeser primer, mengubah s<sub>1</sub> dan rentang fokus belakang; Pergeseran primer Δd mengubah panjang fokus efektif sekitar Δf<sub>eff</sub> ≈ m²·Δd; SCT standar: obstruksi sentral 32–38%, koma setara Newton f/10, medan sangat melengkung.</p>
<h4>Definisi &amp; notasi</h4><p>Primer: fokus f<sub>1</sub> (umumnya f/2); sekunder: amplifikasi m (umumnya 5×); Δs<sub>2</sub> ≈ (m² + 1)·Δd.</p>
<h4>Rumus &amp; prosedur</h4><p>Perubahan panjang fokus efektif saat SCT difokuskan:</p>
<ul>
<li>Tentukan amplifikasi sekunder: m = f<sub>eff</sub> / f<sub>1</sub>.</li>
<li>Ukur perubahan posisi fokus belakang Δs<sub>2</sub>, misalnya saat menambah diagonal 2 inci atau pereduksi fokus.</li>
<li>Hitung pergeseran primer Δd ≈ Δs<sub>2</sub> / (m² + 1), lalu perubahan rasio fokus efektif.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>SCT D = 203 mm (8 inci) f/10 (f<sub>eff</sub> = 2.032 mm, primer f<sub>1</sub> = 406 mm, m = 5×); diagonal 2 inci memperpanjang fokus belakang Δs<sub>2</sub> = +60 mm. Primer bergeser Δd ≈ 60 / (5² + 1) = 2,31 mm mendekati sekunder. Jarak objek virtual s<sub>1</sub> bertambah; fokus efektif memanjang sekitar +150 hingga +200 mm (menjadi ~2.200 mm atau ~f/10,8).</p>
<ul>
<li>Latihan meniru: SCT f/10 (m = 5), fokus belakang bertambah 104 mm karena binoviewer; hitung pergeseran primer.</li>
<li>Latihan mengubah: Mengapa pergeseran primer terlalu jauh dari posisi desain dapat memunculkan aberasi sferis pada SCT?</li>
</ul>
<h4>Batas Cakupan</h4><p>Medan datar: Subbab 8.D; <em>mirror flop</em>: Subbab 8.E.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pelat Schmidt 8.A dengan SCT komersial, sebelum perbandingan Maksutov 8.C.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 8 (§8.1–8.3). 2) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 8 (§8.2).</p>
</details>
<details>
<summary><h3>C. Maksutov-Cassegrain (Mak): Meniskus Sferis dan Kontras Tinggi</h3></summary>
<p><strong>Catatan:</strong> Permukaan sferis Mak mengoreksi aberasi sferis dan mempertajam kontras planet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan Gregory-Maksutov (<em>aluminized spot</em>) dan Rumak-Maksutov, serta menghitung obstruksi.</p>
<h4>Poin bahasan</h4><p>Meniskus negatif tebal mengimbangi aberasi sferis primer melalui permukaan luar lebih melengkung atau konsentris; Gregory-Maksutov memakai bintik aluminium pada meniskus sebagai sekunder tanpa dudukan; obstruksi 22–28%; Rumak (Rutten-Maksutov) memakai sekunder terpisah berkelengkungan bebas, menghasilkan medan lebih datar dan bebas koma; Rasio fokus f/12–f/15 dan massa meniskus menjadi kompromi, terutama pada bukaan &gt; 180 mm.</p>
<h4>Definisi &amp; notasi</h4><p>Mak standar: rasio fokus f/12–f/15, ketebalan meniskus t<sub>m</sub> ≈ 0,08–0,10·D, obstruksi Gregory-Mak ε ≈ 0,24–0,28.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kinerja Maksutov-Cassegrain dan SCT:</p>
<ul>
<li>Hitung obstruksi sentral ε = d<sub>spot</sub> / D dan diameter kontras efektif D − d<sub>spot</sub>.</li>
<li>Bandingkan rasio fokus N (f/12–f/15 versus f/10) dan panjang fokus okuler untuk pembesaran planet.</li>
<li>Nilai massa meniskus dan pendinginan termal dibandingkan pelat Schmidt tipis.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Mak D = 150 mm f/12 (f = 1.800 mm), bintik sekunder 40 mm: ε = 40 / 150 = 0,267 atau 26,7%, luas terhalang 7,1%, diameter kontras efektif D − d<sub>spot</sub> = 110 mm. SCT 150 mm f/10, rumah sekunder 56 mm: ε = 37,3%, luas terhalang 13,9%, D<sub>kontras</sub> = 94 mm. Mak 150 mm melampaui kontras frekuensi menengah SCT dan memberi cakram Airy lebih bersih saat <em>seeing</em> baik.</p>
<ul>
<li>Latihan meniru: Hitung ε, persentase luas terhalang, dan D<sub>eff</sub> Mak 180 mm f/15 dengan bintik sekunder 42 mm.</li>
<li>Latihan mengubah: Mengapa Maksutov-Cassegrain jarang diproduksi massal dengan bukaan di atas 200 mm?</li>
</ul>
<h4>Batas Cakupan</h4><p>Pendinginan meniskus tebal dibahas pada Subbab 8.E.</p>
<h4>Keterkaitan</h4><p>Bandingkan meniskus sferis dengan pelat asferis SCT 8.B, sebelum koreksi medan 8.D.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 9–10 (§9.1–10.3). 2) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 3.</p>
</details>
<details>
<summary><h3>D. Varian Koreksi Medan Datar: EdgeHD, ACF, dan Astrograph Cepat</h3></summary>
<p><strong>Catatan:</strong> Desain katadioptrik modern mengoreksi koma dan kelengkungan medan SCT, menajamkan citra hingga tepi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bedakan ACF, EdgeHD, dan RASA/Hyperstar menurut optik dan posisi fokus.</p>
<h4>Poin bahasan</h4><p>Advanced Coma-Free (ACF): mirip Ritchey-Chrétien, bebas koma, tetapi medan masih melengkung; Aplanatic EdgeHD mempertahankan SCT f/10; dua lensa di baffle primer meratakan bidang dan mengoreksi koma; Astrograph RASA/Hyperstar melepas sekunder; korektor di depan fokus primer f/2; Medan datar bermanfaat untuk okuler ultra-lebar 82°–100°.</p>
<h4>Definisi &amp; notasi</h4><p>Lingkaran citra tajam EdgeHD 8–14 inci umumnya 42 mm; <em>backfocus</em> ialah jarak tetap dari ulir belakang.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih varian katadioptrik sesuai kebutuhan medan:</p>
<ul>
<li>Pilih bidang datar 42 mm (EdgeHD/CDK) atau koreksi koma zona tengah (ACF).</li>
<li>Atur <em>backfocus</em> untuk kinerja perata internal: 133,35 mm pada EdgeHD 800; 146 mm pada EdgeHD 1100.</li>
<li>Pada RASA f/2, korektor mendukung fokus primer, bukan okuler visual.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>EdgeHD 203 mm (f/10, f = 2.032 mm) memakai dua lensa perata dalam baffle; lingkaran citra datar 42 mm (TFOV = 42 × 206,265 / 2.032 / 3.600 = 1,18°), bercak bintang tepi di bawah ~1,5″. SCT standar seukuran tanpa korektor menghasilkan bercak di atas 12″ akibat koma dan kelengkungan medan pada jarak 21 mm dari sumbu.</p>
<ul>
<li>Latihan meniru: Hitung sudut TFOV maksimum lingkaran citra datar 42 mm pada EdgeHD 280 mm f/10 (f = 2.800 mm).</li>
<li>Latihan mengubah: Mengapa lensa perata internal EdgeHD mewajibkan jarak <em>backfocus</em> tetap, tidak seperti SCT standar?</li>
</ul>
<h4>Batas Cakupan</h4><p>Ukuran piksel dan konfigurasi kamera RASA/EdgeHD dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan pembahasan SCT 8.B sebelum kendala termal dan mekanik katadioptrik di 8.E.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 12–13 (§12.2, §13.2). 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 5.</p>
</details>
<details>
<summary><h3>E. Manajemen Termal Tabung Tertutup, Kondensasi (Dew), dan Mirror Flop</h3></summary>
<p><strong>Catatan:</strong> Katadioptrik lambat mendingin; embun muncul di pelat depan dan cermin primer dapat bergeser.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkirakan waktu aklimatisasi dan daya pemanas, serta mencegah <em>image shift</em> dan <em>mirror flop</em>.</p>
<h4>Poin bahasan</h4><p>Udara hangat di atas primer membentuk sel konveksi dan menurunkan ketajaman; Ventilasi berfilter (<em>Tempest/Lymax cooler</em>) dan isolasi (<em>Reflectix</em>) mengendalikan suhu; Radiasi ke langit mendinginkan pelat di bawah titik embun; gunakan <em>dew shield</em> dan <em>dew heater</em>; <em>Image shift</em> terjadi saat fokus, <em>mirror flop</em> saat melewati meridian; kunci cermin atau pasang Crayford.</p>
<h4>Definisi &amp; notasi</h4><p>ΔT: selisih suhu cermin-udara (°C); P<sub>dew</sub>: daya pemanas (Watt); L<sub>shield</sub> ≈ 1,5·D.</p>
<h4>Rumus &amp; prosedur</h4><p>Kendalikan embun dan pergeseran cermin:</p>
<ul>
<li>Pelindung sepanjang 1,5× diameter korektor mengurangi lebih dari 50% sudut pandang radiatif kaca ke langit dingin.</li>
<li>Pada kelembapan nisbi &gt; 80%, gunakan pemanas ~2–5 W untuk 200 mm; jaga kaca 1–2 °C di atas suhu sekitar.</li>
<li>Fokus SCT/Mak melawan gravitasi (berlawanan jarum jam pada kebanyakan model) agar cermin stabil.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>SCT 203 mm pada malam tropis 24 °C, kelembapan nisbi 88%, memiliki titik embun 21,9 °C. Dalam 30 menit, pendinginan radiatif pelat Schmidt menurunkan suhu kaca 3–4 °C di bawah udara (20,5 °C &lt; 21,9 °C), memicu embun pekat. Pelindung 300 mm dan pemanas 3,5 W (0,29 A pada 12 V) menjaga kaca 23,5 °C, mencegah embun tanpa turbulensi panas di depan bukaan.</p>
<ul>
<li>Latihan meniru: Hitung arus baterai 12 V untuk sabuk pemanas 4,8 W selama 5 jam pengamatan (Wh dan Ah).</li>
<li>Latihan mengubah: Mengapa fokus SCT searah turunnya cermin dapat menggeser citra bintang beberapa menit kemudian?</li>
</ul>
<h4>Batas Cakupan</h4><p>Fisika <em>tube seeing</em> dibahas pada Subbab 14.E.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengantar okuler pada Bab 9.</p>
<p><strong>Sumber:</strong> 1) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 5 &amp; Bab 7. 2) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.24).</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Lensa Okuler (Eyepiece) dan Aksesori Perubah Fokus</h2></summary>
<p><strong>Catatan:</strong> Okuler menentukan pembesaran, medan nyata, kenyamanan mata, dan transmisi. Bab ini membahas desain, field stop, eye relief, Barlow, dan reducer.</p>
<details>
<summary><h3>A. Desain Okuler Klasik: Huygens, Ramsden, Kellner, dan Orthoscopic Abbe</h3></summary>
<p><strong>Catatan:</strong> Desain klasik 2–4 elemen: tolok ukur ketajaman sumbu dan minim pantulan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan susunan elemen dan fokus internal Huygens, Ramsden, Kellner, serta Abbe Orthoscopic.</p>
<h4>Poin bahasan</h4><p>Huygens (H): okuler negatif dua-lensa, fokus internal, medan 30°–35°; cocok untuk teleskop f/12 ke atas; Ramsden (R) dan Kellner (K, tiga elemen akromat): medan 40°–45°; fokus luar untuk pemasangan retikel; Abbe Orthoscopic: triplet terekat dan lensa mata tunggal; AFOV 42°–45°, distorsi rendah, cocok untuk pengamatan planet; Panjang fokus memengaruhi eye relief; Abbe umumnya sekitar 0,75–0,8·f<sub>e</sub>.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi: jumlah elemen/kelompok, AFOV (derajat), panjang fokus okuler f<sub>e</sub> (mm), eye relief ER (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Nilai kecocokan berdasarkan rasio fokus, pembesaran, dan eye relief.</p>
<ul>
<li>Periksa rasio fokus N: Huygens dan Ramsden tidak cocok untuk N &lt; 10 karena astigmatisme dan koma okuler.</li>
<li>Hitung M = f<sub>obj</sub> / f<sub>e</sub>; perkirakan ER Abbe Orthoscopic: ER ≈ 0,8·f<sub>e</sub>.</li>
<li>Untuk ER &lt; 5 mm, pertimbangkan Barlow dengan okuler berfokus lebih panjang.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Pada refraktor planet D = 100 mm f/12 (f = 1.200 mm), Abbe Orthoscopic 6 mm memberi M = 1.200 / 6 = 200×, pupil keluar 0,50 mm, dan hanya 4 permukaan udara-kaca. ER ≈ 0,8 × 6 = 4,8 mm, sehingga bulu mata hampir menyentuh kaca. Abbe 12 mm (ER ≈ 9,6 mm) dengan Barlow 2× memberi 200× lebih nyaman.</p>
<ul>
<li>Latihan meniru: Hitung M, pupil keluar, dan perkiraan ER untuk Abbe Ortho 9 mm pada Mak 150 mm f/12 (f = 1.800 mm).</li>
<li>Latihan mengubah: Mengapa Huygens lebih sulit dipasangi retikel daripada Kellner?</li>
</ul>
<h4>Batas Cakupan</h4><p>Plössl simetris dan okuler ultra-lebar dibahas pada Subbab 9.B.</p>
<h4>Keterkaitan</h4><p>Desain klasik menjadi fondasi pemahaman okuler modern pada Subbab 9.B.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 15 (§15.1–15.2). 2) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 6.</p>
</details>
<details>
<summary><h3>B. Desain Okuler Modern: Plössl, Erfle, dan Okuler Bidang Ultra-Lebar</h3></summary>
<p><strong>Catatan:</strong> Desain modern memadukan medan 50°–100°+ dan ketajaman tepi pada teleskop f/4–f/5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan Plössl, Erfle, dan desain negatif-positif Nagler/Ethos untuk teleskop cepat.</p>
<h4>Poin bahasan</h4><p>Plössl simetris: 4 elemen, 2 doublet akromat; AFOV 50°–52°, eye relief ≈ 0,7·f<sub>e</sub>; Erfle: 5–6 elemen, AFOV 60°–68°; nyaman di f/10, astigmatisme tepi di f/5; Nagler/Ethos: 6–9 elemen; kelompok negatif Smyth depan mengumpankan berkas lambat untuk medan 82°–100°; Pelapisan FMC menjaga transmisi &gt; 94% meski cahaya melewati 7–9 elemen kaca.</p>
<h4>Definisi &amp; notasi</h4><p>AFOV: Plössl 50°, Panoptic 68°–70°, Nagler 82°, Ethos 100°. Barrel: 1,25 inci (31,7 mm) atau 2 inci (50,8 mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih arsitektur sesuai rasio fokus dan batas diameter barrel.</p>
<ul>
<li>f/8–f/15: Plössl atau Erfle umumnya tajam hingga dekat tepi.</li>
<li>f/4–f/5: pilih kelompok negatif depan, misalnya Nagler/Delos/Morpheus, untuk mengoreksi astigmatisme tepi.</li>
<li>Okuler fokus panjang ber-AFOV lebar perlu barrel 2 inci; field stop hingga ≈ 46 mm.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Newton D = 250 mm f/5 (f = 1.250 mm): dua okuler memberi M ≈ 60× (f<sub>e</sub> ≈ 21 mm). Plössl 20 mm (AFOV 50°): medan nyata 50° / 62,5 = 0,80°; okuler 21 mm 100°: 100° / 59,5 = 1,68°, atau luas langit 4,4× lebih besar. Field stop okuler 21 mm 100° berdiameter 36,2 mm (&gt; diameter dalam barrel 1,25 inci, 27,5 mm), sehingga perlu barrel 2 inci.</p>
<ul>
<li>Latihan meniru: Hitung M dan perbandingan luas area langit (derajat persegi) untuk Plössl 15 mm (50°) dan okuler 14 mm (82°) pada refraktor f = 700 mm.</li>
<li>Latihan mengubah: Mengapa Erfle 32 mm tajam di SCT f/10, tetapi bintang tepi tampak seperti burung camar di Dobsonian f/4,5?</li>
</ul>
<h4>Batas Cakupan</h4><p>Rumus eksak TFOV dan field stop dibahas di 9.C.</p>
<h4>Keterkaitan</h4><p>Dari desain klasik 9.A menuju perhitungan medan nyata di 9.C.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 15 (§15.2–15.5). 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 6.</p>
</details>
<details>
<summary><h3>C. Medan Pandang Nyata (TFOV), Medan Pandang Semu (AFOV), dan Rumus Field Stop</h3></summary>
<p><strong>Catatan:</strong> TFOV dari AFOV/M atau field stop.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung TFOV dari field stop; kenali deviasi AFOV/M akibat distorsi okuler.</p>
<h4>Poin bahasan</h4><p>Aproksimasi: TFOV ≈ AFOV / M; Presisi: TFOV = 57,296° × (d<sub>FS</sub> / f<sub>obj</sub>); d<sub>FS</sub> ialah diameter field stop; Rumus field stop bebas distorsi bantal atau tong; Batas d<sub>FS</sub>: ≤ 27,5 mm (barrel 1,25 inci); ≤ 46,5 mm (2 inci).</p>
<h4>Definisi &amp; notasi</h4><p>TFOV dan AFOV (derajat); d<sub>FS</sub> (diameter field stop, mm); f<sub>obj</sub> (fokus objektif, mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung TFOV presisi dari field stop, lalu bandingkan dengan aproksimasi.</p>
<ul>
<li>Ambil d<sub>FS</sub> dari spesifikasi pabrikan atau ukur cincin logam dasar okuler.</li>
<li>TFOV<sub>eksak</sub> = (d<sub>FS</sub> / f<sub>obj</sub>) × (180 / π).</li>
<li>Bandingkan dengan TFOV<sub>aproks</sub> = AFOV / M untuk menilai distorsi sudut.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Refraktor f<sub>obj</sub> = 600 mm, okuler 24 mm 68°, barrel 1,25 inci, d<sub>FS</sub> = 27,0 mm: M = 600 / 24 = 25×; TFOV<sub>aproks</sub> = 68° / 25 = 2,72°. TFOV<sub>eksak</sub> = 57,296° × (27,0 / 600) = 2,578°. Selisih 0,14° akibat distorsi bantal ~5,5%; ini TFOV maksimum barrel 1,25 inci pada f = 600 mm.</p>
<ul>
<li>Latihan meniru: Hitung TFOV<sub>eksak</sub> dan TFOV<sub>aproks</sub> untuk teleskop f = 1.200 mm, okuler 31 mm 82°, d<sub>FS</sub> = 42,0 mm.</li>
<li>Latihan mengubah: Berapa TFOV maksimum mutlak (derajat) barrel 2 inci (d<sub>FS</sub> = 46,5 mm) pada SCT f = 2.032 mm?</li>
</ul>
<h4>Batas Cakupan</h4><p>Sensor kamera sebagai pengganti field stop okuler dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Lanjutan desain 9.B; prasyarat eye relief 9.D.</p>
<p><strong>Sumber:</strong> 1) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 6. 2) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 15 (§15.3).</p>
</details>
<details>
<summary><h3>D. Eye Relief, Kidney Beaning, dan Pemilihan Okuler Pengguna Kacamata</h3></summary>
<p><strong>Catatan:</strong> Eye relief menentukan jarak pupil keluar; pergeseran mata dapat menyebabkan blackout berbentuk kacang merah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan ER minimum bagi pengguna kacamata astigmatisme dan mendiagnosis kidney beaning.</p>
<h4>Poin bahasan</h4><p>Eye relief (ER): jarak kaca lensa mata ke bidang pupil keluar; Kacamata silinder memerlukan ER ≥ 15–18 mm agar seluruh field stop terlihat. Rabun murni dapat melepas kacamata dan memfokus ulang; Kidney beaning/blackout terjadi akibat aberasi sferis pupil keluar saat mata bergeser dari bidang pupil; Eyecup lipat atau twist-up membantu menjaga posisi mata.</p>
<h4>Definisi &amp; notasi</h4><p>ER fisik (mm) diukur dari kaca lensa mata; jarak kornea–kacamata umumnya 12–15 mm, dengan toleransi posisi pupil longitudinal.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih okuler berdasarkan koreksi penglihatan, ER efektif, dan posisi mata.</p>
<ul>
<li>Identifikasi astigmatisme signifikan (&gt; 0,75 dioptri), terutama dengan pupil keluar besar (≥ 3 mm).</li>
<li>Pengguna kacamata sebaiknya memilih ER efektif ≥ 15–17 mm setelah dikurangi ceruk lensa.</li>
<li>Jika kidney beaning terjadi pada ER panjang (20 mm), naikkan eyecup agar mata sejajar bidang pupil keluar.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Pengamat berkacamata silinder memiliki jarak kacamata–kornea sekitar 14 mm. Plössl 12 mm (ER ≈ 8,4 mm) menempatkan pupil keluar 5,6 mm di belakang kaca kacamata; hanya sekitar 60% medan tengah terlihat. Desain Long-Eye-Relief (LER) 12 mm dengan ER = 18 mm (ceruk bingkai 2 mm → ER efektif 16 mm) memungkinkan seluruh medan 68° terlihat tanpa melepas kacamata.</p>
<ul>
<li>Latihan meniru: Pengamat memakai Plössl 32 mm (ER = 22 mm) tanpa kacamata dan sering blackout saat menyentuh eyecup karet. Jelaskan penyebab dan solusi.</li>
<li>Latihan mengubah: Mengapa pengguna rabun jauh −3,0 dioptri tanpa astigmatisme tetap melihat tajam melalui okuler ER pendek 6 mm tanpa kacamata?</li>
</ul>
<h4>Batas Cakupan</h4><p>Lensa koreksi dioptri tambahan, seperti Tele Vue Dioptrx, tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melengkapi ergonomi setelah 9.C dan mendahului aksesori pengubah fokus pada 9.E.</p>
<p><strong>Sumber:</strong> 1) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 6. 2) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 15 (§15.3).</p>
</details>
<details>
<summary><h3>E. Lensa Barlow, Telecentric Extender, dan Pereduksi Fokus (Focal Reducer)</h3></summary>
<p><strong>Catatan:</strong> Aksesori mengubah fokus efektif teleskop.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung faktor Barlow/reducer, mengenali extender telesentris, memahami vinyet.</p>
<h4>Poin bahasan</h4><p>Barlow akromat negatif memperpanjang fokus: M<sub>B</sub> = 1 + (d / |f<sub>B</sub>|); d ialah jarak ke bidang fokus okuler; Telecentric Focal Extender empat elemen menjaga berkas sejajar sumbu, faktor tetap, eye relief terkendali; Reducer SCT f/6,3 memperlebar medan nyata: R<sub>red</sub> = 1 − d<sub>2</sub> / f<sub>R</sub>; Barlow menjaga eye relief okuler panjang dan mengurangi aberasi okuler pada teleskop cepat.</p>
<h4>Definisi &amp; notasi</h4><p>f<sub>B</sub> (&lt; 0): fokus Barlow; d: jarak Barlow–bidang fokus baru; f<sub>R</sub> (&gt; 0): fokus reducer; d<sub>2</sub>: jarak reducer–bidang fokus baru (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung faktor dan fokus baru dari jarak kerja aksesori.</p>
<ul>
<li>Ukur d dari elemen negatif Barlow ke bahu atau bidang fokus okuler; M<sub>B</sub> = 1 + d / |f<sub>B</sub>|.</li>
<li>Fokus baru: f<sub>baru</sub> = M<sub>B</sub> × f<sub>obj</sub>.</li>
<li>Reducer: R<sub>red</sub> = 1 − (d<sub>2</sub> / f<sub>R</sub>); f<sub>baru</sub> = R<sub>red</sub> × f<sub>obj</sub>.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Barlow f<sub>B</sub> = −70 mm, d = 70 mm: M<sub>B</sub> = 1 + 70 / 70 = 2,0×. Di depan diagonal bintang, d = 140 mm: M<sub>B</sub> = 1 + 140 / 70 = 3,0×. Pada SCT 203 mm f/10 (f = 2.032 mm), reducer f<sub>R</sub> = 284 mm, d<sub>2</sub> = 105 mm: R<sub>red</sub> = 1 − (105 / 284) = 0,63× (f<sub>baru</sub> = 1.280 mm, f/6,3).</p>
<ul>
<li>Latihan meniru: Hitung faktor Barlow f<sub>B</sub> = −50 mm, d ke bidang fokus okuler = 60 mm.</li>
<li>Latihan mengubah: Mengapa reducer 0,63× pada SCT f/10 tak dapat memperlebar TFOV maksimum melewati batas diameter tabung baffle belakang?</li>
</ul>
<h4>Batas Cakupan</h4><p>Backfocus reducer untuk sensor fotografi: Buku 11.</p>
<h4>Keterkaitan</h4><p>Penutup Bab 9; mengantar strategi pembesaran dan aksesori visual Bab 10.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 14 (§14.1–14.3). 2) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 6.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Pemilihan Pembesaran, Filter Visual, dan Pencari (Finder)</h2></summary>
<p><strong>Catatan:</strong> Memilih pembesaran, filter visual, pencari target, dan diagonal bintang.</p>
<details>
<summary><h3>A. Rentang Pembesaran Berguna: Minimum, Optimum, dan Maksimum Efektif</h3></summary>
<p><strong>Catatan:</strong> Citra terang dan tajam memerlukan pembesaran sesuai bukaan dan pupil keluar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung pembesaran minimum, optimum, dan maksimum efektif dari bukaan dan pupil keluar.</p>
<h4>Poin bahasan</h4><p>Minimum M<sub>min</sub> = D<sub>mm</sub> / d<sub>mata</sub>; pupil keluar maksimum sekitar 7 mm; Optimum resolusi mata M<sub>opt</sub> ≈ 0,5·D<sub>mm</sub>–1,0·D<sub>mm</sub>, setara pupil keluar 1–2 mm; Maksimum berguna M<sub>max</sub> ≈ 2·D<sub>mm</sub> atau 50× per inci bukaan; pupil keluar 0,5 mm; Di atas 2·D<sub>mm</sub>, pembesaran kosong memperbesar cakram Airy tanpa detail baru, serta menonjolkan <em>floaters</em>.</p>
<h4>Definisi &amp; notasi</h4><p>D<sub>mm</sub>: diameter bukaan (mm); M: pembesaran; p = D<sub>mm</sub> / M: pupil keluar (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih 3–4 okuler sesuai batas teleskop.</p>
<ul>
<li>M<sub>min</sub> = D<sub>mm</sub> / 7 (atau / 6): pencarian dan objek luas.</li>
<li>M<sub>menengah</sub> ≈ 0,5·D<sub>mm</sub>–1,0·D<sub>mm</sub>: gugus bola dan galaksi.</li>
<li>M<sub>max</sub> = 2·D<sub>mm</sub>; batasi menurut <em>seeing</em> malam, sekitar 200×–300×.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Refraktor apokromat D = 100 mm, f = 800 mm (f/8): pada p = 7 mm, M<sub>min</sub> = 100 / 7 = 14,3× (okuler terpanjang ~56 mm; praktis 32–40 mm untuk p = 4–5 mm). Untuk gugus atau Bulan pada p = 1,0 mm, M<sub>opt</sub> = 100× (okuler 8 mm). M<sub>max</sub> = 2 × 100 = 200× (okuler 4 mm, p = 0,50 mm). Pembesaran 400× (p = 0,25 mm) tak menambah resolusi dan menonjolkan <em>floaters</em>.</p>
<ul>
<li>Latihan meniru: Hitung M<sub>min</sub> (p = 6,5 mm), M<sub>opt</sub> (p = 1,5 mm), dan M<sub>max</sub> untuk reflektor D = 200 mm, f = 1.200 mm.</li>
<li>Latihan mengubah: Mengapa teleskop D = 400 mm sering berhenti pada 250×–350×, bukan 800×?</li>
</ul>
<h4>Batas Cakupan</h4><p>Penyesuaian pupil keluar menurut kelas objek: Subbab 10.B.</p>
<h4>Keterkaitan</h4><p>Menerapkan batas pupil keluar Subbab 1.E serta pemilihan okuler Bab 9.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 17 (§17.5–17.6). 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 6.</p>
</details>
<details>
<summary><h3>B. Penyesuaian Exit Pupil terhadap Target: Nebula, Gugus, dan Planet</h3></summary>
<p><strong>Catatan:</strong> Pupil keluar menentukan pemanfaatan penglihatan skotopik, mesopik, dan fotopik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih pupil keluar untuk nebula redup, gugus bola, dan planet.</p>
<h4>Poin bahasan</h4><p>Skotopik (sel batang): peka cahaya lemah, resolusi rendah; p = 4–7 mm; Mesopik: p = 2,0–3,0 mm; seimbangkan latar gelap dan kecerahan gugus terbuka serta galaksi; Fotopik (sel kerucut fovea): p = 0,7–1,5 mm untuk Bulan, planet, dan bintang ganda rapat; Pembesaran meredupkan latar sebanding kuadrat p; kecerahan relatif bintang titik tetap.</p>
<h4>Definisi &amp; notasi</h4><p>p = pupil keluar (mm); M = D / p; kecerahan permukaan latar sebanding p².</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih okuler sesuai target.</p>
<ul>
<li>Nebula difus luas (California, Veil): p = 4,5–6,0 mm, terutama dengan filter pita sempit.</li>
<li>Galaksi kecil, gugus bola M13 atau M22: p = 1,5–2,5 mm.</li>
<li>Mars, Jupiter, Saturnus: p = 0,7–1,2 mm, sesuai kondisi <em>seeing</em>.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Dobsonian D = 250 mm f/5 (f = 1.250 mm): Omega Centauri, p = 2,0 mm, memberi M = 250 / 2,0 = 125× (okuler f<sub>e</sub> = 2,0 × 5 = 10 mm). Latar = (2/5)² = 16% kecerahan pada p = 5 mm; bintang gugus menonjol. Saturnus, p = 1,0 mm, memberi M = 250× (okuler 5 mm), cukup memisahkan Divisi Cassini.</p>
<ul>
<li>Latihan meniru: Tentukan panjang fokus okuler dan pembesaran SCT f/10 (D = 200 mm) pada p = 5,0 mm, 2,0 mm, dan 0,8 mm.</li>
<li>Latihan mengubah: Mengapa pembesaran 50× ke 150× sering membantu melihat bintang pusat Nebula Cincin (M57)?</li>
</ul>
<h4>Batas Cakupan</h4><p>Filter visual peningkat kontras: Subbab 10.C.</p>
<h4>Keterkaitan</h4><p>Menerapkan strategi pembesaran Subbab 10.A pada fisiologi mata, sebelum pembahasan filter.</p>
<p><strong>Sumber:</strong> 1) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 6. 2) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 6.</p>
</details>
<details>
<summary><h3>C. Filter Visual: Filter Bulan (ND), Filter Warna Planet, dan Filter Pita Sempit</h3></summary>
<p><strong>Catatan:</strong> Filter visual mengatur transmisi spektral untuk meredam silau dan meningkatkan kontras emisi nebula.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung transmisi ND Bulan; pilih UHC/O-III untuk nebula.</p>
<h4>Poin bahasan</h4><p>ND dan Polarisasi Variabel meredam silau Bulan tanpa mengubah warna; ND 0,9 mentransmisikan 12,5%; Wratten (#80A Biru, #21 Jingga, #25 Merah) menonjolkan pita awan Jupiter serta kutub dan gurun Mars; UHC meloloskan H-β 486 nm dan [O III] 496/501 nm; pita [O III] ~10–14 nm; UHC/O-III tidak membantu galaksi atau gugus bintang berspektrum kontinu.</p>
<h4>Definisi &amp; notasi</h4><p>Kerapatan optik ND = −log<sub>10</sub>(T), T = transmisi 0–1; FWHM = lebar pita lolos setengah maksimum (nm).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung transmisi ND; pilih filter nebula menurut objek dan pupil keluar.</p>
<ul>
<li>Filter Bulan ND: T = 10<sup>−ND</sup>; peredaman magnitudo Δm = 2,5 × ND.</li>
<li>Untuk nebula emisi/planetari M42, M57, Veil, gunakan UHC atau O-III pada p = 3–6 mm.</li>
<li>Hindari O-III pada bukaan kecil dan pembesaran tinggi jika p &lt; 1,5 mm.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>ND 0,9 (Moon Filter 13%): T = 10<sup>−0,9</sup> = 0,1259 (12,6%); Δm = 2,5 × 0,9 = 2,25 magnitudo. Filter [O III] berpita 12 nm memblokir &gt;95% polusi kota dan latar alami, tetapi meloloskan ~92% garis emisi oksigen terionisasi ganda (495,9 nm dan 500,7 nm) dari Veil (NGC 6960), meningkatkan kontras.</p>
<ul>
<li>Latihan meniru: Hitung transmisi (%) dan Δm untuk ND 0,6 dan ND 1,2.</li>
<li>Latihan mengubah: Mengapa UHC memperburuk tampilan Galaksi Andromeda (M31) dari kota?</li>
</ul>
<h4>Batas Cakupan</h4><p>Filter pita ultra-sempit 3–7 nm untuk kamera CMOS/CCD tidak dibahas (lihat Buku 11).</p>
<h4>Keterkaitan</h4><p>Melengkapi pengaturan okuler Subbab 10.B sebelum alat bidik Subbab 10.D.</p>
<p><strong>Sumber:</strong> 1) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 6. 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 6 &amp; Bab 8.</p>
</details>
<details>
<summary><h3>D. Pencari Optik (Finderscope) dan Pencari Titik Merah (Red-Dot / Telrad)</h3></summary>
<p><strong>Catatan:</strong> Pencari optik bermagnifikasi dan refleks memakai metode bidik berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih pencari 6×30, 8×50, 9×50 RACI atau refleks sesuai langit dan metode pencarian.</p>
<h4>Poin bahasan</h4><p>Pencari refleks 1×: Red-Dot bertitik dan Telrad bercincin 0,5°, 2°, 4°; bidik cepat dengan mata terbuka; Pencari lurus menampilkan citra terbalik 180°; RACI memakai prisma Amici 90° untuk citra tegak sesuai peta; Finderscope 8×50 mencapai m<sub>lim</sub> ≈ 9,5–10,5 mag, membantu saat bintang pandu sulit terlihat; Selaraskan sumbu pencari dan teleskop sebelum mengamati.</p>
<h4>Definisi &amp; notasi</h4><p>Cincin Telrad: diameter sudut 0,5°, 2,0°, 4,0°; medan 8×50 umumnya 5°–6°; citra lurus terbalik, RACI tegak.</p>
<h4>Rumus &amp; prosedur</h4><p>Selaraskan pencari dengan teleskop sebelum pengamatan:</p>
<ul>
<li>Pasang okuler berdaya terendah; bidik objek jauh atau Sirius/Polaris.</li>
<li>Putar sekrup dudukan hingga titik merah atau pusat garis silang menimpa objek.</li>
<li>Pakai pembesaran sedang/tinggi (~100×), pusatkan ulang objek, lalu setel pencari.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Di pinggiran kota, batas mata telanjang m<sub>0</sub> = 4,2 mag dan bintang referensi jarang terlihat. Telrad 1× tak mengumpulkan cahaya. Finderscope RACI 8×50 (D = 50 mm, pupil keluar 6,25 mm) memberi Δm = 5·log<sub>10</sub>(50/6,5) = +4,43 mag dibanding pupil 6,5 mm; batasnya ~8,6 mag, dengan puluhan bintang pandu <em>star-hopping</em> dalam medan 5,5°.</p>
<ul>
<li>Latihan meniru: Hitung perolehan magnitudo 6×30 dibanding pupil mata 6 mm, lalu bandingkan dengan 9×50.</li>
<li>Latihan mengubah: Mengapa Telrad dan RACI 8×50 efisien dipasangkan pada Dobsonian besar?</li>
</ul>
<h4>Batas Cakupan</h4><p>GoTo/Push-To terkomputerisasi dibahas pada Bab 11.</p>
<h4>Keterkaitan</h4><p>Menghubungkan peta bintang Buku 9 dan alat bidik dengan diagonal bintang Subbab 10.E.</p>
<p><strong>Sumber:</strong> 1) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 6. 2) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 6.</p>
</details>
<details>
<summary><h3>E. Diagonal Bintang: Prisma Amici, Prisma 90°, dan Cermin Dielektrik</h3></summary>
<p><strong>Catatan:</strong> Diagonal 90° refraktor/katadioptrik berbeda dalam reflektivitas, orientasi citra, dan lintasan optik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bandingkan prisma Amici, prisma siku, dan cermin dielektrik 99% serta dampaknya pada fokus.</p>
<h4>Poin bahasan</h4><p>Cermin dielektrik 99% berlapis multi-oksida, bebas aberasi kaca, tetapi membalik citra kiri-kanan; Prisma siku 90° BK-7/BaK-4 tanpa lapisan pantul berpotensi menambah aberasi pada f/5–f/6; Prisma Amici 45°/90° menegakkan citra; garis atap dapat menimbulkan difraksi garis terang pada bintang/planet; Lintasan optik 70–85 mm (1,25 inci) atau 105–120 mm (2 inci) mengurangi sisa jarak focuser.</p>
<h4>Definisi &amp; notasi</h4><p>R = reflektivitas dielektrik ≈ 99%; L<sub>OPL</sub> = panjang lintasan optik (mm); perpendekan jalur kaca = t<sub>kaca</sub>·(1 − 1/n).</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih diagonal sesuai kebutuhan optik dan periksa jarak masuk focuser.</p>
<ul>
<li>Untuk planet dan sistem cepat f/5–f/7, pilih cermin dielektrik 99% berkerataan λ/10 agar terhindar dari dispersi dan garis atap.</li>
<li>Cek <em>in-travel</em>: jumlahkan L<sub>OPL</sub> diagonal (sekitar 110 mm untuk 2 inci) dan ketebalan adaptor.</li>
<li>Pada prisma kaca sistem f/N, periksa aberasi kromatik setara pelat datar tebal jika N &lt; 7.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Refraktor apokromat 100 mm f/6 memiliki fokus utama 135 mm di belakang ujung focuser saat masuk penuh. Diagonal cermin 2 inci, L<sub>OPL</sub> = 112 mm, menyisakan 135 − 112 = 23 mm gerak keluar untuk bahu okuler 2 inci; kadang perlu +10 hingga +15 mm <em>in-travel</em>. Semua okuler tetap fokus tajam.</p>
<ul>
<li>Latihan meniru: Pada refraktor sama dengan sisa jarak 135 mm, hitung cadangan fokus diagonal 1,25 inci (L<sub>OPL</sub> = 75 mm).</li>
<li>Latihan mengubah: Mengapa prisma Amici dihindari untuk bintang ganda rapat meskipun citra tegak?</li>
</ul>
<h4>Batas Cakupan</h4><p><em>Flip mirror</em> dan <em>off-axis guider</em> fotografi tidak dibahas (lihat Buku 11).</p>
<h4>Keterkaitan</h4><p>Menutup aksesori visual Bab 10; mengawali mekanika dudukan Bab 11.</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 2 (§2.4). 2) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 6.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Dudukan Alt-Azimut dan Dinamika Pelacakan</h2></summary>
<p><strong>Catatan:</strong> Kinematika alt-azimut, lubang zenit, rotasi medan, GoTo, dan kekakuan penopang.</p>
<details>
<summary><h3>A. Kinematika Alt-Azimut: Azimut, Ketinggian, dan Laju Variabel di Dekat Zenit</h3></summary>
<p><strong>Catatan:</strong> Laju motor azimut dan ketinggian saat melacak gerak harian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung laju azimut dan ketinggian bintang serta menjelaskan lonjakan dekat zenit.</p>
<h4>Poin bahasan</h4><p>Gerak langit seragam terhadap sumbu kutub (ω<sub>Bumi</sub> = 15,041″/s) terproyeksi tak merata pada sumbu A dan h; Laju ketinggian: dh/dt = ω<sub>Bumi</sub>·cos(φ)·sin(A); Laju azimut: dA/dt = ω<sub>Bumi</sub>·[sin(φ) + cos(φ)·tan(h)·cos(A)]; Faktor tan(h) membuat laju azimut menuju tak hingga saat h mendekati 90°.</p>
<h4>Definisi &amp; notasi</h4><p>ω<sub>Bumi</sub> = 15,041″/detik; φ lintang, A azimut dari Utara ke Timur, h ketinggian.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung laju kedua sumbu alt-azimut:</p>
<ul>
<li>Tentukan lintang φ dan posisi objek (A, h).</li>
<li>Hitung dh/dt = 15,041 × cos(φ) × sin(A) dalam ″/s.</li>
<li>Hitung dA/dt = 15,041 × [sin(φ) + cos(φ)·tan(h)·cos(A)] dalam ″/s.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Di Observatorium Bosscha, Lembang (φ = −6,82°), bintang melintas di Selatan pada h = 80°, A = 180° (cos 180° = −1, sin 180° = 0): dh/dt = 0″/s (kulminasi); dA/dt = 15,041 × [sin(−6,82°) + cos(−6,82°) × tan(80°) × (−1)] = 15,041 × [−0,1187 − 0,9929 × 5,6713] = 15,041 × (−5,750) = −86,48″/s (hampir 6× laju sideris normal!). Pada h = 88°, dA/dt = −431″/s.</p>
<ul>
<li>Latihan meniru: Hitung dh/dt dan dA/dt di Lembang (φ = −6,82°), untuk A = 90° dan h = 45°.</li>
<li>Latihan mengubah: Mengapa VLT dan Keck mengatasi laju tinggi dekat zenit, sementara dudukan ekuatorial berat kesulitan?</li>
</ul>
<h4>Batas Cakupan</h4><p>Rotasi medan alt-azimut dibahas pada Subbab 11.C.</p>
<h4>Keterkaitan</h4><p>Kinematika mendahului batas mekanis zenit pada Subbab 11.B.</p>
<p><strong>Sumber:</strong> 1) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.21). 2) Jean Meeus (1998), <em>Astronomical Algorithms</em>, Ed. 2, Bab 13.</p>
</details>
<details>
<summary><h3>B. Efek Dobson's Hole di Dekat Zenit dan Batas Keseimbangan Mekanis</h3></summary>
<p><strong>Catatan:</strong> Zona buta zenit akibat percepatan sudut dan batas torsi azimut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung radius lubang zenit dari batas laju motor atau geseran tangan.</p>
<h4>Poin bahasan</h4><p><em>Dobson's Hole</em>: kerucut berjari-jari 2°–5° yang mengganggu pelacakan manual atau motor alt-azimut; Saat z = 90° − h mendekati nol, tan(h) = cot(z) ≈ 1/z; azimut dapat berputar 180° dalam beberapa menit; Jarak zenit minimum z<sub>min</sub> dibatasi laju motor ω<sub>max</sub>; Hindari objek 10–15 menit sebelum atau sesudah kulminasi zenit.</p>
<h4>Definisi &amp; notasi</h4><p>z = 90° − h (derajat); ω<sub>max</sub> = laju azimut maksimum (″/s atau °/menit).</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan radius sudut Dobson's Hole:</p>
<ul>
<li>Gunakan laju pelacakan halus maksimum ω<sub>max</sub>, bukan laju <em>slewing</em>.</li>
<li>Dekat zenit: |dA/dt| ≈ ω<sub>Bumi</sub>·cos(φ) / sin(z), dengan sin z ≈ z rad.</li>
<li>Hitung z<sub>min</sub> = arcsin(ω<sub>Bumi</sub>·cos(φ) / ω<sub>max</sub>).</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Dudukan alt-azimut GoTo di khatulistiwa (φ = 0°, cos φ = 1), dengan batas pelacakan akurat ω<sub>max</sub> = 300″/detik (5′/detik): sin(z<sub>min</sub>) = 15,041 / 300 = 0,05014, sehingga z<sub>min</sub> = 2,87° (ketinggian maksimum h = 87,13°). Objek dalam radius 2,9° dari zenit akan tertinggal atau bergetar kasar.</p>
<ul>
<li>Latihan meniru: Hitung z<sub>min</sub> pada φ = 45° Utara jika batas pelacakan halus motor azimut ω<sub>max</sub> = 240″/detik.</li>
<li>Latihan mengubah: Mengapa Dobson's Hole lebih mengganggu pengamatan planet dan Matahari di Indonesia (|φ| &lt; 11°) daripada di Eropa?</li>
</ul>
<h4>Batas Cakupan</h4><p>Desain derotator kamera: Subbab 11.C.</p>
<h4>Keterkaitan</h4><p>Laju azimut 11.A mendahului rotasi medan 11.C.</p>
<p><strong>Sumber:</strong> 1) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 7. 2) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.21).</p>
</details>
<details>
<summary><h3>C. Rotasi Medan (Field Rotation) pada Dudukan Alt-Azimut</h3></summary>
<p><strong>Catatan:</strong> Orientasi medan berotasi karena arah Utara Sejati berbeda dari Zenit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung sudut paralaktik dan laju rotasi medan, serta dampaknya pada pengamatan visual dan panjang.</p>
<h4>Poin bahasan</h4><p>Rotasi medan ditentukan sudut paralaktik q antara lingkaran deklinasi (Utara Sejati) dan lingkaran vertikal (Zenit); Laju: dq/dt = ω<sub>Bumi</sub>·cos(φ)·cos(A) / cos(h); A diukur dari Utara; Maksimum dekat zenit dan meridian (|cos A| = 1); nol di Timur/Barat (A = 90°/270°); Umumnya tak mengganggu pengamatan visual; spektrograf dan kamera memerlukan <em>field derotator</em>.</p>
<h4>Definisi &amp; notasi</h4><p>q: sudut paralaktik; dq/dt: laju rotasi medan; konversi sideris: 15,041°/jam.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung laju rotasi medan:</p>
<ul>
<li>Tentukan lintang φ, azimut A, dan ketinggian objek h.</li>
<li>|dq/dt| = 15,041 × cos(φ) × |cos(A)| / cos(h) dalam °/jam.</li>
<li>Putaran selama Δt jam: Δq = |dq/dt| × Δt.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Di Observatorium Timau, NTT (φ = −9,60°), teleskop alt-azimut melacak galaksi di Selatan (A = 180°, |cos A| = 1), pada h = 60° (cos 60° = 0,5). Laju |dq/dt| = 15,041 × cos(−9,60°) × 1 / 0,5 = 15,041 × 0,9860 × 2 = 29,66°/jam (hampir 0,5° per menit!). Di Timur (A = 90°, cos 90° = 0), lajunya 0°/jam.</p>
<ul>
<li>Latihan meniru: Hitung laju di Jakarta (φ = −6,2°), untuk objek di Utara (A = 0°), h = 70°.</li>
<li>Latihan mengubah: Mengapa di khatulistiwa (φ = 0°), objek terbit di Timur dan melintas Zenit tak berotasi, kecuali melompat 180° tepat di zenit?</li>
</ul>
<h4>Batas Cakupan</h4><p>Batas durasi eksposur sebelum tepi foto bergaris melingkar dibahas pada Buku 11.</p>
<h4>Keterkaitan</h4><p>Melengkapi kinematika 11.A–11.B sebelum GoTo pada 11.D.</p>
<p><strong>Sumber:</strong> 1) Jean Meeus (1998), <em>Astronomical Algorithms</em>, Ed. 2, Bab 14. 2) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.21).</p>
</details>
<details>
<summary><h3>D. Dudukan Alt-Azimut GoTo Terkomputerisasi dan Kalibrasi Bintang</h3></summary>
<p><strong>Catatan:</strong> Transformasi matriks Taki untuk penunjukan dan pelacakan objek pada dudukan alt-azimut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memaparkan transformasi dua-bintang Taki untuk mengoreksi tripod tidak rata dan <em>orthogonality</em>.</p>
<h4>Poin bahasan</h4><p>GoTo alt-azimut tak perlu sejajar kutub; penyelarasan dua atau tiga bintang terang cukup; Matriks Taki 3×3 memetakan koordinat ekuatorial (α, δ) ke instrumen lokal (A<sub>inst</sub>, h<sub>inst</sub>) dan mengoreksi kemiringan tripod; Kompensasi <em>backlash</em> mengurangi kesalahan saat motor berbalik dekat meridian; Sistem memerlukan baterai lapangan 12 V DC, tidak seperti Dobsonian manual.</p>
<h4>Definisi &amp; notasi</h4><p>(α<sub>1</sub>, δ<sub>1</sub>) dan (α<sub>2</sub>, δ<sub>2</sub>): bintang acuan; LST: waktu sideris lokal; T: matriks transformasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalibrasi GoTo alt-azimut dua-bintang:</p>
<ul>
<li>Masukkan lintang, bujur, tanggal, waktu lokal, dan zona waktu (+7/+8/+9 WIB/WITA/WIT).</li>
<li>Pilih dua bintang berjarak 60°–120°, tidak berdekatan atau dekat zenit.</li>
<li>Pusatkan tiap bintang dengan retikel atau pembesaran tinggi; akhiri gerak tombol ke kanan dan atas untuk menghilangkan <em>backlash</em>.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Di Yogyakarta (110,37° BT, 7,80° LS), dudukan GoTo alt-azimut miring 3,0° ke Timur karena tanah tidak rata. Kalibrasi Sirius dan Capella (terpisah 77°) memungkinkan mikrokontroler menyelesaikan matriks Taki 3×3 dalam milidetik dan mengoreksi kemiringan 3,0° secara matematis. Akurasi bidik mencapai lingkaran 10′ (muat di okuler pembesaran 80×) tanpa meratakan gelembung waterpass sempurna.</p>
<ul>
<li>Latihan meniru: Mengapa jarak hanya 12° antara dua bintang kalibrasi menimbulkan kesalahan GoTo besar di sisi langit berlawanan?</li>
<li>Latihan mengubah: Mengapa kesalahan input jam 4 menit pada kontroler GoTo menyebabkan selisih azimut awal 1°?</li>
</ul>
<h4>Batas Cakupan</h4><p>Protokol ASCOM/INDI dan <em>autoguiding</em> kamera dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kinematika alt-azimut dan kendali elektronik dengan kekakuan penopang di 11.E.</p>
<p><strong>Sumber:</strong> 1) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 7. 2) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 7.</p>
</details>
<details>
<summary><h3>E. Tripod, Pilar (Pier), Frekuensi Alami Getaran, dan Peredaman Mekanis</h3></summary>
<p><strong>Catatan:</strong> Kekakuan penopang, resonansi, dan redaman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung frekuensi alami tripod-teleskop dan identifikasi titik lemah mekanis.</p>
<h4>Poin bahasan</h4><p>Osilator teredam: f<sub>n</sub> = (1 / 2π)·√(k / I<sub>eff</sub>); k = kekakuan torsi/lentur; Target f<sub>n</sub> ≥ 10–15 Hz agar getaran angin/sentuhan reda dalam &lt; 1 detik; Aluminium ringan cenderung lentur; baja tabung 2 inci, serat karbon, dan pilar beton lebih kaku atau meredam getaran; Bantalan Sorbothane dan pemberat gantung meredam getaran tripod.</p>
<h4>Definisi &amp; notasi</h4><p>k: kekakuan efektif (N·m/rad); I<sub>eff</sub>: momen inersia (kg·m²); f<sub>n</sub>: frekuensi (Hz); τ<sub>redam</sub>: waktu redam (detik).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi kekakuan dan waktu redam:</p>
<ul>
<li>Perkirakan I<sub>eff</sub> di puncak tripod atau pilar.</li>
<li>Hitung f<sub>n</sub> = (1 / 2π)·√(k / I<sub>eff</sub>).</li>
<li>Jika f<sub>n</sub> &lt; 5 Hz, pendekkan kaki, kencangkan <em>spreader tray</em>, atau tambahkan bantalan peredam.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Teleskop I<sub>eff</sub> = 2,5 kg·m² pada tripod aluminium tipis, k = 900 N·m/rad: f<sub>n</sub> = (1 / 6,283) × √(900 / 2,5) = 0,1592 × 18,97 = 3,02 Hz (berayun 4–5 detik setelah disentuh). Tripod baja tabung 2 inci dengan spreader kaku, k = 9.000 N·m/rad, menaikkan frekuensi √10× menjadi f<sub>n</sub> = 9,55 Hz; getaran reda dalam ~0,8 detik.</p>
<ul>
<li>Latihan meniru: Hitung f<sub>n</sub> untuk SCT ringkas, I<sub>eff</sub> = 0,40 kg·m², tripod baja k = 9.000 N·m/rad.</li>
<li>Latihan mengubah: Mengapa pilar beton observatorium dipisahkan secara struktural dari lantai tempat pengamat berjalan?</li>
</ul>
<h4>Batas Cakupan</h4><p>Desain kubah dan penutup observatorium profesional: Bab 16.</p>
<h4>Keterkaitan</h4><p>Penutup pembahasan dudukan alt-azimut sebelum pelacakan satu sumbu ekuatorial (Bab 12).</p>
<p><strong>Sumber:</strong> 1) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 7. 2) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.21).</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Dudukan Ekuatorial dan Penjajaran Kutub</h2></summary>
<p><strong>Catatan:</strong> Dudukan ekuatorial menyelaraskan sumbu Asensio Rekta dengan rotasi Bumi untuk pelacakan konstan tanpa rotasi medan. Bab ini membahas geometri, keseimbangan, penjajaran kutub, hanyutan, dan kesalahan roda gigi.</p>
<details>
<summary><h3>A. Geometri Dudukan Ekuatorial Jerman (GEM) dan Dudukan Garpu</h3></summary>
<p><strong>Catatan:</strong> Perbandingan dudukan ekuatorial: kemiringan lintang, rotasi medan, kendala mekanis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Gambarkan sumbu RA/Dec GEM dan bedakan ruang kerja dudukan Garpu (<em>Fork</em>).</p>
<h4>Poin bahasan</h4><p>Sumbu RA miring |φ| menuju Kutub Langit Utara (NCP) atau Selatan (SCP); GEM: sumbu T dan batang penyeimbang berlawanan; kompak, mudah dibongkar, cocok untuk berbagai tabung; Garpu Ekuatorial (<em>Equatorial Fork</em> dengan <em>wedge</em>) mengapit tabung, tanpa penyeimbang dan tanpa <em>meridian flip</em>; Garpu kurang kaku dekat kutub untuk tabung panjang; <em>Horseshoe</em> menopang cermin besar hingga kutub.</p>
<h4>Definisi &amp; notasi</h4><p>Kemiringan sumbu RA = |φ| (°); Asensio Rekta (RA), Deklinasi (Dec); pelacakan tunggal 15,041″/s (1 putaran per 23j 56m 4s).</p>
<h4>Rumus &amp; prosedur</h4><p>Orientasikan GEM:</p>
<ul>
<li>Arahkan kaki bertanda 'N' atau 'S' ke Utara atau Selatan sejati.</li>
<li>Atur elevasi sumbu RA sebesar |φ| setempat.</li>
<li>Pastikan RA mengitari Kutub Langit dan Dec tegak lurus.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Bosscha (φ = −6,82° LS): RA miring 6,82° dari horizontal ke Selatan sejati (SCP). Dekat khatulistiwa, batang penyeimbang (<em>counterweight shaft</em>) hampir vertikal saat tabung di Timur/Barat. Pada 50° LU, RA menanjak 50° dari horizon.</p>
<ul>
<li>Latihan meniru: Berapa kemiringan sumbu RA GEM di Medan (3,59° LU) dan Kupang (10,17° LS)?</li>
<li>Latihan mengubah: Mengapa Garpu Ekuatorial SCT 280 mm pada <em>wedge</em> stabil di lintang 40°, tetapi sulit mengakses celah kutub dengan refraktor panjang?</li>
</ul>
<h4>Batas Cakupan</h4><p>Tabrakan pilar dan <em>meridian flip</em> GEM: Subbab 12.B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan dudukan alt-azimut Bab 11 ke pelacakan ekuatorial satu sumbu.</p>
<p><strong>Sumber:</strong> 1) Jean Texereau (1984), <em>How to Make a Telescope</em>, Ed. 2, Bab XII (§XII-7–XII-8). 2) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.21).</p>
</details>
<details><summary><h3>B. Penyeimbangan Beban (Counterweight), Meridian Flip, dan Tabrakan Pilar</h3></summary>
<p><strong>Catatan:</strong> Kesetimbangan torsi mengurangi beban motor dan membantu tabung melewati meridian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung posisi beban penyeimbang dan jelaskan <em>meridian flip</em>.</p>
<h4>Poin bahasan</h4><p>Seimbangkan Dec dengan menggeser tabung pada rel <em>dovetail</em>; Seimbangkan RA: M<sub>OTA</sub>·r<sub>OTA</sub> = M<sub>cw</sub>·r<sub>cw</sub>; Bias Timur ringan (<em>East-heavy balance</em>) menjaga gigi cacing menempel pada satu sisi ulir; <em>Meridian flip</em>: GEM berputar 180° untuk mencegah tabung menabrak tripod atau pilar.</p>
<h4>Definisi &amp; notasi</h4><p>M<sub>OTA</sub>: massa tabung dan aksesori (kg); r<sub>OTA</sub>: jarak pusat massa dari sumbu RA (m); M<sub>cw</sub>: massa beban (kg); r<sub>cw</sub>: jarak beban pada batang (m).</p>
<h4>Rumus &amp; prosedur</h4><p>Seimbangkan GEM dan tentukan posisi beban:</p>
<ul>
<li>Lepas kopling Dec; geser <em>dovetail</em> hingga tabung seimbang horizontal. Jika memakai finderscope samping, uji pada 45°.</li>
<li>Dengan batang RA horizontal, hitung r<sub>cw</sub> = (M<sub>OTA</sub> × r<sub>OTA</sub>) / M<sub>cw</sub>.</li>
<li>Geser beban 1–2 cm ke Timur agar tarikan roda gigi konstan.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Refraktor dan aksesori: M<sub>OTA</sub> = 8,0 kg, r<sub>OTA</sub> = 0,18 m; torsinya 8,0 × 0,18 = 1,44 kg·m. Dua beban 5 kg menghasilkan M<sub>cw</sub> = 10,0 kg dan r<sub>cw</sub> = 1,44 / 10,0 = 0,144 m (14,4 cm). Satu beban 5 kg pada 28,8 cm memiliki momen inersia lebih besar daripada dua beban dekat sumbu: I = M·r² masing-masing 0,415 kg·m² dan 0,207 kg·m².</p>
<ul>
<li>Latihan meniru: Hitung r<sub>cw</sub> jika M<sub>OTA</sub> = 12,0 kg, r<sub>OTA</sub> = 0,20 m, dan M<sub>cw</sub> = 10,0 kg.</li>
<li>Latihan mengubah: Mengapa dua beban 5 kg dekat sumbu RA meredam getaran lebih baik daripada satu beban 5 kg di ujung batang?</li>
</ul>
<h4>Batas Cakupan</h4><p>Batas meridian otomatis pada perangkat lunak kontrol kamera tidak dibahas (Buku 11).</p>
<h4>Keterkaitan</h4><p>Mengaitkan geometri GEM Subbab 12.A dengan kestabilan sebelum penjajaran kutub Subbab 12.C.</p>
<p><strong>Sumber:</strong> 1) Jean Texereau (1984), <em>How to Make a Telescope</em>, Ed. 2, Bab XIV (§XIV-3). 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 7.</p>
</details>
<details>
<summary><h3>C. Penjajaran Kutub (Polar Alignment) dengan Polar Scope Utara &amp; Selatan</h3></summary>
<p><strong>Catatan:</strong> Arahkan sumbu RA ke Kutub Langit Sejati dengan mengoreksi posisi Polaris atau Sigma Octantis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung jarak bintang kutub dan baca retikel <em>polar scope</em> berdasarkan Waktu Sideris Lokal.</p>
<h4>Poin bahasan</h4><p>Polaris (α Ursae Minoris): ~0,66° (~40′) dari NCP; mendekat dari J2000 hingga ~0,46° pada 2100; Sigma Octantis: magnitudo 5,47, ~1,05° dari SCP; retikel Oktans memakai pola empat bintang redup; Sudut jam Polaris pada retikel: HA<sub>Polaris</sub> = LST − α<sub>Polaris</sub>; Polaris terbenam di selatan khatulistiwa; kabut horizon menghambat pengamatan di lintang rendah.</p>
<h4>Definisi &amp; notasi</h4><p>α<sub>Pol</sub> ≈ 2j 31m (J2000; ~3j 06m pada epok 2026 akibat presesi); r<sub>Pol</sub> ≈ 39′ (2026); LST = Waktu Sideris Lokal.</p>
<h4>Rumus &amp; prosedur</h4><p>Penjajaran kutub memakai <em>polar scope</em>:</p>
<ul>
<li>Kolimasikan retikel ke sumbu mekanis RA; bintang jauh tak boleh berputar saat RA diputar.</li>
<li>Hitung HA<sub>Pol</sub> = LST − α<sub>Pol</sub>, atau baca aplikasi jam retikel.</li>
<li>Atur azimut dan elevasi agar Polaris berada pada lingkaran kecil di posisi jam retikel.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Pada epok 2026, Polaris ~38′ (0,63°) dari NCP. Di Sabang (φ = +5,89° LU), menaruhnya di pusat salib mengabaikan offset 38′ (0,63°), menyebabkan hanyutan deklinasi ~10″ tiap 10 menit. Retikel sesuai HA<sub>Pol</sub> dengan Polaris di lingkaran 38′ menurunkan kesalahan penjajaran di bawah 3′.</p>
<ul>
<li>Latihan meniru: Di Kupang (φ = −10,17° LS), ke arah jam berapa pola Octans diarahkan saat θ<sub>SCP</sub> berputar, jika Sigma Octantis berjarak 1,05° dari SCP?</li>
<li>Latihan mengubah: Mengapa polar scope di Jakarta (φ = −6,2° LS) dan Yogyakarta (φ = −7,8° LS) tak melihat Polaris dan sulit melihat Sigma Octantis?</li>
</ul>
<h4>Batas Cakupan</h4><p>Metode hanyutan tanpa melihat kutub langit: Subbab 12.D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan penyetelan GEM Subbab 12.B dengan polar scope; metode hanyutan dibahas di Subbab 12.D.</p>
<p><strong>Sumber:</strong> 1) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 7. 2) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 7.</p>
</details>
<details>
<summary><h3>D. Metode Penjajaran Hanyutan (Drift Alignment) untuk Presisi Tinggi</h3></summary>
<p><strong>Catatan:</strong> Hanyutan bintang pada okuler berretikel mengoreksi azimut dan elevasi hingga &lt; 1 menit busur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan aturan hanyutan Utara-Selatan di meridian dan Timur/Barat.</p>
<h4>Poin bahasan</h4><p>Kesalahan azimut ΔA menimbulkan hanyutan deklinasi tercepat di meridian-ekuator; kesalahan elevasi Δφ, di Timur/Barat rendah; Laju hanyutan deklinasi di meridian-ekuator: dδ/dt = ω<sub>Bumi</sub>·ΔA<sub>rad</sub>; Koreksi azimut: amati bintang dekat meridian (δ ≈ 0°) selama 5 menit; Koreksi elevasi: amati bintang δ ≈ 0°, 20°–30° di atas horizon Timur/Barat.</p>
<h4>Definisi &amp; notasi</h4><p>ΔA: kesalahan azimut sumbu RA (menit busur atau radian); Δφ: kesalahan ketinggian; dδ/dt: laju hanyutan deklinasi (″/menit).</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan <em>Drift Alignment</em> di Belahan Bumi Utara maupun Selatan:</p>
<ul>
<li>Sejajarkan garis silang retikel dengan pergeseran bintang saat tombol RA ditekan.</li>
<li>Amati bintang dekat persimpangan meridian-ekuator (δ ≈ 0°) selama 5 menit; koreksi azimut hingga hanyutan Utara/Selatan nol.</li>
<li>Amati bintang ekuator sekitar 25° di atas horizon Timur/Barat selama 5 menit; koreksi elevasi hingga hanyutan nol.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Bintang meridian δ = 0° bergeser 12″ tegak lurus garis RA dalam 5 menit (300 detik); dδ/dt = 0,040″/detik. ΔA<sub>rad</sub> = (dδ/dt) / ω<sub>Bumi</sub> = 0,040 / 15,041 = 0,002659 rad, sehingga ΔA = 0,002659 × 3.437,75′ = 9,14′ (sekitar 0,15°). Atur baut azimut hingga hanyutan nol dalam 5 menit untuk menekan kesalahan kutub hingga &lt; 1′.</p>
<ul>
<li>Latihan meniru: Hitung ΔA dalam menit busur jika bintang meridian-ekuator hanyut 6″ ke Utara selama 4 menit.</li>
<li>Latihan mengubah: Mengapa <em>Drift Alignment</em> penting bagi pengamat astronomi sekitar khatulistiwa Indonesia?</li>
</ul>
<h4>Batas Cakupan</h4><p><em>Plate-solving</em> tiga titik (N.I.N.A./SharpCap) tidak dibahas (Buku 11).</p>
<h4>Keterkaitan</h4><p>Mengatasi keterbatasan polar scope Subbab 12.C; mendahului analisis roda gigi Subbab 12.E.</p>
<p><strong>Sumber:</strong> 1) Jean Texereau (1984), <em>How to Make a Telescope</em>, Ed. 2, Bab XIV (§XIV-4). 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 7.</p>
</details>
<details>
<summary><h3>E. Kesalahan Periodik (Periodic Error) Roda Gigi Cacing dan Koreksi PEC</h3></summary>
<p><strong>Catatan:</strong> Ketidakbulatan ulir cacing mengubah laju pelacakan; koreksi mekanis/elektronik meredam osilasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung periode cacing dan membandingkan kesalahan periodik antarjenis dudukan.</p>
<h4>Poin bahasan</h4><p>Satu putaran <em>worm &amp; wheel</em> memajukan sumbu RA satu gigi roda utama; T<sub>worm</sub> = 86.164 detik / N<sub>gigi</sub>; umumnya 480 s (180 gigi) atau 600 s (144 gigi); Eksentrisitas ulir mengubah laju ±10″ hingga ±30″ per siklus; <em>Periodic Error Correction</em> (PEC) merekam kurva; solusi mekanis: sabuk-puli atau <em>strain-wave gear</em>.</p>
<h4>Definisi &amp; notasi</h4><p>N<sub>gigi</sub>: jumlah gigi roda utama RA; T<sub>worm</sub>: periode ulir (detik); PE<sub>PV</sub>: amplitudo puncak-ke-lembah (detik busur).</p>
<h4>Rumus &amp; prosedur</h4><ul>
<li>T<sub>worm</sub> = 86.164,1 / N<sub>gigi</sub> (detik).</li>
<li>Ukur simpangan bintang pada sumbu RA selama 1–2 siklus penuh untuk memperoleh PE<sub>PV</sub> (″).</li>
<li>Profil sinusoidal: (dRA/dt)<sub>max</sub> ≈ π × PE<sub>PV</sub> / T<sub>worm</sub>.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>GEM, N<sub>gigi</sub> = 180 gigi: T<sub>worm</sub> = 86.164,1 / 180 = 478,7 detik (sekitar 7 menit 59 detik). Jika PE<sub>PV</sub> = 24″ (±12″ sinusoidal), laju tercuram = π × 24 / 478,7 = 0,157″/detik, setara pergeseran 9,4″ dalam 1 menit. PEC atau penyesuaian mekanis menekan kurva hingga di bawah 4″.</p>
<ul>
<li>Latihan meniru: Hitung T<sub>worm</sub> dan laju tercuram untuk N<sub>gigi</sub> = 144 gigi dan PE<sub>PV</sub> = 30″.</li>
<li>Latihan mengubah: Mengapa <em>strain-wave gear</em> modern dengan PE<sub>PV</sub> besar (40″) lebih mudah dikoreksi daripada lonjakan tajam gigi murah?</li>
</ul>
<h4>Batas Cakupan</h4><p><em>Autoguiding</em> multi-bintang berbasis kamera pemandu tidak dibahas (Buku 11).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12; mengawali pengujian dan penyelarasan optik Bab 13.</p>
<p><strong>Sumber:</strong> 1) Jean Texereau (1984), <em>How to Make a Telescope</em>, Ed. 2, Bab XII (§XII-10–XII-11). 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 7.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Kolimasi, Uji Optik, dan Toleransi Mekanis</h2></summary>
<p><strong>Catatan:</strong> Kinerja dibatasi difraksi hanya jika elemen selaras mekanis. Bab ini membahas uji bintang, kolimasi Newton dan katadioptrik, uji Foucault dan Ronchi, serta toleransi kemiringan dan desenter.</p>
<details>
<summary><h3>A. Uji Bintang (Star Test) pada Fokus Dalam dan Fokus Luar</h3></summary>
<p><strong>Catatan:</strong> Diagnosis aberasi sferis, koma, astigmatisme, dan arus termal dari cincin difraksi defokus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kesimetrian pola Fresnel intra- dan ekstra-fokal untuk mendeteksi cacat optik dan kolimasi.</p>
<h4>Poin bahasan</h4><p>Bintang magnitudo 2–3, ketinggian &gt; 45°, pembesaran ~1–1,5× D<sub>mm</sub>, defokus 4–8 gelombang; Koma aksial: bayangan sekunder bergeser dari pusat cincin ke arah sama di kedua sisi fokus; Aberasi sferis: cincin tepi terang-tajam di satu sisi, berbulu di sisi lain; Astigmatisme: elips berputar 90° saat melintasi fokus; cermin terjepit (<em>pinched optics</em>): pola segitiga.</p>
<h4>Definisi &amp; notasi</h4><p>Defokus Δz = ±8·λ·N² (mm), untuk sekitar 4 gelombang OPD; rasio obstruksi mengukur bayangan sekunder pada pola defokus.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji bintang kuantitatif:</p>
<ul>
<li>Defokus 4 gelombang: Δz = 8 × λ<sub>mm</sub> × N² (misal 0,44 mm pada f/10).</li>
<li>Pusatkan bintang; bandingkan ketajaman cincin terluar dan ukuran bayangan sekunder intra- serta ekstra-fokus.</li>
<li>Bayangan sekunder tak konsentris: kolimasikan sebelum menilai aberasi sferis.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Refraktor 100 mm f/8 (λ = 0,00055 mm) memerlukan defokus 4 gelombang Δz = 8 × 0,00055 × 64 = 0,282 mm tiap sisi fokus. Tepi intra-fokus terang-tajam dan ekstra-fokus kabur menandakan over-koreksi aberasi sferis.</p>
<ul>
<li>Latihan meniru: Hitung Δz defokus 4 gelombang untuk Newton 200 mm f/5.</li>
<li>Latihan mengubah: Bedakan astigmatisme cermin dari astigmatisme mata pengamat.</li>
</ul>
<h4>Batas Cakupan</h4><p>Penyetelan sekrup kolimasi Newton dan SCT: Subbab 13.B dan 13.C.</p>
<h4>Keterkaitan</h4><p>Dasar diagnosis optik sebelum penyelarasan Newton (Subbab 13.B).</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 16 (§16.1–16.3). 2) Jean Texereau (1984), <em>How to Make a Telescope</em>, Ed. 2, Bab XIV (§XIV-1).</p>
</details>
<details>
<summary><h3>B. Kolimasi Teleskop Newton: Cheshire dan Kolimator Laser</h3></summary>
<p><strong>Catatan:</strong> Selaraskan sumbu optik primer paraboloid dengan pusat focuser; f-ratio cepat memerlukan toleransi ketat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung toleransi kolimasi primer Δ<sub>kol</sub>; setel sekunder dan primer dengan Cheshire atau laser.</p>
<h4>Poin bahasan</h4><p>Untuk koma ≤ λ/4, toleransi primer Δ<sub>kol</sub> ≈ 0,0055·N³ mm pada permukaan primer atau 0,022·N³ mm pada bidang fokus; Dua tahap: pusatkan dan bulatkan sekunder di bawah focuser dengan <em>sight tube/Cheshire</em>, lalu pusatkan pantulan tanda donat primer; <em>Barlowed Laser</em> mengurangi galat laser yang tidak lurus di focuser saat menyetel primer; Verifikasi dengan uji bintang pada pembesaran tinggi.</p>
<h4>Definisi &amp; notasi</h4><p>Geser berkas bidang fokus d<sub>kol</sub> = 0,022·N³ (mm); kemiringan maksimum primer α<sub>max</sub> = d<sub>kol</sub> / (2·f).</p>
<h4>Rumus &amp; prosedur</h4><p>Kolimasi Newton dua tahap:</p>
<ul>
<li>Hitung toleransi geser sumbu bidang fokus: d<sub>kol</sub> = 0,022·N³ mm.</li>
<li>Atur tiga sekrup sekunder hingga tanda donat primer berpusat di Cheshire atau sinar laser.</li>
<li>Atur tiga sekrup primer hingga donat kembali ke lubang intip Cheshire atau cincin target <em>Barlowed Laser</em>.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Newton 250 mm f/4 (f = 1.000 mm): d<sub>kol</sub> = 0,022 × 4³ = 1,41 mm; α<sub>max</sub> = 1,41 / (2 × 1.000) = 0,000705 rad = 2,42′. Pada f/8, toleransi 11,26 mm atau 8× lebih longgar.</p>
<ul>
<li>Latihan meniru: Hitung d<sub>kol</sub> dan α<sub>max</sub> untuk Newton 200 mm f/5 (f = 1.000 mm).</li>
<li>Latihan mengubah: Mengapa laser tunggal tanpa lensa Barlow dapat keliru menyetel primer?</li>
</ul>
<h4>Batas Cakupan</h4><p>Fabrikasi sel cermin primer 9-titik atau 18-titik tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menerapkan batas koma Subbab 3.B dan uji bintang 13.A sebelum kolimasi SCT/RC pada 13.C.</p>
<p><strong>Sumber:</strong> 1) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 5. 2) Jean Texereau (1984), <em>How to Make a Telescope</em>, Ed. 2, Bab XIV (§XIV-1).</p>
</details>
<details>
<summary><h3>C. Kolimasi Schmidt-Cassegrain dan Ritchey-Chrétien</h3></summary>
<p><strong>Catatan:</strong> SCT: setel sekunder; RC: kedua cermin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Kolimasi sekunder SCT tiga titik; bedakan setelan koma dan astigmatisme RC.</p>
<h4>Poin bahasan</h4><p>SCT: jangan setel primer dan pelat korektor; setel tiga sekrup kemiringan sekunder dengan bintang defokus; Putar sekrup di sisi cincin tersempit/tebal untuk menggerakkan bintang; pusatkan ulang; RC: dua cermin hiperboloid peka desenter dan kemiringan; gunakan kolimator Takahashi atau pola defokus pusat dan sudut medan; Gunakan sekrup tangan (<em>Bob's Knobs</em>) atau kunci hex, bukan obeng Phillips bawaan, demi keamanan pelat korektor.</p>
<h4>Definisi &amp; notasi</h4><p>Tiga sekrup kolimasi berjarak 120°. Kemiringan sekunder memicu koma aksial SCT; RC dapat menunjukkan astigmatisme simetris di tepi.</p>
<h4>Rumus &amp; prosedur</h4><p>Kolimasi SCT di langit malam:</p>
<ul>
<li>Aklimatisasikan tabung 45–60 menit; bidik bintang terang dekat zenit pada ~200×.</li>
<li>Defokus sedikit hingga tampak 3–4 cincin; amati pergeseran bayangan hitam sekunder.</li>
<li>Putar sekrup sejajar sisi cincin tersempit 1/12–1/8 putaran; kencangkan satu dan sedikit kendurkan dua lainnya. Pusatkan ulang bintang; ulangi hingga cincin konsentris pada fokus tajam.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Pada SCT 203 mm f/10 (f = 2.032 mm), kemiringan sekunder 0,2° menggeser koma aksial dan menurunkan Strehl dari 0,92 menjadi di bawah 0,65. Tiga siklus sekrup M4, masing-masing 1/16 putaran (pitch 0,7 mm → langkah ~0,04 mm), memulihkan konsentrisitas dan cakram Airy tanpa ekor sebelah.</p>
<ul>
<li>Latihan meniru: Sekrup M3 ber-pitch 0,5 mm diputar 1/8 putaran pada radius 25 mm dari pusat sekunder. Berapa menit busur kemiringan cermin?</li>
<li>Latihan mengubah: Mengapa bintang perlu dipusatkan ulang setelah setiap putaran sekrup SCT?</li>
</ul>
<h4>Batas Cakupan</h4><p><em>Mirror spacing adjustment</em> RC tingkat observatorium tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melengkapi kolimasi Subbab 13.B sebelum uji laboratorium cermin Subbab 13.D.</p>
<p><strong>Sumber:</strong> 1) Jean Texereau (1984), <em>How to Make a Telescope</em>, Ed. 2, Bab XIV (§XIV-2). 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 5.</p>
</details>
<details>
<summary><h3>D. Uji Foucault (Knife-Edge) dan Uji Ronchi untuk Figur Cermin</h3></summary>
<p><strong>Catatan:</strong> Ukur kelengkungan cermin hingga nanometer dengan pisau silet atau kisi di pusat kelengkungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung posisi pisau antar-zona paraboloid dan tafsirkan pola Ronchi.</p>
<h4>Poin bahasan</h4><p>Uji Foucault menempatkan sumber titik dan pisau di pusat kelengkungan R = 2f; bayangan gelap menunjukkan penyimpangan kemiringan permukaan sekitar 10 nm; Fokus longitudinal zona berjari-jari h: sumber bergerak bersama pisau, Δx = h² / R; sumber diam, Δx = h² / (2R); Topeng Couder mengukur Δx dari zona pusat ke tepi; Ronchi memakai kisi 4–10 garis/mm: garis lurus paralel menunjukkan bola sempurna; lengkung tong/bantal menunjukkan paraboloid atau aberasi zona.</p>
<h4>Definisi &amp; notasi</h4><p>Jari-jari zona h (mm); jari-jari kelengkungan R = 2f (mm); pergeseran pisau Δx (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Target pembacaan Couder:</p>
<ul>
<li>Bagi radius cermin D/2 menjadi 4–5 zona berjari-jari efektif h<sub>k</sub>.</li>
<li>Untuk sumber bergerak, hitung Δx<sub>k</sub> = h<sub>k</sub>² / R.</li>
<li>Bandingkan Δx<sub>ukur</sub> dengan Δx<sub>teori</sub> untuk memetakan profil muka gelombang.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Cermin Newton D = 200 mm f/5 (R = 2.000 mm), topeng Couder 4 zona: h<sub>1</sub> = 32 mm, h<sub>2</sub> = 55 mm, h<sub>3</sub> = 74 mm, h<sub>4</sub> = 92 mm; sumber bergerak. Target dari pusat: Δx<sub>1</sub> = 32²/2.000 = 0,51 mm, Δx<sub>2</sub> = 55²/2.000 = 1,51 mm, Δx<sub>3</sub> = 74²/2.000 = 2,74 mm, Δx<sub>4</sub> = 92²/2.000 = 4,23 mm.</p>
<ul>
<li>Latihan meniru: Hitung Δx untuk h = 40 mm, 80 mm, dan 115 mm pada cermin D = 250 mm f/4 (R = 2.000 mm), dengan sumber diam (Δx = h²/(2R)).</li>
<li>Latihan mengubah: Mengapa Ronchi lebih cepat mendeteksi <em>turned-down edge</em>, sedangkan Foucault lebih presisi kuantitatif?</li>
</ul>
<h4>Batas Cakupan</h4><p>Interferometri Bath atau Shack-Fizeau berbasis laser tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menghubungkan uji optik laboratorium dengan toleransi mekanis sistem terpasang (Subbab 13.E).</p>
<p><strong>Sumber:</strong> 1) Jean Texereau (1984), <em>How to Make a Telescope</em>, Ed. 2, Bab II (§II-3) &amp; Bab VII (§VII-4). 2) Warren J. Smith (2008), <em>Modern Optical Engineering</em>, Ed. 4, Bab 16.</p>
</details>
<details>
<summary><h3>E. Toleransi Kemiringan, Desenter, dan Pelenturan Tabung</h3></summary>
<p><strong>Catatan:</strong> Batasi kesalahan mekanis untuk menjaga Strehl ≥ 0,80 sepanjang gerak teleskop horizon–zenit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung kemiringan akibat pelenturan sel/tabung; bandingkan dengan toleransi optik.</p>
<h4>Poin bahasan</h4><p>Bedakan desenter lateral, tilt sudut, dan despace aksial; Primer f/2 (SCT/RC): toleransi desenter sekunder sekitar 0,1–0,3 mm; Bandingkan defleksi tabung baja, aluminium, dan rangka Serrurier yang menjaga kesejajaran primer–sekunder; Susun anggaran kesalahan agar RSS muka gelombang &lt; λ/14 RMS.</p>
<h4>Definisi &amp; notasi</h4><p>δy: pergeseran lateral (mm); δθ: kemiringan (menit busur); σ<sub>tot</sub> = √(Σ σ<sub>i</sub>²): kombinasi kuadratik.</p>
<h4>Rumus &amp; prosedur</h4><p>Anggaran toleransi optik-mekanis:</p>
<ul>
<li>Tentukan RMS fabrikasi cermin (σ<sub>opt</sub>), kolimasi (σ<sub>kol</sub>), dan pelenturan gravitasi (σ<sub>flex</sub>).</li>
<li>Hitung σ<sub>tot</sub> = √(σ<sub>opt</sub>² + σ<sub>kol</sub>² + σ<sub>flex</sub>²).</li>
<li>Syarat: σ<sub>tot</sub> ≤ 0,071λ untuk Strehl ≥ 0,80.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Untuk σ<sub>opt</sub> = 0,040λ RMS, σ<sub>kol</sub> = 0,035λ RMS, dan σ<sub>tot</sub> = 0,071λ (Strehl 0,82), batas pelenturan: σ<sub>flex</sub> = √(0,071² − 0,040² − 0,035²) = √(0,00504 − 0,00160 − 0,00123) = √0,00221 = 0,047λ RMS.</p>
<ul>
<li>Latihan meniru: Hitung Strehl gabungan dengan aproksimasi Maréchal untuk σ<sub>opt</sub> = 0,035λ, σ<sub>kol</sub> = 0,030λ, dan σ<sub>flex</sub> = 0,040λ.</li>
<li>Latihan mengubah: Bagaimana rangka Serrurier menjaga kesejajaran sumbu primer–sekunder saat tabung besar melendut?</li>
</ul>
<h4>Batas Cakupan</h4><p>FEA sel cermin multi-titik tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menutup keselarasan internal teleskop sebelum pengaruh atmosfer Bumi (Bab 14).</p>
<p><strong>Sumber:</strong> 1) Harrie Rutten &amp; Martin van Venrooij (1988), <em>Telescope Optics</em>, Bab 16 (§16.1–16.5). 2) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 6 (§6.5).</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Atmosfer Bumi dan Batasan Seeing</h2></summary>
<p><strong>Catatan:</strong> Turbulensi membelokkan gelombang bintang; bab ini merangkum Kolmogorov, Fried, seeing, sintilasi, dispersi, dan seeing lokal.</p>
<details>
<summary><h3>A. Turbulensi Atmosfer Model Kolmogorov dan Parameter Koherensi Fried (r<sub>0</sub>)</h3></summary>
<p><strong>Catatan:</strong> Turbulensi membatasi bukaan koheren teleskop darat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung r<sub>0</sub> terhadap panjang gelombang dan jarak zenit; bandingkan dengan diameter teleskop.</p>
<h4>Poin bahasan</h4><p>Energi Kolmogorov mengalir dari pusaran besar (<em>outer scale</em> L<sub>0</sub> ~10–100 m) ke kecil (<em>inner scale</em> l<sub>0</sub> ~mm); r<sub>0</sub> menandai varians fase ~1 rad²; lazimnya 5–20 cm pada λ = 500 nm; Penskalaan: r<sub>0</sub> ∝ λ<sup>6/5</sup>·(cos z)<sup>3/5</sup>; Tanpa optika adaptif, teleskop 4 meter dibatasi resolusi bukaan r<sub>0</sub> (hanya ~15 cm).</p>
<h4>Definisi &amp; notasi</h4><p>r<sub>0</sub> (cm atau m); panjang gelombang λ (μm); jarak zenit z (°); koefisien struktur indeks bias C<sub>n</sub>².</p>
<h4>Rumus &amp; prosedur</h4><p>Skalakan r<sub>0</sub> terhadap panjang gelombang dan jarak zenit:</p>
<ul>
<li>Acuan: r<sub>0</sub> = 10 cm pada λ<sub>0</sub> = 0,50 μm di zenit.</li>
<li>r<sub>0</sub>(λ) = r<sub>0</sub>(λ<sub>0</sub>)·(λ / λ<sub>0</sub>)<sup>1,2</sup>.</li>
<li>Pada jarak zenit z, kalikan (cos z)<sup>0,6</sup>.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Untuk r<sub>0</sub> = 12 cm pada λ<sub>0</sub> = 0,50 μm di zenit, pita K λ = 2,20 μm dan z = 45° (cos 45° = 0,7071): r<sub>0</sub> = 12 × (2,20 / 0,50)<sup>1,2</sup> × (0,7071)<sup>0,6</sup> = 12 × 5,914 × 0,8123 = 57,6 cm. Citra inframerah lebih stabil daripada citra biru.</p>
<ul>
<li>Latihan meniru: Hitung r<sub>0</sub> pada λ = 1,25 μm (pita J), z = 30°, jika r<sub>0</sub>(0,50 μm, 0°) = 10 cm.</li>
<li>Latihan mengubah: Mengapa D = 80 mm saat r<sub>0</sub> = 12 cm menghasilkan citra nyaris tak pecah, sedangkan D = 300 mm menampilkan pola spekel (<em>speckle</em>)?</li>
</ul>
<h4>Batas Cakupan</h4><p>Koreksi aktif turbulensi: Bab 15.</p>
<h4>Keterkaitan</h4><p>r<sub>0</sub> menentukan ukuran seeing (Subbab 14.B).</p>
<p><strong>Sumber:</strong> 1) John W. Hardy (1998), <em>Adaptive Optics for Astronomical Telescopes</em>, Bab 3 (§3.1–3.3). 2) Pierre Léna dkk. (2012), <em>Observational Astrophysics</em>, Ed. 3, Bab 2 (§2.2).</p>
</details>
<details>
<summary><h3>B. Skala Seeing (FWHM), Waktu Koherensi (τ<sub>0</sub>), dan Sudut Isoplanatik (θ<sub>0</sub>)</h3></summary>
<p><strong>Catatan:</strong> r<sub>0</sub> menentukan lebar citra, perubahan atmosfer, dan medan koreksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung FWHM, waktu koherensi, dan sudut isoplanatik dari profil angin.</p>
<h4>Poin bahasan</h4><p>Seeing jangka panjang: θ<sub>seeing</sub> = 0,98·λ / r<sub>0</sub> rad (~20″ / r<sub>0,cm</sub> pada 500 nm); Waktu koherensi τ<sub>0</sub> = 0,314·r<sub>0</sub> / v<sub>angin</sub>; umumnya 2–15 ms di cahaya tampak, menentukan kecepatan sensor optika adaptif; Sudut isoplanatik θ<sub>0</sub> = 0,314·r<sub>0</sub> / (h<sub>turb</sub>·sec z); ~2″–4″ di cahaya tampak, membatasi koreksi satu bintang pandu; Skala Pickering (1–10) dan Antoniadi (I–V) menilai seeing visual.</p>
<h4>Definisi &amp; notasi</h4><p>FWHM seeing (″); τ<sub>0</sub> (ms); θ<sub>0</sub> (″); v<sub>angin</sub> (m/s); h<sub>turb</sub> (m).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung tiga parameter operasional dari r<sub>0</sub>:</p>
<ul>
<li>Seeing FWHM: θ<sub>seeing</sub> = 0,98 × (λ / r<sub>0</sub>) × 206.265″.</li>
<li>Waktu koherensi: τ<sub>0</sub> = 0,314 × r<sub>0</sub> / v<sub>angin</sub>.</li>
<li>Sudut isoplanatik di zenit: θ<sub>0</sub> = 0,314 × (r<sub>0</sub> / h<sub>turb</sub>) × 206.265″.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Untuk r<sub>0</sub> = 15 cm (0,15 m), λ = 550 nm (5,5×10<sup>−7</sup> m), v = 12 m/s, h<sub>turb</sub> = 4.000 m: θ<sub>seeing</sub> = 0,98 × (5,5×10<sup>−7</sup> / 0,15) × 206.265 = 0,74″; τ<sub>0</sub> = 0,314 × 0,15 / 12 = 0,00393 s ≈ 3,9 ms; θ<sub>0</sub> = 0,314 × (0,15 / 4.000) × 206.265 = 2,43″.</p>
<ul>
<li>Latihan meniru: Hitung θ<sub>seeing</sub>, τ<sub>0</sub>, dan θ<sub>0</sub> untuk r<sub>0</sub> = 6 cm, λ = 550 nm, v = 15 m/s, h<sub>turb</sub> = 3.000 m.</li>
<li>Latihan mengubah: Dampak perubahan λ dari 550 nm ke 2.200 nm pada τ<sub>0</sub> dan θ<sub>0</sub>?</li>
</ul>
<h4>Batas Cakupan</h4><p><em>Lucky imaging</em> digital: Buku 11 &amp; 15; batas atmosfer optika adaptif: Bab 15.</p>
<h4>Keterkaitan</h4><p>Mengembangkan r<sub>0</sub> dari 14.A; lanjut ke sintilasi dan gerakan citra di 14.C.</p>
<p><strong>Sumber:</strong> 1) John W. Hardy (1998), <em>Adaptive Optics for Astronomical Telescopes</em>, Bab 3 (§3.4) &amp; Bab 4. 2) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 16 (§16.1–16.2).</p>
</details>
<details>
<summary><h3>C. Sintilasi (Scintillation) Bintang versus Gerakan Citra</h3></summary>
<p><strong>Catatan:</strong> Sintilasi mengubah kecerahan; seeing mengubah posisi/ketajaman. Bukaan besar meredam kedip.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan indeks sintilasi terhadap D<sup>−2/3</sup>, massa udara, dan kedip planet yang lemah.</p>
<h4>Poin bahasan</h4><p>Turbulensi ~10 km (tropopause) memfokuskan/menyebarkan berkas dan memicu sintilasi; Varians σ<sub>I</sub>² ∝ D<sup>−7/3</sup>·X<sup>3</sup>; simpangan baku integrasi singkat σ<sub>I</sub> ∝ D<sup>−7/6</sup>·X<sup>1,5</sup>; X = sec z; <em>Aperture averaging</em> merata-ratakan berkas acak pada bukaan besar, mengurangi kedip dan menyisakan pelebaran citra; Planet berdiameter sudut 15″–45″ melampaui sel Fresnel √(λ·h) ≈ 7 cm; kedipnya lebih lemah daripada bintang titik.</p>
<h4>Definisi &amp; notasi</h4><p>Indeks sintilasi σ<sub>I</sub> = fluktuasi intensitas relatif ΔI/I; zona Fresnel r<sub>F</sub> = √(λ·h<sub>turb</sub>); massa udara X = sec z.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan sintilasi pada bukaan dan ketinggian berbeda:</p>
<ul>
<li>Hitung r<sub>F</sub> = √(λ·h<sub>turb</sub>) (~7–8 cm untuk h = 10 km, λ = 550 nm), lalu bandingkan dengan D.</li>
<li>X = 1 / cos(z); rasio simpangan sintilasi ~ (X<sub>2</sub>/X<sub>1</sub>)<sup>1,5</sup>.</li>
<li>Untuk D &gt; r<sub>F</sub> dan eksposur sama, rasio peredaman ~ (D<sub>2</sub>/D<sub>1</sub>)<sup>−7/6</sup> (atau D<sup>−2/3</sup> pada eksposur integrasi).</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Pada h = 10.000 m, λ = 550 nm: r<sub>F</sub> = √(5,5×10<sup>−7</sup> × 10.000) = 0,074 m = 7,4 cm. Mata (D = 0,7 cm ≪ 7,4 cm) melihat kedipan kuat. Teleskop D = 200 mm (20 cm &gt; 7,4 cm) meredam fluktuasi: (20 / 0,7)<sup>−7/6</sup> ≈ 33,4<sup>−1,167</sup> ≈ 0,017, hampir 60 kali.</p>
<ul>
<li>Latihan meniru: Hitung r<sub>F</sub> pada λ = 500 nm untuk turbulensi di ketinggian 8.000 m dan 16.000 m.</li>
<li>Latihan mengubah: Mengapa Sirius pada ketinggian 15° tampak berkedip merah-biru-hijau, tetapi tenang dekat zenit?</li>
</ul>
<h4>Batas Cakupan</h4><p>Presisi fotometri milimagnitudo akibat sintilasi: Buku 11.</p>
<h4>Keterkaitan</h4><p>Melengkapi dinamika atmosfer 14.B; mendahului dispersi warna 14.D.</p>
<p><strong>Sumber:</strong> 1) Pierre Léna dkk. (2012), <em>Observational Astrophysics</em>, Ed. 3, Bab 2 (§2.2). 2) John W. Hardy (1998), <em>Adaptive Optics for Astronomical Telescopes</em>, Bab 3 (§3.5).</p>
</details>
<details>
<summary><h3>D. Dispersi Atmosfer dan Korektor Dispersi Atmosfer (ADC)</h3></summary>
<p><strong>Catatan:</strong> Atmosfer membiaskan spektrum menjadi warna vertikal, terutama dekat horizon; ADC mengoreksinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung dispersi 400–700 nm dari jarak zenit dan menjelaskan prisma Risley pada ADC.</p>
<h4>Poin bahasan</h4><p>Atmosfer bertindak sebagai prisma; indeks bias biru melebihi merah (Δn<sub>400–700</sub> ≈ 6,7 × 10<sup>−6</sup> di permukaan laut); Dispersi total ΔR ≈ 1,38″ × tan(z) di permukaan laut, sebanding dengan tekanan P/P<sub>0</sub>; Pada ketinggian 20° (z = 70°), tepi biru-merah Jupiter terpisah ~3,8″, melebihi batas Airy 0,7″; ADC menyatukan warna memakai dua prisma baji tipis (<em>Risley prisms</em>) yang berputar berlawanan.</p>
<h4>Definisi &amp; notasi</h4><p>Jarak zenit z = 90° − h (°); ΔR (″) = selisih refraksi λ<sub>biru</sub> dan λ<sub>merah</sub>; P = tekanan lokal (hPa).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung dispersi untuk menentukan kebutuhan ADC:</p>
<ul>
<li>Jarak zenit: z = 90° − h.</li>
<li>Dispersi vertikal (400–700 nm): ΔR = 1,38″ × (P / 1.013,25) × tan(z).</li>
<li>Bandingkan dengan batas Rayleigh θ<sub>R</sub> = 138″ / D<sub>mm</sub>; jika ΔR &gt; θ<sub>R</sub>, gunakan ADC untuk mempertajam planet.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Pada P = 1.013 hPa, Saturnus di h = 22° (z = 68°, tan 68° = 2,475) diamati dengan SCT 250 mm (θ<sub>R</sub> = 0,55″). ΔR = 1,38″ × 2,475 = 3,42″, lebih dari 6 kali batas difraksi. ADC di depan okuler/Barlow menetralkan dispersi: dua prisma baji diputar berlawanan sebesar 3,42″ untuk menghilangkan pinggiran biru-merah dan menajamkan cincin.</p>
<ul>
<li>Latihan meniru: Hitung ΔR (400–700 nm) pada h = 30° di Observatorium Bosscha (P ≈ 870 hPa), lalu bandingkan dengan θ<sub>R</sub> teleskop 200 mm.</li>
<li>Latihan mengubah: Mengapa ADC tak diperlukan dekat zenit (h &gt; 75°)?</li>
</ul>
<h4>Batas Cakupan</h4><p>Penyetelan ADC untuk kamera warna digital dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menghubungkan refraksi atmosfer (Buku 9 Bab 1), optik korektor, dan seeing lokal 14.E.</p>
<p><strong>Sumber:</strong> 1) Jean Meeus (1998), <em>Astronomical Algorithms</em>, Ed. 2, Bab 16. 2) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.24).</p>
</details>
<details>
<summary><h3>E. Seeing Lokal: Panas Tanah, Arus Konveksi Tabung, dan Efek Kubah</h3></summary>
<p><strong>Catatan:</strong> Turbulensi lokal teleskop/lingkungan dapat melampaui dampak turbulensi atmosfer tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung kapasitas panas cermin; kendalikan <em>tube seeing</em> dan <em>dome seeing</em>.</p>
<h4>Poin bahasan</h4><p>Sumber seeing: atmosfer bebas (<em>free-air</em>), lapisan batas tanah (~10–50 m), serta <em>tube/dome seeing</em>; ΔT = 2 °C antara cermin tebal dan udara memicu konveksi di depan permukaan pantul; Kurangi gangguan dengan bahan berekspansi rendah (Pyrex/Suprax, Zerodur, ULE) dan kipas belakang; Hindari beton/aspal gelap penyimpan panas; buka celah kubah 1–2 jam sebelum pengamatan.</p>
<h4>Definisi &amp; notasi</h4><p>m<sub>kaca</sub> = massa kaca (kg); c ≈ 840 J/(kg·°C); Q = m·c·ΔT (Joule); α = koefisien muai termal (ppm/°C).</p>
<h4>Rumus &amp; prosedur</h4><p>Aklimatisasi teleskop secara termal:</p>
<ul>
<li>Energi buang: Q = m<sub>kaca</sub> × c × (T<sub>simpan</sub> − T<sub>malam</sub>).</li>
<li>Kipas belakang/aliran melintasi cermin memangkas tunggu 90 menit menjadi ~20–30 menit.</li>
<li>Tempatkan teleskop di rumput/tanah terbuka, jauh dari dinding dan atap pemancar panas.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Cermin Newton 300 mm, borosilikat, m = 6,5 kg, c = 840 J/(kg·°C), turun 29 °C ke 19 °C (ΔT = 10 °C): Q = 6,5 × 840 × 10 = 54.600 J. Konveksi alami ~10 W memerlukan 54.600 / 10 ≈ 5.460 detik (91 menit); kipas ~35 W memangkasnya menjadi ~26 menit.</p>
<ul>
<li>Latihan meniru: Hitung Q (Joule) dan waktu pendinginan pasif (daya 8 W) untuk cermin 250 mm, massa 4,0 kg, ΔT = 8 °C.</li>
<li>Latihan mengubah: Mengapa Zerodur (α ≈ 0,02 ppm/°C) tak berubah bentuk fokus saat mendingin, tetapi tetap menimbulkan <em>tube seeing</em> jika 4 °C lebih hangat dari udara?</li>
</ul>
<h4>Batas Cakupan</h4><p>Ventilasi kubah observatorium profesional: Subbab 16.C.</p>
<h4>Keterkaitan</h4><p>Menutup batas atmosfer dan mengantar optika adaptif Bab 15.</p>
<p><strong>Sumber:</strong> 1) Jean Texereau (1984), <em>How to Make a Telescope</em>, Ed. 2, Bab XV (§XV-1–XV-2). 2) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.24).</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Teknik Mengatasi Batasan Atmosfer: Optika Aktif dan Adaptif</h2></summary>
<p><strong>Catatan:</strong> Optika aktif dan adaptif memakai umpan balik untuk mengoreksi cermin dan turbulensi. Bab ini mencakup sensor muka gelombang, cermin deformabel, bintang pandu, Strehl, dan MCAO.</p>
<details>
<summary><h3>A. Optika Aktif (Frekuensi Rendah) versus Optika Adaptif (Frekuensi Tinggi)</h3></summary>
<p><strong>Catatan:</strong> Kendali cermin: detik–menit atau milidetik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan tujuan, lebar pita, dan aktuator optika aktif/adaptif.</p>
<h4>Poin bahasan</h4><p>Optika Aktif (<em>Active Optics</em>): koreksi pelenturan gravitasi, angin lambat, dan gradien termal pada &lt; 0,1–1 Hz; Optika Adaptif (<em>Adaptive Optics</em>, AO): koreksi turbulensi waktu-nyata dengan cermin ringan pada pupil terkonjugasi; 100–2.000 Hz; Aktuator AO sebanding dengan (D / r<sub>0</sub>)²: ratusan–ribuan untuk teleskop 8–39 m; Optika aktif menjaga bentuk cermin primer; AO memulihkan batas difraksi 0,02″–0,05″.</p>
<h4>Definisi &amp; notasi</h4><p>Lebar pita kendali tertutup f<sub>3dB</sub> (Hz); N<sub>act</sub> ≈ (D / r<sub>0</sub>)².</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi kompleksitas AO untuk bukaan D:</p>
<ul>
<li>Hitung parameter Fried r<sub>0</sub> pada panjang gelombang λ.</li>
<li>Hitung N<sub>act</sub> ≈ (π/4)·(D / r<sub>0</sub>)² (atau ~ (D / r<sub>0</sub>)²).</li>
<li>Tetapkan laju sampel minimum f<sub>sampel</sub> ≈ 10 / τ<sub>0</sub> (sekitar 500–2.000 Hz pada cahaya tampak/NIR).</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Teleskop 8,2 m (seperti VLT), pita K (λ = 2,2 μm), r<sub>0</sub> = 0,60 m, dan τ<sub>0</sub> = 18 ms: N<sub>act</sub> ≈ (8,2 / 0,60)² = 13,67² ≈ 187 aktuator; praktiknya 185–241 aktuator, cermin sekunder deformabel lebih padat, dan loop ~500 Hz. Pada λ = 0,55 μm (r<sub>0</sub> = 0,12 m), kebutuhan (8,2/0,12)² ≈ 4.669 aktuator.</p>
<ul>
<li>Latihan meniru: Hitung N<sub>act</sub> minimum teleskop 10 m pada λ = 1,65 μm jika r<sub>0</sub> = 0,45 m.</li>
<li>Latihan mengubah: Mengapa cermin primer monolitik berat berdiameter 8 meter tak dapat digetarkan pada 1.000 Hz untuk koreksi AO langsung?</li>
</ul>
<h4>Batas Cakupan</h4><p>Tidak membahas matematis mendalam algoritma rekonstruksi matriks kendali PID/Kalman.</p>
<h4>Keterkaitan</h4><p>Mengaitkan r<sub>0</sub> dan τ<sub>0</sub> Bab 14 dengan koreksi mekanis dan sensor muka gelombang Subbab 15.B.</p>
<p><strong>Sumber:</strong> 1) John W. Hardy (1998), <em>Adaptive Optics for Astronomical Telescopes</em>, Bab 2 (§2.1–2.3). 2) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.22).</p>
</details>
<details>
<summary><h3>B. Sensor Muka Gelombang Shack-Hartmann dan Piramida</h3></summary>
<p><strong>Catatan:</strong> Muka gelombang diukur ratusan kali/detik dengan sedikit kehilangan foton sains.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung pergeseran bintik Shack-Hartmann dan bandingkan sensitivitas sensor piramida.</p>
<h4>Poin bahasan</h4><p>Shack-Hartmann (SHWFS): matriks lenslet membagi pupil menjadi N<sub>sub</sub> bintik fokus; ∂W/∂x menghasilkan Δx = f<sub>lenslet</sub>·(∂W/∂x); Sensor Kurvatur (Roddier): mengukur Laplacian ∇²W dari intensitas intra- dan ekstra-fokus dengan membran bergetar; Sensor Piramida (<em>Pyramid WFS</em>): membagi cahaya bidang fokus menjadi 4 citra pupil; lebih sensitif terhadap foton untuk AO ekstrem (ExAO); Pembagi berkas dikroik mengirim cahaya tampak ke WFS dan inframerah ke kamera sains.</p>
<h4>Definisi &amp; notasi</h4><p>Panjang fokus lenslet f<sub>lenslet</sub> (mm); lebar sub-bukaan d<sub>sub</sub> ≈ r<sub>0</sub>; kemiringan lokal θ<sub>lokal</sub> = Δx / f<sub>lenslet</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung pergeseran bintik Shack-Hartmann:</p>
<ul>
<li>Bagi pupil D menjadi sub-bukaan berdiameter setara r<sub>0</sub>; tiap sub-bukaan dipetakan ke 1 lenslet.</li>
<li>Untuk simpangan sudut θ<sub>lokal</sub>, hitung Δx = f<sub>lenslet</sub> × θ<sub>lokal</sub>; konversikan ke mikrometer untuk rentang dinamis sub-array WFS.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>SHWFS: f<sub>lenslet</sub> = 12 mm (0,012 m), lenslet 0,30 mm, d<sub>sub</sub> = 0,15 m, teleskop 8 m (pembesaran pupil 8 / 0,015? bukan, skala sudut pupil tereduksi M<sub>p</sub> = D / D<sub>pupil_WFS</sub> = 8.000 / 16 = 500×). θ<sub>langit</sub> = 0,5″ menjadi θ<sub>WFS</sub> = 500 × 0,5″ = 250″ = 0,00121 rad. Maka Δx = 12.000 μm × 0,00121 = 14,5 μm.</p>
<ul>
<li>Latihan meniru: Hitung Δx (μm) untuk f<sub>lenslet</sub> = 10 mm, M<sub>p</sub> = 400×, dan θ<sub>langit</sub> = 0,4″.</li>
<li>Latihan mengubah: Mengapa sensor piramida lebih sensitif daripada Shack-Hartmann pada bintang pandu redup setelah loop AO tertutup?</li>
</ul>
<h4>Batas Cakupan</h4><p>Desain detektor EMCCD berkecepatan tinggi di belakang WFS tidak dibahas (Buku 11).</p>
<h4>Keterkaitan</h4><p>Melengkapi pengukur Subbab 15.A sebelum korektor fisik Subbab 15.C.</p>
<p><strong>Sumber:</strong> 1) John W. Hardy (1998), <em>Adaptive Optics for Astronomical Telescopes</em>, Bab 5 (§5.1–5.4). 2) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.22.2).</p>
</details>
<details>
<summary><h3>C. Cermin Deformabel (Deformable Mirror) dan Koreksi Tip-Tilt Cepat</h3></summary>
<p><strong>Catatan:</strong> Tip-tilt (goyangan posisi) dikoreksi terpisah dari riak muka gelombang orde tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai manfaat cermin tip-tilt terpisah bagi stroke DM dan menghitung fitting error.</p>
<h4>Poin bahasan</h4><p>87% varians fase turbulensi Kolmogorov adalah kemiringan keseluruhan (tip-tilt, Zernike Z<sub>2</sub>, Z<sub>3</sub>); FSM cepat menggerakkan citra, membekukan goyangan sebelum DM; DM: pelat kaca tipis/membran, puluhan–ribuan aktuator piezoelektrik/MEMS, stroke ±2–5 μm; alternatifnya cermin sekunder adaptif (ASM); Fitting error akibat jarak aktuator berhingga: σ<sub>fit</sub>² = 0,28·(d<sub>act</sub> / r<sub>0</sub>)<sup>5/3</sup> rad².</p>
<h4>Definisi &amp; notasi</h4><p>d<sub>act</sub>: jarak proyeksi antar-aktuator pada pupil primer (m); stroke dalam μm; σ<sub>fit</sub>²: varians fitting error (rad²).</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi fitting error dan batas Strehl dari jarak aktuator DM:</p>
<ul>
<li>Tentukan d<sub>act</sub> = D / √N<sub>act</sub>.</li>
<li>Hitung σ<sub>fit</sub>² = 0,28 × (d<sub>act</sub> / r<sub>0</sub>)<sup>5/3</sup>.</li>
<li>Estimasi batas rasio Strehl: S<sub>fit</sub> ≈ exp(−σ<sub>fit</sub>²).</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Teleskop D = 8,0 m, d<sub>act</sub> = 0,50 m; λ = 2,2 μm, r<sub>0</sub> = 0,65 m. σ<sub>fit</sub>² = 0,28 × (0,50 / 0,65)<sup>5/3</sup> = 0,28 × 0,7692<sup>1,667</sup> = 0,28 × 0,645 = 0,1806 rad². Batas Strehl dari fitting error saja: S<sub>fit</sub> ≈ exp(−0,1806) = 0,835 (83,5%).</p>
<ul>
<li>Latihan meniru: Hitung σ<sub>fit</sub>² dan S<sub>fit</sub> untuk d<sub>act</sub> = 0,25 m dan r<sub>0</sub> = 0,65 m.</li>
<li>Latihan mengubah: Mengapa DM ber-stroke ±3 μm cepat jenuh (saturate) tanpa cermin tip-tilt terpisah?</li>
</ul>
<h4>Batas Cakupan</h4><p>Elektronika driver tegangan tinggi piezoelektrik tidak dibahas.</p>
<h4>Keterkaitan</h4><p>WFS Subbab 15.B terhubung ke aktuator, sebelum bintang pandu Subbab 15.D.</p>
<p><strong>Sumber:</strong> 1) John W. Hardy (1998), <em>Adaptive Optics for Astronomical Telescopes</em>, Bab 6 (§6.1–6.4). 2) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 16 (§16.3).</p>
</details>
<details>
<summary><h3>D. Bintang Pandu Alami (NGS) versus Bintang Pandu Laser (LGS)</h3></summary>
<p><strong>Catatan:</strong> LGS mengatasi kelangkaan bintang terang dengan bintang buatan di lapisan natrium sekitar 90 km.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung anisoplanatisme fokus LGS dan menjelaskan kebutuhan NGS untuk <em>tip-tilt</em>.</p>
<h4>Poin bahasan</h4><p>NGS m &lt; 13 dalam radius θ<sub>0</sub> tersedia di &lt; 1–5% langit; Laser natrium 589 nm mengeksitasi natrium pada H<sub>Na</sub> ≈ 90 km, menghasilkan bintang buatan ~9–10 mag; Efek Kerucut (<em>Cone Effect</em> / <em>Focus Anisoplanatism</em>): LGS pada 90 km tak menyampel tepi atas silinder atmosfer; LGS tak peka terhadap <em>tip-tilt</em> karena lintasan pergi-pulang melewati atmosfer sama; perlu 1 NGS redup (m ~ 17–19).</p>
<h4>Definisi &amp; notasi</h4><p>Ketinggian natrium H<sub>Na</sub> ≈ 90 km; panjang gelombang eksitasi D<sub>2</sub> λ<sub>Na</sub> = 589,2 nm; pergeseran fokus aksial LGS terhadap bintang tak hingga Δf = f² / H<sub>Na</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung pergeseran fokus WFS saat mengunci LGS:</p>
<ul>
<li>Tentukan fokus efektif teleskop f (m) dan H<sub>Na</sub> = 90.000 / cos(z) m.</li>
<li>Hitung fokus citra LGS di belakang fokus tak hingga: Δf ≈ f² / H<sub>Na</sub>.</li>
<li>Pastikan rel geser WFS mengakomodasi Δf saat z berubah.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Teleskop 8,2 m, fokus Nasmyth f = 120 m, mengarahkan laser natrium ke H<sub>Na</sub> = 90.000 m di zenit (z = 0°). Citra LGS di belakang fokus bintang jauh sebesar Δf = 120² / 90.000 = 14.400 / 90.000 = 0,160 m (160 mm). Pada z = 45° (H<sub>Na</sub> = 90.000 / 0,7071 = 127.280 m), pergeseran 14.400 / 127.280 = 0,113 m.</p>
<ul>
<li>Latihan meniru: Hitung Δf pada f = 150 m di zenit (H = 90 km) dan z = 60° (H = 180 km).</li>
<li>Latihan mengubah: Mengapa teleskop 30–39 meter (seperti ELT) memakai beberapa LGS untuk tomografi, bukan satu laser?</li>
</ul>
<h4>Batas Cakupan</h4><p>Tidak membahas keselamatan penerbangan atau koordinasi satelit saat laser ditembakkan.</p>
<h4>Keterkaitan</h4><p>Melengkapi AO Subbab 15.A–15.C sebelum kinerja Strehl dan MCAO di Subbab 15.E.</p>
<p><strong>Sumber:</strong> 1) John W. Hardy (1998), <em>Adaptive Optics for Astronomical Telescopes</em>, Bab 7 (§7.1–7.4). 2) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.22).</p>
</details>
<details>
<summary><h3>E. Batas Panjang Gelombang, Strehl Terkoreksi, dan Sistem AO Multi-Konjugat (MCAO)</h3></summary>
<p><strong>Catatan:</strong> Anggaran kesalahan menentukan Strehl; GLAO/MCAO memperluas medan tajam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung Strehl akhir; bedakan lebar medan koreksi SCAO, GLAO, dan MCAO.</p>
<h4>Poin bahasan</h4><p>Varians fase AO: σ<sub>tot</sub>² = σ<sub>fit</sub>² + σ<sub>temp</sub>² + σ<sub>aniso</sub>² + σ<sub>WFS</sub>²; Strehl 0,60–0,90 lebih mudah dicapai di inframerah-dekat (1,2–2,2 μm) daripada biru (0,45 μm); SCAO: Strehl puncak di sumbu, turun di luar θ<sub>0</sub> (~2″–15″); GLAO/MCAO: 2–3 cermin terkonjugasi pada 0 km, 5 km, dan 12 km; 4–5 laser menghasilkan medan tajam 1′–2′.</p>
<h4>Definisi &amp; notasi</h4><p>σ<sub>tot</sub>²: varians total (rad²); S: Strehl akhir, S ≈ exp(−σ<sub>tot</sub>²); θ<sub>kor</sub>: lebar medan koreksi seragam.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun anggaran Strehl AO:</p>
<ul>
<li>Jumlahkan varians kesalahan pas (σ<sub>fit</sub>²), keterlambatan waktu (σ<sub>temp</sub>²), anisoplanatisme (σ<sub>aniso</sub>²), dan derau WFS (σ<sub>WFS</sub>²).</li>
<li>Hitung S<sub>akhir</sub> ≈ exp(−σ<sub>tot</sub>²).</li>
<li>Pada sudut θ dari bintang pandu: S(θ) ≈ S<sub>0</sub>·exp[−(θ / θ<sub>0</sub>)<sup>5/3</sup>].</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Pita K (2,2 μm), SCAO: σ<sub>fit</sub>² = 0,15 rad², σ<sub>temp</sub>² = 0,08 rad², σ<sub>WFS</sub>² = 0,10 rad². Pada bintang pandu, σ<sub>aniso</sub>² = 0; jadi σ<sub>tot</sub>² = 0,15 + 0,08 + 0,10 = 0,33 rad² dan S<sub>akhir</sub> ≈ exp(−0,33) = 0,719 (71,9%). Citra mendekati batas difraksi 0,055″ pada teleskop 8 m. Pada 0,55 μm (varians skala λ<sup>−2</sup>? skala r<sub>0</sub><sup>−5/3</sup>, yaitu (4)<sup>2</sup> ≈ 16× lebih besar), Strehl turun di bawah 0,01.</p>
<ul>
<li>Latihan meniru: Hitung S<sub>akhir</sub> untuk MCAO dengan σ<sub>tot</sub>² = 0,48 rad² merata pada medan 90″.</li>
<li>Latihan mengubah: Mengapa GLAO (koreksi lapisan tanah saja) disukai untuk survei spektroskopi medan lebar meski tidak mencapai batas difraksi penuh?</li>
</ul>
<h4>Batas Cakupan</h4><p>Koronagrafi pencitraan eksoplanet dibahas dalam astrofisika instrumentasi lanjutan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 (koreksi atmosfer); membuka Bab 16 (observatorium darat raksasa).</p>
<p><strong>Sumber:</strong> 1) John W. Hardy (1998), <em>Adaptive Optics for Astronomical Telescopes</em>, Bab 9 (§9.1–9.3). 2) Pierre Léna dkk. (2012), <em>Observational Astrophysics</em>, Ed. 3, Bab 5 (§5.4).</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Teleskop Observatorium Profesional dan Segmentasi Cermin</h2></summary>
<p><strong>Catatan:</strong> Cermin di atas 5 m terbatas oleh lentur dan pengecoran monolitik. Bab ini membahas cermin ringan, segmentasi, situs, kubah, interferometri, dan teleskop 25–39 m.</p>
<details>
<summary><h3>A. Batas Massa Cermin Monolitik dan Desain Cermin Ringan</h3></summary>
<p><strong>Catatan:</strong> Cermin solid terbatas 5–6 m; solusinya meniskus tipis aktif dan sarang lebah (<em>honeycomb</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung massa cermin dan memahami batas defleksi gravitasi pelat.</p>
<h4>Poin bahasan</h4><p>Rasio tebal-diameter 1:6 membuat massa meningkat menurut D³ (Hale 5 m = 14,5 ton; BTA 6 m = 42 ton!); Defleksi gravitasi: δ ∝ ρ·g·D⁴ / (E·h²); cermin pasif terbatas sekitar 5–6 m; Meniskus tipis aktif VLT dan Subaru 8,2 m: tebal ~17,5 cm (rasio 1:47), ditopang ratusan aktuator; Sarang lebah borosilikat (<em>Spin-Cast Honeycomb</em>; LBT 8,4 m, Magellan 6,5 m) mengurangi massa ~75% dan mempercepat pendinginan.</p>
<h4>Definisi &amp; notasi</h4><p>Diameter D (m); tebal h (m); massa jenis kaca ρ (Zerodur ≈ 2.530 kg/m³, borosilikat ≈ 2.230 kg/m³); faktor reduksi massa rongga.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan massa cermin klasik dan meniskus tipis:</p>
<ul>
<li>Volume pelat V ≈ π·(D/2)²·h.</li>
<li>Massa M<sub>cermin</sub> = V·ρ (kg).</li>
<li>Rasio aspek D/h: klasik 6:1; meniskus aktif 40:1 hingga 47:1.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Cermin monolitik 8,2 m (D = 8,2 m), rasio tebal klasik 1:6 (h = 1,37 m), dan ρ = 2.530 kg/m³ memiliki massa M = π × 4,1² × 1,37 × 2.530 ≈ 183.000 kg (183 ton), sulit dipindahkan atau didinginkan. Meniskus aktif VLT, h = 0,175 m, bermassa M = π × 4,1² × 0,175 × 2.530 ≈ 23.380 kg (23,4 ton), turun ~87%.</p>
<ul>
<li>Latihan meniru: Hitung massa meniskus D = 4,0 m, tebal h = 0,12 m, dari Zerodur (ρ = 2.530 kg/m³).</li>
<li>Latihan mengubah: Mengapa sarang lebah (<em>honeycomb</em>) LBT 8,4 m memungkinkan udara dingin mengalir di dalam kaca?</li>
</ul>
<h4>Batas Cakupan</h4><p>Penopangan cermin tersegmentasi di atas 8,4 m dibahas pada Subbab 16.B.</p>
<h4>Keterkaitan</h4><p>Beralih dari cermin tunggal ke cermin heksagonal tersegmentasi pada Subbab 16.B.</p>
<p><strong>Sumber:</strong> 1) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 18 (§18.1). 2) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.19.2).</p>
</details>
<details>
<summary><h3>B. Cermin Primer Tersegmentasi: Kontrol Tepi dan Penyelarasan Fasa</h3></summary>
<p><strong>Catatan:</strong> Mozaik Keck (36 segmen) hingga ELT (798) menggantikan cermin monolitik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung luas mozaik heksagonal serta menjelaskan penyelarasan piston, tip, dan tilt hingga skala nanometer.</p>
<h4>Poin bahasan</h4><p>Segmentasi mengatasi batas transportasi dan tungku pengecoran monolitik ~8,4 m; Mozaik: N<sub>seg</sub> segmen heksagonal asferis <em>off-axis</em>, lebar d<sub>hex</sub>; Aktuator dan sensor tepi kapasitif mengendalikan piston (Δz), tip, dan tilt tiap segmen; <em>Phasing</em>: kesalahan piston antarsegmen &lt; λ/20 (~25–30 nm) untuk interferensi konstruktif.</p>
<h4>Definisi &amp; notasi</h4><p>N<sub>seg</sub>: jumlah segmen; d<sub>hex</sub> (m): lebar datar-ke-datar; A<sub>hex</sub> = (√3 / 2)·d<sub>hex</sub>².</p>
<h4>Rumus &amp; prosedur</h4><p>Luas pengumpul efektif dihitung dengan:</p>
<ul>
<li>A<sub>hex</sub> = 0,8660 × d<sub>hex</sub>².</li>
<li>A<sub>tot</sub> = N<sub>seg</sub> × A<sub>hex</sub>.</li>
<li>D<sub>eq</sub> = √(4·A<sub>tot</sub> / π).</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Keck I &amp; II: N<sub>seg</sub> = 36, d<sub>hex</sub> = 1,56 m, diameter sudut-ke-sudut 1,80 m. A<sub>hex</sub> = 0,8660 × 1,56² = 2,107 m²; A<sub>tot</sub> = 36 × 2,107 = 75,87 m²; D<sub>eq</sub> = √(4 × 75,87 / π) = 9,83 m, mendekati desain 10 m setelah celah dikurangi.</p>
<ul>
<li>Latihan meniru: Hitung luas total dan D<sub>eq</sub> GTC (Gran Telescopio Canarias), 36 segmen berdiameter sudut-ke-sudut 1,90 m (d<sub>hex</sub> = 1,645 m).</li>
<li>Latihan mengubah: Mengapa fabrikasi segmen heksagonal cincin terluar lebih rumit daripada cincin dalam?</li>
</ul>
<h4>Batas Cakupan</h4><p>Teleskop generasi 25–39 m: Subbab 16.E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan teknologi cermin 16.A; mendahului situs observatorium pada 16.C.</p>
<p><strong>Sumber:</strong> 1) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 18 (§18.2). 2) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.23).</p>
</details>
<details>
<summary><h3>C. Kubah Observatorium, Ventilasi Aktif, dan Pemilihan Situs (Site Testing)</h3></summary>
<p><strong>Catatan:</strong> Pilih situs dan <em>enclosure</em> untuk meminimalkan turbulensi lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai seeing, uap air, malam cerah, polusi cahaya, dan kubah.</p>
<h4>Poin bahasan</h4><p>Situs kelas dunia Mauna Kea, Cerro Paranal, La Palma, dan Timau berada pada 2.000–4.200 m; aliran laminar, PWV rendah (&lt; 2–3 mm), dan &gt; 70% malam cerah; Kubah bercelah sempit memerangkap udara panas; VLT dan Gemini memakai kisi berventilasi (<em>louvered enclosure</em>) atau desain terbuka; Lantai kubah berpendingin aktif menyelaraskan suhu siang dan perkiraan suhu malam; DIMM (<em>Differential Image Motion Monitor</em>) memantau atmosfer lokal.</p>
<h4>Definisi &amp; notasi</h4><p>PWV (mm): uap air terendapkan; median seeing: FWHM (″); pergantian udara kubah: <em>air changes per hour</em>.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi situs dengan DIMM dan meteorologi:</p>
<ul>
<li>Ukur statistik seeing jangka panjang (kuartil 25%, median 50%, 75%) memakai DIMM dua-lubang yang kebal getaran dudukan.</li>
<li>Pantau persentase malam fotometrik (bebas awan penuh) dan spektroskopik.</li>
<li>Periksa kesesuaian angin dominan dan orientasi bukaan ventilasi.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Cerro Paranal (2.635 m, Gurun Atacama) mencatat median seeing 0,66″, lebih dari 85% malam cerah per tahun, dan PWV tipikal ~2,5 mm. Pendingin kubah VLT menjaga suhu dalam ~11 °C pada siang hari; akibatnya, ΔT cermin 8,2 m dan udara malam mendekati 0 °C saat celah dibuka.</p>
<ul>
<li>Latihan meniru: Mengapa DIMM memakai topeng dua lubang kecil berjarak tetap (misal D = 5 cm, jarak B = 20 cm) untuk mengukur seeing tanpa pengaruh pelacakan dudukan?</li>
<li>Latihan mengubah: Jelaskan keunggulan geografis Gunung Timau (NTT, ~1.300 m), terkait kelangkaan awan, dibanding Jawa Barat yang lebih lembap.</li>
</ul>
<h4>Batas Cakupan</h4><p>Observasi di atas atmosfer dibahas pada Bab 17.</p>
<h4>Keterkaitan</h4><p>Menghubungkan <em>dome seeing</em> Subbab 14.E dengan rekayasa observatorium sebelum penggabungan teleskop pada 16.D.</p>
<p><strong>Sumber:</strong> 1) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.24). 2) Pierre Léna dkk. (2012), <em>Observational Astrophysics</em>, Ed. 3, Bab 2 (§2.1–2.2).</p>
</details>
<details>
<summary><h3>D. Interferometri Optik/Inframerah Darat: Garis Dasar (Baseline) dan Resolusi</h3></summary>
<p><strong>Catatan:</strong> Cahaya dari teleskop terpisah digabungkan untuk menyintesis daya pisah teleskop raksasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung resolusi θ = λ / (2·B) dan kebutuhan garis tunda optik berpresisi panjang gelombang.</p>
<h4>Poin bahasan</h4><p>Prinsip Young dua-celah: baseline B menghasilkan frinji dan resolusi θ<sub>int</sub> ≈ λ / (2·B) rad; Kereta cermin di terowongan vakum menyamakan ΔL = B·sin(z) hingga &lt; λ/10; Visibilitas frinji V(B) mengukur diameter sudut bintang raksasa atau jarak bintang ganda rapat (mili-detik busur); Contoh: VLTI (4× 8,2 m; baseline hingga 200 m) dan CHARA Array (6× 1 m; baseline 330 m).</p>
<h4>Definisi &amp; notasi</h4><p>Garis dasar (<em>baseline</em>) B (m); resolusi θ<sub>int</sub> = λ / (2·B) rad; beda lintasan geometris ΔL = B·sin(θ<sub>z</sub>).</p>
<h4>Rumus &amp; prosedur</h4><p>Resolusi sudut dan kompensasi lintasan:</p>
<ul>
<li>θ<sub>int</sub> = [λ / (2·B)] × 206.265.000 (mili-detik busur, mas).</li>
<li>ΔL = B·sin(θ<sub>z</sub>), dengan θ<sub>z</sub> sudut langit dari zenit.</li>
<li>Kestabilan getaran terowongan harus lebih baik daripada ~λ/10 (~50–200 nm).</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>CHARA di Gunung Wilson: B = 330 m, pita inframerah-dekat H (λ = 1,65 μm = 1,65×10<sup>−6</sup> m). θ<sub>int</sub> = [1,65×10<sup>−6</sup> / (2 × 330)] × 206.265.000 = 0,516 mili-detik busur (0,00052″), sekitar 40× lebih tajam daripada batas difraksi teleskop 8 m. Pada θ<sub>z</sub> = 30° dari garis tegak lurus baseline, kereta tunda mengompensasi ΔL = 330 × sin(30°) = 165,0 meter.</p>
<ul>
<li>Latihan meniru: Hitung resolusi sudut (mas) VLTI pada baseline B = 130 m di pita K (λ = 2,20 μm).</li>
<li>Latihan mengubah: Mengapa interferometri optik lebih menuntut ketelitian mekanis daripada interferometri radio (misal ALMA)?</li>
</ul>
<h4>Batas Cakupan</h4><p>Rekonstruksi citra sintesis bukaan (<em>aperture synthesis</em>) tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Dari penggabungan cermin pada 16.B ke teleskop terpisah, lalu teleskop 25–39 m pada 16.E.</p>
<p><strong>Sumber:</strong> 1) Pierre Léna dkk. (2012), <em>Observational Astrophysics</em>, Ed. 3, Bab 6 (§6.3). 2) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 18 (§18.3).</p>
</details>
<details><summary><h3>E. Generasi Teleskop Sangat Besar (ELT, TMT, GMT): Skala 25–39 Meter</h3></summary>
<p><strong>Catatan:</strong> Cermin tersegmentasi raksasa dengan optika adaptif terintegrasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bandingkan arsitektur, luas pengumpul, dan batas difraksi GMT, TMT, ELT.</p>
<h4>Poin bahasan</h4><p>Giant Magellan Telescope (GMT, 25,4 m): 7 cermin monolitik honeycomb 8,4 m (1 pusat + 6 keliling); Gregorian aplanatik; Thirty Meter Telescope (TMT, 30 m): 492 segmen heksagonal 1,44 m; Ritchey-Chrétien, M3 datar mengarah ke anjungan Nasmyth; Extremely Large Telescope (ESO ELT, 39,3 m): 798 segmen heksagonal 1,4 m; anastigmat 5 cermin. M4: cermin datar adaptif 2,4 m, &gt;5.000 aktuator; Daya kumpul ~15–20× kelas 8–10 m; resolusi ~0,008″–0,014″ pada 1–2 μm.</p>
<h4>Definisi &amp; notasi</h4><p>Diameter efektif D<sub>eff</sub> (m), luas pengumpul bersih A<sub>eff</sub> (m²); batas difraksi θ<sub>R</sub> = 1,22·λ / D<sub>eff</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan daya kumpul dan resolusi ELT:</p>
<ul>
<li>Bandingkan luas bersih dengan teleskop 8,2 m (A ≈ 51 m²) atau HST 2,4 m (A ≈ 4,5 m²).</li>
<li>Hitung θ<sub>R</sub> pada panjang gelombang optika adaptif, misalnya λ = 2,2 μm.</li>
<li>Perolehan magnitudo batas titik: Δm = 2,5·log<sub>10</sub>(A<sub>ELT</sub> / A<sub>ref</sub>).</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>ESO ELT (39,3 m): luas bersih A<sub>ELT</sub> = 978 m² setelah pengurangan lubang pusat dan celah. Dibanding VLT tunggal (51 m²), mengumpulkan 978 / 51 = 19,2× foton (+3,21 magnitudo lebih redup), atau 217× Hubble (4,5 m²). Pada pita K (λ = 2,2 μm), batas Rayleigh θ<sub>R</sub> = 1,22 × (2,2×10<sup>−6</sup> / 39,3) × 206.265 = 0,0141″ (14 mili-detik busur).</p>
<ul>
<li>Latihan meniru: Hitung daya pisah Rayleigh θ<sub>R</sub> dan rasio luas pengumpul terhadap HST (4,5 m²) untuk GMT (A<sub>eff</sub> = 368 m², D<sub>max</sub> = 25,4 m) pada λ = 2,2 μm.</li>
<li>Latihan mengubah: Mengapa ELT memilih arsitektur 5 cermin, bukan 2 atau 3, untuk menampung cermin adaptif M4?</li>
</ul>
<h4>Batas Cakupan</h4><p>Instrumen spektrograf dan pencitraan ELT (Buku 11) dikecualikan.</p>
<h4>Keterkaitan</h4><p>Penutup observatorium darat sebelum orbit pada Bab 17.</p>
<p><strong>Sumber:</strong> 1) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.23). 2) Pierre Léna dkk. (2012), <em>Observational Astrophysics</em>, Ed. 3, Bab 5 (§5.5).</p>
</details>
<details>
<summary><h3>F. Kubah Observatorium, Pengendalian Termal, dan Pemilihan Lokasi</h3></summary>
<p><strong>Catatan:</strong> Integrasi pelindung, kendali termal kubah, dan kriteria lokasi untuk menjaga <em>seeing</em> instrumen besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai dampak gradien suhu kubah (<em>dome seeing</em>) pada citra dan menetapkan kriteria lokasi observatorium.</p>
<h4>Poin bahasan</h4><p>Sumber <em>dome seeing</em>: beda suhu udara kubah, cermin primer, dan atmosfer luar; Dampak ventilasi pasif/aktif, pendinginan cermin, dan celah kubah (<em>slit</em>) pada turbulensi angin; Kriteria lokasi: ketinggian, inversi termal, fraksi malam cerah, dan polusi cahaya.</p>
<h4>Definisi &amp; notasi</h4><p><em>Dome seeing</em>: degradasi PSF oleh turbulensi konvektif di celah kubah dan permukaan cermin; ΔT: beda suhu cermin-udara (°C).</p>
<h4>Rumus &amp; prosedur</h4><p>Kendali turbulensi kubah:</p>
<ul>
<li>Jaga |ΔT| &lt; 0,5 °C terhadap udara luar agar <em>mirror seeing</em> &lt; 0,2″.</li>
<li>Estimasi empiris, untuk ΔT positif (cermin lebih hangat): θ<sub>mirror</sub> ≈ 0,4″ × |ΔT|<sup>1,2</sup>.</li>
<li>Atur ventilasi beberapa pergantian udara per jam tanpa menggetarkan tabung.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Cermin primer 4 m dengan ΔT = +2,0 °C: θ<sub>mirror</sub> ≈ 0,4″ × 2,0<sup>1,2</sup> ≈ 0,92″, lebih buruk daripada <em>seeing</em> atmosfer Mauna Kea (~0,5″).</p>
<ul>
<li>Latihan meniru: Hitung <em>mirror seeing</em> jika pendingin aktif menurunkan ΔT dari +2,0 °C menjadi +0,4 °C.</li>
<li>Latihan mengubah: Mengapa observatorium modern di puncak gunung memilih struktur kisi terbuka berventilasi penuh daripada kubah tertutup rapat?</li>
</ul>
<h4>Batas Cakupan</h4><p>Infrastruktur jaringan data observatorium tidak dibahas (milik Buku 15).</p>
<h4>Keterkaitan</h4><p>Menghubungkan desain teleskop besar Bab 16 dengan persyaratan operasional observatorium ruang angkasa Bab 17.</p>
<p><strong>Sumber:</strong> 1) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.24). 2) Pierre Léna dkk. (2012), <em>Observational Astrophysics</em>, Ed. 3, Bab 2.</p>
</details>

</details>

<details>
<summary><h2>Bab 17: Teleskop Ruang Angkasa dan Observasi di Luar Atmosfer</h2></summary>
<p><strong>Catatan:</strong> Ruang angkasa menghilangkan seeing, serapan UV/inframerah, dan cahaya latar atmosfer. Bab ini membahas HST, JWST, termal L<sub>2</sub>, kendali sikap, dan pemeliharaan.</p>
<details>
<summary><h3>A. Keunggulan Observasi Orbital: Bebas Seeing dan Jendela Spektrum</h3></summary>
<p><strong>Catatan:</strong> Keunggulan orbital: bebas seeing, jendela spektrum luas, latar rendah; biaya puluhan kali lebih tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan akses UV/IR orbital dan dampak hilangnya emisi atmosfer.</p>
<h4>Poin bahasan</h4><p>Tanpa turbulensi (r<sub>0</sub> = ∞), PSF stabil dalam waktu dan medan pandang; UV (&lt; 300 nm) diserap ozon O<sub>3</sub>; sebagian besar IR tengah/jauh terbuka; H<sub>2</sub>O dan CO<sub>2</sub> menyerap IR; ruang bebas <em>airglow</em> dan emisi atmosfer ~280 K; Fairing roket (~4,5–5 m) membatasi bukaan teleskop.</p>
<h4>Definisi &amp; notasi</h4><p>Bandingkan jendela transmisi, suhu latar darat (~280 K) dan ruang (~3 K CMB + cahaya zodiak), serta kestabilan PSF.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan sensitivitas foton latar darat dan antariksa pada inframerah:</p>
<ul>
<li>Uji target di luar jendela atmosfer, misalnya UV 150 nm atau IR 5–25 μm.</li>
<li>Untuk IR dekat (1–2,5 μm), bandingkan pendar OH darat dan latar zodiak.</li>
<li>Perhitungkan batas bukaan roket: monolitik ≤ 4 m atau lipat tersegmentasi.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Pada 10 μm, atmosfer dan cermin darat ~285 K memancarkan benda hitam berpuncak dekat 10 μm; latar langit jutaan kali lebih terang daripada bintang redup. Cermin ruang 40 K menurunkan emisi termal jutaan kali; teleskop 6,5 m mendeteksi galaksi awal yang luput dari teleskop darat 30 m pada panjang gelombang &gt; 3 μm.</p>
<ul>
<li>Latihan meniru: Hitung puncak benda hitam memakai hukum Wien λ<sub>max</sub> = 2.898 / T μm untuk cermin 285 K dan 40 K.</li>
<li>Latihan mengubah: Mengapa HST 2,4 m menghasilkan citra tampak lebih tajam daripada teleskop darat 4 m tanpa AO?</li>
</ul>
<h4>Batas Cakupan</h4><p>Tidak mencakup observatorium sinar-X atau gama berenergi tinggi (optika pantul sudut miring).</p>
<h4>Keterkaitan</h4><p>Pengantar studi kasus HST (Subbab 17.B) dan JWST (Subbab 17.C).</p>
<p><strong>Sumber:</strong> 1) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.20). 2) Pierre Léna dkk. (2012), <em>Observational Astrophysics</em>, Ed. 3, Bab 2 (§2.1, §2.3).</p>
</details>
<details>
<summary><h3>B. Arsitektur Optik HST (Ritchey-Chrétien 2,4 m) dan Kasus Aberasi 1990</h3></summary>
<p><strong>Catatan:</strong> HST menunjukkan dampak kesalahan pengasahan primer pada 1990 dan koreksinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung batas difraksi; uraikan kesalahan 1,3 mm, aberasi 0,5λ RMS, dan koreksi COSTAR.</p>
<h4>Poin bahasan</h4><p>Ritchey-Chrétien 2,4 m, f/24 (f<sub>eff</sub> = 57,6 m; primer f/2,3), substrat ULE honeycomb; Pada 1990, baut <em>reflective null corrector</em> meleset 1,3 mm; κ<sub>1</sub> = −1,0139, bukan −1,0023; Tepi cermin 2,2 μm lebih datar (4λ pada 550 nm); energi inti PSF turun 70% menjadi ~15%; Pada 1993, COSTAR &amp; WFPC2 memakai cermin kecil di pupil keluar; Strehl pulih menjadi &gt; 0,85.</p>
<h4>Definisi &amp; notasi</h4><p>D = 2,4 m; fokus efektif f = 57,6 m (f/24); skala pelat s = 3,58″/mm; error konstanta konik Δκ<sub>1</sub> = −0,0116.</p>
<h4>Rumus &amp; prosedur</h4><p>Skala citra dan aberasi HST 1990:</p>
<ul>
<li>λ = 550 nm, batas Rayleigh: θ<sub>R</sub> = 138″ / 2.400.</li>
<li>Bidang fokus f/24 (f = 57.600 mm), skala pelat: s = 206.265 / 57.600.</li>
<li>Kesalahan tepi Δz = 2,2 μm; pantulan OPD = 2·Δz = 4,4 μm ≈ 8λ P-V.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Pada f = 57.600 mm, s = 206.265 / 57.600 = 3,581″/mm. Batas difraksi 550 nm: θ<sub>R</sub> = 138 / 2.400 = 0,0575″; diameter Airy ~0,115″ atau ~32 μm. Kelengkungan tepi 2,2 μm memfokuskan sinar tepi 38 mm di belakang sinar pusat. Sebelum COSTAR, 85% cahaya menyebar menjadi halo ~4″.</p>
<ul>
<li>Latihan meniru: Hitung θ<sub>R</sub> dan diameter linier cakram Airy HST (μm) pada UV λ = 250 nm.</li>
<li>Latihan mengubah: Mengapa cermin korektor kecil dekat pupil (COSTAR) memperbaiki seluruh medan tanpa menyentuh primer?</li>
</ul>
<h4>Batas Cakupan</h4><p>Tidak membahas WFC3/COS atau riwayat misi servis astronot secara panjang lebar.</p>
<h4>Keterkaitan</h4><p>Menerapkan Ritchey-Chrétien Subbab 7.B di orbit; beralih ke tiga-cermin JWST pada Subbab 17.C.</p>
<p><strong>Sumber:</strong> 1) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 11 (§11.3–11.4). 2) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.20).</p>
</details>
<details>
<summary><h3>C. Arsitektur Optik JWST (Korsch Tiga-Cermin 6,5 m Tersegmentasi)</h3></summary>
<p><strong>Catatan:</strong> Anastigmat tiga-cermin berilium berlapis emas, terlipat di roket.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Fungsi optik Korsch, material, dan kalibrasi 18 segmen.</p>
<h4>Poin bahasan</h4><p>Korsch Three-Mirror Anastigmat (TMA): primer cekung elipsoid-asferis 6,5 m (18 heksagon), sekunder hiperboloid cembung, tersier elipsoid, dan <em>Fine Steering Mirror</em>; f/20 (f<sub>eff</sub> = 131,4 m): koreksi aberasi sferis, koma, astigmatisme, dan kelengkungan medan; Berilium ringan, kaku (18 segmen ~705 kg), stabil pada 40 K; emas ~100 nm memantulkan &gt; 98% pada λ &gt; 0,6 μm; Setiap segmen: 7 derajat kebebasan (6 posisi + kelengkungan RoC) untuk penyelarasan fasa di orbit.</p>
<h4>Definisi &amp; notasi</h4><p>D = 6,5 m; A = 25,4 m²; f efektif = 131,4 m (f/20,2); 18 segmen berilium.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi difraksi dan skala pelat:</p>
<ul>
<li>Skala pelat s = 206.265 / 131.400 (″/mm).</li>
<li>Batas Rayleigh inframerah: θ<sub>R</sub> = 1,22·λ / 6,5; uji λ = 2,0 μm dan 10 μm.</li>
<li>Bandingkan luas JWST 25,4 m² dan HST 4,5 m².</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>f = 131,4 m (131.400 mm): s = 206.265 / 131.400 = 1,570″/mm. Pada λ = 2,0 μm, θ<sub>R</sub> = 1,22 × (2,0×10<sup>−6</sup> / 6,5) × 206.265 = 0,0774″. Ketajaman hampir menyamai HST pada cahaya tampak; luas pengumpul 25,4 / 4,5 = 5,64× lebih besar di inframerah.</p>
<ul>
<li>Latihan meniru: Hitung batas Rayleigh JWST pada inframerah tengah λ = 10 μm.</li>
<li>Latihan mengubah: Mengapa emas, bukan aluminium, dan dampaknya pada cahaya biru &lt; 600 nm?</li>
</ul>
<h4>Batas Cakupan</h4><p>NIRCam/MIRI tidak dibahas mendalam (Bagian Buku 11).</p>
<h4>Keterkaitan</h4><p>Perbandingan JWST–HST: Subbab 17.B; orbit dan perisai panas: Subbab 17.D.</p>
<p><strong>Sumber:</strong> 1) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.20 &amp; §1.1.23). 2) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 6 (§6.6).</p>
</details>
<details>
<summary><h3>D. Stabilitas Termal, Pelindung Matahari, dan Orbit Titik Lagrange L<sub>2</sub></h3></summary>
<p><strong>Catatan:</strong> Teleskop inframerah memilih orbit halo L<sub>2</sub> (1,5 juta km), bukan Orbit Bumi Rendah (LEO), demi stabilitas termal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bandingkan beban termal LEO–L<sub>2</sub> dan fungsi <em>sunshield</em>.</p>
<h4>Poin bahasan</h4><p>LEO (~540 km; periode 95 menit): bayangan dan inframerah Bumi (255 K) bergantian tiap 47 menit, memicu ekspansi termal; Di L<sub>2</sub> Matahari-Bumi (~1,5 juta km di belakang Bumi), Matahari, Bumi, dan Bulan berada pada sisi langit sama; <em>Sunshield</em> JWST: lima lapis Kapton seukuran lapangan tenis, memantulkan dan meradiasikan panas ke samping; Sisi terang 383 K menjadi &lt; 45 K; <em>Field of Regard</em> dibatasi sudut Matahari ~85°–135°.</p>
<h4>Definisi &amp; notasi</h4><p>Jarak L<sub>2</sub> ≈ 1,50×10<sup>6</sup> km dari Bumi; sisi panas ~383 K, sisi dingin pasif ~40 K.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi jendela pengamatan dan kestabilan termal L<sub>2</sub>:</p>
<ul>
<li>Periksa elongasi target: sumbu optik pada sudut aman, misalnya 85°–135°, agar sinar surya tak melewati perisai.</li>
<li>Objek ekliptika terlihat dua kali setahun, masing-masing ~50 hari; objek kutub ekliptika kontinu.</li>
<li>Bandingkan fluks radiasi Bumi di LEO (~240 W/m²), yang hampir seluruhnya hilang di L<sub>2</sub>.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Di LEO (550 km), Bumi memenuhi ~67° langit (menutupi ~31% bola langit) dan memancarkan ~240 W/m² inframerah. Di L<sub>2</sub> (1,5 juta km), diameter sudut Bumi ialah 2·arctan(6.371 / 1.500.000) = 0,487°. Fluks panas Bumi turun lebih dari 60.000 kali; perisai lima lapis mendinginkan cermin dari 383 K menjadi 40 K tanpa kriogen cair.</p>
<ul>
<li>Latihan meniru: Hitung diameter sudut Matahari dari L<sub>2</sub> (jarak 151,1 juta km), lalu bandingkan dengan Bumi.</li>
<li>Latihan mengubah: Mengapa teleskop di L<sub>2</sub> tak dapat mengamati Merkurius atau Venus?</li>
</ul>
<h4>Batas Cakupan</h4><p>Mekanika orbit halo tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menghubungkan desain JWST Subbab 17.C dengan lingkungan orbital; dilanjutkan kendali sikap Subbab 17.E.</p>
<p><strong>Sumber:</strong> 1) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.20). 2) Pierre Léna dkk. (2012), <em>Observational Astrophysics</em>, Ed. 3, Bab 2 (§2.3).</p>
</details>
<details>
<summary><h3>E. Kontrol Sikap (Pointing Stability), Roda Reaksi, dan Pemeliharaan</h3></summary>
<p><strong>Catatan:</strong> Teleskop antariksa menjaga bidikan stabil hingga orde mili-detik busur tanpa tripod.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan peran giroskop, <em>star tracker</em>, <em>reaction wheels</em>, dan cermin kemudi halus dalam stabilisasi bidikan.</p>
<h4>Poin bahasan</h4><p>Tekanan radiasi surya pada <em>sunshield</em> dan getaran pendingin kriogenik mengganggu teleskop tanpa penyangga tanah; Roda reaksi mengubah momentum sudut tanpa bahan bakar; <em>thrusters</em> kecil membuang saturasi momentum; <em>Fine Guidance Sensor</em> (FGS) dan <em>Fine Steering Mirror</em> (FSM) mengunci bintang dan menekan <em>jitter</em> hingga ~1–7 mili-detik busur (mas); HST dilayani lima misi Space Shuttle; tak ada misi servis di L<sub>2</sub>.</p>
<h4>Definisi &amp; notasi</h4><p>Stabilitas bidikan (<em>pointing jitter</em>, 1σ): HST ~7 mas, JWST ~1 mas; syarat umum <em>jitter</em> ≤ 0,1·θ<sub>Airy</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji stabilitas bidikan terhadap batas difraksi:</p>
<ul>
<li>Hitung jari-jari cakram Airy θ<sub>Airy</sub> = 1,22·λ / D pada panjang gelombang terpendek.</li>
<li>Tetapkan σ<sub>jitter</sub> ≤ 0,10 × θ<sub>Airy</sub> agar penurunan Strehl akibat goyangan di bawah 5%.</li>
<li>Pastikan frekuensi loop FSM jauh di atas frekuensi getaran mekanis roda reaksi.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>JWST menargetkan difraksi pada λ = 2,0 μm (θ<sub>Airy</sub> = 77,4 mas) dan bekerja pada 0,7 μm (θ<sub>Airy</sub> = 27,1 mas). Maka σ<sub>jitter</sub> ≤ 0,10 × 27,1 = 2,7 mas. FGS (laju baca 16 Hz) dan FSM menekan goyangan garis pandang menjadi ~1,0 mas RMS—seperti menstabilkan sinar laser di atas koin dari jarak 40 km.</p>
<ul>
<li>Latihan meniru: Hitung batas maksimum σ<sub>jitter</sub> (mas) untuk teleskop ruang angkasa 2,4 m pada UV λ = 200 nm.</li>
<li>Latihan mengubah: Mengapa getaran roda reaksi harus diisolasi dari struktur cermin utama?</li>
</ul>
<h4>Batas Cakupan</h4><p>Tidak mencakup perangkat lunak penjadwalan pengamatan otomatis.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 tentang observatorium antariksa dan mengantar sintesis keputusan sistem pengamat pada Bab 18.</p>
<p><strong>Sumber:</strong> 1) C. R. Kitchin (2020), <em>Astrophysical Techniques</em>, Ed. 7, Bab 1 (§1.1.20). 2) John W. Hardy (1998), <em>Adaptive Optics for Astronomical Telescopes</em>, Bab 2.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Merancang dan Memilih Sistem Teleskop Sesuai Misi Pengamatan</h2></summary>
<p><strong>Catatan:</strong> Gabungkan prinsip optik, mekanis, dan atmosfer Bab 1–17 untuk memilih instrumen sesuai target, portabilitas, anggaran, perawatan, dan pencitraan.</p>
<details>
<summary><h3>A. Audit Kebutuhan Pengamat: Planet, Bintang Ganda, atau Deep-Sky Medan Lebar</h3></summary>
<p><strong>Catatan:</strong> Sesuaikan target, bukaan, rasio fokus, dan optik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bandingkan APO, Newton/Dobsonian, dan Mak/SCT menurut target.</p>
<h4>Poin bahasan</h4><p>Planet/bintang ganda: kontras MTF menengah, obstruksi minimum, kolimasi stabil; APO 100–130 mm, Mak 150–180 mm, Newton planet f/7–f/8; <em>Deep-Sky</em> visual (galaksi, nebula redup): luas pengumpul foton per biaya; Dobsonian 200–350 mm f/5; Medan lebar/gugus terbuka: panjang fokus 400–600 mm, okuler 2 inci, TFOV 3°–4°; APO 80 mm f/6 atau binokuler besar; Tak ada teleskop terbaik untuk semua misi: hukum kompromi (<em>there is no free lunch</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Matriks misi: batas magnitudo m<sub>lim</sub>, resolusi θ<sub>R</sub>, TFOV maksimum, dan kontras efektif D − d<sub>sek</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>Audit kebutuhan sebelum memilih teleskop:</p>
<ul>
<li>Tetapkan target untuk 70% pengamatan: Planet/Bulan, Deep-Sky, atau Medan Lebar/Travel.</li>
<li>Hitung TFOV minimum dan resolusi θ<sub>R</sub>.</li>
<li>Maksimalkan kinerja misi utama dalam batas portabilitas.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Pengamat kota Bortle 7 menghabiskan 80% waktu mengamati Bulan, Jupiter, Saturnus, dan bintang ganda dari balkon sempit. Dobsonian 300 mm terlalu panjang dan terhalang pagar; Maksutov-Cassegrain 150 mm f/12 (tabung 45 cm, obstruksi 26%, θ<sub>R</sub> = 0,92″, D<sub>kontras</sub> = 110 mm) pada dudukan alt-azimut kompak lebih sesuai.</p>
<ul>
<li>Latihan meniru: Rancang tipe, D, dan f teleskop untuk pengamat yang rutin berkendara ke situs gelap Bortle 3 demi mengamati galaksi dan nebula redup.</li>
<li>Latihan mengubah: Mengapa refraktor akromat 150 mm f/5 mengecewakan untuk pengamatan planet sebagai teleskop “serbaguna”?</li>
</ul>
<h4>Batas Cakupan</h4><p>Bobot dan aklimatisasi: Subbab 18.B.</p>
<h4>Keterkaitan</h4><p>Karakter teleskop Bab 5–8; logistik lapangan di Subbab 18.B.</p>
<p><strong>Sumber:</strong> 1) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 3 &amp; Bab 5. 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 5.</p>
</details>
<details>
<summary><h3>B. Anggaran Massa, Portabilitas, dan Waktu Aklimatisasi Termal</h3></summary>
<p><strong>Catatan:</strong> Teleskop terbaik ialah yang paling sering digunakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung bobot, kapasitas dudukan, dan waktu pendinginan.</p>
<h4>Poin bahasan</h4><p>Batas angkat: <em>grab-and-go</em> ≤ 8–10 kg total; dua bagian ≤ 18 kg/bagian; Kapasitas dudukan: visual 75–80% kapasitas pabrikan; pelacakan presisi tinggi 50–65%; Aklimatisasi: refraktor doublet 80 mm, 10 menit; Newton terbuka ber-kipas, 25 menit; Mak/SCT tertutup 180–235 mm, 60–90 menit; Periksa dimensi terlipat, bagasi, dan pemasangan dalam gelap.</p>
<h4>Definisi &amp; notasi</h4><p>M<sub>max</sub>: bobot komponen terberat (kg); B<sub>mount</sub> = (M<sub>OTA+aksesoris</sub> / Kapasitas<sub>max</sub>) × 100%; t<sub>termal</sub>: waktu aklimatisasi (menit).</p>
<h4>Rumus &amp; prosedur</h4><p>Audit logistik teleskop-dudukan:</p>
<ul>
<li>Jumlahkan OTA, diagonal, finderscope, dan okuler terberat untuk M<sub>beban</sub>.</li>
<li>Untuk visual, pastikan M<sub>beban</sub> ≤ 0,75 × Kapasitas<sub>pabrikan</sub>.</li>
<li>Pastikan komponen terberat nyaman dibawa naik-turun tangga.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Paket SCT 203 mm (OTA 5,7 kg + finder + diagonal 2″ + okuler 0,8 kg = 7,0 kg) pada GEM kapasitas 14 kg berbeban 50% dan stabil. Penyeimbang 5 kg, kepala GEM 7 kg, tripod 6 kg, baterai 3 kg: total 28 kg dalam 3 kali angkat. Pendinginan 60 menit sesuai untuk sesi akhir pekan 3–4 jam, bukan pengamatan cepat 30 menit.</p>
<ul>
<li>Latihan meniru: Hitung rasio beban dudukan dan total berat angkat APO 120 mm (OTA lengkap 7,5 kg) pada GEM 10 kg (kepala 5,5 kg, tripod 5 kg, beban 7 kg).</li>
<li>Latihan mengubah: Mengapa pengamat malam kerja 45 menit sering melihat lebih banyak objek dengan refraktor 80 mm daripada SCT 235 mm?</li>
</ul>
<h4>Batas Cakupan</h4><p>Anggaran finansial: Subbab 18.C.</p>
<h4>Keterkaitan</h4><p>Lengkapi audit target Subbab 18.A dengan kendala fisik sebelum anggaran Subbab 18.C.</p>
<p><strong>Sumber:</strong> 1) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 5 &amp; Bab 7. 2) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 3.</p>
</details>
<details>
<summary><h3>C. Menyeimbangkan Anggaran antara Tabung Optik, Dudukan, dan Okuler</h3></summary>
<p><strong>Catatan:</strong> Jangan pasangkan tabung besar dengan dudukan rapuh atau abaikan mutu okuler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengalokasikan anggaran proporsional untuk sistem visual/bermotor dan pembelian bertahap.</p>
<h4>Poin bahasan</h4><p>Dudukan goyah membatasi optik: alokasikan 35–45% untuk dudukan bermotor; sekitar 10% untuk Dobsonian; Aturan 3 okuler (<em>3-eyepiece rule</em>): medan lebar (p = 4–5 mm), menengah (p = 2 mm), resolusi tinggi (p = 0,8–1 mm); atau 2 okuler + Barlow 2× berkualitas; Aksesori awal: peta bintang/aplikasi, senter merah redup, kursi pengamat berketinggian variabel; Okuler bermutu dan dudukan kokoh dapat dipakai pada beberapa tabung.</p>
<h4>Definisi &amp; notasi</h4><p>Persentase anggaran (% OTA : % Mount : % Okuler &amp; Aksesori); rasio efisiensi biaya per sentimeter bukaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Rencanakan anggaran sistem pengamatan:</p>
<ul>
<li>Tetapkan anggaran dan arsitektur: Dobsonian memaksimalkan optik; GEM/Alt-Az GoTo memerlukan porsi dudukan lebih besar.</li>
<li>Sisihkan 15–25% untuk 2–3 okuler bermutu (atau 2 okuler + Barlow 2×) dan pencari bintang.</li>
<li>Pastikan sisa dana cukup untuk dudukan berkapasitas melebihi bobot OTA.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Dari $1.500, jalur GEM: ~$650 (43%) untuk dudukan kelas 12–14 kg, ~$550 (37%) untuk refraktor ED 80–100 mm atau Newton 150 mm, dan ~$300 (20%) untuk dua okuler Plössl/wide-field + Barlow 2×. Untuk visual, ~$950 (63%) membeli Dobsonian 250 mm beserta dudukan; sisa ~$550 (37%) untuk dua okuler 82° + filter UHC + Telrad.</p>
<ul>
<li>Latihan meniru: Rancang persentase dan kelas komponen untuk anggaran $2.000, Alt-Az GoTo, dan SCT 203 mm.</li>
<li>Latihan mengubah: Mengapa kursi pengamat berketinggian teratur efektif sebagai aksesori “optik” untuk mendeteksi detail planet samar?</li>
</ul>
<h4>Batas Cakupan</h4><p>Anggaran kamera pencitraan, filter roda, dan komputer mini dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Tuntaskan keputusan pembelian Subbab 18.A–18.B sebelum perawatan investasi Subbab 18.D.</p>
<p><strong>Sumber:</strong> 1) Philip S. Harrington (2007), <em>Star Ware</em>, Ed. 4, Bab 3 &amp; Bab 5. 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 5–6.</p>
</details>
<details>
<summary><h3>D. Perawatan Jangka Panjang: Pembersihan Optik, Pelapisan Ulang, dan Penyimpanan</h3></summary>
<p><strong>Catatan:</strong> Lindungi lapisan antirefleksi dan aluminium cermin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembersihan aman lensa berlapis dan cermin primer berlapis depan (<em>front-surface mirror</em>).</p>
<h4>Poin bahasan</h4><p>Debu tipis (&lt; 1% luas) nyaris tak mengurangi kontras/cahaya; pembersihan sering berisiko; Aluminium primer lunak: rendam dalam air suling dan sabun netral; jangan gosok kering. Bilas air suling/isopropil alkohol murni, keringkan berdiri; Lensa berlapis keras MgF<sub>2</sub>/dielektrik: tiup debu, sapu kuas optik, usap lembut memutar dengan cairan optik dan tisu lensa; Cegah jamur tropis dengan kotak kedap udara dan silika gel/<em>dry cabinet</em>, RH 40–50%; <em>realuminizing</em> tiap 8–15 tahun.</p>
<h4>Definisi &amp; notasi</h4><p>RH aman = 40–50%. Reflektivitas aluminium baru ~88–91%, atau 96% <em>enhanced</em>; di iklim lembap turun ~1–2% per tahun.</p>
<h4>Rumus &amp; prosedur</h4><p>Pembersihan cermin Newton yang benar-benar kotor:</p>
<ul>
<li>Lepas sel cermin; tiup pasir/partikel kasar dengan pompa tangan, jangan langsung dilap.</li>
<li>Rendam 10 menit dalam air hangat dan 2–3 tetes sabun cair netral. Usap ringan dengan kapas basah terendam, tanpa tekanan.</li>
<li>Bilas air suling (aquades), miringkan agar air mengalir; keringkan titik air dengan ujung tisu tanpa menggeser.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Cermin 200 mm, debu 1,5 cm²: kehilangan daya kumpul 1,5 / 314,16 = 0,48%, tak terdeteksi mata. Kain kering dapat membuat kuarsa (kekerasan Mohs 7) menggores lapisan SiO<sub>2</sub> dan menyebabkan hamburan permanen.</p>
<ul>
<li>Latihan meniru: Hitung persentase kehilangan luas pengumpul akibat 40 butir debu/serbuk berdiameter rata-rata 1 mm pada lensa refraktor 100 mm.</li>
<li>Latihan mengubah: Mengapa lensa akromat/apokromat di wilayah tropis seperti Indonesia perlu disimpan dalam <em>dry cabinet</em> berkelembapan 45%?</li>
</ul>
<h4>Batas Cakupan</h4><p>Pelapisan aluminium melalui <em>vacuum deposition</em> di pabrik optik tidak dibahas dalam manual pengguna.</p>
<h4>Keterkaitan</h4><p>Melengkapi siklus hidup instrumen pascapembelian di Subbab 18.C dan mengantar ke pencitraan di Subbab 18.E.</p>
<p><strong>Sumber:</strong> 1) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 5 &amp; Bab 7. 2) Jean Texereau (1984), <em>How to Make a Telescope</em>, Ed. 2, Bab V.</p>
</details>
<details>
<summary><h3>E. Jembatan dari Pengamatan Visual ke Pencitraan &amp; Fotometri (Menuju Buku 11 &amp; 15)</h3></summary>
<p><strong>Catatan:</strong> Hubungkan optik dan dudukan dengan prasyarat kamera serta pemrosesan citra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Petakan lingkaran citra, <em>backfocus</em>, kesalahan periodik, dan skala pelat ke pencitraan digital.</p>
<h4>Poin bahasan</h4><p>Mata mengakomodasi kelengkungan medan dan hanyutan; sensor datar memerlukan bidang fokus rata dan pelacakan sub-detik-busur; Prasyarat optik Buku 11: diameter <em>image circle</em> terkoreksi, <em>backfocus</em> memadai, rasio fokus f/N terkait kecepatan sinyal, dan skala pelat s (″/mm); Prasyarat dudukan: GEM/harmonik stabil, <em>drift alignment</em> &lt; 2′, dan <em>autoguiding</em>; Fisika CCD/CMOS, ukuran piksel, eksposur, dan kalibrasi <em>dark/flat/stacking</em> dibahas di Buku 11 dan 15.</p>
<h4>Definisi &amp; notasi</h4><p>Lingkaran citra datar (mm); <em>backfocus</em> tersedia (mm); skala pelat s = 206.265 / f<sub>mm</sub> (″/mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kesiapan teleskop untuk Buku 11:</p>
<ul>
<li>Verifikasi s = 206.265 / f<sub>mm</sub> dan lingkaran citra bebas koma/kelengkungan medan.</li>
<li>Ukur <em>backfocus</em> dari bahu focuser masuk penuh ke bidang fokus tajam; sisakan ruang untuk kamera dan korektor.</li>
<li>Pastikan dudukan ekuatorial sejajar kutub (&lt; 2′) dan celah gerak minimal.</li>
</ul>
<h4>Contoh &amp; latihan</h4><p>Refraktor apokromat 80 mm f/6 (f = 480 mm), visual dengan diagonal 2 inci (L<sub>OPL</sub> = 112 mm), memiliki skala pelat s = 206.265 / 480 = 429,7″/mm. Untuk Buku 11, ganti diagonal dengan <em>field flattener</em> ber-backfocus standar 55 mm; bidang fokus datar 42 mm dan pelacakan GEM stabil mendukung kamera.</p>
<ul>
<li>Latihan meniru: Hitung skala pelat (″/mm) dan lebar sudut langit lingkaran citra datar 42 mm pada apokromat 100 mm f/5,5 (f = 550 mm).</li>
<li>Latihan mengubah: Mengapa Dobsonian manual 250 mm unggul untuk <em>deep-sky</em> visual, tetapi kurang praktis untuk eksposur panjang tanpa dudukan ekuatorial?</li>
</ul>
<h4>Batas Cakupan</h4><p>Spesifikasi piksel kamera, konversi ADU, dan perangkat lunak pemrosesan dibahas di Buku 11 dan 15.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 10 (<em>Teleskop: Dari Binokuler ke Observatorium</em>) dan mengantar ke Buku 11 (<em>Sensor &amp; Kamera Astronomi</em>) serta Buku 15 (<em>Pemrosesan Data Citra Astronomi</em>).</p>
<p><strong>Sumber:</strong> 1) Daniel J. Schroeder (2000), <em>Astronomical Optics</em>, Ed. 2, Bab 9 &amp; Bab 17. 2) Terence Dickinson &amp; Alan Dyer (2021), <em>The Backyard Astronomer's Guide</em>, Ed. 4, Bab 11.</p>
</details>
</details>
