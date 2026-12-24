<h1>Sirip yang Membuang Panas: Fin dan Analisis Extended Surface</h1>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN<br>
<strong>Cabang:</strong> 03. Konversi Energi dan Termofluida<br>
<strong>Rumpun:</strong> Perpindahan Kalor dan Massa<br>
<strong>Buku:</strong> 38</p>

<h2>Daftar Bab Buku 38</h2>

<p><strong>Batas Cakupan:</strong> Sirip (fin): tujuan dan lokasi aplikasi (motor, elektronik, radiator); profil sirip (rectangular, triangular, parabolic); persamaan sirip 1-D; parameter m dan efisiensi sirip; effectiveness dan pilihan sirip; sirip pada silinder dan tabung; perhitungan heat sink; kontak resistance sirip-basis. <strong>TIDAK</strong> membahas desain heat sink elektronik penuh (milik Buku 47 Konversi Energi dan Termofluida), tidak membahas pembuatan sirip dan manufaktur (di luar cakupan seri ini), dan tidak membahas radiasi sirip mendalam (milik Buku 41 Konversi Energi dan Termofluida).</p>

<p><strong>Rujukan Utama:</strong><br>
1. Bergman, T. L., Lavine, A. S., Incropera, F. P., &amp; DeWitt, D. P. (2020). <em>Fundamentals of Heat and Mass Transfer</em> (ed. ke-8). John Wiley &amp; Sons (Subbab 3.6).<br>
2. Çengel, Y. A., &amp; Ghajar, A. J. (2020). <em>Heat and Mass Transfer: Fundamentals and Applications</em> (ed. ke-6). McGraw-Hill (Bab 3).<br>
3. Lienhard, J. H., V, &amp; Lienhard, J. H., IV (2024). <em>A Heat Transfer Textbook</em> (ed. ke-6). Phlogiston Press (Bab 4).</p>

<details>
<summary><h2>Bab 1: Fondasi Extended Surface dan Peran Sirip</h2></summary>
<p><strong>Catatan:</strong> Alasan rekayasa menambah luas permukaan konveksi untuk membuang panas.</p>
  <details>
  <summary><h3>A. Motivasi Sirip dari Hukum Pendinginan Newton</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan q = h A (T_s - T_inf) dengan keterbatasan menaikkan h atau delta_T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa memperbesar luas permukaan A lewat sirip sering menjadi cara paling praktis menaikkan pembuangan panas.</p>
  <h4>Poin bahasan</h4><p>Tiga cara menaikkan q (naikkan delta_T, naikkan h, naikkan A); batasan suhu aman komponen; batas daya kipas.</p>
  <h4>Definisi &amp; notasi</h4><p>Extended Surface (Fin): perluasan permukaan padat yang membuang panas melalui gabungan konduksi sepanjang sirip dan konveksi ke fluida sekitar.</p>
  <h4>Rumus &amp; prosedur</h4><p>q = h x A_total x (T_s - T_inf).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: blok polos 0,01 m^2 pada h = 20 W/m^2.K dan delta_T = 40 K hanya membuang 8 W; menaikkan luas efektif menjadi 0,10 m^2 via sirip dapat membuang hingga ~80 W ideal. Latihan: sebutkan 2 alasan menaikkan h terus-menerus tidak selalu ekonomis (kunci: menaikkan daya kipas dan kebisingan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan korelasi konveksi h mendalam (milik Buku 39).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan fondasi konduksi Buku 37 ke permukaan diperluas. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3 (Subbab 3.6); Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Lokasi Aplikasi Sirip dalam Teknik Mesin</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ragam aplikasi sirip di otomotif, pembangkit, dan pendinginan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan jenis sirip sesuai fluida dominan (paling efektif di sisi gas/udara!).</p>
  <h4>Poin bahasan</h4><p>Radiator mobil, silinder motor pendingin udara, penukar kalor gas-cair, kompresor, heat sink aluminium.</p>
  <h4>Definisi &amp; notasi</h4><p>Air-Side Enhancement: alasan sirip hampir selalu dipasang di sisi udara/gas di mana nilai h jauh lebih kecil daripada sisi air.</p>
  <h4>Rumus &amp; prosedur</h4><p>h_udara ~ 10-100 W/m^2.K vs h_air ~ 500-5.000 W/m^2.K.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radiator mobil menempelkan sirip tipis rapat di sisi udara luar, bukan di sisi air dalam tabung. Latihan: di sisi mana sirip wajib dipasang pada koil AC udara-ke-refrigeran (kunci: di sisi udara karena nilai h paling kecil/dominan menghambat).</p>
  <h4>Batas Cakupan</h4><p>Desain heat sink elektronik penuh berada di Buku 47.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep resistansi dominan Buku 37 Bab 4D. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Keseimbangan Konduksi vs Konveksi di Dalam Sirip</h3></summary>
  <p><strong>Catatan:</strong> Memahami penurunan suhu bertahap dari pangkal (T_b) menuju ujung sirip (T_tip).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa seluruh permukaan sirip tidak pernah bersuhu seragam setinggi pangkalnya.</p>
  <h4>Poin bahasan</h4><p>T_b di dasar sirip; penurunan gradien suhu akibat pelepasan konveksi sepanjang x; kompromi k tinggi vs panjang sirip.</p>
  <h4>Definisi &amp; notasi</h4><p>Fin Temperature Drop: penurunan suhu dari pangkal ke ujung sirip yang menyebabkan performa nyata sirip selalu lebih rendah dari sirip isotermal ideal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Efek konduksi (k A_c) membawa panas ke ujung sementara konveksi (h P) membuangnya ke udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sirip aluminium (k=205) memiliki penurunan suhu ujung jauh lebih kecil dibanding sirip baja tahan karat (k=15) bergeometri sama. Latihan: pada kondisi k menuju tak hingga, berapa suhu ujung sirip (kunci: tepat sama dengan suhu pangkal T_b).</p>
  <h4>Batas Cakupan</h4><p>Analisis radiasi sirip mendalam milik Buku 41.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar persamaan diferensial sirip 1D di Bab 3. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Profil Sirip Utama</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bentuk penampang sirip lurus, radial/anular, dan pin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan profil persegi panjang (rectangular), segitiga (triangular), dan parabolik.</p>
  <h4>Poin bahasan</h4><p>Straight rectangular fin; triangular fin (hemat bahan); parabolic fin (paling efisien massa); annular/radial fin pada tabung; pin fin.</p>
  <h4>Definisi &amp; notasi</h4><p>Fin Profile: bentuk geometri penampang sirip sepanjang sumbu x dari pangkal hingga ujung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Geometri meruncing (triangular/parabolic) menaruh lebih banyak luas penampang di pangkal tempat fluks panas terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sirip pelat rata paling mudah diekstrusi untuk pendingin mesin umum, sedangkan sirip silinder motor sering dibuat sedikit meruncing ke ujung. Latihan: profil mana yang paling tinggi efektivitas per satuan massa (kunci: profil parabolik cekung).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses manufaktur ekstrusi/stamping sirip.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan profil pada Bab 7-8. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Buku 38 dan Peta Belajar</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ruang lingkup analisis extended surface tingkat dasar-menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan Buku 38 terhadap Buku 37 (konduksi), Buku 41 (radiasi), dan Buku 47 (heat sink elektronik).</p>
  <h4>Poin bahasan</h4><p>Cakupan dalam: persamaan sirip 1D, parameter m, 4 kondisi ujung, efisiensi, efektivitas, sirip tabung, susunan array, contact resistance sirip-basis.</p>
  <h4>Definisi &amp; notasi</h4><p>Scope Alignment: analisis analitik 1D tanpa optimasi CFD 3D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur belajar: Asumsi &amp; Persamaan 1D (Bab 2-3) -&gt; Parameter m &amp; Kondisi Ujung (Bab 4-6) -&gt; Profil Meruncing &amp; Tabung (Bab 7-8) -&gt; Efisiensi &amp; Efektivitas (Bab 9-10) -&gt; Array, Kontak &amp; Heat Sink (Bab 11-13) -&gt; Lingkungan, Kesalahan Umum &amp; Studi Kasus (Bab 14-18).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perhitungan laju panas sirip aluminium termasuk cakupan Buku 38, sementara perancangan sistem termal server penuh ada di Buku 47. Latihan: sebutkan 2 topik di luar cakupan Buku 38 (kunci: manufaktur sirip dan radiasi sirip mendalam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses pengecoran atau pemesinan sirip.</p>
  <h4>Keterkaitan</h4><p>Menutup bab orientasi menuju asumsi 1D Bab 2. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Asumsi Pemodelan Sirip 1D dan Parameter Geometri</h2></summary>
<p><strong>Catatan:</strong> Validitas pendekatan satu dimensi serta definisi luas penampang A_c dan keliling P.</p>
  <details>
  <summary><h3>A. Lima Asumsi Klasik Analisis Sirip 1D</h3></summary>
  <p><strong>Catatan:</strong> Memahami penyederhanaan yang memungkinkan solusi analitik tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kapan asumsi 1D valid dan kapan analisis 2D/numerik diperlukan.</p>
  <h4>Poin bahasan</h4><p>1) Tunak; 2) k konstan; 3) tanpa q_dot internal; 4) h seragam; 5) gradien suhu melintang diabaikan (Bi_transverse &lt; 0,1).</p>
  <h4>Definisi &amp; notasi</h4><p>One-Dimensional Fin Assumption: suhu dianggap hanya berubah sepanjang arah panjang x dari pangkal ke ujung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat cek tipis: Bi_fin = (h x (t / 2)) / k &lt; 0,1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sirip aluminium (k = 200 W/m.K) tebal t = 4 mm (t/2 = 0,002 m) pada h = 50 W/m^2.K memiliki Bi_fin = (50 x 0,002)/200 = 0,0005 (&lt;&lt; 0,1, sangat valid!). Latihan: apakah sirip kaca tebal 20 mm (k=1) pada h=100 valid 1D (kunci: Bi = 1,0 &gt; 0,1, tidak valid!).</p>
  <h4>Batas Cakupan</h4><p>Jika h sangat bervariasi atau sirip sangat tebal, gunakan metode numerik (Buku 46).</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep bilangan Biot Buku 37 Bab 12A. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Luas Penampang (A_c) dan Keliling Basah (P)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan dua besaran geometri utama pada persamaan sirip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung A_c dan P tanpa tertukar untuk sirip pelat, pin bulat, dan pin kotak.</p>
  <h4>Poin bahasan</h4><p>Pelat (w x t): A_c = w*t, P = 2*(w + t); Pin bulat (D): A_c = pi D^2/4, P = pi D; Pin kotak (s): A_c = s^2, P = 4s.</p>
  <h4>Definisi &amp; notasi</h4><p>Cross-Section vs Perimeter: A_c menghantarkan panas ke ujung (konduksi), sementara P membuang panas ke fluida (konveksi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pelat lebar (w &gt;&gt; t), pendekatan praktis memberi P ~ 2 w dan rasio P/A_c ~ 2/t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sirip pelat lebar w = 0,10 m dan tebal t = 0,002 m memiliki A_c = 2,0e-4 m^2 dan P = 0,204 m -&gt; P/A_c = 1.020 m^-1. Latihan: hitung P/A_c untuk pin bulat D = 0,004 m (kunci: 4/D = 1.000 m^-1).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk penampang seragam (uniform cross-section).</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai menghitung parameter m di Bab 4. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Panjang Sirip (L) dan Panjang Koreksi (L_c)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan efek konveksi ujung sirip secara praktis ke rumus ujung adiabatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung L_c = L + t/2 (pelat) atau L + D/4 (pin bulat).</p>
  <h4>Poin bahasan</h4><p>Penyederhanaan kondisi ujung konveksi (Rumus 5C) menggunakan panjang efektif sedikit lebih panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Corrected Length (L_c): panjang fiktif sirip berujung adiabatik yang memberikan pembuangan panas hampir sama dengan sirip aktual berujung konveksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>L_c = L + (A_c / P); untuk pelat lebar: L_c = L + t/2; untuk pin bulat: L_c = L + D/4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sirip pelat panjang L = 40 mm dan tebal t = 2 mm memiliki L_c = 40 + 1 = 41 mm (kenaikan hanya 2,5%). Latihan: hitung L_c untuk pin bulat L = 30 mm dan D = 4 mm (kunci: 31 mm).</p>
  <h4>Batas Cakupan</h4><p>Sangat akurat ketika (h t / k) kecil.</p>
  <h4>Keterkaitan</h4><p>Mempermudah perhitungan efisiensi sirip pada Bab 10. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Definisi Suhu Lebih (Excess Temperature, theta)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan persamaan diferensial dengan menggeser referensi suhu ke fluida sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis theta(x) = T(x) - T_inf dan syarat batas pangkal theta_b = T_b - T_inf.</p>
  <h4>Poin bahasan</h4><p>Pengurangan konstanta T_inf menghilangkan suku konstan di ODE; memudahkan solusi hiperbolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Excess Temperature (theta): selisih suhu lokal sirip terhadap suhu fluida lingkungan (theta(x) = T(x) - T_inf).</p>
  <h4>Rumus &amp; prosedur</h4><p>theta_b = T_b - T_inf; d(theta)/dx = dT/dx dan d^2(theta)/dx^2 = d^2T/dx^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika suhu pangkal T_b = 85 C dan udara sekitar T_inf = 25 C, maka theta_b = 60 K. Latihan: bila di suatu titik theta(x) = 15 K, berapa suhu lokal T(x) (kunci: 40 C).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan T_inf seragam di sekitar sirip.</p>
  <h4>Keterkaitan</h4><p>Digunakan di seluruh persamaan Bab 3 sampai Bab 16. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Rasio Luas Permukaan Sirip vs Tanpa Sirip</h3></summary>
  <p><strong>Catatan:</strong> Menghitung potensi maksimum penambahan luas permukaan sebelum efisiensi diperhitungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung A_f (luas permukaan sirip) dan A_b (luas dasar terbuka antar sirip).</p>
  <h4>Poin bahasan</h4><p>Luas pelat dasar tertutup pangkal sirip vs terbuka; total luas A_t = A_b + N x A_f.</p>
  <h4>Definisi &amp; notasi</h4><p>Area Expansion Ratio: perbandingan luas total bersirip terhadap luas pelat polos semula.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pelat ber-sirip N buah (tebal t, panjang L, lebar w): A_f = 2wL + wt (ujung terbuka) atau 2wL_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pelat 0,1 x 0,1 m (0,01 m^2) diberi 10 sirip pelat L=0,03 m, w=0,1 m -&gt; luas sisi sirip saja = 10 x 2 x 0,1 x 0,03 = 0,06 m^2 (6x lipat luas semula!). Latihan: jika tebal tiap sirip 2 mm, berapa luas dasar terbuka A_b tersisa (kunci: 0,01 - 10*0,002*0,1 = 0,008 m^2).</p>
  <h4>Batas Cakupan</h4><p>Bukan performa aktual karena belum dikalikan efisiensi sirip (Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan rumus efisiensi keseluruhan array Bab 11. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Persamaan Diferensial Sirip 1D</h2></summary>
<p><strong>Catatan:</strong> Penurunan neraca energi elemen diferensial sirip menjadi ODE orde dua.</p>
  <details>
  <summary><h3>A. Neraca Energi pada Elemen dx</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan laju konduksi masuk, konduksi keluar, dan konveksi samping elemen dx.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keseimbangan q_x = q_{x+dx} + dq_conv pada kondisi tunak.</p>
  <h4>Poin bahasan</h4><p>Ekspansi deret Taylor; luas konveksi dA_s = P dx; hukum Fourier dan hukum pendinginan Newton.</p>
  <h4>Definisi &amp; notasi</h4><p>Fin Differential Element: irisan tipis sepanjang dx dari sumbu sirip tempat sebagian panas dibelokkan ke udara samping.</p>
  <h4>Rumus &amp; prosedur</h4><p>d/dx(k A_c dT/dx) - h (dA_s/dx) (T - T_inf) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada penampang seragam A_c konstan dan k konstan, persamaan menyusut rapi menjadi d^2(theta)/dx^2 - m^2 theta = 0. Latihan: apa makna fisis suku h P theta dx (kunci: laju panas konveksi yang keluar melalui selimut samping elemen dx).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup radiasi permukaan (Bab 12 atau Buku 41).</p>
  <h4>Keterkaitan</h4><p>Fondasi matematis seluruh Bab 4 hingga Bab 7. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk Umum Solusi Persamaan Sirip Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan ODE homogen orde dua dengan kombinasi eksponensial atau hiperbolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui hubungan theta(x) = C1 e^(mx) + C2 e^(-mx) dengan fungsi sinh/cosh.</p>
  <h4>Poin bahasan</h4><p>Persamaan karakteristik r^2 - m^2 = 0; konstanta m = sqrt(h P / (k A_c)); penentuan C1, C2 dari kondisi batas.</p>
  <h4>Definisi &amp; notasi</h4><p>General Uniform-Fin Solution: theta(x) = C1 cosh(mx) + C2 sinh(mx) (atau bentuk eksponensial).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi batas pangkal selalu sama: pada x = 0 berlaku theta(0) = theta_b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena fungsi hiperbolik langsung memisahkan suku genap (cosh) dan ganjil (sinh), penerapannya pada ujung adiabatik jauh lebih rapi. Latihan: sebutkan nilai cosh(0) dan sinh(0) (kunci: 1 dan 0).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sirip berpenampang seragam (pelat lurus atau pin silinder).</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada empat kasus ujung Bab 5-6. Sumber: Lienhard &amp; Lienhard (2024), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Laju Panas Total Sirip dengan Gradien Pangkal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung q_f cukup dengan mengevaluasi hukum Fourier tepat di x = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa seluruh panas yang dibuang seluruh permukaan sirip wajib masuk melewati pangkalnya.</p>
  <h4>Poin bahasan</h4><p>q_f = -k A_c (d(theta)/dx)|_{x=0}; alternatif integrasi integral_0^L h P theta(x) dx.</p>
  <h4>Definisi &amp; notasi</h4><p>Base Heat Rate Equivalence: pada kondisi tunak, panas konduksi masuk di pangkal tepat sama dengan jumlah konveksi seluruh permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>q_f = -k A_c d(theta)/dx|_{x=0}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: metode gradien pangkal menghindari keharusan mengintegralkan ulang fungsi suhu di seluruh panjang sirip. Latihan: mengapa kedua rumus tersebut wajib memberi hasil identik (kunci: hukum kekekalan energi pada kondisi tunak).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk semua profil sirip 1D.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk menghitung q_f pada seluruh kasus ujung Bab 5-6. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Luas Penampang Berubah A_c(x)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali persamaan umum untuk sirip meruncing (segitiga/parabolik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat munculnya fungsi Bessel pada solusi eksak profil meruncing.</p>
  <h4>Poin bahasan</h4><p>A_c(x) mengecil menuju ujung; d^2T/dx^2 + (1/A_c)(dA_c/dx)(dT/dx) - (h/k A_c)(dA_s/dx) theta = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Variable-Area Fin Equation: bentuk umum yang melahirkan fungsi Bessel termodifikasi I_0, I_1, K_0, K_1 pada profil segitiga dan anular.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam praktik teknik, solusi Bessel cukup diakses melalui grafik efisiensi atau rumus pendekatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sirip anular pada pipa bulat memiliki luas A_c(r) = 2 pi r t yang justru membesar ke arah luar (kebalikan sirip segitiga). Latihan: mengapa kurva suhu sirip meruncing berbeda dari sirip lurus (kunci: karena luas konduksi A_c tidak konstan sepanjang x).</p>
  <h4>Batas Cakupan</h4><p>Solusi deret Bessel penuh dibahas sekilas di Bab 7-8.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju profil meruncing Bab 7 dan anular Bab 8. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi Tanda dan Satuan Parameter m</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada kesalahan satuan pada parameter sirip m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa satuan m adalah m^-1 sehingga perkalian mL tak berdimensi.</p>
  <h4>Poin bahasan</h4><p>h [W/m^2.K], P [m], k [W/m.K], A_c [m^2] -&gt; hP/(kA_c) [m^-2] -&gt; m [m^-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Dimensionless Fin Parameter (mL): bilangan penentu utama seberapa cepat suhu sirip jatuh menuju suhu udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>m = sqrt(h x P / (k x A_c)); M = sqrt(h x P x k x A_c) x theta_b [satuan W].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nilai mL = 0,5 memberi sirip sangat seragam (efisien), sedangkan mL = 5,0 menandakan sirip terlalu panjang sehingga ujungnya sudah dingin. Latihan: tulis satuan SI dari M = sqrt(h P k A_c) theta_b (kunci: Watt / W).</p>
  <h4>Batas Cakupan</h4><p>Menutup fondasi persamaan menuju analisis parameter m di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada Bab 4 hingga Bab 16. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Parameter m dan Makna Fisik mL</h2></summary>
<p><strong>Catatan:</strong> Menafsirkan parameter m dan angka tak berdimensi mL untuk merancang panjang sirip ideal.</p>
  <details>
  <summary><h3>A. Pengaruh Material k, Tebal t, dan Konveksi h pada m</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bagaimana perubahan satu variabel menggeser nilai m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati bahwa m naik saat h naik, k turun, atau tebal t mengecil.</p>
  <h4>Poin bahasan</h4><p>Pelat lebar: m = sqrt(2h / (k t)); Pin bulat: m = sqrt(4h / (k D)).</p>
  <h4>Definisi &amp; notasi</h4><p>Fin Characteristic Exponent (m): laju peluruhan eksponensial suhu sepanjang sumbu sirip (m^-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika k turun 4x (mis. Cu 400 -&gt; baja 100), m naik 2x sehingga suhu jatuh dua kali lebih cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sirip pelat Al (k=200, t=2 mm) di udara h=40 W/m^2.K -&gt; m = sqrt(80 / 0,4) = 14,14 m^-1. Latihan: hitung m bila tebal digandakan menjadi 4 mm (kunci: 10,0 m^-1).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan aproksimasi pelat lebar w &gt;&gt; t.</p>
  <h4>Keterkaitan</h4><p>Dasar pemilihan panjang sirip di Bab 4B-4C. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Menafsirkan Nilai mL (Pendek, Sedang, Sangat Panjang)</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah panjang sirip terlalu pendek, tepat guna, atau mubazir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan nilai tanh(mL) terhadap angka batas 1,0.</p>
  <h4>Poin bahasan</h4><p>mL = 0,5 -&gt; tanh(0,5)=0,462; mL = 1,0 -&gt; 0,762; mL = 2,0 -&gt; 0,964; mL = 2,65 -&gt; 0,990; mL = 5,0 -&gt; 0,9999.</p>
  <h4>Definisi &amp; notasi</h4><p>Diminishing Length Threshold: di atas mL ~ 2,5-3,0, menambah panjang sirip hampir tidak menambah pembuangan panas sama sekali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis desain: pilih panjang sirip dalam kisaran 1,0 &lt;= mL &lt;= 2,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada m = 14,14 m^-1 (dari 4A), panjang mL = 2,65 tercapai pada L = 2,65 / 14,14 = 0,187 m (18,7 cm); memanjangkan ke 40 cm hanya menambah &lt; 1% panas! Latihan: berapa panjang sirip pada mL = 1,5 jika m = 25 m^-1 (kunci: 0,06 m atau 6 cm).</p>
  <h4>Batas Cakupan</h4><p>Untuk kasus ujung adiabatik dan konveksi ringan.</p>
  <h4>Keterkaitan</h4><p>Langsung memandu optimasi panjang sirip di Bab 11. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Besaran Kapasitas Daya M = sqrt(h P k A_c) theta_b</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan faktor daya sirip menjadi satu parameter M bersatuan Watt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panas sirip dengan sangat ringkas sebagai M dikali faktor kondisi ujung.</p>
  <h4>Poin bahasan</h4><p>M = laju panas maksimum sirip sangat panjang (infinite fin); q_f = M x faktor_ujung.</p>
  <h4>Definisi &amp; notasi</h4><p>Infinite-Fin Heat Rate (M): batas atas teoretis laju pembuangan panas satu sirip seragam ketika L menuju tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pelat lebar (P ~ 2w, A_c = wt): M = w x sqrt(2 h k t) x theta_b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pelat Al (w=0,1 m, t=0,002 m, k=200, h=40, theta_b=50 K) -&gt; M = 0,1 x sqrt(2 x 40 x 200 x 0,002) x 50 = 0,1 x 5,657 x 50 = 28,3 W. Latihan: berapa q_f bila L sangat panjang (kunci: tepat M = 28,3 W).</p>
  <h4>Batas Cakupan</h4><p>Asumsi penampang seragam dan h konstan.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada keempat rumus Bab 5. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Resistansi Termal Sirip (R_f = theta_b / q_f)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah performa sirip menjadi satu nilai resistor K/W agar mudah digabung dengan rangkaian dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung R_f untuk diparalelkan dengan hambatan luas dasar terbuka R_b.</p>
  <h4>Poin bahasan</h4><p>R_f = 1 / (M/theta_b x faktor_ujung) = 1 / (eta_f x h x A_f).</p>
  <h4>Definisi &amp; notasi</h4><p>Fin Thermal Resistance (R_f): hambatan konduksi-konveksi gabungan satu buah sirip tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_f = 1 / (eta_f x h x A_f); untuk N sirip paralel: R_f,array = R_f / N.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dari 4C (M = 28,3 W, theta_b = 50 K), sirip panjang memiliki R_f = 50 / 28,3 = 1,77 K/W; 10 sirip paralel memiliki R_array = 0,177 K/W. Latihan: hitung R_f bila q_f = 10 W dan theta_b = 40 K (kunci: 4,0 K/W).</p>
  <h4>Batas Cakupan</h4><p>Mempermudah integrasi dengan contact resistance Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Buku 38 kembali ke analogi listrik Buku 37 Bab 4. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas mL terhadap Perubahan Kecepatan Udara</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana mengganti kipas kecil ke kipas besar mengubah efisiensi sirip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati bahwa kenaikan h menaikkan daya buang q tetapi sedikit menurunkan efisiensi eta_f.</p>
  <h4>Poin bahasan</h4><p>Bila h naik 4x: m naik 2x, M naik 2x, namun suhu ujung turun lebih cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Fan-Fin Interaction: peningkatan aliran udara selalu menaikkan q_f total meski nilai persentase efisiensi sirip tampak turun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan tertipu angka eta_f turun saat h naik; periksa selalu nilai absolut q_f (W).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sirip yang efisiensinya 95% di udara tenang (q=5 W) bisa turun efisiensinya menjadi 80% saat ditiup kipas namun membuang panas 18 W! Latihan: besaran mana yang harus dimaksimalkan perancang pendingin, eta_f atau q_f (kunci: q_f total).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab parameter m menuju kondisi ujung Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghilangkan salah tafsir klasik tentang efisiensi sirip Bab 10. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Empat Kondisi Ujung Sirip Seragam</h2></summary>
<p><strong>Catatan:</strong> Membandingkan rumus suhu theta(x) dan laju panas q_f untuk empat syarat batas ujung.</p>
  <details>
  <summary><h3>A. Kasus 1: Sirip Sangat Panjang (Infinite Fin)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus batas di mana suhu ujung sirip telah meluruh tepat ke T_inf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan q_f = M = sqrt(h P k A_c) theta_b dan memeriksa syarat validitasnya.</p>
  <h4>Poin bahasan</h4><p>theta(x)/theta_b = exp(-mx); valid praktis saat mL &gt;= 2,65 (atau 3,0).</p>
  <h4>Definisi &amp; notasi</h4><p>Infinite-Fin Approximation: model paling sederhana yang berlaku saat sirip sangat panjang atau ber-k sangat rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>q_f = sqrt(h P k A_c) x theta_b; T_tip -&gt; T_inf.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada mL = 3,0, suhu ujung tersisa exp(-3) = 4,98% dari theta_b sehingga cukup dekat ke T_inf. Latihan: hitung rasio suhu ujung exp(-mL) pada mL = 5,0 (kunci: 0,0067 atau 0,67%).</p>
  <h4>Batas Cakupan</h4><p>Tidak akurat untuk sirip pendek (mL &lt; 2).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan batas atas daya sirip seragam. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Ujung Terisolasi (Adiabatic Tip)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan model sirip paling populer di industri karena sangat ringkas dan akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung distribusi suhu dan laju panas q_f = M x tanh(mL).</p>
  <h4>Poin bahasan</h4><p>Syarat dT/dx|_{x=L} = 0; theta(x)/theta_b = cosh[m(L-x)] / cosh(mL); T_tip = T_inf + theta_b / cosh(mL).</p>
  <h4>Definisi &amp; notasi</h4><p>Adiabatic-Tip Formula: mengabaikan panas kecil yang keluar lewat ujung tipis (karena luas ujung jauh lebih kecil dari luas samping).</p>
  <h4>Rumus &amp; prosedur</h4><p>q_f = M x tanh(mL).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dari contoh Bab 4C (M = 28,3 W, m = 14,14 m^-1) dengan L = 0,05 m -&gt; mL = 0,707 -&gt; tanh(0,707) = 0,609 -&gt; q_f = 28,3 x 0,609 = 17,2 W. Latihan: hitung suhu ujung bila T_inf=25 C dan theta_b=50 K (kunci: cosh(0,707)=1,261 -&gt; T_tip = 25 + 39,7 = 64,7 C).</p>
  <h4>Batas Cakupan</h4><p>Dapat dikoreksi dengan mudah memakai L_c = L + t/2 (Bab 5C).</p>
  <h4>Keterkaitan</h4><p>Dasar rumus efisiensi sirip paling umum Bab 10. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Ujung Konveksi (Convective Tip) &amp; Aproksimasi L_c</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan kehilangan panas konveksi yang terjadi tepat di permukaan ujung sirip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rumus eksak konveksi ujung dengan pendekatan sederhana L_c.</p>
  <h4>Poin bahasan</h4><p>Syarat -k dT/dx|_L = h(T(L) - T_inf); parameter h/(mk); pendekatan praktis tanh(m L_c).</p>
  <h4>Definisi &amp; notasi</h4><p>Convective-Tip Approximation: mengganti L menjadi L_c = L + A_c/P di dalam rumus ujung adiabatik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eksak: q_f = M x [sinh(mL) + (h/mk) cosh(mL)] / [cosh(mL) + (h/mk) sinh(mL)]; Pendekatan: q_f ~ M x tanh(m L_c).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika L = 50 mm, t = 2 mm (L_c = 51 mm), m = 14,14 -&gt; m L_c = 0,721 -&gt; tanh(0,721) = 0,618 -&gt; q_f = 17,5 W (selisih hanya 1,7% dari ujung adiabatik!). Latihan: kapan ujung konveksi wajib diperhitungkan (kunci: pada sirip sangat pendek dan tebal di mana luas ujung sebanding luas samping).</p>
  <h4>Batas Cakupan</h4><p>Sangat akurat untuk Bi_tip = h t / k &lt; 0,5.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi kepraktisan panjang koreksi Bab 2C. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Ujung Bersuhu Tetap (Prescribed Tip Temperature)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus khusus sirip yang ujungnya menempel pada dinding lain bersuhu T_L.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panas yang mengalir melintasi sirip/batang penyangga di antara dua dinding bersuhu berbeda.</p>
  <h4>Poin bahasan</h4><p>Syarat theta(L) = theta_L; contoh tie-rod, penopang antar pelat penukar kalor.</p>
  <h4>Definisi &amp; notasi</h4><p>Fixed-Tip Fin: model batang yang ujung keduanya terikat ke suhu tetap T_b dan T_L.</p>
  <h4>Rumus &amp; prosedur</h4><p>q_f = M x [cosh(mL) - theta_L/theta_b] / sinh(mL).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baut spacer logam yang menghubungkan papan elektronik panas ke casing logam luar bertindak seperti sirip ujung bersuhu tetap. Latihan: kondisi apa yang terjadi jika theta_L = 0 (kunci: T_tip tepat sama dengan T_inf).</p>
  <h4>Batas Cakupan</h4><p>Lebih jarang dipakai pada sirip pendingin udara bebas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keempat syarat batas standar buku teks. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Langsung Keempat Kondisi Ujung</h3></summary>
  <p><strong>Catatan:</strong> Memilih model ujung paling ringkas tanpa mengorbankan ketelitian rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat rentang mL tempat semua model konvergen ke satu angka sama.</p>
  <h4>Poin bahasan</h4><p>Saat mL &gt;= 2,65, kasus A, B, dan C memberi hasil hampir identik; saat mL &lt; 2, gunakan B dengan L_c.</p>
  <h4>Definisi &amp; notasi</h4><p>Model Convergence: pada sirip cukup panjang, suhu ujung mendekati T_inf sehingga kondisi batas ujung kehilangan pengaruh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan rekomendasi praktis: gunakan Adiabatik Terkoreksi (M tanh(m L_c)) sebagai standar harian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mL = 0,5, perbedaan antara kasus sangat panjang (M) dan adiabatik (0,462 M) sangat besar (>2x lipat!) sehingga dilarang memakai kasus A untuk sirip pendek. Latihan: model mana paling praktis untuk sirip pelat pendek dengan ujung terbuka (kunci: adiabatik terkoreksi L_c = L + t/2).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk penampang seragam.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan rumus Bab 10-16. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>F. Uji Konsistensi Energi: Cek Suhu Ujung vs Daya Buang</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil perhitungan sirip dengan memastikan q_f selalu di bawah q_ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa bahwa efisiensi q_f / (h A_f theta_b) selalu berada di antara 0 dan 1.</p>
  <h4>Poin bahasan</h4><p>q_f_max = h A_f theta_b; jika hasil hitung &gt; q_f_max pasti ada kesalahan satuan atau rumus.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal Bound Check: aturan fisik bahwa tidak ada sirip pasif yang mampu membuang panas melebihi permukaan isotermal bersuhu T_b.</p>
  <h4>Rumus &amp; prosedur</h4><p>0 &lt; q_f &lt; h x A_f x theta_b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari contoh 5B (q_f = 17,2 W), daya ideal isotermal = 40 x (2 x 0,1 x 0,05) x 50 = 20,0 W -&gt; efisiensi 17,2/20,0 = 86% (wajar!). Latihan: apakah mungkin sirip memiliki efisiensi 105% (kunci: tidak mungkin secara fisika pasif).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab kondisi ujung menuju aplikasi sirip pin Bab 6.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan aritmetika sebelum menghitung array sirip. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sirip Pelat Persegi Panjang dan Pin Fin</h2></summary>
<p><strong>Catatan:</strong> Aplikasi langsung rumus sirip seragam pada pelat lurus, pin silinder, dan pin kotak.</p>
  <details>
  <summary><h3>A. Analisis Lengkap Sirip Pelat Lurus (Straight Rectangular Fin)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung performa satu bilah sirip pendingin dinding datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan A_c, P, m, L_c, M, dan q_f berurutan.</p>
  <h4>Poin bahasan</h4><p>Aplikasi pendingin blok mesin, trafo, dan pelat penukar kalor.</p>
  <h4>Definisi &amp; notasi</h4><p>Rectangular Plate Fin: sirip paling ekonomis dan mudah diproduksi lewat ekstrusi aluminium.</p>
  <h4>Rumus &amp; prosedur</h4><p>L_c = L + t/2; A_f = 2 w L_c; m = sqrt(2h / (kt)); q_f = M tanh(m L_c).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sirip Al (k=200, w=0,2 m, L=0,04 m, t=0,002 m, h=30, theta_b=50 K) -&gt; m = 12,25 m^-1; L_c = 0,041 m; mL_c = 0,502; M = 0,2*sqrt(24)*50 = 49,0 W; q_f = 49,0 x 0,464 = 22,7 W. Latihan: berapa efisiensi sirip tersebut (kunci: tanh(0,502)/0,502 = 92,4%).</p>
  <h4>Batas Cakupan</h4><p>Asumsi lebar w &gt;&gt; t.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar array pelat Bab 11 (serta heat sink Bab 13). Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Pin Fin Silinder (Circular Pin Fin)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pembuangan panas batang silinder pendek berdiameter D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan parameter khusus pin bulat (m = sqrt(4h/kD) dan L_c = L + D/4).</p>
  <h4>Poin bahasan</h4><p>Keunggulan omnidirectional (tahan arah angin acak); perbandingan massa terhadap pelat.</p>
  <h4>Definisi &amp; notasi</h4><p>Circular Pin Fin: sirip silinder berpenampang lingkaran yang cocok untuk aliran udara dari segala arah.</p>
  <h4>Rumus &amp; prosedur</h4><p>A_c = pi D^2/4; P = pi D; L_c = L + D/4; q_f = M tanh(m L_c).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pin Al (D=4 mm, L=30 mm, k=200, h=50, theta_b=60 K) -&gt; m = sqrt(200/0,8) = 15,81 m^-1; L_c = 0,031 m; mL_c = 0,490; tanh = 0,454; P = pi x 0,004 = 0,01257 m; A_c = pi x (0,004)^2 / 4 = 1,257e-5 m^2; sqrt(h P k A_c) = 0,03974 W/K; M = 0,03974 x 60 = 2,38 W; q_f = M tanh(0,490) = 2,38 x 0,454 = 1,08 W. Latihan: tulis nilai L_c untuk pin D = 8 mm dan L = 40 mm (kunci: 42 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup gangguan wake antar pin rapat (di Buku 39/47).</p>
  <h4>Keterkaitan</h4><p>Melengkapi sirip pelat 6A. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Efektivitas Pin Bulat vs Pin Kotak</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rasio P/A_c antara penampang lingkaran dan persegi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui mengapa pin berpenampang lebih kecil memiliki P/A_c lebih besar.</p>
  <h4>Poin bahasan</h4><p>Bulat: P/A_c = 4/D; Kotak sisi s: P/A_c = 4/s; kesamaan matematis bila s = D.</p>
  <h4>Definisi &amp; notasi</h4><p>Shape Perimeter Factor: pada diameter sama dengan sisi kotak, keduanya memiliki nilai m yang identik!</p>
  <h4>Rumus &amp; prosedur</h4><p>m_pin_bulat(D) = m_pin_kotak(s=D) = sqrt(4h / (kD)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pin kotak 5 mm x 5 mm memiliki A_c = 25 mm^2 dan P = 20 mm (rasio 0,8 mm^-1), tepat sama dengan pin bulat D = 5 mm (4/5 = 0,8 mm^-1). Latihan: bagaimana nilai m jika D diperkecil setengahnya (kunci: naik sqrt(2) ~ 1,414x).</p>
  <h4>Batas Cakupan</h4><p>Aliran udara di sekitar pin kotak sedikit berbeda nilai h-nya.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan perbandingan katalog pin komersial. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Penambahan Sirip terhadap Massa dan Volume</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rasio daya panas per kilogram bahan (W/kg).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sirip ringan untuk aplikasi transportasi dan dirgantara.</p>
  <h4>Poin bahasan</h4><p>Massa sirip = rho x A_c x L; perbandingan aluminium (rho=2700, k=205) vs tembaga (rho=8960, k=400).</p>
  <h4>Definisi &amp; notasi</h4><p>Specific Heat Rejection: jumlah watt yang dibuang per kilogram massa logam sirip (W/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Al memiliki k/rho = 0,076 vs Cu k/rho = 0,045 -&gt; Al unggul hampir 1,7x untuk desain terbatas berat!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meskipun tembaga dua kali lebih konduktif, massa jenisnya lebih dari 3,3x aluminium sehingga aluminium menjadi pilihan utama untuk radiator ringan. Latihan: kapan tembaga tetap dipilih (kunci: saat ruang volume sangat terbatas dan berat bukan masalah).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup harga logam fluktuatif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat fisika dengan seleksi desain nyata. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Pelat vs Pin Fin</h3></summary>
  <p><strong>Catatan:</strong> Menentukan bentuk sirip paling cocok menurut pola aliran udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Aliran searah terkendali -&gt; pelat lurus; aliran acak/turbulen omni -&gt; pin fin.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas debu dan kemudahan pembersihan sirip pelat vs pin.</p>
  <h4>Definisi &amp; notasi</h4><p>Application Match: memilih geometri bukan hanya dari efisiensi tunggal tetapi juga kemudahan perawatan lapangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan jarak antar sirip tidak mudah tersumbat debu/serat di lingkungan pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pendingin motor listrik di bengkel berdebu memakai sirip pelat lebar terbuka agar mudah ditiup angin pembersih. Latihan: mengapa pin fin sangat populer pada komponen elektronik berarah angin tidak tetap (kunci: karena kinerjanya tidak banyak turun bila arah angin berubah).</p>
  <h4>Batas Cakupan</h4><p>Menutup sirip seragam menuju profil meruncing Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan dengan sirip segitiga dan parabolik Bab 7. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Profil Sirip Meruncing (Segitiga dan Parabolik)</h2></summary>
<p><strong>Catatan:</strong> Menganalisis sirip hemat bahan dengan efisiensi massa lebih tinggi.</p>
  <details>
  <summary><h3>A. Mengapa Profil Meruncing Lebih Hemat Material</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan ketebalan sirip idealnya besar di pangkal dan tipis di ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan besarnya fluks panas konduksi yang terus berkurang menuju ujung.</p>
  <h4>Poin bahasan</h4><p>Fluks panas terbesar di x=0 -&gt; butuh A_c besar di pangkal; di x=L fluks hampir nol -&gt; ujung meruncing.</p>
  <h4>Definisi &amp; notasi</h4><p>Tapering Principle: membuang logam tidak produktif di ujung sirip untuk menurunkan massa tanpa banyak mengurangi q_f.</p>
  <h4>Rumus &amp; prosedur</h4><p>Profil ideal (Schmidt) berbentuk parabolik cekung dengan distribusi suhu nyaris linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan volume logam yang sama, sirip segitiga mampu membuang panas sedikit lebih baik daripada sirip persegi panjang. Latihan: di posisi mana ketebalan sirip segitiga bernilai nol (kunci: tepat di ujung x = L).</p>
  <h4>Batas Cakupan</h4><p>Solusi manufaktur ujung tajam biasanya dipotong sedikit rata (trapezoid).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengenalan profil Bab 1D. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi Sirip Profil Segitiga (Triangular Fin)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rumus efisiensi Bessel atau aproksimasi tabel standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi eta_f sirip segitiga dari parameter mL.</p>
  <h4>Poin bahasan</h4><p>Luas profil A_p = L x t_b / 2; panjang miring L_p = sqrt(L^2 + (t_b/2)^2); rumus Bessel I_1(2mL) / (mL I_0(2mL)).</p>
  <h4>Definisi &amp; notasi</h4><p>Triangular Fin Efficiency: efisiensi sirip segitiga dinyatakan ringkas sebagai fungsi mL menggunakan rasio fungsi Bessel termodifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>eta_f = (1 / (mL)) x [I_1(2 mL) / I_0(2 mL)] (nilai fungsi Bessel dapat dibaca dari tabel/grafik buku teks).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mL = 1,0, efisiensi sirip pelat lurus adalah 76,2%, sedangkan sirip segitiga berketebalan pangkal sama adalah ~69,7% namun memakai logam TEPAT SEPARUH (50% lebih ringan!). Latihan: berapa penghematan massa sirip segitiga dibanding persegi panjang pada tebal pangkal dan panjang sama (kunci: 50%).</p>
  <h4>Batas Cakupan</h4><p>Detail penurunan deret Bessel tidak diwajibkan.</p>
  <h4>Keterkaitan</h4><p>Perbandingan langsung dengan efisiensi Bab 9. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi Sirip Profil Parabolik (Parabolic Fin)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali batas atas teoretis efisiensi sirip berdasarkan volume bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rumus aljabar sederhana sirip parabolik cekung dengan segitiga.</p>
  <h4>Poin bahasan</h4><p>A_p = L x t_b / 3 (hanya 1/3 massa persegi panjang!); rumus efisiensi aljabar murni tanpa Bessel.</p>
  <h4>Definisi &amp; notasi</h4><p>Parabolic Concave Fin: profil dengan penurunan luas sedemikian rupa sehingga gradien suhu sepanjang sirip konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>eta_f = 2 / [1 + sqrt(4 (mL)^2 + 1)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada mL = 1,0, sirip parabolik cekung memberi eta_f = 2 / [1 + sqrt(5)] = 2 / 3,236 = 61,8% hanya dengan 1/3 massa logam! Latihan: hitung eta_f parabolik pada mL = 0,5 (kunci: 2 / [1 + sqrt(2)] = 82,8%).</p>
  <h4>Batas Cakupan</h4><p>Ujung yang sangat tipis rapuh dan sulit dibuat secara massal.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keanggunan optimasi analitik perpindahan panas. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Sirip Trapesium sebagai Kompromi Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan industri memakai bentuk trapesium alih-alih ujung tajam sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan ketebalan ujung minimum dengan kebutuhan pengecoran/ekstrusi dan keselamatan sentuh.</p>
  <h4>Poin bahasan</h4><p>Keunggulan kekuatan ujung; tidak melukai pekerja; performa mendekati segitiga.</p>
  <h4>Definisi &amp; notasi</h4><p>Trapezoidal Compromise: mengorbankan sedikit massa di ujung demi kekuatan mekanik dan kemudahan cetakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam perhitungan praktis, efisiensi sirip trapesium diinterpolasi di antara profil persegi panjang dan segitiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sirip blok silinder sepeda motor selalu memiliki ujung sedikit tebal (rata) agar cetakan cor aluminium tahan lama. Latihan: sebutkan 1 alasan keselamatan ujung sirip tidak dibuat tajam seperti pisau (kunci: mencegah cedera saat perakitan atau perawatan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan cetakan ekstrusi/die casting.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 7A-7C ke produk nyata. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Massa untuk Pembuangan Panas Sama</h3></summary>
  <p><strong>Catatan:</strong> Menilai efisiensi spesifik ketiga profil lurus secara objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan rasio q_f / massa dari tertinggi ke terendah.</p>
  <h4>Poin bahasan</h4><p>Urutan terbaik per massa: Parabolik cekung &gt; Segitiga &gt; Persegi panjang; urutan termudah dibuat: Persegi panjang &gt; Trapesium &gt; Parabolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Mass-Efficiency Ranking: panduan cepat memilih profil sesuai prioritas biaya cetak vs berat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mL = 1,0, hitung perbandingan q_f / volume relatif bagi ketiga profil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aplikasi penerbangan, selisih massa 30-50% mendorong penggunaan profil meruncing; pada mesin stasioner, persegi panjang lebih murah. Latihan: profil mana yang paling populer pada penukar kalor industri umum (kunci: persegi panjang/trapesium karena biaya manufaktur rendah).</p>
  <h4>Batas Cakupan</h4><p>Menutup profil lurus menuju sirip tabung/anular Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis sirip melingkar pada pipa Bab 8. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sirip pada Silinder dan Tabung</h2></summary>
<p><strong>Catatan:</strong> Analisis sirip cincin melingkar (annular fin) pada pipa pendingin dan kondensor.</p>
  <details>
  <summary><h3>A. Geometri Sirip Anular: r1, r2, dan r2c</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan dimensi sirip cincin yang melilit luar tabung berjari-jari r1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang koreksi dan luas permukaan dua sisi sirip anular.</p>
  <h4>Poin bahasan</h4><p>L = r2 - r1; r2c = r2 + t/2; L_c = L + t/2; A_f = 2 pi (r2c^2 - r1^2).</p>
  <h4>Definisi &amp; notasi</h4><p>Annular (Radial) Fin: piringan melingkar tipis yang dipasang tegak lurus sumbu pipa untuk meningkatkan pelepasan panas ke udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>A_f = 2 x pi x (r2c^2 - r1^2); A_p = L_c x t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pipa r1 = 0,02 m dengan sirip r2 = 0,05 m dan tebal t = 0,002 m memiliki r2c = 0,051 m -&gt; A_f = 2 pi (0,002601 - 0,0004) = 0,01383 m^2 per sirip. Latihan: hitung luas dasar tabung per panjang pitch s = 0,01 m (kunci: 2 pi r1 (s - t) = 0,0010 m^2).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sirip heliks/spiral berkesinambungan secara eksak (didekati sebagai anular).</p>
  <h4>Keterkaitan</h4><p>Memperluas analisis silinder Buku 37 Bab 6 dengan sirip. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Membaca Grafik Efisiensi Sirip Anular</h3></summary>
  <p><strong>Catatan:</strong> Menentukan eta_f sirip cincin dari parameter absis L_c^(3/2) sqrt(h / (k A_p)) dan rasio r2c/r1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari perhitungan fungsi Bessel manual dengan prosedur grafik baku buku teks.</p>
  <h4>Poin bahasan</h4><p>Sumbu-x: xi = L_c^(3/2) x sqrt(h / (k A_p)); parameter kurva: r2c / r1 (1,0 = pelat lurus; makin besar makin turun efisiensi).</p>
  <h4>Definisi &amp; notasi</h4><p>Graphical Efficiency Reading: metode standar industri mengambil nilai eta_f sirip melingkar dari bagan Incropera/Çengel.</p>
  <h4>Rumus &amp; prosedur</h4><p>q_f = eta_f x h x A_f x theta_b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika A_f = 0,01383 m^2, h = 50 W/m^2.K, theta_b = 60 K, dan dari grafik terbaca eta_f = 0,80 -&gt; q_f = 0,80 x 50 x 0,01383 x 60 = 33,2 W per sirip. Latihan: mengapa kurva r2c/r1 besar memiliki efisiensi lebih rendah dari pelat lurus (kunci: luas konveksi luar membesar cepat sementara luas konduksi pangkal terbatas).</p>
  <h4>Batas Cakupan</h4><p>Untuk otomasi spreadsheet dapat dipakai rumus Bessel atau aproksimasi polinomial.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan analisis tabung bersirip pada kompresor dan radiator. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Sirip Longitudinal pada Tabung</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sirip memanjang sejajar sumbu pipa dari sirip cincin melintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui aplikasi sirip longitudinal pada penukar kalor double-pipe (aliran sejajar).</p>
  <h4>Poin bahasan</h4><p>Cocok saat fluida luar mengalir sejajar pipa; rumus identik sirip pelat lurus (Bab 6A).</p>
  <h4>Definisi &amp; notasi</h4><p>Longitudinal Fin: bilah tipis memanjang sepanjang panjang tabung L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus sirip pelat lurus Bab 6A dengan w = panjang tabung L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penukar kalor pipa ganda memakai 12 sirip longitudinal di ruang annulus agar fluida oli kental menerima panas lebih merata. Latihan: mana yang lebih cocok untuk udara melintang tegak lurus pipa (kunci: sirip anular/radial).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rugi tekanan sisi annulus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6A dengan aplikasi tabung. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Jarak Antar Sirip (Fin Pitch) dan Kepadatan Optimum</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahaya memasang sirip anular terlalu rapat pada konveksi alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah lapisan batas antar sirip bertabrakan dan menyumbat aliran udara.</p>
  <h4>Poin bahasan</h4><p>Makin rapat pitch -&gt; A naik tetapi h turun drastis akibat tumpang tindih lapisan batas; panduan jarak minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Boundary Layer Interference: penurunan tajam pembuangan panas per sirip apabila celah S terlalu sempit di udara alami.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada konveksi alami udara, jarak optimal sering sekitar 6-12 mm; pada konveksi paksa kipas bisa jauh lebih rapat (2-4 mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada silinder motor berpendingin angin jalan, sirip dibuat agak jarang (8-10 mm) agar tetap bekerja baik saat motor berhenti di lampu merah. Latihan: mengapa radiator mobil bisa memakai sirip sangat rapat ~1-2 mm (kunci: karena dibantu kipas dan laju angin tinggi/konveksi paksa).</p>
  <h4>Batas Cakupan</h4><p>Optimasi jarak tepat konveksi alami dibahas di Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menjaga realitas praktis susunan array Bab 11. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung Tabung Bersirip Anular 1 Meter</h3></summary>
  <p><strong>Catatan:</strong> Menghitung total daya panas per meter tabung dari gabungan sirip dan permukaan pipa telanjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjumlahkan panas N sirip dan (s - t) ruang tabung terbuka di antara sirip.</p>
  <h4>Poin bahasan</h4><p>N = 1 / s (jumlah sirip per meter); A_b = 2 pi r1 (1 - N t); q_tot/L = (N eta_f A_f + A_b) h theta_b.</p>
  <h4>Definisi &amp; notasi</h4><p>Finned Tube Output: tolok ukur utama katalog penukar kalor gas-cair komersial (W/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa N x t &lt; 1 m (ketebalan total sirip tidak melebihi panjang tabung!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika pitch s = 0,01 m (N = 100 sirip/m), tiap sirip membuang 33,2 W (dari 8B) -&gt; kontribusi sirip = 3.320 W/m ditambah luas tabung terbuka. Latihan: berapa jumlah sirip per meter jika pitch s = 5 mm (kunci: 200 sirip/m).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan resistansi kontak sirip-tabung (ditambah di Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemodelan heat exchanger bersirip. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Efisiensi Sirip dan Perhitungan Cepat</h2></summary>
<p><strong>Catatan:</strong> Mengukur kualitas pemanfaatan luas permukaan sirip dibanding sirip isotermal ideal.</p>
  <details>
  <summary><h3>A. Definisi Efisiensi Sirip (eta_f = q_f / q_max)</h3></summary>
  <p><strong>Catatan:</strong> Memahami arti angka efisiensi antara 0 dan 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung q_f cukup dengan eta_f x h x A_f x theta_b.</p>
  <h4>Poin bahasan</h4><p>q_max = h A_f theta_b (jika seluruh sirip bersuhu T_b); eta_f = tanh(m L_c) / (m L_c) untuk sirip lurus.</p>
  <h4>Definisi &amp; notasi</h4><p>Fin Efficiency (eta_f): rasio panas aktual yang dibuang sirip terhadap panas yang akan dibuang jika seluruh permukaan sirip bersuhu pangkal T_b.</p>
  <h4>Rumus &amp; prosedur</h4><p>eta_f = q_f / (h x A_f x theta_b); pelat seragam: eta_f = tanh(m L_c) / (m L_c).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada m L_c = 0,5, eta_f = tanh(0,5)/0,5 = 0,4621/0,5 = 0,924 (92,4%). Pada m L_c = 2,0, eta_f = 0,964/2,0 = 48,2%. Latihan: hitung eta_f pelat seragam pada m L_c = 1,0 (kunci: 76,2%).</p>
  <h4>Batas Cakupan</h4><p>Efisiensi tinggi tidak otomatis berarti daya q_f paling besar!</p>
  <h4>Keterkaitan</h4><p>Fondasi efisiensi keseluruhan array Bab 11. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Jebakan Nilai eta_f: Sirip Sangat Pendek vs Sangat Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menyadari mengapa sirip 1 mm memiliki eta_f ~ 99,9% namun hampir tidak berguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan efisiensi tinggi (rasio) dari efektivitas/daya total tinggi (watt).</p>
  <h4>Poin bahasan</h4><p>Saat L -&gt; 0: eta_f -&gt; 100%, tetapi q_f -&gt; 0; saat L -&gt; inf: eta_f -&gt; 0%, tetapi q_f -&gt; M (maksimum!).</p>
  <h4>Definisi &amp; notasi</h4><p>Efficiency Paradox: jangan pernah mendesain panjang sirip hanya demi mengejar eta_f = 99%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target desain praktis biasanya menjaga eta_f di kisaran 60-85% agar bahan efektif namun luas cukup besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memotong sirip dari 5 cm menjadi 5 mm menaikkan efisiensi dari 75% ke 99%, tetapi membuang panas kurang dari 1/7 semula. Latihan: mengapa desainer selalu memeriksa eta_f bersama efektivitas epsilon_f (kunci: agar sirip benar-benar menambah daya buang panas, bukan sekadar efisien pada ukuran terlalu kecil).</p>
  <h4>Batas Cakupan</h4><p>Mengantar langsung ke konsep efektivitas Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghapus salah tafsir paling umum pada bab extended surface. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan eta_f dengan Resistansi Termal Sirip</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan langsung efisiensi ke rangkaian termal R_f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan R_f = 1 / (eta_f h A_f).</p>
  <h4>Poin bahasan</h4><p>Semakin besar eta_f A_f, semakin kecil resistansi termal sirip.</p>
  <h4>Definisi &amp; notasi</h4><p>Effective Surface Area: produk (eta_f x A_f) dapat dipandang sebagai luas isotermal ekuivalen sirip.</p>
  <h4>Rumus &amp; prosedur</h4><p>q_f = h x (eta_f A_f) x theta_b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sirip luas 0,02 m^2 dengan efisiensi 75% bekerja setara permukaan isotermal 0,015 m^2. Latihan: hitung R_f bila h = 40 W/m^2.K dan luas efektif 0,015 m^2 (kunci: 1,67 K/W).</p>
  <h4>Batas Cakupan</h4><p>Digunakan langsung pada rangkaian total heat sink Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 4D dengan Bab 9A. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Efisiensi Berbagai Material (Cu vs Al vs Baja)</h3></summary>
  <p><strong>Catatan:</strong> Melihat kenaikan eta_f saat mengganti baja dengan aluminium atau tembaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran nilai m L_c ketika k berubah.</p>
  <h4>Poin bahasan</h4><p>m ~ 1/sqrt(k); makin besar k, makin kecil mL, makin tinggi eta_f.</p>
  <h4>Definisi &amp; notasi</h4><p>Material Thermal Payoff: kenaikan k hanya berarti besar bila sirip semula memiliki mL cukup besar (&gt; 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika eta_f Al sudah 95%, mengganti ke Cu hanya menaikkan eta_f ke ~97% (hampir tak terasa!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti sirip baja tahan karat (k=15, eta=45%) ke aluminium (k=200, eta=90%) menggandakan pembuangan panas; namun dari Al ke Cu (k=400, eta=95%) hanya naik ~5%. Latihan: kapan mengganti Al ke Cu terasa signifikan (kunci: pada sirip sangat tipis dan panjang atau ber-h sangat tinggi).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup ketahanan korosi kimia material.</p>
  <h4>Keterkaitan</h4><p>Membantu keputusan pemilihan bahan yang hemat biaya. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Tabel Rumus eta_f (Lurus, Segitiga, Parabolik)</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan rumus efisiensi utama untuk rujukan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rumus eta_f pada tiga geometri umum.</p>
  <h4>Poin bahasan</h4><p>Persegi panjang: tanh(m L_c)/(m L_c); Parabolik cekung: 2/[1+sqrt(4(mL)^2+1)]; Anular: grafik xi &amp; r2c/r1.</p>
  <h4>Definisi &amp; notasi</h4><p>Quick Efficiency Sheet: panduan hitung cepat tanpa perlu mencari ulang tiap bab.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan mL memakai L_c saat menghitung sirip lurus berujung terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mL = 0,8, persegi panjang memberi 83,0% dan parabolik cekung memberi 69,3%. Latihan: hitung eta_f persegi panjang pada mL_c = 0,2 (kunci: 98,7%).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab efisiensi menuju efektivitas Bab 10.</p>
  <h4>Keterkaitan</h4><p>Dasar kuat bagi keputusan memasang sirip di Bab 10. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Efektivitas Sirip dan Kelayakan Pemasangan</h2></summary>
<p><strong>Catatan:</strong> Menentukan apakah penambahan sirip benar-benar menguntungkan dibanding permukaan polos.</p>
  <details>
  <summary><h3>A. Definisi Efektivitas Sirip (epsilon_f = q_f / q_tanpa_sirip)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan panas sirip terhadap panas yang sebelumnya dibuang area pangkal A_c saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas minimal epsilon_f &gt;= 2 agar pemasangan sirip layak secara teknik.</p>
  <h4>Poin bahasan</h4><p>q_tanpa_sirip = h x A_c x theta_b; epsilon_f = eta_f x (A_f / A_c); syarat layak epsilon_f &gt;= 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Fin Effectiveness (epsilon_f): rasio panas yang dibuang oleh sirip dibandingkan panas dari area pangkal A_c bila sirip tidak dipasang.</p>
  <h4>Rumus &amp; prosedur</h4><p>epsilon_f = q_f / (h x A_c x theta_b) = eta_f x (A_f / A_c).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sirip pelat A_f/A_c = 40 dengan eta_f = 0,75 memiliki epsilon_f = 0,75 x 40 = 30 (sangat layak!). Latihan: jika suatu sirip memiliki epsilon_f = 0,8, apa artinya (kunci: sirip justru bertindak seperti isolator dan MENGURANGI pembuangan panas!).</p>
  <h4>Batas Cakupan</h4><p>Kriteria praktis epsilon_f &gt;= 2 adalah panduan rekayasa umum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi eta_f Bab 9. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Material &amp; Fluida dari Efektivitas Sirip Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kriteria sqrt(k P / (h A_c)) &gt;= 2 dari kasus infinite fin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan sirip wajib tipis, ber-k tinggi, dan dipasang di sisi h rendah (udara).</p>
  <h4>Poin bahasan</h4><p>epsilon_f,inf = sqrt(k P / (h A_c)); harus jauh lebih besar dari 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Selection Rule: gunakan sirip apabila k besar, rasio P/A_c besar (tipis), dan h kecil (gas/udara).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pelat lebar (P/A_c = 2/t): epsilon_f,inf = sqrt(2 k / (h t)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sirip kaca (k=1, t=0,01 m) di air mendidih (h=5.000) memiliki epsilon_f,inf = sqrt(2 / 50) = 0,20 (sangat merugikan!). Latihan: hitung epsilon_f,inf untuk sirip Al (k=200, t=0,002 m) di udara (h=25) (kunci: sqrt(400/0,05) = 89,4!).</p>
  <h4>Batas Cakupan</h4><p>Asumsi sirip cukup panjang.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara matematis aturan sisi udara Bab 1B. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Kapan Sirip Justru Menjadi Isolator (epsilon_f &lt; 1)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kesalahan memasang sirip tebal ber-k rendah pada lingkungan ber-h tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas nilai rasio (2k / h t) = 1.</p>
  <h4>Poin bahasan</h4><p>Jika h &gt; 2k/t pada sirip sangat panjang, menambah sirip memperburuk pendinginan.</p>
  <h4>Definisi &amp; notasi</h4><p>Fin Insulation Effect: hambatan konduksi sirip melebihi manfaat tambahan luas permukaannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari sirip baja tahan karat tebal di dalam cairan mengalir deras (h tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tonjolan plastik tebal pada wadah cairan panas justru menahan panas keluar. Latihan: sebutkan 2 perubahan yang mengubah sirip merugikan menjadi menguntungkan (kunci: ganti ke material ber-k lebih tinggi dan buat sirip lebih tipis).</p>
  <h4>Batas Cakupan</h4><p>Mengingat pentingnya verifikasi angka sebelum produksi.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung rumus 10B. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Efisiensi eta_f dan Efektivitas epsilon_f</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan kedua metrik tanpa tertukar dalam evaluasi desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai eta_f untuk menghitung besar panas dan epsilon_f untuk memutuskan layak/tidaknya sirip.</p>
  <h4>Poin bahasan</h4><p>epsilon_f = eta_f x (A_f / A_c); selalu periksa keduanya bersamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dual-Metric Evaluation: pasangan evaluasi wajib pada setiap rancangan extended surface.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target sehat: eta_f cukup tinggi (60-85%) DAN epsilon_f &gt;= 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sirip tipis ber-rasio A_f/A_c = 50 dengan efisiensi 70% menghasilkan efektivitas 35 (sangat baik secara termal). Latihan: hitung epsilon_f jika eta_f = 0,80 dan A_f/A_c = 15 (kunci: 12,0).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup evaluasi biaya produksi cetakan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pemahaman Bab 9 dan Bab 10. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Checklist Kelayakan Pemasangan Sirip</h3></summary>
  <p><strong>Catatan:</strong> Menyusun 4 pertanyaan saringan cepat sebelum menambah sirip pada komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada sirip sia-sia pada desain awal.</p>
  <h4>Poin bahasan</h4><p>1) Apakah sisi ini ber-h rendah? 2) Apakah material ber-k tinggi? 3) Apakah P/A_c cukup besar? 4) Apakah epsilon_f &gt;= 2?</p>
  <h4>Definisi &amp; notasi</h4><p>Fin Go/No-Go Gate: saringan desain cepat untuk mencegah pemborosan logam dan biaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh 4 pertanyaan idealnya dijawab YA sebelum melangkah ke detail array.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada penukar kalor air-ke-udara, checklist langsung mengarahkan sirip hanya ke sisi udara. Latihan: sebutkan 1 pengecualian di mana sirip dipasang di sisi cairan (kunci: saat cairan adalah oli sangat kental ber-h rendah).</p>
  <h4>Batas Cakupan</h4><p>Menutup evaluasi satu sirip menuju array sirip Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis efisiensi permukaan total Bab 11. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Efisiensi Keseluruhan Array Sirip</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan N sirip dan area dasar terbuka menjadi satu angka efisiensi eta_o.</p>
  <details>
  <summary><h3>A. Definisi Overall Surface Efficiency (eta_o)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung total pembuangan panas seluruh permukaan bersirip menggunakan satu rumus ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan eta_f satu sirip dengan fraksi luas sirip terhadap total luas A_t.</p>
  <h4>Poin bahasan</h4><p>A_t = A_b + N A_f; eta_o = 1 - (N A_f / A_t) x (1 - eta_f).</p>
  <h4>Definisi &amp; notasi</h4><p>Overall Surface Efficiency (eta_o): efisiensi rata-rata gabungan seluruh luas permukaan (sirip + celah dasar terbuka).</p>
  <h4>Rumus &amp; prosedur</h4><p>q_t = eta_o x h x A_t x theta_b; R_t,o = 1 / (eta_o x h x A_t).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pelat memiliki A_b = 0,008 m^2, 10 sirip dengan A_f = 0,006 m^2 (N A_f = 0,06 m^2, A_t = 0,068 m^2), dan eta_f = 0,80 -&gt; eta_o = 1 - (0,06/0,068) x 0,20 = 1 - 0,176 = 0,824 (82,4%). Latihan: mengapa eta_o selalu lebih besar daripada eta_f (kunci: karena area dasar terbuka A_b memiliki efisiensi 100%).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan h sama pada sirip dan area dasar terbuka.</p>
  <h4>Keterkaitan</h4><p>Dasar seluruh perhitungan blok heat sink Bab 13 dan 16. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian Paralel Sirip dan Luas Dasar Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kesetaraan rumus eta_o dengan penjumlahan paralel R_b dan R_f/N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi hasil kedua cara perhitungan pada satu kasus angka.</p>
  <h4>Poin bahasan</h4><p>q_t = q_b + N q_f = h A_b theta_b + N eta_f h A_f theta_b.</p>
  <h4>Definisi &amp; notasi</h4><p>Parallel Array Model: setiap sirip dan celah dasar bekerja paralel dari simpul suhu basis T_b menuju fluida T_inf.</p>
  <h4>Rumus &amp; prosedur</h4><p>1 / R_t,o = (1 / R_b) + (N / R_f).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada contoh 11A dengan h = 40 dan theta_b = 50 K -&gt; q_t = 0,824 x 40 x 0,068 x 50 = 112,1 W. Verifikasi langsung: q_b = 40*0,008*50 = 16 W; N q_f = 40*0,80*0,06*50 = 96 W; total = 112 W (cocok!). Latihan: hitung R_t,o untuk kasus tersebut (kunci: 50 / 112 = 0,446 K/W).</p>
  <h4>Batas Cakupan</h4><p>Belum termasuk resistansi kontak pangkal (ditambah di Bab 12).</p>
  <h4>Keterkaitan</h4><p>Memvalidasi konsistensi Bab 9C dan Bab 11A. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Menggabungkan Resistansi Dinding Basis dan Array Sirip</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju panas total dari fluida panas dalam dinding hingga udara luar bersirip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun seri: R_conv_in + R_wall + R_t,o.</p>
  <h4>Poin bahasan</h4><p>Penggunaan T_b sebagai simpul antara; menghitung suhu pangkal sirip aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>Complete Finned-Wall Stack: pemodelan menyeluruh untuk dinding ketel, silinder motor, atau heat exchanger.</p>
  <h4>Rumus &amp; prosedur</h4><p>q = (T_hot - T_cold) / [1/(h_in A_in) + L/(k_w A_w) + 1/(eta_o h_out A_t)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika R_in + R_wall = 0,05 K/W dan R_t,o = 0,45 K/W pada delta_T = 50 K -&gt; q = 50 / 0,50 = 100 W; suhu pangkal T_b = T_cold + 100 x 0,45 = T_cold + 45 C. Latihan: berapa porsi hambatan luar bersirip pada contoh ini (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup distribusi suhu 2D di pelat dasar tipis (heat spreading).</p>
  <h4>Keterkaitan</h4><p>Menerapkan seri Buku 37 Bab 4 dengan array Buku 38. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Jumlah Sirip N Optimum pada Lebar W</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan kenaikan A_t dengan batas ruang pitch s minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kurva daya buang q_t terhadap jumlah sirip N.</p>
  <h4>Poin bahasan</h4><p>Makin banyak N -&gt; A_t naik tetapi ruang celah mengecil hingga batas s_min manufaktur/aliran.</p>
  <h4>Definisi &amp; notasi</h4><p>Array Packing Trade-off: menambah jumlah sirip terus-menerus tanpa menaikkan kecepatan kipas akhirnya mencekik aliran udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>s = (W - N t) / (N - 1); pastikan s &gt;= s_min.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada lebar pelat W = 100 mm dengan sirip tebal t = 2 mm dan celah minimum s = 6 mm -&gt; maks N ~ (100+6)/(2+6) = 13 sirip. Latihan: berapa maks N jika celah dipersempit menjadi 3 mm untuk konveksi paksa (kunci: ~20 sirip).</p>
  <h4>Batas Cakupan</h4><p>Analisis penurunan tekanan saluran sirip dibahas di Buku 39/47.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri array dengan keterbatasan fisik nyata. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Efek Radiasi Ringkas pada Array Sirip</h3></summary>
  <p><strong>Catatan:</strong> Menyadari peran radiasi ketika permukaan sirip menghadap ruang terbuka pada konveksi alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fraksi radiasi sederhana memakai h_rad ~ 4 epsilon sigma T_avg^3 untuk perkiraan awal.</p>
  <h4>Poin bahasan</h4><p>Faktor pandang (view factor) antar sirip sejajar mengurangi radiasi efektif ke luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Fin-to-Fin Radiation Shielding: sirip yang terlalu rapat saling melihat permukaan panas sebelahnya sehingga hanya membuang panas radiasi kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk konveksi alami dengan permukaan hitam/anodized, gunakan perkiraan kasar h_eff ~ h_conv + h_rad_eff.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: anodizing hitam pada heat sink aluminium meningkatkan emisivitas permukaan namun efeknya terasa terutama pada konveksi alami, bukan kipas kencang. Latihan: mengapa anodizing hitam hampir tidak mengubah kinerja heat sink ber-kipas kencang (kunci: karena h_conv paksa jauh melampaui h_rad).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan faktor pandang radiasi mendalam milik Buku 41.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan terhadap Buku 41. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Langkah Perhitungan Array Sirip</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur baku 6 langkah untuk desain heat sink dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari lompatan rumus saat menghitung array penuh.</p>
  <h4>Poin bahasan</h4><p>1) Dimensi (L_c, A_f, A_b, A_t); 2) m; 3) eta_f; 4) eta_o; 5) R_t,o &amp; q_t; 6) Cek epsilon_f.</p>
  <h4>Definisi &amp; notasi</h4><p>6-Step Array Procedure: alur baku penyelesaian masalah extended surface majemuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa konsistensi satuan m, m^2, W/m.K, W/m^2.K, dan K/W.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: prosedur ini langsung dipakai untuk membandingkan dua kandidat array sirip dalam spreadsheet. Latihan: di langkah mana nilai L_c pertama kali dihitung (kunci: langkah 1 bersama dimensi).</p>
  <h4>Batas Cakupan</h4><p>Menutup analisis array menuju kontak sirip-basis Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi template untuk studi kasus Bab 16. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Resistansi Kontak Sirip-Basis</h2></summary>
<p><strong>Catatan:</strong> Dampak sambungan mekanis vs integral terhadap performa sirip nyata.</p>
  <details>
  <summary><h3>A. Pengaruh Sambungan Sirip Tempel vs Ekstrusi Integral</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sirip menyatu (extruded/brazed) dari sirip yang dijepit/di-press-fit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan resistansi kontak R_t,c tepat di pangkal sirip dalam rangkaian termal.</p>
  <h4>Poin bahasan</h4><p>Sirip integral (R_c ~ 0); sirip press-fit/tension-wound (ada celah mikro R_c &gt; 0); risiko korosi atau longgar akibat siklus panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Fin-Base Contact Resistance (R_t,c): hambatan panas di persimpangan pangkal sirip dengan pelat atau dinding tabung.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_f,total = R_t,c + R_f = R''_t,c / A_c + 1 / (eta_f h A_f).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sirip pelat memiliki R_f = 1,0 K/W dan sambungan tempel buruk memiliki R_t,c = 0,25 K/W -&gt; hambatan naik menjadi 1,25 K/W (kehilangan 20% daya buang!). Latihan: bagaimana cara menghilangkan hampir seluruh R_t,c pada heat sink aluminium (kunci: gunakan proses ekstrusi integral atau brazing).</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan konsep resistansi kontak Buku 37 Bab 9.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keakuratan pemodelan array Bab 11. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Efisiensi Keseluruhan dengan Resistansi Kontak (eta_o,c)</h3></summary>
  <p><strong>Catatan:</strong> Memodifikasi persamaan eta_o ketika terdapat R''_t,c pada pangkal N sirip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan performa array secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Penggantian eta_f menjadi eta_f,eff = eta_f / (1 + eta_f h A_f R_t,c).</p>
  <h4>Definisi &amp; notasi</h4><p>Contact-Derated Fin Efficiency: efisiensi efektif satu sirip setelah dikurangi penalti sambungan pangkal.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_c = 1 + (eta_f h A_f R''_t,c / A_c); eta_f,eff = eta_f / C_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika eta_f = 0,80 dan suku penalti (eta_f h A_f R_t,c) = 0,20, maka C_c = 1,20 -&gt; eta_f,eff = 0,80 / 1,20 = 0,667 (turun 13,3 poin!). Latihan: bila sambungan sempurna (R_t,c = 0), berapa nilai C_c (kunci: 1,0).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model relaksasi tegangan mekanis baut jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan rumus Bab 11A. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Siklus Termal pada Tabung Bersirip Press-Fit</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan kontak sirip-tabung dapat memburuk setelah ratusan siklus panas-dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali beda koefisien muai termal antara sirip aluminium dan tabung baja/tembaga.</p>
  <h4>Poin bahasan</h4><p>Aluminium memuai lebih besar dari baja -&gt; celah mikro membesar saat panas -&gt; R_c naik seiring umur pakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Differential Expansion Gap: pelemahan kontak termal akibat perbedaan laju pemuaian antara dua logam berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan faktor pengotoran/penuaan (derating 10-15%) pada desain jangka panjang sirip tempel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penukar kalor industri memakai brazing atau pengelasan frekuensi tinggi agar sambungan sirip baja tidak melonggar di suhu tinggi. Latihan: sebutkan 1 metode manufaktur penyambungan sirip yang paling kebal thermal cycling (kunci: brazing atau ekstrusi integral).</p>
  <h4>Batas Cakupan</h4><p>Detail metalurgi las/brazing di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4><p>Penting untuk keandalan jangka panjang heat exchanger. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Peran Perekat Termal (Thermal Epoxy) pada Sirip Tempel</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keuntungan dan keterbatasan pemasangan sirip menggunakan lem konduktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan k lem termal (~1-3 W/m.K) terhadap sambungan logam langsung.</p>
  <h4>Poin bahasan</h4><p>Cocok untuk daya kecil/prototipe; ketebalan lem wajib dijaga tipis.</p>
  <h4>Definisi &amp; notasi</h4><p>Adhesive Contact Penalty: solusi praktis tanpa baut namun tetap memiliki R''_c lebih tinggi dari solder/brazing.</p>
  <h4>Rumus &amp; prosedur</h4><p>R''_epoxy = t_epoxy / k_epoxy.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: lapisan epoxy 0,1 mm (k = 1,5 W/m.K) memberi R'' = 6,7e-5 m^2.K/W. Latihan: bandingkan dengan sambungan brazing logam (k ~ 50-100 W/m.K) (kunci: brazing memiliki hambatan puluhan kali lebih kecil).</p>
  <h4>Batas Cakupan</h4><p>Bukan pembahasan kimia perekat polimer.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diskusi TIM Buku 37 Bab 9C. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Evaluasi Sambungan Sirip-Basis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan risiko R_c diperhitungkan saat membandingkan penawaran komponen pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah sirip dibuat menyatu, di-brazing, atau sekadar di-press-fit.</p>
  <h4>Poin bahasan</h4><p>Cek jenis sambungan; cek beda logam (Al vs baja); cek suhu operasi puncak; cek uji penurunan delta_T.</p>
  <h4>Definisi &amp; notasi</h4><p>Contact Audit Gate: mencegah pembelian komponen murah ber-R_c tinggi yang gagal memenuhi target pendinginan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu ukur beda suhu antara dasar dan pangkal sirip saat pengujian prototipe.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua heat sink tampak identik namun versi press-fit memiliki suhu dasar 6 C lebih panas dibanding versi ekstrusi utuh. Latihan: sebutkan 1 tanda visual/uji bahwa sirip tempel memiliki R_c buruk (kunci: dasar sangat panas sementara pangkal sirip terasa jauh lebih dingin).</p>
  <h4>Batas Cakupan</h4><p>Menutup pembahasan kontak menuju perhitungan heat sink dasar Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar praktis heat sink Bab 13. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perhitungan Dasar Heat Sink (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan kebutuhan daya dan batas suhu ke resistansi termal heat sink.</p>
  <details>
  <summary><h3>A. Resistansi Termal Heat Sink dari Spesifikasi Sistem</h3></summary>
  <p><strong>Catatan:</strong> Menghitung target maksimum R_hs (K/W) dari daya q dan batas suhu kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun anggaran resistansi termal dari komponen hingga udara ruang.</p>
  <h4>Poin bahasan</h4><p>R_hs,max = (T_case,max - T_amb) / q - R_TIM.</p>
  <h4>Definisi &amp; notasi</h4><p>Required Sink Resistance: angka tunggal paling penting saat memilih heat sink di katalog.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_total_req = (T_max - T_amb) / q.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: modul 50 W memiliki T_case,max = 80 C pada ruang 30 C dan R_TIM = 0,2 K/W -&gt; R_hs,max = (80-30)/50 - 0,2 = 1,0 - 0,2 = 0,80 K/W. Latihan: berapa R_hs,max bila daya naik menjadi 100 W (kunci: 0,5 - 0,2 = 0,30 K/W).</p>
  <h4>Batas Cakupan</h4><p>Desain heat sink elektronik penuh beserta spreader &amp; CFD ada di Buku 47.</p>
  <h4>Keterkaitan</h4><p>Menerapkan seri resistansi Buku 37 Bab 4 dengan array Bab 11. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Konveksi Alami vs Konveksi Paksa pada Heat Sink</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan ukuran heat sink menyusut drastis ketika kipas ditambahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat kenaikan h dari ~8 W/m^2.K (alami) ke ~40-80 W/m^2.K (paksa).</p>
  <h4>Poin bahasan</h4><p>Alami (senyap, tanpa komponen bergerak, besar &amp; berat); Paksa (kompak, ringan, butuh kipas &amp; rawan debu).</p>
  <h4>Definisi &amp; notasi</h4><p>Cooling Mode Selection: pilihan arsitektur paling menentukan dimensi fisik heat sink.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila h naik 5x, luas permukaan A_t yang dibutuhkan dapat turun hingga 3-4x lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: heat sink 0,8 K/W pada konveksi alami (besar seukuran buku) dapat diganti heat sink kecil dengan kipas 40 mm. Latihan: sebutkan 1 keunggulan utama pendinginan alami tanpa kipas (kunci: bebas kebisingan dan keandalan mekanik tinggi tanpa bagian bergerak).</p>
  <h4>Batas Cakupan</h4><p>Korelasi lengkap h alami vs paksa dibahas pada Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 38 ke kebutuhan Buku 39 dan Buku 47. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Thermal Spreading Resistance Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Menyadari kenaikan suhu lokal saat sumber panas jauh lebih kecil daripada alas heat sink.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan alas (baseplate) heat sink perlu cukup tebal agar panas menyebar merata ke sirip ujung.</p>
  <h4>Poin bahasan</h4><p>Sumber panas titik vs alas lebar; kompromi tebal alas (terlalu tipis -&gt; sirip tepi dingin).</p>
  <h4>Definisi &amp; notasi</h4><p>Spreading Resistance: hambatan tambahan akibat panas harus menyebar menyamping di dalam pelat dasar sebelum masuk ke sirip luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sumber panas kecil berdaya tinggi, gunakan alas tebal atau sisipan tembaga (copper slug).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menempelkan LED berdaya besar 1x1 cm pada heat sink aluminium 15x15 cm beralas 1 mm membuat sirip pinggir nyaris tidak terpakai. Latihan: bagaimana cara mengurangi spreading resistance (kunci: tebalkan pelat dasar atau gunakan bahan lebih konduktif seperti tembaga).</p>
  <h4>Batas Cakupan</h4><p>Rumus analitik penyebaran 3D penuh berada di Buku 47.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas asumsi suhu dasar seragam T_b. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Membaca Kurva Kinerja Katalog Heat Sink</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan grafik R_hs (K/W) terhadap kecepatan udara (m/s) atau laju alir (CFM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan titik kerja dipilih dengan margin keamanan suhu minimal 10-15%.</p>
  <h4>Poin bahasan</h4><p>Kurva menurun hiperbolik terhadap kecepatan udara; penentuan titik minimum CFM.</p>
  <h4>Definisi &amp; notasi</h4><p>Catalog Derating: menyesuaikan angka katalog laboratorium dengan suhu ruang dan ketinggian lokasi aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa orientasi pemasangan (sirip vertikal lebih baik daripada horizontal pada konveksi alami!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang sirip heat sink vertikal (membuat efek cerobong alami) memberikan pendinginan lebih baik dibanding memasangnya tidur horizontal. Latihan: mengapa orientasi vertikal membantu konveksi alami (kunci: udara panas bebas naik ke atas tanpa terhalang sirip).</p>
  <h4>Batas Cakupan</h4><p>Bukan katalog merek dagang spesifik.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori analitik ke seleksi komponen industri. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Pengantar Heat Sink (Arah ke Buku 47)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batasan analisis heat sink Buku 38 agar tidak tumpang tindih dengan Buku 47.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui materi lanjutan apa yang dipelajari pada Buku 47.</p>
  <h4>Poin bahasan</h4><p>Heat pipe, vapor chamber, kipas kurva sistem, optimasi CFD penuh -&gt; Buku 47.</p>
  <h4>Definisi &amp; notasi</h4><p>Scope Hand-off: Buku 38 fokus pada fisika sirip 1D; Buku 47 fokus pada integrasi pendinginan elektronik menyeluruh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perhitungan Buku 38 untuk estimasi awal ukuran sirip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemilihan jumlah dan panjang sirip aluminium untuk blok pendingin motor masih ranah Buku 38. Latihan: sebutkan 1 teknologi pendingin lanjut yang berada di luar Buku 38 (kunci: heat pipe atau vapor chamber di Buku 47).</p>
  <h4>Batas Cakupan</h4><p>Menutup pengantar heat sink menuju Bab 14-16 (lingkungan, kesalahan umum, dan studi kasus).</p>
  <h4>Keterkaitan</h4><p>Menjaga batasan jelas terhadap Buku 47. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengaruh Lingkungan dan Perawatan Sirip</h2></summary>
<p><strong>Catatan:</strong> Faktor nyata lapangan yang menurunkan kinerja sirip seiring waktu.</p>
  <details>
  <summary><h3>A. Pengotoran (Fouling) Debu, Minyak, dan Korosi</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana lapisan debu bertindak sebagai selimut isolator di permukaan sirip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan faktor resistansi fouling R_foul ke perhitungan performa.</p>
  <h4>Poin bahasan</h4><p>Debu dan serat (k ~ 0,05 W/m.K) menurunkan q_t tajam; oksida/korosi memburuk pada lingkungan pantai.</p>
  <h4>Definisi &amp; notasi</h4><p>Fin Fouling Penalty: kenaikan hambatan permukaan dan penyempitan celah udara akibat kotoran menempel.</p>
  <h4>Rumus &amp; prosedur</h4><p>R''_tot = 1/(eta_o h) + R''_foul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: lapisan debu tipis 0,5 mm (k = 0,05) menambah R''_foul = 0,01 m^2.K/W  -  sangat terasa pada konveksi paksa ber-h tinggi! Latihan: mengapa radiator mobil perlu dibersihkan berkala (kunci: kotoran menghambat aliran udara sekaligus menjadi isolator panas).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode kimia pembersihan industri.</p>
  <h4>Keterkaitan</h4><p>Penting untuk penentuan margin desain Bab 16. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Kondensasi dan Embun Beku (Frost) pada Sirip Dingin</h3></summary>
  <p><strong>Catatan:</strong> Mengenali fenomena penyumbatan es pada sirip evaporator refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan sirip evaporator dibuat lebih jarang dibanding kondensor.</p>
  <h4>Poin bahasan</h4><p>Lapisan frost ber-k rendah dan menyumbat celah; kebutuhan siklus defrost berkala.</p>
  <h4>Definisi &amp; notasi</h4><p>Frost Bridging: tertutupnya celah antar sirip oleh bunga es hingga udara berhenti mengalir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih jarak sirip lebih lebar pada aplikasi suhu di bawah titik beku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sirip evaporator kulkas menggunakan pitch lebih jarang daripada kondensor belakang agar tidak cepat buntu oleh es. Latihan: sebutkan 2 kerugian lapisan frost pada sirip dingin (kunci: menjadi isolator tambahan dan menyempitkan jalur aliran udara).</p>
  <h4>Batas Cakupan</h4><p>Rincian siklus defrost ada di rumpun Refrigerasi dan Tata Udara.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keterbatasan lingkungan nyata. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Ketinggian Lokasi (Altitude) dan Penurunan Rapat Massa Udara</h3></summary>
  <p><strong>Catatan:</strong> Memahami berkurangnya efektivitas konveksi paksa di pegunungan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperhitungkan penurunan rho udara terhadap massa aliran pendingin.</p>
  <h4>Poin bahasan</h4><p>Pada ketinggian 2.000 m, rho udara turun ~20% sehingga laju kapasitas panas kipas ikut turun.</p>
  <h4>Definisi &amp; notasi</h4><p>Altitude Derating: penyesuaian daya buang sirip pada lokasi bertekanan udara rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri margin ukuran array sirip bila mesin dipasang di dataran tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor udara yang cukup dingin di pantai bisa mengalami overheat di tambang ketinggian 3.000 m. Latihan: apakah konveksi alami di ruang hampa bekerja (kunci: tidak, karena tidak ada fluida).</p>
  <h4>Batas Cakupan</h4><p>Hanya pengingat praktis tingkat dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keandalan desain lapangan. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Ketahanan Korosi dan Pelapisan Permukaan Tipis</h3></summary>
  <p><strong>Catatan:</strong> Menilai trade-off lapisan cat/anodizing tipis untuk melindungi sirip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan cat terlalu tebal menghambat panas, sementara anodizing tipis hampir tak berpengaruh.</p>
  <h4>Poin bahasan</h4><p>Anodizing (10-25 um); e-coating anti-korosi tipis; cat tebal.</p>
  <h4>Definisi &amp; notasi</h4><p>Coating Resistance: R''_coat = t_coat / k_coat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga ketebalan pelapis pelindung di bawah beberapa puluh mikrometer agar efek isolatornya kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelapisan anodizing 20 um (k ~ 0,7 W/m.K) hanya menambah R'' = 2,9e-5 m^2.K/W (dapat diabaikan pada h udara). Latihan: mengapa cat minyak tebal 1 mm sebaiknya dihindari pada radiator mesin (kunci: bertindak sebagai isolator yang menurunkan q).</p>
  <h4>Batas Cakupan</h4><p>Bukan pembahasan kimia elektroplating.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11E mengenai efek permukaan. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Pemeliharaan Preventif Sirip di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah pemeriksaan singkat menjaga kinerja pembuangan panas mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga celah udara bersih, sirip tidak bengkok, dan kipas beroperasi normal.</p>
  <h4>Poin bahasan</h4><p>Pembersihan debu dengan udara bertekanan lembut searah sirip; pelurusan sirip bengkok; cek suhu kerja tren.</p>
  <h4>Definisi &amp; notasi</h4><p>Fin Maintenance Routine: perawatan berkala murah yang memperpanjang umur mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kenaikan suhu operasi rata-rata sebagai indikator dini sirip mulai kotor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meniup debu dari arah berlawanan masuknya udara membersihkan radiator tanpa mendorong kotoran makin dalam. Latihan: sebutkan 2 penyebab fisik penurunan drastis performa sirip terpasang (kunci: sumbatan debu/minyak dan sirip bengkok menutup celah).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab lingkungan menuju kesalahan umum Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar operasional lapangan. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum dalam Analisis Sirip</h2></summary>
<p><strong>Catatan:</strong> Menghindari kekeliruan yang paling sering muncul saat menghitung extended surface.</p>
  <details>
  <summary><h3>A. Tertukar Antara Efisiensi (eta_f) dan Efektivitas (epsilon_f)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan dua rasio tak berdimensi ini tidak salah tertukar definisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pembagi ideal A_f (untuk eta_f) dan pembagi dasar A_c (untuk epsilon_f).</p>
  <h4>Poin bahasan</h4><p>0 &lt;= eta_f &lt;= 1; sedangkan epsilon_f bisa jauh lebih besar dari 1 (target &gt;= 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Metric Confusion Error: menganggap nilai efisiensi harus lebih besar dari 2 atau efektivitas harus di bawah 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>eta_f = q_f / (h A_f theta_b); epsilon_f = q_f / (h A_c theta_b).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang mahasiswa melaporkan efisiensi sirip 14,5 (yang sebenarnya adalah nilai efektivitas epsilon_f!). Latihan: mana yang selalu bernilai di bawah 100% (kunci: efisiensi sirip eta_f).</p>
  <h4>Batas Cakupan</h4><p>Merangkum peringatan Bab 9 dan Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketepatan pelaporan teknis. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Lupa Memasukkan Luas Kedua Sisi Pelat (2wL)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan menghitung luas konveksi satu muka saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selalu mengalikan 2 untuk dua sisi samping sirip pelat.</p>
  <h4>Poin bahasan</h4><p>Keliling P = 2(w + t) ~ 2w; A_f = 2 w L_c.</p>
  <h4>Definisi &amp; notasi</h4><p>Single-Face Oversight: kehilangan tepat 50% luas permukaan sirip dalam rumus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa setiap sirip pelat menonjol membuang panas dari muka kiri DAN muka kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memakai P = w alih-alih 2w langsung membuat nilai m meleset faktor sqrt(2) dan daya q_f salah jauh. Latihan: berapa P aproksimasi untuk pelat lebar w = 0,20 m (kunci: 0,40 m).</p>
  <h4>Batas Cakupan</h4><p>Hanya pengecualian jika salah satu sisi sirip terisolasi penuh.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan kembali Bab 2B. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Rumus Infinite Fin pada Sirip Pendek</h3></summary>
  <p><strong>Catatan:</strong> Mencegah over-prediction panas pada sirip pendek (mL &lt; 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selalu memeriksa nilai mL terlebih dahulu sebelum memakai q_f = M.</p>
  <h4>Poin bahasan</h4><p>Pada mL = 0,5, rumus M memberi hasil 2,16x terlalu besar dibanding M tanh(0,5).</p>
  <h4>Definisi &amp; notasi</h4><p>Infinite-Fin Overestimation: mengabaikan bahwa suhu ujung sirip masih jauh di atas suhu udara T_inf.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek mL: jika mL &lt; 2,65, WAJIB gunakan M tanh(m L_c) atau grafik efisiensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memakai rumus infinite fin pada sirip aluminium 3 cm menghasilkan prediksi daya 2x lebih tinggi dari realitas. Latihan: pada nilai mL berapa tanh(mL) mencapai 0,99 (kunci: ~2,65).</p>
  <h4>Batas Cakupan</h4><p>Merujuk verifikasi Bab 5A-5E.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi desain pendingin pendek. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Salah Menghitung Luas Dasar Terbuka (A_b)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan luas pangkal yang tertutup sirip (N x A_c) dikurangkan dari pelat awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung A_b = A_pelat_awal - N x A_c.</p>
  <h4>Poin bahasan</h4><p>Jika lupa dikurangkan, area pangkal sirip terhitung ganda pada panas konveksi dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Double-Counted Base Area: kesalahan menambahkan luas dasar penuh tanpa memotong tapak sirip.</p>
  <h4>Rumus &amp; prosedur</h4><p>A_t = (A_pelat - N A_c) + N A_f.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada susunan sirip rapat yang menutup 30% pelat dasar, lupa mengurangkan tapak sirip menimbulkan error besar pada panas q_b. Latihan: bila pelat awal 100 cm^2 ditempeli 10 sirip bertapak masing-masing 2 cm^2, berapa A_b tersisa (kunci: 80 cm^2).</p>
  <h4>Batas Cakupan</h4><p>Mengulas kembali Bab 2E dan Bab 11A.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi perhitungan array rapat. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan Pengaruh Celah Udara saat Membandingkan h</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa mempersempit jarak sirip di konveksi alami menurunkan nilai h aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tidak mengasumsikan nilai h tetap konstan saat jumlah sirip dilipatgandakan.</p>
  <h4>Poin bahasan</h4><p>Lapisan batas termal saling bertabrakan bila celah terlalu rapat.</p>
  <h4>Definisi &amp; notasi</h4><p>Constant-h Illusion: kesalahan mengira menggandakan jumlah sirip pada ruang sempit selalu menggandakan panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa apakah celah masih memadai bagi jenis aliran (alami vs paksa).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambah sirip dari 15 ke 30 pada pendingin alami kecil dapat membuat udara mandek di antara sirip sehingga komponen justru lebih panas. Latihan: kapan efek ini lebih ringan (kunci: pada konveksi paksa dengan kipas bertekanan cukup).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab kesalahan umum menuju studi kasus penuh Bab 16.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan kembali Bab 8D dan Bab 11D. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Terpadu Extended Surface</h2></summary>
<p><strong>Catatan:</strong> Tiga perhitungan penuh sirip pelat lurus, pin fin, dan dampak resistansi kontak.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Pendingin Aluminium 12 Sirip Pelat Lurus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya total array sirip lengkap dengan efisiensi eta_f, eta_o, dan efektivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengikuti 6 langkah baku dari Bab 11F secara utuh.</p>
  <h4>Poin bahasan</h4><p>Pelat 0,12 x 0,10 m; 12 sirip Al (k=200, L=0,04 m, t=0,002 m, w=0,10 m); h=40, T_b=80 C, T_inf=30 C.</p>
  <h4>Definisi &amp; notasi</h4><p>Full Extruded Array Case: model klasik blok pendingin industri.</p>
  <h4>Rumus &amp; prosedur</h4><p>m = sqrt(2x40/(200x0,002)) = 14,14 m^-1; L_c = 0,041 m; mL_c = 0,580 -&gt; tanh = 0,523 -&gt; eta_f = 0,901.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A_f = 2*0,1*0,041 = 0,0082 m^2 (12 sirip = 0,0984 m^2); A_b = 0,012 - 12*0,0002 = 0,0096 m^2; A_t = 0,108 m^2; eta_o = 1 - (0,0984/0,108)*(1-0,901) = 0,910; q_t = 0,910 x 40 x 0,108 x 50 = 196,6 W. Latihan: berapa daya bila tanpa sirip sama sekali (kunci: 40 x 0,012 x 50 = 24,0 W; naik &gt;8x lipat!).</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan radiasi atau penyebaran panas alas.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 4, 5, 9, 10, dan 11. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Evaluasi Pin Fin Pendingin Udara</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efektivitas dan daya buang satu array pin silinder aluminium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan performa pin terhadap kebutuhan ruang.</p>
  <h4>Poin bahasan</h4><p>100 pin Al (D=3 mm, L=25 mm, k=200); h=60 W/m^2.K; theta_b=40 K.</p>
  <h4>Definisi &amp; notasi</h4><p>Pin-Fin Array Case: perhitungan cepat pendingin berarah angin bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>m = sqrt(4x60/(200x0,003)) = 20,0 m^-1; L_c = 0,02575 m; mL_c = 0,515 -&gt; eta_f = tanh(0,515)/0,515 = 0,920.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A_f = pi x 0,003 x 0,02575 = 2,43e-4 m^2 per pin -&gt; q_f = 0,920 x 60 x 2,43e-4 x 40 = 0,536 W/pin -&gt; 100 pin membuang 53,6 W (+ panas dasar terbuka). Latihan: hitung efektivitas epsilon_f satu pin (kunci: A_c = 7,07e-6 m^2 -&gt; epsilon_f = 0,920*(2,43e-4/7,07e-6) = 31,6).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan nilai h seragam di seluruh deretan pin.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6B dan Bab 10A. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Dampak Resistansi Kontak pada Sirip Press-Fit</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan daya buang aktual kasus 16A apabila sambungan sirip tidak integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penalti akibat R''_t,c = 2,0e-4 m^2.K/W di pangkal sirip.</p>
  <h4>Poin bahasan</h4><p>Pakai data 16A: A_c = 2e-4 m^2 -&gt; R_t,c = 2e-4 / 2e-4 = 1,0 K/W per sirip!</p>
  <h4>Definisi &amp; notasi</h4><p>Contact Derating Reality Check: menunjukkan bahwa sambungan buruk dapat menghancurkan performa sirip logam mahal.</p>
  <h4>Rumus &amp; prosedur</h4><p>eta_f h A_f = 0,901 x 40 x 0,0082 = 0,295 W/K -&gt; R_f = 3,39 K/W -&gt; C_c = 1 + 0,295 x 1,0 = 1,295.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: eta_f,eff = 0,901 / 1,295 = 0,696 (turun drastis dari 90,1% menjadi 69,6%!). Latihan: berapa daya total sirip turun dibandingkan 16A (kunci: dari 177,3 W menjadi ~137 W, hilang ~40 W!).</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi ekstrem sambungan press-fit kering tanpa pasta.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung rumus Bab 12B. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Cepat Menambah Panjang vs Menambah Jumlah Sirip</h3></summary>
  <p><strong>Catatan:</strong> Menilai tuas desain mana yang lebih efektif saat q_t masih kurang dari target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dampak menaikkan L vs menaikkan N pada array yang sama.</p>
  <h4>Poin bahasan</h4><p>Jika mL sudah &gt; 2, menambah L hampir sia-sia -&gt; tambah N atau naikkan h; jika mL &lt; 1, menambah L sangat efektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Optimization Lever Rule: periksa nilai mL sebelum memperpanjang sirip.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek mL: bila kecil (&lt; 1), tambah L; bila besar (&gt; 2), tambah N atau perbaiki k/t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus 16A (mL_c = 0,58), memanjangkan sirip dari 4 cm ke 8 cm masih memberi kenaikan daya sangat nyata (~+65%). Latihan: apa yang terjadi bila sirip sudah memiliki mL = 3,0 lalu diperpanjang menjadi 6,0 (kunci: daya hampir tidak naik).</p>
  <h4>Batas Cakupan</h4><p>Mengingat batas celah aliran udara Bab 11D.</p>
  <h4>Keterkaitan</h4><p>Sintesis praktis Bab 4B dan Bab 11D. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi Kewajaran (Sanity Check) Array</h3></summary>
  <p><strong>Catatan:</strong> Mengecek hasil akhir daya buang, efisiensi, dan efektivitas dalam 20 detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada hasil mustahil secara fisika.</p>
  <h4>Poin bahasan</h4><p>0 &lt; eta_f &lt; eta_o &lt; 1; epsilon_f &gt;= 2; q_t &gt; q_polos; cek satuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Array Sanity Check: tiga ketaksamaan wajib yang harus selalu benar pada desain sirip yang layak.</p>
  <h4>Rumus &amp; prosedur</h4><p>eta_f &lt;= eta_o &lt;= 1,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika perhitungan menunjukkan eta_o &lt; eta_f, pasti ada kesalahan tanda atau tertukar A_b dengan A_t. Latihan: bila q_t tanpa sirip 24 W dan dengan sirip 196 W, berapa rasio peningkatan total (kunci: 8,17x).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab studi kasus menuju panduan praktis Bab 17-18.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi laporan desain termal. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Referensi Cepat Rumus dan Pemilihan Profil</h2></summary>
<p><strong>Catatan:</strong> Lembar acuan ringkas seluruh rumus inti extended surface.</p>
  <details>
  <summary><h3>A. Tabel Ringkas m, M, dan L_c</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan tiga rumus awal untuk sirip pelat lebar, pin bulat, dan pin kotak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempercepat penyiapan parameter di awal setiap perhitungan sirip.</p>
  <h4>Poin bahasan</h4><p>Pelat (w&gt;&gt;t): m=sqrt(2h/kt), L_c=L+t/2; Pin bulat: m=sqrt(4h/kD), L_c=L+D/4; Pin kotak: m=sqrt(4h/ks), L_c=L+s/4.</p>
  <h4>Definisi &amp; notasi</h4><p>Fin Parameter Sheet: daftar rumus paling sering dipakai dalam praktik.</p>
  <h4>Rumus &amp; prosedur</h4><p>M = sqrt(h P k A_c) theta_b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memverifikasi pin bulat D = 6 mm memiliki L_c = L + 1,5 mm. Latihan: tulis rumus L_c untuk pelat tebal t = 4 mm (kunci: L + 2 mm).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk penampang seragam.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 2B-2C dan Bab 4A-4C. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Matriks Cepat Pemilihan Geometri Sirip</h3></summary>
  <p><strong>Catatan:</strong> Memilih profil lurus, meruncing, pin, atau anular sesuai aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan arah aliran, ruang, berat, dan biaya manufaktur.</p>
  <h4>Poin bahasan</h4><p>Dinding/aliran searah -&gt; pelat lurus; Tabung melintang -&gt; anular; Arah angin acak -&gt; pin; Hemat berat ekstrem -&gt; meruncing.</p>
  <h4>Definisi &amp; notasi</h4><p>Profile Selection Guide: panduan praktis awal sebelum membuat model CAD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pilih profil termurah yang memenuhi batas suhu dan ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penukar kalor gas buang memakai sirip anular/heliks pada tabung bulat. Latihan: bentuk sirip apa yang paling sesuai untuk pendingin aliran sejajar dalam pipa ganda (kunci: sirip longitudinal).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup estimasi harga cetakan pabrik.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 6-8. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Panduan Rentang Desain Ideal (mL, eta_f, epsilon_f)</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui angka patokan sehat bagi sirip pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kualitas rancangan secara instan.</p>
  <h4>Poin bahasan</h4><p>1,0 &lt;= mL &lt;= 2,0; 60% &lt;= eta_f &lt;= 85%; epsilon_f &gt;= 2 (ideal &gt; 5); Bi_fin &lt; 0,1.</p>
  <h4>Definisi &amp; notasi</h4><p>Healthy Fin Window: kisaran angka desain seimbang antara performa panas dan efisiensi logam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa keempat ketaksamaan ini setelah selesai menghitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sirip dengan mL = 1,2, eta_f = 70%, epsilon_f = 18 berada tepat di jendela desain ideal. Latihan: apa saran jika mL = 0,15 namun panas kurang (kunci: perpanjang sirip atau tambah jumlahnya).</p>
  <h4>Batas Cakupan</h4><p>Patokan teknik umum, bukan aturan kaku tunggal.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 2A, 4B, 9B, dan 10A. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Daftar Periksa Audit Desain Sirip</h3></summary>
  <p><strong>Catatan:</strong> Memastikan semua aspek fisik dan lapangan sudah dicek sebelum fabrikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencakup cek material, sambungan R_c, fouling, orientasi, dan kemudahan pembersihan.</p>
  <h4>Poin bahasan</h4><p>Cek k material; cek sisi h rendah; cek R_c sambungan; cek jarak celah pitch; cek korosi/debu.</p>
  <h4>Definisi &amp; notasi</h4><p>Fin Design Gate: verifikasi 5 butir penting untuk rilis gambar teknik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semua 5 butir wajib berstatus terpenuhi pada lembar review.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit menemukan jarak sirip 2 mm terlalu rapat untuk konveksi alami ruang tertutup lalu diperlebar ke 8 mm. Latihan: sebutkan 1 item audit terkait manufaktur sambungan (kunci: pastikan jenis sambungan integral/brazing vs press-fit beserta efek R_c).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sertifikasi keselamatan produk.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 12 dan Bab 14 ke review akhir. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Rekomendasi Eksperimen dan Kalkulator Spreadsheet</h3></summary>
  <p><strong>Catatan:</strong> Menguji variasi tebal, panjang, dan material sirip secara interaktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat grafik q_f vs L dan eta_f vs L secara visual.</p>
  <h4>Poin bahasan</h4><p>Plot L dari 5 mm hingga 200 mm -> amati kurva q_f melandai sementara eta_f turun.</p>
  <h4>Definisi &amp; notasi</h4><p>Interactive Fin Plotter: cara tercepat memahami hubungan efisiensi, efektivitas, dan panjang optimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan kolom otomatis cek Bi_fin &lt; 0,1 dan epsilon_f &gt;= 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sirip lurus L = 50 mm, t = 2 mm, w = 1 m, h = 40 W/m^2.K, theta_b = 50 K: aluminium (k = 200 W/m.K) memiliki m = sqrt(2x40/(200x0,002)) = 14,14 m^-1, mL = 0,707, eta_f = 86,2%, q_f = 172 W; sedangkan baja tahan karat (k = 15 W/m.K) memiliki m = 51,64 m^-1, mL = 2,58, eta_f = 38,3%, q_f = 76,6 W. Latihan: ulangi pada L = 30 mm dan verifikasi kenaikan eta_f baja (kunci: mL = 1,55, eta_f = 58,9%).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab referensi cepat menuju sintesis Bab 18.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi Bab 4-10. Sumber: Lienhard &amp; Lienhard (2024), ed. ke-6, Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis dan Transisi Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh fisika extended surface dan membuka jalan ke konveksi serta heat sink.</p>
  <details>
  <summary><h3>A. Sintesis Utuh Analisis Extended Surface</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan konduksi 1D, parameter m, kondisi ujung, efisiensi, efektivitas, array, dan R_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat hubungan antara satu sirip tunggal dengan performa total permukaan bersirip.</p>
  <h4>Poin bahasan</h4><p>Hukum Newton -&gt; Asumsi 1D (Bi&lt;0,1) -&gt; ODE Sirip -&gt; m &amp; M -&gt; Ujung Adiabatik Terkoreksi -&gt; eta_f &amp; epsilon_f -&gt; eta_o &amp; R_c.</p>
  <h4>Definisi &amp; notasi</h4><p>Fin Synthesis Map: satu alur logis lengkap untuk memecahkan hampir semua soal sirip.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu: apakah penambahan luas A mampu mengimbangi penurunan suhu ujung dan potensi hambatan kontak?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lembar satu halaman merangkum rumus pelat, pin, segitiga, parabolik, dan eta_o sebagai pegangan cepat. Latihan: jelaskan dalam 1 kalimat mengapa sirip paling efektif di sisi udara (kunci: karena h udara rendah sehingga luas permukaan menjadi faktor pembatas utama).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan tanpa menambah rumus baru.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1 hingga Bab 17 Buku 38. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi Buku 37 dan Buku 38 dalam Satu Pemodelan Sistem</h3></summary>
  <p><strong>Catatan:</strong> Melihat peran saling melengkapi antara konduksi dinding/tabung dan sirip luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyambungkan resistansi seri konduksi dengan resistansi array sirip R_t,o.</p>
  <h4>Poin bahasan</h4><p>R_tot = R_in + R_wall + R_c + R_t,o.</p>
  <h4>Definisi &amp; notasi</h4><p>System Resistance Chain: penggabungan utuh keterampilan Buku 37 dan Buku 38.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung suhu pangkal T_b di antarmuka untuk mengecek apakah suhu komponen masih aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: analisis tungku berpendingin udara menggunakan Buku 37 untuk dinding dalam dan Buku 38 untuk sirip luarnya. Latihan: apa yang terjadi pada T_b jika h luar dinaikkan oleh kipas (kunci: T_b turun mendekati T_inf).</p>
  <h4>Batas Cakupan</h4><p>Menjaga kesinambungan antar buku di rumpun yang sama.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan erat Buku 37 dan Buku 38. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Perhitungan Sirip Membutuhkan Koefisien h dari Buku 39</h3></summary>
  <p><strong>Catatan:</strong> Menyadari ketergantungan terbesar analisis sirip pada ketepatan angka h.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempersiapkan pembaca mempelajari lapisan batas termal dan korelasi Nusselt.</p>
  <h4>Poin bahasan</h4><p>Galat 30% pada tebakan h langsung merusak prediksi q_t dan m; pentingnya korelasi konveksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Convection Dependency: Buku 38 memakai h sebagai input diketahui; Buku 39 mengajarkan cara menghitung nilai h secara akurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah menguasai Buku 38, langkah logis berikutnya adalah Buku 39 (Konveksi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di dunia nyata, nilai h di dalam celah antar sirip bervariasi terhadap kecepatan kipas dan panjang sirip. Latihan: buku mana yang membahas cara menghitung h untuk udara mengalir di atas pelat panas (kunci: Buku 39).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korelasi Nu secara rinci di Buku 38.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju Putaran 3 (Buku 39). Sumber: Bergman dkk. (2020), ed. ke-8, Bab 6-7.</p>
  </details>
  <details>
  <summary><h3>D. Daftar Pustaka dan Bacaan Lanjutan Resmi</h3></summary>
  <p><strong>Catatan:</strong> Memandu pembaca memeriksa tabel fungsi Bessel dan grafik sirip anular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui lokasi bab tepat di buku teks rujukan utama.</p>
  <h4>Poin bahasan</h4><p>Bergman dkk. Bab 3.6; Çengel &amp; Ghajar Bab 3.6; Lienhard &amp; Lienhard Bab 4.5.</p>
  <h4>Definisi &amp; notasi</h4><p>Authoritative Lookup: sumber grafik resmi untuk profil anular, segitiga, dan pin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan grafik resmi untuk verifikasi bila memakai aproksimasi polinomial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kurva efisiensi sirip anular untuk r2c/r1 = 1 hingga 5 tersedia lengkap pada Bergman dkk. ed. ke-8 Subbab 3.6. Latihan: catat satu subbab referensi utama untuk analisis extended surface (kunci: Bergman dkk. Bab 3.6).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jurnal riset optimasi topologi 3D.</p>
  <h4>Keterkaitan</h4><p>Menutup referensi akademis Buku 38. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3; Lienhard &amp; Lienhard (2024), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>E. Peta Transisi Menuju Buku 39, Buku 41, dan Buku 47</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 38 dan memetakan arah belajar selanjutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih buku sesuai kebutuhan proyek (konveksi, radiasi, atau desain pendingin elektronik).</p>
  <h4>Poin bahasan</h4><p>Buku 39 (Konveksi &amp; Nusselt); Buku 41 (Radiasi); Buku 47 (Desain Heat Sink Elektronik Penuh).</p>
  <h4>Definisi &amp; notasi</h4><p>Curriculum Bridge: kelanjutan mulus menuju seluruh rumpun Perpindahan Kalor dan Massa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kuasai penuh parameter m, eta_f, epsilon_f, dan eta_o sebelum masuk desain heat sink elektronik penuh di Buku 47.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembaca yang sedang merancang pendingin CPU diarahkan ke Buku 39 (mencari h) lalu Buku 47 (spreaders, heat pipe, dan kipas). Latihan: sebutkan 1 topik radiasi yang dibahas pada Buku 41 (kunci: faktor pandang radiasi antar sirip).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas isi rinci buku-buku di luar Buku 38.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 38 secara tuntas dan terarah. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
</details>


<h2>Daftar Pustaka</h2>
<ul>
<li>Bergman, T. L., Lavine, A. S., Incropera, F. P., &amp; DeWitt, D. P. (2020). <em>Fundamentals of Heat and Mass Transfer</em> (ed. ke-8). John Wiley &amp; Sons. https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/fundamentals-of-heat-and-mass-transfer-8th-edition-p-9781119353881</li>
<li>Çengel, Y. A., &amp; Ghajar, A. J. (2020). <em>Heat and Mass Transfer: Fundamentals and Applications</em> (ed. ke-6). McGraw-Hill.</li>
<li>Lienhard, J. H., V, &amp; Lienhard, J. H., IV (2024). <em>A Heat Transfer Textbook</em> (ed. ke-6). Phlogiston Press. https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/6/1810/files/2024/04/AHTTv600.pdf</li>
</ul>
